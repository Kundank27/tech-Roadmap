# 🔌 L2-CH13: LLM APIs: Claude, OpenAI, Gemini

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🔌 API Alchemist · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Claude Messages API ko andar tak samajhna (HTTP request/response, content blocks, `stop_reason`, `usage`, `effort`), streaming aur time-to-first-token naapna, errors ko sahi class se pakadna aur exponential backoff + jitter wale retries likhna, token count aur har call ka cost log karna, **prompt caching** se bade system prompts ko ~80% sasta karna, **Message Batches** se ~50% bachana, OpenAI aur Gemini ke chhote examples chalana, aur ek **provider-agnostic wrapper** (fallback ke saath) banana. Boss Fight: multi-provider CLI!
> 📌 **Pehle ye aana chahiye:** [L2-CH12: Prompt Engineering](ch12-prompt-engineering.md), [L1-CH17: Pehla AI Chatbot](../01-level-1-foundation/ch17-pehla-ai-chatbot.md), [L1-CH11: HTTP REST FastAPI](../01-level-1-foundation/ch11-http-rest-fastapi.md)

---

## 🎬 Kahani: Ek UPI payment ke peeche kya-kya hota hai 💳

Tum chai wale ko ₹20 UPI karte ho. Tumhe bas "✅ Payment successful" dikhta hai. Lekin peeche:
- Request ka ek **format** hai (kisko, kitna, kis bank se) 📝
- Server **status code** deta hai: success, "insufficient balance", "bank server down" 🚦
- Bank busy ho to app **thodi der baad dobara try** karta hai (lekin double payment nahi!) 🔁
- Har transaction ka **hisaab** (statement) rehta hai 📒
- Aur PhonePe/GPay/Paytm, sab alag apps, lekin andar **ek hi UPI** standard 🔌

LLM APIs bilkul aisi hi hain! L1-CH17 me tumne "payment karna" seekha (ek API call). Ab hum **payments engineer** banenge:
- Request/response ka **poora format** 🔍
- **Errors** ka matlab aur sahi **retry** 🔁
- Har call ka **token hisaab aur cost** 📒
- **Caching** aur **batches** se discount 💸
- Aur ek **wrapper** jisse Claude, OpenAI, Gemini, sab ek jaise use hon 🔌

Production me 90% problems "model ne kya bola" se nahi, balki **"API call ke aas-paas ka code"** se aati hain: timeouts, 429s, adhoore jawab, bill shock. Aaj wahi pakka karte hain! ⚡

---

## 📅 Day 1: Claude Messages API ki anatomy 🔍

### 📖 Samjho

SDK ke peeche ek simple **HTTP POST** hai (L1-CH11 yaad karo):

```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "content-type: application/json" \
  -d '{"model": "claude-opus-5-5", "max_tokens": 1024,
       "messages": [{"role": "user", "content": "UPI kya hai? 1 line me."}]}'
```

- `anthropic-version` = API ka version (breaking changes naye version me aate hain). SDK ise khud set karta hai; raw HTTP me current value docs ke "versioning" page se lo. ⚠️
- Credentials: local machine pe pehle `ant auth login` (browser sign-in, SDK khud utha leta hai), ya `ANTHROPIC_API_KEY` env var. Key kabhi code ya git me nahi! 🔑

**Request ke main fields:**

| Field | Kya hai |
|---|---|
| `model` | Model ID (env var se lo: `os.getenv("LLM_MODEL", "claude-opus-5-5")`) |
| `max_tokens` | Output ki upper limit (thinking bhi isme ginta hai). Non-streaming me ~16000 rakho |
| `messages` | `[{"role": "user"/"assistant", "content": ...}]`, pehla `user` |
| `system` | Stable instructions (L2-CH12) |
| `output_config` | `{"effort": "low"…"max"}` (sochne ki depth), `{"format": {...}}` (JSON schema) |
| `thinking` | `{"type": "adaptive", "display": "summarized"}`: thinking ka summary dekhna ho to |
| `tools` | Tool definitions (L3-CH05) |

**Response ke main fields:**
- `content`: **list of blocks**. Har block ka `type`: `text`, `thinking`, `tool_use`, ... Isliye hamesha `if b.type == "text"` se text nikaalo, `content[0].text` nahi! (Pehla block thinking ho sakta hai.)
- `stop_reason`: model kyun ruka:

| `stop_reason` | Matlab | Kya karein |
|---|---|---|
| `end_turn` | Jawab poora | Text padho ✅ |
| `max_tokens` | Limit pe kat gaya | `max_tokens` badhao / streaming / "continue" |
| `tool_use` | Tool chalana hai | Tool chalao, result bhejo (L3-CH05) |
| `refusal` | Safety ki wajah se mana | User ko polite message; `stop_details` log karo; fallback |
| `pause_turn` | Lamba server-side kaam ruka | Same messages ke saath dobara bhejo (advanced) |

- `usage`: `input_tokens`, `output_tokens`, aur caching ke fields (Day 3). **Billing yahi se!**
- `id`, `model`: logging ke liye. Support ticket me request id (`resp._request_id`) kaam aata hai.

**`effort`** 🎚️: current Claude models pe sochne ki depth aur token kharch ka main knob (temperature nahi, L2-CH11). `low`: simple classification/chat. `high`/`xhigh`: coding, complex reasoning. Default model ke hisaab se alag ho sakta hai (docs dekho), isliye **explicitly set karo**.

### 💻 Code karo

Pehle response ka **dhancha** samjho (ye dicts asli API JSON jaise hain), aur `stop_reason` ke hisaab se padhna:

```python
SAMPLES = [
    {   # normal jawab (thinking block khaali hai: default me thinking text nahi lautta)
        "stop_reason": "end_turn",
        "content": [
            {"type": "thinking", "thinking": "", "signature": "..."},
            {"type": "text", "text": "UPI ek real-time payment system hai jo NPCI chalata hai."},
        ],
        "usage": {"input_tokens": 25, "output_tokens": 112},
    },
    {   # max_tokens chhota tha, jawab beech me kat gaya
        "stop_reason": "max_tokens",
        "content": [{"type": "text", "text": "UPI ke 5 faayde: 1) Tez 2) Free 3) 24x7 4)"}],
        "usage": {"input_tokens": 30, "output_tokens": 20},
    },
    {   # model ne mana kiya
        "stop_reason": "refusal",
        "content": [],
        "usage": {"input_tokens": 40, "output_tokens": 0},
    },
]


def read_reply(resp):
    """Content padhne se PEHLE stop_reason dekho."""
    reason = resp["stop_reason"]
    text = "".join(b["text"] for b in resp["content"] if b["type"] == "text")
    if reason == "end_turn":
        return "ok", text
    if reason == "max_tokens":
        return "truncated", text + " …[adhoora: max_tokens badhao ya streaming use karo]"
    if reason == "refusal":
        return "refused", "Maaf kijiye, is request me madad nahi kar sakta."
    if reason == "tool_use":
        return "tool", "Tool chalao aur result bhejo (L3-CH05)"
    return "unknown", f"Unhandled stop_reason: {reason}"


for r in SAMPLES:
    status, text = read_reply(r)
    print(f"{status:<10} | {text}")
```

**Output:**
```
ok         | UPI ek real-time payment system hai jo NPCI chalata hai.
truncated  | UPI ke 5 faayde: 1) Tez 2) Free 3) 24x7 4) …[adhoora: max_tokens badhao ya streaming use karo]
refused    | Maaf kijiye, is request me madad nahi kar sakta.
```

Agar tum `resp["content"][0]["text"]` likhte, to pehle sample pe **KeyError** (pehla block thinking hai, `text` key nahi), aur teesre pe **IndexError** (content khaali). Aur adhoora jawab user ko "poora" dikh jaata. 🐛

**Ab asli SDK call** (same logic, objects ke saath):

```python
import os
import anthropic

client = anthropic.Anthropic()
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")

resp = client.messages.create(
    model=MODEL,
    max_tokens=16000,
    system="Tum Indian fintech expert ho. Simple Hinglish me jawab do.",
    output_config={"effort": "low"},
    messages=[{"role": "user", "content": "UPI aur NEFT me 3 fark batao, table me."}],
)
print("stop_reason:", resp.stop_reason, "| request id:", resp._request_id)
if resp.stop_reason == "end_turn":
    print("".join(b.text for b in resp.content if b.type == "text"))
elif resp.stop_reason == "refusal" and resp.stop_details:
    print("Refused:", resp.stop_details.category)
print("usage:", resp.usage.input_tokens, "in /", resp.usage.output_tokens, "out")
```

**Kaunse models available hain?** Model IDs guess mat karo, API se poochho:

```python
for m in client.models.list():
    print(m.id, "|", m.display_name)
```

**Production tip: refusal fallback** 🛟. Kabhi-kabhi safety classifier galti se bhi mana kar deta hai (false positive). Claude API pe ek beta option hai jo refusal pe request ko apne aap doosre model pe chala deta hai. ⚠️ Beta feature hai, naam/flags docs se verify karein:

```python
resp = client.beta.messages.create(
    model=MODEL,
    max_tokens=16000,
    betas=["server-side-fallback-2026-07-01"],
    fallbacks="default",                       # refusal category ke hisaab se server fallback model chunta hai
    messages=[{"role": "user", "content": "..."}],
)
```

### 🧪 Khud karo (Mission)

- [ ] `max_tokens=50` ke saath ek lamba jawab maango. `stop_reason` kya aaya? `read_reply` jaisa handling asli `resp` pe lagao
- [ ] `thinking={"type": "adaptive", "display": "summarized"}` aur `effort="high"` ke saath ek puzzle poochho; thinking block ka text print karo. `usage.output_tokens` me kitna farak?
- [ ] `client.models.list()` chalao aur dekho kaunse models tumhare account me hain
- [ ] 🌶️ `curl` wala raw request chalao (`ANTHROPIC_API_KEY` ke saath) aur poora JSON response `jq` ya Python se pretty-print karo. SDK object se compare karo

> 💡 **Pro tip:** Har LLM call ke saath **request id, model, stop_reason, tokens, latency** log karo (ek line JSON). Jab user complain kare "bot ne ajeeb jawab diya", yahi logs tumhe 2 minute me reason batayenge. 🕵️

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH13 1 "HTTP anatomy, content blocks, stop_reason, effort, models list"` 🔥

---

## 📅 Day 2: Streaming, Errors aur Retries 🔁

### 📖 Samjho

**Streaming** ⚡: jawab token-by-token aata hai, poora banne ka intezaar nahi.
- **TTFT (time to first token)** kam: user ko 0.5 sec me kuch dikhne lagta hai, 15 sec ke blank screen ki jagah. UX ka sabse bada factor!
- Lambe outputs (`max_tokens` bada) ke liye **zaroori**: non-streaming request HTTP timeout me fas sakti hai.
- Python: `with client.messages.stream(...) as stream:` → `stream.text_stream` (sirf text pieces) → `stream.get_final_message()` (poora message + usage).

**Errors (HTTP status → SDK exception):**

| Status | Python class | Kyun | Retry? |
|---|---|---|---|
| 400 | `anthropic.BadRequestError` | Galat request (jaise `temperature` bheja, galat schema) | ❌ code theek karo |
| 401 | `AuthenticationError` | Key galat/missing | ❌ |
| 403 | `PermissionDeniedError` | Permission nahi | ❌ |
| 404 | `NotFoundError` | Galat model ID/endpoint | ❌ |
| 413 | `ContentTooLargeError` | Request bahut badi | ❌ chhota karo |
| 429 | `RateLimitError` | Rate limit (RPM, input/output tokens per minute) ya spend cap | ✅ wait karke |
| 500+ | `InternalServerError` | Server issue | ✅ |
| 529 | `OverloadedError` | API overloaded | ✅ (ya doosra model) |
| — | `APIConnectionError` | Network/timeout | ✅ |

**Rule:** sirf **temporary** errors retry karo (429, 5xx, network). 400/401/404 ko retry karna = same galti 5 baar, paisa aur time barbaad.

**SDK already retry karta hai!** Anthropic Python SDK default **2 retries** (exponential backoff ke saath) 429/5xx/connection errors pe. Customize:
```python
client = anthropic.Anthropic(max_retries=5, timeout=60.0)        # timeout seconds me
resp = client.with_options(max_retries=0).messages.create(...)   # ek request ke liye override
```
Khud ka retry loop tab likho jab: doosre providers/HTTP APIs, ya streaming me (stream ke beech error **retry nahi hota**, khud handle karna padta hai).

**Exponential backoff + jitter** 📈🎲:
- Delay har attempt pe double: 1s, 2s, 4s, 8s... (cap ke saath, jaise 20s).
- **Jitter:** delay me thoda random (jaise 50-100%). Warna 1000 clients ek saath fail → ek saath retry → phir sab fail ("thundering herd" 🐃🐃🐃).
- Server `retry-after` header de to usi ko maano.

**Rate limits** ka matlab: tumhari organization ke tier ke hisaab se per-minute limits (requests, input tokens, output tokens). Response headers (`anthropic-ratelimit-...`) batate hain kitna bacha. High traffic me **queue** (L4-CH01) aur **batches** (Day 4) use karo.

### 💻 Code karo

Retry logic ko **bina API ke** test karo (nakli flaky function + nakli sleep):

```python
import random


class RateLimited(Exception):
    pass


class BadRequest(Exception):
    pass


RETRYABLE = (RateLimited, TimeoutError, ConnectionError)


def call_with_retries(fn, max_retries=4, base=1.0, cap=20.0, sleep=None, rng=None):
    rng = rng or random.Random()
    for attempt in range(max_retries + 1):
        try:
            return fn()
        except RETRYABLE as e:
            if attempt == max_retries:
                raise
            delay = min(cap, base * 2 ** attempt) * rng.uniform(0.5, 1.0)   # exponential backoff + jitter
            print(f"  attempt {attempt + 1} fail ({type(e).__name__}); {delay:.2f}s baad retry")
            if sleep:
                sleep(delay)


def make_flaky(fail_times, error):
    state = {"calls": 0}

    def fn():
        state["calls"] += 1
        if state["calls"] <= fail_times:
            raise error
        return f"OK after {state['calls']} calls"
    return fn


print("Case 1: 3 baar 429, phir success")
print(" ", call_with_retries(make_flaky(3, RateLimited("429")), rng=random.Random(42)))

print("Case 2: 400 Bad Request (retry ka koi fayda nahi)")
try:
    call_with_retries(make_flaky(1, BadRequest("400: temperature not supported")), rng=random.Random(42))
except BadRequest as e:
    print("  turant fail:", e)
```

**Output:**
```
Case 1: 3 baar 429, phir success
  attempt 1 fail (RateLimited); 0.82s baad retry
  attempt 2 fail (RateLimited); 1.03s baad retry
  attempt 3 fail (RateLimited); 2.55s baad retry
  OK after 4 calls
Case 2: 400 Bad Request (retry ka koi fayda nahi)
  turant fail: 400: temperature not supported
```

- Delays badh rahe hain (1 → 2 → 4 ka base, jitter ke saath 0.82, 1.03, 2.55). ✅
- 400 pe **ek bhi retry nahi**. ✅
- `sleep` aur `rng` ko **inject** kiya, isliye test turant chala aur har baar same output. Testable code ka ye pattern yaad rakho! 🧪 (Asli code me `sleep=time.sleep`.)

**Streaming + TTFT + error handling (asli API):**

```python
import os
import time

import anthropic

client = anthropic.Anthropic()
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")

start = time.perf_counter()
first_token_at = None
try:
    with client.messages.stream(
        model=MODEL,
        max_tokens=64000,                      # streaming me bada max_tokens safe hai
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": "Mumbai monsoon pe 5 line ki kavita likho."}],
    ) as stream:
        for text in stream.text_stream:
            if first_token_at is None:
                first_token_at = time.perf_counter()
            print(text, end="", flush=True)
        final = stream.get_final_message()
    total = time.perf_counter() - start
    print(f"\n\nTTFT={first_token_at - start:.2f}s | total={total:.2f}s | "
          f"out_tokens={final.usage.output_tokens} | stop={final.stop_reason}")
except anthropic.RateLimitError:
    print("\nAbhi bahut requests hain, thodi der baad try karo.")
except anthropic.APIStatusError as e:          # stream ke beech ka error bhi yahan aata hai
    print(f"\nAPI error: {e.status_code} {e.type}")
except anthropic.APIConnectionError:
    print("\nNetwork issue. Internet check karo.")
```

**Output (example):**
```
Baadal garje, sheher ruke,
Local train ki seeti jhuke...

TTFT=0.84s | total=3.10s | out_tokens=143 | stop=end_turn
```

Errors ka order: **specific pehle** (`RateLimitError`), phir general (`APIStatusError`). Ulta likha to specific wala kabhi chalega hi nahi. 🐛

### 🧪 Khud karo (Mission)

- [ ] `call_with_retries` me `retry_after` support jodo: agar exception me `retry_after` attribute ho to wahi delay use karo
- [ ] Same prompt streaming aur non-streaming dono se chalao. Total time lagbhag same, lekin **TTFT** me kitna farak?
- [ ] Jaan-boojh ke `model="claude-galat"` bhejo. Kaunsi exception aayi? Use user-friendly message me badlo
- [ ] 🌶️ `anthropic.Anthropic(max_retries=0)` banao aur 20 requests tezi se bhejo (sasta model, chhota prompt). 429 aaya? Response headers (`client.messages.with_raw_response.create(...)` → `.headers`) me rate-limit values print karo

> 💡 **Pro tip:** User-facing apps me **timeout budget** socho: user 30 sec se zyada wait nahi karega. Agar SDK 2 retries × 60s timeout kare to 3 minute! `timeout` aur `max_retries` app ke UX ke hisaab se set karo, default pe mat chhodo. ⏱️

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH13 2 "streaming, TTFT, error classes, backoff + jitter"` 🔥

---

## 📅 Day 3: Usage, Cost aur Prompt Caching 💸

### 📖 Samjho

**Token counting before the call:** `client.messages.count_tokens(model=..., messages=..., system=...)` → `.input_tokens`. Exact Claude count (har model family ka tokenizer alag; `tiktoken` OpenAI ka hai, Claude ke liye galat count dega). Use: context budget (L2-CH11), cost estimate, bade documents check.

**Cost logging:** har response ke `usage` se cost nikaalo aur log/DB me daalo (user, feature, model ke saath). Monthly bill ka breakdown yahi se aata hai. Rates code me hardcode nahi, **config file** me (pricing badalti hai).

**Prompt caching** 🧊: Socho tumhara system prompt 10,000 tokens ka hai (company FAQ + rules) aur har user question pe same jaata hai. Har baar 10,000 tokens ka poora paisa? Nahi!
- Pehli request pe prefix **cache me likha** jaata hai (thoda mehenga, ~1.25x input rate).
- Agli requests (cache zinda rehne tak, default ~5 minute, har hit pe refresh) wahi prefix **cache se padha** jaata hai: ~**0.1x** input rate (90% sasta) aur **tez** (latency kam). ⚡
- Python me sabse aasaan: top-level `cache_control={"type": "ephemeral"}`.
- Verify: `resp.usage.cache_creation_input_tokens` (likha) aur `resp.usage.cache_read_input_tokens` (padha). Repeat requests pe read **0** aaye to caching kaam nahi kar rahi!

**Caching ka golden rule: prefix match** 🔑. Order hai `tools → system → messages`. Prefix me **ek byte bhi badla** to uske baad ka sab cache miss:
- ❌ System prompt me `datetime.now()`, request ID, user ka naam
- ❌ Tools ki list har baar alag order me, `json.dumps` bina `sort_keys`
- ✅ Stable cheezein pehle (system, FAQ, documents), badalne wali (user ka sawal) **aakhri me**
- Bahut chhota prefix cache nahi hota (minimum length model pe depend karti hai; docs dekho)

### 💻 Code karo

Usage se cost, aur caching ka asar (scenario: 10,000 token ka FAQ system prompt, 1,000 sawal):

```python
# $ per 1M tokens. Example rates: pricing page se verify karo!
RATES = {"claude-opus-5-5": {"input": 4.00, "output": 20.00}}
CACHE_WRITE_MULT, CACHE_READ_MULT = 1.25, 0.10      # cache write ~1.25x, read ~0.1x of input rate (verify karo)


def cost_from_usage(model, usage):
    r = RATES[model]
    return (
        usage.get("input_tokens", 0) * r["input"]
        + usage.get("cache_creation_input_tokens", 0) * r["input"] * CACHE_WRITE_MULT
        + usage.get("cache_read_input_tokens", 0) * r["input"] * CACHE_READ_MULT
        + usage.get("output_tokens", 0) * r["output"]
    ) / 1e6


SYSTEM_TOKENS, QUESTION_TOKENS, OUTPUT_TOKENS, N = 10_000, 50, 200, 1_000

no_cache = N * cost_from_usage("claude-opus-5-5", {
    "input_tokens": SYSTEM_TOKENS + QUESTION_TOKENS, "output_tokens": OUTPUT_TOKENS})

first = cost_from_usage("claude-opus-5-5", {
    "cache_creation_input_tokens": SYSTEM_TOKENS, "input_tokens": QUESTION_TOKENS, "output_tokens": OUTPUT_TOKENS})
rest = (N - 1) * cost_from_usage("claude-opus-5-5", {
    "cache_read_input_tokens": SYSTEM_TOKENS, "input_tokens": QUESTION_TOKENS, "output_tokens": OUTPUT_TOKENS})
with_cache = first + rest

print(f"Bina caching : ${no_cache:.2f} per {N} requests")
print(f"Caching ke saath: ${with_cache:.2f}  (bachat {1 - with_cache / no_cache:.0%})")
```

**Output:**
```
Bina caching : $44.20 per 1000 requests
Caching ke saath: $8.25  (bachat 81%)
```

Ek line ke `cache_control` se **81% bachat**! 🎉 (Maana ki requests itni frequent hain ki cache zinda rehta hai. Raat ko 1 request/ghanta ho to har baar cache miss.)

**Asli caching + verification:**

```python
import os
from pathlib import Path

import anthropic

client = anthropic.Anthropic()
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")
FAQ = Path("chaikart_faq.md").read_text(encoding="utf-8")   # bada, stable document (kai hazaar tokens)
SYSTEM = f"Tum ChaiKart support bot ho. Sirf neeche diye FAQ se jawab do.\n<faq>\n{FAQ}\n</faq>"

print("System tokens:", client.messages.count_tokens(
    model=MODEL, system=SYSTEM, messages=[{"role": "user", "content": "hi"}]).input_tokens)

for q in ["Refund kab milega?", "Delivery kis area me hoti hai?"]:
    resp = client.messages.create(
        model=MODEL,
        max_tokens=16000,
        cache_control={"type": "ephemeral"},   # automatic caching: last cacheable block tak ka prefix
        system=SYSTEM,
        output_config={"effort": "low"},
        messages=[{"role": "user", "content": q}],
    )
    u = resp.usage
    print(f"{q:<32} write={u.cache_creation_input_tokens} read={u.cache_read_input_tokens} uncached={u.input_tokens}")
```

**Output (example):**
```
System tokens: 8412
Refund kab milega?               write=8398 read=0 uncached=14
Delivery kis area me hoti hai?   write=0 read=8398 uncached=16
```

Pehli call ne cache **likha**, doosri ne **padha**. Yahi saboot chahiye. Agar doosri call pe bhi `read=0`, to prefix me kuch badal raha hai (silent invalidator dhundho). 🔍

### 🧪 Khud karo (Mission)

- [ ] `cost_from_usage` ko `rates.json` se rates padhne wala banao, aur har call ka cost ek `usage_log.csv` me append karo (timestamp, model, tokens, cost)
- [ ] Caching wale example me `SYSTEM` me `datetime.now()` jod do. `read` kitna aaya? Ab hatao. 🐛
- [ ] `count_tokens` se ek Hindi (Devanagari) paragraph aur uska English translation count karo. Kaunsa zyada tokens leta hai? (L2-CH09 yaad hai?)
- [ ] 🌶️ Monthly cost dashboard: `usage_log.csv` se pandas (L2-CH02) me per-day cost, per-model cost, aur cache hit ratio (`read / (read + write + uncached)`) nikaalo

> 💡 **Pro tip:** Cost ke 3 sabse bade levers, is order me: (1) **caching** (free win, quality same), (2) **`effort`/output length** kam karna jahan quality na gire, (3) **sasta model** sirf jahan eval saabit kare. Pehle measure, phir optimize. 📏

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH13 3 "count_tokens, cost logging, prompt caching"` 🔥

---

## 📅 Day 4: Batches, OpenAI/Gemini, aur Provider-agnostic Wrapper 🔌

### 📖 Samjho

**Message Batches** 📦: jab jawab **turant nahi** chahiye (raat ko 50,000 reviews classify karne, documents summarize karne, eval chalane):
- Requests ek saath submit karo → async processing → results baad me (zyada-tar 1 ghante me, max 24 ghante).
- **~50% sasta** saare tokens pe. 💸
- Har request ka `custom_id` hota hai; results **kisi bhi order** me aate hain, isliye `custom_id` se match karo, position se nahi!
- Batch me streaming nahi, aur kuch features allowed nahi (docs dekho).

**Doosre providers** (concept same, syntax alag):

| | Claude (Anthropic) | OpenAI | Gemini (Google) |
|---|---|---|---|
| Python SDK | `anthropic` | `openai` | `google-genai` |
| Main call | `client.messages.create` | `client.responses.create` | `client.models.generate_content` |
| System | `system=` | `instructions=` | `config.system_instruction` |
| Text | `content` blocks (`type == "text"`) | `resp.output_text` | `resp.text` |
| Usage | `usage.input_tokens/output_tokens` | `usage.input_tokens/output_tokens` | `usage_metadata.prompt_token_count/...` |

⚠️ OpenAI aur Gemini ke SDK tezi se badalte hain. Neeche ke examples ka syntax unke official docs se verify karein, aur model naam **env var** se lo (yahan hum default naam nahi likh rahe, docs se current model chuno).

**Provider-agnostic design** (L1-CH17 Day 5 ka upgrade):
- Ek **common interface**: `chat(system, messages, max_tokens) -> ChatResult(text, provider, model, input_tokens, output_tokens, stop_reason)`.
- Har provider ka ek **adapter** class. App ka baaki code sirf interface jaanta hai.
- **Fallback chain:** primary fail (outage, 529) → backup provider. Lekin dhyan: alag model = alag behaviour, prompts dono pe test karo!
- **FakeProvider** tests ke liye: bina API ke poora app test. 🧪
- Frameworks (LiteLLM, LangChain; L3-CH04) bhi ye karte hain, lekin khud ek baar banana samajh deta hai ki andar kya hota hai.

**Cloud par Claude** ☁️ (enterprise me common; L4-CH07; sab **verify karein**):
- AWS Bedrock: `anthropic.AnthropicBedrockMantle(aws_region="...")`, model ID `"anthropic.claude-opus-5-5"` jaisa (prefix ke saath)
- Google Vertex AI: `anthropic.AnthropicVertex(project_id="...", region="global")`
- Microsoft Foundry: `anthropic.AnthropicFoundry(...)`
- Inke baad `client.messages.create(...)` same rehta hai. 

### 💻 Code karo

Provider-agnostic interface + fallback, **FakeProvider** se test:

```python
from dataclasses import dataclass


@dataclass
class ChatResult:
    text: str
    provider: str
    model: str
    input_tokens: int
    output_tokens: int
    stop_reason: str


class FakeProvider:
    """Tests ke liye: bina API ke poora app chala ke dekho."""

    def __init__(self, name, fail=False):
        self.name, self.fail = name, fail

    def chat(self, system, messages, max_tokens=1000):
        if self.fail:
            raise ConnectionError(f"{self.name} down hai")
        last = messages[-1]["content"]
        return ChatResult(f"[{self.name}] echo: {last}", self.name, "fake-1", len(last.split()), 3, "end_turn")


def chat_with_fallback(providers, system, messages):
    errors = []
    for p in providers:
        try:
            return p.chat(system, messages), errors
        except Exception as e:                       # asli code me sirf retryable errors pakdo
            errors.append(f"{p.name}: {e}")
    raise RuntimeError(f"Saare providers fail: {errors}")


msgs = [{"role": "user", "content": "UPI kya hai?"}]
result, errors = chat_with_fallback([FakeProvider("claude", fail=True), FakeProvider("backup")], "Tum helpful ho.", msgs)
print("Errors:", errors)
print(result)
```

**Output:**
```
Errors: ['claude: claude down hai']
ChatResult(text='[backup] echo: UPI kya hai?', provider='backup', model='fake-1', input_tokens=3, output_tokens=3, stop_reason='end_turn')
```

Ab **asli adapters** (`providers.py`). Har ek same `chat()` signature follow karta hai:

```python
import os

import anthropic


class ClaudeProvider:
    name = "claude"

    def __init__(self, model=None, effort="low"):
        self.client = anthropic.Anthropic()
        self.model = model or os.getenv("LLM_MODEL", "claude-opus-5-5")
        self.effort = effort

    def chat(self, system, messages, max_tokens=16000):
        kwargs = {"system": system} if system else {}
        resp = self.client.messages.create(
            model=self.model, max_tokens=max_tokens, messages=messages,
            output_config={"effort": self.effort}, **kwargs,
        )
        text = "".join(b.text for b in resp.content if b.type == "text")
        return ChatResult(text, self.name, resp.model, resp.usage.input_tokens,
                          resp.usage.output_tokens, resp.stop_reason)


class OpenAIProvider:
    """⚠️ SDK syntax verify karein (pip install openai; OPENAI_API_KEY env)."""
    name = "openai"

    def __init__(self, model=None):
        from openai import OpenAI
        self.client = OpenAI()
        self.model = model or os.environ["OPENAI_MODEL"]       # docs se current model naam lo

    def chat(self, system, messages, max_tokens=4000):
        resp = self.client.responses.create(
            model=self.model, instructions=system, input=messages, max_output_tokens=max_tokens,
        )
        return ChatResult(resp.output_text, self.name, self.model, resp.usage.input_tokens,
                          resp.usage.output_tokens, resp.status)


class GeminiProvider:
    """⚠️ SDK syntax verify karein (pip install google-genai; GEMINI_API_KEY env)."""
    name = "gemini"

    def __init__(self, model=None):
        from google import genai
        self.client = genai.Client()
        self.model = model or os.environ["GEMINI_MODEL"]

    def chat(self, system, messages, max_tokens=4000):
        from google.genai import types
        contents = [{"role": "model" if m["role"] == "assistant" else "user",
                     "parts": [{"text": m["content"]}]} for m in messages]
        resp = self.client.models.generate_content(
            model=self.model, contents=contents,
            config=types.GenerateContentConfig(system_instruction=system, max_output_tokens=max_tokens),
        )
        u = resp.usage_metadata
        return ChatResult(resp.text, self.name, self.model, u.prompt_token_count,
                          u.candidates_token_count, "end_turn")
```

Dhyan do: Gemini assistant role ko `"model"` kehta hai aur content `parts` me rakhta hai. Ye chhote-chhote farak hi adapter ka kaam hai. Aur sab `ChatResult` (Day 4 ke shuru wala) lautate hain, to app ka code provider ka naam bhi nahi jaanta. 🔌

**Message Batches** (reviews raat ko classify karna):

```python
import os
import time

import anthropic
from anthropic.types.message_create_params import MessageCreateParamsNonStreaming
from anthropic.types.messages.batch_create_params import Request

client = anthropic.Anthropic()
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")
reviews = ["Khana mast tha!", "Delivery 2 ghante late", "Theek-thaak"]

requests = [
    Request(
        custom_id=f"review-{i}",
        params=MessageCreateParamsNonStreaming(
            model=MODEL,
            max_tokens=1024,
            output_config={"effort": "low"},
            messages=[{"role": "user", "content": f"positive/negative/neutral me se ek word: {r}"}],
        ),
    )
    for i, r in enumerate(reviews)
]
batch = client.messages.batches.create(requests=requests)
print("Batch:", batch.id)

while client.messages.batches.retrieve(batch.id).processing_status != "ended":
    time.sleep(30)

for result in client.messages.batches.results(batch.id):
    if result.result.type == "succeeded":
        msg = result.result.message
        label = "".join(b.text for b in msg.content if b.type == "text").strip()
        print(result.custom_id, "→", label)
    else:
        print(result.custom_id, "→", result.result.type)      # errored / canceled / expired
```

**Output (example):**
```
Batch: msgbatch_01...
review-1 → negative
review-0 → positive
review-2 → neutral
```

Order **review-1, review-0, review-2**: results kisi bhi order me! Isliye `custom_id` se jodo. 🔑

### 🧪 Khud karo (Mission)

- [ ] `ClaudeProvider` me Day 2 ka error handling jodo: `RateLimitError`/`OverloadedError`/`APIConnectionError` ko ek common `ProviderUnavailable` exception me badlo, taaki fallback sirf unhi pe chale (400 pe nahi!)
- [ ] OpenAI ya Gemini me se kisi ek ka free/trial access ho to adapter chalao aur same 3 prompts pe Claude se jawab compare karo (quality, tokens, latency)
- [ ] `FakeProvider` ke saath 3 unit tests likho (`pytest`, L1-CH07): success, fallback, saare fail
- [ ] 🌶️ 20 reviews ka batch chalao aur same 20 normal calls se. Dono ka total cost `usage` se nikaalo: kya ~50% bachat dikhi?

> 💡 **Pro tip:** Fallback provider ko **"hamesha ready"** mat maano. Har hafte ek chhota automated test fallback path pe bhi chalao. Kai outages me pata chalta hai ki backup ki API key expire ho chuki thi! 🔑😅

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH13 4 "batches, OpenAI/Gemini adapters, provider-agnostic wrapper"` 🔥

---

## 📝 Complete Revision Notes

> LLM API engineering ka poora toolkit. 🔌

### 1. Key concepts
- **Messages API:** HTTP POST `/v1/messages`; headers: auth, `anthropic-version`, content-type; SDK sab sambhalta hai.
- **Credentials:** `ant auth login` (local) ya `ANTHROPIC_API_KEY`; kabhi code/git me nahi.
- **Request:** `model` (env var), `max_tokens`, `messages`, `system`, `output_config` (`effort`, `format`), `thinking`, `tools`.
- **Response:** `content` = blocks list (text/thinking/tool_use), `stop_reason`, `usage`, `id`, `_request_id`.
- **stop_reason:** `end_turn` ✅, `max_tokens` (kata), `tool_use`, `refusal` (+ `stop_details`), `pause_turn`.
- **effort:** Claude pe depth/cost knob; explicitly set karo.
- **Streaming:** TTFT kam; lambe outputs ke liye zaroori; `text_stream` + `get_final_message()`.
- **Errors:** 4xx (400/401/403/404/413) = code theek karo; 429/5xx/529/network = retry.
- **SDK retries:** default 2; `max_retries`, `timeout` customize; stream ke beech error khud handle.
- **Backoff + jitter:** `min(cap, base·2^attempt) × random(0.5..1)`; `retry-after` maano.
- **count_tokens:** exact Claude token count call se pehle.
- **Prompt caching:** stable prefix cache; write ~1.25x, read ~0.1x; `cache_control` top-level; verify `cache_read_input_tokens`; prefix me koi badlav nahi.
- **Batches:** async, ~50% sasta, `custom_id` se match, max 24h.
- **Provider-agnostic:** common interface + adapters + fallback + FakeProvider tests.

### 2. Syntax cheat-sheet

```python
client = anthropic.Anthropic(max_retries=3, timeout=60.0)
resp = client.messages.create(model=MODEL, max_tokens=16000, system=SYSTEM,
                              output_config={"effort": "low"}, messages=msgs)
text = "".join(b.text for b in resp.content if b.type == "text")      # stop_reason check ke baad

with client.messages.stream(model=MODEL, max_tokens=64000, messages=msgs) as s:
    for t in s.text_stream: print(t, end="")
    final = s.get_final_message()

client.messages.count_tokens(model=MODEL, system=SYSTEM, messages=msgs).input_tokens
client.messages.create(..., cache_control={"type": "ephemeral"})      # usage.cache_read_input_tokens
client.messages.batches.create(requests=[Request(custom_id=..., params=...)])
client.models.list()
```

### 3. Error → action table

| Error | Action |
|---|---|
| `BadRequestError` 400 | Request theek karo (params, schema); retry nahi |
| `AuthenticationError` 401 | Credentials check |
| `NotFoundError` 404 | Model ID check (`models.list()`) |
| `RateLimitError` 429 | Backoff + retry, rate kam karo, batches/queue |
| `OverloadedError` 529 / 5xx | Retry, ya fallback model/provider |
| `APIConnectionError` | Retry, network check |
| `stop_reason == "max_tokens"` | `max_tokens` badhao / streaming |
| `stop_reason == "refusal"` | Polite message, log `stop_details`, fallback |

### 4. ⚠️ Common galtiyan
1. `resp.content[0].text` (pehla block thinking ho sakta hai, ya content khaali).
2. `stop_reason` check kiye bina adhoora jawab user ko dikhana.
3. 400/401 errors ko retry karna; ya bina jitter ke sab clients ka ek saath retry.
4. `except APIStatusError` ko `RateLimitError` se pehle likhna.
5. System prompt me timestamp → caching kabhi hit nahi.
6. Batch results ko position se match karna (`custom_id` use karo).
7. Model IDs/rates code me hardcode; `temperature` Claude ko bhejna.
8. Fallback provider pe prompts test na karna.

### 5. 🔑 Yaad rakhne wali 5 baatein
1. Response = blocks + stop_reason + usage; pehle stop_reason, phir text.
2. Sirf temporary errors retry; exponential backoff + jitter; SDK already 2 retries karta hai.
3. Streaming = behtar UX (TTFT) + lambe outputs safe.
4. Caching (stable prefix) aur batches (async) = sabse bade cost levers.
5. Common interface + adapters + FakeProvider = flexible, testable LLM code.

---

## 🧠 Quiz Time

**Q1.** Response me `content` ka pehla block `thinking` hai aur doosra `text`. `resp.content[0].text` likhne pe kya hoga?
<details><summary>Answer dekho 👀</summary>

Error (thinking block pe `.text` attribute nahi hota), ya galat cheez. Hamesha `"".join(b.text for b in resp.content if b.type == "text")`.
</details>

**Q2.** In me se kaunse errors retry karne chahiye: 400, 401, 404, 429, 500, 529, connection timeout?
<details><summary>Answer dekho 👀</summary>

**429, 500, 529, connection timeout** (temporary). 400/401/404 request ya config ki galti hai; retry se kuch nahi badlega.
</details>

**Q3.** Output kya hoga? (base=1, cap=10, jitter nahi)
```python
print([min(10, 1 * 2 ** a) for a in range(6)])
```
<details><summary>Answer dekho 👀</summary>

`[1, 2, 4, 8, 10, 10]`. Exponential badhta hai, phir **cap** (10) pe ruk jaata hai.
</details>

**Q4.** 🐛 Bug dhundho:
```python
try:
    resp = client.messages.create(...)
except anthropic.APIStatusError:
    print("API error")
except anthropic.RateLimitError:
    time.sleep(10); retry()
```
<details><summary>Answer dekho 👀</summary>

`RateLimitError`, `APIStatusError` ki **subclass** hai, to pehla `except` hi use pakad lega; rate-limit wala branch kabhi nahi chalega. Specific (`RateLimitError`) ko **pehle** likho.
</details>

**Q5.** Caching on hai, lekin har request pe `cache_read_input_tokens = 0`. 3 possible wajahein?
<details><summary>Answer dekho 👀</summary>

(1) Prefix me kuch badal raha hai (timestamp, request id, user naam system prompt me; tools ka order; unsorted JSON). (2) Prefix minimum cacheable length se chhota hai. (3) Requests ke beech gap cache TTL (~5 min) se zyada. (Model badalna bhi: cache model-specific hai.)
</details>

**Q6.** 10,000 product descriptions ka summary chahiye, deadline kal subah. Normal calls ya Batches?
<details><summary>Answer dekho 👀</summary>

**Message Batches:** turant jawab ki zaroorat nahi, ~50% sasta, rate limits ka jhanjhat kam. Results `custom_id` se match karo aur failed/expired requests dobara bhejo.
</details>

**Q7.** Fallback provider (Claude → doosra provider) lagane se pehle kya check karoge?
<details><summary>Answer dekho 👀</summary>

Prompts aur output format doosre model pe bhi **eval** se test (behaviour alag hota hai), JSON/schema support, data privacy/compliance (data kahan jaayega), cost, aur fallback sirf retryable errors pe trigger ho (400 pe nahi). Aur fallback path ka regular automated test.
</details>

---

## 👾 Boss Fight: "LLM Swiss Knife": Multi-provider CLI 🔪🔌

**Mission:** Ek production-grade CLI banao jo Claude (aur optionally OpenAI/Gemini) ko ek interface se chalaye: streaming, retries, cost logging, caching, batch mode aur fallback ke saath.

**Steps:**
1. Structure:
   ```
   projects/ch13-llm-cli/
   ├── README.md
   ├── requirements.txt
   ├── .env.example          # LLM_MODEL=..., OPENAI_MODEL=..., GEMINI_MODEL=... (keys nahi!)
   ├── rates.json            # model → input/output rates, date ke saath
   ├── llm_cli.py            # argparse entry point
   ├── providers.py          # ChatResult, ClaudeProvider, OpenAIProvider, GeminiProvider, FakeProvider
   ├── reliability.py        # call_with_retries, error mapping, fallback chain
   ├── costs.py              # cost_from_usage, usage_log.csv append
   └── tests/test_cli.py     # FakeProvider se tests
   ```
2. Commands:
   - `python llm_cli.py ask "UPI kya hai?" --provider claude --stream`
   - `python llm_cli.py ask "..." --system-file faq_prompt.md --cache` (cache write/read print kare)
   - `python llm_cli.py chat --provider claude` (multi-turn REPL, `/usage`, `/reset`)
   - `python llm_cli.py batch reviews.jsonl --out results.jsonl` (Claude Message Batches)
   - `python llm_cli.py usage` (usage_log.csv se aaj/is mahine ka cost summary)
3. Har call ke baad ek line: `provider | model | stop_reason | in/out tokens | cache read | latency | cost`.
4. `--fallback openai` flag: primary ke retryable error pe backup provider.
5. Tests: FakeProvider se ask, fallback, retry (nakli sleep), cost calc.

**Done ki pehchaan (acceptance criteria):**
- [ ] `stop_reason` handle (end_turn, max_tokens, refusal) aur thinking blocks filter
- [ ] Retries sirf retryable errors pe, backoff + jitter; 400 turant fail with friendly message
- [ ] Streaming me TTFT print hota hai
- [ ] `--cache` se doosri call pe `cache_read_input_tokens > 0` (README me screenshot/log)
- [ ] Batch mode `custom_id` se results match karta hai
- [ ] `usage_log.csv` me har call; `usage` command total cost dikhata hai
- [ ] Koi API key code/git me nahi; `pytest` pass (bina network ke)

**🌶️ Bonus:** `--compare` flag: same prompt Claude + doosre provider pe chalao aur side-by-side table (text preview, tokens, latency, cost). 🌶️🌶️ `--json-schema schema.json` flag jo Claude structured outputs (L2-CH12) use kare aur result validate kare.

> Commit karo: `git add projects/ch13-llm-cli && git commit -m "Boss fight: LLM Swiss Knife multi-provider CLI" && git push`

> 🌟 **Signature Project unlock:** API engineering pakki! Ab v1 unlock: **🎤 AI Interview Coach (#6)**, **📚 Padhai Buddy (#7)** (batches se sasta), **🧑‍💻 AI Code Reviewer Bot (#9)** (`git diff` → review comments). [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| LLM API call fail ho jaaye to kya karoge? | Error classify: 4xx (client bug) → fix/no retry; 429/5xx/529/network → exponential backoff + jitter (retry-after maano), limited retries; phir fallback model/provider; user ko graceful message; sab log (request id). |
| Streaming kyun? | TTFT kam → behtar UX; lambe outputs pe HTTP timeouts se bachav; progressive rendering. Trade-off: parsing/error handling thoda complex, mid-stream errors khud handle. |
| LLM cost kaise control karte ho? | Usage logging per feature/user; prompt caching for stable prefixes; batches for offline work; effort/output length tune; context trimming; model routing (eval-backed); budgets/alerts. |
| Prompt caching kaise kaam karti hai? | Request ka prefix (tools → system → messages) cache hota hai; same prefix agli request me sasta + tez padha jaata hai; koi bhi byte badla to uske baad miss; volatile content end me; verify via cache_read tokens. |
| Provider lock-in se kaise bachoge? | Common interface + adapters, prompts/eval provider-wise, config se model choice, fallback chain, abstractions (LiteLLM etc.) jahan useful; lekin provider-specific features (caching, citations) ka fayda bhi uthao. |
| **System design:** 1 lakh users wala support chatbot ka LLM layer design karo. | API gateway + auth/rate limit (L2-CH15) → chat service (history store, context trimming) → LLM client layer (retries, timeouts, fallback, caching of FAQ system prompt) → streaming to client (SSE) → usage/cost logging + dashboards → offline batch jobs (ticket summaries) → eval + monitoring. Bottlenecks: provider rate limits (queue, per-user quotas), cost (caching, routing), latency (streaming, smaller model for simple intents). |

---

## 🌍 Real Duniya me

- **Fintech/edtech startups** me ek "LLM gateway" service hoti hai jisse saari teams LLM call karti hain: central keys, rate limits, cost per team, logging, fallback. Tumhara Boss Fight uska mini version hai. 🏦
- **Prompt caching** long system prompts wale chatbots aur document Q&A me bill ko kai guna kam karti hai; companies cache hit ratio ko metric ki tarah track karti hain.
- **Batch jobs:** e-commerce me raat ko lakhon product descriptions/reviews ka analysis batches se, sasta aur bina rate-limit ke drama ke. 🌙
- **Multi-cloud enterprises (GCCs):** Claude Bedrock/Vertex/Foundry ke through use hota hai taaki billing, data residency aur security existing cloud contract me rahe (L4-CH07).
- **Incident response:** Provider outage pe status page (jaise status.anthropic.com) dekhna, fallback on karna, aur users ko degraded-mode message dikhana, on-call runbook ka hissa hota hai.

---

## 📚 Free Resources

- **Claude API docs** (Messages, streaming, errors, rate limits, prompt caching, batches, structured outputs, models): https://platform.claude.com/docs
- **Anthropic Python SDK** (README me retries, timeouts, errors ke examples): https://github.com/anthropics/anthropic-sdk-python
- **OpenAI API docs** (Responses API; search karein "OpenAI API docs responses")
- **Google Gemini API docs** (google-genai SDK; search karein "Gemini API docs Python")
- **AWS Architecture Blog / Builders' Library: "Timeouts, retries and backoff with jitter"** (search karein): retries ka classic article
- **Anthropic status page**: https://status.anthropic.com
- **DeepLearning.AI short courses** on building systems with LLM APIs (search karein)

---

## ✅ Chapter Checklist

- [ ] Raw HTTP request ka dhancha aur headers samjhe
- [ ] Content blocks se text nikaalna, `stop_reason` handling
- [ ] `effort`, thinking display, `models.list()`
- [ ] Streaming + TTFT measurement
- [ ] Error classes, kaunse retry karne, specific-first except order
- [ ] Backoff + jitter retry function (testable, injected sleep)
- [ ] `count_tokens` aur per-call cost logging
- [ ] Prompt caching on kiya aur `cache_read_input_tokens` se verify kiya
- [ ] Message Batches chalaya, `custom_id` se matching
- [ ] Provider-agnostic interface + FakeProvider + fallback
- [ ] Boss Fight: LLM Swiss Knife CLI GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🔌 API ALCHEMIST  UNLOCKED!  🎉
   +180 XP  ·  Chapter L2-CH13 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH13
git add . && git commit -m "Complete L2-CH13: LLM APIs Claude OpenAI Gemini" && git push
```

## ⏭️ Agle Chapter me...

API pe ab tumhara poora control hai! 🔌 Lekin ek problem: Claude ke paas **embeddings** ka endpoint nahi hai, aur LLM tumhari company ke 10,000 documents ke baare me kuch nahi jaanta. Sahi document **dhundhna** kaise? "Refund kab milega" aur "paise wapas kitne din me aayenge" ka matlab same hai, lekin ek bhi word common nahi! 🤯 Agle chapter me **Embeddings aur Semantic Search**: sentence-transformers, cosine similarity, aur ek FAQ search engine jo **matlab** samajhta hai. RAG ki neev yahin se! 🧭

👉 [L2-CH14: Embeddings aur Semantic Search](ch14-embeddings-semantic-search.md)

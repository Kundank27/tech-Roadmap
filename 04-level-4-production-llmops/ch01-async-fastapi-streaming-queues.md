# ⚡ L4-CH01: Async FastAPI, Streaming aur Queues

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** ⚡ Async Avenger · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** Ek async FastAPI LLM backend banana jo Claude ka jawab word-by-word stream kare (SSE), lambe kaam queue me daale, aur rate limiting, timeouts, retries, idempotency aur pagination ke saath production jaisa behave kare.
> 📌 **Pehle ye aana chahiye:** [L1-CH11: HTTP, REST, FastAPI](../01-level-1-foundation/ch11-http-rest-fastapi.md) · [L2-CH13: LLM APIs](../02-level-2-ml-early-genai/ch13-llm-apis-claude-openai-gemini.md) · [L2-CH15: Backend Security](../02-level-2-ml-early-genai/ch15-backend-auth-jwt-rate-limiting.md) · [L3-CH17: Level 3 Boss Checkpoint](../03-level-3-genai-engineering/ch17-level-3-boss-checkpoint.md)

---

## 🎬 Kahani: Sharma ji ki tapri pe 50 log khade hain

Station ke bahar Sharma ji ki chai tapri. Subah 8 baje 50 log line me. ☕

**Pehla tareeka (sync):** Sharma ji ek order lete hain, chai ubalne rakhte hain, aur **3 minute tak khade hokar chai ko ghoorte rehte hain**. Chai bani, de di. Tab jaake agla order. 50 log × 3 minute = 150 minute. Aadhe log train pakadne chale gaye. 😤

**Doosra tareeka (async):** Sharma ji order lete hain, chai gas pe chadhate hain, aur **jab tak chai ubal rahi hai, agla order le lete hain**, bun maska kaat dete hain, paise le lete hain. Jo chai pehle ubal gayi, wo pehle serve. Ek hi Sharma ji, lekin 10 guna zyada customers. 😎

Tumhara LLM app bhi yahi tapri hai. Claude ko request bhejo to jawab aane me 2-20 second lagte hain. Agar tumhara server us waqt "khada ghoorta" rahe, to 100 users aate hi app baith jayega.

Aur ek baat: customer ko poori chai ek saath milne ki jagah, **pehla ghoont turant** mil jaye to wo khush rehta hai. Yahi hai **streaming**. ChatGPT/Claude me words ek-ek karke aate hain na? Wahi.

Is chapter me hum Sharma ji ko **Async Avenger** banayenge: async Python, streaming FastAPI, job queues, aur wo saare "production wale" safety belts jo MNC interviews me poochhe jaate hain. 🚀

---

## 📅 Day 1: Sync vs Async + asyncio ki basics

### 📖 Samjho

**Sync (synchronous)** = ek kaam khatam, tab agla shuru. Line me khade log.
**Async (asynchronous)** = jab ek kaam kisi cheez ka **wait** kar raha ho (network, disk, database), tab tak CPU doosra kaam kar le.

Sabse important baat: async tab fayda deta hai jab kaam **I/O-bound** ho (wait zyada, calculation kam). LLM API call, database query, file download: sab I/O-bound hain. Agar kaam **CPU-bound** hai (jaise badi image resize karna, model ko CPU pe train karna), to async se speed nahi badhti. Uske liye multiprocessing ya alag worker chahiye.

| Kaam ka type | Example | Sahi tool |
|---|---|---|
| I/O-bound | Claude API call, Postgres query, S3 download | `asyncio` (async/await) |
| CPU-bound | PDF ka OCR, embeddings CPU pe banana, image resize | `multiprocessing`, alag worker/queue, GPU |
| Blocking library (sync-only) | purana SDK jo async support nahi karta | `asyncio.to_thread(...)` ya threadpool |

**asyncio ke 5 shabd (zaroor yaad karo):**

1. **Coroutine** = `async def` se bana function. Call karne pe turant chalta nahi, ek "coroutine object" deta hai (jaise order slip). Use chalane ke liye `await` karna padta hai.
2. **`await`** = "yahan wait karna hai, tab tak event loop doosre kaam kar le." `await` sirf `async def` ke andar likh sakte ho.
3. **Event loop** = Sharma ji ka dimaag. Ek single thread jo dekhta rehta hai: kaunsa kaam ready hai, kaunsa wait kar raha hai, aur ready kaam ko aage badhata hai. `asyncio.run(main())` loop shuru karta hai.
4. **Task** = `asyncio.create_task(coro)` se coroutine ko loop me "schedule" kar do. Wo background me chalne lagta hai, tum aage badh jaate ho.
5. **`asyncio.gather(a, b, c)`** = kai coroutines ek saath chalao aur sabke results ek list me lo (order wahi jo tumne diya).

**Cooperative multitasking:** Event loop kisi task ko zabardasti nahi rokta. Task khud `await` pe "haath uthata" hai: "main wait kar raha hoon, kisi aur ko chala lo." Isliye agar tumne `async def` ke andar `time.sleep(5)` (blocking) likh diya, to poora loop 5 second ke liye jam jata hai. Ye production me sabse common async bug hai. 🐛

**Timeout:** `asyncio.wait_for(coro, timeout=2)` 2 second me jawab na aaye to `TimeoutError` deta hai aur coroutine cancel kar deta hai. Python 3.11+ me `async with asyncio.timeout(2):` block bhi hai.

### 💻 Code karo

`projects/l4-ch01/d1_chai.py`:

```python
import asyncio
import time

# ☕ Har order banne me 1 second lagta hai (jaise LLM API ka wait)
def make_chai_sync(order_id: int) -> str:
    time.sleep(1)                      # blocking wait: chai-wala khada hai, kuch nahi kar raha
    return f"Chai #{order_id} ready"

async def make_chai_async(order_id: int) -> str:
    await asyncio.sleep(1)             # non-blocking wait: "ubalne do, tab tak agla order lo"
    return f"Chai #{order_id} ready"

def sync_tapri():
    start = time.perf_counter()
    results = [make_chai_sync(i) for i in range(1, 4)]
    print("SYNC :", results, f"{time.perf_counter() - start:.1f}s")

async def async_tapri():
    start = time.perf_counter()
    results = await asyncio.gather(*(make_chai_async(i) for i in range(1, 4)))
    print("ASYNC:", results, f"{time.perf_counter() - start:.1f}s")

sync_tapri()
asyncio.run(async_tapri())
```

**Output:**
```
SYNC : ['Chai #1 ready', 'Chai #2 ready', 'Chai #3 ready'] 3.0s
ASYNC: ['Chai #1 ready', 'Chai #2 ready', 'Chai #3 ready'] 1.0s
```

3 second vs 1 second. 100 LLM calls ho to ye 100 second vs ~1-2 second ka fark ban jata hai (agar API rate limit allow kare). 🤯

Ab **tasks aur timeout** (`d1_tasks.py`):

```python
import asyncio
import time

async def order(name: str, seconds: float) -> str:
    print(f"  🟢 {name} shuru")
    await asyncio.sleep(seconds)
    print(f"  ✅ {name} khatam ({seconds}s)")
    return name

async def main():
    start = time.perf_counter()
    # create_task = order ko "kitchen me daal do", turant aage badho
    t1 = asyncio.create_task(order("Masala chai", 2))
    t2 = asyncio.create_task(order("Bun maska", 1))
    print("Dono orders kitchen me, main free hoon 😎")
    done = await asyncio.gather(t1, t2)
    print("Result:", done, f"in {time.perf_counter() - start:.1f}s")

    # ⏱️ Timeout: 0.5s se zyada wait nahi karenge
    try:
        await asyncio.wait_for(order("Special thali", 3), timeout=0.5)
    except TimeoutError:
        print("⏰ Thali ne bahut der lagayi, order cancel!")

asyncio.run(main())
```

**Output:**
```
Dono orders kitchen me, main free hoon 😎
  🟢 Masala chai shuru
  🟢 Bun maska shuru
  ✅ Bun maska khatam (1s)
  ✅ Masala chai khatam (2s)
Result: ['Masala chai', 'Bun maska'] in 2.0s
  🟢 Special thali shuru
⏰ Thali ne bahut der lagayi, order cancel!
```

Dhyan do: "Bun maska" pehle khatam hua (1s), lekin `gather` ka result **order wahi** rakhta hai jo tumne diya tha.

### 🐛 Bug dhundho

```python
async def make_chai_async(order_id):
    time.sleep(1)          # 😱
    return f"Chai #{order_id}"
```

Ye `async def` hai, lekin andar `time.sleep` blocking hai. `gather` se 3 chalao to phir se **3 second** lagenge. Fix: `await asyncio.sleep(1)`. Real life me iska roop: async endpoint ke andar sync `requests.get(...)` ya sync `anthropic.Anthropic()` client. Async code me hamesha async library (`httpx.AsyncClient`, `anthropic.AsyncAnthropic`, `asyncpg`) use karo, ya blocking call ko `await asyncio.to_thread(func, args)` me lapeto.

### 🧪 Khud karo (Mission)

- [ ] `d1_chai.py` me 10 orders karo. Sync vs async time note karo.
- [ ] `make_chai_async` me order_id ke hisaab se alag sleep do (`order_id * 0.3`). `asyncio.as_completed` use karke jo pehle bane wo pehle print karo.
- [ ] Bug wala version (async ke andar `time.sleep`) chala ke time compare karo, phir `asyncio.to_thread(time.sleep, 1)` se fix karo.
- [ ] 🌶️ `async with asyncio.timeout(0.5):` (Python 3.11+) se timeout wala part dobara likho.

> 💡 **Pro tip:** Interview me "async matlab parallel?" poochha jaye to bolna: **"Concurrency, parallelism nahi."** Ek thread, ek waqt pe ek hi cheez chalti hai, bas wait ke time switch hota hai. Parallelism (sach me ek saath) ke liye multiple cores/processes chahiye.

✅ **Day 1 done?** → `python tracker/progress.py log L4-CH01 1 "sync vs async, asyncio gather tasks timeout"` 🔥

---

## 📅 Day 2: Async FastAPI endpoints + Claude ka AsyncAnthropic

### 📖 Samjho

FastAPI andar se **ASGI** (Asynchronous Server Gateway Interface) framework hai (Starlette pe bana). Server **Uvicorn** ek event loop chalata hai. Ab FastAPI me endpoint do tarah likh sakte ho:

| Endpoint | FastAPI kya karta hai | Kab use karo |
|---|---|---|
| `async def` | Seedha event loop pe chalata hai | Jab andar sab kuch async ho (`await client.messages.create`, `await db.fetch`) |
| `def` (normal) | Ek **threadpool** me chalata hai taaki loop block na ho | Jab andar sync/blocking library ho (purana DB driver, sync SDK) |

⚠️ Sabse khatarnak combo: `async def` endpoint + andar blocking call. Threadpool bhi nahi milega, loop bhi jam jayega, aur saare users ruk jayenge.

**AsyncAnthropic:** Anthropic SDK ka async client. Same methods, bas `await` lagta hai:

- Client ek baar banao (app start pe), har request pe naya mat banao. Client andar connection pool rakhta hai, jaise tapri pe ek hi gas cylinder baar-baar use hota hai.
- Credentials: `ant auth login` (browser sign-in) se, ya `ANTHROPIC_API_KEY` env var se. Code me key kabhi hardcode mat karo.
- SDK khud retries karta hai (default `max_retries=2`) aur default timeout bahut lamba hai (10 minute). Production API ke liye apna chhota timeout set karo: `anthropic.AsyncAnthropic(timeout=30.0, max_retries=2)`.
- Response ke `content` me blocks hote hain; `block.type == "text"` wale padho. Pehle `resp.stop_reason` check karo (`end_turn`, `max_tokens`, `tool_use`, `refusal`).

**Concurrency limit (Semaphore):** Async se tum ek saath 1000 calls bhej sakte ho, lekin LLM provider ki rate limit hai (requests/minute, tokens/minute). `asyncio.Semaphore(n)` ek "token counter" hai: ek waqt pe max `n` coroutines andar ja sakti hain, baaki wait karti hain. Jaise tapri pe sirf 2 burner hain.

**Lifespan:** App start/stop pe ek baar chalne wala code (client banana, DB pool kholna/band karna). FastAPI me `lifespan` async context manager se karte hain.

### 💻 Code karo

Pehle Semaphore ko bina API ke samjho (`d2_sem.py`):

```python
import asyncio
import time

LIMIT = asyncio.Semaphore(2)   # ek time pe max 2 "LLM calls" (rate limit ka respect)

async def fake_llm_call(q: str) -> str:
    async with LIMIT:
        print(f"  📤 bheja: {q}")
        await asyncio.sleep(1)  # API ka wait
        return f"answer({q})"

async def main():
    start = time.perf_counter()
    qs = ["q1", "q2", "q3", "q4", "q5"]
    answers = await asyncio.gather(*(fake_llm_call(q) for q in qs))
    print(answers, f"{time.perf_counter() - start:.1f}s")

asyncio.run(main())
```

**Output:**
```
  📤 bheja: q1
  📤 bheja: q2
  📤 bheja: q3
  📤 bheja: q4
  📤 bheja: q5
['answer(q1)', 'answer(q2)', 'answer(q3)', 'answer(q4)', 'answer(q5)'] 3.0s
```

5 calls, 2 ek saath → 3 round (2 + 2 + 1) = 3 second. (Print ek saath dikhte hain, lekin "q3" asal me pehle 2 khatam hone ke baad bheja gaya. `time.perf_counter()` print karke khud dekho.)

Ab asli **async FastAPI + Claude** (`projects/l4-ch01/app_basic.py`). Install: `pip install fastapi uvicorn anthropic`.

```python
import os
from contextlib import asynccontextmanager

import anthropic
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")   # practice ke liye "claude-haiku-5-5" bhi le sakte ho (pricing check karo)
state = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    state["llm"] = anthropic.AsyncAnthropic(timeout=30.0, max_retries=2)  # ek baar banao
    yield
    await state["llm"].close()                                          # shutdown pe band

app = FastAPI(lifespan=lifespan)

class Ask(BaseModel):
    question: str

@app.post("/ask")
async def ask(body: Ask):
    try:
        resp = await state["llm"].messages.create(
            model=MODEL,
            max_tokens=2000,
            system="Tum ek helpful assistant ho. Simple Hinglish me jawab do.",
            messages=[{"role": "user", "content": body.question}],
        )
    except anthropic.APITimeoutError:
        raise HTTPException(504, "LLM ne time pe jawab nahi diya")
    except anthropic.RateLimitError:
        raise HTTPException(429, "Abhi bheed hai, thodi der baad try karo")

    if resp.stop_reason == "refusal":
        return {"answer": None, "note": "Model ne is request ko decline kiya"}
    text = "".join(b.text for b in resp.content if b.type == "text")
    return {
        "answer": text,
        "stop_reason": resp.stop_reason,
        "tokens": {"in": resp.usage.input_tokens, "out": resp.usage.output_tokens},
    }
```

Chalao: `uvicorn app_basic:app --reload` aur `http://127.0.0.1:8000/docs` pe Swagger UI se test karo. (Ye real API call hai, sign-in/key chahiye aur tokens ka paisa lagta hai.)

### 🧪 Khud karo (Mission)

- [ ] `d2_sem.py` me Semaphore 1, 2, 5 karke time note karo. Table banao.
- [ ] `app_basic.py` me ek `/health` endpoint jodo jo `{"status": "ok"}` de (Day 2 se aage Docker/K8s me kaam aayega).
- [ ] `/ask` me ek `asyncio.Semaphore(5)` lagao taaki ek server se max 5 Claude calls ek saath jaayein.
- [ ] 🌶️ `/ask-many` banao jo list of questions le aur `asyncio.gather` se sabke jawab parallel laaye (Semaphore ke saath). Ek question fail ho to baaki bach jaayein: `gather(..., return_exceptions=True)` explore karo.

> 💡 **Pro tip:** Har request pe `anthropic.AsyncAnthropic()` banana = har customer ke liye naya gas cylinder khareedna. Connection pool waste, latency zyada. Client ek baar, lifespan me.

✅ **Day 2 done?** → `python tracker/progress.py log L4-CH01 2 "async FastAPI, AsyncAnthropic, semaphore, lifespan"` 🔥

---

## 📅 Day 3: Streaming: Claude ke words client tak live (SSE)

### 📖 Samjho

LLM ka jawab 15 second me poora banta hai. Agar user 15 second khaali screen dekhe, to lagega app hang hai. Agar pehla word 1 second me aa jaye aur baaki likhte hue dikhein, to wahi 15 second "fast" lagte hain. Isko **perceived latency** kehte hain. Total time same, feel alag. 🎬

**Teen tareeke server se client tak live data bhejne ke:**

| Tareeka | Direction | Kab |
|---|---|---|
| **SSE (Server-Sent Events)** | Server → Client (one-way), normal HTTP | LLM token streaming (ChatGPT style). Simple, proxies-friendly |
| **WebSocket** | Dono taraf (two-way) | Voice agents, live collaboration, jab client bhi beech me bolta rahe |
| **Long polling** | Client baar-baar poochhe | Purane systems, fallback |

**SSE ka format** bahut simple text hai. Response ka `Content-Type: text/event-stream`, aur har message:

```
event: token
data: {"text": "Namaste"}

```

- `event:` (optional) = message ka type. `data:` = payload (aksar JSON).
- **Khaali line** (`\n\n`) = ek message khatam. Ye bhoole to client ko kuch nahi milega. 🐛
- Browser me `EventSource` API se SSE padhte hain (sirf GET support karta hai). POST ke saath stream chahiye to `fetch()` + stream reader use karte hain.

**FastAPI me SSE:** `StreamingResponse(generator, media_type="text/event-stream")`. Generator (`async def` + `yield`) jo-jo yield karega, wo turant client ko chala jayega. (Naye FastAPI versions me built-in `fastapi.sse.EventSourceResponse` bhi aa gaya hai, aur `sse-starlette` library bhi popular hai. ⚠️ API badal sakti hai, official docs verify karein.)

**Claude streaming (async):**

```python
async with client.messages.stream(model=MODEL, max_tokens=2000, messages=[...]) as stream:
    async for text in stream.text_stream:
        ...                      # har chhota text tukda
    final = await stream.get_final_message()   # poora message + usage
```

**Production edge cases:**
1. **Client disconnect:** User ne tab band kar diya. `await request.is_disconnected()` check karke loop todo, warna tum aise jawab ke tokens ka paisa bhar rahe ho jo koi padh hi nahi raha.
2. **Error mid-stream:** HTTP 200 already chala gaya, ab status code badal nahi sakte. Isliye ek `event: error` message bhejo.
3. **Proxy buffering:** Nginx jaise proxies response ko jama karke ek saath bhej dete hain, streaming ka maza khatam. Header `X-Accel-Buffering: no` aur `Cache-Control: no-cache` lagao.
4. **Done signal:** Last me `event: done` bhejo taaki client ko pata chale jawab poora aaya (aur usage/tokens bhi saath bhej sakte ho).

### 💻 Code karo

`projects/l4-ch01/app_sse.py`. `FAKE_LLM=1` (default) pe bina API key ke chalta hai, `FAKE_LLM=0` pe asli Claude:

```python
import asyncio
import json
import os
import time

from fastapi import BackgroundTasks, FastAPI, Request
from fastapi.responses import JSONResponse, StreamingResponse

app = FastAPI(title="Chai-GPT Streaming API")
FAKE = os.getenv("FAKE_LLM", "1") == "1"     # bina API key ke practice ke liye
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")

def sse(event: str, data: dict) -> str:
    # SSE format: "event: ...\ndata: ...\n\n"  (khaali line = ek message khatam)
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"

async def fake_tokens(question: str):
    for word in f"Aapne poocha: {question}. Jawab: chai garam hai!".split():
        await asyncio.sleep(0.05)
        yield word + " "

async def claude_tokens(question: str):
    import anthropic
    client = anthropic.AsyncAnthropic()   # demo ke liye yahan; production me lifespan me ek baar
    async with client.messages.stream(
        model=MODEL, max_tokens=2000,
        messages=[{"role": "user", "content": question}],
    ) as stream:
        async for text in stream.text_stream:
            yield text

@app.get("/chat/stream")
async def chat_stream(q: str, request: Request):
    async def event_gen():
        source = fake_tokens(q) if FAKE else claude_tokens(q)
        try:
            async for chunk in source:
                if await request.is_disconnected():   # user ne tab band kar diya
                    break
                yield sse("token", {"text": chunk})
            yield sse("done", {"ok": True})
        except Exception as e:                        # stream ke beech error
            yield sse("error", {"message": str(e)})
    return StreamingResponse(
        event_gen(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
```

Chalao: `uvicorn app_sse:app --reload`, phir doosre terminal me:

```bash
curl -N "http://127.0.0.1:8000/chat/stream?q=chai%20kaisi%20hai"
```

**Output (shuru ka hissa):**
```
event: token
data: {"text": "Aapne "}

event: token
data: {"text": "poocha: "}

event: token
data: {"text": "chai "}
...
event: done
data: {"ok": true}
```

`-N` = curl buffering band. Words dheere-dheere aate dikhenge. ✨

**Python client** jo stream padhe (`client_sse.py`, `pip install httpx`):

```python
import asyncio
import json

import httpx

async def main(base_url: str = "http://127.0.0.1:8000", transport=None):
    async with httpx.AsyncClient(base_url=base_url, timeout=30, transport=transport) as client:
        async with client.stream("GET", "/chat/stream", params={"q": "chai kaisi hai?"}) as resp:
            event = None
            async for line in resp.aiter_lines():
                if line.startswith("event:"):
                    event = line.split(":", 1)[1].strip()
                elif line.startswith("data:"):
                    data = json.loads(line.split(":", 1)[1])
                    if event == "token":
                        print(data["text"], end="", flush=True)
                    elif event == "done":
                        print("\n✅ stream complete")

if __name__ == "__main__":
    asyncio.run(main())
```

**Output:**
```
Aapne poocha: chai kaisi hai?. Jawab: chai garam hai! 
✅ stream complete
```

### 🧪 Khud karo (Mission)

- [ ] `FAKE_LLM=0` set karke (sign-in/key ke saath) asli Claude stream dekho. Pehla token kitne ms me aaya? `time.perf_counter()` se naapo (ye **TTFT** hai, L4-CH05 me detail).
- [ ] `claude_tokens` ke end me `final = await stream.get_final_message()` lo aur `done` event me `output_tokens` bhejo.
- [ ] Ek chhoti `index.html` banao jo `new EventSource("/chat/stream?q=...")` se words screen pe jode.
- [ ] 🌶️ `sse()` me `id:` field jodo (har message ka number). Padho ki browser reconnect pe `Last-Event-ID` header kyun bhejta hai.

> 💡 **Fun fact:** SSE 2000s ke end se HTML standard ka hissa hai, lekin LLM boom ke baad hi "famous" hua. Purani tech, naya superstar. 🌟

✅ **Day 3 done?** → `python tracker/progress.py log L4-CH01 3 "SSE streaming StreamingResponse AsyncAnthropic stream"` 🔥

---

## 📅 Day 4: Background tasks aur Job Queues (Redis + Celery/RQ/arq)

### 📖 Samjho

Kuch kaam request ke andar nahi hone chahiye:
- 300 page ka PDF summarize karna (2-5 minute)
- 10,000 documents ke embeddings banana
- Har raat RAG index refresh karna

Agar ye HTTP request me karoge to browser/load balancer ka timeout (aksar 30-60 second) aa jayega, aur server ka worker bhi bandha rahega.

**Pattern: "Order lo, token do, baad me bulao"** (jaise Swiggy order ID ya passport office ka token):

1. `POST /jobs` → kaam queue me daalo, turant **`202 Accepted`** + `job_id` wapas do.
2. Ek alag **worker** process queue se kaam uthata hai aur karta hai.
3. Client `GET /jobs/{job_id}` se status poochhta hai (`queued` → `running` → `done`/`failed`), ya webhook/SSE se notify ho.

**Do level ke tools:**

| Tool | Kya hai | Kab use karo | Limit |
|---|---|---|---|
| FastAPI `BackgroundTasks` | Response bhejne ke **baad** usi process me chhota kaam | Email bhejna, audit log likhna (1-2 second ke kaam) | Server restart = kaam gayab. Retry nahi. Heavy kaam ke liye nahi |
| **Celery** + Redis/RabbitMQ | Sabse purana, feature-rich distributed task queue | Badi teams, retries, scheduling (celery beat), chains | Setup bhaari; Windows officially supported nahi (WSL/Docker use karo, verify karein) |
| **RQ** (Redis Queue) | Simple, sync Python functions Redis pe | Chhote projects, simple jobs | Worker `fork` use karta hai, native Windows pe nahi chalta (WSL) |
| **arq** | asyncio-native job queue, Redis pe | Async code (AsyncAnthropic) wale jobs | Chhota ecosystem; maintenance status verify karein |
| Cloud queues | AWS SQS, Google Pub/Sub, Azure Service Bus | Managed, scale khud | Vendor lock-in (L4-CH07) |

**Broker vs Result backend:** Broker = queue jahan jobs ka "parcha" rakha jata hai (Redis list/stream, RabbitMQ). Result backend = jahan result/status save hota hai (Redis, Postgres). Redis dono kaam kar sakta hai.

**Worker ke production rules:**
- Job ka input chhota rakho (document ka ID bhejo, poora PDF nahi). Worker khud storage se padhe.
- Job **idempotent** ho (do baar chale to bhi nuksaan na ho), kyunki queues "at-least-once" delivery dete hain: worker crash hua to wahi job dobara aa sakta hai.
- Retries with backoff (Day 5), max retries ke baad **dead-letter queue** (DLQ) me daalo taaki koi insaan dekh sake.
- Har job pe timeout.

### 💻 Code karo

Pehle concept bina Redis ke, sirf `asyncio.Queue` se (`d4_queue.py`):

```python
import asyncio
import itertools

_counter = itertools.count(1)
jobs: dict[str, dict] = {}          # job_id -> {"status": ..., "result": ...}

async def worker(name: str, queue: asyncio.Queue):
    while True:
        job_id, text = await queue.get()
        jobs[job_id]["status"] = "running"
        await asyncio.sleep(0.5)    # "LLM se summary bana rahe hain"
        jobs[job_id].update(status="done", result=text.upper()[:20])
        print(f"  👷 {name} ne {job_id} complete kiya")
        queue.task_done()

def submit(queue: asyncio.Queue, text: str) -> str:
    job_id = f"job-{next(_counter)}"   # production me: str(uuid.uuid4())
    jobs[job_id] = {"status": "queued", "result": None}
    queue.put_nowait((job_id, text))
    return job_id                   # turant job_id wapas (HTTP 202 Accepted jaisa)

async def main():
    queue: asyncio.Queue = asyncio.Queue()
    workers = [asyncio.create_task(worker(f"W{i}", queue)) for i in range(2)]
    ids = [submit(queue, f"document number {i}") for i in range(4)]
    print("Submit hote hi statuses:", [jobs[i]["status"] for i in ids])
    await queue.join()              # sab jobs khatam hone tak ruko
    print("Final:", [jobs[i]["result"] for i in ids])
    for w in workers:
        w.cancel()

asyncio.run(main())
```

**Output:**
```
Submit hote hi statuses: ['queued', 'queued', 'queued', 'queued']
  👷 W0 ne job-1 complete kiya
  👷 W1 ne job-2 complete kiya
  👷 W0 ne job-3 complete kiya
  👷 W1 ne job-4 complete kiya
Final: ['DOCUMENT NUMBER 0', 'DOCUMENT NUMBER 1', 'DOCUMENT NUMBER 2', 'DOCUMENT NUMBER 3']
```

Ye in-memory hai: process band, queue gayab. Production me queue **Redis** me rehti hai aur worker alag process/container hota hai.

**FastAPI `BackgroundTasks`** (chhote kaam ke liye, `app_sse.py` me jodo):

```python
def write_audit_log(user: str, q: str):
    with open("audit.log", "a", encoding="utf-8") as f:
        f.write(f"{time.time():.0f} {user} {q}\n")

@app.post("/feedback")
async def feedback(user: str, q: str, bg: BackgroundTasks):
    bg.add_task(write_audit_log, user, q)   # response ke BAAD chalega
    return {"saved": True}
```

**Celery version** (Redis chahiye: `docker run -d -p 6379:6379 redis` — Docker agle chapter me; `pip install celery redis`). ⚠️ API badal sakti hai, official docs verify karein.

```python
# tasks.py
from celery import Celery

celery_app = Celery("tasks", broker="redis://localhost:6379/0", backend="redis://localhost:6379/1")

@celery_app.task(bind=True, max_retries=3, default_retry_delay=10)
def summarize_doc(self, doc_id: str) -> str:
    try:
        text = load_doc(doc_id)            # tumhara function: storage se padho
        return call_claude_summary(text)   # sync Anthropic client yahan theek hai (worker alag process hai)
    except TemporaryError as exc:          # apni retryable error class
        raise self.retry(exc=exc)
```

```python
# FastAPI side
from celery.result import AsyncResult
from tasks import celery_app, summarize_doc

@app.post("/jobs", status_code=202)
async def create_job(doc_id: str):
    task = summarize_doc.delay(doc_id)          # queue me daala
    return {"job_id": task.id}

@app.get("/jobs/{job_id}")
async def job_status(job_id: str):
    r = AsyncResult(job_id, app=celery_app)
    return {"status": r.status, "result": r.result if r.successful() else None}
```

Worker chalao (Linux/WSL/Docker): `celery -A tasks worker --loglevel=info`

**RQ** (simple, sync): `q = Queue(connection=Redis()); job = q.enqueue(summarize, "doc-42")` aur worker `rq worker`.
**arq** (async): `async def summarize(ctx, doc_id): ...`, `class WorkerSettings: functions = [summarize]`, enqueue `await redis.enqueue_job("summarize", "doc-42")`, worker `arq worker.WorkerSettings`. ⚠️ Dono ka syntax official docs se verify karein.

### 🧪 Khud karo (Mission)

- [ ] `d4_queue.py` me 3 workers aur 9 jobs karo. Total time kitna? Kyun?
- [ ] Ek job me jaan boojh ke exception daalo. Worker ko `try/except` se `status="failed"` set karna sikhao (warna worker task mar jayega!).
- [ ] `d4_queue.py` ko FastAPI me lapeto: `POST /jobs` (202 + job_id) aur `GET /jobs/{id}`, workers lifespan me start karo.
- [ ] 🌶️ WSL/Docker me Redis chala ke Celery ya arq version chalao, aur worker ko beech me kill karke dekho job ka kya hota hai.

> 💡 **Pro tip:** Interview me "PDF summarization 3 minute leta hai, API kaise design karoge?" Jawab: **async job pattern**: 202 + job_id, queue, worker, status endpoint/webhook, idempotent job, retries + DLQ. Ye ek line tumhe "production samajhta hai" wala tag de deti hai. 🏷️

✅ **Day 4 done?** → `python tracker/progress.py log L4-CH01 4 "background tasks, job queues, celery rq arq"` 🔥

---

## 📅 Day 5: Production safety belts: Rate limit, Timeouts, Retries, Idempotency, Pagination

### 📖 Samjho

**1. Rate limiting (darwaaze pe bouncer)** 🚪
Ek user (ya bot) 1 second me 1000 requests bheje to tumhara LLM bill aur server dono doob jayenge. Rate limiter bolta hai: "Har user ko per minute max N requests." Limit cross = HTTP **429 Too Many Requests** + `Retry-After` header.

Popular algorithms:
| Algorithm | Kaise kaam karta hai | Plus / Minus |
|---|---|---|
| Fixed window | Har minute ka counter, minute badla to reset | Simple; window ke border pe double burst ho sakta hai |
| Sliding window log | Har request ka time store, last 60s gino | Accurate; memory zyada |
| **Token bucket** | Balti me tokens, har request 1 token, balti dheere-dheere bharti hai | Burst allow karta hai, smooth; industry favourite |

LLM apps me sirf request count nahi, **token count** pe bhi limit lagao (ek request 100 token ki, doosri 100,000 ki ho sakti hai). Multiple servers ho to counter **Redis** me rakho (in-memory dict har server ka alag hoga).

**2. Timeouts (kab tak intezaar?)** ⏱️
Har bahar wali call pe timeout. Bina timeout ke ek atki hui call tumhara worker hamesha ke liye pakad legi. Layers: client → load balancer → tumhara API → LLM SDK. Rule: **andar wala timeout bahar wale se chhota** hona chahiye, taaki tum khud error handle kar sako. Streaming me "total timeout" ki jagah "idle timeout" (itni der tak koi token na aaye) better hai.

**3. Retries with exponential backoff + jitter** 🔁
Temporary errors (429, 500, 503, 529 overloaded, network glitch) pe dobara try karo, lekin:
- **Exponential backoff:** 0.2s, 0.4s, 0.8s, 1.6s... har baar double wait.
- **Jitter:** wait me random-pan, taaki 1000 clients ek hi millisecond pe dobara hamla na karein ("thundering herd").
- **Max attempts** fix karo.
- 400 (bad request), 401 (auth) jaise permanent errors pe **retry mat karo**, faayda nahi.
- Anthropic SDK already retries karta hai (`max_retries`, default 2). Apna retry loop upar se lagaya to double-retry ho jayega. Soch samajh ke ek layer choose karo.

**4. Idempotency keys (do baar dabaya, ek baar kaata)** 🔑
UPI pe "Pay" dabaya, network atka, tumne phir dabaya. Paisa do baar katna chahiye? Nahi! Client har action ke saath ek unique `Idempotency-Key` header (UUID) bhejta hai. Server pehli baar kaam karke response save karta hai; same key dobara aaye to **kaam dobara nahi karta**, saved response lauta deta hai. Same key + alag body = error (422/409). Keys Redis me TTL (jaise 24 ghante) ke saath rakho. LLM apps me ye kaam aata hai: paid job create karna, email/ticket banana, agent ka "action" tool.

**5. Pagination (ek saath 10 lakh rows mat bhejo)** 📄
Chat history, documents list: sab pages me.
| Type | Kaise | Problem |
|---|---|---|
| Offset (`?page=3&size=20` → `OFFSET 40 LIMIT 20`) | Simple, page number pe jump | Bade offset pe slow; beech me naya data aaya to items repeat/miss |
| **Cursor / keyset** (`?cursor=abc`) | "Is ID ke baad wale 20 do" (`WHERE id > :last ORDER BY id LIMIT 20`) | Fast aur stable; seedha "page 50" pe jump nahi |

Cursor ko aksar base64 me encode karte hain taaki client use "opaque" (andar mat dekho) token samjhe. Anthropic ka khud ka list API bhi `has_more` + cursor style pagination deta hai.

### 💻 Code karo

**Token bucket** (`d5_bucket.py`):

```python
import time

class TokenBucket:
    """🪣 Har user ki balti: capacity tak tokens, har second 'rate' tokens wapas bharte hain."""
    def __init__(self, capacity: int, rate: float):
        self.capacity = capacity
        self.rate = rate                    # tokens per second
        self.tokens = float(capacity)
        self.last = time.monotonic()

    def allow(self) -> bool:
        now = time.monotonic()
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False

buckets: dict[str, TokenBucket] = {}

def check(user: str) -> str:
    bucket = buckets.setdefault(user, TokenBucket(capacity=3, rate=1))
    return "✅ 200" if bucket.allow() else "⛔ 429"

print("Rahul burst:", [check("rahul") for _ in range(5)])
print("Priya      :", [check("priya") for _ in range(2)])
time.sleep(1.1)                              # 1 second baad 1 token wapas
print("Rahul again:", [check("rahul") for _ in range(2)])
```

**Output:**
```
Rahul burst: ['✅ 200', '✅ 200', '✅ 200', '⛔ 429', '⛔ 429']
Priya      : ['✅ 200', '✅ 200']
Rahul again: ['✅ 200', '⛔ 429']
```

**FastAPI middleware** me lagao (sliding window, `app_sse.py` me). Middleware = har request se pehle/baad chalne wala code, jaise building ka security guard:

```python
buckets: dict[str, list[float]] = {}

@app.middleware("http")
async def rate_limit(request: Request, call_next):
    ip = request.client.host if request.client else "unknown"
    now = time.monotonic()
    recent = [t for t in buckets.get(ip, []) if now - t < 60]   # last 60 second
    if len(recent) >= 5:
        return JSONResponse({"detail": "Too many requests"}, status_code=429,
                            headers={"Retry-After": "60"})
    buckets[ip] = recent + [now]
    return await call_next(request)
```

Test (FastAPI `TestClient` se, 5 requests ke baad): `[200, 200, 200, 429, 429]` jaisa pattern dikhega (pehle ki requests bhi count hoti hain). Production me `slowapi` jaisi library ya API gateway (Kong, AWS API Gateway, Nginx) + Redis use hota hai (verify karein).

**Retry with backoff + jitter** (`d5_retry.py`):

```python
import random
import time

random.seed(7)

class TransientError(Exception):
    """429 / 503 jaisi temporary problem: retry karna safe hai."""

attempts_log = []

def flaky_llm_call() -> str:
    attempts_log.append(time.perf_counter())
    if len(attempts_log) < 3:               # pehli 2 baar fail
        raise TransientError("503 overloaded")
    return "🎉 answer mil gaya"

def with_retries(fn, max_attempts=4, base=0.2, cap=2.0):
    for attempt in range(1, max_attempts + 1):
        try:
            return fn()
        except TransientError as e:
            if attempt == max_attempts:
                raise
            delay = random.uniform(0, min(cap, base * 2 ** attempt))   # exponential backoff + full jitter
            print(f"  attempt {attempt} fail ({e}), {delay:.2f}s ruk ke retry")
            time.sleep(delay)

print(with_retries(flaky_llm_call))
print("Total attempts:", len(attempts_log))
```

**Output:**
```
  attempt 1 fail (503 overloaded), 0.13s ruk ke retry
  attempt 2 fail (503 overloaded), 0.12s ruk ke retry
🎉 answer mil gaya
Total attempts: 3
```

(Library chahiye to `tenacity` popular hai.)

**Idempotency key** (`d5_idem.py`):

```python
import hashlib
import json

processed: dict[str, dict] = {}     # production me: Redis with TTL (e.g. 24h)
charges = []                        # side-effect ka record (jaise paisa katna / email bhejna)

def create_summary_job(idempotency_key: str, payload: dict) -> dict:
    body_hash = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
    if idempotency_key in processed:
        saved = processed[idempotency_key]
        if saved["body_hash"] != body_hash:
            return {"status": 422, "error": "same key, different body!"}
        return {**saved["response"], "replayed": True}   # dobara kaam NAHI kiya
    charges.append(payload["doc"])                        # asli kaam sirf ek baar
    response = {"status": 201, "job": f"job-{len(charges)}"}
    processed[idempotency_key] = {"body_hash": body_hash, "response": response}
    return response

print(create_summary_job("key-abc", {"doc": "report.pdf"}))
print(create_summary_job("key-abc", {"doc": "report.pdf"}))   # network retry
print(create_summary_job("key-abc", {"doc": "other.pdf"}))
print("Kitni baar kaam hua:", len(charges))
```

**Output:**
```
{'status': 201, 'job': 'job-1'}
{'status': 201, 'job': 'job-1', 'replayed': True}
{'status': 422, 'error': 'same key, different body!'}
Kitni baar kaam hua: 1
```

**Cursor pagination** (`d5_page.py`):

```python
import base64
import json

CHATS = [{"id": i, "title": f"Chat {i}"} for i in range(1, 11)]   # id badhta hua (sorted)

def encode_cursor(last_id: int) -> str:
    return base64.urlsafe_b64encode(json.dumps({"after": last_id}).encode()).decode()

def decode_cursor(cursor: str) -> int:
    return json.loads(base64.urlsafe_b64decode(cursor))["after"]

def list_chats(limit: int = 4, cursor: str | None = None) -> dict:
    after = decode_cursor(cursor) if cursor else 0
    items = [c for c in CHATS if c["id"] > after][:limit]          # SQL: WHERE id > :after ORDER BY id LIMIT :limit
    has_more = bool(items) and items[-1]["id"] < CHATS[-1]["id"]
    return {"items": [c["id"] for c in items],
            "next_cursor": encode_cursor(items[-1]["id"]) if has_more else None}

page = list_chats()
while True:
    print(page["items"], "next:", page["next_cursor"])
    if not page["next_cursor"]:
        break
    page = list_chats(cursor=page["next_cursor"])
```

**Output:**
```
[1, 2, 3, 4] next: eyJhZnRlciI6IDR9
[5, 6, 7, 8] next: eyJhZnRlciI6IDh9
[9, 10] next: None
```

### 🧪 Khud karo (Mission)

- [ ] Token bucket ko FastAPI middleware me lagao (IP ki jagah `X-User-Id` header se user pehchano).
- [ ] `with_retries` me sirf `TransientError` retry ho; ek `PermanentError` class banao jo turant raise ho. Test karo.
- [ ] Idempotency ko `POST /jobs` endpoint me lagao: header `Idempotency-Key` na ho to 400 do.
- [ ] 🌶️ Token bucket ko Redis pe le jao (`redis.asyncio`), taaki 2 Uvicorn workers ek hi limit share karein. Race condition se bachne ke liye Lua script ya `INCR` + `EXPIRE` padho.

> 💡 **Pro tip:** Retry + idempotency hamesha jodi me aate hain. Retry bina idempotency = duplicate kaam. Idempotency bina retry = user frustrated. 🤝

✅ **Day 5 done?** → `python tracker/progress.py log L4-CH01 5 "rate limit, timeouts, retries, idempotency, pagination"` 🔥

---

## ⚖️ Responsible AI corner

- **Fair rate limits:** Free users ko itna kam mat karo ki service bekaar ho jaye, aur paid users ko unlimited mat do ki baaki starve hon. Limits documented aur transparent rakho (429 ke saath `Retry-After`).
- **Audit logs me PII:** `write_audit_log` me poora prompt likhna = phone number, Aadhaar, health info log me. India ke **DPDP Act 2023** aur GDPR dono "data minimisation" maangte hain: sirf zaroori cheez log karo, mask karo, retention period fix karo. (Detail: L4-CH09 aur L4-CH12.)
- **Streaming aur safety:** Stream me words turant user tak jaate hain, to output guardrail (L3-CH12) "poora jawab aane ke baad check" nahi kar sakta. Options: chhote chunks buffer karke check karo, ya high-risk use-cases me streaming band rakho.
- **Refusal ko respect karo:** `stop_reason == "refusal"` aaye to user ko saaf message do, chupke se prompt badal ke "jugaad" retry mat karo.

---

## 📝 Complete Revision Notes

**Core concepts (1-3 line definitions):**
- **Sync:** ek kaam khatam, tab agla. Wait ke time CPU khaali baitha.
- **Async:** wait (I/O) ke time doosre kaam chalao. Ek thread, cooperative switching. Concurrency hai, parallelism nahi.
- **I/O-bound vs CPU-bound:** network/disk wait wale kaam async se fast hote hain; heavy calculation ke liye multiprocessing/worker/GPU chahiye.
- **Coroutine:** `async def` function; call karne pe object milta hai, `await` se chalta hai.
- **Event loop:** scheduler jo ready coroutines ko chalata hai. `asyncio.run(main())`.
- **Task:** `asyncio.create_task()` se scheduled coroutine, background me chalti hai.
- **Semaphore:** ek saath max N coroutines; LLM rate limit ka respect.
- **ASGI / Uvicorn:** async Python web standard / server. FastAPI ASGI pe chalta hai.
- **`async def` vs `def` endpoint:** async = event loop pe; def = threadpool me. Async ke andar blocking call = poora server jam.
- **Lifespan:** app start/stop pe ek baar chalne wala code (client, DB pool).
- **SSE:** `text/event-stream`, server→client one-way; har message `event:`/`data:` + khaali line.
- **Perceived latency:** pehla token jaldi = app fast lagta hai, chahe total time same ho.
- **BackgroundTasks:** response ke baad same process me chhota kaam; restart pe lost.
- **Job queue:** broker (Redis) me job, alag worker process karta hai; 202 + job_id pattern.
- **At-least-once delivery:** job dobara aa sakta hai → job idempotent rakho; fail jobs → DLQ.
- **Rate limiting:** per user/IP limit, 429 + `Retry-After`. Token bucket = burst + smooth refill.
- **Timeout:** har external call pe; andar ka timeout bahar wale se chhota.
- **Exponential backoff + jitter:** wait double karte jao + random-pan; sirf temporary errors pe retry.
- **Idempotency key:** same key = kaam ek hi baar, saved response replay.
- **Cursor pagination:** "is ID ke baad N do"; offset se fast aur stable.

**Syntax cheat-sheet:**

```python
asyncio.run(main())                                  # loop start
await asyncio.gather(c1, c2, return_exceptions=True) # parallel wait
t = asyncio.create_task(coro)                        # background schedule
await asyncio.wait_for(coro, timeout=2)              # timeout → TimeoutError
async with asyncio.timeout(2): ...                   # 3.11+
await asyncio.to_thread(blocking_fn, arg)            # blocking ko thread me
sem = asyncio.Semaphore(5); async with sem: ...      # concurrency limit
client = anthropic.AsyncAnthropic(timeout=30.0, max_retries=2)
resp = await client.messages.create(model=MODEL, max_tokens=2000, messages=[...])
async with client.messages.stream(...) as s:
    async for text in s.text_stream: ...
    final = await s.get_final_message()
StreamingResponse(gen(), media_type="text/event-stream")
bg.add_task(fn, arg)                                 # BackgroundTasks
```

| Problem | Tool / Pattern | HTTP code |
|---|---|---|
| Bahut saari LLM calls ek saath | `asyncio.gather` + `Semaphore` | - |
| Lamba jawab, user bore | SSE streaming | 200 (stream) |
| 3 minute ka kaam | Job queue + worker | 202 Accepted |
| Kaam ka status | `GET /jobs/{id}` / webhook | 200 |
| Spam / abuse | Rate limiter (token bucket + Redis) | 429 + Retry-After |
| Atki hui call | Timeout | 504 Gateway Timeout |
| Temporary error | Retry + backoff + jitter | (429/5xx pe) |
| Double click / retry duplicate | Idempotency-Key | replayed response / 422 |
| Badi list | Cursor pagination | 200 + next_cursor |

**⚠️ Common galtiyan:**
- `async def` ke andar `time.sleep`, `requests.get`, sync `anthropic.Anthropic()` → poora server jam.
- Har request pe naya LLM client banana.
- SSE message ke baad khaali line (`\n\n`) bhoolna.
- Client disconnect check na karna → bina padhe tokens ka bill.
- Heavy kaam `BackgroundTasks` me daalna (restart = lost, retry nahi).
- 400/401 errors pe bhi retry karna; jitter na lagana.
- SDK ke retries ke upar apna retry loop → 3×3 = 9 attempts.
- Multiple servers me in-memory rate limiter (har server ka alag counter).
- Badi tables pe `OFFSET 100000` wali pagination.

**🔑 Yaad rakhne wali 5 baatein:**
1. Async = concurrency for I/O, parallelism nahi. Async ke andar kabhi blocking call nahi.
2. LLM jawab hamesha stream karo jahan user dekh raha hai; SSE sabse simple tareeka hai.
3. 30 second se lamba kaam → queue + worker + 202 + job_id.
4. Har external call: timeout + (sirf temporary errors pe) retry with backoff + jitter.
5. Retry ke saath idempotency, list ke saath pagination, public API ke saath rate limit: ye teen jodi hamesha.

---

## 🧠 Quiz Time

**Q1.** Output me total time kitna aayega (lagbhag)?
```python
async def f(): await asyncio.sleep(1)
async def main(): await asyncio.gather(f(), f(), f(), f())
```
<details><summary>Answer dekho 👀</summary>

~1 second. Chaaron ek saath wait karte hain. Agar `for` loop me ek-ek `await f()` karte to 4 second.
</details>

**Q2.** Semaphore(2) ke saath 5 calls, har call 1 second. Total time?
<details><summary>Answer dekho 👀</summary>

~3 second (2 + 2 + 1 = 3 rounds).
</details>

**Q3.** 🐛 Bug dhundho: FastAPI app 1 user pe fast hai, 20 users pe sab ek-ek karke jawab paate hain.
```python
@app.post("/ask")
async def ask(q: str):
    resp = requests.post(LLM_URL, json={"q": q}, timeout=30)
    return resp.json()
```
<details><summary>Answer dekho 👀</summary>

`async def` ke andar blocking `requests.post` event loop ko jam karta hai. Fix: `httpx.AsyncClient` + `await`, ya endpoint ko normal `def` bana do (FastAPI threadpool me chalayega).
</details>

**Q4.** SSE aur WebSocket me kya fark hai? LLM token streaming ke liye kaunsa aur kyun?
<details><summary>Answer dekho 👀</summary>

SSE one-way (server→client) plain HTTP pe hai; WebSocket two-way alag protocol. Token streaming one-way hai, isliye SSE simple, proxy-friendly aur kaafi hai. Voice/real-time two-way ke liye WebSocket.
</details>

**Q5.** User "Generate report" 2 baar dabata hai (network slow). Kaunsa pattern duplicate report rokega?
<details><summary>Answer dekho 👀</summary>

Idempotency key: client ek unique key bhejta hai, server same key pe dobara kaam nahi karta, saved response lauta deta hai.
</details>

**Q6.** FastAPI `BackgroundTasks` aur Celery me kab kya use karoge?
<details><summary>Answer dekho 👀</summary>

BackgroundTasks: chhota, non-critical kaam (log, email) same process me, response ke baad. Celery/RQ/arq: lamba, important kaam jo retry, alag worker scaling aur restart ke baad bhi survive chahiye.
</details>

**Q7.** Retry me "jitter" kyun lagate hain?
<details><summary>Answer dekho 👀</summary>

Taaki hazaron clients ek hi waqt pe retry karke server pe dobara hamla na karein (thundering herd). Random wait unhe time me phaila deta hai.
</details>

**Q8.** Offset pagination me user page 2 dekh raha tha, tab tak 3 naye items upar add ho gaye. Page 3 pe kya problem hogi? Fix?
<details><summary>Answer dekho 👀</summary>

Items shift ho gaye, to kuch items page 3 pe dobara dikhenge (duplicate) ya miss honge. Fix: cursor/keyset pagination (`WHERE id < :last_id ORDER BY id DESC LIMIT n`).
</details>

---

## 👾 Boss Fight: "Chai-GPT" Production-ready Streaming API

**Mission:** Ek FastAPI service banao jo Claude se streaming chat de, lambe summaries queue me kare, aur production safety belts ke saath aaye. Ye service agle 3 chapters (Docker, K8s, CI/CD) me deploy hogi, to dhyan se banao! 🏗️

**Steps:**
1. `projects/chai-gpt-api/` banao: `app/main.py`, `app/llm.py`, `app/jobs.py`, `requirements.txt`, `README.md`.
2. Lifespan me ek `AsyncAnthropic(timeout=..., max_retries=2)` client. Model `os.getenv("LLM_MODEL", "claude-opus-5-5")`. `FAKE_LLM=1` mode bhi rakho (tests aur CI ke liye, bina key).
3. `GET /health` → `{"status": "ok"}`.
4. `GET /chat/stream?q=...` → SSE (`token`, `done` with output tokens, `error` events), disconnect check.
5. `POST /jobs` (header `Idempotency-Key` required) → 202 + job_id; `GET /jobs/{id}` → status. In-process `asyncio.Queue` + 2 workers (lifespan me start).
6. `GET /chats?limit=&cursor=` → cursor pagination.
7. Rate-limit middleware (token bucket per `X-User-Id`), 429 + `Retry-After`.
8. `tests/test_api.py` (pytest + `TestClient`): health, stream ka `done` event, 429 aana, idempotency replay.

**Done ki pehchaan (acceptance criteria):**
- [ ] `FAKE_LLM=1 pytest` bina internet/key ke pass
- [ ] `curl -N` se words live aate dikhte hain
- [ ] Same `Idempotency-Key` do baar → ek hi job
- [ ] 6th fast request pe 429
- [ ] Koi bhi blocking call `async def` ke andar nahi
- [ ] README me architecture diagram (ASCII) + kaise chalayein

**🌶️ Bonus:** Queue ko Redis + arq (ya Celery) pe shift karo, aur rate limiter ko bhi Redis pe. `docker run redis` se test karo (Docker agle chapter me pakka seekhenge).

> Project ko `projects/chai-gpt-api/` me rakho, README likho, commit + push karo.

> 🌟 **Signature Project unlock:** Ye streaming API pattern **🤖 JARVIS (#1) v3** aur **📄 Chat With Your Documents (#2) v3** ka backend banega. [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Concurrency vs parallelism? | Concurrency = kai kaam progress me, ek waqt pe ek chal raha (switching). Parallelism = sach me ek saath, multiple cores pe. asyncio concurrency deta hai. |
| Python me GIL ke saath async kyun fayda deta hai? | I/O wait ke time GIL ki zaroorat nahi; event loop doosre coroutines chalata hai. CPU-bound kaam ke liye multiprocessing. |
| FastAPI `def` vs `async def` endpoint? | `def` threadpool me, `async def` event loop pe. Async ke andar blocking call poore server ko rok deta hai. |
| LLM response stream kaise karoge? | Provider stream (`AsyncAnthropic().messages.stream`) → async generator → `StreamingResponse` `text/event-stream`, SSE events, disconnect check, error/done events, proxy buffering off. |
| Rate limiting algorithms? | Fixed window, sliding window, token bucket, leaky bucket. Distributed setup me Redis pe atomic counters. LLM me tokens/min bhi limit karo. |
| Retry kab nahi karna chahiye? | Permanent errors (400, 401, 403, 404, validation) pe. Non-idempotent operation pe bina idempotency key ke. |
| Idempotency key kaise implement karoge? | Client UUID header; server key → (body hash, response) Redis me TTL ke saath; same key same body = replay; same key alag body = 409/422; concurrent same key ke liye lock. |
| Offset vs cursor pagination? | Offset simple lekin bade offset pe slow aur data badle to duplicates. Cursor (keyset) index use karta hai, stable, lekin random page jump nahi. |

### 🏛️ System Design: "10,000 concurrent users ke liye streaming chat API design karo"

**Walkthrough (interview me aise bolo):**
1. **Requirements:** streaming jawab, p95 time-to-first-token < 2s, chat history, per-user limits, 10k concurrent connections.
2. **API layer:** Load balancer (SSE ke liye idle timeout badhao, buffering off) → stateless FastAPI/Uvicorn pods (async, har pod hazaron open connections handle kar sakta hai kyunki zyada time wait hai, CPU nahi).
3. **LLM gateway:** ek shared module/service jo LLM client, timeouts, retries, Semaphore (provider rate limit ka hissa per pod), model routing aur cost logging rakhe.
4. **State:** chat history Postgres me (cursor pagination), rate limit + idempotency + sessions Redis me.
5. **Lambe kaam:** document upload/summarize → queue (Redis/SQS) → workers (alag autoscale) → status endpoint/webhook.
6. **Resilience:** provider 429/5xx pe backoff; fallback model; circuit breaker (lagatar fail ho to thodi der calls band karke friendly error).
7. **Observability:** har request ka trace id, TTFT, tokens, cost (L4-CH06).
8. **Scale math:** 10k concurrent × har ek ~10s stream = ~1,000 naye requests/sec. Provider limits (RPM/TPM) check karo; yahi asli bottleneck hota hai, server nahi.

---

## 🌍 Real Duniya me

- **Bank ka GenAI assistant (GCC, Bengaluru/Hyderabad):** FastAPI async pods + SSE streaming, Redis rate limiter per employee, aur "statement analysis" jaise lambe kaam Celery workers pe. Har call pe idempotency + audit log (masked).
- **E-commerce (Flipkart/Meesho type) product description generator:** lakhs SKUs ka kaam queue + workers + batch API se raat me; din me sellers ke liye live streaming editor.
- **IT services (TCS/Infosys/Wipro) ke client projects:** "LLM gateway" pattern: ek internal API jo saari teams ke LLM calls ko rate-limit, log aur route karta hai.

```
Browser ──SSE──► Load Balancer ──► FastAPI pods (async) ──► LLM gateway ──► Claude API
                                     │        │
                                     │        └─► Redis (rate limit, idempotency)
                                     └─► Queue (Redis/SQS) ──► Workers ──► Postgres / Vector DB
```

---

## 📚 Free Resources

- **Python docs: asyncio** — https://docs.python.org/3/library/asyncio.html
- **FastAPI docs: Concurrency and async/await, Background Tasks, Custom Response (StreamingResponse)** — https://fastapi.tiangolo.com/
- **MDN: Using server-sent events** — https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events
- **Anthropic docs: Streaming Messages** — https://platform.claude.com/docs (search "streaming")
- **Celery docs ("First steps with Celery")**, **RQ docs**, **arq docs**: official sites search karein
- **"Exponential Backoff And Jitter" (AWS Architecture Blog)**: search karein
- **Stripe docs: Idempotent requests** (idempotency ka best real-world explanation): search karein

---

## ✅ Chapter Checklist

- [ ] Sync vs async, I/O-bound vs CPU-bound samajh gaya
- [ ] `async/await`, `gather`, `create_task`, `wait_for`, `Semaphore` chala liye
- [ ] Async FastAPI + `AsyncAnthropic` + lifespan
- [ ] SSE streaming with `StreamingResponse` + Python client
- [ ] BackgroundTasks vs job queues (Celery/RQ/arq) ka fark
- [ ] Token bucket rate limiter + middleware
- [ ] Timeouts, retries with backoff + jitter
- [ ] Idempotency keys aur cursor pagination
- [ ] Revision notes padh liye, Quiz 8/8
- [ ] Boss Fight "Chai-GPT API" GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  ⚡ ASYNC AVENGER  UNLOCKED!  🎉
   +200 XP  ·  Chapter L4-CH01 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L4-CH01
git add . && git commit -m "Complete L4-CH01: Async FastAPI, streaming, queues" && git push
```

## ⏭️ Agle Chapter me...

Tumhara Chai-GPT API tumhare laptop pe mast chal raha hai. Lekin dost ke laptop pe? "Bhai, mere yahan `ModuleNotFoundError` aa raha hai!" 😩 Agle chapter me hum app ko ek **tiffin box** me pack karenge jo har machine pe same chale: **Docker**. 🐳

👉 [L4-CH02: Docker](ch02-docker.md)

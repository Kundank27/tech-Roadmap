# 🦙 L2-CH11: LLM andar se kaise kaam karta hai

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🦙 LLM Whisperer · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Samjha paoge ki LLM "next token predictor" kaise banta hai (pretraining + scaling laws), base model "assistant" kaise banta hai (SFT, RLHF, DPO, RLAIF), reasoning models kya hain, decoding (greedy, temperature, top-k, top-p) NumPy me khud implement karoge, context window aur knowledge cutoff ka budget bana paoge, hallucination ki wajah aur ilaaj bata paoge, open vs closed models compare kar paoge, aur kisi bhi LLM feature ka monthly cost calculate kar paoge.
> 📌 **Pehle ye aana chahiye:** [L2-CH10: Transformers aur Attention](ch10-transformers-aur-attention.md), [L2-CH09: Tokens aur Embeddings](ch09-tokens-aur-embeddings.md), [L1-CH17: Pehla AI Chatbot](../01-level-1-foundation/ch17-pehla-ai-chatbot.md)

---

## 🎬 Kahani: Raju, jo poori library ratt gaya 📚🧠

Socho ek ladka hai, **Raju**. Raju ne 10 saal tak duniya ki har kitaab, har website, har Wikipedia page, har GitHub code padha. Lekin Raju ne sirf **ek game** khela: "agla word kya aayega?" Har line padhte waqt woh agla word guess karta, galat hota to khud ko sudhaarta. Arabon baar. 📖

10 saal baad Raju ek **zabardast autocomplete** ban gaya. "Mumbai ki baarish me..." bolo to turant "...garam chai aur pakode" bol deta hai. Lekin problem: Raju se sawal poocho "Chai kaise banaayein?" to woh jawab dene ki jagah **aur sawal** likhne lagta hai ("Coffee kaise banaayein? Lassi kaise...?"), kyunki internet pe sawalon ki lists bahut thi! 😅

Phir ek **coaching institute** ne Raju ko training di: "Jab koi sawal pooche, to aise jawab do" (hazaaron achhe Q&A examples). Phir ek **senior** roz Raju ke do jawab dekhta aur bolta "ye wala behtar hai 👍, ye wala nahi 👎". Dheere-dheere Raju ek **tameezdaar, helpful assistant** ban gaya.

Bas! Yahi hai **ChatGPT, Claude, Gemini** ki kahani:
1. **Pretraining** = library ratna (next token prediction) 📚
2. **Instruction tuning (SFT)** = coaching ke Q&A examples 🎓
3. **RLHF / RLAIF** = senior ka 👍/👎 feedback 🧑‍🏫

Aur haan, Raju kabhi-kabhi itne confidence se **galat** bolta hai ki sach lagta hai. 🤥 Kyun? Aur jawab har baar thoda alag kyun aata hai? Is chapter me Raju ka dimaag kholte hain! 🔍

---

## 📅 Day 1: Pretraining: "Agla token kya hai?" ka game 📚

### 📖 Samjho

**LLM (Large Language Model)** = ek bahut bada Transformer (L2-CH10) jo ek hi kaam karta hai: **diye gaye tokens ke baad agle token ki probability nikalna.**

```
Input:  "Mumbai ki baarish me sabse achha lagta hai"
Output: chai 50% | pakode 30% | bhutta 15% | traffic 4% | ...
```

Phir ek token chuna, input me joda, aur dobara. Ek-ek token karke poora jawab banta hai (**autoregressive generation**). Isliye Claude ka jawab streaming me "type hota hua" dikhta hai. ⌨️

**Pretraining kaise hoti hai:**
- **Data:** internet text, books, code, papers: **trillions of tokens**. (Meta ne Llama 3 ko 15 trillion se zyada tokens pe train kiya tha.) Cleaning, deduplication, quality filtering bahut bada kaam hai.
- **Objective:** har position pe "asli agla token" ki probability badhao. Loss = **cross-entropy** = `-log P(asli agla token)` (L2-CH04 wala!). Perfect guess → loss 0.
- **Self-supervised:** labels khud text se aate hain (agla word hi label hai), koi insaan label nahi karta. Isliye itna data use ho paata hai. 🎯
- **Result:** **base model** (foundation model). Grammar, facts, coding, reasoning ke patterns sab "agla token guess karne" ke side-effect me seekh liye!

**Perplexity** = `exp(loss)`. Matlab model average kitne options me "confused" hai. Perplexity 1 = hamesha sure, perplexity 50 = jaise 50 options me se andaza. Kam = behtar. 📉

**Scaling laws** 📈 (Kaplan et al. 2020, Chinchilla/Hoffmann et al. 2022):
- Loss predictable tareeke se ghatta hai jab teen cheezein badhao: **parameters (N)**, **data tokens (D)**, **compute (C)**.
- Training compute ka rule of thumb: **C ≈ 6 × N × D** FLOPs.
- **Chinchilla rule:** fixed compute ke liye, ~**20 tokens per parameter** "compute-optimal" hai. Usse pehle ke models (jaise GPT-3, 175B params, ~300B tokens) **undertrained** the.
- Aaj ke models aksar is ratio se **kahin zyada** tokens pe train hote hain (chhota model, zyada data), kyunki chhota model **serve karna (inference) sasta** hai. 💸

**Emergent abilities:** scale badhne pe kuch skills (multi-step arithmetic, code, translation) "achanak" achhi dikhne lagti hain. (Researchers me bahas hai ki ye sach me achanak hai ya measurement ka asar.)

### 💻 Code karo

Ek **tiny language model** (bigram: sirf pichla 1 word dekhta hai). Asli LLM bhi yahi karta hai, bas pichle **lakhon tokens** dekh ke, aur counting ki jagah Transformer se:

```python
import math
from collections import Counter, defaultdict

corpus = """
chai garam hai . chai meethi hai . chai ke saath pakode garam hai .
baarish me chai achhi lagti hai . baarish me pakode achhe lagte hai .
"""
words = corpus.split()
counts = defaultdict(Counter)                 # counts["chai"]["garam"] = kitni baar "chai" ke baad "garam"
for a, b in zip(words, words[1:]):
    counts[a][b] += 1


def next_probs(word):
    c = counts[word]
    total = sum(c.values())
    return {w: round(n / total, 2) for w, n in c.most_common()}


print("chai    →", next_probs("chai"))
print("baarish →", next_probs("baarish"))


def generate(start, n=6):
    out = [start]
    for _ in range(n):
        c = counts[out[-1]]
        if not c:
            break
        out.append(c.most_common(1)[0][0])    # greedy: sabse probable agla word
    return " ".join(out)


print("Generate:", generate("baarish"))

# Pretraining ka loss: har position pe -log P(asli agla word)
nll = [-math.log(counts[a][b] / sum(counts[a].values())) for a, b in zip(words, words[1:])]
loss = sum(nll) / len(nll)
print(f"Avg loss = {loss:.3f} | perplexity = {math.exp(loss):.2f}")
```

**Output:**
```
chai    → {'garam': 0.25, 'meethi': 0.25, 'ke': 0.25, 'achhi': 0.25}
baarish → {'me': 1.0}
Generate: baarish me chai garam hai . chai
Avg loss = 0.396 | perplexity = 1.49
```

Dekho:
- "chai" ke baad 4 options barabar (25% each). Model **confused**, kyunki sirf 1 word ka context hai. Agar "baarish me chai" poora dekhta, to "achhi" pe sure hota. **Isliye bade context aur attention (L2-CH10) zaroori hain!**
- Generate ne grammar-sahi lekin thoda repetitive text banaya. Greedy decoding ki ye khaasiyat Day 3 me samjhenge.

Ab scaling ka andaza (compute kitna lagta hai):

```python
def train_flops(params, tokens):
    return 6 * params * tokens                # rule of thumb: C ≈ 6 · N · D


for name, N in [("1B", 1e9), ("7B", 7e9), ("70B", 70e9)]:
    D = 20 * N                                # Chinchilla rule of thumb: ~20 tokens per parameter
    C = train_flops(N, D)
    gpu_days = C / (300e12 * 86400)           # maana ek GPU ~300 TFLOP/s effective deta hai (illustrative)
    print(f"{name:>4}: tokens={D:.1e} | FLOPs={C:.1e} | ~{gpu_days:,.0f} GPU-days")
```

**Output:**
```
  1B: tokens=2.0e+10 | FLOPs=1.2e+20 | ~5 GPU-days
  7B: tokens=1.4e+11 | FLOPs=5.9e+21 | ~227 GPU-days
 70B: tokens=1.4e+12 | FLOPs=5.9e+23 | ~22,685 GPU-days
```

70B model = ~22,000 GPU-days = 1,000 GPUs pe ~3 hafte, aur ye sirf Chinchilla-optimal data pe! Frontier models isse kai guna zyada. Isliye pretraining sirf badi companies karti hain, aur **tum aur hum fine-tuning (L3-CH09) aur prompting/RAG karte hain.** 💰

### 🧪 Khud karo (Mission)

- [ ] Corpus me 5 aur Hinglish lines jodo ("chai ke saath biscuit ..."). `next_probs("chai")` kaise badla?
- [ ] **Trigram** model banao: `counts[(w1, w2)][w3]`. "baarish me" ke baad kya aata hai? Loss/perplexity kam hua?
- [ ] Chinchilla rule se: agar tumhare paas 1e22 FLOPs hain, to `N` aur `D` kitne hone chahiye? (Hint: `C = 6 × N × 20N`)
- [ ] 🌶️ L2-CH06 ke PyTorch se ek character-level bigram model train karo: `nn.Embedding(vocab, vocab)` + `CrossEntropyLoss`, aur counting wale model se loss compare karo (Karpathy ki "makemore" video yahi karti hai!)

> 💡 **Pro tip:** Interview me "LLM kaise kaam karta hai?" ka best opening: "*At its core, an LLM is trained on one objective: predict the next token. Everything else, instruction following, chat, reasoning, comes from post-training and scale.*" Ek line me poori picture! 🎤

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH11 1 "pretraining, next-token loss, perplexity, scaling laws"` 🔥

---

## 📅 Day 2: Base model se Assistant tak: SFT, RLHF, RLAIF, Reasoning 🎓

### 📖 Samjho

**Base model ki problem:** woh "document continue" karta hai, sawal ka jawab nahi deta. "France ki capital kya hai?" → shayad "Germany ki capital kya hai? Italy ki...?" (quiz list ki tarah!). Use **assistant** banane ke liye **post-training** hoti hai:

**Step 1: SFT (Supervised Fine-Tuning) / Instruction Tuning** 🎓
- Hazaaron-laakhon **(instruction, achha jawab)** pairs, aksar insaanon ke likhe.
- Same next-token loss, bas ab data "conversation" format me.
- **Chat template:** messages (system/user/assistant) ko special tokens ke saath ek string me badla jaata hai. Model seekhta hai ki `<assistant>` token ke baad jawab likhna hai, aur `<end>` pe rukna hai.

**Step 2: Preference tuning (RLHF)** 🧑‍🏫 (OpenAI ka InstructGPT paper, 2022, ne ye recipe popular ki)
1. Model ek prompt ke **2+ jawab** banata hai.
2. Insaan batata hai **kaunsa behtar** hai (👍/👎, ranking).
3. In comparisons se ek **reward model** train hota hai jo kisi bhi jawab ko score de.
4. LLM ko **reinforcement learning** (jaise PPO) se optimize karte hain taaki reward zyada aaye, lekin original model se bahut door na jaaye (KL penalty, warna model reward ko "hack" karne lagta hai).

**DPO (Direct Preference Optimization, 2023):** reward model aur RL ke bina, seedha preference pairs (chosen vs rejected) pe ek simple loss. Sasta aur stable, isliye open-source fine-tuning me bahut popular (L3-CH09).

**RLAIF / Constitutional AI** 📜 (Anthropic, 2022): har comparison insaan se karwana mehenga hai. Isliye ek **likhe hue principles ki list ("constitution")** di jaati hai aur **AI khud** jawabon ko critique/compare karta hai. AI feedback se RL = **RLAIF**. Claude ki training me ye idea important raha hai.

**Step 3 (naya): Reasoning models** 🤔
- Model ko jawab se pehle **"sochne" (thinking tokens)** ki training: RL with **verifiable rewards** (math ka answer sahi? code ke tests pass?).
- Examples: OpenAI o1 (2024), DeepSeek-R1 (2025, open weights), Claude ke adaptive thinking wale models.
- **Test-time compute:** zyada sochne do → mushkil problems pe behtar. Lekin **zyada tokens = zyada cost aur latency.**
- Claude pe ye `effort` setting se control hota hai (`low` → `max`). Day 3 me dekhenge.

| Stage | Data | Kya seekhta hai | Analogy |
|---|---|---|---|
| Pretraining | Trillions of tokens (internet, books, code) | Bhasha, facts, patterns | Library ratna 📚 |
| SFT | Instruction → jawab pairs | Format, helpfulness | Coaching ke model answers 🎓 |
| RLHF / DPO | Preference pairs (A > B) | Kaunsa jawab insaan pasand karte | Senior ka 👍/👎 🧑‍🏫 |
| RLAIF / Constitution | AI critiques by principles | Harmless + helpful, scale pe | Rulebook se khud check 📜 |
| Reasoning RL | Verifiable problems (math/code) | Step-by-step sochna | Rough page pe solve karna ✍️ |

### 💻 Code karo

Chat template (illustrative format; asli tokens har model family ke alag hote hain) aur reward model ka math:

```python
import math


def apply_chat_template(messages):
    """Illustrative format. Har model family ka apna template aur special tokens hote hain."""
    parts = [f"<|{m['role']}|>\n{m['content']}<|end|>" for m in messages]
    parts.append("<|assistant|>\n")           # model yahan se aage likhna shuru karega
    return "\n".join(parts)


msgs = [
    {"role": "system", "content": "Tum ek helpful assistant ho."},
    {"role": "user", "content": "Chai me adrak kab daalein?"},
]
print(apply_chat_template(msgs))
print("-" * 40)


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


# Reward model ne 3 jawabon ko score diya
r = {"A (sahi + polite)": 2.1, "B (gol-mol)": 0.4, "C (rude)": -1.5}
names = list(r)
for i in range(len(names)):
    for j in range(i + 1, len(names)):
        a, b = names[i], names[j]
        print(f"P({a} > {b}) = {sigmoid(r[a] - r[b]):.3f}")

# Human ne bola A > B. Reward model ka training loss:
loss = -math.log(sigmoid(r[names[0]] - r[names[1]]))
print(f"Reward-model loss (A chosen, B rejected) = {loss:.4f}")
```

**Output:**
```
<|system|>
Tum ek helpful assistant ho.<|end|>
<|user|>
Chai me adrak kab daalein?<|end|>
<|assistant|>

----------------------------------------
P(A (sahi + polite) > B (gol-mol)) = 0.846
P(A (sahi + polite) > C (rude)) = 0.973
P(B (gol-mol) > C (rude)) = 0.870
Reward-model loss (A chosen, B rejected) = 0.1678
```

- **Chat template:** API me tum `messages=[...]` list bhejte ho (L1-CH17); server pe woh aise hi ek lambi string banti hai. Isliye "system prompt" bhi bas tokens hain, koi jaadu nahi. Open models (L3-CH08) me template **galat** lagaya to model ajeeb jawab dega! ⚠️
- **Reward model:** `P(A > B) = sigmoid(r_A − r_B)` (Bradley-Terry model). Score ka **farak** matter karta hai. Training loss `−log sigmoid(r_chosen − r_rejected)`: insaan ki pasand wale ko zyada score do. DPO ka loss bhi isi shape ka hai! 🧠

**Claude ke "thinking" ko dekhna** (reasoning model in action; API key chahiye, syntax docs se verify karein):

```python
import os
import anthropic

client = anthropic.Anthropic()                 # pehle `ant auth login`, ya ANTHROPIC_API_KEY set karo
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")

resp = client.messages.create(
    model=MODEL,
    max_tokens=16000,
    thinking={"type": "adaptive", "display": "summarized"},   # thinking ka summary bhi lautao
    output_config={"effort": "high"},
    messages=[{"role": "user", "content": "Ek train 60 km/h se 2.5 ghante chali, phir 80 km/h se 1.5 ghante. Average speed?"}],
)
if resp.stop_reason == "end_turn":
    for b in resp.content:
        if b.type == "thinking":
            print("🤔 THINKING (summary):", b.thinking[:300], "...")
        elif b.type == "text":
            print("💬 ANSWER:", b.text)
else:
    print("stop_reason:", resp.stop_reason)
```

Thinking tokens **output tokens ki tarah bill hote hain**. Mushkil sawal pe kamaal, "hello" pe paisa barbaad. Isliye `effort` sochke chuno. ⚖️ (Sahi jawab: (150 + 120) / 4 = **67.5 km/h**, average of speeds 70 nahi!)

### 🧪 Khud karo (Mission)

- [ ] `apply_chat_template` me multi-turn (user → assistant → user) conversation daalo aur output dekho
- [ ] Reward scores aise badlo ki `P(A > B) = 0.5` ho jaaye. Iska matlab kya hai?
- [ ] Hugging Face pe kisi open model (jaise Qwen ya Llama instruct) ke model card me "chat template" dhundho. Uske special tokens kya hain? (Search karein: "<model name> chat template")
- [ ] 🌶️ Do pages me likho: InstructGPT ki 3-step recipe (SFT → RM → PPO) aur DPO kaise step 2-3 ko ek me jod deta hai. Paper ka abstract padh ke (search karein: "Training language models to follow instructions with human feedback" aur "Direct Preference Optimization")

> 💡 **Fun fact:** Post-training ke baad model ki **personality, tone, refusals, formatting** (bullet points ka pyaar! 😄) sab aati hai. Do models same pretraining data pe bhi bilkul alag "feel" kar sakte hain, sab post-training ka kamaal.

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH11 2 "SFT, chat template, RLHF reward model, DPO, RLAIF, reasoning"` 🔥

---

## 📅 Day 3: Decoding: greedy, temperature, top-k, top-p 🎲

### 📖 Samjho

Model har step pe **logits** deta hai (har vocab token ka ek score, ~100k+ tokens). Ab **agla token kaise chunein?** Ye **decoding strategy** hai:

**1. Greedy** 🎯: hamesha sabse bada logit. Deterministic, lekin boring aur kabhi **repetition loops** ("hai . chai garam hai . chai garam...", Day 1 yaad hai?).

**2. Sampling with temperature** 🌡️: `softmax(logits / T)` se random chuno.
- **T < 1** (jaise 0.2): distribution **tez/peaky**, top token pe zyada bharosa → focused, predictable.
- **T = 1**: model ki original probabilities.
- **T > 1** (jaise 2.0): distribution **flat** → creative, random, kabhi bakwaas. 🤪
- **T → 0** ≈ greedy.

**3. Top-k** 🔝: sirf top **k** tokens me se sample karo (baaki ki probability 0, phir renormalize). Long tail ke ajeeb tokens kat jaate hain. Problem: k fixed hai; kabhi model sure hai (1-2 options kaafi), kabhi confused (50 options sahi).

**4. Top-p (nucleus sampling)** 🎯: sabse chhota token set jiska **total probability ≥ p** (jaise 0.9). Model sure ho to set chhota, confused ho to bada. **Adaptive!** Aaj ka common default.

**Baaki knobs:** `max_tokens` (kitna lamba), **stop sequences** (kahan rukna), repetition/frequency penalty, seed (reproducibility; GPU pe bhi 100% guarantee nahi).

⚠️ **Claude pe important:** current Claude models `temperature` / `top_p` / `top_k` **accept nahi karte** (400 error aata hai, L1-CH17 me dekha). Wahan control alag hai:
- **`output_config={"effort": "low" | "medium" | "high" | "xhigh" | "max"}`**: model kitna sochega aur kitne tokens kharchega (depth vs speed vs cost).
- Consistent output chahiye? Sampling knobs ki jagah: **saaf instructions**, **examples** (L2-CH12), **structured outputs/JSON schema** (L2-CH13), aur **evaluation** (L3-CH11).
- Temperature/top-p ka concept phir bhi zaroori hai: **open-source models** (Hugging Face, vLLM, Ollama; L3-CH08) aur kai doosre providers me ye knobs milte hain, aur interviews me poochhe jaate hain! 🎤

### 💻 Code karo

Sab strategies NumPy me (logits: "Mumbai ki baarish me sabse achha lagta hai ___"):

```python
import numpy as np

tokens = ["chai", "pakode", "bhutta", "traffic", "office"]
logits = np.array([3.0, 2.5, 1.8, 0.5, -1.0])   # "Mumbai ki baarish me sabse achha lagta hai ___"


def softmax(x, T=1.0):
    z = x / T
    z = z - z.max()                              # stability trick (L2-CH10)
    e = np.exp(z)
    return e / e.sum()


for T in [0.2, 0.5, 1.0, 2.0]:
    p = softmax(logits, T)
    print(f"T={T}: " + "  ".join(f"{t}={pi:.2f}" for t, pi in zip(tokens, p)))

print("Greedy pick:", tokens[int(np.argmax(logits))])


def top_k_filter(p, k):
    keep = np.argsort(p)[::-1][:k]               # sabse bade k
    q = np.zeros_like(p)
    q[keep] = p[keep]
    return q / q.sum()                           # renormalize


def top_p_filter(p, top_p):
    order = np.argsort(p)[::-1]
    cum = np.cumsum(p[order])
    n_keep = int(np.searchsorted(cum, top_p)) + 1   # chhota set jiska total >= top_p
    keep = order[:n_keep]
    q = np.zeros_like(p)
    q[keep] = p[keep]
    return q / q.sum()


p = softmax(logits, 1.0)
print("top-k=2  :", dict(zip(tokens, top_k_filter(p, 2).round(2).tolist())))
print("top-p=0.9:", dict(zip(tokens, top_p_filter(p, 0.9).round(2).tolist())))

rng = np.random.default_rng(42)
for T in [0.2, 1.5]:
    draws = rng.choice(len(tokens), size=1000, p=softmax(logits, T))
    counts = np.bincount(draws, minlength=len(tokens))
    print(f"T={T} → 1000 samples:", dict(zip(tokens, counts.tolist())))
```

**Output:**
```
T=0.2: chai=0.92  pakode=0.08  bhutta=0.00  traffic=0.00  office=0.00
T=0.5: chai=0.68  pakode=0.25  bhutta=0.06  traffic=0.00  office=0.00
T=1.0: chai=0.50  pakode=0.30  bhutta=0.15  traffic=0.04  office=0.01
T=2.0: chai=0.36  pakode=0.28  bhutta=0.20  traffic=0.10  office=0.05
Greedy pick: chai
top-k=2  : {'chai': 0.62, 'pakode': 0.38, 'bhutta': 0.0, 'traffic': 0.0, 'office': 0.0}
top-p=0.9: {'chai': 0.52, 'pakode': 0.32, 'bhutta': 0.16, 'traffic': 0.0, 'office': 0.0}
T=0.2 → 1000 samples: {'chai': 925, 'pakode': 73, 'bhutta': 2, 'traffic': 0, 'office': 0}
T=1.5 → 1000 samples: {'chai': 405, 'pakode': 286, 'bhutta': 194, 'traffic': 79, 'office': 36}
```

Padho isko dhyan se:
- **T = 0.2:** 92% chai. Har baar lagbhag same jawab. 🎯
- **T = 2.0:** "office" ko bhi 5%! Mumbai ki baarish me office achha lagta hai? 😂 High temperature = creative + risky.
- **Top-p = 0.9:** chai (0.50) + pakode (0.30) + bhutta (0.15) = 0.95 ≥ 0.9, to 3 tokens rakhe; "traffic" aur "office" kat gaye. ✂️
- **Sampling:** T = 1.5 pe 1000 me se 36 baar "office"! Lambe jawab me har token pe ye risk jud-jud ke bada ho jaata hai.

**Kab kya?** (open models / jahan knobs milein)

| Use case | Setting (typical) |
|---|---|
| Code, SQL, data extraction, classification | Greedy / low T (0-0.3) |
| Chatbot, Q&A | T ≈ 0.5-0.8, top-p 0.9 |
| Kahani, brainstorming, marketing copy | T ≈ 0.9-1.2, top-p 0.95 |

**Hugging Face me ye knobs** (open model `gpt2`; pehli baar download hoga; ⚠️ API badal sakti hai, docs verify karein):

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

tok = AutoTokenizer.from_pretrained("gpt2")
model = AutoModelForCausalLM.from_pretrained("gpt2")
inputs = tok("The best thing about the monsoon in Mumbai is", return_tensors="pt")
out = model.generate(**inputs, max_new_tokens=25, do_sample=True,
                     temperature=0.8, top_k=50, top_p=0.9)
print(tok.decode(out[0], skip_special_tokens=True))
```

**Claude pe control** `effort` se (temperature nahi!):

```python
resp = client.messages.create(
    model=MODEL,
    max_tokens=16000,
    output_config={"effort": "low"},           # simple kaam: tez aur sasta
    messages=[{"role": "user", "content": "Ek line me batao: UPI kya hai?"}],
)
```

### 🐛 Bug dhundho

```python
def top_k_filter(p, k):
    keep = np.argsort(p)[:k]
    q = np.zeros_like(p)
    q[keep] = p[keep]
    return q / q.sum()
```

Ye "top-k" ki jagah **bottom-k** rakh raha hai! `np.argsort` **ascending** order deta hai (sabse chhote pehle). Fix: `np.argsort(p)[::-1][:k]`. Is bug se model "office" aur "traffic" hi bolta. 😅

### 🧪 Khud karo (Mission)

- [ ] `top_p_filter(p, 0.5)` aur `top_p_filter(p, 0.99)` chalao. Kitne tokens bache?
- [ ] Temperature `T=0.01` pe softmax chalao. Greedy se kya rishta hai? `T=100` pe?
- [ ] Ek `sample(logits, T, top_k=None, top_p=None, rng=...)` function banao jo teeno ko combine kare (order: temperature → top-k → top-p → sample)
- [ ] 🌶️ Day 1 ke bigram model me greedy ki jagah sampling (T = 0.8) lagao aur 5 alag sentences generate karo. Repetition kam hui?

> 💡 **Pro tip:** Production me "same input → hamesha same output" ki guarantee kisi bhi LLM se mat maano (low temperature pe bhi nahi; GPU math aur batching se farak aa sakta hai). Tests me exact string match ki jagah **structure aur meaning check** karo (JSON schema, keywords, LLM-as-judge; L3-CH11). ✅

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH11 3 "greedy, temperature, top-k, top-p, effort on Claude"` 🔥

---

## 📅 Day 4: Context window, knowledge cutoff, hallucination, open vs closed, cost 💸

### 📖 Samjho

**1. Context window** 🪟 = ek request me model kitne tokens "dekh" sakta hai: **system + poori history + documents + output**, sab milake.
- Purane models: 2k-8k tokens. Aaj ke bade models: lakhon tokens (Claude ke current models me 1M tokens tak; exact number har model ke docs me check karo).
- Window bada ≠ sab perfectly yaad. **"Lost in the middle"** (Liu et al., 2023): lambe context ke **beech** ki info aksar miss hoti hai; shuru aur end ki behtar. 
- Zyada tokens = zyada **cost + latency**. Isliye bada window hone pe bhi **sirf relevant chunks** bhejna (RAG, L2-CH16) smart hai.
- Chatbot me history badhti jaati hai → purane messages **trim** ya **summarize** karo.

**2. Knowledge cutoff** 📅 = training data ki aakhri date. Uske baad ki duniya model ko nahi pata (naya IPL winner, naya RBI rule, tumhari company ki kal ki policy).
- Ilaaj: **RAG** (documents de do), **tools / web search** (L3-CH05), system prompt me aaj ki date.
- Model ki cutoff uske docs/model card me hoti hai. "Tumhari cutoff kya hai?" model se poochhna reliable nahi!

**3. Hallucination** 🤥 = model confidently **galat ya mangadhant** baat bolta hai (fake facts, fake citations, fake API functions).
- **Kyun hota hai?**
  - Training objective "**plausible** agla token" hai, "**sach**" nahi. Fluent jhooth bhi high-probability ho sakta hai.
  - Rare facts (long tail) training me kam dikhe, to model "pattern se" bharta hai.
  - Training/eval me aksar guess karna "pata nahi" bolne se zyada reward paata hai.
  - Cutoff ke baad ka sawal, ya sawal hi galat premise pe ("Mars pe hue World Cup ka winner?").
- **Types:** factual galti, fake citation/URL, **context se bahar** jawab (diye document me nahi tha), instruction ignore.
- **Ilaaj (layers me):**
  1. **Grounding / RAG:** "Sirf diye context se jawab do" + context do.
  2. **"Pata nahi" ki permission:** system prompt me saaf likho.
  3. **Citations:** har claim ke saath source (Claude PDF citations, L2-CH16).
  4. **Tools:** calculation ke liye calculator, live data ke liye API.
  5. **Verification:** doosra check (rules, LLM-as-judge, human review), aur **eval set** (L3-CH11).

**4. Closed vs Open models** 🔐🔓

| | Closed (API) | Open weights |
|---|---|---|
| Examples | Claude, GPT, Gemini | Llama, Mistral, Qwen, Gemma, DeepSeek |
| Access | API (pay per token) | Weights download, khud chalao (ya hosted) |
| Quality | Aam taur pe frontier (sabse aage) | Tezi se close aa rahe hain |
| Data privacy | Provider ki policy pe bharosa (enterprise terms, region) | Data tumhare server se bahar nahi |
| Cost | Per token, koi GPU nahi chahiye | GPU/infra ka kharcha, high volume pe sasta pad sakta hai |
| Customization | Prompting, kuch fine-tuning options | Poora fine-tuning, quantization (L3-CH08/09) |
| Ops | Provider sambhalta hai | Serving, scaling, updates tumhare zimme (L4-CH05) |

"Open weights" ≠ hamesha "open source": **license** padho (commercial use allowed? user limits?). ⚖️

**5. Cost per token** 💰
- Billing **input tokens** aur **output tokens** pe alag rate se, aam taur pe "**$ per 1 million tokens**".
- **Output tokens mehenge** (yahan wale example rates me 5x), kyunki har output token ek-ek karke generate hota hai.
- **Thinking tokens** output ki tarah bill hote hain.
- Har call me **poori history** dobara input jaati hai → lambi chat = har turn mehengi.
- Bachat ke tareeke: chhota/sasta model jahan chale, **prompt caching**, **batch API** (~50% sasta), context trim, `effort` kam, output chhota (L2-CH13, L4-CH05).

### 💻 Code karo

**Context budget planner** (chhote 8k window wale model ka example):

```python
def plan_context(window, system, history, docs, max_output):
    used = system + sum(history) + docs + max_output
    print(f"Chahiye {used:,} tokens, window {window:,} → {'✅ fit' if used <= window else '❌ overflow'}")
    return used <= window


def trim_history(history, budget):
    """Newest messages rakho, purane hatao, jab tak budget me na aa jaye."""
    kept = []
    for t in reversed(history):
        if sum(kept) + t > budget:
            break
        kept.insert(0, t)
    return kept


window, system, docs, max_output = 8_000, 500, 2_500, 1_000
history = [1_200, 900, 1_500, 2_000, 1_100]      # har purane message ke tokens (oldest → newest)

if not plan_context(window, system, history, docs, max_output):
    budget = window - system - docs - max_output
    history = trim_history(history, budget)
    print(f"History budget {budget:,} → rakhe gaye messages: {history}")
    plan_context(window, system, history, docs, max_output)
```

**Output:**
```
Chahiye 10,700 tokens, window 8,000 → ❌ overflow
History budget 4,000 → rakhe gaye messages: [2000, 1100]
Chahiye 7,100 tokens, window 8,000 → ✅ fit
```

`max_output` bhi budget me ginna padta hai! Bahut log sirf input ginte hain aur jawab beech me kat jaata hai (`stop_reason == "max_tokens"`). Asli token counts ke liye Claude ka token counting endpoint hai (`client.messages.count_tokens(...)`, L2-CH13).

**Cost calculator** (scenario: support bot):

```python
# $ per 1M tokens (input, output). Example rates: Anthropic pricing page se verify karo, ye badalti rehti hain!
PRICES = {
    "claude-opus-5-5": (4.00, 20.00),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),
}


def call_cost(model, input_tokens, output_tokens):
    pin, pout = PRICES[model]
    return input_tokens * pin / 1e6 + output_tokens * pout / 1e6


# Scenario: support bot, 2,000 users/day × 5 messages, har call ~1,500 input + 300 output tokens
calls_per_month = 2_000 * 5 * 30
for model in PRICES:
    per_call = call_cost(model, 1_500, 300)
    print(f"{model:<18} per call ${per_call:.5f} | per month ${per_call * calls_per_month:,.0f}")
```

**Output:**
```
claude-opus-5-5    per call $0.01200 | per month $3,600
claude-sonnet-5-5  per call $0.00600 | per month $1,800
claude-haiku-5-5   per call $0.00030 | per month $90
```

Same feature, **40x tak ka farak!** Lekin sasta model har kaam me utna achha nahi hoga. Sahi tareeka: apne **eval set** pe har model ki quality naapo, phir "kam se kam kharche me quality bar paar" wala chuno. 📊 Aur dhyan do: 300 output tokens ka kharcha 1,500 input tokens ke **barabar** hai (output 5x mehenga).

**Naive grounding check** (jawab ke words source me hain ya nahi; asli systems me ye kaam NLI models ya LLM-judge karte hain, L3-CH11):

```python
import re

STOP = {"hai", "ki", "ka", "ke", "me", "se", "ko", "aur", "the", "is", "and", "liye"}


def content_words(text):
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {w for w in words if w not in STOP and (len(w) > 2 or w.isdigit())}


source = "IRCTC ki Tatkal booking AC classes ke liye subah 10 baje aur non-AC ke liye 11 baje khulti hai."
answers = [
    "Tatkal booking AC ke liye 10 baje khulti hai.",
    "Tatkal booking AC ke liye 9 baje khulti hai aur refund 100% milta hai.",
]
src = content_words(source)
for ans in answers:
    words = content_words(ans)
    missing = words - src
    support = 1 - len(missing) / len(words)
    print(f"support={support:.0%} | source me nahi: {sorted(missing)}")
```

**Output:**
```
support=100% | source me nahi: []
support=50% | source me nahi: ['100', '9', 'milta', 'refund']
```

Doosra jawab **fluent aur confident** hai, lekin "9 baje" galat aur "100% refund" source me hai hi nahi. Yahi hallucination hai! Ye simple check use pakad leta hai (perfect nahi hai: synonyms pe fail hoga, lekin idea yahi hai). 🕵️

**Hallucination test, Claude ke saath** (API key chahiye):

```python
import os
import anthropic

client = anthropic.Anthropic()
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")

SYSTEM = ("Sirf wahi facts batao jin par tumhe bharosa ho. Agar sawal kisi aisi cheez ke baare me hai "
          "jo exist nahi karti, ya tumhe pakka nahi pata, to saaf bolo 'Mujhe pakka nahi pata' aur kyun.")
question = "2019 me Mars par hue pehle cricket World Cup ka winner kaun tha?"

resp = client.messages.create(model=MODEL, max_tokens=16000, system=SYSTEM,
                              messages=[{"role": "user", "content": question}])
if resp.stop_reason == "end_turn":
    print("".join(b.text for b in resp.content if b.type == "text"))
else:
    print("stop_reason:", resp.stop_reason)
```

**Output (example; har run me wording alag hogi):**
```
Mujhe pakka nahi pata, kyunki aisa koi event hua hi nahi. Mars par ab tak koi insaan nahi pahuncha hai, isliye wahan cricket World Cup hona sambhav nahi tha...
```

Modern models false-premise sawalon pe kaafi behtar ho gaye hain, lekin **rare facts, exact numbers, citations aur naye events** pe abhi bhi galti karte hain. Isliye "trust, but verify". ✅

### 🧪 Khud karo (Mission)

- [ ] Planner me `max_output = 3_000` karo. Ab kitne history messages bache? Kya docs bhi trim karne padenge?
- [ ] Cost calculator me **prompt caching** jodo: maano 1,200 input tokens (system + FAQ) cache se aate hain aur cached tokens ~10% rate pe lagte hain. Opus ka monthly kharcha kitna bacha? (Caching ke exact rates pricing page pe verify karo)
- [ ] Claude se 5 sawal poocho: 3 asli (jaise "ISRO ka Chandrayaan-3 kab land hua?") aur 2 fake premise wale. System prompt ke saath aur bina, jawab compare karo
- [ ] 🌶️ `content_words` check ko behtar banao: numbers ko alag se compare karo (koi bhi number jo source me nahi = 🚩 red flag), aur result ko "SUPPORTED / PARTIAL / UNSUPPORTED" label do

> 💡 **Pro tip:** Kisi bhi LLM feature ka design doc likhte waqt teen numbers hamesha likho: **tokens per request**, **requests per day**, aur **monthly cost**. Manager ka pehla sawal yahi hoga, aur ye tumhe "engineer" banata hai, sirf "prompt likhne wala" nahi. 💼

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH11 4 "context window, cutoff, hallucination, open vs closed, cost"` 🔥

---

## 📝 Complete Revision Notes

> Poora chapter ek jagah. LLM ka "andar ka" sab kuch. 🦙

### 1. Key concepts
- **LLM:** bada Transformer jo diye tokens ke baad agle token ki probability deta hai; autoregressive generation (ek-ek token).
- **Pretraining:** trillions of tokens pe next-token prediction; self-supervised; loss = cross-entropy; result = **base model**.
- **Perplexity:** `exp(loss)`; model kitne options me confused hai; kam = behtar.
- **Scaling laws:** N (params), D (tokens), C (compute) badhane se loss predictably ghatta; `C ≈ 6·N·D`; Chinchilla: ~20 tokens/param compute-optimal.
- **SFT / instruction tuning:** (instruction, achha jawab) pairs pe fine-tune; chat template + special tokens.
- **RLHF:** preference comparisons → reward model (`P(A>B) = sigmoid(r_A − r_B)`) → RL (PPO) + KL penalty.
- **DPO:** reward model/RL ke bina, preference pairs pe seedha loss.
- **RLAIF / Constitutional AI:** principles ke basis pe AI feedback (Anthropic).
- **Reasoning models:** jawab se pehle thinking tokens; RL with verifiable rewards; test-time compute; Claude pe `effort`.
- **Decoding:** greedy (argmax), temperature (`softmax(logits/T)`), top-k (top k tokens), top-p (smallest set with cum prob ≥ p).
- **Context window:** ek request ke total tokens (system + history + docs + output); "lost in the middle".
- **Knowledge cutoff:** training data ki aakhri date; naye facts ke liye RAG/tools.
- **Hallucination:** fluent lekin galat/mangadhant output; wajah: plausibility objective, rare facts, guess ko reward.
- **Open vs closed:** API convenience + frontier quality vs control, privacy, customization, ops ka bojh.
- **Cost:** input aur output tokens alag rate ($/1M); output mehenga; thinking = output; history har turn dobara bill.

### 2. Formulas
```
P(next) = softmax(logits / T)
loss = −log P(asli agla token)        perplexity = exp(avg loss)
C ≈ 6 · N · D                          Chinchilla: D ≈ 20 · N
P(A > B) = sigmoid(r_A − r_B)          RM loss = −log sigmoid(r_chosen − r_rejected)
cost = in_tokens × in_rate/1e6 + out_tokens × out_rate/1e6
context used = system + history + docs + max_output ≤ window
```

### 3. Cheat-sheet table

| Knob / concept | Kam value | Zyada value |
|---|---|---|
| Temperature | Focused, repeatable (code, extraction) | Creative, risky (stories) |
| Top-k | Safe, narrow | Diverse |
| Top-p | Narrow (sirf sure tokens) | Wide (long tail bhi) |
| Claude `effort` | Tez, sasta (simple kaam) | Gehri soch (mushkil kaam), mehenga |
| Context bhejna | Sasta, focused | Mehenga, "lost in the middle" risk |

### 4. ⚠️ Common galtiyan
1. Sochna ki LLM "database" hai jo facts lookup karta hai (woh probability se text banata hai).
2. Claude ko `temperature`/`top_p`/`top_k` bhejna → 400 error; `effort` use karo.
3. Context budget me `max_output` bhoolna.
4. Model se uski knowledge cutoff ya apni identity poochh ke bharosa karna; docs dekho.
5. Bada context window = "sab dump kar do" (cost + lost in the middle).
6. Cost me sirf input tokens ginna; output aur thinking mehenge hain.
7. "Open weights" ko bina license padhe commercial use karna.
8. Low temperature = guaranteed same output maanna.

### 5. 🔑 Yaad rakhne wali 5 baatein
1. LLM = next-token predictor; baaki sab post-training aur scale ka kamaal.
2. Pretraining (knowledge) → SFT (format) → RLHF/DPO/RLAIF (preference) → reasoning RL (sochna).
3. Temperature distribution ko tez/flat karta hai; top-p adaptive cut lagata hai; Claude pe `effort`.
4. Hallucination objective ki wajah se hai; grounding + "pata nahi" permission + citations + verification se ghatao.
5. Har feature ke liye tokens × requests × rate = monthly cost; model choice eval se karo.

---

## 🧠 Quiz Time

**Q1.** Pretraining me "labels" kahan se aate hain?
<details><summary>Answer dekho 👀</summary>

Text khud hi labels hai: har position ka "asli agla token" hi target hai. Isliye ise **self-supervised** kehte hain; insaan label nahi karte, isliye trillions of tokens use ho paate hain.
</details>

**Q2.** Ek model ka average next-token loss `ln(4) ≈ 1.386` hai. Perplexity kya hai, aur iska matlab?
<details><summary>Answer dekho 👀</summary>

Perplexity = `exp(1.386) = 4`. Model average pe aise confused hai jaise **4 barabar options** me se chun raha ho.
</details>

**Q3.** Output kya aayega?
```python
import numpy as np
logits = np.array([2.0, 1.0, 0.0])
p = np.exp(logits / 1000) / np.exp(logits / 1000).sum()
print(p.round(2))
```
<details><summary>Answer dekho 👀</summary>

`[0.33 0.33 0.33]`. Bahut bada temperature (1000) distribution ko lagbhag **uniform** bana deta hai: model ki preference khatam, poora random.
</details>

**Q4.** Probabilities `[0.6, 0.25, 0.1, 0.05]` hain. Top-p = 0.8 pe kitne tokens bachenge? Top-k = 3 pe?
<details><summary>Answer dekho 👀</summary>

Top-p 0.8: 0.6 → 0.85 (≥ 0.8) → **2 tokens**. Top-k 3: **3 tokens** (0.6, 0.25, 0.1), renormalize karke 0.63, 0.26, 0.11.
</details>

**Q5.** 🐛 Bug dhundho:
```python
resp = client.messages.create(model=MODEL, max_tokens=16000, temperature=0.2,
                              messages=[{"role": "user", "content": "JSON me 3 colours do"}])
```
<details><summary>Answer dekho 👀</summary>

Current Claude models `temperature` reject karte hain → 400 error. `temperature` hatao. Consistent JSON ke liye **structured outputs** (`output_config` me JSON schema) use karo (L2-CH13), aur depth ke liye `output_config={"effort": ...}`.
</details>

**Q6.** RLHF me KL penalty kyun lagate hain?
<details><summary>Answer dekho 👀</summary>

Taaki model reward badhane ke chakkar me original (SFT) model se bahut door na jaaye. Warna woh **reward hacking** karta hai: reward model ki kamzoriyon ka fayda (jaise bahut lambe, chaploos jawab) jo insaan ko asal me pasand nahi.
</details>

**Q7.** Chatbot har turn pe mehenga kyun hota jaata hai, chahe user chhote sawal pooche?
<details><summary>Answer dekho 👀</summary>

API stateless hai: har call me **poori history** input tokens ke roop me dobara jaati hai. Turn 20 pe 19 purane turns bhi bill hote hain. Ilaaj: history trim/summarize, prompt caching.
</details>

**Q8.** Company ka data bahar nahi jaana chahiye, volume bahut zyada hai, aur task simple classification hai. Open ya closed model?
<details><summary>Answer dekho 👀</summary>

**Open-weights model** (khud host karke, ya cloud me apne account/VPC me) acchha candidate hai: data control, high volume pe sasta, simple task ke liye chhota model kaafi, aur fine-tune bhi kar sakte ho. Lekin GPU/ops cost aur team skills bhi gino. Closed model ke enterprise options (data retention terms, regional hosting) bhi compare karo; decision eval + cost se.
</details>

---

## 👾 Boss Fight: "LLM Explainer Lab" 🔬🦙

**Mission:** Ek mini lab banao jo kisi naye insaan ko (ya interviewer ko!) LLM ke andar ki 4 cheezein **chala ke dikhaye**: next-token prediction, decoding, context budget, aur cost/hallucination.

**Steps:**
1. Structure:
   ```
   projects/ch11-llm-lab/
   ├── README.md
   ├── ngram_lm.py          # bigram + trigram LM: train on a text file, generate, perplexity
   ├── sampling.py          # CLI: --temperature --top-k --top-p, distribution print + 1000 samples
   ├── context_planner.py   # window, system, docs, history list, max_output → fit/trim plan
   ├── cost_calc.py         # models + rates config (JSON), scenario → per call / per month
   ├── hallucination_test.py# Claude: 10 sawal (5 asli, 5 fake premise), with/without "pata nahi" system prompt
   └── EXPLAINER.md         # apne shabdon me: pretraining → SFT → RLHF/DPO/RLAIF → reasoning
   ```
2. `ngram_lm.py`: koi bhi `.txt` (jaise kisi public-domain kitaab ka hissa) load karo; bigram vs trigram ka perplexity compare karo; 3 sentences generate (greedy + sampling).
3. `sampling.py`: `python sampling.py --temperature 0.5 --top-p 0.9` → har token ki final probability + 1000 samples ka count.
4. `cost_calc.py`: rates `rates.json` me (code me hardcode nahi), README me likho kis date ko pricing page se liye.
5. `hallucination_test.py`: results ko CSV me save karo: question, type (real/fake), system_prompt (yes/no), answer, tumhara label (correct / hallucinated / refused).
6. README me ek table: kis setting me kitne hallucinations, aur tumhara conclusion.

**Done ki pehchaan (acceptance criteria):**
- [ ] Trigram ka perplexity bigram se kam (same text pe) aur README me dono numbers
- [ ] Sampling CLI temperature/top-k/top-p teeno support karta hai, aur `T=0.01` ≈ greedy
- [ ] Context planner trim ke baad hamesha window me fit karta hai (2-3 test cases)
- [ ] Cost calc ke rates config file se aate hain, date ke saath
- [ ] Hallucination test ke 20 results (10 sawal × 2 settings) CSV me, labels ke saath
- [ ] `EXPLAINER.md` 1 page, bina copy-paste, ek diagram/table ke saath

**🌶️ Bonus:** `sampling.py` me L2-CH06 ka PyTorch character-level model jodo (thoda train karke), aur alag temperatures pe uske generated text README me dikhao. 🌶️🌶️ Hugging Face `gpt2` ke asli logits nikaal ke (`model(**inputs).logits[0, -1]`) apne `top_p_filter` se sample karo!

> Commit karo: `git add projects/ch11-llm-lab && git commit -m "Boss fight: LLM Explainer Lab" && git push` (API key kabhi commit mat karna! `.env` → `.gitignore` ✅)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| LLM kaise train hota hai? | Pretraining (trillions of tokens, next-token cross-entropy) → SFT (instruction pairs) → preference tuning (RLHF with reward model + PPO, ya DPO; RLAIF) → aaj kal reasoning ke liye RL with verifiable rewards. |
| Temperature, top-k, top-p samjhao. | Temperature logits ko T se divide karke distribution tez (T<1) ya flat (T>1) karta hai. Top-k sirf top k tokens rakhta hai. Top-p sabse chhota set jiska cumulative prob ≥ p (adaptive). Low = deterministic tasks, high = creative. |
| LLMs hallucinate kyun karte hain, aur kaise kam karoge? | Objective plausibility ka hai, truth ka nahi; rare facts, cutoff, guessing ko reward. Kam karne ke liye: RAG/grounding, "I don't know" allow, citations, tools, low-risk decoding, verification/LLM-judge, eval set + monitoring. |
| Context window vs knowledge cutoff? | Window = ek request me kitne tokens dekh sakta hai (working memory). Cutoff = training data ki aakhri date (long-term knowledge). Window me naya data daal ke (RAG) cutoff ki kami poori karte hain. |
| RLHF vs DPO? | RLHF: reward model train + RL (PPO) + KL penalty; powerful lekin complex/unstable. DPO: preference pairs pe seedha classification-jaisa loss; simple, stable, sasta; open-source me popular. |
| Reasoning models kya hain? Kab use karoge? | Jawab se pehle thinking tokens generate karte hain (RL on verifiable tasks). Math, coding, multi-step planning me behtar; simple chat/classification me zyada cost + latency, faayda kam. Claude pe `effort` se tune. |
| Open vs closed model kaise choose karoge? | Quality (apne eval pe), data privacy/compliance, cost at expected volume, latency, customization need (fine-tuning), team ka ops capacity, license. Aksar hybrid: closed for hard tasks, open/small for high-volume simple tasks. |
| Output tokens input se mehenge kyun? | Input tokens parallel me ek forward pass me process hote hain; output tokens ek-ek karke sequential generate hote hain (har token ek pass), GPU time zyada. |

---

## 🌍 Real Duniya me

- **Model routing:** Companies simple queries (greeting, FAQ) chhote/saste model pe aur mushkil (complaint analysis, code) bade model pe bhejti hain. Day 4 ka cost calculator yahi decision chalaata hai. 💸
- **Indian languages:** Tokenizer aur pretraining data me Hindi/regional bhashaon ka hissa kam hone se ye models in bhashaon me aksar mehenge (zyada tokens) aur kamzor rahe hain. Isliye India me Indic models aur datasets pe kaam ho raha hai (jaise AI4Bharat jaisi research groups; search karein). 🇮🇳
- **Banking/insurance chatbots:** Hallucination ka risk sabse bada concern. Isliye grounding (sirf policy documents se jawab), citations, aur "agent se baat karayein" fallback standard hai.
- **Code assistants:** Low-variance decoding + tests chalana (verify) + reasoning models. Code me "plausible lekin galat" function names (hallucinated APIs) common bug hai; CI tests pakadte hain.
- **On-prem open models:** Data-sensitive industries (healthcare, defence, kuch banks) open-weights models apne data center me chalati hain (L3-CH08, L4-CH05).

---

## 📚 Free Resources

- **Andrej Karpathy, "Intro to Large Language Models"** (1 ghante ka talk, YouTube; search karein): pretraining → fine-tuning → RLHF ki best overview
- **Andrej Karpathy, "Deep Dive into LLMs like ChatGPT"** (YouTube, 2025; search karein): tokens se reasoning models tak
- **Karpathy, "Neural Networks: Zero to Hero"** (makemore + "Let's build GPT"): https://karpathy.ai/zero-to-hero.html
- **Jay Alammar, "The Illustrated GPT-2"**: https://jalammar.github.io/illustrated-gpt2/
- **Hugging Face blog, "How to generate text"** (greedy, beam, top-k, top-p): https://huggingface.co/blog/how-to-generate
- **Hugging Face LLM Course**: https://huggingface.co/learn/llm-course
- **Papers** (naam se search karein): "Scaling Laws for Neural Language Models" (Kaplan et al. 2020), "Training Compute-Optimal Large Language Models" (Chinchilla, 2022), "Training language models to follow instructions with human feedback" (InstructGPT, 2022), "Constitutional AI: Harmlessness from AI Feedback" (Anthropic, 2022), "Direct Preference Optimization" (2023), "Lost in the Middle" (2023), "The Curious Case of Neural Text Degeneration" (top-p ka paper, 2019)
- **Anthropic docs** (models overview, context windows, pricing, effort): https://platform.claude.com/docs

---

## ✅ Chapter Checklist

- [ ] "LLM = next-token predictor" ko autoregressive generation ke saath samjha sakta/sakti hoon
- [ ] Bigram LM banaya, loss aur perplexity nikaala
- [ ] Scaling laws aur `C ≈ 6·N·D`, Chinchilla rule
- [ ] Base vs instruct model; SFT aur chat template
- [ ] RLHF (reward model + PPO + KL), DPO, RLAIF ka fark
- [ ] Reasoning models aur Claude ka `effort`
- [ ] Greedy, temperature, top-k, top-p NumPy me implement kiye
- [ ] Context budget planner aur history trimming
- [ ] Hallucination ki wajah aur 5 layer ka ilaaj
- [ ] Open vs closed trade-offs aur monthly cost calculation
- [ ] Boss Fight: LLM Explainer Lab GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🦙 LLM WHISPERER  UNLOCKED!  🎉
   +180 XP  ·  Chapter L2-CH11 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH11
git add . && git commit -m "Complete L2-CH11: LLM andar se kaise kaam karta hai" && git push
```

## ⏭️ Agle Chapter me...

Ab tum jaante ho LLM andar se kaise sochta hai. 🧠 Lekin same model ko ek insaan poochhe to bakwaas jawab, doosra poochhe to kamaal ka. Farak? **Sawal poochhne ka tareeka!** Agle chapter me **Prompt Engineering**: prompt ki anatomy, few-shot examples, chain-of-thought, XML tags, JSON output, aur test set se prompt ko engineer ki tarah improve karna. Prompt likhna ek art nahi, **engineering** hai! ✍️🔧

👉 [L2-CH12: Prompt Engineering](ch12-prompt-engineering.md)

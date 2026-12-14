# 🎛️ L3-CH09: Fine-Tuning: LoRA, QLoRA aur PEFT

> ⏱️ **Time:** 6 din (2 ghante/din) · 🏅 **Badge:** 🎛️ Fine-Tune Tuner · ⭐ **XP:** 6 × 20 + 100 = 220
> 🎯 **Is chapter ke baad tum kar paoge:** Decide karna ki prompt, RAG ya fine-tune kab chahiye, aur ek chhote open-source model ko QLoRA se Colab GPU pe fine-tune karke before/after evaluate karna.
> 📌 **Pehle ye aana chahiye:** [L3-CH08: Open-Source Models aur Quantization](ch08-open-source-models-quantization.md) · [L2-CH06: PyTorch Basics](../02-level-2-ml-early-genai/ch06-pytorch-basics.md) · [L2-CH11: LLM andar se kaise kaam karta hai](../02-level-2-ml-early-genai/ch11-llm-andar-se-kaise-kaam-karta-hai.md)

---

## 🎬 Kahani: Naya cook, purana dhaba

Socho tumhare paas ek **5-star trained chef** hai. 👨‍🍳 Wo pasta, biryani, sushi, sab bana leta hai. Lekin tumhara dhaba hai Amritsar me, aur tumhe chahiye ki wo **bilkul tumhari dadi wale style** me sarson ka saag banaye, wahi masala, wahi tadka, aur customer se Punjabi me "ji paaji" bole.

Tumhare paas 3 raste hain:
1. **Har order pe parchi do** ("thoda kam namak, ghee zyada…") → ye hai **prompting**.
2. **Kitchen me dadi ki recipe book rakh do**, chef dekh ke banaye → ye hai **RAG**.
3. **Chef ko 2 hafte training do** jab tak dadi ka style uske haath me baith jaaye → ye hai **fine-tuning**. 🎛️

Aur fine-tuning me bhi ek smart trick hai: chef ki poori 20 saal ki training mitaane ki zaroorat nahi. Bas uski **ek chhoti notebook** banao jisme "dadi-style adjustments" likhe hon. Wo notebook hai **LoRA**. 📓

Is chapter me hum yahi seekhenge: kab chef ko train karna hai, kaise sasta train karna hai, aur kaise check karna hai ki training ne kuch bigaada to nahi.

---

## 📅 Day 1: Prompt vs RAG vs Fine-tune: sahi tool chuno

### 📖 Samjho

**Fine-tuning** = ek pehle se trained model (jaise Llama, Qwen, Mistral) ko **apne chhote dataset** pe thoda aur train karna, taaki uska **behaviour** (style, format, task skill) badal jaaye.

Yaad karo L2-CH11: LLM pehle internet ke text pe **pre-train** hota hai (next token predict karna seekhta hai), phir **instruction tuning / SFT** (Supervised Fine-Tuning) se "assistant" banta hai. Tum jo karoge wo usi SFT ka chhota version hai, apne data pe.

**Sabse important baat (interview me 100% poocha jaata hai):** fine-tuning **knowledge daalne** ka best tareeka NAHI hai. Ye **behaviour/format/style** sikhane ka tareeka hai.

- Naye facts (company ki leave policy, aaj ka stock price) → **RAG**. Facts badalte hain, RAG me bas document update karo. Fine-tuned model me facts "pighal" jaate hain aur wo confidently galat bhi bol sakta hai (hallucination).
- Fixed output format, tone, domain ki language, ek specific task (jaise "support ticket ko 12 categories me classify karo") → **fine-tuning** chamakta hai.
- Pehle hamesha **prompting** try karo. 80% problems wahin solve ho jaati hain.

| Situation | Best choice | Kyun |
|---|---|---|
| Model ko output JSON format me chahiye | Prompt + structured outputs | Sasta, turant, koi training nahi |
| Company ke 5,000 PDFs se sawal-jawab | **RAG** | Facts badalte hain, citations chahiye |
| Har reply brand ki specific tone me | Prompt (few-shot) → nahi chala to **fine-tune** | Style = behaviour |
| Chhota model (1-3B) ko ek narrow task me bade model jitna accha banana | **Fine-tune** | Cost aur latency kam, on-prem chala sakte ho |
| Medical/legal jargon samajhna + latest guidelines | **RAG + fine-tune dono** | Fine-tune = jargon/format, RAG = latest facts |
| Prompt bahut lamba ho gaya (har call me 3,000 tokens ke examples) | **Fine-tune** | Examples model me "bake" ho jaate hain, har call sasti |
| Data sirf 20 examples | Prompt (few-shot) | Itne kam data pe fine-tune overfit karega |

**Decision ladder** (upar se neeche chalo, jahan problem solve ho, ruk jao):
1. Better prompt (clear instructions, few-shot examples) — L2-CH12
2. Structured outputs / tools — L3-CH05
3. RAG — L3-CH01 to CH03
4. Bada/better model try karo
5. **Fine-tuning** (tab, jab tumhare paas eval set ho jo prove kare ki upar wale kaafi nahi)

**Fine-tuning ke types:**
- **Full fine-tuning:** model ke **saare** weights update. Best quality possible, lekin 7B model ke liye ~100+ GB GPU memory. Bahut mehenga.
- **PEFT (Parameter-Efficient Fine-Tuning):** model ke 99%+ weights **freeze** (jaam), sirf thode se naye/chhote parameters train. LoRA, QLoRA, prefix tuning, adapters, sab PEFT family ke members hain.
- **Hosted fine-tuning:** kuch providers apne API pe fine-tuning dete hain (data upload karo, wo train karte hain). Available models aur pricing badalti rehti hai, provider docs verify karein.

**Edge case:** agar tumhe model se **reasoning** improve karwani hai (maths, multi-step logic), to sirf thode SFT examples se kam fayda hota hai. Wahan better model ya RL-based techniques (jaise RLHF, DPO) aati hain, jo advanced topic hai. DPO ke baare me Hugging Face TRL docs me padh sakte ho.

### 💻 Code karo

Ek chhota "decision helper" banao jo situation ke hisaab se suggest kare:

```python
# 🧭 Prompt vs RAG vs Fine-tune decision helper
def suggest(needs_fresh_facts, needs_citations, needs_style_or_format,
            num_examples, prompt_tokens_per_call):
    advice = []
    if needs_fresh_facts or needs_citations:
        advice.append("RAG")
    if needs_style_or_format:
        if num_examples >= 500 or prompt_tokens_per_call > 2000:
            advice.append("Fine-tune (LoRA/QLoRA)")
        else:
            advice.append("Prompt + few-shot")
    if not advice:
        advice.append("Pehle simple prompt try karo")
    return " + ".join(advice)

cases = {
    "HR policy bot": (True, True, False, 0, 300),
    "Brand-tone email writer": (False, False, True, 2000, 3500),
    "Ticket classifier (50 examples)": (False, False, True, 50, 800),
    "Legal assistant": (True, True, True, 5000, 2500),
}
for name, args in cases.items():
    print(f"{name:<32} -> {suggest(*args)}")
```

**Output:**
```
HR policy bot                    -> RAG
Brand-tone email writer          -> Fine-tune (LoRA/QLoRA)
Ticket classifier (50 examples)  -> Prompt + few-shot
Legal assistant                  -> RAG + Fine-tune (LoRA/QLoRA)
```

Thresholds (500 examples, 2000 tokens) **rule of thumb** hain, kanoon nahi. Asli faisla hamesha eval numbers se hota hai.

### 🧪 Khud karo (Mission)

- [ ] Apni life ke 5 AI use cases socho (college notes bot, cricket commentary writer…) aur har ek ke liye table bharo: Prompt / RAG / Fine-tune, aur kyun.
- [ ] `suggest()` me ek naya parameter `needs_low_latency_on_prem` jodo jo true ho to "Chhota model + fine-tune" suggest kare.
- [ ] Ek paragraph likho: "Fine-tuning knowledge ke liye kyun bura hai?" (dost ko samjhane wali language me)
- [ ] 🌶️ Hugging Face Hub pe "fine-tuned" models search karo aur 2 model cards padho: base model kaunsa tha, dataset kya tha, kya evaluation diya?

> 💡 **Pro tip:** Interview me "Main fine-tune karunga" bolne se pehle hamesha bolo: "Pehle main prompting aur RAG ka baseline banaunga aur eval set pe measure karunga." Ye ek line tumhe senior jaisa dikhati hai. 😎

✅ **Day 1 done?** → `python tracker/progress.py log L3-CH09 1 "prompt vs RAG vs fine-tune decision"` 🔥

---

## 📅 Day 2: LoRA ka jaadu: W + B·A

### 📖 Samjho

Ek LLM andar se bahut saari **matrices** (weight tables) ka dher hai. Har attention layer me `q_proj`, `k_proj`, `v_proj`, `o_proj` jaisi matrices hoti hain, har ek maybe 4096 × 4096 size ki (7B-class model me). Full fine-tuning me hum har matrix `W` ko update karte hain: `W_new = W + ΔW`, jahan `ΔW` bhi 4096 × 4096 hai. Matlab 1.6 crore numbers **sirf ek matrix** ke liye. 😱

**LoRA (Low-Rank Adaptation)** — paper: Hu et al., 2021 — kehta hai: "ΔW itna complex hone ki zaroorat nahi. Fine-tuning ka badlav **low-rank** hota hai."

**Low-rank ka matlab (simple):** Socho ek badi Excel sheet (4096 × 4096) hai. Agar uski har row asal me sirf **8 "basic patterns" ka mix** hai, to poori sheet store karne ki zaroorat nahi: 8 patterns aur unke mixing weights store karo, kaafi hai. Rank = kitne independent patterns.

To LoRA `ΔW` ko do patli matrices ke product se banata hai:

```
ΔW = B · A        B: (d × r)    A: (r × k)    r << d, k   (r = rank, jaise 8)
h  = W·x + (α / r) · B·A·x
```

- `W` **frozen** 🧊 (bilkul nahi badlega)
- Sirf `A` aur `B` train hote hain
- `α` (alpha) = scaling factor, update kitna "zor" se lage. `α / r` se multiply hota hai.
- **Initialization trick:** `A` random chhote numbers, `B` = **zero**. Isliye training ke pehle step pe `B·A = 0`, aur model bilkul original jaisa behave karta hai. Training dheere-dheere badlav laati hai. Safe start! ✅

**Param-count math (worked example):** `d = k = 4096`, `r = 8`
- Full `ΔW`: 4096 × 4096 = **16,777,216** params
- LoRA: `d·r + r·k` = 4096×8 + 8×4096 = **65,536** params → sirf **0.39%**!
- Poore model me (32 layers × q_proj + v_proj): 32 × 2 × 65,536 = **4,194,304** ≈ 4.2M, jo 7B ka sirf **~0.06%** hai.

**LoRA ke fayde:**
1. **Memory kam:** gradients aur optimizer states sirf 0.06% params ke liye.
2. **Adapter chhota:** trained LoRA file kuch MB ki hoti hai (poore model ke GBs nahi). Ek base model + 10 alag adapters = 10 alag "personalities". Jaise ek phone, alag-alag covers. 📱
3. **Inference me extra latency nahi** (agar merge kar do, Day 6).

**Important hyperparameters:**

| Param | Matlab | Typical value |
|---|---|---|
| `r` | Rank: kitni "capacity" ka update | 8, 16 (complex task pe 32-64) |
| `lora_alpha` | Scaling (update ka zor = α/r) | often `2 × r` ya `r` (verify for your setup) |
| `target_modules` | Kin matrices pe LoRA lagana | `q_proj, v_proj` (min), ya saare linear layers |
| `lora_dropout` | Overfitting rokne ke liye dropout | 0.05 - 0.1 |

**Edge case:** rank bahut chhota (r=1-2) aur task complex → model seekh hi nahi paayega (underfit). Rank bahut bada → params badhenge, chhote dataset pe overfit. Model architecture ke hisaab se `target_modules` ke naam alag hote hain (`q_proj` Llama/Qwen me, kuch models me `query_key_value`), model card/code dekho.

### 💻 Code karo

**Part 1: Param calculator**

```python
# 🧮 LoRA parameter calculator
def full_params(d, k):
    return d * k

def lora_params(d, k, r):
    # B: d x r,  A: r x k
    return d * r + r * k

d, k = 4096, 4096   # ek attention projection matrix (7B-class model me typical size)
for r in [4, 8, 16, 64]:
    full = full_params(d, k)
    lora = lora_params(d, k, r)
    print(f"r={r:>2} | full={full:,} | LoRA={lora:,} | sirf {lora/full*100:.2f}% train hoga")

# Poore model pe: 32 layers, har layer me q_proj aur v_proj pe LoRA
layers, targets, r = 32, 2, 8
total_lora = layers * targets * lora_params(d, k, r)
print(f"\nPoore model me LoRA params: {total_lora:,}")
print(f"7B model ka kitna %: {total_lora / 7_000_000_000 * 100:.3f}%")
```

**Output:**
```
r= 4 | full=16,777,216 | LoRA=32,768 | sirf 0.20% train hoga
r= 8 | full=16,777,216 | LoRA=65,536 | sirf 0.39% train hoga
r=16 | full=16,777,216 | LoRA=131,072 | sirf 0.78% train hoga
r=64 | full=16,777,216 | LoRA=524,288 | sirf 3.12% train hoga

Poore model me LoRA params: 4,194,304
7B model ka kitna %: 0.060%
```

**Part 2: NumPy me LoRA forward pass** (`pip install numpy`)

```python
import numpy as np

rng = np.random.default_rng(42)
d, k, r = 6, 6, 2
alpha = 4

W = rng.normal(size=(d, k))          # pre-trained weight (FROZEN 🧊)
A = rng.normal(size=(r, k)) * 0.01   # chhota random init
B = np.zeros((d, r))                 # ZERO init -> shuru me koi badlav nahi
x = rng.normal(size=(k,))            # input vector

def forward(x):
    delta = (alpha / r) * (B @ A)    # low-rank update
    return (W + delta) @ x

print("Base output  :", np.round(W @ x, 3))
print("LoRA output  :", np.round(forward(x), 3))
print("Same hai?    :", np.allclose(W @ x, forward(x)))

# Training ke baad B kuch seekh gaya (yahan fake update)
B = rng.normal(size=(d, r)) * 0.5
print("After 'training':", np.round(forward(x), 3))
print("Rank of B@A  :", np.linalg.matrix_rank(B @ A))
print("Trainable    :", A.size + B.size, "vs full", W.size)
```

**Output:**
```
Base output  : [ 4.207 -2.008 -0.517 -1.622 -0.669 -0.494]
LoRA output  : [ 4.207 -2.008 -0.517 -1.622 -0.669 -0.494]
Same hai?    : True
After 'training': [ 4.223 -2.029 -0.522 -1.596 -0.681 -0.515]
Rank of B@A  : 2
Trainable    : 24 vs full 36
```

Dekha? `B = 0` se shuru karne pe output **exactly same** tha. Aur `B@A` ka rank sirf 2 hai. Chhoti matrix pe bachat kam dikhti hai (24 vs 36), lekin 4096 size pe wahi 0.39% ban jaata hai. 🚀

### 🐛 Bug dhundho

Kisi ne `A` aur `B` **dono** ko zero se initialize kar diya. Training me loss hilta hi nahi. Kyun?

Jawab: Agar dono zero hain to `B` ka gradient `A` pe depend karta hai (zero) aur `A` ka gradient `B` pe (zero). Dono ka gradient zero → kabhi update nahi. Isliye ek random, ek zero. ✅

### 🧪 Khud karo (Mission)

- [ ] Calculator me `d=2048, k=8192` (MLP layer jaisi rectangular matrix) ke liye r=8 ka % nikalo.
- [ ] Agar LoRA saare 7 linear layers pe lagao (q, k, v, o, gate, up, down) to total params kitne? (Assume sab 4096×4096, simplification ke liye.)
- [ ] NumPy demo me `alpha` ko 4 se 16 karo. "After training" output kitna aur badla?
- [ ] 🌶️ LoRA paper (arXiv 2106.09685) ka abstract aur Figure 1 padho. Ek line me likho "intrinsic rank" ka idea.

> 💡 **Fun fact:** LoRA paper me authors ne dikhaya ki GPT-3 175B pe bhi bahut chhota rank kaafi tha, aur trainable params ~10,000 guna kam ho gaye. Isi idea ne aam developers ke liye fine-tuning possible bana di.

✅ **Day 2 done?** → `python tracker/progress.py log L3-CH09 2 "LoRA math aur param count"` 🔥

---

## 📅 Day 3: QLoRA: 4-bit base + LoRA = Colab pe 7B!

### 📖 Samjho

LoRA ne trainable params kam kar diye, lekin **base model** to abhi bhi GPU memory me poora baitha hai. 7B model fp16 me = 7B × 2 bytes = **14 GB**. Free Colab T4 GPU me ~15 GB hota hai. Tight! 😬

**QLoRA** (Dettmers et al., 2023) ka idea: **base model ko 4-bit me compress karke freeze karo**, aur uske upar normal precision me LoRA adapters train karo.

Yaad karo L3-CH08 (quantization): numbers ko kam bits me store karna, jaise HD photo ko compressed JPEG banana. Thoda detail jaata hai, size bahut kam hota hai.

**QLoRA ke 3 key ideas:**
1. **NF4 (4-bit NormalFloat):** neural network weights roughly normal (bell-curve) distribution me hote hain. NF4 ek 4-bit data type hai jo isi shape ke hisaab se design hua, to normal 4-bit se kam information loss.
2. **Double quantization:** quantization ke liye jo "scale" constants store hote hain, unko bhi quantize kar do. Thodi aur memory bachti hai.
3. **Paged optimizers:** memory spike aaye to optimizer states ko CPU RAM pe "page" kar do (jaise phone RAM full hone pe apps swap hote hain), taaki crash na ho.

**Kaise chalta hai:** forward pass me 4-bit weights ko on-the-fly 16-bit (compute dtype) me **dequantize** karke compute hota hai. Gradients sirf LoRA adapters me jaate hain. Base 4-bit weights kabhi update nahi hote.

**Memory comparison (rough, activations ignore karke):**
- Full fine-tune with Adam (mixed precision): ~16 bytes/param (weights + gradients + optimizer states + master copy)
- LoRA (fp16 base): ~2 bytes/param base + LoRA ka chhota hissa
- QLoRA: ~0.5 byte/param base + LoRA ka chhota hissa

**Trade-offs:**
- ✅ Bahut kam memory, consumer GPU pe bade models
- ❌ Training thodi **slow** (dequantize karne ka overhead)
- ❌ `bitsandbytes` library NVIDIA CUDA GPU pe best chalti hai; CPU/Mac pe support limited hai (latest docs verify karein)
- Quality: QLoRA paper ne dikhaya ki 16-bit fine-tuning ke kaafi kareeb quality milti hai, lekin tumhare task pe hamesha **khud eval karo**.

### 💻 Code karo

```python
# 🧠 GPU memory ka rough andaaza (activations aur overhead ignore kiye hain)
def gb(n_bytes):
    return n_bytes / 1e9

def full_finetune(params):
    # fp16 weights (2) + fp16 grads (2) + Adam states fp32 (8) + fp32 master weights (4) = ~16 bytes/param
    return gb(params * 16)

def lora_fp16(params, lora_params):
    # base fp16 frozen (2 bytes) + LoRA params ka full training cost (~16 bytes)
    return gb(params * 2 + lora_params * 16)

def qlora_4bit(params, lora_params):
    # base 4-bit = 0.5 byte/param + LoRA training cost
    return gb(params * 0.5 + lora_params * 16)

for name, p in [("1B", 1e9), ("7B", 7e9), ("13B", 13e9)]:
    lp = p * 0.006 / 10   # ~0.06% LoRA params (r=8, q+v)
    print(f"{name:>3} | Full FT ~{full_finetune(p):6.1f} GB | LoRA ~{lora_fp16(p, lp):5.1f} GB | QLoRA ~{qlora_4bit(p, lp):5.1f} GB")
```

**Output:**
```
 1B | Full FT ~  16.0 GB | LoRA ~  2.0 GB | QLoRA ~  0.5 GB
 7B | Full FT ~ 112.0 GB | LoRA ~ 14.1 GB | QLoRA ~  3.6 GB
13B | Full FT ~ 208.0 GB | LoRA ~ 26.1 GB | QLoRA ~  6.6 GB
```

⚠️ Ye sirf weights + optimizer ka andaaza hai. Asli training me **activations** (batch size × sequence length pe depend) aur CUDA overhead bhi lagta hai, to real number kaafi zyada hoga. Lekin pattern clear hai: 7B full fine-tune ke liye multiple A100 chahiye, QLoRA ek T4 pe ho sakta hai. 🎉

**Hugging Face me 4-bit loading config** (sirf padho, Day 5 me chalayenge):

```python
# ⚠️ API badal sakti hai, official docs verify karein (transformers + bitsandbytes)
import torch
from transformers import BitsAndBytesConfig

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",            # NormalFloat4
    bnb_4bit_use_double_quant=True,       # double quantization
    bnb_4bit_compute_dtype=torch.float16, # T4 pe fp16; A100/L4 pe torch.bfloat16
)
```

### 🧪 Khud karo (Mission)

- [ ] Calculator me 3B aur 70B model add karo. 70B QLoRA ke liye kitni memory?
- [ ] `lp` ko 0.06% se 1% karo (saare layers pe bada rank). QLoRA memory kitni badhi?
- [ ] Apne words me NF4, double quantization aur paged optimizer ko ek-ek line me likho.
- [ ] 🌶️ QLoRA paper (arXiv 2305.14314) ka abstract padho: unhone kis size ka model ek single 48GB GPU pe fine-tune kiya tha?

> 💡 **Pro tip:** Colab pe GPU check karne ke liye notebook cell me `!nvidia-smi` chalao. T4 = 16GB class (usable ~15GB), bf16 support nahi, isliye fp16 use karo.

✅ **Day 3 done?** → `python tracker/progress.py log L3-CH09 3 "QLoRA 4-bit aur memory math"` 🔥

---

## 📅 Day 4: Dataset prep: quality > quantity

### 📖 Samjho

Fine-tuning me **data hi sab kuch hai**. "Garbage in, garbage out." Model wahi seekhega jo tum dikhaoge, **galtiyan bhi**. Agar 10% answers me typos hain, model typos bhi seekhega. 🗑️

**Dataset formats:**

1. **Instruction format** (Alpaca-style): `{"instruction": "...", "input": "...", "output": "..."}`
2. **Chat/messages format** (aaj kal standard): `{"messages": [{"role": "system", ...}, {"role": "user", ...}, {"role": "assistant", ...}]}`. Yahi format Claude API ke `messages` jaisa dikhta hai. TRL SFTTrainer `messages` column ko directly samajhta hai (verify karein).

File format: **JSONL** (JSON Lines) = har line ek alag JSON object. Bade datasets ke liye stream karna aasaan.

**Chat template kya hai?** Model sirf ek lamba token sequence dekhta hai, "roles" nahi. **Chat template** wo rule hai jo messages list ko special tokens wale string me badalta hai. Har model family ka template alag hai (ChatML `<|im_start|>`, Llama ke apne tokens…).

⚠️ **Golden rule:** training aur inference dono me **wahi template** use karo jo model ka hai. Hugging Face me `tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)` ye kaam karta hai. Galat template = model confused, output kachra.

**Quality checklist:**
- ✅ **Consistent:** saare answers ek hi style/format me
- ✅ **Correct:** domain expert ne check kiya ho
- ✅ **Diverse:** alag-alag tarah ke sawal, easy + hard, edge cases ("mujhe nahi pata" wale cases bhi!)
- ✅ **Deduplicated:** duplicate examples model ko us pattern pe overfit karte hain
- ✅ **Clean:** khaali answers, broken JSON, PII (phone/Aadhaar numbers) hatao
- ✅ **Train/validation/test split:** e.g. 80/10/10, aur test set **kabhi** training me na jaaye (data leakage!)

**Kitna data?** Koi fixed number nahi. Narrow style/format tasks pe kuch sau **high-quality** examples se bhi achha result mil sakta hai; complex tasks pe hazaaron. LIMA paper (Zhou et al., 2023) ka message tha: ~1,000 carefully curated examples se bhi strong alignment mil sakti hai. **1,000 saaf examples > 50,000 ganday examples.**

**Synthetic data:** bada LLM (jaise Claude) se examples generate karwa sakte ho, lekin (1) provider ke terms of service check karo ki unke outputs se model train karna allowed hai ya nahi, (2) human review zaroor karo.

**Loss masking (edge case):** SFT me usually sirf **assistant ke tokens** pe loss lagana better hota hai (user ka sawal yaad karne ki zaroorat nahi). TRL me iske liye options hain (jaise `assistant_only_loss` / completion-only training, naam version ke hisaab se badalte hain, docs verify karein).

### 💻 Code karo

```python
import json
from pathlib import Path

SYSTEM = "Tum ShopKart ke support assistant ho. Chhota, polite, Hinglish me jawab do."

raw = [
    {"q": "Mera order kab aayega?", "a": "Order ID share karo, main tracking check karke batata hoon. 📦"},
    {"q": "Refund kitne din me aata hai?", "a": "Return pickup ke baad 5-7 working days me refund aata hai. 💸"},
    {"q": "Mera order kab aayega?", "a": "Order ID share karo, main tracking check karke batata hoon. 📦"},  # duplicate!
    {"q": "COD available hai?", "a": ""},  # khaali answer = kachra
    {"q": "Size exchange ho sakta hai?", "a": "Haan, delivery ke 7 din ke andar size exchange free hai. 👕"},
]

def to_chat(row):
    return {"messages": [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": row["q"].strip()},
        {"role": "assistant", "content": row["a"].strip()},
    ]}

seen, clean = set(), []
for row in raw:
    key = row["q"].strip().lower()
    if not row["a"].strip():
        print("❌ skip (khaali answer):", row["q"])
        continue
    if key in seen:
        print("❌ skip (duplicate):", row["q"])
        continue
    seen.add(key)
    clean.append(to_chat(row))

out = Path("train.jsonl")
with out.open("w", encoding="utf-8") as f:
    for ex in clean:
        f.write(json.dumps(ex, ensure_ascii=False) + "\n")

print(f"✅ {len(clean)} clean examples likhe -> {out}")
print(open(out, encoding="utf-8").readline()[:90] + "...")
```

**Output:**
```
❌ skip (duplicate): Mera order kab aayega?
❌ skip (khaali answer): COD available hai?
✅ 3 clean examples likhe -> train.jsonl
{"messages": [{"role": "system", "content": "Tum ShopKart ke support assistant ho. Chhota,...
```

> Windows terminal me emoji pe `UnicodeEncodeError` aaye to pehle `set PYTHONIOENCODING=utf-8` (cmd) ya `$env:PYTHONIOENCODING="utf-8"` (PowerShell) chalao.

**Chat template ko "dekh ke" samjho** (toy version, ChatML-style):

```python
# Toy chat template (ChatML-style) — asli template har model ka alag hota hai!
def render_chatml(messages, add_generation_prompt=False):
    out = ""
    for m in messages:
        out += f"<|im_start|>{m['role']}\n{m['content']}<|im_end|>\n"
    if add_generation_prompt:
        out += "<|im_start|>assistant\n"
    return out

msgs = [
    {"role": "system", "content": "Tum helpful ho."},
    {"role": "user", "content": "Refund kab aayega?"},
]
print(render_chatml(msgs, add_generation_prompt=True))
```

**Output:**
```
<|im_start|>system
Tum helpful ho.<|im_end|>
<|im_start|>user
Refund kab aayega?<|im_end|>
<|im_start|>assistant

```

`add_generation_prompt=True` ka matlab: end me "ab assistant bolega" wala tag lagao, taaki model jawab likhna shuru kare. Training ke waqt assistant ka jawab already hota hai, isliye wahan ye `False` rehta hai.

### 🧪 Khud karo (Mission)

- [ ] Apne kisi domain (college FAQ, cricket rules, cooking) ke **30 Q&A** pairs haath se likho aur `train.jsonl` banao.
- [ ] Script me ek check jodo: answer 300 characters se lamba ho to warning print karo (consistency).
- [ ] Ek PII filter jodo: answer me 10-digit phone number ho (`re.search(r"\b\d{10}\b", text)`) to skip karo.
- [ ] 🌶️ `random.shuffle` + slicing se 80/10/10 split karke `train.jsonl`, `val.jsonl`, `test.jsonl` banao. Check karo ki koi question do files me na ho.

> 💡 **Pro tip:** 50 examples ko khud padho, line by line. Har serious ML engineer ye karta hai. Tumhe data ke 80% bugs 10 minute me dikh jaayenge. 👀

✅ **Day 4 done?** → `python tracker/progress.py log L3-CH09 4 "dataset prep, chat templates, JSONL"` 🔥

---

## 📅 Day 5: Colab pe QLoRA training (Transformers + PEFT + TRL)

### 📖 Samjho

Hugging Face ka fine-tuning stack:

| Library | Kaam | Analogy |
|---|---|---|
| `transformers` | Model + tokenizer load karna | Gaadi ka engine |
| `bitsandbytes` | 4-bit/8-bit quantization | Engine ko compact banana |
| `peft` | LoRA adapters lagana (`LoraConfig`, `get_peft_model`) | Engine pe turbo kit |
| `trl` | `SFTTrainer`: training loop, chat format handling | Driving instructor |
| `datasets` | JSONL/CSV load, shuffle, split | Petrol tank |
| `accelerate` | Multi-GPU/mixed precision ke peeche ka kaam | Gearbox |

**Training ke key hyperparameters (simple matlab):**
- `learning_rate`: ek step me weights kitne badlein. LoRA me usually full FT se zyada (e.g. `2e-4` range common hai), lekin task pe tune karo.
- `num_train_epochs`: poora dataset kitni baar dekhna. Chhote dataset pe 1-3 kaafi; zyada = overfit risk.
- `per_device_train_batch_size` + `gradient_accumulation_steps`: memory kam ho to batch chhota rakho aur gradients kuch steps jama karke update karo. Effective batch = dono ka product.
- `max_length` (purane versions me `max_seq_length`): ek example kitne tokens tak. Lamba = zyada memory.

**Kaunsa model?** Practice ke liye **chhota instruct model** lo (0.5B-1.5B), jaise `Qwen/Qwen2.5-0.5B-Instruct`. Free Colab pe jaldi train hoga. License check karo (model card pe). Gated models (jaise Llama) ke liye Hub pe access request + `huggingface-cli login` chahiye.

**Training loss padhna:** loss girna chahiye. Agar train loss gir raha hai aur **validation loss badhne lage** → overfitting shuru (Day 6). Agar loss `nan` ho gaya → learning rate bahut zyada ya fp16 overflow.

### 💻 Code karo

Google Colab kholo → Runtime → Change runtime type → **T4 GPU**. Phir ye cells chalao.

```python
# Cell 1: install (Colab)
!pip install -q transformers peft trl datasets accelerate bitsandbytes
```

```python
# Cell 2: model + tokenizer 4-bit me load
# ⚠️ API badal sakti hai, official docs verify karein (transformers, peft, trl tez badalte hain)
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"   # chhota model, practice ke liye

bnb_config = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype=torch.float16,
)
tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_ID, quantization_config=bnb_config, device_map="auto"
)
```

```python
# Cell 3: dataset (Day 4 wali train.jsonl upload karo, Colab left panel -> Files)
from datasets import load_dataset

ds = load_dataset("json", data_files={"train": "train.jsonl", "validation": "val.jsonl"})
print(ds)
```

```python
# Cell 4: LoRA config + SFTTrainer
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    lora_dropout=0.05,
    target_modules=["q_proj", "k_proj", "v_proj", "o_proj"],
    task_type="CAUSAL_LM",
)

args = SFTConfig(
    output_dir="shopkart-lora",
    num_train_epochs=2,
    per_device_train_batch_size=4,
    gradient_accumulation_steps=4,
    learning_rate=2e-4,
    logging_steps=10,
    eval_strategy="epoch",          # purane versions me evaluation_strategy
    fp16=True,                      # T4 pe; bf16 wale GPU pe bf16=True
    max_length=512,                 # purane versions me max_seq_length
)

trainer = SFTTrainer(
    model=model,
    args=args,
    train_dataset=ds["train"],
    eval_dataset=ds["validation"],
    peft_config=lora_config,
    processing_class=tokenizer,     # purane versions me tokenizer=
)
trainer.model.print_trainable_parameters()
trainer.train()
trainer.save_model("shopkart-lora")   # sirf adapter save hota hai (kuch MB)
```

**Output (example, numbers alag honge):**
```
trainable params: ~1-2M || all params: ~0.5B || trainable%: ~0.3
... {'loss': 2.1} ... {'loss': 1.2} ... {'eval_loss': 1.3}
```

`print_trainable_parameters()` ka output dekh ke Day 2 ka maths yaad karo: sirf chhota % train ho raha hai! 🎯

```python
# Cell 5: tuned model se baat karo
messages = [
    {"role": "system", "content": "Tum ShopKart ke support assistant ho. Chhota, polite, Hinglish me jawab do."},
    {"role": "user", "content": "Refund kitne din me aata hai?"},
]
prompt = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
inputs = tokenizer(prompt, return_tensors="pt").to(trainer.model.device)
out = trainer.model.generate(**inputs, max_new_tokens=100, do_sample=False)
print(tokenizer.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True))
```

### 🐛 Bug dhundho

Training ke baad model har jawab ke end me ruk hi nahi raha, bas bolta ja raha hai. 🗣️ Kya gadbad?

Jawab: Most likely **EOS (end-of-sequence) token** training data me sahi se nahi laga, ya training aur inference me alag chat template use hua. Fix: model ka apna `apply_chat_template` use karo (jo end token lagata hai) aur tokenizer ka `pad_token`/`eos_token` check karo.

### 🧪 Khud karo (Mission)

- [ ] Colab pe upar ka pipeline apne 30+ examples ke saath chalao. Loss curve ka screenshot lo.
- [ ] `r=8` aur `r=32` dono try karo. Trainable params aur final eval_loss note karo.
- [ ] `num_train_epochs=5` karke dekho: eval_loss kab badhne lagta hai?
- [ ] 🌶️ `target_modules="all-linear"` try karo (PEFT me supported hai, verify karein) aur trainable % compare karo.

> 💡 **Pro tip:** Colab session kabhi bhi disconnect ho sakta hai. `output_dir` ko Google Drive pe mount karke rakho (`from google.colab import drive; drive.mount('/content/drive')`) taaki checkpoints bache rahein.

✅ **Day 5 done?** → `python tracker/progress.py log L3-CH09 5 "Colab pe QLoRA SFT training"` 🔥

---

## 📅 Day 6: Evaluation, overfitting, forgetting, merging aur cost

### 📖 Samjho

**1. Before/After evaluation:** training ke baad "lag raha hai accha hai" kaafi nahi. **Same test set** pe base model aur tuned model dono chalao aur score compare karo.
- **Task metric:** classification ho to accuracy/F1; format ho to "valid JSON %"; style ho to keyword/rubric checks.
- **LLM-as-a-judge:** ek strong model rubric se dono answers grade kare (L3-CH11 me detail).
- **Human review:** 20-50 random outputs khud padho.
- **General ability check:** kuch generic sawal (maths, general knowledge) bhi poochho, taaki pata chale purani skills bachi hain.

**2. Overfitting:** model ne training examples **ratt** liye, naye sawalon pe kharab. Pehchaan: train loss girta jaaye, validation loss badhne lage. Ilaaj: kam epochs, zyada/diverse data, `lora_dropout`, chhota rank, early stopping.

**3. Catastrophic forgetting:** naya task seekhte hue model **purani skills bhool** jaata hai. Jaise exam ke liye sirf ek chapter ratta, baaki bhool gaye. 😵 LoRA isme madad karta hai (base weights frozen hain, adapter hata do to original model wapas), lekin merged/tuned model ka behaviour phir bhi bigad sakta hai. Bachav: chhota learning rate, kam epochs, training data me thoda general-purpose data mix karna, aur general eval set rakhna.

**4. Adapter merging:** inference ke waqt `W + B·A` alag-alag compute karna thoda extra kaam hai. **Merge** = `W_new = W + (α/r)·B·A` ek baar calculate karke normal model bana do. Fayda: no extra latency, normal model ki tarah deploy (vLLM, GGUF convert etc.). Nuksaan: adapter swap karne ki flexibility gayi, aur poora model size wapas.
- ⚠️ QLoRA ke case me 4-bit base pe directly merge karne se quality issues aa sakte hain; common practice hai base model ko fp16/bf16 me load karke adapter merge karna (docs verify karein).
- Alternative: merge mat karo, **multi-LoRA serving** use karo (ek base model + kai adapters, request ke hisaab se adapter). vLLM jaise servers ye support karte hain (verify karein).

**5. Cost:** fine-tuning ka cost sirf GPU nahi:
- GPU hours (Colab free/Pro, cloud GPU hourly rate)
- Data banana/label karna (sabse mehenga, insaan ka time!)
- Eval runs, hyperparameter experiments (usually 5-10 runs)
- **Hosting:** tuned model ko serve karne ka 24×7 GPU cost. API model pe sirf per-token pay karte ho.
- Maintenance: base model upgrade hua to dobara fine-tune.

### 💻 Code karo

**Part 1: Before vs after eval (stdlib)**

```python
# 📊 Before vs After: simple keyword-based eval
test_set = [
    {"q": "Refund kitne din me?", "must_have": ["5-7", "working days"]},
    {"q": "Size exchange?",       "must_have": ["7 din", "free"]},
    {"q": "Order track kaise?",   "must_have": ["order id"]},
]

base_answers = [
    "Refunds are usually processed according to company policy.",
    "Please contact customer care for exchange.",
    "You can track your order on the website using your order ID.",
]
tuned_answers = [
    "Pickup ke baad 5-7 working days me refund aa jayega. 💸",
    "Haan, 7 din ke andar size exchange free hai. 👕",
    "Order ID share karo, main tracking check karta hoon. 📦",
]

def score(answer, must_have):
    a = answer.lower()
    return sum(kw.lower() in a for kw in must_have) / len(must_have)

def evaluate(name, answers):
    scores = [score(ans, t["must_have"]) for ans, t in zip(answers, test_set)]
    print(f"{name:<6} scores={[round(s, 2) for s in scores]} avg={sum(scores)/len(scores):.2f}")

evaluate("BASE", base_answers)
evaluate("TUNED", tuned_answers)
```

**Output:**
```
BASE   scores=[0.0, 0.0, 1.0] avg=0.33
TUNED  scores=[1.0, 1.0, 1.0] avg=1.00
```

Real project me `base_answers` aur `tuned_answers` Day 5 ke `generate()` se aayenge. Keyword match ek simple metric hai; L3-CH11 me LLM-judge se better grading seekhoge.

**Part 2: Adapter merge (Colab)**

```python
# ⚠️ API badal sakti hai, official PEFT docs verify karein
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

base = AutoModelForCausalLM.from_pretrained(MODEL_ID, torch_dtype=torch.float16, device_map="auto")
model = PeftModel.from_pretrained(base, "shopkart-lora")   # adapter load
merged = model.merge_and_unload()                           # W + BA -> ek normal model
merged.save_pretrained("shopkart-merged")
AutoTokenizer.from_pretrained(MODEL_ID).save_pretrained("shopkart-merged")
```

**Part 3: Cost andaaza**

```python
gpu_rate_per_hour = 100      # ₹ (example value, apne cloud ka rate daalo)
hours_per_run, runs = 1.5, 6
label_hours, label_rate = 20, 500   # 20 ghante human labelling @ ₹500/ghanta (example)

train_cost = gpu_rate_per_hour * hours_per_run * runs
label_cost = label_hours * label_rate
print(f"GPU experiments: ₹{train_cost:,.0f}")
print(f"Data labelling : ₹{label_cost:,.0f}")
print(f"Total          : ₹{train_cost + label_cost:,.0f}  (hosting alag!)")
```

**Output:**
```
GPU experiments: ₹900
Data labelling : ₹10,000
Total          : ₹10,900  (hosting alag!)
```

Dekha? **Data GPU se mehenga** pada. Real projects me bhi aksar yahi hota hai. 💡

### 🧪 Khud karo (Mission)

- [ ] Apne 10-question test set pe base vs tuned model chalao aur score table banao.
- [ ] 5 general sawal ("2+2?", "India ki capital?", "ek haiku likho") dono models se poochho. Forgetting dikha?
- [ ] Adapter folder ka size (`du -sh shopkart-lora` Colab me) aur merged model ka size compare karo.
- [ ] 🌶️ Base model ke saath sirf **few-shot prompt** (5 examples) bhi same test set pe chalao. Kya fine-tuning ne prompting ko beat kiya? Agar nahi, to fine-tuning ki zaroorat thi?

> 💡 **Pro tip:** Har experiment ka record rakho: data version, r, alpha, lr, epochs, eval score. Ek simple CSV bhi chalega. Level 4 me ye MLflow/W&B jaise tools se hoga.

✅ **Day 6 done?** → `python tracker/progress.py log L3-CH09 6 "eval, forgetting, merge, cost"` 🔥

---

## ⚖️ Responsible AI corner

- **Data privacy:** training data me customer ke naam, phone, Aadhaar, email ho to model unhe **yaad** karke kisi aur ko bata sakta hai (memorization). Training se pehle PII hatao/mask karo. GDPR aur India DPDP Act 2023 me personal data ke use ke liye valid basis/consent zaroori hai (L3-CH13).
- **Bias amplify hota hai:** agar tumhare support transcripts me agent kuch customers se rude the, model wahi seekhega. Data audit karo.
- **License:** base model ka license (commercial use allowed? attribution?) aur data ka source dono check karo.
- **Safety tuning toot sakti hai:** research me dikha hai ki kuch hi examples pe fine-tuning model ki safety behaviour kamzor kar sakti hai. Fine-tune ke baad safety eval (harmful prompts pe refusal check) bhi chalao.
- **Model card likho:** base model, data, intended use, limitations, eval results.

---

## 📝 Complete Revision Notes

**Core definitions:**
- **Fine-tuning:** pre-trained model ko apne chhote dataset pe aur train karna, taaki behaviour/style/format/task skill badle.
- **SFT (Supervised Fine-Tuning):** (input, ideal output) pairs pe next-token loss se training.
- **Full fine-tuning:** saare weights update. Best quality, sabse mehenga (~16 bytes/param with Adam).
- **PEFT:** zyadatar weights freeze, sirf chhote extra params train (LoRA, QLoRA, adapters, prefix tuning).
- **LoRA:** `h = W·x + (α/r)·B·A·x`; `W` frozen, `B (d×r)`, `A (r×k)` trainable, `r` chhota. `B=0` init → shuru me model same.
- **QLoRA:** base model 4-bit NF4 me frozen + LoRA adapters (16-bit) train. Double quantization + paged optimizers.
- **Chat template:** messages list → model ke special-token format me string. Train aur inference dono me same.
- **Overfitting:** train loss ↓, val loss ↑. Model ratta maar raha hai.
- **Catastrophic forgetting:** naya task seekhte hue purani general skills kho dena.
- **Merging:** `W_new = W + (α/r)·B·A` ek baar compute karke normal model banana.

**Formulas:**
```
LoRA params per matrix = d·r + r·k        (full = d·k)
Example: d=k=4096, r=8 -> 65,536 vs 16,777,216 (0.39%)
Effective batch = per_device_batch × grad_accum_steps × num_gpus
Memory (rough): Full FT ~16 B/param · LoRA ~2 B/param base · QLoRA ~0.5 B/param base (+ activations)
```

**Cheat-sheet:**

| Cheez | Yaad rakho |
|---|---|
| Naye/badalte facts | RAG, fine-tune nahi |
| Style, format, narrow task, chhota sasta model | Fine-tune |
| Pehla step hamesha | Prompt baseline + eval set |
| `r` | 8-16 start; complex task pe bada |
| `lora_alpha` | Update ka scale; α/r multiply hota hai |
| `target_modules` | `q_proj, v_proj` minimum; "all-linear" zyada capacity |
| `BitsAndBytesConfig` | `load_in_4bit=True, bnb_4bit_quant_type="nf4"` |
| `SFTTrainer` | `model, args=SFTConfig(...), train_dataset, peft_config, processing_class` |
| Save | `trainer.save_model()` → sirf adapter (MBs) |
| Merge | `PeftModel.from_pretrained(base, path).merge_and_unload()` |
| Data format | JSONL, `{"messages": [...]}` |
| T4 GPU | fp16 (bf16 nahi) |

**Libraries:** `transformers` (model), `peft` (LoRA), `trl` (SFTTrainer), `bitsandbytes` (4-bit), `datasets` (data), `accelerate` (devices).

**⚠️ Common galtiyan:**
- Fine-tuning se company knowledge "daalne" ki koshish (RAG chahiye tha)
- Bina prompt baseline aur eval set ke fine-tune shuru karna
- Test examples training data me leak hona
- Training aur inference me alag chat template → kachra output / model rukta nahi
- Bahut zyada epochs → overfitting
- `A` aur `B` dono zero init (gradient zero, kuch nahi seekhta)
- T4 pe `bf16=True` lagana
- PII wala data bina cleaning ke train karna
- Sirf GPU cost ginna, data labelling aur hosting bhool jaana

**🔑 Yaad rakhne wali 5 baatein:**
1. Prompt → RAG → fine-tune: ladder upar se neeche, eval se decide.
2. Fine-tuning = behaviour, RAG = knowledge.
3. LoRA: `W` frozen, `ΔW = B·A` low-rank, ~0.1-1% params.
4. QLoRA: 4-bit NF4 base + LoRA = Colab pe bade models.
5. Data quality > quantity, aur before/after eval (task + general + safety) zaroori.

---

## 🧠 Quiz Time

**Q1.** Ek bank chahta hai ki chatbot unki **har mahine badalti** interest rates bataye. Fine-tune karein ya RAG?
<details><summary>Answer dekho 👀</summary>

**RAG.** Facts badalte rehte hain; RAG me document update karo, retraining nahi. Fine-tuned model purane rates confidently bol sakta hai.
</details>

**Q2.** `d = 1024, k = 1024, r = 4` pe LoRA ke kitne trainable params honge?
<details><summary>Answer dekho 👀</summary>

`d·r + r·k = 1024×4 + 4×1024 = 8,192` (full matrix ke 1,048,576 ka ~0.78%).
</details>

**Q3.** LoRA me `B` ko zero se kyun initialize karte hain?
<details><summary>Answer dekho 👀</summary>

Taaki shuru me `B·A = 0` ho aur model bilkul original jaisa behave kare. Training safe point se shuru hoti hai. `A` random rehta hai taaki gradients flow ho sakein.
</details>

**Q4.** QLoRA me training ke dauraan kaunse weights update hote hain: 4-bit base ya LoRA adapters?
<details><summary>Answer dekho 👀</summary>

Sirf **LoRA adapters**. 4-bit base frozen rehta hai; forward pass me compute dtype me dequantize hota hai, lekin update nahi.
</details>

**Q5.** Train loss: 1.8 → 0.9 → 0.3 → 0.1. Validation loss: 1.9 → 1.2 → 1.4 → 1.9. Kya ho raha hai, aur kab rokna chahiye tha?
<details><summary>Answer dekho 👀</summary>

**Overfitting.** Validation loss dusre checkpoint (1.2) ke baad badhne laga. Wahi best checkpoint hai (early stopping).
</details>

**Q6.** 🐛 Bug dhundho: Colab T4 pe `SFTConfig(bf16=True, ...)` lagaya aur error aaya. Kyun?
<details><summary>Answer dekho 👀</summary>

T4 GPU bf16 support nahi karta. `fp16=True` use karo (aur `bnb_4bit_compute_dtype=torch.float16`).
</details>

**Q7.** Fine-tuning ke baad model maths ke simple sawal galat karne laga. Is problem ka naam kya hai aur ek fix batao.
<details><summary>Answer dekho 👀</summary>

**Catastrophic forgetting.** Fix: kam epochs/learning rate, training data me general data mix, ya LoRA adapter ko unmerged rakh ke sirf relevant requests pe use karna.
</details>

**Q8.** Merge karne ka ek fayda aur ek nuksaan?
<details><summary>Answer dekho 👀</summary>

Fayda: inference me koi extra adapter compute nahi, normal model ki tarah deploy. Nuksaan: adapter swap ki flexibility khatam, aur poora model size store/serve karna padega.
</details>

---

## 👾 Boss Fight: "Apna Support Bot" Fine-tune + Report

**Mission:** Ek chhota instruct model QLoRA se fine-tune karo taaki wo tumhari chuni hui company/domain (jaise college canteen, ek fake e-commerce store) ke style me jawab de, aur ek proper before/after report banao.

**Steps:**
1. `projects/ch09-finetune/` folder banao.
2. `prepare_data.py`: kam se kam **150** clean chat examples (haath se + LLM se generate karke **review kiye hue**), dedupe, PII filter, 80/10/10 split.
3. `train.ipynb` (Colab): QLoRA + SFTTrainer, adapter save karo (Drive pe).
4. `evaluate.py`: test set pe base vs tuned vs base+few-shot, keyword/format score + 5 general-knowledge sawal (forgetting check).
5. `REPORT.md`: config table (model, r, alpha, lr, epochs), loss curve screenshot, results table, 3 achhe aur 3 kharab examples, cost estimate, aur "Kya fine-tuning worth tha?" ka honest conclusion.

**Done ki pehchaan (acceptance criteria):**
- [ ] Data me koi duplicate/khaali/PII example nahi (script check karta hai)
- [ ] Training chali aur adapter save hua (size REPORT me likha)
- [ ] Before/after table me teen systems compare hue
- [ ] Forgetting check ka result report me hai
- [ ] Notebook me koi API key/HF token hardcoded nahi

**🌶️ Bonus:** Adapter ko Hugging Face Hub pe (private repo) push karo aur ek model card likho, ya merged model ko L3-CH08 wale tool (jaise llama.cpp/Ollama, verify karein) se local chalao.

> Project ko `projects/ch09-finetune/` me rakho, README likho, commit + push karo.

> 🌟 **Signature Project unlock:** Ye fine-tuned tone **🎧 AI Customer Support Agent (#5) v2** me optional upgrade ki tarah lagao. [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Fine-tuning vs RAG kab? | RAG = fresh/private knowledge + citations. Fine-tune = style, format, narrow task, smaller/cheaper model. Aksar dono saath. Pehle prompt baseline. |
| LoRA kaise kaam karta hai? | `W` frozen, update `ΔW = B·A` low-rank (r chhota). Sirf A, B train. ~0.1-1% params, adapter MBs ka, merge karke zero extra latency. |
| QLoRA LoRA se kaise alag? | Base model 4-bit NF4 me quantize + frozen, double quantization, paged optimizers. Memory bahut kam, training thodi slow. |
| `r` aur `alpha` ka effect? | `r` = capacity (bada → zyada params, overfit risk). Update ko α/r se scale karte hain, to α effectively update ka "volume" hai. |
| Catastrophic forgetting kaise rokoge? | Kam lr/epochs, general data mix, LoRA (base frozen), general + safety eval set. |
| Dataset kitna bada chahiye? | Task pe depend; narrow tasks pe kuch sau high-quality examples bhi kaam karte hain. Quality, diversity, consistency > size. |
| Fine-tuned model ko evaluate kaise karoge? | Held-out test set pe task metric, LLM-judge rubric, human review, general benchmark sample, safety prompts; base aur few-shot baseline se compare. |

**🏛️ System design: "Hamare 200 enterprise clients hain, har client apni tone me email drafts chahta hai. Design karo."**

Walkthrough:
1. **Requirements:** 200 tenants, har ek ki tone alag, latency < 2s, data isolation (ek client ka data dusre ke adapter me nahi).
2. **Baseline:** pehle ek strong API model + per-client system prompt + few-shot examples (prompt caching se sasta). Eval set per client.
3. **Agar baseline fail ho / cost zyada:** ek open-source base model + **per-client LoRA adapter** (har adapter kuch MB). 200 full models ke bajaye 1 base + 200 adapters.
4. **Serving:** multi-LoRA capable server (vLLM jaisa, verify karein), request me `tenant_id` → sahi adapter. Hot adapters GPU me cache, baaki disk pe.
5. **Training pipeline:** client data → PII scrub → dataset versioning → QLoRA job → eval gate (score threshold pass ho tabhi deploy) → adapter registry.
6. **Monitoring:** per-tenant quality (thumbs up/down), drift, cost per tenant.
7. **Trade-off batao:** adapters = flexibility + isolation; merged per-client models = thoda fast lekin 200× storage/GPU.

---

## 🌍 Real Duniya me

- **Customer support (e-commerce, telecom GCCs):** chhota model fine-tuned on past tickets for **intent classification + reply drafting**; facts (order status, policy) RAG/tools se. Bada API model sirf mushkil cases pe (routing).
- **Code assistants:** companies apne internal code style/framework pe models adapt karti hain; zyadatar ab RAG over codebase + kabhi-kabhi fine-tune.
- **Healthcare/BFSI:** data on-prem rehna chahiye (compliance), isliye open-source model + LoRA apne servers pe.
- **Architecture:**
  ```
  Raw data → PII scrub → curate/label → JSONL (versioned)
        → QLoRA training job (GPU) → eval gate (task + general + safety)
        → adapter registry → multi-LoRA serving → monitoring + feedback → next dataset
  ```

---

## 📚 Free Resources

- **LoRA paper:** Hu et al., 2021, "LoRA: Low-Rank Adaptation of Large Language Models" — https://arxiv.org/abs/2106.09685
- **QLoRA paper:** Dettmers et al., 2023, "QLoRA: Efficient Finetuning of Quantized LLMs" — https://arxiv.org/abs/2305.14314
- **Hugging Face PEFT docs:** https://huggingface.co/docs/peft
- **Hugging Face TRL docs (SFTTrainer):** https://huggingface.co/docs/trl
- **Hugging Face LLM Course** (fine-tuning chapters): https://huggingface.co/learn
- **DeepLearning.AI short course "Finetuning Large Language Models"** (search karein)
- **LIMA paper:** "LIMA: Less Is More for Alignment" (Zhou et al., 2023), arXiv pe search karein

---

## ✅ Chapter Checklist

- [ ] Prompt vs RAG vs fine-tune decision ladder samajh aaya
- [ ] Full fine-tuning vs PEFT ka fark
- [ ] LoRA formula `W + (α/r)·B·A` aur param-count math khud kar sakta hoon
- [ ] QLoRA ke 3 ideas (NF4, double quant, paged optimizers)
- [ ] Chat-format JSONL dataset bana ke clean kiya
- [ ] Colab pe QLoRA SFT training chalayi
- [ ] Before/after eval + forgetting check kiya
- [ ] Adapter merge aur cost samjha
- [ ] Boss Fight report GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════════╗
   🎉  🎛️ FINE-TUNE TUNER  UNLOCKED!  🎉
   +220 XP  ·  Chapter L3-CH09 complete
╚══════════════════════════════════════════╝
```

```bash
python tracker/progress.py done L3-CH09
git add . && git commit -m "Complete L3-CH09: Fine-tuning LoRA QLoRA PEFT" && git push
```

## ⏭️ Agle Chapter me...

Ab tak tumhare AI ne sirf **padha** aur **likha** hai. 📝 Lekin asli duniya me log bill ki photo bhejte hain, chart ka screenshot daalte hain, aur voice note pe sawal poochte hain. Agle chapter me tumhara AI **dekhna aur sunna** seekhega: invoice ki photo se JSON, aur ek voice bot jo bolke jawab de! 👁️🎙️

👉 [L3-CH10: Multimodal: Vision aur Speech](ch10-multimodal-vision-speech.md)

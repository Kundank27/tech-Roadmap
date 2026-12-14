# 👀 L2-CH10: Transformers aur Attention

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 👀 Attention Seeker · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** NumPy me khud scaled dot-product attention, causal mask, multi-head attention aur positional encoding likh paoge, aur interview me Transformer ka poora architecture (encoder vs decoder, BERT vs GPT) whiteboard pe samjha paoge.
> 📌 **Pehle ye aana chahiye:** [L2-CH09: Tokens aur Embeddings](ch09-tokens-aur-embeddings.md), [L2-CH05: Neural Networks](ch05-neural-networks.md), [L2-CH01: NumPy](ch01-numpy.md)

---

## 🎬 Kahani: Class ka sabse smart student kaun? 🧑‍🎓

Teacher board pe likhti hai: *"Rahul ne bank se paise nikaale aur phir nadi ke kinare baith ke chai pi."*

Do tarah ke students hain:

**Student A (RNN):** Sentence ek-ek word padhta hai, aur har word ke baad apni copy me ek line ka summary likhta hai, purana summary mita ke. Jab tak "chai" tak pahunchta hai, use yaad hi nahi ki shuru me "Rahul" tha. 😵 Aur wo tez bhi nahi padh sakta, kyunki agla word tabhi padhega jab pichla khatam ho.

**Student B (Transformer):** Poora sentence **ek saath** dekhta hai. Har word ke liye khud se poochta hai: *"Is word ko samajhne ke liye mujhe baaki kaunse words pe dhyaan dena chahiye?"* "bank" ke liye "paise" pe dhyaan. "kinare" ke liye "nadi" pe dhyaan. 🎯

Student B ka ye superpower hai **Attention**. Aur 2017 me Google ke ek paper ne kaha: **"Attention Is All You Need."** Bas, wahi paper aaj ke GPT, Claude, Gemini, Llama sabka baap hai. 👑

Is chapter me hum yahi seekhenge, aur attention ko **khud NumPy me likhenge**. 💪

---

## 📅 Day 1: RNN kyun haara, aur Attention ka idea (YouTube search analogy)

### 📖 Samjho

#### Sequence data aur RNN

Text, audio, stock prices: ye **sequence** data hai, jahan order matter karta hai. ("Dog bites man" ≠ "Man bites dog" 🐕)

Transformers se pehle sequence ke liye **RNN (Recurrent Neural Network)** aur uske upgraded versions **LSTM / GRU** use hote the. RNN kaise kaam karta hai:

```
h₁ = f(x₁, h₀)
h₂ = f(x₂, h₁)
h₃ = f(x₃, h₂)   ... har step pe naya "hidden state" (yaaddasht) pichle se banta hai
```

`h` ek fixed-size vector hai: poore sentence ki **yaaddasht ek chhote dabbe me**.

#### RNN ki 3 badi problems

1. **Sequential = slow 🐢:** `h₃` tab tak nahi ban sakta jab tak `h₂` na bane. GPU ke hazaaron cores bekaar baithe rehte hain. 1 lakh words ki book = 1 lakh steps, ek ke baad ek.
2. **Lambi dependency bhool jaata hai 🧠💨:** Har step pe purani info thodi-thodi dilute hoti hai. Training me ye **vanishing gradient** ban jaata hai (L2-CH04 yaad karo: chhote numbers baar-baar multiply = almost zero gradient). LSTM ne gates se ise kuch had tak sudhara, lekin poora nahi.
3. **Bottleneck 🍾:** Poore sentence ka meaning ek fixed vector me ghusana. Jaise poori movie ki kahani ek tweet me.

#### Attention ka idea: YouTube search 🔍

Socho tum YouTube pe search karte ho "easy paneer recipe":

| YouTube | Attention me naam | Kaam |
|---|---|---|
| Tumhari search query | **Query (Q)** | "Mujhe kya chahiye?" |
| Har video ka title/tags | **Key (K)** | "Main kis baare me hoon?" |
| Video ka actual content | **Value (V)** | "Match hua to main ye dunga" |

YouTube har video ke **key** ko tumhari **query** se match karta hai (score), best match wale videos ko zyada importance deta hai, aur tumhe unka **content (value)** dikhata hai.

Attention me har token ye karta hai: apni **query** baaki saare tokens ki **keys** se match karta hai, scores ko percentages (weights) me badalta hai, aur un weights se saare tokens ki **values** ka **weighted average** leta hai. Wahi us token ka naya, **context-aware** meaning ban jaata hai.

**Library analogy 📚:** Query = tumhara sawaal librarian ko. Keys = har kitaab ke spine pe likha topic. Values = kitaab ke andar ka gyaan. Fark sirf ye hai ki attention ek kitaab nahi chunta, **sab kitaabon se thoda-thoda** padhta hai, matching ke hisaab se (soft lookup).

**Self-attention** = jab Q, K, V teeno **same sentence** se aate hain. Har word sentence ke baaki words pe dhyaan deta hai.

**Kyun ye RNN ko harata hai:**
- Har token **seedha** har doosre token ko dekhta hai (distance 1 step, chahe 1000 words door ho).
- Saare tokens ka attention **ek saath** matrix multiplication se nikalta hai → GPU pe parallel → super fast training. ⚡

### 💻 Code karo

RNN ki "bhoolne" wali problem ka simplified simulation (`projects/ch10/rnn_memory.py`):

```python
# 🐢 RNN ki yaaddasht: pehle word ka asar har step pe ghat-ta jaata hai
memory_of_first_word = 1.0
keep = 0.6   # har step pe purani yaad ka sirf 60% bachta hai (simplified)

for step in range(1, 31):
    memory_of_first_word *= keep
    if step in (1, 5, 10, 20, 30):
        print(f"Step {step:2}: pehle word ki yaad = {memory_of_first_word:.8f}")
```

**Output:**
```
Step  1: pehle word ki yaad = 0.60000000
Step  5: pehle word ki yaad = 0.07776000
Step 10: pehle word ki yaad = 0.00604662
Step 20: pehle word ki yaad = 0.00003656
Step 30: pehle word ki yaad = 0.00000022
```

30 words baad pehle word ka asar almost zero! 😱 (Ye real RNN ka exact maths nahi, lekin vanishing ka intuition yahi hai.) Attention me pehla aur 30va word **seedha** connected hain.

### 🧪 Khud karo (Mission)

- [ ] `keep = 0.9` aur `keep = 1.1` karke chalao. 1.1 pe kya hua? (Isse **exploding** gradient kehte hain 💥)
- [ ] Apne words me likho: Query, Key, Value ko **Swiggy search** ki analogy se samjhao ("biryani near me").
- [ ] Ek sentence lo: *"Virat ne ball ko itni zor se maara ki wo stadium ke bahar chali gayi."* "wo" kis pe attention dega? "maara" kis pe? Arrows bana ke copy me draw karo. ✏️
- [ ] 🌶️ Socho aur likho: agar attention har token ko har token se compare karta hai, to 1000 tokens pe kitne comparisons? 1,00,000 tokens pe? (Hint: n²). Ye Transformer ki kamzori kyun hai?

> 💡 **Fun fact:** "Attention Is All You Need" paper ke 8 authors the, aur unme se lagbhag sabne baad me apni AI companies shuru ki ya badi labs join ki. Ek paper ne poori industry badal di! 📄🚀

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH10 1 "RNN ki problems, Q/K/V intuition"` 🔥

---

## 📅 Day 2: Softmax + Scaled Dot-Product Attention (haath se aur NumPy se)

### 📖 Samjho

#### Step 1: Softmax (scores → percentages)

**Softmax** kisi bhi numbers ki list ko **probabilities** me badalta hai: sab positive, total = 1.

```
softmax(xᵢ) = e^(xᵢ) / Σⱼ e^(xⱼ)
```

Example: scores `[2, 1, 0.1]` → `e²=7.39, e¹=2.72, e^0.1=1.11` → total 11.22 → `[0.659, 0.242, 0.099]`.

Bada score aur bada ho jaata hai (exponential ki wajah se), chhota aur chhota. Jaise class me topper ko sabse zyada "attention" milta hai. 🏆

**Numerical stability trick:** `e^1000` = overflow (infinity)! Isliye pehle saare scores me se max minus karte hain. Answer same rehta hai (kyunki numerator aur denominator dono me `e^(-max)` cancel ho jaata hai), lekin numbers safe rehte hain.

#### Step 2: Attention formula ⭐ (ye yaad karna hai!)

```
Attention(Q, K, V) = softmax( Q · Kᵀ / √d_k ) · V
```

Tod ke samjho:
1. **`Q · Kᵀ`** → har query ka har key ke saath dot product = **similarity score**. Shape `(n, n)` agar n tokens.
2. **`/ √d_k`** → **scaling**. `d_k` = key vector ki dimension. Bade dimension me dot products bahut bade ho jaate hain → softmax ek token pe ~1.0 aur baaki pe ~0 de deta hai ("saturate") → gradients almost zero → training atak jaati hai. `√d_k` se divide karke numbers controlled rehte hain.
3. **`softmax(...)`** → har row ko weights me badlo (row ka sum = 1).
4. **`· V`** → weights se values ka **weighted average**. Yahi output.

#### Worked example (haath se) ✍️

Do sentences: *"river bank"* aur *"money bank"*. Hum dekhenge "bank" ka meaning context se kaise badalta hai. Features = `[paani-wala, paisa-wala]`.

| Token | Key (main kis baare me) | Value (main kya meaning dunga) |
|---|---|---|
| river | `[4, 0]` | `[1, 0]` |
| money | `[0, 4]` | `[0, 1]` |
| bank | `[1, 1]` | `[0.5, 0.5]` (confused!) |

"bank" ki query = `[1, 1]` ("paani ya paisa, jo bhi aas-paas ho"). `d_k = 2`, `√2 ≈ 1.414`.

**Sentence "river bank":**
- score(bank→river) = `[1,1]·[4,0]` / 1.414 = 4/1.414 = **2.83**
- score(bank→bank) = `[1,1]·[1,1]` / 1.414 = 2/1.414 = **1.41**
- softmax: `e^2.83 = 16.9`, `e^1.41 = 4.1` → weights **[0.80, 0.20]**
- output = 0.80 × `[1, 0]` + 0.20 × `[0.5, 0.5]` = **`[0.9, 0.1]`** → bank ab 90% "paani wala" 🏞️

**Sentence "money bank":** same maths, river ki jagah money → output **`[0.1, 0.9]`** → 90% "paisa wala" 🏦

Same word, same starting vector, lekin context ne meaning badal diya! Yahi **contextual embedding** hai jo word2vec nahi kar sakta tha.

### 💻 Code karo

`projects/ch10/softmax.py`:

```python
import numpy as np

def softmax(x, axis=-1):
    x = x - x.max(axis=axis, keepdims=True)   # numerical stability trick
    e = np.exp(x)
    return e / e.sum(axis=axis, keepdims=True)

scores = np.array([2.0, 1.0, 0.1])
print("softmax:", softmax(scores).round(3), "sum =", softmax(scores).sum().round(3))
print("big numbers:", softmax(np.array([1000.0, 999.0])).round(3))
print("scaled x10 :", softmax(scores * 10).round(3))
```

**Output:**
```
softmax: [0.659 0.242 0.099] sum = 1.0
big numbers: [0.731 0.269]
scaled x10 : [1. 0. 0.]
```

Last line dekho: scores 10x bade kiye to softmax ne **saara weight ek token** ko de diya. Yahi wajah hai `√d_k` scaling ki. 🎯

`projects/ch10/attention_bank.py`:

```python
# 👀 Scaled dot-product attention, NumPy me
import numpy as np
np.set_printoptions(precision=2, suppress=True)

def softmax(x, axis=-1):
    x = x - x.max(axis=axis, keepdims=True)
    e = np.exp(x)
    return e / e.sum(axis=axis, keepdims=True)

def attention(Q, K, V, mask=None):
    d_k = Q.shape[-1]
    scores = Q @ K.T / np.sqrt(d_k)            # (seq, seq): kaun kisko kitna dekhe
    if mask is not None:
        scores = np.where(mask, scores, -1e9)  # mask=False wali jagah "band"
    weights = softmax(scores, axis=-1)         # har row ka sum = 1
    return weights @ V, weights

# Features: [paani-wala, paisa-wala]
# Key = "main kis cheez ke baare me hoon", Value = "main kya meaning dunga"
emb = {
    "river": {"k": [4.0, 0.0], "v": [1.0, 0.0]},
    "money": {"k": [0.0, 4.0], "v": [0.0, 1.0]},
    "bank":  {"k": [1.0, 1.0], "v": [0.5, 0.5]},
}
bank_query = [1.0, 1.0]   # bank poochta hai: "paani ya paisa? jo bhi aas-paas ho"

for sentence in (["river", "bank"], ["money", "bank"]):
    K = np.array([emb[t]["k"] for t in sentence])
    V = np.array([emb[t]["v"] for t in sentence])
    Q = np.array([bank_query])                 # sirf 'bank' ki query
    out, w = attention(Q, K, V)
    print(" ".join(sentence), "| weights:", w[0], "| bank ka naya meaning [paani, paisa]:", out[0])
```

**Output:**
```
river bank | weights: [0.8 0.2] | bank ka naya meaning [paani, paisa]: [0.9 0.1]
money bank | weights: [0.8 0.2] | bank ka naya meaning [paani, paisa]: [0.1 0.9]
```

Haath wala answer aur code wala answer match! 🎉 Tumne abhi wahi formula chalaya jo GPT ke har layer me arabon baar chalta hai.

### 🧪 Khud karo (Mission)

- [ ] Haath se `softmax([3, 0])` nikaalo (e³ ≈ 20.1), phir code se check karo.
- [ ] `emb` me `"boat"` add karo (key `[3, 0]`, value `[1, 0]`) aur sentence `["boat", "money", "bank"]` pe chalao. Bank ka meaning kya bana? Kyun?
- [ ] `/ np.sqrt(d_k)` hata ke chalao. Weights kitne badle?
- [ ] 🌶️ `softmax` se `x - x.max()` wali line hata do aur `np.array([1000.0, 999.0])` pe chalao. Kya aaya? (`nan` + warning). Yahi numerical stability hai.

> 💡 **Pro tip:** Interview me attention formula **likh ke** samjhana: `softmax(QKᵀ/√d_k)V`. Aur "√d_k kyun?" ka jawab tayyar rakho: "dot products ka variance d_k ke saath badhta hai; scaling softmax ko saturate hone se bachati hai." Ye favourite follow-up hai. 🎯

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH10 2 "softmax, scaled dot-product attention haath se + NumPy"` 🔥

---

## 📅 Day 3: Self-Attention with learned W matrices + Causal Mask

### 📖 Samjho

Kal humne Q, K, V haath se banaye. Real Transformer me ye **learn** hote hain:

```
Q = X · W_Q      K = X · W_K      V = X · W_V
```

- `X` = input embeddings, shape `(seq_len, d_model)` (jaise 4 tokens × 8 dims)
- `W_Q, W_K, W_V` = **trainable weight matrices**, shape `(d_model, d_k)`. Training (backprop, L2-CH04) inhe aisa set karti hai ki useful attention patterns ban sakein.

**Kyun teen alag matrices?** Ek hi word ke teen "roles" hain. Shaadi me ek hi insaan: guest list me naam (key), khud kisi ko dhoondh raha (query), aur gift jo laaya (value). 🎁 Alag projections model ko flexibility dete hain.

#### Causal mask: "future dekhna mana hai" 🙈

GPT jaise models **next token predict** karte hain. Training me agar token 3 ko token 4 dikh gaya, to wo cheating hai (exam me answer key dekhna 📝).

**Causal mask** (look-ahead mask) ek lower-triangular matrix hai:

```
           Main  chai  peeta  hoon
Main     [  1     0     0     0  ]
chai     [  1     1     0     0  ]
peeta    [  1     1     1     0  ]
hoon     [  1     1     1     1  ]
```

`0` wali jagah score ko `-∞` (practically `-1e9`) kar do. `e^(-∞) = 0`, to softmax ke baad un tokens ka weight **zero**. Har token sirf apne aur pichle tokens ko dekh sakta hai.

- **Decoder (GPT, Claude, Llama)** → causal mask lagta hai.
- **Encoder (BERT)** → koi causal mask nahi, har token dono taraf dekhta hai (bidirectional). Sirf **padding mask** lagta hai (batch me chhote sentences ko barabar karne ke liye daale `<pad>` tokens ko ignore karna).

**Shapes yaad rakho (interview me poochte hain):**

| Cheez | Shape |
|---|---|
| X | `(n, d_model)` |
| W_Q, W_K, W_V | `(d_model, d_k)` |
| Q, K, V | `(n, d_k)` |
| Q·Kᵀ (scores, weights) | `(n, n)` ← isi ki wajah se O(n²) |
| Output | `(n, d_k)` |

**Complexity:** scores matrix `n × n` hai, to time aur memory **O(n² · d)**. Context window 2x karo = attention ka kaam ~4x. Isliye lambe context mehnge hote hain, aur FlashAttention jaise optimizations bane (naam yaad rakho, Level 4 me).

### 💻 Code karo

`projects/ch10/self_attention.py`:

```python
# 🧮 Full self-attention: X -> Q, K, V (learned matrices) + causal mask
import numpy as np
np.set_printoptions(precision=2, suppress=True)
rng = np.random.default_rng(42)

def softmax(x, axis=-1):
    x = x - x.max(axis=axis, keepdims=True)
    e = np.exp(x)
    return e / e.sum(axis=axis, keepdims=True)

def attention(Q, K, V, mask=None):
    d_k = Q.shape[-1]
    scores = Q @ K.T / np.sqrt(d_k)
    if mask is not None:
        scores = np.where(mask, scores, -1e9)
    weights = softmax(scores, axis=-1)
    return weights @ V, weights

seq_len, d_model, d_k = 4, 8, 4          # 4 tokens, 8-dim embeddings
X = rng.normal(size=(seq_len, d_model))   # "Main chai peeta hoon" ke embeddings (random)

W_q = rng.normal(size=(d_model, d_k))     # ye teeno training se seekhe jaate hain
W_k = rng.normal(size=(d_model, d_k))
W_v = rng.normal(size=(d_model, d_k))
Q, K, V = X @ W_q, X @ W_k, X @ W_v
print("Shapes: X", X.shape, "Q", Q.shape, "K", K.shape, "V", V.shape)

# Causal mask: token i sirf 0..i tak dekh sakta hai (future nahi)
causal = np.tril(np.ones((seq_len, seq_len), dtype=bool))
print("Causal mask:\n", causal.astype(int))

out, w = attention(Q, K, V, mask=causal)
print("Weights (upper triangle = 0):\n", w)
print("Row sums:", w.sum(axis=1))
print("Output shape:", out.shape)
```

**Output:**
```
Shapes: X (4, 8) Q (4, 4) K (4, 4) V (4, 4)
Causal mask:
 [[1 0 0 0]
 [1 1 0 0]
 [1 1 1 0]
 [1 1 1 1]]
Weights (upper triangle = 0):
 [[1.   0.   0.   0.  ]
 [0.65 0.35 0.   0.  ]
 [0.49 0.15 0.36 0.  ]
 [0.28 0.34 0.28 0.09]]
Row sums: [1. 1. 1. 1.]
Output shape: (4, 4)
```

Pehla token sirf khud ko dekh sakta hai (weight 1.0). Aakhri token sabko. Upar ka triangle poora zero: future band! 🔒 (Random weights hain, isliye ye numbers koi "meaning" nahi rakhte; training ke baad patterns meaningful bante hain.)

### 🐛 Bug dhundho

```python
scores = Q @ K / np.sqrt(d_k)
```

`ValueError: matmul: Input operand 1 has a mismatch...` ya galat shape. Kyun? `K` ka **transpose** (`K.T`) bhool gaye. `(n, d_k) @ (n, d_k)` multiply nahi hota; `(n, d_k) @ (d_k, n)` = `(n, n)` ✅

### 🧪 Khud karo (Mission)

- [ ] `mask=None` karke chalao (encoder/BERT style). Weights matrix kaisa dikhta hai?
- [ ] `seq_len = 6` karo aur check karo ki causal mask aur weights ka shape automatically sahi aata hai.
- [ ] Ek **padding mask** banao: maan lo last 2 tokens `<pad>` hain, to koi bhi token unhe na dekhe (columns 4, 5 = False). Causal mask ke saath `&` se combine karo.
- [ ] 🌶️ `seq_len` = 100, 1000, 4000 ke liye `scores` matrix ka memory size (`scores.nbytes / 1e6` MB) print karo. n² ka asar dekho. 📈

> 💡 **Fun fact:** Training ke dauraan causal mask ki wajah se GPT ek hi sentence se **n training examples** ek saath seekh leta hai: "Main → chai", "Main chai → peeta", "Main chai peeta → hoon". Sab parallel! ⚡

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH10 3 "self-attention with W_Q/W_K/W_V, causal mask"` 🔥

---

## 📅 Day 4: Multi-Head Attention, Positional Encoding aur Transformer Block

### 📖 Samjho

#### Multi-head attention: ek se bhale anek 👥

Ek attention "head" ek tarah ka relationship pakadta hai. Lekin sentence me kai relationships hain: grammar (subject-verb), reference ("wo" → "Virat"), topic, tense...

**Multi-head** = kai attention heads **parallel** me, har ek ke apne `W_Q, W_K, W_V`. Jaise cricket match ko 8 alag cameras record karein: ek batsman pe, ek fielder pe, ek crowd pe. 🎥 Sabko jod ke poori picture.

```
head_i = Attention(X·W_Qᵢ, X·W_Kᵢ, X·W_Vᵢ)
MultiHead(X) = Concat(head_1, ..., head_h) · W_O
```

- `d_head = d_model / h` (jaise d_model 512, 8 heads → har head 64 dims). Isliye total compute ek bade head jitna hi rehta hai.
- `W_O` = output projection, sab heads ki info mix karta hai.

#### Positional encoding: order ka sense 📍

Attention ek **set** jaisa kaam karta hai: "Dog bites man" aur "Man bites dog" ke tokens same hain, to bina extra info ke attention ko order pata hi nahi chalega! 😲

Solution: har token ke embedding me uski **position ki jaankari jod do**.

**Sinusoidal positional encoding** (original paper):
```
PE(pos, 2i)   = sin(pos / 10000^(2i/d_model))
PE(pos, 2i+1) = cos(pos / 10000^(2i/d_model))
```
Har position ko sin/cos waves ke alag-alag frequency ka ek unique "fingerprint" milta hai, jaise ghadi ki second, minute, hour ki suiyan milke exact time batati hain. 🕰️

Aur options: **learned positional embeddings** (BERT, GPT-2: position ke liye bhi ek embedding table) aur **RoPE (Rotary Position Embedding)** jo aajkal ke zyaadatar open LLMs (jaise Llama family) use karte hain: Q aur K vectors ko position ke hisaab se "rotate" karta hai.

`X = token_embedding + positional_encoding` (simple addition!)

#### Ek Transformer block ke andar 🧱

```
x ──► [Multi-Head Attention] ──► (+ x) ──► LayerNorm ──► [Feed-Forward NN] ──► (+) ──► LayerNorm ──► next block
       └────── residual ──────┘                           └──── residual ────┘
```

1. **Multi-head (self-)attention:** tokens aapas me baat karte hain ("communication").
2. **Residual connection (`x + sublayer(x)`):** original input ko shortcut se aage bhejo. Deep networks me gradient ko seedha raasta milta hai (vanishing gradient se bachav). Highway ka flyover jaisa. 🛣️
3. **LayerNorm:** har token vector ko normalize karta hai (mean 0, variance 1 ke aas-paas) taaki training stable rahe. (Original paper me sublayer ke baad; modern GPT-style models me aksar pehle lagta hai, "pre-norm".)
4. **Feed-Forward Network (FFN/MLP):** har token pe alag se chhota 2-layer network (`d_model → 4·d_model → d_model`, beech me activation jaise GELU). Ye har token ka "sochna" hai ("computation"). Model ke zyaadatar parameters yahin hote hain.

Ye block **N baar stack** hota hai (GPT-2 small me 12, bade models me 80-100+). Upar ke layers zyada abstract meaning pakadte hain.

### 💻 Code karo

`projects/ch10/multi_head.py`:

```python
# 🧠 Multi-head attention + sinusoidal positional encoding
import numpy as np
np.set_printoptions(precision=2, suppress=True)
rng = np.random.default_rng(0)

def softmax(x, axis=-1):
    x = x - x.max(axis=axis, keepdims=True)
    e = np.exp(x)
    return e / e.sum(axis=axis, keepdims=True)

def attention(Q, K, V, mask=None):
    scores = Q @ K.T / np.sqrt(Q.shape[-1])
    if mask is not None:
        scores = np.where(mask, scores, -1e9)
    w = softmax(scores)
    return w @ V

def positional_encoding(seq_len, d_model):
    pos = np.arange(seq_len)[:, None]                 # (seq, 1)
    i = np.arange(d_model)[None, :]                   # (1, d)
    angle = pos / np.power(10000, (2 * (i // 2)) / d_model)
    pe = np.zeros((seq_len, d_model))
    pe[:, 0::2] = np.sin(angle[:, 0::2])              # even dims: sin
    pe[:, 1::2] = np.cos(angle[:, 1::2])              # odd dims: cos
    return pe

def multi_head_attention(X, n_heads, mask=None):
    seq_len, d_model = X.shape
    d_head = d_model // n_heads
    heads = []
    for h in range(n_heads):
        W_q, W_k, W_v = (rng.normal(size=(d_model, d_head)) / np.sqrt(d_model) for _ in range(3))
        heads.append(attention(X @ W_q, X @ W_k, X @ W_v, mask))
    concat = np.concatenate(heads, axis=-1)           # (seq, n_heads * d_head) = (seq, d_model)
    W_o = rng.normal(size=(d_model, d_model)) / np.sqrt(d_model)
    return concat @ W_o

seq_len, d_model = 5, 8
token_emb = rng.normal(size=(seq_len, d_model))
pe = positional_encoding(seq_len, d_model)
print("PE row 0:", pe[0])
print("PE row 1:", pe[1])
X = token_emb + pe                                    # position ki jaankari jod di
mask = np.tril(np.ones((seq_len, seq_len), dtype=bool))
out = multi_head_attention(X, n_heads=2, mask=mask)
print("Input:", X.shape, "-> Multi-head output:", out.shape)
```

**Output:**
```
PE row 0: [0. 1. 0. 1. 0. 1. 0. 1.]
PE row 1: [0.84 0.54 0.1  1.   0.01 1.   0.   1.  ]
Input: (5, 8) -> Multi-head output: (5, 8)
```

Notice: input aur output ka **shape same** `(5, 8)`. Isi wajah se blocks ko ek ke upar ek stack kar sakte hain (aur residual `x + out` possible hai). 🧱

> ⚠️ Ye teaching code hai: real implementation me weights ek baar bante hain (har call pe naye random nahi), saare heads ek bade matrix multiply me batch hote hain, aur PyTorch me `torch.nn.MultiheadAttention` / `F.scaled_dot_product_attention` jaise ready functions hain (PyTorch docs verify karein).

### 🧪 Khud karo (Mission)

- [ ] `n_heads=4` karke chalao. `d_head` kitna bana? Output shape?
- [ ] Ek `layer_norm(x)` function likho: `(x - x.mean(-1, keepdims=True)) / (x.std(-1, keepdims=True) + 1e-5)` aur `layer_norm(X + out)` (residual + norm) ka shape print karo.
- [ ] Ek `feed_forward(x)` likho: `W1 (8×32)`, ReLU, `W2 (32×8)`. Ab poora **ek transformer block** function banao: attention → add & norm → FFN → add & norm.
- [ ] 🌶️ `positional_encoding(50, 16)` ka matplotlib `imshow` heatmap banao. Waves dikhti hain? 🌊

> 💡 **Pro tip:** GPT-3 (175B params) me 96 layers aur 96 heads the (paper: "Language Models are Few-Shot Learners", 2020). Har head ka size 128. Ye numbers interview me "scale" ka idea dene ke liye kaam aate hain.

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH10 4 "multi-head, positional encoding, transformer block"` 🔥

---

## 📅 Day 5: Encoder vs Decoder (BERT vs GPT) + Poori Architecture

### 📖 Samjho

Original Transformer (2017) translation ke liye bana tha (English → German), aur uske **do hisse** the:

| Part | Kaam | Attention type |
|---|---|---|
| **Encoder** | Input sentence ko padh ke samajhna | Bidirectional self-attention (koi causal mask nahi) |
| **Decoder** | Output sentence ek-ek token likhna | Causal (masked) self-attention + **cross-attention** (decoder ki queries, encoder ki keys/values) |

**Cross-attention:** Q decoder se, K aur V encoder se. Jaise translator likhte waqt baar-baar original text pe nazar daalta hai. 👀📄

Baad me teen families bani:

| Family | Example | Kaise train hua | Best for |
|---|---|---|---|
| **Encoder-only** | BERT, RoBERTa | **Masked Language Modeling:** sentence ke 15% tokens chhupao, model guess kare ("Main [MASK] peeta hoon" → chai) | Classification, NER, embeddings, search (samajhna) |
| **Decoder-only** | GPT series, Claude, Llama, Gemini (largely) | **Next-token prediction** with causal mask | Text generation, chat, code (likhna) |
| **Encoder-decoder** | T5, BART, original Transformer | Input → output (seq2seq) | Translation, summarization |

**Analogy:** BERT = **exam checker** jo poori answer sheet ek saath padh ke samajhta hai. GPT = **kahani sunane wala** jo ek-ek word bolta hai aur sirf jo bol chuka hai wahi yaad rakh sakta hai. 📖🗣️

Aaj ke chat LLMs zyaadatar **decoder-only** hain, kyunki ye simple hai, bahut achha scale hota hai, aur generation + understanding dono kar leta hai (bina label wale internet text pe next-token training se).

#### Poori decoder-only (GPT-style) pipeline 🏭

```
"Main chai"  ──► Tokenizer ──► [IDs] ──► Token Embedding + Positional info
                                               │
                                     ┌─────────▼──────────┐
                                     │ Transformer Block  │  × N layers
                                     │ (masked MHA + FFN, │
                                     │  residual + norm)  │
                                     └─────────┬──────────┘
                                               ▼
                         Final LayerNorm ──► Linear (d_model → vocab_size) ──► softmax
                                               ▼
                         Har vocab token ki probability: "peeta" 0.41, "pi" 0.22, ...
```

Last step me **har token** ke liye vocab-size scores (logits) nikalte hain. Training me har position pe next token predict karte hain (cross-entropy loss, L2-CH04 jaisa). Generation me sirf **aakhri position** ki probabilities se agla token chunte hain, use input me jodte hain, aur repeat. Isse **autoregressive** generation kehte hain. (Agla token kaise chunte hain: greedy, temperature, top-p... agle chapter me! 😉)

#### Transformer parallelize kyun hota hai ⚡

- **Training me:** saare positions ka attention ek `(n × n)` matrix multiply me. RNN ki tarah step-by-step wait nahi. GPU ke hazaaron cores ek saath kaam karte hain → internet-size data pe training possible hui. **Yahi LLM revolution ka asli raaz hai.**
- **Generation (inference) me:** tokens phir bhi ek-ek karke bante hain (autoregressive). Speed ke liye pichle tokens ke K aur V ko yaad rakhte hain: **KV cache** (Level 4 me detail). 

### 💻 Code karo

**Part A (offline, NumPy):** apne tiny model ka "next-token" step: final vector → vocab logits → probabilities. `projects/ch10/next_token.py`:

```python
import numpy as np
np.set_printoptions(precision=3, suppress=True)
rng = np.random.default_rng(7)

vocab = ["chai", "coffee", "peeta", "hoon", "cricket"]
d_model = 8

last_hidden = rng.normal(size=(d_model,))          # aakhri token ka output (transformer ke baad)
W_vocab = rng.normal(size=(d_model, len(vocab)))   # "unembedding" / LM head

logits = last_hidden @ W_vocab
probs = np.exp(logits - logits.max()); probs /= probs.sum()
for tok, p in sorted(zip(vocab, probs), key=lambda x: -x[1]):
    print(f"{tok:8} {p:.3f}")
print("Agla token (greedy):", vocab[int(np.argmax(probs))])
```

Ye random weights hain to answer kuch bhi aa sakta hai; point ye samajhna hai ki **LLM ka output = vocab pe probability distribution**. Chalao aur dekho (output seed pe depend karta hai, isliye yahan fix nahi likha).

**Part B (real models, Hugging Face):** `pip install transformers torch`. Pehli baar chhote models download honge (~500 MB).

```python
# ⚠️ API badal sakti hai, Hugging Face docs verify karein
from transformers import pipeline

# Encoder-only (BERT): beech ka khaali word bharna
fill = pipeline("fill-mask", model="bert-base-uncased")
for r in fill("I drink [MASK] every morning.")[:3]:
    print("BERT:", r["token_str"], round(r["score"], 3))

# Decoder-only (GPT-2): aage likhna
gen = pipeline("text-generation", model="gpt2")
print("GPT-2:", gen("The cricket match was", max_new_tokens=15)[0]["generated_text"])
```

BERT beech ka word (`[MASK]`) dono taraf dekh ke bharta hai (shayad "coffee", "tea", "water" jaise words). GPT-2 sirf aage likhta hai. Ek hi Transformer family, do alag personalities! 🎭

### 🧪 Khud karo (Mission)

- [ ] Ek table banao: BERT vs GPT: architecture, mask, training objective, 2 use-cases each.
- [ ] Part A me `vocab` me 3 aur words jodo aur `W_vocab` ka shape sahi karo. `logits.shape` kya hai?
- [ ] (Agar Part B chala) `fill-mask` pe Hinglish try karo: `"Mumbai is the [MASK] capital of India."` Kya aaya?
- [ ] 🌶️ Karpathy ka "Let's build GPT: from scratch, in code, spelled out" video dekho (lamba hai, 2 sessions me) aur apne notes me likho: unke code me "communication" aur "computation" kahan hai?

> 💡 **Fun fact:** "T" in ChatGPT = **Transformer**, aur "GPT" = Generative **Pre-trained** Transformer. Ab tum naam ka har letter samajhte ho! 🤓

✅ **Day 5 done?** → `python tracker/progress.py log L2-CH10 5 "encoder vs decoder, BERT vs GPT, full pipeline"` 🔥

---

## 📝 Complete Revision Notes

### 1. Key concepts

- **RNN/LSTM:** Sequence ko step-by-step padhte hain, hidden state me yaad rakhte hain. Problems: sequential (slow), lambi dependency bhoolna (vanishing gradient), fixed-size bottleneck.
- **Attention:** Har token baaki tokens se relevance score nikaal ke unki values ka weighted average leta hai. Soft, differentiable lookup.
- **Query (Q):** "Mujhe kya chahiye?" · **Key (K):** "Main kis baare me hoon?" · **Value (V):** "Match hua to main kya dunga?"
- **Self-attention:** Q, K, V same sequence se. **Cross-attention:** Q decoder se, K/V encoder se.
- **Softmax:** Scores → probabilities (positive, sum 1). Stability ke liye max subtract karo.
- **Scaling `√d_k`:** Bade dimension me dot products bade hote hain; scaling softmax saturation aur tiny gradients se bachati hai.
- **Causal (look-ahead) mask:** Lower-triangular; future tokens ka score `-∞` → weight 0. Decoder me.
- **Padding mask:** `<pad>` tokens ko ignore karna.
- **Multi-head attention:** h heads parallel, har head alag relationship; concat + `W_O`. `d_head = d_model/h`.
- **Positional encoding:** Attention order-blind hai, isliye position info jodte hain: sinusoidal, learned, ya RoPE.
- **Residual connection:** `x + sublayer(x)`; deep nets me gradient flow. **LayerNorm:** har token vector normalize.
- **FFN:** Har token pe 2-layer MLP (`d → 4d → d`); zyaadatar parameters yahin.
- **Encoder-only (BERT):** Bidirectional, masked LM training, understanding tasks/embeddings.
- **Decoder-only (GPT, Claude, Llama):** Causal, next-token training, generation.
- **Encoder-decoder (T5, BART):** Seq2seq, translation/summarization.
- **Autoregressive generation:** Ek token predict → input me jodo → repeat.
- **LM head:** Final hidden → `vocab_size` logits → softmax.
- **Complexity:** Attention O(n²·d) time/memory in sequence length n.

### 2. Formulas aur syntax

```
softmax(xᵢ) = e^(xᵢ − max) / Σⱼ e^(xⱼ − max)
Attention(Q,K,V) = softmax(Q·Kᵀ / √d_k) · V
Q = X·W_Q,  K = X·W_K,  V = X·W_V
MultiHead(X) = Concat(head₁..headₕ) · W_O
PE(pos,2i) = sin(pos/10000^(2i/d)),  PE(pos,2i+1) = cos(pos/10000^(2i/d))
Block: x = Norm(x + MHA(x));  x = Norm(x + FFN(x))
```

```python
scores = Q @ K.T / np.sqrt(d_k)
mask = np.tril(np.ones((n, n), dtype=bool))
scores = np.where(mask, scores, -1e9)
weights = softmax(scores, axis=-1);  out = weights @ V
```

### 3. Cheat-sheet table

| Concept | Shape / value | Yaad rakhne ki trick |
|---|---|---|
| X | `(n, d_model)` | n tokens, har ek d_model dims |
| Q, K, V | `(n, d_k)` | Teen roles, teen learned matrices |
| Scores / weights | `(n, n)` | Har token × har token → O(n²) |
| Causal mask | lower triangle | "Future dekhna mana" 🙈 |
| Multi-head | `d_head = d_model / h` | 8 cameras, ek match 🎥 |
| Block output | `(n, d_model)` | Same shape → stack possible |
| LM head | `(d_model, vocab)` | Har vocab token ka score |

| | BERT | GPT |
|---|---|---|
| Part | Encoder-only | Decoder-only |
| Dekh sakta | Dono taraf | Sirf peeche |
| Training | Masked LM | Next token |
| Use | Classify, search, NER | Chat, generate, code |

### 4. ⚠️ Common galtiyan

- ❌ `Q @ K` likhna, `K.T` bhoolna.
- ❌ `√d_k` scaling bhoolna → peaky softmax, training unstable.
- ❌ Softmax galat axis pe lagana (rows pe lagna chahiye: `axis=-1`).
- ❌ Mask me `0` multiply karna softmax ke **baad** (rows ka sum 1 nahi rahega). Sahi: softmax se **pehle** `-inf`.
- ❌ Sochna ki attention khud order samajhta hai. Positional info ke bina "Dog bites man" = "Man bites dog".
- ❌ "Transformer training aur generation dono parallel hain" bolna. Training parallel hai; generation token-by-token hai (KV cache se fast).
- ❌ BERT ko chatbot ke liye use karna. Wo generation ke liye nahi bana.

### 5. 🔑 Yaad rakhne wali 5 baatein

1. **`softmax(QKᵀ/√d_k)V`** = Transformer ka dil. Q-K se "kitna dhyaan", V se "kya lena".
2. Attention har token ko har token se **seedha** jodta hai aur **parallel** chalta hai: RNN ki dono kamzoriyan khatam.
3. **Causal mask** decoder ko future dekhne se rokta hai; isi se next-token training aur generation possible hai.
4. **Multi-head** = alag-alag relationships; **positional encoding** = order ka sense; **residual + LayerNorm + FFN** = stable deep stack.
5. **Encoder (BERT) samajhta hai, Decoder (GPT/Claude) likhta hai.** Aaj ke chat LLMs decoder-only hain.

---

## 🧠 Quiz Time

**Q1.** Attention formula me `√d_k` se kyun divide karte hain?
<details><summary>Answer dekho 👀</summary>

d_k bada hone pe dot products ki magnitude (variance) badhti hai, softmax ek token pe ~1 aur baaki pe ~0 de deta hai (saturate), gradients almost zero ho jaate hain. Scaling se scores controlled rehte hain.
</details>

**Q2.** Output kya hoga?
```python
import numpy as np
w = np.array([[1, 0, 0], [1, 1, 0], [1, 1, 1]], dtype=bool)
print(w.sum())
```
<details><summary>Answer dekho 👀</summary>

`6`. Ye 3×3 causal mask hai; lower triangle me 1+2+3 = 6 True values (True = 1 gina jaata hai).
</details>

**Q3.** 10 tokens ke sentence pe self-attention ka weights matrix ka shape kya hoga? Aur 20 tokens pe memory kitne guna?
<details><summary>Answer dekho 👀</summary>

`(10, 10)`. 20 tokens pe `(20, 20)` = 400 entries vs 100, yaani **4 guna** (n² growth).
</details>

**Q4.** 🐛 Bug dhundho: causal mask ke baad bhi model future dekh raha hai.
```python
weights = softmax(scores)
weights = np.where(mask, weights, 0)
```
<details><summary>Answer dekho 👀</summary>

Technically future ko 0 to kar diya, lekin softmax pehle hi lag chuka tha: rows ka sum ab 1 nahi hai aur future scores ne denominator ko affect kiya. Mask softmax se **pehle** lagao: `scores = np.where(mask, scores, -1e9)` phir softmax.
</details>

**Q5.** Positional encoding na ho to kya problem hogi?
<details><summary>Answer dekho 👀</summary>

Self-attention order-blind hai (permutation equivariant): tokens shuffle karo to outputs bhi bas shuffle ho jaate hain. "Dog bites man" aur "Man bites dog" me fark nahi samjhega.
</details>

**Q6.** Sentiment classification ke liye BERT ya GPT-2 (dono chhote) me se kaunsa natural choice hai, aur kyun?
<details><summary>Answer dekho 👀</summary>

BERT (encoder-only): bidirectional context poore sentence ko dono taraf se dekhta hai, aur `[CLS]`/pooled vector pe classifier head lagana simple hai. GPT generation ke liye bana hai (waise bade LLMs prompting se classification bhi kar lete hain).
</details>

**Q7.** Multi-head attention me d_model = 512 aur 8 heads. Har head ka d_k? Concat ke baad dimension?
<details><summary>Answer dekho 👀</summary>

512 / 8 = **64** per head. Concat ke baad 8 × 64 = **512**, phir `W_O` (512×512) se project.
</details>

**Q8.** Transformer training parallel kyun hai lekin generation sequential?
<details><summary>Answer dekho 👀</summary>

Training me poora target sentence pehle se pata hai, causal mask lagake saare positions ek saath compute ho jaate hain. Generation me agla token pichle generated token pe depend karta hai, to ek-ek karke banana padta hai.
</details>

---

## 👾 Boss Fight: "NumPy Mini-Transformer Block" 🧱

**Mission:** Pure NumPy me ek poora decoder Transformer block banao, test karo, aur attention weights ka heatmap dikhao.

**Steps:**
1. `projects/mini_transformer/` banao. `block.py` me class `DecoderBlock(d_model, n_heads, seed)`; weights `__init__` me **ek baar** bano.
2. Methods: `attention`, `multi_head(x, mask)`, `layer_norm`, `feed_forward` (`d → 4d → d`, ReLU), aur `forward(x)` (pre-norm ya post-norm, README me batao kaunsa).
3. `positional_encoding(n, d)` add karo. 6 tokens ke random embeddings + PE ko 3 stacked blocks se guzaaro.
4. `test_block.py` (pytest): (a) output shape = input shape, (b) har attention weights row ka sum 1, (c) upper triangle exactly 0, (d) same seed = same output.
5. `matplotlib` se pehle block ke ek head ke attention weights ka heatmap save karo: `attention.png`.

**Done ki pehchaan (acceptance criteria):**
- [ ] 4 pytest tests pass
- [ ] Heatmap me upper triangle khaali (causal) dikhta hai
- [ ] README me formula, shapes table aur heatmap image
- [ ] Code me type hints + docstrings

**🌶️ Bonus:** Same block PyTorch me `nn.Module` ke roop me likho (`nn.Linear`, `nn.LayerNorm`) aur same weights copy karke NumPy output se `np.allclose` check karo.

> Project ko `projects/mini_transformer/` me rakho, README likho, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Self-attention samjhao. | Har token ke Q, K, V learned projections se; Q·Kᵀ se relevance scores, √d_k scaling, softmax se weights, weights·V se context-aware output. |
| Q, K, V ka intuition? | Search: query = kya dhoondh rahe ho, key = har item ka label, value = item ka content. Soft lookup sab items ka weighted mix leta hai. |
| √d_k scaling kyun? | Dot product ka variance d_k ke proportional; bina scaling softmax saturate → vanishing gradients. |
| Multi-head kyun? | Alag subspaces me alag relationships (syntax, coreference...) ek saath; compute single full-size head ke barabar. |
| Positional encoding kyun aur types? | Attention order-agnostic hai. Sinusoidal (fixed), learned absolute, RoPE (rotary, relative; modern LLMs). |
| BERT vs GPT? | BERT encoder-only, bidirectional, masked LM, understanding. GPT decoder-only, causal, next-token, generation. |
| Transformer ki complexity aur limitation? | O(n²·d) attention; lambe context mehnge. Solutions: FlashAttention, sparse/sliding-window attention, KV cache (inference). |
| Residual connections aur LayerNorm ka role? | Residual: gradient ka shortcut, deep stacking possible. LayerNorm: activations stable, faster training. |

---

## 🌍 Real Duniya me

- **Har GenAI product ka engine:** ChatGPT, Claude, Gemini, GitHub Copilot: sab decoder-only Transformers. GCC me AI engineer roles me "explain attention" lagbhag har technical round me poocha jaata hai.
- **Search aur ranking:** Bing/Google search me BERT-type encoders query samajhne ke liye use hue. E-commerce (Flipkart, Amazon India) me product search reranking cross-encoders (Transformer) se.
- **Beyond text:** Vision Transformers (ViT) images ko patches (tokens) me tod ke attention lagate hain; speech (Whisper) aur protein structure (AlphaFold me attention) bhi.
- **Architecture snapshot (customer support bot):** `ticket text → tokenizer → decoder-only LLM (N blocks of masked MHA + FFN) → generated reply`. Tumne har box ka andar ka maal ab dekh liya hai. 😎

---

## 📚 Free Resources

- **Paper:** Vaswani et al. 2017, "Attention Is All You Need": https://arxiv.org/abs/1706.03762
- **Jay Alammar, "The Illustrated Transformer"** (best visual explanation): https://jalammar.github.io/illustrated-transformer/
- **3Blue1Brown, "Neural networks" series** (Chapter 5-6: Transformers aur Attention visually): https://www.3blue1brown.com/topics/neural-networks
- **Andrej Karpathy, "Let's build GPT: from scratch, in code, spelled out"** (Neural Networks: Zero to Hero): https://karpathy.ai/zero-to-hero.html
- **Hugging Face LLM Course, Chapter 1 (How do Transformers work?):** https://huggingface.co/learn/llm-course
- **Paper:** Devlin et al. 2018, "BERT: Pre-training of Deep Bidirectional Transformers", search karein
- **"The Annotated Transformer"** (Harvard NLP, paper ka line-by-line PyTorch code), search karein

---

## ✅ Chapter Checklist

- [ ] RNN ki 3 problems (sequential, bhoolna, bottleneck) bata sakta/sakti hoon
- [ ] Q, K, V ka intuition apne analogy se samjha sakta/sakti hoon
- [ ] Softmax (stability trick ke saath) NumPy me likha
- [ ] `softmax(QKᵀ/√d_k)V` haath se aur code se nikaala
- [ ] Causal mask aur padding mask ka fark
- [ ] Multi-head attention + positional encoding code chalaya
- [ ] Transformer block ke 4 parts (MHA, residual, LayerNorm, FFN)
- [ ] Encoder vs decoder vs encoder-decoder, BERT vs GPT
- [ ] Training parallel kyun, generation sequential kyun
- [ ] Boss Fight (NumPy Mini-Transformer Block) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  👀 ATTENTION SEEKER  UNLOCKED!  🎉
   +200 XP  ·  Chapter L2-CH10 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH10
git add . && git commit -m "Complete L2-CH10: Transformers aur Attention" && git push
```

## ⏭️ Agle Chapter me...

Tumne Transformer ka engine khol ke dekh liya. 🔧 Lekin ek engine se "Claude" kaise banta hai jo tameez se jawab de, code likhe, aur "pata nahi" bhi bole? Arabon words pe **pretraining**, phir **instruction tuning**, **RLHF**... aur ye **temperature** aur **top-p** kya bala hai? Aur LLM kabhi-kabhi itne confidence se **jhooth** (hallucination) kyun bolta hai? 🤥 Sab raaz agle chapter me!

👉 [L2-CH11: LLM andar se kaise kaam karta hai](ch11-llm-andar-se-kaise-kaam-karta-hai.md)

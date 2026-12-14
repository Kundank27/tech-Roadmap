# 🔤 L2-CH09: Tokens aur Embeddings

> ⏱️ **Time:** 3 din (2 ghante/din) · 🏅 **Badge:** 🔤 Token Tinker · ⭐ **XP:** 3 × 20 + 100 = 160
> 🎯 **Is chapter ke baad tum kar paoge:** Samjha paoge ki LLM text ko kaise "padhta" hai (tokens), apna mini BPE tokenizer bana paoge, token count se cost nikaal paoge, aur embeddings (words ke "meaning wale numbers") ke saath similarity nikaal paoge.
> 📌 **Pehle ye aana chahiye:** [L2-CH01: NumPy](ch01-numpy.md), [L1-CH12: Math 1: Vectors aur Matrices](../01-level-1-foundation/ch12-math-vectors-matrices.md), [L2-CH08: DSA 4: Trees aur Recursion](ch08-dsa-trees-recursion.md)

---

## 🎬 Kahani: Computer ko "chai" ka swaad nahi pata 🍵

Socho tum ek dost ko WhatsApp karte ho: "chai peene chalein?" Dost turant samajh jaata hai: garam, adrak wali, tapri pe, 10 rupaye. 😋

Ab yahi message computer ko do. Computer ke liye "chai" sirf 4 letters hain: `c`, `h`, `a`, `i`. Aur andar se to wo letters bhi nahi, sirf **numbers** hain. Computer sirf numbers ke saath maths kar sakta hai. Usse "swaad", "garam", "dosti" kuch nahi pata.

To ChatGPT ya Claude jaisa LLM itni achhi baatein kaise karta hai? 🤔

Raaz do steps me hai:
1. **Tokenization:** text ko chhote tukdon (tokens) me todo aur har tukde ko ek ID number do. Jaise school me har student ka roll number. 🎒
2. **Embedding:** har ID ko ek lambi list of numbers (vector) do jo uska **matlab** pakadti hai. Is duniya me "chai" aur "coffee" paas-paas rehte hain, aur "chai" aur "cricket bat" door-door. ☕🏏

Is chapter me hum yahi seekhenge. Ye LLM ki duniya ka **ABCD** hai. Iske bina Transformers, RAG, semantic search kuch samajh nahi aayega. 🚀

---

## 📅 Day 1: Computer ko numbers chahiye: Tokenization ki basics

### 📖 Samjho

**Problem:** Neural network (jo tumne L2-CH05 me banaya) sirf numbers leta hai: matrix multiply, add, activation. Text ko seedha andar nahi daal sakte. To pehle text ko numbers me badalna padega.

**Token** = text ka ek chhota tukda jise model ek unit maanta hai. Ye ek character ho sakta hai, ek poora word, ya word ka hissa (jaise `"un"` + `"believ"` + `"able"`).

**Tokenizer** = wo program jo text ko tokens me todta hai aur har token ko ek **ID** (integer) deta hai. Ulta kaam (IDs se wapas text) bhi karta hai.

- **Encode:** `"chai pasand hai"` → `[4, 2, 5]`
- **Decode:** `[4, 2, 5]` → `"chai pasand hai"`

**Vocabulary (vocab)** = saare allowed tokens ki list, har ek ke saath uski ID. Jaise school register: roll number 1 = Aarav, 2 = Bhavna... Vocab ka size = kitne unique tokens hain. Modern LLMs ka vocab ~30,000 se ~2,00,000+ tokens ka hota hai.

#### Tokenization ke 3 tareeke

| Tareeka | Kaise todta hai | Fayda | Nuksaan |
|---|---|---|---|
| **Character-level** | `"chai"` → `c, h, a, i` | Vocab chhota (~100-300), koi word "unknown" nahi | Sequence bahut lamba; ek akshar ka khud koi matlab nahi |
| **Word-level** | `"chai pasand hai"` → `chai, pasand, hai` | Har token ka matlab hai, sequence chhota | Vocab bahut bada; naya word (`"chaiwala2026"`) = **unknown** |
| **Subword-level** (BPE, WordPiece, SentencePiece) | `"unbelievable"` → `un, belie, vable` | Best of both: common words ek token, rare words tukdon me | Thoda complex; tokens hamesha "words" jaise nahi dikhte |

**OOV (Out-Of-Vocabulary) problem:** Word-level tokenizer me agar koi word vocab me nahi hai (jaise typo `"chaaai"` ya naya slang), to wo `<UNK>` (unknown) ban jaata hai aur uska matlab kho jaata hai. 😵 Subword tokenizers is problem ko solve karte hain: koi bhi word ho, use chhote tukdon me tod do. Worst case me characters/bytes tak.

Isliye **aaj ke saare LLMs (GPT, Claude, Llama, Gemini) subword tokenization use karte hain.**

**Special tokens:** Vocab me kuch khaas tokens bhi hote hain jo text nahi, signal hain: jaise "text shuru" (`<bos>`), "text khatam" (`<eos>`), padding (`<pad>`). Inka exact naam har model me alag hota hai.

### 💻 Code karo

`projects/ch09/tokenize_basics.py`:

```python
# 🔤 3 tarah ki tokenization
text = "Mujhe chai pasand hai. Chai!"

# 1) Character level
char_tokens = list(text)
print("Char tokens:", len(char_tokens), char_tokens[:8])

# 2) Word level (simple split)
word_tokens = text.lower().replace(".", " .").replace("!", " !").split()
print("Word tokens:", len(word_tokens), word_tokens)

# 3) Vocabulary banao: har unique token ko ek ID do
vocab = {tok: i for i, tok in enumerate(sorted(set(word_tokens)))}
print("Vocab:", vocab)

# Encode: text -> IDs
ids = [vocab[t] for t in word_tokens]
print("Encoded IDs:", ids)

# Decode: IDs -> text
id_to_tok = {i: t for t, i in vocab.items()}
print("Decoded:", " ".join(id_to_tok[i] for i in ids))

# Naya word aaya jo vocab me nahi hai?
new_sentence = "mujhe coffee pasand hai"
unk = [w for w in new_sentence.split() if w not in vocab]
print("Unknown words (OOV):", unk)
```

**Output:**
```
Char tokens: 28 ['M', 'u', 'j', 'h', 'e', ' ', 'c', 'h']
Word tokens: 7 ['mujhe', 'chai', 'pasand', 'hai', '.', 'chai', '!']
Vocab: {'!': 0, '.': 1, 'chai': 2, 'hai': 3, 'mujhe': 4, 'pasand': 5}
Encoded IDs: [4, 2, 5, 3, 1, 2, 0]
Decoded: mujhe chai pasand hai . chai !
Unknown words (OOV): ['coffee']
```

Dekha? Same sentence: character-level me **28** tokens, word-level me sirf **7**. Aur `"coffee"` word-level vocab me tha hi nahi: OOV! 😬

#### Tokens = Paisa 💰 aur Jagah 📏

LLM APIs **per token** charge karti hain (input aur output alag rate pe). Aur har model ki ek **context window** hoti hai: ek baar me max kitne tokens (input + output) dekh sakta hai. Isliye token count samajhna ek AI engineer ke liye utna hi zaroori hai jitna ek dukaandaar ke liye hisaab.

**Rough rule (sirf English ke liye andaza):** ~4 characters ≈ 1 token, ~100 tokens ≈ 75 words. Hindi/Hinglish, code, numbers me ye ratio badal jaata hai (zyada tokens lagte hain). Exact count ke liye hamesha us model ka tokenizer ya provider ka token-counting tool use karo.

`projects/ch09/cost.py`:

```python
# 💰 Token count -> cost calculator (rough estimate)
def estimate_tokens(text: str) -> int:
    # Rough rule: English me ~4 characters = 1 token (sirf andaza!)
    return max(1, len(text) // 4)

PRICE_IN_PER_M = 4.00    # $ per 1M input tokens (example; pricing page check karo)
PRICE_OUT_PER_M = 20.00  # $ per 1M output tokens (example)
USD_TO_INR = 85          # example rate

prompt = "Summarize this customer complaint in 3 bullet points. " * 20
in_tok = estimate_tokens(prompt)
out_tok = 150  # maan lo jawab 150 tokens ka

cost_usd = in_tok / 1_000_000 * PRICE_IN_PER_M + out_tok / 1_000_000 * PRICE_OUT_PER_M
print(f"Prompt characters : {len(prompt)}")
print(f"Approx tokens     : {in_tok} in + {out_tok} out")
print(f"Cost per call     : ${cost_usd:.6f} (~₹{cost_usd * USD_TO_INR:.4f})")
calls = 100_000
print(f"{calls:,} calls/day : ${cost_usd * calls:,.2f}/day (~₹{cost_usd * calls * USD_TO_INR:,.0f})")
```

**Output:**
```
Prompt characters : 1080
Approx tokens     : 270 in + 150 out
Cost per call     : $0.004080 (~₹0.3468)
100,000 calls/day : $408.00/day (~₹34,680)
```

Ek call me 35 paise. Lekin 1 lakh calls/day = ₹34,000+ roz! 😱 Isliye companies me "prompt chhota karo, output limit karo" ek serious engineering kaam hai.

> ⚠️ Windows terminal me `₹` print karte waqt `UnicodeEncodeError` aaye to `set PYTHONIOENCODING=utf-8` (cmd) ya `$env:PYTHONIOENCODING="utf-8"` (PowerShell) karke chalao.

### 🧪 Khud karo (Mission)

- [ ] Apne favourite Bollywood dialogue ko char-level aur word-level dono me tokenize karo. Dono ki length compare karo.
- [ ] Upar ke vocab me `<UNK>` token (ID 6) add karo aur encode function aisa banao ki unknown word pe `<UNK>` ki ID de (hint: `vocab.get(w, 6)`).
- [ ] `cost.py` me ek function `monthly_cost(calls_per_day, in_tok, out_tok)` banao jo 30 din ka kharcha ₹ me de.
- [ ] 🌶️ Ek 300-word English paragraph aur uska Hinglish version lo. Dono pe `len(text)//4` chalao. Socho: kya real tokenizer bhi itna hi dega? (Kal pata chalega! 😉)

> 💡 **Fun fact:** "Token" word ka matlab hi hai "nishaani". Metro ka token ek trip ki nishaani hai, waise hi LLM ka token text ke ek tukde ki nishaani. 🚇

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH09 1 "char/word tokenization, vocab, token cost"` 🔥

---

## 📅 Day 2: BPE: Subword tokenization ka jaadu + Real tokenizer

### 📖 Samjho

**BPE (Byte Pair Encoding)** sabse famous subword algorithm hai (GPT family isi ka variant use karti hai). Idea bahut simple hai, jaise WhatsApp pe shortcuts banna:

> Tum aur tumhare dost roz "kya kar rahe ho" likhte ho. Dheere-dheere ye "kkrh" ban jaata hai. Jo cheez baar-baar aati hai, uska shortcut ban jaata hai. 📱

**BPE training ke steps:**
1. Shuru me har word ko characters (ya bytes) me todo. Vocab = saare characters.
2. Poore corpus (training text) me har **adjacent pair** (saath-saath aane wale do tokens) ko gino.
3. Sabse zyada aane wale pair ko **merge** karke naya token banao (jaise `c` + `h` → `ch`). Is merge rule ko yaad rakho.
4. Step 2-3 repeat karo jab tak vocab target size (jaise 50,000) tak na pahunch jaye.

**Result:** Common words (`"the"`, `"chai"`) ek hi token ban jaate hain. Rare words (`"chaiwala2026"`) kuch tukdon me toot jaate hain. Kuch bhi "unknown" nahi rehta.

**Encode time pe:** naye text ko pehle characters me todo, phir training me seekhe hue merges **usi order me** apply karo.

**Byte-level BPE:** GPT-style tokenizers characters ki jagah **bytes** (0-255) se shuru karte hain. UTF-8 me ek English letter = 1 byte, lekin ek Hindi akshar (जैसे "म") = 3 bytes. Isliye koi bhi language, emoji, kuch bhi tokenize ho jaata hai, lekin Hindi jaisi languages me tokens **zyada** lagte hain (= zyada cost!). Ye "token tax" Indian languages ke liye real issue hai.

**Doosre subword algorithms (naam yaad rakho):**
- **WordPiece:** BERT use karta hai. BPE jaisa, lekin merge choose karne ka formula alag (likelihood based). Word ke beech wale tukde `##` se start hote hain (`"playing"` → `play`, `##ing`).
- **SentencePiece:** Google ka library; space ko bhi ek symbol (`▁`) maanta hai, isliye bina pre-splitting ke kisi bhi language pe kaam karta hai. Llama, T5 jaise models me use hua.
- **Unigram LM:** SentencePiece ka ek mode; bade vocab se shuru karke kam useful tokens hatata hai.

**Har model ka apna tokenizer hota hai.** Same text GPT, Claude, Llama me alag-alag token count dega. Claude ka tokenizer public library ke roop me available nahi hai; exact count ke liye Anthropic API ka token counting endpoint (`client.messages.count_tokens(...)`) use hota hai (L2-CH13 me). OpenAI ka `tiktoken` Claude ke liye **galat** count deta hai.

### 💻 Code karo

**Part A: apna mini BPE** (`projects/ch09/mini_bpe.py`, pure Python):

```python
# 🧩 Mini BPE: sabse common pair ko baar-baar merge karo
from collections import Counter

corpus = ["chai", "chai", "chai", "chaiwala", "chaat", "chaat", "chat"]

# Shuru me har word = characters ki list
words = [list(w) for w in corpus]

def most_common_pair(words):
    pairs = Counter()
    for w in words:
        for a, b in zip(w, w[1:]):
            pairs[(a, b)] += 1
    return pairs.most_common(1)[0] if pairs else None

def merge(words, pair):
    a, b = pair
    new_words = []
    for w in words:
        out, i = [], 0
        while i < len(w):
            if i < len(w) - 1 and w[i] == a and w[i + 1] == b:
                out.append(a + b)   # dono ko jod ke ek naya token
                i += 2
            else:
                out.append(w[i])
                i += 1
        new_words.append(out)
    return new_words

for step in range(1, 5):
    (pair, count) = most_common_pair(words)
    words = merge(words, pair)
    print(f"Merge {step}: {pair} (count={count}) -> {words[0]} | {words[3]} | {words[4]}")
```

**Output:**
```
Merge 1: ('c', 'h') (count=7) -> ['ch', 'a', 'i'] | ['ch', 'a', 'i', 'w', 'a', 'l', 'a'] | ['ch', 'a', 'a', 't']
Merge 2: ('ch', 'a') (count=7) -> ['cha', 'i'] | ['cha', 'i', 'w', 'a', 'l', 'a'] | ['cha', 'a', 't']
Merge 3: ('cha', 'i') (count=4) -> ['chai'] | ['chai', 'w', 'a', 'l', 'a'] | ['cha', 'a', 't']
Merge 4: ('cha', 'a') (count=2) -> ['chai'] | ['chai', 'w', 'a', 'l', 'a'] | ['chaa', 't']
```

Sirf 3 merges me `"chai"` ek token ban gaya kyunki wo corpus me sabse zyada aaya! ☕ Aur `"chaiwala"` = `chai` + baaki tukde. Yahi BPE hai. Real tokenizers ye kaam crores sentences pe, hazaaron merges tak karte hain.

**Part B: real tokenizer** (`projects/ch09/real_tokenizer.py`). `pip install tiktoken` (OpenAI ka open-source BPE tokenizer):

```python
# 🔍 Real tokenizer: tiktoken (OpenAI ka open-source tokenizer)
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")

for text in ["Hello world", "chai", "unbelievable", "Mujhe chai pasand hai", "मुझे चाय पसंद है", "12345678"]:
    ids = enc.encode(text)
    pieces = [enc.decode([i]) for i in ids]
    print(f"{text!r:28} -> {len(ids):2} tokens: {pieces}")
```

**Output (cl100k_base ke saath):**
```
'Hello world'                ->  2 tokens: ['Hello', ' world']
'chai'                       ->  1 tokens: ['chai']
'unbelievable'               ->  3 tokens: ['un', 'belie', 'vable']
'Mujhe chai pasand hai'      ->  7 tokens: ['M', 'uj', 'he', ' chai', ' pas', 'and', ' hai']
'मुझे चाय पसंद है'           -> 17 tokens: ['म', 'ु', '�', '�', 'े', ' �', '�', 'ा�', '�', ' प', 'स', 'ं', '�', '�', ' ह', '�', '�']
'12345678'                   ->  3 tokens: ['123', '456', '78']
```

Notice karo:
- `' world'` me **space bhi token ka hissa** hai. Tokens aksar space ke saath shuru hote hain.
- Hinglish (7 tokens) vs Devanagari Hindi (17 tokens) for the same 4 words! Ye hai "token tax". 💸
- `�` isliye dikha kyunki byte-level BPE ne ek Hindi akshar ke 3 bytes ko alag tokens me tod diya, aur aadha akshar akele print nahi hota.
- Numbers bhi ajeeb tukdon me toot-te hain (`123`, `456`, `78`). Isliye LLMs lambi calculations me galti karte hain!

> ⚠️ `tiktoken` ka exact output version ke saath thoda badal sakta hai. **Ye OpenAI models ka tokenizer hai, Claude ka nahi.** Hugging Face ka alternative: `from transformers import AutoTokenizer; tok = AutoTokenizer.from_pretrained("gpt2"); tok.tokenize("unbelievable")` (pehli baar model files download hongi; API verify karein).

### 🧪 Khud karo (Mission)

- [ ] Mini BPE me `corpus` me `"chaipatti"` 3 baar add karo aur 6 merges chalao. Kaun se naye tokens bane?
- [ ] Ek function `encode_with_merges(word, merges)` likho jo seekhe hue merges ki list ko order me naye word (`"chaiwali"`) pe apply kare.
- [ ] `tiktoken` se apna naam, apne sheher ka naam, aur ek emoji (🍵) tokenize karo. Kitne tokens bane?
- [ ] 🌶️ Kal wala 300-word paragraph lo: `len(text)//4` andaza vs `tiktoken` ka real count compare karo, English aur Hinglish dono ke liye. Error % nikaalo.

> 💡 **Fun fact:** Purane GPT tokenizers me `" SolidGoldMagikarp"` jaisa ek ajeeb token tha jo training data me lagbhag kabhi aaya hi nahi, to model us token pe pagal-pan wale jawab deta tha. Isse "glitch tokens" kehte hain. (Search karein: "SolidGoldMagikarp glitch token") 🐟

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH09 2 "BPE banaya, tiktoken se real tokens dekhe"` 🔥

---

## 📅 Day 3: Embeddings: Words ko "matlab" wale numbers dena

### 📖 Samjho

Ab hamare paas token IDs hain: `chai = 4`, `coffee = 17`, `cricket = 902`. Lekin problem: IDs ka koi **matlab** nahi. 17 aur 4 ka difference 13 hai, iska kuch matlab hai kya? Nahi! Roll number 5 wala student roll number 6 jaisa nahi hota. 😅

#### Idea 1: One-hot encoding

Har word ko ek vector do jiski length = vocab size, aur sirf us word ki position pe `1`, baaki sab `0`.

```
vocab = [king, queen, man, woman, chai, coffee]
king  = [1, 0, 0, 0, 0, 0]
chai  = [0, 0, 0, 0, 1, 0]
```

**Problems:**
1. **Bahut bada:** vocab 1,00,000 ho to har vector me 1 lakh numbers, jisme 99,999 zero. 🗑️
2. **Koi similarity nahi:** kisi bhi do alag words ka dot product = 0. "chai-coffee" utne hi door jitne "chai-king". Model ko kuch "relationship" pata nahi chalta.

#### Idea 2: Dense embeddings ⭐

Har word ko ek **chhota, dense vector** do (jaise 300 ya 768 ya 4096 numbers), jisme har number real-valued ho. Aur ye numbers **training se seekhe jaate hain** taaki similar matlab wale words ke vectors paas-paas hon.

Analogy: Socho har Bollywood movie ko 3 numbers se describe karo: `[action, romance, comedy]`. "Sholay" = `[0.9, 0.3, 0.4]`, "DDLJ" = `[0.1, 0.95, 0.3]`. Ab do movies ki similarity number se nikal sakte ho! 🎬 Embedding ye hi karta hai, bas dimensions hazaaron me hote hain aur unka matlab hum insaan seedha nahi padh sakte (model khud seekhta hai).

**Embedding = meaning ka GPS coordinate.** 📍 Embedding space ek bahut badi "map" hai jahan har word/sentence ek point hai. Paas-paas wale points = similar matlab.

#### Similarity kaise naapein? Cosine similarity

L1-CH12 yaad karo: do vectors ka **dot product** `a·b = Σ aᵢbᵢ`. **Cosine similarity** = dot product ko dono vectors ki length se divide karo:

```
cos(a, b) = (a · b) / (|a| × |b|)
```

- `1` → bilkul same direction (same matlab) ✅
- `0` → koi relation nahi (perpendicular)
- `-1` → ulta direction

Length se divide isliye karte hain taaki sirf **direction** (matlab) compare ho, vector kitna lamba hai (jaise word kitna common hai) wo nahi.

#### Embedding layer = ek bada lookup table

Model ke andar embedding ek matrix hai, shape `(vocab_size, dim)`. Token ID `i` aaya to bas row `i` utha lo. Ye matrix bhi baaki weights ki tarah gradient descent se train hota hai (L2-CH04). PyTorch me ye `nn.Embedding(vocab_size, dim)` hai (L2-CH06 me dekha tha).

Mathematically: one-hot vector × embedding matrix = wahi row. Isliye embedding lookup = "smart one-hot multiplication". 🧠

#### word2vec: "Tum apni company se pehchaane jaate ho"

2013 me Google ke Tomas Mikolov ki team ne **word2vec** banaya. Core idea (distributional hypothesis): *"A word is known by the company it keeps."* Jo words similar context me aate hain ("___ peene chalein?" me chai, coffee, lassi), unka matlab similar hota hai.

Training: ek chhota neural network ko task do "is word ke aas-paas kaun se words aayenge, predict karo" (Skip-gram) ya "aas-paas ke words se beech wala word predict karo" (CBOW). Training ke baad network ke weights hi embeddings ban jaate hain.

**Famous magic:** `vector("king") − vector("man") + vector("woman") ≈ vector("queen")` 👑
Embedding space me "gender" aur "royalty" jaise concepts **directions** ban jaate hain! Isi tarah `Delhi − India + France ≈ Paris`.

**Static vs Contextual embeddings:**
- word2vec / GloVe = **static**: "bank" ka ek hi vector, chahe "river bank" ho ya "SBI bank". 🏦🏞️
- Transformers (BERT, GPT) = **contextual**: har token ka vector poore sentence ko dekh ke banta hai, to dono "bank" alag vectors paate hain. Ye agle chapter ka jaadu hai (attention)!

**Sentence embeddings:** Poore sentence/paragraph ka ek vector. Semantic search aur RAG ka base yahi hai (L2-CH14 me deep dive).

### 💻 Code karo

`projects/ch09/embeddings_demo.py` (`pip install numpy`):

```python
# 🧭 One-hot vs Dense embeddings
import numpy as np

vocab = ["king", "queen", "man", "woman", "chai", "coffee"]

# One-hot: har word ke liye ek lamba vector, sirf ek jagah 1
one_hot = np.eye(len(vocab))
print("one-hot king :", one_hot[0])
print("one-hot queen:", one_hot[1])
print("king·queen (one-hot) =", one_hot[0] @ one_hot[1])   # hamesha 0!

# Dense: haath se banaye 3 "features" -> [royalty, male-ness, drink-ness]
emb = {
    "king":   np.array([0.95,  0.90, 0.0]),
    "queen":  np.array([0.95, -0.90, 0.0]),
    "man":    np.array([0.05,  0.90, 0.0]),
    "woman":  np.array([0.05, -0.90, 0.0]),
    "chai":   np.array([0.00,  0.00, 0.95]),
    "coffee": np.array([0.00,  0.05, 0.90]),
}

def cosine(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

print(f"cos(chai, coffee) = {cosine(emb['chai'], emb['coffee']):.3f}")
print(f"cos(king, chai)   = {cosine(emb['king'], emb['chai']):.3f}")

# 👑 Famous trick: king - man + woman = ?
target = emb["king"] - emb["man"] + emb["woman"]
scores = {w: cosine(target, v) for w, v in emb.items() if w not in ("king", "man", "woman")}
for w, s in sorted(scores.items(), key=lambda x: -x[1]):
    print(f"  {w:7} {s:.3f}")
```

**Output:**
```
one-hot king : [1. 0. 0. 0. 0. 0.]
one-hot queen: [0. 1. 0. 0. 0. 0.]
king·queen (one-hot) = 0.0
cos(chai, coffee) = 0.998
cos(king, chai)   = 0.000
  queen   1.000
  chai    0.000
  coffee  -0.038
```

👑 `king − man + woman` ka sabse paas wala word: **queen**! Yahan humne vectors haath se banaye (3 dimensions, samajhne ke liye). Real word2vec me 300 dimensions hote hain jo model khud seekhta hai, aur result "≈" hota hai, exactly 1.000 nahi.

> ⚠️ Real search me hum query words (`king`, `man`, `woman`) ko results se hata dete hain, warna aksar `king` hi top pe aata hai. Humne bhi wahi kiya.

**Bonus (optional, bada download ~1.6 GB):** asli pre-trained word2vec `gensim` library se: `import gensim.downloader as api; wv = api.load("word2vec-google-news-300"); wv.most_similar(positive=["king", "woman"], negative=["man"])`. Chhota option: `"glove-wiki-gigaword-50"`. (⚠️ API verify karein)

### 🧪 Khud karo (Mission)

- [ ] `emb` me `"prince"` aur `"princess"` add karo (royalty thodi kam, jaise 0.7). Check karo `prince − man + woman` ka jawab kya aata hai.
- [ ] Ek embedding matrix `E = np.random.rand(6, 3)` banao aur dikhao ki `one_hot[2] @ E` aur `E[2]` same hain (lookup = one-hot multiply).
- [ ] 5 Bollywood movies ko `[action, romance, comedy]` vectors do. Har pair ki cosine similarity nikaalo aur sabse similar pair print karo. 🎬
- [ ] 🌶️ `cosine` ko bina `np.linalg.norm` ke, pure Python (`sum`, `zip`, `** 0.5`) me likho aur NumPy wale se answer match karo.

> 💡 **Pro tip:** Interview me "embeddings kya hain?" ka best one-liner: *"Dense vectors jo meaning capture karte hain, taaki similar cheezein vector space me paas hon; ye learned hote hain aur similarity cosine se naapte hain."* 🎯

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH09 3 "one-hot vs dense embeddings, cosine, king-man+woman"` 🔥

---

## 📝 Complete Revision Notes

### 1. Key concepts (1-3 line definitions)

- **Token:** Text ka chhota tukda (character / word / subword) jise model ek unit maanta hai.
- **Tokenizer:** Text → token IDs (encode) aur IDs → text (decode) karne wala program. Har model ka apna.
- **Vocabulary:** Saare allowed tokens + unki IDs. Size typically ~30K-200K+.
- **OOV (Out-Of-Vocabulary):** Aisa word jo vocab me nahi; word-level tokenizers me `<UNK>` ban jaata hai. Subword tokenizers ise solve karte hain.
- **Special tokens:** Signal tokens jaise start/end/padding (`<bos>`, `<eos>`, `<pad>`; naam model ke hisaab se).
- **BPE (Byte Pair Encoding):** Sabse common adjacent pair ko baar-baar merge karke subword vocab banana. GPT family use karti hai.
- **Byte-level BPE:** Bytes (0-255) se shuru, isliye koi bhi text tokenize hota hai; non-English me zyada tokens lagte hain.
- **WordPiece:** BERT ka subword algorithm, continuation pieces `##` se.
- **SentencePiece:** Language-independent tokenizer library, space ko `▁` maanta hai (Llama, T5).
- **Context window:** Model ek baar me max kitne tokens (input + output) handle kar sakta hai.
- **One-hot vector:** Vocab-size length, ek jagah 1 baaki 0. Sparse, koi similarity nahi.
- **Dense embedding:** Chhota real-valued vector (100s-1000s dims) jo meaning capture karta hai; training se seekha jaata hai.
- **Embedding layer:** `(vocab_size, dim)` matrix; token ID = row lookup.
- **Cosine similarity:** Do vectors ke beech angle ka cosine; 1 = same, 0 = unrelated, -1 = opposite.
- **word2vec:** 2013 ka model (Skip-gram / CBOW) jo context se static word embeddings seekhta hai.
- **Static vs contextual:** Static = har word ka ek fixed vector; contextual (BERT/GPT) = sentence ke hisaab se badalta vector.

### 2. Formulas aur syntax

```
cos(a, b) = (a · b) / (|a| × |b|)
a · b = Σ aᵢ bᵢ          |a| = √(Σ aᵢ²)
English andaza: 1 token ≈ 4 chars ≈ 0.75 words
cost = in_tok/1e6 × price_in + out_tok/1e6 × price_out
one_hot(i) @ E == E[i]      (embedding lookup)
king − man + woman ≈ queen  (analogy = vector arithmetic)
```

```python
vocab = {tok: i for i, tok in enumerate(sorted(set(tokens)))}   # vocab banao
ids = [vocab.get(t, UNK_ID) for t in tokens]                    # encode
enc = tiktoken.get_encoding("cl100k_base"); enc.encode(text)     # real BPE (OpenAI)
np.eye(n)                                                       # one-hot matrix
a @ b / (np.linalg.norm(a) * np.linalg.norm(b))                 # cosine
```

### 3. Cheat-sheet table

| Cheez | Size | Similarity? | OOV problem? | Kahan use |
|---|---|---|---|---|
| Char tokens | Vocab ~100s, sequence lamba | - | Nahi | Purane char-RNNs, demos |
| Word tokens | Vocab bahut bada | - | Haan | Purana NLP |
| Subword (BPE/WordPiece) | Vocab 30K-200K | - | Nahi | Saare modern LLMs |
| One-hot | dim = vocab size | Nahi (dot = 0) | - | Categorical features (ML) |
| Static embedding (word2vec/GloVe) | 50-300 dims | Haan | Haan (word-level) | Classic NLP |
| Contextual embedding (BERT/GPT) | 768-4096+ dims | Haan, context-aware | Nahi | LLMs, semantic search, RAG |

### 4. ⚠️ Common galtiyan

- ❌ "1 token = 1 word" maan lena. Token aksar word ka hissa hota hai, aur space bhi token me shamil hota hai.
- ❌ `tiktoken` se Claude/Llama/Gemini ke tokens ginna. Har model ka tokenizer alag; provider ka counting tool use karo.
- ❌ Hindi/regional language ka cost English ke hisaab se estimate karna (2-3x zyada tokens lag sakte hain).
- ❌ Token IDs ko "meaning" samajhna. ID 17 aur 18 me koi relation nahi; meaning embeddings me hai.
- ❌ Cosine ki jagah raw dot product compare karna jab vectors normalized na hon (lambe vectors unfair jeet jaate hain).
- ❌ Analogy search me query words ko results se na hatana.
- ❌ Socha ki output tokens free hain. Output tokens aksar input se kai guna mehnge hote hain.

### 5. 🔑 Yaad rakhne wali 5 baatein

1. Computer sirf numbers samajhta hai: text → **tokens** → **IDs** → **embeddings**.
2. Modern LLMs **subword** (BPE-type) tokenization use karte hain: common words ek token, rare words tukdon me, kuch bhi unknown nahi.
3. **Tokens = paisa + context limit.** Har API call ka bill aur limit tokens me hoti hai.
4. **Embeddings** = learned dense vectors jahan similar matlab = paas-paas; similarity **cosine** se.
5. word2vec ne dikhaya ki meaning ke concepts vector **directions** hain (`king − man + woman ≈ queen`); Transformers isse aage jaake **contextual** embeddings dete hain.

---

## 🧠 Quiz Time

**Q1.** Character-level tokenization ka sabse bada nuksaan kya hai?
<details><summary>Answer dekho 👀</summary>

Sequence bahut lambi ho jaati hai (har akshar ek token), jisse compute aur context window dono zyada lagte hain, aur ek akshar ka khud koi matlab nahi hota.
</details>

**Q2.** Output kya aayega?
```python
words = ["chai", "chai", "chat"]
from collections import Counter
pairs = Counter()
for w in words:
    for a, b in zip(w, w[1:]):
        pairs[(a, b)] += 1
print(pairs.most_common(1))
```
<details><summary>Answer dekho 👀</summary>

`[(('c', 'h'), 3)]`. `c-h` teeno words me hai (aur `h-a` bhi 3 baar hai, lekin tie me `Counter` pehle aane wala pair deta hai). BPE ka pehla merge yahi hoga.
</details>

**Q3.** Same 4 words: Hinglish me 7 tokens, Devanagari Hindi me 17 tokens. Kyun?
<details><summary>Answer dekho 👀</summary>

Byte-level BPE me Devanagari akshar UTF-8 me 3 bytes ke hote hain, aur tokenizer ke training data me Hindi kam thi, to kam merges seekhe gaye. Result: zyada tokens = zyada cost aur kam context.
</details>

**Q4.** One-hot vectors me `cos(chai, coffee)` kitna hoga? Ye problem kyun hai?
<details><summary>Answer dekho 👀</summary>

`0`. Kisi bhi do alag words ka one-hot dot product 0 hota hai, to model ko pata hi nahi chalta ki chai aur coffee similar hain. Dense embeddings ye solve karti hain.
</details>

**Q5.** 🐛 Bug dhundho:
```python
def cosine(a, b):
    return a @ b / np.linalg.norm(a) * np.linalg.norm(b)
```
<details><summary>Answer dekho 👀</summary>

Brackets missing! Ye `(a@b / |a|) * |b|` calculate kar raha hai. Sahi: `a @ b / (np.linalg.norm(a) * np.linalg.norm(b))`.
</details>

**Q6.** "Bank" word ke liye word2vec aur BERT me kya fark hai?
<details><summary>Answer dekho 👀</summary>

word2vec static hai: "bank" ka ek hi vector chahe nadi ka kinara ho ya SBI. BERT contextual hai: sentence ke hisaab se alag vector deta hai.
</details>

**Q7.** Ek prompt 2,000 input tokens aur 500 output tokens ka hai. Price $4/M input, $20/M output. Cost?
<details><summary>Answer dekho 👀</summary>

2000/1e6 × 4 + 500/1e6 × 20 = 0.008 + 0.010 = **$0.018** per call. Output tokens kam the phir bhi aadhe se zyada kharcha unka!
</details>

---

## 👾 Boss Fight: "Token Tinker Lab" 🔬

**Mission:** Ek CLI tool banao jo kisi bhi text file ka token analysis kare aur ek mini BPE tokenizer train karke compare kare.

**Steps:**
1. `projects/token_lab/` folder banao. Ek `sample.txt` me 2-3 paragraphs daalo (English + Hinglish mix).
2. `bpe.py` me class `MiniBPE` banao: `train(text, num_merges)`, `encode(word) -> list[str]`, aur `merges` list store karo (order important!).
3. `lab.py` me file padho aur ek table print karo:
   - Characters, words, `len//4` andaza, `tiktoken` (cl100k_base) count, aur tumhara MiniBPE count (50 merges ke baad)
4. Top 10 sabse lambe tokens print karo jo MiniBPE ne seekhe.
5. Cost estimate print karo (input price CLI argument se: `python lab.py sample.txt --price 4.0`; `argparse` use karo).

**Done ki pehchaan (acceptance criteria):**
- [ ] `MiniBPE.encode("chaiwala")` training ke merges usi order me lagata hai
- [ ] Table me 5 counts side-by-side dikhte hain
- [ ] Code me type hints aur docstrings hain
- [ ] README me 3 observations likhe (jaise "Hinglish me tokens zyada/kam kyun")

**🌶️ Bonus:** `decode(tokens)` bhi likho aur test karo ki `decode(encode(w)) == w` har word ke liye sach hai. Phir merges ko `merges.json` me save/load karo.

> Project ko `projects/token_lab/` me rakho, README likho, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Tokenization kya hai aur LLMs subword kyun use karte hain? | Text ko IDs wale tukdon me todna. Subword = chhota vocab + koi OOV nahi + common words ek token; char aur word level ke beech ka best balance. |
| BPE kaise kaam karta hai? | Characters/bytes se shuru, sabse frequent adjacent pair ko merge karte jao jab tak target vocab size na mile; encode time pe wahi merges order me lagao. |
| Token count kyun matter karta hai? | Billing per token hoti hai, context window tokens me limited hai, aur latency output tokens ke saath badhti hai. |
| One-hot vs embedding? | One-hot: sparse, vocab-size dim, koi similarity nahi. Embedding: dense, low-dim, learned, similar meaning = paas-paas. |
| Cosine similarity aur dot product me fark? | Cosine = length se normalize kiya hua dot product, sirf direction compare karta hai. Normalized vectors pe dono same. |
| Static vs contextual embeddings? | Static (word2vec, GloVe): ek word ek vector. Contextual (BERT, GPT): sentence context ke hisaab se vector. |
| Same text alag LLMs me alag token count kyun? | Har model ka tokenizer alag vocab/merges ke saath train hua hota hai. |

---

## 🌍 Real Duniya me

- **Cost dashboards:** GCCs (Walmart, JPMorgan, Microsoft India jaise) me LLM platform teams har team ka token usage track karti hain aur monthly budget set karti hain. Token counting yahin se shuru hota hai.
- **Indic language AI:** Sarvam AI, AI4Bharat jaise Indian efforts aur bade LLM providers Indian languages ke liye better tokenizers bana rahe hain taaki Hindi/Tamil ka "token tax" kam ho.
- **Search aur recommendation:** Flipkart/Swiggy type apps me product aur query embeddings se "similar items" aur semantic search chalti hai. ("paneer wala kuch spicy" → relevant dishes)
- **Architecture snapshot:** `User text → Tokenizer → Token IDs → Embedding lookup → Transformer layers → ...` Ye pipeline har LLM ke andar hai.

---

## 📚 Free Resources

- **Andrej Karpathy: "Let's build the GPT Tokenizer"** (YouTube, Neural Networks: Zero to Hero series): BPE scratch se. Must watch! https://karpathy.ai/zero-to-hero.html
- **Hugging Face LLM Course, Chapter 6 (Tokenizers library):** https://huggingface.co/learn/llm-course
- **tiktoken GitHub:** https://github.com/openai/tiktoken
- **Jay Alammar, "The Illustrated Word2vec":** https://jalammar.github.io/illustrated-word2vec/
- **Paper:** Mikolov et al. 2013, "Efficient Estimation of Word Representations in Vector Space" (word2vec), search karein
- **Paper:** Sennrich et al. 2016, "Neural Machine Translation of Rare Words with Subword Units" (BPE for NLP), search karein

---

## ✅ Chapter Checklist

- [ ] Token, tokenizer, vocab, encode/decode samajh aaya
- [ ] Char vs word vs subword ke fayde-nuksaan bata sakta/sakti hoon
- [ ] Apna mini BPE chala ke merges dekhe
- [ ] `tiktoken` se real token counts dekhe, "token tax" samjha
- [ ] Token count se cost calculate kar sakta/sakti hoon
- [ ] One-hot vs dense embedding ka fark
- [ ] Cosine similarity formula + NumPy code
- [ ] `king − man + woman ≈ queen` chala ke dekha
- [ ] Boss Fight (Token Tinker Lab) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🔤 TOKEN TINKER  UNLOCKED!  🎉
   +160 XP  ·  Chapter L2-CH09 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH09
git add . && git commit -m "Complete L2-CH09: Tokens aur Embeddings" && git push
```

## ⏭️ Agle Chapter me...

Ab tumhare paas har word ka vector hai. Lekin ek problem bachi hai: "bank" ka vector sentence dekhe bina kaise pata kare ki wo SBI hai ya nadi ka kinara? 🤔 Iska jawab hai duniya ka sabse famous AI idea: **Attention**. Agle chapter me tum NumPy me khud attention likhoge, wahi cheez jo GPT aur Claude ke dil me dhadakti hai! 💓

👉 [L2-CH10: Transformers aur Attention](ch10-transformers-aur-attention.md)

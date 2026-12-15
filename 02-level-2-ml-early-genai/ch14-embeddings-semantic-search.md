# 🧭 L2-CH14: Embeddings aur Semantic Search

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🧭 Similarity Seeker · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** `sentence-transformers` se sentences ke embeddings banana, normalize karke cosine similarity ko ek matrix multiply me nikaalna, NumPy me ek **semantic search index** (add, search, save, load) banana, keyword (TF-IDF) aur semantic search ki taakat-kamzori pehchaanna, hybrid search (RRF) lagana, **Hit@k aur MRR** se search ko numbers me evaluate karna, "koi achha match nahi" ka threshold sochna, aur Hinglish jaisi real problems ko data se theek karna. Boss Fight: AI Customer Support Agent ka "FAQ brain"!
> 📌 **Pehle ye aana chahiye:** [L2-CH09: Tokens aur Embeddings](ch09-tokens-aur-embeddings.md), [L2-CH13: LLM APIs](ch13-llm-apis-claude-openai-gemini.md), [L1-CH12: Math: Vectors Matrices](../01-level-1-foundation/ch12-math-vectors-matrices.md)

---

## 🎬 Kahani: Kirana wale bhaiya ka dimaag 🏪

Tum gali ki kirana dukaan pe jaate ho: "Bhaiya, woh cheez dena jisse daant saaf karte hain, aur woh jo kapde dhone ke baad khushboo deti hai."

Bhaiya ek second me **toothpaste aur fabric conditioner** pakda dete hain. 🪥🧴 Tumne ek bhi product ka naam nahi liya! Bhaiya ne words nahi, **matlab** samjha.

Ab wahi baat ek purane e-commerce search box me likho: "daant saaf karne wali cheez". Result: **"0 products found"** 😭. Kyunki woh sirf **exact words** dhundhta hai. Kisi product ke title me "daant saaf" likha hi nahi.

Ye hai **keyword search vs semantic search** ka farak:
- **Keyword search** = shabd milao. "refund" likha to sirf "refund" wale documents.
- **Semantic search** = matlab milao. "Paise wapas kab aayenge?" aur "Refund kitne din me milega?" ek hi baat hai, chahe ek bhi shabd common na ho. 🧠

Iska jaadu hai **embeddings**: har sentence ko ek vector (numbers ki list) me badlo, aise ki **same matlab wale sentences paas-paas** hon. L2-CH09 me tumne word embeddings dekhe the. Aaj poore **sentences** ke embeddings banayenge, ek search engine banayenge, aur sabse zaroori: **naapenge ki woh kitna achha hai**. Ye RAG (L2-CH16, Level 3) ki neev hai! Claude ke paas embeddings ka endpoint nahi hai, isliye hum free, local `sentence-transformers` use karenge. 🧭

---

## 📅 Day 1: Sentence embeddings aur sentence-transformers 🧠

### 📖 Samjho

**Sentence embedding** = poore sentence/paragraph ka **ek** vector (jaise 384 numbers). Do sentences ka matlab jitna milta-julta, unke vectors ki **cosine similarity** utni zyada.

**Ye models kaise seekhte hain?** (intuition, **contrastive learning**):
- Training data: crores **pairs** jo same matlab ke hain: (sawal, uska jawab), (sentence, uska paraphrase), (title, article).
- Model ko sikhaya jaata hai: **pair ke vectors paas laao**, aur batch ke baaki random sentences se **door rakho** ("in-batch negatives").
- Result: vector space jahan "matlab" = "location". 📍

**Bi-encoder** (ye chapter): query aur document ko **alag-alag** encode karo, phir cosine. Documents ke vectors **pehle se** bana ke rakh sakte ho, isliye lakhon documents me search tez. (Iska bhai **cross-encoder** query + document ko saath padhta hai: zyada accurate, lekin bahut dheema; L3-CH03 me reranking ke liye.)

**`all-MiniLM-L6-v2`**: beginners ka favourite model.
- Chhota (~90 MB download), CPU pe bhi tez, **384 dimensions**.
- Max input ~**256 word pieces**; usse lamba text **kaat diya jaata hai** (truncate)! Lambe documents ko pehle chhote chunks me todo (L3-CH01).
- English pe train hua hai. Hinglish ka kya hoga? Day 4 me naapenge. 😉

**Normalize karna kyun?** 📏
- Cosine = `(a · b) / (|a| × |b|)`. Agar har vector ki length pehle hi **1** kar do (normalize), to cosine = sirf **dot product**.
- Phir 10,000 documents ke saath cosine = **ek matrix multiply**: `doc_vectors @ query_vector`. NumPy ise milliseconds me karta hai. ⚡
- `model.encode(texts, normalize_embeddings=True)` ye khud kar deta hai.

**Cosine score ka matlab:** 1 = same direction (same matlab), 0 = koi rishta nahi. Lekin **absolute value model pe depend karta hai**: ek model ke liye 0.5 "bahut similar" ho sakta hai, doosre ke liye "average". Isliye scores ko **compare** karo, "0.5 = achha" jaisa rule mat banao. ⚠️

### 💻 Code karo

Pehle NumPy me normalize + top-k ka mechanism (koi model nahi, chhote vectors):

```python
import numpy as np

v = np.array([[3.0, 4.0], [1.0, 0.0], [0.6, 0.8]])
norms = np.linalg.norm(v, axis=1, keepdims=True)
vn = v / norms                                  # har row ki length 1
print("norms:", norms.ravel().tolist())
print("normalized:", vn.round(2).tolist())
print("cosine matrix (vn @ vn.T):")
print((vn @ vn.T).round(3))

scores = np.array([0.12, 0.81, 0.45, 0.77, 0.05, 0.63])
k = 3
top = np.argsort(-scores)[:k]                   # sabse bade k scores ke index
print("top-3 idx:", top.tolist(), "scores:", scores[top].tolist())
```

**Output:**
```
norms: [5.0, 1.0, 1.0]
normalized: [[0.6, 0.8], [1.0, 0.0], [0.6, 0.8]]
cosine matrix (vn @ vn.T):
[[1.  0.6 1. ]
 [0.6 1.  0.6]
 [1.  0.6 1. ]]
top-3 idx: [1, 3, 5] scores: [0.81, 0.77, 0.63]
```

`[3, 4]` aur `[0.6, 0.8]` ki lengths alag hain (5 aur 1) lekin **direction same** → cosine **1.0**. Embeddings me bhi yahi: direction = matlab, length nahi. Aur `np.argsort(-scores)` = bade se chhota order (minus lagane se ulta sort). 🔝

**Ab asli sentence embeddings** (`pip install sentence-transformers`; pehli baar model download hoga):

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")        # pehli baar ~90 MB download hoga
sentences = [
    "How do I get a refund for my order?",
    "When will I get my money back?",
    "The delivery boy was very rude.",
    "What time does the shop open?",
]
emb = model.encode(sentences, normalize_embeddings=True)
print("Shape:", emb.shape)
sims = emb @ emb.T                                       # normalized → dot product = cosine
for i in range(1, len(sentences)):
    print(f"{sims[0, i]:.3f}  '{sentences[0]}'  vs  '{sentences[i]}'")
```

**Output** (library/model version ke saath 3rd decimal thoda badal sakta hai):
```
Shape: (4, 384)
0.484  'How do I get a refund for my order?'  vs  'When will I get my money back?'
0.166  'How do I get a refund for my order?'  vs  'The delivery boy was very rude.'
0.162  'How do I get a refund for my order?'  vs  'What time does the shop open?'
```

"Refund" aur "money back" me sirf "I get" aur "my" common hai, phir bhi score **0.484**, baaki do se ~3 guna. Model ne **matlab** pakda! 🎯 Aur dhyan do: 0.484 "100% same" nahi dikhta, lekin **relative ranking** sahi hai. Yahi kaafi hai.

### 🧪 Khud karo (Mission)

- [ ] 5 apne sentences lo (2 jode same matlab wale, 1 alag) aur poori `sims` matrix print karo. Diagonal pe kya hai? Kyun?
- [ ] `normalize_embeddings=False` karke `emb @ emb.T` nikaalo. Values 1 se bade aaye? Ab `sklearn.metrics.pairwise.cosine_similarity(emb)` se compare karo
- [ ] Ek 2,000 words ka paragraph encode karo, phir sirf uske pehle 200 words. Vectors kitne similar hain? (Hint: truncation! `model.max_seq_length` print karo)
- [ ] 🌶️ 1,000 random sentences (jaise `f"order number {i} delayed"`) encode karo aur time naapo (`time.perf_counter()`); `batch_size=16` vs `batch_size=128` compare karo

> 💡 **Pro tip:** Embeddings ek baar banao aur **save** karo (`np.save`). Har query pe saare documents dobara encode karna sabse common beginner galti hai: search 100x dheema ho jaata hai. 🐢

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH14 1 "sentence embeddings, contrastive idea, normalize, cosine matrix"` 🔥

---

## 📅 Day 2: NumPy me Semantic Search Engine 🔎

### 📖 Samjho

Semantic search ke **2 phase**:

```
INDEXING (ek baar, offline)              SEARCH (har query pe, online)
documents → encode → normalize           query → encode → normalize
        → vectors matrix (N × 384)              → scores = vectors @ q  (N scores)
        → disk pe save                          → top-k (argsort) → results
```

**Kitna bada chalega?** Brute force (har document se score) NumPy me:
- 10,000 docs × 384 dims = ~15 MB float32, search ~milliseconds. ✅
- Lakhon docs tak bhi theek-thaak.
- Crores pe slow/mehenga → **ANN (Approximate Nearest Neighbour)** indexes aur **vector databases** (FAISS, Chroma, pgvector: L3-CH02). Lekin andar idea **yahi** hai!

**Kya embed karein?** FAQ ke liye sirf sawal, ya sawal + jawab? Aksar **sawal + jawab** behtar, kyunki user ke words jawab me ho sakte hain. Lekin bahut lamba text matlab "dilute" kar sakta hai. Rule: **dono try karo aur eval se chuno** (Day 4).

**Metadata** 🏷️: har vector ke saath `id`, original text, category, language, date rakho. Search ke baad yahi user ko dikhta hai, aur filter karne me kaam aata hai ("sirf refund category me dhundho").

**"Koi match nahi" problem** 🤷: Search **hamesha** top-k lautata hai, chahe sawal ka FAQ me jawab ho hi nahi ("Samose milte hain?"). Isliye ek **threshold** chahiye: best score usse kam → "Iska jawab mere paas nahi, human agent se baat karein". Threshold kaise chunein? Day 4 me data se.

### 💻 Code karo

Pehle data (`faqs.py`): ek chai delivery app "ChaiKart" ke 13 FAQs:

```python
FAQS = [
    {"id": "refund_time", "q": "How long does a refund take?", "a": "Refunds reach your original payment method in 5-7 working days after cancellation."},
    {"id": "cancel_order", "q": "How can I cancel my order?", "a": "Open My Orders and tap Cancel within 2 minutes of placing the order."},
    {"id": "delivery_area", "q": "Which areas do you deliver to?", "a": "We deliver across Pune city within 5 km of our 12 kitchens."},
    {"id": "delivery_time", "q": "How long does delivery take?", "a": "Most orders arrive in 10-15 minutes."},
    {"id": "late_order", "q": "My order is late, what should I do?", "a": "Track it in My Orders; if it is 20+ minutes late, you get a free chai coupon."},
    {"id": "payment_methods", "q": "Which payment methods are accepted?", "a": "UPI, debit/credit cards, wallets and cash on delivery."},
    {"id": "upi_failed", "q": "My UPI payment failed but money was deducted.", "a": "Failed UPI debits are auto-reversed by your bank within 48 hours."},
    {"id": "coupon_invalid", "q": "Why is my coupon code not working?", "a": "Check the expiry date and minimum order value; one coupon per order."},
    {"id": "cold_food", "q": "My chai arrived cold.", "a": "Sorry! Share a photo in Help and we will replace it or refund it."},
    {"id": "rude_rider", "q": "The delivery partner was rude to me.", "a": "Please report it in Help > Rider issue; we review every complaint within 24 hours."},
    {"id": "sugar_free", "q": "Do you have sugar-free options?", "a": "Yes, every chai can be made sugar-free or with jaggery."},
    {"id": "error_e104", "q": "What does error E104 mean in the app?", "a": "E104 means your login session expired; log out and log in again."},
    {"id": "bulk_order", "q": "Can I order for an office party?", "a": "Yes, bulk orders of 20+ cups need 2 hours notice via the Bulk Order form."},
]
```

Ab search engine (`semantic_index.py`):

```python
import json

import numpy as np
from sentence_transformers import SentenceTransformer

from faqs import FAQS


class SemanticIndex:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)
        self.items, self.vectors = [], None

    def add(self, items, text_key="q"):
        texts = [it[text_key] for it in items]
        vecs = self.model.encode(texts, normalize_embeddings=True, batch_size=32)
        self.items += items
        self.vectors = vecs if self.vectors is None else np.vstack([self.vectors, vecs])

    def search(self, query, k=3):
        qv = self.model.encode([query], normalize_embeddings=True)[0]
        scores = self.vectors @ qv                       # sab FAQs se ek saath cosine
        top = np.argsort(-scores)[:k]
        return [(self.items[i]["id"], round(float(scores[i]), 3)) for i in top]

    def save(self, prefix):
        np.save(f"{prefix}_vectors.npy", self.vectors)
        with open(f"{prefix}_items.json", "w", encoding="utf-8") as f:
            json.dump(self.items, f, ensure_ascii=False)

    def load(self, prefix):
        self.vectors = np.load(f"{prefix}_vectors.npy")
        with open(f"{prefix}_items.json", encoding="utf-8") as f:
            self.items = json.load(f)


index = SemanticIndex()
index.add(FAQS)
print("Index:", index.vectors.shape)
for q in ["When will I get my money back?", "the rider misbehaved with me", "tea was not hot", "Do you sell samosas?"]:
    print(f"{q!r:36} → {index.search(q, k=2)}")
```

**Output:**
```
Index: (13, 384)
'When will I get my money back?'     → [('refund_time', 0.621), ('upi_failed', 0.446)]
'the rider misbehaved with me'       → [('rude_rider', 0.35), ('cold_food', 0.221)]
'tea was not hot'                    → [('cold_food', 0.389), ('upi_failed', 0.212)]
'Do you sell samosas?'               → [('sugar_free', 0.347), ('bulk_order', 0.24)]
```

- Pehle teen **perfect**: "misbehaved" ≈ "rude", "tea not hot" ≈ "chai arrived cold". Ek bhi keyword common nahi! 🎉
- Lekin **"samosas"** wala dekho: FAQ me samosa hai hi nahi, phir bhi top result `sugar_free` with **0.347**, lagbhag "rider misbehaved" (0.35, sahi jawab) jitna! 😬 Matlab "score > 0.3 = achha match" jaisa simple threshold **fail** hoga. Ye problem Day 4 me numbers se samjhenge.

**Save/load** (index ek baar banao, app start pe load karo):

```python
index.save("chaikart")                   # chaikart_vectors.npy + chaikart_items.json
fresh = SemanticIndex()
fresh.load("chaikart")                   # model abhi bhi chahiye (query encode karne ke liye)
print(fresh.search("refund kab milega", k=1))
```

### 🧪 Khud karo (Mission)

- [ ] `index.add(FAQS)` ki jagah sawal + jawab dono embed karo (`text_key` ki jagah `f"{q} {a}"`). Upar ki 4 queries ke results/scores me kya badla?
- [ ] `search()` me `category` filter jodo (har FAQ ko `category` do: payments, delivery, account...) aur sirf usi category me dhundho
- [ ] `search()` me `min_score` parameter jodo: best score kam ho to `[]` lautao. 0.3 rakho aur "samosa" query try karo. Koi sahi query bhi kat gayi?
- [ ] 🌶️ 10,000 nakli FAQs (`f"Question number {i} about topic {i % 50}"`) add karke search time naapo. `np.argsort` ki jagah `np.argpartition(-scores, k)[:k]` (phir sirf un k ko sort) kitna tez hai?

> 💡 **Pro tip:** Index ke saath **model ka naam aur version** bhi save karo (jaise `meta.json`). Kal kisi ne model badla aur purane vectors ke saath naye model se query encode ki, to scores bakwaas aayenge aur koi error bhi nahi aayega! 🕳️ Vectors aur query **same model** se bane hone chahiye.

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH14 2 "SemanticIndex: add, search, save, load; threshold problem"` 🔥

---

## 📅 Day 3: Keyword vs Semantic vs Hybrid ⚔️

### 📖 Samjho

**Keyword search** (TF-IDF, BM25) 🔤:
- Har document ko words ke count/weights se represent karo. **TF** (term frequency: word kitni baar) × **IDF** (inverse document frequency: rare words ko zyada weight, "the", "hai" ko kam).
- **BM25** = TF-IDF ka behtar version (document length ka dhyan, word repeat hone ka "saturation"). Elasticsearch/OpenSearch ka default. Google se pehle ke search engines ki rooh! 🏛️

| | Keyword (TF-IDF/BM25) | Semantic (embeddings) |
|---|---|---|
| Synonyms/paraphrase ("money back" ≈ "refund") | ❌ | ✅ |
| Exact codes, IDs, naam ("E104", "#CK1042", "IFSC") | ✅ | ⚠️ kabhi miss |
| Naye/rare words, product names | ✅ | ⚠️ model ne dekhe na hon to |
| Typos | ❌ (bina fuzzy) | ✅ thoda |
| Doosri bhasha/Hinglish | ❌ (exact word chahiye) | ⚠️ model pe depend |
| Explainable ("ye word match hua") | ✅ | ❌ |
| Setup | Sasta, koi model nahi | Model + vectors ka storage |

**Hybrid search** 🤝: dono chalao aur results **jodo**. Production RAG systems me bahut common (L4-CH10).
- **Reciprocal Rank Fusion (RRF):** har list me document ko rank `r` pe `1 / (k + r)` points (k aksar 60). Dono lists ke points jodo. Faayda: alag-alag scale ke scores (TF-IDF 0.2 vs cosine 0.6) ko normalize karne ki zaroorat nahi, sirf **rank** chahiye.
- **Weighted sum:** `α × semantic_score + (1 − α) × keyword_score` (scores normalize karke). α ko eval se tune karo.
- ⚠️ Hybrid **hamesha** behtar nahi hota! Agar ek method kaafi kamzor hai, to barabar weight dene se result gir sakta hai. **Naapo, maano mat** (Day 4 me dekhoge!).

### 💻 Code karo

Teen queries pe dono ka muqabla (`pip install scikit-learn`, L2-CH03 me kar chuke ho):

```python
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer

from faqs import FAQS

docs = [f"{f['q']} {f['a']}" for f in FAQS]
ids = [f["id"] for f in FAQS]

tfidf = TfidfVectorizer(lowercase=True)
doc_tfidf = tfidf.fit_transform(docs)                     # keyword "vectors" (sparse, vocab-size dims)

model = SentenceTransformer("all-MiniLM-L6-v2")
doc_emb = model.encode(docs, normalize_embeddings=True)   # meaning vectors (384 dims)


def keyword_top(query):
    scores = (doc_tfidf @ tfidf.transform([query]).T).toarray().ravel()
    i = int(np.argmax(scores))
    return ids[i], round(float(scores[i]), 2)


def semantic_top(query):
    scores = doc_emb @ model.encode([query], normalize_embeddings=True)[0]
    i = int(np.argmax(scores))
    return ids[i], round(float(scores[i]), 2)


for q in ["When will I get my money back?", "app shows E104", "paise wapas kab aayenge"]:
    print(f"{q!r:34} keyword → {keyword_top(q)}  semantic → {semantic_top(q)}")
```

**Output:**
```
'When will I get my money back?'   keyword → ('late_order', 0.21)  semantic → ('refund_time', 0.54)
'app shows E104'                   keyword → ('error_e104', 0.46)  semantic → ('error_e104', 0.71)
'paise wapas kab aayenge'          keyword → ('refund_time', 0.0)  semantic → ('cold_food', 0.17)
```

Teen sabak, teen lines me:
1. **"money back":** keyword ne "my order", "what" jaise words pe `late_order` pakda (galat). Semantic ne matlab se `refund_time` (sahi). 🧠
2. **"E104":** dono sahi. Exact code wale queries pe keyword strong hota hai (yahan semantic ne bhi pakda, lekin hazaaron codes me aksar miss karta hai).
3. **"paise wapas kab aayenge"** (pure Hinglish): keyword ka score **0.0**! Koi word match hi nahi hua, aur `argmax` ne bas **pehla** FAQ (`refund_time`) de diya. **Sahi lag raha hai, lekin sirf luck se!** 🎲 Semantic ne bhi galat (`cold_food`, score sirf 0.17). English model ko Hinglish samajh nahi aayi.

Lesson #3 bahut important hai: **score dekhe bina result pe bharosa mat karo**. 0.0 score wala "match" match nahi hai. 🕵️

### 🐛 Bug dhundho

```python
def search(query, k=3):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    doc_vecs = model.encode([f["q"] for f in FAQS], normalize_embeddings=True)
    qv = model.encode([query])[0]
    scores = doc_vecs @ qv
    return np.argsort(scores)[:k]
```

**Teen** bugs:
1. Har query pe model load + saare docs encode: bahut dheema. Bahar ek baar karo.
2. Query **normalize nahi** ki: scores cosine nahi rahe (ranking same rahegi, lekin threshold ka matlab badal jaayega).
3. `np.argsort(scores)[:k]` = **sabse kharab** k results! `np.argsort(-scores)[:k]` chahiye. 😅

### 🧪 Khud karo (Mission)

- [ ] `TfidfVectorizer` ki jagah BM25 try karo (`pip install rank-bm25`; ⚠️ API verify karein) aur same 3 queries chalao
- [ ] "My order CK1042 is late" jaisi query banao jisme ID bhi hai aur matlab bhi. Dono methods kya dete hain?
- [ ] Typos: "refnd kab milega", "cupon not wrking". Kaun behtar?
- [ ] 🌶️ Weighted hybrid likho: dono scores ko min-max normalize karo, `α × sem + (1 − α) × kw`, aur α = 0, 0.3, 0.5, 0.7, 1.0 pe teeno queries ke top results dekho

> 💡 **Pro tip:** Production search me ek **"exact match fast path"** rakho: query me order ID, error code, phone number jaisa pattern (regex) mile to pehle seedha database/keyword lookup karo. Embeddings ko woh kaam mat do jo ek `WHERE id = ...` 1 ms me kar deta hai. ⚡

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH14 3 "TF-IDF vs semantic, RRF hybrid, score-zero trap"` 🔥

---

## 📅 Day 4: Search ko naapo: Hit@k, MRR, threshold, Hinglish fix 📏

### 📖 Samjho

"Search achha lag raha hai" engineering nahi hai. **Eval set** banao:
- 20-100 **real jaise queries**, har ek ke saath **sahi FAQ id** (gold label).
- Mix: English paraphrase, Hinglish, typos, exact codes, aur **out-of-scope** queries (jinka jawab FAQ me nahi).
- Queries FAQ text se **copy mat** karo (warna sab 100% aayega aur kuch seekhoge nahi).

**Metrics** (har query pe sahi FAQ kis rank pe aaya):
- **Hit@1** = kitne % queries me sahi FAQ **pehle number** pe. (Chatbot ke liye sabse important: usually top-1 hi user ko dikhta hai.)
- **Hit@3** (Recall@3) = sahi FAQ top 3 me? (RAG me top-3 LLM ko jaate hain, to ye bhi kaam ka.)
- **MRR (Mean Reciprocal Rank)** = average of `1/rank`. Rank 1 → 1.0, rank 2 → 0.5, rank 3 → 0.33. Ek number me "kitna upar" ka hisaab.

**Threshold kaise chunein:** in-scope queries ke **top scores** aur out-of-scope ke top scores ka distribution dekho. Agar dono overlap karte hain, to koi bhi threshold kuch galtiyan karega: ya to sahi queries reject (user frustrated), ya bakwaas match (galat jawab). Business decide karta hai kaunsi galti sasti hai. Support bot me aksar: **doubt ho to human ko bhejo.** 🙋

**Embedding model kaise chunein?**
- Hugging Face ka **MTEB leaderboard** (Massive Text Embedding Benchmark) achha starting point hai.
- Lekin **final faisla apne eval set pe**: language (Hinglish!), domain (medical/legal/code), dimensions (storage), speed (CPU/GPU), max length, license, cost.
- API options bhi hain (OpenAI, Google Gemini, Cohere, Voyage AI jinhe Anthropic docs embeddings ke liye suggest karte hain; sab ke model naam aur pricing **verify karein**). Local models: free, private, lekin infra tumhara.

### 💻 Code karo

Eval set (`evalset.py`): 20 queries (English + Hinglish + code) aur 3 out-of-scope:

```python
EVAL = [
    ("When will I get my money back?", "refund_time"),
    ("refund kab milega", "refund_time"),
    ("I want to cancel what I ordered", "cancel_order"),
    ("order cancel kaise karu", "cancel_order"),
    ("do you deliver in Kothrud?", "delivery_area"),
    ("how fast will my tea come", "delivery_time"),
    ("its been 30 minutes and still no chai", "late_order"),
    ("can I pay with Google Pay", "payment_methods"),
    ("paise kat gaye par payment fail ho gaya", "upi_failed"),
    ("promo code is showing invalid", "coupon_invalid"),
    ("tea was not hot", "cold_food"),
    ("chai thandi thi", "cold_food"),
    ("the rider misbehaved with me", "rude_rider"),
    ("is there an option without sugar", "sugar_free"),
    ("need 50 cups for an office meeting", "bulk_order"),
    ("discount code not applying", "coupon_invalid"),
    ("paise wapas kab aayenge", "refund_time"),
    ("bina cheeni wali chai milti hai?", "sugar_free"),
    ("rider ne badtameezi ki", "rude_rider"),
    ("app shows E104", "error_e104"),
]
OUT_OF_SCOPE = ["Do you sell samosas?", "What is the capital of France?", "mera laptop slow chal raha hai"]
```

Teeno methods ka report card (`eval_search.py`):

```python
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer

from evalset import EVAL, OUT_OF_SCOPE
from faqs import FAQS

MODEL_NAME = "all-MiniLM-L6-v2"
docs = [f"{f['q']} {f['a']}" for f in FAQS]
ids = [f["id"] for f in FAQS]

tfidf = TfidfVectorizer(lowercase=True)
doc_tfidf = tfidf.fit_transform(docs)
model = SentenceTransformer(MODEL_NAME)
doc_emb = model.encode(docs, normalize_embeddings=True)


def keyword(query):
    scores = (doc_tfidf @ tfidf.transform([query]).T).toarray().ravel()
    return [ids[i] for i in np.argsort(-scores, kind="stable")]


def semantic(query):
    scores = doc_emb @ model.encode([query], normalize_embeddings=True)[0]
    return [ids[i] for i in np.argsort(-scores, kind="stable")]


def top_score(query):
    return float(np.max(doc_emb @ model.encode([query], normalize_embeddings=True)[0]))


def rrf(*rankings, k=60):
    """Reciprocal Rank Fusion: har list me rank r pe 1/(k + r) points."""
    score = {}
    for ranking in rankings:
        for r, doc_id in enumerate(ranking, start=1):
            score[doc_id] = score.get(doc_id, 0) + 1 / (k + r)
    return sorted(score, key=lambda d: -score[d])


def evaluate(rank_fn):
    hit1 = hit3 = rr = 0.0
    for query, gold in EVAL:
        pos = rank_fn(query).index(gold) + 1          # sahi FAQ kis rank pe aaya
        hit1 += pos == 1
        hit3 += pos <= 3
        rr += 1 / pos
    n = len(EVAL)
    return f"Hit@1={hit1 / n:.2f}  Hit@3={hit3 / n:.2f}  MRR={rr / n:.2f}"


print("model:", MODEL_NAME, "| queries:", len(EVAL))
print(f"{'keyword (TF-IDF)':<18}", evaluate(keyword))
print(f"{'semantic':<18}", evaluate(semantic))
print(f"{'hybrid (RRF)':<18}", evaluate(lambda q: rrf(keyword(q), semantic(q))))
print("semantic failures:", [(q, semantic(q)[0]) for q, gold in EVAL if semantic(q)[0] != gold])
in_scope = [top_score(q) for q, _ in EVAL]
print(f"top score → in-scope: min={min(in_scope):.2f}, median={np.median(in_scope):.2f} | "
      f"out-of-scope: {[round(top_score(q), 2) for q in OUT_OF_SCOPE]}")
```

**Output:**
```
model: all-MiniLM-L6-v2 | queries: 20
keyword (TF-IDF)   Hit@1=0.65  Hit@3=0.85  MRR=0.74
semantic           Hit@1=0.90  Hit@3=0.95  MRR=0.93
hybrid (RRF)       Hit@1=0.65  Hit@3=0.85  MRR=0.78
semantic failures: [('paise wapas kab aayenge', 'cold_food'), ('bina cheeni wali chai milti hai?', 'cold_food')]
top score → in-scope: min=0.16, median=0.47 | out-of-scope: [0.25, 0.23, 0.3]
```

Is report card ko dhyan se padho, ye poora chapter hai: 📊
1. **Semantic jeeta** (Hit@1 0.90 vs keyword 0.65). Paraphrases pe embeddings ka kamaal.
2. **Hybrid (RRF) semantic se KHARAB** (0.65)! Keyword itna kamzor tha ki barabar weight ne achhe results neeche kar diye. "Hybrid hamesha better" ek myth hai; **naapo**. (Weighted hybrid ya bade FAQ set pe kahani badal sakti hai.)
3. **Failures dono pure Hinglish** hain ("paise wapas", "bina cheeni"). English model ki seema.
4. **Threshold:** ek sahi query ka top score sirf **0.16** hai, jabki out-of-scope "laptop slow" ka **0.3**. Koi bhi ek threshold dono ko alag nahi kar sakta. Ise theek karna padega.

**"Multilingual model lagao, Hinglish theek!"** Socha humne bhi. Same script, `MODEL_NAME = "paraphrase-multilingual-MiniLM-L12-v2"` (~470 MB download):

**Output (humare run me; tumhare bhi aas-paas hona chahiye):**
```
model: paraphrase-multilingual-MiniLM-L12-v2 | queries: 20
keyword (TF-IDF)   Hit@1=0.65  Hit@3=0.85  MRR=0.74
semantic           Hit@1=0.70  Hit@3=0.90  MRR=0.80
...
```

**Kharab ho gaya** (0.90 → 0.70)! 😲 Kyun? "Multilingual" models aksar Hindi ko **Devanagari** (पैसे वापस) me seekhte hain. Roman script wali Hinglish ("paise wapas") unke liye bhi ajeeb hai, aur English queries pe ye chhota model MiniLM se kamzor nikla. **Model ka naam mat dekho, apne data pe eval dekho.** Ye ek line tumhe kai galat production decisions se bachayegi. 🛡️

**Asli fix: data!** Har FAQ ke saath kuch Hinglish **variants** index karo (test queries se copy kiye bina), aur har FAQ ka best variant score lo:

```python
import numpy as np
from sentence_transformers import SentenceTransformer

from evalset import EVAL
from faqs import FAQS

# Har FAQ ke 1-2 Hinglish variants (test queries se copy NAHI kiye)
VARIANTS = {
    "refund_time": ["refund aane me kitne din lagte hain", "paisa return kab hoga"],
    "cancel_order": ["order cancel karna hai"],
    "late_order": ["order abhi tak nahi aaya, bahut late hai"],
    "upi_failed": ["UPI fail hua lekin account se paisa kat gaya"],
    "cold_food": ["chai garam nahi thi"],
    "rude_rider": ["delivery wale ne batameezi se baat ki"],
    "sugar_free": ["cheeni ke bina chai", "sugar nahi chahiye"],
    "bulk_order": ["office ke liye zyada cups chahiye"],
}

model = SentenceTransformer("all-MiniLM-L6-v2")
texts, owners = [], []
for f in FAQS:
    for t in [f"{f['q']} {f['a']}"] + VARIANTS.get(f["id"], []):
        texts.append(t)
        owners.append(f["id"])
emb = model.encode(texts, normalize_embeddings=True)


def rank(query):
    scores = emb @ model.encode([query], normalize_embeddings=True)[0]
    best = {}
    for s, owner in zip(scores, owners):              # har FAQ ka best variant score
        best[owner] = max(best.get(owner, -1.0), float(s))
    return sorted(best, key=lambda d: -best[d])


hits = sum(rank(q)[0] == gold for q, gold in EVAL)
print(f"Vectors: {len(texts)} ({len(FAQS)} FAQs + {len(texts) - len(FAQS)} variants) | Hit@1 = {hits / len(EVAL):.2f}")
print("failures:", [(q, rank(q)[0]) for q, g in EVAL if rank(q)[0] != g])
```

**Output:**
```
Vectors: 23 (13 FAQs + 10 variants) | Hit@1 = 1.00
failures: []
```

Sirf **10 Hinglish lines** jodne se 0.90 → **1.00**, bina model badle, bina GPU ke! 🎉 Industry me bhi yahi hota hai: real user queries ke logs dekh ke variants/synonyms jodte hain.

⚠️ **Imaandari ka note:** 20 queries bahut kam hain, aur variants likhte waqt humne failures dekhe the. Ye thoda "test set pe tuning" hai. Sahi tareeka: variants ek **dev set** dekh ke likho, aur final number ek alag **test set** pe report karo (L1-CH16 wala train/test split ka idea!). Boss Fight me yahi karoge.

**Mini-RAG preview** (search + Claude = jawab apne shabdon me; L2-CH16 ka trailer):

```python
import os
import anthropic

client = anthropic.Anthropic()
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")

query = "Refund kitne din me aata hai? Aur kya coupon bhi wapas milega?"
hits = index.search(query, k=2)                      # Day 2 wala SemanticIndex
faq_by_id = {f["id"]: f for f in FAQS}
context = "\n".join(f"<faq id='{i}'>Q: {faq_by_id[i]['q']}\nA: {faq_by_id[i]['a']}</faq>" for i, _ in hits)

resp = client.messages.create(
    model=MODEL, max_tokens=16000, output_config={"effort": "low"},
    system="Tum ChaiKart support ho. SIRF diye gaye FAQs se Hinglish me jawab do. Jo FAQ me nahi, uske liye bolo: 'Iske liye human agent se baat karein.'",
    messages=[{"role": "user", "content": f"<faqs>\n{context}\n</faqs>\n\nSawal: {query}"}],
)
if resp.stop_reason == "end_turn":
    print("".join(b.text for b in resp.content if b.type == "text"))
```

**Output (example):**
```
Refund cancellation ke baad 5-7 working days me aapke original payment method me aa jaata hai. Coupon wapas milne ke baare me FAQ me jaankari nahi hai, iske liye human agent se baat karein. 🙏
```

Search ne sahi FAQ dhoondha, Claude ne usse **sirf usi ke basis pe** jawab banaya, aur jo nahi pata tha uspe "human agent" bola. Yahi **RAG** hai! 📄🧠

### 🧪 Khud karo (Mission)

- [ ] Eval set me 10 aur queries jodo: 3 typos, 3 "order ID + complaint", 4 Hinglish. Teeno methods ke numbers kaise badle?
- [ ] Embed karne wala text badlo: sirf `q` vs `q + a`. Eval me kaunsa jeeta?
- [ ] 10 out-of-scope queries banao aur ek **threshold sweep** karo (0.15 se 0.45, 0.05 ke steps): har threshold pe kitni sahi queries reject hui vs kitni out-of-scope accept hui. Table banao
- [ ] 🌶️ Query rewriting: Hinglish query ko pehle Claude se English me translate karwao (`effort="low"`), phir search. Variants wale fix se compare karo: accuracy, latency aur cost

> 💡 **Pro tip:** Search system ka eval set ek **living asset** hai. Production me jab bhi bot galat FAQ de (user ne 👎 kiya, ya human agent ko jaana pada), woh query + sahi FAQ eval set me jodo. 3 mahine me tumhare paas sabse keemti dataset hoga. 💎

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH14 4 "Hit@k, MRR, threshold, multilingual surprise, Hinglish variants"` 🔥

---

## 📝 Complete Revision Notes

> Semantic search ka poora toolkit ek jagah. 🧭

### 1. Key concepts
- **Sentence embedding:** poore text ka ek dense vector; same matlab → paas-paas.
- **Contrastive training:** matching pairs paas, in-batch negatives door.
- **Bi-encoder:** query aur docs alag encode, docs pehle se index; tez. **Cross-encoder:** saath padhta, accurate lekin dheema (reranking, L3-CH03).
- **all-MiniLM-L6-v2:** 384 dims, ~256 word-piece limit (truncate!), English-trained, CPU-friendly.
- **Normalize:** length 1 → cosine = dot product → sab docs ka score ek matrix multiply.
- **Score scale model-specific:** absolute thresholds transfer nahi hote; ranking aur eval dekho.
- **Index:** vectors (N × d) + metadata (id, text, category) + model name; disk pe save.
- **Brute force** lakhon tak theek; uske aage ANN/vector DB (L3-CH02).
- **Keyword (TF-IDF/BM25):** exact words, codes, IDs me strong; synonyms/Hinglish me fail; 0 score = koi match nahi.
- **Hybrid:** RRF (`1/(k + rank)`) ya weighted sum; hamesha behtar nahi, eval se tune.
- **Metrics:** Hit@1, Hit@k (Recall@k), MRR (`mean(1/rank)`).
- **Threshold:** in-scope vs out-of-scope top-score distributions; overlap = trade-off; doubt me human handoff.
- **Model choice:** MTEB se shortlist, apne eval se faisla; "multilingual" ≠ Roman Hinglish me achha.
- **Data fixes:** query variants/synonyms, query rewriting, exact-match fast path.

### 2. Syntax cheat-sheet

```python
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2")
emb = model.encode(texts, normalize_embeddings=True, batch_size=32)   # (N, 384)
q = model.encode([query], normalize_embeddings=True)[0]
scores = emb @ q                         # cosine (normalized)
top = np.argsort(-scores)[:k]            # bade se chhote
np.save("vectors.npy", emb); emb = np.load("vectors.npy")

from sklearn.feature_extraction.text import TfidfVectorizer
tfidf = TfidfVectorizer(); X = tfidf.fit_transform(docs)
kw_scores = (X @ tfidf.transform([query]).T).toarray().ravel()

rrf_score[d] += 1 / (60 + rank)          # har ranking list ke liye
mrr = mean(1 / rank_of_gold)
```

### 3. Kab kya?

| Situation | Choice |
|---|---|
| Paraphrases, natural language sawal | Semantic |
| Order IDs, error codes, SKU, naam | Keyword / exact-match fast path |
| Mixed real-world traffic | Hybrid (eval se weights) |
| Hinglish/regional queries | Variants + eval; query rewriting; model comparison |
| "Jawab FAQ me nahi" | Threshold + human handoff |
| Crores documents | Vector DB / ANN (L3-CH02) |

### 4. ⚠️ Common galtiyan
1. Har query pe saare documents dobara encode karna.
2. Query aur docs alag models se encode karna (silent garbage).
3. `np.argsort(scores)[:k]` (sabse kharab k!) ki jagah `np.argsort(-scores)[:k]`.
4. Keyword score 0 wale "match" ko sahi maan lena.
5. "0.5 se upar = match" jaisa fixed threshold bina data ke.
6. Hybrid ko bina naape behtar maan lena; model ko naam dekh ke chunna.
7. Lambe documents bina chunking ke embed karna (truncation).
8. Eval queries FAQ text se copy karna, ya test set dekh ke tuning.

### 5. 🔑 Yaad rakhne wali 5 baatein
1. Embedding = matlab ka GPS coordinate; normalize karo, phir dot product = cosine.
2. Index ek baar banao (vectors + metadata + model naam), search me sirf query encode.
3. Keyword exact cheezon me, semantic matlab me strong; hybrid ko eval se saabit karo.
4. Hit@1, Hit@3, MRR + out-of-scope check = search ka report card.
5. Model se pehle data theek karo: variants, synonyms, real user queries.

---

## 🧠 Quiz Time

**Q1.** Vectors `a = [2, 0]` aur `b = [5, 0]` ki cosine similarity kya hai? Dot product?
<details><summary>Answer dekho 👀</summary>

Cosine = **1.0** (same direction). Dot product = **10** (length ka asar). Isliye normalize karke dot product lete hain, taaki sirf direction (matlab) compare ho.
</details>

**Q2.** Output kya aayega?
```python
import numpy as np
scores = np.array([0.2, 0.9, 0.5])
print(np.argsort(scores)[:1], np.argsort(-scores)[:1])
```
<details><summary>Answer dekho 👀</summary>

`[0] [1]`. Pehla sabse **chhota** score ka index (0.2 → index 0), doosra sabse **bada** (0.9 → index 1). Search me doosra wala chahiye.
</details>

**Q3.** 3 queries me sahi FAQ ranks 1, 2 aur 4 pe aaye. Hit@1, Hit@3 aur MRR?
<details><summary>Answer dekho 👀</summary>

Hit@1 = 1/3 = **0.33**. Hit@3 = 2/3 = **0.67**. MRR = (1 + 0.5 + 0.25) / 3 = **0.58**.
</details>

**Q4.** User ne "Order #CK1042 ka status?" poochha. Semantic search ne kisi aur order wala FAQ diya. Fix?
<details><summary>Answer dekho 👀</summary>

IDs/codes ke liye **exact-match fast path** (regex se `CK\d+` pakdo → database lookup / tool call) ya keyword/hybrid search. Embeddings exact strings ke liye bani hi nahi hain. (L3-CH05 me ye `get_order_status` tool banega!)
</details>

**Q5.** 🐛 Index `all-MiniLM-L6-v2` se bana, kisi ne app me model `all-mpnet-base-v2` kar diya. Kya hoga?
<details><summary>Answer dekho 👀</summary>

Dimensions alag (384 vs 768) hone se shape error aayega. Agar dimensions same hote to aur bura: **koi error nahi, lekin bakwaas results**, kyunki do models ke vector spaces alag hain. Index ke saath model ka naam save karo aur load pe check karo; model badla to poora index dobara banao.
</details>

**Q6.** Tumhari team boli "hybrid search lagao, hamesha better hota hai." Tum kya karoge?
<details><summary>Answer dekho 👀</summary>

Eval set pe keyword, semantic, hybrid (RRF aur weighted, alag α) teeno naapo. Is chapter me RRF ne semantic ko neeche gira diya tha. Jo numbers me jeete, wahi lagao, aur production queries badalne pe dobara naapo.
</details>

**Q7.** Kyun ek "multilingual" model Roman Hinglish pe English model se kharab ho sakta hai?
<details><summary>Answer dekho 👀</summary>

Multilingual models aksar Hindi ko Devanagari script me seekhte hain; Roman Hinglish ("paise wapas") unke training data me kam hoti hai. Saath hi chhote multilingual models English pe bhi kamzor ho sakte hain. Naam se nahi, apne data ke eval se model chuno.
</details>

---

## 👾 Boss Fight: "ChaiKart FAQ Brain" 🧠🎧 (AI Customer Support Agent v0.5)

**Mission:** Ek support bot ka "dimaag" banao: ~30 FAQs pe semantic search jo Hinglish samjhe, out-of-scope sawal pe human handoff kare, aur jiski quality **numbers** me saabit ho.

**Steps:**
1. Structure:
   ```
   projects/ch14-faq-brain/
   ├── README.md
   ├── data/
   │   ├── faqs.json            # 30+ FAQs: id, category, q, a, variants (Hinglish)
   │   ├── dev_queries.jsonl    # 25 queries + gold id (isko dekh ke variants likho)
   │   └── test_queries.jsonl   # 25 alag queries + gold id + 8 out-of-scope (sirf end me chalao!)
   ├── build_index.py           # faqs.json → vectors.npy + items.json + meta.json (model naam)
   ├── search.py                # keyword, semantic, hybrid (RRF + weighted), exact-match fast path
   ├── evaluate.py              # Hit@1, Hit@3, MRR per method + threshold sweep table
   └── api.py                   # FastAPI: GET /search?q=...&k=3
   ```
2. FAQs apne pasand ke business ke liye likho (chai delivery, college admission office, gym, clinic...). Har FAQ ke 1-3 Hinglish variants.
3. `search.py`: order ID / error code jaise patterns ke liye regex fast path; baaki ke liye semantic (ya eval-winning hybrid).
4. Threshold **dev set** pe chuno; best score kam ho to response: `{"answer": null, "handoff": true, "message": "Human agent se connect kar rahe hain"}`.
5. `evaluate.py` ka final report **test set** pe: method-wise table + out-of-scope handling (kitne sahi handoff).
6. `api.py`: `/search` JSON me top-k (id, q, a, score) + `handoff` flag. Startup pe index **load** ho, har request pe build nahi.

**Done ki pehchaan (acceptance criteria):**
- [ ] 30+ FAQs, Hinglish variants ke saath; index disk pe save aur load
- [ ] Teen methods (keyword, semantic, hybrid) ka Hit@1/Hit@3/MRR table README me
- [ ] Test set pe best method **Hit@1 ≥ 0.85**
- [ ] Out-of-scope queries me se zyada-tar pe handoff, aur threshold ka trade-off table README me
- [ ] Dev/test split: variants sirf dev dekh ke likhe gaye
- [ ] `/search` endpoint < 100 ms per query (CPU, local) aur `meta.json` me model naam

**🌶️ Bonus:** Day 4 ka mini-RAG `/answer` endpoint: top-2 FAQs + Claude se grounded Hinglish jawab, aur FAQ me na ho to handoff. 🌶️🌶️ Doosre embedding model se (MTEB se shortlist karke) same eval chalao aur "model comparison" section README me likho.

> Commit karo: `git add projects/ch14-faq-brain && git commit -m "Boss fight: ChaiKart FAQ Brain semantic search" && git push`

> 🌟 **Signature Project unlock:** Ye **🎧 AI Customer Support Agent (#5) ka v0.5** ("FAQ brain") aur **📄 Chat With Your Documents (#2) ka v0.5** hai. L3-CH05 me isme `get_order_status` aur `create_ticket` tools judenge! [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Embeddings kya hain aur semantic search kaise kaam karta hai? | Text → dense vector jahan similar matlab paas; docs offline encode + index; query encode → cosine (normalized dot) → top-k. Bi-encoder for retrieval, cross-encoder for reranking. |
| Cosine similarity hi kyun, Euclidean kyun nahi? | Cosine direction (matlab) naapta hai, length ka asar hata deta hai. Normalized vectors pe cosine ranking aur Euclidean ranking same hoti hai; dot product sabse sasta compute. |
| Keyword vs semantic search? Kab kya? | Keyword: exact terms, IDs, codes, rare names, explainable. Semantic: paraphrase, synonyms, natural language. Production me aksar hybrid + exact-match path, eval se tuned. |
| Search quality kaise measure karoge? | Labelled query set (real queries, edge cases, out-of-scope) → Hit@k/Recall@k, MRR (aur nDCG graded relevance ke liye); dev/test split; production feedback se set badhao. |
| Embedding model kaise choose karoge? | MTEB se shortlist → apne domain/language eval set pe compare → dims/storage, latency, max length, license, cost, privacy (local vs API). |
| "No good match" kaise handle karoge? | Score threshold dev set pe tune (in-scope vs out-of-scope distributions), fallback/handoff, ya LLM se "context me jawab hai?" check; precision vs recall business ke hisaab se. |
| **System design:** 5 lakh support articles pe search, 200 QPS. | Offline: chunk → embed (batch, GPU) → vector DB with ANN (HNSW) + metadata filters; BM25 index saath me. Online: exact-match path → hybrid retrieve top-50 → cross-encoder rerank top-5 → cache popular queries. Eval: golden set + click/feedback logs; re-index pipeline on article updates (L3-CH02, L4-CH10). |

---

## 🌍 Real Duniya me

- **E-commerce search** (Flipkart/Amazon jaise): "daant saaf karne wali cheez" type queries, Hinglish aur typos ke liye hybrid search + embeddings; exact SKU/brand ke liye keyword. 🛒
- **Customer support:** Ticket aate hi similar purane tickets/FAQ suggest karna; duplicate tickets merge karna (same embedding cluster).
- **RAG ka retrieval layer:** Har "chat with your docs" product ke andar yahi engine hai (L2-CH16, Level 3).
- **Recommendations:** "Ye job tumhare resume se milti-julti hai", "Similar products": embeddings + nearest neighbours.
- **Indic language search:** India me Roman Hinglish + Devanagari + English mixed queries badi challenge hai; companies apne logs se variants aur fine-tuned embedding models (L3-CH09) se isse sambhalti hain. 🇮🇳

---

## 📚 Free Resources

- **Sentence-Transformers docs** (models, semantic search, training): https://www.sbert.net/
- **Hugging Face MTEB leaderboard** (embedding models ki ranking; search karein "MTEB leaderboard")
- **Paper:** "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks" (Reimers & Gurevych, 2019), search karein
- **Hugging Face LLM Course** (semantic search with embeddings section): https://huggingface.co/learn/llm-course
- **scikit-learn TF-IDF docs** (`TfidfVectorizer`): https://scikit-learn.org/stable/modules/feature_extraction.html
- **"Reciprocal Rank Fusion" paper** (Cormack et al., 2009), search karein
- **Anthropic docs: embeddings page** (Claude ke saath kaunse embedding providers use karein; search karein "Claude docs embeddings")

---

## ✅ Chapter Checklist

- [ ] Sentence embeddings aur contrastive training ka intuition
- [ ] Bi-encoder vs cross-encoder ka fark
- [ ] Normalize + matrix multiply se cosine; `argsort(-scores)` se top-k
- [ ] `SemanticIndex`: add, search, save, load (model naam ke saath)
- [ ] TF-IDF keyword search aur uski taakat/kamzori; score-0 trap
- [ ] RRF hybrid implement kiya
- [ ] Hit@1, Hit@3, MRR wala eval chalaya
- [ ] Threshold ka trade-off aur human handoff
- [ ] Multilingual surprise aur Hinglish variants fix
- [ ] Boss Fight: ChaiKart FAQ Brain GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🧭 SIMILARITY SEEKER  UNLOCKED!  🎉
   +180 XP  ·  Chapter L2-CH14 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH14
git add . && git commit -m "Complete L2-CH14: Embeddings aur Semantic Search" && git push
```

## ⏭️ Agle Chapter me...

Tumhara FAQ Brain taiyaar hai! 🧠 Lekin abhi `/search` endpoint **koi bhi** call kar sakta hai. Kal koi script 1 lakh requests/minute bheje to? Tumhara server bhi gaya aur Claude ka bill bhi! 💸 Aur jab har user ke **apne** documents honge, to Priya ke documents Rahul ko na dikhein, ye kaise pakka karoge? Agle chapter me **Backend Security**: passwords ko sahi se hash karna, **JWT**, **OAuth 2.0**, API keys, aur **rate limiting** jo tum khud Python me banaoge. 🔐

👉 [L2-CH15: Backend Security: Auth JWT Rate Limiting](ch15-backend-auth-jwt-rate-limiting.md)

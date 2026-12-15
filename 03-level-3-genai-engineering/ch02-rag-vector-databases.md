# 🗃️ L3-CH02: RAG 2: Vector Databases

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 🗃️ Vector Vault Keeper · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** Distance metrics (cosine, dot, L2) sahi chunna, ANN algorithms (IVF, HNSW, PQ) ko andar se samajhna aur NumPy me toy version likhna, FAISS se index banana/tune/save karna, Chroma me metadata filter + upsert + delete karna, pgvector (SQL) aur Pinecone/Qdrant/Weaviate/Milvus me se project ke liye sahi vector DB chunna, aur millions vectors ka RAM/cost estimate nikaalna.
> 📌 **Pehle ye aana chahiye:** [L3-CH01: RAG 1: Loading aur Chunking](ch01-rag-loading-chunking.md), [L2-CH14: Embeddings aur Semantic Search](../02-level-2-ml-early-genai/ch14-embeddings-semantic-search.md), [L2-CH16: PDF Q&A Bot](../02-level-2-ml-early-genai/ch16-boss-pdf-qa-bot-simple-rag.md), [L1-CH10: SQL Basics](../01-level-1-foundation/ch10-sql-basics.md)

---

## 🎬 Kahani: 50 lakh dishes aur ek bhookha user 🍛

Socho tum Zomato/Swiggy jaisi app me ho. User ne **Butter Chicken** order kiya aur app ko dikhana hai: "Isse milti-julti 5 dishes, aapke area me." 😋

App ke paas **50 lakh dishes** ke embeddings hain (har dish ek 384 numbers ka vector). Simple tareeka: user ki dish ko **har ek** dish se compare karo, sabse paas wali 5 nikaalo.

- 1 user: chalo theek, kuch milliseconds. ✅
- Dinner time, **10,000 users ek saath**: har second 10,000 × 50 lakh comparisons. Server pighal jaayega. 🔥😵

Ab socho ek **library** 📚. Librarian har kitaab ko shelf pe random nahi rakhta. Pehle section (Science, History), phir shelf, phir rack. Tum "Physics" bologe to wo seedha us section me jaayega. Har kitaab nahi dekhega. Kabhi-kabhi galat shelf pe rakhi ek kitaab miss ho sakti hai, lekin 1000 guna tez. 🏃‍♂️

Yahi hai **Vector Database** ka jaadu: vectors ko aise "organize" karna (index) ki nearest neighbours **milliseconds** me mil jaayein, thodi si accuracy ke badle me. Pichhle chapter ke saaf chunks ab yahan rahenge. Is chapter me hum yahi seekhenge: vectors ki tijori (vault) banana aur chalana. 🗃️🔐

---

## 📅 Day 1: Vector DB kyun? Brute force, distance metrics aur memory 🧮

### 📖 Samjho

**Vector database** = aisa system jo:
1. **Vectors store kare** (embeddings), saath me unka text aur **metadata** (source, page, access_group).
2. **Nearest neighbours dhoondhe:** "is query vector ke sabse paas wale k vectors kaunse?" (k-NN search)
3. **Database wale kaam kare:** insert, update (upsert), delete, filter, persistence (disk pe save), backup, scaling.

L2-CH14 aur L2-CH16 me tumne NumPy se **brute-force** search kiya tha: `scores = M @ q`, phir top-k. Isko **exact k-NN** ya **flat search** kehte hain.

**Brute force ka kharcha:** N vectors, har ek me d numbers. Har query pe `N × d` multiplications. Ise likhte hain **O(N·d)**.

| N (vectors) | d | Ek query me multiplications |
|---|---|---|
| 10,000 | 384 | 38 lakh (bilkul theek ✅) |
| 10 lakh | 384 | 38.4 crore (thoda slow, 1 user ke liye chalega) |
| 10 crore | 384 | 3,840 crore (har query pe! ❌) |

Upar se **memory:** har number float32 = 4 bytes. To `N × d × 4` bytes sirf vectors ke. 10 crore × 384 × 4 = **~154 GB RAM**. 💸

**Distance metrics: "paas" ka matlab kya?** 📏

| Metric | Formula (simple) | Matlab | Kaun bada = behtar? |
|---|---|---|---|
| **Cosine similarity** | `a·b / (‖a‖‖b‖)` | Sirf **direction** ka angle; length ignore | Bada (max 1) |
| **Dot product (inner product)** | `a·b` | Direction **aur** length dono | Bada |
| **L2 (Euclidean) distance** | `‖a − b‖` | Seedhi line ki doori | **Chhota** |

**Golden rule** 🥇: wahi metric use karo jis ke saath **embedding model train hua tha** (model card pe likha hota hai). `sentence-transformers` ke zyada tar models cosine ke liye hain.

**Normalize karne ka jaadu:** agar saare vectors ki length 1 kar do (`v / ‖v‖`), to:
- cosine = dot product
- `‖a − b‖² = 2 − 2·cos(a, b)`, yani L2 bhi **same ranking** dega

Isliye production me aksar: **vectors normalize karo + inner product index** = tez cosine search. ⚡

⚠️ **Confusion trap:** kuch DBs **similarity** lautate hain (bada = paas), kuch **distance** (chhota = paas). Chroma ka cosine `distance = 1 − similarity` hai, pgvector ka `<=>` bhi cosine distance hai, FAISS `IndexFlatIP` similarity deta hai. Threshold lagane se pehle docs dekho, warna "pata nahi" gate ulta chalega! 🙃

### 💻 Code karo

`projects/l3ch02/day1_metrics.py`: metric ka farak apni aankhon se dekho.

```python
import numpy as np

# 1) Metric ka farak: dot product vs cosine (normalize NAHI kiya)
q = np.array([1.0, 0.0])
a = np.array([10.0, 10.0])     # lamba vector, 45° tedha
b = np.array([1.0, 0.1])       # chhota vector, lagbhag same direction
cos = lambda x, y: x @ y / (np.linalg.norm(x) * np.linalg.norm(y))
print(f"dot:    a={q @ a:.3f}  b={q @ b:.3f}  -> winner {'a' if q @ a > q @ b else 'b'}")
print(f"cosine: a={cos(q, a):.3f}  b={cos(q, b):.3f}  -> winner {'a' if cos(q, a) > cos(q, b) else 'b'}")
print(f"L2:     a={np.linalg.norm(q - a):.3f} b={np.linalg.norm(q - b):.3f} -> winner {'a' if np.linalg.norm(q - a) < np.linalg.norm(q - b) else 'b'}")

# 2) Normalized vectors pe teeno same ranking dete hain: ||x - y||^2 = 2 - 2*cos
rng = np.random.default_rng(0)
x, y = rng.standard_normal(384), rng.standard_normal(384)
x /= np.linalg.norm(x); y /= np.linalg.norm(y)
print(f"||x-y||^2 = {np.sum((x - y) ** 2):.4f}   2 - 2*cos = {2 - 2 * (x @ y):.4f}")
```

**Output:**
```
dot:    a=10.000  b=1.000  -> winner a
cosine: a=0.707  b=0.995  -> winner b
L2:     a=13.454 b=0.100 -> winner b
||x-y||^2 = 2.0161   2 - 2*cos = 2.0161
```

Dekha? Bina normalize kiye **dot product ne lambe vector `a` ko jitaa diya**, jabki direction me `b` lagbhag identical hai. Agar tumhara model cosine ke liye bana hai aur tum un-normalized vectors pe dot product chalao, to "lambe" chunks (jinke vectors ki length zyada hai) galat jeet-te rahenge. 🐛

Ab brute force ko naapo. `projects/l3ch02/day1_bruteforce.py`:

```python
import time
import numpy as np

rng = np.random.default_rng(0)
N, d = 100_000, 384
db = rng.standard_normal((N, d)).astype("float32")
db /= np.linalg.norm(db, axis=1, keepdims=True)
q = rng.standard_normal(d).astype("float32")
q /= np.linalg.norm(q)

def brute_topk(db, q, k=5):
    scores = db @ q                              # N dot products: O(N·d)
    idx = np.argpartition(-scores, k)[:k]        # top-k bina poora sort kiye
    idx = idx[np.argsort(-scores[idx])]          # sirf k ko sort
    return idx, scores[idx]

t0 = time.perf_counter()
ids, sc = brute_topk(db, q)
ms = (time.perf_counter() - t0) * 1000
print("top-5 ids:", ids.tolist())
print("scores  :", [round(float(s), 3) for s in sc])
print(f"time: {ms:.1f} ms for {N:,} vectors")
print(f"memory: {db.nbytes / 1e6:.1f} MB")

for n in (1_000_000, 10_000_000, 100_000_000):
    for dim in (384, 1024):
        print(f"{n:>11,} x {dim:<4} float32 = {n * dim * 4 / 1e9:7.1f} GB")
```

**Output** (time tumhari machine pe alag hoga):
```
top-5 ids: [52671, 53281, 52676, 75521, 31425]
scores  : [0.232, 0.204, 0.201, 0.201, 0.201]
time: 15.3 ms for 100,000 vectors
memory: 153.6 MB
  1,000,000 x 384  float32 =     1.5 GB
  1,000,000 x 1024 float32 =     4.1 GB
 10,000,000 x 384  float32 =    15.4 GB
 10,000,000 x 1024 float32 =    41.0 GB
100,000,000 x 384  float32 =   153.6 GB
100,000,000 x 1024 float32 =   409.6 GB
```

Do baatein notice karo:
1. **Scores itne kam (0.2) kyun?** Random high-dimensional vectors lagbhag **perpendicular** hote hain (cos ≈ 0). Asli embeddings me meaning ke clusters hote hain, isliye wahan similar cheezon ke scores 0.5-0.9 aate hain. Ye "curse of dimensionality" ki ek jhalak hai. 🌌
2. `argpartition` poora sort nahi karta (O(N) vs O(N log N)). Top-k ke liye ye chhoti si trick production code me bhi use hoti hai.

> ✅ **Sach ki baat:** **1 lakh tak vectors ke liye brute force bilkul theek hai.** Tumhara L2-CH16 PDF bot isi pe chal raha tha. Vector DB tab chahiye jab vectors lakhon-crores me hon, QPS (queries per second) zyada ho, ya filters/updates/persistence chahiye.

### 🧪 Khud karo (Mission)

- [ ] `day1_bruteforce.py` me `N` ko 10,000 / 1,00,000 / 5,00,000 karke time naapo. Time N ke saath linear badhta hai? Graph banao (L2-CH02 wala matplotlib).
- [ ] `argpartition` ki jagah `np.argsort(-scores)[:k]` lagao aur 5 lakh pe time compare karo.
- [ ] Apne L2-CH14 wale FAQ embeddings lo aur check karo: kya `np.linalg.norm` sab ka ~1.0 hai? (`normalize_embeddings=True` diya tha?)
- [ ] 🌶️ `float16` me store karke memory aadhi karo (`db.astype("float16")`). Top-5 ids same aaye? Ye **quantization** ki pehli seedhi hai (Day 2 me PQ).

> 💡 **Pro tip:** Interview me "vector DB kab chahiye?" pe sabse achha pehla jawab: *"Shayad abhi nahi! Kuch lakh vectors tak NumPy/FAISS flat kaafi hai. DB tab lao jab scale, filters, updates, multi-user aur persistence ki zaroorat ho."* Ye maturity dikhata hai. 😎

✅ **Day 1 done?** → `python tracker/progress.py log L3-CH02 1 "distance metrics, brute force, memory math"` 🔥

---

## 📅 Day 2: ANN: IVF ke mohalle aur HNSW ke highway 🛣️

### 📖 Samjho

**ANN (Approximate Nearest Neighbour)** = "100% sahi top-k ki guarantee nahi, lekin 95-99% sahi, aur 10-1000 guna tez." 🏎️

Teen cheezon ka **trade-off triangle** hamesha yaad rakho:

```
            🎯 Recall (accuracy)
               /\
              /  \
             /    \
   ⚡ Speed ‾‾‾‾‾‾‾‾ 💾 Memory
```
Ek badhaoge to doosri ghategi. ANN tuning = apne use case ke liye sahi balance.

**Recall@k** = exact search ke top-k me se kitne ANN ne bhi dhoondhe. Exact top-10 = {1..10}, ANN ne {1..8, 15, 22} diye → recall@10 = 8/10 = 0.8.

#### 🏘️ IVF (Inverted File Index): mohalle wala tareeka

Analogy: shehar ko **mohallon** me baanto. Kisi ka ghar dhoondhna hai to pehle sochte ho "ye kis mohalle ke paas hai?", phir sirf us mohalle (aur 1-2 padosi mohallon) ke ghar dekhte ho.

1. **Train:** k-means se `nlist` clusters (mohalle) banao. Har cluster ka centre = **centroid**.
2. **Add:** har vector ko uske sabse paas wale centroid ki list me daalo (**inverted list**).
3. **Search:** query ke sabse paas wale `nprobe` centroids chuno, sirf unki lists me brute force.

- `nprobe` badhao → recall ⬆️, speed ⬇️.
- Rule of thumb: `nlist ≈ √N` ke aas-paas se shuru karo (verify/tune karo).
- ⚠️ IVF ko **train** karna padta hai. Data bahut badal jaaye (naye topics) to centroids purane ho jaate hain → retrain.

#### 🛣️ HNSW (Hierarchical Navigable Small World): highway + city roads

Analogy: tumhe Delhi se Pune ki ek gali tak jaana hai. 🚗
- Pehle **highway** (bahut kam, door-door tak jaane wale raste) se Pune ke paas pahuncho.
- Phir **city ki main roads**, phir **galiyan**.

HNSW yahi karta hai:
1. Har vector ek **node**, aur wo apne `M` sabse paas wale padosiyon se juda hota hai (**graph**).
2. Graph ki kai **layers** hoti hain. Upar ki layer me bahut kam nodes (highway), neeche ki layer me sab (galiyan).
3. **Search:** upar se shuru, har layer pe "jo padosi query ke zyada paas hai, us taraf chalo" (**greedy**). Neeche pahunch ke `efSearch` size ki "best list" rakh ke aas-paas achhe se dhoondho.

| HNSW parameter | Matlab | Badhane pe |
|---|---|---|
| `M` | Har node ke kitne padosi (links) | Recall ⬆️, memory ⬆️, build slow |
| `efConstruction` | Graph banate waqt kitna dhoondhna | Better graph, build slow |
| `efSearch` (`ef`) | Search ke waqt best-list ka size | Recall ⬆️, latency ⬆️ |

HNSW aaj ka sabse popular ANN index hai (Chroma, pgvector, Qdrant, Weaviate, Milvus, sab me hai). Fayde: train nahi chahiye, recall-speed balance bahut achha. Nuksaan: **memory zyada** (vectors + links), aur delete thoda tricky.

#### 🗜️ PQ (Product Quantization): vectors ki "zip file"

384 floats = 1536 bytes. PQ vector ko chhote tukdon me baant ke har tukde ko ek chhote "code" (1 byte) se replace karta hai. Jaise pura address likhne ki jagah PIN code. 📮 Result: 1536 bytes → ~64 bytes (**~24x chhota**), thodi accuracy ke badle. Crores vectors ko RAM me fit karne ka hathiyaar. FAISS me `IndexIVFPQ` (IVF + PQ ek saath).

| Index | Speed | Recall | Memory | Train? | Kab |
|---|---|---|---|---|---|
| Flat (brute force) | Slow (bade N pe) | 100% | Full | Nahi | < ~1 lakh, ya ground truth |
| IVF-Flat | Tez | Achha (nprobe pe) | Full | Haan | Lakhs-crores, memory theek |
| HNSW | Bahut tez | Bahut achha | Full + links | Nahi | **Default choice** |
| IVF-PQ | Tez | Thoda kam | **Bahut kam** | Haan | Crores-arabs, RAM kam |

### 💻 Code karo

Library se pehle **khud** IVF banao. `projects/l3ch02/toy_ivf.py`:

```python
import numpy as np

rng = np.random.default_rng(7)

# Data: 300 "topics" ke aas-paas 20,000 vectors (asli embeddings bhi clusters me hote hain)
N, d, n_topics = 20_000, 32, 300
centers = rng.standard_normal((n_topics, d))
db = centers[rng.integers(0, n_topics, N)] + 1.0 * rng.standard_normal((N, d))
db /= np.linalg.norm(db, axis=1, keepdims=True)
queries = centers[rng.integers(0, n_topics, 200)] + 1.0 * rng.standard_normal((200, d))
queries /= np.linalg.norm(queries, axis=1, keepdims=True)

def exact_topk(q, k=10):
    return set(np.argsort(-(db @ q))[:k])

# ---- IVF step 1 (train): k-means se nlist "mohalle" (cells) banao ----
def kmeans(X, k, iters=10):
    C = X[rng.choice(len(X), k, replace=False)]
    for _ in range(iters):
        assign = np.argmax(X @ C.T, axis=1)            # sabse paas wala centroid (cosine)
        for j in range(k):
            members = X[assign == j]
            if len(members):
                c = members.mean(axis=0)
                C[j] = c / np.linalg.norm(c)
    return C, np.argmax(X @ C.T, axis=1)

nlist = 64
centroids, assign = kmeans(db, nlist)
inverted_lists = {j: np.where(assign == j)[0] for j in range(nlist)}   # cell -> vector ids

# ---- IVF step 2 (search): sirf nprobe sabse paas wale cells me dhoondo ----
def ivf_topk(q, k=10, nprobe=1):
    cells = np.argsort(-(centroids @ q))[:nprobe]
    cand = np.concatenate([inverted_lists[c] for c in cells])
    best = cand[np.argsort(-(db[cand] @ q))[:k]]
    return set(best), len(cand)

print(f"{'nprobe':>6} {'recall@10':>10} {'scanned':>9}")
for nprobe in (1, 2, 4, 8, 16):
    recalls, scanned = [], []
    for q in queries:
        got, n = ivf_topk(q, nprobe=nprobe)
        recalls.append(len(got & exact_topk(q)) / 10)
        scanned.append(n / N)
    print(f"{nprobe:>6} {np.mean(recalls):>10.3f} {np.mean(scanned):>8.1%}")
```

**Output:**
```
nprobe  recall@10   scanned
     1      0.547     1.6%
     2      0.663     3.2%
     4      0.806     6.3%
     8      0.894    12.5%
    16      0.958    25.0%
```

Sirf **12.5% data** dekh ke 89% recall, 25% dekh ke 96%! Yahi ANN ka saudaa hai: thoda recall do, bahut speed lo. 🤝

Ab **graph search** (HNSW ki neev, ek layer wala version). `projects/l3ch02/toy_graph.py`:

```python
import heapq
import numpy as np

rng = np.random.default_rng(7)
N, d, n_topics = 5_000, 32, 300
centers = rng.standard_normal((n_topics, d))
db = centers[rng.integers(0, n_topics, N)] + 1.0 * rng.standard_normal((N, d))
db /= np.linalg.norm(db, axis=1, keepdims=True)
queries = centers[rng.integers(0, n_topics, 200)] + 1.0 * rng.standard_normal((200, d))
queries /= np.linalg.norm(queries, axis=1, keepdims=True)

def exact_topk(q, k=10):
    return set(np.argsort(-(db @ q))[:k])

# Graph banao: har vector apne M sabse paas wale padosiyon se juda (dosti ka network)
M = 16
sims = db @ db.T
np.fill_diagonal(sims, -np.inf)
graph = np.argsort(-sims, axis=1)[:, :M]

def graph_search(q, k=10, ef=32, entry=0):
    """Greedy beam search: jo padosi query ke zyada paas ho, us taraf chalo."""
    dist = lambda i: 1 - db[i] @ q              # cosine distance (chhota = behtar)
    visited = {entry}
    candidates = [(dist(entry), entry)]          # min-heap: aage explore karne ke liye
    best = [(-dist(entry), entry)]               # max-heap: ab tak ke best 'ef'
    n_dist = 1
    while candidates:
        dc, node = heapq.heappop(candidates)
        if len(best) >= ef and dc > -best[0][0]:
            break                                # sabse achha candidate bhi best-list se door: ruko
        for nb in graph[node]:
            if nb in visited:
                continue
            visited.add(nb)
            dn = dist(nb); n_dist += 1
            if len(best) < ef or dn < -best[0][0]:
                heapq.heappush(candidates, (dn, nb))
                heapq.heappush(best, (-dn, nb))
                if len(best) > ef:
                    heapq.heappop(best)
    top = sorted(best, reverse=True)[:k]
    return {i for _, i in top}, n_dist

print(f"{'ef':>4} {'recall@10':>10} {'distances':>10}")
for ef in (16, 64, 256):
    rec, nd = [], []
    for q in queries:
        got, n = graph_search(q, ef=ef)
        rec.append(len(got & exact_topk(q)) / 10); nd.append(n)
    print(f"{ef:>4} {np.mean(rec):>10.3f} {np.mean(nd) / N:>9.1%}")
```

**Output:**
```
  ef  recall@10  distances
  16      0.827      4.2%
  64      0.970     12.0%
 256      0.996     34.8%
```

**Muqabla dekho** 🥊: lagbhag same kaam (~12% vectors check) pe IVF ne 0.894 recall diya, graph ne **0.970**. Isi wajah se HNSW default ban gaya. Asli HNSW isme do cheezein aur jodta hai: (1) **upar ki layers** (highway) taaki search achhe "entry point" se shuru ho, aur (2) **smart padosi selection** taaki links sirf paas-paas ke cluster me na phanse, door tak bhi jaayein. Ye dono FAISS/hnswlib jaisi libraries karti hain; humara toy sirf neev samjhane ke liye hai. 🧱

> ⚠️ `toy_graph.py` me `db @ db.T` poora N×N matrix banata hai: 5,000 pe chalega, 1 lakh pe RAM khatam! Asli libraries graph ko dheere-dheere (insert by insert) banati hain.

### 🧪 Khud karo (Mission)

- [ ] `toy_ivf.py` me `nlist` 16 aur 256 karke dekho. Same `nprobe=4` pe recall aur scanned % kaise badle? Kyun?
- [ ] `toy_graph.py` me `M` 4, 8, 32 karke `ef=64` pe recall naapo. Kam padosi = kya problem?
- [ ] Ek line me likho: "recall@10 = 0.9" ka matlab user ke liye kya hai? (Hint: 10 me se 1 sabse relevant chunk miss ho sakta hai; RAG me agar wahi answer wala chunk tha to?)
- [ ] 🌶️ Toy IVF me **PQ ka mini version** jodo: har vector ko 4 tukdon (8-8 dims) me todo, har tukde pe k-means (16 centroids) chalao, aur vector ko 4 numbers (centroid ids) se represent karo. Memory kitni bachi?

> 💡 **Fun fact:** HNSW ka idea "small world" networks se aaya hai: duniya ke koi bhi do log lagbhag 6 dosti ki kadiyon se jude hote hain ("six degrees of separation"). Graph me bhi kuch "lambi doori" ke links ho to kisi bhi node tak kuch hi chhalaangon me pahunch jaate ho! 🌍

✅ **Day 2 done?** → `python tracker/progress.py log L3-CH02 2 "ANN: IVF, HNSW, PQ toy versions"` 🔥

---

## 📅 Day 3: FAISS: Meta ki vector search library ⚡

### 📖 Samjho

**FAISS** (Facebook AI Similarity Search, Meta ki open-source library) = vector search ka "engine". C++ me likha, Python wrapper, CPU aur GPU dono.

⚠️ **FAISS database nahi, library hai.** Iska matlab:
- ✅ Bahut tez, bahut saare index types, research aur production dono me use.
- ❌ Text/metadata store nahi karta (sirf vectors + integer IDs). Metadata tumhe alag (dict, SQLite, JSON) rakhna hoga.
- ❌ Server, auth, replication, backups nahi. Index RAM me hai; `write_index` se file me save karo.

**Index types (jo tumne Day 2 me haath se banaye, wahi):**

| FAISS class | Index factory string | Kya hai |
|---|---|---|
| `IndexFlatIP` / `IndexFlatL2` | `"Flat"` | Brute force (exact) |
| `IndexIVFFlat` | `"IVF256,Flat"` | IVF, vectors as-is |
| `IndexHNSWFlat` | `"HNSW32,Flat"` | HNSW, M=32 |
| `IndexIVFPQ` | `"IVF256,PQ16"` | IVF + PQ compression |
| `IndexIDMap2(...)` | `"IDMap2,Flat"` | Apne integer IDs + `remove_ids` |

`faiss.index_factory(d, "IVF256,Flat", faiss.METRIC_INNER_PRODUCT)` ek line me index bana deta hai. ⚠️ Index factory strings aur classes ki details FAISS wiki pe verify karein.

**Cosine ke liye FAISS recipe:** `faiss.normalize_L2(x)` (in-place) + `METRIC_INNER_PRODUCT`. Query ko bhi normalize karna mat bhoolna! 🧠

**Install:** `pip install faiss-cpu` (GPU version alag hai; verify karein).

### 💻 Code karo

`projects/l3ch02/faiss_bench.py`: teen index types ka recall aur speed muqabla.

```python
import time
import faiss
import numpy as np

rng = np.random.default_rng(7)
N, d, n_topics = 50_000, 64, 500
centers = rng.standard_normal((n_topics, d))
xb = (centers[rng.integers(0, n_topics, N)] + rng.standard_normal((N, d))).astype("float32")
xq = (centers[rng.integers(0, n_topics, 500)] + rng.standard_normal((500, d))).astype("float32")
faiss.normalize_L2(xb)            # in-place normalize -> inner product = cosine
faiss.normalize_L2(xq)
k = 10

def bench(index, name):
    t0 = time.perf_counter()
    D, I = index.search(xq, k)            # D = scores, I = ids (shape: 500 x 10)
    ms = (time.perf_counter() - t0) * 1000 / len(xq)
    recall = np.mean([len(set(I[i]) & set(gt[i])) / k for i in range(len(xq))])
    print(f"{name:<28} recall@10={recall:.3f}  {ms:.3f} ms/query")

# 1) Exact (brute force): ground truth
flat = faiss.IndexFlatIP(d)
flat.add(xb)
_, gt = flat.search(xq, k)
bench(flat, "IndexFlatIP (exact)")

# 2) IVF: pehle train (k-means), phir add; nprobe = kitne cells dekhne hain
nlist = 256
quantizer = faiss.IndexFlatIP(d)
ivf = faiss.IndexIVFFlat(quantizer, d, nlist, faiss.METRIC_INNER_PRODUCT)
ivf.train(xb)
ivf.add(xb)
for nprobe in (1, 8, 32):
    ivf.nprobe = nprobe
    bench(ivf, f"IVFFlat nlist=256 nprobe={nprobe}")

# 3) HNSW: train ki zaroorat nahi; M = padosi, efSearch = search ki chaudai
hnsw = faiss.IndexHNSWFlat(d, 32, faiss.METRIC_INNER_PRODUCT)
hnsw.hnsw.efConstruction = 64
hnsw.add(xb)
for ef in (16, 64, 256):
    hnsw.hnsw.efSearch = ef
    bench(hnsw, f"HNSWFlat M=32 efSearch={ef}")

faiss.write_index(hnsw, "hnsw.index")      # disk pe save
loaded = faiss.read_index("hnsw.index")
print("loaded ntotal:", loaded.ntotal)
```

**Output** (faiss-cpu 1.16 pe; recall lagbhag aisa hi aayega, ms tumhari machine pe alag honge):
```
IndexFlatIP (exact)          recall@10=1.000  0.084 ms/query
IVFFlat nlist=256 nprobe=1   recall@10=0.910  0.007 ms/query
IVFFlat nlist=256 nprobe=8   recall@10=0.965  0.027 ms/query
IVFFlat nlist=256 nprobe=32  recall@10=0.990  0.122 ms/query
HNSWFlat M=32 efSearch=16    recall@10=0.975  0.024 ms/query
HNSWFlat M=32 efSearch=64    recall@10=0.997  0.066 ms/query
HNSWFlat M=32 efSearch=256   recall@10=0.999  0.419 ms/query
```

**Kya seekha?** 🔍
- HNSW ne `efSearch=64` pe **0.997 recall**, flat se tez. Asli library ka dum! 💪
- **Twist:** 50,000 vectors pe flat bhi sirf ~0.08 ms/query hai (FAISS batch me BLAS use karta hai). Aur `nprobe=32` / `ef=256` to flat se bhi **slow** ho gaye! Chhote N pe ANN ka overhead fayde se zyada. ANN ka asli fayda **crores** pe dikhta hai. Hamesha apne data pe naapo, blog posts pe bharosa nahi. 📏

Ab production wali 3 zaroori cheezein: **apne IDs, filter, delete.** `projects/l3ch02/faiss_ids.py`:

```python
import faiss
import numpy as np

d = 3
vecs = np.array([[0.9, 0.1, 0.0], [0.8, 0.3, 0.1], [0.7, 0.0, 0.7], [0.0, 0.9, 0.4]], dtype="float32")
faiss.normalize_L2(vecs)
ids = np.array([101, 102, 201, 301], dtype="int64")       # apne stable integer IDs
meta = {101: {"source": "leave.pdf", "group": "all"}, 102: {"source": "leave.pdf", "group": "all"},
        201: {"source": "salary.pdf", "group": "hr"},   301: {"source": "it.pdf", "group": "all"}}

index = faiss.IndexIDMap2(faiss.IndexFlatIP(d))           # FAISS khud metadata nahi rakhta
index.add_with_ids(vecs, ids)

q = np.array([[0.85, 0.1, 0.3]], dtype="float32")
faiss.normalize_L2(q)
D, I = index.search(q, 3)
print("no filter :", I[0].tolist(), [round(float(s), 3) for s in D[0]])

# Pre-filter: sirf allowed IDs me search (IDSelector)
allowed = np.array([i for i, m in meta.items() if m["group"] == "all"], dtype="int64")
params = faiss.SearchParameters(sel=faiss.IDSelectorBatch(allowed))
D, I = index.search(q, 3, params=params)
print("intern    :", I[0].tolist(), [round(float(s), 3) for s in D[0]])

# Delete: it.pdf ke saare chunks
removed = index.remove_ids(np.array([301], dtype="int64"))
print("removed:", removed, "| ntotal:", index.ntotal)
D, I = index.search(q, 4)
print("after del :", I[0].tolist())
```

**Output:**
```
no filter : [102, 101, 201] [0.949, 0.944, 0.897]
intern    : [102, 101, 301] [0.949, 0.944, 0.235]
removed: 1 | ntotal: 3
after del : [102, 101, 201, -1]
```

- Intern ko `salary.pdf` (id 201) **dikha hi nahi**, filter search ke andar laga. 🔐
- `-1` ka matlab: "k results maange the, itne the hi nahi." Production code me `-1` ko hamesha skip karo, warna `meta[-1]` pe `KeyError`! 🐛
- FAISS IDs sirf `int64` hote hain. String chunk IDs (`"leave#p4#c2"`) ke liye ek mapping table rakho (dict ya SQLite).

### 🧪 Khud karo (Mission)

- [ ] `faiss_bench.py` me `N` ko 5 lakh karo (RAM dekh ke!). Ab flat vs HNSW ka ms/query compare karo. Fayda dikha?
- [ ] `faiss.index_factory(d, "IVF256,PQ16", faiss.METRIC_INNER_PRODUCT)` banao, train + add karo, recall aur `faiss.serialize_index(index).nbytes` (size) naapo. Flat se kitna chhota?
- [ ] Apne L2-CH16 PDF bot ka NumPy index FAISS `IndexIDMap2(IndexFlatIP)` me badlo. Results same aaye?
- [ ] 🌶️ Ek `FaissStore` class likho jo string IDs ↔ int IDs mapping, metadata dict, `add`, `search(where=...)`, `delete(source=...)`, `save(path)`/`load(path)` sambhale. (Boss Fight me kaam aayegi!)

> 💡 **Pro tip:** HNSW me delete mehenga/tricky hota hai (graph ke links toot-te hain). Bahut saari libraries delete ko "tombstone" (mark as deleted) karti hain aur baad me index rebuild. Jahan data roz badalta ho, wahan delete-friendly DB chuno ya periodic rebuild plan karo. 🔧

✅ **Day 3 done?** → `python tracker/progress.py log L3-CH02 3 "FAISS flat, IVF, HNSW, ids, filter, delete"` 🔥

---

## 📅 Day 4: Metadata filtering, Upserts aur Re-indexing: NumPy se Chroma tak 🔁

### 📖 Samjho

#### 🔍 Metadata filtering: pre-filter vs post-filter

RAG me lagbhag har query ke saath ek filter hota hai: `access_group` (security!), `department`, `year`, `language`, `tenant_id`.

| Tareeka | Kaise | Problem |
|---|---|---|
| **Post-filter** ❌ | Pehle top-k nikaalo, phir filter | Filter ke baad **k se kam** results (kabhi zero!) |
| **Pre-filter** ✅ | Pehle allowed rows, unme top-k | Brute force me easy; ANN index me tricky |
| **Filter-aware ANN** ✅ | Index search ke andar hi filter check | Achhe vector DBs yahi karte hain |

Tricky kyun? HNSW graph me agar 99% nodes filter se bahar hain, to greedy search ko "allowed" padosi milte hi nahi. Achhe DBs ka ilaaj: filter bahut strict ho to **brute force pe switch** (kam rows hain to tez hi hai), ya filter-aware traversal. Tumhe bas itna yaad rakhna hai: **strict filter + ANN ko hamesha test karo**.

#### 🔁 Upsert, delete, re-index

**Upsert** = "update + insert": ID pehle se hai to update, nahi hai to insert. RAG ingestion me isi se kaam chalta hai.

**Stable chunk IDs** (L3-CH01): `f"{source}#p{page}#c{index}"`. Plus har chunk ka **content hash** (`sha1(text)`): hash same → re-embed mat karo (paisa aur time bachao 💰).

**3 re-index situations:**

| Kya badla | Kya karo |
|---|---|
| Ek document update hua | Uske naye chunks upsert; **purane extra chunks delete** (warna "ghost chunks" 👻) |
| Document hataya gaya (ya DPDP/GDPR erasure request) | `where={"source": ...}` se saare chunks delete |
| **Embedding model badla** | **Poora re-index**, naye collection me. Do alag models ke vectors kabhi mix mat karo, wo alag "bhasha" bolte hain! Phir traffic naye collection pe switch (**blue-green**), purana baad me hatao |

👻 **Ghost chunk example:** `policy.pdf` pehle 10 chunks ka tha, update ke baad 8 ka. Upsert se chunks 1-8 update ho gaye, lekin 9-10 **purani policy** ke saath pade rahe. Bot kabhi-kabhi purana jawab dega! Ilaaj: document update pe pehle `delete(where={"source": "policy.pdf"})`, phir naye chunks add (ya bache hue IDs diff karke delete).

**Multi-tenancy** (ek system, kai companies/teams):
- **Alag collection/namespace per tenant:** strong isolation, delete easy; bahut saare tenants pe management bhaari.
- **Ek collection + `tenant_id` filter:** simple; lekin ek bhi query me filter bhoole to **data leak**. Filter ko code me ek hi jagah (repository layer) lagao, har query pe zabardasti. 🔐

### 💻 Code karo

Pehle sab kuch **NumPy me khud** banao, taaki DB ka andar ka kaam samajh aaye. `projects/l3ch02/mini_store.py`:

```python
import hashlib
import numpy as np

class MiniVectorStore:
    """NumPy baseline vector DB: upsert, delete, metadata filter, query."""

    def __init__(self, dim):
        self.dim = dim
        self.ids, self.texts, self.metas, self.hashes = [], [], [], []
        self.vecs = np.zeros((0, dim), dtype="float32")

    @staticmethod
    def _norm(v):
        v = np.asarray(v, dtype="float32")
        return v / np.linalg.norm(v, axis=-1, keepdims=True)

    def upsert(self, ids, vectors, texts, metadatas):
        """Naya id -> insert; purana id -> update (sirf tab jab text badla ho)."""
        stats = {"inserted": 0, "updated": 0, "unchanged": 0}
        for cid, vec, text, meta in zip(ids, self._norm(vectors), texts, metadatas):
            h = hashlib.sha1(text.encode()).hexdigest()[:12]
            if cid in self.ids:
                i = self.ids.index(cid)
                if self.hashes[i] == h:
                    stats["unchanged"] += 1
                    continue
                self.vecs[i], self.texts[i], self.metas[i], self.hashes[i] = vec, text, meta, h
                stats["updated"] += 1
            else:
                self.ids.append(cid); self.texts.append(text); self.metas.append(meta); self.hashes.append(h)
                self.vecs = np.vstack([self.vecs, vec[None, :]])
                stats["inserted"] += 1
        return stats

    def delete(self, where):
        keep = [i for i, m in enumerate(self.metas) if not self._match(m, where)]
        removed = len(self.ids) - len(keep)
        self.ids = [self.ids[i] for i in keep]; self.texts = [self.texts[i] for i in keep]
        self.metas = [self.metas[i] for i in keep]; self.hashes = [self.hashes[i] for i in keep]
        self.vecs = self.vecs[keep]
        return removed

    @staticmethod
    def _match(meta, where):
        """where = {"field": value} ya {"field": {"$in": [...]}}; saari conditions AND."""
        for key, cond in (where or {}).items():
            val = meta.get(key)
            if isinstance(cond, dict) and "$in" in cond:
                allowed = set(cond["$in"])
                if not (allowed & set(val if isinstance(val, list) else [val])):
                    return False
            elif val != cond:
                return False
        return True

    def query(self, vector, k=3, where=None):
        """PRE-filter: pehle allowed rows chuno, phir unme top-k."""
        allowed = [i for i, m in enumerate(self.metas) if self._match(m, where)]
        if not allowed:
            return []
        scores = self.vecs[allowed] @ self._norm(vector)
        order = np.argsort(-scores)[:k]
        return [(self.ids[allowed[j]], round(float(scores[j]), 3)) for j in order]

# ---- Demo: 3-dim "embeddings" (asli me 384-dim, L2-CH14) ----
store = MiniVectorStore(dim=3)
print(store.upsert(
    ids=["leave#1", "leave#2", "salary#1", "it#1"],
    vectors=[[0.9, 0.1, 0.0], [0.8, 0.3, 0.1], [0.7, 0.0, 0.7], [0.0, 0.9, 0.4]],
    texts=["24 paid leaves", "sick leave certificate", "salary bands L1-L5", "laptop request"],
    metadatas=[{"source": "leave.pdf", "access_group": ["all"]},
               {"source": "leave.pdf", "access_group": ["all"]},
               {"source": "salary.pdf", "access_group": ["hr"]},
               {"source": "it.pdf", "access_group": ["all"]}],
))
q = [0.85, 0.1, 0.3]
print("HR user    :", store.query(q, k=3, where={"access_group": {"$in": ["hr", "all"]}}))
print("Intern     :", store.query(q, k=3, where={"access_group": {"$in": ["all"]}}))

# ❌ POST-filter ka nuksaan: pehle top-3, phir filter -> intern ko sirf 2 results
top3 = store.query(q, k=3)
post = [(cid, s) for cid, s in top3 if "all" in store.metas[store.ids.index(cid)]["access_group"]]
print("Post-filter:", post)

# Leave policy update: ek chunk badla, ek waisa hi (asli me badle text ka naya embedding bhi banao)
print(store.upsert(
    ids=["leave#1", "leave#2"],
    vectors=[[0.9, 0.1, 0.0], [0.8, 0.3, 0.1]],
    texts=["26 paid leaves", "sick leave certificate"],
    metadatas=[{"source": "leave.pdf", "access_group": ["all"]}] * 2,
))
print("deleted:", store.delete(where={"source": "it.pdf"}), "| left:", store.ids)
```

**Output:**
```
{'inserted': 4, 'updated': 0, 'unchanged': 0}
HR user    : [('leave#2', 0.949), ('leave#1', 0.944), ('salary#1', 0.897)]
Intern     : [('leave#2', 0.949), ('leave#1', 0.944), ('it#1', 0.235)]
Post-filter: [('leave#2', 0.949), ('leave#1', 0.944)]
{'inserted': 0, 'updated': 1, 'unchanged': 1}
deleted: 1 | left: ['leave#1', 'leave#2', 'salary#1']
```

- HR ko salary chunk mila, intern ko nahi. ✅
- Post-filter ne intern ko **3 ki jagah 2** results diye. Asli DB me ye "0 results" bhi ho sakta hai. ❌
- Hash ne pakda ki `leave#2` badla hi nahi, to uska embedding dobara banane ki zaroorat nahi. 💰

Ab **asli vector DB: Chroma** (open-source, local/embedded, Python-friendly). Install: `pip install chromadb`. `projects/l3ch02/chroma_demo.py`:

```python
import chromadb

client = chromadb.PersistentClient(path="./chroma_db")        # disk pe save hota hai
col = client.get_or_create_collection(
    name="hr_docs",
    metadata={"hnsw:space": "cosine"},                        # distance metric (verify: naye versions me config syntax badal sakta hai)
)

col.upsert(
    ids=["leave#1", "leave#2", "salary#1", "it#1"],
    embeddings=[[0.9, 0.1, 0.0], [0.8, 0.3, 0.1], [0.7, 0.0, 0.7], [0.0, 0.9, 0.4]],
    documents=["24 paid leaves", "sick leave certificate", "salary bands L1-L5", "laptop request"],
    metadatas=[{"source": "leave.pdf", "access_group": "all", "year": 2026},
               {"source": "leave.pdf", "access_group": "all", "year": 2026},
               {"source": "salary.pdf", "access_group": "hr", "year": 2026},
               {"source": "it.pdf", "access_group": "all", "year": 2025}],
)
print("count:", col.count())

res = col.query(
    query_embeddings=[[0.85, 0.1, 0.3]],
    n_results=3,
    where={"access_group": {"$in": ["all"]}},                 # intern sirf "all" dekh sakta hai
)
for cid, dist, doc in zip(res["ids"][0], res["distances"][0], res["documents"][0]):
    print(f"{cid:<9} cosine_sim={1 - dist:.3f}  {doc}")

res = col.query(query_embeddings=[[0.85, 0.1, 0.3]], n_results=2,
                where={"$and": [{"access_group": "all"}, {"year": {"$gte": 2026}}]})
print("2026 only:", res["ids"][0])

col.delete(where={"source": "it.pdf"})
print("after delete:", col.count(), col.get(where={"source": "leave.pdf"})["ids"])
```

**Output** (chromadb 1.5 pe chalaya; pehli baar chalane se pehle `chroma_db/` folder khaali rakho):
```
count: 4
leave#2   cosine_sim=0.949  sick leave certificate
leave#1   cosine_sim=0.944  24 paid leaves
it#1      cosine_sim=0.235  laptop request
2026 only: ['leave#2', 'leave#1']
after delete: 3 ['leave#1', 'leave#2']
```

Same jawab jo humare NumPy store ne diya! 🎉 Chroma ke baare me 4 baatein:
1. `distances` **distance** hai (cosine distance = 1 − similarity), isliye humne `1 - dist` kiya.
2. Metadata values **simple** honi chahiye (str/int/float/bool). Isliye `access_group` yahan list ki jagah single string hai. Kai groups ho to har group ka boolean field (`grp_hr: True`) ek common jugaad hai (verify karein: naye versions me support badal sakta hai).
3. Embeddings na do to Chroma apna default embedding model chalata hai (download hota hai). Production me **apna model explicitly** do, taaki indexing aur query dono me same model ho.
4. `where` me `$and`, `$or`, `$in`, `$gte` jaise operators. ⚠️ Chroma ki API versions ke saath badli hai, official docs verify karein.

### 🧪 Khud karo (Mission)

- [ ] `MiniVectorStore` me ek `replace_document(source, chunks)` method likho jo ghost chunks ka problem solve kare (pehle us source ke saare chunks delete, phir naye add). Test karo: 10 → 8 chunks.
- [ ] Chroma demo me intern ke liye `n_results=3` aur `where={"access_group": "hr"}` chalao (jahan sirf 1 chunk hai). Kitne results aaye? Error aaya?
- [ ] Apni CH01 Chunk Lab ki `chunks.jsonl` ko `sentence-transformers` se embed karke Chroma me daalo (batch me, 64-64 chunks). 3 sawal pucho.
- [ ] 🌶️ "Blue-green re-index" simulate karo: `hr_docs_v1` (MiniLM) aur `hr_docs_v2` (koi doosra model, jaise `all-mpnet-base-v2`) do collections banao, ek `ACTIVE_COLLECTION` env var se switch karo, aur 10 sawalon pe dono ka hit@3 compare karo.

> 💡 **Pro tip:** Filter ko **kabhi bhi user ke input se seedha mat banao** (jaise `where={"access_group": request.json["group"]}`). User apna group khud "admin" likh dega! 😈 Group hamesha **server-side**, login token (JWT, L2-CH15) se nikaalo.

✅ **Day 4 done?** → `python tracker/progress.py log L3-CH02 4 "metadata filter, upsert, ghost chunks, Chroma"` 🔥

---

## 📅 Day 5: Production vector DBs: pgvector, Pinecone, Qdrant, Weaviate, Milvus 🏭

### 📖 Samjho

Vector DBs ki duniya bhari hai. Sabko **5 dabbon** me rakho:

| Category | Examples | Kab |
|---|---|---|
| **Library** (in-process) | FAISS, hnswlib, Annoy | Max speed, khud ka infra, metadata alag |
| **Embedded / local DB** | Chroma, LanceDB | Prototype, chhote apps, laptop pe |
| **SQL extension** | **pgvector** (PostgreSQL) | Already Postgres hai; SQL + vectors + JOINs + transactions ek jagah |
| **Dedicated vector DB** (self-host ya managed cloud) | **Qdrant**, **Weaviate**, **Milvus** | Bada scale, advanced filters, hybrid search, multi-tenancy |
| **Fully managed (serverless)** | **Pinecone** | Infra manage nahi karna; pay-per-use |

Aur bhi jagah vectors hain: Elasticsearch/OpenSearch (keyword + vector), MongoDB Atlas Vector Search, Redis, aur clouds ke services (Azure AI Search, Vertex AI Vector Search, Amazon OpenSearch). Concept same: **index + filter + top-k**. (Cloud services L4-CH07 me.)

#### 🐘 pgvector: SQL ke andar vectors

L1-CH10 ka SQL yaad hai? pgvector PostgreSQL me ek naya column type `vector(n)` aur distance operators jodta hai:

| Operator | Matlab |
|---|---|
| `<->` | L2 distance |
| `<#>` | **Negative** inner product (isliye `ORDER BY` ascending chalta hai) |
| `<=>` | Cosine distance |

Fayde: ek hi DB me users, permissions, chunks aur vectors; `JOIN` aur `WHERE` se filtering; transactions; backups ka purana bharosemand system. Nuksaan: bahut bade scale (crores-arabs, bahut high QPS) pe dedicated DBs aage nikal sakte hain.

#### 🌲 Pinecone, Qdrant, Weaviate, Milvus: ek line me

- **Pinecone:** fully managed, serverless; **namespaces** se tenants alag; metadata filter. Server ki chinta zero, lekin vendor lock-in aur data bahar jaata hai.
- **Qdrant:** Rust me bana, open-source + managed cloud; payload (metadata) filtering strong; quantization options.
- **Weaviate:** open-source + cloud; schema/collections, built-in hybrid search (keyword + vector), modules.
- **Milvus:** open-source (Zilliz ka managed version); bahut bade scale ke liye distributed architecture, GPU indexes.

⚠️ Ye sab tez badalte hain (features, pricing, free tiers). Har ek ka official docs aur pricing page **verify karein**.

**Comparison table** (2026 ke hisaab se general picture; verify karein):

| | FAISS | Chroma | pgvector | Pinecone | Qdrant | Weaviate | Milvus |
|---|---|---|---|---|---|---|---|
| Type | Library | Embedded DB | Postgres ext. | Managed SaaS | DB (OSS + cloud) | DB (OSS + cloud) | DB (OSS + cloud) |
| Metadata filter | Khud (IDSelector) | ✅ | ✅ SQL `WHERE` | ✅ | ✅ strong | ✅ | ✅ |
| Hybrid (keyword+vector) | ❌ | Limited (verify) | Postgres full-text ke saath | ✅ (verify) | ✅ | ✅ | ✅ |
| Self-host | ✅ | ✅ | ✅ | ❌ | ✅ | ✅ | ✅ |
| Ops effort | Tumhara | Kam | Postgres jitna | Sabse kam | Medium | Medium | Zyada (bada scale) |
| Sweet spot | Research, custom | Prototype | Already-Postgres apps | No-ops teams | Filter-heavy prod | Hybrid search | Arab-scale |

**Decision guide** 🧭:
```
Kitne vectors?
 ├── < ~1 lakh → NumPy / FAISS flat (DB ki zaroorat nahi)
 └── Zyada →
      Already PostgreSQL use karte ho aur < kuch crore vectors? → pgvector ✅
      Infra team nahi, jaldi ship karna hai, data cloud vendor ke paas ja sakta hai? → Pinecone (ya managed Qdrant/Weaviate)
      Data apne servers pe hi rehna chahiye (bank, govt, DPDP/RBI policies)? → Self-hosted Qdrant / Weaviate / Milvus / pgvector
      Arabs vectors, GPU, distributed? → Milvus (ya FAISS + custom infra)
 Prototype / laptop? → Chroma
```

### 💻 Code karo

**1) pgvector SQL** (Postgres + pgvector chahiye, jaise `pgvector/pgvector` Docker image; Docker L4-CH02 me detail me. ⚠️ Syntax pgvector ke GitHub README pe verify karein):

```sql
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE chunks (
    chunk_id      TEXT PRIMARY KEY,
    source        TEXT NOT NULL,
    page          INT,
    access_group  TEXT[] NOT NULL,        -- Postgres array: ek chunk, kai groups
    content       TEXT NOT NULL,
    content_hash  TEXT NOT NULL,
    embedding     vector(384) NOT NULL    -- all-MiniLM-L6-v2 = 384 dims
);

-- HNSW index, cosine ke liye
CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 64);

-- Upsert (insert ya update)
INSERT INTO chunks (chunk_id, source, page, access_group, content, content_hash, embedding)
VALUES ('leave.pdf#p2#c0', 'leave.pdf', 2, ARRAY['all'], 'Sick leave ke liye...', 'ab12cd', '[0.01, -0.03, ...]')
ON CONFLICT (chunk_id) DO UPDATE
SET content = EXCLUDED.content, content_hash = EXCLUDED.content_hash, embedding = EXCLUDED.embedding;

-- Query: filter + top-5 (cosine similarity = 1 - distance)
SET hnsw.ef_search = 64;
SELECT chunk_id, source, page, 1 - (embedding <=> $1) AS cosine_sim
FROM chunks
WHERE access_group && ARRAY['all', 'engineering']     -- && = arrays me koi common element?
ORDER BY embedding <=> $1
LIMIT 5;

-- Document hatao (erasure request)
DELETE FROM chunks WHERE source = 'old_policy.pdf';
```

Python se: `psycopg` + `pgvector` package (`from pgvector.psycopg import register_vector`), aur query vector ko `$1`/`%s` parameter ke roop me bhejo. **String jod ke SQL kabhi mat banao** (SQL injection, L1-CH10)! ⚠️ Strict `WHERE` filter ke saath HNSW kam rows lauta sakta hai; naye pgvector versions me iske liye "iterative index scan" settings hain, README verify karein.

**2) Pinecone** (managed; free tier/pricing aur SDK syntax **verify karein**, ye badalte rehte hain):

```python
import os
from pinecone import Pinecone, ServerlessSpec      # pip install pinecone

pc = Pinecone(api_key=os.environ["PINECONE_API_KEY"])   # key .env me, code me kabhi nahi
pc.create_index(name="hr-docs", dimension=384, metric="cosine",
                spec=ServerlessSpec(cloud="aws", region="us-east-1"))
index = pc.Index("hr-docs")

index.upsert(vectors=[{"id": "leave.pdf#p2#c0", "values": vec,
                       "metadata": {"source": "leave.pdf", "page": 2, "access_group": ["all"]}}],
             namespace="acme")               # namespace = tenant
res = index.query(vector=q_vec, top_k=5, include_metadata=True, namespace="acme",
                  filter={"access_group": {"$in": ["all"]}})
```

**3) Capacity calculator** (ye bina kisi install ke chalega). `projects/l3ch02/capacity.py`:

```python
# 🧮 Vector index RAM ka rough estimate (FAISS wiki ke thumb rules par based)
def bytes_per_vector(d, index, M=32, pq_bytes=64):
    if index == "flat":
        return d * 4                    # float32 = 4 bytes per number
    if index == "hnsw":
        return d * 4 + M * 2 * 4        # vector + graph links (layer 0 pe ~2M padosi, 4-byte ids)
    if index == "ivfpq":
        return pq_bytes + 8             # compressed code + 8-byte id
    raise ValueError(index)

N, d = 10_000_000, 384
print(f"{N:,} vectors, d={d}")
for idx in ("flat", "hnsw", "ivfpq"):
    gb = N * bytes_per_vector(d, idx) / 1e9
    print(f"  {idx:<6} ~{gb:6.2f} GB")
print(f"  hnsw x 2 replicas ~{2 * N * bytes_per_vector(d, 'hnsw') / 1e9:6.2f} GB")
```

**Output:**
```
10,000,000 vectors, d=384
  flat   ~ 15.36 GB
  hnsw   ~ 17.92 GB
  ivfpq  ~  0.72 GB
  hnsw x 2 replicas ~ 35.84 GB
```

1 crore chunks ke liye HNSW ~18 GB RAM (aur high availability ke liye 2 replicas = ~36 GB), jabki IVF-PQ < 1 GB! Ye sirf vectors ka hisaab hai; metadata, text aur DB overhead alag. Interview me ye "back-of-the-envelope" math bahut impress karta hai. 📐

### ⚖️ Responsible AI corner

- **Embeddings bhi personal data ho sakte hain.** Research dikhata hai ki embeddings se original text ka kuch hissa wapas nikaala ja sakta hai ("embedding inversion", search karein). Isliye vector DB ko bhi utni hi security do jitni original documents ko: encryption at rest, access control, audit logs.
- **Right to erasure (DPDP Act 2023, GDPR):** user ka data hatana hai to original file + chunks + **vectors** + caches + backups, sab se. `source`/`user_id` metadata ke bina ye impossible hai.
- **Data residency:** managed vector DB ka region kahan hai? Bank/health data ke liye India region ya self-host zaroori ho sakta hai (company policy aur regulators ke hisaab se, verify karein).
- **Tenant isolation:** multi-tenant SaaS me ek tenant ka chunk doosre ko dikhna = serious breach. Namespace/collection-per-tenant ya har query pe zabardasti filter + tests.

### 🧪 Khud karo (Mission)

- [ ] `capacity.py` me apne use case daalo: 5 lakh chunks, d=768 (`all-mpnet-base-v2`), HNSW M=16. RAM kitni? Kya ek chhote cloud VM (8 GB) pe chalega?
- [ ] Agar Docker hai: `pgvector/pgvector` image chalao, upar ka SQL chalao, aur Python se 20 chunks insert karke query karo. (Docker nahi hai to ise L4-CH02 ke baad karna.)
- [ ] Decision guide se 3 scenarios ke liye DB chuno aur 1-1 line me kyun: (a) college project, (b) bank ka internal policy bot (data India se bahar nahi), (c) startup jiske paas DevOps engineer nahi.
- [ ] 🌶️ Qdrant ya Weaviate ka local version (Docker) chalao aur Day 4 wala demo (upsert, filter, delete) usme port karo. Kya API alag laga, concept same?

> 💡 **Pro tip:** Interview me kabhi "Pinecone best hai" ya "pgvector best hai" mat bolo. Bolo: *"Scale, filters, ops team, data residency aur cost dekh ke chunta hoon. Chhote se medium scale aur existing Postgres ho to pgvector; no-ops chahiye to managed; strict residency me self-hosted."* Trade-offs bolna hi seniority hai. 🎓

✅ **Day 5 done?** → `python tracker/progress.py log L3-CH02 5 "pgvector, Pinecone, DB comparison, capacity math"` 🔥

---

## 📝 Complete Revision Notes

### Core concepts
- **Vector database:** vectors + metadata store kare, nearest-neighbour search kare, aur DB wale kaam (upsert, delete, filter, persistence, scaling) kare.
- **Exact k-NN (flat / brute force):** har vector se compare; O(N·d); 100% recall; ~1 lakh tak bilkul theek.
- **ANN:** approximate search; recall thoda kam, speed bahut zyada. Trade-off: recall ↔ speed ↔ memory.
- **Recall@k:** exact top-k me se ANN ne kitne dhoondhe (fraction).
- **IVF:** k-means se `nlist` cells; search me `nprobe` cells. Train chahiye.
- **HNSW:** layered graph; greedy search; params `M`, `efConstruction`, `efSearch`. Default choice; memory zyada.
- **PQ:** vectors compress (1536 bytes → ~64 bytes); `IVF-PQ` arab-scale ke liye.
- **Pre-filter vs post-filter:** post-filter k se kam results deta hai; pre-filter / filter-aware ANN sahi.
- **Upsert:** ID hai to update, nahi to insert. Content hash se unchanged chunks skip.
- **Ghost chunks:** document chhota hua to purane extra chunks bach jaate hain; source-level replace karo.
- **Blue-green re-index:** naye embedding model ke liye naya collection, phir switch.

### Formulas aur numbers
- Cosine = `a·b / (‖a‖‖b‖)`; normalized vectors pe cosine = dot.
- `‖a − b‖² = 2 − 2·cos(a, b)` (normalized) → L2, cosine, dot sab same ranking.
- Flat memory = `N × d × 4` bytes (float32). 1M × 384 ≈ 1.5 GB.
- HNSW memory ≈ `N × (d × 4 + M × 2 × 4)` bytes (rough).
- IVF-PQ memory ≈ `N × (pq_bytes + 8)` bytes.
- IVF start: `nlist ≈ √N`, phir tune.

### Cheat-sheet: APIs

| Kaam | FAISS | Chroma | pgvector |
|---|---|---|---|
| Banao | `faiss.IndexHNSWFlat(d, 32, faiss.METRIC_INNER_PRODUCT)` | `client.get_or_create_collection(name, metadata={"hnsw:space": "cosine"})` | `CREATE TABLE ... embedding vector(384)` + `CREATE INDEX ... USING hnsw` |
| Add/Upsert | `index.add_with_ids(x, ids)` (IDMap2) | `col.upsert(ids, embeddings, documents, metadatas)` | `INSERT ... ON CONFLICT DO UPDATE` |
| Search | `D, I = index.search(q, k)` | `col.query(query_embeddings=[q], n_results=k, where=...)` | `ORDER BY embedding <=> $1 LIMIT k` |
| Filter | `SearchParameters(sel=IDSelectorBatch(ids))` | `where={"field": {"$in": [...]}}` | SQL `WHERE` |
| Delete | `index.remove_ids(ids)` | `col.delete(where=...)` | `DELETE FROM ... WHERE` |
| Save | `faiss.write_index(index, path)` | `PersistentClient(path=...)` (auto) | Postgres (auto) |
| Score type | Similarity (IP) / distance (L2) | Distance | Distance |

### Vector DB chunne ka cheat-sheet

| Situation | Choice |
|---|---|
| < 1 lakh vectors | NumPy / FAISS flat |
| Prototype / laptop | Chroma |
| Already Postgres, medium scale | pgvector |
| No-ops, jaldi ship | Pinecone / managed Qdrant/Weaviate |
| Data residency strict | Self-host (Qdrant/Weaviate/Milvus/pgvector) |
| Arab-scale | Milvus / FAISS IVF-PQ + custom |

### ⚠️ Common galtiyan
1. Query ko normalize karna bhoolna (index normalized hai, query nahi).
2. Similarity aur distance mix karna → threshold ulta.
3. Post-filter se access control → k se kam results, ya galat logic se leak.
4. User input se filter banana (group server-side se lo).
5. Purane aur naye embedding model ke vectors ek index me mix karna.
6. Document update pe ghost chunks chhod dena.
7. FAISS ke `-1` IDs handle na karna.
8. Chhote data pe bhi heavy vector DB laga dena (over-engineering).
9. ANN tune karne ke baad recall naapna bhool jaana ("tez ho gaya" ≠ "sahi hai").

### 🔑 Yaad rakhne wali 5 baatein
1. **Normalize + inner product = tez cosine.** Metric model ke hisaab se chuno.
2. **ANN = recall vs speed vs memory ka saudaa.** HNSW default; PQ memory bachata hai.
3. **Filter security hai:** pre-filter / filter-aware, server-side, har query pe.
4. **Stable IDs + content hash + source-level delete** = saaf re-indexing; model badla to poora re-index.
5. **DB choice = scale + ops + residency + cost.** Chhote data pe brute force zindabad.

---

## 🧠 Quiz Time

**Q1.** Tumhare paas 20,000 chunks hain aur 5 users. Team "Pinecone + HNSW tuning" pe 2 hafte lagana chahti hai. Tumhari salah?
<details><summary>Answer dekho 👀</summary>

Abhi zaroorat nahi. 20k vectors pe NumPy/FAISS flat (exact, 100% recall) milliseconds me chalega. Chroma/pgvector tab lao jab persistence, filters, updates ya multi-user ki zaroorat ho. 2 hafte eval aur retrieval quality pe lagao.
</details>

**Q2.** Output kya hoga (vectors normalized nahi hain)?
```python
q = np.array([1.0, 0.0]); a = np.array([3.0, 3.0]); b = np.array([0.5, 0.0])
print(q @ a > q @ b)
```
<details><summary>Answer dekho 👀</summary>

`True` (dot: a = 3.0, b = 0.5). Lekin cosine me `b` (cos = 1.0) `a` (cos ≈ 0.707) se jeetta. Un-normalized dot product lambe vectors ko favour karta hai.
</details>

**Q3.** IVF index me `nprobe` 1 se 16 kiya. Recall aur latency pe kya asar?
<details><summary>Answer dekho 👀</summary>

Recall ⬆️ (zyada cells check), latency ⬆️ (zyada vectors compare). `nprobe = nlist` karo to brute force ban jaata hai.
</details>

**Q4.** Chroma query ne `distances = [0.05, 0.40]` diye (cosine space). Kaunsa chunk zyada relevant hai aur similarity kitni?
<details><summary>Answer dekho 👀</summary>

Pehla (distance kam = paas). Similarity = 1 − distance: 0.95 aur 0.60.
</details>

**Q5.** 🐛 Bug dhundho:
```python
D, I = index.search(q, 5)
for score, idx in zip(D[0], I[0]):
    print(chunks[idx]["text"])
```
Index me sirf 3 vectors hain. Kya hoga?
<details><summary>Answer dekho 👀</summary>

FAISS bache hue slots me `-1` deta hai. `chunks[-1]` Python me **aakhri chunk** de dega (silent bug, galat text!) ya dict ho to `KeyError`. Fix: `if idx == -1: continue`.
</details>

**Q6.** Company ne embedding model `MiniLM` se ek naye multilingual model pe switch kiya. Sirf naye documents naye model se embed kiye. Kya problem hai?
<details><summary>Answer dekho 👀</summary>

Do models ke vectors alag "space" me hain; unhe compare karna bematlab hai. Query ek model se embed hogi, aadhe documents doosre se, to retrieval toot jaayega. Fix: poora corpus naye model se naye collection me re-index, phir switch (blue-green).
</details>

**Q7.** `policy.pdf` ke pehle 12 chunks the, update ke baad 9. Tumne sirf naye 9 upsert kiye. Kya galat hoga aur fix?
<details><summary>Answer dekho 👀</summary>

Chunks 10-12 (purani policy) **ghost chunks** ban ke pade rahenge aur purane jawab denge. Fix: source-level replace (pehle `delete(where={"source": "policy.pdf"})`, phir naye add) ya purane IDs ka diff nikaal ke delete.
</details>

**Q8.** 1 crore vectors, d = 768, HNSW M = 16. Rough RAM?
<details><summary>Answer dekho 👀</summary>

Per vector ≈ 768 × 4 + 16 × 2 × 4 = 3072 + 128 = 3200 bytes. × 1 crore = 32 GB (sirf index; replicas, metadata, OS alag).
</details>

---

## 👾 Boss Fight: "Vector Vault": ek interface, teen backends 🗃️⚔️

**Mission:** CH01 ki Chunk Lab ke `chunks.jsonl` ko embed karke **teen vector backends** (NumPy, FAISS, Chroma) me daalo, sab ko ek hi interface ke peeche rakho, aur data se saabit karo ki kaunsa tumhare use case ke liye best hai. Ye agle chapter (retrieval + reranking) ki neev banega.

**Steps:**
1. Structure:
   ```
   projects/vector-vault/
   ├── README.md                # architecture, benchmark table, DB choice ka reason
   ├── requirements.txt         # numpy, faiss-cpu, chromadb, sentence-transformers
   ├── vault/
   │   ├── base.py              # VectorStore protocol: upsert, delete(where), query(vec, k, where), count
   │   ├── numpy_store.py       # Day 4 MiniVectorStore (exact = ground truth)
   │   ├── faiss_store.py       # IndexIDMap2(HNSW ya Flat) + string<->int id map + metadata dict + save/load
   │   └── chroma_store.py      # PersistentClient, cosine
   ├── ingest.py                # chunks.jsonl -> embed (batch, normalize) -> upsert (hash se unchanged skip)
   ├── query.py                 # CLI: --backend numpy|faiss|chroma --group all "sawal"
   ├── bench.py                 # recall@5 vs numpy, p50/p95 latency, index size
   └── tests/test_vault.py      # filter, delete, ghost chunks, -1 handling
   ```
2. `base.py` me `typing.Protocol` (ya abstract class, L1-CH06) se interface. Teeno backends same method signatures.
3. `ingest.py`: `all-MiniLM-L6-v2` (`normalize_embeddings=True`), content hash, `--replace-source` flag (ghost chunks ka ilaaj).
4. `query.py`: `--group` flag se pre-filter; result me `chunk_id`, `source`, `page/section`, similarity (distance nahi!).
5. `bench.py`: 20 sawal; har backend ka recall@5 (NumPy exact ke against), p50/p95 latency, disk/RAM size. Table README me.
6. README me **DB choice paragraph:** "Mere data (N chunks) pe X best kyunki..." Decision guide use karo.

**Done ki pehchaan (acceptance criteria):**
- [ ] Teeno backends ek hi `VectorStore` interface se chalte hain (`query.py --backend` se switch)
- [ ] `--group all` wala user `hr` chunks kabhi nahi dekhta (test se proven, teeno backends pe)
- [ ] Source replace ke baad ghost chunks zero (test)
- [ ] FAISS `-1` IDs safely skip; string IDs ka mapping save/load ke baad bhi sahi
- [ ] Bench table: recall@5, p50/p95 ms, size; FAISS/Chroma ka recall ≥ 0.95
- [ ] Re-run `ingest.py` pe "unchanged" count dikhe (hash kaam kar raha hai)
- [ ] README me architecture diagram + DB choice reasoning

**🌶️ Bonus:** pgvector backend (Docker) chautha jodo, `access_group TEXT[]` aur `&&` filter ke saath. 🌶️🌶️ `bench.py` me synthetic 5 lakh vectors pe flat vs HNSW vs IVF-PQ ka recall/latency/size curve plot karo.

> Commit karo: `git add projects/vector-vault && git commit -m "Vector Vault: NumPy/FAISS/Chroma behind one interface + bench" && git push`

> 🌟 **Signature Project unlock:** Ye **📄 Chat With Your Documents (#2) v2** ka vector DB hissa hai: multiple PDFs, metadata filters, persistent store. Agle chapter me reranking + citations judte hi v2 ka retrieval poora! [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Vector DB kya hai, normal DB se kaise alag? | Vectors pe similarity search (nearest neighbours) ke liye optimized index; saath me metadata filter, upsert/delete, persistence. Normal DB exact match/range pe optimized hota hai. |
| HNSW kaise kaam karta hai? | Layered proximity graph; upar ki sparse layers se greedy search shuru, neeche ki dense layer me `efSearch` size ki beam se refine. `M` links per node. Fast + high recall, memory zyada. |
| IVF vs HNSW? | IVF: k-means cells, train chahiye, `nprobe` se tune, memory kam (PQ ke saath bahut kam). HNSW: train nahi, generally better recall/latency, memory zyada, delete tricky. |
| Recall@k kaise naapte ho? | Exact (flat) search ko ground truth maan ke, ANN ke top-k me se kitne exact top-k me hain; queries pe average. |
| Cosine vs dot vs L2? | Model jis metric pe train hua wahi. Normalized vectors pe teeno same ranking. Un-normalized dot lambe vectors ko favour karta hai. |
| Metadata filtering ka challenge? | Post-filter results kam kar deta hai; ANN graph me strict filter se search atak sakti hai. Filter-aware search ya pre-filter + brute force fallback. |
| Embedding model update kaise roll out karoge? | Naya collection, poora re-index, eval (hit@k) compare, blue-green switch, purana kuch din rakh ke hatao. |
| pgvector kab, Pinecone kab? | Existing Postgres, SQL joins/transactions, medium scale → pgvector. No-ops team, fast start, data residency allow kare → managed (Pinecone ya managed Qdrant/Weaviate). |

**🏛️ System design:** *"500 companies (B2B SaaS) ke liye RAG platform ka vector layer design karo. Total ~20 crore chunks, d = 384, p95 retrieval < 100 ms."*

Short walkthrough:
1. **Clarify:** tenants ka size distribution (kuch bade, bahut chhote?), QPS, update rate, data residency, deletion SLA.
2. **Capacity math:** 20 crore × (384 × 4 + 16 × 2 × 4) ≈ 20 crore × 1664 bytes ≈ **333 GB** (HNSW M=16) per replica. PQ ke saath (64 bytes + 8) ≈ **14 GB**. → bade tenants ke liye HNSW (quality), long tail ke liye compressed/flat ya disk-based indexes.
3. **Tenancy:** bade tenants ka alag collection/namespace (isolation, independent re-index); chhote tenants shared collection + mandatory `tenant_id` filter (repository layer me enforce, tests ke saath).
4. **Sharding + replication:** tenant-based sharding (ek tenant ka data ek shard pe → filter + latency achhe), 2+ replicas for HA aur read scaling.
5. **Ingestion:** queue (Kafka/SQS) → workers (chunk, embed batch, upsert); content hash se skip; source-level replace; DLQ for failures.
6. **Re-index / model upgrade:** per-tenant blue-green collections; eval gate (hit@k) pass hone pe alias switch.
7. **Deletion:** `source`/`user_id` metadata se delete; backups ka retention policy; audit log.
8. **Monitoring:** p95 latency, recall canary (fixed queries ka exact vs ANN), index size, ingestion lag, filter-miss alerts.

---

## 🌍 Real Duniya me

- **E-commerce search aur recommendations** (Flipkart/Amazon/Myntra type): "similar products", visual search (image embeddings). Crores items, IVF-PQ / HNSW, aksar GPU FAISS ya dedicated vector DBs. 🛍️
- **Enterprise RAG in GCCs:** bahut si teams already PostgreSQL chalati hain, isliye **pgvector** ek common pehla choice hai; scale badhne pe Qdrant/Weaviate/Milvus ya cloud-native search (Azure AI Search, Vertex AI Vector Search, OpenSearch).
- **Banks aur govt projects:** data residency ki wajah se aksar **self-hosted** vector DBs, India region me, strict access control aur audit ke saath. 🏦
- **Music/video apps:** "is gaane jaisa", "ye video dekhne walon ne ye bhi dekha": embeddings + ANN. 🎵

---

## 📚 Free Resources

- **FAISS wiki** (index types, "Guidelines to choose an index", index factory): https://github.com/facebookresearch/faiss/wiki
- **HNSW paper:** Malkov & Yashunin, "Efficient and robust approximate nearest neighbor search using Hierarchical Navigable Small World graphs" (arXiv, search karein)
- **Product Quantization paper:** Jégou, Douze, Schmid, "Product Quantization for Nearest Neighbor Search" (search karein)
- **ANN Benchmarks** (libraries ka recall vs QPS comparison): https://ann-benchmarks.com
- **Chroma docs:** https://docs.trychroma.com/
- **pgvector README** (operators, HNSW/IVFFlat, filtering): https://github.com/pgvector/pgvector
- **Pinecone docs:** https://docs.pinecone.io/ (Pinecone "Learn" articles bhi achhe hain, search karein "Pinecone learn vector database")
- **Qdrant docs:** https://qdrant.tech/documentation/
- **Milvus docs:** https://milvus.io/docs
- **Weaviate docs:** search karein "Weaviate documentation"

---

## ✅ Chapter Checklist

- [ ] Cosine, dot, L2 ka farak aur normalize ka jaadu samjha sakta hoon
- [ ] Brute force ka O(N·d) aur memory math (N × d × 4) bina dekhe
- [ ] IVF (nlist, nprobe) aur HNSW (M, efConstruction, efSearch) toy versions khud likhe
- [ ] PQ kya hai aur kab chahiye
- [ ] FAISS: Flat, IVF, HNSW banaye; recall naapa; IDMap2 + IDSelector + remove_ids + save/load
- [ ] Pre-filter vs post-filter, ghost chunks, blue-green re-index samjhe
- [ ] Chroma me upsert, filter query, delete kiya
- [ ] pgvector SQL aur Pinecone ka flow samjha; DB decision guide yaad
- [ ] Capacity calculator se RAM estimate kar sakta hoon
- [ ] Boss Fight "Vector Vault" GitHub pe, bench table ke saath

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════════════╗
   🎉  🗃️ VECTOR VAULT KEEPER  UNLOCKED!  🎉
   +200 XP  ·  Chapter L3-CH02 complete
╚══════════════════════════════════════════════╝
```

```bash
python tracker/progress.py done L3-CH02
git add . && git commit -m "Complete L3-CH02: RAG vector databases" && git push
```

## ⏭️ Agle Chapter me...

Tumhari tijori tayyar hai: crores vectors, milliseconds me top-k. 🗃️ Lekin ek gehri baat: **"sabse similar" hamesha "sabse kaam ka" nahi hota.** User poochhe "sick leave me certificate kab chahiye?" aur top-5 me 3 chunks "leave" ke baare me generic baatein hon, to LLM ko sahi jawab kaise milega? 🤔 Agle chapter me retrieval ko **sniper** banayenge: MMR, query rewriting, HyDE, cross-encoder **reranking**, aur har jawab ke saath pakki **citations**. Plus recall@k, MRR aur nDCG khud likhoge! 🎯

👉 [L3-CH03: RAG 3: Retrieval Reranking Citations](ch03-rag-retrieval-reranking-citations.md)

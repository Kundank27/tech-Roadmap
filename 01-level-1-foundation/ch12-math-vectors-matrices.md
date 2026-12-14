# 📐 L1-CH12: Math 1: Vectors aur Matrices

> ⏱️ **Time:** 3 din (2 ghante/din) · 🏅 **Badge:** 📐 Vector Voyager · ⭐ **XP:** 3 × 20 + 100 = 160
> 🎯 **Is chapter ke baad tum kar paoge:** Vectors aur matrices ko "picture" me samajhna, dot product / norm / cosine similarity / matrix multiplication pure Python aur NumPy dono me likhna, aur samjhana ki embeddings aur neural network layer andar se kya karte hain.
> 📌 **Pehle ye aana chahiye:** [L1-CH03: Collections: list tuple set dict](ch03-collections-list-tuple-set-dict.md) · [L1-CH04: Functions aur Modules](ch04-functions-aur-modules.md)

---

## 🎬 Kahani: Spotify ko kaise pata tumhe kya pasand hai? 🎧

Tumne Arijit Singh ke 5 sad songs sune. Agle din Spotify ne "Daily Mix" me bilkul waise hi gaane daal diye. Kisi insaan ne tumhari playlist nahi dekhi. Phir kaise?

Raaz ye hai: computer har gaane ko **numbers ki list** me badal deta hai. Jaise `[sad: 0.9, dance: 0.1, romantic: 0.8]`. Tumhari pasand bhi ek aisi list ban jaati hai. Phir computer bas ye dekhta hai ki kaunse gaane ki list tumhari list ki **"direction"** me point karti hai. 🧭

Numbers ki is list ko kehte hain **vector**. Aur yahi cheez ChatGPT/Claude jaise LLMs ka bhi dil hai: har word, har sentence, har document ek vector ban jaata hai (**embedding**). "RAG" (documents se answer dene wala AI) bhi vectors ke beech "kitne milte-julte" naap ke hi kaam karta hai.

Darr lag raha hai "maths" sun ke? 😅 Chill. Is chapter me na koi lamba formula ratna hai, na proof. Sirf **picture + chhota example + code**. Is chapter me hum yahi seekhenge.

---

## 📅 Day 1: Vectors: numbers ki list jo "direction" batati hai

### 📖 Samjho

**Vector** = numbers ki ordered list. Bas. `[9, 2, 8]` ek vector hai.

Do tarah se socho:
1. **Data ki tarah:** har number ek "feature" (property). Cricketer Virat = `[batting 9, bowling 2, fielding 8]`. Order matter karta hai: pehla number hamesha batting hoga.
2. **Arrow ki tarah:** 2D vector `[3, 4]` = origin (0,0) se shuru hoke 3 kadam right, 4 kadam upar jaane wala teer ➚. Teer ki **direction** aur **length** dono hoti hai.

Vector me kitne numbers hain = uska **dimension**. `[3, 4]` 2-dimensional, Virat wala 3-dimensional. Real AI me embeddings 384, 768, 1536 ya usse bhi zyada dimensions ke hote hain. Hum 1536 dimensions imagine nahi kar sakte, lekin **maths same rehta hai** jo 2D me hai. Yahi maths ki khoobsurti hai. ✨

**Vector operations:**

| Operation | Rule | Example | Matlab |
|---|---|---|---|
| Addition | Same position wale numbers jodo | `[1,2] + [3,4] = [4,6]` | Do teer ek ke baad ek chalo |
| Scalar multiply | Har number ko k se guna | `2 × [1,2] = [2,4]` | Teer ko lamba/chhota karo (direction same) |
| Subtraction | Position-wise ghatao | `[3,4] - [1,2] = [2,2]` | Ek point se doosre tak ka teer |

⚠️ Addition ke liye dono vectors ka **dimension same** hona chahiye. `[1,2] + [1,2,3]` ka koi matlab nahi.

**Dot product** (sabse important operation! ⭐) = position-wise guna karo, phir sab jodo:

```
[a1, a2, a3] · [b1, b2, b3] = a1*b1 + a2*b2 + a3*b3
[1, 2, 3] · [4, 5, 6] = 4 + 10 + 18 = 32
```

Answer **ek number** (scalar) hota hai. Intuition: "do vectors kitna **ek hi taraf** point karte hain, aur kitne bade hain."
- Dono same direction me: bada positive
- 90° pe (bilkul unrelated): 0
- Ulti direction: negative

Real life me dot product = **weighted score**. Team selector ke liye batting 50%, bowling 30%, fielding 20% important hai. Weights vector `[0.5, 0.3, 0.2]` aur player vector ka dot product = player ka overall score. Exam ka weighted total (theory 70% + practical 30%) bhi dot product hi hai! 📝

### 💻 Code karo

`projects/ch12/vectors.py`, pure Python (pehle samjho, phir library):

```python
# Cricketer ko vector banao: [batting, bowling, fielding] (0-10 scale)
virat  = [9, 2, 8]
bumrah = [2, 10, 7]
jadeja = [6, 8, 10]

def add(a, b):
    return [x + y for x, y in zip(a, b)]

def scale(k, a):
    return [k * x for x in a]

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

print("virat + jadeja  :", add(virat, jadeja))
print("2 * bumrah      :", scale(2, bumrah))
team_total = add(add(virat, bumrah), jadeja)
print("team average    :", [round(x, 2) for x in scale(1/3, team_total)])

# Dot product: "kitna match karte hain"
need = [1, 0, 0]          # team ko sirf batsman chahiye
print("virat . need    :", dot(virat, need))
print("bumrah . need   :", dot(bumrah, need))

weights = [0.5, 0.3, 0.2]  # batting 50%, bowling 30%, fielding 20% importance
for name, p in [("Virat", virat), ("Bumrah", bumrah), ("Jadeja", jadeja)]:
    print(f"{name:7s} score   : {dot(p, weights):.1f}")
```

**Output:**
```
virat + jadeja  : [15, 10, 18]
2 * bumrah      : [4, 20, 14]
team average    : [5.67, 6.67, 8.33]
virat . need    : 9
bumrah . need   : 2
Virat   score   : 6.7
Bumrah  score   : 5.4
Jadeja  score   : 7.4
```

Dekha? `need = [1, 0, 0]` se dot product ne sirf batting "chun" li. Aur weights badlo to selection badal jaata hai. Jadeja all-rounder hai isliye balanced weights me top pe. 🏏

### 🐛 Bug dhundho

```python
print(dot([1, 2, 3], [4, 5]))   # 14 aaya, error nahi!
```
`zip` chhoti list pe ruk jaata hai, to galat dimension wale vectors pe bhi chupchaap answer de diya. Khatarnak! Fix: function me check lagao `if len(a) != len(b): raise ValueError("dimension mismatch")`. (Python 3.10+ me `zip(a, b, strict=True)` bhi yahi karta hai.) ✅

### 🧪 Khud karo (Mission)

- [ ] `subtract(a, b)` function likho aur `[3,4] - [1,2]` check karo
- [ ] Apne 3 favourite cricketers/actors ke vectors banao (3-4 features) aur apne weights se ranking nikalo
- [ ] Haath se (copy pe) `[2, -1, 3] · [4, 0, -2]` nikalo, phir code se verify karo
- [ ] 🌶️ `dot` me dimension check (`strict=True`) jodo aur galat input pe error dikhao

> 💡 **Fun fact:** GPU (graphics card) asal me "dot products ki factory" hai. 🏭 Games me 3D graphics aur AI me neural networks, dono me karodon dot products per second chahiye. Isiliye NVIDIA AI boom me itni badi company ban gayi.

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH12 1 "vectors, add, scale, dot product"` 🔥

---

## 📅 Day 2: Length, Cosine Similarity aur Embeddings ka raaz

### 📖 Samjho

**Norm (length / magnitude)** = vector teer kitna lamba hai. Pythagoras theorem yaad hai? (Class 7-10 wala!)

```
||[3, 4]|| = √(3² + 4²) = √25 = 5
||v|| = √(v · v)       ← vector ka khud se dot product, phir square root
```

Ise **L2 norm** ya Euclidean length kehte hain.

**Problem with plain dot product:** dot product **length se bhi** badhta hai. Ek gaana jisme saare features bade numbers hain, wo har kisi se "match" karta dikhega. Hume sirf **direction** (taste ka type) compare karna hai, size nahi.

**Cosine similarity** = dot product ko dono lengths se divide kar do. Isse sirf **angle** bachta hai:

```
cos_sim(a, b) = (a · b) / (||a|| × ||b||)
```

| Value | Angle | Matlab |
|---|---|---|
| `1` | 0° | Bilkul same direction (same taste) |
| `0` | 90° | Koi rishta nahi |
| `-1` | 180° | Bilkul ulta |

Range hamesha -1 se 1. `[1,2,3]` aur `[2,4,6]` ki cosine = **1**, kyunki doosra bas lamba version hai, direction same.

**Normalization:** vector ko uski length se divide karo → length 1 ho jaati hai (**unit vector**). Do unit vectors ka dot product = seedha cosine similarity. Isliye vector databases aksar vectors pehle normalize karke rakhte hain, phir sirf dot product (fast!).

**Cosine distance** = `1 - cosine similarity` (0 = same). Kuch libraries "distance" lautati hain, kuch "similarity". Docs padhna! ⚠️

**🤖 Embeddings aur RAG ka connection (super important for GenAI jobs):**
- **Embedding** = text (word/sentence/document) ka vector, jo ek AI model banata hai, aisa ki **milte-julte matlab wale text ke vectors paas-paas** (high cosine) hon. "Car" aur "gaadi" ke vectors close; "car" aur "kela" door.
- **Semantic search:** query ka embedding banao → saare documents ke embeddings se cosine similarity nikalo → top-k sabse similar documents lo.
- **RAG** (Retrieval-Augmented Generation): wahi top-k documents LLM ko prompt me do, taaki wo tumhare company ke data se answer de. Level 3 me poora banayenge. Aaj tum uska core maths likh rahe ho! 🎯

(Note: real embeddings `sentence-transformers` jaisi libraries ya embedding APIs se aate hain, Level 2 me. Aaj hum haath se "toy embeddings" bana rahe hain jinke dimensions ka matlab hume pata hai. Real embeddings ke dimensions ka koi seedha human meaning nahi hota.)

**NumPy** = Python ki number-crunching library (C me likhi, bahut fast). `np.array` pe operations **poore vector pe ek saath** chalte hain, loop nahi likhna padta. Level 2 ka pehla chapter poora NumPy pe hai; aaj bas zaroori cheezein.

⚠️ NumPy me `a * b` **dot product nahi** hai! Wo element-wise guna hai (`[4, 10, 18]`). Dot product ke liye `a @ b` ya `np.dot(a, b)`.

### 💻 Code karo

`projects/ch12/cosine.py` (pure Python):

```python
import math

def dot(a, b):
    return sum(x * y for x, y in zip(a, b))

def norm(a):
    return math.sqrt(dot(a, a))          # sqrt(a1² + a2² + ...)

def cosine_similarity(a, b):
    return dot(a, b) / (norm(a) * norm(b))

print("norm([3, 4])        :", norm([3, 4]))

# Same direction, alag length
a = [1, 2, 3]
b = [2, 4, 6]
print("cos(a, 2a)          :", round(cosine_similarity(a, b), 4))
print("cos([1,0],[0,1])    :", cosine_similarity([1, 0], [0, 1]))
print("cos([1,0],[-1,0])   :", cosine_similarity([1, 0], [-1, 0]))

# Toy "embeddings": [cricket, khana, tech]
docs = {
    "IPL final me Dhoni ka chakka":       [0.9, 0.1, 0.0],
    "Vada pav ki best recipe":            [0.0, 0.95, 0.1],
    "Python se API kaise banayein":       [0.0, 0.05, 0.98],
    "Stadium me samose mehenge kyun":     [0.6, 0.7, 0.0],
}
query = [0.8, 0.3, 0.0]   # "cricket match dekhte hue snacks"
ranked = sorted(docs.items(), key=lambda kv: cosine_similarity(query, kv[1]), reverse=True)
for text, vec in ranked:
    print(f"{cosine_similarity(query, vec):.3f}  {text}")
```

**Output:**
```
norm([3, 4])        : 5.0
cos(a, 2a)          : 1.0
cos([1,0],[0,1])    : 0.0
cos([1,0],[-1,0])   : -1.0
0.969  IPL final me Dhoni ka chakka
0.876  Stadium me samose mehenge kyun
0.349  Vada pav ki best recipe
0.018  Python se API kaise banayein
```

🎉 Tumne abhi ek mini **semantic search engine** bana diya! RAG ka "R" (retrieval) bilkul yahi hai, bas vectors model banata hai aur documents lakhon hote hain.

Ab NumPy version (`pip install numpy` apne venv me), `projects/ch12/numpy_vectors.py`:

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("a + b      :", a + b)
print("3 * a      :", 3 * a)
print("a * b      :", a * b)          # element-wise, dot NAHI!
print("a @ b      :", a @ b)          # dot product
print("np.dot     :", np.dot(a, b))
print("norm(a)    :", round(float(np.linalg.norm(a)), 4))

def cosine(u, v):
    return float(u @ v / (np.linalg.norm(u) * np.linalg.norm(v)))

print("cosine     :", round(cosine(a, b), 4))
```

**Output:**
```
a + b      : [5 7 9]
3 * a      : [3 6 9]
a * b      : [ 4 10 18]
a @ b      : 32
np.dot     : 32
norm(a)    : 3.7417
cosine     : 0.9746
```

### 🧪 Khud karo (Mission)

- [ ] `normalize(v)` function likho (v / norm). Check karo ki result ka norm 1 hai
- [ ] Do normalized vectors ka plain dot product nikalo aur cosine se compare karo (same aana chahiye)
- [ ] Toy docs me 2 naye documents aur 1 nayi query add karo; top-2 results print karo
- [ ] 🌶️ `cosine_similarity([0, 0], [1, 2])` chalao. Kya hua (`ZeroDivisionError`)? Function ko safe banao (zero vector pe 0.0 lautao)

> 💡 **Pro tip:** Interview me "RAG me similarity kaise naapte ho?" poocha jaaye to answer: "Query aur chunks ke embeddings ki cosine similarity (ya normalized vectors pe dot product), phir top-k." Bonus points: "Bade scale pe exact search slow hai, isliye ANN (approximate nearest neighbour) indexes jaise HNSW use karte hain." (Level 3 me detail.)

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH12 2 "norm, cosine similarity, embeddings intuition"` 🔥

---

## 📅 Day 3: Matrices, Shapes aur Neural Network ki ek layer

### 📖 Samjho

**Matrix** = numbers ki table (rows × columns). Jaise class ka marks register: har row ek student, har column ek subject. Ya ek Excel sheet. Ya ek black-and-white photo (har cell ek pixel ki brightness)!

**Shape** = `(rows, columns)`. 3 students × 2 subjects = shape `(3, 2)`. Vector ko bhi matrix ki tarah soch sakte ho: column vector `(n, 1)` ya NumPy me 1-D shape `(n,)`.

**Matrix multiplication (`@`)** = bahut saare dot products ek saath. `C = A @ B` me:
```
C[i][j] = (A ki row i) · (B ka column j)
```

**🚦 Shape rule (sabse important, yaad kar lo!):**

```
(m × k) @ (k × n) = (m × n)
      └─┬─┘
   ye dono SAME hone chahiye ("andar wale" numbers)
   result ka shape = "bahar wale" numbers
```

- `(3×2) @ (2×1)` = `(3×1)` ✅
- `(3×2) @ (3×2)` = ❌ error (andar 2 ≠ 3)
- `A @ B` aur `B @ A` aam taur pe **alag** hote hain (ya ek valid hi nahi hota). Order matter karta hai!

**Example (dukaan ka bill):** 3 dukaanein, har ek ne chai aur samosa kitne beche:

```
qty (3×2)         price (2×1)      bill (3×1)
[10, 5]           [15]             [10*15 + 5*20]   = [250]
[ 4, 8]     @     [20]      =      [ 4*15 + 8*20]   = [220]
[ 7, 7]                            [ 7*15 + 7*20]   = [245]
```

Har dukaan ka bill = uski row ka price vector ke saath dot product. Matrix multiplication = "sabke dot products ek shot me". 🎯

**Transpose (`.T`)** = rows ko columns bana do. `(3×2)` ka transpose `(2×3)`. Shapes mismatch ho to aksar transpose se fix hota hai (lekin socho ke karo, sirf error hatane ke liye nahi!).

**🧠 Neural network ki ek layer = `y = W @ x + b`**
- `x` = input vector (jaise 3 features), shape `(3,)`
- `W` = **weights** matrix, shape `(neurons, inputs)` = `(2, 3)`. Har row ek neuron ka weights vector.
- `W @ x` = har neuron apne weights ka input ke saath dot product karta hai (Day 1 ka "weighted score"!)
- `b` = **bias**, har neuron ka ek extra number (shape `(2,)`), jaise base marks
- Phir ek **activation function** (jaise ReLU = negative ko 0 kar do) non-linearity laata hai.

Training ka matlab = `W` aur `b` ke sahi numbers dhundhna (Level 2: gradient descent). Ek LLM me aise **arabon** weights hote hain, aur har token generate karne me hazaron matrix multiplications hoti hain. Transformer ka "attention" bhi `Q @ K.T` jaisi matrix multiplication hai (Level 2 me milega). 🤯

**Batch:** ek ek input ki jagah 4 inputs ek saath: `X` shape `(4, 3)`. Tab `X @ W.T + b` → `(4,3) @ (3,2) = (4,2)`: har input ke liye 2 outputs. GPUs batches me hi kaam karti hain.

**Broadcasting:** `(4,2)` matrix me `(2,)` bias jodna NumPy khud har row me kar deta hai. Ise broadcasting kehte hain (Level 2 me detail).

### 💻 Code karo

Pure Python matrix multiply, `projects/ch12/matrix.py`:

```python
# Pure Python matrix multiply
def matmul(A, B):
    n, k = len(A), len(A[0])
    k2, m = len(B), len(B[0])
    if k != k2:
        raise ValueError(f"Shape mismatch: ({n}x{k}) @ ({k2}x{m})")
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]

def transpose(A):
    return [list(row) for row in zip(*A)]

# 3 dukaanein x 2 items (chai, samosa) ki quantity
qty = [[10, 5],
       [ 4, 8],
       [ 7, 7]]
# 2 items x 1 (price)
price = [[15],
         [20]]
print("bill per shop :", matmul(qty, price))     # (3x2) @ (2x1) = (3x1)
print("transpose     :", transpose(qty))         # (3x2) -> (2x3)
try:
    matmul(qty, qty)
except ValueError as e:
    print("Error         :", e)
```

**Output:**
```
bill per shop : [[250], [220], [245]]
transpose     : [[10, 4, 7], [5, 8, 7]]
Error         : Shape mismatch: (3x2) @ (3x2)
```

NumPy + ek neural layer, `projects/ch12/neural_layer.py`:

```python
import numpy as np

qty = np.array([[10, 5],
                [ 4, 8],
                [ 7, 7]])
price = np.array([15, 20])

print("qty.shape     :", qty.shape)
print("qty.T.shape   :", qty.T.shape)
print("bill per shop :", qty @ price)

# Neural network ki ek layer: y = W @ x + b
x = np.array([1.0, 2.0, 3.0])            # input: 3 features
W = np.array([[0.2, -0.5, 0.1],          # 2 neurons x 3 inputs  -> shape (2, 3)
              [0.7,  0.3, -0.2]])
b = np.array([0.1, -0.1])                # har neuron ka bias -> shape (2,)

z = W @ x + b
print("W.shape, x.shape:", W.shape, x.shape)
print("z = W@x + b    :", z, "shape", z.shape)
relu = np.maximum(0, z)                  # activation: negative ko 0
print("ReLU(z)        :", relu)

# Batch: 4 inputs ek saath, X shape (4, 3)
X = np.array([[1, 2, 3], [0, 1, 0], [2, 2, 2], [-1, 0, 1]], dtype=float)
Z = X @ W.T + b                           # (4,3) @ (3,2) + (2,) -> (4,2)
print("Z.shape        :", Z.shape)
try:
    W @ X
except ValueError as e:
    print("Error          :", e)
```

**Output:**
```
qty.shape     : (3, 2)
qty.T.shape   : (2, 3)
bill per shop : [250 220 245]
W.shape, x.shape: (2, 3) (3,)
z = W@x + b    : [-0.4  0.6] shape (2,)
ReLU(z)        : [0.  0.6]
Z.shape        : (4, 2)
Error          : matmul: Input operand 1 has a mismatch in its core dimension 0, with gufunc signature (n?,k),(k,m?)->(n?,m?) (size 4 is different from 3)
```

Haath se check karo: neuron 1 = `0.2×1 + (-0.5)×2 + 0.1×3 + 0.1 = 0.2 - 1.0 + 0.3 + 0.1 = -0.4` ✅. ReLU ne -0.4 ko 0 kar diya. Error message dekho: NumPy ne bhi wahi shape rule bataya, "andar wale numbers 4 aur 3 match nahi hue".

### 🧪 Khud karo (Mission)

- [ ] Haath se `[[1,2],[3,4]] @ [[5,6],[7,8]]` nikalo, phir `matmul` aur NumPy dono se verify karo (answer `[[19,22],[43,50]]`)
- [ ] `A @ B` aur `B @ A` dono nikalo upar wale matrices ke liye. Same hain?
- [ ] Shape predict karo, phir code se check: `(5,3) @ (3,4)`, `(2,7) @ (7,)`, `(4,1) @ (1,4)`
- [ ] 🌶️ 2-layer network banao: `x (3,)` → layer 1 `W1 (4,3)` + ReLU → layer 2 `W2 (1,4)`. Random weights `np.random.randn` se. Har step ka shape print karo

> 💡 **Fun fact:** `@` operator Python 3.5 me khas taur pe matrix multiplication ke liye add kiya gaya tha (PEP 465), kyunki scientists `np.dot(np.dot(a, b), c)` likh-likh ke thak gaye the. 😄

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH12 3 "matrices, shape rule, W@x+b"` 🔥

---

## 📝 Complete Revision Notes

**Definitions:**
- **Scalar:** ek akela number (`5`).
- **Vector:** numbers ki ordered list; data (features) ya arrow (direction + length). Dimension = kitne numbers.
- **Matrix:** numbers ki table; shape `(rows, cols)`.
- **Dot product:** position-wise guna + jod → ek number. "Kitna same direction + kitna bada". Weighted score.
- **Norm (L2):** vector ki length = `√(v·v)`.
- **Unit vector / normalization:** `v / ||v||`, length 1.
- **Cosine similarity:** `(a·b)/(||a||·||b||)`, sirf angle; range -1 to 1.
- **Embedding:** text/image ka vector jahan similar meaning = paas-paas vectors.
- **Matrix multiplication:** `C[i][j] = row_i(A) · col_j(B)`; bahut saare dot products ek saath.
- **Transpose:** rows ↔ columns, `(m,n)` → `(n,m)`.
- **Neural layer:** `y = activation(W @ x + b)`; W = weights, b = bias.

**Formulas cheat-sheet:**

| Cheez | Formula | Tiny example |
|---|---|---|
| Add | `[a1+b1, a2+b2]` | `[1,2]+[3,4]=[4,6]` |
| Scale | `[k·a1, k·a2]` | `2·[1,2]=[2,4]` |
| Dot | `Σ ai·bi` | `[1,2,3]·[4,5,6]=32` |
| Norm | `√Σ ai²` | `||[3,4]||=5` |
| Cosine | `a·b / (||a|| ||b||)` | `cos([1,2,3],[2,4,6])=1` |
| Matmul shape | `(m,k)@(k,n)=(m,n)` | `(3,2)@(2,1)=(3,1)` |
| Layer | `W(out,in) @ x(in,) + b(out,)` | `(2,3)@(3,)+(2,)=(2,)` |
| Batch layer | `X(batch,in) @ W.T(in,out) + b` | `(4,3)@(3,2)=(4,2)` |

**NumPy quick reference:**

| Kaam | Code |
|---|---|
| Array banana | `np.array([1, 2, 3])` |
| Shape | `a.shape` |
| Element-wise guna | `a * b` |
| Dot / matmul | `a @ b`, `np.dot(a, b)` |
| Length | `np.linalg.norm(a)` |
| Transpose | `A.T` |
| ReLU | `np.maximum(0, z)` |

**Cosine values ka matlab:** `1` same direction · `0` unrelated (90°) · `-1` ulta.

**⚠️ Common galtiyan:**
- NumPy me `a * b` ko dot product samajhna (wo element-wise hai; dot = `@`).
- Alag dimension ke vectors ka dot (pure Python `zip` chupchaap kaat deta hai).
- Matmul me order badal dena (`A @ B` ≠ `B @ A`).
- Shape error hatane ke liye bina soche `.T` laga dena.
- Zero vector pe cosine (divide by zero).
- "Cosine distance" aur "cosine similarity" mix karna (distance = 1 - similarity).
- Real embedding ke har dimension ka human meaning dhundhna (toy examples me hota hai, real me nahi).

**🔑 Yaad rakhne wali 5 baatein:**
1. Vector = features ki list = ek teer (direction + length).
2. Dot product = weighted score = "kitna milte hain".
3. Cosine similarity = size ignore, sirf direction; embeddings/RAG search ka core.
4. Shape rule: `(m,k)@(k,n)=(m,n)`; andar wale same, result bahar wale.
5. Neural network layer = `W @ x + b` + activation; LLM = arabon aise weights.

---

## 🧠 Quiz Time

**Q1.** `[2, 3] · [4, -1]` kya hai?
<details><summary>Answer dekho 👀</summary>

`2×4 + 3×(-1) = 8 - 3 = 5`.
</details>

**Q2.** `[3, 4]` aur `[30, 40]` ki cosine similarity kya hogi, aur dot product se ye kaise alag hai?
<details><summary>Answer dekho 👀</summary>

Cosine = `1` (same direction). Dot product = `90 + 160 = 250`, jo lengths ki wajah se bada hai. Cosine length ignore karta hai.
</details>

**Q3.** Output kya hoga?
```python
import numpy as np
a = np.array([1, 2]); b = np.array([3, 4])
print(a * b, a @ b)
```
<details><summary>Answer dekho 👀</summary>

`[3 8] 11`. `*` element-wise, `@` dot product.
</details>

**Q4.** `A.shape = (5, 3)`, `B.shape = (3, 7)`. `A @ B` aur `B @ A` ke shapes?
<details><summary>Answer dekho 👀</summary>

`A @ B` = `(5, 7)`. `B @ A` error deta hai: `(3,7) @ (5,3)` me andar wale 7 ≠ 5.
</details>

**Q5.** Ek layer me 10 inputs aur 4 neurons hain. `W` aur `b` ki shapes kya hongi, aur total kitne parameters?
<details><summary>Answer dekho 👀</summary>

`W` = `(4, 10)`, `b` = `(4,)`. Parameters = 40 + 4 = **44**.
</details>

**Q6.** 🐛 Bug dhundho: semantic search me ek document jisme har feature bahut bada hai (jaise `[50, 50, 50]`) har query ke liye top pe aa raha hai. Kya galat hai?
<details><summary>Answer dekho 👀</summary>

Ranking plain dot product se ho rahi hai, jo vector ki length se badhta hai. Cosine similarity use karo (ya vectors pehle normalize karo).
</details>

**Q7.** Do vectors ki cosine similarity 0 hai. Iska matlab?
<details><summary>Answer dekho 👀</summary>

Wo perpendicular (90°) hain: ek doosre se koi "similarity" nahi. (Matlab ulte nahi; ulta = -1.)
</details>

---

## 👾 Boss Fight: 🎬 Movie Taste Matcher

**Mission:** Ek CLI app banao jo tumhari movie taste ko vector bana ke (a) tumhare sabse milte-julte "taste twin" dost, aur (b) tumhare liye top movies recommend kare, **cosine similarity** se.

**Steps:**
1. `projects/movie-matcher/` folder, `movie_matcher.py` + `data.json`.
2. Genres fix karo (jaise `["action", "comedy", "romance", "thriller", "drama"]`).
3. `data.json` me kam se kam 6 dost (har genre ki 0-5 rating) aur 12 movies (har genre ka 0-5 "kitna hai" score). Chapter 5 wala `json.load` use karo.
4. User se har genre ki rating `input()` se lo (validation: 0-5 ke bahar ho to dobara poocho).
5. Pure Python `dot`, `norm`, `cosine` functions (zero vector safe). Ranking `sorted(key=...)` se.
6. Output: top 3 taste twins + top 5 movies with scores, sundar formatting me.
7. NumPy version bhi likho: saari movies ko ek matrix `M (12, 5)` me rakho aur **ek hi line** me saari similarities nikalo: `M @ me / (np.linalg.norm(M, axis=1) * np.linalg.norm(me))`. Dono versions ka answer same aana chahiye (`assert`).

**Starter (chala ke dekha hua):**

```python
# movie_matcher.py - starter skeleton
import math

GENRES = ["action", "comedy", "romance", "thriller", "drama"]

# Har dost ki rating (0-5) har genre ke liye
friends = {
    "Aarav": [5, 3, 1, 4, 2],
    "Priya": [1, 4, 5, 2, 4],
    "Rohan": [4, 2, 0, 5, 3],
    "Sneha": [2, 5, 4, 1, 3],
}

movies = {
    "Pathaan":            [5, 1, 1, 4, 1],
    "3 Idiots":           [0, 5, 2, 0, 5],
    "DDLJ":               [1, 2, 5, 0, 4],
    "Drishyam":           [2, 0, 0, 5, 4],
    "Hera Pheri":         [1, 5, 0, 1, 2],
}

def dot(a, b): return sum(x * y for x, y in zip(a, b))
def norm(a): return math.sqrt(dot(a, a))
def cosine(a, b):
    na, nb = norm(a), norm(b)
    return 0.0 if na == 0 or nb == 0 else dot(a, b) / (na * nb)

me = [4, 3, 0, 5, 2]   # meri taste

print("👥 Taste twins:")
for name, vec in sorted(friends.items(), key=lambda kv: cosine(me, kv[1]), reverse=True):
    print(f"  {name:6s} {cosine(me, vec):.3f}")

print("🎬 Movies for me:")
for title, vec in sorted(movies.items(), key=lambda kv: cosine(me, kv[1]), reverse=True)[:3]:
    print(f"  {title:10s} {cosine(me, vec):.3f}")
```

**Output:**
```
👥 Taste twins:
  Rohan  0.981
  Aarav  0.973
  Sneha  0.624
  Priya  0.588
🎬 Movies for me:
  Pathaan    0.923
  Drishyam   0.832
  Hera Pheri 0.684
```

**Done ki pehchaan (acceptance criteria):**
- [ ] Data JSON file se load hota hai, code me hardcoded nahi
- [ ] Galat input (text, 7, -1) pe program crash nahi hota
- [ ] Pure Python aur NumPy dono versions same ranking dete hain (`assert` ya test)
- [ ] Zero vector (sab 0 rating) pe crash nahi
- [ ] README me 3-4 line me cosine similarity ka explanation + sample output

**🌶️ Bonus:**
- "Already dekhi hui movies" list lo aur unhe recommendations se hatao.
- **Collaborative idea:** apne top taste twin ki highest-rated movies recommend karo (Netflix/Amazon "people like you also watched" isi family ka idea hai).
- Dot product vs cosine ranking compare karo aur README me likho kab dono ka answer alag aaya aur kyun.

> Project ko `projects/movie-matcher/` me rakho, README likho, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Dot product intuitively kya batata hai? | Do vectors kitne same direction me hain, unki lengths se scaled. Weighted sum bhi yahi hai. |
| Cosine similarity kyun, dot product kyun nahi? | Cosine length/magnitude ka effect hata deta hai, sirf direction (meaning/taste) compare karta hai. Normalized vectors pe dono same. |
| Cosine similarity ki range? | -1 se 1. (Kai embedding models me practically values mostly positive aati hain, model pe depend.) |
| Embeddings kya hain, RAG me kaise use hote hain? | Text ke dense vectors jahan similar meaning paas-paas. Query embedding ko document chunk embeddings se compare karke top-k chunks LLM ko context me dete hain. |
| Matrix multiplication ka shape rule? | `(m,k)@(k,n)=(m,n)`; inner dimensions match hone chahiye. Non-commutative. |
| Neural network layer mathematically kya hai? | `activation(W @ x + b)`. W ki har row ek neuron ka weight vector, har output ek dot product + bias. |
| Ek Dense layer (input 768, output 3072) me kitne parameters? | `768 × 3072 + 3072 = 2,362,368`. |

---

## 🌍 Real Duniya me

- **Semantic search / RAG (GenAI ka #1 enterprise use case):** GCCs me internal policies, HR docs, runbooks ko chunks me tod ke embeddings banate hain, vector DB (pgvector, FAISS, Pinecone, Qdrant...) me rakhte hain. Query aayi → embedding → cosine/dot top-k → LLM ko context. Architecture: `Docs → chunk → embed → vector DB` aur `Query → embed → similarity search → LLM → answer`.
- **Recommendations:** Netflix, Spotify, Flipkart "similar products": user aur item vectors ke dot products.
- **Duplicate detection:** Support tickets ya FAQ me "ye sawal pehle poocha gaya hai?" ke liye embeddings ki cosine similarity > threshold.
- **Deep learning:** Har model (image, speech, LLM) andar se matrix multiplications ka pahad hai; isliye GPUs/TPUs.

---

## 📚 Free Resources

- **3Blue1Brown, "Essence of Linear Algebra"** (YouTube playlist): vectors, matrices, dot product ka visual intuition. Pehle 4 videos zaroor dekho.
- **Khan Academy, Linear Algebra**: https://www.khanacademy.org/math/linear-algebra
- **NumPy: the absolute basics for beginners**: https://numpy.org/doc/stable/user/absolute_beginners.html
- **Google ML Crash Course** ka "Embeddings" module: https://developers.google.com/machine-learning/crash-course
- **Mathematics for Machine Learning** (Deisenroth, Faisal, Ong) free book: "mml-book" search karein (Chapter 2-3, thoda advanced, baad me)

---

## ✅ Chapter Checklist

- [ ] Vector ko data aur arrow dono tarah samajhta hoon
- [ ] Add, scale, dot product haath se aur code se
- [ ] Norm aur cosine similarity, aur dot vs cosine ka fark
- [ ] Embeddings + semantic search + RAG ka connection samjha sakta hoon
- [ ] Matrix, shape, matmul shape rule, transpose
- [ ] `W @ x + b` aur batch `X @ W.T + b` ke shapes bata sakta hoon
- [ ] NumPy me `*` vs `@` ka fark
- [ ] Boss Fight (Movie Taste Matcher) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  📐 VECTOR VOYAGER  UNLOCKED!  🎉
   +160 XP  ·  Chapter L1-CH12 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH12
git add . && git commit -m "Complete L1-CH12: Vectors aur Matrices" && git push
```

## ⏭️ Agle Chapter me...

Vectors ne bataya "kya milta-julta hai". Lekin LLM agla word kaise chunta hai? Wo **pakka** nahi jaanta, wo **andaza** lagata hai: "is jagah 'chai' aane ka 70% chance, 'coffee' ka 20%..." 🎲 Agle chapter me **probability aur statistics**: dice, cricket ke averages, spam filter ka jaadu, aur ye ki tumhari API ka "p99 latency" kya hota hai!

👉 [L1-CH13: Math 2: Probability aur Statistics](ch13-math-probability-statistics.md)

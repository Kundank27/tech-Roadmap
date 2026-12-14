# 🔢 L2-CH01: NumPy

> ⏱️ **Time:** 3 din (2 ghante/din) · 🏅 **Badge:** 🔢 Array Ace · ⭐ **XP:** 3 × 20 + 100 = 160
> 🎯 **Is chapter ke baad tum kar paoge:** NumPy arrays se lakhon numbers ko bina loop ke process karna, aur hazaron vectors me se "sabse milta-julta" vector dhoondhna (semantic search ka engine!).
> 📌 **Pehle ye aana chahiye:** [L1-CH12: Math 1: Vectors aur Matrices](../01-level-1-foundation/ch12-math-vectors-matrices.md) · [L1-CH16: Machine Learning ka Intro](../01-level-1-foundation/ch16-machine-learning-intro.md) · [L1-CH18: Level 1 Boss Checkpoint](../01-level-1-foundation/ch18-level-1-boss-checkpoint.md)

---

## 🎬 Kahani: Ek-ek plate dhone wala vs Dishwasher

Shaadi ka function hai. 🎉 1000 plates dhoni hain.

**Ramu kaka** ek-ek plate uthate hain, sabun lagate hain, dhote hain, rakhte hain. 1000 baar. Python ka `for` loop bilkul Ramu kaka hai: mehnati, honest, lekin **slow**. 🐢

Phir aati hai ek **industrial dishwasher**. Saari 1000 plates ek rack me daalo, ek button dabao, sab ek saath dhul gayi. ⚡ Ye hai **NumPy**.

Aur yahi baat AI me sabse important hai. Ek LLM ke andar **arbon (billions)** numbers hote hain. Ek image = lakhon pixels. Ek sentence ka embedding = 384 ya 1536 numbers. Inhe ek-ek karke loop me process karoge to chai thandi ho jayegi, model train nahi hoga. ☕❄️

Pandas, scikit-learn, PyTorch, OpenCV: **sab NumPy ki neev (foundation) pe khade hain**. Is chapter me hum yahi dishwasher chalana seekhenge, aur end me ek mini "semantic search" bhi banayenge. 🔍

---

## 📅 Day 1: ndarray, shape, dtype aur Indexing

### 📖 Samjho

**NumPy kya hai?** NumPy (Numerical Python) ek library hai jo ek special data structure deti hai: **`ndarray`** (n-dimensional array). Ye Python `list` jaisa dikhta hai, lekin andar se bilkul alag hai.

| Python `list` | NumPy `ndarray` |
|---|---|
| Har item alag jagah memory me, har item ka apna type | Saare items **ek hi type** ke, memory me **lagatar (contiguous)** |
| Loop Python me chalta hai (slow) | Loop andar **C language** me chalta hai (super fast) |
| `[1,2] * 2` = `[1, 2, 1, 2]` (repeat) | `np.array([1,2]) * 2` = `[2, 4]` (maths!) |
| Mixed types: `[1, "a", 2.5]` chalega | Ek type: sab int, ya sab float |

**Vectorization** = poore array pe ek saath operation lagana, bina Python loop ke. Isse code chhota bhi hota hai aur 10x-100x fast bhi. Ye is chapter ka sabse bada mantra hai: **"Loop likhne se pehle socho, kya NumPy ye ek line me kar sakta hai?"** 🧘

**Array ki 4 important properties:**

| Property | Matlab | Example (`[[1,2,3],[4,5,6]]`) |
|---|---|---|
| `.shape` | Har dimension me kitne items (tuple) | `(2, 3)` → 2 rows, 3 columns |
| `.ndim` | Kitne dimensions | `2` |
| `.dtype` | Items ka data type | `int64` |
| `.size` | Total items | `6` |

Dimensions ko aise socho:
- **1D** = ek line me log (ek row) → `(5,)`. Dhyan do: `(5,)` me comma hai, kyunki shape hamesha **tuple** hota hai.
- **2D** = class ka seating chart (rows × columns) → `(4, 3)`. Excel sheet jaisa.
- **3D** = poore school ki saari classes ke seating charts → `(10, 4, 3)`. Ya ek colour image: `(height, width, 3)` jahan 3 = Red, Green, Blue.

**dtype kyun matter karta hai?** `int64` ek number ke liye 8 bytes leta hai, `float32` 4 bytes, `uint8` sirf 1 byte (0 se 255). Images `uint8` me hoti hain, deep learning me `float32` sabse common hai. Agar tum `[1, 2.5, 3]` do to NumPy sab ko `float64` bana dega (sabse "bada" type jisme sab fit ho jaye). Isko **upcasting** kehte hain.

**Indexing aur slicing** list jaisi hi hai (0 se counting, `-1` = aakhri, `start:stop:step`), bas 2D me comma se row aur column dono do: `M[row, col]`.

**Boolean mask (sabse powerful trick):** `scores >= 60` ek **True/False ka array** deta hai. Ise wapas array ke andar daalo, `scores[mask]`, to sirf True wale items milte hain. Ye SQL ke `WHERE` jaisa hai, lekin ek line me. 🎯

⚠️ **Do important edge cases:**
1. Multiple conditions me `and`/`or` nahi chalte. `&` (and), `|` (or), `~` (not) use karo, aur har condition ko **bracket** me rakho: `(a > 5) & (a < 10)`.
2. **Slicing ek "view" deta hai, copy nahi.** Matlab `v = arr[2:5]` karke `v[0] = 0` kiya to original `arr` bhi badal jayega! Alag copy chahiye to `.copy()` lagao. (Boolean mask se jo milta hai wo copy hota hai.)

### 💻 Code karo

Pehle setup (apne project ke venv me):

```bash
pip install numpy
```

**Speed demo: Ramu kaka vs Dishwasher** 🏁

```python
import numpy as np
import time

n = 1_000_000
lst = list(range(n))

t = time.perf_counter()
squares_list = [x * x for x in lst]       # Ramu kaka 🐢
t_loop = time.perf_counter() - t

arr = np.arange(n)
t = time.perf_counter()
squares_arr = arr * arr                    # Dishwasher ⚡
t_np = time.perf_counter() - t

print(f"Loop: {t_loop:.4f}s | NumPy: {t_np:.4f}s | {t_loop / t_np:.0f}x fast")
```

**Output (tumhare machine pe numbers alag honge):**
```
Loop: 0.1181s | NumPy: 0.0048s | 24x fast
```

**Array banana aur properties:**

```python
import numpy as np

marks = np.array([78, 92, 65, 88, 71])
print(marks, type(marks))
print(marks.shape, marks.ndim, marks.dtype, marks.size)
print(marks + 5)        # sabko 5 grace marks 🎁
print(marks * 1.1)      # sabko 10% boost

m2 = np.array([[78, 92, 65],
               [88, 71, 95]])
print(m2.shape, m2.ndim)

# Ready-made banane ke tareeke
print(np.zeros((2, 3)))
print(np.ones(3, dtype=int))
print(np.arange(0, 10, 2))      # range jaisa
print(np.linspace(0, 1, 5))     # 0 se 1 tak 5 barabar hisse
print(np.array([1, 2.5, 3]).dtype)                 # upcasting
print(np.array([1, 2, 3]).astype(np.float32).dtype)  # type badlo
```

**Output:**
```
[78 92 65 88 71] <class 'numpy.ndarray'>
(5,) 1 int64 5
[83 97 70 93 76]
[ 85.8 101.2  71.5  96.8  78.1]
(2, 3) 2
[[0. 0. 0.]
 [0. 0. 0.]]
[1 1 1]
[0 2 4 6 8]
[0.   0.25 0.5  0.75 1.  ]
float64
float32
```

> Note: purane NumPy (2.0 se pehle) me Windows pe default `int32` dikh sakta tha. NumPy 2.x me `int64` aata hai.

**Indexing, slicing aur boolean masks:**

```python
scores = np.array([45, 82, 91, 33, 67, 99, 58])
print(scores[0], scores[-1], scores[2:5], scores[::2])

mask = scores >= 60
print(mask)
print(scores[mask])                              # sirf pass wale
print(scores[(scores >= 60) & (scores < 90)])    # 60 se 89 wale
print((scores < 40).sum())                       # kitne fail? True = 1

s2 = scores.copy()
s2[s2 < 40] = 40                                 # sabko minimum 40 do
print(s2)
print(np.where(scores >= 60, "Pass", "Fail"))    # if-else poore array pe

M = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])
print(M[1, 2], M[0], M[:, 1], M[0:2, 1:3])

v = scores[2:5]   # ye VIEW hai!
v[0] = 0
print(scores)     # original bhi badal gaya 😱
```

**Output:**
```
45 58 [91 33 67] [45 91 67 58]
[False  True  True False  True  True False]
[82 91 67 99]
[82 67]
1
[45 82 91 40 67 99 58]
['Fail' 'Pass' 'Pass' 'Fail' 'Pass' 'Pass' 'Fail']
6 [1 2 3] [2 5 8] [[2 3]
 [5 6]]
[45 82  0 33 67 99 58]
```

### 🐛 Bug dhundho

```python
toppers = scores[scores > 60 and scores < 90]
```

`ValueError: The truth value of an array with more than one element is ambiguous.` Kyun? `and` ek single True/False maangta hai, lekin yahan poora array hai. Fix: `scores[(scores > 60) & (scores < 90)]` ✅

### 🧪 Khud karo (Mission)

- [ ] 10 doston ki heights (cm) ka array banao. Shape, dtype, sabse lamba (`.max()`) aur average (`.mean()`) print karo.
- [ ] Boolean mask se 170 cm se lambe doston ki heights nikalo, aur count karo kitne hain.
- [ ] `np.arange(1, 21)` se 1-20 banao. Sirf even numbers nikalo (mask + `%`), phir unka square.
- [ ] 🌶️ List vs NumPy speed test khud likho: 50 lakh numbers ka **sum** (`sum(lst)` vs `arr.sum()`). Kitna fark aaya?

> 💡 **Pro tip:** Jab bhi koi array mile, sabse pehle `print(x.shape, x.dtype)` karo. Deep learning me 80% bugs **shape mismatch** ke hote hain. Ye habit tumhe ghanton ki debugging se bachayegi.

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH01 1 "ndarray, shape, dtype, indexing, masks"` 🔥

---

## 📅 Day 2: Broadcasting, Axis aur Reshape

### 📖 Samjho

**Broadcasting** = alag shape ke arrays ke beech maths, NumPy chhote array ko apne aap "faila" (stretch) deta hai.

Analogy: teacher ne kaha "har student ko **har subject** me alag grace marks: Maths +5, Science +0, English +10". Marks table `(4 students, 3 subjects)` hai aur grace `(3,)`. NumPy grace wali row ko 4 baar copy hua *maan leta hai* (asal me copy nahi karta, isliye memory bachti hai) aur jod deta hai.

**Broadcasting ka rule** (right se compare karo, dimension by dimension):
1. Dono dimensions **barabar** hain → OK
2. Ya unme se ek **1** hai → OK (wo stretch ho jayega)
3. Ya ek array me wo dimension hai hi nahi → aage 1 maan lo
4. Warna → `ValueError: operands could not be broadcast together`

| Shape A | Shape B | Result | Kyun |
|---|---|---|---|
| `(4, 3)` | `(3,)` | `(4, 3)` | B ko `(1,3)` maana, phir stretch |
| `(3, 1)` | `(1, 3)` | `(3, 3)` | Dono stretch (outer jaisa) |
| `(2, 3)` | `(2,)` | ❌ Error | Last dim: 3 vs 2 |
| `(2, 3)` | scalar `5` | `(2, 3)` | Scalar har jagah fit |

**Axis** = kis direction me calculation karni hai. Ye sabse confusing topic hai, isliye ek trick yaad rakho:

> 🔑 **`axis=0` = rows ko "collapse" karo (upar se neeche chalo) → har column ka answer.**
> **`axis=1` = columns ko collapse karo (left se right chalo) → har row ka answer.**

Marks table me (rows = students, columns = subjects):
- `marks.mean(axis=0)` → har **subject** ka class average
- `marks.mean(axis=1)` → har **student** ka average
- `marks.mean()` (bina axis) → poori table ka ek average

**Common aggregations:** `sum`, `mean`, `std` (spread), `min`, `max`, `argmax` (max ki **position**, value nahi), `argmin`, `cumsum`.

**Standardization (z-score)** = `(x - mean) / std`. Har column ko "average 0, spread 1" pe le aana. ML me bahut common hai (next chapters me `StandardScaler` yahi karta hai). Broadcasting ki wajah se ye ek line ka kaam hai!

**Reshape** = same data, naya shape. 12 laddoo ko `3 × 4` dibbe me rakho ya `2 × 6` me, laddoo wahi hain. 🍬
- Total items same hone chahiye: 12 items ko `(5, 3)` nahi bana sakte.
- `-1` matlab "NumPy, tum khud calculate kar lo": `x.reshape(2, -1)` → `(2, 6)`.
- `.T` = transpose (rows ↔ columns). `.flatten()` = sab kuch ek line me (copy). `.ravel()` bhi same, lekin ho sake to view deta hai.
- `x.reshape(-1, 1)` = 1D ko **column** bana do. scikit-learn ko single feature dete waqt ye bahut lagta hai.

### 💻 Code karo

```python
import numpy as np

#               Maths Sci  Eng
marks = np.array([[78, 92, 65],    # Aarav
                  [88, 71, 95],    # Priya
                  [55, 60, 70],    # Rohan
                  [90, 85, 80]])   # Sneha

print(marks + np.array([5, 0, 10]))   # broadcasting grace marks

print(marks.sum(axis=0))    # har subject ka total
print(marks.sum(axis=1))    # har student ka total
print(marks.mean(axis=0))   # subject averages
print(marks.max(axis=1))    # har student ka best score
print(marks.argmax(axis=0)) # har subject ka topper KAUN (index)
print(marks.mean())         # overall average

# z-score: ek line me poori table standardize
z = (marks - marks.mean(axis=0)) / marks.std(axis=0)
print(z.round(2))
```

**Output:**
```
[[ 83  92  75]
 [ 93  71 105]
 [ 60  60  80]
 [ 95  85  90]]
[311 308 310]
[235 254 185 255]
[77.75 77.   77.5 ]
[92 95 70 90]
[3 0 1]
77.41666666666667
[[ 0.02  1.21 -1.09]
 [ 0.74 -0.48  1.53]
 [-1.64 -1.37 -0.65]
 [ 0.88  0.65  0.22]]
```

`argmax(axis=0)` = `[3 0 1]` matlab Maths topper Sneha (index 3), Science topper Aarav (0), English topper Priya (1). 🏆

**Reshape aur broadcasting magic:**

```python
x = np.arange(12)
print(x.reshape(3, 4))
print(x.reshape(2, -1).shape, x.reshape(3, 4).T.shape, x.reshape(3, 4).flatten()[:5])

col = np.array([1, 2, 3]).reshape(-1, 1)   # (3,1)
row = np.array([10, 20, 30])                # (3,)
print(col + row)                            # (3,3) table ban gayi!

try:
    np.ones((2, 3)) + np.ones(2)
except ValueError as e:
    print("ValueError:", e)
```

**Output:**
```
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
(2, 6) (4, 3) [0 1 2 3 4]
[[11 21 31]
 [12 22 32]
 [13 23 33]]
ValueError: operands could not be broadcast together with shapes (2,3) (2,) 
```

### 🧪 Khud karo (Mission)

- [ ] Ek `(5, 4)` marks table banao (5 students, 4 subjects). Har student ka percentage (`axis=1` mean) aur har subject ka topper index (`argmax(axis=0)`) nikalo.
- [ ] Har subject se uska average minus karo (broadcasting). Positive value = average se upar. Kaun student sab subjects me average se upar hai? (Hint: `(diff > 0).all(axis=1)`)
- [ ] `np.arange(1, 11).reshape(-1, 1) * np.arange(1, 11)` chalao. Kya bana? (Pahada table! 📏)
- [ ] 🌶️ `(3, 4)` aur `(4,)` add ho sakte hain, lekin `(3, 4)` aur `(3,)` kyun nahi? `(3,)` ko kaise reshape karoge ki add ho jaye?

> 💡 **Fun fact:** Transformer model me "batch × sequence × embedding" jaise 3D aur 4D arrays hote hain, aur attention ka poora maths broadcasting + matrix multiply hai. Aaj ka chapter seedha L2-CH10 me kaam aayega. 👀

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH01 2 "broadcasting, axis, reshape"` 🔥

---

## 📅 Day 3: Random, Matrix Multiply aur Vectorized Cosine Similarity

### 📖 Samjho

**Random numbers** ML me har jagah hain: weights ko random shuru karna, data shuffle karna, train/test split. Modern NumPy ka tareeka hai **Generator**:

```python
rng = np.random.default_rng(42)   # 42 = seed
```

**Seed** = random ka "starting point". Same seed → same random numbers, har baar. Isse experiments **reproducible** bante hain (tumhara result aur tumhare teammate ka result same). Purana style `np.random.seed()` + `np.random.rand()` bhi tutorials me dikhega, wo bhi chalta hai, lekin naye code me `default_rng` recommended hai.

| Function | Kya deta hai |
|---|---|
| `rng.integers(1, 7, size=5)` | 1 se 6 tak integers (7 exclude), jaise dice 🎲 |
| `rng.random(3)` | 0 se 1 ke beech floats (uniform) |
| `rng.normal(70, 10, size=4)` | Bell curve: mean 70, std 10 |
| `rng.choice(arr, size=3)` | Array me se random items |
| `rng.permutation(arr)` | Shuffled copy |

**Element-wise `*` vs Matrix multiply `@`** (ye galti sab karte hain!):
- `A * B` = same position wale numbers ka guna (shapes same/broadcastable).
- `A @ B` = **matrix multiplication**: A ki row × B ka column, phir jodo (dot product). Rule: `(m, n) @ (n, p) → (m, p)`. Beech wale `n` match hone chahiye.

**Dot product recap (L1-CH12 se):** `[1,2,3]·[4,5,6] = 1×4 + 2×5 + 3×6 = 32`. Matlab "dono vectors kitna ek hi direction me hain" ka score.

ML me `X @ w` sabse common line hai: X = data (har row ek example), w = weights. Ek hi line me saare examples ka prediction! Linear regression, neural network layer, attention: sab yahi hai.

**Cosine similarity** = do vectors ke beech ke angle ka cosine:

`cos(a, b) = (a · b) / (‖a‖ × ‖b‖)`

- `‖a‖` = vector ki length (norm) = `np.linalg.norm(a)`
- Answer −1 se 1 ke beech: **1** = same direction (bahut similar), **0** = koi rishta nahi, **−1** = ulta.
- Length se farak nahi padta, sirf **direction** matter karti hai. Isliye chhota aur lamba document dono compare ho sakte hain.

**Semantic search preview:** AI me har sentence ko ek vector (**embedding**) me badla jaata hai (L2-CH09 aur L2-CH14 me detail). "Query se sabse milta-julta document dhundho" = query vector ka sab document vectors se cosine similarity nikalo, top-k lo. Agar 1 lakh documents hain to loop nahi, **ek matrix multiply**:
1. Har document vector ko uski length se divide karo (normalize, length = 1).
2. Query ko bhi normalize karo.
3. `M_norm @ q_norm` → saare cosine scores ek saath!
4. `np.argsort(scores)[::-1][:k]` → top-k indices.

`keepdims=True` kyun? `np.linalg.norm(M, axis=1)` shape `(5,)` deta hai; `(5, 4) / (5,)` broadcast nahi hoga. `keepdims=True` se shape `(5, 1)` rehta hai aur har row apni length se divide hoti hai. ✅

### 💻 Code karo

**Random aur matmul:**

```python
import numpy as np

rng = np.random.default_rng(42)
print(rng.integers(1, 7, size=5))
print(rng.random(3).round(3))
print(rng.normal(70, 10, size=4).round(1))
print(rng.choice(["chai", "coffee", "lassi"], size=3))

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print(A * B)      # element-wise
print(A @ B)      # matrix multiply
print(np.dot([1, 2, 3], [4, 5, 6]))

X = np.array([[2, 1], [1, 3], [0, 5]])   # 3 examples, 2 features
w = np.array([0.5, 2.0])                 # weights
print(X @ w)                             # 3 predictions ek line me
```

**Output:**
```
[1 5 4 3 3]
[0.697 0.094 0.976]
[71.3 66.8 69.8 61.5]
['lassi' 'coffee' 'coffee']
[[ 5 12]
 [21 32]]
[[19 22]
 [43 50]]
32
[ 3.   6.5 10. ]
```

**Mini semantic search 🔍** (abhi embeddings haath se bana rahe hain; L2-CH14 me asli model se banenge):

```python
import numpy as np

docs = ["cricket match", "IPL final", "biryani recipe", "paneer tikka", "stock market"]
#            sports cricket khana masala paisa
E = np.array([[0.9, 0.9, 0.0, 0.0, 0.1],
              [0.8, 0.9, 0.1, 0.0, 0.4],
              [0.0, 0.0, 0.9, 0.8, 0.1],
              [0.0, 0.0, 0.8, 0.9, 0.1],
              [0.1, 0.0, 0.0, 0.0, 0.9]])
query = np.array([0.7, 0.9, 0.0, 0.1, 0.0])   # "Dhoni ka last over" 🏏

def cosine_all(q, M):
    q_norm = q / np.linalg.norm(q)
    M_norm = M / np.linalg.norm(M, axis=1, keepdims=True)
    return M_norm @ q_norm          # saare scores ek saath

sims = cosine_all(query, E)
print(sims.round(3))
top = np.argsort(sims)[::-1][:3]    # bade se chhota, top 3
for i in top:
    print(f"{docs[i]:15s} {sims[i]:.3f}")
```

**Output:**
```
[0.985 0.94  0.058 0.065 0.068]
cricket match   0.985
IPL final       0.940
stock market    0.068
```

Cricket query ke liye cricket wale documents top pe! 🎯 Ab scale test: 1 lakh documents, 384 dimensions (jitne `all-MiniLM-L6-v2` model dete hain):

```python
rng = np.random.default_rng(0)
big = rng.normal(size=(100_000, 384)).astype(np.float32)
q = rng.normal(size=384).astype(np.float32)
scores = cosine_all(q, big)
print(scores.shape)                          # (100000,)
top5 = np.argpartition(scores, -5)[-5:]      # sort se fast top-k (order guaranteed nahi)
```

Ye normal laptop pe lagbhag ek second ke andar ho jata hai. Python loop se karte to kaafi zyada time lagta. Vector databases (L3-CH02) isi idea ko crores vectors tak le jaate hain.

### 🧪 Khud karo (Mission)

- [ ] `rng = np.random.default_rng(7)` se 1000 dice rolls karo. Har number (1-6) kitni baar aaya? (Hint: `np.unique(rolls, return_counts=True)`)
- [ ] `(3, 2) @ (2, 4)` ka result shape pehle dimaag me batao, phir code se check karo. `(3, 2) @ (3, 2)` kyun error dega?
- [ ] Mini search me ek naya document "chicken curry" `[0, 0, 0.9, 0.9, 0.2]` add karo aur query "spicy khana" `[0, 0, 0.7, 0.9, 0]` se search karo.
- [ ] 🌶️ Cosine similarity ka pure-Python loop version likho, 1 lakh × 384 pe dono ka time compare karo.

> 💡 **Pro tip:** Production me embeddings ko **pehle se normalize** karke store karte hain. Phir cosine similarity = sirf dot product (`M @ q`), aur bhi fast. Kai vector databases me "dot product" metric isi liye hota hai.

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH01 3 "random, matmul, cosine similarity search"` 🔥

---

## 📝 Complete Revision Notes

### Core concepts

- **NumPy:** Python ki numerical computing library. Iska `ndarray` same-type numbers ko lagatar memory me rakhta hai aur operations C me chalata hai.
- **ndarray:** n-dimensional array. 1D = vector, 2D = matrix/table, 3D+ = tensor (jaise colour image `(H, W, 3)`).
- **Vectorization:** poore array pe ek saath operation, bina Python loop. Fast + chhota code.
- **shape / ndim / dtype / size:** dimensions ka tuple / kitne dimensions / item ka type / total items.
- **Upcasting:** mixed types me NumPy sabse bada common type chunta hai (`[1, 2.5]` → `float64`).
- **View vs Copy:** slicing view deta hai (original se juda hua); boolean/fancy indexing aur `.copy()` naya copy dete hain.
- **Boolean mask:** condition se bana True/False array; `arr[mask]` se filter.
- **Broadcasting:** chhote array ko bade ke shape me "stretch" maan ke operation. Rule: right se compare, dims barabar ya 1 hone chahiye.
- **Axis:** `axis=0` = neeche ki taraf collapse (per column answer), `axis=1` = side me collapse (per row answer).
- **Reshape:** same data, naya shape; total items same. `-1` = auto calculate.
- **Seed / Generator:** `np.random.default_rng(seed)` se reproducible random numbers.
- **Matrix multiply (`@`):** `(m,n) @ (n,p) → (m,p)`. `*` sirf element-wise hai.
- **Cosine similarity:** `a·b / (‖a‖‖b‖)`, range −1 se 1. Direction ki similarity, length ignore.

### Syntax cheat-sheet

| Kaam | Code |
|---|---|
| Array banao | `np.array([1,2,3])`, `np.zeros((2,3))`, `np.ones(3)`, `np.arange(0,10,2)`, `np.linspace(0,1,5)` |
| Type badlo | `arr.astype(np.float32)` |
| Indexing 2D | `M[r, c]`, `M[r]` (row), `M[:, c]` (column), `M[0:2, 1:3]` |
| Filter | `arr[arr > 5]`, `arr[(arr > 5) & (arr < 9)]`, `~mask` |
| If-else | `np.where(cond, val_true, val_false)` |
| Aggregations | `sum, mean, std, min, max, argmax, argmin, cumsum` + `axis=` |
| Count True | `(arr > 5).sum()`; any/all: `mask.any()`, `mask.all(axis=1)` |
| Reshape | `x.reshape(3, 4)`, `x.reshape(-1, 1)`, `x.T`, `x.flatten()` |
| Random | `rng = np.random.default_rng(42)`; `rng.integers`, `rng.random`, `rng.normal`, `rng.choice`, `rng.permutation` |
| Matmul / dot | `A @ B`, `np.dot(a, b)` |
| Vector length | `np.linalg.norm(v)`; per row: `np.linalg.norm(M, axis=1, keepdims=True)` |
| Sort / top-k | `np.sort`, `np.argsort(x)[::-1][:k]`, `np.argpartition(x, -k)[-k:]` |
| Unique count | `np.unique(x, return_counts=True)` |

### Formulas

- z-score: `z = (x - mean) / std`
- Dot product: `a·b = Σ aᵢ bᵢ`
- Norm: `‖a‖ = √(Σ aᵢ²)`
- Cosine: `cos = a·b / (‖a‖ ‖b‖)`
- Batch cosine search: `normalize(M) @ normalize(q)` → top-k with `argsort`

### ⚠️ Common galtiyan

1. Mask me `and`/`or` likhna → `&`/`|` use karo + har condition bracket me.
2. Slice ko modify karke sochna ki original safe hai → view hai, `.copy()` karo.
3. `*` ko matrix multiply samajhna → matrix ke liye `@`.
4. `axis=0` ko "rows ka answer" samajhna → ulta hai, axis=0 se **har column** ka answer milta hai.
5. `uint8` me overflow: `np.array([250], dtype=np.uint8) + 10` → `[4]` (wrap around!). Image maths se pehle `astype(np.int16)` ya float karo.
6. Row-wise norm me `keepdims=True` bhoolna → broadcasting error ya galat answer.
7. `np.argsort` chhote se bade order deta hai → top-k ke liye `[::-1]` lagao.

### 🔑 Yaad rakhne wali 5 baatein

1. **Loop likhne se pehle socho: vectorize ho sakta hai?**
2. **Har naye array pe `print(x.shape, x.dtype)`.**
3. **axis=0 → column-wise answer, axis=1 → row-wise answer.**
4. **`X @ w` = saare examples ka prediction ek line me; ML ka dil yahi hai.**
5. **Normalize + matmul + argsort = semantic search ka engine.**

---

## 🧠 Quiz Time

**Q1.** Output kya hoga?
```python
a = np.array([[1, 2, 3], [4, 5, 6]])
print(a.shape, a.sum(axis=0), a.sum(axis=1))
```
<details><summary>Answer dekho 👀</summary>

`(2, 3) [5 7 9] [ 6 15]`. `axis=0` har column jodta hai, `axis=1` har row.
</details>

**Q2.** Python list aur NumPy array me `* 2` ka kya fark hai?
<details><summary>Answer dekho 👀</summary>

List repeat hoti hai (`[1,2]*2 = [1,2,1,2]`), NumPy har element ko 2 se guna karta hai (`[2, 4]`).
</details>

**Q3.** `(4, 1)` aur `(3,)` shape ke arrays add karo to result ka shape?
<details><summary>Answer dekho 👀</summary>

`(4, 3)`. `(3,)` → `(1, 3)` maana gaya, phir dono stretch hue.
</details>

**Q4.** 🐛 Bug dhundho:
```python
a = np.arange(10)
b = a[:5]
b[:] = 0
print(a)
```
Learner ko laga `a` same rahega. Kya hua?
<details><summary>Answer dekho 👀</summary>

`[0 0 0 0 0 5 6 7 8 9]`. Slice view hai, original bhi badla. Fix: `b = a[:5].copy()`.
</details>

**Q5.** `np.array([1, 0, 0])` aur `np.array([5, 0, 0])` ki cosine similarity kitni hogi?
<details><summary>Answer dekho 👀</summary>

`1.0`. Dono same direction me hain; cosine length ignore karta hai.
</details>

**Q6.** `x = np.arange(24)`. `x.reshape(2, 3, -1).shape` kya hoga?
<details><summary>Answer dekho 👀</summary>

`(2, 3, 4)`. 24 / (2×3) = 4.
</details>

**Q7.** `(5, 3) @ (5, 3)` kyun error deta hai, aur kaise theek karoge?
<details><summary>Answer dekho 👀</summary>

Andar wale dims (3 aur 5) match nahi. `A @ B.T` karo → `(5, 3) @ (3, 5) = (5, 5)`.
</details>

**Q8.** Experiments reproducible kaise banate ho?
<details><summary>Answer dekho 👀</summary>

Fixed seed: `rng = np.random.default_rng(42)`. Same seed = same random sequence.
</details>

---

## 👾 Boss Fight: "Pixel Painter" 🎨 (Image = Array)

**Mission:** Ek grayscale image ek 2D array hai jisme har number 0 (kaala) se 255 (safed) tak pixel ki brightness hai. Sirf NumPy se image banao, badlo, aur save karo. Koi Photoshop nahi! 😎

**Steps:**
1. `projects/l2-ch01-pixel-painter/painter.py` banao. `pip install matplotlib` (sirf dikhane/save karne ke liye).
2. **Gradient banao:** `img = np.tile(np.linspace(0, 255, 256), (256, 1)).astype(np.uint8)` → shape `(256, 256)`, left kaala, right safed. `print(img.shape, img.dtype, img.min(), img.max())` → `(256, 256) uint8 0 255`.
3. **Negative:** `inv = 255 - img` (broadcasting!).
4. **Square stamp:** beech me `img2[96:160, 96:160] = 255` se safed square.
5. **Circle (boolean mask):** `yy, xx = np.mgrid[0:256, 0:256]`; `mask = (xx - 128)**2 + (yy - 128)**2 < 60**2`; circle ke andar pixels 0 karo.
6. **Brightness +50 bina overflow:** `np.clip(img.astype(np.int16) + 50, 0, 255).astype(np.uint8)`.
7. **Flip aur rotate:** `img[:, ::-1]` (mirror), `img.T` (rotate jaisa).
8. Har stage `plt.imsave("stage_1.png", arr, cmap="gray")` se save karo, aur 2×3 `plt.subplots` grid me ek saath dikhao.
9. Stats print karo: mean brightness, kitne % pixels 128 se zyada bright hain (`(img > 128).mean() * 100`).

**Done ki pehchaan (acceptance criteria):**
- [ ] Kam se kam 6 PNG images bani hain (gradient, negative, square, circle, bright, flipped)
- [ ] Code me ek bhi pixel-by-pixel `for` loop nahi hai (sab vectorized)
- [ ] Brightness wale step me overflow nahi (255 ke paar wale pixels 255 pe ruke)
- [ ] README me har step ka 1-line explanation + images

**🌶️ Bonus:** Ek colour image `(256, 256, 3)` banao jisme Red channel left→right gradient ho aur Blue channel top→bottom. Ya `matplotlib.pyplot.imread` se apni photo load karke usko grayscale banao: `gray = img[..., :3] @ [0.299, 0.587, 0.114]` (matmul se weighted average! PNG me 4th alpha channel ho sakta hai, isliye `:3`).

> Project ko `projects/l2-ch01-pixel-painter/` me rakho, README likho, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| NumPy array list se fast kyun hai? | Same dtype, contiguous memory, aur loops compiled C me (vectorization). Python list me har item ek alag object hai. |
| Broadcasting kya hai? Rule? | Alag shapes pe operation bina copy kiye. Right se compare: dims barabar ho ya ek `1` ho. |
| View vs copy? | Slicing view deta hai (same memory); boolean/fancy indexing aur `.copy()` naya data. View modify = original modify. |
| `axis=0` aur `axis=1`? | `axis=0` rows ke across collapse (har column ka result), `axis=1` columns ke across (har row ka result). |
| `*` vs `@` vs `np.dot`? | `*` element-wise; `@` matrix multiply; `np.dot` 1D pe dot product, 2D pe matmul. |
| Cosine similarity vs Euclidean distance? | Cosine direction compare karta hai (length ignore), text embeddings ke liye common. Euclidean absolute doori. Normalized vectors pe dono ranking same deti hain. |
| Top-k fast kaise nikaloge? | `np.argpartition(scores, -k)[-k:]` O(n), phir sirf un k ko sort karo. Poora `argsort` O(n log n). |

---

## 🌍 Real Duniya me

- **Recommendation / semantic search:** Flipkart, Swiggy jaisi companies me "similar products / dishes" dikhane ke liye item embeddings ka similarity search hota hai. Chhote scale pe exactly aaj wala `normalize → matmul → top-k`; bade scale pe FAISS / vector DB (L3-CH02).
- **Computer vision:** Har image NumPy array hai. OpenCV `cv2.imread` seedha NumPy array return karta hai. Bank cheque scanning, Aadhaar KYC photo checks: preprocessing NumPy se.
- **Deep learning:** PyTorch tensors NumPy jaise hi kaam karte hain (L2-CH06). `torch.from_numpy()` se seedha convert.
- **Finance analytics (GCCs):** Lakhon transactions pe risk scores, moving averages: vectorized NumPy/Pandas.

---

## 📚 Free Resources

- **NumPy official "Absolute Beginners" guide:** https://numpy.org/doc/stable/user/absolute_beginners.html
- **NumPy Broadcasting docs:** https://numpy.org/doc/stable/user/basics.broadcasting.html
- **Python Data Science Handbook (Jake VanderPlas), Chapter 2 "Introduction to NumPy":** https://jakevdp.github.io/PythonDataScienceHandbook/ (free online)
- **3Blue1Brown, "Essence of Linear Algebra"** (YouTube, matrix multiply ki intuition ke liye, search karein)
- **freeCodeCamp NumPy full course** (YouTube, "freeCodeCamp NumPy" search karein)

---

## ✅ Chapter Checklist

- [ ] List vs ndarray ka fark + speed demo khud chalaya
- [ ] `shape`, `ndim`, `dtype`, `size`, `astype`
- [ ] Indexing, slicing, 2D `M[r, c]`, view vs copy
- [ ] Boolean masks with `&`, `|`, `~`, aur `np.where`
- [ ] Broadcasting rules + `reshape(-1, 1)` trick
- [ ] `axis=0` vs `axis=1` aggregations, `argmax`
- [ ] `default_rng(seed)` se random
- [ ] `*` vs `@`, `X @ w`
- [ ] Vectorized cosine similarity + top-k search
- [ ] Boss Fight (Pixel Painter) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🔢 ARRAY ACE  UNLOCKED!  🎉
   +160 XP  ·  Chapter L2-CH01 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH01
git add . && git commit -m "Complete L2-CH01: NumPy" && git push
```

## ⏭️ Agle Chapter me...

NumPy numbers ka dishwasher hai, lekin asli duniya ka data aata hai **tables** me: naam, dates, cities, missing values, sab mix. 📊 Agle chapter me milega **Pandas** 🐼, Excel ka superhero version, aur **Matplotlib** se tum data ki kahani charts me dikhaoge. Ek poori EDA report banayenge, jaise data analyst banate hain!

👉 [L2-CH02: Pandas aur Data Visualization](ch02-pandas-aur-visualization.md)

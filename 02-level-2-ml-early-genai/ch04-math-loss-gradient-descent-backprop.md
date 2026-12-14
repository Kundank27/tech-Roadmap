# ⛰️ L2-CH04: Math 3: Loss Gradient Descent Backprop

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** ⛰️ Gradient Climber · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Loss functions (MSE, MAE, cross-entropy) ko "galti" aur "surprise" ki tarah samajhna, derivative/gradient ka matlab, NumPy me gradient descent khud likhna (learning rate, batch/mini-batch/SGD), aur chain rule se backpropagation ek chhote graph pe haath se karna. Yahi `model.fit()` aur LLM training ke andar ka engine hai.
> 📌 **Pehle ye aana chahiye:** [L2-CH01: NumPy](ch01-numpy.md), [L2-CH03: scikit-learn Workflow](ch03-scikit-learn-workflow.md), [L1-CH13: Probability aur Statistics](../01-level-1-foundation/ch13-math-probability-statistics.md)

---

## 🎬 Kahani: Aankh pe patti, pahaad aur ghar ka raasta 🙈⛰️

Tum trekking pe gaye ho, Himachal ke ek pahaad pe. Achanak ghana kohra aa gaya. Kuch nahi dikh raha. 🌫️ Tumhara camp **neeche ghaati** me hai.

Tum kya karoge? Pairon se zameen mehsoos karoge: "Kis taraf dhalaan neeche ja rahi hai?" Us taraf **ek chhota kadam**. Phir dobara mehsoos karo. Phir kadam. Dheere-dheere tum ghaati tak pahunch jaate ho. 🏕️

- Kadam bahut chhote → raat ho jayegi pahunchte-pahunchte 🐢
- Kadam bahut bade → doosri taraf ki chadhai pe kood jaoge, ulta upar! 🦘

Machine learning me bhi yahi hota hai:
- **Pahaad ki height** = **loss** (model kitna galat hai)
- **Dhalaan** = **gradient** (kis direction me loss badhta hai)
- **Kadam** = parameters (weights) ka update
- **Kadam ka size** = **learning rate**
- **Ye poora tarika** = **Gradient Descent** ⛰️⬇️

L2-CH03 me `model.fit()` ek line thi. Claude jaise LLM ko train karne me bhi, arabon parameters ke saath, yahi chhota sa idea lakhon baar chalta hai. Aur dhalaan nikaalne ka smart tarika hai **backpropagation**. Is chapter me hum yahi seekhenge, darr ke bina, numbers ke saath. 💪

---

## 📅 Day 1: Loss functions: "kitna galat?" ka number 📉

### 📖 Samjho

**Loss function** = ek formula jo batata hai model **kitna galat** hai. Ek number. Chhota = achha. Training ka poora maqsad: **loss ko kam karna.** 🎯

**Regression ke liye (answer number hai):**

| Loss | Formula | Intuition | Khaasiyat |
|---|---|---|---|
| **MSE** (Mean Squared Error) | mean((pred − y)²) | Galti ka square | Badi galti ko **bahut** zyada saza (20 ki galti = 400!) |
| **MAE** (Mean Absolute Error) | mean(\|pred − y\|) | Galti ka size | Outliers se kam pareshaan |

**Classification ke liye: Cross-entropy = "surprise"** 😲

Socho mausam app ne kaha "kal baarish ka 1% chance" aur baarish ho gayi. Tum kitne **surprised** hoge? Bahut! Agar app ne 90% kaha tha, to bilkul surprise nahi.

Surprise ka formula: **−log(p)**, jahan p = **sahi answer ko di gayi probability**.
- p = 1 (pakka sahi) → −log(1) = 0, koi surprise nahi ✅
- p chhota → −log(p) bahut bada → bhaari saza ❌

**Cross-entropy loss** = average surprise. Model ko saza tab milti hai jab wo **galat cheez pe confident** ho. 

**Binary cross-entropy (BCE)** (do classes, jaise late/on-time):
```
BCE = −mean( y·log(p) + (1−y)·log(1−p) )
```
y = 1 hai to sirf `log(p)` bacha; y = 0 hai to sirf `log(1−p)`. Bas "sahi answer ki probability ka −log".

**LLM connection (bahut important!)** 🤖: LLM har position pe **saare tokens pe probability** deta hai (softmax). Training loss = **−log(p[sahi agla token])**, poore text pe average. Isi ko "next-token cross-entropy" kehte hain. Aur **perplexity = e^loss** ≈ "model kitne options me confused hai." Perplexity 1.3 = lagbhag pakka; 50 = bahut confused.

### 💻 Code karo

```python
import numpy as np

y_true = np.array([30, 45, 60, 25])          # asli delivery minutes
y_pred = np.array([32, 40, 61, 45])          # model ka andaza (aakhri wala bahut galat!)

errors = y_pred - y_true
mse = np.mean(errors ** 2)
mae = np.mean(np.abs(errors))
print("Errors:", errors)
print(f"MSE = {mse:.2f}  | RMSE = {np.sqrt(mse):.2f}  | MAE = {mae:.2f}")

# Cross-entropy = "surprise": -log(p) jahan p = sahi answer ko di gayi probability
for p in [0.99, 0.9, 0.5, 0.1, 0.01]:
    print(f"sahi answer ko p={p:<5} diya → surprise (loss) = {-np.log(p):.3f}")
```

**Output:**
```
Errors: [ 2 -5  1 20]
MSE = 107.50  | RMSE = 10.37  | MAE = 7.00
sahi answer ko p=0.99  diya → surprise (loss) = 0.010
sahi answer ko p=0.9   diya → surprise (loss) = 0.105
sahi answer ko p=0.5   diya → surprise (loss) = 0.693
sahi answer ko p=0.1   diya → surprise (loss) = 2.303
sahi answer ko p=0.01  diya → surprise (loss) = 4.605
```

**Dekho:** ek 20-minute wali galti ne MSE ko 107 tak pahuncha diya (400/4 = 100 akele usi se!), jabki MAE sirf 7. MSE badi galtiyon se **nafrat** karta hai. 😤 Aur p = 0.01 pe surprise 4.6, p = 0.99 pe sirf 0.01. Ghamandi galat model ko sabse zyada saza!

Ab BCE aur LLM wala loss:

```python
import numpy as np

# Binary cross-entropy: y = asli label (0/1), p = model ki "1" wali probability
def bce(y, p, eps=1e-12):
    p = np.clip(p, eps, 1 - eps)        # log(0) = -infinity se bachne ke liye
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))

y = np.array([1, 0, 1, 1])
confident_right = np.array([0.95, 0.05, 0.9, 0.85])
unsure = np.array([0.6, 0.4, 0.55, 0.6])
confident_wrong = np.array([0.1, 0.9, 0.2, 0.05])
for name, p in [("confident + sahi", confident_right), ("unsure", unsure), ("confident + galat", confident_wrong)]:
    print(f"{name:<18} BCE = {bce(y, p):.3f}")

# LLM: next token pe softmax probabilities, loss = -log(p[sahi_token])
vocab = ["chai", "coffee", "doodh", "paani"]
logits = np.array([3.0, 1.5, 0.5, -1.0])
probs = np.exp(logits) / np.exp(logits).sum()
print({w: round(float(p), 3) for w, p in zip(vocab, probs)})
loss = -np.log(probs[vocab.index("chai")])
print(f"Sahi token 'chai' → loss = {loss:.3f}, perplexity = {np.exp(loss):.2f}")
```

**Output:**
```
confident + sahi   BCE = 0.093
unsure             BCE = 0.533
confident + galat  BCE = 2.303
{'chai': 0.756, 'coffee': 0.169, 'doodh': 0.062, 'paani': 0.014}
Sahi token 'chai' → loss = 0.280, perplexity = 1.32
```

"Ek cup garam ___" ka sahi jawab "chai" tha, model ne 75.6% diya, loss 0.28. Agar model "paani" ko 75% deta, loss bahut zyada hota. LLM ki poori training isi loss ko trillions of tokens pe kam karna hai. ☕🤖

### 🧪 Khud karo (Mission)

- [ ] `y_pred` me aakhri value 45 ki jagah 26 karo. MSE aur MAE kitne gire? Kaun zyada gira, kyun?
- [ ] `bce` me `np.clip` hata ke `p = [1.0, 0.0, ...]` ke saath ek galat answer try karo. Kya hua? (Hint: `log(0)`)
- [ ] Softmax me logits `[3.0, 1.5, 0.5, -1.0]` ko 2 se divide karo (`logits / 2`). Probabilities zyada "flat" hui ya "sharp"? (Yahi **temperature** hai! L2-CH11 me detail.)
- [ ] 🌶️ 3 classes ke liye cross-entropy likho: `y = [0, 2, 1]` (class index) aur `probs` ek 3×3 matrix. Hint: `-np.log(probs[np.arange(3), y]).mean()`

> 💡 **Fun fact:** Cross-entropy information theory se aaya hai, jo Claude Shannon ne 1948 me banayi thi. Anthropic ke model ka naam "Claude" bhi unhi ke naam pe maana jaata hai! 🎩

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH04 1 "MSE, MAE, cross-entropy, perplexity"` 🔥

---

## 📅 Day 2: Derivative = slope, Gradient = dhalaan ka compass 🧭

### 📖 Samjho

**Derivative** (dL/dw) = "agar w ko **thoda sa** badhaun, to L kitna badlega?" Yaani us point pe **dhalaan (slope)**.

- Slope **positive** (+) → w badhane se loss badhega → w **ghatao** ⬅️
- Slope **negative** (−) → w badhane se loss ghatega → w **badhao** ➡️
- Slope **0** → samtal zameen → shayad ghaati (minimum) pe ho! 🏕️

**Numeric derivative** (computer ka "pair se mehsoos karna"):
```
slope ≈ ( f(w + h) − f(w − h) ) / (2h)       jahan h bahut chhota, jaise 0.00001
```

**Kuch derivative rules** (bas itne kaafi hain):

| Function | Derivative | Example |
|---|---|---|
| c (constant) | 0 | d(5)/dw = 0 |
| w | 1 | |
| c·w | c | d(3w)/dw = 3 |
| w² | 2w | |
| wⁿ | n·wⁿ⁻¹ | d(w³)/dw = 3w² |
| (w − 3)² | 2(w − 3) | chain rule se (Day 4) |
| sigmoid(z) | σ(z)·(1 − σ(z)) | L2-CH05 me kaam aayega |

**Partial derivative** = jab function me kai variables hon (jaise loss(w, b)), to ek ko badlo, baaki ko freeze rakho. ∂L/∂w aur ∂L/∂b.

**Gradient** (∇L) = saare partial derivatives ka **vector**: `[∂L/∂w, ∂L/∂b]`. Ye **sabse tez chadhai** ki direction dikhata hai. Isliye hum **ulta** chalte hain: `w = w − lr × gradient`. 🧭

Arabon parameters wala LLM? Gradient ek arab numbers ka vector hai, har parameter ke liye ek "kis taraf hilaun" ka jawab. Concept bilkul same! 🤯

### 💻 Code karo

```python
def f(w):
    return (w - 3) ** 2            # ghaati (minimum) w = 3 pe hai

def slope(func, w, h=1e-5):
    return (func(w + h) - func(w - h)) / (2 * h)   # numeric derivative

for w in [0, 3, 5]:
    print(f"w={w}: f(w)={f(w)}, numeric slope={slope(f, w):.4f}, formula 2(w-3)={2 * (w - 3)}")
```

**Output:**
```
w=0: f(w)=9, numeric slope=-6.0000, formula 2(w-3)=-6
w=3: f(w)=0, numeric slope=0.0000, formula 2(w-3)=0
w=5: f(w)=4, numeric slope=4.0000, formula 2(w-3)=4
```

- w = 0 pe slope −6: "w badhao, loss tezi se girega" ➡️
- w = 3 pe slope 0: ghaati! 🏕️
- w = 5 pe slope +4: "w ghatao" ⬅️

Numeric aur formula dono same aaye. Ye **gradient check** hai: jab bhi tum haath se gradient ka formula likho, numeric se verify karo. Asli ML engineers bhi yahi karte hain! ✅

### 🧪 Khud karo (Mission)

- [ ] `f(w) = w**3 - 6*w**2 + 9*w` ka numeric slope w = 0, 1, 2, 3, 4 pe nikaalo. Kahan-kahan slope 0 hai? (Do jagah: ek "pahaadi" aur ek "ghaati")
- [ ] Formula se derivative likho (`3w² − 12w + 9`) aur numeric se compare karo
- [ ] `L(w, b) = (2w + b − 7)²` ke partial derivatives numeric se nikaalo (w = 1, b = 1 pe). Ek ko hilao, doosra freeze.
- [ ] 🌶️ `h` ko 1e-1, 1e-5, 1e-12 rakh ke numeric slope dekho. 1e-12 pe ajeeb kyun aaya? (Hint: float precision, L1-CH01 ka `0.1 + 0.2`)

> 💡 **Pro tip:** Interview me "gradient kya hai?" poochhe to bolo: "**Loss ka har parameter ke respect me slope; ye steepest increase ki direction hai, isliye hum negative gradient ki taraf update karte hain.**" Ek line, poora concept. 🎯

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH04 2 "derivative, slope, gradient, gradient check"` 🔥

---

## 📅 Day 3: Gradient Descent: ghaati tak ka safar ⛰️⬇️

### 📖 Samjho

**Update rule** (ML ki sabse famous line):
```
w_new = w_old − learning_rate × gradient
```

**Learning rate (lr)** = kadam ka size. Sabse important hyperparameter:

| lr | Kya hota hai | Pahaad analogy |
|---|---|---|
| Bahut chhota | Sahi direction, lekin bahut dheere | Cheenti ki chaal 🐜 |
| Sahi | Jaldi aur smoothly ghaati | Samajhdar trekker 🥾 |
| Bada | Ghaati ke aar-paar jhoolta hai | Uchhal-kood 🦘 |
| Bahut bada | **Diverge**: har kadam pe aur upar! | Pahaad se bahar 💥 |

**Local minima** 🕳️: asli loss landscape me kai "chhote gadde" hote hain. GD kisi chhote gadde me atak sakta hai jo sabse gehri ghaati nahi hai. Achhi khabar: bade neural networks me ye utni badi problem nahi jitni lagti hai (zyada dimensions me "saddle points" zyada common hain, aur momentum/Adam jaise optimizers unse nikal jaate hain).

**Gradient kitne data pe nikaalein?**

| Type | Har update me data | Fayda | Nuksaan |
|---|---|---|---|
| **Batch GD** | Saara data | Smooth, sahi direction | Har kadam mehnga; bade data pe namumkin |
| **SGD** (Stochastic) | 1 example | Bahut saare tez updates | Bahut "noisy" (jhatke) |
| **Mini-batch** | 32-512 examples | Dono ka balance + GPU friendly | Batch size ek aur hyperparameter |

**Epoch** = poore data ko ek baar dekh lena. 200 examples, batch size 32 → ek epoch me 7 updates.

Practice me sab **mini-batch** use karte hain (aur LLMs me batch me lakhon tokens). Optimizers jaise **Adam** GD ka hi smart version hain (har parameter ka apna adaptive learning rate + momentum). PyTorch me L2-CH06 me use karoge.

### 💻 Code karo

Pehle `f(w) = (w − 3)²` pe alag-alag learning rates:

```python
def grad(w):
    return 2 * (w - 3)             # f(w) = (w-3)^2 ka derivative

def descend(lr, steps=6, w=0.0):
    path = [round(w, 3)]
    for _ in range(steps):
        w = w - lr * grad(w)       # ⛰️ dhalaan ke ulta kadam
        path.append(round(w, 3))
    return path

for lr in [0.01, 0.1, 0.5, 1.1]:
    print(f"lr={lr:<4}: {descend(lr)}")
```

**Output:**
```
lr=0.01: [0.0, 0.06, 0.119, 0.176, 0.233, 0.288, 0.342]
lr=0.1 : [0.0, 0.6, 1.08, 1.464, 1.771, 2.017, 2.214]
lr=0.5 : [0.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0]
lr=1.1 : [0.0, 6.6, -1.32, 8.184, -3.221, 10.465, -5.958]
```

- **0.01:** cheenti. 6 kadam me sirf 0.34 tak. 🐜
- **0.1:** achhi raftaar, 3 ki taraf badh raha hai. 🥾
- **0.5:** ek kadam me seedha 3! (Is simple function ke liye "perfect" lr; asli life me itni kismat nahi hoti 😄)
- **1.1:** 💥 diverge! 6.6 → −1.32 → 8.18 → −3.22 ... har baar door. Agar tumhari training me **loss badhta ja raha hai ya NaN aa gaya**, sabse pehle learning rate ghatao!

Ab asli kaam: **linear regression gradient descent se, from scratch**. Data: `minutes = 3 × km + 12 + noise`. Model `pred = w·x + b`. Loss MSE. Gradients:
```
dL/dw = 2 · mean( (pred − y) · x )
dL/db = 2 · mean( pred − y )
```

```python
import numpy as np

rng = np.random.default_rng(0)
x = rng.uniform(0, 10, size=200)              # distance km
y = 3.0 * x + 12 + rng.normal(0, 2, size=200)  # minutes = 3*km + 12 + noise

def train(batch_size, lr=0.01, epochs=30):
    w, b = 0.0, 0.0
    n = len(x)
    for epoch in range(epochs):
        idx = rng.permutation(n)                 # har epoch me shuffle
        for start in range(0, n, batch_size):
            batch = idx[start:start + batch_size]
            xb, yb = x[batch], y[batch]
            pred = w * xb + b
            err = pred - yb
            dw = 2 * np.mean(err * xb)            # dL/dw
            db = 2 * np.mean(err)                 # dL/db
            w -= lr * dw
            b -= lr * db
    loss = np.mean((w * x + b - y) ** 2)
    return w, b, loss

for name, bs in [("Batch GD (200)", 200), ("Mini-batch (32)", 32), ("SGD (1)", 1)]:
    w, b, loss = train(bs)
    print(f"{name:<16} w={w:.2f} b={b:.2f} MSE={loss:.2f}")
```

**Output:**
```
Batch GD (200)   w=4.36 b=2.15 MSE=27.69
Mini-batch (32)  w=3.54 b=7.81 MSE=8.53
SGD (1)          w=3.28 b=11.97 MSE=7.93
```

**Isko samjho** 🔍 (asli jawab w = 3, b = 12 hai):
- Teeno ko **30 epochs** mile. Lekin batch GD ne sirf **30 updates** kiye, mini-batch ne **210**, aur SGD ne **6000**! Isliye batch GD abhi raaste me hi hai (b = 2.15, ghaati se door).
- SGD sabse kareeb pahuncha, lekin har update noisy tha.
- `b` itna dheere kyun seekh raha hai? Kyunki `x` (0-10) bada hai aur `b` ka input hamesha 1. Gradient ke scales alag hain, to ek lr dono ke liye sahi nahi. **Ilaaj: features ko scale karo** (StandardScaler, L2-CH03!). Isliye scaling GD ke liye itni zaroori hai. 💡

### 🧪 Khud karo (Mission)

- [ ] `epochs=300` karke teeno dobara chalao. Ab sab w ≈ 3, b ≈ 12 ke kitne kareeb hain?
- [ ] `x` ko scale karo (`(x - x.mean()) / x.std()`) aur batch GD dobara chalao (lr 0.1). Kitne epochs me converge hua? (Dhyan: scaled x pe seekhe w, b ka matlab badal jayega)
- [ ] Har epoch ka loss ek list me save karo aur matplotlib se **loss curve** banao (x = epoch, y = loss) 📉
- [ ] 🌶️ **Momentum** jodo: `v = 0.9 * v - lr * dw; w += v`. Batch GD jaldi pahuncha?

> 💡 **Pro tip:** Training debug karne ka pehla rule: **loss curve plot karo.** Seedha neeche aur phir flat = achha. Upar-neeche jhool raha = lr bada. Bilkul flat shuru se = lr chhota ya bug. NaN = lr bahut bada ya `log(0)`. 📈

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH04 3 "gradient descent, learning rate, batch/mini-batch/SGD"` 🔥

---

## 📅 Day 4: Chain rule aur Backpropagation 🔗⬅️

### 📖 Samjho

Neural network = bahut saare chhote operations ki **chain**: multiply → add → activation → multiply → ... → loss. Har weight ka gradient kaise nikaalein? **Chain rule.**

**Chain rule** (domino effect 🁡🁡🁡): agar `L` depend karta hai `e` pe, `e` depend karta hai `z` pe, aur `z` depend karta hai `w` pe, to:
```
dL/dw = (dL/de) × (de/dz) × (dz/dw)
```
"w ne z ko kitna hilaya × z ne e ko kitna hilaya × e ne L ko kitna hilaya."

Analogy: petrol ka daam ₹2 badha → auto ka kiraya ₹1 per ₹2 badhta hai → tumhara mahine ka kharcha 40 trips se badhta hai. Kharche pe petrol ka asar = 1/2 × 40 = ₹20 per ₹1 petrol. Chain ki har kadi ka asar **guna** hota hai. ⛽🛺

**Computational graph** 🕸️: har operation ek node.
```
w ──┐
    (×)── wx ──(+)── z ──(−y)── e ──(²)── L
x ──┘          │
           b ──┘
```

**Backpropagation** = 2 passes:
1. **Forward pass** ➡️: inputs se loss tak, har node ki value nikaalo (aur yaad rakho).
2. **Backward pass** ⬅️: loss se peeche, har node pe **local derivative × aage se aaya gradient**. Ek hi pass me **saare** parameters ke gradients!

**Kyun "back"?** Kyunki dL/dL = 1 se shuru karke peeche chalne me har intermediate gradient ek hi baar nikalta hai aur reuse hota hai. Arabon parameters ke liye bhi ek forward + ek backward pass. Isliye deep learning possible hai! 🚀

**Do golden rules** (gates ki tarah socho):
- **`+` gate:** gradient ko **waisa hi** dono inputs ko bhej deta hai (distributor) 📤
- **`×` gate:** har input ko gradient × **doosre input ki value** (swapper) 🔀

### 💻 Code karo

**Haath se backprop** (x = 2, w = 3, b = 1, y = 10):

```python
# Tiny graph: x=2, w=3, b=1, y=10
#   z = w*x + b   → pred
#   e = z - y      → error
#   L = e**2       → loss
x, w, b, y = 2.0, 3.0, 1.0, 10.0

# Forward pass ➡️
z = w * x + b
e = z - y
L = e ** 2
print(f"Forward: z={z}, e={e}, L={L}")

# Backward pass ⬅️ (chain rule, peeche se aage)
dL_de = 2 * e          # L = e²  → dL/de = 2e
de_dz = 1.0            # e = z - y → de/dz = 1
dz_dw = x              # z = w*x + b → dz/dw = x
dz_db = 1.0            # dz/db = 1
dL_dw = dL_de * de_dz * dz_dw
dL_db = dL_de * de_dz * dz_db
print(f"Backward: dL/dw={dL_dw}, dL/db={dL_db}")

# Numeric check (thoda w hilao, L kitna hila?)
h = 1e-6
L_plus = ((w + h) * x + b - y) ** 2
L_minus = ((w - h) * x + b - y) ** 2
print(f"Numeric dL/dw ≈ {(L_plus - L_minus) / (2 * h):.4f} ✅")
```

**Output:**
```
Forward: z=7.0, e=-3.0, L=9.0
Backward: dL/dw=-12.0, dL/db=-6.0
Numeric dL/dw ≈ -12.0000 ✅
```

dL/dw = −12: "w badhao, loss tezi se girega." Sahi bhi hai: pred 7 hai, chahiye 10, to w badhna chahiye. 🎯

Ab **apna mini autograd engine**! Har number apna gradient khud yaad rakhega, bilkul PyTorch jaisa (bas bahut chhota). Ye Andrej Karpathy ke famous **micrograd** se inspired hai:

```python
class Value:
    """Ek number jo apna gradient yaad rakhta hai (mini autograd, Karpathy ke micrograd se inspired)."""

    def __init__(self, data, children=()):
        self.data = data
        self.grad = 0.0
        self._backward = lambda: None
        self._prev = children

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other))
        def _backward():
            self.grad += out.grad            # + gradient ko waisa hi aage bhejta hai
            other.grad += out.grad
        out._backward = _backward
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other))
        def _backward():
            self.grad += other.data * out.grad   # * gradient ko "doosre" se guna karta hai
            other.grad += self.data * out.grad
        out._backward = _backward
        return out

    def __sub__(self, other):
        return self + (other * -1 if isinstance(other, Value) else Value(-other))

    def __pow__(self, k):
        out = Value(self.data ** k, (self,))
        def _backward():
            self.grad += k * self.data ** (k - 1) * out.grad
        out._backward = _backward
        return out

    def backward(self):
        order, seen = [], set()
        def build(v):                      # topological order: pehle bachche, phir maa-baap
            if v not in seen:
                seen.add(v)
                for child in v._prev:
                    build(child)
                order.append(v)
        build(self)
        self.grad = 1.0                    # dL/dL = 1
        for v in reversed(order):
            v._backward()


w, b = Value(3.0), Value(1.0)
L = (w * 2.0 + b - 10.0) ** 2
L.backward()
print(f"L={L.data}, dL/dw={w.grad}, dL/db={b.grad}")

# Ab isi se training! Data: y = 2x + 1
data = [(1.0, 3.0), (2.0, 5.0), (3.0, 7.0), (4.0, 9.0)]
w, b = Value(0.0), Value(0.0)
for step in range(200):
    loss = Value(0.0)
    for x, y in data:
        loss = loss + (w * x + b - y) ** 2
    w.grad, b.grad = 0.0, 0.0            # ⚠️ purane gradients saaf karo
    loss.backward()
    w.data -= 0.01 * w.grad
    b.data -= 0.01 * b.grad
    if step in (0, 50, 199):
        print(f"step {step:>3}: loss={loss.data:.4f} w={w.data:.3f} b={b.data:.3f}")
```

**Output:**
```
L=9.0, dL/dw=-12.0, dL/db=-6.0
step   0: loss=164.0000 w=1.400 b=0.480
step  50: loss=0.0164 w=2.053 b=0.845
step 199: loss=0.0005 w=2.009 b=0.974
```

🎉 **Tumne apna autograd engine likh ke model train kar diya!** Haath wale backprop se same gradient (−12, −6), aur training me w → 2, b → 1 (asli: y = 2x + 1). PyTorch ka `loss.backward()` andar se **exactly yahi** karta hai, bas tensors (poore arrays) ke saath aur GPU pe. 🔥

⚠️ `w.grad, b.grad = 0.0, 0.0` kyun? Kyunki `_backward` me `+=` hai (ek variable kai jagah use ho to gradients **jud**te hain). Har step se pehle saaf na karo to purane gradients jama hote rahenge. PyTorch me bhi yahi `optimizer.zero_grad()` hai. Ye beginners ka #1 bug hai! 🐛

**Logistic regression ka magic gradient** 🎁: sigmoid + BCE loss ko chain rule se derive karo to bahut sundar result aata hai:
```
dL/dw = mean( (p − y) · x )        jahan p = sigmoid(w·x + b)
```
"Prediction − sach" × input. Linear regression jaisa hi! Ye coincidence nahi; isliye sigmoid + BCE saath use hote hain.

```python
import numpy as np

rng = np.random.default_rng(1)
# 2 features: [padhai ke ghante, attendance (0-1)] → pass (1) / fail (0)
n = 300
hours = rng.uniform(0, 10, n)
attend = rng.uniform(0.3, 1.0, n)
logit = 1.2 * hours + 6 * attend - 9
y = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(float)
X = np.column_stack([hours, attend])
X = (X - X.mean(axis=0)) / X.std(axis=0)          # scaling → GD tez aur stable

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

w, b, lr = np.zeros(2), 0.0, 0.5
for epoch in range(301):
    p = sigmoid(X @ w + b)
    loss = -np.mean(y * np.log(p + 1e-12) + (1 - y) * np.log(1 - p + 1e-12))
    dw = X.T @ (p - y) / n                      # 🎁 BCE + sigmoid ka gradient = (p - y) · x
    db = np.mean(p - y)
    w -= lr * dw
    b -= lr * db
    if epoch % 100 == 0:
        acc = np.mean((p >= 0.5) == y)
        print(f"epoch {epoch:>3}: loss={loss:.4f} acc={acc:.3f}")
print("weights:", np.round(w, 3), "bias:", round(b, 3))
```

**Output:**
```
epoch   0: loss=0.6931 acc=0.553
epoch 100: loss=0.2512 acc=0.913
epoch 200: loss=0.2475 acc=0.913
epoch 300: loss=0.2471 acc=0.913
weights: [3.473 1.043] bias: 0.617
```

Epoch 0 pe loss 0.6931 = −log(0.5), kyunki saare weights 0 the to model har cheez ko 50% bol raha tha ("pata nahi"). Phir seekh ke 91% accuracy! Aur "ghante" ka weight (3.47) attendance (1.04) se bada aaya (scaled features pe), matlab model ne seekha ki padhai ke ghante zyada farak daalte hain. 📚

### 🧪 Khud karo (Mission)

- [ ] Kaagaz pe backprop karo: `L = (w·x + b − y)²` with x = 1, w = 2, b = 0, y = 5. dL/dw aur dL/db? (Jawab: −6, −6.) Phir `Value` class se verify karo
- [ ] `Value` class me `w.grad, b.grad = 0.0, 0.0` wali line hata ke training chalao. Kya hua? 💥
- [ ] Logistic regression ko `sklearn.linear_model.LogisticRegression` se compare karo (same scaled X). Accuracy aur weights kitne kareeb hain?
- [ ] 🌶️ `Value` class me `tanh` method jodo (`out = Value(math.tanh(x))`, derivative `1 − tanh²`). Ab tum ek neuron bana sakte ho: `(w1*x1 + w2*x2 + b).tanh()`. L2-CH05 ka trailer! 🧠

> 💡 **Fun fact:** Backpropagation ko 1986 me Rumelhart, Hinton aur Williams ke paper ne famous kiya. Geoffrey Hinton ko 2024 me (John Hopfield ke saath) Physics ka Nobel Prize mila, neural networks ki neev rakhne ke liye! 🏅

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH04 4 "chain rule, backprop, mini autograd, logistic from scratch"` 🔥

---

## 📝 Complete Revision Notes

> Training ka poora engine ek page me. ⛰️

### 1. Loss functions
- **Loss:** model kitna galat, ek number; training = loss minimize.
- **MSE** = mean((pred − y)²): badi galti ko bhaari saza. **MAE** = mean(|pred − y|): outliers se kam asar. **RMSE** = √MSE (y ki unit me).
- **Cross-entropy** = average surprise = −log(p_sahi). Confident + galat = bhaari saza.
- **BCE** = −mean(y·log p + (1−y)·log(1−p)); `np.clip` se `log(0)` bachao.
- **LLM loss** = next-token cross-entropy; **perplexity** = e^loss.

### 2. Derivative aur gradient
- **Derivative:** w thoda badle to L kitna badle (slope). + → w ghatao; − → w badhao; 0 → minimum/maximum/saddle.
- **Numeric:** (f(w+h) − f(w−h)) / 2h. **Gradient check** = formula vs numeric.
- Rules: d(wⁿ) = n·wⁿ⁻¹; d(c·w) = c; sigmoid' = σ(1−σ).
- **Gradient** = saare partial derivatives ka vector; steepest increase ki direction.

### 3. Gradient descent
- `w = w − lr × gradient`.
- **lr:** chhota = slow, sahi = smooth, bada = jhoolna, bahut bada = diverge (loss ↑ / NaN).
- **Batch** (saara data), **SGD** (1 example, noisy), **mini-batch** (32-512, standard). Epoch = data ek baar.
- Feature scaling → GD tez aur stable. Momentum/Adam = smart GD.
- Local minima/saddle points; bade networks me optimizers ise sambhal lete hain.

### 4. Chain rule aur backprop
- **Chain rule:** dL/dw = dL/de × de/dz × dz/dw (asar guna hote hain).
- **Computational graph:** har operation ek node.
- **Backprop:** forward pass (values) → backward pass (dL/dL = 1 se shuru, local derivative × upstream gradient).
- `+` gate gradient copy karta hai; `×` gate doosre input se guna.
- Gradients **accumulate** (`+=`) hote hain → har step se pehle zero karo (`optimizer.zero_grad()`).
- **Logistic regression:** dL/dw = mean((p − y)·x).

### Cheat-sheet

| Cheez | Formula / Code |
|---|---|
| MSE | `np.mean((pred - y) ** 2)` |
| MAE | `np.mean(np.abs(pred - y))` |
| BCE | `-np.mean(y*np.log(p) + (1-y)*np.log(1-p))` |
| Softmax | `np.exp(z) / np.exp(z).sum()` |
| Numeric slope | `(f(w+h) - f(w-h)) / (2*h)` |
| GD update | `w -= lr * dw` |
| Linear grads (MSE) | `dw = 2*mean(err*x)`, `db = 2*mean(err)` |
| Logistic grads (BCE) | `dw = X.T @ (p - y) / n`, `db = mean(p - y)` |
| Perplexity | `np.exp(loss)` |

### ⚠️ Common galtiyan
1. Learning rate bahut bada → loss badhta hai/NaN. Pehle lr ghatao.
2. Gradients zero karna bhool jaana → jama hote rahte hain.
3. Features scale na karna → GD bahut dheere ya ajeeb.
4. `log(0)` → `-inf`/NaN; clip ya chhota epsilon.
5. Gradient ki direction ulti (`w += lr * grad`) → loss upar chadhta hai. 😅
6. Loss curve dekhe bina "training ho gayi" maan lena.

### 🔑 Yaad rakhne wali 5 baatein
1. Loss = galti ka number; cross-entropy = surprise; LLM = next-token cross-entropy.
2. Gradient = dhalaan; hum ulta chalte hain: `w −= lr × grad`.
3. Learning rate sabse important hyperparameter; loss curve se debug.
4. Mini-batch GD standard hai; epoch ≠ update.
5. Backprop = chain rule + ek forward + ek backward pass; gradients accumulate, zero karo.

---

## 🧠 Quiz Time

**Q1.** Predictions `[10, 10]`, sach `[12, 6]`. MSE aur MAE kya hain?
<details><summary>Answer dekho 👀</summary>

Errors: −2, +4. MSE = (4 + 16)/2 = **10**. MAE = (2 + 4)/2 = **3**.
</details>

**Q2.** Model ne sahi class ko probability 0.5 di. Cross-entropy loss kitna? Aur perplexity?
<details><summary>Answer dekho 👀</summary>

−ln(0.5) ≈ **0.693**. Perplexity = e^0.693 = **2** (model do options me confused hai).
</details>

**Q3.** `f(w) = w²` ke liye w = 4 pe gradient descent ka ek step (lr = 0.25) kahan le jayega?
<details><summary>Answer dekho 👀</summary>

Gradient = 2w = 8. w_new = 4 − 0.25 × 8 = **2**. (Minimum 0 ki taraf aadha raasta.)
</details>

**Q4.** Training me loss har epoch badh raha hai aur kuch epochs baad `nan` aa gaya. Sabse pehle kya try karoge?
<details><summary>Answer dekho 👀</summary>

**Learning rate ghatao** (jaise 10 guna). Phir check: `log(0)` (clip), feature scaling, gradient ka sign.
</details>

**Q5.** 🐛 Bug dhundho:
```python
for epoch in range(100):
    loss = compute_loss(w, b)
    loss.backward()
    w.data -= lr * w.grad
    b.data -= lr * b.grad
```
<details><summary>Answer dekho 👀</summary>

Gradients **zero nahi kiye**. Har backward pichle gradients me jud jaata hai, updates galat aur bade hote jaate hain. Loop ke shuru me `w.grad = b.grad = 0` (PyTorch me `optimizer.zero_grad()`).
</details>

**Q6.** `z = w * x` me agar dL/dz = 5, w = 3, x = 2, to dL/dw aur dL/dx kya hain?
<details><summary>Answer dekho 👀</summary>

`×` gate swapper hai: dL/dw = 5 × x = **10**, dL/dx = 5 × w = **15**.
</details>

**Q7.** 1000 examples, batch size 50, 10 epochs. Kitne weight updates honge?
<details><summary>Answer dekho 👀</summary>

1000/50 = 20 updates per epoch × 10 = **200 updates**.
</details>

**Q8.** Logistic regression ka gradient `(p − y)·x` kyun intuitive hai?
<details><summary>Answer dekho 👀</summary>

Agar model ne zyada bola (p > y) to gradient positive → weight ghatega; kam bola to weight badhega. Galti jitni badi, update utna bada; aur input x jitna bada, us weight ki zimmedari utni zyada.
</details>

---

## 👾 Boss Fight: "From Scratch Duo": Linear + Logistic Regression bina sklearn ke 🥋

**Mission:** NumPy se do models **khud** banao (sklearn jaisa `fit`/`predict` API ke saath), loss curves plot karo, aur sklearn ke results se match karke saabit karo ki tumhara engine sahi hai.

**Steps:**
1. `projects/ch04-from-scratch/` me `models.py`:
   ```python
   class LinearRegressionGD:
       def __init__(self, lr=0.01, epochs=1000, batch_size=None): ...
       def fit(self, X, y): ...        # self.loss_history_ me har epoch ka loss
       def predict(self, X): ...

   class LogisticRegressionGD:
       def __init__(self, lr=0.1, epochs=1000, batch_size=None): ...
       def fit(self, X, y): ...
       def predict_proba(self, X): ...
       def predict(self, X, threshold=0.5): ...
   ```
   `batch_size=None` = batch GD, warna mini-batch (har epoch shuffle).
2. **Gradient check test:** ek function jo random weights pe tumhare formula wale gradient ko numeric gradient se compare kare (difference < 1e-5).
3. **Linear:** L2-CH03 ke `load_deliveries()` data pe numeric features se delivery minutes predict karo. `sklearn.linear_model.LinearRegression` se coefficients aur MAE compare karo.
4. **Logistic:** `is_late` predict karo (scaled numeric features). `sklearn.linear_model.LogisticRegression` se accuracy compare karo.
5. **Loss curves:** dono models ke liye ek figure, aur learning rate ke 3 values (chhota/sahi/bada) ka comparison plot.
6. README me: equations (MSE/BCE gradients), plots, sklearn comparison table, aur "Maine kya seekha" (3 bullets).

**Done ki pehchaan (acceptance criteria):**
- [ ] Dono classes `fit`/`predict` API ke saath; sirf NumPy use
- [ ] Gradient check test pass (pytest)
- [ ] Linear: coefficients sklearn se ±5% ke andar (scaled features pe)
- [ ] Logistic: accuracy sklearn se ±1% ke andar
- [ ] Loss curve + learning rate comparison plots README me
- [ ] Mini-batch option kaam karta hai

**🌶️ Bonus:** L2 regularization jodo (`loss + λ·Σw²`, gradient me `+ 2λw`) aur dekho weights kaise chhote hote hain. Aur **Adam optimizer** khud implement karo (momentum + adaptive lr). 🌶️🌶️

> Commit karo: `git add projects/ch04-from-scratch && git commit -m "Boss fight: linear + logistic regression from scratch" && git push`

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| MSE vs MAE kab? | MSE badi galtiyon ko zyada saza deta hai (smooth, differentiable); MAE outliers ke saath robust. Outliers important hain to MSE, noise hain to MAE/Huber. |
| Cross-entropy classification me kyun, MSE kyun nahi? | Probabilities ke liye natural (likelihood se aata hai), confident galat answers ko bhaari saza, aur sigmoid/softmax ke saath gradient `(p − y)` saaf rehta hai (MSE + sigmoid me gradients vanish ho sakte hain). |
| Gradient descent samjhao. | Loss ka gradient nikaalo (steepest increase), parameters ko ulti direction me lr ke hisaab se update karo, repeat jab tak loss kam na ho. |
| Learning rate galat ho to kya hota hai? | Chhota: slow convergence. Bada: oscillation/divergence, NaN. Fixes: lr schedule, warmup, Adam, lr finder. |
| Batch vs mini-batch vs SGD? | Batch: stable lekin mehnga. SGD: tez noisy updates (noise local minima se nikalne me madad bhi karta hai). Mini-batch: balance + GPU parallelism, standard. |
| Backpropagation kya hai? | Chain rule ko computational graph pe reverse order me lagana, ek backward pass me saare parameters ke gradients efficiently nikaalna. |
| Gradients zero kyun karte hain? | Frameworks gradients accumulate karte hain (`+=`); har step se pehle zero na karo to purane gradients jud jaate hain. |
| Perplexity kya hai? | e^(average cross-entropy). LLM kitna "confused" hai; kam = behtar language modelling. |

---

## 🌍 Real Duniya me

- **LLM training:** Claude/GPT jaise models trillions of tokens pe next-token cross-entropy ko mini-batch gradient descent (Adam jaise optimizers) se minimize karte hain, hazaron GPUs pe. Loss curve ka ek "spike" bhi crores ka nuksaan ho sakta hai, isliye teams loss curves 24×7 monitor karti hain. 📉
- **Fine-tuning (L3-CH09):** LoRA me bhi wahi backprop, bas kam parameters pe. Learning rate wahan bhi sabse important knob hai.
- **Recommendation & ads:** Click prediction = logistic regression/neural nets with BCE loss, arabon examples pe SGD se. Duniya ke sabse zyada paisa kamaane wale models me se kuch yahi hain!
- **Debugging skill:** Job me "model seekh nahi raha" sabse common problem hai. Loss curves padhna, gradient check, lr tune karna, ye skills tumhe senior banati hain. 🔧

---

## 📚 Free Resources

- **3Blue1Brown, "Neural Networks" series** (chapters "Gradient descent" aur "Backpropagation" + "Backpropagation calculus"): https://www.3blue1brown.com/topics/neural-networks
- **Andrej Karpathy, "Neural Networks: Zero to Hero"**, pehla video: "The spelled-out intro to neural networks and backpropagation: building micrograd" (YouTube / https://karpathy.ai/zero-to-hero.html)
- **3Blue1Brown, "Essence of Calculus"** (derivative, chain rule ka visual intuition): YouTube pe search karein
- **StatQuest: "Gradient Descent, Step-by-Step"** aur **"Backpropagation Main Ideas"** (YouTube search karein)
- **Google ML Crash Course: Linear regression aur Loss/Gradient descent modules:** https://developers.google.com/machine-learning/crash-course
- **CS231n notes: "Optimization" aur "Backpropagation, Intuitions"** (Stanford, free): https://cs231n.github.io/

---

## ✅ Chapter Checklist

- [ ] MSE, MAE, cross-entropy ka intuition aur formula
- [ ] Perplexity aur LLM next-token loss ka connection
- [ ] Derivative = slope, numeric derivative, gradient check
- [ ] Gradient = partial derivatives ka vector, ulta kadam kyun
- [ ] Learning rate ke 4 cases (slow, sahi, jhoolna, diverge)
- [ ] Batch vs mini-batch vs SGD, epoch vs update
- [ ] Chain rule aur computational graph pe backprop haath se
- [ ] `Value` autograd class samjhi aur chalayi
- [ ] Logistic regression ka `(p − y)·x` gradient
- [ ] Boss Fight: From Scratch Duo GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  ⛰️ GRADIENT CLIMBER  UNLOCKED!  🎉
   +180 XP  ·  Chapter L2-CH04 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH04
git add . && git commit -m "Complete L2-CH04: Loss Gradient Descent Backprop" && git push
```

## ⏭️ Agle Chapter me...

Logistic regression ek **seedhi line** se hi data ko baant sakta hai. Lekin agar data ek **gol daayre** me ho, ya XOR jaisa ulta-pulta? 🌀 Ek line kabhi nahi kar payegi. Iska jawab hai bahut saare chhote "neurons" ko layers me jodna: **Neural Network**! 🧠 Agle chapter me tum NumPy me khud ek neural network banaoge jo wo problem solve karega jisne 1969 me AI research ko saalon ke liye ruk jaane pe majboor kar diya tha. 😱

👉 [L2-CH05: Neural Networks](ch05-neural-networks.md)

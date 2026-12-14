# 🧠 L2-CH05: Neural Networks

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🧠 Neuron Wrangler · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Neuron, activations (sigmoid/tanh/ReLU/softmax), layers aur forward pass ko shapes ke saath samajhna, NumPy me 2-layer neural network ko backprop se khud train karna (XOR solve!), aur overfitting se ladne ke hathiyaar (L2, dropout, early stopping) aur vanishing gradients samajhna.
> 📌 **Pehle ye aana chahiye:** [L2-CH04: Math 3: Loss Gradient Descent Backprop](ch04-math-loss-gradient-descent-backprop.md), [L2-CH01: NumPy](ch01-numpy.md), [L1-CH12: Vectors aur Matrices](../01-level-1-foundation/ch12-math-vectors-matrices.md)

---

## 🎬 Kahani: Ek line se nahi banega, bhai 📏❌

1958 me Frank Rosenblatt ne **Perceptron** banaya, ek "electronic neuron". Akhbaaron ne likha: "Navy ki machine jo jald hi chalegi, baat karegi, dekhegi aur khud ko pehchaanegi!" 📰🤖

Phir 1969 me Marvin Minsky aur Seymour Papert ne ek kitaab me dikhaya ki perceptron ek **bahut simple** problem bhi solve nahi kar sakta: **XOR** ("ya to ye, ya wo, lekin dono nahi"). 😱

| A | B | XOR |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Kaagaz pe ye 4 points banao: (0,1) aur (1,0) "haan", (0,0) aur (1,1) "na". Ab **ek seedhi line** kheencho jo haan ko na se alag kare. Koshish karo... ✏️ **Namumkin!**

Is ek problem ki wajah se AI research ka paisa sookh gaya. Isko "**AI Winter**" kehte hain. ❄️

Jawab kya tha? **Ek neuron ki jagah bahut saare neurons, layers me.** Pehli layer data ko "mod" deti hai, doosri layer seedhi line se kaam kar leti hai. Aur un sab ko train karne ka tarika? Wahi jo tumne pichle chapter me seekha: **backpropagation**! 🔥

Aaj ChatGPT aur Claude me arabon neurons hain, lekin har ek wahi chhota sa kaam karta hai jo tum aaj NumPy me likhoge. Is chapter me hum yahi seekhenge: XOR ko harana, apne haathon se. 💪

---

## 📅 Day 1: Neuron aur Activations ⚡

### 📖 Samjho

**Ek neuron** = do kaam:
1. **Weighted sum:** `z = w₁x₁ + w₂x₂ + ... + b` (dot product, L1-CH12!)
2. **Activation:** `a = f(z)`, ek "non-linear" function

Analogy 🎓: College admission committee. Marks (x₁), sports (x₂), interview (x₃). Har cheez ka alag weight (marks zyada important). Sab jod ke ek score (z). Phir faisla (activation): "score threshold se upar? → admission".

**Logistic regression = ek neuron with sigmoid!** Tumne L2-CH04 me already ek neuron train kiya tha. 😎

**Activation kyun zaroori hai?** Bina activation ke, 100 layers bhi ek hi linear function ban jaati hain (linear ka linear = linear). Matlab ek seedhi line. XOR phir bhi nahi! **Non-linearity hi neural network ki jaan hai.** 💓

**Activation functions:**

| Activation | Formula | Range | Kahan use | Dhyan rakho |
|---|---|---|---|---|
| **Sigmoid** | 1/(1+e⁻ᶻ) | 0 se 1 | Binary output (probability) | Bade \|z\| pe gradient ≈ 0 (vanishing) |
| **Tanh** | (eᶻ−e⁻ᶻ)/(eᶻ+e⁻ᶻ) | −1 se 1 | Purane hidden layers, RNNs | Zero-centered, phir bhi saturate hota hai |
| **ReLU** | max(0, z) | 0 se ∞ | **Hidden layers ka default** | Negative pe "dead" ho sakta hai |
| **GELU / SiLU** | ReLU ka smooth version | ~ | **Transformers (GPT, Claude jaise)** | Thoda mehnga compute |
| **Softmax** | eᶻⁱ / Σeᶻʲ | 0-1, sum = 1 | Multi-class output, **LLM ka next token** | Stable version: pehle max ghatao |

**ReLU kyun jeeta?** Simple (bas max), tez, aur positive side pe gradient hamesha 1, to deep networks me gradient gaayab nahi hota (Day 4). 🏆

### 💻 Code karo

```python
import numpy as np

def sigmoid(z): return 1 / (1 + np.exp(-z))
def tanh(z): return np.tanh(z)
def relu(z): return np.maximum(0, z)
def softmax(z):
    e = np.exp(z - z.max())          # max ghatana = overflow se bachaav (stable softmax)
    return e / e.sum()

z = np.array([-3.0, -1.0, 0.0, 1.0, 3.0])
print("z       :", z)
print("sigmoid :", sigmoid(z).round(3))
print("tanh    :", tanh(z).round(3))
print("relu    :", relu(z))
print("softmax([2, 1, 0.1]) =", softmax(np.array([2.0, 1.0, 0.1])).round(3))
```

**Output:**
```
z       : [-3. -1.  0.  1.  3.]
sigmoid : [0.047 0.269 0.5   0.731 0.953]
tanh    : [-0.995 -0.762  0.     0.762  0.995]
relu    : [0. 0. 0. 1. 3.]
softmax([2, 1, 0.1]) = [0.659 0.242 0.099]
```

Dekho: sigmoid ±3 pe already 0.047/0.953 ke paas "chipak" gaya (saturate). ReLU negatives ko 0 kar deta hai, positives ko waisa hi chhodta hai. Softmax ne 3 numbers ko probabilities bana diya jinka sum 1 hai (0.659 + 0.242 + 0.099 = 1.0). ✅

**Ab XOR pe logistic regression (ek neuron) ki haar dekho:**

```python
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([0, 1, 1, 0], dtype=float)

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

w, b = np.zeros(2), 0.0
for _ in range(5000):
    p = sigmoid(X @ w + b)
    w -= 0.5 * X.T @ (p - y) / 4
    b -= 0.5 * np.mean(p - y)
print("Logistic regression on XOR:", p.round(3), "→ accuracy", np.mean((p >= 0.5) == y))
```

**Output:**
```
Logistic regression on XOR: [0.5 0.5 0.5 0.5] → accuracy 0.5
```

5000 steps ke baad bhi model har point ko 50% bol raha hai: "**Mujhe nahi pata, bhai.**" 🤷 Ek seedhi line XOR nahi kar sakti. Minsky sahi the... ek neuron ke liye.

### 🧪 Khud karo (Mission)

- [ ] `sigmoid`, `tanh`, `relu` teeno ka graph z = −5 se 5 tak matplotlib me banao. Kaun "flat" hota hai, kahan?
- [ ] `softmax(np.array([1000, 1001, 1002]))` ko stable aur unstable (`np.exp(z) / np.exp(z).sum()`) dono tarike se chalao. Unstable me kya aaya? 💥
- [ ] AND aur OR gates ke liye ek neuron ke weights **haath se** socho (step activation: z > 0 → 1). Hint: AND: w = [1, 1], b = −1.5
- [ ] 🌶️ GELU ka approximate formula `0.5 * z * (1 + np.tanh(np.sqrt(2/np.pi) * (z + 0.044715 * z**3)))` implement karo aur ReLU ke saath plot karo

> 💡 **Fun fact:** Asli dimaag ke neurons ~86 arab hote hain (ek popular estimate), aur har ek hazaron se juda. Artificial neuron unka bahut-bahut simplified "cartoon" hai. Naam inspiration se aaya, kaam bilkul alag hai! 🧠

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH05 1 "neuron, activations, XOR pe ek neuron fail"` 🔥

---

## 📅 Day 2: Layers, shapes aur forward pass 🏗️

### 📖 Samjho

**Layer** = bahut saare neurons jo same input dekhte hain, ek saath. Matrix multiplication se ek hi line me! (Isliye GPUs, jo matrix multiply ke champion hain, AI ke liye perfect hain.) 🎮

```
Input (2)  →  Hidden layer (H neurons)  →  Output (1)
   X            a1 = f(X @ W1 + b1)          p = sigmoid(a1 @ W2 + b2)
```

**Shapes ka khel** (yahi 80% bugs ki jad hai! 🐛):

| Cheez | Shape | Matlab |
|---|---|---|
| `X` | (n, 2) | n examples, 2 features |
| `W1` | (2, H) | 2 inputs se H neurons |
| `b1` | (H,) | har hidden neuron ka bias |
| `X @ W1 + b1` | (n, H) | har example ke H hidden values |
| `W2` | (H, 1) | H hidden se 1 output |
| output | (n, 1) | har example ki ek probability |

**Rule:** `(n, a) @ (a, b) → (n, b)`. Beech wale numbers match hone chahiye. Mismatch = `ValueError: matmul: Input operand 1 has a mismatch...` 😤

**Parameters gino:** W1 (2×H) + b1 (H) + W2 (H×1) + b2 (1). H = 4 → 8 + 4 + 4 + 1 = **17 parameters**. GPT-3 me ~175 arab. Same idea, bas bahut bada! 🤯

**XOR ka haath se hal** 🧩: XOR = (A **OR** B) **AND** (A **NAND** B).
- Hidden layer: neuron 1 = OR, neuron 2 = NAND
- Output layer: AND(neuron 1, neuron 2)

Pehli layer ne points ko ek naye "space" me shift kar diya jahan ek seedhi line kaam kar jaati hai. **Hidden layers = data ka roop badalna.** Ye deep learning ka sabse gehra idea hai: har layer "features ke features" banati hai. 🎨

### 💻 Code karo

Weights haath se set karke XOR:

```python
import numpy as np

def step(z):
    return (z > 0).astype(int)

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])

# Layer 1: 2 neurons → OR aur NAND
W1 = np.array([[1, -1],
               [1, -1]])          # shape (2 inputs, 2 neurons)
b1 = np.array([-0.5, 1.5])
h = step(X @ W1 + b1)             # hidden layer

# Layer 2: 1 neuron → AND(OR, NAND) = XOR
W2 = np.array([[1], [1]])
b2 = np.array([-1.5])
out = step(h @ W2 + b2)

for x, hid, o in zip(X, h, out):
    print(f"input={x} → hidden (OR, NAND)={hid} → XOR={o[0]}")
```

**Output:**
```
input=[0 0] → hidden (OR, NAND)=[0 1] → XOR=0
input=[0 1] → hidden (OR, NAND)=[1 1] → XOR=1
input=[1 0] → hidden (OR, NAND)=[1 1] → XOR=1
input=[1 1] → hidden (OR, NAND)=[1 0] → XOR=0
```

🎉 **XOR solve!** Hidden layer ne `(0,0)` → `[0,1]`, `(1,1)` → `[1,0]`, aur dono "haan" wale → `[1,1]` bana diya. Ab output neuron ko bas "dono 1 hain?" poochhna hai, jo ek seedhi line kar sakti hai. ✅

Lekin ruko: ye weights **humne** socha. 4 points ke liye theek hai, lakhon images ke liye? Namumkin. Kal machine khud seekhegi. 🤖

### 🧪 Khud karo (Mission)

- [ ] Ek forward pass function likho: `forward(X, W1, b1, W2, b2)` jo ReLU hidden aur sigmoid output use kare. Random weights pe `X` (shape (5, 3)) aur H = 4 ke saath chalao. Har intermediate ka `.shape` print karo
- [ ] Ek network (input 784 → hidden 128 → hidden 64 → output 10) ke total parameters gino (MNIST digits jaisa). Jawab: 109,386
- [ ] Jaan boojh ke `W1` ko shape (3, 2) do aur error padho. Kaunse do numbers match nahi hue?
- [ ] 🌶️ XOR ka haath wala hal sirf **ek hidden neuron** + input ke direct connection se karo (hint: output = x1 + x2 − 2·AND(x1, x2) − 0.5 > 0)

> 💡 **Pro tip:** Neural network code likhte waqt har line ke saath comment me shape likho: `# (n, H)`. Ye aadat tumhe ghanton ki debugging se bachayegi, PyTorch me bhi. 📐

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH05 2 "layers, shapes, forward pass, XOR haath se"` 🔥

---

## 📅 Day 3: Backprop se NumPy neural network train karo 🔥

### 📖 Samjho

Ab L2-CH04 ka chain rule **layers** pe. Forward pass ki har line ka ek "ulta" backward line hota hai:

| Forward ➡️ | Backward ⬅️ |
|---|---|
| `z1 = X @ W1 + b1` | `dW1 = X.T @ dz1`, `db1 = dz1.sum(axis=0)` |
| `a1 = tanh(z1)` | `dz1 = da1 * (1 − a1²)` |
| `z2 = a1 @ W2 + b2` | `dW2 = a1.T @ dz2`, `db2 = dz2.sum(axis=0)`, `da1 = dz2 @ W2.T` |
| `p = sigmoid(z2)` + BCE loss | `dz2 = (p − y) / n` 🎁 |

**Patterns yaad rakho:**
- `Y = X @ W` ka backward: `dW = X.T @ dY`, `dX = dY @ W.T`. (Shapes match karke khud check kar sakte ho! `dW` ka shape hamesha `W` jaisa.)
- Bias ka gradient = upar se aaye gradient ka **sum over batch**.
- Activation ka backward = upar ka gradient × activation ka derivative (element-wise).

**Random initialization kyun?** Agar saare weights 0 se shuru hon, to har hidden neuron same cheez seekhega (sab ka gradient same). **Symmetry tootni chahiye.** Isliye chhote random numbers. 🎲 (Behtar tarike: Xavier/He initialization, PyTorch khud karta hai.)

**Training loop** (har deep learning framework me yahi 4 steps):
1. Forward pass → prediction
2. Loss nikaalo
3. Backward pass → gradients
4. Update → `W −= lr × dW`

### 💻 Code karo

```python
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]], dtype=float)          # XOR

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

rng = np.random.default_rng(42)
H = 4                                     # hidden neurons
W1 = rng.normal(0, 1, size=(2, H))        # (inputs, hidden)
b1 = np.zeros(H)
W2 = rng.normal(0, 1, size=(H, 1))        # (hidden, output)
b2 = np.zeros(1)
lr = 0.5

for epoch in range(3001):
    # ➡️ Forward pass
    z1 = X @ W1 + b1                      # (4, H)
    a1 = np.tanh(z1)                      # hidden activation
    z2 = a1 @ W2 + b2                     # (4, 1)
    p = sigmoid(z2)                       # output probability
    loss = -np.mean(y * np.log(p + 1e-12) + (1 - y) * np.log(1 - p + 1e-12))

    # ⬅️ Backward pass (chain rule, layer by layer)
    n = len(X)
    dz2 = (p - y) / n                     # BCE + sigmoid ka gift 🎁
    dW2 = a1.T @ dz2
    db2 = dz2.sum(axis=0)
    da1 = dz2 @ W2.T                      # gradient hidden layer tak pahuncha
    dz1 = da1 * (1 - a1 ** 2)             # tanh ka derivative = 1 - tanh²
    dW1 = X.T @ dz1
    db1 = dz1.sum(axis=0)

    # 🔧 Update
    W1 -= lr * dW1; b1 -= lr * db1
    W2 -= lr * dW2; b2 -= lr * db2

    if epoch % 1000 == 0:
        print(f"epoch {epoch:>4}: loss={loss:.4f}")

print("Predictions:", p.ravel().round(3))
print("Rounded    :", (p.ravel() >= 0.5).astype(int), "| Target:", y.ravel().astype(int))
```

**Output:**
```
epoch    0: loss=0.8299
epoch 1000: loss=0.0055
epoch 2000: loss=0.0024
epoch 3000: loss=0.0015
Predictions: [0.    0.998 0.999 0.002]
Rounded    : [0 1 1 0] | Target: [0 1 1 0]
```

🎉🎉 **Tumhare network ne XOR khud seekh liya!** Random weights se shuru, sirf backprop + gradient descent, aur 1000 epochs me loss 0.83 → 0.0055. Jo problem 1969 me AI ko "winter" me bhej gayi thi, wo tumne 30 lines NumPy me tod di. ❄️➡️🔥

**Ye exactly wahi hai jo PyTorch karta hai** (L2-CH06), bas wahan:
- Backward pass tumhe likhna nahi padta (`loss.backward()` autograd karta hai, L2-CH04 ka `Value` class yaad hai?)
- Update `optimizer.step()` karta hai
- Sab GPU pe chal sakta hai

### 🧪 Khud karo (Mission)

- [ ] `H = 2` aur `H = 1` karke chalao. `H = 1` pe kya hua? Kyun? (1 hidden neuron = phir se "ek line")
- [ ] `rng = np.random.default_rng(...)` me seed badal ke 5 baar chalao. Kya har baar converge hota hai? Kabhi atka? (Bad init / local minima ka asli example!)
- [ ] Saare weights `np.zeros` se shuru karo. Kya hua? Hidden neurons ke `W1` columns print karke dekho (sab same honge!)
- [ ] 🌶️ **Gradient check:** `W1[0, 0]` ko ±1e-5 hila ke numeric gradient nikaalo aur `dW1[0, 0]` se compare karo (L2-CH04 wali technique)

> 💡 **Pro tip:** Interview me "Backprop ek line me?" → "**Forward pass me values cache karo, phir loss se shuru karke chain rule se har layer ka gradient peeche propagate karo; matmul ka backward transpose se hota hai.**" 🎤

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH05 3 "NumPy NN, backprop, XOR trained"` 🔥

---

## 📅 Day 4: Overfitting se ladai + vanishing gradients 🛡️

### 📖 Samjho

Neural networks ke paas **bahut saare parameters** hote hain, isliye wo **ratta** maarne me ustaad hain (L1-CH16 ka Ratta Ram! 📚). Hathiyaar:

| Hathiyaar | Idea | Analogy | Code (PyTorch/sklearn) |
|---|---|---|---|
| **L2 regularization / weight decay** | Loss me `λ·Σw²` jodo → bade weights pe saza | "Kisi ek feature pe zyada bharosa mat karo" | `weight_decay=` (PyTorch), `alpha=` (sklearn MLP) |
| **Dropout** | Training me har step random neurons band | Team me har din kuch log chhutti pe, to sab kaam seekhte hain 🏖️ | `nn.Dropout(p=0.5)` |
| **Early stopping** | Validation loss badhne lage to ruk jao | Exam se pehle "bas, ab ratta mat maaro" | `early_stopping=True` |
| **Zyada data / augmentation** | Image flip/rotate, text paraphrase | Zyada practice papers | - |
| **Chhota model** | Kam parameters | Kam ratta ki jagah | `hidden_layer_sizes=(8,)` |

**Dropout ka detail** 🎲:
- Training me har neuron ko probability p se 0 kar do.
- "Inverted dropout": bache hue neurons ko `1/(1−p)` se scale karo, taaki average same rahe.
- **Test/inference pe dropout band!** (PyTorch me `model.eval()` yahi karta hai. Bhoolna = random predictions! 🐛)

**Vanishing gradients** 👻: Sigmoid ka derivative **max 0.25** hai. Backprop me har layer pe gradient us se guna hota hai. 10 layers → 0.25¹⁰ ≈ 0.000001. Shuru ki layers ko gradient milta hi nahi, wo kuch seekhti hi nahi!

**Ilaaj:**
- **ReLU** (positive side pe derivative 1)
- **Achha initialization** (He/Xavier)
- **Normalization layers** (BatchNorm, LayerNorm: Transformers me LayerNorm har jagah!)
- **Residual connections** (`x + layer(x)`: gradient ka "express highway" 🛣️, ResNet aur Transformers dono me)

**Exploding gradients** (ulta problem): gradients bahut bade → NaN. Ilaaj: **gradient clipping** (LLM training me standard), chhota learning rate.

### 💻 Code karo

Vanishing gradients ka hisaab:

```python
# Sigmoid ka derivative max 0.25 hota hai (z = 0 pe). Har layer pe gradient us se guna hota hai.
for layers in [1, 5, 10, 20]:
    print(f"{layers:>2} sigmoid layers → gradient sabse achhe case me bhi × {0.25 ** layers:.2e}")
print("ReLU (active neuron) ka derivative = 1 → 20 layers baad bhi × 1 ✅")
```

**Output:**
```
 1 sigmoid layers → gradient sabse achhe case me bhi × 2.50e-01
 5 sigmoid layers → gradient sabse achhe case me bhi × 9.77e-04
10 sigmoid layers → gradient sabse achhe case me bhi × 9.54e-07
20 sigmoid layers → gradient sabse achhe case me bhi × 9.09e-13
ReLU (active neuron) ka derivative = 1 → 20 layers baad bhi × 1 ✅
```

20 sigmoid layers ke baad gradient 10⁻¹² guna! Pehli layer ko "seekho" ka signal ek footi kaudi jitna bhi nahi pahunchta. Isliye 2010 ke aas-paas ReLU ne deep learning ko "unlock" kiya. 🔓

Dropout NumPy me:

```python
import numpy as np

rng = np.random.default_rng(0)
a = np.array([0.8, 0.2, 0.5, 0.9, 0.4, 0.7])   # ek layer ke 6 neurons ki activations
keep = 0.5                                      # 50% neurons rakho

mask = rng.random(a.shape) < keep               # kaun "chhutti" pe hai
a_train = a * mask / keep                        # inverted dropout: bache hue × 2
print("mask   :", mask.astype(int))
print("train  :", a_train)
print("test   :", a, "(test pe dropout band, sab neurons kaam pe)")
```

**Output:**
```
mask   : [0 1 1 1 0 0]
train  : [0.  0.4 1.  1.8 0.  0. ]
test   : [0.8 0.2 0.5 0.9 0.4 0.7] (test pe dropout band, sab neurons kaam pe)
```

Ab overfitting aur regularization asli data pe, sklearn ke `MLPClassifier` (Multi-Layer Perceptron = neural network) ke saath. **make_moons** = do aadhe chaand jo ek doosre me ghuse hain 🌙🌙, XOR ka bada bhai:

```python
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

X, y = make_moons(n_samples=1150, noise=0.35, random_state=2)
X_train, X_test, y_train, y_test = train_test_split(X, y, train_size=150, random_state=2)  # sirf 150 train!

configs = {
    "Bada net (200,200), no reg": MLPClassifier(hidden_layer_sizes=(200, 200), alpha=0.0, max_iter=5000, random_state=0),
    "Bada net + L2 (alpha=1.0)": MLPClassifier(hidden_layer_sizes=(200, 200), alpha=1.0, max_iter=5000, random_state=0),
    "Bada net + early stopping": MLPClassifier(hidden_layer_sizes=(200, 200), alpha=0.0, early_stopping=True,
                                               validation_fraction=0.2, n_iter_no_change=20, max_iter=5000, random_state=0),
    "Chhota net (8 neurons)": MLPClassifier(hidden_layer_sizes=(8,), alpha=0.0, max_iter=5000, random_state=0),
}
for name, model in configs.items():
    model.fit(X_train, y_train)
    print(f"{name:<28} train={model.score(X_train, y_train):.3f} test={model.score(X_test, y_test):.3f}")
```

**Output:**
```
Bada net (200,200), no reg   train=1.000 test=0.779
Bada net + L2 (alpha=1.0)    train=0.887 test=0.880
Bada net + early stopping    train=0.847 test=0.838
Chhota net (8 neurons)       train=0.833 test=0.834
```

(sklearn version ke hisaab se numbers thode alag ho sakte hain; pattern same rahega.)

**Kahani padho** 📖:
- **Bada net, bina regularization:** 40,000+ parameters, sirf 150 examples. Train pe **100%** 😎, test pe sirf 77.9%. Classic Ratta Ram: noise tak ratt liya!
- **Same bada net + L2:** train 88.7% (ratta band), test **88.0%**, sabse achha! 🏆 Weights chhote rakhne ki saza ne model ko "seedha-saadha" rehne pe majboor kiya.
- **Early stopping aur chhota net:** dono ne bhi overfitting roka (gap almost 0), lekin is baar L2 jitna achha test score nahi aaya.
- **Lesson:** bada model + achha regularization aksar chhote model se behtar hota hai. Modern deep learning (aur LLMs) yahi karte hain: bahut bade models, weight decay ke saath. 🧠

### 🧪 Khud karo (Mission)

- [ ] `alpha` ko 0.0001, 0.01, 0.1, 1, 10 pe chalao aur train/test accuracy ka table banao. Sweet spot kahan hai?
- [ ] `MLPClassifier(..., activation="logistic")` (sigmoid) aur `activation="relu"` ko 6 hidden layers (`(32,)*6`) ke saath compare karo. Kaun seekh paaya?
- [ ] Decision boundary plot karo: ek grid (`np.meshgrid`) pe `predict_proba` chalao aur `plt.contourf` se rang bharo, upar data points. Overfit model ki boundary "tedhi-medhi" dikhegi! 🎨
- [ ] 🌶️ Apne Day 3 ke NumPy network me L2 regularization jodo: loss me `+ lam * (W1**2).sum()` aur gradient me `dW1 += 2 * lam * W1`

> 💡 **Pro tip:** Regularization ka order of attack: (1) zyada/behtar data, (2) early stopping (sabse sasta), (3) weight decay, (4) dropout, (5) chhota model. Aur hamesha **validation curve** dekh ke faisla karo, andaze se nahi. 📈

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH05 4 "regularization, dropout, early stopping, vanishing gradients"` 🔥

---

## 📝 Complete Revision Notes

> Neural networks ek page me. 🧠

### 1. Neuron
- `z = w·x + b` (weighted sum) → `a = f(z)` (activation).
- Logistic regression = ek sigmoid neuron. Ek neuron = ek seedhi line → XOR namumkin.
- **Activation bina:** kitni bhi layers = ek linear function. Non-linearity zaroori.

### 2. Activations
| Name | Range | Use |
|---|---|---|
| Sigmoid | (0, 1) | Binary output |
| Tanh | (−1, 1) | Purane hidden layers |
| ReLU | [0, ∞) | Hidden default |
| GELU/SiLU | ~ | Transformers |
| Softmax | sum = 1 | Multi-class output, LLM next token |
- Stable softmax: `exp(z − max(z))`.

### 3. Layers aur shapes
- `(n, a) @ (a, b) → (n, b)`. `W` shape = (inputs, outputs). Bias shape = (outputs,).
- Parameters = Σ (in × out + out) har layer ke liye.
- Hidden layers data ko naye space me le jaati hain jahan problem "seedhi" ho jaati hai.

### 4. Training
- Loop: forward → loss → backward → update.
- Backward patterns: `Y = X @ W` → `dW = X.T @ dY`, `dX = dY @ W.T`; bias = `dY.sum(axis=0)`; activation = upstream × f'(z).
- sigmoid + BCE → `dz = (p − y)/n`; tanh' = 1 − tanh²; ReLU' = 1 (z > 0) else 0.
- **Random init** symmetry todta hai; zeros se sab neurons same seekhte hain.

### 5. Overfitting ke hathiyaar
- L2/weight decay, dropout (sirf training me; inference pe `model.eval()`), early stopping, zyada data/augmentation, chhota model.

### 6. Gradient problems
- **Vanishing:** sigmoid' ≤ 0.25 → deep me gradient gaayab. Ilaaj: ReLU, He/Xavier init, LayerNorm/BatchNorm, residual connections.
- **Exploding:** gradient clipping, chhota lr.

### Cheat-sheet

| Cheez | Code |
|---|---|
| ReLU | `np.maximum(0, z)` |
| Stable softmax | `e = np.exp(z - z.max()); e / e.sum()` |
| Forward | `a1 = np.tanh(X @ W1 + b1); p = sigmoid(a1 @ W2 + b2)` |
| Output grad | `dz2 = (p - y) / n` |
| Weight grad | `dW2 = a1.T @ dz2` |
| Back to hidden | `da1 = dz2 @ W2.T; dz1 = da1 * (1 - a1**2)` |
| Inverted dropout | `a * mask / keep` |
| sklearn NN | `MLPClassifier(hidden_layer_sizes=(64, 64), alpha=1e-3, early_stopping=True)` |

### ⚠️ Common galtiyan
1. Shapes mismatch (`W` ko (out, in) bana dena).
2. Saare weights zero se initialize.
3. Hidden layers me activation bhool jaana (sab linear ho jaata hai).
4. Inference pe dropout chalu chhod dena.
5. Deep network me sigmoid hidden layers → vanishing gradients.
6. Unstable softmax → overflow/NaN.
7. Feature scaling bhool jaana (NN ko scaled inputs chahiye).

### 🔑 Yaad rakhne wali 5 baatein
1. Neuron = dot product + non-linearity; layers = matrix multiply.
2. Non-linearity ke bina deep network = ek linear model.
3. Training = forward → loss → backward → update (har framework me).
4. ReLU + achha init + normalization + residuals = deep networks possible.
5. Overfitting se: data, early stopping, weight decay, dropout; validation curve se decide.

---

## 🧠 Quiz Time

**Q1.** Bina activation ke 3 linear layers ka network kya seekh sakta hai?
<details><summary>Answer dekho 👀</summary>

Sirf ek **linear function** (jaise ek layer). W3(W2(W1x)) = (W3W2W1)x = Wx. Non-linear patterns (jaise XOR) nahi.
</details>

**Q2.** Input (32, 10), layer `W` shape (10, 64). Output ka shape? Aur `dW` ka?
<details><summary>Answer dekho 👀</summary>

Output **(32, 64)**. `dW` hamesha `W` jaisa: **(10, 64)** (= `X.T @ dY` = (10, 32) @ (32, 64)).
</details>

**Q3.** Network 4 → 8 → 3 me kitne parameters hain?
<details><summary>Answer dekho 👀</summary>

Layer 1: 4×8 + 8 = 40. Layer 2: 8×3 + 3 = 27. Total **67**.
</details>

**Q4.** Saare weights 0 se initialize karne me kya problem hai?
<details><summary>Answer dekho 👀</summary>

Har hidden neuron ka output aur gradient same hoga, to sab same update honge. **Symmetry kabhi nahi tootegi**, network effectively ek neuron jaisa reh jayega.
</details>

**Q5.** 🐛 Bug dhundho: model test pe har baar alag predictions de raha hai (same input pe bhi).
<details><summary>Answer dekho 👀</summary>

Inference pe **dropout chalu** hai. PyTorch me predict se pehle `model.eval()` karo (aur training pe wapas `model.train()`).
</details>

**Q6.** Softmax `[1, 2, 3]` pe kya dega (lagbhag)? Sabse badi probability kise?
<details><summary>Answer dekho 👀</summary>

≈ `[0.090, 0.245, 0.665]`. Sabse bade logit (3) ko sabse zyada; sum = 1.
</details>

**Q7.** Transformers me residual connections (`x + layer(x)`) kyun hote hain?
<details><summary>Answer dekho 👀</summary>

Gradient ko seedha raasta milta hai (addition gate gradient copy karta hai), to bahut deep networks me bhi vanishing gradient nahi hota aur training stable rehti hai.
</details>

---

## 👾 Boss Fight: "Moon Mission": NumPy neural network + decision boundary 🌙🚀

**Mission:** Apna NumPy neural network (Day 3 wala, lekin generalized) `make_moons` data pe train karo, overfitting dikhao, regularization se theek karo, aur sundar decision boundary plots banao.

**Steps:**
1. `projects/ch05-neural-net/nn.py` me ek class:
   ```python
   class TinyNet:
       def __init__(self, n_in, n_hidden, lr=0.1, l2=0.0, seed=0): ...
       def forward(self, X): ...           # ReLU (ya tanh) hidden, sigmoid output; cache rakho
       def backward(self, y): ...          # gradients
       def fit(self, X, y, epochs, X_val=None, y_val=None, patience=None): ...  # early stopping optional
       def predict_proba(self, X): ...
   ```
2. Data: `make_moons(n_samples=500, noise=0.25, random_state=0)`, train/val/test split, features scale karo.
3. **Experiment table:** hidden size (2, 8, 64) × l2 (0, 0.01) → train/val accuracy.
4. **Decision boundary plots** (matplotlib `contourf`): kam se kam 3 plots (underfit, achha, overfit). 🎨
5. **Loss curves:** train vs val loss, early stopping ka point mark karo.
6. **Gradient check test** (pytest): ek random weight pe numeric vs analytic gradient.
7. `sklearn.neural_network.MLPClassifier` se same data pe compare karo.
8. README: plots, table, aur "XOR se moons tak: maine kya seekha".

**Done ki pehchaan (acceptance criteria):**
- [ ] Sirf NumPy se training (sklearn sirf data aur comparison ke liye)
- [ ] Gradient check test pass
- [ ] 3 decision boundary plots + loss curves README me
- [ ] Best model test accuracy ≥ 90%
- [ ] L2 ya early stopping ka asar table me dikhe

**🌶️ Bonus:** Multi-class banao: softmax output + cross-entropy, `make_blobs` (3 classes) pe. Aur ek GIF/animation jisme training ke saath decision boundary badalti dikhe! 🌶️🌶️

> Commit karo: `git add projects/ch05-neural-net && git commit -m "Boss fight: moon mission NumPy neural net" && git push`

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Neural network me activation function kyun? | Non-linearity ke bina saari layers milke ek linear transformation hain; complex patterns (XOR, images, language) ke liye non-linearity chahiye. |
| ReLU ke fayde aur nuksaan? | Fayde: simple, tez, positive side pe gradient 1 (vanishing kam), sparse activations. Nuksaan: "dying ReLU" (negative pe hamesha 0); Leaky ReLU/GELU alternatives. |
| Vanishing gradient kya hai, kaise fix? | Deep nets me gradients chhote hote-hote shuru ki layers tak nahi pahunchte (sigmoid/tanh saturation). Fix: ReLU/GELU, He init, normalization, residual connections, LSTMs (RNNs me). |
| Dropout kaise kaam karta hai? Inference pe? | Training me random neurons zero (co-adaptation kam, ensemble jaisa asar). Inference pe band; inverted dropout me training pe scaling hoti hai. |
| L1 vs L2 regularization? | L2 weights ko chhota karta hai (smooth); L1 kai weights ko exactly zero (sparse, feature selection). |
| Batch norm vs layer norm? | BatchNorm batch ke across normalize (CNNs); LayerNorm har example ke features ke across (Transformers, batch size pe depend nahi). |
| Weights random kyun initialize karte hain? | Symmetry todne ke liye; scale sahi (He/Xavier) taaki activations/gradients na phatein na gaayab hon. |

---

## 🌍 Real Duniya me

- **LLMs ka MLP block:** Har Transformer layer me attention ke baad ek "feed-forward network" hota hai: Linear → GELU/SiLU → Linear. Exactly tumhara 2-layer network! LLM ke parameters ka bada hissa inhi MLP blocks me hota hai. 🤖
- **Residual + LayerNorm:** Claude/GPT jaise models dozens of layers deep hain, aur sirf residual connections + LayerNorm ki wajah se stable train hote hain.
- **Tabular data:** Banks/insurance me aksar gradient boosting neural nets se behtar karta hai; NN tab jeette hain jab data images, text, audio ho.
- **Edge devices:** Chhote neural nets phones pe chalte hain (face unlock, keyboard suggestions). Wahan model size aur regularization dono matter karte hain.

---

## 📚 Free Resources

- **3Blue1Brown, "Neural Networks" series** (chapters 1-4, "But what is a neural network?"): https://www.3blue1brown.com/topics/neural-networks
- **Michael Nielsen, "Neural Networks and Deep Learning"** (free online book): http://neuralnetworksanddeeplearning.com/
- **Andrej Karpathy, "Neural Networks: Zero to Hero"** (micrograd se MLP tak): https://karpathy.ai/zero-to-hero.html
- **TensorFlow Playground** (browser me neural network khud train karo, XOR aur spiral dekho!): https://playground.tensorflow.org/
- **CS231n notes: "Neural Networks Part 1-3"** (activations, init, regularization): https://cs231n.github.io/
- **Dive into Deep Learning (d2l.ai)**, free book, MLP chapter: https://d2l.ai/

---

## ✅ Chapter Checklist

- [ ] Neuron = weighted sum + activation; ek neuron XOR kyun nahi kar sakta
- [ ] Sigmoid, tanh, ReLU, GELU, softmax ka range aur use
- [ ] Layer shapes `(n, a) @ (a, b)` aur parameter counting
- [ ] XOR haath se (OR + NAND + AND)
- [ ] NumPy 2-layer network ka forward + backward + training loop
- [ ] Random init kyun; zeros se kya hota hai
- [ ] L2, dropout, early stopping; inference pe dropout band
- [ ] Vanishing/exploding gradients aur unke ilaaj
- [ ] Boss Fight: Moon Mission GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🧠 NEURON WRANGLER  UNLOCKED!  🎉
   +180 XP  ·  Chapter L2-CH05 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH05
git add . && git commit -m "Complete L2-CH05: Neural Networks" && git push
```

## ⏭️ Agle Chapter me...

Tumne backward pass **haath se** likha. 💪 Ab socho 100 layers, crore parameters, aur GPU pe chalana ho... haath se? Kabhi nahi! 😅 Agle chapter me milo **PyTorch** se, wo library jisse duniya ke zyada-tar bade AI research models bane hain. `loss.backward()` ek line, `optimizer.step()` ek line, aur tumhara model Google Colab ke free GPU pe udega. Aur ek kapdon ki photo pehchaanne wala classifier banaoge! 👕👟🔥

👉 [L2-CH06: PyTorch Basics](ch06-pytorch-basics.md)

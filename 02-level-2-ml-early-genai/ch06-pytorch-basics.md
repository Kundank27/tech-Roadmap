# 🔥 L2-CH06: PyTorch Basics

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 🔥 Torch Bearer · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** PyTorch tensors, device (CPU/GPU), autograd, `nn.Module`, loss + optimizer ke saath standard training loop likhna, `Dataset`/`DataLoader` se batches banana, `train()`/`eval()` mode ka fark samajhna, `state_dict` se model save/load karna, aur Google Colab ke free GPU pe FashionMNIST classifier (>85% accuracy) train karna.
> 📌 **Pehle ye aana chahiye:** [L2-CH05: Neural Networks](ch05-neural-networks.md), [L2-CH04: Loss Gradient Descent Backprop](ch04-math-loss-gradient-descent-backprop.md), [L2-CH01: NumPy](ch01-numpy.md)

---

## 🎬 Kahani: Haath se roti vs roti-maker machine 🫓🤖

Pichle do chapters me tumne neural network **haath se** banaya: forward pass likha, backward pass ka har derivative khud nikaala, update khud kiya. Jaise ghar pe haath se roti belna. Achha laga, sab samajh aaya. 💪

Ab socho ek shaadi me 2000 logon ke liye roti banani hai. 😰 Haath se? Shaam ho jayegi! Tumhe chahiye ek **roti-maker machine**: aata daalo, button dabao, rotiyan nikalti jaayein. Aur machine bijli (GPU ⚡) se chale to aur tez.

**PyTorch** wahi machine hai:
- Tensors = NumPy arrays, lekin **GPU pe** chal sakte hain (10-100x tez) ⚡
- `loss.backward()` = tumhara poora backward pass, **ek line me** (autograd, L2-CH04 ka `Value` class yaad hai? Wahi, bas industrial level!)
- `optimizer.step()` = saare weights update, ek line me
- Ready-made layers, losses, optimizers, data loaders

Meta (Facebook) ki AI research team ne ise banaya, aur aaj zyada-tar AI research papers, Hugging Face ke models, aur open-source LLMs (Llama, Mistral) PyTorch me hain. 🏆 L3 me fine-tuning (L3-CH09) aur open-source models (L3-CH08) sab PyTorch pe chalenge. Is chapter me hum yahi machine chalana seekhenge, aur end me kapdon ki photos pehchaanne wala model banayenge! 👕👟👜

---

## 📅 Day 1: Tensors aur Device ⚡

### 📖 Samjho

**Tensor** = PyTorch ka array. NumPy jaisa hi, lekin do superpowers:
1. **GPU pe chal sakta hai** (`.to("cuda")`)
2. **Gradients track kar sakta hai** (`requires_grad=True`, Day 2)

| Cheez | NumPy | PyTorch |
|---|---|---|
| Banana | `np.array([1, 2])` | `torch.tensor([1, 2])` |
| Zeros/ones | `np.zeros((2, 3))` | `torch.zeros(2, 3)` |
| Random | `np.random.default_rng().normal(...)` | `torch.randn(2, 3)` |
| Shape | `a.shape` | `a.shape` (ya `a.size()`) |
| Reshape | `a.reshape(3, 2)` | `a.reshape(3, 2)` / `a.view(3, 2)` |
| Matrix multiply | `a @ b` | `a @ b` |
| Axis | `axis=0` | `dim=0` |
| Ek number nikaalna | `a.item()` | `a.item()` |

**dtype** (data type) bahut important hai:
- `torch.float32` = neural nets ka default (weights, inputs)
- `torch.long` (int64) = **class labels** (CrossEntropyLoss yahi maangta hai!)
- `torch.float16` / `bfloat16` = aadhi memory, GPU pe tez (bade models, L3-CH08)

**Device** 🖥️:
- `"cpu"` = har computer pe
- `"cuda"` = NVIDIA GPU (Google Colab me free milta hai!)
- `"mps"` = Apple Silicon Mac ka GPU
- **Rule:** model aur data **same device** pe hone chahiye, warna error: `Expected all tensors to be on the same device` 😤

**Google Colab pe GPU:** colab.research.google.com → New notebook → **Runtime → Change runtime type → T4 GPU** (free tier me availability aur limits badalti rehti hain). PyTorch Colab me pehle se installed hota hai. Local: `pip install torch` (CPU/GPU ka sahi command pytorch.org ke "Get Started" page se lo).

### 💻 Code karo

```python
import numpy as np
import torch

a = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
print(a)
print("shape:", a.shape, "| dtype:", a.dtype, "| device:", a.device)

b = torch.ones(2, 2)
print("a + b =\n", a + b)
print("a @ a =\n", a @ a)                    # matrix multiply
print("mean:", a.mean().item(), "| col sums:", a.sum(dim=0))

x = torch.arange(6).reshape(2, 3)            # NumPy jaisa reshape
print(x, x.shape)
print("broadcast:", (x + torch.tensor([10, 20, 30])).tolist())

n = np.array([1.5, 2.5])
t = torch.from_numpy(n)                      # NumPy → tensor (memory share!)
print(t, "→ back to numpy:", t.numpy())

device = "cuda" if torch.cuda.is_available() else "cpu"
print("Device:", device)
```

**Output** (laptop pe; Colab GPU pe aakhri line `Device: cuda` aayegi):
```
tensor([[1., 2.],
        [3., 4.]])
shape: torch.Size([2, 2]) | dtype: torch.float32 | device: cpu
a + b =
 tensor([[2., 3.],
        [4., 5.]])
a @ a =
 tensor([[ 7., 10.],
        [15., 22.]])
mean: 2.5 | col sums: tensor([4., 6.])
tensor([[0, 1, 2],
        [3, 4, 5]]) torch.Size([2, 3])
broadcast: [[10, 21, 32], [13, 24, 35]]
tensor([1.5000, 2.5000], dtype=torch.float64) → back to numpy: [1.5 2.5]
Device: cpu
```

Dhyan do: `torch.from_numpy` ne `float64` diya (NumPy ka default), jabki neural nets `float32` chahte hain. Isliye aksar `.float()` lagana padta hai. Ye bahut common error hai: `expected scalar type Float but found Double`. 🐛

**GPU pe bhejna:**
```python
device = "cuda" if torch.cuda.is_available() else "cpu"
x = torch.randn(1000, 1000).to(device)       # tensor GPU pe
y = x @ x                                    # ye calculation GPU pe hui ⚡
print(y.device)                              # cuda:0 (Colab pe)
```

### 🧪 Khud karo (Mission)

- [ ] `torch.zeros`, `torch.rand`, `torch.eye(3)`, `torch.linspace(0, 1, 5)` banao aur print karo
- [ ] `x = torch.arange(12)` ko `(3, 4)` aur `(2, 2, 3)` me reshape karo. `x.view(5, -1)` kyun fail hua?
- [ ] Colab pe 4000×4000 matrix multiply ka time CPU vs GPU pe naapo (`time.perf_counter()`, GPU ke liye pehle `torch.cuda.synchronize()`). Kitna tez? ⚡
- [ ] 🌶️ `torch.tensor([1, 2, 3])` aur `torch.tensor([1.0, 2.0, 3.0])` ka dtype compare karo, phir dono ko jodo. Result ka dtype? (Type promotion!)

> 💡 **Pro tip:** Code ke shuru me ek baar `device = ...` likho aur har jagah `.to(device)` use karo. Isse wahi code laptop (CPU) aur Colab (GPU) dono pe bina badle chalega. 🔁

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH06 1 "tensors, dtype, device, Colab GPU"` 🔥

---

## 📅 Day 2: Autograd: backward ek line me 🪄

### 📖 Samjho

L2-CH04 me humne `Value` class banayi thi jo har operation ko yaad rakhti thi aur `backward()` pe gradients nikaalti thi. **PyTorch ka autograd bilkul wahi hai**, bas tensors ke saath aur bahut tez.

| Tumhara `Value` class | PyTorch |
|---|---|
| `Value(3.0)` | `torch.tensor(3.0, requires_grad=True)` |
| `loss.backward()` | `loss.backward()` |
| `w.grad` | `w.grad` |
| `w.grad = 0` | `w.grad.zero_()` ya `optimizer.zero_grad()` |
| Update `w.data -= ...` | `with torch.no_grad(): w -= ...` ya `optimizer.step()` |

**3 zaroori baatein:**
1. **`requires_grad=True`** = "is tensor ke gradients chahiye" (weights ke liye). `nn.Module` ke parameters me ye apne aap hota hai.
2. **Gradients jama (accumulate) hote hain** (`+=`)! Har step se pehle zero karo. (Wahi #1 bug, L2-CH04.) 🐛
3. **`torch.no_grad()`** = "ye calculation graph me record mat karo." Use: weight update, evaluation/inference (memory aur time dono bachte hain).

**Computational graph** apne aap banta hai jab tum operations karte ho (forward pass). `backward()` us graph pe chain rule chalata hai aur graph free kar deta hai.

### 💻 Code karo

```python
import torch

w = torch.tensor(3.0, requires_grad=True)    # "isko track karo"
b = torch.tensor(1.0, requires_grad=True)
x, y = 2.0, 10.0

loss = (w * x + b - y) ** 2                  # forward (graph apne aap banta hai)
loss.backward()                              # ⬅️ backprop ek line me!
print(f"loss={loss.item()}, dL/dw={w.grad.item()}, dL/db={b.grad.item()}")

# Training: y = 2x + 1
xs = torch.tensor([1.0, 2.0, 3.0, 4.0])
ys = torch.tensor([3.0, 5.0, 7.0, 9.0])
w = torch.tensor(0.0, requires_grad=True)
b = torch.tensor(0.0, requires_grad=True)
for step in range(200):
    loss = ((w * xs + b - ys) ** 2).sum()
    loss.backward()
    with torch.no_grad():                    # update ko graph me record mat karo
        w -= 0.01 * w.grad
        b -= 0.01 * b.grad
    w.grad.zero_()                           # ⚠️ gradients saaf
    b.grad.zero_()
print(f"w={w.item():.3f}, b={b.item():.3f}")
```

**Output:**
```
loss=9.0, dL/dw=-12.0, dL/db=-6.0
w=2.009, b=0.974
```

🎉 **Exactly wahi numbers** jo L2-CH04 me haath se (−12, −6) aur `Value` class se (w = 2.009, b = 0.974) aaye the! Tumhara mini-autograd aur PyTorch ek hi kaam kar rahe hain. Ab tumhe pata hai `backward()` ke andar kya hota hai, ye bahut kam log jaante hain. 😎

### 🐛 Bug dhundho

```python
for step in range(200):
    loss = ((w * xs + b - ys) ** 2).sum()
    loss.backward()
    w = w - 0.01 * w.grad        # 🤔
```

Doosre step pe `w.grad` `None` aata hai aur crash! Kyun? `w = w - ...` ne **naya tensor** banaya jo graph ka hissa hai (leaf nahi), aur uska `.grad` nahi bharta. Fix: `with torch.no_grad(): w -= 0.01 * w.grad` (in-place update), ya sabse best: **optimizer** use karo (Day 3). ✅

### 🧪 Khud karo (Mission)

- [ ] `w.grad.zero_()` wali lines hata ke training chalao. w aur b kahan pahunche? 💥
- [ ] `f(x) = x³ + 2x` ka derivative x = 2 pe autograd se nikaalo aur formula (3x² + 2 = 14) se match karo
- [ ] `with torch.no_grad(): z = w * 2` ke baad `z.requires_grad` print karo. Kya aaya?
- [ ] 🌶️ Vector ke liye: `x = torch.randn(3, requires_grad=True); y = (x ** 2).sum(); y.backward()`. `x.grad` = `2 * x` hai? Verify karo

> 💡 **Pro tip:** Inference (prediction) ke waqt hamesha `with torch.no_grad():` (ya naya `torch.inference_mode()`) use karo. Graph nahi banta, to memory aadhi aur speed zyada. Production APIs me ye bhoolna = GPU memory jaldi khatam! 🚨

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH06 2 "autograd, requires_grad, no_grad, zero_grad"` 🔥

---

## 📅 Day 3: `nn.Module`, Loss, Optimizer aur Training Loop 🏋️

### 📖 Samjho

**`nn.Module`** = PyTorch me har model ka base class (L1-CH06 OOP yaad hai? Isliye framework class-based hain!).
- `__init__` me layers banao (`nn.Linear`, `nn.ReLU`, ...)
- `forward(self, x)` me batao data kaise bahega
- `model.parameters()` = saare weights, optimizer ko do
- `model(x)` likho, `forward` apne aap chalta hai (`model.forward(x)` seedha mat likho)

**`nn.Sequential`** = layers ki simple line, jab koi fancy logic na ho.

**Common layers aur losses:**

| Cheez | Kya hai |
|---|---|
| `nn.Linear(in, out)` | `x @ W.T + b` (L2-CH05 ki layer) |
| `nn.ReLU()`, `nn.GELU()` | Activations |
| `nn.Dropout(p)` | Dropout (sirf `train()` mode me) |
| `nn.Flatten()` | Image (28×28) → vector (784) |
| `nn.MSELoss()` | Regression |
| `nn.BCEWithLogitsLoss()` | Binary classification (sigmoid andar hai!) |
| `nn.CrossEntropyLoss()` | Multi-class (**softmax andar hai!**, labels `long` dtype) |

⚠️ **Sabse common galti:** `CrossEntropyLoss` ko softmax ke baad wali probabilities dena. **Galat!** Ise raw **logits** (aakhri `Linear` ka output) do. Ye andar khud log-softmax karta hai (numerically stable). Softmax do baar = training kharab. 🐛

**Optimizers:**
- `torch.optim.SGD(params, lr=0.1, momentum=0.9)`: classic
- `torch.optim.Adam(params, lr=1e-3)`: **default choice**, adaptive lr per parameter
- `torch.optim.AdamW(...)`: Adam + sahi weight decay (**Transformers/LLMs ka standard**)

**Training loop: 5 lines jo har PyTorch project me hoti hain** 🙏:
```python
logits = model(X)              # 1) forward
loss = loss_fn(logits, y)      # 2) loss
optimizer.zero_grad()          # 3) purane gradients saaf
loss.backward()                # 4) backward
optimizer.step()               # 5) update
```
Inhe ratt lo. Seriously. L3-CH09 me LLM fine-tune karte waqt bhi yahi 5 lines hongi. 🔥

### 💻 Code karo

L2-CH05 ka XOR, ab PyTorch me (compare karo kitna chhota hai!):

```python
import torch
from torch import nn

torch.manual_seed(0)
X = torch.tensor([[0., 0.], [0., 1.], [1., 0.], [1., 1.]])
y = torch.tensor([0, 1, 1, 0])                       # XOR, class labels (long)

class XORNet(nn.Module):
    def __init__(self, hidden=8):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(2, hidden),
            nn.ReLU(),
            nn.Linear(hidden, 2),          # 2 classes → 2 logits (softmax NAHI lagana!)
        )

    def forward(self, x):
        return self.net(x)

model = XORNet()
loss_fn = nn.CrossEntropyLoss()            # andar softmax + log + NLL
optimizer = torch.optim.Adam(model.parameters(), lr=0.05)
print("Parameters:", sum(p.numel() for p in model.parameters()))

for epoch in range(201):
    logits = model(X)                      # 1) forward
    loss = loss_fn(logits, y)              # 2) loss
    optimizer.zero_grad()                  # 3) purane gradients saaf
    loss.backward()                        # 4) backward
    optimizer.step()                       # 5) update
    if epoch % 50 == 0:
        print(f"epoch {epoch:>3}: loss={loss.item():.4f}")

with torch.no_grad():
    pred = model(X).argmax(dim=1)
print("Predictions:", pred.tolist(), "| Target:", y.tolist())
```

**Output** (PyTorch version ke hisaab se loss ke numbers thode alag ho sakte hain):
```
Parameters: 42
epoch   0: loss=0.6872
epoch  50: loss=0.0076
epoch 100: loss=0.0012
epoch 150: loss=0.0008
epoch 200: loss=0.0005
Predictions: [0, 1, 1, 0] | Target: [0, 1, 1, 0]
```

L2-CH05 me ~30 lines ka NumPy backward + update, yahan `loss.backward()` + `optimizer.step()`. Aur Adam ne 50 epochs me hi loss 0.0076 kar diya (humare plain GD ko 1000+ lage the). ⚡

**Parameters 42 kaise?** Layer 1: 2×8 + 8 = 24. Layer 2: 8×2 + 2 = 18. Total 42. ✅ (L2-CH05 wala counting!)

### 🧪 Khud karo (Mission)

- [ ] `nn.Sequential` ki jagah `__init__` me `self.fc1`, `self.fc2` banao aur `forward` me khud jodo (`torch.relu(self.fc1(x))`)
- [ ] Adam ki jagah `torch.optim.SGD(model.parameters(), lr=0.5)` lagao. Kitne epochs lage?
- [ ] Galti se `model` ke end me `nn.Softmax(dim=1)` jodo aur train karo. Loss kaisa bartaav karta hai? (Softmax do baar ka nuksaan dekho)
- [ ] 🌶️ L2-CH03 ka `load_deliveries()` data lo (numeric features, scaled), aur PyTorch me 2-layer network se `is_late` predict karo (`BCEWithLogitsLoss`, output 1 logit). sklearn ke logistic se compare karo

> 💡 **Fun fact:** PyTorch 2.x me `torch.compile(model)` ek line hai jo model ko optimize karke kai cases me training tez kar deti hai. Basics pakke hone ke baad try karna! 🚀

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH06 3 "nn.Module, CrossEntropyLoss, Adam, training loop"` 🔥

---

## 📅 Day 4: Dataset, DataLoader aur train/eval mode 📦

### 📖 Samjho

Asli data 4 rows nahi, **lakhon images** hota hai. Sab ek saath GPU memory me nahi aata. Isliye:

**`Dataset`** = "mujhe i-th example do." Sirf 2 methods:
- `__len__(self)` → kitne examples
- `__getitem__(self, idx)` → `(features, label)` ek example

**`DataLoader`** = Dataset ko **mini-batches** me baantne wala waiter 🍽️:
- `batch_size=64` → ek baar me 64 examples
- `shuffle=True` → har epoch naya order (**training** ke liye; test ke liye `False`)
- `num_workers=2` → background me data load (tez)

**Ready-made datasets:** `torchvision.datasets` (images: MNIST, FashionMNIST, CIFAR10), Hugging Face `datasets` (text, L3).

**FashionMNIST** 👕👟: 70,000 chhoti (28×28) black-and-white photos, 10 classes: T-shirt, Trouser, Pullover, Dress, Coat, Sandal, Shirt, Sneaker, Bag, Ankle boot. MNIST (digits) ka "thoda mushkil" bhai, beginners ke liye perfect benchmark.

**`model.train()` vs `model.eval()`** ⚠️ (interview me pakka poochha jaata hai):

| | `model.train()` | `model.eval()` |
|---|---|---|
| Dropout | ON (random neurons band) | OFF |
| BatchNorm | Batch ke stats use + update | Saved running stats |
| Kab | Training loop | Validation, test, production inference |

`eval()` gradients band **nahi** karta! Uske liye `torch.no_grad()` alag se chahiye. Dono saath use karo. 🔑

### 💻 Code karo

Pehle apna custom Dataset (L2-CH03 jaise tabular data ke liye yahi pattern):

```python
import torch
from torch.utils.data import DataLoader, Dataset


class DeliveryDataset(Dataset):
    """Har item = (features tensor, label). PyTorch ko bas __len__ aur __getitem__ chahiye."""

    def __init__(self, n=10):
        g = torch.Generator().manual_seed(0)
        self.X = torch.rand(n, 3, generator=g)          # 3 features
        self.y = (self.X.sum(dim=1) > 1.5).long()       # label

    def __len__(self):
        return len(self.X)

    def __getitem__(self, idx):
        return self.X[idx], self.y[idx]


ds = DeliveryDataset(n=10)
print("Dataset size:", len(ds))
x0, y0 = ds[0]
print("Item 0:", x0.shape, y0.item())

loader = DataLoader(ds, batch_size=4, shuffle=False)
for i, (xb, yb) in enumerate(loader):
    print(f"batch {i}: X {tuple(xb.shape)}, y {yb.tolist()}")
```

**Output:**
```
Dataset size: 10
Item 0: torch.Size([3]) 0
batch 0: X (4, 3), y [0, 0, 1, 0]
batch 1: X (4, 3), y [0, 1, 0, 1]
batch 2: X (2, 3), y [1, 0]
```

10 examples, batch 4 → 3 batches, aakhri chhota (2). DataLoader ne apne aap tensors ko "stack" karke batch bana diya. ✅

Ab `train()` vs `eval()` ka saboot, aur model save/load:

```python
import torch
from torch import nn

model = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Dropout(0.5), nn.Linear(8, 2))
x = torch.ones(1, 4)

model.train()                       # dropout ON
torch.manual_seed(0)
a = model(x)
b = model(x)
print("train mode, same input, same output?", torch.allclose(a, b))

model.eval()                        # dropout OFF
with torch.no_grad():
    c = model(x)
    d = model(x)
print("eval mode,  same input, same output?", torch.allclose(c, d))

sd = model.state_dict()
print("state_dict keys:", list(sd.keys()))
torch.save(sd, "model.pt")
new_model = nn.Sequential(nn.Linear(4, 8), nn.ReLU(), nn.Dropout(0.5), nn.Linear(8, 2))
new_model.load_state_dict(torch.load("model.pt", weights_only=True))
new_model.eval()
with torch.no_grad():
    print("loaded model same output?", torch.allclose(new_model(x), c))
```

**Output:**
```
train mode, same input, same output? False
eval mode,  same input, same output? True
state_dict keys: ['0.weight', '0.bias', '3.weight', '3.bias']
loaded model same output? True
```

- Train mode me **same input, alag output** (dropout ka random mask). Eval me stable. Production me `eval()` bhoole to users ko random jawab! 🎲
- **`state_dict`** = sirf weights ka dict (layer ka naam → tensor). Index `3` kyunki Dropout (index 2) ke koi weights nahi hote.
- Save karne ka **sahi tarika**: `torch.save(model.state_dict(), ...)` + load me pehle same architecture banao, phir `load_state_dict`. `weights_only=True` sirf tensors load karta hai, arbitrary code nahi (pickle security, L2-CH03 wali warning yaad hai?). 🔒

**FashionMNIST load karna** (`pip install torchvision`; Colab me pehle se hai):

```python
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

tfm = transforms.ToTensor()                         # image → tensor (0-1), shape (1, 28, 28)
train_ds = datasets.FashionMNIST("data", train=True, download=True, transform=tfm)
test_ds = datasets.FashionMNIST("data", train=False, download=True, transform=tfm)

train_loader = DataLoader(train_ds, batch_size=64, shuffle=True)
test_loader = DataLoader(test_ds, batch_size=256, shuffle=False)

images, labels = next(iter(train_loader))
print(len(train_ds), len(test_ds), images.shape, labels[:8].tolist())
print(train_ds.classes)
```

**Output (example; labels shuffle ki wajah se alag honge):**
```
60000 10000 torch.Size([64, 1, 28, 28]) [9, 0, 0, 3, 0, 2, 7, 2]
['T-shirt/top', 'Trouser', 'Pullover', 'Dress', 'Coat', 'Sandal', 'Shirt', 'Sneaker', 'Bag', 'Ankle boot']
```

Shape `(64, 1, 28, 28)` = (batch, channels, height, width). Black-and-white = 1 channel. Colour images me 3 (RGB). 🎨

### 🧪 Khud karo (Mission)

- [ ] `matplotlib` se ek batch ki pehli 8 images unke class naam ke saath dikhao (`plt.imshow(img.squeeze(), cmap="gray")`) 👕
- [ ] `DeliveryDataset` ko L2-CH03 ke `load_deliveries()` (numeric columns) se bharo. Pandas → `torch.tensor(df.values, dtype=torch.float32)`
- [ ] `DataLoader(..., shuffle=True)` ko do baar iterate karo. Pehla batch same aaya?
- [ ] 🌶️ `torch.utils.data.random_split(train_ds, [50000, 10000])` se validation set banao (Boss Fight me kaam aayega!)

> 💡 **Pro tip:** Naye dataset pe sabse pehle **ek batch nikaal ke shape aur labels print karo**, aur kuch examples **plot karo**. Data me galti (galat labels, galat shape) model ki galti se pehle pakdo. "Look at your data" Karpathy ka sabse famous advice hai. 👀

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH06 4 "Dataset, DataLoader, train vs eval, state_dict"` 🔥

---

## 📅 Day 5: FashionMNIST classifier, GPU pe 👕🚀

### 📖 Samjho

Ab sab jodte hain: data → model → training loop (with batches) → validation → save. Ye **template** tum L3 me har jagah reuse karoge.

**Professional training script ke hisse:**
1. `device` setup, `torch.manual_seed` (reproducibility)
2. Data + DataLoaders (train shuffle, test no shuffle)
3. Model `.to(device)`
4. `train_one_epoch()` function: `model.train()`, batch loop, **har batch `.to(device)`**
5. `evaluate()` function: `model.eval()` + `torch.no_grad()`, accuracy
6. Epoch loop, har epoch ke baad metrics print
7. Best model ka `state_dict` save (validation ke hisaab se)

**Model:** simple MLP: Flatten (784) → Linear(256) → ReLU → Dropout → Linear(128) → ReLU → Linear(10). Ye ~85-89% tak jaata hai. **CNN** (Convolutional Neural Network, images ke liye khaas layers jo "patterns" dhundhti hain) ~90%+ deta hai; bonus me try karna.

**Accuracy ka hisaab:** `logits.argmax(dim=1)` = sabse bade logit wali class = prediction. `(pred == y).sum()` = sahi wale.

### 💻 Code karo

`projects/ch06-pytorch/train_fashion.py` (Colab pe GPU ke saath chalao; CPU pe bhi chalega, bas dheere):

```python
import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

torch.manual_seed(42)
device = "cuda" if torch.cuda.is_available() else "cpu"
print("Device:", device)

tfm = transforms.ToTensor()
train_ds = datasets.FashionMNIST("data", train=True, download=True, transform=tfm)
test_ds = datasets.FashionMNIST("data", train=False, download=True, transform=tfm)
train_loader = DataLoader(train_ds, batch_size=64, shuffle=True)
test_loader = DataLoader(test_ds, batch_size=256)


class FashionMLP(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Flatten(),                       # (B, 1, 28, 28) → (B, 784)
            nn.Linear(784, 256), nn.ReLU(), nn.Dropout(0.2),
            nn.Linear(256, 128), nn.ReLU(),
            nn.Linear(128, 10),                 # 10 classes ke logits
        )

    def forward(self, x):
        return self.net(x)


def train_one_epoch(model, loader, loss_fn, optimizer):
    model.train()
    total_loss = 0.0
    for X, y in loader:
        X, y = X.to(device), y.to(device)       # ⚠️ data bhi same device pe
        logits = model(X)
        loss = loss_fn(logits, y)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        total_loss += loss.item() * len(X)
    return total_loss / len(loader.dataset)


@torch.no_grad()                                 # poore function me gradients band
def evaluate(model, loader):
    model.eval()
    correct = 0
    for X, y in loader:
        X, y = X.to(device), y.to(device)
        correct += (model(X).argmax(dim=1) == y).sum().item()
    return correct / len(loader.dataset)


model = FashionMLP().to(device)
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

best_acc = 0.0
for epoch in range(1, 11):
    train_loss = train_one_epoch(model, train_loader, loss_fn, optimizer)
    test_acc = evaluate(model, test_loader)
    if test_acc > best_acc:
        best_acc = test_acc
        torch.save(model.state_dict(), "fashion_mlp.pt")   # 💾 best model
    print(f"epoch {epoch:>2} | train_loss={train_loss:.4f} | test_acc={test_acc:.4f}")

print(f"Best test accuracy: {best_acc:.4f}")
```

**Output (example; GPU/CPU aur versions ke hisaab se numbers thode alag honge):**
```
Device: cuda
epoch  1 | train_loss=0.5303 | test_acc=0.8401
epoch  2 | train_loss=0.3843 | test_acc=0.8550
...
epoch 10 | train_loss=0.2290 | test_acc=0.8840
Best test accuracy: 0.8840
```

🎉 ~88% accuracy, 10 epochs, ek simple MLP se! Colab T4 GPU pe ye kuch minute ka kaam hai.

⚠️ **Imaandari ka note:** upar humne "best model" **test set** dekh ke chuna. Ye L1-CH16 wala chhota leakage hai! Boss Fight me sahi tarika karna: train se ek **validation** set alag karo, best model validation se chuno, test sirf end me ek baar. 🕵️

**Saved model se prediction (inference):**

```python
import torch
from torchvision import datasets, transforms

model = FashionMLP()                                          # same architecture
model.load_state_dict(torch.load("fashion_mlp.pt", map_location="cpu", weights_only=True))
model.eval()

test_ds = datasets.FashionMNIST("data", train=False, download=True, transform=transforms.ToTensor())
image, label = test_ds[0]
with torch.no_grad():
    probs = torch.softmax(model(image.unsqueeze(0)), dim=1)[0]   # unsqueeze: (1,28,28) → (1,1,28,28) batch
pred = probs.argmax().item()
print(f"Asli: {test_ds.classes[label]} | Model: {test_ds.classes[pred]} ({probs[pred]:.1%})")
```

`map_location="cpu"`: GPU pe train hua model laptop (CPU) pe load karna ho to zaroori. Aur `softmax` yahan sirf **insaan ke padhne ke liye** probability banane ko; training me nahi lagaya tha. ✅

**PyTorch ki common errors aur ilaaj** 🩺:

| Error (short) | Matlab | Ilaaj |
|---|---|---|
| `Expected all tensors to be on the same device` | Model GPU pe, data CPU pe (ya ulta) | `X, y = X.to(device), y.to(device)` |
| `mat1 and mat2 shapes cannot be multiplied (64x784 and 512x10)` | Layer ka `in_features` galat | Shapes print karo, `nn.Flatten()` bhoole? |
| `expected scalar type Long but found Float` | CrossEntropy ke labels float hain | `y.long()` |
| `expected scalar type Float but found Double` | NumPy se float64 aaya | `.float()` |
| `CUDA out of memory` | Batch/model GPU ke liye bada | Batch size ghatao, `torch.no_grad()` eval me |
| Loss `nan` | lr bada, log(0), bad data | lr ghatao, data check |

### 🧪 Khud karo (Mission)

- [ ] Script Colab pe GPU ke saath chalao aur har epoch ka time note karo. Phir CPU runtime pe. Kitna farak? ⏱️
- [ ] Dropout hata ke aur 20 epochs chala ke dekho: train loss aur test accuracy ka gap badha? (Overfitting!)
- [ ] Test set pe **confusion matrix** banao (sklearn `confusion_matrix`). Model sabse zyada kin do classes me confuse hota hai? (Spoiler: Shirt vs T-shirt/Coat/Pullover 👕🧥)
- [ ] 🌶️ Ek chhota **CNN** banao: `nn.Conv2d(1, 32, 3, padding=1) → ReLU → MaxPool2d(2) → Conv2d(32, 64, 3, padding=1) → ReLU → MaxPool2d(2) → Flatten → Linear(64*7*7, 10)`. Accuracy 90%+ gayi?

> 💡 **Pro tip:** Training lambi ho to har epoch ke baad **checkpoint** save karo: `torch.save({"model": model.state_dict(), "optimizer": optimizer.state_dict(), "epoch": epoch}, "ckpt.pt")`. Colab disconnect ho jaaye (hota hai! 😅) to wahin se resume. Google Drive me save karo taaki session khatam hone pe file na ude.

✅ **Day 5 done?** → `python tracker/progress.py log L2-CH06 5 "FashionMNIST training loop, GPU, eval, checkpoint"` 🔥

---

## 📝 Complete Revision Notes

> PyTorch ka poora toolkit ek page me. 🔥

### 1. Tensors
- `torch.tensor`, `zeros`, `ones`, `randn`, `arange`; `.shape`, `.dtype`, `.device`, `.item()`, `.tolist()`.
- NumPy jaisa: broadcasting, `@`, `reshape/view`, `dim=` (NumPy ka `axis`).
- dtypes: `float32` (default), `long` (class labels), `float16/bfloat16` (bade models).
- `torch.from_numpy` (float64 aata hai → `.float()`), `.numpy()` (sirf CPU tensor).
- Device: `"cuda"` / `"mps"` / `"cpu"`; `.to(device)`; model aur data same device.

### 2. Autograd
- `requires_grad=True` → graph track; `loss.backward()` → `.grad` bharta hai.
- Gradients accumulate → `optimizer.zero_grad()` har step.
- `torch.no_grad()` / `torch.inference_mode()`: update aur inference me graph nahi.

### 3. Model, loss, optimizer
- `class M(nn.Module)`: `__init__` me layers, `forward` me flow; `model(x)` call karo.
- `nn.Sequential`, `nn.Linear`, `nn.ReLU`, `nn.Dropout`, `nn.Flatten`.
- Loss: `MSELoss` (regression), `BCEWithLogitsLoss` (binary, logits), `CrossEntropyLoss` (multi-class, **logits + long labels**, softmax mat lagao).
- Optimizer: `Adam(lr=1e-3)` default, `AdamW` (Transformers), `SGD(momentum=0.9)`.
- **5-line loop:** forward → loss → `zero_grad` → `backward` → `step`.

### 4. Data
- `Dataset`: `__len__`, `__getitem__`. `DataLoader(ds, batch_size, shuffle)`.
- `torchvision.datasets.FashionMNIST(..., transform=transforms.ToTensor())`; image shape (B, C, H, W).
- `random_split` se validation set.

### 5. Modes aur saving
- `model.train()` (dropout/BN on) vs `model.eval()` (off); eval + `no_grad` dono.
- Save: `torch.save(model.state_dict(), path)`. Load: same architecture → `load_state_dict(torch.load(path, map_location=..., weights_only=True))`.
- Checkpoint: model + optimizer + epoch.

### Cheat-sheet: training script skeleton

```python
device = "cuda" if torch.cuda.is_available() else "cpu"
model = Model().to(device)
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
for epoch in range(E):
    model.train()
    for X, y in train_loader:
        X, y = X.to(device), y.to(device)
        loss = loss_fn(model(X), y)
        optimizer.zero_grad(); loss.backward(); optimizer.step()
    model.eval()
    with torch.no_grad():
        ...  # validation accuracy
torch.save(model.state_dict(), "best.pt")
```

### ⚠️ Common galtiyan
1. Data ya model `.to(device)` bhoolna → device mismatch error.
2. `CrossEntropyLoss` ko softmax probabilities dena.
3. Labels float me (`long` chahiye).
4. `optimizer.zero_grad()` bhoolna.
5. Evaluation me `model.eval()` ya `torch.no_grad()` bhoolna.
6. Test set se best epoch chunna (validation use karo).
7. Poora model pickle karna (`torch.save(model)`) aur untrusted files load karna.

### 🔑 Yaad rakhne wali 5 baatein
1. Tensor = NumPy + GPU + gradients.
2. `loss.backward()` = tumhara L2-CH04 wala backprop, automatic.
3. 5-line training loop har PyTorch project ki rooh hai.
4. `train()`/`eval()` + `no_grad()`: dono ka kaam alag, dono zaroori.
5. `state_dict` save karo; load pe same architecture + `weights_only=True`.

---

## 🧠 Quiz Time

**Q1.** `torch.tensor([1, 2, 3]).dtype` aur `torch.tensor([1.0, 2.0]).dtype` kya hain?
<details><summary>Answer dekho 👀</summary>

`torch.int64` aur `torch.float32`.
</details>

**Q2.** Training loop me `optimizer.zero_grad()` kyun?
<details><summary>Answer dekho 👀</summary>

PyTorch gradients **accumulate** karta hai (`+=`). Har step se pehle zero na karo to pichle batches ke gradients jud jaate hain aur updates galat ho jaate hain.
</details>

**Q3.** 🐛 Bug dhundho:
```python
model = nn.Sequential(nn.Linear(784, 10), nn.Softmax(dim=1))
loss_fn = nn.CrossEntropyLoss()
```
<details><summary>Answer dekho 👀</summary>

`CrossEntropyLoss` andar khud log-softmax lagata hai; model ke end me `Softmax` = softmax do baar → gradients chhote, training dheemi/kharab. `nn.Softmax` hata do, raw logits do.
</details>

**Q4.** `model.eval()` kya karta hai aur kya **nahi** karta?
<details><summary>Answer dekho 👀</summary>

Karta hai: Dropout band, BatchNorm saved stats use. **Nahi** karta: gradient tracking band. Uske liye `torch.no_grad()` alag se.
</details>

**Q5.** Input batch shape `(32, 1, 28, 28)` hai aur pehli layer `nn.Linear(784, 128)`. Beech me kya chahiye?
<details><summary>Answer dekho 👀</summary>

`nn.Flatten()` → (32, 784). Warna error: `mat1 and mat2 shapes cannot be multiplied`.
</details>

**Q6.** GPU pe train kiya model laptop pe load karte waqt error aa raha hai. Fix?
<details><summary>Answer dekho 👀</summary>

`torch.load(path, map_location="cpu", weights_only=True)` aur phir `model.load_state_dict(...)`.
</details>

**Q7.** Output kya hoga?
```python
import torch
x = torch.tensor(2.0, requires_grad=True)
y = x ** 2 + 3 * x
y.backward()
print(x.grad.item())
```
<details><summary>Answer dekho 👀</summary>

`7.0`. dy/dx = 2x + 3 = 2(2) + 3 = 7.
</details>

---

## 👾 Boss Fight: "Fashion Police": FashionMNIST classifier >85% 👮‍♀️👗

**Mission:** Ek saaf, reproducible PyTorch project banao jo FashionMNIST pe **>85% test accuracy** de, validation se model chune, aur ek mini prediction demo de.

**Steps:**
1. Structure:
   ```
   projects/ch06-pytorch/
   ├── README.md
   ├── requirements.txt       # torch, torchvision (versions pin)
   ├── model.py               # FashionMLP (aur bonus FashionCNN)
   ├── train.py               # train/val split, training, best checkpoint
   ├── evaluate.py            # test accuracy + confusion matrix + galat examples
   └── predict.py             # ek image index → class + probability
   ```
2. `train.py`: `random_split` se 55k train / 5k validation. `torch.manual_seed(42)`. Har epoch: train loss, val accuracy. **Best val** pe `state_dict` save.
3. `evaluate.py`: best model load (`weights_only=True`), test set pe **ek baar** accuracy, confusion matrix plot, aur 8 galat predictions ki images (asli vs predicted label).
4. `predict.py`: `python predict.py --index 123` → class + top-3 probabilities.
5. Loss/accuracy curves (train loss, val acc vs epoch) README me.
6. README: device (Colab GPU?), epochs, time, final test accuracy, sabse confusing classes aur kyun (photos ke saath).

**Done ki pehchaan (acceptance criteria):**
- [ ] Test accuracy **> 85%**
- [ ] Model selection validation pe, test sirf ek baar
- [ ] Same seed pe dobara chalane se same-ish results (reproducible)
- [ ] `model.eval()` + `torch.no_grad()` evaluation/prediction me
- [ ] Device-agnostic code (CPU aur GPU dono pe chale)
- [ ] Confusion matrix + galat examples README me

**🌶️ Bonus:** CNN se **90%+**; aur model ko L2-CH03 jaisa FastAPI `/predict` endpoint pe serve karo (28×28 image upload → class). 🌶️🌶️

> Commit karo: `git add projects/ch06-pytorch && git commit -m "Boss fight: Fashion Police PyTorch classifier" && git push` (dataset folder `data/` ko `.gitignore` me daalo!)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| PyTorch ka training loop samjhao. | Forward (logits) → loss → `zero_grad` → `backward` (autograd) → `optimizer.step`; epochs × batches; validation `eval()` + `no_grad`. |
| `model.eval()` vs `torch.no_grad()`? | `eval()` layers ka behaviour badalta hai (dropout off, BN running stats); `no_grad()` autograd graph banana band karta hai (memory/speed). Inference me dono. |
| `CrossEntropyLoss` ko kya input chahiye? | Raw logits (B, C) aur integer class labels (B,) `long` dtype; andar log-softmax + NLL. |
| Adam vs SGD? | Adam: per-parameter adaptive lr + momentum, jaldi converge, default choice. SGD + momentum: kabhi-kabhi behtar generalization (vision me), tuning zyada. LLMs me AdamW. |
| `state_dict` kya hai? Model kaise save karte ho? | Layer naam → parameter tensors ka dict. `torch.save(model.state_dict())`, load me same class + `load_state_dict`. Poora model pickle karna fragile aur unsafe. |
| GPU memory khatam ho jaaye to? | Batch size ghatao, mixed precision (`torch.autocast`), gradient accumulation, eval me `no_grad`, chhota model, gradient checkpointing. |
| `view` vs `reshape`? | `view` contiguous memory pe hi chalta hai (copy nahi); `reshape` zaroorat pe copy kar leta hai. Doubt ho to `reshape`. |

---

## 🌍 Real Duniya me

- **Open-source LLMs:** Llama, Mistral, Qwen, Gemma, sab ka reference code PyTorch me; Hugging Face `transformers` ki models andar se `nn.Module` hain (L3-CH08). Tumhara 5-line loop hi unki fine-tuning ki neev hai (L3-CH09). 🦙
- **Research → production:** Research teams PyTorch me prototype karti hain; production me `torch.compile`, ONNX export, TorchServe/vLLM jaise servers (L4-CH05) ya quantization (L3-CH08).
- **Computer vision in India:** Retail shelf monitoring, document scanning (Aadhaar/PAN OCR, KYC), agriculture (crop disease photos), sab CNN/vision transformers pe, PyTorch me.
- **GPU economics:** Companies ke liye GPU time sabse bada AI kharcha hai. Batch size, mixed precision, `no_grad` jaise chhote choices = lakhon ki bachat. 💸

---

## 📚 Free Resources

- **PyTorch official "Learn the Basics" tutorial** (FashionMNIST hi use karta hai!): https://pytorch.org/tutorials/beginner/basics/intro.html
- **PyTorch docs** (`torch.nn`, `torch.optim`, `torch.utils.data`): https://pytorch.org/docs/stable/index.html
- **Andrej Karpathy, "Neural Networks: Zero to Hero"** (makemore videos PyTorch me): https://karpathy.ai/zero-to-hero.html
- **Dive into Deep Learning (d2l.ai)**, PyTorch version, free: https://d2l.ai/
- **fast.ai, "Practical Deep Learning for Coders"** (free course, PyTorch pe based): https://course.fast.ai/
- **Google Colab** (free GPU notebooks): https://colab.research.google.com/
- **Daniel Bourke, "Learn PyTorch for Deep Learning"** (free online book/course; "learnpytorch.io" search karein)

---

## ✅ Chapter Checklist

- [ ] Tensors banana, shapes, dtypes, NumPy interop
- [ ] Device setup aur `.to(device)`; Colab GPU chalaya
- [ ] Autograd: `requires_grad`, `backward`, `.grad`, `zero_grad`, `no_grad`
- [ ] `nn.Module` class with `__init__` + `forward`
- [ ] `CrossEntropyLoss` (logits + long labels), Adam/AdamW/SGD
- [ ] 5-line training loop yaad hai
- [ ] `Dataset` + `DataLoader`, FashionMNIST load
- [ ] `train()` vs `eval()` + `no_grad`
- [ ] `state_dict` save/load (`weights_only=True`, `map_location`)
- [ ] Boss Fight: Fashion Police >85% GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🔥 TORCH BEARER  UNLOCKED!  🎉
   +200 XP  ·  Chapter L2-CH06 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH06
git add . && git commit -m "Complete L2-CH06: PyTorch Basics" && git push
```

## ⏭️ Agle Chapter me...

Model train karna aa gaya! 🔥 Ab thoda dimaag ko DSA ka workout dete hain. Tumne abhi `DataLoader` me batches ki **queue** dekhi, `nn.Sequential` me layers ki **chain** dekhi... ye sab andar se kaunse data structures hain? Agle chapter me **Linked Lists, Stacks aur Queues**: train ke coaches, plates ka dher aur ticket ki line, aur 10 interview classics! 🔗🍽️🎫

👉 [L2-CH07: DSA 3: Linked List Stack Queue](ch07-dsa-linked-list-stack-queue.md)

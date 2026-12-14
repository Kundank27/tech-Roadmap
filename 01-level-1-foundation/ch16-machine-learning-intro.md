# 🤖 L1-CH16: Machine Learning ka Intro

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🤖 ML Rookie · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Samjhana ki ML "rules likhne" se alag kaise hai, supervised/unsupervised/self-supervised/RL me fark karna, data ko train/val/test me sahi tarike se baantna, overfitting pakadna, aur accuracy/precision/recall/F1 se model ko imaandari se judge karna. Plus apna pehla scikit-learn model!
> 📌 **Pehle ye aana chahiye:** [L1-CH13: Math 2: Probability aur Statistics](ch13-math-probability-statistics.md), [L1-CH12: Math 1: Vectors aur Matrices](ch12-math-vectors-matrices.md)

---

## 🎬 Kahani: Mummy ki "andaze wali" daal 🍲

Tum mummy se poochte ho: "Daal me namak kitna daalti ho?" Jawab: "**Andaze se**, beta." 🤷‍♀️

Unke paas koi written rule nahi hai. 25 saal me hazaron baar daal banayi, kabhi zyada namak hua to papa ne bola, kabhi kam hua to dadi ne. Har feedback se andaza thoda behtar hua. Ab bina naape perfect daal banti hai.

Ab socho tumhe computer ko **spam email** pehchaanna sikhana hai. Tum rules likhna shuru karte ho:
- "FREE" likha ho → spam
- "lottery" likha ho → spam
- "Click here" → spam...

Spammers "FR3E" likhne lagte hain. Tum naya rule likhte ho. Wo "Fr.ee" likhte hain. 😩 Ye kabhi khatam nahi hoga.

**Machine Learning** mummy wala tarika hai: computer ko **hazaron examples** do ("ye spam tha, ye nahi tha") aur use **khud pattern seekhne** do. Rules hum nahi likhte, **data likhta hai**. 📊

Aur jo ChatGPT/Claude tum use karte ho? Wo bhi ML hi hai, bas bahut, bahut bada. Is chapter me hum yahi seekhenge: ML kya hai, kaise seekhta hai, aur kaise pata karein ki wo sach me seekha ya bas **ratta maara**. 🧠

---

## 📅 Day 1: Rules vs ML, aur ML ke 4 type 🗺️

### 📖 Samjho

**Traditional programming:**
```
Rules + Data  →  Answer
```

**Machine Learning:**
```
Data + Answers (examples)  →  Rules (model)
```

**Model** = wo "seekha hua function" jo naye input pe answer deta hai. Training ke baad model ke andar numbers hote hain (weights/parameters), jaise mummy ke dimaag me "andaza". 🧠

**Learning** asal me kya hai? **Bahut saare possible rules me se wo dhundhna jo examples pe sabse kam galti kare.** Bas itna hi! Aaj ke code me tum ise khud dekhoge.

**ML ke 4 type:**

| Type | Data kaisa | Kya seekhta hai | Example | Real life analogy |
|---|---|---|---|---|
| **Supervised** | Input + sahi answer (label) | Input → label | Spam/not spam, ghar ki keemat | Teacher answer key ke saath padhata hai 👩‍🏫 |
| **Unsupervised** | Sirf input, koi label nahi | Chhupe groups/patterns | Customers ke groups (clustering) | Bina bataye kapde rang ke hisaab se alag karna 👕 |
| **Self-supervised** | Raw data, label data se hi banta hai | Data ka agla/chhupa hissa | **LLM pretraining: agla token predict karo** | Kitaab ki line padho, agla word guess karo, palat ke check karo 📖 |
| **Reinforcement (RL)** | Actions + reward/punishment | Kaunsa action zyada reward deta hai | Game khelna, **RLHF** (insaan ki pasand se LLM sudhaarna) | Kutte ko trick sikhana: sahi kiya to biscuit 🐕🍪 |

**Supervised ke do sub-type:**
- **Classification** = category batao (spam/not spam, cat/dog, 0-9 digit). Answer ek "class".
- **Regression** = number batao (ghar ki keemat ₹, kal ka temperature). Answer continuous.

**LLM connection (bahut important!):** 🤖
- ChatGPT/Claude ka pehla stage **self-supervised** hai: internet ka text lo, har jagah "agla token kya hoga?" ka sawal banao. Label (agla word) text me hi hai, kisi insaan ko label nahi karna pada. Isliye trillions of words pe training possible hui.
- Phir **supervised fine-tuning** (achhe sawal-jawab ke examples) aur **RLHF** (insaan do jawab me se behtar chunte hain, model reward se seekhta hai). Ye sab L2-CH11 me detail me.

### 💻 Code karo

Chalo "learning" ko nanga karke dekhte hain. 😄 Students ke padhai ke ghante aur pass/fail diye hain. Hum ek **threshold** rule chahte hain: "agar ghante ≥ T to pass." Rule hum nahi likhenge, **data se dhundhenge**:

```python
# (padhai ke ghante, pass hua? 1 = haan, 0 = nahi)
data = [(1, 0), (2, 0), (2.5, 0), (3, 0), (3.5, 1), (4, 0), (4.5, 1), (5, 1), (6, 1), (7, 1)]

def errors_for(threshold):
    wrong = 0
    for hours, passed in data:
        prediction = 1 if hours >= threshold else 0
        if prediction != passed:
            wrong += 1
    return wrong

# "Learning" = saare possible thresholds try karo, sabse kam galti wala chuno
candidates = [h for h, _ in data]
for t in candidates:
    print(f"threshold {t:>3}: {errors_for(t)} galtiyan")

best = min(candidates, key=errors_for)
print(f"\n🎓 Seekha hua rule: ghante >= {best} → PASS  (galtiyan: {errors_for(best)}/{len(data)})")

new_student = 5.5
print(f"Naya student {new_student} ghante padha → prediction:", "PASS" if new_student >= best else "FAIL")
```

**Output:**
```
threshold   1: 5 galtiyan
threshold   2: 4 galtiyan
threshold 2.5: 3 galtiyan
threshold   3: 2 galtiyan
threshold 3.5: 1 galtiyan
threshold   4: 2 galtiyan
threshold 4.5: 1 galtiyan
threshold   5: 2 galtiyan
threshold   6: 3 galtiyan
threshold   7: 4 galtiyan

🎓 Seekha hua rule: ghante >= 3.5 → PASS  (galtiyan: 1/10)
Naya student 5.5 ghante padha → prediction: PASS
```

🎉 Tumne abhi ek **model train** kiya! Ye ek "decision stump" hai (1 sawal wala decision tree). Asli ML bhi yahi karta hai, bas lakhon features aur arabon parameters ke saath, aur "saare try karo" ki jagah smart tarike (gradient descent, L2-CH04) se.

Notice karo: 3.5 aur 4.5 dono ki 1-1 galti hai. `min` ne pehla (3.5) chuna. Data me noise hai (4 ghante wala fail hua, 3.5 wala pass) to **perfect rule possible hi nahi**. Real data hamesha aisa hi hota hai. 🤷

### 🧪 Khud karo (Mission)

- [ ] Har example ke liye type batao (supervised-classification / supervised-regression / unsupervised / self-supervised / RL): (a) Zomato delivery time predict karna, (b) bank transaction fraud hai ya nahi, (c) Spotify users ke "music taste" groups, (d) BERT ka "masked word" guess karna, (e) robot ka chalna seekhna
- [ ] `data` me 3 naye students jodo aur dekho best threshold badla ya nahi
- [ ] Apni life ke 3 kaam likho jo rules se mushkil hain lekin examples se aasan (jaise "dost ka mood pehchaanna" 😄)
- [ ] 🌶️ Do features ke saath try karo: `(ghante, attendance%)`. Rule: `ghante >= T1 and attendance >= T2`. Saare combinations try karke best `(T1, T2)` dhundho. (Isko **grid search** kehte hain, L2-CH03 me sklearn karega.)

> 💡 **Fun fact:** "Machine Learning" shabd 1959 me Arthur Samuel ne diya tha, jinka program checkers (draughts) khelna khud seekh gaya aur apne banane wale ko hi haraane laga! ♟️

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH16 1 "rules vs ML, 4 types, threshold learning"` 🔥

---

## 📅 Day 2: Features, Labels aur Train/Val/Test split ✂️

### 📖 Samjho

**Vocabulary (ye shabd har ML meeting me sunoge):**

| Shabd | Matlab | Ghar ki keemat example |
|---|---|---|
| **Sample / row** | Ek example | Ek ghar |
| **Feature (X)** | Input jaankari | Area, BHK, locality, floor |
| **Label / target (y)** | Jo predict karna hai | Keemat ₹ |
| **Dataset** | Saare samples | 10,000 ghar |
| **Training** | Model ko data dikha ke seekhwana | `model.fit(X, y)` |
| **Inference / prediction** | Naye input pe answer | `model.predict(new_X)` |

**Feature engineering** = raw data se kaam ki features banana. Jaise "date of birth" se "age", "address" se "distance from metro". Achhe features = achha model, ye ML ki sabse purani sachai hai. 🔧

**Sabse important rule: model ko exam ke sawal pehle se mat dikhao!** 📝

Agar tum model ko jis data pe padhate ho, usi pe test karoge, to wo **ratta** maar ke 100% le aayega. Isliye data ko 3 hisson me baanto:

| Hissa | Kitna (typical) | Kaam | School analogy |
|---|---|---|---|
| **Train** | 60-80% | Model isse seekhta hai | Textbook + homework 📚 |
| **Validation** | 10-20% | Settings (hyperparameters) chunne ke liye | Pre-board / mock test 📝 |
| **Test** | 10-20% | **Sirf ek baar**, end me, final report | Board exam 🎓 |

**Hyperparameter** = wo setting jo tum training se pehle chunte ho (jaise tree ki max depth). Model khud nahi seekhta. Validation set pe best hyperparameter chuno, test ko haath mat lagao.

**Data leakage** 🚨 = test/future ki jaankari chupke se training me ghus jaana. Model kamaal ka dikhta hai, production me fail. Examples:
1. **Target leak:** "fraud predict karna hai" aur feature me "refund_issued_for_fraud" hai. Ye to answer hi hai!
2. **Future leak:** kal ka stock predict karne me kal ka volume feature me daal diya.
3. **Duplicate leak:** same customer ke rows train aur test dono me. Model customer pehchaan gaya, pattern nahi.
4. **Preprocessing leak:** poore data pe average nikaal ke scaling ki, *phir* split kiya. Test ka average train me aa gaya. (Fix: pehle split, phir sirf train pe `fit`, L2-CH03.)

**Stratify:** agar 90% emails normal aur 10% spam hain, to split ke baad bhi dono hisson me yahi ratio rahe. Warna test me galti se spam bahut kam aa sakte hain.

**Baseline** = sabse bewakoof model jo tumhe beat karna hai. Jaise "hamesha sabse common class bolo." Agar tumhara fancy model baseline se behtar nahi, to wo kuch nahi seekha! 🤡

### 💻 Code karo

Pehle bina library ke split, taaki samajh aaye andar kya hota hai:

```python
import random

def train_val_test_split(rows, val=0.2, test=0.2, seed=42):
    rows = rows[:]                    # original mat badlo
    random.Random(seed).shuffle(rows)  # seed = har baar same shuffle (reproducible)
    n = len(rows)
    n_test, n_val = int(n * test), int(n * val)
    test_rows = rows[:n_test]
    val_rows = rows[n_test:n_test + n_val]
    train_rows = rows[n_test + n_val:]
    return train_rows, val_rows, test_rows

emails = [(f"email_{i}", "spam" if i % 5 == 0 else "ham") for i in range(100)]
train, val, test = train_val_test_split(emails)
print("Sizes:", len(train), len(val), len(test))

# Leakage check: koi email do hisson me to nahi?
ids = lambda part: {e for e, _ in part}
print("Overlap train-test:", len(ids(train) & ids(test)))

# Baseline: hamesha "ham" bolo
correct = sum(1 for _, label in test if label == "ham")
print(f"Baseline accuracy (hamesha 'ham'): {correct / len(test):.0%}")
```

**Output:**
```
Sizes: 60 20 20
Overlap train-test: 0
Baseline accuracy (hamesha 'ham'): 65%
```

Dekha? "Hamesha ham bolo" wala bewakoof model bhi **65%** accuracy le aaya. Poore data me 80% ham hai, lekin is shuffle me test set me spam zyada aa gaye. Chhote test set me number bahut upar-neeche hota hai (seed badal ke dekho!). Agar koi bole "mera spam model 85% accurate hai", to tumhara pehla sawal hona chahiye: "**Baseline kya tha?**" 😏

Ab scikit-learn ke saath (ye library L2-CH03 me detail me padhoge). Install: `pip install scikit-learn matplotlib` (ya Google Colab use karo, wahan pehle se hai).

```python
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split

X, y = load_breast_cancer(return_X_y=True)   # 569 patients, 30 features (tumour measurements)
print("X shape:", X.shape, "| y shape:", y.shape)
print("Classes:", np.unique(y).tolist(), "→ 0 = malignant (cancer), 1 = benign")
print("Benign ratio:", round(y.mean(), 3))

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print("Train:", X_train.shape[0], "| Test:", X_test.shape[0])
print("Train benign ratio:", round(y_train.mean(), 3), "| Test benign ratio:", round(y_test.mean(), 3))
```

**Output:**
```
X shape: (569, 30) | y shape: (569,)
Classes: [0, 1] → 0 = malignant (cancer), 1 = benign
Benign ratio: 0.627
Train: 455 | Test: 114
Train benign ratio: 0.626 | Test benign ratio: 0.632
```

`stratify=y` ki wajah se train aur test dono me benign ka ratio ~63% hai. ✅ `X` ek matrix hai (rows = patients, columns = features), L1-CH12 wala matrix yaad hai? 📐

### 🧪 Khud karo (Mission)

- [ ] Ghar ki keemat predict karne ke liye 8 features socho. Unme se kaunsa **leakage** ho sakta hai? (Hint: "registry me likhi final sale price" 😅)
- [ ] `train_val_test_split` me `seed` badal ke 3 baar chalao. Baseline accuracy kitna upar-neeche hoti hai?
- [ ] `stratify=y` hata ke `random_state` 5 alag values pe chalao. Test benign ratio kitna badalta hai?
- [ ] 🌶️ **Time-series split:** agar data dates wala hai (daily sales), to random shuffle kyun galat hai? Pehle 80% dino pe train, aakhri 20% pe test karne wala function likho.

> 💡 **Pro tip:** Kaggle competitions me sabse zyada "too good to be true" scores leakage ki wajah se hote hain. Real job me jab model 99% de, celebrate karne se pehle **leakage dhundho**. 🕵️

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH16 2 "features, labels, split, leakage, baseline"` 🔥

---

## 📅 Day 3: Overfitting, Underfitting aur Bias-Variance 🎯

### 📖 Samjho

Teen students, ek exam: 📚

| Student | Kaise padha | Mock test (train) | Board exam (test) | ML term |
|---|---|---|---|---|
| **Pappu** | Bas "sab ka answer C" | 40% | 40% | **Underfitting** (bahut simple) |
| **Ratta Ram** | Pichle saal ke paper ke answers ratt liye | 100% 😎 | 55% 😱 | **Overfitting** (yaad kiya, samjha nahi) |
| **Samjhdar Simran** | Concepts samjhe, practice ki | 92% | 90% | **Good fit** ✅ |

- **Underfitting** = model itna simple hai ki training data ka pattern bhi nahi pakad paaya. Train aur test **dono** kharab.
- **Overfitting** = model ne training data ka **noise bhi ratt liya**. Train bahut achha, test kharab. **Gap** bada.
- **Goal** = generalization: naye, unseen data pe achha karna.

**Bias vs Variance** 🎯 (dartboard socho):
- **High bias** = har baar ek hi galat jagah teer (model ki soch hi galat/simple) → underfitting.
- **High variance** = teer har jagah bikhre (data thoda badla to model bahut badal gaya) → overfitting.
- Simple model → bias zyada, variance kam. Complex model → bias kam, variance zyada. Beech ka **sweet spot** dhundhna hai. Isko **bias-variance tradeoff** kehte hain. ⚖️

**Overfitting ke ilaaj:**
- Zyada data laao 📈
- Model simple karo (tree ki depth kam, kam features)
- **Regularization** (complex hone pe penalty, L2-CH03/05)
- Early stopping (neural nets, L2-CH05)
- Cross-validation se imaandari se check karo (L2-CH03)

**Decision tree** kya hai? 20 questions game jaisa 🌳: "Tumour ka size > 15 hai? Haan → texture > 20? ..." Har sawal data ko do hisson me baantta hai. `max_depth` = kitne sawal tak ja sakta hai. Depth bahut zyada → har patient ke liye alag rasta → ratta!

### 💻 Code karo

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

for depth in [1, 3, None]:          # None = jitna chahe utna gehra (koi limit nahi)
    model = DecisionTreeClassifier(max_depth=depth, random_state=42)
    model.fit(X_train, y_train)     # 🎓 training
    train_acc = model.score(X_train, y_train)
    test_acc = model.score(X_test, y_test)
    print(f"max_depth={str(depth):>4} | train={train_acc:.3f} | test={test_acc:.3f} | gap={train_acc - test_acc:.3f}")
```

**Output:**
```
max_depth=   1 | train=0.923 | test=0.921 | gap=0.002
max_depth=   3 | train=0.976 | test=0.939 | gap=0.037
max_depth=None | train=1.000 | test=0.912 | gap=0.088
```

**Padho isko dhyan se:** 🔍
- `depth=1`: sirf ek sawal. Train-test dono ~92%, gap almost zero. Thoda **underfit** (aur behtar ho sakta tha).
- `depth=None`: train pe **100%** 😎, lekin test pe sabse kam (91.2%). Gap 8.8%. Classic **overfitting**, Ratta Ram!
- `depth=3`: test pe sabse achha (93.9%). **Sweet spot.** ✅

Lekin ruko! 🛑 Humne depth **test set dekh ke** chuni. Ye bhi chhota sa leakage hai! Sahi tarika: validation set pe chuno, test sirf end me. Ye tumhara aaj ka mission hai.

Bias-variance ko aankhon se dekhne ke liye ek plot (Jupyter/Colab me chalao):

```python
import matplotlib.pyplot as plt
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

depths = range(1, 11)
train_scores, test_scores = [], []
for d in depths:
    m = DecisionTreeClassifier(max_depth=d, random_state=42).fit(X_train, y_train)
    train_scores.append(m.score(X_train, y_train))
    test_scores.append(m.score(X_test, y_test))

plt.plot(depths, train_scores, marker="o", label="train")
plt.plot(depths, test_scores, marker="o", label="test")
plt.xlabel("max_depth (model complexity)")
plt.ylabel("accuracy")
plt.title("Overfitting dekho: train upar, test ruk gaya")
plt.legend()
plt.savefig("depth_vs_accuracy.png")
```

Graph me train line 1.0 tak chadhti jayegi, test line ek jagah ruk ke upar-neeche hogi. Dono ke beech ki doori = overfitting. 📈

### 🧪 Khud karo (Mission)

- [ ] **Sahi tarika:** data ko train/val/test (60/20/20) me baanto. Depth 1-10 me se **validation** pe best chuno, aur sirf us ek model ko test pe chalao
- [ ] `DecisionTreeClassifier` ki jagah `from sklearn.neighbors import KNeighborsClassifier` try karo, `n_neighbors` = 1, 5, 25. Kaunsa overfit, kaunsa underfit? (k=1 = ratta! 😄)
- [ ] Training data ka sirf 10% use karke depth=None train karo. Gap badha ya ghata? Kyun?
- [ ] 🌶️ `model.feature_importances_` print karo aur `load_breast_cancer().feature_names` ke saath top 5 features dikhao. Tree kis cheez pe sabse zyada bharosa karta hai?

> 💡 **Pro tip:** Interview me "overfitting kaise pehchanoge?" ka best jawab: "**Train aur validation score ka gap** dekhunga, aur learning curve plot karunga." Sirf "test accuracy kam hai" bolna adhoora jawab hai. 🎯

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH16 3 "overfitting, bias-variance, decision tree depth"` 🔥

---

## 📅 Day 4: Metrics: Accuracy ka dhoka aur Precision/Recall/F1 🎭

### 📖 Samjho

**Socho:** 1000 bank transactions, sirf 10 fraud. Ek model jo **hamesha "not fraud"** bolta hai: accuracy = 990/1000 = **99%**! 🎉 Lekin wo ek bhi fraud nahi pakadta. Bank doob gaya. 💸

Jab classes barabar na hon (**imbalanced data**), accuracy jhooth bolti hai. Isliye **confusion matrix** dekho:

|  | Model bola: Positive (fraud) | Model bola: Negative |
|---|---|---|
| **Sach me Positive** | ✅ **TP** (True Positive): fraud pakda | ❌ **FN** (False Negative): fraud chhoot gaya |
| **Sach me Negative** | ❌ **FP** (False Positive): bekasoor pe shak | ✅ **TN** (True Negative): sahi chhoda |

**4 metrics:**

| Metric | Formula | Sawal jo poochta hai | Kab sabse important |
|---|---|---|---|
| **Accuracy** | (TP+TN) / total | Kitne total sahi? | Balanced classes |
| **Precision** | TP / (TP+FP) | Jinhe "positive" bola, unme se kitne sach me positive? | FP mehnga ho: spam filter (zaroori email spam me na jaaye 📧) |
| **Recall** | TP / (TP+FN) | Saare asli positives me se kitne pakde? | FN mehnga ho: cancer detection, fraud 🏥 |
| **F1** | 2·P·R / (P+R) | Precision aur recall ka balance | Imbalanced data me ek number chahiye |

**Yaad rakhne ki trick:** 🧠
- **Precision** = "Jab bola, sahi bola?" (police ne jinhe pakda, wo sach me chor the?)
- **Recall** = "Kitne chhoote?" (shahar ke saare choron me se kitne pakde?)

**Tradeoff:** Model ka threshold neeche karo (jaldi "fraud" bolo) → recall badhega, precision ghatega. Upar karo → ulta. Business decide karta hai kya zyada mehnga hai.

### 💻 Code karo

Pehle khud formula se, bina library:

```python
def confusion(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    return tp, fp, fn, tn

def report(name, y_true, y_pred):
    tp, fp, fn, tn = confusion(y_true, y_pred)
    accuracy = (tp + tn) / len(y_true)
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    print(f"{name:<16} TP={tp:>2} FP={fp:>2} FN={fn:>2} TN={tn:>3} | "
          f"acc={accuracy:.3f} prec={precision:.3f} rec={recall:.3f} f1={f1:.3f}")

# 1000 transactions, 10 fraud (label 1)
y_true = [1] * 10 + [0] * 990

lazy = [0] * 1000                                   # hamesha "not fraud"
careful = [1] * 7 + [0] * 3 + [1] * 5 + [0] * 985   # 7 fraud pakde, 5 bekasoor pe shak
paranoid = [1] * 10 + [1] * 90 + [0] * 900          # saare fraud pakde, 90 pe galat shak

report("Lazy model", y_true, lazy)
report("Careful model", y_true, careful)
report("Paranoid model", y_true, paranoid)
```

**Output:**
```
Lazy model       TP= 0 FP= 0 FN=10 TN=990 | acc=0.990 prec=0.000 rec=0.000 f1=0.000
Careful model    TP= 7 FP= 5 FN= 3 TN=985 | acc=0.992 prec=0.583 rec=0.700 f1=0.636
Paranoid model   TP=10 FP=90 FN= 0 TN=900 | acc=0.910 prec=0.100 rec=1.000 f1=0.182
```

**Dekho kya hua:** 😲
- Lazy model: 99% accuracy, **0 recall**. Bekaar.
- Paranoid model: accuracy sabse kam (91%) lekin **har fraud pakda** (recall 1.0). Lekin 100 alerts me se 90 jhoothe, ops team pareshan.
- Careful model: balance, F1 sabse achha.

Ab scikit-learn se, cancer wale model pe:

```python
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import confusion_matrix, classification_report

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)
pred = model.predict(X_test)

print(confusion_matrix(y_test, pred))
print(classification_report(y_test, pred, target_names=["malignant", "benign"], digits=3))
```

**Output:**
```
[[38  4]
 [ 3 69]]
              precision    recall  f1-score   support

   malignant      0.927     0.905     0.916        42
      benign      0.945     0.958     0.952        72

    accuracy                          0.939       114
   macro avg      0.936     0.932     0.934       114
weighted avg      0.938     0.939     0.938       114
```

**Isko padhna seekho** (rows = sach, columns = prediction, order `[malignant, benign]`):
- Pehli row `[38 4]`: 42 cancer patients me se 38 pakde, **4 ko "benign" bol diya**. 😟 Ye 4 FN sabse khatarnaak hain, inhe treatment nahi milega!
- Malignant ka recall 0.905 = 38/42. Medical me ye kaafi nahi; hum aisa model chahenge jo recall ~0.99 de, chahe kuch FP badh jaayein (extra test karwa lo, koi baat nahi).
- Isliye **"accuracy 93.9%" bolke ruk jaana galat hai**. Context batata hai kaunsa metric matter karta hai. 🎯

### 🧪 Khud karo (Mission)

- [ ] Har case me batao precision zyada important hai ya recall: (a) YouTube kids content filter, (b) airport security, (c) "ye email important hai" wala Gmail label, (d) loan default prediction
- [ ] `careful` model ke liye precision aur recall haath se (kaagaz pe) calculate karo aur code se match karo
- [ ] `model.predict_proba(X_test)[:, 0]` se cancer ki probability nikaalo. Threshold 0.5 ki jagah 0.2 rakho (`proba >= 0.2` → malignant). Malignant recall badha? Precision ka kya hua?
- [ ] 🌶️ `from sklearn.dummy import DummyClassifier` (`strategy="most_frequent"`) ko baseline ke roop me train karo aur uska classification report dekho. Tumhara tree kitna behtar hai?

> 💡 **Pro tip:** LLM apps me bhi yahi metrics chalte hain! RAG me "retrieved documents me se kitne relevant the" = **precision**, "saare relevant documents me se kitne mile" = **recall**. L3-CH03 aur L3-CH11 me ye roz use hoga. 🔁

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH16 4 "confusion matrix, precision, recall, F1, imbalanced data"` 🔥

---

## 📝 Complete Revision Notes

> ML ka poora intro ek jagah. 🤖

### 1. ML kya hai
- **Traditional:** rules + data → answer. **ML:** data + answers → rules (model).
- **Model:** seekha hua function; andar parameters (weights). **Training** = examples pe galti kam karne wale parameters dhundhna.
- **Hyperparameter:** training se pehle tum chunte ho (max_depth, k, learning rate). Model khud nahi seekhta.

### 2. ML ke type
| Type | Label? | Example |
|---|---|---|
| Supervised: classification | Haan, category | Spam, cancer, digit |
| Supervised: regression | Haan, number | Keemat, temperature |
| Unsupervised | Nahi | Clustering, customer segments |
| Self-supervised | Data se khud bana | **LLM pretraining (next token)**, masked words |
| Reinforcement | Reward | Games, robotics, **RLHF** |

- **LLM training pipeline:** self-supervised pretraining → supervised fine-tuning (instructions) → RLHF/RLAIF (preference se reward).

### 3. Data ke hisse
- **Feature (X)** input, **label (y)** output. Feature engineering = kaam ke features banana.
- **Train** (seekho) / **Validation** (hyperparameter chuno) / **Test** (sirf ek baar, final).
- `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`
- **Stratify:** class ratio dono hisson me same. **Random seed:** reproducible results.
- Time-series data me random shuffle nahi, **time se** split.
- **Baseline:** "hamesha common class" ya `DummyClassifier`. Isse behtar nahi to model bekaar.

### 4. Data leakage 🚨
- Test/future ki jaankari training me. Types: target leak, future leak, duplicate/same-entity leak, preprocessing leak (split se pehle scaling).
- Pehchaan: "too good to be true" score. Ilaaj: pehle split, phir preprocessing sirf train pe fit.

### 5. Overfitting / Underfitting
- **Underfit:** train aur test dono kharab (model bahut simple, high bias).
- **Overfit:** train bahut achha, test kharab, bada gap (noise ratt liya, high variance).
- **Bias-variance tradeoff:** complexity badhao → bias ghate, variance badhe. Sweet spot validation se.
- **Ilaaj:** zyada data, simple model, regularization, early stopping, cross-validation.
- Decision tree: `max_depth=None` → overfit ka khatra; depth limit karo.

### 6. Metrics
- **Confusion matrix:** TP, FP, FN, TN. sklearn me rows = sach, columns = prediction.
- **Accuracy** = (TP+TN)/total → imbalanced data me dhoka.
- **Precision** = TP/(TP+FP) → "jab bola, sahi bola?" FP mehnga ho tab.
- **Recall** = TP/(TP+FN) → "kitne chhoote?" FN mehnga ho tab (cancer, fraud).
- **F1** = 2PR/(P+R) → balance.
- Threshold kam → recall ↑, precision ↓.

### Cheat-sheet: scikit-learn ka basic flow

| Step | Code |
|---|---|
| Data | `X, y = load_breast_cancer(return_X_y=True)` |
| Split | `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)` |
| Model banao | `model = DecisionTreeClassifier(max_depth=3, random_state=42)` |
| Train | `model.fit(X_train, y_train)` |
| Predict | `model.predict(X_test)`, `model.predict_proba(X_test)` |
| Score | `model.score(X_test, y_test)` (accuracy) |
| Report | `confusion_matrix(...)`, `classification_report(...)` |
| Baseline | `DummyClassifier(strategy="most_frequent")` |

### ⚠️ Common galtiyan
1. Train pe hi test karna → fake 100%.
2. Test set dekh ke hyperparameter chunna (validation ka kaam test se lena).
3. Split se pehle poore data pe scaling/feature selection → leakage.
4. Imbalanced data me sirf accuracy report karna.
5. Baseline se compare na karna.
6. `random_state` na dena → har run alag result, debugging mushkil.
7. Time-series data randomly shuffle karna (future se past predict karna).

### 🔑 Yaad rakhne wali 5 baatein
1. ML = examples se rules seekhna; training = galti kam karna.
2. LLM pretraining **self-supervised** hai (next token), phir SFT + RLHF.
3. Train/val/test alag rakho; test sirf ek baar. Leakage sabse bada dushman.
4. Overfitting = train-val gap. Simple model, zyada data, regularization ilaaj.
5. Metric context se chuno: FN mehnga → recall; FP mehnga → precision; balance → F1.

---

## 🧠 Quiz Time

**Q1.** Model A: train 99%, test 70%. Model B: train 72%, test 70%. Kaunsa overfit hai, kaunsa underfit, aur aage kya karoge?
<details><summary>Answer dekho 👀</summary>

A **overfit** (gap 29%): simple karo / regularize / zyada data. B **underfit** (dono kam): zyada complex model ya behtar features try karo.
</details>

**Q2.** LLM pretraining supervised hai ya self-supervised? Kyun?
<details><summary>Answer dekho 👀</summary>

**Self-supervised.** Label (agla token) text me hi chhupa hai; kisi insaan ne label nahi kiya. Isliye trillions of tokens pe training possible hai.
</details>

**Q3.** TP=40, FP=10, FN=20, TN=930. Precision, recall aur accuracy kya hai?
<details><summary>Answer dekho 👀</summary>

Precision = 40/50 = **0.8**. Recall = 40/60 ≈ **0.667**. Accuracy = 970/1000 = **0.97**. Accuracy achhi dikh rahi hai, lekin har 3 me se 1 positive chhoot raha hai.
</details>

**Q4.** 🐛 Bug dhundho:
```python
from sklearn.preprocessing import StandardScaler
X_scaled = StandardScaler().fit_transform(X)      # poore data pe
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2)
```
<details><summary>Answer dekho 👀</summary>

**Preprocessing leakage.** Scaler ne test data ka mean/std bhi dekh liya. Sahi: pehle split, phir `scaler.fit(X_train)`, aur `transform` dono pe. (Ya sklearn `Pipeline`, L2-CH03.) Aur `random_state` bhi missing hai.
</details>

**Q5.** Cancer screening model ke liye precision ya recall zyada important hai?
<details><summary>Answer dekho 👀</summary>

**Recall.** Cancer miss karna (FN) jaan le sakta hai; galat alarm (FP) ka matlab bas ek extra test. Isliye threshold neeche rakhte hain.
</details>

**Q6.** "Max depth" parameter hai ya hyperparameter?
<details><summary>Answer dekho 👀</summary>

**Hyperparameter.** Tum training se pehle chunte ho (validation se). Tree ke split points (jaise "size > 15.2") parameters hain jo model khud seekhta hai.
</details>

**Q7.** Ek dataset me 95% "ham" aur 5% "spam" hai. Tumhara model 94% accuracy deta hai. Achha hai?
<details><summary>Answer dekho 👀</summary>

**Nahi!** "Hamesha ham" wala baseline 95% deta hai. Tumhara model baseline se bhi kharab hai. Precision/recall/F1 dekho.
</details>

---

## 👾 Boss Fight: "Mera Pehla ML Model" notebook 📓

**Mission:** Ek Jupyter/Colab notebook banao jo ek real dataset pe poora ML workflow imaandari se kare: split → baseline → model → overfitting check → metrics → conclusion.

**Steps:**
1. `projects/ch16-first-ml/first_model.ipynb` banao (VS Code me Jupyter extension ya Google Colab).
2. Dataset: `sklearn.datasets.load_breast_cancer` (ya chaho to `load_wine`, 3 classes). Shape, classes aur class ratio print karo.
3. Data ko **train/val/test = 60/20/20** me `stratify` ke saath baanto (do baar `train_test_split`).
4. **Baseline:** `DummyClassifier(strategy="most_frequent")` ka val score.
5. `DecisionTreeClassifier` ko `max_depth` = 1..10 aur `None` pe train karo. Train vs val accuracy ka **graph** banao.
6. **Validation** pe best depth chuno. Phir us model ko train+val pe dobara train karo aur **sirf ek baar** test pe chalao.
7. Test pe confusion matrix + classification report. Har number ko ek line me Hinglish me samjhao (markdown cell).
8. Notebook ke end me "📌 Conclusion" cell: kaunsi depth, kyun, malignant recall kitna hai, aur real hospital me kya badloge.

**Done ki pehchaan (acceptance criteria):**
- [ ] Notebook upar se neeche "Run All" pe bina error chalta hai
- [ ] Baseline score report kiya aur model usse behtar hai
- [ ] Depth vs accuracy graph hai (train aur val dono lines)
- [ ] Test set sirf ek baar use hua (code me saaf dikhe)
- [ ] Confusion matrix ki har cell samjhayi gayi
- [ ] `README.md` me 5 line summary + graph ka screenshot

**🌶️ Bonus:** Threshold tuning: `predict_proba` se malignant probability lo, thresholds 0.1-0.9 pe malignant ka precision aur recall plot karo (**precision-recall curve**). Recall ≥ 0.98 ke liye kaunsa threshold chahiye?

> Commit karo: `git add projects/ch16-first-ml && git commit -m "Boss fight: first ML model notebook" && git push`

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Supervised vs unsupervised vs self-supervised? | Supervised: human labels. Unsupervised: koi label nahi (clustering). Self-supervised: label data se hi banta hai (next-token prediction, masked LM). |
| Overfitting kaise detect aur fix karoge? | Train vs validation gap / learning curves. Fix: zyada data, simpler model, regularization, early stopping, cross-validation, data augmentation. |
| Bias-variance tradeoff samjhao. | Simple model: high bias (systematic galti), low variance. Complex: low bias, high variance (data pe bahut sensitive). Total error minimize karne ke liye balance. |
| Validation aur test set me fark? | Validation: model/hyperparameter chunne ke liye (baar-baar). Test: final unbiased estimate, sirf ek baar. |
| Data leakage ke examples? | Target leak, future info, same user train-test dono me, split se pehle scaling/feature selection. |
| Imbalanced data me accuracy kyun galat hai? | Majority class bol ke hi high accuracy. Precision/recall/F1, PR-AUC dekho; stratified split; class weights ya resampling. |
| Precision vs recall, example ke saath? | Precision: positive predictions me kitne sahi (spam filter). Recall: asli positives me kitne pakde (cancer, fraud). |
| RLHF kya hai (short)? | Insaan model ke do jawab me se behtar chunte hain → reward model banta hai → RL se LLM ko us reward ki taraf tune karte hain. Helpful/harmless jawab ke liye. |

---

## 🌍 Real Duniya me

- **Banking (HDFC/ICICI jaise banks, aur unke GCCs):** fraud detection = imbalanced classification. Recall chahiye, lekin itne FP nahi ki har customer ka card block ho jaaye. Threshold business ke saath tay hota hai.
- **E-commerce:** "Customers who bought this..." recommendations, delivery time prediction (regression), customer segments (unsupervised clustering).
- **Healthcare AI:** Screening models me recall priority; regulators (aur EU AI Act jaise laws) high-risk medical AI pe extra testing maangte hain (L3-CH13).
- **LLMs:** ChatGPT/Claude/Gemini = self-supervised pretraining + SFT + RLHF/RLAIF. Tumhara LLM evaluation (L3-CH11) bhi precision/recall/F1 jaisi soch pe chalega.

---

## 📚 Free Resources

- **Google Machine Learning Crash Course** (free, interactive): https://developers.google.com/machine-learning/crash-course
- **StatQuest with Josh Starmer** (YouTube: "StatQuest bias variance", "StatQuest confusion matrix", "StatQuest decision trees" search karein) 🎸
- **scikit-learn "Getting Started" guide:** https://scikit-learn.org/stable/getting_started.html
- **scikit-learn: Common pitfalls (leakage)** page: scikit-learn docs me "Common pitfalls and recommended practices" search karein
- **Andrew Ng, Machine Learning Specialization** (Coursera, audit free; DeepLearning.AI)
- **Kaggle Learn: Intro to Machine Learning** (free micro-course): https://www.kaggle.com/learn

---

## ✅ Chapter Checklist

- [ ] Rules vs ML ka fark ek line me bata sakta hoon
- [ ] 4 types of ML + classification vs regression, examples ke saath
- [ ] LLM pretraining self-supervised kyun hai, samjha sakta hoon
- [ ] Train/val/test ka kaam aur `stratify`, `random_state`
- [ ] 4 tarah ki data leakage pehchaan sakta hoon
- [ ] Overfitting vs underfitting, bias-variance, train-val gap
- [ ] Confusion matrix + precision/recall/F1 haath se calculate kar sakta hoon
- [ ] Imbalanced data me accuracy ka dhoka samajh gaya
- [ ] Boss Fight: pehla ML notebook GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🤖 ML ROOKIE  UNLOCKED!  🎉
   +180 XP  ·  Chapter L1-CH16 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH16
git add . && git commit -m "Complete L1-CH16: Machine Learning ka Intro" && git push
```

## ⏭️ Agle Chapter me...

Tumne ek chhota model khud train kiya. Ab waqt hai ek **bahut bade** model se baat karne ka, jise arabon words pe train kiya gaya hai! 🤯 Agle chapter me tum Python se **Claude** ko call karoge, use memory doge, personality doge, jawab ko live typing jaisa stream karoge, aur end me apna khud ka **AI chatbot** banaoge jo tumhare doston ko impress kar dega. 💬🤖

👉 [L1-CH17: Pehla AI Chatbot](ch17-pehla-ai-chatbot.md)

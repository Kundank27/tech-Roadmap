# 🧪 L2-CH03: scikit-learn Workflow

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 🧪 Model Maker · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** scikit-learn ke saath poora ML pipeline banana: preprocessing (scaling, one-hot, missing values) `Pipeline` + `ColumnTransformer` me, kai models ko cross-validation se compare karna, ROC-AUC aur threshold samajhna, `GridSearchCV` se tuning, aur model ko `joblib` se save/load karke naye data pe predict karna.
> 📌 **Pehle ye aana chahiye:** [L2-CH02: Pandas aur Data Visualization](ch02-pandas-aur-visualization.md), [L1-CH16: Machine Learning ka Intro](../01-level-1-foundation/ch16-machine-learning-intro.md)

---

## 🎬 Kahani: "Kya ye order late hoga?" 🛵⏰

Tum ek food-delivery startup me data team ke intern ho. Customer care pe roz shikayatein aati hain: "Mera khaana 1 ghanta late aaya!" 😤

Product manager Neha tumhare paas aati hai: "Agar hum order place hote hi bata sakein ki **ye late hone wala hai**, to hum customer ko pehle se sorry + coupon bhej denge, aur rider ko priority denge. Kar sakte ho?"

Tumhare paas 2000 purane orders ka data hai: city, weather, distance, items, time, restaurant rating, aur kya order late hua ya nahi. 📊

L1-CH16 me tumne ek model train kiya tha. Lekin asli duniya me data **gandaa** hota hai: kuch values missing, kuch columns text me ("Mumbai", "rain"), kuch numbers bahut bade, kuch chhote. Aur ek model nahi, 4-5 try karne padte hain, imaandari se compare karna padta hai, best ko tune karna padta hai, aur phir **save karke app me lagana** padta hai. 🏗️

Is poore safar ka standard tool hai **scikit-learn** (sklearn). Banks, e-commerce, insurance, sab jagah "classic ML" ka 80% kaam isi me hota hai. Is chapter me hum yahi seekhenge, ek asli jaisa "late order predictor" banate hue.

---

## 📅 Day 1: sklearn ka API aur pehla regression model 📏

### 📖 Samjho

sklearn ki sabse badi khoobi: **har model ka API same hai.** Ek seekh liya, sab aa gaye. 🔑

| Method | Kaam | Kis pe |
|---|---|---|
| `fit(X, y)` | Data se seekho | Models, transformers (transformers me `y` optional) |
| `predict(X)` | Answer do | Models |
| `predict_proba(X)` | Har class ki probability | Classifiers |
| `transform(X)` | Data badlo (scale, encode) | Transformers |
| `fit_transform(X)` | `fit` + `transform` ek saath | Transformers (**sirf train pe!**) |
| `score(X, y)` | Default metric (classifier: accuracy, regressor: R²) | Models |

**Estimator** = sklearn me har "seekhne wali cheez" (model ya transformer). Hyperparameters constructor me jaate hain: `DecisionTreeClassifier(max_depth=3)`. Seekhe hue parameters underscore wale attributes me milte hain: `model.coef_`, `model.feature_importances_`.

**Regression metrics** (jab answer number ho, jaise delivery minutes):

| Metric | Matlab | Kab |
|---|---|---|
| **MAE** (Mean Absolute Error) | Average kitne minute ki galti | Samajhne me sabse aasan |
| **RMSE** (Root Mean Squared Error) | Badi galtiyon ko zyada saza | Jab badi galti zyada buri ho |
| **R²** | Model ne variation ka kitna hissa samjhaya (1 = perfect, 0 = average jitna) | Models compare karna |

**Aaj ka dataset:** asli company data share nahi kar sakte, to hum ek **synthetic** (nakli lekin realistic) data generator banayenge. Fayda: har learner ka data exactly same, results reproducible. 🎲

### 💻 Code karo

`pip install scikit-learn pandas matplotlib joblib` (ya Google Colab). Ye file `projects/ch03-sklearn/make_data.py` me save karo:

```python
import numpy as np
import pandas as pd


def load_deliveries(n=2000, seed=42):
    """Nakli (synthetic) lekin realistic food-delivery data. Seed same = data same."""
    rng = np.random.default_rng(seed)
    city = rng.choice(["Mumbai", "Delhi", "Bengaluru", "Pune"], size=n, p=[0.3, 0.3, 0.25, 0.15])
    weather = rng.choice(["clear", "rain", "storm"], size=n, p=[0.7, 0.25, 0.05])
    distance_km = np.round(rng.uniform(0.5, 12, size=n), 1)
    items = rng.integers(1, 8, size=n)
    hour = rng.integers(8, 24, size=n)
    rating = np.round(rng.uniform(3.0, 5.0, size=n), 1)
    peak = ((hour >= 12) & (hour <= 14)) | ((hour >= 19) & (hour <= 22))
    minutes = (
        12 + 3.2 * distance_km + 1.5 * items + 8 * peak
        + np.select([weather == "rain", weather == "storm"], [7, 18], 0)
        + np.select([city == "Bengaluru", city == "Mumbai"], [6, 4], 0)
        - 4 * (rating - 4) + rng.normal(0, 5, size=n)
    )
    df = pd.DataFrame({
        "city": city, "weather": weather, "distance_km": distance_km,
        "items": items, "hour": hour, "restaurant_rating": rating,
    })
    df.loc[rng.random(n) < 0.03, "restaurant_rating"] = np.nan   # 3% missing, jaise real data me
    df["delivery_minutes"] = minutes.round(1)
    df["is_late"] = (df["delivery_minutes"] > 50).astype(int)    # 50 min se zyada = late
    return df
```

Data dekho (L2-CH02 wali aadat: model se pehle data ko jaano!):

```python
from make_data import load_deliveries

df = load_deliveries()
print(df.shape)
print(df.head(3).to_string())
print("Late ratio:", round(df["is_late"].mean(), 3))
print("Missing rating:", df["restaurant_rating"].isna().sum())
```

**Output:**
```
(2000, 8)
        city weather  distance_km  items  hour  restaurant_rating  delivery_minutes  is_late
0  Bengaluru    rain          8.7      4    14                4.1              57.0        1
1      Delhi   clear          4.6      4    19                4.8              43.2        0
2       Pune   storm         10.3      1     9                3.6              72.0        1
Late ratio: 0.392
Missing rating: 54
```

39% orders late hain (thoda imbalanced), 54 rows me rating missing hai, aur 2 columns text hain. Asli data jaisa hi! 😄

Ab pehla model: **delivery minutes predict karo** (regression), sirf numeric columns se:

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

from make_data import load_deliveries

df = load_deliveries()
X = df[["distance_km", "items", "hour"]]          # abhi sirf numeric columns
y = df["delivery_minutes"]                         # regression target

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()          # 1) estimator banao
model.fit(X_train, y_train)         # 2) seekho
pred = model.predict(X_test)        # 3) predict

print("Coefficients:", {c: round(float(v), 2) for c, v in zip(X.columns, model.coef_)})
print("Intercept:", round(float(model.intercept_), 2))
print(f"MAE  = {mean_absolute_error(y_test, pred):.2f} min")
print(f"RMSE = {np.sqrt(mean_squared_error(y_test, pred)):.2f} min")
print(f"R2   = {r2_score(y_test, pred):.3f}")
```

**Output:**
```
Coefficients: {'distance_km': 3.32, 'items': 1.38, 'hour': 0.21}
Intercept: 17.03
MAE  = 6.79 min
RMSE = 8.75 min
R2   = 0.590
```

**Padho model ne kya seekha** 🔍: "har extra km ≈ 3.3 minute, har extra item ≈ 1.4 minute." Humne data me 3.2 aur 1.5 daala tha, model ne almost pakad liya! 🎯 Lekin R² sirf 0.59, kyunki weather, city, rating aur "peak hour" abhi model ko dikhaye hi nahi. Kal inhe jodenge.

`hour` ka coefficient 0.21 kyun itna chhota? Kyunki peak hours (lunch 12-14, dinner 19-22) **beech me** hain. "Hour badhe to time badhe" jaisi seedhi line nahi hai. Linear model ise nahi pakad sakta. Yaad rakhna, Day 3 me iska ilaaj aayega. 💡

### 🧪 Khud karo (Mission)

- [ ] `make_data.py` banao aur `df.describe()`, `df["city"].value_counts()` se data explore karo
- [ ] Regression me `restaurant_rating` bhi jodo. Error aaya? Kyun? (Hint: NaN 😉 Kal ilaaj.)
- [ ] `from sklearn.tree import DecisionTreeRegressor` (`max_depth=6`) se same regression karo. MAE kam hua?
- [ ] 🌶️ Residuals (`y_test - pred`) ka histogram banao (matplotlib). Kya galtiyan 0 ke aas-paas bell shape me hain?

> 💡 **Pro tip:** sklearn docs ka **"Choosing the right estimator"** flowchart (ek map jo bataata hai kaunsa model kab) bookmark kar lo. Interview me "kaunsa model kyun chuna?" ka jawab dene me kaam aata hai. 🗺️

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH03 1 "sklearn API, LinearRegression, MAE/RMSE/R2"` 🔥

---

## 📅 Day 2: Preprocessing: Pipeline aur ColumnTransformer 🏭

### 📖 Samjho

Models ko **saaf numbers** chahiye. Real data me 3 problems hain:

| Problem | Example | Ilaaj (sklearn) |
|---|---|---|
| **Missing values** | rating = NaN | `SimpleImputer(strategy="median")` |
| **Alag scale** | distance 0.5-12, hour 8-23 | `StandardScaler()` → har column ka mean 0, std 1 |
| **Text categories** | city = "Mumbai" | `OneHotEncoder()` → `city_Mumbai = 1`, baaki 0 |

**Scaling kyun?** kNN distance naapta hai, logistic regression gradients se seekhta hai. Agar ek column 0-1 me hai aur doosra 0-10000 me, to bada column "chillata" hai aur chhota dab jaata hai. 📢 (Trees ko scaling ki zaroorat nahi hoti, lekin karne se nuksaan bhi nahi.)

**One-hot kyun, number kyun nahi?** Mumbai=1, Delhi=2, Pune=3 karoge to model sochega "Pune = 3 × Mumbai" ya "Delhi Mumbai aur Pune ke beech me hai." Bakwaas! One-hot me har city ka alag 0/1 column. ✅

**`handle_unknown="ignore"`**: production me naya city "Jaipur" aaya jo training me nahi tha? Bina iske error aayega. Iske saath saare city columns 0. 🛡️

**Sabse important: Pipeline** 🏭 (factory ki assembly line):

```
Raw data → [Imputer] → [Scaler] → [Model]
```

`Pipeline` ye saare steps ek object me baandh deta hai. Fayde:
1. **Leakage se bachaav:** `pipe.fit(X_train)` → imputer/scaler sirf train data ka median/mean seekhte hain. Test ka kuch bhi train me nahi ghusta. (L1-CH16 wala "preprocessing leak" solve! ✅)
2. **Ek line me predict:** naya raw data seedha `pipe.predict(new_df)`.
3. **Ek file me save:** preprocessing + model saath me (Day 5).

**`ColumnTransformer`** = alag columns pe alag processing: numeric columns pe impute + scale, text columns pe one-hot.

### 💻 Code karo

```python
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from make_data import load_deliveries

df = load_deliveries()
X = df.drop(columns=["delivery_minutes", "is_late"])   # ⚠️ target aur uska "jawab" hatao (leakage!)
y = df["is_late"]

numeric = ["distance_km", "items", "hour", "restaurant_rating"]
categorical = ["city", "weather"]

preprocess = ColumnTransformer([
    ("num", Pipeline([
        ("impute", SimpleImputer(strategy="median")),   # missing → median
        ("scale", StandardScaler()),                     # mean 0, std 1
    ]), numeric),
    ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
])

clf = Pipeline([
    ("prep", preprocess),
    ("model", LogisticRegression(max_iter=1000)),
])

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
clf.fit(X_train, y_train)          # prep sirf train pe fit hota hai ✅
print("Test accuracy:", round(clf.score(X_test, y_test), 3))

names = clf.named_steps["prep"].get_feature_names_out()
print(len(names), "features:", list(names))
```

**Output:**
```
Test accuracy: 0.87
11 features: ['num__distance_km', 'num__items', 'num__hour', 'num__restaurant_rating', 'cat__city_Bengaluru', 'cat__city_Delhi', 'cat__city_Mumbai', 'cat__city_Pune', 'cat__weather_clear', 'cat__weather_rain', 'cat__weather_storm']
```

6 raw columns → 11 model features (4 numeric + 4 city + 3 weather). 87% accuracy, baseline ("hamesha on-time" = 61%) se kaafi upar. 🎉

⚠️ **`delivery_minutes` ko X se hatana kyun zaroori tha?** `is_late` = `delivery_minutes > 50`. Agar minutes feature me rehta, model 100% accuracy deta, lekin order place hote waqt minutes pata hi nahi hote! Ye **target leakage** hai. Hamesha poochho: "**Prediction ke waqt kya ye column available hoga?**" 🕵️

Ab is preprocessing ko baar-baar use karne ke liye ek helper file `projects/ch03-sklearn/prep.py` banao:

```python
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMERIC = ["distance_km", "items", "hour", "restaurant_rating"]
CATEGORICAL = ["city", "weather"]


def make_preprocess(numeric=NUMERIC, categorical=CATEGORICAL):
    return ColumnTransformer([
        ("num", Pipeline([
            ("impute", SimpleImputer(strategy="median")),
            ("scale", StandardScaler()),
        ]), numeric),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
    ])
```

### 🐛 Bug dhundho

```python
scaler = StandardScaler()
X_train_s = scaler.fit_transform(X_train)
X_test_s = scaler.fit_transform(X_test)      # 🤔
```

Test pe dobara `fit` kar diya! Ab test data apne khud ke mean/std se scale hua, train wale se nahi. Model ne jo "language" seekhi thi, test alag language me aaya. Fix: `X_test_s = scaler.transform(X_test)`. Aur sabse best: `Pipeline` use karo, ye galti ho hi nahi sakti. ✅

### 🧪 Khud karo (Mission)

- [ ] `clf.named_steps["prep"].transform(X_test[:3])` print karo. Scaled numbers aur one-hot 0/1 dekho
- [ ] `SimpleImputer(strategy="mean")` aur `"most_frequent"` try karo. Accuracy badli?
- [ ] Ek naya order banao jisme `city="Jaipur"` ho aur `clf.predict` chalao. Error aaya? `handle_unknown` hata ke dobara try karo 😈
- [ ] 🌶️ `SimpleImputer(add_indicator=True)` lagao: ye ek extra column banata hai "rating missing tha?" Kabhi-kabhi "missing hona" khud ek signal hota hai!

> 💡 **Pro tip:** Interview me "data leakage kaise rokoge?" ka sabse strong jawab: "**Saari preprocessing sklearn `Pipeline` me, aur cross-validation poori pipeline pe.**" Ye ek line senior jaisa lagta hai. 😎

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH03 2 "Pipeline, ColumnTransformer, imputer, scaler, one-hot"` 🔥

---

## 📅 Day 3: Models ka zoo aur cross-validation 🦁🐘🦒

### 📖 Samjho

**Ek test split pe bharosa kyun nahi?** Ho sakta hai test me "aasaan" orders aa gaye hon. Lucky split = jhoothi khushi. 🍀

**Cross-validation (K-fold)** 🔄: data ko K hisson (folds) me baanto. K baar train karo, har baar ek alag fold test bane. K scores ka **average ± std**.

```
Fold 1: [TEST][train][train][train][train]
Fold 2: [train][TEST][train][train][train]
...
Fold 5: [train][train][train][train][TEST]
```

- **StratifiedKFold:** har fold me late/on-time ka ratio same (classification ke liye hamesha yahi).
- Std kam = model stable. Std zyada = data ke hisaab se bahut badalta hai.
- Pipeline pe CV karo → har fold me preprocessing alag se fit hoti hai → no leakage. ✅

**Models ka zoo** (sabka API same, bas class badlo!):

| Model | Idea (ek line) | Achha kab | Dhyan rakho |
|---|---|---|---|
| **Linear / Logistic Regression** | Features ka weighted sum (+ sigmoid) | Seedhe relationships, explainable | Non-linear patterns miss (jaise peak hour) |
| **kNN** | "Tumhare K sabse kareebi padosi kya hain?" | Chhota data, simple | Scaling zaroori; bade data pe slow |
| **Decision Tree** | 20 questions game 🌳 | Explainable, non-linear | Akela tree overfit karta hai |
| **Random Forest** | Sau trees ka "panchayat" vote 🌳🌳🌳 | Tabular data ka strong default | Kam explainable, bada |
| **k-Means** (unsupervised) | K groups banao, har point sabse kareebi center ke group me | Customer segments | K tumhe chunna padta hai |

**Random Forest kyun kaam karta hai?** Har tree data ke alag random hisse aur alag random features pe banta hai. Ek tree galti kare, baaki sahi karein, to vote sahi aata hai. "**Wisdom of the crowd**." 👥 (Aur bhi powerful: gradient boosting jaise XGBoost/LightGBM, Kaggle ke raja, aage padhoge.)

**ROC-AUC** (aaj scoring me use karenge, kal detail me): 0.5 = sikka uchhalne jitna, 1.0 = perfect. Threshold pe depend nahi karta, isliye models compare karne ke liye badhiya.

### 💻 Code karo

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from make_data import load_deliveries
from prep import make_preprocess

df = load_deliveries()
X = df.drop(columns=["delivery_minutes", "is_late"])
y = df["is_late"]

models = {
    "Logistic": LogisticRegression(max_iter=1000),
    "kNN (k=15)": KNeighborsClassifier(n_neighbors=15),
    "Tree (depth=5)": DecisionTreeClassifier(max_depth=5, random_state=42),
    "RandomForest": RandomForestClassifier(n_estimators=200, random_state=42),
}
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

for name, model in models.items():
    pipe = Pipeline([("prep", make_preprocess()), ("model", model)])
    scores = cross_val_score(pipe, X, y, cv=cv, scoring="roc_auc")
    print(f"{name:<15} ROC-AUC = {scores.mean():.3f} ± {scores.std():.3f}")
```

**Output:**
```
Logistic        ROC-AUC = 0.945 ± 0.013
kNN (k=15)      ROC-AUC = 0.926 ± 0.011
Tree (depth=5)  ROC-AUC = 0.904 ± 0.007
RandomForest    ROC-AUC = 0.941 ± 0.012
```

(sklearn version ke hisaab se aakhri digit thoda alag ho sakta hai.)

😮 Simple Logistic ne Random Forest ko barabari ki takkar di! Kyun? Hamare data me zyada-tar relationships seedhe hain (distance badha → time badha). **Lesson: complex model hamesha behtar nahi hota. Pehle simple try karo.**

Ab yaad hai Day 1 ka "peak hour" wala raaz? Linear model "12-14 aur 19-22 baje" wala pattern nahi pakad sakta. Chalo **feature engineering** karte hain, ek nayi column banao:

```python
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline

from make_data import load_deliveries
from prep import NUMERIC, CATEGORICAL, make_preprocess

df = load_deliveries()
df["is_peak"] = df["hour"].between(12, 14) | df["hour"].between(19, 22)   # 🍽️ lunch/dinner rush
X = df.drop(columns=["delivery_minutes", "is_late"])
y = df["is_late"]
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

for cols, label in [(NUMERIC, "bina is_peak"), (NUMERIC + ["is_peak"], "is_peak ke saath")]:
    pipe = Pipeline([("prep", make_preprocess(numeric=cols)), ("model", LogisticRegression(max_iter=1000))])
    auc = cross_val_score(pipe, X, y, cv=cv, scoring="roc_auc").mean()
    print(f"Logistic {label:<18} ROC-AUC = {auc:.3f}")
```

**Output:**
```
Logistic bina is_peak       ROC-AUC = 0.945
Logistic is_peak ke saath   ROC-AUC = 0.964
```

🚀 **Ek achhi feature ne model badalne se zyada fayda diya!** Ye ML ki sabse purani sachai hai: "**Better data/features > fancier model.**" Domain knowledge (lunch/dinner rush) ko feature me badalna hi asli skill hai.

**Bonus: k-Means se customer segments** (unsupervised, koi label nahi):

```python
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(7)
# Customers: [monthly_orders, avg_order_value ₹]
students = rng.normal([4, 180], [1.5, 40], size=(50, 2))      # kam orders, sasta khana
families = rng.normal([8, 650], [2, 120], size=(50, 2))       # medium orders, bada bill
office = rng.normal([20, 250], [4, 50], size=(50, 2))         # roz lunch
X = np.vstack([students, families, office])

X_scaled = StandardScaler().fit_transform(X)
km = KMeans(n_clusters=3, n_init=10, random_state=42).fit(X_scaled)

for c in range(3):
    members = X[km.labels_ == c]
    print(f"Cluster {c}: {len(members)} customers | avg orders={members[:, 0].mean():.1f} | avg value=₹{members[:, 1].mean():.0f}")
```

**Output:**
```
Cluster 0: 50 customers | avg orders=7.8 | avg value=₹637
Cluster 1: 49 customers | avg orders=19.8 | avg value=₹243
Cluster 2: 51 customers | avg orders=3.7 | avg value=₹176
```

k-Means ne bina bataye teen groups dhundh liye: families (bada bill), office log (roz order), students (sasta, kabhi-kabhi). Marketing team ab har group ko alag offer bhej sakti hai! 🎯 (Cluster numbers 0/1/2 ka koi matlab nahi; naam tumhe dena hai.)

### 🧪 Khud karo (Mission)

- [ ] `is_peak` ko Random Forest aur kNN ke saath bhi try karo. Random Forest ko kitna fayda hua? (Hint: trees `hour` se peak khud seekh sakte hain, to fayda kam hoga. Kyun?)
- [ ] kNN me `n_neighbors` = 1, 5, 15, 51 try karo. Kaunsa overfit, kaunsa underfit?
- [ ] Ek aur feature socho aur banao: jaise `items_per_km` ya `is_bad_weather`. CV score badha?
- [ ] 🌶️ k-Means me K = 2, 3, 4, 5 ke liye `km.inertia_` print karo aur "elbow" dhundho. (Elbow method: jahan graph mud jaye.)

> 💡 **Fun fact:** Random Forest Leo Breiman ne 2001 me popular kiya. 20+ saal baad bhi tabular data pe ye aur gradient boosting aksar deep learning ko hara dete hain! 🌲

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH03 3 "cross-validation, model zoo, feature engineering, kmeans"` 🔥

---

## 📅 Day 4: Metrics deep dive: ROC-AUC aur threshold 🎚️

### 📖 Samjho

L1-CH16 me precision/recall seekha. Aaj do nayi cheezein:

**1. `predict_proba` aur threshold** 🎚️
Classifier andar se probability deta hai ("is order ke late hone ka 73% chance"). `predict()` bas `proba >= 0.5` karta hai. Lekin **0.5 koi kanoon nahi hai!**
- Neha (PM) bolti hai: "Late order miss karna (FN) mehnga hai, customer gussa hota hai. Extra coupon (FP) sasta hai." → threshold **neeche** karo (0.3) → recall ↑.

**2. ROC curve aur AUC** 📈
- Har possible threshold pe do cheezein naapo: **TPR** (recall) aur **FPR** (FP / saare negatives).
- In points ko jodo = **ROC curve**. Curve ke neeche ka area = **AUC**.
- **AUC ka matlab (yaad rakhne layak):** "Ek random late order aur ek random on-time order lo. Model late wale ko zyada probability de, iska chance kitna hai?" 0.5 = andaza, 1.0 = perfect.
- Imbalanced data (jaise 1% fraud) me **PR-AUC** (precision-recall curve ka area) zyada honest hota hai.

| Metric | Threshold pe depend? | Kab use karo |
|---|---|---|
| Accuracy | Haan | Balanced classes, simple report |
| Precision / Recall / F1 | Haan | Business decision ke threshold pe |
| ROC-AUC | Nahi | Models compare karna |
| PR-AUC | Nahi | Bahut imbalanced data |

### 💻 Code karo

```python
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from make_data import load_deliveries
from prep import NUMERIC, make_preprocess

df = load_deliveries()
df["is_peak"] = df["hour"].between(12, 14) | df["hour"].between(19, 22)
X = df.drop(columns=["delivery_minutes", "is_late"])
y = df["is_late"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

clf = Pipeline([("prep", make_preprocess(numeric=NUMERIC + ["is_peak"])),
                ("model", LogisticRegression(max_iter=1000))])
clf.fit(X_train, y_train)

proba = clf.predict_proba(X_test)[:, 1]      # "late" hone ki probability
print("ROC-AUC:", round(roc_auc_score(y_test, proba), 3))

for threshold in [0.5, 0.3]:
    pred = (proba >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    print(f"\nthreshold={threshold}: TP={tp} FP={fp} FN={fn} TN={tn}")
    print(classification_report(y_test, pred, target_names=["on-time", "late"], digits=3))
```

**Output:**
```
ROC-AUC: 0.968

threshold=0.5: TP=129 FP=16 FN=28 TN=227
              precision    recall  f1-score   support

     on-time      0.890     0.934     0.912       243
        late      0.890     0.822     0.854       157

    accuracy                          0.890       400
   macro avg      0.890     0.878     0.883       400
weighted avg      0.890     0.890     0.889       400


threshold=0.3: TP=147 FP=30 FN=10 TN=213
              precision    recall  f1-score   support

     on-time      0.955     0.877     0.914       243
        late      0.831     0.936     0.880       157

    accuracy                          0.900       400
   macro avg      0.893     0.906     0.897       400
weighted avg      0.906     0.900     0.901       400
```

**Business language me translate karo** 💼:
- Threshold 0.5: 157 late orders me se **28 miss** (FN). 28 gusse wale customers. 😤
- Threshold 0.3: sirf **10 miss**, lekin 30 on-time orders ko bhi coupon chala gaya (FP 16 → 30).
- Agar ek gussa customer ₹200 ka nuksaan (churn) hai aur ek coupon ₹30 ka, to 0.3 behtar deal hai: 18 kam FN × ₹200 = ₹3600 bache, 14 zyada FP × ₹30 = ₹420 kharche. 💰

**Ye calculation hi asli ML engineering hai**: metric ko paise me badalna. Interview me ye bolo, chhaa jaoge. 🌟

### 🧪 Khud karo (Mission)

- [ ] Threshold 0.1 se 0.9 tak (0.1 ke steps me) loop chalao aur har threshold pe late ka precision, recall print karo. Kaunsa threshold F1 maximize karta hai?
- [ ] `from sklearn.metrics import RocCurveDisplay` se ROC curve plot karo: `RocCurveDisplay.from_estimator(clf, X_test, y_test)`
- [ ] Upar wale ₹200/₹30 cost model se har threshold ka **total cost** nikaalo aur sabse sasta threshold chuno
- [ ] 🌶️ `average_precision_score(y_test, proba)` (PR-AUC) nikaalo. ROC-AUC se kam hai ya zyada? Kyun?

> 💡 **Pro tip:** Threshold **validation set** pe chuno, test pe nahi (warna wahi L1-CH16 wala chhota leakage). Production me threshold ek config value hoti hai jo business ke saath badli ja sakti hai bina model retrain kiye. ⚙️

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH03 4 "predict_proba, threshold, ROC-AUC, cost-based threshold"` 🔥

---

## 📅 Day 5: GridSearchCV, joblib aur model ko "ship" karna 🚢

### 📖 Samjho

**Hyperparameter tuning:** `max_depth` 5 ho ya 10? `n_estimators` 100 ya 300? Haath se try karna boring aur galti wala. **`GridSearchCV`** saare combinations ko cross-validation ke saath try karta hai aur best chunta hai. (L1-CH16 ka "saare thresholds try karo" yaad hai? Bilkul wahi, bas automatic! 🤖)

**Pipeline ke andar parameters ka naam:** `stepname__param` (do underscore!):
- `"model__max_depth"` → `model` step ka `max_depth`
- `"prep__num__impute__strategy"` → prep → num → impute ka `strategy`
- Tum `"model"` step ko hi badal sakte ho: `{"model": [LogisticRegression(), RandomForestClassifier()]}` 🤯

**Combinations ka hisaab:** 3 values × 4 values × 5 folds = 60 trainings. Bada grid = bahut time. Bade search ke liye `RandomizedSearchCV` (random combinations, fixed budget).

**Model save karna: `joblib`** 💾
- `joblib.dump(model, "model.joblib")` → file
- `joblib.load("model.joblib")` → wapas object, kisi aur script/server me
- Pipeline save karo to **preprocessing bhi saath** jaata hai. Naya raw data seedha `predict`. ✅
- ⚠️ **Security:** joblib/pickle file load karna = us file ka code chalana. **Kabhi unknown/untrusted source ki model file load mat karo.** 🚨
- ⚠️ Save karte waqt sklearn version note karo; doosre version me load karne pe warning/error aa sakta hai. `requirements.txt` me version pin karo.

### 💻 Code karo

```python
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold, train_test_split
from sklearn.pipeline import Pipeline

from make_data import load_deliveries
from prep import NUMERIC, make_preprocess

df = load_deliveries()
df["is_peak"] = df["hour"].between(12, 14) | df["hour"].between(19, 22)
X = df.drop(columns=["delivery_minutes", "is_late"])
y = df["is_late"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

pipe = Pipeline([("prep", make_preprocess(numeric=NUMERIC + ["is_peak"])),
                 ("model", LogisticRegression(max_iter=1000))])

param_grid = [
    {"model": [LogisticRegression(max_iter=1000)], "model__class_weight": [None, "balanced"]},
    {"model": [RandomForestClassifier(random_state=42)],
     "model__n_estimators": [100, 300], "model__max_depth": [5, None]},
]
search = GridSearchCV(pipe, param_grid, cv=StratifiedKFold(5, shuffle=True, random_state=42),
                      scoring="roc_auc", n_jobs=-1)
search.fit(X_train, y_train)

print("Best params:", {k: v for k, v in search.best_params_.items() if k != "model"})
print("Best model:", type(search.best_params_["model"]).__name__)
print("Best CV ROC-AUC:", round(search.best_score_, 3))
print("Test ROC-AUC:", round(search.score(X_test, y_test), 3))

joblib.dump(search.best_estimator_, "late_model.joblib")       # 💾 save
loaded = joblib.load("late_model.joblib")                      # 📂 load (kal, doosri file me)

new_orders = pd.DataFrame([
    {"city": "Bengaluru", "weather": "storm", "distance_km": 9.5, "items": 5, "hour": 20, "restaurant_rating": 3.8, "is_peak": True},
    {"city": "Mumbai", "weather": "rain", "distance_km": 5.0, "items": 3, "hour": 13, "restaurant_rating": 4.2, "is_peak": True},
    {"city": "Pune", "weather": "clear", "distance_km": 1.2, "items": 1, "hour": 16, "restaurant_rating": 4.6, "is_peak": False},
])
for p in loaded.predict_proba(new_orders)[:, 1]:
    print(f"Late hone ka chance: {p:.0%}")
```

**Output:**
```
Best params: {'model__class_weight': None}
Best model: LogisticRegression
Best CV ROC-AUC: 0.964
Test ROC-AUC: 0.968
Late hone ka chance: 100%
Late hone ka chance: 61%
Late hone ka chance: 0%
```

**Kya hua?** 🔍
- GridSearch ne 6 configurations × 5 folds = 30 trainings ki aur **Logistic Regression** chuna (is data pe seedhe patterns + `is_peak` feature ke saath ye best hai).
- CV score (0.964) aur test score (0.968) kareeb hain → model ne overfit nahi kiya, estimate bharose layak hai. ✅
- Storm + Bengaluru + dinner rush + 9.5 km = pakka late. Pune, saaf mausam, 1.2 km = pakka time pe. Beech wala Mumbai baarish order = 61%, "shayad". Ye realistic lagta hai! 🎯

> ⚠️ **Version note:** naye scikit-learn versions (1.10+) me `LogisticRegression` ka regularization parameter `C` deprecate hokar `alpha` (= 1/C) aa raha hai. Isliye humne yahan `C` tune nahi kiya. Apne version ke docs verify karo.

**Model ko API me lagao** (L1-CH11 FastAPI yaad hai?), `projects/ch03-sklearn/serve.py`:

```python
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Late Order Predictor")
model = joblib.load("late_model.joblib")      # server start pe ek hi baar load


class Order(BaseModel):
    city: str
    weather: str
    distance_km: float
    items: int
    hour: int
    restaurant_rating: float | None = None


@app.post("/predict")
def predict(order: Order):
    row = order.model_dump()
    row["is_peak"] = 12 <= row["hour"] <= 14 or 19 <= row["hour"] <= 22   # training jaisi feature!
    proba = float(model.predict_proba(pd.DataFrame([row]))[:, 1][0])
    return {"late_probability": round(proba, 3), "send_coupon": proba >= 0.3}
```

⚠️ Dhyan do: `is_peak` ko server me **exactly training jaisa** banaya. Training aur serving me feature alag bane to model chupke se galat ho jaata hai. Isko **training-serving skew** kehte hain, production ML ka sabse sneaky bug! 🐍

### 🧪 Khud karo (Mission)

- [ ] GridSearch me kNN bhi jodo (`"model__n_neighbors": [5, 15, 31]`). Kya result badla?
- [ ] `pd.DataFrame(search.cv_results_)` me `mean_test_score` aur `params` columns dekho, sort karo
- [ ] `serve.py` chalao (`uvicorn serve:app --reload`) aur `/docs` se 3 orders predict karo
- [ ] 🌶️ `is_peak` ko `FunctionTransformer` se pipeline ke **andar** le aao, taaki serving me alag se banana hi na pade (training-serving skew ka asli ilaaj)

> 💡 **Pro tip:** Model file ke saath ek chhota `model_card.md` rakho: data kya tha, kaunsa metric, kitna score, threshold kya hai, kaun se cases me kharab chalta hai, sklearn version. Ye "model card" industry standard hai (L3-CH13 me detail). 📋

✅ **Day 5 done?** → `python tracker/progress.py log L2-CH03 5 "GridSearchCV, joblib, FastAPI serving, training-serving skew"` 🔥

---

## 📝 Complete Revision Notes

> sklearn workflow ek page me. 🧪

### 1. sklearn API
- **Estimator:** `fit(X, y)`, `predict(X)`, `predict_proba(X)`, `score(X, y)`.
- **Transformer:** `fit`, `transform`, `fit_transform` (sirf train pe!).
- Hyperparameters constructor me; seekhe hue params `_` wale attributes (`coef_`, `feature_importances_`).

### 2. Preprocessing
- `SimpleImputer(strategy="median")` missing values; `add_indicator=True` "missing tha" flag.
- `StandardScaler()` mean 0, std 1 (kNN, logistic, neural nets ke liye zaroori; trees ke liye nahi).
- `OneHotEncoder(handle_unknown="ignore")` text categories → 0/1 columns.
- `ColumnTransformer([("num", ..., num_cols), ("cat", ..., cat_cols)])`.
- `Pipeline([("prep", ...), ("model", ...)])` → leakage-free, ek object, ek file.
- **Target leakage check:** "prediction ke waqt ye column hoga?" (jaise `delivery_minutes`).

### 3. Cross-validation
- `StratifiedKFold(n_splits=5, shuffle=True, random_state=42)`
- `cross_val_score(pipe, X, y, cv=cv, scoring="roc_auc")` → mean ± std.
- Pipeline pe CV = har fold me preprocessing alag fit.

### 4. Models
- Linear/Logistic (simple, explainable), kNN (padosi, scaling chahiye), Decision Tree (explainable, overfit-prone), Random Forest (trees ka vote, strong default), k-Means (unsupervised clusters, K chunna padta hai).
- **Better features > fancier model** (`is_peak`: 0.945 → 0.964).

### 5. Metrics
- Regression: MAE, RMSE, R².
- Classification: accuracy, precision, recall, F1 (threshold pe depend); ROC-AUC, PR-AUC (threshold-free).
- `predict_proba` + custom threshold; threshold ko business cost se chuno (validation pe).

### 6. Tuning aur shipping
- `GridSearchCV(pipe, param_grid, cv=..., scoring=...)`; names `step__param`; `best_params_`, `best_score_`, `best_estimator_`, `cv_results_`.
- `RandomizedSearchCV` bade search spaces ke liye.
- `joblib.dump/load`; untrusted model files kabhi load mat karo; sklearn version pin karo.
- **Training-serving skew:** features training aur serving me exactly same banao (best: pipeline ke andar).

### Cheat-sheet

| Kaam | Code |
|---|---|
| Split | `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)` |
| Preprocess | `ColumnTransformer([...])` |
| Pipeline | `Pipeline([("prep", prep), ("model", model)])` |
| CV | `cross_val_score(pipe, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=42), scoring="roc_auc")` |
| Probability | `pipe.predict_proba(X)[:, 1]` |
| Threshold | `(proba >= 0.3).astype(int)` |
| Report | `classification_report(y, pred, digits=3)` |
| AUC | `roc_auc_score(y, proba)` |
| Tune | `GridSearchCV(pipe, {"model__max_depth": [3, 5, None]}, cv=5)` |
| Save/Load | `joblib.dump(pipe, "m.joblib")`, `joblib.load("m.joblib")` |

### ⚠️ Common galtiyan
1. Test pe `fit_transform` (sahi: sirf `transform`, ya Pipeline).
2. Target-derived column (jaise `delivery_minutes`) X me chhod dena.
3. Categories ko 1, 2, 3 number dena (one-hot ki jagah).
4. Ek lucky split pe model chunna (CV karo).
5. Threshold aur hyperparameters test set dekh ke chunna.
6. Pipeline ke bahar feature engineering, serving me alag → training-serving skew.
7. Random internet se `.joblib`/`.pkl` file load karna (security risk).

### 🔑 Yaad rakhne wali 5 baatein
1. sklearn me sab `fit` / `predict` / `transform`; ek seekha, sab aaya.
2. Saari preprocessing `Pipeline` + `ColumnTransformer` me = no leakage.
3. Models ko stratified CV se compare karo; simple model pehle.
4. Threshold business decision hai; metric ko paise me badlo.
5. Pipeline save karo (`joblib`), serving me same features, version pin.

---

## 🧠 Quiz Time

**Q1.** `StandardScaler` ka `fit` test data pe kyun nahi karna chahiye?
<details><summary>Answer dekho 👀</summary>

Test ka mean/std training me "leak" ho jaata hai aur test data alag scale pe aata hai. Train pe `fit`, dono pe `transform` (Pipeline ye apne aap karta hai).
</details>

**Q2.** Pipeline me step ka naam `"model"` hai. `GridSearchCV` me `RandomForestClassifier` ka `max_depth` kaise likhoge?
<details><summary>Answer dekho 👀</summary>

`"model__max_depth": [5, 10, None]` (do underscore).
</details>

**Q3.** City column me "Mumbai, Delhi, Pune" ko 1, 2, 3 encode karne me kya problem hai?
<details><summary>Answer dekho 👀</summary>

Model order/doori maan lega (Pune = 3 × Mumbai, Delhi beech me), jo bakwaas hai. `OneHotEncoder` use karo.
</details>

**Q4.** Model A: CV ROC-AUC 0.90 ± 0.01. Model B: 0.91 ± 0.08. Kaunsa chunoge?
<details><summary>Answer dekho 👀</summary>

Aksar **A**. B ka std bahut zyada hai (folds ke hisaab se 0.83 se 0.99 tak jhool raha hai), matlab unstable/unreliable. 0.01 ka mean farak noise ho sakta hai.
</details>

**Q5.** 🐛 Bug dhundho: model training me 99.9% accuracy de raha hai.
```python
X = df.drop(columns=["is_late"])
y = df["is_late"]
```
<details><summary>Answer dekho 👀</summary>

`delivery_minutes` X me reh gaya, aur `is_late = delivery_minutes > 50`. **Target leakage!** Order place hote waqt minutes pata nahi hote. `drop(columns=["delivery_minutes", "is_late"])`.
</details>

**Q6.** ROC-AUC = 0.5 ka kya matlab hai?
<details><summary>Answer dekho 👀</summary>

Model random andaze jitna achha hai: late aur on-time ko alag karne ki koi kabiliyat nahi.
</details>

**Q7.** Threshold 0.5 se 0.3 karne pe "late" class ka recall aur precision kis direction me jayenge?
<details><summary>Answer dekho 👀</summary>

Recall **badhega** (zyada orders "late" kahe jaayenge, kam miss), precision aam taur pe **ghatega** (zyada false alarms). Upar ke output me: recall 0.822 → 0.936, precision 0.890 → 0.831.
</details>

**Q8.** Training-serving skew kya hai? Ek example do.
<details><summary>Answer dekho 👀</summary>

Training aur production me features alag tarike se banna. Example: training me `is_peak` 12-14 aur 19-22 tha, server code me galti se 12-15 likh diya. Model chalega, lekin chupke se galat predictions. Ilaaj: feature logic pipeline ke andar ya shared function me.
</details>

---

## 👾 Boss Fight: "Late Order Predictor": end-to-end ML pipeline 🛵🤖

**Mission:** Ek poora, production-jaisa classification project banao: data → EDA → pipeline → model comparison → tuning → threshold → saved model → API. Ise apne portfolio ka pehla "ML Engineer" project banao. 🌟

**Steps:**
1. Structure:
   ```
   projects/ch03-sklearn/
   ├── README.md
   ├── make_data.py         # ya koi real dataset (neeche bonus)
   ├── prep.py
   ├── train.py             # CV compare + GridSearch + threshold + save
   ├── serve.py             # FastAPI /predict
   ├── model_card.md
   └── tests/test_model.py
   ```
2. **EDA** (L2-CH02): 3 charts (late ratio by city, by weather, distance vs minutes) README me.
3. **train.py:** kam se kam 4 models ko 5-fold stratified CV (ROC-AUC) se compare karo, table print karo.
4. Kam se kam **2 engineered features** jodo aur unka fayda CV score se dikhao.
5. `GridSearchCV` se best model + params.
6. **Threshold:** validation set pe ₹200 (FN) / ₹30 (FP) cost model se best threshold chuno.
7. Final model test set pe **sirf ek baar**: ROC-AUC + chosen threshold pe classification report.
8. `joblib` se save; `serve.py` me `/predict` jo `late_probability` aur `send_coupon` de.
9. **Tests:** model file load hoti hai; probability 0-1 ke beech; unknown city pe crash nahi; storm + 10 km order ka probability clear + 1 km se zyada.
10. `model_card.md`: data, features, metrics, threshold, limitations (synthetic data!), sklearn version.

**Done ki pehchaan (acceptance criteria):**
- [ ] Model comparison table (mean ± std) README me
- [ ] Engineered features ka before/after score
- [ ] Threshold cost-based reasoning ke saath chuna
- [ ] Test set sirf ek baar use (code me clear)
- [ ] `/predict` endpoint chalta hai, training jaisi features banata hai
- [ ] 4+ tests pass; `requirements.txt` me versions pinned
- [ ] Model card complete

**🌶️ Bonus:** Synthetic data ki jagah ek **real dataset** use karo (jaise Kaggle ka Titanic ya koi public delivery-time dataset; license check karo). Aur `permutation_importance` se batao kaunsi features sabse important hain. 🌶️🌶️

> Commit karo: `git add projects/ch03-sklearn && git commit -m "Boss fight: late order predictor pipeline" && git push`

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| sklearn `Pipeline` kyun use karte hain? | Preprocessing + model ek object: leakage-free CV, ek line predict, ek file save, training-serving consistency. |
| `fit`, `transform`, `fit_transform` me fark? | `fit` parameters seekhta hai (mean/std), `transform` lagata hai, `fit_transform` dono (sirf train pe). |
| Cross-validation kyun? K kitna? | Ek split lucky/unlucky ho sakta hai; CV stable estimate + variance deta hai. Aam taur pe 5 ya 10; chhote data pe zyada. Classification me stratified. |
| Random Forest vs Decision Tree? | Forest = bahut saare trees (bootstrap samples + random features) ka vote → variance kam, overfitting kam, accuracy zyada; explainability kam. |
| ROC-AUC vs F1 kab? | AUC threshold-free ranking quality, models compare karne ke liye. F1 ek specific threshold pe balance. Bahut imbalanced me PR-AUC. |
| Threshold kaise chunoge? | Validation set pe, business cost (FN vs FP) ya target recall/precision ke hisaab se; config me rakho. |
| GridSearch vs RandomizedSearch? | Grid saare combos (chhote spaces); Randomized fixed budget me random combos (bade spaces me zyada efficient). |
| Model deploy karne me kya dhyan rakhoge? | Pipeline save, version pin, same feature code, input validation (Pydantic), monitoring (drift), untrusted pickle load na karna. |

---

## 🌍 Real Duniya me

- **Food delivery / quick commerce:** ETA prediction (regression) aur "late risk" (classification) har order pe real-time. Features: distance, rider availability, weather, restaurant prep time history.
- **Banking & insurance (bade Indian banks aur unke GCCs):** credit risk, churn, fraud models aaj bhi zyada-tar sklearn/gradient boosting pe. Explainability aur model cards regulators ke liye zaroori.
- **LLM era me bhi:** LLM apps me chhote classic ML models bahut kaam aate hain: query router ("ye sawal billing hai ya tech?"), spam filter, "kya is jawab pe user khush hoga?" predictor. Sasta, tez, explainable. 🧠
- **Typical architecture:** `train.py` (scheduled, jaise nightly) → model registry (version) → FastAPI service `/predict` → logs → drift monitoring → retrain. (L4 me MLOps/LLMOps.)

---

## 📚 Free Resources

- **scikit-learn User Guide** (pipelines, model evaluation, cross-validation sections): https://scikit-learn.org/stable/user_guide.html
- **scikit-learn MOOC (official, free, by Inria):** https://inria.github.io/scikit-learn-mooc/
- **StatQuest** (YouTube: "StatQuest ROC and AUC", "StatQuest random forests", "StatQuest cross validation" search karein)
- **Kaggle Learn: Intermediate Machine Learning** (pipelines, leakage, cross-validation): https://www.kaggle.com/learn
- **Google ML Crash Course: Classification module** (ROC/AUC, thresholds): https://developers.google.com/machine-learning/crash-course
- **"Hands-On Machine Learning with Scikit-Learn, Keras & TensorFlow"** (Aurélien Géron; book paid hai, lekin uske notebooks GitHub pe free hain: "ageron handson-ml3" search karein)

---

## ✅ Chapter Checklist

- [ ] sklearn ka `fit`/`predict`/`transform`/`score` API samajh gaya
- [ ] Regression metrics (MAE, RMSE, R²) aur classification metrics alag kar sakta hoon
- [ ] `SimpleImputer`, `StandardScaler`, `OneHotEncoder`, `ColumnTransformer`, `Pipeline`
- [ ] Target leakage pehchaan sakta hoon ("prediction ke waqt column hoga?")
- [ ] Stratified K-fold CV se 4 models compare kiye
- [ ] Feature engineering se score badhaya
- [ ] `predict_proba`, threshold tuning, ROC-AUC, cost-based threshold
- [ ] `GridSearchCV` with pipeline (`step__param`), `joblib` save/load
- [ ] FastAPI se model serve kiya, training-serving skew samjha
- [ ] Boss Fight: Late Order Predictor GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🧪 MODEL MAKER  UNLOCKED!  🎉
   +200 XP  ·  Chapter L2-CH03 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH03
git add . && git commit -m "Complete L2-CH03: scikit-learn Workflow" && git push
```

## ⏭️ Agle Chapter me...

`model.fit()` ek line hai, lekin uske andar kya hota hai? 🤔 Model "seekhta" kaise hai? Ek pahaad ki kalpana karo jisme aankh pe patti bandhi hai aur tumhe sabse neeche ki ghaati tak pahunchna hai, sirf pairon se dhalaan mehsoos karke. ⛰️🙈 Yahi hai **Gradient Descent**, har neural network aur har LLM ki training ka dil. Agle chapter me tum ise NumPy me khud likhoge, aur **backpropagation** ka darr hamesha ke liye khatam! 💪

👉 [L2-CH04: Math 3: Loss Gradient Descent Backprop](ch04-math-loss-gradient-descent-backprop.md)

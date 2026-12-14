# 🐼 L2-CH02: Pandas aur Data Visualization

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 🐼 Panda Tamer · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** Kisi bhi CSV dataset ko load, clean, filter, group aur merge karke charts ke saath ek proper EDA (Exploratory Data Analysis) report banana.
> 📌 **Pehle ye aana chahiye:** [L2-CH01: NumPy](ch01-numpy.md) · [L1-CH10: SQL Basics](../01-level-1-foundation/ch10-sql-basics.md) (groupby/join samajhne me madad karega)

---

## 🎬 Kahani: Swiggy ka naya data analyst

Tumhe ek food delivery startup me internship mili hai. 🛵 Pehle din manager ne ek CSV file bheji: 3 mahine ke orders. Aur poocha:

- "Kaunse city me sabse zyada revenue hai?"
- "Mumbai me delivery late kyun ho rahi hai?"
- "Kis cuisine ki rating sabse achhi hai?"
- "Raat 10 baje rush hota hai kya?"

Excel khologe? 300 rows tak theek hai. Lekin asli company me **lakhon rows** hoti hain, aur ye report har hafte chahiye. 😰

Yahan entry hoti hai **Pandas** ki: Python me Excel + SQL ka superhero version. 10 line code, aur saare jawab. Aur **Matplotlib** un jawabon ko charts me badal deta hai, kyunki manager table nahi padhte, **chart dekhte hain**. 📊

Aur haan, AI Engineer ke liye ye skip karne wali cheez nahi: RAG ke documents ka metadata, LLM evaluation results, fine-tuning datasets, sab Pandas me hi saaf hote hain. Is chapter me hum yahi seekhenge.

---

## 📅 Day 1: Series, DataFrame aur Data se pehli mulaqat

### 📖 Samjho

**Pandas** = tabular (table jaisa) data ke saath kaam karne ki library. Iske 2 main hero hain:

| Cheez | Kya hai | Analogy |
|---|---|---|
| **Series** | Ek column: values + unke labels (**index**) | Attendance register ka ek column |
| **DataFrame** | Bahut saari Series ek saath, same index share karti hui | Poora Excel sheet |

**Index** = har row ka label/address. Default `0, 1, 2...` hota hai, lekin naam, date, kuch bhi ho sakta hai. Andar se har column ek NumPy-jaisa array hai, isliye Pandas bhi vectorized aur fast hai.

**Data load karna:** `pd.read_csv("file.csv")` CSV ko DataFrame me badal deta hai. Similar functions: `read_excel`, `read_json`, `read_sql`, `read_parquet` (bade data ke liye fast format).

**Naye dataset ke saath pehle 5 minute (hamesha yahi karo):**

| Command | Kya batata hai |
|---|---|
| `df.head()` / `df.tail()` | Pehli/aakhri 5 rows, data dikhta kaisa hai |
| `df.shape` | (rows, columns) |
| `df.info()` | Har column ka type aur kitni values missing NAHI hain |
| `df.describe()` | Numeric columns ka count, mean, std, min, quartiles, max |
| `df["col"].value_counts()` | Category column me kaunsi value kitni baar |
| `df.dtypes` | Sirf column types |
| `df.columns` | Column names |

`describe()` me **25%, 50%, 75%** = quartiles. 50% = **median** (beech wali value). Agar mean aur median me bahut fark ho to data me outliers ya skew hai. (Ye L1-CH13 ka statistics yaad karo.)

⚠️ **Pandas version note:** Is chapter ke outputs **pandas 3.x** pe banaye gaye hain. pandas 3 me text columns ka dtype `str` dikhta hai; pandas 2.x me `object` dikhega. Dono ka kaam same hai.

**Hamara dataset:** Koi bahar ka download nahi, hum khud ek realistic dataset banayenge (fixed seed ke saath, taaki tumhare aur mere numbers same aayein). 300 food orders, 4 cities, 6 restaurants.

### 💻 Code karo

```bash
pip install pandas matplotlib
```

`projects/l2-ch02/make_data.py`:

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 300
cities = rng.choice(["Bengaluru", "Mumbai", "Delhi", "Pune"], size=n, p=[0.35, 0.25, 0.25, 0.15])
rest_id = rng.integers(1, 7, size=n)
dates = pd.Timestamp("2026-01-01") + pd.to_timedelta(rng.integers(0, 90, size=n), unit="D")
hour = rng.choice([9, 13, 14, 20, 21, 22], size=n)
amount = rng.normal(350, 120, size=n).clip(80).round(0)
delivery = (rng.normal(32, 8, size=n) + (cities == "Mumbai") * 6).clip(10).round(0)
rating = rng.choice([1, 2, 3, 4, 5], size=n, p=[0.05, 0.08, 0.2, 0.37, 0.3]).astype(float)
rating[rng.random(n) < 0.1] = np.nan          # ~10% ne rating nahi di

orders = pd.DataFrame({
    "order_id": np.arange(1001, 1001 + n),
    "order_time": [f"{d.date()} {h:02d}:00" for d, h in zip(dates, hour)],
    "city": cities,
    "restaurant_id": rest_id,
    "amount": amount,
    "delivery_min": delivery,
    "rating": rating,
})
orders.to_csv("orders.csv", index=False)

restaurants = pd.DataFrame({
    "restaurant_id": [1, 2, 3, 4, 5, 6],
    "name": ["Sharma Dhaba", "Biryani Blues", "Dosa Corner", "Pizza Point", "Chai Sutta", "Momo Magic"],
    "cuisine": ["North Indian", "Biryani", "South Indian", "Italian", "Snacks", "Chinese"],
})
restaurants.to_csv("restaurants.csv", index=False)
print("orders.csv aur restaurants.csv ban gayi ✅", orders.shape)
```

**Output:**
```
orders.csv aur restaurants.csv ban gayi ✅ (300, 7)
```

Ab pehli mulaqat, `explore.py`:

```python
import pandas as pd
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", None)   # saare columns dikhao

# Series: ek column
s = pd.Series([45, 60, 30], index=["Rahul", "Priya", "Aman"], name="chai_cups")
print(s)
print(s["Priya"], s.mean())

# DataFrame
df = pd.read_csv("orders.csv")
print(df.head(3))
print(df.shape)
df.info()
print(df.describe().round(1))
print(df["city"].value_counts())
```

**Output:**
```
Rahul    45
Priya    60
Aman     30
Name: chai_cups, dtype: int64
60 45.0
   order_id        order_time    city  restaurant_id  amount  delivery_min  rating
0      1001  2026-01-01 22:00   Delhi              4   338.0          35.0     NaN
1      1002  2026-01-04 14:00  Mumbai              5   485.0          41.0     4.0
2      1003  2026-01-20 22:00    Pune              5    80.0          35.0     4.0
(300, 7)
<class 'pandas.DataFrame'>
RangeIndex: 300 entries, 0 to 299
Data columns (total 7 columns):
 #   Column         Non-Null Count  Dtype  
---  ------         --------------  -----  
 0   order_id       300 non-null    int64  
 1   order_time     300 non-null    str    
 2   city           300 non-null    str    
 3   restaurant_id  300 non-null    int64  
 4   amount         300 non-null    float64
 5   delivery_min   300 non-null    float64
 6   rating         270 non-null    float64
dtypes: float64(3), int64(2), str(2)
memory usage: 16.5 KB
       order_id  restaurant_id  amount  delivery_min  rating
count     300.0          300.0   300.0         300.0   270.0
mean     1150.5            3.6   350.9          33.3     3.8
std        86.7            1.8   116.9           8.7     1.1
min      1001.0            1.0    80.0          11.0     1.0
25%      1075.8            2.0   275.0          28.0     3.0
50%      1150.5            4.0   355.0          33.0     4.0
75%      1225.2            5.0   426.0          38.0     5.0
max      1300.0            6.0   731.0          60.0     5.0
city
Bengaluru    111
Delhi         76
Mumbai        74
Pune          39
Name: count, dtype: int64
```

🕵️ **Pehle 5 minute me hi 3 clues mil gaye:**
1. `rating` me sirf 270 non-null → **30 missing values**.
2. `order_time` ka type `str` hai, date nahi → baad me convert karna padega.
3. `order_id` aur `restaurant_id` ka mean/std bekaar hai, ye IDs hain, numbers nahi. `describe()` ko blindly mat padho!

### 🧪 Khud karo (Mission)

- [ ] `make_data.py` aur `explore.py` chalao, output match karo.
- [ ] `df.tail()`, `df.columns`, `df.dtypes` print karo. `df["restaurant_id"].value_counts()` se batao kaunsa restaurant sabse popular hai.
- [ ] Apne 5 doston ki ek dictionary banao (`{"naam": [...], "age": [...], "city": [...]}`) aur `pd.DataFrame(d)` se DataFrame banao, `to_csv("dost.csv", index=False)` se save karke wapas `read_csv` karo.
- [ ] 🌶️ `df.describe(include="all")` chalao. Text columns ke liye `unique`, `top`, `freq` ka kya matlab hai?

> 💡 **Pro tip:** `to_csv` me `index=False` bhoole to file me ek faltu "Unnamed: 0" column aa jaata hai. Ye sabse common beginner galti hai. 😅

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH02 1 "Series, DataFrame, read_csv, info, describe"` 🔥

---

## 📅 Day 2: Select, Filter, Sort, apply aur map

### 📖 Samjho

**Column select karna:**
- `df["amount"]` → ek **Series**
- `df[["city", "amount"]]` → **DataFrame** (double bracket = list of columns)

**Rows select karne ke 2 tareeke** (ye interview favourite hai!):

| | `loc` | `iloc` |
|---|---|---|
| Kis basis pe | **Label** (index naam, column naam) | **Position** (0, 1, 2...) |
| Example | `df.loc[0:2, ["city", "amount"]]` | `df.iloc[0:2, 0:3]` |
| Slice end | **Include** hota hai (`0:2` → 0,1,2) | Exclude hota hai (`0:2` → 0,1) |

Yaad rakhne ki trick: **l**oc = **l**abel, **i**loc = **i**nteger position.

**Filter (boolean mask, NumPy jaisa hi):**
- `df[df["amount"] > 600]`
- Multiple conditions: `&`, `|`, `~` + **brackets zaroori**.
- `df[df["city"].isin(["Pune", "Delhi"])]` → SQL ka `IN`.
- `df.query("amount > 600 and city == 'Bengaluru'")` → SQL jaisa readable string (query ke andar `and`/`or` chalta hai).

**Sort:** `df.sort_values("amount", ascending=False)`. Multiple columns: `sort_values(["city", "amount"], ascending=[True, False])`. Top-N ke liye shortcut: `df.nlargest(3, "amount")`.

**Naya column banana:** `df["gst_amount"] = df["amount"] * 1.05` (vectorized, sabse fast).

**apply aur map:**
- `Series.map(dict)` → har value ko dictionary se badlo. Jo key dict me nahi, wo `NaN` ban jaati hai! ⚠️
- `Series.apply(func)` → har value pe apna function chalao (if-else jaisa custom logic).
- Performance order: **vectorized > map > apply > Python loop.** `apply` andar se loop hi hai, isliye jab vectorized tareeka ho (`np.where`, `pd.cut`, arithmetic) to wahi use karo.

**Copy-on-Write (pandas 3):** `df[df["city"] == "Pune"]["amount"] = 0` (chained assignment) original `df` ko **nahi** badalta. Sahi tareeka: `df.loc[df["city"] == "Pune", "amount"] = 0`. Ek hi `loc` me row condition + column dono.

### 💻 Code karo

```python
import pandas as pd
pd.set_option("display.width", 120)
df = pd.read_csv("orders.csv")

print(df["amount"].head(3))
print(df[["city", "amount"]].head(3))
print(df.loc[0, "city"], df.iloc[0, 2])        # label vs position
print(df.loc[0:2, ["city", "amount"]])         # 0,1,2 teeno!

print(len(df[df["amount"] > 600]))
late_mumbai = df[(df["city"] == "Mumbai") & (df["delivery_min"] > 45)]
print(len(late_mumbai))
print(df[df["city"].isin(["Pune", "Delhi"])].shape)
print(df.query("amount > 600 and city == 'Bengaluru'")[["order_id", "amount"]])

print(df.sort_values("amount", ascending=False).head(3)[["order_id", "city", "amount"]])
print(df.nlargest(3, "delivery_min")[["order_id", "city", "delivery_min"]])
```

**Output:**
```
0    338.0
1    485.0
2     80.0
Name: amount, dtype: float64
     city  amount
0   Delhi   338.0
1  Mumbai   485.0
2    Pune    80.0
Delhi Delhi
     city  amount
0   Delhi   338.0
1  Mumbai   485.0
2    Pune    80.0
2
19
(115, 7)
     order_id  amount
126      1127   731.0
     order_id       city  amount
126      1127  Bengaluru   731.0
237      1238      Delhi   619.0
185      1186      Delhi   597.0
     order_id    city  delivery_min
57       1058  Mumbai          60.0
33       1034  Mumbai          58.0
106      1107  Mumbai          52.0
```

Sabse slow 3 deliveries teeno Mumbai me! 🕵️ Clue note kar lo.

**Naye columns, apply aur map:**

```python
df["amount_with_gst"] = (df["amount"] * 1.05).round(2)    # vectorized
df["is_late"] = df["delivery_min"] > 40                     # True/False column

def bucket(a):
    if a < 200:
        return "Chhota"
    elif a < 450:
        return "Medium"
    return "Bada"

df["order_size"] = df["amount"].apply(bucket)
df["city_code"] = df["city"].map({"Bengaluru": "BLR", "Mumbai": "BOM", "Delhi": "DEL", "Pune": "PNQ"})

print(df[["amount", "amount_with_gst", "is_late", "order_size", "city_code"]].head(4))
print(df["order_size"].value_counts())
print(df["is_late"].mean().round(3))      # True=1, to mean = late %
```

**Output:**
```
   amount  amount_with_gst  is_late order_size city_code
0   338.0           354.90    False     Medium       DEL
1   485.0           509.25     True       Bada       BOM
2    80.0            84.00    False     Chhota       PNQ
3   170.0           178.50    False     Chhota       DEL
order_size
Medium    210
Bada       60
Chhota     30
Name: count, dtype: int64
0.213
```

21.3% orders late hain (40 min se zyada). 😬

### 🐛 Bug dhundho

```python
df[df["city"] == "Pune"]["amount"] = 0
print(df.loc[df["city"] == "Pune", "amount"].sum())   # 0 nahi aaya!
```

Pehli line ek **temporary copy** pe likh rahi hai (chained assignment). pandas 3 me ye kabhi kaam nahi karta (warning deta hai). Fix: `df.loc[df["city"] == "Pune", "amount"] = 0` ✅

### 🧪 Khud karo (Mission)

- [ ] Bengaluru ke wo orders nikalo jinki rating 5 hai aur amount 400 se zyada. Kitne hain?
- [ ] `order_size` wala kaam bina `apply` ke karo: `pd.cut(df["amount"], bins=[0, 200, 450, float("inf")], labels=["Chhota", "Medium", "Bada"], right=False)`. Dono same hain? (Hint: `(a == b).all()`)
- [ ] `df.iloc[-5:, [0, 2, 4]]` ka matlab dimaag me socho, phir chala ke check karo.
- [ ] 🌶️ `map` me ek city dictionary se hata do (jaise Pune). `city_code` me kya aaya? `.fillna("OTHER")` se fix karo.

> 💡 **Pro tip:** `df.query()` aur method chaining (`df.query(...).sort_values(...).head()`) se code SQL jaisa readable banta hai. Code reviews me log isse pasand karte hain.

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH02 2 "loc/iloc, filter, sort, apply, map"` 🔥

---

## 📅 Day 3: groupby, agg, merge aur pivot

### 📖 Samjho

**groupby = "Split → Apply → Combine"** 🍱

Socho school me sab students ke marks ek list me hain. Principal poochti hain "har class ka average?" Tum kya karoge?
1. **Split:** students ko class ke hisaab se alag dheriyon me baanto.
2. **Apply:** har dheri ka average nikalo.
3. **Combine:** sab averages ek table me jodo.

Bilkul yahi `df.groupby("city")["amount"].mean()` karta hai. SQL me `SELECT city, AVG(amount) FROM orders GROUP BY city`.

**Multiple aggregations ek saath (named aggregation):**
```python
df.groupby("city").agg(
    orders=("order_id", "count"),
    revenue=("amount", "sum"),
)
```
Format: `naya_naam=("column", "function")`. Functions: `count, sum, mean, median, min, max, std, nunique, first, last`.

`groupby(...).size()` = har group me kitni rows. `count` missing values skip karta hai, `size` nahi.

**merge = SQL JOIN** 🤝 Orders table me sirf `restaurant_id` hai; naam aur cuisine dusri table me. Dono ko common column pe jodo:

```python
full = orders.merge(restaurants, on="restaurant_id", how="left")
```

| `how=` | Kya rakhta hai | Venn diagram |
|---|---|---|
| `inner` (default) | Sirf jo dono me match ho | Beech ka hissa |
| `left` | Left ki saari rows + match wala right data (warna NaN) | Poora left circle |
| `right` | Right ki saari rows | Poora right circle |
| `outer` | Dono ki saari rows | Dono circles |

⚠️ **Edge cases:**
- Agar right table me ek key **do baar** hai to left ki rows **duplicate** ho jaati hain (row count badh jaata hai). Merge ke baad hamesha `shape` check karo! `validate="many_to_one"` argument se pandas khud check kar deta hai.
- Column names alag ho to: `left_on="rest_id", right_on="restaurant_id"`.
- `pd.concat([df1, df2])` = rows ko neeche-neeche chipkana (same columns), merge nahi.

**pivot_table** = Excel ka pivot: rows me ek category, columns me dusri, cells me aggregate.

### 💻 Code karo

```python
import pandas as pd
pd.set_option("display.width", 120)
df = pd.read_csv("orders.csv")
rest = pd.read_csv("restaurants.csv")

print(df.groupby("city")["amount"].mean().round(1))

summary = (
    df.groupby("city")
      .agg(orders=("order_id", "count"),
           avg_amount=("amount", "mean"),
           avg_delivery=("delivery_min", "mean"),
           revenue=("amount", "sum"))
      .round(1)
      .sort_values("revenue", ascending=False)
)
print(summary)

full = df.merge(rest, on="restaurant_id", how="left", validate="many_to_one")
print(full[["order_id", "restaurant_id", "name", "cuisine"]].head(3))
print(full.shape)
print(full.groupby("cuisine")["rating"].mean().round(2).sort_values(ascending=False))

pivot = pd.pivot_table(full, values="amount", index="city", columns="cuisine", aggfunc="mean")
print(pivot.round(0).iloc[:, :3])
```

**Output:**
```
city
Bengaluru    353.8
Delhi        348.7
Mumbai       370.5
Pune         309.2
Name: amount, dtype: float64
           orders  avg_amount  avg_delivery  revenue
city                                                
Bengaluru     111       353.8          32.1  39276.0
Mumbai         74       370.5          38.4  27419.0
Delhi          76       348.7          31.0  26502.0
Pune           39       309.2          31.6  12059.0
   order_id  restaurant_id         name  cuisine
0      1001              4  Pizza Point  Italian
1      1002              5   Chai Sutta   Snacks
2      1003              5   Chai Sutta   Snacks
(300, 9)
cuisine
Italian         4.20
Biryani         3.83
Snacks          3.82
North Indian    3.73
Chinese         3.69
South Indian    3.67
Name: rating, dtype: float64
cuisine    Biryani  Chinese  Italian
city                                
Bengaluru    368.0    327.0    336.0
Delhi        428.0    331.0    397.0
Mumbai       406.0    353.0    366.0
Pune         266.0    352.0    388.0
```

Manager ke 3 sawalon ke jawab mil gaye: **Bengaluru** revenue me #1, **Mumbai** ki avg delivery 38.4 min (sabse slow), **Italian** ki rating sabse achhi. 🎯

**Join types khud dekho:**

```python
a = pd.DataFrame({"id": [1, 2, 3], "x": ["a", "b", "c"]})
b = pd.DataFrame({"id": [2, 3, 4], "y": ["B", "C", "D"]})
for how in ["inner", "left", "right", "outer"]:
    print(how, a.merge(b, on="id", how=how).to_dict("list"))
```

**Output:**
```
inner {'id': [2, 3], 'x': ['b', 'c'], 'y': ['B', 'C']}
left {'id': [1, 2, 3], 'x': ['a', 'b', 'c'], 'y': [nan, 'B', 'C']}
right {'id': [2, 3, 4], 'x': ['b', 'c', nan], 'y': ['B', 'C', 'D']}
outer {'id': [1, 2, 3, 4], 'x': ['a', 'b', 'c', nan], 'y': [nan, 'B', 'C', 'D']}
```

### 🧪 Khud karo (Mission)

- [ ] Har restaurant (`name`) ka total revenue aur average rating ek table me nikalo, revenue ke hisaab se sort karo.
- [ ] `full.groupby(["city", "cuisine"])["amount"].sum()` chalao. Ye **MultiIndex** hai. `.unstack()` laga ke dekho kya hua.
- [ ] Ek `restaurants` table me jaan boojh ke duplicate row daalo (`pd.concat`) aur merge karo. `shape` kitna badla? `validate="many_to_one"` kya error deta hai?
- [ ] 🌶️ Har city me sabse zyada revenue wala cuisine kaunsa hai? (Hint: groupby sum → `sort_values` → `groupby("city").head(1)`, ya `idxmax`)

> 💡 **Fun fact:** Pandas ko Wes McKinney ne 2008 me ek hedge fund me kaam karte hue banaya tha, kyunki Excel se financial data analysis me unka dimaag kharab ho gaya tha. 😄

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH02 3 "groupby, agg, merge, pivot_table"` 🔥

---

## 📅 Day 4: Missing values, Duplicates aur Datetime

### 📖 Samjho

**Asli data hamesha ganda hota hai.** 🧹 Data scientists ka mazaak hai: "80% time data saaf karne me, 20% time saaf data ki shikayat karne me."

**Missing values (`NaN` = Not a Number):** Pandas me khaali jagah `NaN` (ya `None`/`NaT` dates ke liye) hoti hai.

| Kaam | Code |
|---|---|
| Kitne missing per column | `df.isna().sum()` |
| % missing | `df.isna().mean()` |
| Missing wali rows hatao | `df.dropna()` ya `df.dropna(subset=["rating"])` |
| Bhar do | `df["rating"].fillna(value)` |
| Aage wali value se bharo (time series) | `df["x"].ffill()` |

**Drop karein ya fill?** Koi ek sahi jawab nahi:
- Missing bahut kam (1-5%) aur random → drop chalega.
- Numeric column → **median** se fill (mean outliers se kharab hota hai).
- Category column → sabse common value (mode) ya `"Unknown"`.
- Kabhi-kabhi **missing hona khud ek signal hai** ("rating nahi di" = shayad customer naraz tha?). Tab ek `rating_missing` flag column bana lo.
- ⚠️ NaN ki khaas baat: `np.nan == np.nan` → `False`! Isliye check hamesha `isna()` se.

**Duplicates:** `df.duplicated().sum()` gin ke batata hai, `df.drop_duplicates()` hatata hai. `subset=["order_id"]` se sirf ID pe check karo.

**Datetime:** CSV me date hamesha text aati hai. `pd.to_datetime()` se asli datetime banao, phir `.dt` accessor se jaadu:

| Code | Deta hai |
|---|---|
| `.dt.year`, `.dt.month`, `.dt.day` | Saal, mahina, din |
| `.dt.hour` | Ghanta |
| `.dt.day_name()` | "Monday"... |
| `.dt.dayofweek` | 0 = Monday ... 6 = Sunday |
| `.dt.date` | Sirf date (time hata ke) |

- Date comparison seedha string se: `df[df["order_time"] >= "2026-03-01"]`.
- Do dates ka fark → `Timedelta`: `(d2 - d1).days`.
- **resample** = time ke buckets me groupby: `df.set_index("order_time").resample("W")["amount"].sum()` → weekly revenue. `"D"` = daily, `"W"` = weekly, `"MS"` = month start.
- Load karte waqt hi convert: `pd.read_csv("orders.csv", parse_dates=["order_time"])`.
- Indian format "14/03/2026" ke liye `dayfirst=True` ya exact `format="%d/%m/%Y"` do, warna 03/04 ko March 4 samajh lega! ⚠️

**String columns:** `.str` accessor: `df["city"].str.lower()`, `.str.strip()`, `.str.contains("pur")`, `.str.replace(...)`. User ka typed data (" mumbai", "MUMBAI ") saaf karne me bahut kaam aata hai.

### 💻 Code karo

```python
import pandas as pd
pd.set_option("display.width", 120)
df = pd.read_csv("orders.csv")

print(df.isna().sum())
print(df["rating"].isna().mean().round(2))

print(df.dropna(subset=["rating"]).shape)
df["rating_filled"] = df["rating"].fillna(df["rating"].median())
print(df["rating_filled"].isna().sum(), df["rating"].median())

dup = pd.concat([df, df.head(2)])          # 2 duplicate rows jaan boojh ke
print(dup.duplicated().sum(), dup.drop_duplicates().shape)

df["order_time"] = pd.to_datetime(df["order_time"])
print(df["order_time"].dtype)
df["month"] = df["order_time"].dt.month
df["day_name"] = df["order_time"].dt.day_name()
df["hour"] = df["order_time"].dt.hour
print(df[["order_time", "month", "day_name", "hour"]].head(3))

print(df.groupby("hour")["order_id"].count())        # rush hour?
print(df[df["order_time"] >= "2026-03-01"].shape)
print(df.set_index("order_time").resample("MS")["amount"].sum())
print((df["order_time"].max() - df["order_time"].min()).days)
```

**Output:**
```
order_id          0
order_time        0
city              0
restaurant_id     0
amount            0
delivery_min      0
rating           30
dtype: int64
0.1
(270, 7)
0 4.0
2 (300, 8)
datetime64[us]
           order_time  month  day_name  hour
0 2026-01-01 22:00:00      1  Thursday    22
1 2026-01-04 14:00:00      1    Sunday    14
2 2026-01-20 22:00:00      1   Tuesday    22
hour
9     50
13    49
14    52
20    46
21    46
22    57
Name: order_id, dtype: int64
(91, 11)
order_time
2026-01-01    34679.0
2026-02-01    38697.0
2026-03-01    31880.0
Freq: MS, Name: amount, dtype: float64
89
```

Raat **10 baje** (hour 22) sabse zyada orders! 🌙 (pandas 2.x me dtype `datetime64[ns]` dikhega, koi farak nahi.)

### 🧪 Khud karo (Mission)

- [ ] Ek `rating_missing` flag column banao (`df["rating"].isna()`). Kya missing rating wale orders ki average delivery time zyada hai? (groupby se check karo)
- [ ] Har `day_name` ka total revenue nikalo. Weekend (Saturday/Sunday) vs weekday me kya fark hai?
- [ ] Ek messy Series banao: `pd.Series([" Mumbai", "mumbai ", "MUMBAI", "Pune"])` aur `.str.strip().str.title()` se saaf karke `value_counts()` karo.
- [ ] 🌶️ Weekly (`"W"`) revenue nikalo aur sabse achha aur sabse bura hafta batao (`idxmax`, `idxmin`).

> 💡 **Pro tip:** LLM projects me bhi yahi kaam hota hai: chat logs ka timestamp parse karna, "peak usage hour" nikalna, empty responses (`NaN`) count karna. L4-CH06 (Observability) me ye skill seedha kaam aayegi.

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH02 4 "missing values, duplicates, datetime, resample"` 🔥

---

## 📅 Day 5: Matplotlib basics aur EDA Workflow

### 📖 Samjho

**Matplotlib** = Python ki sabse purani aur base plotting library. Seaborn, Pandas `.plot()`, sab andar se Matplotlib hi use karte hain.

**Do important objects:**
- **Figure** = poora canvas/kagaz 🖼️
- **Axes** = kagaz pe ek chart (ek figure me kai axes ho sakte hain)

```python
fig, ax = plt.subplots()            # 1 chart
fig, axes = plt.subplots(2, 2)      # 2x2 grid, axes[row, col]
```

**Kaunsa chart kab?** (data ka "kaam" chart chunta hai)

| Sawal | Chart | Function |
|---|---|---|
| Time ke saath kaise badla? | **Line** | `ax.plot(x, y)` |
| Categories ka comparison? | **Bar** (lambe naam ho to horizontal) | `ax.bar(cats, vals)` / `ax.barh` |
| Ek number ka distribution (kaisa faila hai)? | **Histogram** | `ax.hist(values, bins=20)` |
| Do numbers ka rishta? | **Scatter** | `ax.scatter(x, y)` |
| Groups ka distribution compare? | **Box plot** | `ax.boxplot(...)` |

**Achhe chart ke rules:**
- Har chart pe **title + axis labels (units ke saath)**. Bina label ka chart = bina naam ka answer sheet. ❌
- Ek chart = ek message. Title me hi insight likh sakte ho: "Mumbai me delivery sabse slow".
- Ek series = ek colour. Rainbow colours bina wajah mat lagao.
- **Do alag y-axis wala chart (dual axis) mat banao.** Do measures ho to do alag charts.
- Bar charts ka y-axis **0 se** shuru hona chahiye, warna chhota fark bada dikhta hai (misleading).
- Pie chart se bacho; bar chart zyada saaf comparison deta hai.

**Pandas shortcut:** `df["col"].plot(kind="hist")`, `series.plot(kind="barh")`. Andar se matplotlib.

**Save:** `plt.savefig("chart.png", dpi=120, bbox_inches="tight")`. Script me `plt.show()` window kholta hai; Jupyter/Colab me chart apne aap dikhta hai.

**EDA (Exploratory Data Analysis) workflow** 🔍 = model banane se pehle data ko samajhna:

1. **Sawal likho** (business questions). Bina sawal ke EDA = time pass.
2. **Load + pehli nazar:** `shape`, `head`, `info`, `describe`.
3. **Clean:** types fix (dates), missing values, duplicates, galat values (negative amount?).
4. **Univariate** (ek column): histogram, `value_counts`.
5. **Bivariate** (do columns): groupby, scatter, `corr()`.
6. **Insights likho:** har chart ke neeche 1-2 line "iska matlab kya hai".
7. **Next steps:** kya aur data chahiye, kya model banana hai.

**Correlation (`df.corr()`)** −1 se 1: 1 = saath badhte hain, −1 = ulta, 0 ≈ koi **linear** rishta nahi. ⚠️ Correlation ≠ causation: aaiscream sales aur doobne ki ghatnayein dono garmi me badhti hain, aaiscream doobne ka kaaran nahi hai! 🍦

### 💻 Code karo

`eda_dashboard.py`:

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("orders.csv", parse_dates=["order_time"])
rest = pd.read_csv("restaurants.csv")
df = df.merge(rest, on="restaurant_id", how="left")

fig, axes = plt.subplots(2, 2, figsize=(11, 8))

# 1) Line: weekly revenue (trend)
weekly = df.set_index("order_time").resample("W")["amount"].sum()
axes[0, 0].plot(weekly.index, weekly.values, linewidth=2, marker="o")
axes[0, 0].set_title("Weekly revenue (₹)")
axes[0, 0].set_xlabel("Week")
axes[0, 0].set_ylabel("₹")
axes[0, 0].tick_params(axis="x", rotation=45)

# 2) Bar: city-wise orders (comparison)
city_counts = df["city"].value_counts()
axes[0, 1].bar(city_counts.index, city_counts.values)
axes[0, 1].set_title("City-wise orders")
axes[0, 1].set_ylabel("Orders")

# 3) Histogram: amount distribution
axes[1, 0].hist(df["amount"], bins=20, edgecolor="white")
axes[1, 0].set_title("Order amount distribution")
axes[1, 0].set_xlabel("₹")
axes[1, 0].set_ylabel("Kitne orders")

# 4) Scatter: amount vs delivery time (rishta?)
axes[1, 1].scatter(df["amount"], df["delivery_min"], s=12, alpha=0.6)
axes[1, 1].set_title("Amount vs Delivery time")
axes[1, 1].set_xlabel("₹")
axes[1, 1].set_ylabel("Minutes")

plt.tight_layout()
plt.savefig("eda_dashboard.png", dpi=120)
print("Saved eda_dashboard.png ✅")

print(df[["amount", "delivery_min", "rating"]].corr().round(2))
print(df.groupby("city")["delivery_min"].mean().round(1).sort_values(ascending=False))
```

**Output:**
```
Saved eda_dashboard.png ✅
              amount  delivery_min  rating
amount          1.00          0.02    0.01
delivery_min    0.02          1.00   -0.01
rating          0.01         -0.01    1.00
city
Mumbai       38.4
Bengaluru    32.1
Pune         31.6
Delhi        31.0
Name: delivery_min, dtype: float64
```

`eda_dashboard.png` me 4 charts aayenge. **Insights:**
- Histogram: zyada orders ₹250-450 ke beech, bell-curve jaisa. Ek-do ₹600+ ke outliers.
- Scatter: points bikhre hue, `corr` 0.02 → bada order hone se delivery slow **nahi** hoti.
- Mumbai ki delivery ~6 min slower hai, aur ye city ki wajah se hai, order size ki wajah se nahi. (Asli kaaran ke liye traffic/distance data chahiye: "next step".)

### 🧪 Khud karo (Mission)

- [ ] Ek horizontal bar chart banao: cuisine-wise average order amount (`groupby` → `sort_values` → `ax.barh`).
- [ ] Hour-wise orders ka bar chart banao. Title me insight likho (jaise "Raat 10 baje peak").
- [ ] Box plot: city-wise delivery time (`df.boxplot(column="delivery_min", by="city")`). Mumbai ka box upar hai?
- [ ] 🌶️ Seaborn try karo (`pip install seaborn`): `sns.histplot(df, x="amount", hue="city")`. Matplotlib se kitna kam code laga?

> 💡 **Pro tip:** Colab/Jupyter notebook EDA ke liye best hai (chart turant dikhte hain). Lekin final report ke liye clean `.py` script ya notebook + README do. Interviewers notebook me **markdown insights** dekhna pasand karte hain, sirf code nahi.

✅ **Day 5 done?** → `python tracker/progress.py log L2-CH02 5 "matplotlib charts aur EDA workflow"` 🔥

---

## 📝 Complete Revision Notes

### Core concepts

- **Pandas:** tabular data ki library (Excel + SQL Python me). Andar NumPy arrays.
- **Series:** ek column = values + index. **DataFrame:** columns ka collection, shared index.
- **Index:** har row ka label. Default 0..n-1.
- **dtype:** `int64`, `float64`, `str`/`object` (text), `bool`, `datetime64`, `category`.
- **loc vs iloc:** loc = label (slice end included), iloc = position (end excluded).
- **Boolean filtering:** `df[cond]`, `&`/`|`/`~` + brackets; `isin` = SQL IN; `query()` = string condition.
- **Vectorized > map > apply > loop** (speed order).
- **groupby:** split → apply → combine. Named agg: `agg(naam=("col", "func"))`.
- **merge:** SQL JOIN (`inner/left/right/outer`). `concat`: rows/columns chipkana.
- **pivot_table:** rows × columns ka aggregate grid.
- **NaN:** missing value; `NaN != NaN`, isliye `isna()`.
- **Datetime:** `to_datetime`, `.dt` accessor, `resample` = time-based groupby.
- **Copy-on-Write (pandas 3):** chained assignment kaam nahi karta; `df.loc[rows, col] = val` use karo.
- **EDA:** sawal → load → clean → univariate → bivariate → insights → next steps.
- **Figure/Axes:** figure = canvas, axes = ek chart. `plt.subplots(r, c)`.

### Syntax cheat-sheet

| Kaam | Code |
|---|---|
| Load / save | `pd.read_csv(f, parse_dates=[...])`, `df.to_csv(f, index=False)` |
| Pehli nazar | `head()`, `shape`, `info()`, `describe()`, `value_counts()`, `nunique()` |
| Select | `df["a"]`, `df[["a","b"]]`, `df.loc[r, c]`, `df.iloc[i, j]` |
| Filter | `df[(df.a > 5) & (df.b == "x")]`, `df[df.c.isin([...])]`, `df.query("a > 5")` |
| Sort / top-N | `sort_values("a", ascending=False)`, `nlargest(n, "a")` |
| New column | `df["c"] = df["a"] * 2`, `np.where(...)`, `pd.cut(...)`, `.map(dict)`, `.apply(func)` |
| Update | `df.loc[df.a > 5, "b"] = 0` |
| Group | `df.groupby("k")["v"].mean()`, `.agg(n=("v","count"))`, `.size()` |
| Join | `a.merge(b, on="k", how="left", validate="many_to_one")` |
| Stack | `pd.concat([df1, df2], ignore_index=True)` |
| Pivot | `pd.pivot_table(df, values, index, columns, aggfunc)` |
| Missing | `isna().sum()`, `dropna(subset=)`, `fillna(v)`, `ffill()` |
| Duplicates | `duplicated().sum()`, `drop_duplicates(subset=)` |
| Dates | `pd.to_datetime(s, format=...)`, `.dt.month/.hour/.day_name()`, `resample("W")` |
| Strings | `.str.strip()/.lower()/.contains()/.replace()` |
| Rename / drop | `df.rename(columns={"a":"b"})`, `df.drop(columns=["a"])` |
| Plot | `fig, ax = plt.subplots()`, `ax.plot/bar/barh/hist/scatter`, `set_title/xlabel/ylabel`, `savefig` |

### Chart chunne ka formula

| Data ka kaam | Chart |
|---|---|
| Trend over time | Line |
| Category comparison | Bar / barh |
| Distribution | Histogram / box plot |
| Do numeric ka rishta | Scatter (+ `corr()`) |

### ⚠️ Common galtiyan

1. `to_csv` bina `index=False` → faltu "Unnamed: 0" column.
2. Chained assignment `df[cond]["col"] = x` → kuch nahi badalta. `loc` use karo.
3. `and`/`or` boolean filter me → `&`/`|` + brackets.
4. Merge ke baad `shape` check na karna → duplicate keys se rows multiply ho jaati hain.
5. `map` me missing keys → chupke se `NaN`.
6. Dates ko string hi rehne dena → sorting/compare galat. Indian `dd/mm/yyyy` me `format`/`dayfirst` do.
7. Mean se fill karna jab outliers hon → median better.
8. Bar chart ka y-axis 0 se na shuru karna, labels/title bhool jaana, dual-axis chart.
9. Correlation ko causation samajhna.

### 🔑 Yaad rakhne wali 5 baatein

1. **Naya data = `head`, `shape`, `info`, `describe`, `isna().sum()` pehle.**
2. **loc = label, iloc = integer position.**
3. **groupby = split → apply → combine (SQL GROUP BY).**
4. **merge = SQL JOIN; baad me hamesha shape check.**
5. **Har chart ek sawal ka jawab de, aur neeche insight likho.**

---

## 🧠 Quiz Time

**Q1.** `df.loc[0:2]` aur `df.iloc[0:2]` kitni-kitni rows denge (default index)?
<details><summary>Answer dekho 👀</summary>

`loc` → 3 rows (0, 1, 2; label slice end include karta hai). `iloc` → 2 rows (0, 1).
</details>

**Q2.** Output kya hoga?
```python
s = pd.Series([10, None, 30])
print(s.mean(), s.count(), s.size)
```
<details><summary>Answer dekho 👀</summary>

`20.0 2 3`. `mean` aur `count` NaN skip karte hain; `size` sab gin leta hai.
</details>

**Q3.** `orders` me 300 rows hain. Restaurants table me `restaurant_id = 4` do baar hai (galti se). `orders.merge(restaurants, on="restaurant_id")` ke baad rows 300 se zyada kyun ho gayi?
<details><summary>Answer dekho 👀</summary>

Har order jiska `restaurant_id` 4 hai, dono matching rows se jud gaya, to wo rows duplicate ho gayi. `validate="many_to_one"` lagao ya pehle `drop_duplicates`.
</details>

**Q4.** 🐛 Bug dhundho:
```python
df[df["rating"] < 2]["flag"] = "bad"
```
<details><summary>Answer dekho 👀</summary>

Chained assignment: copy pe likha, original nahi badla. Fix: `df.loc[df["rating"] < 2, "flag"] = "bad"`.
</details>

**Q5.** Har city ka order count aur average amount ek hi line (ek groupby) me kaise nikaloge?
<details><summary>Answer dekho 👀</summary>

`df.groupby("city").agg(orders=("order_id", "count"), avg_amount=("amount", "mean"))`
</details>

**Q6.** Distribution dekhne ke liye kaunsa chart, aur do numeric columns ka rishta dekhne ke liye kaunsa?
<details><summary>Answer dekho 👀</summary>

Distribution → histogram (ya box plot). Rishta → scatter plot (+ `corr()`).
</details>

**Q7.** `np.nan == np.nan` kya deta hai? Isliye missing check kaise karte hain?
<details><summary>Answer dekho 👀</summary>

`False`. Isliye `pd.isna(x)` / `df.isna()` use karte hain.
</details>

**Q8.** "05/04/2026" Indian date hai (5 April). Pandas ko kaise batao?
<details><summary>Answer dekho 👀</summary>

`pd.to_datetime(s, format="%d/%m/%Y")` ya `dayfirst=True`. Warna May 4 samajh sakta hai.
</details>

---

## 👾 Boss Fight: "Data Detective" EDA Report 🕵️

**Mission:** Ek dataset pe poori EDA report banao: kam se kam **5 charts** aur **har chart ke saath insight**, jaise company ka data analyst banata hai.

**Dataset options** (guaranteed available):
- (A) Is chapter ka `orders.csv` + `restaurants.csv`, lekin `n = 2000` karke aur ek naya column `payment_mode` (`UPI/Card/COD`) add karke.
- (B) scikit-learn ka built-in dataset (internet nahi chahiye agar sklearn installed hai): `from sklearn.datasets import load_wine; df = load_wine(as_frame=True).frame` ya `load_diabetes(as_frame=True).frame`.
- (C) Kaggle ka koi dataset (jaise Titanic) bhi le sakte ho, lekin download/licence khud verify karein.

**Steps:**
1. `projects/l2-ch02-eda-report/` banao. `eda.ipynb` (Colab/Jupyter) ya `eda.py` + `REPORT.md`.
2. Shuru me **5 business sawal** likho (jaise "kaunsa payment mode sabse common hai?").
3. Load + overview: shape, info, describe, missing values table.
4. Cleaning: dates convert, missing values handle (aur **kyun** wo strategy chuni, likho), duplicates.
5. Kam se kam 5 charts: 1 line (trend), 1 bar, 1 histogram, 1 scatter, 1 box plot ya pivot heatmap (`ax.imshow` + colorbar). Har chart ka title + labels.
6. Har sawal ka jawab groupby/merge/pivot se nikalo.
7. `REPORT.md` me: "Top 5 insights" bullets + charts ki images (markdown image syntax: `![chart](charts/<naam>.png)`) + "Next steps / limitations".

**Done ki pehchaan (acceptance criteria):**
- [ ] 5+ charts PNG me `charts/` folder me save, sab pe title + axis labels
- [ ] Missing values aur duplicates handle kiye, strategy likhi
- [ ] Kam se kam 1 `merge` aur 2 `groupby().agg()` use hue
- [ ] REPORT.md me 5 clear insights (numbers ke saath, jaise "Mumbai delivery 6 min slower")
- [ ] Code upar se neeche bina error chalta hai

**🌶️ Bonus:** Ek function `quick_eda(df)` likho jo kisi bhi DataFrame ka shape, dtypes, missing %, aur har numeric column ka histogram apne aap bana de. Ye tumhara reusable tool ban jayega!

> Project ko `projects/l2-ch02-eda-report/` me rakho, README likho, commit + push karo.

> 🌟 **Signature Project unlock:** Ye EDA skills **📊 AI Data Analyst (#3)** ki neev hain: AI jo SQL aur charts banayega, unhe check karne ki samajh yahin se aati hai. [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| `loc` vs `iloc`? | `loc` label-based (slice end inclusive), `iloc` integer position-based (end exclusive). |
| Missing values kaise handle karoge? | Pehle % aur pattern dekho. Kam + random → drop; numeric → median/mean; category → mode/"Unknown"; zarurat ho to missing flag column. Business context dekh ke decide. |
| `merge` vs `concat` vs `join`? | `merge` = column keys pe SQL join; `concat` = rows/columns stack; `df.join` = index pe merge ka shortcut. |
| `apply` slow kyun hai? | Andar se Python loop. Vectorized ops (arithmetic, `np.where`, `.str`, `.dt`) C me chalte hain. |
| groupby kaise kaam karta hai? | Split-apply-combine: key se groups, har group pe function, result combine. |
| EDA me kya karte ho? | Sawal → overview → cleaning → univariate → bivariate/correlation → insights → next steps. |
| Bade CSV (10 GB) ko kaise padhoge? | `chunksize` se tukdon me, `usecols` se sirf zaroori columns, dtypes chhote karo, Parquet format; ya Polars/DuckDB/Spark (verify karein kaunsa team use karti hai). |

---

## 🌍 Real Duniya me

- **Analytics teams (Swiggy, Zomato, Flipkart jaise):** Daily/weekly business reports Pandas + SQL se, dashboards Power BI/Tableau/Superset me.
- **GCCs me banking/insurance:** Transaction data ka cleaning aur feature engineering Pandas me, phir ML model (next chapter: scikit-learn).
- **LLM engineering:** Fine-tuning dataset (prompt, response pairs) ko clean karna, duplicates hatana, length distribution ka histogram dekhna; RAG evaluation results (question, answer, score) ka groupby analysis. LLM ke saath bhi Pandas roz ka tool hai.
- **Typical flow:** `Database/S3 → Pandas (clean + EDA) → features → model → report`.

---

## 📚 Free Resources

- **Pandas "10 minutes to pandas":** https://pandas.pydata.org/docs/user_guide/10min.html
- **Pandas getting started tutorials:** https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html
- **Matplotlib Quick start guide:** https://matplotlib.org/stable/users/explain/quick_start.html
- **Python Data Science Handbook, Chapter 3 (Pandas) aur 4 (Matplotlib):** https://jakevdp.github.io/PythonDataScienceHandbook/
- **Kaggle Learn: Pandas aur Data Visualization** (free micro-courses, "Kaggle Learn Pandas" search karein)
- **Corey Schafer Pandas series** (YouTube, search karein)

---

## ✅ Chapter Checklist

- [ ] Series vs DataFrame, index ka concept
- [ ] `read_csv`, `head`, `info`, `describe`, `value_counts`
- [ ] `loc` vs `iloc`, boolean filters, `isin`, `query`
- [ ] `sort_values`, `nlargest`, naye columns, `map`, `apply`, `pd.cut`
- [ ] `groupby().agg()` named aggregation, `pivot_table`
- [ ] `merge` ke 4 types + shape check
- [ ] Missing values, duplicates, `to_datetime`, `.dt`, `resample`
- [ ] Line, bar, hist, scatter charts with labels
- [ ] EDA workflow ke 7 steps
- [ ] Boss Fight (EDA report with 5 charts) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🐼 PANDA TAMER  UNLOCKED!  🎉
   +200 XP  ·  Chapter L2-CH02 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH02
git add . && git commit -m "Complete L2-CH02: Pandas aur Data Visualization" && git push
```

## ⏭️ Agle Chapter me...

Tumne data ko samajh liya, saaf kar liya, charts bana liye. 🧹📊 Lekin manager ka agla sawal hai: "Kya tum **predict** kar sakte ho kaunsa order late hoga?" 🤔 Agle chapter me **scikit-learn** ke saath tum apna pehla proper ML pipeline banaoge: preprocessing, training, cross-validation, tuning, aur model ko save karke reuse karna. Data analyst se ML engineer ki taraf pehla bada kadam! 🚀

👉 [L2-CH03: scikit-learn Workflow](ch03-scikit-learn-workflow.md)

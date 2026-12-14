# 🗄️ L1-CH10: SQL Basics

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 🗄️ Query Champion · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** Database me tables banana, JOIN + GROUP BY + window function wali queries likhna, aur Python se safely (bina SQL injection) data padhna-likhna.
> 📌 **Pehle ye aana chahiye:** [L1-CH05: Strings Files JSON aur Errors](ch05-strings-files-json-errors.md) · [L1-CH09: Linux Command Line](ch09-linux-command-line.md)

---

## 🎬 Kahani: Sharma ji ka register vs Flipkart ka database

Sharma ji ki kirana dukaan me ek mota **register** hai. 📒 Har page pe likha hai: kaun aaya, kya liya, kitne ka liya. Ab Sharma ji ka beta poochta hai: "Papa, pichle mahine **sabse zyada kharcha kis customer ne kiya**?"

Sharma ji 2 ghante tak pages palatte rehte hain. 😩

Ab socho Flipkart ka register: roz **crore-on orders**. Wahan koi page nahi palatta. Wahan ek engineer 5 line ki **query** likhta hai aur answer 1 second me aa jaata hai. ⚡

Wo jaadu ki language hai **SQL** (Structured Query Language, bolte hain "S-Q-L" ya "sequel"). Data Analyst, Backend Engineer, Data Engineer, ML Engineer, aur haan **AI Engineer** bhi: sab roz SQL likhte hain. RAG systems ka metadata, chatbot ki chat history, user feedback, evaluation results, sab kisi na kisi database me baithe hote hain.

Is chapter me hum Sharma ji ki dukaan ko "Desi Mart" database me badal denge, aur usse sawal poochna seekhenge. 🛒

---

## 📅 Day 1: Database, Tables, Keys aur pehli SELECT

### 📖 Samjho

**Database** = data ka organized godown, jahan data rakhna, dhundhna aur update karna fast aur safe ho. Excel sheet bhi data rakhti hai, lekin jab 10 log ek saath likhein, data crore rows ho, aur galti se data kharab na hona chahiye, tab database chahiye.

**Relational database** (RDBMS) me data **tables** me rehta hai. Har table ek Excel sheet jaisi:
- **Row** (record) = ek cheez ka poora data, jaise ek customer.
- **Column** (field) = ek property, jaise `name` ya `city`. Har column ka ek **type** hota hai (`INTEGER`, `TEXT`, `REAL`, date etc.).

Famous RDBMS: **PostgreSQL**, **MySQL**, **SQL Server**, **Oracle**, aur **SQLite**. Hum **SQLite** use karenge kyunki ye Python ke saath **already aata hai** (`import sqlite3`), koi server install nahi karna. Poora database ek single file (`shop.db`) hota hai. 90% SQL jo yahan seekhoge, PostgreSQL/MySQL me bhi same chalega.

**Primary Key (PK)** = har row ka unique pehchaan number, jaise tumhara **Aadhaar number** ya school ka **roll number**. Do rows ka PK same nahi ho sakta, aur NULL (khaali) nahi ho sakta.

**Foreign Key (FK)** = ek table ka column jo **doosri table ke PK** ki taraf point karta hai. Jaise `orders` table me `customer_id` batata hai "ye order customers table ke kis bande ka hai". Ye tables ke beech **rishta (relation)** banata hai, isliye naam "relational".

Kyun alag-alag tables? Agar har order ke saath customer ka naam, city, phone dobara likhoge, to Priya ne city badli to 500 rows update karni padengi. Alag table me rakho, ek jagah update karo. Is idea ko **normalization** kehte hain (duplicate data kam karo).

Hamara **Desi Mart** schema:

```
customers (id PK, name, city)
     ▲
     │ customer_id (FK)
orders (id PK, customer_id FK, product_id FK, qty, order_date)
     │ product_id (FK)
     ▼
products (id PK, name, category, price)
```

**SQL commands ke 2 bade group:**

| Group | Kaam | Commands |
|---|---|---|
| DDL (Data Definition) | Table ka structure banana/badalna | `CREATE TABLE`, `ALTER TABLE`, `DROP TABLE` |
| DML (Data Manipulation) | Data daalna/padhna/badalna | `INSERT`, `SELECT`, `UPDATE`, `DELETE` |

**SELECT ka basic structure:**

```sql
SELECT column1, column2     -- kaunse columns chahiye
FROM   table_name           -- kis table se
WHERE  condition            -- kaunsi rows (filter)
ORDER BY column DESC        -- kis order me (ASC default, DESC ulta)
LIMIT  5;                   -- sirf pehli 5 rows
```

- `SELECT *` = saare columns (practice me theek, production code me column naam likho).
- `WHERE` me operators: `=`, `!=` (ya `<>`), `>`, `<`, `>=`, `<=`, `AND`, `OR`, `NOT`, `IN (...)`, `BETWEEN a AND b`, `LIKE 'S%'` (pattern: `%` = kuch bhi, `_` = ek character), `IS NULL`.
- SQL me text **single quotes** me: `'Pune'`. Keywords case-insensitive hain (`select` bhi chalega), lekin convention: keywords CAPITAL.
- `--` se comment.

**NULL** = "value pata nahi / hai hi nahi". NULL kisi ke barabar nahi, khud ke bhi nahi! Isliye `WHERE city = NULL` kabhi kaam nahi karega, hamesha `WHERE city IS NULL` likho.

### 💻 Code karo

`projects/ch10/setup_db.py` banao:

```python
# setup_db.py - Chhota sa "Desi Mart" database banao
import sqlite3

conn = sqlite3.connect("shop.db")   # file nahi hai to ban jaayegi
cur = conn.cursor()

cur.executescript("""
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    id    INTEGER PRIMARY KEY,
    name  TEXT NOT NULL,
    city  TEXT
);

CREATE TABLE products (
    id        INTEGER PRIMARY KEY,
    name      TEXT NOT NULL,
    category  TEXT,
    price     INTEGER NOT NULL
);

CREATE TABLE orders (
    id           INTEGER PRIMARY KEY,
    customer_id  INTEGER NOT NULL REFERENCES customers(id),
    product_id   INTEGER NOT NULL REFERENCES products(id),
    qty          INTEGER NOT NULL,
    order_date   TEXT NOT NULL
);
""")

cur.executemany("INSERT INTO customers VALUES (?, ?, ?)", [
    (1, "Aarav", "Pune"),
    (2, "Priya", "Mumbai"),
    (3, "Rohan", "Delhi"),
    (4, "Sneha", "Pune"),
    (5, "Kabir", "Bengaluru"),   # isne kabhi order nahi kiya
])

cur.executemany("INSERT INTO products VALUES (?, ?, ?, ?)", [
    (1, "Maggi", "Food", 14),
    (2, "Parle-G", "Food", 10),
    (3, "Earphones", "Electronics", 499),
    (4, "Notebook", "Stationery", 60),
    (5, "Power Bank", "Electronics", 1299),
])

cur.executemany("INSERT INTO orders VALUES (?, ?, ?, ?, ?)", [
    (1, 1, 1, 5, "2026-01-05"),
    (2, 1, 3, 1, "2026-01-06"),
    (3, 2, 5, 1, "2026-01-10"),
    (4, 2, 2, 10, "2026-01-11"),
    (5, 3, 4, 3, "2026-02-01"),
    (6, 3, 1, 2, "2026-02-03"),
    (7, 4, 3, 2, "2026-02-14"),
    (8, 1, 5, 1, "2026-02-20"),
])

conn.commit()   # commit ke bina changes save nahi hote!
conn.close()
print("✅ shop.db ready: 5 customers, 5 products, 8 orders")
```

Ab queries chalane ke liye ek chhota helper `projects/ch10/q.py` banao (query terminal se paste karo):

```python
# q.py - stdin se SQL padho, result table jaisa print karo
import sqlite3, sys

conn = sqlite3.connect("shop.db")
cur = conn.execute(sys.stdin.read())
print([col[0] for col in cur.description])   # column names
for row in cur.fetchall():
    print(row)
```

```bash
cd projects/ch10
python setup_db.py
echo "SELECT name, price FROM products WHERE price < 100 ORDER BY price DESC;" | python q.py
```

**Output:**
```
✅ shop.db ready: 5 customers, 5 products, 8 orders
['name', 'price']
('Notebook', 60)
('Maggi', 14)
('Parle-G', 10)
```

Kuch aur queries try karo:

```sql
-- Sabse mehenge 2 products
SELECT name, price FROM products ORDER BY price DESC LIMIT 2;
-- ('Power Bank', 1299), ('Earphones', 499)

-- Pune ke customers
SELECT * FROM customers WHERE city = 'Pune';
-- (1, 'Aarav', 'Pune'), (4, 'Sneha', 'Pune')

-- Naam 'S' se shuru YA city 'bai' pe khatam
SELECT name, city FROM customers WHERE name LIKE 'S%' OR city LIKE '%bai';
-- ('Priya', 'Mumbai'), ('Sneha', 'Pune')
```

> 💡 GUI pasand hai? Free tool **DB Browser for SQLite** (sqlitebrowser.org) se `shop.db` khol ke tables dekh sakte ho. VS Code me bhi SQLite extensions hain.

### 🧪 Khud karo (Mission)

- [ ] `products` me se sirf `Food` category ke items, price ke ascending order me nikalo
- [ ] `orders` me se January 2026 ke orders nikalo (hint: `order_date BETWEEN '2026-01-01' AND '2026-01-31'`; dates `YYYY-MM-DD` text me hain isliye text comparison sahi kaam karta hai)
- [ ] `INSERT INTO customers (name, city) VALUES ('Meera', NULL);` chalao, phir `WHERE city = NULL` vs `WHERE city IS NULL` dono try karo. Fark dekho!
- [ ] 🌶️ `INSERT INTO customers VALUES (1, 'Duplicate', 'Goa');` chalao. Kaunsa error aaya aur kyun? (PK ka kamaal)

> 💡 **Fun fact:** SQL 1970s me IBM me bana tha (Edgar F. Codd ke relational model pe). 50 saal baad bhi ye duniya ki sabse zyada use hone wali data language hai. Kuch cheezein sach me "evergreen" hoti hain. 🌳

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH10 1 "tables, keys, SELECT WHERE ORDER BY LIMIT"` 🔥

---

## 📅 Day 2: Aggregations: COUNT, SUM, AVG, GROUP BY, HAVING

### 📖 Samjho

**Aggregate function** = bahut saari rows ko mila ke **ek value** banana. Jaise class teacher poori class ke marks se "average" nikalti hai.

| Function | Kaam | Example |
|---|---|---|
| `COUNT(*)` | Kitni rows | Total orders |
| `COUNT(col)` | Kitni rows me `col` NULL **nahi** hai | Kitne customers ka city pata hai |
| `COUNT(DISTINCT col)` | Unique values ki ginti | Kitne alag cities |
| `SUM(col)` | Jod | Total items bike |
| `AVG(col)` | Average (NULL ignore karta hai) | Average price |
| `MIN(col)` / `MAX(col)` | Sabse chhota / bada | Pehla / aakhri order |

**GROUP BY** = rows ko groups me baanto, phir har group pe aggregate lagao. Analogy: school me "har section ka average marks" chahiye. Pehle students ko section ke hisaab se alag-alag dher me rakho (GROUP BY section), phir har dher ka average nikalo.

**Rule:** `GROUP BY` wali query me `SELECT` me sirf (a) group wale columns, ya (b) aggregate functions aa sakte hain. PostgreSQL warna error deta hai. SQLite chupchaap koi bhi random value de deta hai, jo aur khatarnak hai! ⚠️

**WHERE vs HAVING** (interview ka favourite):
- `WHERE` = grouping se **pehle** individual rows filter karta hai.
- `HAVING` = grouping ke **baad** groups filter karta hai (aggregate pe condition).

**SQL ka logical execution order** (likhte alag order me ho, chalta is order me hai):

```
FROM / JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT
```

Isliye `WHERE` me `COUNT(*)` use nahi kar sakte (abhi group bane hi nahi), lekin `ORDER BY` me SELECT ke alias (`AS total`) use kar sakte ho.

**DISTINCT** = duplicate rows hatao. `SELECT DISTINCT city FROM customers`.

### 💻 Code karo

```sql
-- Overall summary
SELECT COUNT(*) AS total_orders, SUM(qty) AS total_items,
       MIN(order_date) AS first, MAX(order_date) AS last
FROM orders;
```
**Output:**
```
['total_orders', 'total_items', 'first', 'last']
(8, 25, '2026-01-05', '2026-02-20')
```

```sql
-- Har category me kitne products aur average price
SELECT category, COUNT(*) AS n, AVG(price) AS avg_price
FROM products
GROUP BY category
ORDER BY avg_price DESC;
```
**Output:**
```
['category', 'n', 'avg_price']
('Electronics', 2, 899.0)
('Stationery', 1, 60.0)
('Food', 2, 12.0)
```

```sql
-- Wo customers jinhone 1 se zyada orders kiye (HAVING!)
SELECT customer_id, COUNT(*) AS orders
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 1
ORDER BY orders DESC, customer_id;
```
**Output:**
```
['customer_id', 'orders']
(1, 3)
(2, 2)
(3, 2)
```

```sql
-- Mahine ke hisaab se orders (substr se 'YYYY-MM' nikala)
SELECT substr(order_date, 1, 7) AS month, COUNT(*) AS orders
FROM orders
GROUP BY month;
```
**Output:**
```
['month', 'orders']
('2026-01', 4)
('2026-02', 4)
```

> Note: `ORDER BY orders DESC, customer_id` me doosra column **tie-breaker** hai. Bina tie-breaker ke barabar wali rows ka order guaranteed nahi hota.

### 🐛 Bug dhundho

```sql
SELECT customer_id, COUNT(*) FROM orders WHERE COUNT(*) > 1 GROUP BY customer_id;
```
Error: `misuse of aggregate: COUNT()`. Kyun? `WHERE` grouping se pehle chalta hai, tab tak COUNT bana hi nahi. Fix: `HAVING COUNT(*) > 1` (GROUP BY ke baad). ✅

### 🧪 Khud karo (Mission)

- [ ] `SELECT COUNT(DISTINCT city) FROM customers;` ka answer pehle guess karo, phir chalao
- [ ] Har product ke kitne units bike (`orders` se `product_id` wise `SUM(qty)`)
- [ ] Sirf wo cities jahan 2 ya zyada customers hain (`HAVING`)
- [ ] 🌶️ `WHERE` aur `HAVING` dono ek query me: sirf `qty >= 2` wale orders ginte hue, wo customers jinke aise 2+ orders hain

> 💡 **Pro tip:** Query likhte waqt pehle khud se bolo "har ___ ke liye ___ chahiye". "Har **category** ke liye **average price**" → `GROUP BY category` + `AVG(price)`. Ye trick 80% GROUP BY problems solve kar deti hai.

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH10 2 "aggregations, GROUP BY, HAVING"` 🔥

---

## 📅 Day 3: JOINs: tables ko jodna

### 📖 Samjho

`orders` table me sirf `customer_id = 1` likha hai. Naam chahiye to `customers` table se lana padega. Do tables ko ek common column se jodna = **JOIN**.

**Analogy: school ki 2 lists** 🏫
- List A: saare students (customers).
- List B: jo students canteen se kuch kharid chuke (orders).

| JOIN type | Kya milta hai | Venn picture |
|---|---|---|
| `INNER JOIN` (ya sirf `JOIN`) | Sirf wo rows jinka match **dono** taraf hai | Do circles ka **beech wala** hissa |
| `LEFT JOIN` | Left table ki **saari** rows + right ka match; match nahi to right ke columns `NULL` | Poora **left circle** |
| `RIGHT JOIN` | Ulta (right ki saari). SQLite 3.39+ me support; aksar tables swap karke LEFT likhte hain | Poora right circle |
| `FULL OUTER JOIN` | Dono taraf ki saari rows | Dono circles poore |

```
   customers        orders
   ┌───────┐      ┌───────┐
   │ Kabir │██████│       │   INNER = sirf ██ (beech)
   │       │██████│       │   LEFT  = poora left circle,
   └───────┘      └───────┘          Kabir bhi (orders = NULL)
```

⚠️ Venn diagram sirf intuition hai. Asal me JOIN **row-by-row matching** hai: agar Aarav ke 3 orders hain to JOIN ke baad Aarav **3 rows** me dikhega. Isliye JOIN ke baad row count badh sakta hai.

**Syntax:**
```sql
SELECT ...
FROM orders o                              -- o = alias (chhota naam)
JOIN customers c ON o.customer_id = c.id   -- ON = matching condition
```

**Classic pattern "kisne kabhi kuch nahi kiya"**: `LEFT JOIN` + `WHERE right.id IS NULL`. Interview me bahut aata hai (LeetCode #183 "Customers Who Never Order").

**COALESCE(x, 0)** = agar `x` NULL hai to 0 do. LEFT JOIN ke baad SUM NULL aata hai, use 0 banane ke liye.

**Self join** = table ko khud se jodna, jaise employee aur uska manager dono `employees` table me hain.

### 💻 Code karo

```sql
-- Har order ka poora bill: customer naam + product naam + amount
SELECT o.id, c.name, p.name AS product, o.qty, o.qty * p.price AS amount
FROM orders o
JOIN customers c ON o.customer_id = c.id
JOIN products  p ON o.product_id  = p.id
ORDER BY o.id;
```
**Output:**
```
['id', 'name', 'product', 'qty', 'amount']
(1, 'Aarav', 'Maggi', 5, 70)
(2, 'Aarav', 'Earphones', 1, 499)
(3, 'Priya', 'Power Bank', 1, 1299)
(4, 'Priya', 'Parle-G', 10, 100)
(5, 'Rohan', 'Notebook', 3, 180)
(6, 'Rohan', 'Maggi', 2, 28)
(7, 'Sneha', 'Earphones', 2, 998)
(8, 'Aarav', 'Power Bank', 1, 1299)
```

```sql
-- INNER vs LEFT: Kabir kahan gaya?
SELECT c.name, COUNT(o.id) AS orders
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
GROUP BY c.id
ORDER BY orders DESC, c.name;
```
**Output:**
```
['name', 'orders']
('Aarav', 3)
('Priya', 2)
('Rohan', 2)
('Sneha', 1)
('Kabir', 0)
```

`LEFT` ki jagah `INNER JOIN` likho: Kabir gayab ho jayega (uska koi match nahi). Aur dhyan do: `COUNT(o.id)` likha, `COUNT(*)` nahi. `COUNT(*)` Kabir ke liye **1** deta (NULL wali row bhi ek row hai)! 🐛

```sql
-- Har customer ka total kharcha (0 wale bhi)
SELECT c.name, COALESCE(SUM(o.qty * p.price), 0) AS total_spend
FROM customers c
LEFT JOIN orders o   ON o.customer_id = c.id
LEFT JOIN products p ON o.product_id  = p.id
GROUP BY c.id
ORDER BY total_spend DESC;
```
**Output:**
```
['name', 'total_spend']
('Aarav', 1868)
('Priya', 1399)
('Sneha', 998)
('Rohan', 208)
('Kabir', 0)
```

```sql
-- Jinhone kabhi order nahi kiya
SELECT c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL;
-- ('Kabir',)
```

Sharma ji ka 2 ghante wala sawal 6 line me solve! 🎉

### 🧪 Khud karo (Mission)

- [ ] Har **city** ka total revenue nikalo (3 tables JOIN + GROUP BY city)
- [ ] Wo products jo kabhi nahi bike (abhi sab bike hain, to pehle ek naya product INSERT karo, phir LEFT JOIN + IS NULL)
- [ ] Electronics kharidne wale customers ke naam, bina duplicate (`DISTINCT`)
- [ ] 🌶️ `employees(id, name, salary, manager_id)` table banao aur **self join** se wo employees nikalo jinki salary apne manager se zyada hai (LeetCode #181)

> 💡 **Pro tip:** JOIN ke baad hamesha socho "ek row ab kya represent karti hai?" Pehle "ek customer" thi, JOIN ke baad "ek order" ban gayi. Galat SUM (double counting) ka 90% reason yahi confusion hai.

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH10 3 "INNER aur LEFT JOIN"` 🔥

---

## 📅 Day 4: Subqueries, CTEs aur Window Functions

### 📖 Samjho

**Subquery** = query ke andar query. Bracket wali query pehle chalti hai, uska result bahar wali use karti hai. Jaise maths me pehle bracket solve karte ho.

```sql
SELECT name, price FROM products
WHERE price > (SELECT AVG(price) FROM products);   -- AVG = 376.4
```

Subquery 3 jagah aati hai: `WHERE` me (ek value ya `IN (list)`), `FROM` me (temporary table ki tarah), aur `SELECT` me.

**CTE (Common Table Expression)** = `WITH naam AS (...)` se ek **temporary named result** banao, phir neeche use karo. Ye subquery ka **readable** version hai. Analogy: lambi maths problem me pehle "maan lo x = ..." likhna, phir x use karna. Production me complex queries 90% CTE se likhi jaati hain kyunki padhne aur debug karne me aasaan.

**Window functions** = aggregate jaisi calculation, lekin **rows collapse nahi hoti**. `GROUP BY` 10 rows ko 1 bana deta hai; window function har row rakhta hai aur uske saath ek extra column jod deta hai.

```sql
FUNCTION() OVER (PARTITION BY col ORDER BY col)
```
- `OVER (...)` = "window" kaunsi hai.
- `PARTITION BY` = groups (jaise GROUP BY, lekin rows merge nahi hoti). Optional.
- `ORDER BY` = window ke andar order.

**Ranking functions (exam result analogy 📊):** marks 95, 92, 92, 88

| Function | 95 | 92 | 92 | 88 | Rule |
|---|---|---|---|---|---|
| `ROW_NUMBER()` | 1 | 2 | 3 | 4 | Har row ko unique number, tie me bhi (tie ka order random) |
| `RANK()` | 1 | 2 | 2 | 4 | Tie ko same rank, phir **gap** (3 skip) |
| `DENSE_RANK()` | 1 | 2 | 2 | 3 | Tie ko same rank, **no gap** |

Running total: `SUM(amount) OVER (ORDER BY order_date)` = har row tak ka cumulative jod. UPI app ka "is mahine ab tak kitna kharcha" yahi hai.

**Top-N per group** (interview superstar): "har customer ka sabse bada order", "har department ki top salary". Pattern: CTE me `ROW_NUMBER() OVER (PARTITION BY group ORDER BY value DESC) AS rn`, phir `WHERE rn = 1`.

⚠️ Window function ka result `WHERE` me direct use nahi kar sakte (WHERE pehle chalta hai). Isliye CTE/subquery me wrap karke bahar filter karte hain.

Window functions SQLite 3.25+ me hain. Python ke saath aane wala SQLite check karo: `python -c "import sqlite3; print(sqlite3.sqlite_version)"`.

### 💻 Code karo

```sql
-- Subquery: average se mehenge products
SELECT name, price FROM products
WHERE price > (SELECT AVG(price) FROM products);
-- ('Earphones', 499), ('Power Bank', 1299)

-- Subquery with IN: Earphones (id 3) kisne kharide?
SELECT name FROM customers
WHERE id IN (SELECT customer_id FROM orders WHERE product_id = 3);
-- ('Aarav',), ('Sneha',)
```

```sql
-- CTE: average spend se zyada kharcha karne wale customers
WITH spend AS (
    SELECT o.customer_id, SUM(o.qty * p.price) AS total
    FROM orders o JOIN products p ON p.id = o.product_id
    GROUP BY o.customer_id
)
SELECT c.name, s.total
FROM spend s JOIN customers c ON c.id = s.customer_id
WHERE s.total > (SELECT AVG(total) FROM spend)     -- avg = 1118.25
ORDER BY s.total DESC;
```
**Output:**
```
['name', 'total']
('Aarav', 1868)
('Priya', 1399)
```

```sql
-- Window: overall price rank + category ke andar rank
SELECT name, category, price,
       ROW_NUMBER() OVER (ORDER BY price DESC) AS row_num,
       RANK()       OVER (PARTITION BY category ORDER BY price DESC) AS rank_in_cat
FROM products
ORDER BY category, rank_in_cat;
```
**Output:**
```
['name', 'category', 'price', 'row_num', 'rank_in_cat']
('Power Bank', 'Electronics', 1299, 1, 1)
('Earphones', 'Electronics', 499, 2, 2)
('Maggi', 'Food', 14, 4, 1)
('Parle-G', 'Food', 10, 5, 2)
('Notebook', 'Stationery', 60, 3, 1)
```

```sql
-- Running total (cumulative revenue)
SELECT order_date, o.qty * p.price AS amount,
       SUM(o.qty * p.price) OVER (ORDER BY order_date) AS running_total
FROM orders o JOIN products p ON p.id = o.product_id
ORDER BY order_date;
```
**Output:**
```
['order_date', 'amount', 'running_total']
('2026-01-05', 70, 70)
('2026-01-06', 499, 569)
('2026-01-10', 1299, 1868)
('2026-01-11', 100, 1968)
('2026-02-01', 180, 2148)
('2026-02-03', 28, 2176)
('2026-02-14', 998, 3174)
('2026-02-20', 1299, 4473)
```

```sql
-- Top-1 per group: har customer ka sabse bada order
WITH ranked AS (
  SELECT c.name, p.name AS product, o.qty * p.price AS amount,
         ROW_NUMBER() OVER (PARTITION BY c.id ORDER BY o.qty * p.price DESC) AS rn
  FROM orders o
  JOIN customers c ON c.id = o.customer_id
  JOIN products  p ON p.id = o.product_id
)
SELECT name, product, amount FROM ranked WHERE rn = 1 ORDER BY amount DESC, name;
```
**Output:**
```
['name', 'product', 'amount']
('Aarav', 'Power Bank', 1299)
('Priya', 'Power Bank', 1299)
('Sneha', 'Earphones', 998)
('Rohan', 'Notebook', 180)
```

### 🧪 Khud karo (Mission)

- [ ] `marks(student, score)` table banao (95, 92, 92, 88 wala data) aur ROW_NUMBER / RANK / DENSE_RANK teeno ek saath dekho
- [ ] CTE se: har month ka revenue, phir sirf wo months jinka revenue 2000 se zyada
- [ ] **Second highest price** nikalo (hint: `DENSE_RANK() = 2`, ya `ORDER BY price DESC LIMIT 1 OFFSET 1`)
- [ ] 🌶️ Har category ka **sabse mehenga** product (Top-1 per group). Phir `ROW_NUMBER` ko `RANK` se badlo aur socho tie hone pe kya fark padega

> 💡 **Fun fact:** Data Analyst aur Data Engineer interviews me "Top N per group" aur "running total" itne common hain ki inhe "SQL ke Two Sum" bolte hain. 😄

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH10 4 "subquery, CTE, window functions"` 🔥

---

## 📅 Day 5: Indexes, Python + sqlite3, aur SQL Injection se bachav

### 📖 Samjho

**Index** = kitaab ke peeche wala **index page** 📖. "Photosynthesis" dhundhna hai to poori kitaab nahi palat'te, index me dekh ke seedha page 142 pe jaate ho.

- Bina index: database **har row scan** karta hai (full table scan). 1 crore rows = 1 crore checks.
- Index ke saath: database ek sorted structure (aksar **B-tree**) me dhundhta hai, bahut kam steps me (roughly log n).
- **Primary key pe index automatic** hota hai. Foreign keys aur jin columns pe baar-baar `WHERE`/`JOIN`/`ORDER BY` lagta hai, unpe index banate hain.
- **Cost:** index extra disk space leta hai aur har `INSERT/UPDATE/DELETE` thoda slow karta hai (index bhi update karna padta hai). Isliye har column pe index mat lagao.

```sql
CREATE INDEX idx_orders_customer ON orders(customer_id);
EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;   -- SCAN ya SEARCH?
```

**Python se sqlite3 (DB-API) ka flow:**
1. `conn = sqlite3.connect("shop.db")` → connection (database se phone call)
2. `cur = conn.cursor()` ya seedha `conn.execute(sql, params)`
3. `fetchone()` (ek row), `fetchall()` (saari), ya cursor pe loop
4. Likhne ke baad `conn.commit()` (warna changes gayab)
5. `conn.close()`

`conn.row_factory = sqlite3.Row` lagao to `row["name"]` jaisa access milta hai. `with conn:` block = **transaction**: andar sab sahi chala to auto-commit, exception aaya to auto-rollback. (Dhyan do: `with conn:` connection close nahi karta.)

**Transaction** = "sab ya kuch nahi". UPI me paisa ek account se kata aur doosre me nahi pahuncha? Aisa nahi hona chahiye. Dono step ek transaction me: ya dono, ya koi nahi. (Properties ko **ACID** kehte hain: Atomicity, Consistency, Isolation, Durability.)

**SQL Injection** 💉 = jab user ka input seedha SQL string me jod diya jaata hai, to attacker input me hi SQL likh deta hai. OWASP Top 10 ki sabse famous vulnerabilities me se ek.

Login form me koi naam ki jagah likhe `x' OR '1'='1`, aur tumne f-string se query banayi:
```sql
SELECT name FROM customers WHERE name = 'x' OR '1'='1'
```
`'1'='1'` hamesha True, to **saare customers leak**! Aur `'; DROP TABLE customers; --` jaise input se table hi ud sakti hai.

**Fix = parameterized query** (placeholders): SQL aur data **alag-alag** bhejo. Database input ko hamesha **data** maanta hai, code nahi.
- sqlite3: `?` placeholder → `conn.execute("... WHERE name = ?", (name,))` (dhyan: `(name,)` tuple hai, comma zaroori!)
- PostgreSQL (`psycopg`): `%s` placeholder (ye bhi parameter hi hai, Python ka `%` formatting nahi).
- Table/column names placeholder se nahi aa sakte. Agar dynamic chahiye to **allow-list** se check karo.

> 🤖 **AI Engineer connection:** "Text-to-SQL" chatbots (LLM se SQL banwana) bahut popular hain. Wahan bhi yahi rule: LLM ki generated query ko **read-only user** se chalao, allow-list lagao, kabhi blindly execute mat karo. Level 3 me detail.

### 💻 Code karo

`projects/ch10/safe_queries.py`:

```python
import sqlite3

conn = sqlite3.connect("shop.db")
conn.row_factory = sqlite3.Row          # rows ko dict jaisa access karo: row["name"]
cur = conn.cursor()

# 1) Safe query: ? placeholder
city = "Pune"
rows = cur.execute("SELECT id, name FROM customers WHERE city = ?", (city,)).fetchall()
for r in rows:
    print(r["id"], r["name"])

# 2) SQL injection demo (GALAT tareeka) ❌
user_input = "x' OR '1'='1"
bad_sql = f"SELECT name FROM customers WHERE name = '{user_input}'"
print("Bad SQL :", bad_sql)
print("Leaked  :", [r["name"] for r in cur.execute(bad_sql)])

# 3) Same input, SAHI tareeka ✅
safe = cur.execute("SELECT name FROM customers WHERE name = ?", (user_input,)).fetchall()
print("Safe    :", [r["name"] for r in safe])

# 4) INSERT + commit (transaction)
with conn:   # block successful = auto commit, exception = auto rollback
    conn.execute("INSERT INTO customers (name, city) VALUES (?, ?)", ("Meera", "Jaipur"))
print("New id  :", cur.execute("SELECT MAX(id) FROM customers").fetchone()[0])
conn.close()
```

**Output** (fresh `setup_db.py` ke baad):
```
1 Aarav
4 Sneha
Bad SQL : SELECT name FROM customers WHERE name = 'x' OR '1'='1'
Leaked  : ['Aarav', 'Priya', 'Rohan', 'Sneha', 'Kabir']
Safe    : []
New id  : 6
```

Index ka asar dekho, `projects/ch10/index_demo.py`:

```python
import sqlite3, random, time

conn = sqlite3.connect(":memory:")      # RAM me temporary database
conn.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, amount INTEGER)")
conn.executemany("INSERT INTO orders (customer_id, amount) VALUES (?, ?)",
                 [(random.randint(1, 100_000), random.randint(10, 5000)) for _ in range(1_000_000)])

query = "SELECT SUM(amount) FROM orders WHERE customer_id = ?"
print(conn.execute("EXPLAIN QUERY PLAN " + query, (1,)).fetchall())

def timeit(label):
    start = time.perf_counter()
    for cid in range(1, 51):
        conn.execute(query, (cid,)).fetchone()
    print(f"{label}: {time.perf_counter() - start:.3f} sec (50 queries)")

timeit("Bina index")
conn.execute("CREATE INDEX idx_cust ON orders(customer_id)")
print(conn.execute("EXPLAIN QUERY PLAN " + query, (1,)).fetchall())
timeit("Index ke saath")
```

**Output (example, tumhare numbers alag honge):**
```
[(2, 0, 0, 'SCAN orders')]
Bina index: 3.010 sec (50 queries)
[(3, 0, 0, 'SEARCH orders USING INDEX idx_cust (customer_id=?)')]
Index ke saath: 0.001 sec (50 queries)
```

`SCAN` = poori table padhi. `SEARCH ... USING INDEX` = index se seedha pahunche. Hazaron guna fark! 🚀

### 🧪 Khud karo (Mission)

- [ ] Ek function `get_orders_by_city(city: str) -> list[dict]` likho jo JOIN query parameterized tareeke se chalaye
- [ ] `UPDATE products SET price = ? WHERE name = ?` se Maggi ka price 15 karo, phir `DELETE` se Meera ko hatao. Dono me `with conn:` use karo
- [ ] Injection input `"'; DROP TABLE customers; --"` ko safe function me daalo aur confirm karo kuch nahi toota
- [ ] 🌶️ `orders(order_date)` pe index banao aur `EXPLAIN QUERY PLAN` se check karo ki `WHERE order_date >= '2026-02-01'` index use karta hai ya nahi

> 💡 **Pro tip:** Code review me agar kisi ne `f"SELECT ... {user_input}"` likha dikhe, to wo **instant reject** hai. Ye habit abhi se pakki karo: SQL me user data = hamesha placeholder.

✅ **Day 5 done?** → `python tracker/progress.py log L1-CH10 5 "indexes, sqlite3 python, SQL injection"` 🔥

---

## 📝 Complete Revision Notes

**Core concepts (1-line definitions):**
- **Database / RDBMS:** organized data store; relational DB me data tables (rows × columns) me, tables keys se jude.
- **Primary Key:** har row ka unique, non-NULL identifier (roll number).
- **Foreign Key:** column jo doosri table ke PK ko point kare; tables ka rishta.
- **Normalization:** duplicate data kam karne ke liye data ko alag tables me todna.
- **NULL:** "value unknown". `= NULL` kabhi true nahi; `IS NULL` / `IS NOT NULL` use karo.
- **Aggregate:** many rows → one value (`COUNT/SUM/AVG/MIN/MAX`).
- **GROUP BY:** rows ko groups me baant ke har group pe aggregate.
- **WHERE vs HAVING:** WHERE rows ko grouping se pehle filter, HAVING groups ko baad me.
- **JOIN:** common column se tables jodna. INNER = dono me match; LEFT = left ki saari rows + match (warna NULL).
- **Subquery:** query ke andar query. **CTE:** `WITH name AS (...)`, readable named subquery.
- **Window function:** `f() OVER (PARTITION BY .. ORDER BY ..)`, rows collapse kiye bina calculation.
- **Index:** kitaab ke index jaisa lookup structure (B-tree); reads fast, writes thode slow, extra space.
- **Transaction / ACID:** sab ya kuch nahi; `commit` = save, `rollback` = undo.
- **SQL Injection:** user input ka SQL code ban jaana. Fix: parameterized queries.

**Logical execution order:**
```
FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → DISTINCT → ORDER BY → LIMIT
```

**Cheat-sheet:**

| Kaam | SQL |
|---|---|
| Table banana | `CREATE TABLE t (id INTEGER PRIMARY KEY, name TEXT NOT NULL, cid INTEGER REFERENCES c(id));` |
| Row daalna | `INSERT INTO t (name) VALUES ('Aarav');` |
| Update | `UPDATE t SET name = 'X' WHERE id = 1;` (WHERE bhoole to saari rows badlengi!) |
| Delete | `DELETE FROM t WHERE id = 1;` |
| Filter + sort | `SELECT a, b FROM t WHERE x > 5 AND y IN (1,2) ORDER BY a DESC LIMIT 10;` |
| Pattern | `WHERE name LIKE 'S%'` (`%` kuch bhi, `_` ek char) |
| Range | `WHERE d BETWEEN '2026-01-01' AND '2026-01-31'` |
| Group | `SELECT k, COUNT(*) FROM t GROUP BY k HAVING COUNT(*) > 1;` |
| Inner join | `FROM a JOIN b ON a.bid = b.id` |
| Anti-join ("never") | `FROM a LEFT JOIN b ON .. WHERE b.id IS NULL` |
| NULL → 0 | `COALESCE(SUM(x), 0)` |
| CTE | `WITH s AS (SELECT ...) SELECT * FROM s;` |
| Ranking | `ROW_NUMBER()/RANK()/DENSE_RANK() OVER (PARTITION BY g ORDER BY v DESC)` |
| Running total | `SUM(v) OVER (ORDER BY d)` |
| Nth highest | `... ORDER BY v DESC LIMIT 1 OFFSET n-1` ya `DENSE_RANK() = n` |
| Index | `CREATE INDEX idx_name ON t(col);` + `EXPLAIN QUERY PLAN ...` |

**Python sqlite3 template:**
```python
import sqlite3
conn = sqlite3.connect("shop.db")
conn.row_factory = sqlite3.Row
rows = conn.execute("SELECT * FROM customers WHERE city = ?", (city,)).fetchall()
with conn:                                   # auto commit / rollback
    conn.execute("INSERT INTO customers (name, city) VALUES (?, ?)", (name, city))
conn.close()
```

**ROW_NUMBER vs RANK vs DENSE_RANK (95, 92, 92, 88):** `1,2,3,4` · `1,2,2,4` · `1,2,2,3`

**⚠️ Common galtiyan:**
- `WHERE col = NULL` likhna (hamesha `IS NULL`).
- `WHERE` me aggregate (`COUNT(*) > 1`) daalna; ye `HAVING` ka kaam hai.
- LEFT JOIN ke baad `COUNT(*)` lagana (no-match wali row bhi 1 count hoti hai); `COUNT(right.id)` use karo.
- LEFT JOIN ke baad right table pe `WHERE` filter lagana, jo use chupke se INNER JOIN bana deta hai (filter `ON` me daalo agar unmatched rows chahiye).
- JOIN ke baad double counting (ek row ab kya represent karti hai, ye bhoolna).
- `UPDATE`/`DELETE` bina `WHERE`. 😱
- `conn.commit()` bhoolna; `(city)` likhna `(city,)` ki jagah (tuple nahi bana).
- f-string se SQL banana (SQL injection).
- Tie-breaker ke bina `ORDER BY` pe bharosa karna.

**🔑 Yaad rakhne wali 5 baatein:**
1. "Har ___ ke liye ___" bolo → GROUP BY + aggregate mil jaayega.
2. WHERE rows filter karta hai (pehle), HAVING groups (baad me).
3. "Kisne kabhi nahi kiya" = LEFT JOIN + `IS NULL`.
4. "Top N per group" = CTE + `ROW_NUMBER() OVER (PARTITION BY ...)` + `WHERE rn <= N`.
5. User data SQL me sirf placeholders (`?` / `%s`) se. Kabhi f-string nahi.

---

## 🧠 Quiz Time

**Q1.** `WHERE` aur `HAVING` me kya fark hai?
<details><summary>Answer dekho 👀</summary>

`WHERE` grouping se pehle individual rows filter karta hai; `HAVING` `GROUP BY` ke baad groups filter karta hai (aggregate conditions jaise `COUNT(*) > 1`).
</details>

**Q2.** Desi Mart data pe output kya hoga?
```sql
SELECT COUNT(*) FROM customers c JOIN orders o ON o.customer_id = c.id;
```
<details><summary>Answer dekho 👀</summary>

`8`. INNER JOIN ke baad har order ki ek row bachti hai (8 orders, sabke customer exist karte hain). Kabir ki koi row nahi aati.
</details>

**Q3.** Same query `LEFT JOIN` ke saath (customers left me) kitni rows degi?
<details><summary>Answer dekho 👀</summary>

`9`. 8 matched order rows + Kabir ki 1 row (order columns NULL).
</details>

**Q4.** Marks 100, 90, 90, 80 pe `RANK()` aur `DENSE_RANK()` kya denge?
<details><summary>Answer dekho 👀</summary>

RANK: `1, 2, 2, 4`. DENSE_RANK: `1, 2, 2, 3`. RANK tie ke baad gap chhodta hai, DENSE_RANK nahi.
</details>

**Q5.** 🐛 Bug dhundho:
```python
name = input("Naam: ")
rows = conn.execute(f"SELECT * FROM users WHERE name = '{name}'").fetchall()
```
<details><summary>Answer dekho 👀</summary>

SQL injection! Input `x' OR '1'='1` saare users leak kar dega. Fix: `conn.execute("SELECT * FROM users WHERE name = ?", (name,))`.
</details>

**Q6.** Har column pe index kyun nahi laga dete?
<details><summary>Answer dekho 👀</summary>

Index extra storage leta hai aur har INSERT/UPDATE/DELETE pe update karna padta hai, to writes slow hote hain. Sirf un columns pe lagao jo baar-baar WHERE/JOIN/ORDER BY me aate hain.
</details>

**Q7.** 🐛 Ye query Kabir ke liye `orders = 1` kyun dikhati hai?
```sql
SELECT c.name, COUNT(*) AS orders FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id GROUP BY c.id;
```
<details><summary>Answer dekho 👀</summary>

LEFT JOIN me Kabir ki ek row bani (order columns NULL). `COUNT(*)` rows ginta hai, NULL ho ya nahi, to 1. Fix: `COUNT(o.id)` jo NULL ko skip karta hai.
</details>

---

## 👾 Boss Fight: Desi Mart Sales Analysis Report

**Mission:** Ek Python script banao jo Desi Mart database pe 6 business questions ka SQL se answer nikaale aur ek sundar `report.md` file generate kare. Bilkul waise jaise MNC me "daily sales report" automatically banti hai. 📊

**Steps:**
1. `projects/sql-sales-analysis/` folder banao. `setup_db.py` ko copy karke data **bada** karo: kam se kam 8 customers, 10 products (3+ categories), 40 orders, 3 mahine ki dates. (Loop + `random` se generate kar sakte ho; `random.seed(42)` lagao taaki har baar same data bane.)
2. `analysis.py` me har sawal ke liye ek function jo **parameterized** query chalaye aur rows return kare:
   - Q1: Total revenue, total orders, average order value
   - Q2: Top 5 customers by spend (LEFT JOIN, 0 wale bhi dikhane ka option)
   - Q3: Category-wise revenue + uska % share of total (CTE use karo)
   - Q4: Month-wise revenue + running total (window function)
   - Q5: Har category ka best-selling product by quantity (Top-1 per group)
   - Q6: Wo customers jinhone kabhi order nahi kiya
3. Ek helper `to_markdown_table(headers, rows) -> str` likho jo rows ko Markdown table me badle.
4. Sab answers `report.md` me likho: title, generation date (`datetime`), har sawal ka heading + table + 1 line ka "insight" (jaise "Electronics se 70% revenue aata hai").
5. Ek `README.md` likho: kaise chalayein, schema diagram (text me), sample report ka screenshot ya snippet.

**Done ki pehchaan (acceptance criteria):**
- [ ] `python setup_db.py && python analysis.py` bina error chale aur `report.md` bane
- [ ] Kam se kam ek INNER JOIN, ek LEFT JOIN, ek GROUP BY + HAVING, ek CTE, ek window function use hua
- [ ] Koi bhi query f-string se user data nahi jodti (placeholders only)
- [ ] `report.md` GitHub pe tables ke saath sahi render hota hai
- [ ] `shop.db` ko `.gitignore` me daala (generated file commit nahi karte)

**🌶️ Bonus:**
- `argparse` se `--month 2026-02` option do jo report sirf us mahine ka banaye (parameterized!).
- `orders(customer_id)` aur `orders(order_date)` pe index banao aur README me `EXPLAIN QUERY PLAN` ka before/after likho.
- Same queries PostgreSQL pe chala ke dekho (Docker se Postgres, Level 4 me aayega) aur note karo kya badla.

> Project ko `projects/sql-sales-analysis/` me rakho, README likho, commit + push karo.

> 🌟 **Signature Project unlock:** Ye report **📊 AI Data Analyst (#3) ka v0** hai. Level 2 me yahi sawal normal English me poochhoge aur AI khud SQL likhega, chalayega aur chart banayega! [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

**Concept questions:**

| Sawal | Short answer |
|---|---|
| Primary key vs foreign key? | PK = row ki unique non-NULL pehchaan. FK = doosri table ke PK ka reference, relation aur referential integrity banata hai. |
| `WHERE` vs `HAVING`? | WHERE rows ko grouping se pehle, HAVING groups ko baad me (aggregates pe). |
| INNER vs LEFT JOIN? | INNER sirf matching rows. LEFT left ki saari rows, match na ho to right columns NULL. |
| `ROW_NUMBER` vs `RANK` vs `DENSE_RANK`? | Tie pe: unique numbers / same rank + gap / same rank no gap. |
| Index kya hai, trade-off? | Lookup structure (B-tree) jo reads fast karta hai; cost: storage + slower writes. |
| SQL injection kaise rokein? | Parameterized queries, least-privilege DB user, input validation/allow-list for identifiers. |
| `DELETE` vs `TRUNCATE` vs `DROP`? | DELETE rows hatata hai (WHERE ke saath possible, rollback-able), TRUNCATE saari rows fast hatata hai (structure rehta hai; SQLite me nahi hai), DROP poori table structure ke saath hata deta hai. |
| CTE vs subquery? | Logic same; CTE naam deta hai, readable hai, ek query me baar-baar reuse ho sakta hai, recursive bhi ho sakta hai. |

**LeetCode SQL classics** (LeetCode ka "SQL 50" study plan bhi karo):

| Problem | # | Pattern | Approach |
|---|---|---|---|
| Combine Two Tables | 175 | LEFT JOIN | Person LEFT JOIN Address taaki bina address wale bhi aayein |
| Second Highest Salary | 176 | Subquery + OFFSET | `SELECT (SELECT DISTINCT salary ... ORDER BY salary DESC LIMIT 1 OFFSET 1)`; outer SELECT NULL return karwata hai |
| Employees Earning More Than Their Managers | 181 | Self join | `Employee e JOIN Employee m ON e.managerId = m.id WHERE e.salary > m.salary` |
| Duplicate Emails | 182 | GROUP BY + HAVING | `GROUP BY email HAVING COUNT(*) > 1` |
| Customers Who Never Order | 183 | Anti-join | LEFT JOIN + `IS NULL` (ya `NOT IN` subquery) |
| Department Highest Salary | 184 | Window / Top-1 per group | `RANK() OVER (PARTITION BY departmentId ORDER BY salary DESC) = 1` (ties sab aayein) |
| Rank Scores | 178 | Window | `DENSE_RANK() OVER (ORDER BY score DESC)` |

**Full solutions (SQLite me test kiye):**

```sql
-- #176 Second Highest Salary (agar nahi hai to NULL)
SELECT (
  SELECT DISTINCT salary FROM Employee
  ORDER BY salary DESC LIMIT 1 OFFSET 1
) AS SecondHighestSalary;

-- #181 Employees Earning More Than Their Managers
SELECT e.name AS Employee
FROM Employee e
JOIN Employee m ON e.managerId = m.id
WHERE e.salary > m.salary;

-- #184 Department Highest Salary
WITH r AS (
  SELECT d.name AS Department, e.name AS Employee, e.salary AS Salary,
         RANK() OVER (PARTITION BY e.departmentId ORDER BY e.salary DESC) AS rnk
  FROM Employee e JOIN Department d ON d.id = e.departmentId
)
SELECT Department, Employee, Salary FROM r WHERE rnk = 1;
```

> **Interview tip:** Query likhne se pehle bolo: "Output ki ek row kya represent karegi?" aur "Ties/NULL ka kya karna hai?" Interviewer ko ye clarifying questions bahut pasand aate hain.

---

## 🌍 Real Duniya me

- **Daily business reports:** Swiggy/Zomato jaisi companies me roz subah dashboards SQL queries se bante hain: city-wise orders, delivery time p95, cancellations. Architecture: `Scheduler (cron/Airflow) → SQL on warehouse (BigQuery/Snowflake/Redshift) → report/dashboard → Slack/email`.
- **Backend apps:** Har app (IRCTC booking, bank transactions) ke peeche PostgreSQL/MySQL jaisa DB, transactions ke saath (paisa kata to ticket bana, warna dono rollback).
- **GenAI apps:** Chatbot ki conversation history, user feedback (👍/👎), LLM call logs + token cost, RAG documents ka metadata: sab tables me. PostgreSQL ka `pgvector` extension to embeddings bhi store karta hai (Level 3).
- **Text-to-SQL bots:** "Pichle quarter ka Pune revenue?" pucho, LLM SQL banata hai, read-only DB user se chalti hai, answer wapas. GCCs me analytics teams ke liye hot use case.

---

## 📚 Free Resources

- **SQLBolt** (interactive lessons): https://sqlbolt.com/
- **SQLZoo** (practice): https://sqlzoo.net/
- **SQLite official docs**, khas kar "SQL As Understood By SQLite": https://www.sqlite.org/lang.html
- **Python `sqlite3` docs**: https://docs.python.org/3/library/sqlite3.html
- **PostgreSQL official tutorial**: https://www.postgresql.org/docs/current/tutorial.html
- **LeetCode "SQL 50" study plan**: LeetCode pe "SQL 50" search karein
- **Mode SQL Tutorial** (analytics focus): "Mode SQL tutorial" search karein
- **OWASP SQL Injection Prevention Cheat Sheet**: "OWASP SQL Injection Prevention Cheat Sheet" search karein

---

## ✅ Chapter Checklist

- [ ] Table, row, column, PK, FK apne shabdon me samjha sakta hoon
- [ ] `CREATE TABLE`, `INSERT`, `UPDATE`, `DELETE` likh sakta hoon
- [ ] `SELECT / WHERE / ORDER BY / LIMIT`, `LIKE`, `IN`, `BETWEEN`, `IS NULL`
- [ ] `COUNT/SUM/AVG/MIN/MAX` + `GROUP BY` + `HAVING`
- [ ] INNER vs LEFT JOIN, anti-join pattern
- [ ] Subquery aur CTE
- [ ] `ROW_NUMBER`, `RANK`, `DENSE_RANK`, running total, Top-N per group
- [ ] Index kya hai aur `EXPLAIN QUERY PLAN` padh sakta hoon
- [ ] Python `sqlite3` + parameterized queries + `with conn:` transactions
- [ ] Boss Fight (Sales Analysis Report) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🗄️ QUERY CHAMPION  UNLOCKED!  🎉
   +200 XP  ·  Chapter L1-CH10 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH10
git add . && git commit -m "Complete L1-CH10: SQL basics" && git push
```

## ⏭️ Agle Chapter me...

Tumhara data ab database me safe hai. 🗄️ Lekin Swiggy app tumhare phone se us database tak pahunchti kaise hai? Beech me ek "waiter" hota hai jise **API** kehte hain. Agle chapter me tum internet ki language **HTTP** seekhoge, GitHub ki API se live data laaoge, aur **FastAPI** se apni khud ki API banaoge jiska `/docs` page dekh ke tum khud impress ho jaoge! 🌐

👉 [L1-CH11: Internet kaise baat karta hai: HTTP REST FastAPI](ch11-http-rest-fastapi.md)

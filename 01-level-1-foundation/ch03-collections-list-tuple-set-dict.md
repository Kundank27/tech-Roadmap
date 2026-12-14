# 🎒 L1-CH03: Collections: list, tuple, set, dict

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 🎒 Collector · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** Bahut saara data ek saath sambhalna (list, tuple, set, dict), nested JSON jaisa data padhna, aur comprehensions se ek line me data saaf karna.
> 📌 **Pehle ye aana chahiye:** [L1-CH01: Python ka Pehla Kadam](ch01-python-pehla-kadam.md), [L1-CH02: Decisions aur Loops](ch02-decisions-aur-loops.md)

---

## 🎬 Kahani: Mummy ka kitchen aur 4 tarah ke dabbe 🫙

Mummy ke kitchen me dekho, har cheez ke liye alag dabba hai:

- 🧺 **Sabzi ki tokri:** koi bhi sabzi daalo, nikalo, order badlo. Duplicate bhi chalega (3 aloo). → **list**
- 🍱 **Tiffin box ke fixed khaane:** roti-sabzi-dal, sealed. Ek baar pack, badalna nahi. → **tuple**
- 🧂 **Masala dabba:** har masala **ek hi baar**. Do baar haldi ka khaana nahi hota. → **set**
- 📒 **Recipe diary:** "Poha" likho, saamne uski recipe milegi. Naam se seedha dhundo. → **dict**

Pichle chapter tak har cheez ek alag variable me thi (`player1`, `player2`...). 11 players ki team ke liye 11 variables? Flipkart ke 10 lakh products ke liye 10 lakh? 😱 Nahi bhai!

Aur sabse badi baat: jab tum Level 2 me AI ko call karoge, uska jawab ek **dict** me aayega, aur chat history ek **list of dicts** hogi. Matlab ye chapter tumhare GenAI career ki neev hai. 🏗️

Is chapter me hum yahi 4 dabbe seekhenge.

---

## 📅 Day 1: List (sabse versatile dabba) 🧺

### 📖 Samjho

**List** = items ki ek **ordered** (kram me) line, square brackets `[ ]` me, comma se alag.

```python
cart = ["doodh", "bread", "anda"]
```

Teen superpowers:
1. **Ordered:** har item ki ek fixed position (**index**) hoti hai, 0 se shuru. `cart[0]` = `"doodh"`, `cart[-1]` = aakhri item.
2. **Mutable** (badalne layak): add, remove, change sab kar sakte ho. (String immutable thi, yaad hai? List nahi.)
3. **Kuch bhi rakh lo:** numbers, strings, aur list ke andar list bhi. Duplicates allowed.

**Important methods** (method = list ke saath juda hua function, `list.method()` se call hota hai):

| Method | Kaam | Example |
|---|---|---|
| `append(x)` | End me ek item jodo | `cart.append("maggi")` |
| `insert(i, x)` | Index `i` pe item ghusao | `cart.insert(1, "chai")` |
| `extend(list2)` | Doosri list ke saare items jodo | `cart.extend(["dahi", "ghee"])` |
| `remove(x)` | Value `x` ka **pehla** occurrence hatao | `cart.remove("bread")` |
| `pop()` / `pop(i)` | Aakhri (ya index `i` wala) item nikalo aur **return** karo | `last = cart.pop()` |
| `index(x)` | `x` kis index pe hai | `cart.index("anda")` |
| `count(x)` | `x` kitni baar hai | `cart.count("anda")` |
| `clear()` | Sab khaali | `cart.clear()` |

Aur built-in functions jo list pe chalte hain: `len()`, `sum()`, `max()`, `min()`, aur `x in list` (kya item list me hai?).

⚠️ **Edge cases:**
- Index range se bahar: `cart[10]` → `IndexError: list index out of range`.
- Jo value list me hai hi nahi use `remove` karo → `ValueError`. Pehle `if x in cart:` se check karo.
- Khaali list pe `pop()` → `IndexError`.

### 💻 Code karo

`projects/ch03/lists.py`:

```python
# 🛒 Shopping list
cart = ["doodh", "bread", "anda"]
print(cart)
print(len(cart), "items")
print(cart[0], "|", cart[-1])

cart.append("maggi")          # end me jodo
cart.insert(1, "chai patti")  # index 1 pe ghusao
print(cart)

cart.remove("bread")          # value se hatao (pehli wali)
last = cart.pop()             # aakhri item nikalo aur wapas do
print("Nikala:", last)
print(cart)

cart[0] = "amul doodh"        # list mutable hai: badal sakte ho
print(cart)
print("anda" in cart, "paneer" in cart)
print(cart.index("anda"))
cart.extend(["dahi", "anda"])
print(cart, cart.count("anda"))

mixed = [1, "two", 3.0, True, [5, 6]]   # list me kuch bhi, list ke andar list bhi
print(len(mixed), mixed[4][1])
```

**Output:**
```
['doodh', 'bread', 'anda']
3 items
doodh | anda
['doodh', 'chai patti', 'bread', 'anda', 'maggi']
Nikala: maggi
['doodh', 'chai patti', 'anda']
['amul doodh', 'chai patti', 'anda']
True False
2
['amul doodh', 'chai patti', 'anda', 'dahi', 'anda'] 2
5 6
```

### 🐛 Bug dhundho: "Ek list, do naam" ka jaadu 🪄

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)      # [1, 2, 3, 4]  😱 a bhi badal gaya!
```

`b = a` nayi list **nahi** banata. Dono naam **ek hi list** ki taraf point karte hain, jaise ek hi WhatsApp group ke do naam. Kisi ne bhi message bheja, group me sabko dikhega. **Fix:** `b = a.copy()` (ya `a[:]` / `list(a)`).

```python
c = a.copy()
c.append(5)
print(a, c)   # [1, 2, 3, 4] [1, 2, 3, 4, 5]  ✅ alag-alag
```

### 🧪 Khud karo (Mission)

- [ ] Apni 5 favourite movies ki list banao. Pehli aur aakhri print karo, ek nayi add karo, ek hatao, total count print karo
- [ ] **To-do app (mini):** `while True` loop me user `add <kaam>`, `done <kaam>`, `show`, `quit` likhe. List me kaam add/remove karo
- [ ] User se 5 numbers lo, list me daalo (`append`), phir `sum`, `max`, `min` aur average print karo
- [ ] 🌶️ List `[3, 7, 3, 9, 7, 1]` se duplicates hatao, lekin **order same** rahe (`[3, 7, 9, 1]`). Hint: nayi list + `if x not in new:`

> 💡 **Pro tip:** List me `x in list` check karne ke liye Python ek-ek item dekhta hai. 10 items me fast, 10 lakh me slow. Iska fast solution (set/dict) Day 3-4 me milega, aur DSA Chapter 14 me iski "Big-O" samjhenge. ⚡

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH03 1 "list basics aur methods"` 🔥

---

## 📅 Day 2: Slicing, Sorting, zip aur enumerate ✂️

### 📖 Samjho

**Slicing** = list (ya string) ka ek **tukda** kaatna. Pizza ke slices jaisa. 🍕

```
list[start : stop : step]
```

- `start` shamil, `stop` **shamil nahi** (bilkul `range` jaisa).
- Kuch na likho to default: start = shuru se, stop = end tak, step = 1.
- Negative index peeche se ginta hai: `-1` aakhri, `-3:` = aakhri 3.
- `[::-1]` = poori list **ulti**.
- Slicing kabhi `IndexError` nahi deta: `scores[2:100]` jitna hai utna de dega.
- Slice hamesha **nayi list** banata hai (copy).

**Sorting ke do tareeke:**

| | `sorted(list)` | `list.sort()` |
|---|---|---|
| Kya karta hai | **Nayi** sorted list return karta hai | **Wahi** list badal deta hai (in-place) |
| Original | Same rehta hai | Badal jaata hai |
| Return | Nayi list | `None` ⚠️ |
| Kis pe chalta hai | Kisi bhi iterable pe (tuple, set, string) | Sirf list pe |

Dono me `reverse=True` (ulta order) aur `key=` (kis basis pe sort) de sakte ho. `key=len` = lambai ke hisaab se, `key=str.lower` = case ignore karke.

⚠️ Strings ka default sort "dictionary" jaisa hota hai **lekin capital letters pehle** aate hain (`"Z"` < `"a"`), kyunki computer har letter ko ek number (Unicode code) se compare karta hai.

**`zip()`** = do (ya zyada) lists ko **jodi me** chalana, jaise zip ke dono daante. 🤐 Sabse chhoti list khatam hote hi ruk jaata hai.

**`enumerate()`** = item ke saath uska number bhi.

### 💻 Code karo

```python
scores = [45, 78, 12, 99, 63, 78, 30]
print(scores[1:4])      # index 1,2,3
print(scores[:3])       # pehle 3
print(scores[4:])       # index 4 se end tak
print(scores[::2])      # har doosra
print(scores[::-1])     # ulta
print(scores[-3:])      # aakhri 3

print(sorted(scores))                 # naya sorted list, original same
print(scores)
scores.sort(reverse=True)             # original hi badal gaya
print(scores)
print(max(scores), min(scores), sum(scores), round(sum(scores) / len(scores), 2))

names = ["virat", "Rohit", "bumrah", "Gill"]
print(sorted(names))                  # capital pehle!
print(sorted(names, key=str.lower))   # case ignore
print(sorted(names, key=len))         # lambai se

# zip: do lists ko jodo
players = ["Rohit", "Virat", "Gill"]
runs = [45, 82, 33]
for p, r in zip(players, runs):
    print(f"{p:6} {r:3}")
for i, p in enumerate(players, start=1):
    print(i, p)
```

**Output:**
```
[78, 12, 99]
[45, 78, 12]
[63, 78, 30]
[45, 12, 63, 30]
[30, 78, 63, 99, 12, 78, 45]
[63, 78, 30]
[12, 30, 45, 63, 78, 78, 99]
[45, 78, 12, 99, 63, 78, 30]
[99, 78, 78, 63, 45, 30, 12]
99 12 405 57.86
['Gill', 'Rohit', 'bumrah', 'virat']
['bumrah', 'Gill', 'Rohit', 'virat']
['Gill', 'virat', 'Rohit', 'bumrah']
Rohit   45
Virat   82
Gill    33
1 Rohit
2 Virat
3 Gill
```

Dekha? `key=len` me `"Gill"` (4) sabse pehle, `"bumrah"` (6) last. Aur `"virat"` / `"Rohit"` dono 5 letter ke hain, to unka purana order same raha (Python ka sort **stable** hai).

### 🐛 Bug dhundho

```python
marks = [3, 1, 2]
marks = marks.sort()
print(marks)      # None 😱
```

`.sort()` list ko andar hi sort karta hai aur `None` return karta hai. Tumne wo `None` wapas `marks` me rakh diya! **Fix:** ya to `marks.sort()` akela likho, ya `marks = sorted(marks)`.

### 🧪 Khud karo (Mission)

- [ ] `days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]` se slicing se nikalo: weekdays, weekend, har doosra din, ulta week
- [ ] Ek string pe bhi slicing chalti hai: `"Bharat"[::-1]`. **Palindrome checker** banao (`"naman"` ulta bhi `"naman"`)
- [ ] Class ke 6 students ke naam aur marks do alag lists me lo. `zip` se "Naam - Marks" print karo, phir top 3 marks nikalo (`sorted(...)[:3]` socho kaise)
- [ ] 🌶️ Words ki list ko **lambai** se sort karo, aur barabar lambai wale **alphabetical** me. Hint: `key=lambda w: (len(w), w)` (lambda Chapter 4 me samjhenge, abhi magic maan lo 🪄)

> 💡 **Fun fact:** Python ka sorting algorithm **Timsort** Tim Peters ne 2002 me Python ke liye banaya tha. Baad me Java ne bhi objects sort karne ke liye ise apna liya. Real data me aksar pehle se aadhe sorted tukde hote hain, aur Timsort unhe smartly use karta hai. 🧠

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH03 2 "slicing, sorting, zip, enumerate"` 🔥

---

## 📅 Day 3: Tuple aur Set 🍱🧂

### 📖 Samjho

**Tuple** = list jaisa ordered collection, lekin **immutable** (ek baar bana, badal nahi sakte). Round brackets `( )`.

```python
taj_mahal = (27.1751, 78.0421)    # (latitude, longitude)
```

Kab use karein? Jab data ek **fixed record** ho jo badalna nahi chahiye: map coordinates, RGB colour, date (2026, 12, 14), database ki ek row. Immutable hone ka fayda: galti se badal nahi sakte, thoda fast aur memory-efficient, aur dict ki **key** ban sakta hai (list nahi ban sakti).

**Unpacking** = tuple (ya list) ke items ko ek line me alag variables me nikalna:

```python
r, g, b = (255, 153, 51)
```

Left side variables ki ginti = items ki ginti, warna `ValueError`. `*` se "baaki sab" pakad sakte ho: `first, *rest = [1, 2, 3, 4]`. Chapter 1 ka swap trick `a, b = b, a` bhi tuple unpacking hi hai! 🎩

⚠️ Ek item ka tuple: `(5,)`, comma ke saath. Sirf `(5)` to bas number 5 hai bracket me.

---

**Set** = **unique** items ka **unordered** collection, curly brackets `{ }`. Duplicate apne aap hat jaate hain.

Kab use karein?
1. **Duplicates hatane:** `set(visitors)`
2. **Fast membership check:** `x in my_set` bahut tez hai (andar "hashing" hoti hai, Chapter 14 me).
3. **Do groups compare karna** (Venn diagram, class 9 maths yaad karo! ⭕⭕):

| Operation | Symbol | Method | Matlab |
|---|---|---|---|
| Union | `a \| b` | `a.union(b)` | Dono me se koi bhi |
| Intersection | `a & b` | `a.intersection(b)` | Dono me common |
| Difference | `a - b` | `a.difference(b)` | `a` me hai, `b` me nahi |
| Symmetric difference | `a ^ b` | `a.symmetric_difference(b)` | Sirf ek me, dono me nahi |

Methods: `add(x)`, `remove(x)` (nahi mila to `KeyError`), `discard(x)` (nahi mila to chup-chaap kuch nahi).

⚠️ **Edge cases:**
- Set ka **order guaranteed nahi** hai, aur indexing (`s[0]`) nahi hoti. Isliye print karte waqt hum `sorted(s)` use karenge.
- Khaali set = `set()`. `{}` likha to wo khaali **dict** banta hai!
- Set me sirf immutable (hashable) cheezein jaa sakti hain: numbers, strings, tuples. List nahi.

### 💻 Code karo

```python
# 📍 Tuple: fixed data
taj_mahal = (27.1751, 78.0421)      # (latitude, longitude)
print(taj_mahal[0])

rgb = (255, 153, 51)                # Kesari rang 🇮🇳
r, g, b = rgb                       # unpacking
print(r, g, b)

single = (5,)                       # ek item wala tuple: comma zaroori!
not_tuple = (5)
print(type(single), type(not_tuple))

first, *rest = [1, 2, 3, 4]
print(first, rest)

innings = ("Virat", 82, 54)
name, runs, balls = innings
print(f"{name}: {runs} runs, SR {runs / balls * 100:.1f}")

try:                                # try/except Chapter 5 me, abhi bas error dekho
    rgb[0] = 0
except TypeError as e:
    print("Error:", e)
```

**Output:**
```
27.1751
255 153 51
<class 'tuple'> <class 'int'>
1 [2, 3, 4]
Virat: 82 runs, SR 151.9
Error: 'tuple' object does not support item assignment
```

```python
# 🎯 Set: unique items
visitors = ["amit", "riya", "amit", "john", "riya", "amit"]
unique = set(visitors)
print(len(visitors), "visits,", len(unique), "unique log")

python_class = {"amit", "riya", "sara", "dev"}
ml_class = {"riya", "dev", "kabir"}

print(sorted(python_class & ml_class))   # dono me
print(sorted(python_class | ml_class))   # kisi bhi ek me
print(sorted(python_class - ml_class))   # sirf python me
print(sorted(python_class ^ ml_class))   # sirf ek me, dono me nahi

python_class.add("zoya")
python_class.discard("amit")
print("zoya" in python_class, "amit" in python_class)
empty = set()
print(type({}), type(empty))
print(sorted(set("banana")))
```

**Output:**
```
6 visits, 3 unique log
['dev', 'riya']
['amit', 'dev', 'kabir', 'riya', 'sara']
['amit', 'sara']
['amit', 'kabir', 'sara']
True False
<class 'dict'> <class 'set'>
['a', 'b', 'n']
```

### 🧪 Khud karo (Mission)

- [ ] 3 shehron ke `(naam, latitude, longitude)` tuples ki list banao. Loop me unpacking se `"Delhi: 28.61, 77.21"` jaisa print karo
- [ ] Do dosto ki favourite songs ke sets banao. Common songs, sirf tumhare, aur dono ki combined playlist nikalo 🎵
- [ ] Ek sentence me kitne **unique** words hain? (`.lower().split()` + `set`)
- [ ] 🌶️ `{}` aur `set()` ka `type()` print karo, phir khaali set me `add` karke dikhao. Ab ek set me list daalne ki koshish karo (`s.add([1, 2])`). Error padho aur samjho "unhashable" ka matlab kya ho sakta hai

> 💡 **Pro tip:** Data cleaning me "kitne unique users aaye?" sabse common sawal hai. `len(set(user_ids))` = ek line ka jawab. Pandas (Level 2) me ye `nunique()` banega. 📊

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH03 3 "tuple, unpacking, set operations"` 🔥

---

## 📅 Day 4: Dictionary, sabse important dabba 👑📒

### 📖 Samjho

**Dictionary (dict)** = **key → value** jodiyon ka collection. Asli dictionary jaisa: word (key) dhundo, meaning (value) mil jaata hai. Ya phone ki contact list: naam (key) → number (value). 📱

```python
student = {"name": "Priya", "age": 16, "city": "Indore"}
```

**Kyun sabse important?** 👑
- Internet ka har **API** data **JSON** me bhejta hai, aur Python me JSON = dict (+ lists). Weather app, UPI payment status, Swiggy order, **LLM ka response**: sab dict.
- LLM ko jo chat history bhejte hain wo `[{"role": "user", "content": "..."}]` = **list of dicts**.
- Dict me key se value dhundhna bahut fast hai, chahe 10 lakh keys hon (hashing ka kamaal).

**Rules:**
- Keys **unique** hoti hain. Same key dobara di to purani value overwrite ho jaati hai.
- Keys immutable honi chahiye (str, int, tuple). Values kuch bhi (list, doosra dict bhi).
- Python 3.7+ me dict **insertion order** yaad rakhta hai (jis order me daala, usi me loop chalega).

**Kaam ki cheezein:**

| Kaam | Code | Note |
|---|---|---|
| Value padho | `d["name"]` | Key nahi hai to `KeyError` 💥 |
| Safe padho | `d.get("phone")` / `d.get("phone", "N/A")` | Nahi mila to `None` ya default |
| Add / update | `d["phone"] = "98..."` | Hai to update, nahi to add |
| Bahut saare update | `d.update({"a": 1, "b": 2})` | |
| Delete | `del d["city"]` / `d.pop("city")` | `pop` value return karta hai |
| Key hai? | `"name" in d` | Sirf **keys** check hoti hain |
| Saari keys/values | `d.keys()`, `d.values()` | |
| Loop (key + value) | `for k, v in d.items():` | Sabse common |
| Size | `len(d)` | Kitni jodiyan |

**Do golden patterns** (interviews aur real code dono me roz aate hain):
1. **Counting:** `counts[x] = counts.get(x, 0) + 1` → "kaunsa word kitni baar?"
2. **Grouping/summing:** `totals[name] = totals.get(name, 0) + amount` → "har customer ka total kharcha"

### 💻 Code karo

```python
# 📱 Student record: dict = key -> value
student = {
    "name": "Priya",
    "age": 16,
    "city": "Indore",
    "marks": 91.5,
}
print(student["name"])
print(student.get("phone"))              # key nahi hai -> None, crash nahi
print(student.get("phone", "N/A"))       # default value

student["phone"] = "98xxxxxx01"          # naya key add
student["age"] = 17                      # purana update
del student["city"]                      # delete
print(student)

print(list(student.keys()))
print(list(student.values()))
for key, value in student.items():
    print(f"{key:>6}: {value}")

print("marks" in student, "city" in student)
student.update({"city": "Bhopal", "marks": 93})
print(student["city"], student["marks"])
removed = student.pop("phone")
print("Removed:", removed, "| len:", len(student))
```

**Output:**
```
Priya
None
N/A
{'name': 'Priya', 'age': 17, 'marks': 91.5, 'phone': '98xxxxxx01'}
['name', 'age', 'marks', 'phone']
['Priya', 17, 91.5, '98xxxxxx01']
  name: Priya
   age: 17
 marks: 91.5
 phone: 98xxxxxx01
True False
Bhopal 93
Removed: 98xxxxxx01 | len: 4
```

Ab dono golden patterns:

```python
# 🔢 Counting pattern: word frequency
text = "chai pe charcha chai aur samosa chai"
counts = {}
for word in text.split():                       # split() = sentence ko words ki list me todo
    counts[word] = counts.get(word, 0) + 1
print(counts)

# 💰 Grouping pattern: har customer ka total
orders = [("Rahul", 250), ("Sneha", 120), ("Rahul", 90), ("Sneha", 300), ("Amit", 50)]
total_by_user = {}
for name, amount in orders:                     # tuple unpacking!
    total_by_user[name] = total_by_user.get(name, 0) + amount
print(total_by_user)
top = max(total_by_user, key=total_by_user.get) # sabse badi value wali key
print("Top customer:", top)
print(sorted(total_by_user.items(), key=lambda kv: kv[1], reverse=True))
```

**Output:**
```
{'chai': 3, 'pe': 1, 'charcha': 1, 'aur': 1, 'samosa': 1}
{'Rahul': 340, 'Sneha': 420, 'Amit': 50}
Top customer: Sneha
[('Sneha', 420), ('Rahul', 340), ('Amit', 50)]
```

> 🤓 Ye word-count wala idea hi NLP ka sabse pehla step tha ("bag of words"). Aaj ke LLMs bhi text ko pehle **tokens** me todte hain aur ek **vocabulary dict** (token → number) use karte hain. Level 2 me milte hain! 🔤

### 🐛 Bug dhundho

```python
d = {"name": "Priya"}
print(d["Name"])
```
```
KeyError: 'Name'
```

Keys case-sensitive hain: `"Name"` ≠ `"name"`. API ka data padhte waqt ye sabse common crash hai. Jab key ka hona pakka na ho, `d.get("Name")` use karo.

### 🧪 Khud karo (Mission)

- [ ] Apni **phonebook** dict banao (5 contacts). User se naam lo aur number batao, nahi mila to "Contact nahi mila 🤷" (`.get` se)
- [ ] **Menu card:** `{"chai": 15, "samosa": 20, "vada pav": 25}`. Loop me `items()` se sundar menu print karo, phir sabse mehenga item `max(..., key=...)` se
- [ ] Ek paragraph me har **letter** kitni baar aaya, counting pattern se (space ignore karo)
- [ ] 🌶️ **Anagram checker:** `"listen"` aur `"silent"` me har letter ka count same hai? Dono ke count-dicts banao aur `==` se compare karo (ye LeetCode #242 "Valid Anagram" hai! 😎)

> 💡 **Pro tip:** Python ke `collections` module me `Counter` aur `defaultdict` hain jo counting/grouping aur short kar dete hain: `Counter(text.split()).most_common(2)`. Pehle `get` wala pattern haath se likhna seekho (interviews me yahi poochte hain), phir shortcut use karo.

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH03 4 "dict, get, counting aur grouping patterns"` 🔥

---

## 📅 Day 5: Nested Structures + Comprehensions 🪆

### 📖 Samjho

**Nested structure** = dabbe ke andar dabba (Russian doll 🪆). Real data hamesha aisa hi hota hai: dict ke andar list, list ke andar dicts.

Padhne ka tareeka: **bahar se andar, ek-ek step.** Har step pe khud se poocho: "ye abhi list hai (to index `[0]`) ya dict (to key `["name"]`)?"

```python
order["items"][1]["name"]
#  dict -> list -> dict -> value
```

---

**Comprehension** = loop + condition ko **ek line** me likh ke nayi collection banana. Jaise maa kehe "saare laal tamatar alag kar do" 🍅, to tum ek line me kar do.

**List comprehension ka formula:**

```
[ expression   for item in collection   if condition ]
   kya rakhna      kis pe loop            (optional) filter
```

Upar wala ye loop hai, bas chhota likha hua:

```python
result = []
for item in collection:
    if condition:
        result.append(expression)
```

Variants:
- **if-else (har item ka transform):** `["even" if n % 2 == 0 else "odd" for n in nums]` → yahan `if-else` **aage** aata hai.
- **Sirf filter:** `[n for n in nums if n > 0]` → yahan `if` **peeche**.
- **Dict comprehension:** `{key: value for ... in ...}`
- **Set comprehension:** `{expr for ... in ...}` (unique results)

⚠️ Rule: comprehension tab tak hi use karo jab tak ek nazar me padh sako. 3 level ka nested comprehension = dost ke saath dushmani. 😅 Tab normal loop likho.

### 💻 Code karo

```python
# 🍔 Ek Swiggy-style order (API se aisa hi data aata hai)
order = {
    "order_id": "SW1029",
    "customer": {"name": "Rohan", "city": "Pune"},
    "items": [
        {"name": "Paneer Roll", "qty": 2, "price": 120},
        {"name": "Cold Coffee", "qty": 1, "price": 90},
    ],
    "delivered": True,
}

print(order["customer"]["name"])          # dict ke andar dict
print(order["items"][1]["name"])          # dict -> list -> dict

bill = 0
for item in order["items"]:
    line = item["qty"] * item["price"]
    print(f"{item['name']:12} x{item['qty']}  ₹{line}")
    bill += line
print("Total: ₹", bill)

# 💬 Chat history: LLM APIs ko bilkul aisa list-of-dicts bhejte hain
history = [
    {"role": "user", "content": "Namaste!"},
    {"role": "assistant", "content": "Namaste! Kaise madad karun?"},
]
history.append({"role": "user", "content": "Python kya hai?"})
for msg in history:
    print(f"[{msg['role']}] {msg['content']}")
```

**Output:**
```
Rohan
Cold Coffee
Paneer Roll  x2  ₹240
Cold Coffee  x1  ₹90
Total: ₹ 330
[user] Namaste!
[assistant] Namaste! Kaise madad karun?
[user] Python kya hai?
```

⚠️ Dhyan do: f-string ke andar dict key ke liye **doosre quotes** use kiye: `f"{item['name']}"`. (Python 3.12+ me same quotes bhi chal jaate hain, lekin purane versions me error aata hai, isliye alag quotes safe hain.)

Ab comprehensions:

```python
nums = [1, 2, 3, 4, 5, 6]

# Purana tareeka
squares = []
for n in nums:
    squares.append(n * n)
print(squares)

# List comprehension: ek line me
squares = [n * n for n in nums]
print(squares)

evens = [n for n in nums if n % 2 == 0]                      # filter
print(evens)

labels = ["even" if n % 2 == 0 else "odd" for n in nums]     # transform
print(labels)

names = ["  rahul ", "PRIYA", "amit  "]
clean = [n.strip().title() for n in names]                   # data cleaning!
print(clean)

# Dict comprehension
marks = {"Rahul": 82, "Priya": 95, "Amit": 28}
result = {name: ("Pass" if m >= 33 else "Fail") for name, m in marks.items()}
print(result)
toppers = {name: m for name, m in marks.items() if m >= 80}
print(toppers)

# Set comprehension
words = ["Chai", "chai", "CHAI", "coffee"]
print(sorted({w.lower() for w in words}))

# Nested: 3x3 grid (list of lists) aur use flat karna
grid = [[r * c for c in range(1, 4)] for r in range(1, 4)]
print(grid)
flat = [x for row in grid for x in row]
print(flat)
```

**Output:**
```
[1, 4, 9, 16, 25, 36]
[1, 4, 9, 16, 25, 36]
[2, 4, 6]
['odd', 'even', 'odd', 'even', 'odd', 'even']
['Rahul', 'Priya', 'Amit']
{'Rahul': 'Pass', 'Priya': 'Pass', 'Amit': 'Fail'}
{'Rahul': 82, 'Priya': 95}
['chai', 'coffee']
[[1, 2, 3], [2, 4, 6], [3, 6, 9]]
[1, 2, 3, 2, 4, 6, 3, 6, 9]
```

`grid` ek **matrix** hai (rows × columns). Chapter 12 (Math) aur NumPy me yahi matrices AI ka dil banenge. 🧠

### 🧪 Khud karo (Mission)

- [ ] Upar wale `order` me ek naya item add karo (`order["items"].append({...})`) aur bill dobara nikalo
- [ ] Comprehension se: 1-50 me se 7 ke multiples; ek list ke saare words ki lambai; `{"a": 1, "b": 2}` ko ulta karo (`{1: "a", 2: "b"}`)
- [ ] Products ki list of dicts banao (`name`, `price`, `category`). Comprehension se sirf "electronics" wale ke naam, aur ₹1000 se saste products
- [ ] 🌶️ Ye nested data lo aur har city ke saare users ke naam nikalo: `{"Pune": ["Rohan", "Sara"], "Delhi": ["Aman"]}` → `[("Pune", "Rohan"), ("Pune", "Sara"), ("Delhi", "Aman")]` ek comprehension me

> 💡 **Pro tip:** Messy nested JSON ko samajhne ke liye `import json; print(json.dumps(data, indent=2))` karo, sundar indent ke saath dikhega. Chapter 5 me JSON files padhenge-likhenge. 📁

✅ **Day 5 done?** → `python tracker/progress.py log L1-CH03 5 "nested data aur comprehensions"` 🔥

---

## 📝 Complete Revision Notes

> Ek page me poora chapter. Interview se pehle ye padh lo. 📖

### 1. Collection kya hai?
Ek variable me bahut saare items. Python ke 4 built-in collections: **list, tuple, set, dict**.

### 2. List `[ ]`
- **Ordered + mutable + duplicates allowed.** Index 0 se, `-1` = aakhri.
- Add: `append(x)`, `insert(i, x)`, `extend(other)`. Remove: `remove(x)` (value se), `pop()` / `pop(i)` (index se, value return), `clear()`.
- Search: `x in lst`, `lst.index(x)`, `lst.count(x)`.
- Built-ins: `len`, `sum`, `max`, `min`, `sorted`.
- **Copy:** `b = a` copy nahi hai (same list ke 2 naam). Asli copy: `a.copy()`, `a[:]`, `list(a)`.

### 3. Slicing `seq[start:stop:step]`
- start shamil, stop **nahi**. Default: shuru se, end tak, step 1.
- `[:3]` pehle 3, `[-3:]` aakhri 3, `[::2]` har doosra, `[::-1]` ulta.
- Kabhi IndexError nahi, aur hamesha **nayi** copy deta hai. List, tuple, string sab pe chalta hai.

### 4. Sorting
- `sorted(x)` → nayi list, original same, kisi bhi iterable pe.
- `lst.sort()` → in-place, return `None`.
- Options: `reverse=True`, `key=len`, `key=str.lower`, `key=lambda x: ...`. Sort **stable** hai.

### 5. zip aur enumerate
- `zip(a, b)` → `(a[0], b[0]), (a[1], b[1]) ...`, chhoti list pe ruk jaata hai.
- `enumerate(lst, start=1)` → `(number, item)`.

### 6. Tuple `( )`
- **Ordered + immutable.** Fixed records ke liye (coordinates, RGB, DB row). Dict key ban sakta hai.
- Ek item: `(5,)`. **Unpacking:** `a, b, c = t`, `first, *rest = t`, swap `a, b = b, a`.

### 7. Set `{ }`
- **Unique + unordered**, indexing nahi. Khaali set = `set()` (kyunki `{}` = dict).
- `add`, `remove` (KeyError agar nahi), `discard` (safe).
- `|` union, `&` intersection, `-` difference, `^` symmetric difference. `x in s` bahut fast.

### 8. Dict `{key: value}`
- Keys unique + immutable; values kuch bhi. Insertion order yaad rehta hai (3.7+).
- `d[k]` (KeyError ho sakta hai) vs `d.get(k, default)` (safe).
- Add/update `d[k] = v`, `update({...})`; delete `del d[k]`, `pop(k)`.
- Loop: `for k, v in d.items():`. `k in d` sirf **keys** check karta hai.
- **Counting:** `c[x] = c.get(x, 0) + 1`. **Grouping:** `t[k] = t.get(k, 0) + amt`.
- JSON / API data / LLM chat history = dicts aur lists.

### 9. Nested structures
- Bahar se andar padho; har step pe "list hai to `[i]`, dict hai to `["key"]`".
- f-string me dict key: `f"{item['name']}"` (alag quotes).

### 10. Comprehensions
- List: `[expr for x in xs if cond]`. Transform with if-else: `[a if cond else b for x in xs]`.
- Dict: `{k: v for k, v in d.items() if cond}`. Set: `{expr for x in xs}`.
- Readable rakho; complex ho to normal loop.

### 📋 Cheat-sheet: kaunsa dabba kab?

| | list | tuple | set | dict |
|---|---|---|---|---|
| Brackets | `[1, 2]` | `(1, 2)` | `{1, 2}` | `{"a": 1}` |
| Ordered? | ✅ | ✅ | ❌ | ✅ (insertion order) |
| Mutable? | ✅ | ❌ | ✅ | ✅ |
| Duplicates? | ✅ | ✅ | ❌ | Keys ❌, values ✅ |
| Access | index `[0]` | index `[0]` | sirf `in` / loop | key `["name"]` |
| Fast `in`? | ❌ (slow on big) | ❌ | ✅ | ✅ (keys) |
| Best for | Badalti hui line of items | Fixed record | Unique items, comparisons | Naam se lookup, JSON |
| Khaali | `[]` | `()` | `set()` | `{}` |

### ⚠️ Common galtiyan
1. `b = a` ko copy samajhna → dono badal jaate hain. `a.copy()` use karo.
2. `lst = lst.sort()` → `None`. `.sort()` akela ya `sorted()`.
3. `{}` ko khaali set samajhna → wo dict hai.
4. `(5)` ko tuple samajhna → `(5,)` chahiye.
5. `d["key"]` jab key ho hi na → `KeyError`. `.get()` use karo.
6. Dict keys case-sensitive: `"Name"` ≠ `"name"`.
7. Set se `s[0]` nikalna → sets me indexing nahi.
8. Loop chalate hue usi list se `remove` karna → items skip ho jaate hain. Nayi list banao (comprehension se filter).
9. Comprehension me if-else ki jagah galat: filter wala `if` peeche, if-else aage.

### 🔑 Yaad rakhne wali 5 baatein
1. **List = order, Tuple = fixed, Set = unique, Dict = key se lookup.**
2. API, JSON, LLM responses aur chat history sab **dict + list** hain. Dict pe pakad = GenAI pe pakad.
3. `get(key, default)` + counting pattern interviews ka favourite hai.
4. Slicing aur `range` dono me **stop shamil nahi**.
5. Comprehension = `[kya for kis_pe if shart]`, readable ho tabhi.

---

## 🧠 Quiz Time

**Q1.** Output kya hoga?
```python
nums = [10, 20, 30, 40, 50]
print(nums[1:4], nums[-2:], nums[::-2])
```
<details><summary>Answer dekho 👀</summary>

`[20, 30, 40] [40, 50] [50, 30, 10]`. Stop shamil nahi; `-2:` aakhri do; `::-2` peeche se har doosra.
</details>

**Q2.** List aur tuple me main fark kya hai? Tuple kab choose karoge?
<details><summary>Answer dekho 👀</summary>

List mutable hai, tuple immutable. Jab data fixed record ho (coordinates, DB row) ya dict ki key banana ho, tab tuple.
</details>

**Q3.** Output kya hoga?
```python
a = [1, 2]
b = a
b.append(3)
print(len(a))
```
<details><summary>Answer dekho 👀</summary>

`3`. `b = a` copy nahi banata, dono same list ko point karte hain.
</details>

**Q4.** `type({})` kya dega?
<details><summary>Answer dekho 👀</summary>

`<class 'dict'>`. Khaali set ke liye `set()` likhna padta hai.
</details>

**Q5.** Output kya hoga?
```python
s = {1, 2, 3}
t = {2, 3, 4}
print(sorted(s & t), sorted(s - t))
```
<details><summary>Answer dekho 👀</summary>

`[2, 3] [1]`. `&` = common, `-` = sirf `s` me.
</details>

**Q6.** 🐛 Bug dhundho: ye code crash kyun karta hai, aur safe version kya hoga?
```python
user = {"name": "Riya", "city": "Goa"}
print(user["email"])
```
<details><summary>Answer dekho 👀</summary>

`KeyError: 'email'`, key exist hi nahi karti. Safe: `user.get("email", "N/A")`.
</details>

**Q7.** Is comprehension ka output?
```python
print([x * 2 for x in range(6) if x % 2 == 1])
```
<details><summary>Answer dekho 👀</summary>

`[2, 6, 10]`. Odd x = 1, 3, 5 → double.
</details>

**Q8.** `data = {"user": {"tags": ["ai", "python"]}}` me se `"python"` kaise nikaloge?
<details><summary>Answer dekho 👀</summary>

`data["user"]["tags"][1]` (ya `[-1]`). Dict → dict → list.
</details>

---

## 👾 Boss Fight: 📋 Class Report Card Generator

**Mission:** Ek class ke students ka data (list of dicts) lo aur ek sundar report card table banao: har student ka total, percentage, grade, aur end me topper, subject-wise average, fail list aur grade count. Teacher ki 2 ghante ki mehnat, tumhara program 0.01 second me! ⚡

**Starting data** (`projects/ch03/report_card.py` me copy karo):

```python
students = [
    {"name": "Aarav", "marks": {"maths": 92, "science": 88, "english": 79}},
    {"name": "Diya",  "marks": {"maths": 67, "science": 72, "english": 91}},
    {"name": "Kabir", "marks": {"maths": 25, "science": 40, "english": 55}},
    {"name": "Meera", "marks": {"maths": 98, "science": 95, "english": 89}},
]
```

**Steps:**
1. Har student pe loop: `total = sum(s["marks"].values())`, percentage nikalo.
2. Grade: 90+ A+, 75+ A, 60+ B, baaki C. Kisi bhi subject me 33 se kam → "Fail" (comprehension se failed subjects ki list banao).
3. f-string width (`:8`, `:>7`, `:.2f`) se seedhi table print karo.
4. Results ek nayi list of dicts me save karo, phir `sorted(..., key=...)` se topper.
5. Subject averages ke liye grouping pattern (`totals[sub] = totals.get(sub, 0) + v`).
6. Fail students aur grade count (counting pattern) print karo.

**Expected output:**
```
====================================================
Name      Maths   Sci   Eng  Total       %  Grade
----------------------------------------------------
Aarav        92    88    79    259   86.33  A
Diya         67    72    91    230   76.67  A
Kabir        25    40    55    120   40.00  Fail
Meera        98    95    89    282   94.00  A+
====================================================
🏆 Topper: Meera (94.00%)
📊 Subject averages: {'maths': 70.5, 'science': 73.8, 'english': 78.5}
❌ Fail: ['Kabir (maths)']
🔢 Grade count: {'A': 2, 'Fail': 1, 'A+': 1}
```

<details><summary>😰 Atak gaye? Reference solution dekho (pehle khud try karna!)</summary>

```python
PASS_MARK = 33

print("=" * 52)
print(f"{'Name':8}{'Maths':>7}{'Sci':>6}{'Eng':>6}{'Total':>7}{'%':>8}  Grade")
print("-" * 52)

subject_totals = {}
results = []
for s in students:
    m = s["marks"]
    total = sum(m.values())
    pct = total / len(m)
    if pct >= 90:
        grade = "A+"
    elif pct >= 75:
        grade = "A"
    elif pct >= 60:
        grade = "B"
    else:
        grade = "C"
    failed = [sub for sub, v in m.items() if v < PASS_MARK]
    if failed:
        grade = "Fail"
    results.append({"name": s["name"], "total": total, "pct": pct, "grade": grade, "failed": failed})
    for sub, v in m.items():
        subject_totals[sub] = subject_totals.get(sub, 0) + v
    print(f"{s['name']:8}{m['maths']:>7}{m['science']:>6}{m['english']:>6}{total:>7}{pct:>8.2f}  {grade}")

print("=" * 52)
ranked = sorted(results, key=lambda r: r["total"], reverse=True)
print("🏆 Topper:", ranked[0]["name"], f"({ranked[0]['pct']:.2f}%)")
print("📊 Subject averages:", {sub: round(t / len(students), 1) for sub, t in subject_totals.items()})
print("❌ Fail:", [r["name"] + " (" + ", ".join(r["failed"]) + ")" for r in results if r["failed"]])

grade_count = {}
for r in results:
    grade_count[r["grade"]] = grade_count.get(r["grade"], 0) + 1
print("🔢 Grade count:", grade_count)
```
</details>

**Done ki pehchaan (acceptance criteria):**
- [ ] Table ke columns seedhe hain (f-string width)
- [ ] Topper, subject averages, fail list aur grade count sahi aate hain
- [ ] Kam se kam 2 comprehensions aur 1 counting/grouping pattern use hua
- [ ] Naya student add karne pe code me kuch badalna nahi padta (sirf data me add karo)
- [ ] `PASS_MARK` jaise constants CAPITAL me

**🌶️ Bonus (choose one):**
- **Rank list:** `enumerate(ranked, start=1)` se "1. Meera 282" jaisi list.
- **📇 Contact Book:** dict-of-dicts (`{"Riya": {"phone": "...", "city": "...", "tags": ["college"]}}`) aur `while True` menu: add, search (`.get`), delete, list all (sorted by name), "city se dhundo" (comprehension), aur `set` se saare unique cities. Chapter 5 me isse JSON file me save karna seekhenge!

> Project commit karo: `git add . && git commit -m "Boss fight: report card generator" && git push`

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| List vs tuple? | List mutable, tuple immutable. Tuple hashable hai (agar andar sab immutable ho), to dict key / set item ban sakta hai; thoda kam memory. |
| List vs set me `in` check kitna fast? | List me average O(n) (ek-ek item dekhta hai), set/dict me average O(1) (hashing). Bade data me set use karo. |
| Dict me `d[k]` vs `d.get(k)`? | `d[k]` missing key pe `KeyError`; `get` `None` ya diya hua default return karta hai. |
| `sort()` vs `sorted()`? | `sort()` in-place sirf list pe, `None` return. `sorted()` kisi bhi iterable se nayi list. |
| Shallow copy vs deep copy? | `a.copy()` sirf bahar ki list copy karta hai; andar ki nested lists shared rehti hain. Poori independent copy ke liye `copy.deepcopy(a)`. |
| Dict keys kaun ban sakta hai? | Hashable (immutable) objects: str, int, float, tuple (immutable items wala). List/dict nahi. |
| Python dict ordered hai? | Haan, Python 3.7+ me insertion order officially guaranteed hai. |
| LeetCode #1 Two Sum ka core idea? | Dict me `{number: index}` rakho; har `x` ke liye check karo `target - x` dict me hai ya nahi. O(n). (Chapter 14 me detail.) |

---

## 🌍 Real Duniya me

- **Har API = dict:** Weather, payment gateway, Swiggy order status, GitHub API, aur **LLM APIs**: response JSON aata hai jo Python me nested dict/list ban jaata hai. GCC/MNC me GenAI engineer ka aadha kaam yahi hai: response me se sahi field nikaalna aur validate karna.
- **Chat history:** LLM ko conversation `messages = [{"role": "user", "content": ...}, {"role": "assistant", ...}]` ki list me bhejte hain. Level 1 ke Chapter 17 me tum yahi banaoge. 🤖
- **Dedup aur caching:** "Ye document pehle process ho chuka hai?" → set of IDs. "Is sawal ka jawab pehle se pata hai?" → dict cache (`cache[question] = answer`), jo LLM cost bachata hai.
- **Data cleaning:** Comprehensions se lakhon records saaf karna (`strip`, `lower`, filter khaali rows) RAG pipelines (Level 3) ka pehla step hai.

---

## 📚 Free Resources

- **Official Python Tutorial, Section 5 "Data Structures":** https://docs.python.org/3/tutorial/datastructures.html
- **CS50P (Harvard), Lecture 2 (Loops: lists, dicts) aur aage ke lectures:** https://cs50.harvard.edu/python/
- **Automate the Boring Stuff with Python, chapters "Lists" aur "Dictionaries and Structuring Data":** https://automatetheboringstuff.com/
- **Corey Schafer: "Python Tutorial for Beginners: Lists, Tuples, and Sets"** aur **"Dictionaries"** (YouTube pe search karein)
- **LeetCode #217 Contains Duplicate, #242 Valid Anagram, #1 Two Sum:** set/dict practice ke liye perfect (https://leetcode.com/)

---

## ✅ Chapter Checklist

- [ ] List: indexing, `append/insert/extend/remove/pop`, `in`, `len/sum/max/min`
- [ ] `b = a` vs `a.copy()` ka fark
- [ ] Slicing `[start:stop:step]` + `[::-1]`
- [ ] `sort()` vs `sorted()`, `key=` aur `reverse=`
- [ ] `zip` aur `enumerate`
- [ ] Tuple + unpacking + `(5,)`
- [ ] Set + union/intersection/difference + `set()` vs `{}`
- [ ] Dict: `[]` vs `.get()`, add/update/delete, `.items()` loop
- [ ] Counting aur grouping patterns
- [ ] Nested data (dict → list → dict) padhna
- [ ] List, dict, set comprehensions
- [ ] Boss Fight (Report Card) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🎒 COLLECTOR  UNLOCKED!  🎉
   +200 XP  ·  Chapter L1-CH03 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH03
git add . && git commit -m "Complete L1-CH03: Collections list tuple set dict" && git push
```

## ⏭️ Agle Chapter me...

Report card ka code dekho: grade nikalne wala `if/elif` ka tukda, agar 5 jagah chahiye to 5 baar copy-paste? 😩 Nahi! Agle chapter me tum apni khud ki **functions** banaoge: ek baar likho, hazaar baar use karo. Aur apni files ko **modules** me baant ke ek **Quiz Game** banayenge, bilkul KBC style! 🎤💰

👉 [L1-CH04: Functions aur Modules](ch04-functions-aur-modules.md)

# 🧩 L1-CH04: Functions aur Modules

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🧩 Function Fixer · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Apne code ko chhote, reusable functions me todna, unhe alag files (modules) me organize karna, aur Python ki built-in toolbox (`random`, `math`, `datetime`) use karna.
> 📌 **Pehle ye aana chahiye:** [L1-CH02: Decisions aur Loops](ch02-decisions-aur-loops.md), [L1-CH03: Collections](ch03-collections-list-tuple-set-dict.md)

---

## 🎬 Kahani: Mixer-grinder ka button 🔘

Mummy chutney banati hain: button dabaya, mixer ne andar blade ghumaya, chutney ready. Kya mummy ko pata hai motor ke andar kitne copper wire hain? Nahi! Unhe sirf pata hai: **daalo (input) → button (call) → chutney (output)**.

Yahi hai **function**: ek "machine" jisko ek baar banao, phir sirf button dabao. 🔘

Aur **module**? Wo poori **kitchen ki almari** hai jisme saari machines (mixer, toaster, kettle) rakhi hain. Jab chahiye, almari se nikalo (`import`) aur use karo.

Pichle chapter ke Report Card me grade wala `if/elif` code tha. Agar wahi logic Attendance report, Fee report, aur Parent SMS me bhi chahiye ho to? 4 jagah copy-paste, aur ek jagah bug fix karna bhool gaye to 💥. Professional developers ka golden rule hai: **DRY = Don't Repeat Yourself.**

Is chapter me hum apni khud ki machines (functions) aur almariyan (modules) banayenge, aur end me ek **KBC-style Quiz Game** jo 3 files me bata hua hai. 🎤

---

## 📅 Day 1: Function banao: def, parameters, return 🔧

### 📖 Samjho

**Function** = code ka ek **naam wala block** jo ek specific kaam karta hai. Tum use already use kar rahe ho: `print()`, `len()`, `input()` sab built-in functions hain. Aaj apne banayenge.

```python
def greet(name):          # definition (recipe likhna)
    print(f"Namaste {name}!")

greet("Riya")             # call (recipe se khaana banana)
```

Parts samjho:
- **`def`** = "define", Python ko batao ki naya function ban raha hai.
- **`greet`** = function ka naam (snake_case, verb jaisa: `calculate_gst`, `send_email`).
- **`name`** = **parameter**: function ke andar ka placeholder dabba.
- **`"Riya"`** = **argument**: call karte waqt di gayi asli value. (Parameter = khaali glass, argument = usme daali chai ☕)
- Indented lines = function ki **body**. Ye tab tak nahi chalti jab tak function **call** na ho.

**`return`** = function ka result **wapas** bhejna, taaki bahar use kar sako. `return` chalte hi function **turant khatam**, uske baad ki lines skip.

⚠️ **`print` vs `return`** (sabse bada beginner confusion):
- `print` sirf screen pe dikhata hai. Value kahin save nahi hoti.
- `return` value wapas deta hai jise variable me rakh sakte ho, aage calculation me use kar sakte ho.
- Agar function me `return` nahi hai, to wo chupke se **`None`** return karta hai.

**Arguments dene ke tareeke:**

| Type | Example | Matlab |
|---|---|---|
| Positional | `calculate_gst(1000, 5)` | Order se match hote hain |
| Keyword | `calculate_gst(rate=5, amount=1000)` | Naam se match, order matter nahi |
| Default parameter | `def f(amount, rate=18)` | Value na do to 18 maan lo |

Rules:
- Default wale parameters **hamesha end me**: `def f(a, b=1, c)` → `SyntaxError`.
- Call me positional pehle, keyword baad me: `greet(greeting="Hi", "Riya")` → `SyntaxError: positional argument follows keyword argument`.
- **Multiple return:** `return low, high` asal me ek tuple return karta hai, jise unpack kar lo: `low, high = get_min_max(nums)`.

### 💻 Code karo

`projects/ch04/functions_basics.py`:

```python
# 🍳 Function define karo (recipe likho)
def greet(name):
    print(f"Namaste {name}! 🙏")

greet("Riya")       # call karo (recipe banao)
greet("Arjun")

# return: kaam karke result wapas do
def calculate_gst(amount, rate=18):
    """amount pe GST nikal ke return karta hai."""
    return amount * rate / 100

tax = calculate_gst(1000)            # rate default 18
print(tax)
print(calculate_gst(1000, 5))        # positional
print(calculate_gst(rate=12, amount=500))   # keyword args: order matter nahi

def get_min_max(numbers):
    return min(numbers), max(numbers)    # tuple return

low, high = get_min_max([4, 9, 1, 7])
print(low, high)

def say_hi():
    print("hi")
result = say_hi()       # function ne print kiya, return kuch nahi kiya
print(result)
```

**Output:**
```
Namaste Riya! 🙏
Namaste Arjun! 🙏
180.0
50.0
60.0
1 9
hi
None
```

Ek aur, jahan `return` decision ke saath:

```python
def bmi(weight_kg, height_m):
    value = weight_kg / height_m ** 2
    if value < 18.5:
        category = "Underweight"
    elif value < 25:
        category = "Normal ✅"
    else:
        category = "Overweight"
    return round(value, 1), category

print(bmi(60, 1.70))
```

**Output:**
```
(20.8, 'Normal ✅')
```

### 🐛 Bug dhundho

```python
def add(a, b):
    print(a + b)

total = add(2, 3) * 10
```

`5` print hoga, phir `TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'`. 😵 `add` ne print kiya, **return nahi**, to `add(2, 3)` = `None`. **Fix:** `return a + b`.

### 🧪 Khud karo (Mission)

- [ ] `is_even(n)` function banao jo `True`/`False` **return** kare. 1-10 pe loop chala ke test karo
- [ ] `area_circle(radius)` aur `area_rectangle(l, w=None)` banao: `w` na diya ho to square maan lo (`l * l`)
- [ ] Chapter 2 ka grade calculator `get_grade(marks)` function me badlo jo grade **return** kare. Report card ke 4 students pe chalao
- [ ] 🌶️ `stats(numbers)` banao jo ek saath `(total, average, max, min)` return kare. Khaali list aaye to kya karoge? (Hint: pehle check, `return 0, 0, None, None`)

> 💡 **Pro tip:** Ek function = ek kaam. Agar function ka naam batate waqt "aur" bolna pade (`read_and_clean_and_save`), to use 3 functions me todo. Code review me ye sabse pehle dekha jaata hai.

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH04 1 "def, parameters, return, default args"` 🔥

---

## 📅 Day 2: *args, **kwargs, Scope, Lambda, Docstrings, Type Hints 🧠

### 📖 Samjho

**1. `*args`: "jitne chahe utne" positional arguments**

Kabhi pata nahi hota kitne arguments aayenge (bill me 2 items ya 20?). `*args` saare extra positional arguments ek **tuple** me pakad leta hai. Naam `args` convention hai, asli jaadu `*` me hai.

**2. `**kwargs`: "jitne chahe utne" keyword arguments**

`**kwargs` saare extra `naam=value` arguments ek **dict** me pakadta hai. Frameworks me bahut dikhega: LLM libraries me `**kwargs` se extra settings aage pass hoti hain.

Order hamesha: `def f(normal, default=1, *args, **kwargs)`.

Ulta bhi hota hai, **call karte waqt unpacking**: `area(*[3, 4])` = `area(3, 4)`, aur `area(**{"l": 5, "w": 2})` = `area(l=5, w=2)`.

**3. Scope: variable kahan tak "zinda" hai**

Ghar ka analogy: 🏠
- **Local variable** = tumhare kamre me rakha saaman. Function ke andar bana, sirf andar dikhta hai, function khatam to gayab.
- **Global variable** = drawing room ka TV. File ke top level pe bana, sab padh sakte hain.

Function ke andar global variable ko **padh** sakte ho, lekin **badalne** (`count += 1`) ki koshish karoge to Python use naya local samajh leta hai aur `UnboundLocalError` deta hai. `global count` likh ke badal sakte ho, lekin **ye bad practice hai**: code samajhna aur test karna mushkil ho jaata hai. Behtar: value parameter me do, naya result `return` karo.

Python naam is order me dhundta hai: **L**ocal → **E**nclosing (bahar wala function) → **G**lobal → **B**uilt-in. Ise **LEGB rule** kehte hain.

**4. `lambda`: ek line ka, bina naam ka function**

```python
square = lambda x: x * x      # def square(x): return x * x
```

Sirf ek expression ho sakta hai (no `if` block, no loops). Mainly `sorted(key=...)`, `max(key=...)`, `filter`, `map` me chhote kaam ke liye. Bada logic hai to `def` likho.

**5. Docstring: function ka "user manual"**

Function ke andar pehli line me triple-quoted string `"""..."""`. Batao: kya karta hai, arguments, return. `help(function)` aur VS Code hover me yahi dikhta hai.

**6. Type hints: "kis type ki value aayegi" ka label**

```python
def discount(price: float, percent: float = 10) -> float:
```

`: float` = parameter ka expected type, `-> float` = return type. ⚠️ Python inhe **enforce nahi karta** (galat type doge to bhi chalega), lekin VS Code (Pylance), `mypy` jaise tools inse bugs pakadte hain, aur code padhna aasan hota hai. FastAPI aur Pydantic (Level 1 Chapter 11, Level 2) type hints se hi validation karte hain! Modern Python me collections ke hints: `list[str]`, `dict[str, int]`, aur "ya to ye ya None" ke liye `str | None`.

### 💻 Code karo

```python
# *args: jitne chahe utne positional arguments (tuple ban jaate hain)
def total_bill(*prices):
    print("prices:", prices)
    return sum(prices)

print(total_bill(15, 20))
print(total_bill(15, 20, 25, 40))

# **kwargs: jitne chahe utne keyword arguments (dict ban jaate hain)
def make_profile(name, **details):
    print(name, details)

make_profile("Riya", city="Pune", age=21, skill="Python")

# Unpacking while calling
nums = [3, 4]
def area(l, w):
    return l * w
print(area(*nums))
info = {"l": 5, "w": 2}
print(area(**info))
```

**Output:**
```
prices: (15, 20)
35
prices: (15, 20, 25, 40)
100
Riya {'city': 'Pune', 'age': 21, 'skill': 'Python'}
12
10
```

Scope ka khel:

```python
# 🌍 Scope
city = "Delhi"          # global

def show():
    city = "Mumbai"     # local: sirf function ke andar
    print("andar:", city)

show()
print("bahar:", city)

counter = 0
def increment():
    global counter      # global ko badalna hai (kam use karo!)
    counter += 1

increment(); increment()
print("counter:", counter)

# Behtar tareeka: value lo, naya return karo
def add_one(n):
    return n + 1
counter = add_one(counter)
print("counter:", counter)
```

**Output:**
```
andar: Mumbai
bahar: Delhi
counter: 2
counter: 3
```

Lambda, docstring aur type hints:

```python
# ⚡ lambda: chhota, bina naam ka function
square = lambda x: x * x
print(square(5))

players = [("Rohit", 45), ("Virat", 82), ("Gill", 33)]
print(sorted(players, key=lambda p: p[1], reverse=True))   # runs se sort

prices = [120, 450, 80, 999]
print(list(filter(lambda p: p < 500, prices)))   # sirf sasti cheezein
print(list(map(lambda p: p * 1.18, [100, 200]))) # sab pe 18% GST

# 📝 Docstring + type hints
def discount(price: float, percent: float = 10) -> float:
    """Price pe percent discount laga ke final price return karta hai.

    Args:
        price: original price (rupees)
        percent: discount % (default 10)

    Returns:
        discount ke baad ki price
    """
    return price * (1 - percent / 100)

print(discount(500))
help(discount)
```

**Output:**
```
25
[('Virat', 82), ('Rohit', 45), ('Gill', 33)]
[120, 450, 80]
[118.0, 236.0]
450.0
Help on function discount in module __main__:

discount(price: float, percent: float = 10) -> float
    Price pe percent discount laga ke final price return karta hai.

    Args:
        price: original price (rupees)
        percent: discount % (default 10)

    Returns:
        discount ke baad ki price
```

> 🤓 `filter`/`map` ki jagah comprehensions zyada Pythonic maani jaati hain: `[p for p in prices if p < 500]`. Dono padhna aana chahiye, interview me dono dikhte hain.

### 🐛 Bug dhundho: Mutable default ka bhoot 👻

```python
def add_item(item, cart=[]):
    cart.append(item)
    return cart

print(add_item("chai"))     # ['chai']
print(add_item("samosa"))   # ['chai', 'samosa']  😱 chai kahan se aaya?
```

Default value `[]` function **define** hote waqt **ek hi baar** banti hai, aur har call me wahi list reuse hoti hai! **Fix:** default `None` rakho aur andar nayi list banao:

```python
def add_item(item, cart=None):
    if cart is None:
        cart = []
    cart.append(item)
    return cart
```

Ye Python ka **famous interview question** hai. 🎯

### 🧪 Khud karo (Mission)

- [ ] `average(*numbers)` banao jo kitne bhi numbers ka average de (0 numbers pe `0` return kare)
- [ ] `build_prompt(task, **options)` banao jo `"Task: summarize | tone=funny | language=hindi"` jaisa string bana ke return kare (LLM prompts aise hi bante hain! 🤖)
- [ ] Students ki list of dicts ko `sorted(..., key=lambda s: s["marks"])` se sort karo, phir `max(..., key=lambda ...)` se topper
- [ ] 🌶️ Apne Day 1 ke saare functions me **docstring + type hints** lagao, aur `help()` se check karo. Phir ek function ko galat type do (`is_even("4")`) aur dekho VS Code kya warning deta hai

> 💡 **Pro tip:** Global variables sirf **constants** ke liye theek hain (`GST_RATE = 18`, CAPITAL naam). Badalne wala data hamesha parameters aur return se pass karo. Isse functions **testable** bante hain (Chapter 7 me `pytest`).

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH04 2 "args kwargs, scope, lambda, docstrings, type hints"` 🔥

---

## 📅 Day 3: Modules: apni almari banao 🗄️

### 📖 Samjho

**Module** = koi bhi `.py` file. Bas! Usme likhe functions, variables doosri file me `import` karke use kar sakte ho.

**Package** = modules ka folder (Chapter 7 me `src/` structure ke saath). **Library** = bahut saare packages ka set jo `pip install` se aata hai (jaise `requests`, `numpy`).

**Import ke 3 tareeke:**

| Style | Example | Use |
|---|---|---|
| Poora module | `import math` → `math.sqrt(16)` | Sabse saaf: pata rehta hai cheez kahan se aayi ✅ |
| Specific cheez | `from math import sqrt` → `sqrt(16)` | Kuch hi cheezein chahiye |
| Alias (chhota naam) | `import numpy as np` | Lambe naam, ya community convention (`np`, `pd`) |
| ❌ Sab kuch | `from math import *` | Mat karo: naam clash, pata nahi kya aaya |

**Import kaise kaam karta hai?** Pehli baar `import bill_utils` hone pe Python poori file **upar se neeche chala deta hai** aur result yaad (cache) rakhta hai. Doosri baar import karne pe dobara nahi chalata.

Python module kahan dhundta hai? Pehle **script wale folder** me, phir standard library me, phir installed packages me. ⚠️ Isliye apni file ka naam kabhi `random.py`, `math.py`, `json.py` mat rakhna, warna Python tumhari file import kar lega asli module ki jagah! 😱

**`if __name__ == "__main__":` ka raaz** 🕵️

Har module ke paas ek special variable `__name__` hota hai:
- File **seedhe chalayi** (`python bill_utils.py`) → `__name__ == "__main__"`
- File **import** hui → `__name__ == "bill_utils"` (file ka naam)

To `if __name__ == "__main__":` ke andar ka code **sirf seedhe chalane pe** chalta hai, import pe nahi. Use: testing/demo code ya program ka entry point. Ye har professional Python file me dikhega.

### 💻 Code karo

Ek folder `projects/ch04/billing/` banao, usme 2 files:

`bill_utils.py`:
```python
"""bill_utils: chai tapri ke billing helpers."""

GST_RATE = 5


def add_gst(amount: float, rate: float = GST_RATE) -> float:
    """Amount me GST jod ke return karta hai."""
    return round(amount * (1 + rate / 100), 2)


def format_rupees(amount: float) -> str:
    """1234.5 -> '₹1,234.50'"""
    return f"₹{amount:,.2f}"


print("bill_utils load hua, __name__ =", __name__)

if __name__ == "__main__":
    # Ye sirf tab chalega jab file seedhe run ho: python bill_utils.py
    print("Self-test:", format_rupees(add_gst(1000)))
```

`main.py`:
```python
import bill_utils                         # poora module
from bill_utils import format_rupees      # sirf ek cheez
import bill_utils as bu                   # chhota naam (alias)

total = bill_utils.add_gst(200)
print(format_rupees(total))
print(bu.GST_RATE)
```

Dono chalao (folder ke andar se):

```bash
cd projects/ch04/billing
python bill_utils.py
python main.py
```

**Output:**
```
bill_utils load hua, __name__ = __main__
Self-test: ₹1,050.00

bill_utils load hua, __name__ = bill_utils
₹210.00
5
```

Dekha? 👀
1. Seedhe chalane pe `__name__` = `__main__` aur self-test chala.
2. Import pe `__name__` = `bill_utils`, self-test **nahi** chala.
3. Teen baar import kiya, lekin "load hua" **sirf ek baar** print hua (module cache).

> 🧹 Ab `print("bill_utils load hua...")` wali line hata do. Module import hote hi kuch print karna achhi practice nahi hai, ye sirf samajhne ke liye tha. Aur `__pycache__/` folder dikhe to ghabrana mat: Python ne fast loading ke liye compiled bytecode save kiya hai (ise `.gitignore` me daalte hain).

### 🧪 Khud karo (Mission)

- [ ] `geometry.py` module banao (`area_circle`, `area_rectangle`, `PI = 3.14159`) aur `app.py` se teeno import styles me use karo
- [ ] `geometry.py` me `if __name__ == "__main__":` ke andar 2-3 `print` tests daalo. Dono files chala ke confirm karo ki test sirf seedhe run pe chalte hain
- [ ] `import math` ke baad `print(dir(math))` chala ke dekho module me kya-kya hai, aur `help(math.ceil)` padho
- [ ] 🌶️ Jaan-boojh ke ek file `random.py` banao jisme sirf `print("main nakli random hoon 😈")` ho. Same folder me doosri file me `import random; print(random.randint(1, 6))` chalao. Error padho, samjho, phir `random.py` delete karo (aur `__pycache__` bhi)

> 💡 **Pro tip:** Imports hamesha file ke **sabse upar** likho, is order me: (1) standard library, (2) third-party (`pip` wale), (3) apne modules. Beech me ek khaali line. Chapter 7 ka `ruff` tool ye order khud theek kar deta hai. 🧰

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH04 3 "modules, import styles, __name__ main"` 🔥

---

## 📅 Day 4: Standard Library Tour: random, math, datetime 🧳

### 📖 Samjho

Python **"batteries included"** language hai: install karte hi 200+ modules ki toolbox milti hai, jise **standard library** kehte hain. `pip install` ki zaroorat nahi. Aaj 3 sabse kaam ke dekhte hain.

**🎲 `random`: andaaze wale kaam**

| Function | Kaam |
|---|---|
| `random.randint(a, b)` | `a` se `b` tak integer (**dono shamil**) |
| `random.choice(seq)` | List me se ek random item |
| `random.shuffle(lst)` | List ko in-place mix karo (return `None`) |
| `random.sample(seq, k)` | `k` **unique** items (lottery) |
| `random.random()` | 0.0 se 1.0 ke beech float |
| `random.seed(42)` | "Random" ko repeatable banao |

**Seed kya hai?** Computer ka random asal me "pseudo-random" hota hai: ek formula jo ek starting number (seed) se sequence banata hai. Same seed = same sequence. ML me `seed` fix karte hain taaki experiment dobara chalao to same result aaye (**reproducibility**). Level 2 me har jagah dikhega: `random_state=42`.

⚠️ Passwords/OTP ke liye `random` **mat** use karo, wo predictable hai. Security ke liye `secrets` module hai (`secrets.token_hex(16)`).

**📐 `math`: calculator ke saare buttons**

`sqrt`, `ceil` (upar round: 4.1 → 5), `floor` (neeche: 4.9 → 4), `pi`, `e`, `factorial`, `exp` (eˣ), `log`, `dist` (do points ki doori). `exp` aur `log` AI me bahut aate hain: **softmax** (Level 2) me `exp` se probabilities banti hain, aur **loss** me `log`. 🧠

**📅 `datetime`: date aur time**

| Cheez | Kya hai | Example |
|---|---|---|
| `date` | Sirf date | `date(2026, 12, 14)`, `date.today()` |
| `datetime` | Date + time | `datetime.now()` |
| `timedelta` | Do dates ka fark / duration | `timedelta(days=30)` |
| `strftime` | Date → text (**f**ormat) | `d.strftime("%d-%m-%Y")` |
| `strptime` | Text → date (**p**arse) | `datetime.strptime("25/12/2026", "%d/%m/%Y")` |

Format codes: `%d` din, `%m` mahina (number), `%B` mahine ka naam, `%Y` saal, `%H:%M` ghanta:minute, `%A` din ka naam. Date minus date = `timedelta`, uska `.days` = din.

### 💻 Code karo

```python
import random

random.seed(42)                     # same seed = har baar same "random" result (testing ke liye)
print(random.randint(1, 6))         # dice 🎲
print(random.choice(["chai", "coffee", "lassi"]))
team = ["Rohit", "Virat", "Gill", "Pant", "Bumrah"]
random.shuffle(team)                # in-place shuffle
print(team)
print(random.sample(range(1, 50), 6))   # 6 unique numbers (lottery)
print(round(random.random(), 3))    # 0.0 se 1.0 ke beech float
```

**Output (Python 3.13 pe, seed 42 ke saath):**
```
6
chai
['Virat', 'Pant', 'Bumrah', 'Gill', 'Rohit']
[9, 48, 7, 44, 35, 6]
0.59
```

Seed hata ke 2-3 baar chalao: har baar alag result. Seed wapas lagao: har baar wahi. 🪄

```python
import math

print(math.sqrt(144))          # 12.0
print(math.ceil(4.1), math.floor(4.9))
print(round(math.pi, 4))
print(math.factorial(5))       # 5*4*3*2*1
print(math.exp(1))             # e^1
print(math.log(math.e))        # natural log
print(math.dist((0, 0), (3, 4)))  # 2 points ki doori (Pythagoras!)

# 🍕 Pizza party: 23 log, 1 pizza = 4 log
print("Pizza chahiye:", math.ceil(23 / 4))
```

**Output:**
```
12.0
5 4
3.1416
120
2.718281828459045
1.0
5.0
Pizza chahiye: 6
```

```python
from datetime import date, datetime, timedelta

today = date(2026, 12, 14)            # fixed date taaki output same aaye; asli me date.today()
print(today, today.year, today.month, today.day)
print(today.strftime("%d-%m-%Y"))     # Indian format
print(today.strftime("%A, %d %B %Y"))

exam = date(2027, 3, 1)
print("Exam me din bache:", (exam - today).days)
print("30 din baad:", today + timedelta(days=30))

dt = datetime.strptime("25/12/2026 18:30", "%d/%m/%Y %H:%M")   # text -> datetime
print(dt, "|", dt.isoformat())

birthday = date(2010, 8, 15)
# birthday is saal abhi aaya nahi to 1 kam (True = 1, False = 0)
age = today.year - birthday.year - ((today.month, today.day) < (birthday.month, birthday.day))
print("Age:", age)
```

**Output:**
```
2026-12-14 2026 12 14
14-12-2026
Monday, 14 December 2026
Exam me din bache: 77
30 din baad: 2027-01-13
2026-12-25 18:30:00 | 2026-12-25T18:30:00
Age: 16
```

`isoformat()` wala `2026-12-25T18:30:00` format **ISO 8601** hai: APIs aur JSON me dates isi format me bhejte hain. Yaad rakhna! 📌

### 🧪 Khud karo (Mission)

- [ ] **OTP-style generator (sirf practice):** `random` se 6-digit number banao. Phir `secrets.randbelow(10**6)` wala version likho aur comment me likho ki asli app me kaunsa use karoge aur kyun
- [ ] **Team picker:** 10 doston ki list ko shuffle karke 2 cricket teams me baanto (slicing!)
- [ ] **Countdown:** apne agle birthday tak kitne din bache, `datetime` se exact nikalo (Chapter 1 ka bonus ab sahi tareeke se! 🎂)
- [ ] 🌶️ **EMI calculator** function (`math` ke saath): `EMI = P * r * (1+r)**n / ((1+r)**n - 1)` jahan `r` = monthly rate (saalana% / 12 / 100), `n` = months. ₹5,00,000, 9% saalana, 60 mahine ka EMI nikalo (lagbhag ₹10,379)

> 💡 **Fun fact:** Python docs me standard library ki poori list hai: `json`, `csv`, `pathlib`, `sqlite3`, `logging`, `argparse`... Agle chapters me inme se kaafi use karoge. Koi bhi naya kaam karne se pehle socho: "kya standard library me ye pehle se hai?" 🔋

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH04 4 "random, math, datetime stdlib tour"` 🔥

---

## 📝 Complete Revision Notes

> Poora chapter ek jagah. Revision ke liye bas ye padho. 📖

### 1. Function basics
- **Function:** naam wala reusable code block. `def naam(params):` + indented body. **Call** karne pe hi chalta hai.
- **Parameter** = definition ka placeholder; **argument** = call me di gayi value.
- **`return`** value wapas deta hai aur function turant khatam. Return nahi → `None`.
- `print` sirf dikhata hai, `return` value deta hai.
- Multiple return = tuple: `return a, b` → `x, y = f()`.
- **DRY:** ek logic ek jagah.

### 2. Arguments
- Positional (order se), keyword (`naam=value`, order free), default (`def f(a, b=10)`).
- Default params end me; call me positional pehle, keyword baad me.
- `*args` → extra positional ek **tuple** me. `**kwargs` → extra keyword ek **dict** me.
- Order: `def f(a, b=1, *args, **kwargs)`.
- Call-time unpacking: `f(*list)`, `f(**dict)`.
- **Mutable default bug:** `def f(x=[])` ki list har call me shared. Use `x=None` + andar `if x is None: x = []`.

### 3. Scope
- Local (function ke andar) vs global (file level). **LEGB:** Local → Enclosing → Global → Built-in.
- Andar global padh sakte ho; badalne ke liye `global x` chahiye (avoid karo). Behtar: parameter + return.
- Andar assignment karte hi naam local ban jaata hai → `UnboundLocalError` agar pehle padha.

### 4. lambda, docstring, type hints
- `lambda args: expression` → chhota anonymous function; mainly `key=`, `filter`, `map`.
- **Docstring:** function ki pehli line `"""..."""`; `help(f)` me dikhti hai.
- **Type hints:** `def f(x: int, names: list[str]) -> dict[str, int]:`. Python enforce nahi karta; tools (VS Code, mypy) aur frameworks (FastAPI, Pydantic) use karte hain. Optional: `str | None`.

### 5. Modules
- Module = `.py` file. Package = modules ka folder. Library = `pip` se aane wala package set.
- `import m`, `from m import x`, `import m as alias`. `from m import *` avoid.
- Import pe file ek baar chalti hai aur cache hoti hai.
- Search order: script ka folder → stdlib → installed packages. Apni file ka naam stdlib jaisa mat rakho.
- `if __name__ == "__main__":` → code sirf seedhe run pe chale, import pe nahi.
- Imports file ke top pe: stdlib → third-party → apne.

### 6. Standard library
- **random:** `randint(a, b)` (dono shamil), `choice`, `shuffle` (in-place), `sample`, `random()`, `seed`. Security ke liye `secrets`.
- **math:** `sqrt`, `ceil`, `floor`, `pi`, `e`, `exp`, `log`, `factorial`, `dist`.
- **datetime:** `date`, `datetime`, `timedelta`; `strftime` (date → text), `strptime` (text → date); `isoformat()` = API wala standard format.

### 📋 Cheat-sheet

| Kaam | Syntax |
|---|---|
| Function | `def f(a, b=2) -> int: return a + b` |
| Kitne bhi args | `def f(*args, **kwargs):` |
| Lambda sort | `sorted(xs, key=lambda x: x["marks"], reverse=True)` |
| Docstring | `"""Ek line summary."""` |
| Import | `import math` / `from math import sqrt` / `import numpy as np` |
| Entry point | `if __name__ == "__main__": main()` |
| Dice | `random.randint(1, 6)` |
| Upar round | `math.ceil(23 / 4)` → 6 |
| Aaj | `date.today()`, `datetime.now()` |
| Din ka fark | `(d2 - d1).days` |
| Date format | `d.strftime("%d-%m-%Y")` |
| Text → date | `datetime.strptime(s, "%d/%m/%Y")` |

### ⚠️ Common galtiyan
1. `return` ki jagah `print` → caller ko `None` milta hai.
2. Function define kiya, call karna bhool gaye (ya `f` likha, `f()` nahi).
3. `def f(items=[])` mutable default.
4. Function ke andar global badalna bina `global` ke → `UnboundLocalError`.
5. Default param ke baad non-default param.
6. Apni file ka naam `random.py` / `json.py` rakhna.
7. `from module import *` se naam clash.
8. `random.shuffle(x)` ka result variable me rakhna (`None` milega).
9. `strftime` aur `strptime` ulta use karna (f = format to text, p = parse from text).

### 🔑 Yaad rakhne wali 5 baatein
1. Function = ek kaam, achha naam, docstring, aur **return** (print nahi).
2. `*args` = tuple, `**kwargs` = dict.
3. Globals sirf constants ke liye; data parameters/return se bhejo.
4. Har file ke end me `if __name__ == "__main__":` pattern.
5. Kuch bhi likhne se pehle socho: standard library me pehle se hai kya? 🔋

---

## 🧠 Quiz Time

**Q1.** Output kya hoga?
```python
def f(x, y=2):
    return x ** y
print(f(3), f(2, 3), f(y=1, x=5))
```
<details><summary>Answer dekho 👀</summary>

`9 8 5`. 3², 2³, 5¹.
</details>

**Q2.** Jis function me `return` nahi hai, wo kya return karta hai?
<details><summary>Answer dekho 👀</summary>

`None`.
</details>

**Q3.** Output kya hoga?
```python
def show(*args, **kwargs):
    print(len(args), list(kwargs))
show(1, 2, 3, a=4, b=5)
```
<details><summary>Answer dekho 👀</summary>

`3 ['a', 'b']`. Positional tuple me (3 items), keyword dict me (keys a, b).
</details>

**Q4.** 🐛 Bug dhundho:
```python
total = 0
def add(n):
    total += n
add(5)
```
<details><summary>Answer dekho 👀</summary>

`UnboundLocalError`. Andar `total += n` assignment hai, to Python `total` ko local maanta hai jo abhi bana hi nahi. Fix: `def add(total, n): return total + n` aur `total = add(total, 5)` (ya `global total`, lekin avoid karo).
</details>

**Q5.** `if __name__ == "__main__":` kyun likhte hain?
<details><summary>Answer dekho 👀</summary>

Taaki wo code sirf tab chale jab file seedhe run ho, aur jab koi doosri file use import kare tab na chale.
</details>

**Q6.** `sorted(["bb", "a", "ccc"], key=lambda s: -len(s))` ka output?
<details><summary>Answer dekho 👀</summary>

`['ccc', 'bb', 'a']`. Negative lambai se sort = lambi string pehle.
</details>

**Q7.** Type hints `def f(x: int) -> int:` ke saath `f("hi")` call kiya. Kya Python error dega?
<details><summary>Answer dekho 👀</summary>

Type hint ki wajah se nahi. Python hints enforce nahi karta. Error tabhi aayega jab andar ka code string ke saath fail ho. VS Code / mypy warning zaroor denge.
</details>

**Q8.** `random.randint(1, 10)` me 10 aa sakta hai?
<details><summary>Answer dekho 👀</summary>

Haan, `randint` me dono end shamil hain (`range` ke ulta!).
</details>

---

## 👾 Boss Fight: 🎤 Python KBC: Quiz Game (3 modules me)

**Mission:** Ek multiple-choice quiz game banao jo **teen files** me bata ho: data alag, game logic alag, aur entry point alag. Ye **separation of concerns** hai, jo har professional project ka base hai. 🏗️

**Structure:**
```
projects/ch04/quiz_game/
├── questions.py     # QUESTIONS data + get_questions(count)
├── quiz_engine.py   # ask_question(), get_title(), show_result()
└── main.py          # play() + if __name__ == "__main__"
```

**Steps:**
1. `questions.py`: `QUESTIONS` = list of dicts (`q`, `options` list, `answer` 1-4). Kam se kam 8 sawal (pichle chapters se!). `get_questions(count, shuffle=True)` jo copy ko shuffle karke `count` sawal de.
2. `quiz_engine.py`: `ask_question(number, item) -> bool` (options `enumerate` se print, invalid input pe dobara poochho), `get_title(score, total) -> str`, `show_result(score, total)`.
3. `main.py`: `from questions import get_questions`, `from quiz_engine import ...`, ek `play()` function, aur `if __name__ == "__main__": play()`.
4. Har function me docstring + type hints.
5. `questions.py` ko seedhe chalao to sirf "Total N sawal loaded ✅" print ho (self-test).

**Example run:**
```
🎤 Python KBC me swagat hai!

Q1. Kaunsa keyword function se value wapas bhejta hai?
   1) print
   2) yield
   3) return
   4) break
Tumhara jawab (1-4): 3
✅ Sahi jawab!

Q2. Python ka naam kis cheez pe rakha gaya?
   1) Saanp
   2) Comedy show
   3) Ek scientist
   4) Ek ghoda
Tumhara jawab (1-4): x
⚠️ 1 se 4 ke beech number daalo
Tumhara jawab (1-4): 2
✅ Sahi jawab!

Q3. input() hamesha kis type ki value deta hai?
   1) int
   2) str
   3) float
   4) bool
Tumhara jawab (1-4): 1
❌ Galat. Sahi jawab: str

==============================
Score: 2/3  (20 points)
Title: 🔥 Rising Star
==============================
```

<details><summary>😰 Atak gaye? Reference solution dekho (pehle khud try karna!)</summary>

`questions.py`:
```python
"""questions.py: quiz ka data aur data se jude helpers."""
import random

QUESTIONS = [
    {"q": "Python ka naam kis cheez pe rakha gaya?",
     "options": ["Saanp", "Comedy show", "Ek scientist", "Ek ghoda"], "answer": 2},
    {"q": "list(range(2, 8, 3)) kya dega?",
     "options": ["[2, 5]", "[2, 5, 8]", "[3, 6]", "[2, 4, 6]"], "answer": 1},
    {"q": "Khaali set kaise banate hain?",
     "options": ["{}", "[]", "set()", "()"], "answer": 3},
    {"q": "input() hamesha kis type ki value deta hai?",
     "options": ["int", "str", "float", "bool"], "answer": 2},
    {"q": "Kaunsa keyword function se value wapas bhejta hai?",
     "options": ["print", "yield", "return", "break"], "answer": 3},
]


def get_questions(count: int, shuffle: bool = True) -> list[dict]:
    """`count` sawal return karta hai (shuffle optional)."""
    pool = QUESTIONS.copy()          # original list ko mat chhedo
    if shuffle:
        random.shuffle(pool)
    return pool[:count]


if __name__ == "__main__":
    print(f"Total {len(QUESTIONS)} sawal loaded ✅")
```

`quiz_engine.py`:
```python
"""quiz_engine.py: game ka logic, data se alag."""

POINTS_PER_CORRECT = 10


def ask_question(number: int, item: dict) -> bool:
    """Ek sawal poochta hai, user ka jawab check karke True/False return karta hai."""
    print(f"\nQ{number}. {item['q']}")
    for i, option in enumerate(item["options"], start=1):
        print(f"   {i}) {option}")
    while True:
        choice = input("Tumhara jawab (1-4): ").strip()
        if choice in ("1", "2", "3", "4"):
            break
        print("⚠️ 1 se 4 ke beech number daalo")
    if int(choice) == item["answer"]:
        print("✅ Sahi jawab!")
        return True
    correct = item["options"][item["answer"] - 1]
    print(f"❌ Galat. Sahi jawab: {correct}")
    return False


def get_title(score: int, total: int) -> str:
    """Percentage ke hisaab se title."""
    percent = score / total * 100 if total else 0
    if percent == 100:
        return "🏆 Python Guru"
    if percent >= 60:
        return "🔥 Rising Star"
    return "🌱 Seekhte raho"


def show_result(score: int, total: int) -> None:
    """Final scorecard print karta hai."""
    print("\n" + "=" * 30)
    print(f"Score: {score}/{total}  ({score * POINTS_PER_CORRECT} points)")
    print("Title:", get_title(score, total))
    print("=" * 30)
```

`main.py`:
```python
"""main.py: sab jodne wala entry point."""
from questions import get_questions
from quiz_engine import ask_question, show_result

NUM_QUESTIONS = 3


def play() -> None:
    print("🎤 Python KBC me swagat hai!")
    questions = get_questions(NUM_QUESTIONS)
    score = 0
    for number, item in enumerate(questions, start=1):
        if ask_question(number, item):
            score += 1
    show_result(score, len(questions))


if __name__ == "__main__":
    play()
```

Chalao: `cd projects/ch04/quiz_game && python main.py`
</details>

**Done ki pehchaan (acceptance criteria):**
- [ ] 3 alag files, aur `main.py` hi entry point hai
- [ ] Har function me docstring + type hints, koi global variable badla nahi gaya
- [ ] Invalid input (`x`, `7`, khaali) pe crash nahi
- [ ] Har baar sawalon ka order alag (shuffle), aur original `QUESTIONS` list badalti nahi
- [ ] `python questions.py` sirf self-test chalata hai; `python main.py` poora game

**🌶️ Bonus:**
- **Lifelines:** "50-50" (do galat options hatao, `random.sample` se) aur "skip", har ek ek baar 🎯
- **Timer:** `datetime.now()` se har sawal ka time naapo, 15 second se zyada lage to 0 points
- **Category-wise:** sawalon me `"category"` key daalo, user category chune, `get_questions` filter kare (comprehension)

> Project commit karo: `git add . && git commit -m "Boss fight: modular quiz game" && git push`

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Parameter vs argument? | Parameter function definition ka naam hai; argument call ke waqt di gayi asli value. |
| `*args` aur `**kwargs` kya hain? | Variable number of positional (tuple) aur keyword (dict) arguments. Wrappers/decorators aur frameworks me config aage pass karne ke liye. |
| Mutable default argument problem? | Default value definition pe ek baar banti hai; `[]`/`{}` sab calls me share hoti hai. Fix: `None` default + andar nayi list. |
| LEGB rule? | Naam lookup order: Local → Enclosing → Global → Built-in. |
| `lambda` kab use karein? | Chhote one-expression functions jo `key=`, `map`, `filter` jaisi jagah pass karne hon. Complex logic ke liye `def`. |
| `if __name__ == "__main__":` ka purpose? | File ko reusable module bhi aur runnable script bhi banana; import pe main code nahi chalta. |
| Python pass-by-value hai ya reference? | "Pass by object reference" (call by sharing): function ko object ka reference milta hai. Mutable object (list) andar badla to bahar bhi dikhega; naya object assign karna bahar effect nahi karta. |
| Type hints runtime pe check hote hain? | Nahi, by default nahi. Static tools (mypy, IDE) aur libraries (Pydantic, FastAPI) unka use karti hain. |

---

## 🌍 Real Duniya me

- **LLM apps = functions ka jaal:** ek GenAI service me `load_documents()`, `chunk_text()`, `embed()`, `retrieve()`, `build_prompt()`, `call_llm()` jaise chhote functions hote hain. Har ek alag test hota hai. Level 3 ka RAG pipeline bilkul aisa hi dikhega.
- **Tool calling:** Level 3 me AI agents ko tum **Python functions as tools** doge (jaise `get_weather(city: str) -> dict`). LLM ko function ka naam, docstring-jaisa description aur type-jaisa JSON schema dikhta hai. Matlab achhe docstrings + type hints = smart AI agent! 🤖
- **Modules aur packages:** MNC codebases me hazaaron files hoti hain, sab modules/packages me organized. Naya joiner sabse pehle yahi structure samajhta hai.
- **`seed` for reproducibility:** ML teams har experiment me seed fix karti hain taaki results audit aur compare ho sakein.

---

## 📚 Free Resources

- **Official Python Tutorial, Section 4.7+ "Defining Functions":** https://docs.python.org/3/tutorial/controlflow.html#defining-functions
- **Official Python Tutorial, Section 6 "Modules":** https://docs.python.org/3/tutorial/modules.html
- **Python Standard Library docs** (random, math, datetime): https://docs.python.org/3/library/
- **CS50P (Harvard), Lecture 4: Libraries:** https://cs50.harvard.edu/python/
- **Corey Schafer: "Python Tutorial for Beginners: Functions"** aur **"Import Modules and Exploring The Standard Library"** (YouTube pe search karein)

---

## ✅ Chapter Checklist

- [ ] `def`, call, parameters vs arguments
- [ ] `return` vs `print`, multiple return values
- [ ] Positional, keyword, default arguments + rules
- [ ] `*args`, `**kwargs`, call-time unpacking
- [ ] Mutable default bug aur uska fix
- [ ] Local vs global scope, LEGB, `global` kyun avoid
- [ ] `lambda` with `sorted`/`max`/`filter`/`map`
- [ ] Docstrings aur type hints
- [ ] Teeno import styles + module cache + naming trap
- [ ] `if __name__ == "__main__":`
- [ ] `random` (+ seed, + `secrets`), `math`, `datetime` (strftime/strptime/timedelta)
- [ ] Boss Fight (Modular Quiz Game) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🧩 FUNCTION FIXER  UNLOCKED!  🎉
   +180 XP  ·  Chapter L1-CH04 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH04
git add . && git commit -m "Complete L1-CH04: Functions aur Modules" && git push
```

## ⏭️ Agle Chapter me...

Tumhara quiz game band karte hi sab score **gayab**! 😱 Program ki memory ek whiteboard jaisi hai: band kiya, mit gaya. Agle chapter me tum data ko **files** me save karoge (text, CSV, aur **JSON**, internet ki bhasha), strings ka poora jaadu seekhoge, aur errors ko **pakadna** (`try/except`) taaki program kabhi crash na ho. Aur banega tumhara pehla real tool: **CLI Expense Tracker**! 💸

👉 [L1-CH05: Strings Files JSON aur Errors](ch05-strings-files-json-errors.md)

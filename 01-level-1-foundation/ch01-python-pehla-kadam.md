# 🐍 L1-CH01: Python ka Pehla Kadam

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🐣 Hello World Hero · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Python program likh ke chalana jo user se input le, calculation kare, aur sundar output de.
> 📌 **Pehle ye aana chahiye:** [L0-CH00: Setup](../00-start-here/ch00-setup-aur-game-rules.md)

---

## 🎬 Kahani: Computer ek bahut tez lekin bahut "bhola" dost hai

Socho tumhara ek dost hai jo 1 second me 1 crore calculations kar sakta hai. 🤯 Lekin ek problem hai: wo **bilkul literal** hai.

Tum bolo "chai bana do", wo kuch nahi karega. Tumhe bolna padega: "kettle uthao, paani daalo, gas on karo, 2 minute ruko, patti daalo..." Har step, exact order me.

Ye dost hai **computer**, aur jis language me hum ise steps samjhate hain wo hai **Python**. 🐍

Python kyun? Kyunki ye almost English jaisi padhti hai, aur **AI ki duniya ki number 1 language** hai. ChatGPT jaise tools, Netflix ke recommendation, Tesla ki self-driving research, sab me Python hai.

Is chapter me hum is "bhole dost" se pehli baar baat karenge. 👋

---

## 📅 Day 1: Hello World! Pehla program

### 📖 Samjho

**Program** = instructions ki list jo computer upar se neeche, ek-ek line karke chalata hai.

Python me screen pe kuch dikhane ke liye `print()` use karte hain. Bracket ke andar jo bhi likhoge, wo screen pe aa jayega.

Text ko hamesha **quotes** (`" "` ya `' '`) me likhte hain. Isse Python ko pata chalta hai: "ye text hai, command nahi."

**Comment** = `#` ke baad likhi line. Python ise ignore karta hai. Ye insaano ke liye notes hain, jaise copy ke margin me likhe notes. ✍️

### 💻 Code karo

VS Code me `projects/ch01/` folder banao aur usme `hello.py` file banao:

```python
# Ye mera pehla Python program hai 🎉
print("Hello, World!")
print("Mera naam Python hai 🐍")
print("2 + 3 =", 2 + 3)   # comma se text aur number dono print kar sakte ho
```

Terminal me chalao:

```bash
python projects/ch01/hello.py
```

**Output:**
```
Hello, World!
Mera naam Python hai 🐍
2 + 3 = 5
```

🎉 **Mubarak ho! Tum officially programmer ho.** Duniya ke har programmer ne yahi line sabse pehle likhi thi.

### 🐛 Pehla error dekho (darna mana hai!)

Jaan boojh ke galti karo, quote hata do:

```python
print(Hello World)
```

```
SyntaxError: invalid syntax
```

**Error = dushman nahi, dost hai.** Python bata raha hai "bhai, ye line samajh nahi aayi." Error message ki **last line** sabse important hoti hai. Hamesha wahan se padhna shuru karo.

### 🧪 Khud karo (Mission)

- [ ] Apna naam, city aur favourite food 3 alag lines me print karo
- [ ] Ek line me print karo: `10 * 365 =` aur uske aage answer (Python se calculate karwao)
- [ ] 🌶️ `print("*" * 10)` chala ke dekho. Kya hua? Isse ek chhota pyramid banao:
  ```
  *
  **
  ***
  ```

> 💡 **Fun fact:** Python ka naam saanp 🐍 pe nahi, ek British comedy show "Monty Python's Flying Circus" pe rakha gaya tha! 😂

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH01 1 "print aur comments seekhe"` 🔥

---

## 📅 Day 2: Variables aur Data Types (dabbe aur unke labels)

### 📖 Samjho

**Variable** = ek dabba jisme value rakhte ho, aur dabbe pe ek label (naam) chipka dete ho. 📦

```python
age = 16
```

Matlab: "ek dabba banao, uspe label lagao `age`, aur andar 16 rakh do." `=` ka matlab yahan "barabar" nahi, balki **"rakh do"** hai.

Dabbe me alag-alag type ki cheezein aa sakti hain. Inhe **data types** kehte hain:

| Type | Kya hai | Example | Real life |
|---|---|---|---|
| `int` | Poore numbers (integer) | `16`, `-5`, `1000` | Class me students ki ginti |
| `float` | Dashamlav wale numbers | `98.6`, `3.14` | Tumhara percentage 87.5% |
| `str` | Text (string) | `"Rahul"`, `"Pune"` | Naam, address |
| `bool` | Sirf True ya False | `True`, `False` | Light on hai ya off? |

Kisi bhi value ka type jaanne ke liye: `type(value)`

**Variable naming rules:**
- ✅ `student_name`, `total_marks`, `age2`
- ❌ `2age` (number se shuru nahi), `student name` (space nahi), `class` (Python ka reserved word)
- Python me style hai **snake_case**: chhote letters + underscore.

### 💻 Code karo

```python
# Mera report card 📋
name = "Aarav"
age = 16
percentage = 87.5
is_passed = True

print(name, "ki age", age, "hai")
print("Percentage:", percentage)
print("Pass hua?", is_passed)

# Types check karo
print(type(name))        # <class 'str'>
print(type(age))         # <class 'int'>
print(type(percentage))  # <class 'float'>
print(type(is_passed))   # <class 'bool'>

# Dabbe ki value badal sakte ho
age = age + 1
print("Agle saal age:", age)  # 17
```

**Output:**
```
Aarav ki age 16 hai
Percentage: 87.5
Pass hua? True
<class 'str'>
<class 'int'>
<class 'float'>
<class 'bool'>
Agle saal age: 17
```

### 🧪 Khud karo (Mission)

- [ ] Apne favourite cricketer ke 4 variables banao: naam (`str`), runs (`int`), average (`float`), is_captain (`bool`). Sab print karo with `type()`.
- [ ] Ek variable `pocket_money = 500` banao. Usme se 120 ka burger minus karo aur bachi hui amount print karo.
- [ ] 🌶️ Do variables `a = 5`, `b = 10` banao. Unki values **swap** karo (a me 10, b me 5). Hint: Python me `a, b = b, a` ek magic trick hai. ✨

> 💡 **Pro tip:** Variable ka naam aisa rakho ki 6 mahine baad bhi samajh aaye. `x` ki jagah `total_price`. Professional code me ye bahut important hai.

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH01 2 "variables aur data types"` 🔥

---

## 📅 Day 3: Input, Type Conversion aur Operators (computer se baat-cheet)

### 📖 Samjho

**`input()`** = user se kuch poochna. Program ruk ke wait karta hai jab tak user type karke Enter na dabaye.

⚠️ **Sabse important baat:** `input()` hamesha **text (str)** deta hai, chahe user number hi kyun na type kare!

```python
age = input("Age batao: ")   # user ne 16 likha
print(type(age))              # <class 'str'>  😱 number nahi, text hai!
```

Isliye **type conversion** karna padta hai:
- `int("16")` → `16` (text se poora number)
- `float("87.5")` → `87.5`
- `str(16)` → `"16"` (number se text)

**Operators** = maths ke symbols:

| Operator | Kaam | Example | Answer |
|---|---|---|---|
| `+` | Jodna | `7 + 3` | `10` |
| `-` | Ghatana | `7 - 3` | `4` |
| `*` | Guna | `7 * 3` | `21` |
| `/` | Bhaag (hamesha float) | `7 / 2` | `3.5` |
| `//` | Bhaag, sirf poora hissa | `7 // 2` | `3` |
| `%` | Remainder (bacha hua) | `7 % 2` | `1` |
| `**` | Power | `2 ** 3` | `8` |

`%` bahut kaam ka hai: agar `number % 2 == 0` hai to number **even** hai! 🎯

**Comparison operators** (answer hamesha `True`/`False`): `==` (barabar?), `!=` (barabar nahi?), `>`, `<`, `>=`, `<=`

⚠️ `=` matlab "rakh do", `==` matlab "kya barabar hai?" Ye confusion sabko hota hai shuru me.

### 💻 Code karo

```python
# 🎂 Age Calculator
name = input("Tumhara naam kya hai? ")
birth_year = int(input("Kis saal paida hue? "))

current_year = 2026
age = current_year - birth_year
days_alive = age * 365

print("Hello", name, "👋")
print("Tumhari age lagbhag", age, "saal hai")
print("Matlab tum lagbhag", days_alive, "din se is duniya me ho! 🌍")
print("Kya tum 18+ ho?", age >= 18)
```

**Output (example):**
```
Tumhara naam kya hai? Priya
Kis saal paida hue? 2010
Hello Priya 👋
Tumhari age lagbhag 16 saal hai
Matlab tum lagbhag 5840 din se is duniya me ho! 🌍
Kya tum 18+ ho? False
```

### 🐛 Bug dhundho

```python
marks = input("Marks: ")
print(marks + 10)
```

Ye `TypeError: can only concatenate str (not "int") to str` dega. Kyun? Kyunki `marks` text hai aur 10 number. Fix: `marks = int(input("Marks: "))` ✅

### 🧪 Khud karo (Mission)

- [ ] **Rectangle calculator:** user se length aur width lo, area (`l * w`) aur perimeter (`2 * (l + w)`) print karo
- [ ] **Even/Odd checker:** user se number lo aur print karo `number % 2 == 0` ka result
- [ ] **Minutes converter:** user se minutes lo (jaise 135), aur print karo "2 ghante 15 minute". Hint: `//` aur `%` 😉
- [ ] 🌶️ **Temperature converter:** Celsius se Fahrenheit: `F = C * 9/5 + 32`

> 💡 **Fun fact:** `0.1 + 0.2` Python me `0.30000000000000004` deta hai! 🤯 Ye bug nahi, computers decimal numbers ko binary me aise hi store karte hain. Paise ke calculation me isliye dhyan rakhte hain.

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH01 3 "input, operators, type conversion"` 🔥

---

## 📅 Day 4: f-strings aur String ka Jaadu ✨

### 📖 Samjho

Abhi tak hum `print("Hello", name, "tum", age, "ke ho")` likh rahe the. Thoda messy hai na? 😅

**f-string** ek shortcut hai: string ke aage `f` lagao, aur variables ko `{ }` me daal do.

```python
name = "Aarav"
age = 16
print(f"Hello {name}, tum {age} saal ke ho!")
```

`{ }` ke andar calculation bhi kar sakte ho: `f"Agle saal {age + 1}"`

**Number formatting** (paiso ke liye kaam ka):
- `f"{3.14159:.2f}"` → `3.14` (2 decimal tak)
- `f"{1500000:,}"` → `1,500,000` (comma ke saath)

**Kuch string tricks:**

```python
city = "mumbai"
print(city.upper())       # MUMBAI
print(city.title())       # Mumbai
print(len(city))          # 6  (kitne letters)
print(city[0])            # m  (pehla letter, counting 0 se shuru!)
print(city[-1])           # i  (aakhri letter)
print("  hi  ".strip())   # "hi" (aage-peeche ke space hatao)
```

⚠️ Programming me **counting 0 se shuru hoti hai**, 1 se nahi. `city[0]` pehla letter hai. Ye yaad rakhna, poori life kaam aayega. 😄

### 💻 Code karo

```python
# 🧾 Chai Tapri Bill Generator
customer = input("Customer ka naam: ").strip().title()
chai_count = int(input("Kitni chai? "))
samosa_count = int(input("Kitne samose? "))

CHAI_PRICE = 15      # CAPITAL naam = constant, ye value nahi badlegi
SAMOSA_PRICE = 20

total = chai_count * CHAI_PRICE + samosa_count * SAMOSA_PRICE
gst = total * 0.05
grand_total = total + gst

print("=" * 30)
print(f"   ☕ Sharma Ji Ki Tapri ☕")
print("=" * 30)
print(f"Customer : {customer}")
print(f"Chai     : {chai_count} x ₹{CHAI_PRICE} = ₹{chai_count * CHAI_PRICE}")
print(f"Samosa   : {samosa_count} x ₹{SAMOSA_PRICE} = ₹{samosa_count * SAMOSA_PRICE}")
print("-" * 30)
print(f"Subtotal : ₹{total}")
print(f"GST (5%) : ₹{gst:.2f}")
print(f"TOTAL    : ₹{grand_total:.2f}")
print("=" * 30)
print(f"Dhanyavaad {customer}, phir aana! 🙏")
```

**Output (example):**
```
Customer ka naam:   rahul kumar
Kitni chai? 3
Kitne samose? 2
==============================
   ☕ Sharma Ji Ki Tapri ☕
==============================
Customer : Rahul Kumar
Chai     : 3 x ₹15 = ₹45
Samosa   : 2 x ₹20 = ₹40
------------------------------
Subtotal : ₹85
GST (5%) : ₹4.25
TOTAL    : ₹89.25
==============================
Dhanyavaad Rahul Kumar, phir aana! 🙏
```

Dekha? `.strip().title()` ne "  rahul kumar" ko "Rahul Kumar" bana diya. Ye **method chaining** hai. 🔗

### 🧪 Khud karo (Mission)

- [ ] Apna naam input lo aur print karo: total letters, pehla letter, aakhri letter, aur naam UPPERCASE me
- [ ] Upar wale bill me ek aur item add karo (Vada Pav ₹25) 🍔
- [ ] 🌶️ User se ek word lo aur use **ulta** print karo. Hint: `word[::-1]` (ye slicing hai, Chapter 5 me detail me aayega)

> 💡 **Pro tip:** AI/LLM engineering me sabse zyada kaam strings ka hota hai: prompts banana, AI ke answer ko saaf karna. f-strings tumhare sabse kaam ke dost banenge. Level 2 me tum f-string se AI ke liye prompts banaoge! 🤖

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH01 4 "f-strings aur string methods"` 🔥

---

## 📝 Complete Revision Notes

> Exam se pehle ya agle chapter se pehle sirf ye section padho, poora chapter revise ho jayega. 📚

### 1. Program aur Python
- **Program:** Instructions ki list jo computer upar se neeche, line-by-line chalata hai.
- **Python:** Ek simple, English jaisi programming language. AI/ML ki number 1 language.
- **Program chalana:** File `hello.py` me save karo → terminal me `python hello.py`.
- **Comment:** `#` ke baad ka text. Python ise ignore karta hai, ye insaano ke liye notes hain.

### 2. Output: `print()`
- `print("text")` screen pe dikhata hai.
- Comma se kai cheezein ek saath: `print("Age:", 16)` → `Age: 16` (beech me apne aap space aata hai).
- `print("-" * 10)` → `----------` (string ko number se multiply = repeat).

### 3. Variables
- **Variable:** Naam wala dabba jisme value rakhte hain. `age = 16`
- `=` ka matlab **"rakh do" (assignment)**, maths wala "barabar" nahi.
- Value badal sakti hai: `age = age + 1`
- **Naming rules:** letters/numbers/underscore; number se shuru nahi; space nahi; keywords (`class`, `if`, `for`) nahi. Style: `snake_case`.
- **Constant:** Jo value nahi badalni, uska naam CAPITAL me: `GST_RATE = 0.05`
- **Swap trick:** `a, b = b, a`

### 4. Data Types

| Type | Matlab | Example | Convert karne ka function |
|---|---|---|---|
| `int` | Poora number | `16`, `-3` | `int("16")` → `16` |
| `float` | Dashamlav number | `87.5` | `float("87.5")` → `87.5` |
| `str` | Text | `"Pune"` | `str(16)` → `"16"` |
| `bool` | True/False | `True` | `bool(0)` → `False` |

- Type check: `type(x)`

### 5. Input: `input()`
- `input("Sawal: ")` user se text leta hai.
- ⚠️ **Hamesha `str` return karta hai.** Number chahiye to: `int(input(...))` ya `float(input(...))`.

### 6. Operators

| Category | Operators | Yaad rakhne ki baat |
|---|---|---|
| Arithmetic | `+ - * / // % **` | `/` hamesha float; `//` floor division; `%` remainder; `**` power |
| Comparison | `== != > < >= <=` | Answer hamesha `True`/`False` |

- **Even/odd check:** `n % 2 == 0` → even
- **Minutes → ghante:** `ghante = m // 60`, `bache_minute = m % 60`
- `0.1 + 0.2` = `0.30000000000000004` (float ki precision limit, bug nahi)

### 7. Strings
- **Indexing:** counting 0 se. `s[0]` pehla, `s[-1]` aakhri.
- **Length:** `len(s)`
- **Methods:** `.upper()`, `.lower()`, `.title()`, `.strip()` (aage-peeche ke spaces hatao)
- **Method chaining:** `input().strip().title()`
- **Reverse:** `s[::-1]`
- **Immutable:** `s[0] = "X"` error deta hai. Naya string banana padta hai.

### 8. f-strings (sabse kaam ki cheez)
- `f"Hello {name}, age {age}"`: `{ }` ke andar variable ya calculation.
- `f"{x:.2f}"` → 2 decimal places (`3.14`)
- `f"{n:,}"` → comma formatting (`1,500,000`)
- `f"{n:,.2f}"` → dono ek saath (`1,500,000.00`)

### 9. Errors padhna
- Error message ki **last line** sabse pehle padho: error ka type + reason.
- `SyntaxError`: grammar galat (quote/bracket missing).
- `TypeError`: galat type ke saath kaam, jaise `"5" + 10`.
- `NameError`: variable bana hi nahi ya spelling galat.
- `ValueError`: type sahi lekin value galat, jaise `int("abc")`.

### ⚠️ Common galtiyan
1. `input()` ko number samajh lena → `TypeError` ya `"5050"` jaisa ajeeb output.
2. `=` aur `==` mix karna.
3. Text ke quotes bhool jaana → `NameError`/`SyntaxError`.
4. Counting 1 se shuru karna (`s[1]` pehla letter nahi, doosra hai).
5. f-string me `f` lagana bhool jaana → `{name}` as-it-is print ho jaata hai.
6. Windows pe Python install karte waqt "Add to PATH" tick na karna.

### 🔑 Yaad rakhne wali 5 baatein
1. Computer bhola hai: har step exact batana padta hai.
2. `input()` = hamesha `str`.
3. Counting 0 se shuru.
4. f-strings se output banao: `f"{value:.2f}"`.
5. Error dost hai: last line padho, Google karo, theek karo.

---

## 🧠 Quiz Time

**Q1.** Iska output kya hoga?
```python
x = 7
print(x // 2, x % 2, x / 2)
```
<details><summary>Answer dekho 👀</summary>

`3 1 3.5`. `//` poora hissa deta hai, `%` remainder, `/` hamesha float.
</details>

**Q2.** `input()` kis type ki value deta hai?
<details><summary>Answer dekho 👀</summary>

Hamesha `str` (text). Number chahiye to `int()` ya `float()` se convert karo.
</details>

**Q3.** Ye code error kyun deta hai? `2nd_place = "Ravi"`
<details><summary>Answer dekho 👀</summary>

Variable ka naam number se shuru nahi ho sakta. `second_place` ya `place_2` likho.
</details>

**Q4.** `name = "Python"` hai. `name[0]` aur `name[-1]` kya denge?
<details><summary>Answer dekho 👀</summary>

`"P"` aur `"n"`. Counting 0 se shuru, aur -1 matlab aakhri.
</details>

**Q5.** `=` aur `==` me kya fark hai?
<details><summary>Answer dekho 👀</summary>

`=` value rakhta hai (assignment). `==` check karta hai ki do values barabar hain ya nahi (answer True/False).
</details>

**Q6.** Output kya hoga? `print(f"{10/3:.2f}")`
<details><summary>Answer dekho 👀</summary>

`3.33`. `:.2f` matlab 2 decimal places tak.
</details>

**Q7.** 🐛 Bug dhundho:
```python
price = input("Price: ")
print(f"Double price: {price * 2}")
```
User ne `50` daala to output `5050` aaya, `100` nahi. Kyun?
<details><summary>Answer dekho 👀</summary>

`price` text `"50"` hai. Text ko 2 se multiply karo to wo do baar jud jaata hai: `"5050"`. Fix: `price = float(input("Price: "))`.
</details>

---

## 👾 Boss Fight: "Kitne Din Ka Hoon Main?" Life Stats Calculator

**Mission:** Ek program banao jo user ki life ke mazedaar stats nikale. 🎂

**Steps:**
1. `projects/ch01/life_stats.py` file banao.
2. User se naam, birth year, aur roz kitne ghante sota hai, ye input lo.
3. Calculate karo aur f-strings se sundar format me print karo:
   - Age (saal me)
   - Lagbhag kitne din, ghante, minute jiye (`,` formatting ke saath, jaise `8,409,600`)
   - Ab tak kitne saal **sote hue** guzaare (`age * sleep_hours / 24`)
   - Dil kitni baar dhadka (average 72 baar per minute 💓)
4. Upar aur neeche `"=" * 40` wali border lagao, title me naam UPPERCASE me.

**Done ki pehchaan (acceptance criteria):**
- [ ] Program bina error chalta hai
- [ ] Saare numbers comma formatting ke saath hain
- [ ] Code me kam se kam 3 comments hain
- [ ] Constants (jaise `DAYS_IN_YEAR = 365`) CAPITAL naam me hain

**🌶️ Bonus:** "Tumhari agli birthday tak kitne din bache hain" bhi calculate karo. (Hint: abhi ke liye sirf birth month lo aur months ka difference × 30 karo. Exact dates Chapter 5 me `datetime` se karenge.)

> Project commit karo: `git add . && git commit -m "Boss fight: life stats calculator" && git push`

---

## 💼 Interview Corner

Freshers ke interview me ye basic sawal poochhe jaate hain:

| Sawal | Short answer |
|---|---|
| Python interpreted language hai ya compiled? | Mainly interpreted: code line-by-line chalta hai (andar se pehle bytecode banta hai, phir Python virtual machine use chalati hai). |
| Python "dynamically typed" ka matlab? | Variable ka type pehle batana nahi padta, value ke hisaab se runtime pe decide hota hai. `x = 5` phir `x = "hi"` bhi chalega. |
| `/` aur `//` me fark? | `/` hamesha float deta hai (`7/2 = 3.5`), `//` floor division (`7//2 = 3`). |
| Strings mutable hain ya immutable? | Immutable. `s[0] = "H"` error dega. Badalne ke liye naya string banana padta hai. |
| `input()` ka return type? | Hamesha `str`. |

---

## 🌍 Real Duniya me

- **AI/ML:** OpenAI, Anthropic, Google DeepMind, Meta: inke research aur tools ka bada hissa Python me hai. Isiliye GenAI job ke liye Python #1 requirement hai.
- **Chatbot ka prompt:** Jab tum Level 2 me AI ko sawal bhejoge, wo kuch aisa hoga: `prompt = f"Summarize this for a 10th class student: {text}"`. Yahi f-string! 😎
- **Data pipelines:** Banks aur e-commerce (Flipkart, Swiggy jaisi companies) me roz crores rows ka data Python scripts se process hota hai.

---

## 📚 Free Resources

- **Official Python Tutorial:** https://docs.python.org/3/tutorial/ (Chapter 3: "An Informal Introduction to Python")
- **CS50P (Harvard), Lecture 0: Functions, Variables:** https://cs50.harvard.edu/python/ (free, best beginner course)
- **Corey Schafer, Python Beginner Tutorials** (YouTube, "Corey Schafer Python strings" search karo)
- **Automate the Boring Stuff with Python, Chapter 1:** https://automatetheboringstuff.com/

---

## ✅ Chapter Checklist

- [ ] `print()` se output, `#` se comments
- [ ] Variables aur 4 data types (`int`, `float`, `str`, `bool`) + `type()`
- [ ] `input()` hamesha `str` deta hai, `int()`/`float()` se convert
- [ ] 7 arithmetic operators, khas kar `//` aur `%`
- [ ] `=` vs `==` ka fark
- [ ] f-strings + `:.2f` aur `:,` formatting
- [ ] String methods: `upper`, `title`, `strip`, `len`, indexing
- [ ] Error message ki last line padhna seekh liya
- [ ] Boss Fight (Life Stats Calculator) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🐣 HELLO WORLD HERO  UNLOCKED!  🎉
   +180 XP  ·  Chapter L1-CH01 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH01
git add . && git commit -m "Complete L1-CH01: Python ka pehla kadam" && git push
```

## ⏭️ Agle Chapter me...

Abhi tumhara program seedha upar se neeche chalta hai, jaise train ek hi track pe. 🚂 Agle chapter me tum use **faisle lena** sikhaoge ("agar marks 90+ to A grade") aur **baar-baar kaam karna** ("1 se 100 tak table print karo"). Aur haan, ek **Number Guessing Game** bhi banayenge jo tumhare doston ko harayega! 🎲

👉 [L1-CH02: Decisions aur Loops](ch02-decisions-aur-loops.md)

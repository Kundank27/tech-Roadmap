# 🔁 L1-CH02: Decisions aur Loops

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🔁 Loop Master · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Aise programs likhna jo khud **faisle** lein (`if/elif/else`) aur kaam ko **baar-baar** karein (`while`, `for`), jaise ek Number Guessing Game.
> 📌 **Pehle ye aana chahiye:** [L1-CH01: Python ka Pehla Kadam](ch01-python-pehla-kadam.md)

---

## 🎬 Kahani: Traffic signal aur Swiggy delivery boy 🛵

Socho Swiggy ka delivery boy Raju order leke nikla. Raste me har signal pe wo ek **faisla** leta hai:

- 🔴 **Agar** red hai → ruko
- 🟡 **Warna agar** yellow hai → dheere karo
- 🟢 **Warna** → chalo

Aur uska poora din kya hai? **Ek loop!** 🔁 "Jab tak shift khatam nahi hoti: order lo → pickup karo → deliver karo → agla order."

Pichle chapter me tumhara program ek seedhi train ki tarah tha: upar se neeche, bina ruke. 🚂 Lekin real programs Raju jaise hote hain: **sochte hain** (decisions) aur **dohraate hain** (loops). ChatGPT jaisa chatbot bhi andar se ek loop hi hai: "jab tak user `exit` na likhe: sawal lo → jawab do."

Is chapter me hum yahi seekhenge. Program ko **dimaag** aur **stamina** dono denge. 💪🧠

---

## 📅 Day 1: if / elif / else (program ka dimaag)

### 📖 Samjho

**Condition** = ek sawal jiska jawab sirf `True` ya `False` ho. Jaise `marks >= 33` ("kya marks 33 ya zyada hain?").

`if` ka matlab: "**agar** ye condition True hai, to ye kaam karo."

```python
if marks >= 33:
    print("Pass!")
```

Do cheezein dhyan se dekho:
1. Line ke end me **colon `:`** zaroori hai.
2. Agli line **indent** (4 spaces andar) hoti hai. Python me indentation hi batata hai ki kaunsi lines `if` ke "andar" hain. Ye school ki copy me **sub-points** jaisa hai: jo andar khiske hain, wo upar wale point ke hisse hain. 📒

Teen keywords:

| Keyword | Matlab | Kab chalega |
|---|---|---|
| `if` | agar | Condition True ho |
| `elif` | warna agar ("else if") | Upar wali sab False, aur ye True |
| `else` | warna | Upar wali **sab** False |

⚠️ Python upar se check karta hai, aur **pehli True condition milte hi baaki skip** kar deta hai. Isliye order matter karta hai: bade marks wali condition pehle likho.

**Nested condition** = `if` ke andar ek aur `if`. Jaise: "agar pass hue, **to** check karo distinction mila ya nahi."

### 💻 Code karo

`projects/ch02/grade.py`:

```python
# 🎓 Grade Calculator
marks = 78

if marks >= 90:
    grade = "A+ 🏆"
elif marks >= 75:
    grade = "A"
elif marks >= 60:
    grade = "B"
elif marks >= 33:
    grade = "C"
else:
    grade = "Fail 😢"

print(f"Marks: {marks} -> Grade: {grade}")

# Nested condition: pehle pass/fail, phir distinction
if marks >= 33:
    print("Pass ho gaye ✅")
    if marks >= 75:
        print("Distinction bhi mila! 🎉")
else:
    print("Agli baar pakka 💪")
```

**Output:**
```
Marks: 78 -> Grade: A
Pass ho gaye ✅
Distinction bhi mila! 🎉
```

`marks = 78` ke liye `>= 90` False tha, `>= 75` True mila, to `grade = "A"` aur baaki `elif` check hi nahi hue.

### 🐛 Bug dhundho

```python
marks = 95
if marks >= 33:
    print("C")
elif marks >= 90:
    print("A+")
```

95 marks pe bhi `C` print hoga! 😱 Kyun? Kyunki `95 >= 33` pehle hi True ho gaya aur Python ne aage dekha hi nahi. **Fix:** sabse badi condition sabse upar rakho.

Ek aur classic: `if marks >= 33` ke baad colon bhool gaye → `SyntaxError: expected ':'`. Indent bhool gaye → `IndentationError: expected an indented block after 'if' statement on line 2`. Dono ka matlab: Python ko structure samajh nahi aaya.

### 🧪 Khud karo (Mission)

- [ ] User se `marks` input lo (`int(input(...))`) aur upar wala grade calculator chalao
- [ ] **Zomato delivery fee:** order amount ₹199 se kam → ₹40 fee, ₹199-₹499 → ₹20, ₹500+ → free. Final amount print karo
- [ ] **Bada kaun?** User se 3 numbers lo aur sabse bada print karo, sirf `if/elif/else` se (`max()` use mat karna 😉)
- [ ] 🌶️ **Leap year checker:** saal leap hai agar 4 se divide ho, **lekin** 100 se divide hone wale leap nahi, **siwaay** unke jo 400 se divide hon. (2000 ✅, 1900 ❌, 2024 ✅). Nested `if` se karo

> 💡 **Pro tip:** VS Code me Tab dabao to 4 spaces aate hain. Kabhi bhi Tab aur spaces mix mat karna, Python gussa ho jaata hai. 😤

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH02 1 "if elif else aur nested conditions"` 🔥

---

## 📅 Day 2: and / or / not + Truthy-Falsy (multiple conditions ka combo)

### 📖 Samjho

Real life me ek faisla aksar **kai conditions** pe depend karta hai. "Movie dekhne chalenge **agar** paise hain **aur** homework ho gaya."

| Operator | Matlab | Example | Kab True |
|---|---|---|---|
| `and` | dono | `age >= 18 and has_licence` | Dono True hon |
| `or` | koi ek | `is_sunday or is_holiday` | Kam se kam ek True ho |
| `not` | ulta | `not is_raining` | Condition False ho |

Brackets `( )` lagao jab mix kar rahe ho, taaki confusion na ho (Python me `and` pehle chalta hai, `or` baad me, lekin brackets se padhne wale ko bhi clear rehta hai).

**Short-circuit** (shortcut evaluation): `or` me agar pehli condition True hai, Python doosri check hi nahi karta. `and` me pehli False hai to doosri skip. Isliye `5 > 3 or 1 / 0` error nahi deta! 😮

**Truthy aur Falsy:** Python me har value ko `if` me daal sakte ho. Kuch values "False jaisi" maani jaati hain:

| Falsy (False jaisi) 👎 | Truthy (True jaisi) 👍 |
|---|---|
| `0`, `0.0` | Koi bhi non-zero number (`-5` bhi!) |
| `""` (khaali string) | `"hi"`, `" "` (space bhi!) |
| `[]`, `{}` (khaali list/dict) | `[0]` (ek item wali list) |
| `None` (kuch nahi) | Baaki almost sab kuch |

Isliye `if name:` likhna = "agar naam khaali nahi hai". Ye professional Python style hai.

**Conditional expression** (one-line if): `result = "Pass" if marks >= 33 else "Fail"`

### 💻 Code karo

```python
# 🚆 IRCTC Senior Citizen Concession checker
age = 62
gender = "F"
has_id = True

if (age >= 60 or (gender == "F" and age >= 58)) and has_id:
    print("Concession milega 🎉")
else:
    print("Full fare lagega")

is_raining = False
if not is_raining:
    print("Cricket khelne chalo 🏏")

# Truthy / Falsy ka test (for loop Day 4 me detail me aayega)
for value in [0, 1, "", "hi", [], [0], None, 0.0, -5]:
    print(repr(value), "->", bool(value))
```

**Output:**
```
Concession milega 🎉
Cricket khelne chalo 🏏
0 -> False
1 -> True
'' -> False
'hi' -> True
[] -> False
[0] -> True
None -> False
0.0 -> False
-5 -> True
```

Aur ye bhi try karo:

```python
name = ""
if name:
    print(f"Hello {name}")
else:
    print("Naam khaali hai 🤷")

marks = 45
result = "Pass" if marks >= 33 else "Fail"
print(result)

x = 15
print(10 < x < 20)        # Python me chained comparison chalta hai! 
print(5 > 3 or 1 / 0)     # short-circuit: 1/0 kabhi chala hi nahi
```

**Output:**
```
Naam khaali hai 🤷
Pass
True
True
```

### 🐛 Bug dhundho

```python
city = "Pune"
if city == "Mumbai" or "Delhi":
    print("Metro city!")
```

Ye "Pune" ke liye bhi `Metro city!` print karega! Kyun? Python ise padhta hai `(city == "Mumbai") or ("Delhi")`, aur `"Delhi"` non-empty string hai = **truthy**. 😅
**Fix:** `if city == "Mumbai" or city == "Delhi":` ya behtar `if city in ("Mumbai", "Delhi"):`

### 🧪 Khud karo (Mission)

- [ ] **Driving licence:** age 18+ **aur** test pass → "Licence milega", warna reason batao (age kam ya test fail)
- [ ] **Weekend checker:** user se din ka naam lo, agar "saturday" **ya** "sunday" hai to "Chhutti! 🎉". Hint: `.lower()` use karo taaki "Sunday" bhi chale
- [ ] User se naam lo. Agar khaali Enter daba diya (`if not name:`) to "Naam to batao yaar 😅" print karo
- [ ] 🌶️ **Login system:** username `"admin"` aur password `"chai123"` dono sahi → "Welcome". Sirf username sahi → "Galat password". Dono galat → "User nahi mila"

> 💡 **Fun fact:** Bade codebases (Google, Microsoft) me `if len(items) == 0:` ki jagah `if not items:` likhna recommended style hai (PEP 8 bhi yahi kehta hai). Chhota, saaf aur Pythonic! 🐍

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH02 2 "and or not, truthy falsy"` 🔥

---

## 📅 Day 3: while loop + break / continue (jab tak... tab tak)

### 📖 Samjho

**Loop** = ek hi kaam baar-baar karna. 🔁

**`while` loop** = "**jab tak** condition True hai, andar ka kaam karte raho." Jaise maa kehti hai: "jab tak plate khaali nahi hoti, khaate raho." 🍛

```python
while condition:
    # ye baar-baar chalega
```

⚠️ **Infinite loop ka khatra:** agar condition kabhi False hi na ho, loop hamesha chalta rahega! Isliye loop ke andar kuch aisa badlo jo condition ko aakhir me False kar de. Phas gaye? Terminal me **Ctrl + C** dabao. 🛑

Do special keywords:

| Keyword | Kya karta hai | Analogy |
|---|---|---|
| `break` | Loop turant **khatam**, bahar niklo | Movie boring hai, hall se bahar 🚪 |
| `continue` | Is round ka baaki kaam **skip**, agle round pe jao | Gaana pasand nahi, next song ⏭️ |

`while True:` + `break` ek bahut common pattern hai: "hamesha chalo, jab tak andar se `break` na ho." Har chatbot, game aur menu isi pe chalta hai.

`count -= 1` matlab `count = count - 1`. Aise hi `+=`, `*=` bhi hain.

### 💻 Code karo

```python
# 🚀 Rocket countdown
count = 5
while count > 0:
    print(f"{count}...")
    count -= 1          # count = count - 1 ka shortcut
print("Liftoff! 🚀")
```

**Output:**
```
5...
4...
3...
2...
1...
Liftoff! 🚀
```

`break` aur `continue` ka demo:

```python
# continue demo: 1 se 10 tak, sirf odd numbers
n = 0
while n < 10:
    n += 1
    if n % 2 == 0:
        continue        # even hai? skip karo, loop ke upar jao
    print(n, end=" ")   # end=" " se next print usi line me
print()

# break demo: 50 ke baad pehla number jo 7 se divide ho
n = 50
while True:
    n += 1
    if n % 7 == 0:
        print("Mil gaya:", n)
        break
```

**Output:**
```
1 3 5 7 9 
Mil gaya: 56
```

Ab ek real-life wala: **ATM PIN** (3 galat try = card block 🔒)

```python
# 🏧 ATM PIN checker: sirf 3 chances
CORRECT_PIN = "4321"
attempts_left = 3

while attempts_left > 0:
    pin = input("PIN daalo: ")
    if pin == CORRECT_PIN:
        print("✅ Login successful! Balance: ₹12,500")
        break
    attempts_left -= 1
    print(f"❌ Galat PIN. {attempts_left} chance bache.")

if attempts_left == 0:
    print("🔒 Card block ho gaya! Bank se contact karo.")
```

**Output (example):**
```
PIN daalo: 1111
❌ Galat PIN. 2 chance bache.
PIN daalo: 4321
✅ Login successful! Balance: ₹12,500
```

Aur ek **menu loop** (har app ka dil ❤️):

```python
# 🍽️ Chai tapri menu: jab tak user 'q' na dabaye
total = 0
while True:
    choice = input("1) Chai ₹15  2) Samosa ₹20  q) Bill: ").strip().lower()
    if choice == "q":
        break
    elif choice == "1":
        total += 15
    elif choice == "2":
        total += 20
    else:
        print("⚠️ Menu me nahi hai")
        continue
    print(f"   Abhi tak: ₹{total}")
print(f"🧾 Total bill: ₹{total}")
```

**Output (example):**
```
1) Chai ₹15  2) Samosa ₹20  q) Bill: 1
   Abhi tak: ₹15
1) Chai ₹15  2) Samosa ₹20  q) Bill: 2
   Abhi tak: ₹35
1) Chai ₹15  2) Samosa ₹20  q) Bill: x
⚠️ Menu me nahi hai
1) Chai ₹15  2) Samosa ₹20  q) Bill: q
🧾 Total bill: ₹35
```

### 🐛 Bug dhundho

```python
i = 1
while i <= 5:
    print(i)
```

Ye `1 1 1 1 1...` hamesha print karega! Infinite loop. 😵 `i` kabhi badha hi nahi. **Fix:** loop ke andar `i += 1` daalo.

### 🧪 Khud karo (Mission)

- [ ] **Sum till zero:** user se numbers lete raho, jab `0` daale tab ruk jao aur total print karo
- [ ] **Password validator:** jab tak user 8+ characters ka password na daale, dobara poochho (`len()` use karo)
- [ ] **Paisa double:** ₹1000 ko 7% saalana interest pe kitne saal me ₹2000+ ho jayega? `while` se calculate karo (answer: 11 saal)
- [ ] 🌶️ **Digit counter:** user se number lo (jaise 98765) aur `while` + `//` + `%` se uske digits ka **sum** nikalo (9+8+7+6+5 = 35). String me convert karna mana hai! 😈

> 💡 **Pro tip:** Jab bhi `while True:` likho, pehle `break` wali condition socho, phir baaki code. Isse infinite loop se bachoge. AI agents (Level 3) me bhi "max steps" ka limit isi wajah se lagate hain, taaki agent hamesha ke liye loop me na phase. 🤖

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH02 3 "while loop, break, continue"` 🔥

---

## 📅 Day 4: for loop + range + nested loops (gin ke kaam karo)

### 📖 Samjho

`while` tab use karte hain jab pata **nahi** kitni baar chalana hai ("jab tak user q na dabaye"). **`for`** tab use karte hain jab ek **collection ke har item** pe ya **fixed number of times** kaam karna ho.

```python
for item in collection:
    # har item ke liye ye chalega
```

Jaise class teacher attendance leti hai: "**har** student ke liye: naam bolo, present mark karo." 📋

**`range()`** = numbers ki line banane wali machine:

| Code | Numbers | Yaad rakho |
|---|---|---|
| `range(5)` | 0, 1, 2, 3, 4 | 0 se shuru, 5 **shamil nahi** |
| `range(1, 6)` | 1, 2, 3, 4, 5 | start se, end se pehle tak |
| `range(2, 11, 2)` | 2, 4, 6, 8, 10 | teesra number = step (kitna kood) |
| `range(10, 0, -3)` | 10, 7, 4, 1 | negative step = ulta gino |

**Nested loop** = loop ke andar loop. Ghadi ki tarah socho ⏰: minute ki sui ek chakkar lagati hai, tab tak second ki sui 60 chakkar. Bahar wala loop ek baar chalta hai, andar wala **poora** chal jaata hai.

**`enumerate()` (preview):** jab item ke saath uska number (index) bhi chahiye. Chapter 3 me lists ke saath isse khoob khelenge.

**`for...else` (bonus):** `else` tab chalta hai jab loop **bina `break`** ke poora khatam ho. Thoda ajeeb hai, lekin "search karo, nahi mila to..." ke liye mast hai.

### 💻 Code karo

```python
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(2, 11, 2)))
print(list(range(10, 0, -3)))

# 📊 Table of 7
num = 7
for i in range(1, 11):
    print(f"{num} x {i:2} = {num * i:3}")   # :2 aur :3 = width, line seedhi rahegi
```

**Output:**
```
[0, 1, 2, 3, 4]
[1, 2, 3, 4, 5]
[2, 4, 6, 8, 10]
[10, 7, 4, 1]
7 x  1 =   7
7 x  2 =  14
7 x  3 =  21
7 x  4 =  28
7 x  5 =  35
7 x  6 =  42
7 x  7 =  49
7 x  8 =  56
7 x  9 =  63
7 x 10 =  70
```

Aur kuch jaadu:

```python
# 🔁 String pe loop (har letter ek item hai)
for ch in "CHAI":
    print(ch, end="-")
print()

# ➕ Accumulator pattern: 1 se 100 ka total
total = 0
for i in range(1, 101):
    total += i
print("1 se 100 ka total:", total)

# 🧱 Nested loop: star pattern
for row in range(1, 5):
    for col in range(row):
        print("*", end="")
    print()             # har row ke baad nayi line

# 🔢 Mini 3x3 multiplication grid
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i*j:3}", end="")
    print()

# 🏏 enumerate preview
players = ["Rohit", "Virat", "Gill"]
for position, name in enumerate(players, start=1):
    print(f"{position}. {name}")

# 🔍 for...else: prime check
num = 29
for d in range(2, num):
    if num % d == 0:
        print(num, "prime nahi hai")
        break
else:
    print(num, "prime hai ✅")
```

**Output:**
```
C-H-A-I-
1 se 100 ka total: 5050
*
**
***
****
  1  2  3
  2  4  6
  3  6  9
1. Rohit
2. Virat
3. Gill
29 prime hai ✅
```

> 🤓 **Fun fact:** Kehte hain mathematician Gauss ne school me 1 se 100 ka total (5050) kuch hi seconds me nikaal diya tha: `n * (n + 1) // 2`. Tumne loop se nikala, unhone formula se. Dono sahi! Interviews me formula wala O(1) solution extra points deta hai. 😉

### 🥤 FizzBuzz: interview ka sabse famous warm-up

Rule: 1 se 15 tak print karo. 3 se divide → `Fizz`, 5 se → `Buzz`, dono se → `FizzBuzz`, warna number.

```python
for n in range(1, 16):
    if n % 15 == 0:          # ⚠️ ye check SABSE PEHLE, warna Fizz pe hi ruk jayega
        print("FizzBuzz")
    elif n % 3 == 0:
        print("Fizz")
    elif n % 5 == 0:
        print("Buzz")
    else:
        print(n)
```

**Output (ek line me dikhaya hai, asal me har ek nayi line pe aayega):**
```
1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz
```

### 🧪 Khud karo (Mission)

- [ ] **Table drill:** user se number lo aur uski 1-10 table print karo. Phir 2 se 10 tak **saari** tables (nested loop!)
- [ ] **Even sum:** 1 se 100 tak sirf even numbers ka total (`range` ke step se karo, `if` ke bina). Answer: 2550
- [ ] **Vowel counter:** user ke sentence me kitne vowels (`a e i o u`) hain? Hint: `if ch in "aeiou":`
- [ ] 🌶️ **Pyramid:** user se height lo (jaise 4) aur ye banao:
  ```
     *
    ***
   *****
  *******
  ```
  Hint: har row me `" " * (height - row)` aur `"*" * (2 * row - 1)`

> 💡 **Pro tip:** Loop variable ka naam meaningful rakho: `for student in students`, `for page in pages`. `i, j` sirf numbers ke counting ke liye. Code review me log yahi dekhte hain.

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH02 4 "for, range, nested loops, FizzBuzz"` 🔥

---

## 📝 Complete Revision Notes

> Exam se pehle ki raat wale notes. 😄 Sirf ye padh ke poora chapter revise ho jana chahiye.

### 1. Decisions (if / elif / else)
- **Condition:** aisa expression jiska jawab `True`/`False` ho, jaise `marks >= 33`.
- **`if`** condition True ho to block chalta hai. **`elif`** = "warna agar", **`else`** = "baaki sab cases".
- Python upar se neeche check karta hai aur **pehli True condition** ka block chala ke baaki skip kar deta hai. Isliye sabse strict/badi condition pehle likho.
- **Block** = colon `:` ke baad wali indented (4 spaces) lines. Indentation hi structure hai.
- **Nested if:** `if` ke andar `if`. Jab doosra sawal tabhi poochna ho jab pehle ka jawab haan ho.
- **Conditional expression:** `value = A if condition else B` (one-line if).

### 2. Comparison aur Logical operators
- Comparison: `==`, `!=`, `>`, `<`, `>=`, `<=`. Chained bhi chalta hai: `10 < x < 20`.
- `and` → dono True. `or` → koi ek True. `not` → ulta.
- **Short-circuit:** `and` pehla False milte hi ruk jaata hai, `or` pehla True milte hi. Doosra part chalta hi nahi.
- `in` operator: `city in ("Mumbai", "Delhi")` multiple `or` se saaf hai.

### 3. Truthy / Falsy
- **Falsy:** `False`, `0`, `0.0`, `""`, `[]`, `()`, `{}`, `set()`, `None`. Baaki sab **truthy**.
- `bool(value)` se check karo. `if items:` = "agar list khaali nahi hai".

### 4. while loop
- "Jab tak condition True hai, chalao." Unknown number of repetitions ke liye.
- Condition ko eventually False karna zaroori, warna **infinite loop** (Ctrl + C se roko).
- Pattern: `while True:` + andar `if ...: break` (menus, chatbots, games).
- Shortcuts: `x += 1`, `x -= 1`, `x *= 2`.

### 5. for loop + range
- `for item in collection:` → har item pe ek baar. String, list, range sab pe chalta hai.
- `range(stop)`, `range(start, stop)`, `range(start, stop, step)` → **stop shamil nahi**. Negative step se ulti ginti.
- **Accumulator pattern:** loop se pehle `total = 0`, andar `total += ...`.
- **Nested loop:** bahar ka 1 round = andar ka poora loop. Total rounds = bahar × andar.
- `enumerate(items, start=1)` → `(number, item)` jodi deta hai.

### 6. break / continue / else
- `break` → loop turant khatam. `continue` → current round skip, agla round.
- `for/while ... else:` → `else` tabhi chalega jab loop **bina break** ke khatam hua.
- `print(x, end=" ")` → nayi line ki jagah space.

### 📋 Cheat-sheet

| Kaam | Syntax | Example |
|---|---|---|
| Faisla | `if c: ... elif c2: ... else: ...` | grade calculator |
| One-line if | `a if c else b` | `"Pass" if m >= 33 else "Fail"` |
| Dono / koi ek / ulta | `and` / `or` / `not` | `age >= 18 and has_id` |
| Membership | `x in (...)` | `day in ("sat", "sun")` |
| Jab tak | `while c:` | countdown |
| Hamesha + exit | `while True: ... break` | menu loop |
| N baar | `for i in range(n):` | `range(1, 11)` table |
| Ulti ginti | `range(10, 0, -1)` | 10 se 1 |
| Index + item | `for i, x in enumerate(xs, start=1):` | rank list |
| Random number | `random.randint(a, b)` (a, b dono shamil) | guessing game |

### ⚠️ Common galtiyan
1. Colon `:` bhoolna → `SyntaxError: expected ':'`.
2. Indentation galat ya Tab + spaces mix → `IndentationError`.
3. `=` (rakh do) aur `==` (barabar?) me confusion.
4. `if city == "Mumbai" or "Delhi":` → hamesha True! Sahi: `city in ("Mumbai", "Delhi")`.
5. Badi condition neeche likhna (95 marks pe bhi "C" grade).
6. `while` me counter badhana bhoolna → infinite loop.
7. `range(1, 10)` me 10 expect karna (stop shamil nahi hota).
8. `input()` ko `int()` me convert kiye bina compare karna (`"5" > 3` → `TypeError`).
9. Case-sensitive comparison: `"yes" != "Yes"`, `.lower()` lagao.

### 🔑 Yaad rakhne wali 5 baatein
1. `if/elif` **pehli True condition** pe ruk jaata hai, order matter karta hai.
2. Khaali cheezein (`0`, `""`, `[]`, `None`) falsy hain, isliye `if not name:` likh sakte ho.
3. `while` = pata nahi kitni baar; `for` = collection ya fixed ginti.
4. `range` ka stop kabhi shamil nahi hota.
5. Har `while True:` ke saath ek pakka `break` socho (AI agents me bhi `max_steps` yahi idea hai).

---

## 🧠 Quiz Time

**Q1.** Output kya hoga?
```python
x = 0
if x:
    print("A")
elif x == 0:
    print("B")
else:
    print("C")
```
<details><summary>Answer dekho 👀</summary>

`B`. `0` falsy hai, to `if x:` False. Phir `x == 0` True, to `B`.
</details>

**Q2.** `list(range(3, 10, 3))` kya dega?
<details><summary>Answer dekho 👀</summary>

`[3, 6, 9]`. 3 se shuru, 3 ka step, 10 shamil nahi.
</details>

**Q3.** `break` aur `continue` me kya fark hai?
<details><summary>Answer dekho 👀</summary>

`break` poora loop khatam kar deta hai. `continue` sirf current round ka baaki code skip karke agle round pe chala jaata hai.
</details>

**Q4.** Output kya hoga?
```python
for i in range(3):
    print(i)
print("i ab bhi:", i)
```
<details><summary>Answer dekho 👀</summary>

`0`, `1`, `2` aur phir `i ab bhi: 2`. Python me loop variable loop ke baad bhi zinda rehta hai, aakhri value ke saath.
</details>

**Q5.** 🐛 Bug dhundho: user ne `"yes"` likha, lekin kuch print nahi hua. Kyun?
```python
answer = input("Continue? ")
if answer == "Yes":
    print("Chalo aage!")
```
<details><summary>Answer dekho 👀</summary>

Comparison case-sensitive hai: `"yes" != "Yes"`. Fix: `if answer.strip().lower() == "yes":`
</details>

**Q6.** Inme se kaun-kaun si values **falsy** hain? `0`, `"0"`, `[]`, `" "`, `None`
<details><summary>Answer dekho 👀</summary>

`0`, `[]`, `None`. `"0"` aur `" "` non-empty strings hain, isliye truthy. 😏
</details>

**Q7.** Ye loop kitni baar chalega aur `x` ki final value kya hogi?
```python
x = 10
while x > 0:
    x -= 3
```
<details><summary>Answer dekho 👀</summary>

4 baar (10→7→4→1→-2). Final `x = -2`.
</details>

---

## 👾 Boss Fight: 🎲 Number Guessing Game (with replay!)

**Mission:** Computer 1 se 100 ke beech ek secret number sochega. User ko 7 chances me guess karna hai. Har galat guess pe hint ("Bada socho!" / "Chhota socho!"). Game khatam hone pe "Phir khelna hai?" 🔁

**Naya tool: `random` module** 🎰
```python
import random
secret = random.randint(1, 100)   # 1 aur 100 dono shamil
```
`import` ka matlab: Python ki built-in toolbox se ek tool nikalna. Chapter 4 me imports detail me karenge.

**Steps:**
1. `projects/ch02/guess_game.py` banao, upar `import random`.
2. Bahar wala `while` loop: replay ke liye (`play_again == "y"` jab tak).
3. Andar `secret = random.randint(1, 100)` aur `attempts = 0`.
4. Andar wala `while attempts < MAX_ATTEMPTS:` loop: guess lo, compare karo, hint do.
5. Galat input (`"abc"`) pe crash nahi, `continue` se dobara poocho. Hint: `guess_text.isdigit()`.
6. Sahi guess pe `break` + "🎉 N attempts me jeet gaye!".
7. Chances khatam → secret number reveal karo (`while...else` ya ek flag variable).

<details><summary>😰 Atak gaye? Reference solution dekho (pehle khud try karna!)</summary>

```python
import random

MAX_ATTEMPTS = 7

print("🎲 Number Guessing Game me swagat hai!")
play_again = "y"

while play_again == "y":
    secret = random.randint(1, 100)
    attempts = 0
    print(f"\nMaine 1-100 ke beech ek number socha hai. Tumhare paas {MAX_ATTEMPTS} chances hain.")

    while attempts < MAX_ATTEMPTS:
        guess_text = input("Guess karo: ").strip()
        if not guess_text.isdigit():
            print("⚠️ Sirf number daalo!")
            continue                 # galat input pe chance waste nahi hoga
        guess = int(guess_text)
        attempts += 1

        if guess < secret:
            print("📈 Bada socho!")
        elif guess > secret:
            print("📉 Chhota socho!")
        else:
            print(f"🎉 Sahi jawab! {attempts} attempts me.")
            break
    else:
        # while...else: ye tabhi chalega jab loop bina break ke khatam hua
        print(f"😢 Chances khatam! Number tha {secret}.")

    play_again = input("Phir khelna hai? (y/n): ").strip().lower()

print("Khelne ke liye shukriya! 👋")
```
</details>

**Done ki pehchaan (acceptance criteria):**
- [ ] Har guess pe sahi hint aata hai, sahi guess pe attempts count dikhta hai
- [ ] `abc` ya khaali input pe program crash nahi hota aur chance bhi kam nahi hota
- [ ] 7 chances ke baad secret number reveal hota hai
- [ ] Replay kaam karta hai, aur har round me **naya** secret number aata hai
- [ ] `MAX_ATTEMPTS` CAPITAL constant hai (badalna ho to ek jagah badlo)

**🌶️ Bonus:**
- Difficulty level: Easy (1-50, 10 chances), Hard (1-500, 9 chances)
- Best score track karo: "Tumhara best: 4 attempts 🏆"
- "Garam/Thanda" hint: guess secret se 5 ke andar hai to "🔥 Bahut paas!"
- Socho: 1-100 me binary search (hamesha beech ka number guess karo) se **max 7** guesses me hamesha jeet sakte ho. Kyun? (Hint: 2⁷ = 128 > 100. Ye idea Chapter 15 me Binary Search me wapas aayega! 🎯)

**🏋️ Extra drills (warm-up ke liye, `projects/ch02/drills.py` me):**
- [ ] FizzBuzz 1 se 100 tak
- [ ] 1 se 10 tak sabki tables ek grid me (nested loop, f-string width se seedhi lines)
- [ ] 1 se 50 tak saare prime numbers (nested loop + `for...else`)

> Project commit karo: `git add . && git commit -m "Boss fight: number guessing game" && git push`

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| `for` aur `while` me kab kya use karein? | Pata ho kitni baar ya kis collection pe chalana hai → `for`. Condition pe depend ho ("jab tak user quit na kare") → `while`. |
| `break`, `continue`, `pass` me fark? | `break` loop khatam, `continue` agla iteration, `pass` kuch nahi karta (khaali block ka placeholder). |
| Truthy/Falsy kya hai? | `if` me har value bool ki tarah treat hoti hai. Falsy: `0`, `0.0`, `""`, `[]`, `{}`, `set()`, `None`, `False`. Baaki truthy. |
| Short-circuit evaluation? | `and`/`or` result pata chalte hi ruk jaate hain. `x and y`: x falsy to y check nahi hota. Isliye `if items and items[0] > 5:` safe hai. |
| `for...else` ka `else` kab chalta hai? | Jab loop **bina `break`** ke poora khatam ho. Search pattern me useful. |
| FizzBuzz me 15 wala check pehle kyun? | `if/elif` pehli True condition pe ruk jaata hai. 15 se divide hone wala 3 se bhi divide hota hai, to wo `Fizz` pe hi atak jayega. |
| Python me switch-case hai? | Python 3.10+ me `match`/`case` (structural pattern matching) hai. Simple cases me `if/elif` bhi theek hai. |

---

## 🌍 Real Duniya me

- **Chatbots aur AI agents:** Har chatbot ek `while True:` loop hai: input lo → LLM ko bhejo → jawab dikhao → `exit` pe `break`. Level 3 ke AI agents ek loop me "socho → tool chalao → result dekho" karte hain, aur infinite loop se bachne ke liye `max_steps` limit lagti hai (bilkul tumhare `MAX_ATTEMPTS` jaisa!).
- **Retry logic:** Jab API call fail hoti hai (network ya rate limit), production code `for attempt in range(3):` me retry karta hai, har baar thoda zyada wait karke (exponential backoff). Ye tum Level 2 me likhoge.
- **Business rules:** Bank ka loan approval, Swiggy ka delivery fee, IRCTC ka tatkal quota: sab andar se `if/elif` rules hain (bade systems me ye rules config ya rules-engine me jaate hain).
- **Data processing:** "Har transaction pe loop chalao, ₹1 lakh se upar wale flag karo" = fraud detection ka sabse basic version.

---

## 📚 Free Resources

- **Official Python Tutorial, Section 4 "More Control Flow Tools":** https://docs.python.org/3/tutorial/controlflow.html
- **CS50P (Harvard), Lecture 1: Conditionals aur Lecture 2: Loops:** https://cs50.harvard.edu/python/
- **Automate the Boring Stuff with Python, Chapter 2 "Flow Control":** https://automatetheboringstuff.com/
- **Corey Schafer: "Python Tutorial for Beginners: Conditionals and Booleans"** aur **"Loops and Iterations"** (YouTube pe search karein)

---

## ✅ Chapter Checklist

- [ ] `if / elif / else` + colon + indentation ka rule
- [ ] Conditions ka order matter karta hai (pehli True pe ruk jaata hai)
- [ ] Nested `if`
- [ ] `and`, `or`, `not` + short-circuit
- [ ] Truthy / Falsy values + `if name:` style
- [ ] `while` loop + infinite loop se bachna (Ctrl + C)
- [ ] `break` vs `continue`
- [ ] `for` + `range(start, stop, step)`
- [ ] Nested loops (tables, patterns)
- [ ] `enumerate()` ka preview + `for...else`
- [ ] FizzBuzz bina dekhe likh sakte ho
- [ ] Boss Fight (Number Guessing Game) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🔁 LOOP MASTER  UNLOCKED!  🎉
   +180 XP  ·  Chapter L1-CH02 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH02
git add . && git commit -m "Complete L1-CH02: Decisions aur Loops" && git push
```

## ⏭️ Agle Chapter me...

Abhi tak har cheez ek alag variable me thi: `player1`, `player2`, `player3`... 😩 Socho 11 players ki team ho, ya Flipkart ke 10 lakh products! Agle chapter me milenge Python ke **4 super-dabbe**: `list`, `tuple`, `set`, aur sabse important **`dict`** (jisme duniya ka har API aur JSON data aata hai). Tumhara bag 🎒 ab bharne wala hai!

👉 [L1-CH03: Collections: list tuple set dict](ch03-collections-list-tuple-set-dict.md)

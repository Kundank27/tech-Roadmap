# 📁 L1-CH05: Strings, Files, JSON aur Errors

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 📁 File Ninja · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** Text ko kaat-chhaant ke saaf karna, data ko files (TXT, CSV, JSON) me save/load karna, errors ko pakad ke program ko crash-proof banana, aur ek real CLI tool banana.
> 📌 **Pehle ye aana chahiye:** [L1-CH03: Collections](ch03-collections-list-tuple-set-dict.md), [L1-CH04: Functions aur Modules](ch04-functions-aur-modules.md)

---

## 🎬 Kahani: Whiteboard vs Diary 📓

School me teacher whiteboard pe poora lesson likhti hai. Bell bajti hai, duster chalta hai, sab **gayab**. 😶

Lekin tumhari **diary** me jo likha, wo agle saal bhi wahin hai.

Ab tak tumhare saare programs whiteboard jaise the. KBC game band kiya, score gayab. Report card banaya, program band, sab khatam. Kyunki variables **RAM** me rehte hain, aur RAM program band hote hi saaf ho jaati hai.

Diary jaisa kaam karti hain **files**. Aur internet ki diary ki bhasha hai **JSON**: Swiggy ka order, UPI ka payment response, ChatGPT/Claude ka jawab, sab JSON me aata hai.

Ek aur problem: user ne age me "abc" likh diya, aur poora program **crash**. 💥 Asli software crash nahi hota, wo bolta hai "bhai, number daalo." Ye kaam karte hain **exceptions**.

Is chapter me hum yahi seekhenge: text ka jaadu, files ki diary, JSON ki bhasha, aur errors ko pakadna. End me banega tumhara pehla **real tool: CLI Expense Tracker** 💸.

---

## 📅 Day 1: Strings ka poora jaadu ✂️

### 📖 Samjho

**String** = characters ki line, jaise mala me moti. Har moti ka ek number (index) hota hai, 0 se shuru.

```
 P   Y   T   H   O   N
 0   1   2   3   4   5     ← aage se
-6  -5  -4  -3  -2  -1     ← peeche se
```

**Slicing** `s[start:stop:step]` = mala ka ek hissa kaatna. `stop` wala moti **shaamil nahi** hota (jaise "1 se 5 tak" me 5 nahi aata). Ye Ch03 me list ke saath dekha tha, strings pe bilkul same chalta hai.

**Strings immutable hain** (badal nahi sakte). `s[0] = "J"` error dega. Har method **naya string** return karta hai, purana waisa hi rehta hai. Isliye `s.upper()` likh ke chhod diya to kuch nahi badla; `s = s.upper()` likhna padta hai.

**Sabse kaam ke methods:**

| Method | Kya karta hai | Example → Result |
|---|---|---|
| `.strip()` | Aage-peeche ka space/newline hatao | `"  hi \n".strip()` → `"hi"` |
| `.lower()` / `.upper()` | Case badlo | `"PuNe".lower()` → `"pune"` |
| `.replace(a, b)` | `a` ki jagah `b` | `"chai".replace("ai", "ae")` → `"chae"` |
| `.split(sep)` | Todo → list | `"a,b,c".split(",")` → `['a','b','c']` |
| `sep.join(list)` | Jodo → string | `"-".join(['a','b'])` → `"a-b"` |
| `.find(x)` | Kahan hai? (nahi mila to -1) | `"hello".find("l")` → `2` |
| `.count(x)` | Kitni baar? | `"banana".count("a")` → `3` |
| `.startswith()` / `.endswith()` | Shuru/khatam check | `"img.png".endswith(".png")` → `True` |
| `.isdigit()` / `.isalpha()` | Sirf digits? sirf letters? | `"123".isdigit()` → `True` |

**`split()` bina argument** = kisi bhi whitespace (space, tab, newline, multiple spaces) pe todta hai aur khaali tukde hata deta hai. Text cleaning me ye superpower hai.

**Escape characters:** `\n` (nayi line), `\t` (tab), `\\` (ek backslash), `\"` (quote).
**Raw string** `r"C:\new\test"`: backslash ko special mat samjho. Windows paths aur regex me kaam aata hai.
**Multi-line string:** teen quotes `"""..."""`. LLM prompts aise hi likhe jaate hain! 🤖

### 💻 Code karo

`projects/ch05/strings_demo.py`:

```python
# 📱 WhatsApp message cleaner
msg = "   Hello Bhai!! Kal CRICKET khelne chalein?  "

clean = msg.strip()
print(repr(clean))                  # repr() quotes ke saath dikhata hai, spaces dikh jaate hain
print(clean.lower())
print(clean.replace("!!", "!"))
print(clean.count("l"))
print(clean.find("CRICKET"))
print(clean.startswith("Hello"), clean.endswith("?"))

words = clean.split()
print(words)
print(len(words), "words")
print("-".join(words))

# CSV jaisi line ko todna
line = "Rahul,85,Pune"
name, marks, city = line.split(",")
print(f"{name} ({city}) ne {int(marks) + 5} marks paaye (grace ke saath)")

print("12345".isdigit(), "12a45".isdigit())
print("Aarav".isalpha(), "aarav".capitalize())

# Slicing ✂️
s = "PYTHONISTA"
print(s[0:6], s[6:], s[:3], s[-3:], s[::2], s[::-1])
```

**Output:**
```
'Hello Bhai!! Kal CRICKET khelne chalein?'
hello bhai!! kal cricket khelne chalein?
Hello Bhai! Kal CRICKET khelne chalein?
5
17
True True
['Hello', 'Bhai!!', 'Kal', 'CRICKET', 'khelne', 'chalein?']
6 words
Hello-Bhai!!-Kal-CRICKET-khelne-chalein?
Rahul (Pune) ne 90 marks paaye (grace ke saath)
True False
True Aarav
PYTHON ISTA PYT STA PTOIT ATSINOHTYP
```

### 🐛 Bug dhundho

```python
name = "  priya sharma "
name.strip().title()
print(f"Welcome {name}!")
```

Output aaya `Welcome   priya sharma !`. Kyun? Strings immutable hain: `.strip().title()` ne **naya** string banaya aur use kisi variable me rakha hi nahi. Fix: `name = name.strip().title()` ✅

### 🧪 Khud karo (Mission)

- [ ] User se ek sentence lo. Print karo: total words, total characters (spaces ke bina), aur sabse lamba word. Hint: `max(words, key=len)`
- [ ] **Email checker:** email lo aur batao valid lagta hai ya nahi: ek `@` ho (`.count("@") == 1`), `@` ke baad `.` ho, aur space na ho
- [ ] **Palindrome checker:** `"Nitin"`, `"A man a plan a canal Panama"` jaise sentences ke liye `True` aaye. Hint: pehle lower karo, spaces hatao, phir `s == s[::-1]`
- [ ] 🌶️ **Initials banao:** `"sachin ramesh tendulkar"` → `"S.R.T."` (ek line me, `join` + comprehension se)

> 💡 **Pro tip:** Loop me `result = result + word` karke bada string banana slow hota hai (har baar naya string banta hai). Pro log list me jodte hain aur end me `"".join(parts)` karte hain. Interview me ye poochha jaata hai!

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH05 1 "string methods aur slicing"` 🔥

---

## 📅 Day 2: Files ki diary: pathlib, open aur with 📓

### 📖 Samjho

**File** = disk pe rakhi diary. Program band ho jaaye, laptop restart ho jaaye, data wahin rahega.

File ke saath kaam ke 3 step hote hain: **kholo → padho/likho → band karo**. Band karna bhool gaye to data adhoora likha reh sakta hai (jaise diary khuli chhod di aur baarish aa gayi 🌧️).

Isliye Python me hamesha **`with`** use karte hain. `with` block khatam hote hi file **apne aap band** ho jaati hai, error aaye tab bhi. Ise **context manager** kehte hain.

```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Hello\n")
# yahan pahunchte hi file band ✅
```

**Modes** (file kaise kholni hai):

| Mode | Matlab | File nahi hai to? | Purana data? |
|---|---|---|---|
| `"r"` | Read (default) | ❌ `FileNotFoundError` | Safe |
| `"w"` | Write | Nayi bana dega | ⚠️ **Poora mita dega** |
| `"a"` | Append (aakhri me jodo) | Nayi bana dega | Safe, neeche judta hai |
| `"x"` | Exclusive create | Nayi banayega | Pehle se hai to error |
| `"rb"`/`"wb"` | Binary (images, PDF) | | |

⚠️ **`encoding="utf-8"` hamesha likho.** Windows ka default encoding alag hota hai, aur Hindi text ya emoji 😄 likhte hi `UnicodeEncodeError` aa sakta hai.

**pathlib** = files aur folders ke paths ka modern tareeka. `Path` object me `/` operator se path jodte hain, Windows aur Linux dono pe sahi chalta hai:

```python
from pathlib import Path
p = Path("data") / "2026" / "notes.txt"   # data/2026/notes.txt
```

| pathlib | Kaam |
|---|---|
| `p.exists()` | Hai ya nahi? |
| `p.name`, `p.stem`, `p.suffix` | `notes.txt`, `notes`, `.txt` |
| `p.parent` | Folder (`data/2026`) |
| `p.mkdir(parents=True, exist_ok=True)` | Folder banao (pehle se hai to chup raho) |
| `p.read_text(encoding="utf-8")` | Shortcut: poori file padho |
| `p.write_text(text, encoding="utf-8")` | Shortcut: poori file likho |
| `p.iterdir()`, `p.glob("*.txt")` | Folder ke andar ki files |

**Padhne ke tareeke:**
- `f.read()` → poori file ek string me (chhoti file ke liye theek)
- `for line in f:` → ek-ek line (badi 10 GB log file ke liye bhi safe, memory me poori nahi aati)
- `f.readlines()` → saari lines ki list

### 💻 Code karo

`projects/ch05/diary.py`:

```python
from pathlib import Path

folder = Path("diary")
folder.mkdir(exist_ok=True)
file = folder / "notes.txt"

# "w" = naya likho (purana mita do)
with open(file, "w", encoding="utf-8") as f:
    f.write("Day 1: Python seekha 🐍\n")
    f.write("Day 2: Loops samjhe 🔁\n")

# "a" = append (aakhri me jodo)
with open(file, "a", encoding="utf-8") as f:
    f.write("Day 3: Files ka jaadu 📁\n")

# Poora ek saath padho
text = file.read_text(encoding="utf-8")
print(text, end="")

# Line by line padho (badi files ke liye best)
with open(file, encoding="utf-8") as f:
    for i, line in enumerate(f, start=1):
        print(i, line.strip())   # strip() se aakhri \n hata diya

print(file.exists(), file.name, file.suffix, file.stem)
for p in folder.glob("*.txt"):
    print("Found:", p.name)
```

**Output:**
```
Day 1: Python seekha 🐍
Day 2: Loops samjhe 🔁
Day 3: Files ka jaadu 📁
1 Day 1: Python seekha 🐍
2 Day 2: Loops samjhe 🔁
3 Day 3: Files ka jaadu 📁
True notes.txt .txt notes
Found: notes.txt
```

### 🐛 Bug dhundho

```python
for day in ["Mon", "Tue", "Wed"]:
    with open("log.txt", "w") as f:
        f.write(day + "\n")
print(open("log.txt").read())
```

Sirf `Wed` print hua. Kyun? `"w"` mode har baar file **mita ke** naya likhta hai. Fix: `"a"` use karo, ya file loop ke **bahar** ek baar kholo. Aur `encoding="utf-8"` bhi jodo. ✅

### 🧪 Khud karo (Mission)

- [ ] `todo.txt` banao. Program user se 3 tasks le aur append mode me file me jode. Dobara chalao: purane tasks bhi rehne chahiye
- [ ] Ek program jo `todo.txt` padh ke numbered list print kare: `1. Buy milk`
- [ ] **Word counter:** koi bhi `.txt` file padho, total lines, words, aur sabse zyada aane wale 3 words print karo. Hint: `collections.Counter(words).most_common(3)`
- [ ] 🌶️ Ek folder me 5 files banao (`file1.txt` ... `file5.txt`), phir `glob` se dhoondh ke saari files ka total size print karo (`p.stat().st_size`)

> 💡 **Fun fact:** Linux me "sab kuch file hai": keyboard, screen, network connection bhi! Isliye file handling har programmer ka basic hathiyaar hai. 🗡️

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH05 2 "files, with, pathlib"` 🔥

---

## 📅 Day 3: CSV aur JSON: data ki do sabse famous bhashayein 🗂️

### 📖 Samjho

**CSV (Comma Separated Values)** = Excel jaisi table, lekin plain text me. Har line ek row, commas se columns alag.

```
date,amount,category
2026-12-01,120,food
```

**JSON (JavaScript Object Notation)** = Python ke dict/list jaisa dikhta hai. Internet ki **common bhasha**: har API (Swiggy, IRCTC, UPI, Claude) JSON bhejti aur leti hai.

```json
{"user": "Priya", "budget": 5000, "tags": ["food", "travel"], "premium": true, "coupon": null}
```

| Python | JSON |
|---|---|
| `dict` | object `{}` |
| `list`, `tuple` | array `[]` |
| `str` | string (sirf **double quotes** `"`) |
| `int`, `float` | number |
| `True` / `False` | `true` / `false` |
| `None` | `null` |

**4 functions yaad karo** (`s` wale = **string** ke saath, bina `s` = **file** ke saath):

| Function | Kya karta hai |
|---|---|
| `json.dumps(obj)` | Python → JSON **string** |
| `json.loads(text)` | JSON string → Python |
| `json.dump(obj, f)` | Python → JSON **file** |
| `json.load(f)` | JSON file → Python |

Useful options: `indent=2` (sundar formatting), `ensure_ascii=False` (Hindi/emoji as-it-is likho, `\u0939` jaisa kachra nahi).

**CSV vs JSON kab?**
- Flat table (same columns har row me) → **CSV**. Excel/Pandas me seedha khulta hai.
- Nested data (list ke andar dict ke andar list) → **JSON**.

**JSONL (JSON Lines)** = har line ek alag JSON object. LLM ki duniya me bahut use hota hai: fine-tuning datasets, eval sets, batch requests sab `.jsonl` me hote hain (Level 3-4 me milega). Fayda: 1 crore lines ho to bhi ek-ek line padh sakte ho.

```
{"question": "2+2?", "answer": "4"}
{"question": "Capital of India?", "answer": "New Delhi"}
```

⚠️ **CSV se sab kuch `str` aata hai.** `"120"` ko `int()` karna padega. JSON numbers ko number hi rakhta hai.
⚠️ CSV file kholte waqt `newline=""` do, warna Windows pe har row ke beech khaali line aa sakti hai.

### 💻 Code karo

`projects/ch05/csv_json_demo.py`:

```python
import csv
import json
from pathlib import Path

expenses = [
    {"date": "2026-12-01", "amount": 120, "category": "food", "note": "Vada pav + chai"},
    {"date": "2026-12-02", "amount": 450, "category": "travel", "note": "Ola to office"},
    {"date": "2026-12-02", "amount": 80, "category": "food", "note": "Samosa party"},
]

# ---- CSV likho ----
with open("expenses.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["date", "amount", "category", "note"])
    writer.writeheader()
    writer.writerows(expenses)
print(Path("expenses.csv").read_text(encoding="utf-8"), end="")

# ---- CSV padho ----
total = 0
with open("expenses.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        total += int(row["amount"])     # ⚠️ CSV se sab str aata hai
print("Total:", total)

# ---- JSON file likho + padho ----
data = {"user": "Priya", "budget": 5000, "expenses": expenses}
with open("expenses.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

with open("expenses.json", encoding="utf-8") as f:
    loaded = json.load(f)
print(type(loaded), loaded["user"], len(loaded["expenses"]))
print(loaded["expenses"][1]["note"])

# ---- String <-> JSON ----
print(json.dumps({"ok": True, "items": None, "price": 9.5}))
back = json.loads('{"name": "Ravi", "marks": [90, 85]}')
print(back["marks"][0] + 1)

# ---- JSONL: har line ek object ----
with open("qa.jsonl", "w", encoding="utf-8") as f:
    for q, a in [("2+2?", "4"), ("Capital of India?", "New Delhi")]:
        f.write(json.dumps({"question": q, "answer": a}) + "\n")
with open("qa.jsonl", encoding="utf-8") as f:
    rows = [json.loads(line) for line in f]
print(rows[1]["answer"], "| total rows:", len(rows))
```

**Output:**
```
date,amount,category,note
2026-12-01,120,food,Vada pav + chai
2026-12-02,450,travel,Ola to office
2026-12-02,80,food,Samosa party
Total: 650
<class 'dict'> Priya 3
Ola to office
{"ok": true, "items": null, "price": 9.5}
91
New Delhi | total rows: 2
```

Ab `expenses.json` VS Code me kholo. `indent=2` ki wajah se ekdum saaf dikhega. 😍

### 🐛 Bug dhundho

```python
import json
text = "{'name': 'Ravi'}"
print(json.loads(text))
```

`json.JSONDecodeError: Expecting property name enclosed in double quotes`. JSON me **sirf double quotes** chalte hain. Ye Python dict jaisa dikhta hai, JSON nahi. Fix: `'{"name": "Ravi"}'` ✅ (LLM se JSON maangoge tab bhi ye galti dikhegi, isliye Level 2 me "structured outputs" seekhenge.)

### 🧪 Khud karo (Mission)

- [ ] Apne 5 doston ka data (naam, city, birthday) ek list of dicts me banao, `friends.json` me save karo, phir load karke sirf naam print karo
- [ ] Wahi data `friends.csv` me likho. Excel/Google Sheets me khol ke dekho
- [ ] `expenses.csv` padh ke **category-wise total** nikalo: `{'food': 200, 'travel': 450}`. Hint: `dict.get(key, 0)`
- [ ] 🌶️ Ek `settings.json` banao (`{"theme": "dark", "font_size": 14}`). Program use load kare, font_size 2 badhaye, aur wapas save kare. 3 baar chalao, 20 hona chahiye

> 💡 **Pro tip:** Jab bhi API ka JSON response samajh na aaye, `print(json.dumps(data, indent=2, ensure_ascii=False))` karo. Ulajha hua JSON turant padhne layak ho jaata hai. Ye trick roz kaam aayegi. 🔍

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH05 3 "CSV, JSON, JSONL"` 🔥

---

## 📅 Day 4: Errors ko pakdo: try / except / else / finally 🥅

### 📖 Samjho

**Exception** = program chalte waqt aayi musibat. Agar koi pakde nahi, to program **crash** ho jaata hai aur traceback print hota hai.

Socho cricket me fielder 🏏: ball (error) aayi, catch kar liya (`except`) to match chalta raha. Catch chhoot gaya to boundary (crash).

```python
try:
    # risky kaam (yahan error aa sakta hai)
except SomeError:
    # error aaya to ye karo
else:
    # error NAHI aaya to ye karo
finally:
    # hamesha karo (file band karna, connection band karna)
```

**Common exceptions:**

| Exception | Kab aata hai | Example |
|---|---|---|
| `ValueError` | Type sahi, value galat | `int("abc")` |
| `TypeError` | Galat type | `"5" + 5` |
| `ZeroDivisionError` | 0 se bhaag | `10 / 0` |
| `KeyError` | Dict me key nahi | `d["missing"]` |
| `IndexError` | List me utna index nahi | `[1, 2][5]` |
| `FileNotFoundError` | File nahi mili | `open("nahi.txt")` |
| `json.JSONDecodeError` | JSON kharab | `json.loads("{bad")` |

**Golden rules:**
1. **Specific exception pakdo.** `except ValueError:` ✅. Khaali `except:` ya `except Exception: pass` ❌. Wo saare bugs (spelling mistakes bhi) chupa deta hai, jaise smoke alarm ki battery nikaal dena. 🔕
2. `try` block chhota rakho: sirf wo line jisme error ki ummeed hai.
3. `as e` se error ka message milta hai: `except ValueError as e: print(e)`.

**`raise`** = khud error phenko. Jab function ko galat input mile, chup-chaap galat answer dene se behtar hai saaf error dena.

```python
if amount <= 0:
    raise ValueError("Amount positive hona chahiye")
```

**Custom exception** = apni khud ki error type. Bas `Exception` se ek class banao (class ka detail agle chapter me):

```python
class InsufficientBalanceError(Exception):
    pass
```

Fayda: caller specific error pakad sakta hai (`except InsufficientBalanceError`), aur code padhne wale ko turant samajh aata hai kya galat hua.

**Traceback padhna:** neeche se upar. **Last line** = error type + message. Uske upar wali lines = kis file ki kis line pe hua.

### 💻 Code karo

`projects/ch05/errors_demo.py`:

```python
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("❌ Zero se divide nahi kar sakte")
        return None
    except TypeError as e:
        print("❌ Type galat:", e)
        return None
    else:
        print("✅ Divide ho gaya")
        return result
    finally:
        print("🔚 finally hamesha chalta hai")

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide(10, "2"))
```

**Output:**
```
✅ Divide ho gaya
🔚 finally hamesha chalta hai
5.0
❌ Zero se divide nahi kar sakte
🔚 finally hamesha chalta hai
None
❌ Type galat: unsupported operand type(s) for /: 'int' and 'str'
🔚 finally hamesha chalta hai
None
```

Dekha? `return` ke baad bhi `finally` chala. Isliye cleanup (file/DB connection band karna) wahin karte hain.

**Ab raise + custom exception** (UPI wallet 💳):

```python
class InsufficientBalanceError(Exception):
    """Jab wallet me paise kam hon."""


def pay(balance, amount):
    if amount <= 0:
        raise ValueError(f"Amount positive hona chahiye, mila: {amount}")
    if amount > balance:
        raise InsufficientBalanceError(f"Balance ₹{balance}, lekin ₹{amount} chahiye")
    return balance - amount


for amt in [200, 0, 5000]:
    try:
        left = pay(1000, amt)
    except InsufficientBalanceError as e:
        print("💸", e)
    except ValueError as e:
        print("⚠️", e)
    else:
        print(f"✅ Paid ₹{amt}, bacha ₹{left}")
```

**Output:**
```
✅ Paid ₹200, bacha ₹800
⚠️ Amount positive hona chahiye, mila: 0
💸 Balance ₹1000, lekin ₹5000 chahiye
```

**Real pattern: user se number lo jab tak sahi na de** (ye `input()` use karta hai, khud chala ke dekho):

```python
def ask_number(prompt):
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print(f"'{text}' number nahi hai bhai, dobara try karo 🙏")

amount = ask_number("Amount: ")
print("Mila:", amount)
```

**Real pattern: JSON file safely load karo:**

```python
import json

def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return default                      # pehli baar chala rahe ho, koi baat nahi
    except json.JSONDecodeError as e:
        print(f"⚠️ {path} kharab hai (line {e.lineno}), khaali se shuru kar rahe hain")
        return default

print(load_json("missing.json", []))
with open("broken.json", "w", encoding="utf-8") as f:
    f.write('{"a": 1,,}')
print(load_json("broken.json", {}))
```

**Output:**
```
[]
⚠️ broken.json kharab hai (line 1), khaali se shuru kar rahe hain
{}
```

### 🐛 Bug dhundho

```python
try:
    marks = int(input("Marks: "))
    pecentage = marks / 500 * 100
    print(percentage)
except:
    print("Number daalo!")
```

User ne `450` daala, phir bhi "Number daalo!" aaya. 🤔 Asli bug: `pecentage` ki spelling galat, to `NameError` aaya, aur khaali `except:` ne use bhi pakad ke jhooth bol diya. Fix: `except ValueError:` likho. Tab `NameError` saaf dikhega aur tum spelling theek kar paoge. ✅

### 🧪 Khud karo (Mission)

- [ ] **Safe calculator:** do numbers aur operator (`+ - * /`) lo. `ValueError` (number nahi) aur `ZeroDivisionError` dono handle karo. Galat operator pe `raise ValueError("Unknown operator")`
- [ ] **Age validator:** `get_age()` function jo 0-120 ke bahar ki age pe `ValueError` raise kare. Caller usse pakde aur dobara pooche
- [ ] Ek list `[10, "5", None, 0, 4]` me har item se `100 / int(item)` karo. Har error ka type print karo aur loop chalta rahe
- [ ] 🌶️ `class InvalidCategoryError(Exception)` banao. `add_expense(category)` sirf `{"food", "travel", "bills", "fun"}` allow kare, baaki pe ye error raise kare with allowed list in message

> 💡 **Pro tip:** LLM APIs ke saath tumhe roz errors milenge: timeout, rate limit (429), server busy (529/503), kharab JSON. Production AI code ka aadha hissa yahi `try/except` + retry hota hai. Ye chapter LLM engineering ki neev hai! 🧱

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH05 4 "try except raise custom exceptions"` 🔥

---

## 📅 Day 5: datetime aur argparse: asli CLI tool ki taiyari 🛠️

### 📖 Samjho

**datetime module** = dates aur time ka hisaab. Expense kab hua, bill kab due hai, streak kitne din ki hai.

| Cheez | Kya hai | Example |
|---|---|---|
| `date(2026, 12, 14)` | Sirf date | `2026-12-14` |
| `datetime(2026, 12, 14, 18, 30)` | Date + time | `2026-12-14 18:30:00` |
| `date.today()`, `datetime.now()` | Abhi ki date/time | |
| `timedelta(days=7)` | Time ka gap | `+ 7 din` |
| `d.strftime(format)` | Date → **string** (f = format) | `"14 Dec 2026"` |
| `datetime.strptime(text, format)` | String → **date** (p = parse) | |
| `d.isoformat()` / `date.fromisoformat(s)` | Standard format `YYYY-MM-DD` | JSON me save karne ke liye best |

Format codes: `%d` din, `%m` mahina (number), `%b` mahina (Dec), `%Y` saal, `%H:%M` ghanta:minute, `%A` weekday.

**Yaad rakhne ki trick:** strf**t**ime = **t**o string, strp**t**ime = **p**arse (string se date). 😉

**argparse** = command-line arguments samajhne wala. Professional tools aise chalte hain:

```bash
python expense.py add 250 food --note "Biryani"
python expense.py list --category travel
python expense.py summary
```

- **Positional argument** (`amount`, `category`): zaroori, order se pehchaane jaate hain.
- **Optional argument** (`--note`): `--` se shuru, default value ho sakti hai.
- **Subcommands** (`add`, `list`, `summary`): ek tool, kai kaam. Jaise `git add`, `git commit`.
- `type=float` dene se argparse khud convert karta hai, aur galat value pe saaf error deta hai.
- `--help` free me milta hai! 🎁

### 💻 Code karo

**datetime:**

```python
from datetime import date, datetime, timedelta

d = date(2026, 12, 14)
print(d, d.year, d.month, d.day)
print(d.strftime("%d %b %Y"), d.strftime("%A"))

dt = datetime.strptime("25-12-2026 18:30", "%d-%m-%Y %H:%M")
print(dt, "|", dt.isoformat())

print("30 din baad:", d + timedelta(days=30))
exam = date(2027, 3, 1)
print((exam - d).days, "din bache exam me 📚")

# JSON me date ko string bana ke rakho, wapas lao
saved = d.isoformat()
print(type(saved).__name__, saved, date.fromisoformat(saved) == d)
```

**Output:**
```
2026-12-14 2026 12 14
14 Dec 2026 Monday
2026-12-25 18:30:00 | 2026-12-25T18:30:00
30 din baad: 2027-01-13
77 din bache exam me 📚
str 2026-12-14 True
```

**argparse:**

```python
import argparse

parser = argparse.ArgumentParser(prog="expense", description="💸 Mera expense tracker")
sub = parser.add_subparsers(dest="command", required=True)

add_p = sub.add_parser("add", help="naya kharcha jodo")
add_p.add_argument("amount", type=float)
add_p.add_argument("category")
add_p.add_argument("--note", default="")

list_p = sub.add_parser("list", help="kharche dikhao")
list_p.add_argument("--category")

# Asli CLI me: args = parser.parse_args()  (terminal se aata hai)
# Demo ke liye list pass kar rahe hain:
args = parser.parse_args(["add", "250", "food", "--note", "Biryani"])
print(args)
print(args.command, args.amount, args.category, args.note)

args2 = parser.parse_args(["list", "--category", "travel"])
print(args2)
```

**Output:**
```
Namespace(command='add', amount=250.0, category='food', note='Biryani')
add 250.0 food Biryani
Namespace(command='list', category='travel')
```

Ab asli file me `parser.parse_args()` (bina list) likho aur terminal se chalao: `python cli.py --help`, `python cli.py add abc food`. Dekho argparse kitni pyaari error deta hai. 😄

### 🧪 Khud karo (Mission)

- [ ] **Birthday countdown:** apni birth date lo (`"15-08-2008"` format), `strptime` se parse karo, aur batao agli birthday me kitne din bache hain
- [ ] **Greeting CLI:** `python greet.py Priya --times 3 --shout` → 3 baar greeting, `--shout` pe UPPERCASE. Hint: `action="store_true"`
- [ ] **Log timestamp:** ek function `log(msg)` jo `log.txt` me `[2026-12-14 18:30:05] msg` format me append kare
- [ ] 🌶️ `datetime.now()` aur `date.today()` dono print karo, phir ek "streak calculator" banao: dates ki list `["2026-12-10", "2026-12-11", "2026-12-12", "2026-12-14"]` me se latest consecutive streak nikalo (answer: 1, kyunki 13 miss hua)

> 💡 **Pro tip:** Dates ko hamesha **ISO format** (`2026-12-14`) me save karo. Ye sort bhi sahi hota hai (string sort = date sort) aur har language/database samajhti hai. `14/12/26` jaise formats me US wale mahina-din ulta padhte hain! 🇺🇸🤯

✅ **Day 5 done?** → `python tracker/progress.py log L1-CH05 5 "datetime aur argparse"` 🔥

---

## 📝 Complete Revision Notes

> Exam ya interview se pehle sirf ye padho, poora chapter revise ho jayega. 📚

### 1. Strings
- **String:** characters ka immutable sequence. Index 0 se, negative index peeche se (`s[-1]` aakhri).
- **Slicing:** `s[start:stop:step]`, `stop` shaamil nahi. `s[::-1]` = ulta.
- **Immutable:** methods naya string dete hain. `s = s.strip()` likhna padta hai.
- **Key methods:** `strip`, `lower/upper/title/capitalize`, `replace`, `split`, `join`, `find` (-1 agar nahi), `count`, `startswith/endswith`, `isdigit/isalpha`.
- `split()` bina argument = kisi bhi whitespace pe todo, khaali tukde hatao.
- `"sep".join(list_of_str)` = jodo. Bade strings banane ka fast tareeka.
- Escape: `\n`, `\t`, `\\`. Raw string `r"..."`. Multi-line `"""..."""`.

### 2. Files
- **Pattern:** `with open(path, mode, encoding="utf-8") as f:` → block khatam, file band (error pe bhi).
- **Modes:** `r` (read, default), `w` (overwrite ⚠️), `a` (append), `x` (sirf nayi), `b` (binary).
- **Padhna:** `f.read()` (poora), `for line in f` (line by line, memory safe), `f.readlines()` (list).
- **Likhna:** `f.write(text)` khud `\n` nahi lagata.
- **pathlib:** `Path("a") / "b.txt"`, `.exists()`, `.name/.stem/.suffix/.parent`, `.mkdir(parents=True, exist_ok=True)`, `.read_text()/.write_text()`, `.glob("*.txt")`.

### 3. CSV
- `csv.DictWriter(f, fieldnames=[...])` → `writeheader()`, `writerows(list_of_dicts)`.
- `csv.DictReader(f)` → har row ek dict. **Values hamesha `str`**.
- File kholte waqt `newline=""`.

### 4. JSON
- Python ↔ JSON: `dict↔object`, `list↔array`, `True↔true`, `None↔null`, strings sirf `"double quotes"`.
- `dumps/loads` = string, `dump/load` = file.
- `indent=2` sundar, `ensure_ascii=False` Hindi/emoji ke liye.
- **JSONL:** har line ek JSON. LLM datasets/batches ka standard.

### 5. Exceptions
- `try` → risky code; `except X as e` → error X aaya; `else` → error nahi aaya; `finally` → hamesha.
- Specific exception pakdo; khaali `except:` bugs chupata hai.
- `raise ValueError("msg")` = khud error phenko.
- Custom: `class MyError(Exception): pass`.
- Traceback: **neeche se padho**, last line = type + message.

### 6. datetime
- `date`, `datetime`, `timedelta`, `date.today()`, `datetime.now()`.
- `strftime` (date → string), `strptime` (string → date). Codes: `%d %m %Y %H %M %b %A`.
- Save: `d.isoformat()`, load: `date.fromisoformat(s)`.
- Do dates ka farak = `timedelta`; `.days` se din.

### 7. argparse
- `ArgumentParser` → `add_argument("pos")`, `add_argument("--opt", default=..., type=...)`.
- Flags: `action="store_true"`.
- Subcommands: `parser.add_subparsers(dest="command", required=True)` → `sub.add_parser("add")`.
- `parser.parse_args()` terminal se padhta hai; testing me list pass kar sakte ho.

### 📋 Cheat-sheet

| Kaam | Code |
|---|---|
| Text saaf karo | `text.strip().lower()` |
| Words me todo | `text.split()` |
| List ko jodo | `", ".join(items)` |
| File likho (safe) | `with open(p, "w", encoding="utf-8") as f: f.write(s)` |
| File jodo | mode `"a"` |
| Chhoti file padho | `Path(p).read_text(encoding="utf-8")` |
| Badi file padho | `for line in f:` |
| Folder banao | `Path(d).mkdir(parents=True, exist_ok=True)` |
| CSV padho | `csv.DictReader(f)` |
| JSON save | `json.dump(obj, f, indent=2, ensure_ascii=False)` |
| JSON load | `json.load(f)` |
| String → JSON | `json.loads(s)` |
| Error pakdo | `try: ... except ValueError as e: ...` |
| Error phenko | `raise ValueError("...")` |
| Date → string | `d.strftime("%d %b %Y")` |
| String → date | `datetime.strptime(s, "%d-%m-%Y")` |
| CLI args | `argparse.ArgumentParser()` |

### ⚠️ Common galtiyan
1. `s.upper()` likh ke assign na karna (strings immutable hain).
2. `"w"` mode se purana data mita dena jab append karna tha.
3. `encoding="utf-8"` bhoolna → Windows pe emoji/Hindi pe crash.
4. CSV ki values ko number samajh lena (sab `str` hain).
5. JSON me single quotes, `True`, `None` likhna (JSON me `"`, `true`, `null`).
6. `dump` vs `dumps` mix karna.
7. Khaali `except:` ya `except Exception: pass` se bugs chupana.
8. Bahut bada `try` block, jisse pata hi na chale error kahan se aaya.
9. Dates ko `"14/12/26"` jaise ambiguous format me save karna.

### 🔑 Yaad rakhne wali 5 baatein
1. Strings immutable: har method naya string deta hai.
2. File = hamesha `with` + `encoding="utf-8"`.
3. JSON internet ki bhasha hai: `dump/load` file, `dumps/loads` string.
4. Specific exception pakdo, khaali `except` kabhi nahi.
5. Dates ISO format me save karo; strftime = to string, strptime = parse.

---

## 🧠 Quiz Time

**Q1.** Output kya hoga?
```python
s = "chai-samosa-jalebi"
print(s.split("-")[1].upper(), s[::-1][:3])
```
<details><summary>Answer dekho 👀</summary>

`SAMOSA ibe`. `split("-")` se `['chai', 'samosa', 'jalebi']`, index 1 = `samosa`. Ulta string `"ibelaj-..."` ke pehle 3 characters `ibe`.
</details>

**Q2.** `"w"` aur `"a"` mode me kya fark hai?
<details><summary>Answer dekho 👀</summary>

`"w"` file ko khaali karke naya likhta hai (purana data gaya). `"a"` purane data ke neeche jodta hai. Dono file na ho to nayi bana dete hain.
</details>

**Q3.** `with open(...)` use karne ka sabse bada fayda?
<details><summary>Answer dekho 👀</summary>

Block khatam hote hi file **apne aap band** ho jaati hai, beech me error aaye tab bhi. Data corrupt/adhoora nahi rehta, aur file handles leak nahi hote.
</details>

**Q4.** Output kya hoga?
```python
import json
print(json.dumps({"active": True, "coupon": None}))
```
<details><summary>Answer dekho 👀</summary>

`{"active": true, "coupon": null}`. Python ka `True` → JSON `true`, `None` → `null`.
</details>

**Q5.** Output kya hoga?
```python
def f():
    try:
        return "try"
    finally:
        print("finally")
print(f())
```
<details><summary>Answer dekho 👀</summary>

Pehle `finally`, phir `try`. `return` se pehle `finally` zaroor chalta hai.
</details>

**Q6.** 🐛 Bug dhundho:
```python
import csv
total = 0
with open("marks.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        total += row["marks"]
```
<details><summary>Answer dekho 👀</summary>

`TypeError: unsupported operand type(s) for +=: 'int' and 'str'`. CSV se `row["marks"]` string aata hai. Fix: `total += int(row["marks"])`.
</details>

**Q7.** `strftime` aur `strptime` me kya fark hai?
<details><summary>Answer dekho 👀</summary>

`strftime`: date/datetime object → string (format karo). `strptime`: string → datetime object (parse karo).
</details>

**Q8.** Khaali `except:` kyun kharab hai?
<details><summary>Answer dekho 👀</summary>

Wo **har** error pakad leta hai: spelling mistakes (`NameError`), programming bugs, yahan tak ki Ctrl+C (`KeyboardInterrupt`) bhi. Asli bug chup jaata hai aur debugging mushkil ho jaati hai. Specific exception pakdo.
</details>

---

## 👾 Boss Fight: 💸 CLI Expense Tracker (functions version)

**Mission:** Ek command-line tool banao jo tumhare roz ke kharche JSON file me save kare, aur report de. Ye tool agle 2 chapters me upgrade hoga (Ch06 me classes, Ch07 me tests + packaging), isliye saaf code likho!

**Folder:** `projects/expense-tracker/`

**Commands jo chalne chahiye:**

```bash
python expense.py add 120 food --note "Vada pav"
python expense.py add 450 travel --date 2026-12-02
python expense.py list
python expense.py list --category food
python expense.py summary
python expense.py delete 2
```

**Starter skeleton** (TODO khud bharo):

```python
"""💸 CLI Expense Tracker: functions version."""
import argparse
import json
from datetime import date
from pathlib import Path

DATA_FILE = Path(__file__).parent / "expenses.json"
CATEGORIES = {"food", "travel", "bills", "shopping", "fun", "other"}


class InvalidExpenseError(Exception):
    """Galat amount/category/date ke liye."""


def load_expenses(path=DATA_FILE):
    """File nahi hai to [] do; kharab JSON pe warning + []."""
    # TODO: Day 4 wala load_json pattern


def save_expenses(expenses, path=DATA_FILE):
    # TODO: json.dump with indent=2, ensure_ascii=False


def add_expense(expenses, amount, category, note="", on=None):
    if amount <= 0:
        raise InvalidExpenseError("Amount 0 se zyada hona chahiye")
    category = category.strip().lower()
    if category not in CATEGORIES:
        raise InvalidExpenseError(f"Category {category!r} galat. Allowed: {sorted(CATEGORIES)}")
    on = on or date.today().isoformat()
    date.fromisoformat(on)                     # galat date pe ValueError
    next_id = max((e["id"] for e in expenses), default=0) + 1
    expenses.append({"id": next_id, "date": on, "amount": amount,
                     "category": category, "note": note})
    return next_id


def summary(expenses):
    """Category-wise total dict lautao."""
    # TODO


def main():
    parser = argparse.ArgumentParser(description="💸 Expense Tracker")
    # TODO: add / list / summary / delete subcommands
    args = parser.parse_args()
    expenses = load_expenses()
    try:
        ...  # TODO: command ke hisaab se function chalao, phir save_expenses()
    except (InvalidExpenseError, ValueError) as e:
        print(f"❌ {e}")


if __name__ == "__main__":
    main()
```

**Steps:**
1. `load_expenses` aur `save_expenses` poore karo (Day 3 + Day 4).
2. `argparse` me 4 subcommands: `add` (amount `type=float`, category, `--note`, `--date`), `list` (`--category`), `summary`, `delete` (id `type=int`).
3. `list` ko table jaisa print karo: `#  Date        Amount   Category  Note` (f-string width: `f"{amount:>8.2f}"`).
4. `summary` me category-wise total, grand total, aur sabse mehenga kharcha.
5. `delete` me id na mile to saaf message, crash nahi.
6. `README.md` likho: kya karta hai, kaise chalana hai, 3 example commands.

**Done ki pehchaan (acceptance criteria):**
- [ ] Program band karke dobara chalao, purane expenses wahi milte hain (JSON me save)
- [ ] `add abc food` jaisi galat input pe crash nahi, saaf message aata hai
- [ ] Galat category pe allowed categories ki list dikhti hai
- [ ] `expenses.json` haath se kharab karo (ek comma hata do): program warning de, crash na kare
- [ ] Hindi/emoji wala note (`"चाय ☕"`) sahi save aur print hota hai
- [ ] Har function ka ek kaam, aur har function pe docstring
- [ ] `--help` sab commands dikhata hai

**🌶️ Bonus:**
- `export --csv expenses.csv` command jo CSV me export kare (Excel me khole)
- `summary --month 2026-12` sirf us mahine ka hisaab
- Monthly budget `settings.json` me rakho; budget ka 80% cross ho to ⚠️ warning

> Project ko `projects/expense-tracker/` me rakho, README likho, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Python strings mutable hain ya immutable? Fayda? | Immutable. Safe (koi aur badal nahi sakta), hashable (dict keys ban sakte hain), aur cache ho sakte hain. |
| Bade string ko loop me `+` se jodna kyun slow hai? | Har `+` naya string banata hai aur purana copy hota hai (O(n²) tak). List me jodo, end me `"".join()` (O(n)). |
| `with` statement kya karta hai? | Context manager: enter pe resource kholta, exit pe band karta (error pe bhi). Files, DB connections, locks me use. |
| `read()`, `readline()`, `readlines()` me fark? | Poori file string me / ek line / saari lines ki list. Badi files ke liye `for line in f` best (lazy, memory safe). |
| `json.dump` vs `json.dumps`? | `dump` file me likhta hai, `dumps` string return karta hai. Same `load`/`loads`. |
| `try/except/else/finally` me `else` kab chalta hai? | Jab `try` me koi exception nahi aaya. Success wala code `try` me rakhne se behtar `else` me rakhna (galti se uske errors na pakde jaayein). |
| Exception aur error code (return -1) me kya behtar hai? | Python me exceptions: ignore nahi ho sakte, message ke saath aate hain, call stack me upar tak ja sakte hain. |
| CSV vs JSON vs JSONL kab? | Flat table → CSV; nested data/API → JSON; bade datasets/streaming/LLM fine-tune data → JSONL (line by line process). |

---

## 🌍 Real Duniya me

- **LLM APIs = JSON:** Claude/OpenAI ko request JSON me jaati hai, jawab JSON me aata hai. Level 2 me tum `json.loads` se LLM ka structured output parse karoge.
- **Datasets = JSONL:** Fine-tuning data, eval sets, batch API requests: sab `.jsonl`. Ek line = ek example.
- **Text cleaning:** RAG (Level 3) me PDFs se nikla text gandha hota hai: extra spaces, broken lines, headers. `strip`, `split`, `replace`, `join` hi pehla safai abhiyaan hai. 🧹
- **Error handling:** Production AI services me rate limits (429), timeouts, aur server overload normal hain. Achha engineer har external call ko `try/except` + retry + saaf user message ke saath wrap karta hai.
- **CLI tools:** Companies me internal scripts (data export, DB backup, report generation) argparse/`click`/`typer` wale CLI hote hain. Tumhara expense tracker wahi pattern hai.

---

## 📚 Free Resources

- **Python Tutorial: Input and Output** (files, JSON): https://docs.python.org/3/tutorial/inputoutput.html
- **Python Tutorial: Errors and Exceptions:** https://docs.python.org/3/tutorial/errors.html
- **pathlib docs:** https://docs.python.org/3/library/pathlib.html
- **argparse tutorial (official HOWTO):** https://docs.python.org/3/howto/argparse.html
- **CS50P:** Lecture 3 (Exceptions) aur Lecture 6 (File I/O): https://cs50.harvard.edu/python/
- **Automate the Boring Stuff with Python:** "Reading and Writing Files" aur "Working with CSV Files and JSON Data" chapters: https://automatetheboringstuff.com/
- **Corey Schafer:** "Python Tutorial: File Objects" aur "Working with JSON Data" (YouTube pe search karein)

---

## ✅ Chapter Checklist

- [ ] String methods (`strip`, `split`, `join`, `replace`, `find`) bina dekhe likh sakta hoon
- [ ] Slicing `[start:stop:step]` aur `[::-1]` samajh gaya
- [ ] `with open(..., encoding="utf-8")` aur modes `r/w/a` ka fark pata hai
- [ ] pathlib se path jodna, folder banana, files dhundhna aata hai
- [ ] CSV `DictReader/DictWriter` aur JSON `dump/load/dumps/loads` chala liye
- [ ] JSONL kya hai aur LLM world me kyun use hota hai, pata hai
- [ ] `try/except/else/finally`, `raise`, custom exception likh sakta hoon
- [ ] `datetime`: `strftime`, `strptime`, `timedelta`, ISO format
- [ ] `argparse` subcommands ke saath CLI bana liya
- [ ] Boss Fight (Expense Tracker) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  📁 FILE NINJA  UNLOCKED!  🎉
   +200 XP  ·  Chapter L1-CH05 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH05
git add . && git commit -m "Complete L1-CH05: Strings, Files, JSON aur Errors" && git push
```

## ⏭️ Agle Chapter me...

Tumhare expense tracker me har jagah `expense["amount"]`, `expense["category"]` likhna pad raha hai, aur ek spelling galat (`"ammount"`) to bug. 😩 Kya ho agar `Expense` naam ki apni khud ki **type** bana sako, jiske paas apna data bhi ho aur apne functions bhi? Yahi hai **OOP (Object Oriented Programming)**: blueprint se ghar banana, classes aur objects. FastAPI, PyTorch, LangChain, sab isi pe khade hain! 🏗️

👉 [L1-CH06: OOP: Classes aur Objects](ch06-oop-classes-objects.md)

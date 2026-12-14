# 🏆 L1-CH18: Level 1 Boss Checkpoint

> ⏱️ **Time:** 3 din (2 ghante/din) · 🏅 **Badge:** 🏆 Foundation Finisher · ⭐ **XP:** 3 × 20 + 500 = 560
> 🎯 **Is chapter ke baad tum kar paoge:** Poore Level 1 (Python, Git, Linux, SQL, HTTP/FastAPI, math, DSA, ML, LLM API) ko ek saath revise karna, ek full mock interview dena, real company use cases ka architecture samjhana, aur confidently Level 2 me jaana.
> 📌 **Pehle ye aana chahiye:** Level 1 ke saare chapters, khaas kar [L1-CH14](ch14-dsa-bigo-arrays-hashmaps.md), [L1-CH15](ch15-dsa-two-pointers-sliding-window-binary-search.md), [L1-CH16](ch16-machine-learning-intro.md), [L1-CH17](ch17-pehla-ai-chatbot.md)

---

## 🎬 Kahani: Pre-board ka din 📝

Yaad hai 10th ke pre-boards? Saal bhar alag-alag chapters padhe, alag-alag tests diye. Phir ek din teacher bolti hai: "Kal **poore syllabus** ka paper hai." 😰

Lekin pre-board ka asli maqsad darana nahi tha. Maqsad tha:
1. Pata chale **kya pakka hai, kya kachcha** 🔍
2. Alag chapters ko **jodna** seekho (maths ka formula physics me) 🔗
3. Board exam se pehle **confidence** 💪

Video games me bhi har level ke end me ek **Boss** hota hai jo us level ke saare moves test karta hai. 👾

Ye chapter tumhara pre-board bhi hai aur boss fight bhi. 74 din pehle tumne `print("Hello, World!")` likha tha. Aaj tum ek AI chatbot bana chuke ho. 🤯 Agle 3 din me hum sab kuch revise karenge, alag skills ko ek project me jodenge, ek mock interview denge, aur dekhenge ki asli companies ye sab kaise use karti hain. Is chapter me hum yahi karenge. Ready, player one? 🎮

---

## 📅 Day 1: Recap Part 1: Python aur Developer Tools (CH01-CH11) 🐍🧰

### 📖 Samjho

Pehle khud ko imaandari se judge karo. Har chapter ko **1 se 5** rating do (1 = "kuch yaad nahi", 5 = "kisi ko padha sakta hoon"):

| Chapter | Kya aana chahiye (ek line) | Meri rating |
|---|---|---|
| CH01 Python basics | Variables, types, `input()`, f-strings | ⭐ __ /5 |
| CH02 Decisions & Loops | `if/elif/else`, `for`, `while`, `break/continue` | ⭐ __ /5 |
| CH03 Collections | list/tuple/set/dict, comprehensions | ⭐ __ /5 |
| CH04 Functions & Modules | args, return, `*args/**kwargs`, scope, imports | ⭐ __ /5 |
| CH05 Strings/Files/JSON/Errors | slicing, `pathlib`, `with open`, `json`, `try/except` | ⭐ __ /5 |
| CH06 OOP | class, `__init__`, inheritance, `@dataclass`, dunder methods | ⭐ __ /5 |
| CH07 Pro setup | venv, `.env`, ruff, pytest, logging | ⭐ __ /5 |
| CH08 Git & GitHub | add/commit/branch/merge/PR, conflicts | ⭐ __ /5 |
| CH09 Linux | navigation, pipes, grep, permissions, ssh, cron | ⭐ __ /5 |
| CH10 SQL | SELECT/WHERE/GROUP BY/JOIN, indexes | ⭐ __ /5 |
| CH11 HTTP & FastAPI | methods, status codes, JSON, endpoints, Pydantic | ⭐ __ /5 |

**Rule:** jahan rating ≤ 2 hai, us chapter ka sirf **Revision Notes + Quiz** dobara karo (poora chapter nahi). Ye "targeted revision" hai, smart log aise hi padhte hain. 🎯

**Python ka mega cheat-sheet** (ek nazar me):

| Topic | Yaad rakhne wali cheez |
|---|---|
| Types | `int`, `float`, `str`, `bool`, `None`; `type(x)`; `input()` hamesha `str` |
| Mutable vs immutable | list/dict/set badalte hain; str/tuple/int nahi |
| Comprehension | `[x*x for x in nums if x > 0]`, `{k: v for k, v in pairs}` |
| Functions | default args, `*args`, `**kwargs`; mutable default (`def f(x=[])`) = bug! |
| Errors | `try/except/else/finally`, `raise ValueError("...")`, custom exceptions |
| Files | `with open(path, encoding="utf-8") as f:` (auto close) |
| JSON | `json.dumps/loads` (string), `json.dump/load` (file), `ensure_ascii=False` Hindi ke liye |
| OOP | `self`, `super().__init__()`, `@property`, `@dataclass`, composition > inheritance |
| Pro setup | `python -m venv .venv`, `pip install -r requirements.txt`, `.env` + `.gitignore`, `pytest`, `ruff check` |

**Tools ka mega cheat-sheet:**

| Tool | Top commands |
|---|---|
| **Git** | `git status`, `add -p`, `commit -m`, `switch -c feature`, `merge`, `pull --rebase`, `log --oneline --graph` |
| **Linux** | `ls -la`, `cd`, `grep -rn`, `find . -name`, `cmd1 \| cmd2`, `>`/`>>`, `chmod +x`, `ps aux`, `kill`, `export VAR=x` |
| **SQL** | `SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ... ORDER BY ... LIMIT`; `JOIN ... ON`; `CREATE INDEX` |
| **HTTP** | GET (padho), POST (banao), PUT/PATCH (badlo), DELETE; 200/201/400/401/403/404/429/500 |
| **FastAPI** | `@app.get("/items/{id}")`, Pydantic `BaseModel`, `/docs`, `uvicorn main:app --reload` |

### 💻 Code karo

Ek hi script jo Level 1 ki **6 skills ek saath** use karti hai: strings, collections, SQL, sorting, statistics, JSON. Ye ek mini "log analyzer" hai, jaisa production me SRE (Site Reliability Engineer) roz karte hain:

```python
import json
import sqlite3
from collections import Counter

LOGS = """2026-12-01 10:00:01 INFO  /api/chat 200 420ms
2026-12-01 10:00:03 INFO  /api/chat 200 380ms
2026-12-01 10:00:04 ERROR /api/chat 500 1200ms
2026-12-01 10:00:09 INFO  /api/search 200 95ms
2026-12-01 10:00:11 WARN  /api/chat 429 15ms
2026-12-01 10:00:15 INFO  /api/search 200 110ms
2026-12-01 10:00:20 ERROR /api/search 500 900ms
2026-12-01 10:00:21 INFO  /api/chat 200 2600ms"""

# 1) Parse (strings, split, list of dicts)  ← CH03, CH05
rows = []
for line in LOGS.splitlines():
    date, time, level, path, status, latency = line.split()
    rows.append({"level": level, "path": path, "status": int(status), "ms": int(latency.removesuffix("ms"))})

# 2) Count (Counter = hashmap)  ← CH14
print("Levels:", dict(Counter(r["level"] for r in rows)))

# 3) SQL (sqlite3, GROUP BY)  ← CH10
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE logs (level TEXT, path TEXT, status INTEGER, ms INTEGER)")
db.executemany("INSERT INTO logs VALUES (:level, :path, :status, :ms)", rows)
query = """SELECT path, COUNT(*) AS calls, ROUND(AVG(ms)) AS avg_ms,
                  SUM(CASE WHEN status >= 500 THEN 1 ELSE 0 END) AS errors
           FROM logs GROUP BY path ORDER BY calls DESC"""
for path, calls, avg_ms, errors in db.execute(query):
    print(f"{path:<12} calls={calls} avg={avg_ms:.0f}ms errors={errors}")

# 4) Stats (sorting, percentile)  ← CH13, CH15
lat = sorted(r["ms"] for r in rows)
p50 = lat[len(lat) // 2]
p95 = lat[min(len(lat) - 1, int(0.95 * len(lat)))]
print(f"p50={p50}ms p95={p95}ms")

# 5) JSON report  ← CH05
report = {"total": len(rows), "error_rate": round(sum(r["status"] >= 500 for r in rows) / len(rows), 3)}
print(json.dumps(report))
```

**Output:**
```
Levels: {'INFO': 5, 'ERROR': 2, 'WARN': 1}
/api/chat    calls=5 avg=923ms errors=1
/api/search  calls=3 avg=368ms errors=1
p50=420ms p95=2600ms
{"total": 8, "error_rate": 0.25}
```

**Dekho data kya bol raha hai** 🔍: `/api/chat` ka average 923ms hai, lekin p50 sirf 420ms. Ek 2600ms wali slow request average ko kheench rahi hai (L1-CH13: average outliers se bigadta hai, percentiles sach bolte hain). Manager ko "average 700ms" mat batana, **p95 = 2.6s** batana! 📊

### 🧪 Khud karo (Mission)

- [ ] Upar wali rating table bharo aur `projects/level1-review/self_assessment.md` me save karo
- [ ] Har ≤ 2 rating wale chapter ka Quiz dobara do (bina dekhe!)
- [ ] Log analyzer me ek feature jodo: har minute ki request count (hint: time ka `[:5]` slice → `"10:00"`)
- [ ] 🌶️ Isi script ko Linux one-liner se karo: `grep ERROR app.log | awk '{print $4}' | sort | uniq -c` (logs ko `app.log` file me save karke). Python vs shell, kaunsa kab? 🐧

> 💡 **Pro tip:** Interview me "Tell me about yourself" ke baad aksar poochte hain "Python me sabse confident kis cheez me ho?" Ek topic aisa rakho jisme tum 10 minute bina ruke bol sako (jaise dicts aur hashing, ya decorators). 🎤

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH18 1 "recap Python + tools, log analyzer"` 🔥

---

## 📅 Day 2: Recap Part 2 + Mock Interview 🎤

### 📖 Samjho

**Math, DSA, ML, LLM ka mega cheat-sheet:**

| Topic | Must-know |
|---|---|
| **Vectors/Matrices (CH12)** | Dot product = similarity ka base; cosine similarity; matrix × vector = transformation; shapes match karni chahiye |
| **Probability/Stats (CH13)** | P(A\|B), Bayes, expected value; mean vs median; std; p50/p95/p99; correlation ≠ causation |
| **Big-O (CH14)** | O(1) < O(log n) < O(n) < O(n log n) < O(n²); nested loop → hashmap se hatao |
| **Patterns (CH14-15)** | Seen-set, complement, counting, prefix sum, two pointers, sliding window, binary search |
| **ML (CH16)** | Supervised/unsupervised/self-supervised/RL; train/val/test; leakage; overfitting = train-val gap; precision vs recall |
| **LLM API (CH17)** | Stateless (history bhejo), `stop_reason` pehle, tokens = cost, streaming = TTFT, provider abstraction |

### 🎤 Mock Interview (90 minute, timer lagao!) ⏱️

**Rules:** Har sawal ka jawab pehle **zor se bolo** (ya likho), phir answer kholo. Dost ko interviewer banao to aur bhi achha. 👥

**Round 1: Python (15 min)**

**M1.** List aur tuple me fark? Tuple kab use karoge?
<details><summary>Answer dekho 👀</summary>

List mutable, tuple immutable. Tuple: fixed data (coordinates, DB row), dict key ke roop me (hashable), thoda kam memory. List: jab add/remove karna ho.
</details>

**M2.** Ye kya print karega aur kyun?
```python
def add_item(item, basket=[]):
    basket.append(item)
    return basket
print(add_item("chai"), add_item("samosa"))
```
<details><summary>Answer dekho 👀</summary>

`['chai', 'samosa'] ['chai', 'samosa']`. Default list **ek hi baar** banti hai (function define hote waqt) aur har call me share hoti hai, aur dono print same list object dikhate hain. Fix: `basket=None` aur andar `if basket is None: basket = []`.
</details>

**M3.** `@dataclass` kya deta hai?
<details><summary>Answer dekho 👀</summary>

Automatically `__init__`, `__repr__`, `__eq__` bana deta hai fields se. Boilerplate kam; `frozen=True` se immutable bhi.
</details>

**M4.** `with open(...)` kyun, seedha `open()` kyun nahi?
<details><summary>Answer dekho 👀</summary>

Context manager: block khatam hote hi (error aaye tab bhi) file **automatically close** ho jaati hai. Resource leak nahi hota.
</details>

**Round 2: Git + Linux + SQL + HTTP (20 min)**

**M5.** `git merge` aur `git rebase` me fark (short)?
<details><summary>Answer dekho 👀</summary>

Merge: dono branches ko ek merge commit se jodta hai, history jaisi thi waisi. Rebase: tumhare commits ko doosri branch ke upar dobara "replay" karta hai, history seedhi line. Shared/public branch ko rebase mat karo.
</details>

**M6.** Server pe `app.log` me "ERROR" wali lines gino, ek command me.
<details><summary>Answer dekho 👀</summary>

`grep -c "ERROR" app.log` (ya `grep "ERROR" app.log | wc -l`).
</details>

**M7.** Har city ke customers ginne ki SQL query jahan count > 10 ho.
<details><summary>Answer dekho 👀</summary>

```sql
SELECT city, COUNT(*) AS customers
FROM customers
GROUP BY city
HAVING COUNT(*) > 10
ORDER BY customers DESC;
```
`WHERE` grouping se pehle rows filter karta hai; `HAVING` groups ko filter karta hai.
</details>

**M8.** 401 aur 403 me fark? 429 kab aata hai?
<details><summary>Answer dekho 👀</summary>

401 Unauthorized = tum kaun ho pata nahi (login/credentials missing/galat). 403 Forbidden = pata hai tum kaun ho, lekin permission nahi. 429 Too Many Requests = rate limit cross.
</details>

**M9.** PUT aur PATCH me fark?
<details><summary>Answer dekho 👀</summary>

PUT: poora resource replace (saari fields bhejo). PATCH: sirf badli hui fields. PUT idempotent hota hai (baar-baar bhejo, result same).
</details>

**Round 3: DSA live coding (30 min) 💻**

Teeno ko 10-10 minute me, **bolte hue** solve karo (brute force → optimal → complexity):

**M10.** Valid Anagram (#242): `"anagram", "nagaram"` → True
**M11.** Best Time to Buy and Sell Stock (#121): `[7, 1, 5, 3, 6, 4]` → 5
**M12.** Binary Search (#704): `[-1, 0, 3, 5, 9, 12]`, target 9 → 4

<details><summary>Teeno ke solutions dekho 👀</summary>

```python
from collections import Counter

def is_anagram(s, t):            # O(n) time, O(1) space (fixed alphabet)
    return len(s) == len(t) and Counter(s) == Counter(t)

def max_profit(prices):          # O(n) time, O(1) space
    cheapest, best = float("inf"), 0
    for p in prices:
        cheapest = min(cheapest, p)
        best = max(best, p - cheapest)
    return best

def search(nums, target):        # O(log n) time, O(1) space
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

print(is_anagram("anagram", "nagaram"), max_profit([7, 1, 5, 3, 6, 4]), search([-1, 0, 3, 5, 9, 12], 9))
```

**Output:**
```
True 5 4
```
</details>

**Round 4: ML + LLM (15 min) 🤖**

**M13.** Fraud model ki accuracy 99.5% hai. Kya ye achha model hai?
<details><summary>Answer dekho 👀</summary>

Pata nahi! Fraud bahut rare hai (jaise 0.5%), to "hamesha not fraud" bhi 99.5% deta hai. **Recall, precision, F1** aur baseline dekhna padega.
</details>

**M14.** Data leakage ka ek example do aur kaise bachoge?
<details><summary>Answer dekho 👀</summary>

Split se pehle poore data pe scaling → test ki info train me. Bachaav: pehle split, phir scaler sirf train pe `fit`, ya sklearn `Pipeline`. Aur same user ke rows train-test dono me na hon.
</details>

**M15.** LLM chatbot "yaad" kaise rakhta hai jab API stateless hai?
<details><summary>Answer dekho 👀</summary>

Client har request me conversation history bhejta hai (`messages` list me user/assistant turns). Lambi history ko trim ya summarize karte hain taaki cost aur context limit control me rahe.
</details>

**M16.** Claude API ke response me content padhne se pehle kya check karoge?
<details><summary>Answer dekho 👀</summary>

`stop_reason`: `end_turn` (ok), `max_tokens` (adhoora), `refusal` (mana kiya), `tool_use` (tool call). Phir `content` me `type == "text"` blocks padho.
</details>

**Scoring** 🎯: har sahi jawab = 1 point (16 me se).
- **13-16:** 🏆 Level 2 ke liye ready!
- **9-12:** 👍 Achha. Kamzor rounds ke chapters ke Revision Notes dobara padho.
- **≤ 8:** 💪 Koi baat nahi. 1 hafta targeted revision, phir mock dobara. Jaldbaazi se zyada zaroori hai neev mazboot ho.

### 🧪 Khud karo (Mission)

- [ ] Poora mock interview timer ke saath do aur score `self_assessment.md` me likho
- [ ] DSA round ko apne phone pe record karo (bolte hue solve karna). Playback sun ke dekho: kya tumne complexity boli? Edge cases poochhe? 🎙️
- [ ] Har galat jawab ke liye ek "flashcard" banao (aage sawal, peeche jawab)
- [ ] 🌶️ Kisi dost ke saath roles badlo: tum interviewer bano aur upar ke sawal poochho. Padhane se sabse pakka yaad hota hai! 👩‍🏫

> 💡 **Pro tip:** Interview me "mujhe nahi pata" bolna bura nahi hai. Bolo: "Exactly yaad nahi, lekin main aise sochunga..." aur reasoning dikhao. Interviewers **soch** judge karte hain, ratta nahi. 🧠

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH18 2 "recap math/DSA/ML/LLM + mock interview"` 🔥

---

## 📅 Day 3: Industry use cases + Level 1 Capstone plan 🏢

### 📖 Samjho

Ab dekhte hain Level 1 ki skills se **asli companies** kya banati hain. Har use case ke saath ek chhota architecture. (`→` = data ka flow)

**1. HR FAQ Bot** 👩‍💼 (har badi company ka "pehla GenAI project")
```
Employee (Teams/Slack/Web) → FastAPI /chat → system prompt + HR FAQ text → Claude → jawab
                                   ↓
                           SQLite/Postgres: logs (sawal, latency, tokens)
```
- Skills: CH11 (FastAPI), CH17 (chatbot), CH10 (logging to DB), CH07 (`.env`, tests)
- Level 2-3 upgrade: FAQ bahut badi ho to **RAG** (L2-CH16, L3)

**2. Support Ticket Triage** 🎫
```
Naya ticket → rule-based / ML / LLM classifier → label (billing/technical/account) → sahi team ki queue
```
- Skills: CH05 (strings), CH16 (classification + metrics), CH17 (LLM)
- Metric: per-class precision/recall (galat team me gaya ticket = late resolution)

**3. SQL Reporting Assistant** 📊
```
Manager: "Pichle mahine Pune me kitne orders?" → (Level 3: LLM SQL banata hai) → read-only DB → table + summary
```
- Skills: CH10 (SQL), CH11 (API), CH17 (LLM)
- ⚠️ Safety: **read-only** DB user, query allowlist; LLM ko kabhi `DROP TABLE` chalane ka mauka mat do!

**4. Log Analysis / Incident Summary** 🚨
```
Server logs → Python/Linux parsing (Day 1 wala script) → error spikes, p95 → LLM se "incident summary" → Slack alert
```
- Skills: CH09 (Linux), CH13 (percentiles), CH05 (parsing), CH17 (LLM summary)

**Pattern dekho:** har use case me **80% normal software engineering** (APIs, DB, parsing, testing) aur **20% LLM** hai. Isliye Level 1 ki neev itni zaroori thi! 🏗️

### 💻 Code karo

Ticket triage ka **baseline**: pehle rules, aur unhe ML metrics se imaandari se naapo. (Level 2 me ise ML aur LLM se beat karoge.)

```python
LABELS = ["billing", "technical", "account"]
KEYWORDS = {
    "billing": ["refund", "payment", "charged", "invoice", "paisa"],
    "technical": ["error", "crash", "slow", "bug", "not working"],
    "account": ["password", "login", "otp", "email change", "locked"],
}

def rule_triage(text):
    text = text.lower()
    scores = {label: sum(word in text for word in words) for label, words in KEYWORDS.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] > 0 else "technical"     # default

tickets = [
    ("Mujhe double charged kiya gaya, refund chahiye", "billing"),
    ("App login pe OTP nahi aa raha", "account"),
    ("Checkout page pe error aa raha hai", "technical"),
    ("Invoice download nahi ho raha, button not working", "billing"),
    ("Password reset link expire ho gaya", "account"),
    ("App bahut slow hai aur crash hota hai", "technical"),
    ("Paisa kat gaya lekin order nahi hua", "billing"),
    ("Account locked ho gaya", "account"),
    ("Mera bill galat aaya hai", "billing"),
    ("Naya phone number update karna hai", "account"),
]

correct = 0
per_label = {l: {"tp": 0, "fp": 0, "fn": 0} for l in LABELS}
for text, truth in tickets:
    pred = rule_triage(text)
    correct += pred == truth
    if pred == truth:
        per_label[truth]["tp"] += 1
    else:
        per_label[pred]["fp"] += 1
        per_label[truth]["fn"] += 1
        print(f"❌ '{text}' → pred={pred}, sach={truth}")

print(f"Accuracy: {correct}/{len(tickets)}")
for label, c in per_label.items():
    p = c["tp"] / (c["tp"] + c["fp"]) if c["tp"] + c["fp"] else 0
    r = c["tp"] / (c["tp"] + c["fn"]) if c["tp"] + c["fn"] else 0
    print(f"{label:<10} precision={p:.2f} recall={r:.2f}")
```

**Output:**
```
❌ 'Mera bill galat aaya hai' → pred=technical, sach=billing
❌ 'Naya phone number update karna hai' → pred=technical, sach=account
Accuracy: 8/10
billing    precision=1.00 recall=0.75
technical  precision=0.50 recall=1.00
account    precision=1.00 recall=0.75
```

**Kya seekha?** 🔍 Rules sirf unhi shabdon ko pehchaante hain jo humne likhe. "bill" likha tha, "invoice" nahi, to fail. Ye L1-CH16 ki kahani ka saboot hai: **rules toot jaate hain, examples se seekhna padta hai.** Aur "technical" ki precision 0.50 kyun? Kyunki default label sab galat tickets ko wahan bhej raha hai. 🎯

**LLM upgrade ka idea** (Capstone me karoge): Claude ko system prompt me labels ki list do aur bolo "sirf ek label likho." Phir **Python me validate** karo ki jawab `LABELS` me hai; nahi hai to rule-based fallback. Aur same 10 tickets pe metrics compare karo!

```python
def llm_triage(provider, text):
    system = ("Tum support ticket classifier ho. Sirf ek shabd likho: "
              "billing, technical, ya account. Aur kuch nahi.")
    answer = provider.chat(system, [{"role": "user", "content": text}]).strip().lower()
    return answer if answer in LABELS else rule_triage(text)   # validate + fallback
```

(`provider` = L1-CH17 wala `ChatProvider`. LLM se pakka JSON/labels lene ke behtar tarike, jaise structured outputs, L2-CH13 me.)

### 🧪 Khud karo (Mission)

- [ ] `KEYWORDS` me 3 naye words jodo taaki dono galat tickets sahi ho jaayein. Phir 5 naye tickets likho jo phir bhi fail hon. (Rules ka khel kabhi khatam nahi hota! 😅)
- [ ] `llm_triage` ko apne L1-CH17 `ClaudeProvider` ke saath chalao. Accuracy kitni aayi?
- [ ] Upar ke 4 use cases me se ek chuno aur uska architecture apne shabdon me kaagaz pe draw karo
- [ ] 🌶️ Capstone (neeche Boss Fight) ka `README.md` pehle likho: problem, architecture, features. "README-driven development" bade engineers ki aadat hai. 📝

> 💡 **Pro tip:** Har GenAI project me pehle ek **simple baseline** (rules ya chhota ML model) banao aur metrics naapo. Phir LLM lagao. Isse tum interview me bol sakte ho "LLM ne accuracy 80% se 95% ki", jo sirf "maine LLM lagaya" se 10 guna impressive hai. 📈

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH18 3 "use cases, triage baseline, capstone plan"` 🔥

---

## 📝 Complete Revision Notes

> Poore Level 1 ka nichod. Level 2 ke beech me bhi jab kuch bhoolo, yahan aao. 📚

### 1. Python core
- Types, `input()` = str, f-strings `f"{x:.2f}"`, counting 0 se.
- Collections: list (ordered, mutable), tuple (immutable, hashable), set (unique, O(1) `in`), dict (key→value, O(1)).
- Functions: return, default args (mutable default bug), `*args/**kwargs`, modules/imports.
- Files/JSON/errors: `with open(..., encoding="utf-8")`, `json`, `try/except/else/finally`, custom exceptions.
- OOP: class/object, `__init__`, inheritance + `super()`, `@property`, `@dataclass`, dunders.

### 2. Developer tools
- **venv + pip + requirements.txt**; secrets `.env` me, `.env` `.gitignore` me.
- **pytest** (test functions, `assert`), **ruff** (lint), **logging** (print nahi).
- **Git:** commit chhote aur saaf; feature branch → PR → review → merge; leaked secret → pehle rotate.
- **Linux:** pipes, grep/find/wc/sort/uniq, permissions, env vars/PATH, ssh keys, cron.
- **SQL:** SELECT-WHERE-GROUP BY-HAVING-ORDER BY-LIMIT, JOINs, indexes; parameterized queries (SQL injection se bachaav).
- **HTTP/REST/FastAPI:** methods, status codes, JSON body, path/query params, Pydantic validation, `/docs`.

### 3. Math
- Vectors/dot product/cosine similarity (embeddings ka base); matrices aur shapes.
- Probability, conditional probability, Bayes; mean/median/std; **p50/p95/p99**; correlation ≠ causation.

### 4. DSA
- Big-O rules: worst case, constants hatao, bada term rakho.
- Patterns: seen-set, complement map, counting/grouping, prefix sum (+hashmap), two pointers, sliding window, sorting (`key=`, stable), binary search (+ on answer).

### 5. ML
- Supervised (classification/regression), unsupervised, self-supervised (LLM pretraining), RL (RLHF).
- Train/val/test, stratify, baseline, leakage.
- Overfitting (train-val gap) vs underfitting; bias-variance.
- Confusion matrix, precision, recall, F1; imbalanced data me accuracy ka dhoka.

### 6. LLM apps
- Tokens = cost + latency. API stateless → history bhejo, trim karo.
- `stop_reason` pehle; streaming (TTFT); errors + retries; system prompt/persona.
- Provider abstraction + FakeProvider tests; Streamlit/FastAPI UI.

### Level 1 tools table 🧰

| Tool | Kis kaam ka | Chapter |
|---|---|---|
| Python 3.11+ | Sab kuch | CH01-06 |
| VS Code + debugger | Code likhna, debug | CH00, CH07 |
| venv / pip / uv | Isolated environments, packages | CH07 |
| python-dotenv | `.env` se secrets | CH07, CH17 |
| pytest / ruff | Testing / linting | CH07 |
| Git + GitHub | Version control, PRs, portfolio | CH08 |
| Bash / WSL2 | Linux command line | CH09 |
| SQLite (`sqlite3`) | SQL practice, chhote apps | CH10 |
| FastAPI + Uvicorn + Pydantic | APIs banana | CH11, CH17 |
| `random`, `statistics`, `collections`, `bisect`, `timeit` | Stdlib power tools | CH13-15 |
| scikit-learn | Classic ML | CH16 |
| Jupyter / Colab | Notebooks, experiments | CH16 |
| `anthropic` SDK | Claude API | CH17 |
| Streamlit / Gradio | Quick web UIs | CH17 |
| LeetCode / NeetCode | DSA practice | CH14-15 |

### ⚠️ Level 1 ki sabse common galtiyan
1. Revision skip karke aage bhaagna → Level 2 me NumPy/ML pe atak jaana.
2. Code copy-paste karna, khud type na karna → interview me kuch nahi nikalta.
3. Projects GitHub pe na daalna → portfolio khaali.
4. DSA "baad me karunga" → placement season me panic. Roz 2 problems!
5. Secrets ko lapparwaahi se handle karna.

### 🔑 Level 1 ki 5 sabse badi seekh
1. Programming = problem ko chhote, saaf steps me todna.
2. 80% GenAI engineering = achhi software engineering (APIs, DB, tests, Git).
3. Data structure ka sahi chunaav = O(n²) se O(n).
4. ML model ko imaandari se naapo: baseline, sahi metric, no leakage.
5. LLM ek API hai: history, `stop_reason`, tokens/cost, errors, abstraction.

---

## 🧠 Quiz Time

**Q1.** Output kya hoga?
```python
nums = [3, 1, 2]
result = nums.sort()
print(result, nums)
```
<details><summary>Answer dekho 👀</summary>

`None [1, 2, 3]`. `.sort()` in-place sort karta hai aur `None` return karta hai.
</details>

**Q2.** `WHERE` aur `HAVING` me fark?
<details><summary>Answer dekho 👀</summary>

`WHERE` grouping se **pehle** rows filter karta hai; `HAVING` `GROUP BY` ke **baad** groups filter karta hai (aggregates jaise `COUNT(*) > 10` pe).
</details>

**Q3.** Ek API ki latencies (ms): `[100, 110, 120, 130, 5000]`. Mean aur median kya hain, aur kaunsa "typical user" ka anubhav batata hai?
<details><summary>Answer dekho 👀</summary>

Mean = 1092ms, median = 120ms. **Median** typical anubhav batata hai; mean ek outlier se bigad gaya. Aur p95/p99 slow users ka dard dikhate hain.
</details>

**Q4.** "Do numbers jinka sum target ho" unsorted array me vs sorted array me, kaunsa pattern?
<details><summary>Answer dekho 👀</summary>

Unsorted: **hashmap complement** (#1), O(n) time, O(n) space. Sorted: **two pointers** (#167), O(n) time, O(1) space.
</details>

**Q5.** Model: train 98%, validation 74%. Kya problem hai aur 2 ilaaj batao.
<details><summary>Answer dekho 👀</summary>

**Overfitting** (bada gap). Ilaaj: model simple karo (depth kam), zyada data, regularization, early stopping, cross-validation.
</details>

**Q6.** 🐛 Bug dhundho (chatbot):
```python
history.append({"role": "user", "content": q})
resp = client.messages.create(model=MODEL, max_tokens=16000, messages=history)
print(resp.content[0].text)
```
Kya-kya missing hai?
<details><summary>Answer dekho 👀</summary>

(1) `stop_reason` check nahi kiya. (2) Seedha `content[0].text`; block ka `type` check nahi kiya. (3) Assistant ka jawab `history` me append nahi kiya, to agli baar bot bhool jayega. (4) Error handling nahi.
</details>

**Q7.** Galti se `.env` (API key ke saath) GitHub pe push ho gayi. Sahi order me 3 kadam?
<details><summary>Answer dekho 👀</summary>

1) Key turant **revoke/rotate**. 2) Usage/billing check karo misuse ke liye. 3) Git history se file hatao aur `.env` `.gitignore` me daalo (aur secret scanning on karo).
</details>

**Q8.** Rule-based ticket triage me "technical" ki precision kam kyun aayi?
<details><summary>Answer dekho 👀</summary>

Default label "technical" tha, to jo bhi ticket kisi rule se match nahi hua, wo technical me chala gaya. Isse technical ke **false positives** badh gaye.
</details>

---

## 👾 Boss Fight: Level 1 Capstone: "Smart Ticket Desk" 🎫🤖

**Mission:** Ek chhota lekin **production jaisa** service banao jo support tickets leta hai, unhe classify karta hai (rules + Claude), SQLite me store karta hai, aur stats deta hai. Ye Level 1 ki **har skill** ek project me jodta hai. 🏆

**Steps:**
1. Structure (CH07 wala pro setup):
   ```
   projects/level1-capstone/
   ├── README.md              # problem, architecture diagram (ASCII chalega), setup, results
   ├── .env.example
   ├── requirements.txt
   ├── app/
   │   ├── main.py            # FastAPI
   │   ├── triage.py          # rule_triage + llm_triage (validate + fallback)
   │   ├── providers.py       # CH17 wala ChatProvider / ClaudeProvider / FakeProvider
   │   └── db.py              # sqlite3: tickets table
   ├── data/tickets.json      # kam se kam 30 labelled tickets (khud likho!)
   ├── eval.py                # rules vs LLM: accuracy + per-class precision/recall
   └── tests/
   ```
2. **API endpoints** (CH11):
   - `POST /tickets` → `{"text": "..."}` → classify, DB me save, `{"id", "label", "method": "llm"|"rules"}` return
   - `GET /tickets?label=billing` → filter (SQL `WHERE`)
   - `GET /stats` → har label ki count, method ki count (SQL `GROUP BY`)
3. **Triage** (CH16, CH17): `llm_triage` → jawab validate karo → fail ho to `rule_triage`. Har LLM call ke tokens log karo.
4. **Eval** (CH16): `eval.py` 30 tickets pe rules vs LLM ka accuracy aur per-class precision/recall table print kare. Results README me.
5. **Tests** (CH07): `FakeProvider` se API tests (bina API key), `rule_triage` ke unit tests, aur ek test jo check kare ki LLM ka galat label ("pizza") fallback trigger karta hai.
6. **Git** (CH08): feature branches me kaam karo (`feature/api`, `feature/eval`), PR banao (khud ko review karo), merge.
7. **Linux** (CH09): ek `run.sh` jo venv activate karke server chalaye.

**Done ki pehchaan (acceptance criteria):**
- [ ] 3 endpoints `/docs` me dikhte aur chalte hain
- [ ] LLM galat/khaali jawab de to rules fallback (test se proven)
- [ ] `eval.py` rules vs LLM ki table deta hai; README me results + 2 line analysis
- [ ] `pytest` bina API key ke green; `ruff check` clean
- [ ] Koi secret repo me nahi; `.env.example` hai
- [ ] Kam se kam 3 PRs merged (git history me dikhe)
- [ ] README me architecture diagram + "Limitations & Responsible AI" section

**🌶️ Bonus:** Streamlit dashboard (`GET /stats` ko call karke bar chart) aur `/tickets` pe simple rate limit (ek IP se 10/minute, sliding window dict se, CH15!). 🌶️🌶️

> Commit karo: `git add projects/level1-capstone && git commit -m "Level 1 capstone: Smart Ticket Desk" && git push` 🚀

> 🌟 **Signature Project unlock:** Smart Ticket Desk **🎧 AI Customer Support Agent (#5) ka v0** hai, jo L4 ke Capstone tak production multi-agent system ban jaayega! [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

### Fresher interview me "project explain karo" ka template 🎙️

Apne capstone ko **2 minute** me aise samjhao (STAR-ish):
> "**Problem:** Support tickets galat team me jaate the, resolution late hota tha. **Maine banaya:** FastAPI service jo ticket ko classify karti hai, pehle Claude se, aur agar LLM ka jawab valid na ho to rule-based fallback. Tickets SQLite me store hote hain aur `/stats` endpoint reporting deta hai. **Result:** 30 labelled tickets pe rules ki accuracy X% thi, LLM ke saath Y%. Har call ke tokens log karta hoon taaki cost pata rahe. **Seekha:** LLM output ko hamesha validate karna, aur baseline se compare karna."

Interviewer ke follow-ups ke liye taiyaar raho:

| Follow-up | Tumhara jawab ka direction |
|---|---|
| "LLM down ho jaaye to?" | Rules fallback + retries + timeout; user ko ticket "pending classification" me |
| "Cost kaise control karoge?" | Sasta model triage ke liye, chhota system prompt, token logging, caching (L4) |
| "Accuracy aur kaise badhaoge?" | Zyada labelled data, few-shot examples prompt me (L2-CH12), ML classifier (L2-CH03), eval set badhao |
| "Personal data tickets me ho to?" | PII masking before LLM (L3-CH12), data retention policy, DPDP compliance (L3-CH13) |
| "Scale kaise karoge 1 lakh tickets/day?" | Async + queue (L4-CH01), batch API (L2-CH13), Postgres, monitoring (L4-CH06) |

### HR/behavioural sawal (freshers ke liye common)

| Sawal | Tip |
|---|---|
| Tell me about yourself | 60-90 sec: background → kya seekha (Level 1 skills) → 1 project → kyun ye role |
| Sabse mushkil bug? | Real story: kya hua, kaise debug kiya (logs, print, debugger), kya seekha |
| Team me conflict? | Git merge conflict wali kahani bhi chalegi 😄: communication + solution |
| Naya kaise seekhte ho? | Is roadmap ka process: docs → chhota project → tests → GitHub |

---

## 🌍 Real Duniya me

- **Indian GCCs (Global Capability Centers)** jaise banks, retail aur tech companies ke Bengaluru/Hyderabad/Pune centres me "GenAI Engineer" ke JD me sabse pehle yahi likha hota hai: Python, REST APIs, SQL, Git, Linux, cloud basics, **phir** LLM/RAG. Tumhara Level 1 exactly yahi neev hai.
- **Internal tools first:** Companies GenAI pehle internal use cases (HR bot, ticket triage, report generation) pe try karti hain, kyunki risk kam hai. Tumhare capstone jaise projects asli me bante hain.
- **Baseline culture:** Achhi ML/AI teams koi bhi model ship karne se pehle "baseline vs new" ki table maangti hain. Tumne ye aadat abhi se daal li! 📊

---

## 📚 Free Resources

- **NeetCode 150 / Blind 75** (Level 2 ke saath DSA chalu rakho): https://neetcode.io
- **CS50P final project ideas** (Python practice ke liye): https://cs50.harvard.edu/python/
- **MIT Missing Semester** (Git, shell, debugging ka revision): https://missing.csail.mit.edu/
- **SQLBolt** (SQL revision exercises): https://sqlbolt.com/
- **FastAPI tutorial** (revision): https://fastapi.tiangolo.com/tutorial/
- **Google ML Crash Course** (ML revision): https://developers.google.com/machine-learning/crash-course
- **Pramp / interviewing.io** jaise mock interview platforms (free tiers/policies badalti rehti hain, verify karein)

---

## ⏱️ Level 1 time table (jo tumne kiya, aur jo aage aane walon ke liye guide hai)

6 din/hafta, 2 ghante/din. Total **74 study din ≈ 12-13 hafte**:

| Hafta | Study din | Chapters |
|---|---|---|
| 1 | 1-6 | CH01 Python basics, CH02 shuru |
| 2 | 7-12 | CH02 khatam, CH03 Collections |
| 3 | 13-18 | CH03 khatam, CH04 Functions, CH05 shuru |
| 4 | 19-24 | CH05 Files/JSON/Errors, CH06 OOP shuru |
| 5 | 25-30 | CH06 khatam, CH07 Pro setup |
| 6 | 31-36 | CH08 Git, CH09 Linux shuru |
| 7 | 37-42 | CH09 khatam, CH10 SQL |
| 8 | 43-48 | CH10 khatam, CH11 HTTP/FastAPI |
| 9 | 49-54 | CH12 Vectors, CH13 Probability |
| 10 | 55-60 | CH14 DSA 1, CH15 shuru |
| 11 | 61-66 | CH15 khatam, CH16 ML intro |
| 12 | 67-72 | CH17 Chatbot, CH18 shuru |
| 13 | 73-74 | CH18 khatam + buffer/revision 🎉 |

> Peeche chal rahe ho? Koi baat nahi. **Consistency > speed.** Streak freeze (`python tracker/progress.py freeze`) hafte me ek baar use kar sakte ho. 🧊

---

## ✅ Level 2 me jaane se pehle ye check karein

- [ ] Bina Google kiye ek Python script likh sakta hoon jo file padhe, process kare, JSON save kare, errors sambhale
- [ ] Class + dataclass + tests wala chhota project bana sakta hoon
- [ ] Git branch → commit → PR → merge, aur ek merge conflict khud solve kar sakta hoon
- [ ] Linux pe navigate, grep, pipes, permissions bina atke
- [ ] SQL me JOIN + GROUP BY + HAVING wali query likh sakta hoon
- [ ] FastAPI me GET/POST endpoint Pydantic validation ke saath
- [ ] Dot product, cosine similarity, mean/median/p95 samjha sakta hoon
- [ ] Arrays & Hashing + Two Pointers + Sliding Window + Binary Search ke kam se kam 25 LeetCode problems solve kiye
- [ ] ML ke basic terms (overfitting, leakage, precision/recall) example ke saath samjha sakta hoon
- [ ] Claude API se memory + streaming wala chatbot bana chuka hoon
- [ ] Mock interview me 12+/16
- [ ] GitHub pe kam se kam 5 projects (chatbot + capstone zaroor) README ke saath

---

## ✅ Chapter Checklist

- [ ] Self-assessment table bhari aur weak chapters revise kiye
- [ ] Log analyzer script chalayi aur extend ki
- [ ] Mock interview timer ke saath diya, score likha
- [ ] 4 industry use cases ke architecture samjhe
- [ ] Ticket triage baseline + metrics chalaye
- [ ] Boss Fight: Smart Ticket Desk capstone GitHub pe
- [ ] "Level 2 se pehle" checklist poori

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════════════╗
   🎉🎉  🏆 FOUNDATION FINISHER  UNLOCKED!  🎉🎉
   +560 XP  ·  Chapter L1-CH18 complete
   🌱 LEVEL 1 COMPLETE! 18/18 chapters 🌱
╚══════════════════════════════════════════════╝
```

🥳 **Ruko, ek second ke liye ruko aur ye mehsoos karo.** 74 din pehle tum `print()` seekh rahe the. Aaj tumhare GitHub pe ek AI chatbot aur ek FastAPI + SQLite + LLM wala capstone hai. Tum Big-O me baat karte ho, confusion matrix padhte ho, aur Git conflicts se nahi darte. Ye chhoti baat nahi hai. **Bahut log yahan tak nahi pahunchte.** Tum pahunche. 💪🔥

Apne aap ko treat do (chai + samosa, tumhara haq banta hai ☕🥟), LinkedIn pe Level 1 capstone ka post daalo (C-CH04 me tips), aur phir...

```bash
python tracker/progress.py done L1-CH18
git add . && git commit -m "Complete L1-CH18: Level 1 Boss Checkpoint 🏆" && git push
```

## ⏭️ Agle Chapter me...

**Level 2 unlock ho gaya!** 🔓 Ab tak tumne Python ke `list` se kaam chalaya. Lekin ML aur AI me kaam hota hai **crores numbers** pe, ek saath. Python loop se ye ghanton leta hai. Ek library hai jo yahi kaam **100x tez** karti hai, aur har AI library (Pandas, scikit-learn, PyTorch) uske upar khadi hai: **NumPy**. 🔢⚡ Level 2 ka pehla hathiyaar!

👉 [L2-CH01: NumPy](../02-level-2-ml-early-genai/ch01-numpy.md)

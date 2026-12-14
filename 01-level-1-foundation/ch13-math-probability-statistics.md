# 🎲 L1-CH13: Math 2: Probability aur Statistics

> ⏱️ **Time:** 3 din (2 ghante/din) · 🏅 **Badge:** 🎲 Chance Champion · ⭐ **XP:** 3 × 20 + 100 = 160
> 🎯 **Is chapter ke baad tum kar paoge:** Probability, conditional probability aur Bayes ko examples se samajhna, simulations se "chance" naapna, mean/median/std/percentiles (p50/p95/p99) se data ka sach nikalna, aur samjhana ki LLM agla word "probability" se kaise chunta hai.
> 📌 **Pehle ye aana chahiye:** [L1-CH04: Functions aur Modules](ch04-functions-aur-modules.md) (`random` module), [L1-CH12: Math 1: Vectors aur Matrices](ch12-math-vectors-matrices.md)

---

## 🎬 Kahani: Toss, Mausam aur ChatGPT ka "andaza" 🏏🌦️

India vs Australia final. Toss se pehle commentator bolta hai: "Toss jeetne wali team ne is ground pe **70%** matches jeete hain."

TV pe mausam wali aunty: "Kal Mumbai me baarish ki sambhavna **80%**." ☔

Aur jab tum ChatGPT/Claude me likhte ho "Ek cup garam...", to model andar hi andar soch raha hota hai:

| Agla word | Chance |
|---|---|
| chai | 62% ☕ |
| coffee | 25% |
| doodh | 8% |
| baaki sab | 5% |

LLM ko pakka nahi pata. Wo **andaza** lagata hai, numbers ke saath. Ye numbers ka khel hai **probability** (kitna chance). 🎲

Aur jab tumhari API kabhi 0.2 second me jawab de, kabhi 8 second me, to "average speed" se kaam nahi chalta. Manager poochhta hai: "**p95 latency** kya hai?" Ye hai **statistics** (data ko samajhna aur summarize karna). 📊

AI = probability + statistics + bahut saara data. Is chapter me hum yahi seekhenge, dice, cricket aur spam filter ke saath, bina darr ke.

---

## 📅 Day 1: Probability, Conditional Probability aur LLM ka raaz 🎲

### 📖 Samjho

**Probability** = kisi cheez ke hone ka chance, 0 se 1 ke beech (ya 0% se 100%).
- 0 = kabhi nahi (sooraj paschim se nikle 🌅)
- 1 = pakka (kal ke baad parso aayega)
- 0.5 = aadha-aadha (sikka: heads ya tails)

**Basic formula** (jab saare results barabar chance wale hon):

```
P(event) = favourable results / total results
```

Dice 🎲: P(6) = 1/6 ≈ 0.167. P(even) = {2, 4, 6} / 6 = 3/6 = 0.5.

**Teen golden rules:**

| Rule | Formula | Example |
|---|---|---|
| **NOT (complement)** | P(not A) = 1 − P(A) | P(6 nahi aaya) = 1 − 1/6 = 5/6 |
| **AND (independent events)** | P(A and B) = P(A) × P(B) | Do dice dono pe 6: 1/6 × 1/6 = 1/36 |
| **OR** | P(A or B) = P(A) + P(B) − P(A and B) | Card Red ya King: 26/52 + 4/52 − 2/52 = 28/52 |

**Independent** = ek ka result doosre pe asar nahi daalta. Sikke ki koi memory nahi! 5 baar heads aaya to bhi agli baar heads ka chance 0.5 hi hai. (Isse ulta sochna "Gambler's fallacy" kehlata hai. 🎰)

**Conditional probability** P(A | B) = "**B ho chuka hai**, ab A ka chance kya hai?" `|` ko padho "given".

Class ke 100 students ka data:

| | Pass | Fail | Total |
|---|---|---|---|
| Tuition gaye | 40 | 10 | 50 |
| Tuition nahi gaye | 30 | 20 | 50 |
| **Total** | 70 | 30 | 100 |

- P(Pass) = 70/100 = 0.70
- P(Pass | Tuition) = 40/50 = **0.80** (sirf tuition walon me dekho)
- P(Pass | No tuition) = 30/50 = 0.60

Formula: `P(A | B) = P(A and B) / P(B)` = (40/100) / (50/100) = 0.80. ✅

⚠️ **P(A | B) ≠ P(B | A).** P(Pass | Tuition) = 0.80, lekin P(Tuition | Pass) = 40/70 = 0.57. Ye confusion bahut bade-bade logon ko hota hai (kal Bayes me dekhenge).

**🤖 LLM ka raaz:** Language model = ek giant conditional probability machine:

```
P(agla token | ab tak ka saara text)
```

"Ek cup garam" ke baad P("chai" | "Ek cup garam") sabse zyada. Model ye probabilities lakhon-crore sentences padh ke seekhta hai. Aaj hum ek **chhota sa "LLM"** banayenge jo bas ginti se ye seekhega! (Asli LLM ginti nahi, neural network use karta hai; Level 2 me.)

**Simulation** = jab formula mushkil ho, to computer se lakhon baar "experiment" karwa ke dekho. Isse **Monte Carlo method** kehte hain (Monaco ke casino ke naam pe 🎰). Jitne zyada experiments, utna formula wale answer ke paas (Law of Large Numbers).

### 💻 Code karo

`projects/ch13/probability.py`:

```python
import random
from collections import Counter

# 1) Formula se probability
dice = [1, 2, 3, 4, 5, 6]
even = [x for x in dice if x % 2 == 0]
print("P(even)      =", len(even) / len(dice))
print("P(not 6)     =", round(1 - 1 / 6, 3))
print("P(do baar 6) =", round((1 / 6) * (1 / 6), 4))   # AND → multiply

# 2) Simulation: 1 lakh baar dice phenko 🎲
random.seed(42)                     # seed = same "random" har baar (reproducible)
rolls = [random.randint(1, 6) for _ in range(100_000)]
counts = Counter(rolls)
for face in range(1, 7):
    print(face, round(counts[face] / len(rolls), 3))

# 3) Conditional probability: tuition data
pass_and_tuition, tuition = 40, 50
print("P(Pass | Tuition) =", pass_and_tuition / tuition)
print("P(Tuition | Pass) =", round(pass_and_tuition / 70, 2))
```

**Output:**
```
P(even)      = 0.5
P(not 6)     = 0.833
P(do baar 6) = 0.0278
1 0.167
2 0.166
3 0.165
4 0.169
5 0.165
6 0.169
P(Pass | Tuition) = 0.8
P(Tuition | Pass) = 0.57
```

Simulation ka har number ~0.167 (= 1/6) ke paas hai. Formula aur experiment dono same kahani bata rahe hain. 🎯

**Ab apna "baby LLM"** 👶🤖 (`projects/ch13/baby_llm.py`):

```python
from collections import Counter, defaultdict

corpus = """main chai peeta hoon . main coffee peeta hoon . main chai peeta hoon .
tum chai peete ho . main paani peeta hoon .""".split()

# Har word ke baad kaunsa word kitni baar aaya? (bigram counting)
next_counts = defaultdict(Counter)
for cur, nxt in zip(corpus, corpus[1:]):
    next_counts[cur][nxt] += 1


def next_word_probs(word):
    """P(agla word | word)"""
    counts = next_counts[word]
    total = sum(counts.values())
    return {w: round(c / total, 2) for w, c in counts.most_common()}


print("P(next | 'main') =", next_word_probs("main"))
print("P(next | 'chai') =", next_word_probs("chai"))
print("P(next | 'tum')  =", next_word_probs("tum"))
```

**Output:**
```
P(next | 'main') = {'chai': 0.5, 'coffee': 0.25, 'paani': 0.25}
P(next | 'chai') = {'peeta': 0.67, 'peete': 0.33}
P(next | 'tum')  = {'chai': 1.0}
```

Bas! Ye ek **bigram language model** hai: "main" ke baad 50% chance "chai". GPT/Claude isi idea ka mahaa-roop hain: ek word nahi, hazaaron tokens ka context dekhte hain, aur ginti ki jagah neural network se probability nikalte hain. 🧠

### 🐛 Bug dhundho

```python
import random
print(random.randint(1, 6) == 6 and random.randint(1, 6) == 6)
```

Riya bolti hai: "Ye ek hi dice ko check kar raha hai ki 6 hai." Galat! Har `randint` call ek **naya** dice roll hai, to ye "do alag dice dono pe 6" check kar raha hai (P = 1/36). Ek hi roll do baar check karna ho to pehle variable me rakho: `r = random.randint(1, 6)`. ✅

### 🧪 Khud karo (Mission)

- [ ] Simulation se nikalo: do dice ka **sum 7** aane ka chance (formula: 6/36 = 0.167). Kaunsa sum sabse zyada aata hai?
- [ ] Sikka 10 baar uchhaalo, "kam se kam ek heads" ka chance simulation aur formula (`1 - 0.5**10`) dono se nikalo
- [ ] Baby LLM ke corpus me 5 nayi lines jodo (apni pasand ka khaana 🍛), aur ek function `generate(start, n)` banao jo har step pe sabse probable agla word chune aur sentence banaye
- [ ] 🌶️ `generate` me sabse probable ki jagah **probability ke hisaab se random** word chuno: `random.choices(words, weights=probs)`. Har baar alag sentence banega. Yahi LLM ka "sampling" hai (Level 2 me temperature!)

> 💡 **Fun fact:** **Birthday paradox:** sirf **23 logon** ki class me 50% se zyada chance hai ki do logon ka birthday same ho! 🎂 Yakeen nahi? Simulation likh ke check karo (Boss Fight bonus).

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH13 1 "probability conditional bigram LLM"` 🔥

---

## 📅 Day 2: Bayes Theorem, Distributions aur Expected Value 🧠

### 📖 Samjho

**Bayes theorem** = nayi jaankari (evidence) milne pe apna andaza **update** karna.

Detective Byomkesh 🕵️ socho: shuru me 5 suspects, sab pe barabar shak (prior). Phir pata chala chor left-handed hai (evidence). Ab left-handed suspect pe shak badh gaya (posterior). Yahi Bayes hai.

```
                P(E | H) × P(H)
P(H | E)  =  ─────────────────────
                    P(E)

P(E) = P(E | H) × P(H)  +  P(E | not H) × P(not H)
```

| Term | Naam | Matlab |
|---|---|---|
| P(H) | **Prior** | Evidence se pehle ka andaza |
| P(E \| H) | **Likelihood** | Agar H sach hai, to E dikhne ka chance |
| P(H \| E) | **Posterior** | Evidence ke baad updated andaza |

**Example 1: Spam filter** 📧
- 20% emails spam hain: P(spam) = 0.20
- Spam me "lottery" word 60% emails me: P("lottery" | spam) = 0.60
- Normal (ham) emails me sirf 1%: P("lottery" | ham) = 0.01

Email me "lottery" dikha. Spam hone ka chance?

```
P(spam | lottery) = 0.60 × 0.20 / (0.60 × 0.20 + 0.01 × 0.80)
                  = 0.12 / 0.128 ≈ 0.94
```

20% se seedha **94%**! Ek word ne andaza badal diya. Gmail ka purana spam filter (Naive Bayes) isi idea pe tha.

**Example 2: Medical test (dimaag hila dega 🤯)**
- Bimari 1% logon ko hai.
- Test 99% bimar logon ko pakadta hai (sensitivity).
- 5% healthy logon ko bhi galti se positive bata deta hai (false positive).

Test positive aaya. Bimari ka asli chance? Zyaadatar log kahenge 99%. Asli answer: **~17%**! Kyunki healthy log itne zyada hain ki unke 5% false positives, bimar logon ke true positives se zyada ho jaate hain. Isliye doctor dobara test karwate hain. **Prior matter karta hai.** (LLM ke "AI-generated text detectors" pe bhi yahi problem hai: false positives!)

**Distributions** = "kaunsa result kitni baar aata hai" ka pattern.

| Distribution | Kya hai | Example |
|---|---|---|
| **Uniform** | Sab barabar chance | Dice ke 6 faces |
| **Binomial** | n baar try, har baar p chance, kitni success? | 10 toss me kitne heads |
| **Normal (Gaussian)** | Ghanti (bell) jaisa, beech me zyada, kinaaron pe kam | Height, exam marks, measurement errors |
| **Long-tail / skewed** | Zyaadatar chhote, kuch bahut bade | API latency, salaries, YouTube views |

**Expected Value (EV)** = lambe samay me **average** kya milega. Har result × uska probability, sab jodo.

```
EV = Σ (value × probability)
```

Mela ka game 🎪: ₹10 do, dice pe 6 aaya to ₹50 milenge.
EV = (1/6 × ₹50) + (5/6 × ₹0) − ₹10 = ₹8.33 − ₹10 = **−₹1.67 per game**. Lambe samay me tum haaroge, dukaan wala jeetega. Casinos aur lotteries hamesha negative EV pe chalte hain. 😏

AI me EV kahan? "Ye feature launch karein?" (expected profit), RL me "expected reward", aur LLM ki cost estimate (average tokens × price).

### 💻 Code karo

**Bayes** (`projects/ch13/bayes.py`):

```python
def bayes(prior, p_e_given_h, p_e_given_not_h):
    """Posterior P(H | E) nikalo."""
    evidence = p_e_given_h * prior + p_e_given_not_h * (1 - prior)
    return p_e_given_h * prior / evidence


print(f"P(spam | 'lottery') = {bayes(0.20, 0.60, 0.01):.3f}")
print(f"P(bimari | test +)  = {bayes(0.01, 0.99, 0.05):.3f}")

# Doosra test bhi positive? Pehle wala posterior ab naya prior hai!
first = bayes(0.01, 0.99, 0.05)
print(f"Do baar positive    = {bayes(first, 0.99, 0.05):.3f}")
```

**Output:**
```
P(spam | 'lottery') = 0.938
P(bimari | test +)  = 0.167
Do baar positive    = 0.798
```

Dekha? Ek positive pe 17%, do positive pe 80%. Har nayi evidence andaza update karti hai. Yahi "Bayesian thinking" hai. 🧠

**Mini Naive Bayes spam filter** (`projects/ch13/spam_filter.py`):

```python
import math
from collections import Counter

spam = ["win free lottery now", "free prize win", "claim your free lottery prize"]
ham = ["meeting at 5 pm", "send the project report", "lunch at 1 pm free hai kya"]


def word_counts(msgs):
    c = Counter()
    for m in msgs:
        c.update(m.split())
    return c


spam_c, ham_c = word_counts(spam), word_counts(ham)
vocab = set(spam_c) | set(ham_c)


def log_score(msg, counts, prior):
    """log P(class) + Σ log P(word | class); +1 = Laplace smoothing."""
    total = sum(counts.values())
    score = math.log(prior)
    for w in msg.split():
        score += math.log((counts[w] + 1) / (total + len(vocab)))
    return score


for msg in ["free lottery", "project meeting at 5", "free lunch", "win a prize"]:
    s, h = log_score(msg, spam_c, 0.5), log_score(msg, ham_c, 0.5)
    print(f"{msg!r:24} → {'SPAM 🚫' if s > h else 'HAM ✅'}")
```

**Output:**
```
'free lottery'           → SPAM 🚫
'project meeting at 5'   → HAM ✅
'free lunch'             → SPAM 🚫
'win a prize'            → SPAM 🚫
```

Oops! "free lunch" (dost ka lunch invite 🍱) **SPAM** ho gaya. Kyun? Training data me "free" 3 baar spam me aur sirf 1 baar ham me aaya, to "free" ka vote bahut bhaari pada. **Chhota data = galat seekh.** Asli filters lakhon emails se seekhte hain (Mission me isse theek karoge).

"Naive" kyun? Kyunki ye maan leta hai ki har word **independent** hai (jo sach nahi, "free" aur "lunch" saath aate hain). Phir bhi kaafi achha chalta hai! **Laplace smoothing (+1)** isliye ki naya word (jaise "a") probability ko 0 na kar de, warna poora product 0. **log** isliye ki bahut saari chhoti probabilities multiply karne se number itna chhota ho jaata hai ki computer use 0 maan leta hai (underflow); log me multiply → plus ho jaata hai. LLMs bhi "log-probabilities" (logprobs) me hi kaam karte hain!

**Distribution + Expected Value** (`projects/ch13/distributions.py`):

```python
import random
from collections import Counter

random.seed(1)

# Binomial: 10 coin toss me kitne heads? 10,000 baar experiment
heads = [sum(random.random() < 0.5 for _ in range(10)) for _ in range(10_000)]
c = Counter(heads)
for k in range(11):
    print(f"{k:2} {'█' * (c[k] // 100)} {c[k]}")

# Expected value: mela ka dice game
ev = (1 / 6) * 50 - 10
games = 100_000
profit = sum((50 if random.randint(1, 6) == 6 else 0) - 10 for _ in range(games))
print(f"Formula EV: ₹{ev:.2f} | Simulation: ₹{profit / games:.2f} per game")
```

**Output:**
```
 0  4
 1 █ 107
 2 ████ 459
 3 ███████████ 1198
 4 ███████████████████ 1972
 5 ████████████████████████ 2484
 6 ███████████████████ 1994
 7 ████████████ 1222
 8 ████ 455
 9  95
10  10
Formula EV: ₹-1.67 | Simulation: ₹-1.70 per game
```

Ghanti (bell) dekho: 5 heads sabse zyada, 0 ya 10 bahut kam. Yahi binomial distribution ki shakal hai, aur n bada karo to ye **normal distribution** jaisi ho jaati hai. 🔔 Aur EV: formula −1.67, simulation −1.70. Mela wala hi jeetega. 😏

### 🐛 Bug dhundho

```python
import random
for _ in range(5):
    random.seed(42)
    print(random.randint(1, 6), end=" ")
```

Output: `6 6 6 6 6`. Dice "kharab" hai? 🤔 Nahi! `seed` **loop ke andar** hai, to har baar random generator reset ho ke same number deta hai. Seed program ke shuru me **ek baar** lagao. ✅

### 🧪 Khud karo (Mission)

- [ ] `bayes()` se: agar spam sirf 5% emails ho (prior 0.05), to "lottery" wale email ka posterior kya hoga? Prior ka asar dekho
- [ ] Spam filter me 3-4 aise ham messages jodo jisme "free" ho ("free hai kya kal?"), taaki "free lunch" HAM ban jaaye. Phir 5 naye messages test karo. Kaunsa galat classify hua, aur kyun?
- [ ] **KBC EV:** ₹3,20,000 jeet chuke ho. Agla sawal sahi = ₹6,40,000, galat = ₹3,20,000 se gir ke ₹1,60,000 (maan lo). Tumhe 60% yakeen hai. Khelna chahiye ya quit? EV nikalo 💰
- [ ] 🌶️ Binomial histogram ko p = 0.7 (biased sikka) ke saath banao. Ghanti kis taraf khiski?

> 💡 **Pro tip:** Interview me Bayes ka sawal aaye to formula ratne ki jagah **1000 logon ka table** banao: "1000 me se 10 bimar, unme 9.9 positive; 990 healthy, unme 49.5 positive. Positive kul 59.4, bimar 9.9 → 17%." Interviewer ko intuition dikhegi, jo formula se zyada impress karti hai. 🎯

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH13 2 "bayes naive bayes distributions EV"` 🔥

---

## 📅 Day 3: Statistics: mean, median, std, percentiles aur sach-jhooth 📊

### 📖 Samjho

**Central tendency** (beech ka number kya hai?):

| Measure | Kaise | Kab use |
|---|---|---|
| **Mean** (average) | Sab jodo ÷ ginti | Data symmetric ho, outliers na hon |
| **Median** | Sort karke beech wala | Skewed data (salary, latency, house price) |
| **Mode** | Sabse zyada baar aane wala | Categories (sabse popular size/colour) |

**Outlier ka khel:** Ek office me 9 log ₹30,000 kamate hain, aur CEO ₹50,00,000.
- Mean = (9 × 30,000 + 50,00,000) / 10 = **₹5,27,000** 🤡 (kisi ki salary itni nahi!)
- Median = **₹30,000** ✅ (asli "typical" salary)

Isliye news me "average income" bhrami ho sakta hai, aur latency me average **jhooth** bolta hai.

**Spread** (data kitna faila hai?):
- **Range** = max − min (ek outlier se barbaad).
- **Variance** = har value ka mean se door hone ka square, ka average.
- **Standard deviation (std, σ)** = √variance. Same unit me (marks me, ms me). "Typically log mean se kitna door hain."

Do classes, dono ka mean 70: Class A ke marks 68-72 (std chhota, sab ek jaise), Class B ke 30-100 (std bada). Mean same, kahani alag!

`statistics.stdev` (sample, n−1 se divide) vs `statistics.pstdev` (population, n se divide). Jab tumhare paas poore data ka sirf ek **sample** ho, to `stdev` (n−1 thoda bada answer deta hai, kyunki sample asli spread ko kam aankta hai).

**Normal distribution aur 68-95-99.7 rule** 🔔

```
                    ▁▃▆█▆▃▁
           ←──── 68% (μ ± 1σ) ────→
        ←─────── 95% (μ ± 2σ) ───────→
     ←────────── 99.7% (μ ± 3σ) ─────────→
```

Exam ka mean 70, std 10 → lagbhag 68% bachche 60-80 ke beech, 95% bachche 50-90 ke beech.

**Z-score** = "mean se kitne std door ho?": `z = (x − μ) / σ`. 95 marks → z = 2.5 → top ~1%. Alag exams ko compare karne ke liye (JEE vs boards) z-score kaam aata hai. Anomaly detection me |z| > 3 = "kuch gadbad hai" 🚨.

**Percentiles** = "kitne % values isse neeche hain?"
- **p50** = median (aadhi requests isse fast).
- **p95** = 95% requests isse fast; 5% isse slow.
- **p99** = 100 me se sabse slow 1 ko chhod ke sabse slow.

**AI engineer ke liye kyun zaroori?** LLM API latency long-tail hoti hai: zyaadatar 1 second, kuch 30 second (timeout!). Average 3 second dikhega jo kisi bhi asli user ka experience nahi. **SLA aur dashboards p50/p95/p99 pe banate hain.** Level 4 me roz dekhoge.

**Correlation** = do cheezein saath-saath badhti/ghatti hain? −1 (ulta) se +1 (seedha), 0 = koi rishta nahi.

⚠️ **Correlation ≠ Causation!** Garmiyon me ice-cream ki bikri aur doobne ki ghatnaayein dono badhti hain (correlation high). Kya ice-cream doobne ka kaaran hai? Nahi! Dono ka asli kaaran **garmi** hai (ise **confounder** kehte hain). 🍦🏊 Data science interviews ka favourite sawal.

**Sampling** = poori population (crore log) ki jagah ek hissa (sample) dekhna. Sample **random** hona chahiye.
- **Sampling bias:** sirf Twitter pe survey karke "India kya sochta hai" bolna. ❌
- **Survivorship bias:** sirf successful startups dekh ke "college chhodo, ameer bano". ❌
- AI me: training data jis group ka zyada, model usi pe achha (bias!). Level 3 ke Responsible AI chapter me detail.

### 💻 Code karo

**Mean, median, std, z-score** (`projects/ch13/stats_basics.py`):

```python
import statistics as st

marks = [35, 42, 58, 61, 61, 67, 72, 75, 78, 81, 84, 88, 91, 95, 99]
print("mean  :", round(st.mean(marks), 2))
print("median:", st.median(marks))
print("mode  :", st.mode(marks))
print("stdev :", round(st.stdev(marks), 2), "(sample)")
print("pstdev:", round(st.pstdev(marks), 2), "(population)")

# Outlier ka asar 💰
salaries = [30_000] * 9 + [50_00_000]
print(f"Salary mean ₹{st.mean(salaries):,.0f} vs median ₹{st.median(salaries):,.0f}")

# Z-score: mean 70, std 10
for x in [70, 85, 95, 40]:
    print(f"marks {x} → z = {(x - 70) / 10:+.1f}")
```

**Output:**
```
mean  : 72.47
median: 75
mode  : 61
stdev : 18.66 (sample)
pstdev: 18.03 (population)
Salary mean ₹527,000 vs median ₹30,000
marks 70 → z = +0.0
marks 85 → z = +1.5
marks 95 → z = +2.5
marks 40 → z = -3.0
```

**Latency percentiles: average kaise jhooth bolta hai** (`projects/ch13/latency.py`):

```python
import math
import statistics as st

latencies_ms = [120, 135, 140, 150, 155, 160, 170, 180, 190, 200,
                210, 220, 230, 250, 280, 300, 350, 900, 2500, 8000]


def percentile(data, p):
    """Nearest-rank method: sorted list me ceil(p% × n)-th value."""
    s = sorted(data)
    k = math.ceil(p / 100 * len(s))
    return s[max(k, 1) - 1]


print("mean:", st.mean(latencies_ms), "ms")
for p in (50, 95, 99):
    print(f"p{p}: {percentile(latencies_ms, p)} ms")
slow = sum(x > 1000 for x in latencies_ms)
print(f"1 second se slow: {slow}/{len(latencies_ms)} = {slow / len(latencies_ms):.0%}")
```

**Output:**
```
mean: 742 ms
p50: 200 ms
p95: 2500 ms
p99: 8000 ms
1 second se slow: 2/20 = 10%
```

Mean 742 ms bol raha hai "theek-thaak". Asli kahani: aadhe users ko 200 ms (mast), lekin 5% users 2.5 second+ wait kar rahe hain. Dashboard me sirf average hota to ye problem chhup jaati. 🕵️

> NumPy me `np.percentile(data, 95)` default me **interpolation** karta hai (do values ke beech ka number), to answer thoda alag aa sakta hai (yahan 2775). Dono sahi hain, bas method alag. Report karte waqt method consistent rakho.

**68-95-99.7 rule aur correlation** (`projects/ch13/normal_corr.py`):

```python
import random
import statistics as st

random.seed(0)
data = [random.gauss(70, 10) for _ in range(100_000)]     # mean 70, std 10
for k in (1, 2, 3):
    inside = sum(70 - k * 10 <= x <= 70 + k * 10 for x in data) / len(data)
    print(f"μ ± {k}σ ke andar: {inside:.1%}")

study_hours = [1, 2, 2, 3, 4, 5, 6, 7]
exam_marks = [35, 45, 50, 55, 62, 70, 78, 85]
print("correlation(study, marks) =", round(st.correlation(study_hours, exam_marks), 3))

ice_cream = [20, 35, 50, 80, 95, 60, 30]       # roz ki bikri (mahine-wise)
drowning = [2, 3, 5, 8, 9, 6, 3]               # usi mahine ki ghatnaayein
print("correlation(ice cream, drowning) =", round(st.correlation(ice_cream, drowning), 3))
```

**Output:**
```
μ ± 1σ ke andar: 68.5%
μ ± 2σ ke andar: 95.4%
μ ± 3σ ke andar: 99.7%
correlation(study, marks) = 0.993
correlation(ice cream, drowning) = 0.996
```

Dono correlations ~0.99! Padhai → marks me causation ka logical reason hai. Ice-cream → doobna me nahi (asli kaaran garmi). **Number same, matlab alag.** Data ke saath common sense zaroori hai. 🧠

### 🧪 Khud karo (Mission)

- [ ] Apni class/doston ke 15 (real ya fake) marks lo. Mean, median, mode, stdev, aur har student ka z-score nikalo. Kaun "outlier" hai (|z| > 2)?
- [ ] Latency list me ek aur 30,000 ms (timeout) jodo. Mean aur p50 me se kaun zyada badla? Kyun?
- [ ] `statistics.quantiles(latencies_ms, n=100)` padho (docs) aur uske p95 ko apne `percentile()` se compare karo
- [ ] 🌶️ **Sampling bias simulate karo:** 1 lakh "logon" ki income banao (`random.lognormvariate(10, 1)`, ye long-tail deta hai). Population median nikalo. Phir (a) random 100 ka sample, (b) sirf top 1000 me se 100 ka sample. Dono ka median compare karo

> 💡 **Pro tip:** Koi bhi number report karo (latency, accuracy, cost) to saath me **spread** bhi do: "p50 200 ms, p95 2.5 s" ya "accuracy 87% ± 2%". Akela average aadha sach hai. Senior engineers yahi poochhte hain. 📏

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH13 3 "mean median std percentiles correlation"` 🔥

---

## 📝 Complete Revision Notes

> Exam ya interview se pehle sirf ye padho, poora chapter revise ho jayega. 📚

### 1. Probability basics
- **P(A)** 0 se 1 ke beech. Equally likely results: favourable / total.
- **Complement:** P(not A) = 1 − P(A).
- **AND (independent):** P(A and B) = P(A) × P(B).
- **OR:** P(A or B) = P(A) + P(B) − P(A and B).
- **Independent:** ek ka result doosre ko affect nahi karta. Gambler's fallacy = ye bhoolna.
- **Simulation (Monte Carlo):** bahut baar experiment karke estimate. Law of Large Numbers: zyada trials → true value ke paas. `random.seed()` se reproducible.

### 2. Conditional probability
- **P(A | B)** = P(A and B) / P(B) = "B ho chuka hai to A ka chance".
- P(A | B) ≠ P(B | A).
- **LLM = P(next token | context)**. Bigram model = sirf pichle word pe condition (ginti se).

### 3. Bayes theorem
- P(H | E) = P(E | H) · P(H) / P(E); P(E) = P(E|H)P(H) + P(E|¬H)P(¬H).
- Prior → evidence → posterior. Posterior agli evidence ka prior ban jaata hai.
- Base rate (prior) bahut matter karta hai (medical test: 99% accurate test, phir bhi 17%).
- **Naive Bayes:** words ko independent maan ke multiply; Laplace smoothing (+1); log-probabilities (underflow se bachav).

### 4. Distributions
- **Uniform** (sab barabar), **Binomial** (n trials, p success; ghanti jaisa), **Normal** (bell curve; μ, σ), **Long-tail/skewed** (latency, income).
- **68-95-99.7:** μ ± 1σ, 2σ, 3σ.

### 5. Expected value
- EV = Σ value × probability. Lambe samay ka average. Negative EV games (lottery, casino) me lambe samay me haar.

### 6. Descriptive statistics
- **Mean** (outliers se khinchta hai), **median** (robust, skewed data ke liye), **mode** (categories).
- **Variance/Std:** spread. `stdev` (sample, n−1) vs `pstdev` (population, n).
- **Z-score:** (x − μ)/σ. |z| > 3 ≈ anomaly.
- **Percentiles:** p50 = median, p95/p99 = tail. Latency/SLA ke liye mean nahi, percentiles.

### 7. Correlation, sampling
- Correlation −1..+1; **causation nahi**. Confounder (garmi → ice-cream + doobna).
- Random sample chahiye. Sampling bias, survivorship bias. AI me biased data → biased model.

### 📋 Cheat-sheet

| Kaam | Formula / Code |
|---|---|
| Probability | `favourable / total` |
| NOT | `1 - p` |
| AND (independent) | `p1 * p2` |
| Conditional | `P(A and B) / P(B)` |
| Bayes | `p_e_h * prior / (p_e_h * prior + p_e_nh * (1 - prior))` |
| Expected value | `sum(v * p for v, p in outcomes)` |
| Reproducible random | `random.seed(42)` |
| Mean / median / mode | `statistics.mean/median/mode(data)` |
| Std (sample) | `statistics.stdev(data)` |
| Z-score | `(x - mu) / sigma` |
| Percentile | `np.percentile(data, 95)` ya `statistics.quantiles(data, n=100)` |
| Correlation | `statistics.correlation(x, y)` / `np.corrcoef(x, y)[0, 1]` |
| Count frequencies | `collections.Counter(data)` |

### ⚠️ Common galtiyan
1. P(A | B) aur P(B | A) ko same samajhna.
2. Base rate (prior) ignore karna (medical test wali galti).
3. Dependent events ko multiply karna jaise independent hon.
4. Skewed data (salary, latency) ke liye mean report karna.
5. Sirf average dena, spread (std/percentiles) nahi.
6. Correlation dekh ke causation bol dena.
7. Biased sample se poori population ke baare me conclusion.
8. Simulation me `seed` na lagana aur phir "result badal gaya" pe confuse hona.

### 🔑 Yaad rakhne wali 5 baatein
1. LLM = P(next token | context): probability machine.
2. Bayes: prior + evidence → posterior; base rate kabhi mat bhoolo.
3. Formula mushkil? Simulation karo (Monte Carlo).
4. Latency/salary me median aur p95/p99, mean nahi.
5. Correlation ≠ causation; sample random hona chahiye.

---

## 🧠 Quiz Time

**Q1.** Ek sikka 3 baar uchhala. Teeno baar heads aane ka chance?
<details><summary>Answer dekho 👀</summary>

1/2 × 1/2 × 1/2 = **1/8 = 0.125**. Har toss independent, to multiply.
</details>

**Q2.** Ek sikke pe lagataar 5 heads aaye. Chhathi baar heads ka chance?
<details><summary>Answer dekho 👀</summary>

**0.5**. Sikke ki memory nahi hoti; har toss independent hai. "Ab to tails aayega" sochna Gambler's fallacy hai.
</details>

**Q3.** Output kya hoga?
```python
import statistics as st
print(st.mean([1, 2, 3, 100]), st.median([1, 2, 3, 100]))
```
<details><summary>Answer dekho 👀</summary>

`26.5 2.5`. Mean outlier (100) ki wajah se upar khinch gaya; median (2 aur 3 ka average) robust raha.
</details>

**Q4.** Disease 2% logon me hai. Test 90% bimar logon ko pakadta hai, aur 10% healthy logon ko galti se positive bolta hai. Positive aaye to bimari ka chance lagbhag kitna?
<details><summary>Answer dekho 👀</summary>

0.90 × 0.02 / (0.90 × 0.02 + 0.10 × 0.98) = 0.018 / (0.018 + 0.098) = 0.018 / 0.116 ≈ **0.155 (~16%)**. Base rate kam hai, to false positives zyada.
</details>

**Q5.** API latency report karni hai. Mean, median aur p95 me se kaunse 2 numbers doge, aur kyun?
<details><summary>Answer dekho 👀</summary>

**p50 (median)** = typical user ka experience; **p95 (ya p99)** = slow tail jo users ko pareshaan karti hai. Mean long-tail latency me misleading hota hai.
</details>

**Q6.** 🐛 Bug dhundho: Ye code "do dice ka sum 12" ka chance nikalna chahta hai, lekin answer ~1/6 aa raha hai, 1/36 nahi.
```python
import random
hits = 0
for _ in range(100_000):
    d = random.randint(1, 6)
    if d + d == 12:
        hits += 1
print(hits / 100_000)
```
<details><summary>Answer dekho 👀</summary>

Sirf **ek** dice roll hua (`d`) aur usi ko do baar joda. `d + d == 12` matlab bas `d == 6` (P = 1/6). Fix: `d1, d2 = random.randint(1, 6), random.randint(1, 6)` aur `d1 + d2 == 12`.
</details>

**Q7.** Mean 60, std 8 wale exam me 76 marks ka z-score? Lagbhag kitne % students isse upar?
<details><summary>Answer dekho 👀</summary>

z = (76 − 60) / 8 = **2**. Normal distribution me μ ± 2σ ke andar 95%, to upar wali tail me lagbhag **2.5%** students.
</details>

**Q8.** Data me dikha: "jo users dark mode use karte hain, wo app pe 30% zyada time bitaate hain." Kya dark mode ko default kar dene se sab users ka time 30% badh jayega?
<details><summary>Answer dekho 👀</summary>

Zaroori nahi. Ye **correlation** hai, causation nahi. Ho sakta hai power users (jo pehle se zyada time bitaate hain) settings explore karke dark mode on karte hon (confounder). Causation ke liye **A/B test** chahiye (Level 4 me).
</details>

---

## 👾 Boss Fight: 🎲 Chance Lab + 📊 Exam Score Analyzer

**Mission:** Do tools banao: (A) ek simulator jo probability ke sawal experiments se solve kare, (B) ek analyzer jo kisi bhi class ke marks ka poora statistical report de.

**Folder:** `projects/ch13-stats/`

**Part A: Chance Lab (`chance_lab.py`)**
1. `argparse` CLI (Ch05 yaad hai?) with subcommands:
   - `dice --n 2 --target 7 --trials 100000` → sum = target ka chance (simulation + formula, dono)
   - `coin --tosses 10 --p 0.5 --trials 10000` → heads ka text histogram (Day 2 jaisa)
   - `birthday --people 23 --trials 20000` → kam se kam do logon ka same birthday ka chance 🎂
2. Har command `--seed` le (default 42) taaki result reproducible ho.
3. Simulation aur formula ka difference print karo.

**Part B: Exam Score Analyzer (`analyzer.py`)**
1. Input: `marks.csv` (`name,subject,marks`). 3 subjects, 20+ students ka data khud banao (ya Python se generate karo).
2. Har subject ke liye: count, mean, median, mode, stdev, min, max, p25/p50/p75/p90.
3. Har student ka har subject me **z-score**; |z| > 2 wale "outliers" list karo (star performers ⭐ ya help chahiye 🆘).
4. Text histogram (10-10 marks ke buckets: `30-39 ████`).
5. Subjects ke beech **correlation** (maths vs physics, maths vs hindi).
6. Report ko `report.md` me likho (Ch05 ka file writing!).

**Done ki pehchaan (acceptance criteria):**
- [ ] `python chance_lab.py birthday --people 23` ka answer ~0.50 aata hai
- [ ] Same `--seed` pe har baar same output
- [ ] Analyzer kharab rows (khaali marks, "abc") ko skip karta hai aur warning deta hai (try/except!)
- [ ] `report.md` me har subject ka table + outliers + histogram + correlation
- [ ] Code me kam se kam 1 function ke liye `pytest` test (jaise `percentile([1,2,3,4], 50) == 2`)
- [ ] README me 2 example commands aur sample report ka screenshot

**🌶️ Bonus:**
- Monty Hall problem simulate karo (3 darwaze, ek me car 🚗): switch karna better hai ya nahi? (Answer tumhe chaunka dega!)
- Analyzer me "class ke average se 1σ neeche" students ke liye automatic encouragement message 💪
- Baby LLM (Day 1) ko trigram (pichle 2 words) pe upgrade karo aur dekho text kitna better banta hai

> Project ko `projects/ch13-stats/` me rakho, README likho, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Conditional probability kya hai? LLM se kaise juda hai? | P(A\|B) = B diya hua ho to A ka chance. LLM har step pe P(next token \| previous tokens) model karta hai aur usme se token chunta (sample) hai. |
| Bayes theorem ek real example se samjhao. | Spam filter: prior P(spam) ko word "lottery" ki likelihood se update karke posterior P(spam\|lottery). Medical test: base rate kam ho to positive result ka matlab bhi kam. |
| Naive Bayes "naive" kyun hai? | Features (words) ko class diye hone pe independent maanta hai, jo aksar sach nahi. Phir bhi text classification me fast aur decent baseline. |
| Mean vs median kab? | Symmetric data, no outliers → mean. Skewed/outliers (salary, latency) → median. |
| p95/p99 latency kyun track karte hain? | Tail latency users ka asli bura experience dikhati hai; mean usse chhupa deta hai. SLAs percentiles pe define hote hain. |
| Standard deviation kya batata hai? Sample std me n−1 kyun? | Values mean se typically kitni door hain. Sample se population ka spread estimate karte waqt n−1 (Bessel's correction) bias theek karta hai. |
| Correlation vs causation? | Correlation = saath badalna. Causation = ek doosre ko cause kare. Confounders ho sakte hain; causation ke liye controlled experiment (A/B test). |
| Expected value kya hai, ek AI use case? | Σ value × probability. Jaise expected cost per request = avg input tokens × input price + avg output tokens × output price. |

---

## 🌍 Real Duniya me

- **LLM decoding:** Model har token pe vocabulary pe ek probability distribution deta hai. Greedy (sabse probable), sampling, top-k/top-p, temperature: sab is distribution ke saath khel hai (Level 2 ka "LLM andar se" chapter). API me "logprobs" yahi log-probabilities hain.
- **Monitoring:** Har production dashboard p50/p95/p99 latency, error rate, aur cost per request dikhata hai. Anomaly alerts z-score jaise ideas pe chalte hain.
- **Evaluation & A/B testing:** "Naya prompt purane se behtar hai?" Ye statistics ka sawal hai: sample size, variance, confidence (Level 4: Evaluation at Scale).
- **Spam/fraud/classification:** Naive Bayes aaj bhi fast baseline hai; UPI fraud detection jaise systems probability scores pe threshold lagate hain (precision vs recall ka trade-off, agle chapters me).
- **Bias:** Jis data se model seekhta hai, wo population ka sahi sample nahi ho to model kuch groups pe kharab chalega. Responsible AI ka bada hissa yahi hai.

---

## 📚 Free Resources

- **Khan Academy: Statistics and Probability** (free, beginner friendly): https://www.khanacademy.org/math/statistics-probability
- **StatQuest with Josh Starmer** (YouTube): "Probability vs Likelihood", "Bayes' Theorem", "Naive Bayes", "Standard Deviation" videos search karein
- **3Blue1Brown: "Bayes theorem, the geometry of changing beliefs"** (YouTube pe search karein)
- **Seeing Theory** (Brown University, visual probability): https://seeing-theory.brown.edu/
- **Python `statistics` module docs:** https://docs.python.org/3/library/statistics.html
- **Python `random` module docs:** https://docs.python.org/3/library/random.html
- **Think Stats** by Allen Downey (free online book, Python ke saath; "Think Stats Green Tea Press" search karein)

---

## ✅ Chapter Checklist

- [ ] Probability ke NOT / AND / OR rules examples ke saath
- [ ] Independent events aur Gambler's fallacy samjha
- [ ] Conditional probability table se nikaal sakta hoon; P(A|B) ≠ P(B|A)
- [ ] Baby bigram LLM chalaya; "P(next token | context)" samajh aaya
- [ ] Bayes theorem: spam aur medical test examples khud solve kiye
- [ ] Naive Bayes spam filter ka code samjha (smoothing + logs)
- [ ] Distributions (uniform, binomial, normal, long-tail) pehchaan sakta hoon
- [ ] Expected value nikal sakta hoon
- [ ] Mean/median/mode/std/z-score/percentiles code me
- [ ] p50/p95/p99 kyun important hain, samjha sakta hoon
- [ ] Correlation ≠ causation aur sampling bias examples
- [ ] Boss Fight (Chance Lab + Analyzer) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🎲 CHANCE CHAMPION  UNLOCKED!  🎉
   +160 XP  ·  Chapter L1-CH13 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH13
git add . && git commit -m "Complete L1-CH13: Probability aur Statistics" && git push
```

## ⏭️ Agle Chapter me...

Tumhare baby LLM ne 20 words pe turant jawab diya. Lekin 10 crore words pe? Ek dict lookup (O(1)) aur ek list search (O(n)) me farak 1 second aur 3 ghante ka ho sakta hai! ⏱️ Google, Amazon, aur har MNC interview me sabse pehla filter **DSA (Data Structures & Algorithms)** hota hai. Agle chapter me **Big-O** ko stopwatch se naapenge, aur **hashmap** (Python ka dict) ki taakat se LeetCode ke famous problems (Two Sum!) todenge. ⚡

👉 [L1-CH14: DSA 1: Big-O Arrays Hashmaps](ch14-dsa-bigo-arrays-hashmaps.md)

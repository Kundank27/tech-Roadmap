# 🗓️ C-CH01: Monthly Study Plan

> ⏱️ **Time:** 1 din (2 ghante/din) · 🏅 **Badge:** 🗓️ Planner Pro · ⭐ **XP:** 1 × 20 + 50 = 70
> 🎯 **Is chapter ke baad tum kar paoge:** Apna khud ka 12 mahine ka calendar bana paoge (asli dates ke saath), har hafte ka rhythm set kar paoge, aur peeche reh gaye to wapas track pe aana jaanoge.
> 📌 **Pehle ye aana chahiye:** [L0-CH00: Setup aur Game ke Rules](../00-start-here/ch00-setup-aur-game-rules.md) (tracker chalana aana chahiye)

---

## 🎬 Kahani: Board exam wala "time table" yaad hai?

10th ke board exams se pehle sabne ek sundar sa time table banaya tha. 🗒️ Rang-birangi pens, "6 baje uthna, 7-9 Maths, 9-11 Science"...

Aur phir? 3 din chala. Chauthe din cricket match aa gaya. 🏏 Paanchve din cousin ki shaadi. Time table diwar pe latka raha, aur hum "kal se pakka" bolte rahe. 😅

Problem time table me nahi tha. Problem ye thi ki:
1. Wo **realistic** nahi tha (14 ghante padhai roz? seriously?)
2. Usme **buffer** nahi tha (shaadi, bimaari, mood off)
3. Usme **checkpoints** nahi the (pata hi nahi chalta tha ki hum aage hain ya peeche)

Ab tumhare saamne 12 mahine ka safar hai: zero se AI Engineer tak. Ye safar marathon hai, sprint nahi. 🏃‍♂️ Aur marathon jeetne wale runners ek cheez pe sabse zyada dhyan dete hain: **pace** (raftaar).

Is chapter me hum ek aisa plan banayenge jo **2 ghante roz, 6 din hafta** pe chale, jisme buffer ho, monthly demos ho, aur jab life beech me aaye to wapas track pe aane ka tareeka bhi ho. 💪

---

## 📅 Day 1: Apna 12-Month Battle Plan banao

### 📖 Samjho

#### 1. Pehle hisaab: total kitna kaam hai?

Is roadmap ke har chapter me "Days" hain (`tracker/badges.csv` me likha hai). Sab jod do:

| Stage | Study din | Ghante (2/din) | Hafte (6 din/hafta) |
|---|---|---|---|
| 🎮 Start Here | 2 | 4 | ~0.3 |
| 🌱 Level 1: Foundation | 74 | 148 | ~12.3 |
| 🌿 Level 2: ML + Early GenAI | 70 | 140 | ~11.7 |
| 🌳 Level 3: GenAI Engineering | 77 | 154 | ~12.8 |
| 🏔️ Level 4: Production + LLMOps | 77 | 154 | ~12.8 |
| 💼 Career | 8 | 16 | ~1.3 |
| **Total** | **308** | **616** | **~51.3 hafte ≈ 12 mahine** |

Ek mahine me lagbhag 4.33 hafte hote hain. 4.33 × 6 = **~26 study din/mahina**. 308 ÷ 26 ≈ 11.8 mahine. Matlab plan bilkul 12 mahine me fit hota hai, aur thoda sa buffer bhi bachta hai. ✅

> 🤔 **Socho:** Agar tum roz 2 ki jagah 1 ghanta do to kitna time lagega? (Answer: ~24 mahine. Isiliye "thoda kam, lekin roz" > "bahut zyada, kabhi-kabhi".)

#### 2. "Study din" ka matlab kya hai?

Ek **study din = ~2 ghante focused kaam**. Phone silent, notifications band. Ye 2 ghante aise baanto:

| Time | Kya karna | Kyun |
|---|---|---|
| 0:00 - 0:10 | Kal ka recap: apne notes / last Day ki revision notes dekho | Dimaag "warm up" hota hai |
| 0:10 - 0:55 | 📖 **Samjho** padho, apne words me notes likho | Concept clear |
| 0:55 - 1:45 | 💻 **Code karo** + 🧪 **Khud karo** missions | Haath se karoge tabhi yaad rahega |
| 1:45 - 2:00 | `progress.py log`, `git commit + push`, kal ka ek line plan | Streak 🔥 + green squares |

**Rule of thumb:** padhne aur karne ka ratio **40:60** rakho. Sirf video dekh ke koi engineer nahi banta, jaise sirf cricket dekh ke koi Virat Kohli nahi banta. 🏏

#### 3. Weekly rhythm (hafte ka tempo)

| Din | Kaam |
|---|---|
| Mon - Fri | Naya content: 1 Day per din |
| Saturday | 1 Day naya content **ya** Boss Fight / catch-up. Plus 15 min: hafte ka mini-demo (README update, screenshot) |
| Sunday | 😴 Aaram ya **revision**: hafte ke saare chapters ke "📝 Complete Revision Notes" + quiz dobara. Naya content nahi. |

**Sunday kyun khaali?** Teen wajah:
1. **Buffer:** hafte me koi din miss hua to Sunday pe pura kar lo.
2. **Spaced revision:** Dimaag cheezein tab pakki karta hai jab tum unhe kuch din baad dobara dekhte ho (isko *spaced repetition* kehte hain).
3. **Burnout se bachav:** 12 mahine lambe hain. Aaram bhi training ka hissa hai, jaise cricketers ka rest day.

Tracker me hafte me 1 **freeze** milta hai (`python tracker/progress.py freeze`). Bimaar ho ya exam ho to streak bachane ke liye use karo. 🧊

#### 4. 12-Month Master Plan (asli chapters ke saath)

Neeche wala table `tracker/badges.csv` ke day counts se banaya gaya hai (26 study din = 1 mahina). Career chapters bhi sahi jagah slot kiye gaye hain.

| Month | Chapters | Study din | Month-end Demo 🎥 |
|---|---|---|---|
| **1** | L0-CH00, **C-CH01**, L1-CH01 → L1-CH05 (Python basics, collections, functions, files/JSON) | 25 | CLI app: bill generator / expense tracker jo JSON me save kare |
| **2** | L1-CH06 → L1-CH11 (OOP, pro setup, Git, Linux, SQL, HTTP + FastAPI) | 26 | GitHub pe pehla FastAPI app jo SQLite se data de |
| **3** | L1-CH12 → L1-CH18 (Math 1-2, DSA 1-2, ML intro, **pehla AI chatbot**, Level 1 Boss) | 26 | 🤖 Terminal chatbot + 🏆 Foundation Finisher |
| **4** | L2-CH01 → L2-CH06 (NumPy, Pandas, scikit-learn, gradient descent, neural nets, PyTorch) | 26 | Ek ML model (Kaggle-style dataset) + PyTorch se chhota neural net |
| **5** | L2-CH07 → L2-CH12 (DSA 3-4, tokens/embeddings, Transformers, LLM internals, prompting) | 25 | Prompt library + "attention kaise kaam karta hai" ka notebook |
| **6** | L2-CH13 → L2-CH17, **C-CH02, C-CH03**, L3-CH01 (LLM APIs, semantic search, auth/JWT, **PDF Q&A bot**, Level 2 Boss, certs, portfolio, chunking) | 26 | 📄 PDF Q&A bot live demo + polished GitHub profile |
| **7** | L3-CH02 → L3-CH07 (vector DB, reranking + citations, LangChain/LlamaIndex, tool use, agents, multi-agent) | 27 | Tool-using agent jo apne RAG se answer de |
| **8** | L3-CH08 → L3-CH13 (open-source models, LoRA/QLoRA, multimodal, evaluation, guardrails, Responsible AI) | 25 | Fine-tuned chhota model + eval report (numbers ke saath) |
| **9** | L3-CH14 → L3-CH17, **C-CH04**, L4-CH01 (Graphs, DP, **Enterprise Doc Assistant**, Level 3 Boss, resume, async FastAPI) | 28 | 🏢 Enterprise Document Assistant + resume v1 + LinkedIn ready |
| **10** | L4-CH02 → L4-CH04, **C-CH05**, L4-CH05, L4-CH06 (Docker, K8s, CI/CD, interview strategy, LLMOps, observability) | 25 | Dockerized app CI/CD ke saath, tracing dashboard. **Applications shuru!** 📨 |
| **11** | L4-CH07 → L4-CH12 (Cloud AI, data pipelines, AI security, advanced RAG, eval at scale, EU AI Act) | 27 | Cloud pe deployed app + red-team report |
| **12** | L4-CH13 → L4-CH15 (GenAI system design, **Capstone**, Final Boss) | 22 | 👑 Production multi-agent Capstone + mock interviews |

Total = 308 din. Month 12 me thoda kam load hai (22 din) taaki baaki mahino ka backlog yahan khap jaaye. 😉

> 💡 **Note:** Kuch mahine 27-28 din ke hain. Wahan Sunday ka buffer kaam aayega, ya agla mahina 1-2 din shift ho jaayega. Ye bilkul normal hai.

#### 5. Monthly milestone ka rule: "Demo ya nahi hua"

Har mahine ke end me ek **demo** hona chahiye: 1-2 minute ka screen recording ya GIF, aur GitHub README me ek line. Kyun?
- **Proof of work:** Recruiter ko "maine seekha" nahi, "ye maine banaya" dikhana hai.
- **Motivation:** 12 chhote demos dekh ke khud pe bharosa aata hai. 💪
- **Portfolio auto-build:** Month 9 tak tumhare paas 8-9 demos hone chahiye. Resume ke liye material ready!

Demo record karne ke free tools: OBS Studio, Windows ka built-in Snipping Tool (screen recording), ya macOS ka Screenshot app (Cmd+Shift+5).

#### 6. Career chapters kab karein?

Career chapters ko last tak mat taalo. Ye **parallel** chalne chahiye:

| Career chapter | Kab | Kyun |
|---|---|---|
| C-CH01: Study Plan (ye wala) | **Abhi** (Month 1, Day 3) | Bina map ke safar shuru mat karo |
| C-CH02: Certifications | Month 6, Level 2 Boss ke baad | Ab tumhe pata hai kaunsa cloud pasand hai. Cert ka decision lo, exam Month 10-12 me |
| C-CH03: Portfolio + GitHub | Month 6, Level 3 shuru hone se pehle | Level 3 ke projects shuru se hi "portfolio quality" me banao |
| C-CH04: Resume + LinkedIn | Month 9, Level 3 Boss ke baad | Enterprise Doc Assistant ready hai: resume ka hero project! |
| C-CH05: Interview + Salary | Month 10, applications se theek pehle | Interview loops samjho, 8-hafte ka prep plan shuru karo |

**Learning in public** (LinkedIn/GitHub pe apna kaam share karna) Month 6 se shuru karo, chhote posts se. Detail C-CH04 me.

#### 7. Job applications kab shuru karein? (Month 9-10)

Month 9 ke end tak tumhare paas hoga:
- 3 solid projects (PDF Q&A bot, agent, **Enterprise Document Assistant**)
- DSA ke 6 chapters (interview ka basic coding round clear karne layak base)
- Resume + LinkedIn ready

Ye "applicable" profile hai. Hiring process me 4-8 hafte lag jaate hain (apply → OA → interviews → offer). To agar Month 10 me apply karna shuru karoge, interviews Month 11-12 me aayenge, aur tab tak Level 4 (Docker, K8s, system design) bhi ho chuka hoga. 🎯 Perfect timing.

⚠️ **Galti mat karna:** "Sab seekh lunga tab apply karunga" wali soch. AI field me "sab" kabhi khatam nahi hota. 70% ready = apply karo, baaki interview prep ke saath hota rahega.

#### 8. Peeche reh gaye? Catch-up playbook 🚑

Life hogi. Exams, bimaari, shaadi, naukri ka pressure. Kitna peeche ho uske hisaab se:

| Kitna peeche | Kya karo |
|---|---|
| **1-3 din** | Sunday buffer use karo. Bas. Tension nahi. |
| **1-2 hafte** | **Minimum Viable Day** mode: har Day me sirf 📖 Samjho + 💻 Code + pehle 2 missions. 🌶️ spicy tasks baad ke liye "TODO" list me. 2 hafte me wapas track pe. |
| **3-4 hafte** | Upar wala + weekend pe 3-4 ghante (2 Days). Plan ko 2 hafte aage shift karo (`START` date badlo, script dobara chalao). |
| **1 mahine se zyada** | Re-plan. Apni finish date honestly badlo. Guilt mat karo: 13-14 mahine me job ready hona bhi zabardast hai. |

**Kabhi skip mat karna (non-negotiables):**
- ❌ Boss Fights aur Boss Checkpoints (yahi tumhara portfolio hai)
- ❌ DSA chapters (MNC interviews me coding round almost hamesha hota hai)
- ❌ Evaluation chapter (L3-CH11): "numbers ke saath results" interview me sabse zyada impress karte hain

**Skip/skim kar sakte ho agar time kam hai:** 🌶️ bonus tasks, alternative frameworks wale optional sections, extra resources ki lambi list.

#### 9. Fast-track variant (working professionals / pehle se coders) ⚡

Agar tum pehle se coding karte ho (software developer, tester, data analyst), to poore 12 mahine zaroori nahi. **Test-out rule:** chapter ka Quiz + Boss Fight seedha karo. Bina help ke pass ho gaye → badge lo, aage badho. Atak gaye → poora chapter karo.

Working professionals ka typical time: weekdays 1.5 ghanta × 5 + weekend 4 ghante × 2 = **~15 ghante/hafta**.

| Part | Normal | Profile A: Developer (ML nahi aata) | Profile B: Developer + ML/Data Science background |
|---|---|---|---|
| L0 Setup | 2 din | 1 session | 1 session |
| L1-CH01 → CH11 (Python, Git, Linux, SQL, FastAPI) | 48 din | Test-out: ~11 sessions | Test-out: ~11 sessions |
| L1-CH12 → CH18 (Math, DSA, ML intro, chatbot) | 26 din | Full: 26 | Math + ML intro test-out, baaki full: ~19 |
| Level 2 | 70 din | DSA 3-4 + backend security test-out: ~60 | + NumPy→PyTorch test-out: ~40 |
| Level 3 | 77 din | Full: 77 | Full: 77 |
| Level 4 | 77 din | Docker/K8s/CI/CD agar aata hai to test-out: ~63 | ~63 |
| Career | 8 din | 8 | 8 |
| **Total sessions (2 ghante)** | **308** | **~246 (~492 ghante)** | **~219 (~438 ghante)** |
| **@ 15 ghante/hafta** | ~41 hafte | **~33 hafte ≈ 7.5 mahine** | **~29 hafte ≈ 6.5 mahine** |

Fast-track me applications kab? **Level 3 Boss ke baad** (Profile A me lagbhag Month 5-6). Level 3 aur Level 4 kabhi test-out mat karna: GenAI engineering ka asli maal wahi hai. 🎯

### 🛠️ Karo

Ab apna personal calendar banate hain, **asli dates** ke saath. Ye chhota sa script `tracker/badges.csv` padhta hai, Sunday skip karta hai, aur batata hai kaunsa mahina kab khatam hoga.

`projects/career-plan/plan_generator.py` banao:

```python
# 🗓️ My 12-Month Plan Generator (sirf Python stdlib)
import csv
from datetime import date, timedelta

START = date(2027, 1, 4)      # 👈 apni start date daalo (Monday best hai)
DAYS_PER_MONTH = 26           # 6 din/hafta x ~4.33 hafte

# Career chapters kahan "slot" karne hain: (kis chapter ke BAAD, kaunsa career chapter)
CAREER_SLOTS = {"L0-CH00": ["C-CH01"], "L2-CH17": ["C-CH02", "C-CH03"],
                "L3-CH17": ["C-CH04"], "L4-CH04": ["C-CH05"]}

with open("tracker/badges.csv", encoding="utf-8") as f:
    rows = {r["chapter_id"]: r for r in csv.DictReader(f)}

order = []
for cid in rows:
    if cid.startswith("C-"):
        continue                      # career chapters slots se aayenge
    order.append(cid)
    order.extend(CAREER_SLOTS.get(cid, []))

def next_study_day(d):
    d += timedelta(days=1)
    while d.weekday() == 6:           # Sunday = aaram/revision 😴
        d += timedelta(days=1)
    return d

today, study_day, month_start = START - timedelta(days=1), 0, {}
for cid in order:
    days = int(rows[cid]["days"])
    for _ in range(days):
        today = next_study_day(today)
        study_day += 1
    month = (study_day - 1) // DAYS_PER_MONTH + 1
    month_start.setdefault(month, []).append((cid, today))

print(f"Total study days: {study_day}  (~{study_day * 2} ghante)")
for m, items in month_start.items():
    first, last = items[0][0], items[-1][0]
    print(f"Month {m:2}: {first} -> {last}  (khatam: {items[-1][1]:%d %b %Y})")
print(f"Finish line: {today:%d %b %Y}")
```

Repo ke root folder se chalao (taaki `tracker/badges.csv` mil jaaye):

```bash
python projects/career-plan/plan_generator.py
```

**Output (START = 4 Jan 2027 ke liye):**
```
Total study days: 308  (~616 ghante)
Month  1: L0-CH00 -> L1-CH05  (khatam: 01 Feb 2027)
Month  2: L1-CH06 -> L1-CH11  (khatam: 03 Mar 2027)
Month  3: L1-CH12 -> L1-CH18  (khatam: 02 Apr 2027)
Month  4: L2-CH01 -> L2-CH06  (khatam: 03 May 2027)
Month  5: L2-CH07 -> L2-CH12  (khatam: 01 Jun 2027)
Month  6: L2-CH13 -> L3-CH01  (khatam: 01 Jul 2027)
Month  7: L3-CH02 -> L3-CH07  (khatam: 02 Aug 2027)
Month  8: L3-CH08 -> L3-CH13  (khatam: 31 Aug 2027)
Month  9: L3-CH14 -> L4-CH01  (khatam: 02 Oct 2027)
Month 10: L4-CH02 -> L4-CH06  (khatam: 01 Nov 2027)
Month 11: L4-CH07 -> L4-CH12  (khatam: 02 Dec 2027)
Month 12: L4-CH13 -> L4-CH15  (khatam: 28 Dec 2027)
Finish line: 28 Dec 2027
```

🎉 Ab tumhare paas ek **finish line date** hai. Usse phone ke calendar me daal do.

> 🐛 **Windows pe `UnicodeEncodeError`?** Agar tum `print` me emoji daaloge to purane Windows terminal me error aa sakta hai. Fix: `set PYTHONIOENCODING=utf-8` (cmd) ya `$env:PYTHONIOENCODING="utf-8"` (PowerShell), phir dobara chalao. Isiliye upar ke `print` me emoji nahi rakhe. 😉

### 🧪 Khud karo (Mission)

- [ ] `START` me apni asli start date daalo aur script chalao. Har mahine ki end date apne phone calendar me "Month N demo day 🎥" naam se daalo.
- [ ] `projects/career-plan/my-plan.md` banao: tumhara daily 2-ghante ka slot (kaunsa time?), Sunday ka revision plan, aur 12 monthly demos ki list (upar wale table se copy karke apne words me).
- [ ] Ek **accountability buddy** dhundho (dost, sibling, LinkedIn/Discord study group). Usse har Sunday apna `STATUS.md` ka screenshot bhejo. 📸
- [ ] 🌶️ Script me ek feature add karo: `--fast-track` jaisa flag (ya simple variable `FAST_TRACK = True`) jo L1-CH01 → L1-CH11 ko 1 din/chapter maan ke naya finish date nikale.

> 💡 **Pro tip:** Plan ko "pathar ki lakeer" mat samjho. Har mahine ke end me 10 minute ka **review** karo: kya chala, kya nahi, agle mahine kya badlega. Companies bhi yahi karti hain, use **retrospective** kehte hain. 🔄

✅ **Day 1 done?** → `python tracker/progress.py log C-CH01 1 "12 month plan + calendar ready"` 🔥

---

## 📝 Complete Revision Notes

**Big picture numbers:**

| Cheez | Value |
|---|---|
| Total study din | 308 (L0: 2, L1: 74, L2: 70, L3: 77, L4: 77, Career: 8) |
| Total ghante | ~616 (2 ghante/din) |
| Study din/hafta | 6 (Sunday = aaram/revision) |
| Study din/mahina | ~26 |
| Total time | ~12 mahine |
| Fast-track (developer, 15 ghante/hafta) | ~6.5 - 7.5 mahine |

**Roz ka 2-ghante ka template:**
1. 10 min: kal ka recap
2. 45 min: 📖 Samjho + apne notes
3. 50 min: 💻 Code + 🧪 missions
4. 15 min: tracker log + git push + kal ka 1-line plan

**Hafte ka template:** Mon-Fri naya content · Sat naya content/Boss Fight/catch-up + mini-demo · Sun revision ya aaram.

**Month → milestone cheat-sheet:**

| Month | Milestone |
|---|---|
| 1-3 | Level 1: Python → FastAPI → pehla AI chatbot |
| 4-6 | Level 2: ML, PyTorch, Transformers → PDF Q&A bot · C-CH02, C-CH03 |
| 7-9 | Level 3: RAG, agents, fine-tuning, eval → Enterprise Doc Assistant · C-CH04 |
| 10 | Docker, K8s, CI/CD · C-CH05 · **applications shuru** |
| 11-12 | Cloud, security, advanced RAG, system design → Capstone · interviews |

**Catch-up playbook:**
- 1-3 din peeche → Sunday buffer
- 1-2 hafte → Minimum Viable Day (Samjho + Code + 2 missions)
- 3-4 hafte → + weekend double session, plan 2 hafte shift
- 1 mahina+ → honest re-plan, no guilt

**Never skip:** Boss Fights/Checkpoints, DSA chapters, Evaluation chapter.
**Skim OK:** 🌶️ tasks, optional framework comparisons, extra resources.

**Test-out rule (fast-track):** Quiz + Boss Fight bina help ke pass → badge lo, aage badho. Fail → poora chapter. Level 3 aur 4 kabhi test-out nahi.

**⚠️ Common galtiyan:**
- Pehle hafte 5-6 ghante roz padhna, phir 2 hafte gayab. (Consistency > intensity)
- Sirf video dekhna, code na karna.
- Revision kabhi na karna, phir Level 3 me Python bhool jaana.
- "Sab seekh lunga tab apply karunga" (Month 10 me apply karo, 70% ready kaafi hai).
- Career chapters (resume, LinkedIn) last week ke liye chhod dena.
- Peeche hone pe guilt me poora plan chhod dena. Plan shift karo, chhodo mat.
- Demo record na karna: "kaam kiya" ka koi proof hi nahi bachta.

**🔑 Yaad rakhne wali 5 baatein:**
1. 308 din × 2 ghante = ~12 mahine. Roz thoda, kabhi zero nahi.
2. Sunday = buffer + revision. Ye plan ka hissa hai, aalas nahi.
3. Har mahine ek demo. Month 9 tak 8-9 demos = ready portfolio.
4. Applications Month 9-10 se. Interviews Level 4 ke saath-saath chalenge.
5. Peeche ho? Minimum Viable Day. Plan shift karo, chhodo mat.

---

## 🧠 Quiz Time

**Q1.** Roadmap me total kitne study din hain, aur 6 din/hafta ke hisaab se ek mahine me lagbhag kitne study din aate hain?
<details><summary>Answer dekho 👀</summary>

308 study din. Ek mahine me ~26 study din (4.33 hafte × 6). 308 ÷ 26 ≈ 12 mahine.
</details>

**Q2.** Sunday ko naya content kyun nahi padhna chahiye? Do wajah batao.
<details><summary>Answer dekho 👀</summary>

(1) Buffer: hafte me miss hua din cover karne ke liye. (2) Spaced revision: kuch din baad dobara dekhne se yaad pakki hoti hai. (Bonus: burnout se bachav.)
</details>

**Q3.** Tum 10 din peeche ho. Kaunsa mode use karoge?
<details><summary>Answer dekho 👀</summary>

**Minimum Viable Day**: har Day me sirf Samjho + Code + pehle 2 missions, 🌶️ tasks TODO list me. ~2 hafte me wapas track pe.
</details>

**Q4.** 🐛 Bug dhundho: Riya ne plan banaya: "Month 1-11 sirf seekhna, Month 12 me resume banaunga aur apply karunga." Isme kya problem hai?
<details><summary>Answer dekho 👀</summary>

Hiring process me 4-8 hafte lagte hain, to job Month 14-15 tak khisak jaayegi. Resume Month 9 (C-CH04) me banna chahiye aur applications Month 9-10 me shuru honi chahiye. Career chapters parallel chalte hain.
</details>

**Q5.** Plan generator script me `while d.weekday() == 6` kya kar raha hai?
<details><summary>Answer dekho 👀</summary>

Python me `weekday()` Monday = 0 ... Sunday = 6 deta hai. Ye loop Sunday ko skip karta hai, taaki study din sirf Mon-Sat pe gine jaayein.
</details>

**Q6.** Fast-track me kaunse chapters kabhi test-out nahi karne chahiye?
<details><summary>Answer dekho 👀</summary>

Level 3 aur Level 4 (GenAI engineering + production). Ye job ka core hai, aur inke Boss projects hi portfolio banate hain.
</details>

**Q7.** Har mahine ek demo record karna kyun zaroori hai?
<details><summary>Answer dekho 👀</summary>

Proof of work (recruiter ko "banaya" dikhana), motivation, aur portfolio apne aap ban jaata hai. Month 9 tak 8-9 demos ready.
</details>

---

## 👾 Boss Fight: "Mera Battle Plan" document

**Mission:** Ek one-page personal plan banao jo tum diwar pe (ya phone wallpaper pe 😄) laga sako, aur jo 12 mahine tak tumhe track pe rakhe.

**Steps:**
1. `projects/career-plan/README.md` banao.
2. Upar likho: start date, finish line date (script se), daily study slot (jaise "6:00-8:00 AM"), aur tumhara target role (AI Engineer / GenAI Engineer / LLM Engineer).
3. 12 rows ka table: Month, chapters, end date, demo idea, aur ek khaali "Done? ✅" column.
4. "Catch-up rules" section: apne words me 4 levels (1-3 din, 1-2 hafte, 3-4 hafte, 1 mahina+).
5. "Career milestones" section: C-CH02 → C-CH05 kab, aur "applications start date".
6. "Accountability" section: buddy ka naam (ya study group), aur weekly review ka din.

**Done ki pehchaan (acceptance criteria):**
- [ ] Saari 12 months ki end dates script ke output se match karti hain
- [ ] Har mahine ka ek concrete demo likha hai (sirf "Python seekha" nahi, "expense tracker CLI" jaisa)
- [ ] Applications start date Month 9-10 ke beech hai
- [ ] File GitHub pe push ho gayi

**🌶️ Bonus:** Script ko extend karo taaki wo ek `.ics` calendar file bana de (har Boss Checkpoint ek event). Google Calendar / Outlook me import karke dekho. (Hint: `.ics` ek simple text format hai: `BEGIN:VCALENDAR` ... `BEGIN:VEVENT` ... `DTSTART;VALUE=DATE:20270402` ... `END:VEVENT` ... `END:VCALENDAR`. Format details ke liye "iCalendar RFC 5545" search karein.)

> Project ko `projects/career-plan/` me rakho, commit + push karo.

---

## 💼 Interview Corner

Interview me "plan" ke baare me seedha sawal nahi aata, lekin **learning journey** ke sawal pakka aate hain, khaas kar career switchers aur freshers se:

| Sawal | Short answer (kaise frame karein) |
|---|---|
| "Aapne GenAI kaise seekha?" | Structured 12-month plan: Python + DSA foundation → ML + Transformers → RAG/agents/eval → Docker/K8s/LLMOps. Har phase ka ek project batao. |
| "Aap nayi technology kaise seekhte ho?" | Official docs → chhota prototype → eval/measurement → blog/README. Ek example do (jaise LangGraph ya vector DB). |
| "Itne saare AI updates ke saath kaise up-to-date rehte ho?" | Weekly fixed time: official changelogs, 1-2 papers/blogs, aur naya cheez apne project me try karna. Hype pe nahi, use-case pe focus. |
| "Kabhi kisi goal me peeche reh gaye? Kya kiya?" | STAR format me (C-CH05 me detail): scope kam kiya, priority set ki (Boss projects first), buffer use kiya, deadline honestly re-plan ki. |
| "Career gap / switch kyun?" | Seedha aur positive: "GenAI me interest tha, isliye 12 mahine structured prep ki, ye raha portfolio." Proof dikhao, excuse nahi. |

---

## 🌍 Real Duniya me

- **Sprints aur OKRs:** MNCs/GCCs me kaam 2-hafte ke **sprints** me hota hai, aur quarterly **OKRs** (Objectives & Key Results) set hote hain. Tumhara "month + demo" system wahi hai. Interview me ye bolna ki "maine apni learning ko sprints me plan kiya" ek achha signal hai.
- **Retrospectives:** Har sprint ke end me teams "kya achha chala, kya nahi, kya badlenge" discuss karti hain. Tumhara monthly review bilkul yahi hai.
- **Learning budgets:** Bahut si GCCs employees ko certification aur course ke liye budget aur "learning hours" deti hain. Job lagne ke baad bhi ye planning skill kaam aayegi (verify karein: har company ki policy alag hoti hai).

---

## 📚 Free Resources

- **"Learning How to Learn"** (Barbara Oakley, Coursera; audit free) — spaced repetition, focus vs diffuse mode. Coursera pe search karein.
- **MIT Missing Semester:** https://missing.csail.mit.edu/ — tools jo roz ka time bachate hain
- **Python `datetime` docs:** https://docs.python.org/3/library/datetime.html — plan script me jo use kiya
- **Python `csv` docs:** https://docs.python.org/3/library/csv.html
- **OBS Studio** (free screen recording, demos ke liye): https://obsproject.com/

---

## ✅ Chapter Checklist

- [ ] Total effort ka hisaab samjha: 308 din, ~616 ghante, ~12 mahine
- [ ] Roz ka 2-ghante ka template set kiya (time slot fixed)
- [ ] Weekly rhythm: Mon-Sat study, Sunday revision/buffer
- [ ] 12-month table + har mahine ka demo idea
- [ ] Career chapters kab karne hain pata hai (C-CH02/03: Month 6, C-CH04: Month 9, C-CH05: Month 10)
- [ ] Applications Month 9-10 se shuru karne ka plan
- [ ] Catch-up playbook ke 4 levels yaad hain
- [ ] Fast-track test-out rule samjha (agar developer ho)
- [ ] `plan_generator.py` chalaya, finish date calendar me
- [ ] Boss Fight: `projects/career-plan/README.md` push kiya

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🗓️ PLANNER PRO  UNLOCKED!  🎉
   +70 XP  ·  Chapter C-CH01 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done C-CH01
git add . && git commit -m "Complete C-CH01: Monthly study plan" && git push
```

## ⏭️ Agle Chapter me...

Plan ready hai. Ab sawal: **"Kaunsa certificate loon? AWS? Azure? Google? Kya certificate se job milegi bhi?"** 🤔 Agle chapter me hum certifications ka sach kholenge: kaunse kaam ke hain, kaunse retire ho chuke hain (haan, kuch famous wale band ho gaye! 😱), aur kab paisa lagana samajhdari hai.

👉 [C-CH02: Certifications](ch02-certifications.md)

> 📌 Abhi ke liye: wapas jao aur [L1-CH01: Python ka Pehla Kadam](../01-level-1-foundation/ch01-python-pehla-kadam.md) shuru karo. C-CH02 tum Month 6 me karoge (Level 2 Boss ke baad). 🚀

# 🎮 L0-CH00: Setup aur Game ke Rules

> ⏱️ **Time:** 2 din (2 ghante/din) · 🏅 **Badge:** 🎮 Game Starter · ⭐ **XP:** 2 × 20 + 50 = 90
> 🎯 **Is chapter ke baad tum kar paoge:** Apne laptop pe Python, VS Code, Git ready karke, is repo ko apne computer pe chala ke pehli streak shuru karna.
> 📌 **Pehle ye aana chahiye:** Kuch nahi. Bas laptop + internet. 💻

---

## 🎬 Kahani: Gym membership wali galti

Rohan ne 1 January ko gym join kiya. Pehle hafte roz gaya. Dusre hafte 3 din. Teesre hafte "kal se pakka". March me membership card drawer me pada tha. 😅

Problem motivation nahi tha. Problem tha: **koi system nahi tha**. Na roz ka chhota target, na progress dikhti thi, na koi "streak" toot jaane ka dar.

Duolingo wale owl 🦉 ka secret yahi hai: chhote daily missions + streak + badges. Dimaag ko chhoti jeet pasand hai.

**Is repo me hum wahi trick padhai pe lagayenge.** 12 mahine, roz 2 ghante, aur har din ek chhoti jeet. Chalo setup karte hain! 🚀

---

## 📅 Day 1: Apna "Gaming Setup" install karo

### 📖 Samjho

Coding ke liye 4 cheezein chahiye:

| Tool | Simple meaning | Analogy |
|---|---|---|
| **Python** | Wo language jisme hum computer ko instructions denge | Jaise Hindi/English, waise computer ke liye Python |
| **VS Code** | Code likhne ka notebook (editor) | Rough copy, lekin smart: galti pe laal line dikhata hai |
| **Git** | Code ki "save game" machine | Game me checkpoint save karte ho na? Waise hi code ke checkpoints |
| **GitHub** | Online jagah jahan code + checkpoints rakhte hain | Google Drive, lekin code ke liye, aur duniya dekh sakti hai (portfolio!) |

### 💻 Install karo

**1. Python** (version 3.11 ya usse naya)
- https://www.python.org/downloads/ se download karo.
- ⚠️ **Windows pe install karte waqt "Add python.exe to PATH" wala box zaroor tick karo.** Ye sabse common galti hai.

**2. VS Code**
- https://code.visualstudio.com/ se install karo.
- Andar jaake Extensions (left side, 4 dabbon wala icon) me ye install karo: **Python** (Microsoft), **Jupyter**.

**3. Git**
- https://git-scm.com/downloads se install karo. Default options theek hain.

**4. GitHub account**
- https://github.com pe account banao (agar nahi hai). Username professional rakho, kyunki recruiters dekhenge. 😉

**5. (Windows users, optional but recommended) WSL2**
- Ye Windows ke andar asli Linux deta hai. Level 1 ke Linux chapter me kaam aayega.
- PowerShell (Admin) me: `wsl --install` (Microsoft ki official docs check karein: "Install WSL").

### 🧪 Khud karo (Mission)

Terminal kholo (Windows: PowerShell ya VS Code ke andar `Ctrl + `` ` ``), aur ye chalao:

```bash
python --version     # Python 3.11+ dikhna chahiye (Mac/Linux pe: python3 --version)
git --version        # git version 2.x.x
```

- [ ] Dono commands version dikha rahe hain
- [ ] VS Code me Python extension installed hai
- [ ] GitHub account ready hai

> 💡 **Agar `python` command nahi mili:** Windows pe Python dobara install karo aur PATH wala box tick karo. Ya `py --version` try karo.

✅ **Day 1 done?** Abhi log nahi kar sakte kyunki repo computer pe nahi hai. Day 2 me pehle dono days log karenge. 😄

---

## 📅 Day 2: Repo clone karo aur pehli streak shuru karo

### 📖 Samjho

**Clone** = GitHub wale project ki copy apne computer pe laana. **Commit** = ek checkpoint save karna. **Push** = checkpoint GitHub pe bhejna.

Roz ka ritual ye hoga:

```
📖 Padho  →  💻 Karo  →  📝 Log karo  →  💾 Commit  →  ☁️ Push  →  🔥 Streak +1
```

### 💻 Code karo

```bash
# 1. Git ko apna naam batao (sirf ek baar)
git config --global user.name "Tumhara Naam"
git config --global user.email "tumhari-github-email@example.com"
# Tip: GitHub Settings → Emails me "noreply" email milti hai, privacy ke liye wo use kar sakte ho.

# 2. Repo clone karo
git clone https://github.com/Kundank27/tech-Roadmap.git
cd tech-Roadmap

# 3. VS Code me kholo
code .

# 4. Tracker chalao
python tracker/progress.py
```

**Output kuch aisa dikhega:**
```
🔥 Streak: 0 din   (best: 0)
⭐ XP: 0 / 16410   🎖️ Rank: 🥚 Noob Explorer
📈 ░░░░░░░░░░░░░░░░░░░░   0.0%
🎯 Agla mission: L0-CH00 - Setup aur Game ke Rules
⚠️  Aaj abhi tak log nahi kiya! Streak bachao. 🔥
```

Ab apne pehle do din log karo:

```bash
python tracker/progress.py log L0-CH00 1 "Python, VS Code, Git install kiya"
python tracker/progress.py log L0-CH00 2 "Repo clone kiya, tracker chalaya"
```

### 🧪 Khud karo (Mission)

- [ ] Repo clone ho gaya, VS Code me khula hai
- [ ] `python tracker/progress.py` chala aur output aaya
- [ ] Root folder me ek file `MY_WHY.md` banao, usme 3 lines likho:
  1. Main ye roadmap kyun kar raha/rahi hoon?
  2. 12 mahine baad mujhe kaunsi job/salary chahiye?
  3. Jab bore hounga to khud ko kya yaad dilaunga?

> 💡 **Pro tip:** `MY_WHY.md` ko roz nahi, sirf tab padhna jab mann na kare. Ye tumhara "emergency motivation" hai. 🚨

---

## 📜 Game ke Rules (dhyan se padho)

### Rule 1: 2 ghante ka daily structure

| Time | Kya karna hai |
|---|---|
| 0:00 – 0:05 | Kal ka recap: kal kya seekha tha? (bina dekhe yaad karo) |
| 0:05 – 0:55 | 📖 Aaj ka "Samjho" section + code chala ke dekho |
| 0:55 – 1:05 | ☕ Break (phone allowed 😄) |
| 1:05 – 1:50 | 🧪 "Khud karo" missions (bina copy-paste!) |
| 1:50 – 2:00 | Log + commit + push 🔥 |

**Pomodoro trick:** 25 min focus + 5 min break. Phone doosre kamre me. Ye simple lagta hai lekin kaam karta hai.

### Rule 2: Copy-paste mana hai ❌

Code **type** karo, copy mat karo. Ungliyon se type karoge to dimaag seekhega. Galti hogi, error aayega, aur **error theek karna hi asli seekhna hai.**

### Rule 3: 20 minute rule

Kisi cheez me atak gaye? 20 minute khud try karo. Phir Google/docs/AI se help lo. Lekin AI se **answer mat maango, hint maango**: "Mujhe hint do, poora code mat do."

### Rule 4: Feynman technique 🧑‍🏫

Har chapter ke end me socho: "Kya main ye apne chhote bhai/behen ko 2 minute me samjha sakta hoon?" Nahi? To wapas padho. Samjha diya? Tum master ho. 🎓

### Rule 5: Streak rules 🔥

- Roz kam se kam **ek Day** complete karke log karo = streak +1.
- Hafte me **1 freeze** allowed (bimaari, exam, shaadi 😄): `python tracker/progress.py freeze`
- Streak toot gayi? Koi baat nahi. Longest streak record rehta hai. **Kal se phir shuru.** Gir ke uthna bhi skill hai.

### Rule 6: Har chapter ka project GitHub pe

Boss Fight projects `projects/` folder me (ya alag repo me) daalo, README ke saath. 12 mahine baad yahi tumhara **portfolio** hoga jo recruiters dekhenge.

### Rule 7: Docs verify karo ⚠️

AI tools bahut tez badalte hain. Notes AI ki madad se likhe gaye hain jiska knowledge cutoff **June 2026** hai. Koi library ya API ka code error de, to uski **official docs** me latest version dekho. Ye bhi ek real job skill hai.

---

## 📝 Complete Revision Notes

### Tools aur unka kaam

| Tool | Kaam | Check command |
|---|---|---|
| Python 3.11+ | Code chalane wali language | `python --version` |
| VS Code | Code editor (+ Python, Jupyter extensions) | `code .` se folder kholo |
| Git | Code ke checkpoints (version control) | `git --version` |
| GitHub | Online code storage + portfolio | browser me github.com |
| WSL2 (Windows) | Windows ke andar Linux | `wsl --install` |

### Git ke 4 shabd
- **Clone:** GitHub repo ki copy apne computer pe laana.
- **Add:** Badli hui files ko "next checkpoint" me shamil karna.
- **Commit:** Checkpoint save karna (computer pe).
- **Push:** Checkpoint GitHub pe bhejna.

### Tracker commands

| Command | Kab |
|---|---|
| `python tracker/progress.py` | Status dekhna |
| `python tracker/progress.py log <ID> <DAY> "note"` | Har Day ke end me |
| `python tracker/progress.py done <ID>` | Chapter complete (badge!) |
| `python tracker/progress.py freeze` | Hafte me 1 baar, mushkil din pe |

### Daily ritual
`📖 Padho → 💻 Karo → 📝 Log → 💾 Commit → ☁️ Push → 🔥 Streak +1`

### ⚠️ Common galtiyan
1. Windows pe "Add python.exe to PATH" tick na karna.
2. Mac/Linux pe `python` ki jagah `python3` likhna padta hai, ye bhool jaana.
3. `git push` se pehle `git add` aur `git commit` na karna.
4. GitHub password se push karne ki koshish (ab browser sign-in ya Personal Access Token chahiye).

### 🔑 Yaad rakhne wali 5 baatein
1. Roz 2 ghante: 1 padho, 1 karo.
2. Copy-paste nahi, type karo.
3. 20 minute khud try, phir hint lo.
4. Streak toote to kal se phir shuru.
5. Code error de to official docs verify karo.

---

## 🧠 Quiz Time

**Q1.** Commit aur push me kya fark hai?
<details><summary>Answer dekho 👀</summary>

Commit = apne computer pe checkpoint save. Push = wo checkpoint GitHub (internet) pe bhejna.
</details>

**Q2.** Code copy-paste kyun nahi karna?
<details><summary>Answer dekho 👀</summary>

Type karne se dimaag syntax aur logic yaad rakhta hai, aur jo errors aate hain unhe theek karke asli seekhna hota hai.
</details>

**Q3.** Hafte me kitne streak freeze count hote hain?
<details><summary>Answer dekho 👀</summary>

Sirf 1. Zyada lagaoge to tracker ignore kar dega. 🧊
</details>

**Q4.** 20 minute rule kya hai?
<details><summary>Answer dekho 👀</summary>

Atakne pe 20 minute khud try karo, uske baad help lo (aur AI se poora answer nahi, hint maango).
</details>

---

## 👾 Boss Fight: Pehla Commit aur Push

**Mission:** Apni pehli progress GitHub pe bhejo.

**Steps:**
1. `python tracker/progress.py done L0-CH00` chalao (badge unlock! 🎉)
2. Commit + push:
   ```bash
   git add .
   git commit -m "Complete L0-CH00: setup done, streak started"
   git push
   ```
3. GitHub pe repo kholo aur `STATUS.md` dekho. Tumhari streak duniya ko dikh rahi hai! 🌍

> Agar `git push` pe login maange: browser me GitHub sign-in karo (Git Credential Manager), ya GitHub ka "Personal access token" bana ke use karo. Password se push ab GitHub allow nahi karta.

**Done ki pehchaan:**
- [ ] GitHub pe `STATUS.md` me 🎮 Game Starter badge dikh raha hai
- [ ] `MY_WHY.md` repo me hai

---

## ✅ Chapter Checklist

- [ ] Python 3.11+, VS Code, Git install
- [ ] GitHub account + repo clone
- [ ] Tracker chalaya, 2 days log kiye
- [ ] `MY_WHY.md` likha
- [ ] Pehla commit + push
- [ ] Game ke 7 rules padh liye

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════╗
   🎉  🎮 GAME STARTER  UNLOCKED!  🎉
   +90 XP  ·  Chapter L0-CH00 complete
╚══════════════════════════════════╝
```

## ⏭️ Agle Chapter me...

Kal tum computer se **pehli baar baat karoge**. Wo tumhara naam poochega, tumhari umar calculate karega, aur ek chhota sa game khelega. Sab tumhare likhe code se! 🐍

👉 [L1-CH01: Python ka Pehla Kadam](../01-level-1-foundation/ch01-python-pehla-kadam.md)

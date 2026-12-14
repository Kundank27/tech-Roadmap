# 🌿 L1-CH08: Git aur GitHub

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🌿 Branch Boss · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Git ka andar ka model samajh ke commits, branches, merges aur merge conflicts sambhalna, GitHub pe Pull Request workflow se team me kaam karna, aur galti hone pe (galat commit, leaked secret) bina ghabraaye undo karna.
> 📌 **Pehle ye aana chahiye:** [L0-CH00: Setup](../00-start-here/ch00-setup-aur-game-rules.md), [L1-CH07: Pro Python Setup](ch07-pro-python-setup.md)

---

## 🎬 Kahani: Video game ka "Save Point" aur group project ka jhagda 🎮

Tum ek mushkil game khel rahe ho. Boss se pehle **save** karte ho. Haar gaye? Koi baat nahi, save point se dobara. Ye safety hi tumhe risk lene ki himmat deti hai.

Ab college ka group project yaad karo. 4 log, ek Word file:
- `project_final.docx`
- `project_final_v2.docx`
- `project_final_v2_REAL.docx`
- `project_final_v2_REAL_rahul_changes_FINAL.docx` 😵

Kisne kya badla? Kaunsa latest? Rahul ne Priya ka paragraph mita diya, kisi ko pata nahi.

**Git** in dono problems ka ilaaj hai:
- **Save points** (commits): har badlav ka record, kabhi bhi time-travel.
- **Parallel duniya** (branches): har dost apni copy pe kaam kare, phir sab **merge**.

**GitHub** = Git ke projects ka online ghar + team ka meeting room (Pull Requests, code review, issues). Aur tumhara **portfolio**: recruiters tumhari GitHub profile pe green squares aur projects dekhte hain. 🟩

Tum roz `git add/commit/push` chala hi rahe ho. Is chapter me hum ye seekhenge ki andar kya hota hai, aur team me pro jaisa kaam kaise karte hain. 🌿

---

## 📅 Day 1: Git ka dimaag: working dir, staging, commits 📸

### 📖 Samjho

**Git** = Version Control System (VCS). Ye tumhare project folder ki **photos (snapshots)** leta hai, aur har photo ke saath message, time aur author rakhta hai.

Git ke **3 areas** (sabse important concept):

```
  Working Directory   ──git add──▶   Staging Area   ──git commit──▶   Repository (.git)
  (tumhari files,                    (agli photo me                    (saari photos,
   abhi edit ho rahi)                 kya-kya aayega)                   permanent history)
```

Analogy: **wedding photographer** 📷
- Working directory = poora hall, sab log idhar-udhar.
- `git add` = "Chachaji, aunty, aap aage aa jaiye" (photo ke liye log chunna = **staging**).
- `git commit` = **click!** Photo album me hamesha ke liye.

Staging kyun? Taaki tum 5 files badlo lekin ek commit me sirf related 2 daalo. Saaf history = har commit ek kaam.

**Commit** = snapshot + message + author + time + **parent** (pichla commit). Har commit ka ek unique ID hota hai (hash, jaise `2fecf11`). Commits ek **chain** banate hain.

**Pehli baar setup** (ek hi baar):

```bash
git config --global user.name "Riya Sharma"
git config --global user.email "riya@example.com"   # GitHub wala email
git config --global init.defaultBranch main
```

**Roz ke commands:**

| Command | Kaam |
|---|---|
| `git init` | Folder ko Git repo banao (`.git` folder banta hai) |
| `git status` | Kya badla, kya staged hai? (**sabse zyada chalao!**) |
| `git add file` / `git add .` | Staging me daalo |
| `git commit -m "msg"` | Photo kheencho |
| `git log --oneline` | History dekho |
| `git diff` | Kya badla (abhi tak staged nahi) |
| `git diff --staged` | Kya staged hai |
| `git restore file` | File ke unsaved changes hatao (⚠️ wapas nahi aayenge) |
| `git restore --staged file` | Staging se hatao (changes file me rahenge) |

**Achha commit message** ✍️:
- **Imperative** (hukm wali bhasha): "Add samosa to menu" ✅, "added samosa" / "changes" / "asdf" ❌
- Pehli line ~50 characters, phir khaali line, phir body (**kyun** badla).
- Ek commit = ek logical kaam.
- Bahut si teams **Conventional Commits** use karti hain: `feat: add budget alert`, `fix: handle empty json`, `docs: update README`.

**.gitignore** (Ch07 me banaya tha): jo files Git ko ignore karni hain (`.venv/`, `.env`, `__pycache__/`).

### 💻 Code karo

Ek practice folder banao (is repo ke **bahar**, jaise `~/git-dojo/`), aur ye commands chalao:

```bash
mkdir git-dojo && cd git-dojo
git init -b main
echo "# Chai Menu" > menu.md
git status
```

**Output:**
```
Initialized empty Git repository in .../git-dojo/.git/
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	menu.md

nothing added to commit but untracked files present (use "git add" to track)
```

```bash
git add menu.md
git commit -m "Add menu title"
echo "- Cutting chai: 15" >> menu.md
git diff
```

**Output (hash alag honge):**
```
[main (root-commit) f24ed25] Add menu title
 1 file changed, 1 insertion(+)
 create mode 100644 menu.md
diff --git a/menu.md b/menu.md
index ae90c44..888b12c 100644
--- a/menu.md
+++ b/menu.md
@@ -1 +1,2 @@
 # Chai Menu
+- Cutting chai: 15
```

`+` wali line = nayi jodi gayi. `-` hoti to hatayi gayi. Yahi "diff" har code review ki bhasha hai.

```bash
git commit -am "Add cutting chai"     # -a = already tracked files ko add + commit ek saath
git log --oneline
```

**Output:**
```
[main 2fecf11] Add cutting chai
 1 file changed, 1 insertion(+)
2fecf11 Add cutting chai
f24ed25 Add menu title
```

> ⚠️ **Windows pe** `warning: LF will be replaced by CRLF` dikhe to ghabrao mat. Windows aur Linux line endings alag hoti hain; Git unhe convert kar raha hai. Normal hai.

### 🐛 Bug dhundho

```bash
echo "secret" > notes.txt
git commit -m "Add notes"
```

Output: `nothing added to commit but untracked files present`. Commit kyun nahi hua? Nayi file **staging me daali hi nahi**. `-a` flag bhi sirf **pehle se tracked** files pe kaam karta hai, nayi pe nahi. Fix: `git add notes.txt` pehle. ✅ (Aur file ka naam "secret" hai? Socho, kya use commit karna chahiye bhi? 😉)

### 🧪 Khud karo (Mission)

- [ ] `git config --global --list` chala ke apna naam/email confirm karo
- [ ] `git-dojo` me 5 commits banao (menu me items jodte jao). Har commit ka message imperative ho
- [ ] Ek file badlo, `git add` karo, phir `git restore --staged` se unstage karo. Har step pe `git status` dekho
- [ ] `git log --oneline`, `git log -p -1` (aakhri commit ka diff), `git show HEAD~1` try karo. Kya fark hai?
- [ ] 🌶️ `.gitignore` me `*.log` daalo, `debug.log` banao, aur confirm karo ki `git status` use nahi dikhata. Phir `git check-ignore -v debug.log` chalao

> 💡 **Fun fact:** Git ko **Linus Torvalds** ne 2005 me banaya tha, Linux kernel ke development ke liye, lagbhag 2 hafte me pehla working version! Aaj duniya ka almost har software project Git use karta hai. 🐧

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH08 1 "git init add commit status diff log"` 🔥

---

## 📅 Day 2: Branches, Merge aur Merge Conflict 💥

### 📖 Samjho

**Branch** = ek parallel timeline. 🌳 Main tana (`main`) stable rehta hai, aur tum naya feature ek shaakh (branch) pe banate ho. Feature taiyaar ho gaya to merge. Tooti to? Branch phenk do, `main` pe koi asar nahi.

Andar se branch bas ek **chhota sa label (pointer)** hai jo kisi commit pe chipka hai. Isliye branch banana free aur turant hota hai. **HEAD** = "tum abhi kahan ho" ka label.

| Command | Kaam |
|---|---|
| `git branch` | Saari branches (current pe `*`) |
| `git switch -c feature/x` | Nayi branch banao + uspe jao |
| `git switch main` | Branch badlo |
| `git merge feature/x` | `feature/x` ko current branch me milao |
| `git branch -d feature/x` | Merged branch delete |
| `git log --oneline --graph --all` | History ka naksha 🗺️ |

(Purane tutorials me `git checkout -b` dikhega; `switch` naya aur saaf command hai, dono chalte hain.)

**Merge ke 2 tareeke:**
1. **Fast-forward:** `main` pe koi naya commit nahi hua tha. Git bas `main` ka label aage khiska deta hai. Koi naya commit nahi.
2. **3-way merge:** dono branches me naye commits hain. Git dono ko milake ek naya **merge commit** banata hai (jiske 2 parents hote hain).

**Merge conflict** = dono branches ne **same file ki same line** alag tarah badli. Git ko nahi pata kaunsa sahi, to wo **tumse poochhta hai**. Ye error nahi, ek sawal hai. 🙋

Conflict file me aisa dikhta hai:

```
<<<<<<< HEAD
- Cutting chai: 18          ← tumhari current branch ka version
=======
- Cutting chai: 20          ← jo branch merge ho rahi hai uska version
>>>>>>> feature/price-hike
```

**Resolve karne ke 4 step:**
1. File kholo, markers (`<<<<<<<`, `=======`, `>>>>>>>`) dhundho.
2. Sahi final version rakho (ek, doosra, ya dono mila ke), **saare markers hatao**.
3. `git add file` (Git ko batao "resolve ho gaya").
4. `git commit` (merge commit poora karo).

Ghabra gaye? `git merge --abort` = merge se pehle ki halat me wapas. 😌

VS Code conflict me "Accept Current / Accept Incoming / Accept Both" buttons deta hai, kaafi aasaan.

### 💻 Code karo

**Fast-forward merge:**

```bash
git switch -c feature/samosa
echo "- Samosa: 20" >> menu.md
git commit -am "Add samosa"
git switch main
git merge feature/samosa
```

**Output (hash alag honge):**
```
Switched to a new branch 'feature/samosa'
[feature/samosa 0c30416] Add samosa
 1 file changed, 1 insertion(+)
Switched to branch 'main'
Updating 2fecf11..0c30416
Fast-forward
 menu.md | 1 +
 1 file changed, 1 insertion(+)
```

**Ab jaan boojh ke conflict banao** 😈: do branches, same line, alag price.

```bash
git switch -c feature/price-hike
# menu.md me "Cutting chai: 15" ko "Cutting chai: 20" karo (editor me), phir:
git commit -am "Chai price 20"

git switch main
# menu.md me "Cutting chai: 15" ko "Cutting chai: 18" karo, phir:
git commit -am "Chai price 18"

git merge feature/price-hike
```

**Output:**
```
Auto-merging menu.md
CONFLICT (content): Merge conflict in menu.md
Automatic merge failed; fix conflicts and then commit the result.
```

```bash
git status
cat menu.md
```

**Output:**
```
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   menu.md

# Chai Menu
<<<<<<< HEAD
- Cutting chai: 18
=======
- Cutting chai: 20
>>>>>>> feature/price-hike
- Samosa: 20
```

**Resolve:** team ne decide kiya ₹20 final. File ko aisa karo (markers hata ke):

```
# Chai Menu
- Cutting chai: 20
- Samosa: 20
```

```bash
git add menu.md
git commit -m "Merge price-hike: chai 20 final"
git log --oneline --graph --all
```

**Output (hash alag honge):**
```
*   e0ca80b Merge price-hike: chai 20 final
|\
| * f815dc7 Chai price 20
* | 4b5631c Chai price 18
|/
* 0c30416 Add samosa
* 2fecf11 Add cutting chai
* f24ed25 Add menu title
```

Graph me dekho: do raaste alag hue aur merge commit pe wapas mile. Tumne apna pehla conflict resolve kar liya! 🎉

### 🐛 Bug dhundho

Riya ne conflict resolve kiya, `git add` + `git commit` kiya, app chalayi aur crash:

```python
<<<<<<< HEAD
TAX = 0.18
=======
TAX = 0.05
>>>>>>> feature/gst
```

`SyntaxError: invalid syntax`. Markers file me hi reh gaye! Git ko farak nahi padta file me kya hai; `git add` = "maine resolve kar diya" ka **vaada**. Hamesha markers dhundho (`git diff --check` ya editor search `<<<<<<<`), aur commit se pehle tests chalao. ✅

### 🧪 Khud karo (Mission)

- [ ] `git-dojo` me `feature/maggi` branch banao, 2 commits, `main` me merge (fast-forward hona chahiye)
- [ ] Ek aur conflict khud banao (2 alag files me ek-ek line), aur VS Code ke "Accept Both" button se resolve karo
- [ ] Ek conflict me `git merge --abort` chala ke dekho ki sab pehle jaisa ho gaya
- [ ] Merged branches delete karo (`git branch -d`). Unmerged branch pe `-d` kya bolta hai?
- [ ] 🌶️ `git switch -c experiment`, kuch commits, phir bina merge kiye `git branch -D experiment` (capital D). Commits kahan gaye? (Day 4 me `reflog` se wapas laayenge 😉)

> 💡 **Pro tip:** Conflicts kam karne ka formula: **chhoti branches, jaldi merge**. 2 din ki branch me 2 conflicts, 2 hafte ki branch me 20. Industry me isse "trunk-based development" kehte hain. 🌳

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH08 2 "branches merge conflict resolve"` 🔥

---

## 📅 Day 3: GitHub: clone, push, pull aur Pull Requests 🤝

### 📖 Samjho

**Remote** = tumhare repo ki online copy (GitHub pe). Default naam **`origin`**.

```
  Tumhara laptop (local)                       GitHub (remote: origin)
  ┌──────────────────┐   git push  ─────▶     ┌──────────────────┐
  │  main, feature/x │                         │  main, feature/x │
  └──────────────────┘   ◀───── git pull       └──────────────────┘
                         ◀───── git fetch
```

| Command | Kaam |
|---|---|
| `git clone URL` | GitHub repo ko laptop pe copy (history ke saath) |
| `git remote -v` | Remotes dekho |
| `git push -u origin feature/x` | Branch pehli baar GitHub bhejo (`-u` = yaad rakho) |
| `git push` | Baad me bas itna |
| `git fetch` | GitHub se naye commits **le aao**, lekin apni files mat chhedo (sirf dekhna) |
| `git pull` | `fetch` + `merge` (naye commits le ke apni branch me mila do) |
| `git pull --rebase` | `fetch` + apne commits ko naye ke upar "replay" karo (seedhi history) |

**Authentication:** GitHub ab HTTPS pe account password nahi leta. Options:
- **Git Credential Manager** (Windows Git ke saath aata hai): browser se login, ek baar.
- **GitHub CLI:** `gh auth login`.
- **SSH key:** `ssh-keygen` se key banao aur GitHub settings me daalo (Ch09 me detail).
- **Personal Access Token (PAT)** password ki jagah.

**Pull Request (PR)** = "Main ne `feature/x` branch pe kaam kiya hai, please review karke `main` me merge kar do." 🙏 Team kaam ka **dil** yahi hai.

**PR workflow (MNC me roz yahi hota hai):**

```
1. git switch main && git pull               ← latest main lo
2. git switch -c feature/budget-alert         ← nayi branch
3. code + tests + commits                     ← kaam karo
4. git push -u origin feature/budget-alert    ← GitHub bhejo
5. GitHub pe "Compare & pull request"         ← PR kholo (title + description)
6. CI checks (tests, lint) chalte hain ✅      ← Level 4 me banaoge
7. Teammate review: comments, suggestions     ← feedback pe naye commits push karo
8. Approve → "Squash and merge" / "Merge"     ← main me gaya
9. Branch delete, local: git switch main && git pull
```

**Achha PR description:** kya badla, kyun, kaise test kiya, screenshots (UI ho to), related issue (`Closes #12`). Chhote PRs (ideally ~200-400 lines tak) jaldi review hote hain.

**Merge options on GitHub:**
- **Merge commit:** saari commits + ek merge commit.
- **Squash and merge:** PR ki saari commits ek commit me. `main` ki history saaf (bahut teams ka default).
- **Rebase and merge:** commits ko seedhi line me lagao.

**Fork** = kisi aur ke repo ki **apne account me copy**. Open source me use hota hai, jahan tumhe original repo me direct push ki permission nahi:

```
fork (GitHub button) → clone YOUR fork → branch → commit → push to YOUR fork → PR to ORIGINAL repo
```

Original repo ke updates lene ke liye use **`upstream`** naam se jodo:

```bash
git remote add upstream https://github.com/ORIGINAL_OWNER/REPO.git
git fetch upstream
git switch main && git merge upstream/main
```

**GitHub ki aur cheezein:** Issues (bug/task list), README (project ka front page), Actions (CI/CD, Level 4), Releases/Tags, profile README (Career chapter me).

### 💻 Code karo

1. GitHub pe naya **empty** repo banao: `git-dojo` (README mat jodna).
2. Local `git-dojo` ko usse jodo aur push karo:

```bash
git remote add origin https://github.com/<your-username>/git-dojo.git
git push -u origin main
git remote -v
```

**Output (kuch aisa):**
```
origin  https://github.com/<your-username>/git-dojo.git (fetch)
origin  https://github.com/<your-username>/git-dojo.git (push)
```

3. **Pehla PR:**

```bash
git switch -c feature/readme
echo "# ☕ Git Dojo: Chai Menu" > README.md
echo "Practice repo for branches and PRs." >> README.md
git add README.md
git commit -m "docs: add README"
git push -u origin feature/readme
```

Terminal me GitHub ek link dega (`Create a pull request for 'feature/readme' on GitHub by visiting: ...`). Kholo, title/description likho, **Create pull request**. Files changed tab me diff dekho, ek line pe comment karo (khud ke PR pe bhi kar sakte ho), phir **Squash and merge**. 🎉

4. Local wapas sync:

```bash
git switch main
git pull
git branch -d feature/readme
git log --oneline -3
```

### 🧪 Khud karo (Mission)

- [ ] GitHub pe ek **Issue** banao: "Add Maggi to menu". Phir branch + PR banao jiske description me `Closes #1` likho. Merge hote hi issue khud band hona chahiye
- [ ] GitHub web editor (file pe ✏️ icon) se `main` pe ek line badlo. Laptop pe `git fetch`, phir `git status` (kya bola?), phir `git pull`
- [ ] Kisi dost ko collaborator banao (Settings → Collaborators), dono ek-ek PR banao aur ek-doosre ka review karo
- [ ] 🌶️ Kisi beginner-friendly open source repo ko **fork** karo (GitHub pe `good first issue` label search karo), `upstream` remote jodo, `git fetch upstream` chalao. (PR bhejna optional, lekin typo-fix PR bhi asli contribution hai! 🌍)

> 💡 **Pro tip:** `git pull` se pehle `git status` dekho. Agar tumhare uncommitted changes hain to pehle commit (ya stash, Day 4) karo. Aur roz subah kaam shuru karne se pehle `git switch main && git pull`: purane `main` pe nayi branch = baad me conflicts ki guarantee. 😅

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH08 3 "remote push pull PR fork"` 🔥

---

## 📅 Day 4: Time Travel: undo, stash, reflog aur leaked secrets 🕰️

### 📖 Samjho

Galti sabse hoti hai. Git ki asli taakat ye hai ki **almost sab kuch undo ho sakta hai**, bas sahi tool chuno.

**"Main kya undo karna chahta hoon?" table:**

| Situation | Command | Safe? |
|---|---|---|
| File me edit kiya, commit nahi kiya, wapas pehle jaisa chahiye | `git restore file` | ⚠️ edits gaye |
| Galti se `git add` kiya | `git restore --staged file` | ✅ |
| Aakhri commit ka message galat / ek file bhool gaye (push **nahi** kiya) | `git add file` + `git commit --amend` | ✅ (local) |
| Aakhri commit hatao, changes staged rakho | `git reset --soft HEAD~1` | ✅ |
| Aakhri commit hatao, changes files me rakho (unstaged) | `git reset HEAD~1` (default `--mixed`) | ✅ |
| Aakhri commit aur uske changes, sab mita do | `git reset --hard HEAD~1` | ⚠️ khatarnak |
| **Push ho chuka** commit undo karna hai | `git revert <hash>` (naya "ulta" commit) | ✅ team-safe |
| Kaam adhoora hai, branch badalni hai | `git stash` → baad me `git stash pop` | ✅ |
| `reset --hard` ya branch delete ke baad commit "kho" gaya | `git reflog` → `git switch -c rescue <hash>` | ✅ jaan bachao |

**Golden rule ⭐:** **Jo history push ho chuki hai (shared hai), use rewrite mat karo** (`reset`, `amend`, `rebase` + force push). Teammates ki copy toot jaayegi. Public history me undo = **`git revert`**.

`HEAD~1` = HEAD se ek commit peeche. `HEAD~3` = teen peeche.

**`git stash`** = adhoora kaam ek drawer me rakh do. 🗄️ Boss ne bola "urgent bug fix karo!", tumhara feature aadha bana hai. `git stash` → `main` pe bug fix → wapas aao → `git stash pop`.

**`git reflog`** = Git ki **black box recorder** ✈️. HEAD jahan-jahan gaya, sab record hai (local, ~90 din default). "Delete" kiye commits bhi yahan se mil jaate hain.

**`git push --force`** ⚠️: remote ki history ko apni local history se overwrite. Shared branch (`main`) pe kabhi nahi. Apni personal feature branch pe zaroori ho to `git push --force-with-lease` (safer: agar kisi aur ne beech me push kiya to rukega).

### 🚨 Secret commit ho gaya! Emergency playbook

Tumne galti se `.env` (API key ke saath) commit karke **push** kar diya. Ab kya?

1. **SABSE PEHLE: key rotate/revoke karo.** Provider ke dashboard (Anthropic Console, AWS, etc.) me jaake purani key **delete/disable**, nayi banao. Ye 5 minute me karo, history saaf karne ka wait mat karo. Public repo me bots seconds me keys dhundh lete hain. 🤖💸
2. **Tracking hatao:** `git rm --cached .env`, `.env` ko `.gitignore` me jodo, commit + push.
3. **History saaf karo** (optional par recommended): purane commits me key abhi bhi hai. Iske tools: **`git filter-repo`** (Git project ka recommended tool) ya **BFG Repo-Cleaner**. GitHub docs me "Removing sensitive data from a repository" guide padho (⚠️ steps verify karein). Iske baad force push, aur teammates ko fresh clone karna padta hai.
4. **Check karo:** provider ke usage/billing me koi ajeeb activity?
5. **Seekho:** pre-commit hook / secret scanning on karo. GitHub ka **secret scanning / push protection** kai known key formats ko push hote waqt hi rok deta hai.

> Yaad rakho: history saaf karna ≠ key safe. Jo ek baar public hua, maan lo copy ho chuka. **Rotate hi asli ilaaj hai.** 🔑

### 💻 Code karo

**Stash:**

```bash
echo "- Maggi: 40" >> menu.md      # adhoora kaam
git stash
git stash list
git status                          # saaf! ab branch badal sakte ho
git stash pop                       # kaam wapas
```

**Output (hash alag honge):**
```
Saved working directory and index state WIP on main: e0ca80b Merge price-hike: chai 20 final
stash@{0}: WIP on main: e0ca80b Merge price-hike: chai 20 final
On branch main
nothing to commit, working tree clean
```

**Reset vs Revert ko khud dekho:**

```bash
echo "- Galat item: 999" >> menu.md
git commit -am "Add wrong item"
git revert --no-edit HEAD          # naya commit jo upar wale ka ulta hai
git log --oneline -3
```

**Output (kuch aisa):**
```
a1b2c3d Revert "Add wrong item"
9f8e7d6 Add wrong item
e0ca80b Merge price-hike: chai 20 final
```

History me **dono** dikhte hain: galti bhi, sudhaar bhi. Team ke liye safe aur honest. ✅

**Reflog se "khoya" commit wapas:**

```bash
git switch -c experiment
echo "- Secret recipe chai: 50" >> menu.md
git commit -am "Add secret recipe"
git switch main
git branch -D experiment           # 😱 delete!
git reflog -4
```

**Output (kuch aisa):**
```
e0ca80b HEAD@{0}: checkout: moving from experiment to main
7c6b5a4 HEAD@{1}: commit: Add secret recipe
e0ca80b HEAD@{2}: checkout: moving from main to experiment
...
```

```bash
git switch -c experiment-rescued 7c6b5a4   # wapas mil gaya! 🦸
git log --oneline -1
```

### 🧪 Khud karo (Mission)

- [ ] Ek commit banao, phir `git reset --soft HEAD~1`, `git status` dekho. Phir dobara commit karo aur `git reset HEAD~1` (mixed) try karo. Fark likho
- [ ] `git commit --amend` se aakhri commit ka message badlo (push se pehle)
- [ ] Day 2 ka 🌶️ wala deleted `experiment` branch `reflog` se wapas laao
- [ ] Ek fake `.env` (`API_KEY=fake-123`) commit karo (sirf practice repo me, local), phir upar ke playbook ke step 2 follow karo. `git log --all -p | grep fake-123` chala ke dekho: history me abhi bhi hai na? Yahi lesson hai
- [ ] 🌶️ `git config --global alias.lg "log --oneline --graph --all --decorate"` banao. Ab `git lg` se sundar graph! (Aur `git config --global alias.st status`)

> 💡 **Pro tip:** Koi bhi khatarnak command (`reset --hard`, `rebase`, `branch -D`) se pehle ek **backup branch** bana lo: `git branch backup-before-reset`. Free insurance hai. 🛟

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH08 4 "reset revert stash reflog secrets"` 🔥

---

## 📝 Complete Revision Notes

> Exam ya interview se pehle sirf ye padho, poora chapter revise ho jayega. 📚

### 1. Git basics
- **Git:** distributed version control; snapshots (commits) ki chain. **GitHub:** Git repos ka online host + collaboration (PR, issues, Actions).
- **3 areas:** Working directory → (`add`) → Staging → (`commit`) → Repository.
- **Commit:** snapshot + message + author + time + parent; unique hash.
- **HEAD:** current position. `HEAD~1` = ek peeche.
- Setup: `git config --global user.name/user.email`, `init.defaultBranch main`.

### 2. Daily commands
- `init`, `status`, `add`, `commit -m`, `commit -am` (sirf tracked files), `log --oneline`, `diff`, `diff --staged`, `show`.
- `.gitignore`: untracked files ko ignore karta hai; already tracked pe asar nahi (`git rm --cached`).

### 3. Commit messages
- Imperative, ~50 char subject, blank line, body me "kyun". Ek commit = ek kaam. Conventional Commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`.

### 4. Branching & merging
- Branch = commit pe movable pointer. `switch -c`, `switch`, `branch -d/-D`.
- **Fast-forward:** pointer aage. **3-way merge:** naya merge commit (2 parents).
- **Conflict:** same lines alag-alag badli. Markers `<<<<<<<` / `=======` / `>>>>>>>` hatao → `add` → `commit`. Escape: `merge --abort`.
- `log --oneline --graph --all` se history ka naksha.

### 5. Remotes & GitHub
- `origin` = default remote. `clone`, `remote -v`, `push -u origin branch`, `fetch` (sirf lao), `pull` (= fetch + merge), `pull --rebase`.
- Auth: Credential Manager / `gh auth login` / SSH key / PAT (password nahi).
- **PR flow:** pull main → branch → commits → push → PR → CI + review → squash/merge → delete branch → pull main.
- **Fork:** apne account me copy; `upstream` remote se original ke updates.

### 6. Undo
- `restore` (file changes), `restore --staged` (unstage), `commit --amend` (aakhri commit, local), `reset --soft/--mixed/--hard`, `revert` (pushed commits ke liye), `stash`/`stash pop`, `reflog` (lost commits).
- Pushed/shared history rewrite mat karo. Force push sirf apni branch pe, `--force-with-lease` se.

### 7. Leaked secret
- **Rotate/revoke first** → `git rm --cached` + gitignore → history clean (`git filter-repo`/BFG) → force push → monitor usage → secret scanning/push protection on.

### 📋 Cheat-sheet

| Kaam | Command |
|---|---|
| Kya badla? | `git status`, `git diff` |
| Save point | `git add . && git commit -m "feat: ..."` |
| History graph | `git log --oneline --graph --all` |
| Nayi branch | `git switch -c feature/x` |
| Merge | `git switch main && git merge feature/x` |
| Conflict se bhaago | `git merge --abort` |
| Branch GitHub pe | `git push -u origin feature/x` |
| Latest lao | `git pull` |
| Adhoora kaam side me | `git stash` / `git stash pop` |
| Pushed commit undo | `git revert <hash>` |
| Local commit undo (changes rakho) | `git reset HEAD~1` |
| Last commit fix (unpushed) | `git commit --amend` |
| Khoya commit dhundho | `git reflog` |
| File untrack | `git rm --cached file` |

### ⚠️ Common galtiyan
1. `git add` bhool ke commit karna (ya `-a` se nayi files ka add hona samajhna).
2. Conflict markers file me chhod dena.
3. Purane `main` se branch banana (pehle `git pull` nahi kiya).
4. Shared branch pe `reset --hard` / force push.
5. Bade "everything" commits: "updated stuff" message ke saath 40 files.
6. Leaked key ko sirf history se hatana, rotate na karna.
7. `.venv/`, `.env`, `node_modules/`, bade datasets commit karna.
8. Seedha `main` pe kaam karna aur push karna (team me hamesha branch + PR).

### 🔑 Yaad rakhne wali 5 baatein
1. Working → Staging → Commit: `add` chunta hai, `commit` photo kheenchta hai.
2. Branch sasti hai: har feature ki nayi branch, chhoti aur jaldi merge.
3. Conflict = Git ka sawal; markers hatao, `add`, `commit`.
4. Shared history pe `revert`, local pe `reset`; khoya commit `reflog` me.
5. Secret leak = pehle **rotate**, phir saaf-safai.

---

## 🧠 Quiz Time

**Q1.** `git add` aur `git commit` me kya fark hai?
<details><summary>Answer dekho 👀</summary>

`git add` changes ko staging area me daalta hai (agli photo ke liye chunna). `git commit` staged changes ka permanent snapshot history me save karta hai.
</details>

**Q2.** `git fetch` aur `git pull` me kya fark hai?
<details><summary>Answer dekho 👀</summary>

`fetch` remote se naye commits download karta hai lekin tumhari current branch/files nahi badalta. `pull` = `fetch` + `merge` (ya `--rebase`), yaani changes tumhari branch me bhi mila deta hai.
</details>

**Q3.** Merge conflict kab hota hai? Kya do alag files badalne se bhi hota hai?
<details><summary>Answer dekho 👀</summary>

Jab dono branches ne same file ke same (ya bilkul paas ke) hisse ko alag-alag badla ho. Alag files (ya ek file ke door-door hisse) badalne se Git khud merge kar leta hai, conflict nahi hota.
</details>

**Q4.** Tumne ek commit `main` pe push kar diya jo bug laaya. Teammates ne pull bhi kar liya. `reset` ya `revert`?
<details><summary>Answer dekho 👀</summary>

`git revert <hash>`. Ye naya commit banata hai jo bug wale changes ulta karta hai, history rewrite nahi karta, to teammates ka kuch nahi tootta. Shared history pe `reset` + force push galat hai.
</details>

**Q5.** 🐛 Bug dhundho: Aman ne `.gitignore` me `.env` jodi, lekin `git status` me `.env` abhi bhi "modified" dikh raha hai. Kyun?
<details><summary>Answer dekho 👀</summary>

`.env` pehle se **tracked** thi (kabhi commit ho chuki). `.gitignore` sirf untracked files pe kaam karta hai. Fix: `git rm --cached .env` + commit. Aur agar usme asli secret tha to **rotate** karo.
</details>

**Q6.** `git reset --soft HEAD~1`, `git reset HEAD~1` aur `git reset --hard HEAD~1` me fark?
<details><summary>Answer dekho 👀</summary>

Teeno aakhri commit hatate hain. `--soft`: changes staged rehte hain. Default `--mixed`: changes files me rehte hain, unstaged. `--hard`: changes bhi mit jaate hain (⚠️, sirf reflog bacha sakta hai, aur uncommitted kaam to bilkul nahi).
</details>

**Q7.** Fork aur clone me kya fark hai?
<details><summary>Answer dekho 👀</summary>

Fork = GitHub pe kisi ke repo ki **apne account me** server-side copy (jahan tum push kar sako). Clone = kisi bhi repo ki **laptop pe** local copy. Open source flow: fork → apna fork clone → PR original repo ko.
</details>

---

## 👾 Boss Fight: 🤝 Team Simulation: Feature Branch + PR + Conflict

**Mission:** Ek asli team workflow simulate karo, jisme tum do roles nibhaoge: "tum" (laptop) aur "teammate" (GitHub web editor). End me ek merged PR hoga jisme tumne khud conflict resolve kiya.

**Setup:** GitHub pe repo `expense-tracker` (Ch05-07 wala project) push karo, ya `git-dojo` use karo.

**Steps:**
1. `main` protect karne ki aadat daalo: GitHub → Settings → Branches → branch protection rule (ya "rulesets"): "Require a pull request before merging". (⚠️ UI badalta rehta hai; private free repos me kuch options limited ho sakte hain, verify karein.)
2. Laptop pe: `git switch -c feature/budget-alert`. Tracker me budget alert feature jodo (`BUDGET_LIMIT` cross pe ⚠️ message), test bhi likho. 2-3 saaf commits (`feat:`, `test:`).
3. **Teammate banke:** GitHub web editor se `main` pe **wahi file ki wahi line** badlo jo tumne bhi badli hai (jaise README ka "Features" section, ya `CATEGORIES` set). Commit to `main`.
4. Laptop pe branch push karo aur PR kholo. GitHub bolega: "This branch has conflicts that must be resolved".
5. Conflict **locally** resolve karo:
   ```bash
   git switch feature/budget-alert
   git fetch origin
   git merge origin/main        # conflict!
   # resolve → git add → git commit
   pytest                        # tests green hone chahiye
   git push
   ```
6. PR description achha likho: kya, kyun, kaise test kiya, screenshot of `pytest` output.
7. Khud ka PR review karo: kam se kam 2 line comments (jaise "yahan constant naam better ho sakta hai"), ek suggestion fix karke push.
8. **Squash and merge**, branch delete, local `main` pull.

**Done ki pehchaan (acceptance criteria):**
- [ ] PR merged hai, aur usme "conflict resolved" wala merge commit (ya squash) dikhta hai
- [ ] PR description me What / Why / How tested sections hain
- [ ] PR me kam se kam 2 review comments hain
- [ ] `git log --oneline --graph --all` ka screenshot README ya PR me
- [ ] Repo me `.env`/`.venv` nahi hain; `.env.example` hai
- [ ] Saare commit messages imperative/Conventional style me hain

**🌶️ Bonus:**
- Kisi open-source repo me ek chhota PR (typo fix, docs improvement) bhejo aur link apne README me daalo 🌍
- `git rebase -i` ke baare me padho (docs) aur practice repo me 3 commits ko 1 me squash karo (⚠️ sirf unpushed/personal branch pe; interactive editor wala command hai)
- `CONTRIBUTING.md` likho: branch naming (`feature/`, `fix/`), commit style, PR checklist

> Project ko GitHub pe rakho, README me PR ka link daalo, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Git aur GitHub me fark? | Git = local version control tool. GitHub = Git repos host karne aur collaborate (PR, issues, CI) karne ka platform. GitLab/Bitbucket alternatives hain. |
| Staging area kyun hota hai? | Taaki tum chun sako ki kaunse changes agle commit me jaayenge: chhote, focused, logical commits. |
| Merge vs Rebase? | Merge: dono histories jodta hai, merge commit banata hai, history "true" rehti hai. Rebase: apne commits ko naye base ke upar replay karta hai, seedhi history, lekin hashes badalte hain, isliye shared branches pe nahi. |
| Merge conflict kaise resolve karte ho? | Conflicted files dekho (`git status`), markers ke beech sahi version rakho (zaroorat ho to teammate se baat), markers hatao, tests chalao, `git add`, `git commit`. |
| Pushed commit kaise undo karoge? | `git revert` (naya ulta commit). Shared history rewrite (reset + force push) avoid. |
| `git stash` kab use karte ho? | Adhoora kaam temporarily side me rakhna, jaise urgent bugfix ke liye branch switch karni ho. |
| Accidentally API key push ho gayi, kya karoge? | Turant rotate/revoke, `git rm --cached` + gitignore, history clean (`git filter-repo`/BFG), force push, logs/billing monitor, secret scanning/pre-commit hooks lagao. |
| Achha PR kaisa hota hai? | Chhota, ek focused change, saaf description (what/why/how tested), tests ke saath, CI green, self-reviewed. |
| `HEAD` kya hai? Detached HEAD? | HEAD = current checkout ka pointer (aam taur pe branch pe). Detached HEAD = seedha kisi commit pe, branch pe nahi; wahan naye commits branch na banao to kho sakte hain. |

---

## 🌍 Real Duniya me

- **MNC/GCC workflow:** Har change ek branch + PR + kam se kam 1-2 reviewers + CI checks (lint, tests, security scan) + protected `main`. Direct push to `main` = almost hamesha blocked.
- **Code review culture:** Senior engineers PR review me sikhate hain. Tumhara PR description aur review comments bhi tumhari "communication skill" ka proof hain.
- **ML/LLM projects:** Code Git me, lekin bade datasets aur model weights Git me nahi (DVC, Git LFS, object storage; Level 4 me). Prompts aur eval datasets ko bhi version karte hain, taaki pata rahe kaunsa prompt version kab deploy hua.
- **GitHub = resume:** Recruiters pinned repos, README quality, commit history aur contributions dekhte hain. Career section ka "Portfolio aur GitHub README" chapter isi pe hai.

---

## 📚 Free Resources

- **Pro Git book (free, official):** https://git-scm.com/book/en/v2 (Chapter 2: Git Basics, Chapter 3: Git Branching zaroor padho)
- **Learn Git Branching (interactive, visual game):** https://learngitbranching.js.org/
- **GitHub Skills (free interactive courses):** https://skills.github.com/
- **GitHub Docs:** https://docs.github.com/ ("About pull requests", "Removing sensitive data from a repository" search karein)
- **MIT Missing Semester: Version Control (Git):** https://missing.csail.mit.edu/
- **Oh Shit, Git!?!** (common galtiyon ke ilaaj, mazedaar): https://ohshitgit.com/
- **Conventional Commits spec:** https://www.conventionalcommits.org/

---

## ✅ Chapter Checklist

- [ ] Working dir → staging → repo model apne words me samjha sakta hoon
- [ ] `status`, `add`, `commit`, `log`, `diff`, `restore` roz ki tarah chala sakta hoon
- [ ] Achhe commit messages likhta hoon (imperative / Conventional Commits)
- [ ] Branch banana, switch karna, merge karna (fast-forward vs 3-way)
- [ ] Jaan boojh ke conflict banaya aur resolve kiya
- [ ] `clone`, `push -u`, `fetch`, `pull` ka fark pata hai
- [ ] GitHub pe PR khola, review kiya, squash-merge kiya
- [ ] Fork + upstream concept samjha
- [ ] `reset` (soft/mixed/hard) vs `revert`, `stash`, `reflog` practice kiye
- [ ] Leaked secret playbook yaad hai (rotate first!)
- [ ] Boss Fight (Team Simulation PR) done aur link README me

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🌿 BRANCH BOSS  UNLOCKED!  🎉
   +180 XP  ·  Chapter L1-CH08 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH08
git add . && git commit -m "Complete L1-CH08: Git aur GitHub" && git push
```

## ⏭️ Agle Chapter me...

Ek raaz: jis server pe Claude, ChatGPT, Netflix, Swiggy chalte hain, wahan koi sundar Windows desktop nahi hota. Bas ek kaali screen aur blinking cursor. ⬛▮ Wahan mouse nahi chalta, sirf **commands**. AI engineer ka aadha kaam yahin hota hai: GPU server pe SSH karna, logs me error dhundhna, scripts chalana. Agle chapter me **Linux command line**: `grep` se 10 lakh lines me error 1 second me dhundhna, pipes ka jaadu, permissions, aur tumhara pehla backup script! 🐧

👉 [L1-CH09: Linux Command Line](ch09-linux-command-line.md)

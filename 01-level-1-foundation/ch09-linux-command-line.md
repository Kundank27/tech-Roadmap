# 🐧 L1-CH09: Linux Command Line

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🐧 Terminal Tamer · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Linux terminal me bina mouse ke ghoomna, files/permissions sambhalna, `grep`/pipes se lakhon lines ke logs me se jawab nikalna, processes aur environment variables control karna, SSH se server pe login karna, aur bash script + cron se kaam automate karna.
> 📌 **Pehle ye aana chahiye:** [L0-CH00: Setup](../00-start-here/ch00-setup-aur-game-rules.md) (WSL2 ya Mac/Linux terminal), [L1-CH08: Git aur GitHub](ch08-git-aur-github.md)

---

## 🎬 Kahani: Raat 2 baje ka production alert 🚨

Raat ke 2 baje. Company ka AI chatbot down hai. Customers gussa. Manager ka call: "Jaldi dekho!"

Tum laptop kholte ho. Server pe na koi Windows, na koi icon, na mouse. Bas ek kaali screen:

```
riya@gpu-server-01:~$ ▮
```

Senior engineer Kabir aata hai aur 30 second me ye type karta hai:

```bash
ssh gpu-server-01
grep ERROR /var/log/chatbot/app.log | tail -n 20
grep -o 'msg="[^"]*"' /var/log/chatbot/app.log | sort | uniq -c | sort -rn | head
```

Aur bolta hai: "LLM timeout aa rahe hain, 2,847 baar pichle ek ghante me. Upstream API slow hai, fallback chalu karo." Problem 5 minute me pakdi gayi. 🦸

Kabir koi jaadugar nahi. Bas **Linux command line** jaanta hai.

Duniya ke zyaadatar servers, cloud machines, Docker containers aur GPU boxes (jahan LLMs train aur serve hote hain) **Linux** pe chalte hain. AI engineer ki aadhi zindagi terminal me guzarti hai.

Terminal ko socho **TV ka remote vs TV ke andar ka control panel**. Mouse wala desktop remote hai: aasaan, lekin limited. Terminal control panel hai: sab kuch, tez, aur **automate** ho sakta hai. Is chapter me hum yahi seekhenge. 🐧

---

## 📅 Day 1: Linux kyun, WSL2, aur ghar me ghoomna (navigation + files) 🧭

### 📖 Samjho

**Linux** = ek free, open-source operating system (Windows/macOS jaisa). Servers pe raaj karta hai kyunki free hai, stable hai, halka hai, aur poora command se control hota hai.

**Kuch shabd:**

| Shabd | Matlab |
|---|---|
| **Terminal** | Wo window jisme tum type karte ho |
| **Shell** | Wo program jo tumhare commands samajh ke chalata hai (`bash`, `zsh`) |
| **Prompt** | `riya@laptop:~$`: user@machine:folder$ (`$` = normal user, `#` = root/admin) |
| **Command** | `ls -la /home`: program + options (`-la`) + arguments (`/home`) |

**Setup:**
- **Windows:** WSL2 (Windows Subsystem for Linux) = Windows ke andar asli Linux (Ubuntu). PowerShell (Admin) me `wsl --install`, restart, Ubuntu me username/password banao. (Microsoft docs "Install WSL" verify karein.) VS Code me "WSL" extension se seedha Linux folder me code karo.
- **Mac:** Terminal app (zsh shell; zyaadatar commands same).
- **Linux:** Terminal already hai. 😎
- Git Bash bhi bahut commands chala leta hai, lekin practice ke liye WSL2 best hai.

**Linux ka folder tree** (sab kuch `/` se shuru, Windows jaisa `C:\` nahi):

```
/                    ← root (sabki jad)
├── home/
│   └── riya/        ← tumhara ghar (~)
├── etc/             ← system config files
├── var/
│   └── log/         ← logs yahan 📜
├── tmp/             ← temporary files
├── usr/bin/         ← programs
└── mnt/c/           ← WSL me tumhari Windows C: drive!
```

- `~` = tumhara home folder (`/home/riya`)
- `.` = current folder, `..` = ek upar wala folder
- **Absolute path:** `/home/riya/projects` (root se). **Relative path:** `projects/ch01` (jahan ho wahan se).
- Linux **case-sensitive** hai: `Notes.txt` aur `notes.txt` do alag files! ⚠️

**Navigation aur files ke commands:**

| Command | Kaam | Yaad rakhne ki trick |
|---|---|---|
| `pwd` | Main kahan hoon? | **p**rint **w**orking **d**irectory |
| `ls` / `ls -la` | Files dikhao / hidden + details ke saath | **l**i**s**t |
| `cd folder` / `cd ..` / `cd ~` / `cd -` | Folder badlo / upar / ghar / pichla | **c**hange **d**irectory |
| `mkdir -p a/b/c` | Folder banao (beech wale bhi) | **m**a**k**e **dir** |
| `touch file.txt` | Khaali file banao | |
| `cp a.txt b.txt` / `cp -r dir1 dir2` | Copy (folder ke liye `-r`) | **c**o**p**y |
| `mv old.txt new.txt` | Move ya rename | **m**o**v**e |
| `rm file` / `rm -r folder` | Delete ⚠️ **Recycle bin nahi hai!** | **r**e**m**ove |
| `cat file` | Poori file print | con**cat**enate |
| `less file` | Badi file aaram se padho (`q` = bahar, `/word` = search) | |
| `head -n 5 file` / `tail -n 5 file` | Pehli / aakhri 5 lines | |
| `tail -f app.log` | Live log dekhte raho (naye lines aate jaayenge) | **f**ollow |
| `man ls` / `ls --help` | Manual / help | |

**Superpowers:**
- `Tab` = auto-complete (aadha naam likho, Tab dabao). Typing aadhi, galtiyan zero.
- `↑` = pichla command. `Ctrl+R` = history me search. `history` = saare purane commands.
- `Ctrl+C` = chalta command roko. `Ctrl+L` ya `clear` = screen saaf.

⚠️ **`rm -rf` ka darr rakho.** `rm -rf /` ya galat folder me `rm -rf *` = sab khatam, koi undo nahi. Delete se pehle `pwd` aur `ls` zaroor dekho. 😱

### 💻 Code karo

```bash
cd ~
pwd
mkdir -p playground/logs playground/notes
cd playground
touch notes/day1.txt
echo "Linux seekh raha hoon 🐧" > notes/day1.txt
ls -la notes
cat notes/day1.txt
cp notes/day1.txt notes/day1_backup.txt
mv notes/day1_backup.txt notes/old.txt
ls notes
cd ..
pwd
```

**Output (kuch aisa, naam/time alag honge):**
```
/home/riya
total 12
drwxr-xr-x 2 riya riya 4096 Dec 14 10:00 .
drwxr-xr-x 4 riya riya 4096 Dec 14 10:00 ..
-rw-r--r-- 1 riya riya   29 Dec 14 10:00 day1.txt
Linux seekh raha hoon 🐧
day1.txt  old.txt
/home/riya
```

`ls -la` ki pehli column (`-rw-r--r--`) permissions hain. Kal unka raaz kholenge. 🔐

### 🐛 Bug dhundho

```bash
cd ~/playground
cd Notes
```

`bash: cd: Notes: No such file or directory`. Folder ka naam `notes` hai, `Notes` nahi. Linux case-sensitive hai. Fix: `cd notes` (aur `Tab` dabao, galti hogi hi nahi). ✅

### 🧪 Khud karo (Mission)

- [ ] WSL2 (ya Mac/Linux terminal) setup karo. `uname -a` aur `cat /etc/os-release` chala ke dekho kaunsa Linux hai
- [ ] `~/playground` me ye structure **sirf commands se** banao: `school/class10/{maths,science}` aur har folder me ek `notes.txt`. Hint: `mkdir -p school/class10/{maths,science}` (brace expansion ✨)
- [ ] `/var/log` me jao, `ls -la` karo, aur `tail -n 5` se koi ek log file padho (`sudo` maang sakta hai)
- [ ] WSL me `cd /mnt/c/Users` karke apni Windows files dekho
- [ ] 🌶️ `history | tail -n 20` chalao, phir `Ctrl+R` se koi purana command dhundh ke dobara chalao

> 💡 **Fun fact:** Duniya ke top 500 supercomputers saare Linux pe chalte hain, aur Android ke andar bhi Linux kernel hai. Tumhare jeb me bhi Linux hai! 📱🐧

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH09 1 "linux navigation files wsl"` 🔥

---

## 📅 Day 2: Permissions, Pipes aur Redirects, `grep` ka jaadu 🔍

### 📖 Samjho

**Permissions** 🔐: har file pe 3 tarah ke log aur 3 tarah ke haq.

```
-rwxr-xr--  1 riya devs  2048 Dec 14 10:00 backup.sh
│└┬┘└┬┘└┬┘
│ │  │  └── others (baaki sab):  r--  = sirf padh sakte
│ │  └───── group (devs):        r-x  = padh + chala sakte
│ └──────── user/owner (riya):   rwx  = padh + likh + chala sakti hai
└────────── type: - file, d directory, l link
```

| Letter | File pe | Folder pe | Number |
|---|---|---|---|
| `r` read | Padh sakte | `ls` kar sakte | 4 |
| `w` write | Badal sakte | Files bana/hata sakte | 2 |
| `x` execute | Program ki tarah chala sakte | Andar `cd` kar sakte | 1 |

**Numbers jodo:** `rwx` = 4+2+1 = **7**, `r-x` = 4+0+1 = **5**, `r--` = **4**, `rw-` = **6**.

| Command | Matlab |
|---|---|
| `chmod +x script.sh` | Chalane layak banao (sabse common) |
| `chmod 755 script.sh` | Owner sab, baaki padh + chala |
| `chmod 644 notes.txt` | Owner padh + likh, baaki sirf padh (normal files) |
| `chmod 600 ~/.ssh/id_ed25519` | Sirf owner (private keys, secrets!) |
| `chown riya:devs file` | Owner/group badlo |
| `sudo command` | Admin (root) ki tarah chalao ⚠️ soch ke |

⚠️ `chmod 777` = "sab kuch sabke liye". Ye "permission denied" ka jugaad hai, ilaaj nahi. Security risk. 🚫

**Redirects** (output kahan jaaye):

| Symbol | Kaam |
|---|---|
| `cmd > file` | Output file me (purani content **mita ke**) |
| `cmd >> file` | Output file ke aakhri me jodo |
| `cmd 2> err.txt` | Sirf errors file me (2 = stderr) |
| `cmd > out.txt 2>&1` | Output + errors dono ek file me |
| `cmd < file` | File ko input banao |

(Ch05 ke `"w"` aur `"a"` modes yaad hain? `>` aur `>>` wahi hain!)

**Pipe `|`** = ek command ka output, agle command ka input. Factory ki conveyor belt 🏭: har machine ek chhota kaam karti hai, belt aage bhejti hai.

```bash
cat app.log | grep ERROR | wc -l
#   sab lines → sirf ERROR wali → gino
```

Yahi **Unix philosophy** hai: chhote tools, har ek ek kaam achhe se, pipes se jodo. 🧩

**Text ke hathiyaar:**

| Command | Kaam | Example |
|---|---|---|
| `grep pattern file` | Pattern wali lines | `grep ERROR app.log` |
| `grep -i` / `-n` / `-c` / `-v` | Case ignore / line number / ginti / ulta (jo match NA ho) | `grep -v INFO app.log` |
| `grep -r "TODO" .` | Folder me recursively dhundho | |
| `grep -o` | Sirf match wala hissa | `grep -o 'user=[a-z]*'` |
| `grep -E` | Extended regex (`a\|b` → `a|b`) | `grep -E 'ERROR|WARN'` |
| `wc -l` | Lines gino | |
| `sort` / `sort -n` / `sort -rn` | Sort / number sort / ulta number sort | |
| `uniq -c` | Lagataar same lines gino (pehle `sort` zaroori!) | |
| `cut -d' ' -f2` | Delimiter se column nikalo | |
| `awk '{print $3}'` | Whitespace se 3rd column (multiple spaces bhi sambhalta hai) | |
| `find . -name "*.py"` | Files dhundho naam se | `find . -name "*.log" -mtime -1` |

`sort | uniq -c | sort -rn` = **"top N" ka famous combo**. Yaad kar lo, roz kaam aayega. 🏆

### 💻 Code karo

Pehle ek practice log file banao (copy-paste poora block):

```bash
cd ~/playground/logs
cat > app.log <<'EOF'
2026-12-14 10:00:01 INFO  user=riya path=/chat status=200 latency_ms=820
2026-12-14 10:00:03 INFO  user=aman path=/chat status=200 latency_ms=1150
2026-12-14 10:00:04 ERROR user=riya path=/chat status=500 latency_ms=30012 msg="LLM timeout"
2026-12-14 10:00:07 WARN  user=kabir path=/search status=429 latency_ms=12 msg="rate limited"
2026-12-14 10:00:09 INFO  user=riya path=/search status=200 latency_ms=95
2026-12-14 10:00:12 ERROR user=meera path=/chat status=500 latency_ms=30005 msg="LLM timeout"
2026-12-14 10:00:15 INFO  user=aman path=/upload status=201 latency_ms=430
2026-12-14 10:00:18 ERROR user=aman path=/upload status=413 latency_ms=8 msg="file too large"
2026-12-14 10:00:21 INFO  user=kabir path=/chat status=200 latency_ms=990
2026-12-14 10:00:25 WARN  user=riya path=/chat status=429 latency_ms=10 msg="rate limited"
EOF
```

(`<<'EOF' ... EOF` ko **heredoc** kehte hain: kai lines ek saath file me.)

**Ab detective bano** 🕵️:

```bash
wc -l app.log
grep ERROR app.log
grep -c "status=429" app.log
```

**Output:**
```
10 app.log
2026-12-14 10:00:04 ERROR user=riya path=/chat status=500 latency_ms=30012 msg="LLM timeout"
2026-12-14 10:00:12 ERROR user=meera path=/chat status=500 latency_ms=30005 msg="LLM timeout"
2026-12-14 10:00:18 ERROR user=aman path=/upload status=413 latency_ms=8 msg="file too large"
2
```

**Sabse zyada requests kis user ki?** (top-N combo)

```bash
grep -o "user=[a-z]*" app.log | sort | uniq -c | sort -rn
```

**Output:**
```
      4 user=riya
      3 user=aman
      2 user=kabir
      1 user=meera
```

**Errors kis wajah se?**

```bash
grep ERROR app.log | grep -o 'msg="[^"]*"' | sort | uniq -c | sort -rn
```

**Output:**
```
      2 msg="LLM timeout"
      1 msg="file too large"
```

**Har log level kitni baar? Aur sabse slow 3 requests?**

```bash
awk '{print $3}' app.log | sort | uniq -c
grep -o "latency_ms=[0-9]*" app.log | cut -d= -f2 | sort -n | tail -3
```

**Output:**
```
      3 ERROR
      5 INFO
      2 WARN
1150
30005
30012
```

Ek line ki command, aur production incident ka **root cause**: 2 requests 30 second pe timeout hui (LLM timeout), baaki fast thi. Yahi Kabir ka jaadu tha! 🪄

**Redirects:**

```bash
grep ERROR app.log > errors.txt          # naya file
grep WARN app.log >> errors.txt          # neeche jodo
wc -l errors.txt
ls nahi_hai.txt 2> err.txt               # error ko file me
cat err.txt
```

**Output (kuch aisa):**
```
5 errors.txt
ls: cannot access 'nahi_hai.txt': No such file or directory
```

### 🐛 Bug dhundho

```bash
grep -v INFO app.log | cut -d' ' -f2,3,4
```

**Output:**
```
10:00:04 ERROR user=riya
10:00:07 WARN
10:00:12 ERROR user=meera
10:00:18 ERROR user=aman
10:00:25 WARN
```

WARN wali lines me user gayab! 🤔 Log me `WARN` ke baad **do spaces** hain (`WARN  user=`), to `cut -d' '` ke liye beech me ek **khaali column** aa gaya. Fix: `awk '{print $2, $3, $4}'` use karo, wo multiple spaces ko ek maanta hai. ✅ Real logs me ye bahut hota hai.

### 🧪 Khud karo (Mission)

- [ ] `grep -E "ERROR|WARN" app.log | wc -l` → 5 aana chahiye
- [ ] Har path (`/chat`, `/search`, `/upload`) kitni baar aaya, top-N combo se nikalo
- [ ] Sirf status 500 wale users ke naam nikalo (`grep` + `grep -o` + `cut`)
- [ ] Ek script file banao, `ls -l` se permissions dekho, `chmod +x` karo, phir dobara dekho. Fir `chmod 600` karke kya badla?
- [ ] 🌶️ `find ~ -name "*.py" -size +1k 2>/dev/null | head` chalao. `2>/dev/null` kya kar raha hai? (Hint: `/dev/null` = Linux ka black hole 🕳️)

> 💡 **Pro tip:** Badi log files (GBs) pe Python script likhne se pehle `grep | sort | uniq -c` try karo. Aksar 1 line ka command 5 second me wo jawab de deta hai jiske liye 50 line ka script likhte. Data engineers isse "quick and dirty analysis" kehte hain. 📊

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH09 2 "permissions pipes redirects grep"` 🔥

---

## 📅 Day 3: Processes, Environment Variables, PATH aur SSH 🔑

### 📖 Samjho

**Process** = chalta hua program. Har process ka ek number hota hai: **PID** (Process ID). Jaise restaurant me har order ka token number. 🎫

| Command | Kaam |
|---|---|
| `ps aux` | Saare processes ki list |
| `ps aux \| grep python` | Python wale processes dhundho |
| `top` / `htop` | Live dashboard: CPU, memory (`q` = bahar) |
| `kill 1234` | PID 1234 ko politely band karo (SIGTERM) |
| `kill -9 1234` | Zabardasti band (SIGKILL) ⚠️ last option, cleanup ka mauka nahi |
| `command &` | Background me chalao |
| `jobs`, `fg`, `bg` | Background jobs dekho / aage laao / peeche bhejo |
| `Ctrl+C` / `Ctrl+Z` | Roko / pause (phir `bg` ya `fg`) |
| `nohup command > out.log 2>&1 &` | Terminal band ho jaaye tab bhi chalta rahe |
| `df -h` | Disk kitni bhari hai |
| `du -sh folder` | Folder kitna bada hai |
| `free -h` | RAM kitni free hai |
| `nvidia-smi` | GPU server pe GPU usage (Level 3-4 me roz dekhoge) |

**Port pe kaun baitha hai?** FastAPI chalane pe "address already in use" aaye to: `lsof -i :8000` ya `ss -ltnp | grep 8000` → PID mila → `kill PID`.

**Environment variables** = shell ki "global settings", jo har program ko milti hain. Ch07 ka `.env` aur `os.getenv` yaad hai? Ye wahi cheez hai, OS level pe.

```bash
echo $HOME                 # /home/riya
export APP_ENV=dev         # set karo (sirf is terminal session ke liye)
echo $APP_ENV
python -c "import os; print(os.getenv('APP_ENV'))"   # Python ko bhi mila!
env | grep APP             # saare env vars me dhundho
unset APP_ENV              # hatao
```

Permanent banana hai? `~/.bashrc` (ya `~/.zshrc`) file ke aakhri me `export APP_ENV=dev` likho, phir `source ~/.bashrc`. ⚠️ Lekin **secrets `.bashrc` me nahi**: `.env` + secret manager behtar.

**PATH** = folders ki list jahan shell programs dhundhta hai. Tum `python` likhte ho, shell PATH ke har folder me `python` naam ka program dhundhta hai, jo pehle mila wo chalata hai.

```bash
echo $PATH                 # /home/riya/.local/bin:/usr/local/bin:/usr/bin:...
which python               # kaunsa python chalega?
```

venv activate karne pe `which python` badal jaata hai! Kyunki activate script `.venv/bin` ko PATH ke **shuru** me jod deta hai. Ch07 ka raaz khul gaya. 🎉

"command not found" = program ya to install nahi, ya uska folder PATH me nahi.

**SSH (Secure Shell)** = doosre computer (server) pe secure login. Raat 2 baje wala `ssh gpu-server-01` yahi tha.

```bash
ssh riya@203.0.113.10                    # user@server-address
ssh -i ~/.ssh/mykey.pem ubuntu@server    # specific key ke saath (cloud VMs me common)
exit                                      # wapas apne laptop pe
```

**SSH keys** = password se zyada secure. Do keys ka joda:
- **Private key** (`~/.ssh/id_ed25519`): tumhari **chaabi**. 🔑 Kabhi kisi ko mat do, kabhi commit mat karo. Permission `600`.
- **Public key** (`~/.ssh/id_ed25519.pub`): **taala**. 🔒 Server/GitHub pe laga do, koi dar nahi.

```bash
ssh-keygen -t ed25519 -C "riya@example.com"   # Enter dabate jao (passphrase rakhna achha hai)
cat ~/.ssh/id_ed25519.pub                       # ye GitHub → Settings → SSH keys me paste karo
ssh -T git@github.com                           # test (GitHub docs me expected message dekho)
```

Phir Git remote SSH wala use karo: `git@github.com:<username>/<repo>.git`.

`scp file.txt riya@server:/home/riya/` = SSH ke through file copy. `~/.ssh/config` me shortcuts bana sakte ho, taaki lamba command na likhna pade.

**`curl`** = terminal se HTTP request (Ch11 yaad hai?): `curl -s https://api.github.com/users/octocat | head`. APIs test karne ka sabse fast tareeka.

### 💻 Code karo

**Background process + kill** 🔪:

```bash
sleep 300 &                 # 5 minute ka "kaam" background me
jobs
ps aux | grep "sleep 300" | grep -v grep
kill %1                     # job number 1 ko band karo (ya: kill <PID>)
jobs
```

**Output (kuch aisa, PID alag hoga):**
```
[1] 4821
[1]+  Running                 sleep 300 &
riya      4821  0.0  0.0   8096   948 pts/0    S    10:30   0:00 sleep 300
[1]+  Terminated              sleep 300
```

**Env var Python tak pahunchta hai:**

```bash
export BUDGET_LIMIT=7000
python3 -c "import os; print('Budget:', os.getenv('BUDGET_LIMIT'))"
BUDGET_LIMIT=999 python3 -c "import os; print('Budget:', os.getenv('BUDGET_LIMIT'))"
python3 -c "import os; print('Budget:', os.getenv('BUDGET_LIMIT'))"
```

**Output:**
```
Budget: 7000
Budget: 999
Budget: 7000
```

Teesri line dekho: `VAR=value command` sirf **us ek command** ke liye value set karta hai. Testing me bahut kaam ka trick. 🎯

**Disk aur memory check:**

```bash
df -h ~
du -sh ~/playground
free -h
```

### 🧪 Khud karo (Mission)

- [ ] Apni expense tracker ya koi FastAPI app (Ch11) background me chalao (`uvicorn main:app &`), `ps aux | grep uvicorn` se PID dhundho, `kill` karo
- [ ] `echo $PATH` ko readable banao: `echo $PATH | tr ':' '\n'` (har folder nayi line pe)
- [ ] venv activate karke aur bina activate kiye `which python` compare karo
- [ ] `ssh-keygen -t ed25519` se key banao, public key GitHub pe add karo, aur ek repo ko SSH URL se clone karo
- [ ] 🌶️ `~/.bashrc` me ek alias banao: `alias ll='ls -la'` aur `alias gs='git status'`. `source ~/.bashrc` ke baad try karo

> 💡 **Pro tip:** SSH session me lamba kaam (model training, data download) chalana ho to `tmux` ya `screen` use karo. Internet kata, laptop band hua, tab bhi kaam server pe chalta rahega, aur tum wapas "attach" kar sakte ho. GPU servers pe ye zindagi bachata hai. 🛟

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH09 3 "processes env vars PATH ssh"` 🔥

---

## 📅 Day 4: Bash Scripts aur Cron: kaam ko autopilot pe daalo 🤖

### 📖 Samjho

**Bash script** = commands ki list ek file me, jo ek saath chalti hai. Jo kaam tum roz 10 commands se karte ho, wo ek `./backup.sh` se.

**Script ki anatomy:**

```bash
#!/usr/bin/env bash        # shebang: "is file ko bash se chalao"
set -euo pipefail          # safety belt 🦺 (neeche samjhaya)

NAME="Riya"                # variable (= ke aas-paas SPACE NAHI!)
echo "Hello $NAME"         # variable use: $NAME ya "${NAME}"
TODAY=$(date +%Y-%m-%d)    # command ka output variable me: $( )

if [ -f "notes.txt" ]; then     # file hai?
  echo "File mili"
else
  echo "File nahi mili"
fi

for f in *.log; do              # loop
  echo "Processing $f"
done
```

| Cheez | Matlab |
|---|---|
| `$1`, `$2` | Script ko diye pehle, doosre arguments |
| `$#` | Kitne arguments |
| `${1:-default}` | `$1` na ho to default |
| `$?` | Pichle command ka **exit code** (0 = success, baaki = fail) |
| `[ -f file ]`, `[ -d dir ]` | File / folder hai? |
| `[ "$a" = "$b" ]`, `[ "$n" -gt 5 ]` | String barabar / number bada |
| `exit 1` | Script ko fail status ke saath band karo |
| `>&2` | Message ko stderr pe bhejo (errors ke liye) |

**`set -euo pipefail` (safety belt):**
- `-e`: koi command fail ho to script turant ruk jaaye (galat state me aage na badhe).
- `-u`: undefined variable use kiya to error (spelling mistakes pakdo).
- `-o pipefail`: pipe me beech ka command fail ho to poori pipe fail.

⚠️ **Variables hamesha double quotes me:** `"$FILE"`. Bina quotes ke, space wale naam (`my notes.txt`) do tukdon me toot jaate hain. Aur `rm -rf $DIR/` me agar `DIR` khaali ho gaya... `rm -rf /`. 😱 Isliye `set -u` + quotes.

**Cron** = Linux ka alarm clock ⏰: "har din raat 9 baje ye script chalao."

```bash
crontab -e     # apni cron list edit karo
crontab -l     # list dekho
```

**Cron line ke 5 khaane:**

```
┌───────── minute (0-59)
│ ┌─────── hour (0-23)
│ │ ┌───── day of month (1-31)
│ │ │ ┌─── month (1-12)
│ │ │ │ ┌─ day of week (0-6, 0 = Sunday)
│ │ │ │ │
0 21 * * *   /home/riya/scripts/backup.sh >> /home/riya/backups/backup.log 2>&1
```

| Cron | Matlab |
|---|---|
| `0 21 * * *` | Roz raat 9:00 |
| `*/15 * * * *` | Har 15 minute |
| `0 9 * * 1-5` | Mon-Fri subah 9 |
| `0 2 1 * *` | Har mahine ki 1 tareekh, raat 2 baje |

⚠️ Cron ka environment **minimal** hota hai (PATH chhota, `.bashrc` load nahi hota). Isliye cron me **full paths** likho aur output log file me redirect karo, warna script chupke se fail hogi aur pata bhi nahi chalega. (crontab.guru website pe cron expressions test kar sakte ho.)

WSL me cron service by default band ho sakti hai: `sudo service cron start` (verify karein). Production me cron ki jagah aksar **systemd timers**, Kubernetes **CronJobs** ya **Airflow** (Level 4) use hote hain, lekin concept same hai.

### 💻 Code karo

**Pehla script** (`~/playground/hello.sh`):

```bash
#!/usr/bin/env bash
set -euo pipefail

NAME="${1:-Dost}"
COUNT="${2:-3}"

echo "Namaste $NAME! 🙏"
for i in $(seq 1 "$COUNT"); do
  echo "  Streak din $i 🔥"
done
echo "Aaj ki date: $(date +%d-%m-%Y)"
```

```bash
chmod +x hello.sh
./hello.sh Riya 2
./hello.sh
echo "Exit code: $?"
```

**Output (date alag hogi):**
```
Namaste Riya! 🙏
  Streak din 1 🔥
  Streak din 2 🔥
Aaj ki date: 14-12-2026
Namaste Dost! 🙏
  Streak din 1 🔥
  Streak din 2 🔥
  Streak din 3 🔥
Aaj ki date: 14-12-2026
Exit code: 0
```

**Asli kaam ka script: projects ka backup** (`~/scripts/backup.sh`) 🗄️

```bash
#!/usr/bin/env bash
# backup.sh: projects/ folder ka dated backup 🗄️
set -euo pipefail

SOURCE="${1:-$HOME/tech-Roadmap/projects}"
DEST="${2:-$HOME/backups}"
KEEP=7
STAMP=$(date +%Y-%m-%d_%H%M%S)
ARCHIVE="$DEST/projects_$STAMP.tar.gz"

if [ ! -d "$SOURCE" ]; then
  echo "❌ Source folder nahi mila: $SOURCE" >&2
  exit 1
fi

mkdir -p "$DEST"
tar --exclude='.venv' --exclude='__pycache__' --exclude='.env' \
    -czf "$ARCHIVE" -C "$(dirname "$SOURCE")" "$(basename "$SOURCE")"
echo "✅ Backup bana: $ARCHIVE ($(du -h "$ARCHIVE" | cut -f1))"

# Purane backups hatao, sirf latest $KEEP rakho
ls -1t "$DEST"/projects_*.tar.gz | tail -n +$((KEEP + 1)) | xargs -r rm --
echo "🧹 Total backups ab: $(ls -1 "$DEST"/projects_*.tar.gz | wc -l)"
```

```bash
chmod +x ~/scripts/backup.sh
~/scripts/backup.sh
~/scripts/backup.sh /galat/folder
echo "Exit code: $?"
tar -tzf ~/backups/projects_*.tar.gz | head
```

**Output (kuch aisa):**
```
✅ Backup bana: /home/riya/backups/projects_2026-12-14_210000.tar.gz (12K)
🧹 Total backups ab: 1
❌ Source folder nahi mila: /galat/folder
Exit code: 1
projects/
projects/ch01/
projects/ch01/hello.py
...
```

Notice: `.venv`, `__pycache__`, `.env` backup me **nahi** gaye (bhaari aur secret cheezein bahar). `tar -czf` = **c**reate, g**z**ip, **f**ile. `tar -xzf file.tar.gz` = extract.

**Cron me lagao:**

```bash
crontab -e
# ye line jodo (path apna likho):
0 21 * * * /home/riya/scripts/backup.sh >> /home/riya/backups/backup.log 2>&1
```

### 🧪 Khud karo (Mission)

- [ ] `hello.sh` me check jodo: agar `COUNT` number nahi hai to error message (stderr) + `exit 1`. Hint: `[[ "$COUNT" =~ ^[0-9]+$ ]]`
- [ ] `backup.sh` chalao, `tar -tzf` se dekho andar kya hai, ek alag folder me `tar -xzf` se extract karke verify karo
- [ ] Cron me test ke liye `*/2 * * * *` (har 2 minute) lagao, 5 minute baad `backup.log` dekho, phir wapas `0 21 * * *` karo
- [ ] Ek script `count_errors.sh LOGFILE` jo Day 2 ke commands se ERROR count, top error messages, aur top users print kare
- [ ] 🌶️ `backup.sh` me `--dry-run` flag jodo: sirf bataye kya karega, kare kuch nahi

> 💡 **Pro tip:** Script 20-30 lines se bada ho jaaye, ya usme complex logic (JSON parsing, maths) aane lage, to Python me likho. Bash = commands ko jodne ke liye; Python = logic ke liye. Dono ka sahi istemal hi pro move hai. 🐍🐚

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH09 4 "bash scripts cron backup"` 🔥

---

## 🧰 Tools & Technologies

| Tool | Kaam |
|---|---|
| WSL2 | Windows me asli Linux (Ubuntu) |
| bash / zsh | Shell |
| `grep`, `awk`, `cut`, `sort`, `uniq`, `wc` | Text processing aur log analysis |
| `find` | Files dhundhna |
| `ps`, `top`/`htop`, `kill` | Process management |
| `ssh`, `ssh-keygen`, `scp` | Remote login, keys, file copy |
| `tar` | Archive/backup |
| `cron` | Scheduled jobs |
| `tmux` / `screen` | SSH sessions jo disconnect pe bhi chalte rahein |
| `curl` | Terminal se HTTP requests |
| `nvidia-smi` | GPU monitor (GPU machines pe) |

---

## 📝 Complete Revision Notes

> Exam ya interview se pehle sirf ye padho, poora chapter revise ho jayega. 📚

### 1. Basics
- **Linux:** servers/cloud/containers/GPU boxes ka OS. **Shell** (bash/zsh) commands chalata hai; **terminal** window hai.
- Tree `/` se shuru. `~` = home, `.` = current, `..` = parent. Absolute (`/home/riya`) vs relative (`projects/`). **Case-sensitive.**
- Windows: WSL2 (`wsl --install`), Windows drive `/mnt/c`.

### 2. Navigation aur files
- `pwd`, `ls -la`, `cd`, `mkdir -p`, `touch`, `cp -r`, `mv`, `rm -r` (no recycle bin!), `cat`, `less`, `head`, `tail -f`.
- `man cmd`, `cmd --help`, `Tab`, `Ctrl+R`, `Ctrl+C`, `history`.

### 3. Permissions
- `rwx` × (user, group, others). r=4, w=2, x=1.
- `chmod +x`, `chmod 755` (scripts/folders), `644` (files), `600` (keys/secrets). `chown`, `sudo`.
- `777` = security smell.

### 4. Redirects aur pipes
- `>` overwrite, `>>` append, `2>` errors, `2>&1` dono, `<` input, `/dev/null` black hole.
- `|` = output → next input. Unix philosophy: chhote tools jodo.

### 5. Text processing
- `grep` (`-i -n -c -v -r -o -E`), `wc -l`, `sort` (`-n`, `-r`), `uniq -c` (pehle sort!), `cut -d -f`, `awk '{print $N}'`, `find . -name`.
- **Top-N combo:** `... | sort | uniq -c | sort -rn | head`.

### 6. Processes
- PID; `ps aux`, `top/htop`, `kill PID` (SIGTERM), `kill -9` (SIGKILL, last resort), `&`, `jobs`, `fg/bg`, `nohup`, `Ctrl+Z`.
- Resources: `df -h`, `du -sh`, `free -h`, `nvidia-smi`. Port: `lsof -i :8000` / `ss -ltnp`.

### 7. Environment
- `export VAR=val`, `echo $VAR`, `env`, `unset`. Permanent: `~/.bashrc` + `source`.
- `VAR=val cmd` = sirf us command ke liye.
- **PATH:** programs dhundhne ke folders; `which cmd`. venv activate = `.venv/bin` PATH ke shuru me.

### 8. SSH
- `ssh user@host`, `ssh -i key user@host`, `scp`, `~/.ssh/config`.
- `ssh-keygen -t ed25519`: private key (chaabi, `600`, kabhi share nahi), public key (taala, server/GitHub pe).
- Lambe kaam: `tmux`/`screen`.

### 9. Bash scripts
- `#!/usr/bin/env bash`, `set -euo pipefail`, `VAR=value` (no spaces), `"$VAR"` (quotes!), `$(cmd)`, `$1 ${1:-default} $# $?`, `if [ ]; then; fi`, `for x in ...; do; done`, `exit 1`, `>&2`.
- `chmod +x script.sh && ./script.sh`.

### 10. Cron
- `crontab -e/-l`. 5 fields: min hour dom month dow. `0 21 * * *` = roz 9 PM.
- Full paths, output redirect to log, minimal environment.

### 📋 Cheat-sheet

| Kaam | Command |
|---|---|
| Kahan hoon / kya hai | `pwd`, `ls -la` |
| Live log | `tail -f app.log` |
| Error lines | `grep -n ERROR app.log` |
| Kitne errors | `grep -c ERROR app.log` |
| Top users | `grep -o 'user=[a-z]*' app.log \| sort \| uniq -c \| sort -rn` |
| Files dhundho | `find . -name "*.py"` |
| Script executable | `chmod +x run.sh` |
| Process dhundho / maaro | `ps aux \| grep uvicorn` → `kill PID` |
| Port pe kaun | `lsof -i :8000` |
| Disk / RAM | `df -h`, `free -h` |
| Server login | `ssh user@host` |
| SSH key | `ssh-keygen -t ed25519 -C "email"` |
| Backup | `tar -czf backup.tar.gz folder/` |
| Har raat 9 baje | `0 21 * * * /full/path/script.sh >> /full/path/log 2>&1` |

### ⚠️ Common galtiyan
1. Case galat (`Notes` vs `notes`).
2. `rm -rf` galat folder me / bina `pwd` dekhe.
3. `>` se important file overwrite (jab `>>` chahiye tha).
4. `uniq -c` bina pehle `sort` ke (sirf lagataar duplicates ginta hai).
5. `cut -d' '` multiple spaces wale logs pe (awk use karo).
6. Bash me `NAME = "x"` (spaces) → "command not found".
7. Variables bina quotes ke (`$FILE` vs `"$FILE"`).
8. `chmod 777` jugaad; private key `600` na rakhna (SSH refuse karta hai).
9. Cron me relative paths aur bina log ke scripts.
10. `kill -9` pehle hi try karna (graceful `kill` pehle).

### 🔑 Yaad rakhne wali 5 baatein
1. Servers = Linux; terminal AI engineer ka roz ka hathiyaar hai.
2. Pipes se chhote tools jodo: `grep | sort | uniq -c | sort -rn`.
3. Permissions: r4 w2 x1; scripts `+x`, keys `600`.
4. PATH + env vars samjhe to "command not found" aur venv ka raaz samajh aaya.
5. Script me `set -euo pipefail` + quotes; cron me full paths + logs.

---

## 🧠 Quiz Time

**Q1.** `chmod 754 run.sh` ka matlab kya hai?
<details><summary>Answer dekho 👀</summary>

Owner: 7 = rwx (padh, likh, chala). Group: 5 = r-x (padh, chala). Others: 4 = r-- (sirf padh).
</details>

**Q2.** `>` aur `>>` me kya fark hai?
<details><summary>Answer dekho 👀</summary>

`>` file ko overwrite karta hai (purana content mit jaata hai). `>>` file ke aakhri me jodta hai.
</details>

**Q3.** Output kya hoga?
```bash
printf "b\na\nb\nc\nb\na\n" | uniq -c
```
<details><summary>Answer dekho 👀</summary>

Har line apni ginti `1` ke saath (`1 b`, `1 a`, `1 b`, `1 c`, `1 b`, `1 a`), kyunki `uniq` sirf **lagataar** duplicates jodta hai aur yahan koi do same lines saath nahi hain. Sahi ginti ke liye pehle `sort`: `sort | uniq -c` → `2 a`, `3 b`, `1 c`.
</details>

**Q4.** 🐛 Bug dhundho:
```bash
#!/usr/bin/env bash
GREETING = "Hello"
echo $GREETING
```
<details><summary>Answer dekho 👀</summary>

Bash me `=` ke aas-paas space nahi hota. `GREETING = "Hello"` ko bash `GREETING` naam ka command samajhta hai → `GREETING: command not found`. Fix: `GREETING="Hello"` aur `echo "$GREETING"`.
</details>

**Q5.** venv activate karne ke baad `python` dusra kyun chalta hai?
<details><summary>Answer dekho 👀</summary>

Activate script `.venv/bin` (Windows pe `.venv\Scripts`) ko **PATH ke shuru** me jod deta hai. Shell PATH me pehle mila `python` chalata hai, to venv wala mil jaata hai. `which python` se confirm karo.
</details>

**Q6.** SSH private key aur public key me se kaunsi GitHub pe daalte hain? Kaunsi kabhi share nahi karte?
<details><summary>Answer dekho 👀</summary>

Public key (`.pub`, "taala") GitHub/server pe daalte hain. Private key ("chaabi") kabhi share/commit nahi karte, aur uski permission `600` rakhte hain.
</details>

**Q7.** Ye cron line kab chalegi? `30 6 * * 1`
<details><summary>Answer dekho 👀</summary>

Har **Monday** subah **6:30** baje. (Fields: minute=30, hour=6, kisi bhi date, kisi bhi month, day-of-week=1 = Monday.)
</details>

**Q8.** `kill` aur `kill -9` me fark? Pehle kaunsa?
<details><summary>Answer dekho 👀</summary>

`kill` (SIGTERM) program ko politely band hone ko kehta hai, wo cleanup (file save, connection band) kar sakta hai. `kill -9` (SIGKILL) zabardasti turant khatam, koi cleanup nahi. Pehle normal `kill`, na mane to `-9`.
</details>

---

## 👾 Boss Fight: 🗄️ Backup Bot + 🕵️ Log Detective

**Mission:** Do chhote tools banao jo asli DevOps/AI engineer roz use karte hain: (1) tumhare `projects/` ka automatic backup, (2) ek log analysis script jo kisi bhi app log ka "health report" de.

**Folder:** `projects/linux-toolkit/`

**Part A: Backup Bot**
1. Day 4 wala `backup.sh` yahan copy karo aur improve karo:
   - `KEEP` ko env var se configurable banao (`KEEP="${KEEP:-7}"`)
   - `--dry-run` flag
   - Har run ka ek line ka summary `backup.log` me (date, file, size)
2. Cron me roz raat 9 baje lagao (`crontab -l` ka screenshot README me).
3. Restore test: kisi backup ko naye folder me extract karke `diff -r` se original se compare karo.

**Part B: Log Detective** (`log_report.sh`)
1. Input: log file path (`$1`). File nahi mili → stderr pe error + `exit 1`.
2. Report me ye sab:
   - Total lines, aur har level (INFO/WARN/ERROR) ki ginti
   - Top 3 error messages (top-N combo)
   - Top 3 users by requests
   - Har path ki request count
   - Sabse slow 3 latencies
   - Status 5xx ka percentage (`awk` se calculate; ya Python one-liner)
3. Day 2 wala `app.log` use karo, aur ek bada fake log banao (Python se 10,000 random lines generate karo: Ch04 ka `random` module!) aur us pe bhi chalao.

**Report ka example output:**
```
📊 Log Report: app.log
Total lines: 10
Levels:   INFO=5  WARN=2  ERROR=3
Top errors:
      2 msg="LLM timeout"
      1 msg="file too large"
Top users:
      4 user=riya
      3 user=aman
      2 user=kabir
Slowest (ms): 30012 30005 1150
5xx rate: 20.0%
```

**Done ki pehchaan (acceptance criteria):**
- [ ] Dono scripts `chmod +x` hain aur `set -euo pipefail` se shuru hote hain
- [ ] Galat input pe saaf error + non-zero exit code
- [ ] Backup me `.venv`, `__pycache__`, `.env` nahi hain (`tar -tzf` se proof)
- [ ] Cron entry laga hai aur `backup.log` me kam se kam 2 entries hain
- [ ] `log_report.sh` 10,000 line wale log pe 2 second se kam me chalta hai
- [ ] README me: dono tools kya karte hain, kaise chalayein, cron line, aur ek sample report

**🌶️ Bonus:**
- Backup ko `rclone` ya `scp` se kisi doosri machine/cloud storage pe bhi bhejo (docs verify karein)
- `log_report.sh` me `--since "10:00:10"` filter (awk me time compare)
- Wahi report Python me bhi likho aur dono ka time compare karo (`time ./log_report.sh app.log`)

> Project ko `projects/linux-toolkit/` me rakho, README likho, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Ek bade log file me ERROR lines kaise gino aur top errors kaise nikalo? | `grep -c ERROR app.log`; top: `grep ERROR app.log \| grep -o 'msg=...' \| sort \| uniq -c \| sort -rn \| head`. |
| `chmod 755` vs `644`? | 755: owner rwx, baaki r-x (scripts, folders). 644: owner rw, baaki r (normal files). |
| Process aur thread me fark? | Process = alag memory wala chalta program. Thread = process ke andar halka execution unit jo memory share karta hai. |
| Port 8000 "already in use" hai, kya karoge? | `lsof -i :8000` / `ss -ltnp` se PID nikalo, process pehchano, `kill PID` (zaroorat ho to `-9`), ya app doosre port pe chalao. |
| `PATH` kya hai? "command not found" kyun aata hai? | Executables dhundhne ke folders ki list. Command install nahi ya uska folder PATH me nahi. `which`, `echo $PATH` se debug. |
| SSH key-based auth password se better kyun? | Brute-force nahi ho sakta, private key kabhi network pe nahi jaati, automation me password type nahi karna padta; keys revoke karna aasaan. |
| Script me `set -e` kya karta hai? | Koi command fail ho to script turant ruk jaati hai, taaki galat state me aage kaam na ho. `-u` undefined vars, `pipefail` pipes ke liye. |
| Server ki disk full hai, kaise debug karoge? | `df -h` (kaunsa partition), `du -sh /* 2>/dev/null \| sort -h` se bade folders (aksar `/var/log`, docker images, model checkpoints), purane logs rotate/compress, `/tmp` saaf. |

---

## 🌍 Real Duniya me

- **LLM serving:** GPU servers pe SSH karke `nvidia-smi` se GPU memory dekhna, `tail -f` se vLLM/serving logs, `htop` se CPU, `df -h` se disk (model weights 10-100+ GB hote hain!).
- **Incident response:** On-call engineer pehle 5 minute me `grep`/`awk` se logs dekh ke andaza lagata hai, phir dashboards (Level 4: observability). Interviews me "log se root cause nikalo" jaise practical sawal aate hain.
- **Automation:** Nightly jobs (backups, RAG index refresh, report emails) cron/Kubernetes CronJob/Airflow se chalte hain. Level 4 me tum nightly RAG re-index pipeline banaoge.
- **Docker/Kubernetes:** Containers ke andar Linux hi hota hai. `docker exec -it app bash` karke andar same commands chalaoge. Ye chapter Level 4 ki neev hai. 🐳

---

## 📚 Free Resources

- **MIT Missing Semester** (The Shell, Shell Tools and Scripting, Data Wrangling, Command-line Environment): https://missing.csail.mit.edu/
- **The Linux Command Line** by William Shotts (free book): https://linuxcommand.org/tlcl.php
- **OverTheWire: Bandit** (game ki tarah Linux seekho, level by level): https://overthewire.org/wargames/bandit/
- **Microsoft Docs: Install WSL** (learn.microsoft.com pe "Install WSL" search karein)
- **crontab.guru** (cron expressions samjhane wali site): https://crontab.guru/
- **GitHub Docs: "Generating a new SSH key and adding it to the ssh-agent"** (docs.github.com pe search karein)
- **explainshell.com** (koi bhi command paste karo, har hissa samjhayega): https://explainshell.com/

---

## ✅ Chapter Checklist

- [ ] WSL2/terminal setup, Linux folder tree aur paths samjhe
- [ ] Navigation aur file commands bina dekhe chala leta hoon
- [ ] `rwx` aur `chmod` numbers (755/644/600) samjhe
- [ ] Redirects (`>`, `>>`, `2>`, `2>&1`) aur pipes use kiye
- [ ] `grep`, `sort`, `uniq -c`, `awk`, `cut`, `find`, `wc` se log analysis kiya
- [ ] Processes: `ps`, `top`, `kill`, background jobs
- [ ] Env vars, `export`, `.bashrc`, PATH, `which`
- [ ] SSH key banayi aur GitHub pe lagayi
- [ ] Bash script with `set -euo pipefail`, arguments, if/for, exit codes
- [ ] Cron entry lagayi aur log se verify kiya
- [ ] Boss Fight (Backup Bot + Log Detective) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🐧 TERMINAL TAMER  UNLOCKED!  🎉
   +180 XP  ·  Chapter L1-CH09 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH09
git add . && git commit -m "Complete L1-CH09: Linux Command Line" && git push
```

## ⏭️ Agle Chapter me...

Tumhare logs ab text files me hain, aur `grep` se kaam chal raha hai. Lekin Flipkart ke paas crores orders hain, aur sawal hai: "pichle mahine Pune me sabse zyada kaunsa product bika, aur kis category ka revenue gira?" 🤯 `grep` yahan haar jaata hai. Iske liye duniya ki sabse purani aur sabse zyada maangi jaane wali data skill chahiye: **SQL**. Agla chapter pehle se likha hua hai, chalo! 🗄️

👉 [L1-CH10: SQL Basics](ch10-sql-basics.md)

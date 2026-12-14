# 🧰 L1-CH07: Pro Python Setup

> ⏱️ **Time:** 3 din (2 ghante/din) · 🏅 **Badge:** 🧰 Toolsmith · ⭐ **XP:** 3 × 20 + 100 = 160
> 🎯 **Is chapter ke baad tum kar paoge:** Har project ko apne virtual environment, pinned dependencies, `.env` secrets, saaf folder structure, `ruff` linting, logging aur `pytest` tests ke saath professional tareeke se set up karna, aur VS Code debugger se bugs pakadna.
> 📌 **Pehle ye aana chahiye:** [L1-CH04: Functions aur Modules](ch04-functions-aur-modules.md), [L1-CH06: OOP: Classes aur Objects](ch06-oop-classes-objects.md)

---

## 🎬 Kahani: "Bhai, mere laptop pe to chal raha tha!" 😤

Riya ne apna expense tracker GitHub pe daala. Dost Aman ne download kiya aur chalaya:

```
ModuleNotFoundError: No module named 'dotenv'
```

Library install ki, to agla error: version alag tha. Phir pata chala Riya ki **API key code me likhi thi** aur GitHub pe public ho gayi. 😱 Aur jab Aman ne ek chhota sa function badla, kuch aur toot gaya, kisi ko pata hi nahi chala, kyunki **koi test nahi tha**.

Ye kahani har college project me hoti hai. MNC me ye nahi chalta.

Socho ek professional kitchen (hotel ka) vs ghar ka kitchen. Hotel me har chef ka apna station, har masala labelled, recipe likhi hui, aur food inspector check karta hai. Wahi discipline code me:

| Kitchen | Code |
|---|---|
| Har chef ka alag station | **Virtual environment** (har project ka alag) |
| Masalon ki list with quantity | **requirements.txt / pyproject.toml** |
| Tijori me rakhi chaabi | **`.env`** (secrets code se bahar) |
| Saaf almari, har cheez ki jagah | **Project structure** (`src/`, `tests/`) |
| Food inspector | **pytest** (tests) + **ruff** (linter) |
| CCTV recording | **logging** |

Is chapter me hum yahi seekhenge, aur end me tumhara expense tracker ek **asli package** banega. 🧰

---

## 📅 Day 1: venv, pip, requirements, uv, aur `.env` 🔐

### 📖 Samjho

**Problem:** Project A ko `pandas 1.5` chahiye, project B ko `pandas 2.2`. Laptop pe Python ek, to ek project tootega. 💥

**Virtual environment (venv)** = har project ka apna alag, chhota Python ghar. Jo library ek project me install karo, wo sirf usi ke `.venv` folder me jaati hai. Doosre projects ko pata bhi nahi chalta.

```bash
# 1. Project folder me venv banao (naam .venv rakhna convention hai)
python -m venv .venv

# 2. Activate karo (har naye terminal me)
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# Windows cmd:
.venv\Scripts\activate.bat
# Mac/Linux/WSL:
source .venv/bin/activate

# 3. Prompt me (.venv) dikhega. Ab pip yahin install karega
pip install python-dotenv requests

# 4. Kaam khatam
deactivate
```

> ⚠️ PowerShell me "running scripts is disabled" error aaye to ek baar chalao: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (Microsoft docs me "about_Execution_Policies" padh lo).

**Check karo sahi Python chal raha hai:** `python -c "import sys; print(sys.executable)"` → path me `.venv` hona chahiye. VS Code me neeche right corner / `Ctrl+Shift+P` → "Python: Select Interpreter" → `.venv` wala chuno.

**pip ke kaam ke commands:**

| Command | Kaam |
|---|---|
| `pip install requests` | Install |
| `pip install "requests==2.32.3"` | Exact version |
| `pip install -U requests` | Upgrade |
| `pip uninstall requests` | Hatao |
| `pip list` | Kya-kya installed hai |
| `pip show requests` | Version, dependencies |
| `pip freeze > requirements.txt` | Saare installed versions file me likho |
| `pip install -r requirements.txt` | File se sab install karo |

**requirements.txt** = masalon ki list. Dost ko bas `pip install -r requirements.txt` chalana hai, same versions mil jaayenge.

```text
python-dotenv==1.0.1
requests==2.32.3
```

> 💡 Version numbers yahan sirf example hain. Apne `pip freeze` se jo aaye wahi likho.

`==` se **pin** karna = reproducible build. Production me hamesha pin karo; warna kal library ka naya version aaya aur bina code badle app toot gayi.

**uv** = Rust me likha naya, bahut tez Python package/project manager (Astral company ka, jo `ruff` bhi banati hai). Tezi se popular ho raha hai. ⚠️ Commands version ke saath badal sakte hain, official docs ("uv Astral docs" search karein) verify karein.

```bash
uv init my-project        # naya project + pyproject.toml
uv add python-dotenv      # dependency jodo (lock file bhi update)
uv add --dev pytest ruff  # sirf development ke tools
uv run pytest             # venv ke andar command chalao (activate ki zaroorat nahi)
uv sync                   # lock file se exact environment banao
uv pip install -r requirements.txt   # pip jaisa interface bhi hai
```

Beginner ho to pehle `venv + pip` achhe se samjho (har jagah chalta hai), phir uv try karo. Dono ka concept same hai.

**Secrets aur `.env`** 🔐

API keys, database passwords **kabhi code me nahi** likhte. GitHub pe bots har second public repos me keys dhundhte hain; leak hui key minutes me misuse ho sakti hai. 💸

Tareeka:
1. Secrets ek **`.env`** file me: `ANTHROPIC_API_KEY=...`
2. `.env` ko **`.gitignore`** me daalo, taaki Git kabhi use commit na kare.
3. Code `os.getenv("NAME")` se padhe. `python-dotenv` ka `load_dotenv()` `.env` ko environment me load kar deta hai.
4. Ek **`.env.example`** commit karo jisme sirf naam ho, value nahi, taaki dost ko pata chale kya set karna hai.

**.gitignore** (Python projects ke liye minimum):

```text
.venv/
__pycache__/
*.pyc
.env
.pytest_cache/
.ruff_cache/
*.egg-info/
dist/
build/
.DS_Store
```

### 💻 Code karo

`projects/ch07/config_demo.py` (venv activate karke `pip install python-dotenv` pehle):

```python
import os
from pathlib import Path

from dotenv import load_dotenv

# Demo ke liye code se .env bana rahe hain; normally ye file tum haath se banaoge
Path(".env").write_text(
    "APP_ENV=dev\nBUDGET_LIMIT=5000\nDEMO_SECRET_TOKEN=abc123-kabhi-commit-mat-karna\n",
    encoding="utf-8",
)

load_dotenv()                                   # .env → os.environ
app_env = os.getenv("APP_ENV", "prod")          # dusra argument = default
limit = int(os.getenv("BUDGET_LIMIT", "1000"))  # env vars hamesha str hote hain
token = os.getenv("DEMO_SECRET_TOKEN")
missing = os.getenv("NOT_SET_ANYWHERE")

print(app_env, limit, type(limit).__name__)
print("Token mila?", "haan ✅" if token else "nahi ❌")
print("Token (masked):", token[:3] + "*" * (len(token) - 3))
print("Missing var:", missing)
```

**Output:**
```
dev 5000 int
Token mila? haan ✅
Token (masked): abc**************************
Missing var: None
```

Dekha? Secret print bhi kiya to **mask** karke. Logs me kabhi poori key nahi jaani chahiye. 🙈

### 🐛 Bug dhundho

```bash
git add .
git commit -m "add config"
# baad me yaad aaya: .env bhi commit ho gayi! Ab .gitignore me .env jod diya
git add .gitignore && git commit -m "ignore env"
```

Kya ab key safe hai? **Nahi!** `.gitignore` sirf **aage** ke liye hai. Purane commit me key abhi bhi history me hai. Sahi ilaaj: (1) **turant key rotate/revoke karo** (provider ke dashboard se nayi banao, purani band), (2) `git rm --cached .env` se tracking hatao, (3) history saaf karna alag topic hai (Ch08 me). Rotate karna sabse pehla aur sabse zaroori step hai. 🔑

### 🧪 Khud karo (Mission)

- [ ] `projects/expense-tracker/` me `.venv` banao, activate karo, `sys.executable` print karke confirm karo
- [ ] `python-dotenv` install karo, `pip freeze > requirements.txt` chalao, file kholo
- [ ] `.env` me `BUDGET_LIMIT=5000` aur `DATA_FILE=expenses.json` rakho; tracker inhe `os.getenv` se padhe (default ke saath)
- [ ] `.gitignore` aur `.env.example` banao. `git status` chala ke confirm karo ki `.env` aur `.venv/` list me **nahi** dikh rahe
- [ ] 🌶️ venv delete karo (`.venv` folder hatao), naya banao, aur sirf `pip install -r requirements.txt` se sab wapas laao. Yahi tumhare dost ka experience hoga

> 💡 **Pro tip:** `.venv` folder kabhi Git me commit mat karo (bhaari hota hai aur OS-specific). Sirf `requirements.txt`/`pyproject.toml` commit karo; environment koi bhi dobara bana lega.

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH07 1 "venv pip requirements dotenv gitignore"` 🔥

---

## 📅 Day 2: Project structure, type hints, ruff aur logging 🗂️

### 📖 Samjho

**Professional project structure** ("src layout"):

```
expense-tracker/
├── .venv/                  ← git me NAHI
├── .env                    ← git me NAHI (secrets)
├── .env.example            ← git me haan (sirf naam)
├── .gitignore
├── pyproject.toml          ← project ka "aadhaar card": naam, version, dependencies, tool settings
├── requirements.txt        ← (optional) pinned versions
├── README.md
├── src/
│   └── expense_tracker/    ← asli package (folder naam me underscore, hyphen nahi)
│       ├── __init__.py
│       ├── models.py       ← Expense dataclass
│       ├── tracker.py      ← ExpenseTracker class
│       └── cli.py          ← argparse, main()
└── tests/
    ├── test_models.py
    └── test_tracker.py
```

**Kyun `src/`?** Taaki tests galti se "folder wala" code import na karein, balki **installed package** test ho, jaisa user ke paas chalega. Bade open-source projects yahi karte hain.

**pyproject.toml** = modern Python project ki ek config file. Ek hi jagah: project info, dependencies, aur tools (pytest, ruff) ki settings.

```toml
[project]
name = "expense-tracker"
version = "0.1.0"
description = "CLI expense tracker 💸"
requires-python = ">=3.11"
dependencies = ["python-dotenv>=1.0"]

[project.optional-dependencies]
dev = ["pytest", "ruff"]

[project.scripts]
expense = "expense_tracker.cli:main"    # install ke baad terminal me `expense` command!

[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.ruff]
line-length = 100

[tool.ruff.lint]
select = ["E", "F", "I", "B"]           # E/F: errors, I: import sorting, B: common bugs
```

Phir **editable install**: `pip install -e ".[dev]"`. Matlab package install bhi ho gaya, aur tum `src/` me code badlo to turant asar (reinstall ki zaroorat nahi). Ab kahin se bhi `from expense_tracker.models import Expense` chalega, aur terminal me `expense add 100 food` command bhi! 🎉

**Type hints recap** (Ch04 me dekhe the): code ko self-documenting banate hain aur editor ko bugs pakadne me madad karte hain.

```python
def summary(expenses: list[Expense], month: str | None = None) -> dict[str, float]:
    ...
```

- `list[str]`, `dict[str, float]`, `tuple[int, int]`, `X | None` (optional).
- Python runtime pe check **nahi** karta. Check karne ke liye `mypy` (`pip install mypy`, phir `mypy src`) ya VS Code ka Pylance.

**ruff** = super-fast **linter** (galtiyan aur bad practices dhundhta hai) + **formatter** (code ko ek consistent style me likhta hai). Ye purane `flake8 + isort + black` ka kaam ek tool me karta hai.

| Command | Kaam |
|---|---|
| `ruff check .` | Problems dikhao |
| `ruff check . --fix` | Jo safe ho, khud theek karo |
| `ruff format .` | Code formatting (spaces, quotes, line breaks) |

⚠️ Ruff ke **default rules version ke saath badalte hain**. Isliye `pyproject.toml` me `select` explicitly likho, taaki team me sab ka result same aaye.

**logging** = `print()` ka professional bhai. 📹

| | `print()` | `logging` |
|---|---|---|
| Level (kitna important) | ❌ | ✅ DEBUG < INFO < WARNING < ERROR < CRITICAL |
| Band/chalu karna | Code se hatao | Level badlo, code nahi |
| Time, module naam | Khud likho | Format me automatic |
| File/monitoring system me bhejna | Mushkil | Handlers se aasaan |

Rule: **library/app code me `print` nahi, `logging`**. `print` sirf CLI ke user-facing output ke liye.

```python
log = logging.getLogger(__name__)   # har module ka apna logger
```

`basicConfig` app ke **entry point** (jaise `main()`) me **ek baar** karo, har module me nahi.

### 💻 Code karo

**Ruff ko kaam karte dekho.** Ye "messy" file `projects/ch07/messy.py` me save karo:

```python
import os, sys
import json

def total(items):
    unused = 42
    return sum(items)

print(total([1,2,3]))
if total([1]) == None:
    print("never")
```

```bash
pip install ruff
ruff check messy.py --select E,F,I --output-format concise
```

**Output (kuch aisa, ruff version ke hisaab se thoda alag ho sakta hai):**
```
messy.py:1:1: E401 [*] Multiple imports on one line
messy.py:1:1: I001 [*] Import block is un-sorted or un-formatted
messy.py:1:8: F401 [*] `os` imported but unused
messy.py:1:12: F401 [*] `sys` imported but unused
messy.py:2:8: F401 [*] `json` imported but unused
messy.py:5:5: F841 Local variable `unused` is assigned to but never used
messy.py:9:18: E711 Comparison to `None` should be `cond is None`
Found 7 errors.
```

Ab `ruff check messy.py --select E,F,I --fix` aur `ruff format messy.py` chalao. Unused imports gayab, `[1,2,3]` → `[1, 2, 3]`, functions ke beech 2 blank lines. Bacha hua `unused` aur `== None` tumhe khud theek karna hai (`is None`), kyunki ruff "unsafe" fixes bina poochhe nahi karta. 👍

**Logging** (`projects/ch07/logging_demo.py`):

```python
import logging
import sys

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)-8s %(name)s: %(message)s",
    stream=sys.stdout,        # demo ke liye stdout; default stderr hota hai
)
log = logging.getLogger("expense")


def add_expense(amount: float, category: str) -> None:
    log.debug("add_expense called: %s %s", amount, category)   # INFO level pe chhup jayega
    if amount > 10_000:
        log.warning("Bada kharcha! ₹%s (%s)", amount, category)
    log.info("Expense add hua: ₹%s %s", amount, category)


add_expense(250, "food")
add_expense(15_000, "shopping")
try:
    int("abc")
except ValueError:
    log.error("Amount parse nahi hua, input skip kiya")

logging.getLogger().setLevel(logging.DEBUG)   # ab DEBUG bhi dikhega
add_expense(99, "fun")
```

**Output:**
```
INFO     expense: Expense add hua: ₹250 food
WARNING  expense: Bada kharcha! ₹15000 (shopping)
INFO     expense: Expense add hua: ₹15000 shopping
ERROR    expense: Amount parse nahi hua, input skip kiya
DEBUG    expense: add_expense called: 99 fun
INFO     expense: Expense add hua: ₹99 fun
```

Notice: `log.info("... %s", amount)` me f-string nahi, `%s` + arguments. Isse message sirf tab banta hai jab wo level actually print hona ho (performance), aur monitoring tools same message ko group kar paate hain. Real app me format me time bhi daalo: `"%(asctime)s %(levelname)s %(name)s: %(message)s"`. Aur `except` block ke andar `log.exception("...")` likhoge to poora traceback bhi log ho jaata hai.

### 🧪 Khud karo (Mission)

- [ ] Expense tracker ko `src/expense_tracker/` layout me shift karo (`models.py`, `tracker.py`, `cli.py`, `__init__.py`)
- [ ] Upar wala `pyproject.toml` banao (apne hisaab se), `pip install -e ".[dev]"` chalao, phir kisi bhi folder se `python -c "import expense_tracker; print('ok')"`
- [ ] `ruff check . --fix` aur `ruff format .` poore project pe chalao. Kitne issues mile?
- [ ] Tracker me `print` ki jagah `logging` lagao (sirf internal messages; user ko dikhne wala table `print` hi rahe). `--verbose` flag pe level DEBUG ho
- [ ] 🌶️ Saare functions pe type hints lagao, `pip install mypy` karke `mypy src` chalao aur jo errors aaye theek karo

> 💡 **Pro tip:** VS Code me "Ruff" extension install karke "Format on Save" on kar do. Save dabate hi code saaf. Teams me isse "style" pe bahas khatam ho jaati hai. 🤝

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH07 2 "src layout pyproject ruff logging"` 🔥

---

## 📅 Day 3: pytest aur VS Code Debugger 🧪🐞

### 📖 Samjho

**Test** = ek chhota program jo check karta hai ki tumhara code sahi answer deta hai. Board exam se pehle mock test jaisa. 📝

Bina tests ke: function badla → haath se 10 cheezein chala ke dekho → koi bhool gaye → bug production me. 😬
Tests ke saath: `pytest` dabao → 2 second me 50 checks → laal ya hara. ✅

**pytest ke rules:**
- Test files ka naam `test_*.py`, functions ka naam `test_*`.
- Check karne ke liye plain `assert`: `assert add(2, 3) == 5`.
- Error aana chahiye? `with pytest.raises(ValueError):`
- Ek test, kai inputs? `@pytest.mark.parametrize`
- **Fixture** = test ke liye taiyaar saamaan (jaise khaali tracker, temp file). `tmp_path` built-in fixture ek temporary folder deta hai, taaki tests tumhari asli `expenses.json` ko na chhedein.

**AAA pattern** (har test aisa likho):
1. **Arrange:** saamaan taiyaar karo
2. **Act:** function chalao
3. **Assert:** result check karo

**Kya test karein?** Normal case, edge cases (0, khaali list, 100%), aur galat input (error aana chahiye). Ye teeno.

**VS Code Debugger** = code ko **slow motion** me chalana. 🎥
- **Breakpoint:** line number ke left me click (laal dot) ya `F9`. Program wahan ruk jayega.
- `F5`: debugging shuru / continue
- `F10`: **Step Over** (agli line)
- `F11`: **Step Into** (function ke andar jao)
- `Shift+F11`: Step Out
- Left panel me **Variables** dekho, **Watch** me expression daalo, neeche **Debug Console** me kuch bhi Python chalao.

`print()` debugging se 10x tez, kyunki har variable ki value bina code badle dikh jaati hai. Code me `breakpoint()` likhne se terminal wala debugger (`pdb`) bhi khulta hai.

CLI arguments ke saath debug karna ho to `.vscode/launch.json` (⚠️ exact fields Python Debugger extension ke version ke hisaab se verify karein):

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Expense: add",
      "type": "debugpy",
      "request": "launch",
      "module": "expense_tracker.cli",
      "args": ["add", "250", "food", "--note", "debug test"],
      "console": "integratedTerminal"
    }
  ]
}
```

### 💻 Code karo

Chhota practice package: `projects/ch07/shop/` me ye structure banao:

```
shop/
├── pyproject.toml
├── src/shop/__init__.py      (khaali)
├── src/shop/pricing.py
└── tests/test_pricing.py
```

`src/shop/pricing.py`:

```python
"""Pricing helpers for Desi Mart 🛒."""


def apply_discount(price: float, percent: float) -> float:
    """Discount ke baad price (2 decimal tak)."""
    if not 0 <= percent <= 100:
        raise ValueError("percent 0-100 hona chahiye")
    return round(price * (1 - percent / 100), 2)


def add_gst(amount: float, rate: float = 0.18) -> float:
    """GST jod ke final amount."""
    return round(amount * (1 + rate), 2)
```

`tests/test_pricing.py`:

```python
import pytest

from shop.pricing import add_gst, apply_discount


def test_discount_basic():
    assert apply_discount(1000, 10) == 900


def test_gst_default_rate():
    assert add_gst(100) == 118


@pytest.mark.parametrize(
    "price, percent, expected",
    [(500, 0, 500), (500, 50, 250), (999, 100, 0), (199.99, 15, 169.99)],
)
def test_discount_many(price, percent, expected):
    assert apply_discount(price, percent) == expected


def test_discount_invalid_percent():
    with pytest.raises(ValueError, match="0-100"):
        apply_discount(100, 120)
```

`pyproject.toml` (sirf test ke liye minimum; `pythonpath` se pytest `src/` dekh lega, bina install kiye):

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
```

```bash
pip install pytest
pytest -v
```

**Output (time alag hoga):**
```
collected 7 items

tests/test_pricing.py::test_discount_basic PASSED                        [ 14%]
tests/test_pricing.py::test_gst_default_rate PASSED                      [ 28%]
tests/test_pricing.py::test_discount_many[500-0-500] PASSED              [ 42%]
tests/test_pricing.py::test_discount_many[500-50-250] PASSED             [ 57%]
tests/test_pricing.py::test_discount_many[999-100-0] PASSED              [ 71%]
tests/test_pricing.py::test_discount_many[199.99-15-169.99] PASSED       [ 85%]
tests/test_pricing.py::test_discount_invalid_percent PASSED              [100%]

============================== 7 passed in 0.26s ==============================
```

4 functions likhe, 7 tests chale (parametrize ne 1 function ko 4 tests bana diya). 🎉

**Ab jaan boojh ke test todo:** `== 118` ko `== 120` karo aur `pytest -q` chalao:

**Output (kuch aisa):**
```
.F.....                                                                  [100%]
================================== FAILURES ===================================
____________________________ test_gst_default_rate ____________________________

    def test_gst_default_rate():
>       assert add_gst(100) == 120
E       assert 118.0 == 120
E        +  where 118.0 = add_gst(100)

tests/test_pricing.py:11: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_pricing.py::test_gst_default_rate - assert 118.0 == 120
1 failed, 6 passed in 0.48s
```

pytest ne exact bataya: kaunsa test, kaunsi line, function ne kya diya (`118.0`) aur kya ummeed thi (`120`). Yahi plain `assert` ka jaadu hai. 🔍

**Fixture + tmp_path** (expense tracker ke liye pattern; Boss Fight me kaam aayega):

```python
import pytest

from expense_tracker.tracker import ExpenseTracker


@pytest.fixture
def tracker(tmp_path):                         # har test ko naya, khaali tracker
    return ExpenseTracker(tmp_path / "expenses.json")


def test_add_and_total(tracker):
    tracker.add(100, "food")                   # Act
    tracker.add(50, "travel")
    assert len(tracker) == 2                   # Assert
    assert tracker.total() == 150


def test_data_survives_reload(tracker):
    tracker.add(75, "fun", note="movie 🎬")
    reloaded = ExpenseTracker(tracker.path)    # naya object, same file
    assert [e.note for e in reloaded] == ["movie 🎬"]
```

### 🧪 Khud karo (Mission)

- [ ] Upar wala `shop` package banao, `pytest -v` chalao: 7 passed
- [ ] `add_gst` ke liye parametrize test likho jisme `rate=0.05` aur `rate=0` bhi ho
- [ ] `apply_discount` me ek bug daalo (`percent / 10`), dekho kitne tests laal hote hain, phir theek karo
- [ ] VS Code me `test_discount_many` pe breakpoint lagao, Testing panel (beaker icon 🧪) se "Debug Test" chalao, aur Variables panel me `price`, `percent` dekho
- [ ] 🌶️ `pip install pytest-cov` karke `pytest --cov=shop` chalao. Coverage % dekho aur 100% tak le jaao

> 💡 **Pro tip:** Bug mile to **pehle ek failing test likho** jo bug dikhaye, phir code theek karo. Test hara ho gaya = bug pakka gaya, aur wapas kabhi chupke se nahi aayega (isse "regression test" kehte hain). Level 3-4 me tum yahi idea LLM prompts pe lagaoge: "eval tests". 🤖

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH07 3 "pytest fixtures parametrize debugger"` 🔥

---

## 🧰 Tools & Technologies

| Tool | Kaam | Install / Command |
|---|---|---|
| `venv` | Project ka alag Python environment | `python -m venv .venv` (built-in) |
| `pip` | Packages install | `pip install -r requirements.txt` |
| `uv` | Tez package + project manager (verify docs) | `uv add`, `uv run`, `uv sync` |
| `python-dotenv` | `.env` se environment variables | `pip install python-dotenv` |
| `pyproject.toml` | Project metadata + tool config | file |
| `ruff` | Linter + formatter | `ruff check . --fix`, `ruff format .` |
| `mypy` | Static type checker | `mypy src` |
| `pytest` | Testing | `pytest -v` |
| `pytest-cov` | Test coverage | `pytest --cov=pkg` |
| `logging` | Levels wali logging (built-in) | `logging.getLogger(__name__)` |
| VS Code Debugger | Breakpoints, step through | `F9`, `F5`, `F10`, `F11` |

---

## 📝 Complete Revision Notes

> Exam ya interview se pehle sirf ye padho, poora chapter revise ho jayega. 📚

### 1. Virtual environment
- **Kyun:** har project ki dependencies alag; version clash nahi.
- `python -m venv .venv` → activate (`.venv\Scripts\Activate.ps1` Windows, `source .venv/bin/activate` Mac/Linux) → `deactivate`.
- Check: `sys.executable` me `.venv` ho. VS Code me interpreter `.venv` wala.
- `.venv` kabhi commit nahi.

### 2. Dependencies
- `pip install X`, `pip install "X==1.2.3"`, `pip freeze > requirements.txt`, `pip install -r requirements.txt`.
- **Pin versions** (`==`) for reproducible builds.
- **pyproject.toml:** `[project]` (name, version, dependencies), `[project.scripts]` (CLI command), `[tool.*]` (pytest, ruff settings).
- `pip install -e ".[dev]"` = editable install + dev extras.
- **uv:** tez alternative (`uv add`, `uv run`, `uv sync`, lock file).

### 3. Secrets
- Code me kabhi nahi. `.env` me rakho, `.gitignore` me daalo, `.env.example` commit karo.
- `load_dotenv()` → `os.getenv("KEY", default)`. Env values hamesha `str`.
- Key leak hui → **pehle rotate/revoke**, phir history saaf.
- Logs me secrets mask karo.

### 4. Project structure
- `src/<package>/` (underscore naam, `__init__.py`), `tests/`, `pyproject.toml`, `README.md`, `.gitignore`.
- CLI (argparse) alag file; business logic alag (models/tracker).

### 5. Type hints aur ruff
- `list[str]`, `dict[str, float]`, `X | None`. Runtime check nahi; `mypy`/Pylance check karte hain.
- `ruff check . --fix` (lint), `ruff format .` (format). Rules `pyproject` me explicitly `select` karo.

### 6. logging
- Levels: DEBUG < INFO < WARNING < ERROR < CRITICAL.
- `log = logging.getLogger(__name__)`; `basicConfig` sirf entry point me ek baar.
- `log.info("x=%s", x)` (lazy formatting). `log.exception()` except block me traceback ke saath.
- App internals → logging; user output → print.

### 7. pytest
- Files `test_*.py`, functions `test_*`, plain `assert`.
- `pytest.raises(Err, match="...")`, `@pytest.mark.parametrize`, `@pytest.fixture`, built-in `tmp_path`.
- AAA: Arrange, Act, Assert. Normal + edge + invalid cases.
- `pytest -v` (verbose), `-q` (quiet), `-k name` (filter), `-x` (pehle fail pe ruko).

### 8. Debugger
- Breakpoint `F9`, start `F5`, step over `F10`, step into `F11`, step out `Shift+F11`.
- Variables/Watch/Debug Console. `breakpoint()` → pdb.

### 📋 Cheat-sheet

| Kaam | Command |
|---|---|
| venv banao | `python -m venv .venv` |
| Activate (PowerShell) | `.venv\Scripts\Activate.ps1` |
| Activate (Linux/Mac) | `source .venv/bin/activate` |
| Versions save | `pip freeze > requirements.txt` |
| Sab install | `pip install -r requirements.txt` |
| Package editable install | `pip install -e ".[dev]"` |
| Lint + autofix | `ruff check . --fix` |
| Format | `ruff format .` |
| Tests | `pytest -v` |
| Ek test | `pytest -k discount` |
| Coverage | `pytest --cov=pkg` |
| Env var padho | `os.getenv("NAME", "default")` |

### ⚠️ Common galtiyan
1. venv activate kiye bina `pip install` → library global Python me chali gayi.
2. VS Code me galat interpreter select → "module not found" jabki install kiya tha.
3. `.env` ya `.venv` commit kar dena.
4. Key leak ke baad sirf `.gitignore` update karna, rotate nahi karna.
5. `os.getenv("LIMIT")` ko number samajhna (ye `str` hai, ya `None`).
6. Har module me `logging.basicConfig` likhna.
7. Tests jo asli `expenses.json` ko chhedein (hamesha `tmp_path`).
8. Package folder ka naam `expense-tracker` (hyphen) → import nahi hoga; `expense_tracker` rakho.

### 🔑 Yaad rakhne wali 5 baatein
1. Har project = apna `.venv` + pinned dependencies.
2. Secrets `.env` me, `.env` `.gitignore` me; leak = turant rotate.
3. `src/` layout + `pyproject.toml` = professional project.
4. Internals ke liye `logging`, `print` nahi.
5. Tests (`pytest`) + linter (`ruff`) = har change pe bharosa.

---

## 🧠 Quiz Time

**Q1.** Virtual environment kyun banate hain? Ek line me.
<details><summary>Answer dekho 👀</summary>

Taaki har project ki libraries aur versions alag rahein aur ek project ka upgrade doosre ko na tode.
</details>

**Q2.** `.gitignore` me `.env` daal diya, lekin `.env` pehle hi commit ho chuki thi. Kya ab safe hai? Pehla step kya hai?
<details><summary>Answer dekho 👀</summary>

Safe nahi. `.gitignore` sirf untracked files pe kaam karta hai, history me key abhi bhi hai. Pehla step: **key turant rotate/revoke karo**. Phir `git rm --cached .env` aur zaroorat ho to history saaf karo.
</details>

**Q3.** Output kya hoga (maan lo `.env` me `LIMIT=500` hai aur `load_dotenv()` ho chuka hai)?
```python
import os
print(os.getenv("LIMIT") + 100)
```
<details><summary>Answer dekho 👀</summary>

`TypeError: can only concatenate str (not "int") to str`. Env vars hamesha string hote hain. Fix: `int(os.getenv("LIMIT", "0")) + 100`.
</details>

**Q4.** Logging level `WARNING` set hai. Inme se kaunse messages dikhenge? `log.debug`, `log.info`, `log.warning`, `log.error`
<details><summary>Answer dekho 👀</summary>

Sirf `warning` aur `error`. Set level aur usse upar wale levels hi dikhte hain (DEBUG < INFO < WARNING < ERROR < CRITICAL).
</details>

**Q5.** Ye test kyun "pass" ho jaata hai jabki function galat hai?
```python
def test_discount():
    apply_discount(1000, 10) == 900
```
<details><summary>Answer dekho 👀</summary>

`assert` likhna bhool gaye! Comparison ka result kahin use nahi hua, to test hamesha pass. Fix: `assert apply_discount(1000, 10) == 900`.
</details>

**Q6.** `ruff check` aur `ruff format` me kya fark hai?
<details><summary>Answer dekho 👀</summary>

`check` = linter: bugs/bad practices dhundhta hai (unused import, `== None`). `format` = formatter: sirf style (spacing, quotes, line breaks) theek karta hai, logic nahi chhedta.
</details>

**Q7.** Test me asli `expenses.json` ki jagah `tmp_path` kyun use karte hain?
<details><summary>Answer dekho 👀</summary>

Taaki tests tumhara asli data na mitaayein/badlein, har test fresh state se chale (isolation), aur tests kisi bhi machine pe same result dein.
</details>

---

## 👾 Boss Fight: 📦 Expense Tracker 3.0: asli package

**Mission:** Ch06 ke OOP tracker ko ek installable, tested, linted package banao jise koi bhi dost 3 commands me chala sake.

**Folder:** `projects/expense-tracker/`

**Steps:**
1. **Structure:** Day 2 wala `src/expense_tracker/` layout. `cli.py` me `main()` function.
2. **pyproject.toml:** name, version `0.3.0`, `requires-python = ">=3.11"`, dependencies, `[project.scripts] expense = "expense_tracker.cli:main"`, dev extras (`pytest`, `ruff`), ruff + pytest config.
3. **Config:** `DATA_FILE` aur `BUDGET_LIMIT` `.env` se (`python-dotenv`), defaults ke saath. `.env.example` commit karo.
4. **Logging:** internal messages logging se; `--verbose` flag → DEBUG.
5. **Tests** (`tests/`), kam se kam **10 tests**:
   - `Expense` validation: negative amount, galat category, galat date → error (parametrize!)
   - `ExpenseTracker`: add, delete (mila / nahi mila), filter by category, filter by month, summary, total
   - Save → reload → same data (tmp_path)
   - Kharab JSON file → khaali tracker, crash nahi
6. **Quality:** `ruff check .` aur `ruff format --check .` dono saaf.
7. **README.md:** kya hai, install (`python -m venv .venv`, activate, `pip install -e ".[dev]"`), usage examples, `pytest` kaise chalayein, project structure tree.

**Done ki pehchaan (acceptance criteria):**
- [ ] Naya venv + `pip install -e ".[dev]"` ke baad terminal me `expense --help` chalta hai
- [ ] `pytest -v` → kam se kam 10 tests, sab green ✅
- [ ] `ruff check .` → "All checks passed!"
- [ ] Repo me `.env`, `.venv/`, `__pycache__/` **nahi** hain (`git status` se check)
- [ ] Code me kahin bhi hardcoded path ya secret nahi
- [ ] Kisi dost (ya naye folder me khud) ne README padh ke bina tumse pooche chala liya 🎯

**🌶️ Bonus:**
- `pytest --cov=expense_tracker` → 85%+ coverage
- `pre-commit` tool install karke commit se pehle ruff + pytest automatic chalao (`pre-commit` docs search karein)
- `uv` se same project manage karke dekho (`uv sync`, `uv run pytest`) aur README me dono tareeke likho

> Project ko `projects/expense-tracker/` me rakho, README likho, commit + push karo.

> 🌟 **Signature Project unlock:** Ye Expense Tracker **💸 Paisa Buddy (#8) ka v0** hai! Aage ye UPI SMS samjhega, bill ki photo padhega aur voice se jawab dega. Poora safar: [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Virtual environment kya hai aur kyun? | Project-specific isolated Python + packages. Dependency conflicts rokta hai, reproducible setup deta hai. |
| `requirements.txt` vs `pyproject.toml`? | requirements.txt = install karne ke liye pinned list. pyproject.toml = project ka standard config (metadata, dependencies, build system, tool settings). Libraries pyproject use karti hain; apps aksar dono/lock file. |
| Version pinning kyun? | Same code + same versions = same behaviour har jagah. Bina pin ke naya release chupke se app tod sakta hai. |
| Secrets kaise manage karte ho? | Code/Git me kabhi nahi. Local: `.env` + gitignore. Production: cloud secret manager (AWS Secrets Manager, Azure Key Vault, GCP Secret Manager) ya Kubernetes Secrets. Leak = rotate. |
| `print` vs `logging`? | Logging me levels, format, handlers (file/monitoring), aur config se on/off. Production code me logging. |
| Unit test kya hai? Achhe test ki pehchaan? | Ek chhote unit (function/class) ka isolated check. Achha test: fast, independent, deterministic, ek cheez check kare, naam se samajh aaye. |
| pytest fixture kya hai? | Reusable setup jo test function ko argument ke roop me milta hai (jaise temp tracker, DB connection). Setup/teardown handle karta hai. |
| Linter aur formatter me fark? | Linter bugs aur bad patterns pakadta hai; formatter sirf style consistent karta hai. |

---

## 🌍 Real Duniya me

- **Har MNC repo:** `pyproject.toml` + lock file + `ruff` + `pytest` + pre-commit hooks + CI (GitHub Actions) jo har PR pe lint aur tests chalata hai. PR tabhi merge hota hai jab sab green ho. Level 4 me tum yahi CI banaoge, saath me **LLM eval gate**.
- **Secrets:** Local pe `.env`, production me secret managers. GitHub ka secret scanning leaked keys pakadta hai, aur AI providers leaked keys ko disable bhi kar dete hain. Interview me "API key leak ho gayi to kya karoge?" common sawal hai.
- **LLM apps me logging:** Har LLM call ka model, latency, tokens, cost aur error log hota hai (PII/secrets mask karke). Level 4 ka "Observability" chapter isi pe hai.
- **Tests + LLM:** LLM ka output har baar thoda alag hota hai, to unit tests me asli API nahi, **fake provider** (Ch06 ka `EchoProvider` jaisa) use karte hain. Asli model ki quality alag "eval" tests se check hoti hai.

---

## 📚 Free Resources

- **Python Packaging User Guide** (venv, pyproject, packaging): https://packaging.python.org/
- **venv docs:** https://docs.python.org/3/library/venv.html
- **pytest docs (Getting Started):** https://docs.pytest.org/
- **Ruff docs:** https://docs.astral.sh/ruff/
- **uv docs:** https://docs.astral.sh/uv/ (tez badalta hai, latest padho)
- **Logging HOWTO (official):** https://docs.python.org/3/howto/logging.html
- **VS Code: Python debugging** (code.visualstudio.com pe "Python debugging in VS Code" search karein)
- **MIT Missing Semester:** "Debugging and Profiling" lecture: https://missing.csail.mit.edu/
- **CS50P Lecture 5: Unit Tests:** https://cs50.harvard.edu/python/

---

## ✅ Chapter Checklist

- [ ] venv bana, activate, deactivate kar sakta hoon (apne OS pe)
- [ ] `pip freeze` / `pip install -r` aur version pinning samjha
- [ ] uv kya hai aur pip se kaise alag hai, pata hai
- [ ] `.env` + `python-dotenv` + `.gitignore` + `.env.example` set kiya
- [ ] Key leak pe pehla step "rotate" yaad hai
- [ ] `src/` layout aur `pyproject.toml` samjha, `pip install -e .` chalaya
- [ ] `ruff check --fix` aur `ruff format` chalaye
- [ ] `logging` levels aur `getLogger(__name__)` use kiya
- [ ] pytest: assert, raises, parametrize, fixture, tmp_path
- [ ] VS Code debugger me breakpoint + step over/into kiya
- [ ] Boss Fight (Expense Tracker 3.0) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🧰 TOOLSMITH  UNLOCKED!  🎉
   +160 XP  ·  Chapter L1-CH07 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH07
git add . && git commit -m "Complete L1-CH07: Pro Python Setup" && git push
```

## ⏭️ Agle Chapter me...

Tum roz `git add . && git commit && git push` chala rahe ho, lekin ye jaadu andar kaise hota hai? 🤔 Kya ho agar tum aur tumhara dost ek hi file ki ek hi line badal do? (Spoiler: **merge conflict** 💥.) Galat commit ho gaya to time-travel kaise karein? Team me kaam karne ka asli tareeka (branches, Pull Requests, code review) kya hai? Agle chapter me **Git aur GitHub** ka poora game, aur tum jaan boojh ke conflict banake usse theek karoge! 🌿

👉 [L1-CH08: Git aur GitHub](ch08-git-aur-github.md)

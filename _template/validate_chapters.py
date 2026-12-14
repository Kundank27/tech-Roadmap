"""Validate roadmap chapters: existence, Day counts, header XP, links, details/code fences."""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
FOLDERS = {"L0": "00-start-here", "L1": "01-level-1-foundation", "L2": "02-level-2-ml-early-genai",
           "L3": "03-level-3-genai-engineering", "L4": "04-level-4-production-llmops", "C": "05-career"}

rows = list(csv.DictReader(open(ROOT / "tracker/badges.csv", encoding="utf-8")))
# chapter id -> file from level README link order
files = {}
for prefix, folder in FOLDERS.items():
    readme = (ROOT / folder / "README.md").read_text(encoding="utf-8")
    for cid, f in re.findall(r"\[([A-Z0-9]+-CH\d+):[^\]]*\]\(([^)]+\.md)\)", readme):
        files[cid] = ROOT / folder / f

problems, total_lines = [], 0
for r in rows:
    cid = r["chapter_id"]
    path = files.get(cid)
    if not path or not path.exists():
        problems.append(f"{cid}: MISSING {path}")
        continue
    text = path.read_text(encoding="utf-8")
    lines = text.count("\n") + 1
    total_lines += lines
    issues = []
    days = len(re.findall(r"^## 📅 Day \d+", text, flags=re.M))
    if days != int(r["days"]):
        issues.append(f"days {days} != {r['days']}")
    xp = int(r["days"]) * 20 + int(r["xp"])
    if str(xp) not in text.split("\n## ")[0] and str(xp) not in text[:1500]:
        issues.append(f"header XP {xp} not found")
    if r["badge"].split(" ", 1)[1] not in text:
        issues.append("badge name missing")
    if text.count("<details>") != text.count("</details>"):
        issues.append("unbalanced <details>")
    fences = len(re.findall(r"^\s*```", text, flags=re.M))
    if fences % 2:
        issues.append(f"odd code fences ({fences})")
    for target in re.findall(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)", text):
        t = target.split("#")[0]
        if t and not (path.parent / t).resolve().exists():
            if not t.startswith("projects/") and "<" not in t:
                issues.append(f"broken link {target}")
    if "## 📝 Complete Revision Notes" not in text:
        issues.append("no revision notes")
    elif text.index("## 📝 Complete Revision Notes") > text.find("## 🧠 Quiz Time") > 0:
        issues.append("revision notes after quiz")
    if f"progress.py done {cid}" not in text:
        issues.append("no done command")
    status = "OK " if not issues else "BAD"
    print(f"{status} {cid:8} {lines:5} lines  {path.name}" + ("" if not issues else "  -> " + "; ".join(issues)))
    if issues:
        problems.append(cid)
print(f"\nTotal lines: {total_lines}; chapters with problems: {len(problems)}")
for p in problems:
    if "MISSING" in p:
        print(p)

"""
progress.py - Tumhara streak, XP aur badges tracker. 🔥

Sirf Python standard library use hoti hai, kuch install nahi karna.

Commands (repo ke root folder se chalao):
    python tracker/progress.py                         -> status dekho + STATUS.md update
    python tracker/progress.py log L1-CH01 1 "note"    -> aaj ka Day 1 complete log karo
    python tracker/progress.py done L1-CH01            -> chapter complete, badge unlock!
    python tracker/progress.py freeze                  -> streak freeze (hafte me sirf 1)
    python tracker/progress.py next                    -> agla kya padhna hai

Daily ritual: padho -> karo -> log karo -> git commit -> git push. GitHub pe green square + streak dono badhenge.
"""
from __future__ import annotations

import csv
import sys
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
BADGES_FILE = HERE / "badges.csv"
LOG_FILE = HERE / "log.csv"
STATUS_FILE = HERE.parent / "STATUS.md"

XP_PER_DAY = 20

STREAK_BADGES = [
    (3, "🔥 Warm Up (3 din)"),
    (7, "🔥 Week Warrior (7 din)"),
    (21, "💪 Habit Builder (21 din)"),
    (30, "🌙 Month Monk (30 din)"),
    (60, "⚔️ Unstoppable (60 din)"),
    (100, "💯 Centurion (100 din)"),
    (180, "🚀 Half-Year Hero (180 din)"),
    (365, "👑 Year Legend (365 din)"),
]

# Rank = total XP ka percentage (max XP se). Isse ranks hamesha balanced rehte hain.
RANKS = [
    (0.00, "🥚 Noob Explorer"),
    (0.05, "🐣 Code Cadet"),
    (0.15, "🧑‍💻 Python Warrior"),
    (0.27, "📊 Data Knight"),
    (0.40, "🤖 AI Builder"),
    (0.55, "🧠 GenAI Engineer"),
    (0.75, "🏛️ LLM Architect"),
    (0.95, "👑 AI Legend"),
]

LEVEL_NAMES = {
    "L0": "Start Here",
    "L1": "Level 1: Foundation",
    "L2": "Level 2: ML + Early GenAI",
    "L3": "Level 3: GenAI Engineering",
    "L4": "Level 4: Production + LLMOps",
    "C": "Career",
}


def load_chapters() -> list[dict]:
    with BADGES_FILE.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["days"] = int(r["days"])
        r["xp"] = int(r["xp"])
    return rows


def load_log() -> list[dict]:
    if not LOG_FILE.exists():
        return []
    with LOG_FILE.open(encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if r.get("date")]


def append_log(chapter_id: str, day: str, note: str = "") -> None:
    new_file = not LOG_FILE.exists()
    with LOG_FILE.open("a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["date", "chapter_id", "day", "note"])
        writer.writerow([date.today().isoformat(), chapter_id, day, note])


def streak_dates(log: list[dict]) -> set[date]:
    """Study days + valid freezes (har ISO week me max 1 freeze)."""
    days: set[date] = set()
    freezes_per_week: dict[tuple[int, int], int] = {}
    for r in log:
        d = date.fromisoformat(r["date"])
        if r["chapter_id"] == "FREEZE":
            week = d.isocalendar()[:2]
            if freezes_per_week.get(week, 0) >= 1:
                continue
            freezes_per_week[week] = freezes_per_week.get(week, 0) + 1
        days.add(d)
    return days


def current_streak(days: set[date], today: date) -> int:
    # Aaj abhi log nahi kiya to bhi kal tak ki streak zinda hai
    start = today if today in days else today - timedelta(days=1)
    streak = 0
    while start in days:
        streak += 1
        start -= timedelta(days=1)
    return streak


def longest_streak(days: set[date]) -> int:
    best = run = 0
    prev = None
    for d in sorted(days):
        run = run + 1 if prev and d - prev == timedelta(days=1) else 1
        best = max(best, run)
        prev = d
    return best


def compute(chapters: list[dict], log: list[dict]) -> dict:
    by_id = {c["chapter_id"]: c for c in chapters}
    done_days: set[tuple[str, str]] = set()
    done_chapters: list[str] = []
    for r in log:
        cid, day = r["chapter_id"], r["day"].strip()
        if cid not in by_id:
            continue
        if day.lower() == "done":
            if cid not in done_chapters:
                done_chapters.append(cid)
        else:
            done_days.add((cid, day))

    xp = len(done_days) * XP_PER_DAY + sum(by_id[c]["xp"] for c in done_chapters)
    max_xp = sum(c["days"] * XP_PER_DAY + c["xp"] for c in chapters)

    days = streak_dates(log)
    today = date.today()
    cur, best = current_streak(days, today), longest_streak(days)

    rank = RANKS[0][1]
    next_rank = None
    for i, (threshold, name) in enumerate(RANKS):
        if xp >= threshold * max_xp:
            rank = name
            next_rank = RANKS[i + 1] if i + 1 < len(RANKS) else None

    next_chapter = next((c for c in chapters if c["chapter_id"] not in done_chapters), None)
    return {
        "xp": xp, "max_xp": max_xp, "rank": rank, "next_rank": next_rank,
        "current": cur, "longest": best, "days": days, "today": today,
        "done_chapters": done_chapters, "done_days": done_days,
        "by_id": by_id, "next_chapter": next_chapter, "chapters": chapters,
    }


def bar(fraction: float, width: int = 20) -> str:
    filled = round(max(0.0, min(1.0, fraction)) * width)
    return "█" * filled + "░" * (width - filled) + f" {fraction * 100:5.1f}%"


def render(s: dict) -> str:
    lines = ["# 📊 Meri Progress (auto-generated)", "",
             "> Ye file `python tracker/progress.py` se banti hai. Haath se edit mat karo.", ""]
    lines += [
        "| | |", "|---|---|",
        f"| 🔥 Current streak | **{s['current']} din** |",
        f"| 🏔️ Longest streak | {s['longest']} din |",
        f"| ⭐ XP | **{s['xp']}** / {s['max_xp']} |",
        f"| 🎖️ Rank | **{s['rank']}** |",
    ]
    if s["next_rank"]:
        need = int(s["next_rank"][0] * s["max_xp"]) - s["xp"]
        lines.append(f"| ⏭️ Next rank | {s['next_rank'][1]} ({need} XP aur) |")
    lines += ["", f"**Overall:** `{bar(s['xp'] / s['max_xp'])}`", ""]

    # Last 28 din ka heatmap
    lines += ["## 🗓️ Last 4 weeks", ""]
    start = s["today"] - timedelta(days=27)
    week = []
    for i in range(28):
        d = start + timedelta(days=i)
        week.append("🟩" if d in s["days"] else "⬜")
        if len(week) == 7:
            lines.append("".join(week) + "  ")
            week = []
    lines.append("")

    # Level-wise progress
    lines += ["## 🗺️ Level progress", ""]
    for prefix, name in LEVEL_NAMES.items():
        chs = [c for c in s["chapters"] if c["chapter_id"].split("-")[0] == prefix]
        if not chs:
            continue
        done = sum(1 for c in chs if c["chapter_id"] in s["done_chapters"])
        lines.append(f"- **{name}** `{bar(done / len(chs), 15)}` ({done}/{len(chs)} chapters)")
    lines.append("")

    # Badges
    lines += ["## 🏅 Badges unlocked", ""]
    earned = [s["by_id"][c]["badge"] for c in s["done_chapters"]]
    earned += [name for n, name in STREAK_BADGES if s["longest"] >= n]
    lines.append(" · ".join(earned) if earned else "_Abhi koi badge nahi. Pehla chapter khatam karo!_ 💪")
    lines.append("")

    nxt = s["next_chapter"]
    if nxt:
        lines += ["## 🎯 Agla mission", "",
                  f"**{nxt['chapter_id']}: {nxt['title']}** ({nxt['days']} din) → badge {nxt['badge']}", ""]
    else:
        lines += ["## 🎉 Roadmap complete! Tum ab LLM Engineer ho. Ab job pakdo! 🚀", ""]
    return "\n".join(lines)


def print_status(s: dict) -> None:
    print(f"\n🔥 Streak: {s['current']} din   (best: {s['longest']})")
    print(f"⭐ XP: {s['xp']} / {s['max_xp']}   🎖️ Rank: {s['rank']}")
    print(f"📈 {bar(s['xp'] / s['max_xp'])}")
    if s["next_chapter"]:
        n = s["next_chapter"]
        print(f"🎯 Agla mission: {n['chapter_id']} - {n['title']}")
    if s["today"] not in s["days"]:
        print("⚠️  Aaj abhi tak log nahi kiya! Streak bachao. 🔥")
    print(f"📝 {STATUS_FILE.name} update ho gaya.\n")


def main(argv: list[str]) -> None:
    chapters = load_chapters()
    ids = {c["chapter_id"] for c in chapters}
    cmd = argv[0] if argv else "status"

    if cmd == "log":
        if len(argv) < 3 or argv[1] not in ids:
            sys.exit('Usage: python tracker/progress.py log L1-CH01 1 "kya seekha"')
        append_log(argv[1], argv[2], " ".join(argv[3:]))
        print(f"✅ {argv[1]} Day {argv[2]} logged! +{XP_PER_DAY} XP")
    elif cmd == "done":
        if len(argv) < 2 or argv[1] not in ids:
            sys.exit("Usage: python tracker/progress.py done L1-CH01")
        append_log(argv[1], "done", "chapter complete")
        ch = next(c for c in chapters if c["chapter_id"] == argv[1])
        print(f"\n🎉🎉 BADGE UNLOCKED: {ch['badge']}  (+{ch['xp']} XP) 🎉🎉")
    elif cmd == "freeze":
        append_log("FREEZE", "0", "streak freeze")
        print("🧊 Streak freeze use kiya (hafte me sirf 1 count hota hai). Kal wapas aana!")
    elif cmd not in ("status", "next"):
        sys.exit(__doc__)

    s = compute(chapters, load_log())
    STATUS_FILE.write_text(render(s), encoding="utf-8")
    print_status(s)


if __name__ == "__main__":
    # Windows terminal me emoji theek dikhane ke liye
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])

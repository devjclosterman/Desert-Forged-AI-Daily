#!/usr/bin/env python3
import os, sys, datetime, re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
LOGS = ROOT / "logs"

TEMPLATE = """---
title: Day {day_num} — {short}
date: {date}
moods: ["shipped"]
tags: ["desert-forged-ai"]
---

## 🚀 Shipped
- ...

## 🧪 In Progress
- ...

## ⚠️ Blockers
- ...

## 📈 Metrics / Proof
- ...

## 💡 Lesson of the Day
- ...
"""

def next_day_number():
    """Count how many .md files exist and increment"""
    if not LOGS.exists():
        return 1
    count = sum(1 for _ in LOGS.rglob('*.md'))
    return count + 1

def update_readme_index():
    """Rebuild the Daily Index section in README.md"""
    readme_path = ROOT / "README.md"
    if not readme_path.exists():
        return

    rows = []
    for p in sorted(LOGS.rglob('*.md'), reverse=True):
        rel = p.relative_to(ROOT).as_posix()
        # try to read title + date
        try:
            txt = p.read_text(encoding="utf-8")
            m_title = re.search(r'^title:\s*(.+)$', txt, re.M)
            m_date = re.search(r'^date:\s*(.+)$', txt, re.M)
            title = m_title.group(1).strip() if m_title else p.stem
            date = m_date.group(1).strip() if m_date else ""
        except Exception:
            title, date = p.stem, ""
        rows.append(f"| {date} | [{title}]({rel}) |")

    table = "\n".join([
        "## Daily Index",
        "| Date | Entry |",
        "|---|---|",
        *rows
    ])

    content = readme_path.read_text(encoding="utf-8")
    # Replace existing index or append at end
    if "## Daily Index" in content:
        content = re.sub(r"## Daily Index[\\s\\S]*$", table, content, flags=re.M)
    else:
        content += "\n" + table
    readme_path.write_text(content, encoding="utf-8")
    print("[ok] README index updated.")

def create_today():
    today = datetime.date.today()
    year = str(today.year)
    fname = today.strftime("%m-%d.md")
    dirp = LOGS / year
    dirp.mkdir(parents=True, exist_ok=True)
    path = dirp / fname

    if path.exists():
        print(f"[skip] Today's entry already exists: {path}")
        return path

    short = "Progress"
    day_num = next_day_number()
    path.write_text(TEMPLATE.format(
        day_num=day_num,
        short=short,
        date=today.isoformat()
    ), encoding="utf-8")
    print(f"[new] Created {path}")
    return path

def main():
    if "--refresh-only" in sys.argv:
        LOGS.mkdir(parents=True, exist_ok=True)
        update_readme_index()
        return
    p = create_today()
    update_readme_index()

if __name__ == "__main__":
    main()

# Desert Forged Daily

A public, day-by-day build log for **Desert Forged AI** — quick wins, shipped features, setbacks, and lessons.  
Use it to *flex progress*, keep momentum, and give followers something real to follow.

---

## What's inside
- `logs/` — one Markdown file per day (auto-linked in README).
- `scripts/new_entry.py` — CLI to generate a pre-filled daily log.
- `.github/workflows/publish.yml` — keeps the index fresh; (optional) can auto-post to socials if you add tokens.
- `.github/ISSUE_TEMPLATE/daily.yml` — quick template if you prefer filing GitHub Issues and converting them later.

## Daily log format
Each entry lives at `logs/YYYY/MM-DD.md` with this template:

```md
---
title: Day ${N} — ${Short Title}
date: ${YYYY}-${MM}-${DD}
moods: ["shipped", "blocked", "learning"]
tags: ["wordpress", "chatbot", "render", "seo"]
---

## 🚀 Shipped
- ...

## 🧪 In Progress
- ...

## ⚠️ Blockers
- ...

## 📈 Metrics / Proof
- Screenshots, links, or numbers (visits, signups, MRR, etc.)

## 💡 Lesson of the Day
- ...
```

> Tip: Keep it punchy. One screenshot or 2–3 bullets per section is plenty.

## Quick start
1. **Rename the repo** (or keep this name) and push to GitHub.
2. Run:
   ```bash
   python3 scripts/new_entry.py
   ```
   This creates today's file in `logs/` and updates the README index.
3. Commit & push. The GitHub Action will update the README table automatically.

## Auto-index in README
The workflow re-builds the "Daily Index" table on each push so newcomers see your latest entry up top.

## Optional: Auto-post to socials
The workflow includes a commented step for posting a short update to LinkedIn or X.  
Uncomment and add secrets in your repo settings:
- `LINKEDIN_TOKEN` (requires a valid OAuth token with `w_member_social`)
- `TWITTER_API_KEY`, `TWITTER_API_SECRET`, `TWITTER_ACCESS_TOKEN`, `TWITTER_ACCESS_SECRET`

> Not into auto-posting? Leave it as is — the workflow will just refresh the README index.

## License
MIT — ship freely.

## Daily Index
| Date | Entry |
|---|---|
| 2025-08-17 | [Day 1 — Kickoff](logs/2025/08-17.md) |
# My AI Skills Library

Your personal, searchable library of AI agent skills — built 2026-12-30; Phase 1 + Batches 2-3 grade-check/install pushed to GitHub.

## What this is, in plain words

You own **5,913 skills** installed locally (in `custom-skills/`). This library catalogues every one of them — name, category, description, duplicate status and security flags — so you can search and pick the right skill fast. It also records **2,971 new candidate skills** discovered from [skillsdirectory.com](https://www.skillsdirectory.com/) that you do not own yet, of which candidates 1-300 were grade-checked in Batches 2-4 and 34 Grade-A skills were installed text-only on 2026-12-30.

It does **not** copy the directory's 891,607 listings. Most of those are duplicates/forks of the same skills, and copying skill bodies wholesale would be a license and security problem. Instead: this repo holds the catalog, category indexes, installer and reports; a skill's actual files are installed on demand from its original repository, only after you confirm.

## Real numbers (Phase 1, verified from files)

| Count | Number | Meaning |
|---|---|---|
| Owned / installed | 5,913 | In `custom-skills/`, catalogued in `SKILLS-CATALOG.csv` |
| Discovered (Batch 1) | 4,500 raw → 4,065 deduped | Top 100 of 45 searches across all disciplines A–O |
| Already owned among discovered | 1,094 | Name match against your folders |
| New candidates | 2,971 | In `DISCOVERY-BATCH-1.csv`; candidates 1-200 grade-checked, 24 installed |
| Grade-checked (Batches 2-3) | 200 | A152 B12 C1 UNVERIFIED35 — see `GRADE-CHECK-TOP100.md`, `GRADE-CHECK-101-200.md` |
| Security-approved | 24 | Grade A 100/100, installed text-only; rest NOT RATED until checked |
| Downloaded | 24 | Batch-2/3 text-only copies; no scripts/hooks executed |
| Rejected | 0 | Grade D/F policy exists; no grades verified yet |
| Duplicate-flagged (owned) | 612 rows | See `Duplicate-Reports/DUPLICATE-REPORT.md` |
| Manual-review queue | 319 owned + top candidates | See `MANUAL-REVIEW.md` |

Coverage honesty: Batch 1 is the top 100 results of 45 keyword searches out of 891,607 mostly-duplicate listings. It is a strong starting sample across every discipline — it is **not** the complete directory, and this library does not claim otherwise.

## How to use it (Windows 11)

1. **Search what you own:** open `SKILLS-CATALOG.xlsx` (filter by Category/Name) or `MASTER-SKILLS-INDEX.md` for counts and category links. Each category folder (e.g. `SEO/`, `Development/`) has a `README.md` index.
2. **See what's new:** `DISCOVERY-BATCH-1.md` (summary + top 30) and `DISCOVERY-BATCH-1.csv` (all 2,971 new candidates).
3. **Install a new skill safely:** follow `INSTALLATION-GUIDE.md`. The menu installer is `Installation-Scripts/Windows/Install-Skills.ps1` — it shows the exact command and asks before running anything, refuses Grade F, and never installs everything automatically. First run: use `-DryRun`.
4. **Check for updates:** `tools/update_check.py` re-queries the directory and writes a report; it never installs or replaces anything silently. See `tools/README-update.md`.
5. **Before trusting a skill:** read `SECURITY-REPORT.md` and check `MANUAL-REVIEW.md`.

## Key files

- `SKILLS-CATALOG.csv` / `SKILLS-CATALOG.xlsx` — your 5,913 owned skills, 20 fields each
- `MASTER-SKILLS-INDEX.md` — counts per category + discovery summary
- `DISCOVERY-BATCH-1.csv` / `.md` — new candidates from skillsdirectory.com
- `SECURITY-REPORT.md` — grade policy (A–F), heuristic scan results, quarantine rules
- `Duplicate-Reports/DUPLICATE-REPORT.md` — duplicate groups among owned skills
- `AGENT-COMPATIBILITY.md` — verified skill folders for Claude Code, Codex, Cursor, OpenCode, OpenClaw
- `INSTALLATION-GUIDE.md` — Windows 11 install/uninstall/update guide
- `READY-TO-INSTALL.md` / `MANUAL-REVIEW.md` — what's ready vs what needs review
- `CLASSIFIER.md` — exactly how skills were categorised (transparent keyword rules)
- `DECISIONS.md` / `PROGRESS.md` / `UPDATE-LOG.md` — architecture decisions and batch history
- `tools/` — catalog builder, discovery and update-check scripts (Python, stdlib)

## Safety rules (always)

- Never run a downloaded skill's scripts automatically; read them first.
- Never give a skill API keys, passwords or private files.
- Grade D = do not install by default. Grade F = reject. NOT RATED = extra confirmation + manual review.
- Installs happen one at a time, after confirmation, from the original repository.

## Batch status

Batches 2-4 done 2026-12-30: candidates 1-300 grade-checked (A239 B17 C2 D1 UNVERIFIED41), 34 Grade-A skills installed text-only (5,879 → 5,913). Next: grade-check candidates 301-400, manual-inspect queues, re-check unverified. See `PROGRESS.md`.

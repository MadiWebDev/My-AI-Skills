# My AI Skills Library

## What this repo is for

This is my personal AI skills library: one organized catalog of every skill I own and use with my AI agents, so I can find the right skill fast and know what is installed, what it does, and whether it is safe to use.

Right now I own **5,942 installed skills**. This repo catalogues all of them — name, category, description, source, license, security grade and duplicate status — and keeps the reports, indexes and installer I need to manage them. The skill files themselves live in my local `custom-skills/` folder; this repo is the control center that tracks them.

It also tracks **2,971 candidate skills** I do not own yet. Candidates are checked in batches of 100 (600 checked so far): each one gets a verified security grade and license check, and only Grade-A, text-only skills with permissive licenses get installed, after my approval. Nothing is installed automatically, and no downloaded scripts or hooks are ever run.

## How to use it

**Find a skill**
- Search `SKILLS-CATALOG.csv` or `SKILLS-CATALOG.xlsx` — all 5,942 owned skills, 20 fields each. Filter by Category, Tags or Security Grade.
- Browse `MASTER-SKILLS-INDEX.md` for counts by category, then open a category index (for example `Development/README.md` or `SEO/README.md`) to see what is in that area.

**See what is ready or needs review**
- `READY-TO-INSTALL.md` — what is already installed and ready to use.
- `MANUAL-REVIEW.md` — skills flagged for a closer look before relying on them.
- `SECURITY-REPORT.md` — security grades, audit policy and per-batch results.
- `Duplicate-Reports/DUPLICATE-REPORT.md` — duplicate and overlap checks. Nothing is deleted without approval.

**Install skills on Windows**
- Use `Installation-Scripts/Windows/Install-Skills.ps1`. It has a menu and search/filter, shows the exact command and asks for confirmation before running anything, skips skills that already exist, and refuses unsafe grades.
- Always run it with `-DryRun` first to preview what it would do.

**Use skills with other agents**
- `AGENT-COMPATIBILITY.md` explains where skills go for Claude Code, Codex, Cursor and OpenCode, and what is still unverified.
- `INSTALLATION-GUIDE.md` walks through installation step by step.

**Keep the library updated**
- `tools/update_check.py` only reports available updates — it never replaces a trusted skill silently.
- `UPDATE-LOG.md` and `PROGRESS.md` record every batch: what was checked, installed, held or rejected, and why.

## File map

| File / folder | What it is |
|---|---|
| `SKILLS-CATALOG.csv` / `SKILLS-CATALOG.xlsx` | Searchable catalog of all 5,942 owned skills |
| `MASTER-SKILLS-INDEX.md` | Counts by category and library status |
| Category folders (e.g. `AI-Agents/`, `Development/`, `SEO/`) | Index of owned skills in each category |
| `DISCOVERY-BATCH-1.csv` | 2,971 candidate skills not yet owned, with grades where checked |
| `Discovery/By-Category/` | The same candidates split by category |
| `GRADE-CHECK-*.csv` / `.md` | Security grade-check results, batch by batch |
| `PROPOSED-INSTALL-BATCH-*.md` | Proposed install lists with reasons, core vs optional |
| `READY-TO-INSTALL.md` | Installed and ready-to-use summary |
| `MANUAL-REVIEW.md` | Review queues |
| `SECURITY-REPORT.md` | Security audit policy and results |
| `Duplicate-Reports/` | Duplicate detection reports |
| `AGENT-COMPATIBILITY.md` | Per-agent install paths and compatibility |
| `INSTALLATION-GUIDE.md` | Step-by-step installation guide |
| `Installation-Scripts/Windows/` | Windows PowerShell installer (run `-DryRun` first) |
| `tools/` | Catalog builder, discovery and update-check automation |
| `UPDATE-LOG.md` / `PROGRESS.md` | Batch history and current progress |
| `DECISIONS.md` / `CLASSIFIER.md` | Design decisions and category classifier rules |

## Rules this library follows

- Text-only installs: skill instructions and references only — no scripts, hooks or MCP servers copied or run.
- Skip anything already installed; never overwrite an existing skill.
- No API keys, sign-ups or spending as part of installing a skill.
- Unverified stays unverified: grades, licenses and counts are only recorded when actually checked.
- One full commit per batch, after verification.

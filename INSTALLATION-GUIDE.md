# Installation guide — My-AI-Skills (Windows 11)

Plain-language guide. This library is a **catalog**: skill bodies are not
copied here wholesale. When you choose a skill, it installs **on demand from
its original repository**, only after you see the exact command and confirm.
Your own owned skills live separately and are never touched by the installer.

> Honest status: the PowerShell installer was written and carefully reviewed,
> but **not yet tested on Windows**. First run: use `-DryRun`, then install
> one Grade A/B skill and check it landed in the right folder.

## What you need

- Windows 11 with PowerShell 5.1 or newer (built in).
- The catalog files in this folder: `SKILLS-CATALOG.csv` (and optionally
  `DISCOVERY-BATCH-1.csv`). If they are missing, the installer says so and
  stops — build/copy them first.
- **Node.js / npx only if** the skill you pick installs with an `npx ...`
  command (shown before anything runs). Browsing/searching needs nothing.
- Python 3 only for the optional update checker (`tools/update_check.py`).

## Search the catalog without installing anything

Open `SKILLS-CATALOG.csv` in Excel / LibreOffice and filter by **Category**,
**Security Grade**, or **Installation Status** — or use the installer's
search/filter menu (below), which installs nothing until you confirm.

Grades: **A/B** reviewed, **C** caution, **D** do-not-install by default,
**F** rejected, **NOT RATED** not reviewed yet.

## Run the installer

Open PowerShell in this library folder, then:

```powershell
# Preview mode first (changes nothing):
powershell -ExecutionPolicy Bypass -File .\Installation-Scripts\Windows\Install-Skills.ps1 -DryRun

# Real run for Claude Code (default agent):
powershell -ExecutionPolicy Bypass -File .\Installation-Scripts\Windows\Install-Skills.ps1

# Another agent:
powershell -ExecutionPolicy Bypass -File .\Installation-Scripts\Windows\Install-Skills.ps1 -Agent codex
```

**Execution policy note:** Windows blocks unsigned scripts by default.
`-ExecutionPolicy Bypass` above applies only to that one run and changes no
system setting. Only ever run scripts you have read — including this one.

Menu: **1** search by name · **2** filter category/grade/status · **3** list ·
**4** show installed · **5** uninstall · **6** update · **7** toggle DryRun ·
**0** exit. Pick a number from a list to see full details, then confirm.

Per-agent shortcuts (same installer, agent preset):
`Installation-Scripts\Claude-Code\`, `Codex\`, `Cursor\`, `OpenCode\`,
`OpenClaw\` — each has a wrapper script and a README.

## Safety rules (built in, not optional)

1. **Never install-all.** One skill at a time, exact command shown, Y/N first.
2. **Grade F is refused.** **Grade D** needs you to type the skill name.
   **Grade C / NOT RATED** show an extra warning and a second confirmation.
3. Commands with shell chaining (`; & |` etc.) are **not run** by the
   installer — read them and run manually only if you trust them.
4. Downloaded scripts are **never executed automatically**. Read a skill's
   `SKILL.md` and scripts before trusting it; a skill can instruct an agent
   to run code, so treat it as untrusted code.
5. Already installed (in `managed-skills.json`)? It skips instead of
   reinstalling. Every action is logged to
   `Installation-Scripts\Windows\install-log.csv`.
6. First-run default is **confirm everything**. `-DryRun` / `-WhatIf` /
   menu option 7 previews without changing anything.

## Where skills go (per agent)

| Agent | Default folder | Guide |
|---|---|---|
| Claude Code | `%USERPROFILE%\.claude\skills` | [Claude-Code](Installation-Scripts/Claude-Code/README.md) |
| Codex | `%USERPROFILE%\.agents\skills` | [Codex](Installation-Scripts/Codex/README.md) |
| Cursor | `%USERPROFILE%\.cursor\skills` | [Cursor](Installation-Scripts/Cursor/README.md) |
| OpenCode | `%USERPROFILE%\.config\opencode\skills` | [OpenCode](Installation-Scripts/OpenCode/README.md) |
| OpenClaw | `%USERPROFILE%\.openclaw\skills` (UNVERIFIED) | [OpenClaw](Installation-Scripts/OpenClaw/README.md) |

Sources and verification status: [AGENT-COMPATIBILITY.md](AGENT-COMPATIBILITY.md).
Override any folder with `-TargetDir "D:\path\to\skills"`.

## Uninstall and update

- **Uninstall (menu 5):** only skills this installer recorded in
  `Installation-Scripts\Windows\managed-skills.json` can be removed, after
  typing the skill name. It never deletes your owned `custom-skills` set or
  anything it did not install.
- **Update (menu 6):** re-runs the exact recorded install command, after
  showing it and confirming. Local-copy installs update manually.

## Check for new/changed skills (report only)

```powershell
python tools\update_check.py            # online, writes UPDATE-REPORT-<date>.md
python tools\update_check.py --offline  # cache only, no network
```

This **never installs or replaces anything** — it writes a report of new
candidates, disappeared, and changed entries for you to review.
Details: [tools/README-update.md](tools/README-update.md).

Optional weekly schedule (asks before registering anything):
`Installation-Scripts\Windows\Register-UpdateTask.ps1`.
Linux/macOS cron equivalent:

```cron
# Mondays 09:00 — report only, never installs
0 9 * * 1 cd /path/to/My-AI-Skills && python3 tools/update_check.py --limit 100
```

## Troubleshooting

- *"No skills loaded"* — catalog CSVs are missing from the library root, or
  pass `-CatalogPath` / `-DiscoveryPath`.
- *Skill installed but agent doesn't see it* — check the folder in the table
  above; external `npx` installers may choose a different location (the
  installer warns when the expected folder is missing). Restart the agent.
- *Command refused (chaining characters)* — by design; read it first.

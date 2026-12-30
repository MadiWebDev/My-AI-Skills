# OpenClaw — My-AI-Skills

- **Default target folder (user level):** `%USERPROFILE%\.openclaw\skills`
- **Wrapper:** `Install-OpenClaw-Skills.ps1` (calls `..\Windows\Install-Skills.ps1 -Agent openclaw`)
- **Run (preview first):**
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\Install-OpenClaw-Skills.ps1 -DryRun
  ```
- **Skill directory / format:** UNVERIFIED against the official page (fetch was blocked 2026-12-30; see AGENT-COMPATIBILITY.md). Docs mirrors report: shared/managed `~/.openclaw/skills`, workspace `<workspace>/skills` (highest precedence), plus `~/.agents/skills`. Format: AgentSkills-compatible folder with `SKILL.md`. Confirm your real skills folder first and pass `-TargetDir` if it differs.
- **Source:** https://docs.openclaw.kr/tools/skills
- **Safety:** one skill at a time, exact command shown, Y/N confirmation,
  Grade F refused, Grade D / NOT RATED need extra confirmation. See
  `../../INSTALLATION-GUIDE.md` and `../../AGENT-COMPATIBILITY.md`.
- **Status:** installer not yet tested on Windows; verify the folder after
  your first install.

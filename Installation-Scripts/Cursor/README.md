# Cursor — My-AI-Skills

- **Default target folder (user level):** `%USERPROFILE%\.cursor\skills`
- **Wrapper:** `Install-Cursor-Skills.ps1` (calls `..\Windows\Install-Skills.ps1 -Agent cursor`)
- **Run (preview first):**
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\Install-Cursor-Skills.ps1 -DryRun
  ```
- **Skill directory / format:** User: `~/.cursor/skills/<name>/SKILL.md` (also reads `~/.agents/skills/`). Project: `.cursor/skills/` or `.agents/skills/`. Format: folder with `SKILL.md`; `name` (lowercase/hyphens, must match folder) and `description` are required. Rules are different: `.cursor/rules/*.mdc` always-on instructions, not skills.
- **Source:** https://cursor.com/docs/context/skills
- **Safety:** one skill at a time, exact command shown, Y/N confirmation,
  Grade F refused, Grade D / NOT RATED need extra confirmation. See
  `../../INSTALLATION-GUIDE.md` and `../../AGENT-COMPATIBILITY.md`.
- **Status:** installer not yet tested on Windows; verify the folder after
  your first install.

# Codex — My-AI-Skills

- **Default target folder (user level):** `%USERPROFILE%\.agents\skills`
- **Wrapper:** `Install-Codex-Skills.ps1` (calls `..\Windows\Install-Skills.ps1 -Agent codex`)
- **Run (preview first):**
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\Install-Codex-Skills.ps1 -DryRun
  ```
- **Skill directory / format:** User (all projects): `~/.agents/skills/<name>/SKILL.md`. Project: `.agents/skills/<name>/SKILL.md`. Format: folder with `SKILL.md` (name + description frontmatter) plus optional scripts/references/assets. Note: older `~/.codex/skills` is a legacy/compatibility location in some tools; this library targets the documented `.agents/skills` path.
- **Source:** https://developers.openai.com/api/reference/cli
- **Safety:** one skill at a time, exact command shown, Y/N confirmation,
  Grade F refused, Grade D / NOT RATED need extra confirmation. See
  `../../INSTALLATION-GUIDE.md` and `../../AGENT-COMPATIBILITY.md`.
- **Status:** installer not yet tested on Windows; verify the folder after
  your first install.

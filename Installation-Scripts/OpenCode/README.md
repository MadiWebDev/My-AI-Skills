# OpenCode — My-AI-Skills

- **Default target folder (user level):** `%USERPROFILE%\.config\opencode\skills`
- **Wrapper:** `Install-OpenCode-Skills.ps1` (calls `..\Windows\Install-Skills.ps1 -Agent opencode`)
- **Run (preview first):**
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\Install-OpenCode-Skills.ps1 -DryRun
  ```
- **Skill directory / format:** Global: `~/.config/opencode/skills/<name>/SKILL.md` (also reads `~/.claude/skills`, `~/.agents/skills`). Project: `.opencode/skills/<name>/SKILL.md`. Format: `SKILL.md` with YAML frontmatter (`name`, `description`). Windows note: docs state the `~/.config/...` path; if your OpenCode uses a different config dir on Windows, pass `-TargetDir`.
- **Source:** https://opencode.ai/docs/skills
- **Safety:** one skill at a time, exact command shown, Y/N confirmation,
  Grade F refused, Grade D / NOT RATED need extra confirmation. See
  `../../INSTALLATION-GUIDE.md` and `../../AGENT-COMPATIBILITY.md`.
- **Status:** installer not yet tested on Windows; verify the folder after
  your first install.

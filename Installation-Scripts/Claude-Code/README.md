# Claude-Code — My-AI-Skills

- **Default target folder (user level):** `%USERPROFILE%\.claude\skills`
- **Wrapper:** `Install-ClaudeCode-Skills.ps1` (calls `..\Windows\Install-Skills.ps1 -Agent claude-code`)
- **Run (preview first):**
  ```powershell
  powershell -ExecutionPolicy Bypass -File .\Install-ClaudeCode-Skills.ps1 -DryRun
  ```
- **Skill directory / format:** Personal (all projects): `~/.claude/skills/<name>/SKILL.md`. Project: `.claude/skills/<name>/SKILL.md` in the repo. Format: folder with `SKILL.md` (YAML frontmatter + Markdown); invoked with `/skill-name` or auto-matched by description.
- **Source:** https://code.claude.com/docs/en/skills?search=Subagent
- **Safety:** one skill at a time, exact command shown, Y/N confirmation,
  Grade F refused, Grade D / NOT RATED need extra confirmation. See
  `../../INSTALLATION-GUIDE.md` and `../../AGENT-COMPATIBILITY.md`.
- **Status:** installer not yet tested on Windows; verify the folder after
  your first install.

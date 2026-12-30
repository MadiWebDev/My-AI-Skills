# Agent compatibility — skill directories and format

Checked 2026-12-30 against official documentation (sources below).
"Verified" = read on the vendor's own docs page that day. Anything else is
labelled UNVERIFIED plainly — do not treat it as fact.

All five agents use the same basic format: **one folder per skill containing
`SKILL.md`** (YAML frontmatter with at least `name` + `description`, then
Markdown instructions), optionally with `scripts/`, `references/`, `assets/`.
Treat every third-party skill as untrusted code: read `SKILL.md` and any
scripts before enabling it.

| Agent | User-level folder (installer default) | Project folder | Status |
|---|---|---|---|
| Claude Code | `~/.claude/skills/<name>/SKILL.md` | `.claude/skills/<name>/SKILL.md` | **Verified** |
| Codex | `~/.agents/skills/<name>/SKILL.md` | `.agents/skills/<name>/SKILL.md` | **Verified** |
| Cursor | `~/.cursor/skills/<name>/SKILL.md` (also reads `~/.agents/skills/`) | `.cursor/skills/` or `.agents/skills/` | **Verified** |
| OpenCode | `~/.config/opencode/skills/<name>/SKILL.md` | `.opencode/skills/<name>/SKILL.md` | **Verified** (Windows config-dir mapping UNVERIFIED — see note) |
| OpenClaw | `~/.openclaw/skills` (shared/managed) | `<workspace>/skills` | **UNVERIFIED** — see note |

On Windows, `~` means `%USERPROFILE%` (e.g. `C:\Users\<you>`), so the
installer defaults are `%USERPROFILE%\.claude\skills`, etc. Override any of
them with `-TargetDir`.

## Per-agent notes

### Claude Code — Verified
Personal skills in `~/.claude/skills/<name>/SKILL.md` load in all your
projects on that machine; project skills in `.claude/skills/` load in that
repo. Invoke with `/skill-name` or let Claude match by description.
Source: https://code.claude.com/docs/en/skills?search=Subagent

### Codex — Verified
Project: `.agents/skills/`; all projects for this user: `~/.agents/skills/`.
A skill is a directory with `SKILL.md` (name, description, instructions) plus
optional references/scripts/assets. Older `~/.codex/skills` appears as a
legacy/compatibility location in other tools' docs; this library targets the
documented `.agents/skills` path.
Sources: https://developers.openai.com/api/reference/cli ·
https://developers.openai.com/plugins/concepts/skills

### Cursor — Verified
User: `~/.cursor/skills/` and `~/.agents/skills/`; project: `.cursor/skills/`
and `.agents/skills/` (nested project folders also discovered). `name`
(lowercase letters, numbers, hyphens; must match the folder) and
`description` are required. Cursor also loads `.claude/skills/` and
`.codex/skills/` for compatibility. Rules (`.cursor/rules/*.mdc`) are
always-on instructions — a different thing from skills. Note: the current
docs describe Cursor's agent surface under the "Grok Build" name; folder
names still use `.cursor/`.
Source: https://cursor.com/docs/context/skills

### OpenCode — Verified, one Windows caveat
Global: `~/.config/opencode/skills`; project: `.opencode/skills`; also reads
`~/.claude/skills`, `~/.agents/skills`, `.claude/skills`, `.agents/skills`.
`SKILL.md` frontmatter: `name` + `description` (plus optional
license/compatibility/metadata). Caveat: the docs state the `~/.config/...`
path; whether your Windows OpenCode build uses exactly
`%USERPROFILE%\.config\opencode\skills` is UNVERIFIED — check where it looks
(`opencode debug skill` lists available skills) and pass `-TargetDir` if
needed.
Source: https://opencode.ai/docs/skills

### OpenClaw — UNVERIFIED
The official page https://docs.openclaw.ai/tools/skills could not be fetched
on 2026-12-30 (HTTP 403), so this row is **UNVERIFIED**. Documentation
mirrors report: workspace skills `<workspace>/skills` (highest precedence),
shared/managed skills `~/.openclaw/skills`, plus `~/.agents/skills`, in
AgentSkills-compatible `SKILL.md` folders. The installer defaults to
`%USERPROFILE%\.openclaw\skills`; confirm your real folder before installing
and override with `-TargetDir` if it differs.
Mirror consulted: https://docs.openclaw.kr/tools/skills

## Install command pattern — UNVERIFIED
Catalog rows may carry commands like:

```
npx -y skills add <owner/repo> --skill <name> --agent claude-code
```

This pattern comes from skillsdirectory.com pages and is **UNVERIFIED**
against each agent vendor. The installer shows the exact command and asks
before running it; after your first install for an agent, check the skill
actually landed in that agent's folder above. If it landed elsewhere, record
the real path and update the catalog/manifest notes — do not assume.

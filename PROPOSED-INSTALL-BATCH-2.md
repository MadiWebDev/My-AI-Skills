# Proposed Install Batch 2 — INSTALLED 2026-12-30 (15 of 16; Kanban Codex Lane removed upstream, not installed; see UPDATE-LOG.md)

Proposed: **16 skills** = 5 core distinct + 11 optional templates. All Grade A with score shown, text/html only, no hooks, no keys needed for the skill text itself.

## Core (recommended)

- **Kanban Codex Lane** — rank 150, A 100/100, source https://github.com/NousResearch/hermes-agent, license MIT, folder guess `kanban-codex-lane`, collision with owned: no
- **Touchdesigner Mcp** — rank 154, A 100/100, source https://github.com/NousResearch/hermes-agent, license MIT, folder guess `touchdesigner-mcp`, collision with owned: no
- **Caveman Review** — rank 203, A 100/100, source https://github.com/JuliusBrussee/caveman, license Apache-2.0 (repo LICENSE verified via GitHub), folder guess `caveman-review`, collision with owned: no
- **Data Report** — rank 252, A 100/100, source https://github.com/nexu-io/open-design, license Apache-2.0 (repo LICENSE verified via GitHub), folder guess `data-report`, collision with owned: no
- **Deck Guizang Editorial** — rank 253, A 100/100, source https://github.com/nexu-io/open-design, license Apache-2.0 (repo LICENSE verified via GitHub), folder guess `deck-guizang-editorial`, collision with owned: no

## Optional templates (approve separately if wanted)

- **Guizang Ppt** — rank 269, A 100/100, source https://github.com/nexu-io/open-design, folder guess `guizang-ppt`, collision: no; overlap note: unclear: template itself not in owned catalog; HTML-deck capability overlaps owned frontend-slides /
- **Hps Academic Paper** — rank 270, A 100/100, source https://github.com/nexu-io/open-design, folder guess `hps-academic-paper`, collision: no; overlap note: unclear: template not owned; overlaps owned editorial-academic-slides / academic-paper capability
- **Hps Y2k Chrome** — rank 271, A 100/100, source https://github.com/nexu-io/open-design, folder guess `hps-y2k-chrome`, collision: no; overlap note: unclear: template itself not in owned catalog; HTML-deck capability overlaps owned frontend-slides /
- **Html Ppt Obsidian Claude Gradient** — rank 272, A 100/100, source https://github.com/nexu-io/open-design, folder guess `html-ppt-obsidian-claude-gradient`, collision: no; overlap note: unclear: template itself not in owned catalog; HTML-deck capability overlaps owned frontend-slides /
- **Html Ppt Testing Safety Alert** — rank 273, A 100/100, source https://github.com/nexu-io/open-design, folder guess `html-ppt-testing-safety-alert`, collision: no; overlap note: unclear: template itself not in owned catalog; HTML-deck capability overlaps owned frontend-slides /
- **Html Ppt Weekly Report** — rank 274, A 100/100, source https://github.com/nexu-io/open-design, folder guess `html-ppt-weekly-report`, collision: no; overlap note: unclear: template itself not in owned catalog; HTML-deck capability overlaps owned frontend-slides /
- **Html Ppt Zhangzara Broadside** — rank 275, A 100/100, source https://github.com/nexu-io/open-design, folder guess `html-ppt-zhangzara-broadside`, collision: no; overlap note: unclear: template itself not in owned catalog; HTML-deck capability overlaps owned frontend-slides /
- **Html Ppt Zhangzara Cobalt Grid** — rank 276, A 100/100, source https://github.com/nexu-io/open-design, folder guess `html-ppt-zhangzara-cobalt-grid`, collision: no; overlap note: unclear: template itself not in owned catalog; HTML-deck capability overlaps owned frontend-slides /
- **Html Ppt Zhangzara Coral** — rank 277, A 100/100, source https://github.com/nexu-io/open-design, folder guess `html-ppt-zhangzara-coral`, collision: no; overlap note: unclear: template itself not in owned catalog; HTML-deck capability overlaps owned frontend-slides /
- **Huashu Sparkline Arc** — rank 284, A 100/100, source https://github.com/nexu-io/open-design, folder guess `huashu-sparkline-arc`, collision: no; overlap note: unclear: template itself not in owned catalog; HTML-deck capability overlaps owned frontend-slides /
- **Kami Landing** — rank 287, A 100/100, source https://github.com/nexu-io/open-design, folder guess `kami-landing`, collision: no; overlap note: unclear: not owned by name; one-pager/landing capability overlaps owned landing-page-design / invest

## Grouped by source repo

- https://github.com/nexu-io/open-design: 13
- https://github.com/NousResearch/hermes-agent: 2
- https://github.com/JuliusBrussee/caveman: 1

## Separate decisions (NOT in this batch)

- 29 Grade-B-verdict candidates need manual inspection first (scripts, runtime installs, unclear file lists) — see GRADE-CHECK-TOP100.csv.
- 29 UNVERIFIED need a slow re-fetch after the rate limit; 26 C/D holds are duplicates/project-specific/offensive-risk per CSV notes.
- Any skill needing scripts/hooks/keys/MCP stays out until separately approved.

## Install method (your rules)

Copy SKILL.md text only from the original repo into ~/workspace/custom-skills/<folder>/, skip any folder collision, never overwrite, no hooks/MCP/keys/spending, verify count before/after, test skill search after. Approval needed before any install.

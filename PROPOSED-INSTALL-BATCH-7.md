# Proposed Install Batch 7 — 10 skills (2026-12-31, INSTALLED 9 of 10; culture-index REMOVED UPSTREAM)

Grade-check of candidates 501–600 (ranks 847–1464): A 84, UNVERIFIED 16. Proposed below: 10 Grade-A 100/100, distinct-capability, text-only skills, all MIT, zero folder collisions. This batch is repo-internal-heavy (51 holds), so the list is **not padded** with framework-bound or overlapping skills — 6 core + 4 optional is what honestly qualifies.

## Core (6) — Grade A 100/100, distinct, text-only

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 987 | Claude Defender | `claude-defender` | sickn33/agentic-awesome-skills | MIT | SKILL.md, LICENSE |
| 1357 | Culture Index | `culture-index` | sickn33/antigravity-awesome-skills | MIT | SKILL.md — REMOVED UPSTREAM 2026-12-31, not installed, no substitute |
| 1419 | Ai Debt Detector | `ai-debt-detector` | wshobson/agents | MIT | SKILL.md (no file list shown) |
| 1455 | Batch Files | `batch-files` | github/awesome-copilot | MIT | SKILL.md, 3 assets/*.txt, 6 references/*.md |
| 1457 | Chromium Tab Visibility | `chromium-tab-visibility` | github/awesome-copilot | MIT | SKILL.md, assets/visibility.html |
| 1464 | Efcore D2 Db Diagram | `efcore-d2-db-diagram` | github/awesome-copilot | MIT | SKILL.md, 5 references/*.md |

Notes: 987 reviews Claude Code profile/workspace separation and explicitly never requests credentials. 1357 indexes security-culture documentation (Trail of Bits source in metadata). 1419 audits AI-written code for hidden debt (hallucinated packages, orphaned resources). 1455 is Windows .bat/.cmd guidance — directly useful on the user's PC; templates are .txt assets, nothing executable bundled. 1457 diagnoses Chromium background-tab/visibilitychange issues. 1464 generates D2 ERD diagrams from EF Core models.

## Optional (4) — Grade A 100/100, text-only

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 857 | 2D Games | `2d-games` | sickn33/agentic-awesome-skills | MIT | SKILL.md |
| 1422 | Connectivity Triage | `connectivity-triage` | wshobson/agents | MIT | SKILL.md, references/details.md |
| 1437 | Team Communication Protocols | `team-communication-protocols` | wshobson/agents | MIT | SKILL.md, references/messaging-patterns.md |
| 1458 | Code Exemplars Blueprint Generator | `code-exemplars-blueprint-generator` | github/awesome-copilot | MIT | SKILL.md (no file list shown) |

Notes: 857 overlaps owned game-development skills but is a focused 2D (sprites/tilemaps/Phaser) reference; Web Games (1334) not proposed to avoid duplicating it. 1422 is macOS-specific — lower value on Windows. 1437 covers agent-team messaging/plan-approval protocols. 1458 generates codebase-exemplar scanning prompts.

## Proof / method

- Selection: DISCOVERY-BATCH-1.csv, Already Owned = No, Rank order, excluding slugs in GRADE-CHECK-TOP100/101-200/201-300/301-400/401-500 → ranks 847–1464.
- Each skillsdirectory page fetched sequentially via browser.open in two halves; zero 429s, zero failures. Grades/scores/dates copied exactly; blank where title-only; 16 pages with no grade recorded UNVERIFIED, never invented.
- Licenses verified from source-repo LICENSE files via GitHub (25 repos). AGPL-3.0 (cherry-studio), PolyForm Noncommercial (GitNexus), custom customer agreement (serverless), FSL-1.1 (sentry), GPL-3.0 (chatbox) held.
- Zero-collision proof: all 10 proposed folder names checked against the `~/workspace/custom-skills` listing (5,933 owned skill folders + README.md) on 2026-12-31 — `claude-defender`, `culture-index`, `ai-debt-detector`, `batch-files`, `chromium-tab-visibility`, `efcore-d2-db-diagram`, `2d-games`, `connectivity-triage`, `team-communication-protocols`, `code-exemplars-blueprint-generator` all absent. Re-check at install time.
- Install rule if approved: text-only (SKILL.md + references/assets + LICENSE), no scripts/hooks/MCP/keys executed or installed, one batch, counts verified before/after — same as Batches 3–6. If a source repo triggers the security execution-risk check on clone, stop and ask for a fresh explicit yes naming that repo.

## Not proposed — reasons (summary)

- Manual-inspection (19): Autoclip MCP (912, downloads PyPI package), First Report Worker (1085) and Python (1211) title-only/overlap, Web Games (1334, duplicates 857), Doc Generator (1373, bundled script), Prisma 8 (1378, 19 scripts), Query Token Info (1400, bundled script + crypto), Vibe-Trading text skills (1411–1414, financial context/title-only), Gradio (1418, title-only, overlaps hugging-face-gradio), wshobson title-only set (1430, 1431, 1432, 1440), Agent Architecture (1446, overlaps owned agent skills), credit-risk scripts (1462), Qdrant debugging under generic name (1463).
- Hold (51): license-held cherry-studio AGPL (5), GitNexus PolyForm-NC (2), serverless custom (3), sentry FSL (2), chatbox GPL (1); BMAD framework (5), repo-internal streamlit/prisma/cli/meteor/gradio/nanobot/LibreChat/CCXT-new-exchange (16), design sub-styles (2), paid keys/credentials/AWS (12), crypto-trading (2), product-specific Auri (1).
- Do-not-install (4): 847 Electron agent-browser automation, 981 Citrel hosted URL reader, 1415 social-media scraping, 1416 Yahoo scraping. Plus 1403 CTF/offensive (UNVERIFIED).
- Unverified-hold (16): 852, 853, 1363, 1382, 1383, 1385, 1387, 1393, 1403, 1421, 1426, 1451, 1456, 1459, 1460, 1461 — no grade shown; left NOT RATED in the discovery CSV.

## Install outcome (2026-12-31)

Installed 9 of 10 text-only after user approvals, including explicit blocked-repo yes for github/awesome-copilot and wshobson/agents: batch-files, chromium-tab-visibility, efcore-d2-db-diagram, code-exemplars-blueprint-generator, claude-defender, 2d-games, ai-debt-detector, connectivity-triage, team-communication-protocols. Counts 5,933 → 5,942, zero collisions/overwrites, nothing executed, no scripts/hooks/MCP/executables (batch-files .txt templates only). culture-index not found in the current upstream tree — REMOVED UPSTREAM, skipped, no substitute.

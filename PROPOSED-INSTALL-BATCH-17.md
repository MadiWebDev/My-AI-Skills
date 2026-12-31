# Proposed Install Batch 17 — 10 skills (2026-12-31)

Grade-check of candidates 1501–1600 (ranks 2479–2592): A 90, B 8, C 1, F 1. Proposed below: 10 distinct-capability skills, all Grade A 100/100, MIT/Apache-2.0, zero folder collisions, to be installed text-only (bundled scripts excluded). The list is **not padded** with license-held (AGPL-3.0 ×31 rows, one no-license repo), offensive, critical-finding, account-action, or repo-internal skills — 26 of the 100 came from one AGPL repo and 25 from an REA prompt pack overlapping owned REA skills.

## Core (6) — Grade A 100/100, distinct

| Rank | Skill | Folder | Repository | License |
|---|---|---|---|---|
| 2512 | Seedance Prompt En | `seedance-prompt-en` | dexhunter/seedance2-skill | MIT |
| 2545 | Ecommerce Seo | `ecommerce-seo` | nowork-studio/notfair-plugin | MIT |
| 2549 | Anywhere Ui | `anywhere-ui` | anywhere-labs/Agents-Anywhere | Apache-2.0 |
| 2563 | Golang Database | `golang-database` | samber/cc-skills-golang | MIT |
| 2589 | Security Reviewer | `security-reviewer` | foryourhealth111-pixel/Vibe-Skills | Apache-2.0 |
| 2541 | RTX Remix Modding | `rtx-remix-modding` | NVIDIA/skills | Apache-2.0 |

Notes: 2512 Seedance 2.0 multimodal video prompt writing. 2545 e-commerce SEO audit for WooCommerce/Shopify/Magento stores. 2549 design-system rules, tokens, typography, TanStack Query guidance. 2563 Go database access — parameterized queries, scanning, transactions. 2589 defensive OWASP-style security audit route (secret leaks, auth flaws, injection). 2541 RTX Remix game modding/remastering workflow.

## Optional (4) — Grade A 100/100

| Rank | Skill | Folder | Repository | License |
|---|---|---|---|---|
| 2547 | Keyword Research | `keyword-research` | nowork-studio/notfair-plugin | MIT |
| 2540 | Nemotron Voice Agent Builder | `nemotron-voice-agent-builder` | NVIDIA/skills | Apache-2.0 |
| 2579 | Seventhfeed | `seventhfeed` | davepoon/buildwithclaude | MIT |
| 2564 | Skill Forge | `skill-forge` | sanyuan0704/sanyuan-skills | MIT |

Notes: 2547 keyword discovery/prioritization for SEO+GEO. 2540 NVIDIA voice agents with Pipecat/LiveKit. 2579 AI marketing/SEO/copywriting tool search and comparison. 2564 production-grade skill creation guidance.

## Proof / method

- Grades read from public skillsdirectory pages fetched sequentially 2026-12-31, zero 429/500s; scores/dates exactly as shown.
- Licenses verified from each source repo's root LICENSE (NVIDIA/skills via GitHub repo license field, Apache-2.0).
- Install method on approval: skill text/reference/license files only; exclude scripts/bin/hooks/MCP/executables; never execute; skip collisions; never overwrite; no keys.
- **Status: INSTALLED 10 of 10 text-only 2026-12-31** (6,032 → 6,042), zero collisions/overwrites, 64 text/reference/license files installed, scripts/evals/benchmark/signature/assets files excluded (skill-forge scripts/*.py x3, NVIDIA BENCHMARK/evals/skill.oms.sig x8, golang-database + keyword-research evals.json, seedance assets/zh/README files), nothing executed. Skill-search: seedance-prompt-en #1, golang-database #1, security-reviewer not in top 3 for generic query.

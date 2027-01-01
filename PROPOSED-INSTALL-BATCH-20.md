# Proposed Install Batch 20 — 10 skills (2027-01-01)

Grade-check of candidates 1801–1900 (ranks 2802–2907): A 85, B 3, UNVERIFIED 12. Proposed below: 10 distinct-capability skills, MIT, zero folder collisions, to be installed text-only (bundled scripts excluded). The list is **not padded** with the templated LeoYeAI marketing variants, Figma account/MCP workflows (no LICENSE file in that repo), offensive, scraping, wallet-key, paid-key, or UNVERIFIED skills.

## Core (6) — Grade A 100/100, distinct

| Rank | Skill | Folder | Repository | License |
|---|---|---|---|---|
| 2804 | Email Parser | `email-parser` | jeremylongshore/claude-code-plugins-plus-skills | MIT |
| 2831 | Ai Workflow Architect | `ai-workflow-architect` | cbrock84/headcount | MIT |
| 2851 | Sq | `sq` | neilotoole/sq | MIT |
| 2830 | Winshun | `winshun` | LingCore/WinShun | MIT |
| 2892 | Anatomy Quiz Master | `anatomy-quiz-master` | LeoYeAI/agent-master-skills | MIT |
| 2901 | Compliance | `agent-bom-compliance` | LeoYeAI/agent-master-skills | MIT (page states Apache-2.0) |

Notes: 2804 email parsing for business automation. 2831 designs AI systems/agent workflows. 2851 SQL data query/inspect/convert via sq CLI (references only, CLI itself not installed). 2830 Windows file search via WinShun (text only; ws tool not installed). 2892 interactive anatomy quizzes for medical education (scripts excluded). 2901 AI compliance/SBOM policy engine vs OWASP/NIST/SOC 2/ISO 27001/EU AI Act (defensive; pip/docker install not run, cloud credentials optional).

## Optional (4) — Grade A (title-grade-only, blank score/date)

| Rank | Skill | Folder | Repository | License |
|---|---|---|---|---|
| 2859 | Beancount Importer Author | `beancount-importer-author` | bex-co/beancount-io | MIT |
| 2860 | Beancount Migrate | `beancount-migrate` | bex-co/beancount-io | MIT |
| 2871 | Localization | `localization` | appeeky/aso-skills | MIT |
| 2873 | Metadata Optimization | `metadata-optimization` | appeeky/aso-skills | MIT |

Notes: 2859 writes/repairs tested Beangulp bank-export importers for a local Beancount ledger. 2860 migrates finance-app exports into a verified local Beancount ledger. 2871 App Store localization/market prioritization. 2873 App Store metadata for search visibility/conversion.

## Proof / method

- Grades read from public skillsdirectory pages fetched sequentially 2027-01-01 in two halves; scores/dates exactly as shown, blank where not shown (35 title-grade-only, 12 UNVERIFIED, never invented). Zero 429/500s.
- Licenses verified from repo LICENSE files for all 31 source repos (MIT ×19, Apache-2.0 ×7, MPL-2.0 and FSL-1.1 held, 4 repos with no LICENSE file held as UNVERIFIED).
- Folder collisions checked against all 6,064 owned skill folders on disk — zero collisions for the proposed 10 (batch collisions: optimizing-gas-fees 2809 and keyword-research 2870 already owned, excluded). Catalog 6,064 rows = disk 6,064.
- Install method on approval: skill text/reference/license files only; exclude scripts/bin/hooks/MCP/executables; never execute; skip collisions; never overwrite; no keys.
- **Status: INSTALLED 10 of 10 text-only 2027-01-02 (Batch 20); landing shape is main commit + discovery CSV commit + XLSX web upload (size-forced), not yet pushed.**

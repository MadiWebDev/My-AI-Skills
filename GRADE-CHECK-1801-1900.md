# Grade-Check 1801–1900 — Report (2027-01-01, Batch 20)

Candidates 1801–1900 = ranks 2802–2907 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–19 slugs). Each public skillsdirectory page fetched sequentially in two halves; grades/scores/dates recorded exactly as shown — never invented. 35 pages showed the grade only in the page title (score/date blank); 12 pages showed no grade at all after one retry, recorded UNVERIFIED. Zero 429/500s.

## Counts

- Grades: **A 85, B 3, UNVERIFIED 12** (sum 100). Scores shown: 100/100 ×43, 96/100 ×3, 92/100 ×5, 85/100 ×1, 75/100 ×1; blank score/date on 47 rows (35 title-grade-only + 12 UNVERIFIED), never invented.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 15**, **hold 49**, **do-not-install 14**, **unverified-hold 12** (sum 100).
- DISCOVERY-BATCH-1.csv updated for 88 verified rows (`Grade-verified 2027-01-01 (Batch 20)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade20.csv` kept local (gitignored).
- Candidates grade-checked now **1,900/2,971**; installed unchanged at **6,064** (catalog 6,064 rows = 6,064 folders on disk; collision check ran against all 6,064).

## Repository concentration (honest warning)

Largest sources: LeoYeAI/agent-master-skills (27, mostly templated marketing/business variants, several paid-account) and figma/mcp-server-guide (16, official Figma MCP workflows). The proposed 10 are the distinct, no-paid-key pieces; templated/account sets are held/manual-inspection, not padded into the install list. Two folder collisions found: optimizing-gas-fees (2809, already installed Batch 19) and keyword-research (2870, already installed Batch 17).

## License / policy flags

Licenses verified from repo LICENSE files for all 31 source repos: MIT ×19, Apache-2.0 ×7, MPL-2.0 (sdi2200262/agentic-project-management, held), FSL-1.1-ALv2 (spacedriveapp/spacebot, custom/source-available, held), and **no LICENSE file** in figma/mcp-server-guide (16 rows), FreedomIntelligence/OpenClaw-Medical-Skills, op7418/logo-generator-skill, vibe-motion/skills — recorded UNVERIFIED and held. No AGPL/GPL/CC-NC found. Proposed 10 are MIT (agent-bom-compliance page states Apache-2.0; repo LICENSE is MIT).

Critical / do-not-install (14, regardless of letter grade):

- **Performing Security Testing (2812), Api Top10 (2814), Pentest (2815, A 96/100), Web Api Wstg (2816), Defi Attack Patterns (2823), Nosql Injection (2824)** — offensive/pentesting; defensive-only rule.
- **Kamino (2855, A 100/100) and Chainai (2895)** — require wallet private keys and execute real-funds transactions.
- **Active Campaign (2882, B 75/100)** — critical credential-exfiltration finding.
- **Everydata (2864), Everyinfra Ecommerce Research (2865), Web Content Fetcher (2866, Cloudflare-bypass framing), Dev Pain Finder (2875), SEO Suite (2856, site crawling + SessionStart hook + ~100 scripts)** — scraping routes.

Other findings noted, none proposed: A92/A96 medium runtime package installs (2815, 2818, 2857, 2875, 2879, 2880, 2896, 2905), B85 dependency-updater (2863, manual-inspection), B title-only Brevo Api (2894, paid account, held). Paid-key/account/repo-internal held: crypto API/RPC set (2803, 2808–2811), Figma account/MCP set (2805–2807, 2834–2849), TwinMind tokens (2813), Grida/NeMo/PortalJS repo-internal (2825, 2826, 2829, 2876, 2877), Auth0 account (2878), paid data APIs (2879, 2880), ad accounts (2883), Zapier/Make/n8n (2893), image-provider keys (2904).

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Email Parser (2804, MIT) → `email-parser`
- Ai Workflow Architect (2831, MIT) → `ai-workflow-architect`
- Sq (2851, MIT) → `sq`
- Winshun (2830, MIT) → `winshun`
- Anatomy Quiz Master (2892, MIT) → `anatomy-quiz-master`
- Compliance (2901, MIT repo / Apache-2.0 on page) → `agent-bom-compliance`

### Optional (4) — Grade A (title-grade-only, blank score/date)

- Beancount Importer Author (2859, MIT) → `beancount-importer-author`
- Beancount Migrate (2860, MIT) → `beancount-migrate`
- Localization (2871, MIT) → `localization`
- Metadata Optimization (2873, MIT) → `metadata-optimization`

All 10 proposed folders verified free against the 6,064 owned skill folders on disk (zero collisions). INSTALLED 10 of 10 text-only 2027-01-02 (Batch 20) after user approval; landing shape is main commit + discovery CSV commit + XLSX web upload (size-forced), not yet pushed.

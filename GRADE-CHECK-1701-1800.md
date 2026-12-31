# Grade-Check 1701–1800 — Report (2027-01-01, Batch 19)

Candidates 1701–1800 = ranks 2702–2801 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–18 slugs). Each public skillsdirectory page fetched sequentially; grades/scores/dates recorded exactly as shown — never invented. Extracted page text showed no security section for 24 pages, recorded UNVERIFIED (retries where noted in working notes did not change this).

## Counts

- Grades: **A 65, B 11, UNVERIFIED 24** (sum 100). Scores shown: 96/100 ×2, 93/100 ×1, 92/100 ×9, 88/100 ×5, 84/100 ×3, 76/100 ×1, 100/100 ×49; blank score/date on 30 rows (UNVERIFIED + title-grade-only), never invented.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 5**, **hold 54**, **do-not-install 7**, **unverified-hold 24** (sum 100).
- DISCOVERY-BATCH-1.csv updated for 76 verified rows (`Grade-verified 2027-01-01 (Batch 19)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade19.csv` kept local (gitignored).
- Candidates grade-checked now **1,800/2,971**; installed unchanged at **6,054** (catalog 6,054 rows = 6,054 folders on disk; collision check ran against all 6,054).

## Repository concentration (honest warning)

All 100 candidates come from one repo: jeremylongshore/tons-of-skills-marketplace — mostly templated Figma (30) and Supabase (30) workflow variants requiring Figma PATs / Supabase projects. The proposed 10 are the distinct, no-paid-key pieces; the templated sets are held/manual-inspection, not padded into the install list.

## License / policy flags

Repo license verified via GitHub: MIT for repository scaffolding/first-party tooling; each plugin carries its own license in its manifest and mirrored plugins keep upstream licenses. Page-stated licenses: MIT on most graded pages, Apache-2.0 on Patchlabs Leak Check (2764, held — external CLI clone + MCP server despite A 100/100); blank on UNVERIFIED/title-only pages, recorded UNVERIFIED. No AGPL/GPL/CC-NC/custom license found among graded pages.

Critical / do-not-install (7, regardless of letter grade):

- **Figma Hello World (2727, B 88/100), Figma Install Auth (2729, B 88/100), Find Seo Agency (2748, B 88/100), Find Web Developer (2749, B 88/100)** — critical credential exfiltration via HTTP.
- **Figma Incident Runbook (2728, B 84/100)** — medium curl/wget plus the same critical credential-exfiltration finding.
- **Supabase Debug Bundle (2776, B 76/100)** — critical downloads and executes remote scripts, plus curl/wget and runtime package installs.
- **Performing Security Testing (2765, A 100/100)** — offensive vulnerability-testing automation (SQLi/XSS/CSRF); defensive-only rule.

Other findings noted, none proposed: A92 medium runtime package installs (2715, 2757, 2773, 2774, 2777, 2781, 2785, 2792, 2796), A93 high destructive filesystem operations (2724), A96 medium curl/wget (2725, 2738), B84/B88 medium runtime installs (2771, 2779, 2797). Paid ServiceGraph API set (2746–2749), Runway paid credits (2767, 2768), Navan/Guidewire/Taskade/Webflow/QuickNode tenant workflows and Figma/Supabase account workflows held.

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Checking Owasp Compliance (2706, MIT) → ``
- Excel Dcf Modeler (2709, MIT) → ``
- Excel Variance Analyzer (2714, MIT) → ``
- Generating Executive Summary (2752, MIT) → `generating-executive-summary`
- Mapping Findings To Owasp Top10 (2758, MIT) → `mapping-findings-to-owasp-top10`
- Supabase Performance Tuning (2788, MIT) → `supabase-performance-tuning`

### Optional (4) — Grade A 100/100

- Excel Lbo Modeler (2711, MIT) → ``
- Form Logo (2751, MIT) → ``
- Ink Post (2755, MIT) → `ink-post`
- Optimizing Gas Fees (2763, MIT) → `optimizing-gas-fees`

All 10 proposed folders verified free against the 6,054 owned skill folders on disk (zero collisions). INSTALLED 10 of 10 text-only 2027-01-01 (Batch 19) after user approval; one full commit prepared, not pushed.

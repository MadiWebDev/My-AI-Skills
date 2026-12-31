# Grade-Check 1301–1400 — Report (2026-12-31, Batch 15)

Candidates 1301–1400 = ranks 2264–2371 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–14 slugs). Each public skillsdirectory page fetched sequentially in two halves; zero 429/500 hits, no retries needed. Grades/scores/dates recorded exactly as shown; blank where the fetched page text showed a title grade only or no grade — never invented.

## Counts

- Grades: **A 82, B 5, F 1, UNVERIFIED 12** (sum 100; no C/D). Scores shown: 100/100 ×48, 96/100 ×5, 92/100 ×2, 88/100 ×1, 84/100 ×1, 75/100 ×2; 29 rows title-grade only (no score/date in fetched text), 12 no grade shown.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 24**, **hold 40**, **do-not-install 16**, **unverified-hold 10** (sum 100; 2 UNVERIFIED rows are do-not-install on content: 2279, 2318).
- DISCOVERY-BATCH-1.csv updated for 88 verified rows (`Grade-verified 2026-12-31 (Batch 15)`); row count unchanged; backup `DISCOVERY-BATCH-1.pre-grade15.csv` kept local (gitignored).
- Candidates grade-checked now **1,400/2,971**; installed unchanged at 6,012.

## Repository concentration (honest warning)

OpenSenseNova/SenseNova-Skills 20, scenario-labs/skills 13, internet-court/internet-court-skill 12, browser-act/skills 9, brycewang-stanford/Auto-Empirical-Research-Skills 8, rlaope/oh-my-hermes 5, tech-leads-club/agent-skills 4, midudev/autoskills 4, dotnet/skills 3, fengshao1227/ccg-workflow 3, and 19 more across 17 repos (27 total). All scenario-labs entries need a paid MCP; all browser-act entries are scraping; all brycewang entries are CC BY-SA; internet-court entries are vendored with per-skill licenses unverified.

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub (2026-12-31, 27 repos): MIT ×16, Apache-2.0 ×5 (incl. modstart-lib/aigcpanel). Held on license: midudev/autoskills CC BY-NC 4.0 (2287–2290), MaterializeInc/materialize BSL 1.1 (2306), JimmyLv/BibiGPT-v1 GPL-3.0 (2320), brycewang-stanford CC BY-SA 4.0 (2364–2371), fleetdm/fleet mixed MIT/CC BY-SA/ee terms (2266), internet-court MIT only for own parts with vendored per-skill licenses unverified (2269–2280), tech-leads-club SKILL.md content CC-BY-4.0 (2281, 2283–2285).

Critical / do-not-install (16, regardless of letter grade):

- **Indeed Job Search (2316, B 75/100)** and **Taobao Keyword Search (2317, B 75/100)** — critical finding: sends environment variables or credentials to an external URL.
- **Academic Paper Search (2364, B 88/100)** — critical finding: downloads and executes remote scripts.
- **Deskcomm Instalar (2363, Grade F)** — curl pipe-to-shell VPS installer asking for service_role/API keys and a WhatsApp session.
- **Llm Redteam (2360, A 100/100)** — offensive attack corpus (jailbreak/DAN, prompt leak, exfil beacons); defensive-only rule.
- **Browser-act set (2311–2315, 2318, 2319)** — ecommerce/job/WeChat scraping, captcha solving, API keys, despite A grades.
- **Web Template Capture (2279)**, **Chrome DevTools (2281)** — logged-in page capture / MCP browser automation with evaluate_script.
- **Provider Oracles (2296)** — watermark-oracle checks with authenticated Chrome and proxy routing. **Sn Search Finance (2354)** — finance scraping with keys/cookies.

Medium findings noted: New Icon (2266, A 92), Openserv Launch (2276, A 96), Publication Chart Skill (2322, A 92), Sn Image Base (2351, A 96), Sn Search Finance (2354, A 96), Akshare Finance Data (2365, A 96), Data Fetcher (2367, A 96) — runtime package installs; Ai Sdk (2320, B 84) curl/wget + installs. Only Publication Chart Skill is proposed, text-only with its script excluded.

Paid keys / account actions / repo-internal held: internet-court web3 set (2269–2280, wallet private keys, x402, paid APIs), Cloudflare Deploy (2283), Publish (2305), Ezbookkeeping (2310), scenario-labs paid MCP set (2323–2336), SenseNova image/PPT internals (2351–2353), Skilldoc (2362), plus license-held items above.

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Omh Finance Analysis (2291, rlaope/oh-my-hermes, MIT) → `omh-finance-analysis`
- Technology Selection (2299, dotnet/skills, MIT) → `technology-selection`
- Generate2dsprite (2307, 0x0funky/agent-sprite-forge, MIT) → `generate2dsprite`
- Get Prompt From Image (2309, wuyoscar/GPT-Image2-Skill, MIT) → `get-prompt-from-image`
- Missing Value Handling (2340, OpenSenseNova/SenseNova-Skills, MIT) → `missing-value-handling`
- Verify Security (2359, fengshao1227/ccg-workflow, MIT, defensive) → `verify-security`

### Optional (4)

- Feast User Guide (2268, feast-dev/feast, Apache-2.0, title-grade A) → `feast-user-guide`
- Dump Collect (2298, dotnet/skills, MIT, title-grade A) → `dump-collect`
- Publication Chart Skill (2322, Galaxy-Dawn/claude-scholar, MIT, A 92/100) → `publication-chart-skill`
- Outlier Coloring (2343, OpenSenseNova/SenseNova-Skills, MIT, A 100/100) → `outlier-coloring`

All 10 proposed folders verified free against the 6,012 owned skill folders (zero collisions). Nothing installed or pushed yet — awaiting user approval. See PROPOSED-INSTALL-BATCH-15.md.

**Install outcome 2026-12-31:** all 10 proposed skills installed text-only (6,012 → 6,022), zero overwrites.

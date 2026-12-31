# Grade-Check 1401–1500 — Report (2026-12-31, Batch 16)

Candidates 1401–1500 = ranks 2372–2478 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–15 slugs). Each public skillsdirectory page fetched sequentially; zero 429/500 hits, no retries needed. Grades/scores/dates recorded exactly as shown — never invented.

## Counts

- Grades: **A 97, B 3** (sum 100; no C/D/F/UNVERIFIED). Scores shown: 100/100 ×88, 96/100 ×4, 93/100 ×1, 92/100 ×4, 84/100 ×1, 75/100 ×2.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 20**, **hold 64**, **do-not-install 6** (sum 100).
- DISCOVERY-BATCH-1.csv updated for 100 verified rows (`Grade-verified 2026-12-31 (Batch 16)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade16.csv` kept local (gitignored).
- Candidates grade-checked now **1,500/2,971**; installed unchanged at 6,022.

## Repository concentration (honest warning)

CyberStrikeus/CyberStrike 43, brycewang-stanford/Auto-Empirical-Research-Skills 12, metalbear-co/mirrord 10, zebbern/claude-code-guide 8, Orkas-AI/Orkas 5, ZJU-REAL/Easel 4, charlie947/social-media-skills 4, focus-creative-games/luban 4, SolaceProducts/solace-agent-mesh 3, and 7 singles (16 repos total). All CyberStrike entries are AGPL-3.0; all brycewang entries are CC BY-SA 4.0 — both license-held despite A grades.

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub (2026-12-31, 16 repos): MIT ×9, Apache-2.0 ×1 (ZJU-REAL/Easel). Held on license: CyberStrikeus/CyberStrike AGPL-3.0 (2436–2478), OpenBMB/PilotDeck AGPL-3.0 (2418), brycewang-stanford CC BY-SA 4.0 (2372–2383), SolaceProducts Business Source License (2419–2421), dramaclaw Elastic-2.0 (2413), sandbox-quantum Apache-2.0 + Commons Clause (2385).

Critical / do-not-install (6, regardless of letter grade):

- **Mirrord Ci (2401, B 84/100)** — critical: accesses sensitive system/user directories; medium curl/wget.
- **Mirrord Config (2402, B 75/100)** — critical: accesses sensitive system/user directories.
- **Mirrord Db Branching (2408, B 75/100)** — critical: sends environment variables or credentials to an external URL.
- **Skill Toutiao Publisher (2396)** and **Skill Zhihu Answer (2397)** — Playwright browser automation with logged-in publishing, despite A 100/100.
- **Extract Design (2411, A 96/100)** — extracts design language from arbitrary website URLs (scraping route).

Other findings noted: Mirrord Quickstart (2405, A 96) and Selfhost (2422, A 92) curl/wget; Enter Services (2410, A 92), Database Scout (2425, A 92), Sql Insight (2429, A 92), R2 Upload (2427, A 96), Secure Code Review (2428, A 96) runtime package installs; Code Vuln Audit (2424, A 93) high hardcoded-key patterns — manual-inspection, none proposed.

Paid keys / account actions / repo-internal held: Cloudflare manager (2385), Enter Services auth/billing Worker (2410), Selfhost Cloudflare deploy (2422), R2 Upload storage keys (2427), plus license-held items above.

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Skill Hook Generator (2395, ZJU-REAL/Easel, Apache-2.0) → `skill-hook-generator`
- Build With Tinybase (2412, tinyplex/tinybase, MIT) → `build-with-tinybase`
- Gemini Carousel (2414, charlie947/social-media-skills, MIT) → `gemini-carousel`
- Authentication Patterns (2423, zebbern/claude-code-guide, MIT) → `authentication-patterns`
- Luban Schema Design (2434, focus-creative-games/luban, MIT) → `luban-schema-design`
- Mirrord Kafka (2403, metalbear-co/mirrord, MIT) → `mirrord-kafka`

### Optional (4) — Grade A 100/100

- Gemini Infographic (2415, charlie947/social-media-skills, MIT) → `gemini-infographic`
- Mirrord Temporal (2406, metalbear-co/mirrord, MIT) → `mirrord-temporal`
- Luban Validator (2435, focus-creative-games/luban, MIT) → `luban-validator`
- Test Suite Architect (2430, zebbern/claude-code-guide, MIT) → `test-suite-architect`

All 10 proposed folders verified free against the 6,022 owned skill folders (zero collisions). INSTALLED 10 of 10 text-only 2026-12-31 after user approval (6,022 → 6,032), zero overwrites, nothing executed. See PROPOSED-INSTALL-BATCH-16.md.

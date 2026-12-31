# Proposed Install Batch 16 — 10 skills (2026-12-31, INSTALLED)

Grade-check of candidates 1401–1500 (ranks 2372–2478): A 97, B 3. Proposed below: 10 distinct-capability skills, all Grade A 100/100, MIT/Apache-2.0, zero folder collisions, to be installed text-only (bundled scripts excluded). The list is **not padded** with license-held (AGPL-3.0, CC BY-SA 4.0, Business Source License, Elastic-2.0, Commons Clause), browser-automation/login, scraping, critical-finding, account-action, or repo-internal skills — 61 of the 100 were license-held alone.

## Core (6) — Grade A 100/100, distinct

| Rank | Skill | Folder | Repository | License |
|---|---|---|---|---|
| 2395 | Skill Hook Generator | `skill-hook-generator` | ZJU-REAL/Easel | Apache-2.0 |
| 2412 | Build With Tinybase | `build-with-tinybase` | tinyplex/tinybase | MIT |
| 2414 | Gemini Carousel | `gemini-carousel` | charlie947/social-media-skills | MIT |
| 2423 | Authentication Patterns | `authentication-patterns` | zebbern/claude-code-guide | MIT |
| 2434 | Luban Schema Design | `luban-schema-design` | focus-creative-games/luban | MIT |
| 2403 | Mirrord Kafka | `mirrord-kafka` | metalbear-co/mirrord | MIT |

Notes: 2395 generates hook variants with verified formulas and length checks. 2412 scaffolds reactive local-first TinyBase apps. 2414 branded LinkedIn carousel prompts from source content. 2423 session vs JWT vs OAuth selection and auth security checklist. 2434 Luban game-config schema design (beans/enums/polymorphism). 2403 mirrord Operator Kafka queue splitting config.

## Optional (4) — Grade A 100/100

| Rank | Skill | Folder | Repository | License |
|---|---|---|---|---|
| 2415 | Gemini Infographic | `gemini-infographic` | charlie947/social-media-skills | MIT |
| 2406 | Mirrord Temporal | `mirrord-temporal` | metalbear-co/mirrord | MIT |
| 2435 | Luban Validator | `luban-validator` | focus-creative-games/luban | MIT |
| 2430 | Test Suite Architect | `test-suite-architect` | zebbern/claude-code-guide | MIT |

Notes: 2415 hand-drawn whiteboard infographic prompts. 2406 mirrord Temporal task-queue splitting config. 2435 Luban field validators (ref/range/regex/set). 2430 QA test strategy and test-case design.

## Proof / method

- Selection: DISCOVERY-BATCH-1.csv, Already Owned = No, Rank order, excluding slugs in the 14 earlier GRADE-CHECK CSVs → ranks 2372–2478.
- Each skillsdirectory page fetched sequentially; zero 429/500 hits. Grades/scores/dates copied exactly; all 100 rows verified, none UNVERIFIED.
- Licenses verified from source-repo LICENSE files via GitHub (16 repos): MIT ×9, Apache-2.0 ×1; AGPL-3.0 (×2 repos), CC BY-SA 4.0, Business Source License, Elastic-2.0, and Apache-2.0 + Commons Clause held.
- Zero-collision proof: all 10 proposed folder names checked against the `~/workspace/custom-skills` listing (6,022 owned skill folders) on 2026-12-31 — all absent. Re-check at install time.
- Install rule if approved: text-only (SKILL.md + references/assets/templates + LICENSE), exclude scripts/bin/hooks/MCP/package/agents files, nothing executed, no keys, one batch, counts verified before/after — same as Batches 3–15. If any source repo triggers the security execution-risk check on clone, stop and ask for a fresh explicit yes naming that repo.

## Not proposed — reasons (summary)

- Manual-inspection (20): Orkas repo-internal set (2387–2392), Data Report folder collision (2394), remaining mirrord cluster skills (2400, 2404, 2405, 2407, 2409), Pinned Comment (2416), Profile Optimizer overlap (2417), Code Vuln Audit high finding (2424), Database Scout (2425), Nextjs Developer overlap (2426), Secure Code Review (2428), Sql Insight (2429), Luban Excel Fill/Add Table (2432, 2433).
- Hold (64): AGPL-3.0 CyberStrike set (2436–2478) and Spreadsheets (2418), CC BY-SA brycewang set (2372–2383), Business Source License Solace set (2419–2421), Elastic-2.0 Workflows (2413), Commons Clause Cloudflare (2385), account/repo-internal Enter Services (2410), Selfhost (2422), R2 Upload (2427).
- Do-not-install (6): critical-finding Mirrord Ci/Config/Db Branching (2401, 2402, 2408), logged-in Playwright publishers (2396, 2397), Extract Design scraping (2411).

**Status: INSTALLED 10 of 10 text-only 2026-12-31** (6,022 → 6,032), zero collisions/overwrites, scripts/agents files excluded (3 files: build-with-tinybase agents/openai.yaml, test-suite-architect scripts/calculate_metrics.py + scripts/init_qa_project.py; its bundled LICENSE replaced by repo-root LICENSE), 40 text/license files installed, nothing executed. Skill-search: mirrord-kafka #1, authentication-patterns #1, skill-hook-generator #2.

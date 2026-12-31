# Grade-Check 1201–1300 — Report (2026-12-31, Batch 14)

Candidates 1201–1300 = ranks 2157–2263 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–13 slugs). Each public skillsdirectory page fetched sequentially in two halves; zero 429/500 hits, no retries needed. Grades/scores/dates recorded exactly as shown; blank where the fetched page text showed a title grade only or no grade — never invented.

## Counts

- Grades: **A 90, F 1, UNVERIFIED 9** (sum 100; no B/C/D). Scores shown: 100/100 ×62, 92/100 ×3, 25/100 ×1; 25 rows title-grade only (no score/date in fetched text), 9 no grade shown.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 23**, **hold 52**, **do-not-install 6**, **unverified-hold 9** (sum 100).
- DISCOVERY-BATCH-1.csv updated for 91 verified rows (`Grade-verified 2026-12-31 (Batch 14)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade14.csv` kept local (gitignored).
- Candidates grade-checked now **1,300/2,971**; installed unchanged at 6,002.

## Repository concentration (honest warning)

digoal/blog 18, BuilderIO/agent-native 10, Jakeschincariol/youtube-agent-skill 9, vudovn/ag-kit 8, ariga/atlas 6, ai-dynamo/dynamo 6, n8n-io/nod 6, Devin-AXIS/iPolloWork 5, nexu-io/opengame 4, Hithink-Tech-Org/Financial-API 4, and 24 more across 18 repos (28 total). All digoal entries are GPL-2.0 license-held; BuilderIO entries are mostly repo-internal/hosted-MCP workflows; iPolloWork entries are custom-license held.

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub (2026-12-31, 28 repos): MIT ×13, Apache-2.0 ×9. Held on license: lollipopkit ServerBox/flutter_server_box AGPL-3.0 (2158, 2170), digoal/blog GPL-2.0 (2188–2205), yang0/handraw-style MIT + attribution-requirement custom condition (2171, 2173), Jakubantalik/transitions.dev custom license (2208), FlorianBruniaux CC BY-SA 4.0 (2250), Devin-AXIS/iPolloWork Source Available License 1.0 with noncommercial limits (2253–2257).

Critical / do-not-install (6, regardless of letter grade):

- **Indirect Injection Detection (2233, Grade F 25/100)** — 3 critical findings: 'ignore previous instructions' pattern and system-message impersonation (×2). Defensive intent does not override the critical findings.
- **K Schoollunch Menu (2206, Grade A 100/100)** — remote CLI stub; page fetch failed prompt-injection and execution-risk checks. Held as do-not-install despite the A grade.
- **Yt Viral (2167)** — yt-dlp reference in workflow. **Transcript Intelligence (2168)**, **Tweet Style Importer (2172)**, **Google Maps Scraper (2174)** — scraping / lead-contact extraction.

Medium findings noted: Atlas Spanner (2176, A 92/100, curl/wget download), BuilderIO Qa (2248, A 92/100, installs packages at runtime), Clickclack (2251, A 92/100, curl/wget download) — all held/manual, none proposed.

Paid keys / account actions / repo-internal held: Atlas login/ADC/operator cloud workflows (2176, 2178, 2179, 2181), Dynamo cluster/docs workflows (2182, 2184, 2186), GetStream router-internal security (2210), shopping purchases (2226), OpenGame/OpenMotion install/MCP routing (2230–2232), Hithink paid financial-data API/CLI/MCP (2236–2239), BuilderIO agent-native internal/hosted workflows (2240, 2241, 2243, 2244, 2246–2249), steipete ops/registrar (2251, 2252), plus license-held items above.

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Yt Chapters (2160, Jakeschincariol/youtube-agent-skill, MIT) → `yt-chapters`
- Yt Package (2162, Jakeschincariol/youtube-agent-skill, MIT) → `yt-package`
- Yt Retention (2164, Jakeschincariol/youtube-agent-skill, MIT) → `yt-retention`
- Atlas Postgres (2180, ariga/atlas, Apache-2.0) → `atlas-postgres`
- Memory Rag Poisoning Detection (2234, Tencent/AI-Infra-Guard, Apache-2.0, defensive) → `memory-rag-poisoning-detection`
- Owasp Asi (2235, Tencent/AI-Infra-Guard, Apache-2.0, defensive) → `owasp-asi`

### Optional (4)

- Logo Design (2175, kaankiziltug/logo-design-skill, MIT, title-grade A) → `logo-design`
- Atlas Clickhouse (2177, ariga/atlas, Apache-2.0, A 100/100) → `atlas-clickhouse`
- Character Refs (2228, eternityspring/shuohao-skills, Apache-2.0, A 100/100) → `character-refs`
- Design Tokens (2242, BuilderIO/agent-native, MIT, A 100/100) → `design-tokens`

All 10 proposed folders verified free against the 6,002 owned skill folders (zero collisions). Nothing installed or pushed yet — awaiting user approval. See PROPOSED-INSTALL-BATCH-14.md.

**Install outcome 2026-12-31:** all 10 proposed skills installed text-only (6,002 → 6,012), zero overwrites.

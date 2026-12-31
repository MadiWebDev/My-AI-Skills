# Grade-Check 501–600 — Report (2026-12-31, Batch 7)

Candidates 501–600 = ranks 847–1464 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–6 slugs). Each public skillsdirectory page fetched sequentially; zero 429 rate-limit hits, zero fetch failures. Grades/scores/dates recorded exactly as shown — blank where the page showed the letter in the title only; never invented.

## Counts

- Grades: **A 84, B 0, C 0, D 0, F 0, UNVERIFIED 16** (sum 100). Scores shown: 100/100 ×52, 96/100 ×2 (1410, 1415), 92/100 ×1 (1449); 29 title-only A grades with blank score/date.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 19**, **hold 51**, **do-not-install 4**, **unverified-hold 16** (sum 100).
- UNVERIFIED (no grade anywhere on page): 852, 853, 1363, 1382, 1383, 1385, 1387, 1393, 1403, 1421, 1426, 1451, 1456, 1459, 1460, 1461.
- DISCOVERY-BATCH-1.csv updated for the 84 verified rows only (`Grade-verified 2026-12-31 (Batch 7)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade7.csv` kept local (gitignored).
- Candidates grade-checked now **600/2,971**; installed unchanged at 5,933.

## Repository concentration (honest warning)

github/awesome-copilot 18, sickn33/agentic-awesome-skills 10, wshobson/agents 10, BMAD-METHOD 7, streamlit 7, HKUDS/Vibe-Trading 7, cherry-studio 5, prisma/orm 4, serverless 4, ccxt 4, and 1–3 each from 15 more repos (25 total). Most non-collection entries are repo-internal contributor/test/doc workflows or framework-bound skills — held, not proposed. That is why hold (51) is the largest verdict bucket this batch.

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub (2026-12-31): MIT — BMAD-METHOD, sickn33 (both repos), cypress, nanobot, OpenMAIC, CowAgent, LibreChat, claude-howto, cli/cli, ccxt, reverse-skill, meteor, Vibe-Trading, wshobson/agents, awesome-copilot; Apache-2.0 — agent-browser, prisma/orm, streamlit, gradio.

Held on license regardless of grade (13 verified + 2 unverified):

- **CherryHQ/cherry-studio = AGPL-3.0** — 1352, 1354, 1355, 1361, 1362 held.
- **abhigyanpatwari/GitNexus = PolyForm Noncommercial 1.0.0** — 1368, 1369 held (1369 is defensive taint analysis, but noncommercial license = policy hold).
- **serverless/serverless = custom customer agreement** (LICENSE file is a 1-line pointer to a commercial agreement PDF) — 1388, 1389, 1390 held; 1387 unverified.
- **getsentry/sentry = FSL-1.1-Apache-2.0** (Functional Source License) — 1394, 1396 held; 1393 unverified.
- **chatboxai/chatbox = GPL-3.0** — 1444 held.

Do-not-install (4): Electron (847, agent-browser desktop automation), Citrel Url To Markdown (981, hosted URL reader/scraping-adjacent), Social Media Intelligence (1415, scrapes X/Telegram/Discord/Reddit), Yfinance (1416, scrapes Yahoo endpoints). Competition K8s Control Plane (1403) is UNVERIFIED and CTF/offensive — do-not-install regardless of any future grade.

Paid keys / credentials held: Summarize (1366), CowAgent Image Generation (1370, bundled script), CCXT Python/TypeScript (1397/1398, exchange keys), Vibe-Trading Agent (1410, bundled scripts + tokens), Brand Landingpage (1441, Stitch key), Arize (1448), AWS set (1449, 1450, 1452, 1453, 1454).

## Recommended installs (Grade A 100/100, distinct, text-only, MIT)

### Core (6)

- Claude Defender (987, sickn33/agentic-awesome-skills) → `claude-defender`
- Culture Index (1357, sickn33/antigravity-awesome-skills) → `culture-index`
- Ai Debt Detector (1419, wshobson/agents) → `ai-debt-detector`
- Batch Files (1455, github/awesome-copilot) → `batch-files`
- Chromium Tab Visibility (1457, github/awesome-copilot) → `chromium-tab-visibility`
- Efcore D2 Db Diagram (1464, github/awesome-copilot) → `efcore-d2-db-diagram`

### Optional (4)

- 2D Games (857, sickn33/agentic-awesome-skills) → `2d-games`
- Connectivity Triage (1422, wshobson/agents, macOS-specific) → `connectivity-triage`
- Team Communication Protocols (1437, wshobson/agents) → `team-communication-protocols`
- Code Exemplars Blueprint Generator (1458, github/awesome-copilot) → `code-exemplars-blueprint-generator`

All 10 proposed folders verified free against the 5,933 owned skill folders (zero collisions). Update 2026-12-31: 9 of 10 installed text-only after user approval (incl. explicit blocked-repo yes for github/awesome-copilot and wshobson/agents), counts 5,933 → 5,942; culture-index removed upstream, not installed, no substitute. See PROPOSED-INSTALL-BATCH-7.md.

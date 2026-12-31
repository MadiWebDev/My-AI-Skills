# Grade-Check 1101–1200 — Report (2026-12-31, Batch 13)

Candidates 1101–1200 = ranks 2045–2156 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–12 slugs). Each public skillsdirectory page fetched sequentially; no 429 rate-limit hits reported. Grades/scores/dates recorded exactly as shown; blank where the fetched page text showed a title grade only or no grade — never invented.

## Counts

- Grades: **A 77, B 4, C 2, D 3, F 1, UNVERIFIED 13** (sum 100). Scores shown: 100/100 ×36, 96/100 ×8, 92/100 ×1, 88/100 ×1, 84/100 ×1, 77/100 ×1, 59/100 ×1, 50/100 ×1; 37 rows title-grade only (no score/date in fetched text), 13 no grade shown.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 26**, **hold 39**, **do-not-install 14**, **unverified-hold 11** (sum 100).
- DISCOVERY-BATCH-1.csv updated for 87 verified rows (`Grade-verified 2026-12-31 (Batch 13)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade13.csv` kept local (gitignored).
- Candidates grade-checked now **1,200/2,971**; installed unchanged at 5,992.

## Repository concentration (honest warning)

MengTo/Skills 16, anbeime/skill 9, Orchestra-Research/AI-Research-SKILLs 8, SnailSploit/Claude-Red 7, Jeffallan/claude-skills 5, MiniMax-AI/MiniMax-H3 5, superdesigndev/treg 5, and 45 more across 33 repos (40 total). Most MengTo entries are personal video-workflow skills overlapping owned skills; all Claude-Red entries are offensive and rejected; anbeime/MiniMax/treg entries are license-held (below).

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub (2026-12-31, 40 repos): MIT ×21, Apache-2.0 ×10 (incl. unoplatform License.md). Held on license: Arize-ai/phoenix Elastic License 2.0 (2050), MiniMax-AI/MiniMax-H3 Community License custom, no root LICENSE file (2051–2055), jxxghp/MoviePilot GPL-3.0 (2056), PopostAI/popost Apache + additional terms (2086), dontbesilent2025/dbskill custom all-rights-reserved (2090), superdesigndev/treg Apache + additional terms (2096–2101), holaboss-ai/holaOS Modified Apache-2.0 (2107), anbeime/skill CC BY-NC 4.0 (2126–2134), mdiri-ai/SoduWork MIT + NO CLAUDE custom (2139), Ryze-AI-Adgent/marketing-engineering-skills no root LICENSE — UNVERIFIED (2140). No AGPL holds this batch.

Critical findings (do-not-install regardless of letter grade):

- **Prompt Guard (2065, Grade D 59/100)** — critical 'ignore previous instructions' pattern (×2) and impersonates system messages to override safety constraints; medium installs packages at runtime.
- **Review Analysis (2101, Grade B 88/100)** — critical 'ignore previous instructions' pattern.
- **Offensive Toctou (2119, Grade D 50/100)** — critical accesses sensitive system/user directories (×2).

Do-not-install (14): offensive Claude-Red set (2113–2119, incl. Grade F Offensive K8s Attacks and Grade C Offensive Sqli), critical-finding Prompt Guard (2065) and Review Analysis (2101), social-data scraping (2090, also license-held), Doomscroll social scraping (2098), Pinchtab browser automation/stealth scoring (2137, 2138), Cloudflare Browser automation (2144).

Paid keys / credentials / account actions / repo-internal held: Phoenix PXI tests (2050), Popost social accounts (2086), Omnigent Docker stack (2089), keyword-research MCP data (2091), YouTube/Google ad accounts (2093, 2104, 2105), Cindy cloud instance (2094), treg compare pages (2097), Portrait Clone (2099, Grade C), Hugging Face Jobs paid cloud (2102), Hive image generation (2112), OpenShorts YouTube download/publishing (2120, 2121), Google Cloud product-search/virtual-tryon (2123, 2124), Bifrost E2E tests (2135), social Posts research (2136), Uno docs build (2141), Cloudflare computer index/debug (2142, 2143), firstmate project management (2152), Mailflare deploy (2153), plus license-held items above.

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Playwright Recording Processor (2045, Jeffallan/claude-skills, MIT) → `playwright-recording-processor`
- System Design Architect (2058, AkashSingh3031/The-Complete-FAANG-Preparation, MIT) → `system-design-architect`
- Neoclassical Ledger Ui (2077, MengTo/Skills, MIT) → `neoclassical-ledger-ui`
- Open Pencil (2095, open-pencil/open-pencil, MIT) → `open-pencil`
- Game Research Websearch (2145, rehan-remade/universal-modder, MIT) → `game-research-websearch`
- Convex Agent (2155, openclaw/clawhub, MIT) → `convex-agent`

### Optional (4)

- Kubescape Scan (2087, kubescape/kubescape, Apache-2.0) → `kubescape-scan`
- Generate 2D Map (2110, 0x0funky/agent-sprite-forge, MIT) → `generate-2d-map`
- Xberg Chunking (2147, xberg-io/xberg, MIT) → `xberg-chunking`
- Convex Suggest (2156, openclaw/clawhub, MIT) → `convex-suggest`

All 10 proposed folders verified free against the 5,992 owned skill folders (zero collisions). Nothing installed or pushed yet — awaiting user approval. See PROPOSED-INSTALL-BATCH-13.md.

**Install outcome 2026-12-31:** all 10 proposed skills installed text-only (5,992 → 6,002), zero overwrites.

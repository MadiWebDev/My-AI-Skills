# Proposed Install Batch 14 — 10 skills (2026-12-31, INSTALLED 10 of 10)

Grade-check of candidates 1201–1300 (ranks 2157–2263): A 90, F 1, UNVERIFIED 9. Proposed below: 10 distinct-capability skills, Grade A (core 6 at 100/100; optional Logo Design is title-grade A with no score shown), MIT/Apache-2.0, zero folder collisions, to be installed text-only (bundled scripts/bin excluded). The list is **not padded** with offensive, scraping, yt-dlp, paid-key, account-action, repo-internal, or license-held (AGPL-3.0, GPL-2.0, CC BY-SA, custom/source-available, attribution-condition) skills.

## Core (6) — Grade A 100/100, distinct

| Rank | Skill | Folder | Repository | License |
|---|---|---|---|---|
| 2160 | Yt Chapters | `yt-chapters` | Jakeschincariol/youtube-agent-skill | MIT |
| 2162 | Yt Package | `yt-package` | Jakeschincariol/youtube-agent-skill | MIT |
| 2164 | Yt Retention | `yt-retention` | Jakeschincariol/youtube-agent-skill | MIT |
| 2180 | Atlas Postgres | `atlas-postgres` | ariga/atlas | Apache-2.0 |
| 2234 | Memory Rag Poisoning Detection | `memory-rag-poisoning-detection` | Tencent/AI-Infra-Guard | Apache-2.0 |
| 2235 | Owasp Asi | `owasp-asi` | Tencent/AI-Infra-Guard | Apache-2.0 |

Notes: 2160 writes YouTube chapters from a transcript, validated against YouTube's rendering rules. 2162 lints title+thumbnail as one pairing (truncation/duplication/vagueness). 2164 reads a YouTube Studio retention export and finds where viewers leave. 2180 PostgreSQL specifics for Atlas schema-as-code (dev database, extensions, RLS, sequences). 2234 defensive detection of persistent-memory/RAG poisoning via dialogue testing. 2235 OWASP Top 10 for Agentic Applications 2026 (ASI) classification framework.

## Optional (4)

| Rank | Skill | Folder | Repository | License |
|---|---|---|---|---|
| 2175 | Logo Design | `logo-design` | kaankiziltug/logo-design-skill | MIT |
| 2177 | Atlas Clickhouse | `atlas-clickhouse` | ariga/atlas | Apache-2.0 |
| 2228 | Character Refs | `character-refs` | eternityspring/shuohao-skills | Apache-2.0 |
| 2242 | Design Tokens | `design-tokens` | BuilderIO/agent-native | MIT |

Notes: 2175 logo/brand-mark design from brief to production files (title-grade A). 2177 ClickHouse specifics for Atlas (login-only driver, cluster mode, table engines). 2228 layered character reference-sheet generation from a one-paragraph description, anchor-image based. 2242 read/import/preview/edit design tokens (CSS variables, DTCG files, Figma styles).

## Proof / method

- Selection: DISCOVERY-BATCH-1.csv, Already Owned = No, Rank order, excluding slugs in the 12 earlier GRADE-CHECK CSVs → ranks 2157–2263.
- Each skillsdirectory page fetched sequentially in two halves; zero 429/500 hits. Grades/scores/dates copied exactly; 25 title-grade-only rows have blank score/date, 9 UNVERIFIED where no grade was shown.
- Licenses verified from source-repo LICENSE files via GitHub (28 repos): MIT ×13, Apache-2.0 ×9; AGPL-3.0, GPL-2.0, CC BY-SA 4.0, iPolloWork Source Available, Transitions.dev custom, and yang0 MIT+attribution held.
- Zero-collision proof: all 10 proposed folder names checked against the `~/workspace/custom-skills` listing (6,002 owned skill folders) on 2026-12-31 — all absent. Re-check at install time.
- Install rule if approved: text-only (SKILL.md + references/assets/templates + LICENSE), exclude scripts/bin/hooks/MCP/package/agents files, nothing executed, no keys, one batch, counts verified before/after — same as Batches 3–13. If any source repo triggers the security execution-risk check on clone, stop and ask for a fresh explicit yes naming that repo.

## Not proposed — reasons (summary)

- Manual-inspection (23): remaining YouTube creator skills, vudovn game/expert generics (2211 folder already owned), n8n finance/ops overlaps, Seedance language variants, ccpm/real-sound/docker-in-machine script-adjacent skills.
- Hold (52): license-held AGPL-3.0 (2158, 2170), GPL-2.0 (2188–2205 A-graded), attribution-condition (2171, 2173), Transitions.dev custom (2208), CC BY-SA (2250), iPolloWork source-available (2253–2257); paid keys/account/deploy (2176, 2178, 2179, 2181, 2226, 2236–2239, 2251, 2252); repo-internal/hosted workflows (2182, 2184, 2186, 2210, 2230–2232, 2240, 2241, 2243, 2244, 2246–2249).
- Do-not-install (6): Grade F critical-finding Indirect Injection Detection (2233), remote-CLI-stub K Schoollunch Menu (2206), yt-dlp Yt Viral (2167), scraping Transcript Intelligence (2168), Tweet Style Importer (2172), Google Maps Scraper (2174).
- Unverified-hold (9): 2157, 2183, 2185, 2187, 2197, 2199, 2202, 2227, 2245 — no grade shown in fetched page text.

**Status: INSTALLED 10 of 10 text-only 2026-12-31** (6,002 → 6,012), zero collisions/overwrites, scripts/bin/hooks/MCP/agents/package/media/asset-library files excluded (1,456 files: yt-*.py x3, logo-design scripts/*.py + assets/library SVG/JSON/HTML, character-refs scripts/*.mjs + report.webp), nothing executed.

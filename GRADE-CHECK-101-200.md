# Grade-Check 101–200 — Report (2026-12-30, Batch 3)

Next 100 not-owned Discovery Batch 1 candidates in Rank order (ranks 292–412, excluding the 100 already grade-checked in Batch 2). Pages fetched **sequentially with polite delays — zero 429 rate-limit hits** this time (Batch 2 parallel fetching caused 25). Nothing installed, downloaded or executed.

## Counts

- Grades: **A 85 · B 9 · C 0 · D 0 · F 0 · UNVERIFIED 6** (sum 100)
- A scores: 58× 100/100, 6× 96/100, 2× 92/100, 19× letter-in-title only (score/scan date not in fetched text — blank in CSV, never invented)
- Verdicts: **approve 9 · eligible after manual inspection 25 · hold 45 · do-not-install-by-default 15 · unverified-hold 6** (sum 100)
- UNVERIFIED 6: grade/security section absent from fetched page text (not rate-limited): Research Decision Room, Agentdb Memory Patterns, Agentdb Vector Search, Ruview Advanced Sensing, V3 Core Implementation, Ragflow Python Sdk.
- Install commands mostly Pro-gated ("not shown"); licenses verified from each source repo LICENSE via GitHub.

## Repository concentration (honest warning)

- OpenMontageInc/OpenMontage: 31
- nexu-io/open-design: 27
- ruvnet/RuView: 13
- cheaper-inference/OmniRoute: 8
- koala73/worldmonitor: 4
- infiniflow/ragflow: 4
- storybookjs/storybook: 4
- OpenHands/OpenHands: 2
- rtk-ai/rtk: 2
- pingdotgg/t3code: 1
- KnowifyLab/Understand-Anything: 1
- Egonex-AI/Understand-Anything: 1
- datawhalechina/hello-agents: 1
- cloudflare/security-audit-skill: 1

Top 3 repos = 71 of 100 (OpenMontage 31 + open-design 27 + RuView 13). Stars are repository-level, not skill quality.

## License flags (why many Grade-A skills are NOT proposed)

- **OpenMontage (31) and worldmonitor (4): AGPL-3.0** — copyleft; held (C), same treatment as VoiceStudio in Batch 2. Several also need paid provider keys.
- **hello-agents Paper Innovation Designer: CC BY-NC-SA 4.0** — noncommercial; held for a commercial-products owner.
- Rest MIT/Apache-2.0.

## Category spread

- B - Python / TypeScript / React / Next.js: 17
- A - AI Agents / MCP / RAG / Prompt Engineering: 17
- C - Testing / Playwright / Debugging / Code Review: 14
- F - Image Generation / Midjourney / ComfyUI / Logo Design: 13
- G - Video Generation / Animation / YouTube: 11
- K - Research / Data Analysis / Excel: 9
- J - UI Design / Figma / UX: 7
- D - Docker / Kubernetes / AWS / Cloudflare: 6
- H - Marketing / Copywriting / Email Marketing: 3
- O - Blockchain / Finance / Ecommerce / Game Development: 2
- N - Documentation / Education: 1

## Recommended installs (Grade A, distinct, text/html only)

### Core (5)
- **Od Code Migration** (rank 292, A 100/100, nexu-io/open-design, Apache-2.0, folder `od-code-migration`) — distinct (open-design code-migration pipeline)
- **Od Nextjs Export** (rank 295, A 100/100, nexu-io/open-design, Apache-2.0, folder `od-nextjs-export`) — distinct (design-to-Next.js export)
- **Od React Export** (rank 296, A 100/100, nexu-io/open-design, Apache-2.0, folder `od-react-export`) — distinct (design-to-React export)
- **Pptx Html Fidelity Audit** (rank 300, A 100/100, nexu-io/open-design, Apache-2.0, folder `pptx-html-fidelity-audit`) — distinct (pptx/HTML fidelity audit)
- **Token Map** (rank 313, A 100/100, nexu-io/open-design, Apache-2.0, folder `token-map`) — distinct (design-token mapping)

### Optional templates (4)
- **Social Media Dashboard** (rank 308, A 100/100, nexu-io/open-design, Apache-2.0, folder `social-media-dashboard`) — template; dashboard capability overlaps owned dashboard skills
- **Swiss User Research Video Template** (rank 312, A 100/100, nexu-io/open-design, Apache-2.0, folder `swiss-user-research-video-template`) — template; overlaps owned video/research-template skills
- **Trading Analysis Dashboard Template** (rank 314, A 100/100, nexu-io/open-design, Apache-2.0, folder `trading-analysis-dashboard-template`) — template; overlaps owned dashboard/trading skills
- **Weekly Update** (rank 322, A 100/100, nexu-io/open-design, Apache-2.0, folder `weekly-update`) — template; overlaps owned weekly-report/deck skills

All 9 from nexu-io/open-design (Apache-2.0), zero folder collisions with owned 5,894 (checked on disk).

## Notable holds / do-not-install

- **Stitch Skill (310, A 100/100) — already owned** as `stitch-design-taste` (same DESIGN.md/LICENSE/SKILL.md). Duplicate, D.
- **Lean (412, A 100/100) — duplicate** of owned `security-audit` (same repo, frontmatter name security-audit). D.
- **Video Download (404, A 92/100) + YouTube Clipper (324)** — yt-dlp/source-pulling route, previously declined (ToS/AdSense risk). D regardless of grade.
- **Release Overnight (344, A 92/100)** — internal skill that nukes a testing account and runs live cloud suites unattended. D.
- **Fetch Country Brief / Monitor Internet Outages (355/356, B 75/100)** — critical prompt-injection-pattern findings + AGPL. D.
- **Ruview Advanced Sensing (335, UNVERIFIED)** — WiFi through-wall/neighbour-AP sensing, privacy flag. Hold/do-not.
- **Heygen (388)** deprecated; **Video Toolkit (405)** dewatermark + voice-cloning endpoints; **Ltx2 (390)** 55 GB model deploy. D.
- 25 B-verdict: connectors/keys/runtime installs (Figma OAuth, Venice/Replicate keys, Playwright, npx/pip runtime, MCP) or Grade B — manual inspection first.

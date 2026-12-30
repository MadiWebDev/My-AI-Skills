# Grade-Check Top 100 — Report (2026-12-30)

Top 100 = first 100 not-owned candidates in DISCOVERY-BATCH-1.csv Rank order. Each grade below was read from its public skillsdirectory page; nothing was installed, downloaded or executed. Stars in the discovery file are repository-level, not skill quality — that is why this list is concentrated in a few mega-repos.

## Counts

- Grades: **A 67 · B 3 · C 1 · D 0 · F 0 · UNVERIFIED 29** (sum 100)
- Verdicts: **approve 16 · eligible after manual inspection 29 · hold 16 · do not install by default 10 · reject 0 · unverified-hold 29**
- UNVERIFIED breakdown: 25 pages blocked by the site's 429 rate limit during parallel fetching (not retried — hard-stop rule; re-fetch slowly in a later batch), 4 pages fetched but showing no grade.
- Many Grade A pages showed the letter only in the page title (score/scan date not in fetched text); those fields are blank in the CSV, never invented. Real install commands were shown on only a minority of pages; the rest are Pro-gated ("not shown"). Licenses were verified from each source repo LICENSE file via GitHub where the page showed none.

## Repository concentration (honest warning)

- nexu-io/open-design: 37
- pingdotgg/t3code: 11
- paperclipai/paperclip: 10
- NousResearch/hermes-agent: 6
- garrytan/gstack: 6
- nextlevelbuilder/ui-ux-pro-max-skill: 5
- Leonxlnx/taste-skill: 4
- thedotmack/claude-mem: 4
- stablyai/orca: 3
- browser-use/browser-use: 3
- affaan-m/ECC: 2
- langgenius/dify: 2
- debpalash/VoiceStudio: 2
- JuliusBrussee/caveman: 2
- harry0703/MoneyPrinterTurbo: 1
- heygen-com/hyperframes: 1
- tt-a1i/archify: 1

Top 3 repos = 58 of 100. This reflects repo stars, not 58 distinct needs. Most nexu-io/open-design entries are HTML deck/design templates overlapping each other and owned slide skills.

## Category spread

- C - Testing / Playwright / Debugging / Code Review: 16
- A - AI Agents / MCP / RAG / Prompt Engineering: 16
- B - Python / TypeScript / React / Next.js: 14
- H - Marketing / Copywriting / Email Marketing: 11
- J - UI Design / Figma / UX: 11
- F - Image Generation / Midjourney / ComfyUI / Logo Design: 7
- K - Research / Data Analysis / Excel: 6
- O - Blockchain / Finance / Ecommerce / Game Development: 6
- N - Documentation / Education: 5
- D - Docker / Kubernetes / AWS / Cloudflare: 4
- G - Video Generation / Animation / YouTube: 2
- E - PostgreSQL / MongoDB / Supabase: 1
- L - Business Automation / Project Management / CRM: 1

## Top recommended installs (Grade A, distinct)

- **Kanban Codex Lane** (rank 150, A 100/100, NousResearch/hermes-agent) — text-only (2 files: SKILL.md, templates/pmb-codex-lane-prompt.md)
- **Touchdesigner Mcp** (rank 154, A 100/100, NousResearch/hermes-agent) — text-only (20 files: SKILL.md + references/*.md)
- **Caveman Review** (rank 203, A 100/100, JuliusBrussee/caveman) — text-only (2 files: README.md, SKILL.md; Pro scans all 2 files)
- **Data Report** (rank 252, A 100/100, nexu-io/open-design) — bundles example.html: Pro scans all 3 files (SKILL.md, example.html, open-design.json); no script/hook files l
- **Deck Guizang Editorial** (rank 253, A 100/100, nexu-io/open-design) — bundles example.html: Pro scans all 3 files (SKILL.md, example.html, open-design.json); no script/hook files l

Plus 11 Grade-A HTML deck/landing templates (text/html only) whose templates are new but whose capability overlaps owned slide skills — optional group in PROPOSED-INSTALL-BATCH-2.md, not core.

## Holds / do-not-install (C/D verdicts)

- Project Architecture Guidelines (rank 63, grade A, verdict D) — overlap: likely duplicate: cc-skill-project-guidelines-example
- Project Guidelines Example (rank 64, grade A, verdict D) — overlap: likely duplicate: cc-skill-project-guidelines-example
- Brand (rank 170, grade A, verdict C) — overlap: likely duplicate: brand-guidelines
- Golden (rank 190, grade A, verdict D) — overlap: likely duplicate: gstack-ship
- Gstack (rank 191, grade B, verdict C) — overlap: unclear: 25 owned gstack-family skills (e.g. autoplan, review, gstack-ship) but no owned skill named gstack
- Document Generate (rank 194, grade A, verdict C) — overlap: likely duplicate: documentation-generation-doc-generate
- Voicestudio (rank 196, grade A, verdict C) — overlap: distinct
- Voicestudio Maintainer (rank 197, grade A, verdict D) — overlap: distinct
- Cavecrew (rank 202, grade A, verdict C) — overlap: distinct
- Browser Use (rank 226, grade A, verdict C) — overlap: likely duplicate: browser-automation
- Cloud (rank 227, grade C, verdict C) — overlap: distinct
- Taste Skill (rank 229, grade A, verdict D) — overlap: likely duplicate: design-taste-frontend
- Jsdocs (rank 236, grade A, verdict C) — overlap: likely duplicate: effect-smol-jsdocs
- Performance Analysis (rank 237, grade A, verdict C) — overlap: likely duplicate: effect-smol-performance-analysis
- Pr Queue (rank 238, grade A, verdict D) — overlap: distinct
- Prepare Release (rank 239, grade B, verdict D) — overlap: likely duplicate: github-release-management
- Write Docs (rank 240, grade A, verdict C - hold) — overlap: likely duplicate: documentation (also docs-generator, documentation-templates owned; this one is Alchemy-provi
- Docs (rank 242, grade A, verdict C - hold) — overlap: likely duplicate: hyperframes (owned HyperFrames skill set; this is a docs-pointer skill)
- Simplify Codebase (rank 246, grade A, verdict C - hold) — overlap: likely duplicate: code-simplifier (also simplify-code, review-and-simplify-changes owned)
- Atelier Zero Image Generation Prompt Pack Mrrxpegw (rank 250, grade A, verdict D - do not install by default) — overlap: unclear: agency-design-image-prompt-engineer owned is similar capability, but this pack is specific to the ope
- Design Extract (rank 254, grade A, verdict C - hold) — overlap: likely duplicate: design-system (owned; extracts tokens colors/typography/spacing; also design-how-build-desig
- Design System Source Context Mr0bb87z (rank 255, grade A, verdict D - do not install by default) — overlap: likely duplicate: design-system (also create-design-md, web-design-system owned)
- Fal Realtime (rank 258, grade A, verdict C - hold) — overlap: likely duplicate: fal-ai-media (also fal-generate owned, fal.ai image generation)
- Figma Extract (rank 261, grade A, verdict C - hold) — overlap: likely duplicate: figma-automation (also figma, figma-designer owned; tokens/exports covered)
- Gpt Tasteskill (rank 266, grade A, verdict C - hold) — overlap: likely duplicate: gpt-taste (owned; elite GSAP-heavy frontend, strict AIDA structure)
- Nanobanana Ppt (rank 291, grade A, verdict D) — overlap: likely duplicate: nanobanana-ppt-skills

## Pages that failed / no grade shown

- Rank 171 Design — Page fetch failed: browser_open 429 rate limit; not retried. Hold.
- Rank 172 Slides — Page fetch failed: browser_open 429 rate limit; not retried. Hold.
- Rank 173 UI Styling — Page fetch failed: browser_open 429 rate limit; not retried. Hold.
- Rank 176 Connect App — Page fetch failed: browser_open 429 rate limit; not retried. Hold.
- Rank 181 New App — Page fetch failed: browser_open 429 rate limit; not retried. Hold.
- Rank 182 Moneyprinterturbo Video — Not fetched: stopped after 429 rate limit on earlier pages (hard stop); grade unverified. Hold.
- Rank 188 Design Motion — Not fetched: stopped after 429 rate limit on earlier pages (hard stop); grade unverified. Hold.
- Rank 214 Create External Bot Integration — Hold: page fetched but no security grade, score, scan date, install command or file list shown in fetched text (title carries no g
- Rank 215 Create Paperclip Bundled Skill — Hold: page fetch failed with HTTP 429 (rate limit, retry exhausted); grade/score/scan date/findings/install/license not verified. 
- Rank 216 Create Runner Adapter — Hold: page fetch failed with HTTP 429 (rate limit, retry exhausted); grade/score/scan date/findings/install/license not verified. 
- Rank 217 Design Guide — Hold: page fetch failed with HTTP 429 (rate limit, retry exhausted); grade/score/scan date/findings/install/license not verified. 
- Rank 218 Directions Lab — Hold: page fetch failed with HTTP 429 (rate limit, retry exhausted); grade/score/scan date/findings/install/license not verified. 
- Rank 219 Fix Slow Queries — Hold: page fetch failed with HTTP 429 (rate limit, retry exhausted); grade/score/scan date/findings/install/license not verified. 
- Rank 220 Prepare MCP Integration — Page fetched but no security analysis/grade shown in fetched text. Paperclip-specific; skill text instructs requesting broadest ve
- Rank 230 Ai Docs — Page fetch failed: browser_open 429 rate limit (not retried per instruction). Owned effect-smol-ai-docs covers same Effect AI docs
- Rank 231 Alchemy Ai — Page fetch failed: browser_open 429 rate limit (not retried per instruction). Owned alchemy-automation is Rube MCP automation, dif
- Rank 232 Alchemy Domain — Page fetch failed: browser_open 429 rate limit (not retried per instruction).
- Rank 233 Contribution Triage — Page fetch failed: browser_open 429 rate limit (not retried per instruction). Owned sybil-local-studio-contribution-triage evaluat
- Rank 234 Dependency Maintenance — Page fetch failed: browser_open 429 rate limit (not retried per instruction). Owned effect-smol-dependency-maintenance covers same
- Rank 235 Harden — Page fetch failed: browser_open 429 rate limit (not retried per instruction). Live test-suite hardening for alchemy providers; own
- Rank 256 Export Download Debugging — Page fetch failed: browser.open 429 rate-limit (upstream unavailable after 3 attempts). Not retried per instruction.
- Rank 257 Export Nextjs Handoff — Page fetch failed: browser.open 429 rate-limit (upstream unavailable after 3 attempts). Not retried per instruction.
- Rank 265 G2 Design System Ui Kit Mqgbmh2w — No security grade, score, scan date, security section or install command shown in fetched page text (title has no Grade).
- Rank 279 Html Ppt Zhangzara Daisy Days — Page fetch failed: browser.open upstream 429 rate-limit (attempts exhausted); grade not verified, not invented.
- Rank 280 Html Ppt Zhangzara Long Table — Page fetch failed: browser.open upstream 429 rate-limit (attempts exhausted); grade not verified, not invented.
- Rank 281 Html Ppt Zhangzara Monochrome — Page fetch failed: browser.open upstream 429 rate-limit (attempts exhausted); grade not verified, not invented.
- Rank 282 HTML PPT Zhangzara Vellum — Page fetch failed: browser.open upstream 429 rate-limit (attempts exhausted); grade not verified, not invented.
- Rank 283 Huashu Pentagram Grid — Page fetch failed: browser.open upstream 429 rate-limit (attempts exhausted); grade not verified, not invented.
- Rank 290 Motion Ui Morph — No security grade/score/scan date shown in extracted page text; hold. Bundled JS requires manual inspection if grade later verifie

Full detail: GRADE-CHECK-TOP100.csv. Proposal: PROPOSED-INSTALL-BATCH-2.md.

# Grade-Check 301–400 — Report (2026-12-30, Batch 5)

Next 100 not-owned Discovery Batch 1 candidates in Rank order (ranks 546–693, excluding the 300 already grade-checked in Batches 2–4). Pages fetched **sequentially — zero 429 rate-limit hits, zero fetch failures**. Nothing installed, downloaded or executed. Owned count at check time: 5,913.

## Counts

- Grades: **A 91 · B 1 · C 1 · D 0 · F 1 · UNVERIFIED 6** (sum 100)
- Scores shown: 100/100 ×46, 96/100 ×12, 92/100 ×6, 67/100 ×1; 35 pages showed the letter in the title only (score/scan date blank in CSV, never invented)
- Verdicts: **approve 10 · eligible after manual inspection 45 · hold 36 · do-not-install-by-default 2 · reject 1 · unverified-hold 6** (sum 100)
- UNVERIFIED 6 (page fetched, no grade shown): Migrate Agent Settings (550), Sci Bio Single Cell (558), Sci Chem Drug Research (559), Sci Core Read Many (563), Cli Anything Firefly Iii (650), Coding Agent Sessions Oh My Openagent (670).
- Install commands mostly Pro-gated (54); 11 pages showed a public install command, recorded in the CSV. Licenses verified from each source repo LICENSE/LICENSE.md via GitHub.

## Repository concentration (honest warning)

- asgeirtj/system_prompts_leaks: 27
- thedaviddias/Front-End-Checklist: 26
- HKUDS/CLI-Anything: 24
- code-yeongyu/oh-my-openagent: 10
- code-yeongyu/oh-my-opencode: 5
- openinterpreter/openinterpreter: 4
- HKUDS/DeepTutor: 2
- ai-job-search-dev/ai-job-search: 1
- mem0ai/mem0: 1

Top 3 repos = 77 of 100 (system_prompts_leaks + Front-End-Checklist + CLI-Anything). Stars are repository-level, not skill quality.

## License / policy flags

- **system_prompts_leaks (27): CC0**, but a leaked-system-prompts collection — provenance/overlap inspection required; none proposed. Includes the batch's only Grade C: Sci Core Pdf Explore (562, C 67/100, critical "ignore previous instructions" pattern finding) — do-not-install.
- **oh-my-openagent + oh-my-opencode (15): custom Sustainable Use License** (use restrictions, LICENSE.md verified) + repo-internal skills — held.
- **CLI-Anything (24): Apache-2.0**, but skills drive real software via bundled scripts and runtime package installs (mostly A 92–96/100 with medium installs-packages findings) — manual-inspection queue. Includes the batch's only Grade F: Cli Anything Adguardhome (646, F, curl pipe-to-shell install script in body) — rejected.
- **Linkedin Search (606): Grade A 100/100, MIT**, but bundled CLI scrapes LinkedIn; page warns automated access may violate LinkedIn terms — do-not-install by default.
- **Mem0 (686): Grade B** (title only), API key + package installs — manual inspection.
- No AGPL/CC-NC in this batch.

## Category spread

- B - Python / TypeScript / React / Next.js: 22
- C - Testing / Playwright / Debugging / Code Review: 22
- A - AI Agents / MCP / RAG / Prompt Engineering: 16
- K - Research / Data Analysis / Excel: 16
- I - SEO / Keyword Research: 7
- L - Business Automation / Project Management / CRM: 4
- N - Documentation / Education: 3
- J - UI Design / Figma / UX: 3
- F - Image Generation / Midjourney / ComfyUI / Logo Design: 2
- O - Blockchain / Finance / Ecommerce / Game Development: 2
- H - Marketing / Copywriting / Email Marketing: 2
- G - Video Generation / Animation / YouTube: 1

## Recommended installs (Grade A 100/100, distinct, text-only)

### Core (6)
- **Accessibility Testing** (rank 576, A 100/100, thedaviddias/Front-End-Checklist, MIT, folder `accessibility-testing`)
- **Dom Performance** (rank 580, A 100/100, thedaviddias/Front-End-Checklist, MIT, folder `dom-performance`)
- **Form Validation** (rank 582, A 100/100, thedaviddias/Front-End-Checklist, MIT, folder `form-validation`)
- **Llms Txt** (rank 585, A 100/100, thedaviddias/Front-End-Checklist, MIT, folder `llms-txt`)
- **Integration Testing** (rank 583, A 100/100, thedaviddias/Front-End-Checklist, MIT, folder `integration-testing`)
- **Visual Regression** (rank 604, A 100/100, thedaviddias/Front-End-Checklist, MIT, folder `visual-regression`)

### Optional (4)
- **Meta Title** (rank 586, A 100/100, thedaviddias/Front-End-Checklist, MIT, folder `meta-title`)
- **Interstitials** (rank 584, A 100/100, thedaviddias/Front-End-Checklist, MIT, folder `interstitials`)
- **Typescript Strict Mode** (rank 601, A 100/100, thedaviddias/Front-End-Checklist, MIT, folder `typescript-strict-mode`)
- **Review Agent** (rank 689, A 100/100, openinterpreter/openinterpreter, Apache-2.0, folder `review-agent`)

Zero folder collisions with owned 5,913 (checked on disk). See PROPOSED-INSTALL-BATCH-5.md.

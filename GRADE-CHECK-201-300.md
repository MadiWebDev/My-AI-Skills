# Grade-Check 201–300 — Report (2026-12-30, Batch 4)

Next 100 not-owned Discovery Batch 1 candidates in Rank order (ranks 416–545, excluding the 200 already grade-checked in Batches 2–3). Pages fetched **sequentially — zero 429 rate-limit hits**. Nothing installed, downloaded or executed. Owned count at check time: 5,903 (Batch 2 +15, Batch 3 +9 since discovery; no candidate was newly owned by folder name).

## Counts

- Grades: **A 87 · B 5 · C 1 · D 1 · F 0 · UNVERIFIED 6** (sum 100)
- Scores shown: 100/100 ×65, 71/100 ×1, 75/100 ×1, 88/100 ×2, 92/100 ×1, 96/100 ×2; 22 graded pages showed letter in title only (score/scan date blank in CSV, never invented)
- Verdicts: **approve 10 · eligible after manual inspection 42 · hold 36 · do-not-install-by-default 6 · unverified-hold 6** (sum 100)
- UNVERIFIED 6: Agent Spec Mobile React Native (431), V3 Mcp Optimization (460), Application Security Testing (481), Find Security Vulnerabilities In Code (482), Create Data Context (525), Get More Perspectives (538).
- Install commands mostly Pro-gated; licenses verified from each source repo LICENSE/LICENSE.md via GitHub.

## Repository concentration (honest warning)

- ruvnet/ruflo: 34
- asgeirtj/system_prompts_leaks: 28
- remotion-dev/remotion: 13
- usestrix/strix: 6
- rohitg00/ai-engineering-from-scratch: 5
- hindsightai/hindsight: 5
- ruvnet/claude-flow: 2
- tw93/Mole: 2
- lobehub/lobehub: 1
- opendatalab/MinerU: 1
- headroomlabs-ai/headroom: 1
- shareAI-lab/learn-claude-code: 1
- shanraisshan/claude-code-best-practice: 1

Top 3 repos = 75 of 100 (ruflo + system_prompts_leaks + remotion). Stars are repository-level, not skill quality.

## License / policy flags

- **Remotion (13): custom Remotion License** (company license for larger for-profit orgs) + monorepo-internal skills — held.
- **Mole (2): GPL-3.0** — held. **LobeHub (1): custom Community License** + internal — held.
- **MinerU (1): Apache-2.0 + additional commercial-threshold terms**, runtime install — manual inspection.
- **system_prompts_leaks (28): CC0**, but a leaked-system-prompts collection — provenance/overlap inspection required; none proposed.
- **Strix (6): Apache-2.0 but autonomous pentesting/exploitation** — do-not-install under defensive-only policy, incl. Grade C 71/100 (critical pipe-to-shell + download-execute findings) and Grade D.

## Category spread

- A - AI Agents / MCP / RAG / Prompt Engineering: 38
- C - Testing / Playwright / Debugging / Code Review: 21
- K - Research / Data Analysis / Excel: 13
- N - Documentation / Education: 13
- B - Python / TypeScript / React / Next.js: 9
- D - Docker / Kubernetes / AWS / Cloudflare: 3
- J - UI Design / Figma / UX: 1
- G - Video Generation / Animation / YouTube: 1
- O - Blockchain / Finance / Ecommerce / Game Development: 1

## Recommended installs (Grade A 100/100, distinct, text-only)

### Core (6)
- **Api Docs** (rank 434, A 100/100, ruvnet/ruflo, MIT, folder `api-docs`)
- **Doc Gen** (rank 436, A 100/100, ruvnet/ruflo, MIT, folder `doc-gen`)
- **Research Synthesize** (rank 452, A 100/100, ruvnet/ruflo, MIT, folder `research-synthesize`)
- **Validate Plugin** (rank 461, A 100/100, ruvnet/ruflo, MIT, folder `validate-plugin`)
- **Adr Review** (rank 466, A 100/100, ruvnet/ruflo, MIT, folder `adr-review`)
- **Ship It** (rank 512, A 100/100, hindsightai/hindsight, MIT, folder `ship-it`)

### Optional (4)
- **Sublinear Solver** (rank 456, A 100/100, ruvnet/ruflo, MIT, folder `sublinear-solver`)
- **Build Project** (rank 474, A 100/100, rohitg00/ai-engineering-from-scratch, MIT, folder `build-project`)
- **Course Guide** (rank 475, A 100/100, rohitg00/ai-engineering-from-scratch, MIT, folder `course-guide`)
- **Learn Mcp** (rank 476, A 100/100, rohitg00/ai-engineering-from-scratch, MIT, folder `learn-mcp`)

Zero folder collisions with owned 5,903 (checked on disk). See PROPOSED-INSTALL-BATCH-4.md.

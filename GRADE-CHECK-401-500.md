# Grade-Check 401–500 — Report (2026-12-31, Batch 6)

Candidates 401–500 = ranks 694–846 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–5 slugs). Each public skillsdirectory page fetched sequentially; zero 429 rate-limit hits, zero fetch failures. Grades/scores/dates recorded exactly as shown — blank where the page showed the letter in the title only; never invented.

## Counts

- Grades: **A 90, B 3, C 0, D 1, F 0, UNVERIFIED 6** (sum 100).
- Verdicts: **approve 10** (2 core + 8 optional), **manual-inspection 41**, **hold 39**, **do-not-install 4**, **reject 0**, **unverified-hold 6** (sum 100).
- Grade B: Open Code Review (752, 84/100), Liteparse (762, 84/100), Autoskill (795, title-only).
- Grade D: Geo Database (816, title-only, no score shown).
- UNVERIFIED (no grade anywhere on page): 739 Litellm Proxy Deploy, 742 Rust Python Boundary, 759 Lab Hardware Cad, 813 Fred Economic Data, 819 Iso 13485 Certification, 822 Market Research Reports.
- DISCOVERY-BATCH-1.csv updated for the 94 verified rows only (`Grade-verified 2026-12-31 (Batch 6)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade6.csv` kept local (gitignored).

## Repository concentration (honest warning)

62 of 100 come from the two K-Dense scientific repos (claude-scientific-skills 33, scientific-agent-skills 29) — and both repo names now resolve to the **same repository** on GitHub (same head SHA), so this batch contains literal duplicate capabilities across the two listings: GeoPandas (757/817), Latex Posters (761/821), Neuropixels Analysis (767/826). Only one of each pair could ever be installed, and none of the three pairs is proposed (scripts, mandatory paid AI figures, or overlap). The rest: BerriAI/litellm 6, bojieli/ai-agent-book 5, HKUDS/DeepTutor 4, openinterpreter 3, alibaba/open-code-review 3, pathwaycom/pathway 3, appwrite/appwrite 3, bmad-code-org/BMAD-METHOD 3, Yuan1z0825/nature-skills 2, vercel-labs/agent-browser 2, and 1 each from emilkowalski/skills, coreyhaines31/marketingskills, twentyhq/twenty, jamiepine/voicebox. Many non-K-Dense entries are repo-internal contributor/test/blog workflows, not standalone skills — held, not proposed.

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub read tools (2026-12-31): K-Dense (both names) MIT, BerriAI/litellm MIT (enterprise/ separately licensed), bojieli/ai-agent-book Apache-2.0, HKUDS/DeepTutor Apache-2.0, openinterpreter Apache-2.0, alibaba/open-code-review Apache-2.0, appwrite BSD-3-Clause, BMAD-METHOD MIT, nature-skills Apache-2.0, agent-browser Apache-2.0, emilkowalski/skills MIT, marketingskills MIT, voicebox MIT.

Held on license/policy regardless of grade:

- **pathwaycom/pathway = BSL** (Business Source License, custom/source-available; README badge, no root LICENSE) — 3 held, incl. A 100/100 Textbook (785).
- **twentyhq/twenty = AGPL-3.0** + commercial Enterprise files — Qa Scout (749) held.
- **What If Oracle (778) = CC BY-NC-SA 4.0** in body — held.
- Upstream copyleft: Pathml (772, PathML GPL-2.0), Datalad (798, git-annex AGPL), Matlab (764, proprietary MATLAB gate) — held.
- Do-not-install (4): Geo Database (816, Grade D + recursive FTP/wget downloads), Autoskill (795, Grade B screen-capture daemon reading sensitive local content + API tokens), Opentrons Integration (769, controls physical lab robots), Agent Browser (845, A 92/100 but global npm install + login/scrape triggers — scraping-capable per policy).
- Paid API keys / credentials: Infographics (758), Research Lookup (835), Generate Image (814), Benchling (796, OAuth secret), protocols.io (830, bearer token + write API), Agentcore (846, AWS credentials + paid cloud browser), Open Notebook (768), FRED (813, unverified) — held or unverified-hold.
- Fictional fixtures: BMAD Acme Arch Review (842) and Acme Deploy Helper (843, executes Helm upgrades) are test content, not real skills — held despite A 100/100.
- Health/PHI caution: Clinical Reports (806, HIPAA), Pydicom (833), NeuroKit2 (766), Pkpd Modeling (773) — held or manual-inspection only.

## Category spread

K-Research/Data 43, B-Python/TS/React 24, C-Testing/Review 11, A-AI Agents/MCP/RAG 7, N-Docs/Education 4, D-Docker/Cloud 3, I-SEO 3, F-Image Gen 3, G-Video 1, E-Databases 1. This is a science-heavy batch; the proposed installs deliberately do not pad to 10 core with overlapping scientific duplicates.

## Recommended installs (Grade A, distinct, text-only)

### Core (2) — Grade A 100/100

- Deep Study Starter (700, HKUDS/DeepTutor, Apache-2.0) → `deep-study-starter`
- Content to Agent Skill (710, coreyhaines31/marketingskills, MIT) → `content-to-skill` (internal folder name unverified; confirm on install)

### Optional (8) — Grade A 96/100 text-only, plus 1 title-only

- Ui Research (697, emilkowalski/skills, MIT, title-only grade) → `ui-research`
- Dask (754, K-Dense, MIT) → `dask`
- Aeon (793, K-Dense, MIT) → `aeon`
- CELLxGENE Census (805, K-Dense, MIT) → `cellxgene-census`
- Matchms (824, K-Dense, MIT) → `matchms`
- OMERO Integration (827, K-Dense, MIT) → `omero-integration`
- Scikit-Bio (836, K-Dense, MIT) → `scikit-bio`
- SHAP (837, K-Dense, MIT) → `shap`

All 10 proposed folders verified free against the 5,923 owned skill folders (zero collisions). Nothing installed or pushed in this batch — proposal only, awaiting user approval. See PROPOSED-INSTALL-BATCH-6.md.

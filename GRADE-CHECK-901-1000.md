# Grade-Check 901–1000 — Report (2026-12-31, Batch 11)

Candidates 901–1000 = ranks 1828–1933 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–10 slugs). Each public skillsdirectory page fetched sequentially with polite delays; zero 429 rate-limit hits. Three pages first returned HTTP 500 (1865, 1878, 1920) and were retried once — all three then returned Grade A 100/100. Grades/scores/dates recorded exactly as shown; never invented.

## Counts

- Grades: **A 90, B 8, C 0, D 1, F 1, UNVERIFIED 0** (sum 100). Scores shown: 100/100 ×79, 96/100 ×6, 92/100 ×3, 93/100 ×2, 88/100 ×2, 84/100 ×2, 80/100 ×2, 75/100 ×2, 59/100 ×1, 38/100 ×1.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 29**, **hold 33**, **do-not-install 28**, **unverified-hold 0** (sum 100).
- DISCOVERY-BATCH-1.csv updated for all 100 verified rows (`Grade-verified 2026-12-31 (Batch 11)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade11.csv` kept local (gitignored).
- Candidates grade-checked now **1,000/2,971**; installed unchanged at 5,972.

## Repository concentration (honest warning)

google/skills 23, BitterSecurity/Decepticon 11, openai/skills 11, handsontable/handsontable 7, nexu-io/openmotion 6, JimLiu/baoyu-skills 5, kortix-ai/CompanyOS 5, phuryn/pm-skills 4, and 28 more across 16 repos (24 total). The Decepticon cluster is the same offensive red-team catalog as Batch 10 (Mythic C2, NoSQL injection, RAG poisoning, system-prompt leakage) — do-not-install under the defensive-only policy regardless of letter grade. Most google/skills entries are Google Cloud account/provisioning workflows — only distinct diagnostic/defensive ones are proposed; the rest are manual-inspection or hold. openai/skills is deprecated per its own README and has no root LICENSE — held.

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub (2026-12-31, 24 repos): MIT — Kilo-Org, JimLiu, phuryn, zhouxiaoka, firecrawl, wanshuiyin; Apache-2.0 — BitterSecurity, xerj-org, google, NVIDIA (×2), ai-openshell, nexu-io, longbridge (LICENSE-APACHE), dyad-sh (outside src/pro/). Held on license: Wox-launcher/Wox GPL-3.0 (1881, 1882), nocobase custom license (1895), screenpipe commercial license (1902), handsontable dual/commercial license (1907, 1908, 1911, 1912), eclipse-theia EPL-2.0 (1914), kortix-ai Elastic License 2.0 (1925, 1926, 1928, 1929, 1930, 1932). No LICENSE found at repo root: cursor/plugins (1839, 1840) and openai/skills (1869, 1870, 1872–1878) — held as UNVERIFIED license. No AGPL/CC-NC holds this batch.

Critical findings (do-not-install regardless of letter grade):

- **Prompt Injection (1831, Grade F 38/100)** — sensitive directories, SSH private keys, ignore-previous-instructions pattern.
- **Unbounded Consumption (1836, Grade B 75/100)** — critical credential exfiltration via HTTP.
- **Bigquery Migration Metadata Extractor (1850, Grade B 88/100)** — critical sends credentials to external URL.
- **Verify Yaml Deployment (1899, Grade B 80/100)** — critical credential sending + destructive ops.
- **Debug Openshell Cluster (1903, Grade D 59/100)** — sensitive directories, startup modification.
- **Handsontable E2e Testing (1909, Grade B 75/100)**, **Paper Illustration (1915, Grade B 88/100, downloads+executes remote scripts)**, **Nvidia Ontology Setup (1924, Grade B 84/100, credential exfiltration)**, **Worktree (1933, Grade B 80/100, sensitive directories)**.

Do-not-install (28): the offensive Decepticon set (1828–1838), critical-finding/Grade D-F skills above (1850, 1899, 1903, 1909, 1915, 1924, 1933), browser automation (1841, 1879, 1880, 1904, 1910, 1913), reverse-engineered Gemini Web API (1884), Chrome-CDP URL fetching with login adapters (1887), YouTube transcript/cover downloading (1888), and YouTube/Bilibili clip downloading (1894).

Paid keys / credentials / account actions held: Google Cloud provisioning/account workflows (1846, 1854, 1855, 1866), Baoyu image generation paid APIs (1885), Modal GPU workloads (1917), OpenMotion media providers (1922), plus license-held items above.

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Xerj Knowledge (1845, xerj-org, Apache-2.0) → `xerj-knowledge`
- Artifact Registry Troubleshooting (1847, google, Apache-2.0) → `artifact-registry-troubleshooting`
- Bigquery Bigframes (1848, google, Apache-2.0) → `bigquery-bigframes`
- Cloud Armor Crs Rule Upgrader (1852, google, Apache-2.0) → `cloud-armor-crs-rule-upgrader`
- Gke Workload Security (1863, google, Apache-2.0) → `gke-workload-security`
- Baoyu Podcast Summary (1886, JimLiu, MIT) → `baoyu-podcast-summary`

### Optional (4) — Grade A 100/100

- Cohort Analysis (1890, phuryn, MIT) → `cohort-analysis`
- SQL Queries (1892, phuryn, MIT) → `sql-queries`
- Convert Documents To Markdown (1897, firecrawl, MIT) → `convert-documents-to-markdown`
- Openmotion Pastel Flat 2d (1923, nexu-io, Apache-2.0) → `openmotion-pastel-flat-2d`

All 10 proposed folders verified free against the 5,972 owned skill folders (zero collisions). Nothing installed or pushed yet — awaiting user approval. See PROPOSED-INSTALL-BATCH-11.md.

**Install outcome 2026-12-31:** all 10 proposed skills installed text-only (5,972 → 5,982), zero overwrites.

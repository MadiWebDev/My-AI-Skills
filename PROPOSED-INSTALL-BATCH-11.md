# Proposed Install Batch 11 — 10 skills (2026-12-31, INSTALLED 10 of 10)

Grade-check of candidates 901–1000 (ranks 1828–1933): A 90, B 8, D 1, F 1, UNVERIFIED 0. Proposed below: 10 distinct-capability skills, all Grade A 100/100, MIT/Apache-2.0, zero folder collisions, to be installed text-only (bundled scripts/bin excluded). The list is **not padded** with offensive (Decepticon red-team catalog), scraping, browser-automation, yt-dlp/download, paid-key, account-provisioning, repo-internal, or license-held (GPL, Elastic, commercial, custom, EPL, unverified-license) skills.

## Core (6) — Grade A 100/100, distinct

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 1845 | Xerj Knowledge | `xerj-knowledge` | xerj-org/xerj | Apache-2.0 | SKILL.md only shown |
| 1847 | Artifact Registry Troubleshooting | `artifact-registry-troubleshooting` | google/skills | Apache-2.0 | SKILL.md + references/*.md; no scripts |
| 1848 | Bigquery Bigframes | `bigquery-bigframes` | google/skills | Apache-2.0 | SKILL.md + references/*.md; no scripts |
| 1852 | Cloud Armor Crs Rule Upgrader | `cloud-armor-crs-rule-upgrader` | google/skills | Apache-2.0 | SKILL.md, references; scripts/upgrade_policy.py (exclude) |
| 1863 | Gke Workload Security | `gke-workload-security` | google/skills | Apache-2.0 | SKILL.md, assets/*.yaml, references; scripts/audit_cluster.sh (exclude) |
| 1886 | Baoyu Podcast Summary | `baoyu-podcast-summary` | JimLiu/baoyu-skills | MIT | SKILL.md + references/output-zh.md; no scripts |

Notes: 1845 searches the user's own local documents (folders, PDFs, Office, EPUB, mail) with XERJ and answers with file+page citations — no owned equivalent. 1847 diagnoses Artifact Registry push/pull/auth/cleanup failures. 1848 generates BigQuery DataFrames (BigFrames) Python for data/ML tasks. 1852 upgrades Cloud Armor WAF policies from OWASP CRS 3.x to 4.22 preserving opt-in/out lists (defensive). 1863 audits/hardens GKE workload security (Network Policies, Workload Identity) — defensive. 1886 summarizes podcast/interview transcripts into reader-first takeaways in the user's language.

## Optional (4) — Grade A 100/100

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 1890 | Cohort Analysis | `cohort-analysis` | phuryn/pm-skills | MIT | SKILL.md only shown |
| 1892 | SQL Queries | `sql-queries` | phuryn/pm-skills | MIT | SKILL.md only shown |
| 1897 | Convert Documents To Markdown | `convert-documents-to-markdown` | firecrawl/anydoc | MIT | SKILL.md only shown |
| 1923 | Openmotion Pastel Flat 2d | `openmotion-pastel-flat-2d` | nexu-io/openmotion | Apache-2.0 | SKILL.md, agents/openai.yaml (exclude yaml) |

Notes: 1890 retention/feature-adoption cohort analysis. 1892 plain-English to SQL for BigQuery/PostgreSQL/MySQL from provided schema. 1897 converts Office/OpenDocument/RTF/EPUB/CSV/PDF to GitHub-Flavored Markdown. 1923 narrated explainer videos in soft pastel flat-2D scenes for product intros/education.

## Proof / method

- Selection: DISCOVERY-BATCH-1.csv, Already Owned = No, Rank order, excluding slugs in GRADE-CHECK-TOP100/101-200/201-300/301-400/401-500/501-600/601-700/701-800/801-900 → ranks 1828–1933.
- Each skillsdirectory page fetched sequentially with polite delays; zero 429s. Three HTTP 500s (1865, 1878, 1920) retried once, all then Grade A 100/100. Grades/scores/dates copied exactly; zero UNVERIFIED this batch.
- Licenses verified from source-repo LICENSE files via GitHub (24 repos): MIT ×6, Apache-2.0 ×9 (incl. dyad outside src/pro/, longbridge LICENSE-APACHE), GPL-3.0 held (Wox), Elastic-2.0 held (kortix ×2 repos), commercial held (screenpipe, handsontable dual), custom held (nocobase), EPL-2.0 held (theia), no root LICENSE (cursor/plugins, openai/skills — held UNVERIFIED). No AGPL/CC-NC holds.
- Zero-collision proof: all 10 proposed folder names checked against the `~/workspace/custom-skills` listing (5,972 owned skill folders) on 2026-12-31 — `xerj-knowledge`, `artifact-registry-troubleshooting`, `bigquery-bigframes`, `cloud-armor-crs-rule-upgrader`, `gke-workload-security`, `baoyu-podcast-summary`, `cohort-analysis`, `sql-queries`, `convert-documents-to-markdown`, `openmotion-pastel-flat-2d` all absent. Re-check at install time.
- Install rule if approved: text-only (SKILL.md + references/assets/templates + LICENSE), exclude scripts/bin/hooks/MCP/package/agents files, nothing executed, no keys, one batch, counts verified before/after — same as Batches 3–10. If any source repo triggers the security execution-risk check on clone, stop and ask for a fresh explicit yes naming that repo. Note: 4 of 10 are from google/skills (untested for the check).

## Not proposed — reasons (summary)

- Manual-inspection (29): overlap/repo-internal/account-action or script-bundled A/B skills (1842, 1843, 1844, 1849, 1851, 1853, 1856, 1857, 1858, 1859, 1860, 1861, 1862, 1864, 1865, 1867, 1868, 1889, 1891, 1896, 1900, 1901, 1905, 1906, 1916, 1918, 1919, 1920, 1921).
- Hold (33): license unverified (cursor 1839–1840, openai 1869–1878), GPL (1881, 1882), custom/commercial/dual/EPL/Elastic license-held (1895, 1902, 1907, 1908, 1911, 1912, 1914, 1925, 1926, 1928, 1929, 1930, 1932), paid keys/account provisioning (1846, 1854, 1855, 1866, 1885, 1917, 1922).
- Do-not-install (28): offensive Decepticon set (1828–1838 incl. Grade F 1831 and critical-finding B 1836), critical-finding B (1850, 1899, 1909, 1915, 1924, 1933), Grade D (1903), browser automation (1841, 1879, 1880, 1904, 1910, 1913), reverse-engineered Gemini Web (1884), Chrome-CDP scraping/login fetching (1887), YouTube downloading (1888, 1894).
- Unverified-hold (0): none — every page showed a grade after one retry of the three HTTP 500s.

**Status: INSTALLED 10 of 10 text-only 2026-12-31** (5,972 → 5,982), zero collisions/overwrites, bundled scripts/agents files excluded (4 files), nothing executed.

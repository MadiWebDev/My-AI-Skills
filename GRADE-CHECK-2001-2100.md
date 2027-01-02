# Grade-Check 2001–2100 — Report (2027-01-02, Batch 22)

Candidates 2001–2100 = ranks 3016–3121 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–21 slugs). Each public skillsdirectory page fetched sequentially with polite delays; grades/scores/dates recorded exactly as shown — never invented. All 100 pages showed a full grade, score and scan date (zero title-grade-only, zero UNVERIFIED, zero 429/500s).

## Counts

- Grades: **A 99, B 1** (sum 100). Scores shown: 100/100 ×94, 96/100 ×3, 92/100 ×2, 80/100 ×1; no blank score/date rows.
- Verdicts: **approve 10** (6 core + 4 optional, all Grade A 100/100), **manual-inspection 58**, **hold 21**, **do-not-install 11**, **unverified-hold 0** (sum 100).
- DISCOVERY-BATCH-1.csv updated for 100 verified rows (`Grade-verified 2027-01-02 (Batch 22)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade22.csv` kept local (gitignored).
- Candidates grade-checked now **2,100/2,971**; installed unchanged at **6,084** (catalog 6,084 rows = 6,084 folders on disk; collision check ran against all 6,084).

## Repository concentration (honest warning)

Largest sources: a5c-ai/babysitter (27, templated generic variants, MIT), hashgraph-online/awesome-codex-plugins (22, marketplace plugins incl. paid MCP/account workflows, Apache-2.0 repo root, per-plugin license not verified), mohitagw15856/pm-claude-skills (17, distinct life/admin/CV skills, MIT). The proposed 10 are the distinct, no-paid-key pieces; templated/account sets are held/manual-inspection, not padded into the install list. One folder collision found: keyword-research (3052, already installed Batch 17). Two pages showed no frontmatter name (3071 context-management, 3115 lessons), folder unverified, neither proposed.

## License / policy flags

Licenses verified from repo LICENSE files for all 20 source repos: MIT ×10 (aipoch/medical-research-skills, open-mercato/open-mercato, nateherkai/hyperframes-student-kit, a5c-ai/babysitter, mohitagw15856/pm-claude-skills, microsoft/azure-skills, feichanggege/ecommerce-visual-copywriting-skill, brycewang-stanford/Awesome-Journal-Skills, plus LICENSE.md variants), Apache-2.0 ×6 (Klotzkette/claude-fuer-deutsches-recht, c15t/c15t, NVIDIA-AI-Blueprints/video-search-and-summarization, tsingyuai/growth-lab, ReScienceLab/opc-skills, hashgraph-online/awesome-codex-plugins repo root), **AGPL-3.0** (openakita/openakita, 3027 held), **GPL-3.0** (NeoLabHQ/context-engineering-kit, 3043 held), MIT-with-OpenAI/Anthropic-Rider custom (Dicklesworthstone/agentic_coding_flywheel_setup, 3115 held), and **no LICENSE file** in wgpsec/AboutSecurity (7 rows), liangdabiao/ecom-details-image (3028) and YouMind-OpenLab/nano-banana-pro-prompts-recommend-skill (3041) — recorded UNVERIFIED and held/rejected. No CC-NC found. Proposed 10 are all MIT. Note: brycewang-stanford/Awesome-Journal-Skills LICENSE verified MIT today (3117–3121, templated journal variants, manual-inspection, none proposed).

Critical / do-not-install (11, regardless of letter grade):

- **Agent Security (3029), Database Tactics (3030), Mongodb Attack (3032), Nikto Scan (3033), Prompt Injection (3035)** — wgpsec offensive attack/testing/scanning methodology, all A 100/100, no LICENSE file. Defensive siblings Java Injection Audit (3031) and Php Injection Audit (3034) held for the missing license only.
- **Media Crawler Douyin/Kuaishou/Tieba (3037–3039)** — MediaCrawler scraping of Douyin/Kuaishou/Baidu Tieba, A 100/100.
- **Etsy Market Research (3048)** — live Etsy search scraping via Actors.
- **Metamask Agent Wallet (3056)** — wallet signing, token transfers, perpetual futures; A 92/100 medium runtime-install finding.
- **Node Operations (3086)** — the batch's only B (80/100): critical persistence finding (modifies startup scripts/system services) + medium curl/wget ×2.

Other findings noted, none proposed: A 92 Nextjs c15t (3022, medium runtime install, hosted consent account option, manual-inspection); A 96 Mobile Security (3081, medium runtime install), Owasp Security Scanner (3087) and Owasp Zap Security (3088) (medium curl/wget, active scanning, manual-inspection); Dast Scanner (3076, A 100/100 active ZAP/Nuclei scanning, manual-inspection). Paid-key/account/repo-internal held: Open Mercato migration/CI (3023, 3024), NVIDIA VSS project-local CLI (3026), ASOScan (3044), LaunchFast MCP set (3045, 3053–3055, 3058), SocratiCode indexing (3047), Agiflow workspace (3049), Sealos sign-in/deploy (3065), VidSeeds MCP (3066). Research Paper Downloader (3019, open-access DOI/arXiv stated) left manual-inspection as download-extraction adjacent.

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Radiology Image Quiz (3016, MIT) → `radiology-image-quiz`
- Motion Showreel (3036, MIT) → `motion-showreel`
- Automotive Cybersecurity (3067, MIT) → `automotive-cybersecurity`
- Cybersecurity Risk Assessor (3075, MIT, FDA medical-device guidance) → `cybersecurity-risk-assessor`
- Context Engineering Review (3102, MIT) → `context-engineering-review`
- Azure Kusto Irql (3113, MIT, defensive incident-response queries) → `azure-kusto-irql`

### Optional (4) — Grade A 100/100

- Science Popularization Article (3020, MIT) → `science-popularization-article`
- Chain Forensics (3068, MIT) → `chain-forensics`
- Accommodation Request (3096, MIT) → `accommodation-request`
- Ecommerce Visual Copywriting (3114, MIT) → `ecommerce-visual-copywriting`

All 10 proposed folders verified free against the 6,084 owned skill folders on disk (zero collisions). INSTALLED 10 of 10 text-only 2027-01-02 (Batch 22) after user approval; landing shape is main commit + discovery CSV commit + XLSX web upload (size-forced), not yet pushed.

# Grade-Check 1901–2000 — Report (2027-01-02, Batch 21)

Candidates 1901–2000 = ranks 2908–3015 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–20 slugs). Each public skillsdirectory page fetched sequentially with polite delays; grades/scores/dates recorded exactly as shown — never invented. 73 pages showed Grade A 100/100 with scan date; 27 pages showed the grade only in the page title (score/date blank, kept separate as title-grade-only). Rank 2917 redirected (308) to its canonical slug and was read there (Grade A, title-only). Zero 429/500s, zero UNVERIFIED.

## Counts

- Grades: **A 82, B 13, C 2, D 2, F 1, UNVERIFIED 0** (sum 100). Scores shown: 100/100 ×73; blank score/date on 27 title-grade-only rows, never invented.
- Verdicts: **approve 10** (6 core + 4 optional, all Grade A 100/100), **manual-inspection 44**, **hold 29**, **do-not-install 17**, **unverified-hold 0** (sum 100).
- DISCOVERY-BATCH-1.csv updated for 100 verified rows (`Grade-verified 2027-01-02 (Batch 21)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade21.csv` kept local (gitignored).
- Candidates grade-checked now **2,000/2,971**; installed unchanged at **6,074** (catalog 6,074 rows = 6,074 folders on disk; collision check ran against all 6,074).

## Repository concentration (honest warning)

Largest sources: LeoYeAI/agent-master-skills (60, mostly templated marketing/ecommerce/prompt variants plus paid-account API skills) and Klotzkette/claude-fuer-deutsches-recht (24, templated German legal/compliance variants, Apache-2.0). The proposed 10 are the distinct, no-paid-key pieces; templated/account sets are held/manual-inspection, not padded into the install list. Two folder collisions found: fda-consultant-specialist (2918, already installed Batch 10) and anatomy-quiz-master (2989, already installed Batch 20).

## License / policy flags

Licenses verified from repo LICENSE files for all 10 source repos: MIT (LeoYeAI/agent-master-skills, higgsfield-ai/skills, edenfunf/reelmimic, aipoch/medical-research-skills), Apache-2.0 (mvanhorn/printing-press-library, vercel-labs/emulate, Klotzkette/claude-fuer-deutsches-recht), FSL-1.1-ALv2 custom/source-available (MapleTechLabs/maple, held), MIT with OpenAI/Anthropic Rider custom (Dicklesworthstone/pi_agent_rust, 4 rows held), and **no LICENSE file** in mrgoonie/claudekit-skills (2 rows) — recorded UNVERIFIED and held. No AGPL/GPL/CC-NC found. Proposed 10 are MIT ×7 + Apache-2.0 ×3.

Critical / do-not-install (17, regardless of letter grade):

- **Getresponse (2919), Mailchimp (2924), Sendgrid (2951), Moralis Data Api (2963)** — B title-only with critical credential-exfiltration findings, plus account/API keys.
- **Personal Brand Builder (2935), Supply Chain Enterprise Security (2954)** — B title-only, critical prompt-injection findings.
- **Phy Path Traversal Audit (2937)** — B title-only, critical sensitive-directory access finding (/etc/passwd), despite defensive framing.
- **Pangolin Amazon Scraper (2934, D)** — Amazon scraping + critical persistence findings; **Sentinel Oleg (2952, D)** — critical sensitive-directory/prompt-injection findings; **Polygon Pos Dev (2943, F)** — critical shell-pipe/credential-exfiltration/remote-exec; **Higgsfield Brandkit (2977, C)** — critical shell-pipe/remote-exec; **Databases (2969, B)** — critical persistence finding + no LICENSE file.
- **Emblemai Agentwallet (2916), Giza (2920), Tigerpass (2958), Openclaw Fomo3d (2964)** — crypto wallet management, autonomous DeFi withdrawals, real-funds trading, on-chain gambling.
- **Meta Fb Inbox (2928)** — Facebook inbox via browser/login automation.

Other findings noted, none proposed: title-grade A with medium findings — Moltflow (2930, curl/wget, WhatsApp API held), Phy Security Headers (2938, curl/wget, defensive, manual-inspection), Relational Database Web (2946, runtime install, CloudBase held), Rustchain Mcp (2948, runtime install, MCP held), Tezos (2957, curl/wget, manual-inspection), Keyword Velocity Tracker (3011, runtime pip install, manual-inspection); B Next Supabase Vercel Bundle (2931, medium runtime installs, manual-inspection). Paid-key/account/repo-internal held: Educlaw platform (2914), Karma protocol (2921), Launchfast/Linkfoxagent (2922, 2923), Meganode paid API (2927), Mindsdb MCP (2929), Openclaw Yatta C-grade (2932), Pinata on-chain (2941), Selzy/Unione email APIs (2950, 2960), Qfc/Universal Profile wallets (2965, 2967), printing-press account tools Pp Erank/Listingview/Midjourney/Placeit/Supabase (2971–2975), Mongoatlas (2976).

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Phy Deserialization Audit (2936, MIT, defensive) → `phy-deserialization-audit`
- Phy Ssrf Audit (2939, MIT, defensive) → `phy-ssrf-audit`
- Motion Graphics (2987, MIT) → `motion-graphics`
- Cs Demand Gen Specialist (2908, MIT) → `cs-demand-gen-specialist`
- Eu Cybersecurity Act Certification (3008, Apache-2.0) → `eu-cybersecurity-act-certification`
- Massnahmenplan 100 Tage (3012, Apache-2.0) → `massnahmenplan-100-tage`

### Optional (4) — Grade A 100/100

- Medical Education Video (2926, MIT) → `medical-education-video`
- Tech Data Playbook (2956, MIT) → `tech-data-playbook`
- Accuracy Robustness Cybersecurity Ai (2988, Apache-2.0) → `accuracy-robustness-cybersecurity-ai`
- Personal Statement (3014, MIT) → `personal-statement`

Title-grade-only candidates were not proposed this batch: the 9 title-grade A rows carry medium findings and/or account/wallet requirements, so they stay manual-inspection/held rather than optional installs. All 10 proposed folders verified free against the 6,074 owned skill folders on disk (zero collisions). INSTALLED 10 of 10 text-only 2027-01-02 (Batch 21) after user approval; landing shape is main commit + discovery CSV commit + XLSX web upload (size-forced), not yet pushed.

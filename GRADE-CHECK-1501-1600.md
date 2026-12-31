# Grade-Check 1501–1600 — Report (2026-12-31, Batch 17)

Candidates 1501–1600 = ranks 2479–2592 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–16 slugs). Each public skillsdirectory page fetched sequentially with polite delays; zero 429/500 hits, no retries needed. Grades/scores/dates recorded exactly as shown — never invented.

## Counts

- Grades: **A 90, B 8, C 1, F 1** (sum 100; no D/UNVERIFIED — all 100 verified). Scores shown: 100/100 ×84, 96/100 ×2, 93/100 ×1, 92/100 ×3, 88/100 ×6, 75/100 ×2, 71/100 ×1, 25/100 ×1.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 29**, **hold 44**, **do-not-install 17** (sum 100).
- DISCOVERY-BATCH-1.csv updated for 100 verified rows (`Grade-verified 2026-12-31 (Batch 17)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade17.csv` kept local (gitignored).
- Candidates grade-checked now **1,600/2,971**; installed unchanged at 6,032.

## Repository concentration (honest warning)

CyberStrikeus/CyberStrike 26, JoasASantos/REA-Prompts 25, davepoon/buildwithclaude 9, NVIDIA/skills 8, 0xsline/OpenChatCut 6, nowork-studio/notfair-plugin 4, aws/agent-toolkit-for-aws 3, and 19 others (24 repos total). All CyberStrike and OpenChatCut entries are AGPL-3.0 — license-held despite A grades. The REA-Prompts set overlaps the already-owned REA reverse-engineering skills.

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub (2026-12-31, 24 repos): MIT ×10, Apache-2.0 ×8 (incl. NVIDIA/skills via GitHub repo license), AGPL-3.0 ×5 repos. Held on license (31): CyberStrikeus/CyberStrike AGPL-3.0 (2479–2505, minus do-not-install rows), 0xsline/OpenChatCut AGPL-3.0 (2582–2587), CherryHQ/cherry-studio-app AGPL-3.0 (2558), Misakago/langcore-live2d-studio AGPL-3.0 (2555), TracecatHQ/tracecat AGPL-3.0 (2566), cursor/community-plugins no LICENSE found (2562, UNVERIFIED).

Critical / do-not-install (17, regardless of letter grade):

- **Ops Marketing (2574, F 25/100)** — critical: accesses system keychains/credential stores; critical: modifies startup scripts.
- **Wan30 Media (2581, C 71/100)** — critical keychain/credential-store access; paid account CLI.
- **B-grade critical credential exfiltration (2507 B 75, 2508/2511/2548/2560 B 88)** — sends environment variables or credentials to an external URL.
- **B-grade critical sensitive-directory access (2505 B 88 SQL injection testing, 2551 B 75)**.
- **Octopus Security Audit (2538, B 88)** — critical pipe-to-shell; adversarial red-team testing.
- **Offensive despite A grades:** K8s Postexploit (2491, A 92), adversary techniques T1053.007/T1583.007/T1584.007 (2502–2504), software cracking research (2527), kernel/driver exploitation research (2532), Cf Proxy VLESS/VPN deployment (2569).

Other findings noted, none proposed: Acquiring Skills (2559, A 93) high destructive-filesystem operations — held; Ms Agent Skills (2542, A 92) and Memstack (2573, A 92) runtime package installs; Ecommerce Material Studio (2570, A 96) runtime installs; Eikino (2571, A 96) curl/wget — manual-inspection.

Paid keys / account actions / repo-internal held: NVIDIA CDF workflows (2506, 2509), ms-agent MCP (2542), connected Google Analytics (2546), PenguinHarness roles (2553, 2554), Observal admin (2556), QuickBooks finance-ops (2561), redamon logs (2565), AWS Aurora/DocumentDB cluster actions (2590–2592), plus license-held items above.

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Seedance Prompt En (2512, dexhunter/seedance2-skill, MIT) → `seedance-prompt-en`
- Ecommerce Seo (2545, nowork-studio/notfair-plugin, MIT) → `ecommerce-seo`
- Anywhere Ui (2549, anywhere-labs/Agents-Anywhere, Apache-2.0) → `anywhere-ui`
- Golang Database (2563, samber/cc-skills-golang, MIT) → `golang-database`
- Security Reviewer (2589, foryourhealth111-pixel/Vibe-Skills, Apache-2.0, defensive) → `security-reviewer`
- RTX Remix Modding (2541, NVIDIA/skills, Apache-2.0) → `rtx-remix-modding`

### Optional (4) — Grade A 100/100

- Keyword Research (2547, nowork-studio/notfair-plugin, MIT) → `keyword-research`
- Nemotron Voice Agent Builder (2540, NVIDIA/skills, Apache-2.0) → `nemotron-voice-agent-builder`
- Seventhfeed (2579, davepoon/buildwithclaude, MIT) → `seventhfeed`
- Skill Forge (2564, sanyuan0704/sanyuan-skills, MIT) → `skill-forge`

All 10 proposed folders verified free against the 6,032 owned skill folders (zero collisions). INSTALLED 10 of 10 text-only 2026-12-31 after user approval (6,032 → 6,042), zero overwrites, nothing executed. See PROPOSED-INSTALL-BATCH-17.md.

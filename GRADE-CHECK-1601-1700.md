# Grade-Check 1601–1700 — Report (2027-01-01, Batch 18)

Candidates 1601–1700 = ranks 2593–2701 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–17 slugs). Each public skillsdirectory page fetched sequentially with polite delays; zero 429/500 hits, no retries needed. Grades/scores/dates recorded exactly as shown — never invented.

## Counts

- Grades: **A 93, B 5, C 1, D 1** (sum 100; no F/UNVERIFIED — all 100 verified). Scores shown: 100/100 ×82, 96/100 ×8, 92/100 ×3, 88/100 ×2, 84/100 ×2, 76/100 ×1, 71/100 ×1, 50/100 ×1.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 57**, **hold 26**, **do-not-install 7** (sum 100).
- DISCOVERY-BATCH-1.csv updated for 100 verified rows (`Grade-verified 2027-01-01 (Batch 18)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade18.csv` kept local (gitignored).
- Candidates grade-checked now **1,700/2,971**; installed unchanged at 6,042 in catalog (6,044 folders on disk — two skills added outside this program; collision check ran against all 6,044).

## Repository concentration (honest warning)

cloudflare/skills 24, himself65/finance-skills 10, aws/agent-toolkit-for-aws 8, RKiding/Awesome-finance-skills 8, TanStack/ai 6, and 29 others (34 repos total). The Cloudflare set is official and mostly Grade A 100/100 — the proposed core takes the most useful distinct pieces instead of all 24.

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub (2027-01-01, 34 repos): MIT and Apache-2.0 dominate; CC0-1.0 (awesome-short-drama-skills), BSD-3-Clause (serverpod), CC-BY-4.0 (markdown-viewer/skills) also present. Held/rejected on license: giancarloerra/SocratiCode AGPL-3.0 (2657), Mereithhh/vanblog GPL-3.0 (2634), jjyaoao/HelloAgents CC BY-NC-SA 4.0 (2646, 2647), nextlevelbuilder/goclaw CC BY-NC 4.0 (2605), sfumato-ai/tela BSL 1.1 (2668), markdown-viewer CC-BY-4.0 held (2654), op7418/NanoBanana-PPT-Skills and songguoxs/seedance-prompt-skill no LICENSE found — UNVERIFIED (2655, 2696).

Critical / do-not-install (7, regardless of letter grade):

- **Anysearch (2605, D 50/100)** — critical pipe-to-shell; critical downloads and executes remote scripts; CC BY-NC license-held.
- **Tela (2668, C 71/100)** — critical pipe-to-shell; critical remote script execution; BSL 1.1 license-held.
- **Turnstile Spin (2621, B 88/100)** — critical downloads and executes remote scripts.
- **Vanblog Ops (2634, B 84/100)** — critical credential exfiltration via HTTP; GPL-3.0 license-held.
- **Entities / game-hacking-skill (2601, A 100/100)** — game hacking/cheating package, offensive despite A grade.
- **Linkedin Reader (2640, A 92/100) and Opencli Reader (2641, A 92/100)** — logged-in LinkedIn/social scraping routes.

Other findings noted, none proposed: medium runtime package installs on Cf Cli (2609), Sandbox Migrate To Next (2618), Agents Sdk (2625), himself65 earnings/yfinance set (2635–2637, 2644), Tanstack Ai (2652, B 88), Office File Process (2669, B 84), Domain Qa (2670, B 76, also curl/wget), Senior QA (2679) — manual-inspection. Keyword Research (2665) folder already owned from Batch 17 — collision, skipped.

Paid keys / account actions / repo-internal held: AWS provisioning and data-lake workflows (2593–2596, 2600), PinMe R2/payments (2606, 2607), Cloudflare bootstrap secrets (2611), Email Service (2627), Cloudflare One Zero Trust (2628, 2629), Adanos finance API (2639), Omnara deploy (2645), LibTV gateway (2671), nexu.space deploy (2672), AlphaEar API/search set (2686, 2687, 2689, 2691, 2692), plus license-held items above.

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Wrangler (2624, cloudflare/skills, Apache-2.0) → `wrangler`
- Workers Best Practices (2622, cloudflare/skills, Apache-2.0) → `workers-best-practices`
- Nextjs On Cloudflare (2616, cloudflare/skills, Apache-2.0) → `nextjs-on-cloudflare`
- Workers Profiling (2623, cloudflare/skills, Apache-2.0) → `workers-profiling`
- Content Gap Analysis (2664, aaron-he-zhu/aaron-marketing-skills, Apache-2.0) → `content-gap-analysis`
- Figma Integration (2684, plugin87/ux-ui-agent-skills, MIT) → `figma-integration`

### Optional (4) — Grade A 100/100

- Durable Objects (2612, cloudflare/skills, Apache-2.0) → `durable-objects`
- Keyv Migrate (2681, jaredwray/keyv, MIT) → `keyv-migrate`
- Blog Cluster (2694, AgriciDaniel/claude-blog, MIT) → `blog-cluster`
- Alchemy Webhooks Events (2698, jeremylongshore/tons-of-skills-marketplace, MIT) → `alchemy-webhooks-events`

All 10 proposed folders verified free against the 6,044 owned skill folders on disk (zero collisions). INSTALLED 10 of 10 text-only 2027-01-01 after user approval (disk 6,044 → 6,054; catalog 6,042 → 6,054 incl. 2 reconciled local skills), zero overwrites, nothing executed. See PROPOSED-INSTALL-BATCH-18.md.

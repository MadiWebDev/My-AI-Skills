# Proposed Install Batch 18 — 10 skills (2027-01-01)

Grade-check of candidates 1601–1700 (ranks 2593–2701): A 93, B 5, C 1, D 1. Proposed below: 10 distinct-capability skills, all Grade A 100/100, MIT/Apache-2.0, zero folder collisions, to be installed text-only (bundled scripts excluded). The list is **not padded** with license-held (AGPL/GPL/CC-NC/BSL/no-license), offensive, critical-finding, scraping, account-action, or repo-internal skills — 24 of the 100 came from the official cloudflare/skills repo, so the core takes its most useful distinct pieces.

## Core (6) — Grade A 100/100, distinct

| Rank | Skill | Folder | Repository | License |
|---|---|---|---|---|
| 2624 | Wrangler | `wrangler` | cloudflare/skills | Apache-2.0 |
| 2622 | Workers Best Practices | `workers-best-practices` | cloudflare/skills | Apache-2.0 |
| 2616 | Nextjs On Cloudflare | `nextjs-on-cloudflare` | cloudflare/skills | Apache-2.0 |
| 2623 | Workers Profiling | `workers-profiling` | cloudflare/skills | Apache-2.0 |
| 2664 | Content Gap Analysis | `content-gap-analysis` | aaron-he-zhu/aaron-marketing-skills | Apache-2.0 |
| 2684 | Figma Integration | `figma-integration` | plugin87/ux-ui-agent-skills | MIT |

Notes: 2624 Wrangler CLI run/troubleshoot for existing Workers projects. 2622 production Workers best practices. 2616 Next.js on Workers build/migrate/deploy. 2623 profile/debug Worker CPU and memory. 2664 competitor-relative content coverage gaps for SEO. 2684 Figma Variables ↔ DTCG design-token sync.

## Optional (4) — Grade A 100/100

| Rank | Skill | Folder | Repository | License |
|---|---|---|---|---|
| 2612 | Durable Objects | `durable-objects` | cloudflare/skills | Apache-2.0 |
| 2681 | Keyv Migrate | `keyv-migrate` | jaredwray/keyv | MIT |
| 2694 | Blog Cluster | `blog-cluster` | AgriciDaniel/claude-blog | MIT |
| 2698 | Alchemy Webhooks Events | `alchemy-webhooks-events` | jeremylongshore/tons-of-skills-marketplace | MIT |

Notes: 2612 Durable Objects persistent state/coordination. 2681 Keyv v4/v5 → v6 migration. 2694 semantic topic-cluster planning for blogs. 2698 Alchemy Notify webhooks with HMAC verification and idempotent intake.

## Proof / method

- Grades read from public skillsdirectory pages fetched sequentially 2027-01-01, zero 429/500s; scores/dates exactly as shown.
- Licenses verified from each source repo's root LICENSE via GitHub.
- Folder collisions checked against all 6,044 owned skill folders on disk — zero collisions for the proposed 10.
- Install method on approval: skill text/reference/license files only; exclude scripts/bin/hooks/MCP/executables; never execute; skip collisions; never overwrite; no keys.
- **Status: INSTALLED 10 of 10 text-only 2027-01-01** (6,044 → 6,054 on disk; catalog 6,042 → 6,054 incl. 2 reconciled local skills), zero collisions/overwrites, 45 text/reference/license files installed, 0 files excluded (upstream skill folders were markdown-only), nothing executed. Skill-search: content-gap-analysis #1, keyv-migrate #1, wrangler #3.

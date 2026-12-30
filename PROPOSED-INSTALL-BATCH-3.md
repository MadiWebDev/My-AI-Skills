# Proposed Install Batch 3 — INSTALLED 9 of 9 (2026-12-30)

Proposed: **9 skills** = 5 core distinct + 4 optional templates. All Grade A 100/100, text/html only, Apache-2.0, no hooks, no keys needed for the skill text itself, all from https://github.com/nexu-io/open-design.

## Core (recommended)

- **Od Code Migration** (rank 292, A 100/100, nexu-io/open-design, Apache-2.0, folder `od-code-migration`) — distinct (open-design code-migration pipeline), collision with owned: no
- **Od Nextjs Export** (rank 295, A 100/100, nexu-io/open-design, Apache-2.0, folder `od-nextjs-export`) — distinct (design-to-Next.js export), collision with owned: no
- **Od React Export** (rank 296, A 100/100, nexu-io/open-design, Apache-2.0, folder `od-react-export`) — distinct (design-to-React export), collision with owned: no
- **Pptx Html Fidelity Audit** (rank 300, A 100/100, nexu-io/open-design, Apache-2.0, folder `pptx-html-fidelity-audit`) — distinct (pptx/HTML fidelity audit), collision with owned: no
- **Token Map** (rank 313, A 100/100, nexu-io/open-design, Apache-2.0, folder `token-map`) — distinct (design-token mapping), collision with owned: no

## Optional templates (approve separately if wanted)

- **Social Media Dashboard** (rank 308, A 100/100, nexu-io/open-design, Apache-2.0, folder `social-media-dashboard`) — template; dashboard capability overlaps owned dashboard skills, collision: no
- **Swiss User Research Video Template** (rank 312, A 100/100, nexu-io/open-design, Apache-2.0, folder `swiss-user-research-video-template`) — template; overlaps owned video/research-template skills, collision: no
- **Trading Analysis Dashboard Template** (rank 314, A 100/100, nexu-io/open-design, Apache-2.0, folder `trading-analysis-dashboard-template`) — template; overlaps owned dashboard/trading skills, collision: no
- **Weekly Update** (rank 322, A 100/100, nexu-io/open-design, Apache-2.0, folder `weekly-update`) — template; overlaps owned weekly-report/deck skills, collision: no

## Zero-collision proof

Folder guesses checked against ~/workspace/custom-skills (5,894 folders) on 2026-12-30: od-code-migration, od-nextjs-export, od-react-export, pptx-html-fidelity-audit, token-map, social-media-dashboard, swiss-user-research-video-template, trading-analysis-dashboard-template, weekly-update — all free. (Two other candidates DID collide and were excluded: stitch-design-taste and security-audit, both already owned.)

## Separate decisions (NOT in this batch)

- 25 B-verdict candidates need manual inspection first (connectors, keys, runtime installs, Grade B) — see GRADE-CHECK-101-200.csv.
- 45 C holds: mostly OpenMontage/worldmonitor AGPL-3.0, CC BY-NC-SA, repo-specific/internal, key-heavy.
- 15 D do-not-install: duplicates (Stitch, Lean/security-audit, Shadcn, Vercel React Best Practices), yt-dlp route, destructive/internal, critical findings, deprecated.
- 6 UNVERIFIED hold (no grade shown on page).
- Note: open-design was a security-blocked repo in Batch 2; installing from it again may need a fresh explicit yes naming it if the check triggers.

## Install method (your rules)

Copy SKILL.md text only (plus text/html reference assets, excluding open-design.json/scripts/hooks) from the original repo into ~/workspace/custom-skills/<folder>/, skip any folder collision, never overwrite, no hooks/MCP/keys/spending, verify count before/after (5,894 -> 5,903 if all 9), test skill search after. Installed 2026-12-30 after user approval "Install all 9 from open-design": 5,894 -> 5,903, text-only, zero overwrites, skill-search verified. Excluded open-design.json x4, token-map example JSON, pptx scripts/.

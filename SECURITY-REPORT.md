# Security Report

Phase 1, 2026-12-30. No downloaded/third-party script was executed during this build. No secret values are printed anywhere in this library — flags and counts only.

## Grade policy

| Grade | Policy |
|---|---|
| A | Preferred for installation after normal source inspection |
| B | Eligible after manual inspection |
| C | Hold for deeper review |
| D | Do not install by default |
| F | Reject (installer refuses) |
| NOT RATED | No verified grade — audit independently; installer requires extra confirmation |

Current state: **5,879 Phase-1 skills are NOT RATED; 15 Batch-2 installs are Grade A (100/100).** The public registry API carries no security grade, and the graded v1 API needs an API key (no sign-up was made). Grades will only be recorded when actually read on a public skill page or verified from source — never invented. Registry `verified` flag: 0 of 4,065 Batch 1 candidates.

## Heuristic scan of owned skills (5,879) — triage, not a verdict

Method: file-extension scan + SKILL.md text patterns, documented in `CLASSIFIER.md`. Nothing executed. Flags are prose-sensitive: a skill that *mentions* an API or a password field flags the same as one that uses it.

| Flag | Skills | Reading |
|---|---|---|
| Network patterns (URLs/fetch/requests mentions) | 5,076 (86%) | Mostly documentation mentioning APIs — expected |
| Credential keywords (api_key/password/token/secret mentions) | 2,628 (45%) | Mostly "set your API key" instructions — check before giving any key |
| Shell-command patterns (bash/curl/powershell/sudo…) | 1,923 (33%) | Read commands before ever running them |
| Script files present in folder | 360 (6%) | Inspect before execution; never auto-run |
| Obfuscation markers (long base64/eval/exec patterns) | 127 (2%) | Highest-attention group |
| **Priority Review-High** | **319** | Obfuscation, or credential+network+script combo → `MANUAL-REVIEW.md` |

Review-High is a review queue, not a finding of malice. Quarantine rule: Review-High skills stay installed where they are (no bodies moved in Phase 1) but must not be relied on, and their scripts must not run, until manually reviewed. See `Quarantined/README.md`.

## Batch 2 grade-check summary (2026-12-30)

Top 100 new candidates grade-checked on public skillsdirectory pages: **A 67 · B 3 · C 1 · D 0 · F 0 · UNVERIFIED 29** (25 rate-limited, 4 no grade shown — no grades invented). Verdicts: approve 16, manual-inspection-first 29, hold 16, do-not-install-by-default 10, unverified-hold 29. Detail: `GRADE-CHECK-TOP100.md` / `.csv`.

Installed: **15 of 16 approved** (Kanban Codex Lane removed upstream, not installed), text-only, 7 script/config files excluded, nothing executed, no hooks/MCP/keys. Sources: NousResearch/hermes-official-plugins (MIT), JuliusBrussee/caveman (Apache-2.0), nexu-io/open-design (Apache-2.0). Owned total 5,879 → **5,894**.

## Discovery candidates

Remaining candidates stay NOT RATED until grade-checked; 29 UNVERIFIED need a slow re-fetch, 29 need manual inspection before any install.

## Standing rules

1. Read README/scripts/hooks before installing; ask before install scripts, hooks, MCP servers, API keys or spending.
2. Never execute downloaded scripts automatically; never expose keys/passwords/private files to a skill.
3. Skip already-installed; never overwrite existing skills silently.
4. Installer enforces: exact-command confirmation, Grade F refusal, Grade D type-the-name, NOT RATED/C extra warning, shell-chaining commands refused, uninstall only for manifest-managed installs, owned `custom-skills` never touched.
5. Updates never replace a trusted skill silently — `tools/update_check.py` only reports; re-audit on change.
6. Defensive/authorized security skills only.

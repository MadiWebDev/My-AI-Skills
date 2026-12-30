# Decisions

## 2026-12-30 — Phase 1 architecture
- **Repo = catalog, not bodies.** `MadiWebDev/My-AI-Skills` will hold catalog CSV/XLSX, category indexes, installer, update automation and security/duplicate reports. Skill bodies install on demand from original repositories after confirmation. Reason: skillsdirectory.com indexes 891,607 listings, mostly duplicates/forks; wholesale copying is infeasible, license-unclean and a security risk.
- **Owned bodies stay put.** The 5,879 already-installed skills remain in `~/workspace/custom-skills` and are catalogued by local path; nothing moved, deleted or overwritten.
- **No grade API sign-up.** Registry API (public, no grades) used for discovery; v1 graded API needs a key — not signed up. All grades NOT RATED until verified from a public page/source.
- **Honest unknowns.** Unknown source/license/grade stays blank/UNVERIFIED/NOT RATED. Stars recorded as registry-reported ranking signal only (repository-level, sometimes implausible).
- **Partial coverage stated.** Batch 1 = top 100 × 45 searches (A–O). Never claim complete catalog coverage.
- **Safe installer defaults.** Confirm-everything, Grade F refused, no install-all, manifest-only uninstall, owned set untouchable. PowerShell untested on Windows (no pwsh on build VM) — first run must be `-DryRun`.
- **OpenClaw path UNVERIFIED** (official docs fetch blocked 403); OpenCode Windows config path caveat. See AGENT-COMPATIBILITY.md.
- **Push deferred.** Local git commit only in Phase 1; GitHub push needs user approval taps. Catalog CSV/XLSX/discovery CSV each exceed the ~128KB push_files single-file limit and will need GitHub web-UI upload (or split/LFS decision) — see PROGRESS.md.

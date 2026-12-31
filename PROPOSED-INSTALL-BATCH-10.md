# Proposed Install Batch 10 — 10 skills (2026-12-31, INSTALLED 10 of 10)

Grade-check of candidates 801–900 (ranks 1708–1827): A 74, B 7, C 3, D 2, F 1, UNVERIFIED 13. Proposed below: 10 distinct-capability skills (9 Grade-A 100/100 + 1 Grade-A title-only), MIT, zero folder collisions, to be installed text-only (bundled scripts/bin excluded). The list is **not padded** with offensive (Decepticon red-team catalog), scraping, browser-automation, paid-key, account-action, repo-internal, license-held (FastGPT additional conditions, cmux GPL/BUSL), or router/persona-duplicate skills.

## Core (6) — Grade A 100/100, distinct

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 1714 | Rag Milvus | `rag-milvus` | davila7/claude-code-templates | MIT | SKILL.md only shown |
| 1761 | Colima | `colima` | abiosoft/colima | MIT | README.md, SKILL.md, references/*.md; no scripts/hooks |
| 1771 | Design Qa | `design-qa` | alirezarezvani/claude-skills | MIT | SKILL.md, assets, references; scripts/*.py (exclude) |
| 1774 | Fda Consultant Specialist | `fda-consultant-specialist` | alirezarezvani/claude-skills | MIT | SKILL.md, 5 references; scripts/*.py (exclude) |
| 1777 | Kubernetes Operator | `kubernetes-operator` | alirezarezvani/claude-skills | MIT | SKILL.md, assets, references; scripts/*.py (exclude) |
| 1785 | Memory Engineering | `memory-engineering` | alirezarezvani/claude-skills | MIT | SKILL.md, assets, references; scripts/*.py (exclude) |

Notes: 1714 builds/evaluates persistent document retrieval with Milvus/Milvus Lite — no owned Milvus skill. 1761 is the Colima container-runtime guide (Docker/containerd/Kubernetes on macOS/Linux) — no owned Colima skill. 1771 gates rendered UI before ship (dead controls, placeholder copy, WCAG 2.2 focus/contrast/reflow in a real browser). 1774 covers FDA medical-device pathways (510(k)/De Novo/PMA, QMSR, device cybersecurity). 1777 builds/reviews Kubernetes operators and CRDs with reconcile loops. 1785 designs/prices agent memory systems (long context vs RAG vs graph, forgetting-policy gating).

## Optional (4)

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 1750 | Deslop | `deslop` | every-app/open-seo | MIT | no file list shown; Grade A title-only |
| 1778 | Marketing Context | `marketing-context` | alirezarezvani/claude-skills | MIT | SKILL.md, template; scripts/context_validator.py (exclude) |
| 1790 | Pw Review | `pw-review` | alirezarezvani/claude-skills | MIT | SKILL.md, anti-patterns.md; no scripts |
| 1814 | Beads | `beads` | gastownhall/beads | MIT | SKILL.md, agents/openai.yaml (exclude yaml) |

Notes: 1750 removes AI writing patterns from prose while keeping specifics and voice. 1778 captures ICP/positioning/brand voice into a shared product-marketing-context file for other marketing skills. 1790 reviews Playwright test files for anti-patterns and coverage gaps (review only, no browser execution). 1814 uses the Beads/bd CLI for durable project task tracking and multi-session handoff (CLI itself not installed by the skill text).

## Proof / method

- Selection: DISCOVERY-BATCH-1.csv, Already Owned = No, Rank order, excluding slugs in GRADE-CHECK-TOP100/101-200/201-300/301-400/401-500/501-600/601-700/701-800 → ranks 1708–1827.
- Each skillsdirectory page fetched sequentially in two halves; zero 429s, zero failures. Grades/scores/dates copied exactly; blank where title-only (28); 13 pages with no grade recorded UNVERIFIED, never invented.
- Licenses verified from source-repo LICENSE files via GitHub (22 repos): MIT ×13, Apache-2.0 ×6, FastGPT Apache-2.0+additional-conditions held, cmux GPL-3.0-or-later/BUSL-1.1 held. No AGPL/CC-NC holds; one CC-BY-4.0 skill-level note held (1716).
- Zero-collision proof: all 10 proposed folder names checked against the `~/workspace/custom-skills` listing (5,962 owned skill folders) on 2026-12-31 — `rag-milvus`, `colima`, `design-qa`, `fda-consultant-specialist`, `kubernetes-operator`, `memory-engineering`, `deslop`, `marketing-context`, `pw-review`, `beads` all absent. Re-check at install time.
- Install rule if approved: text-only (SKILL.md + references/assets/templates + LICENSE), exclude scripts/bin/hooks/MCP/package/agents files, nothing executed, no keys, one batch, counts verified before/after — same as Batches 3–9. If any source repo triggers the security execution-risk check on clone, stop and ask for a fresh explicit yes naming that repo. Note: 6 of 10 are from alirezarezvani/claude-skills (untested for the check).

## Not proposed — reasons (summary)

- Manual-inspection (32): overlap/router/persona/title-only/script-bundled A skills (1720, 1722, 1725, 1738, 1739, 1741, 1747, 1755, 1762, 1765, 1767, 1768, 1769, 1773, 1775, 1776, 1779, 1780, 1782, 1786, 1787, 1791, 1792, 1793, 1794, 1797, 1798, 1799, 1800, 1801, 1804, 1813).
- Hold (20): paid keys/account actions (1715, 1721, 1723, 1748, 1752, 1756, 1806, 1816), repo-internal workflows (1731, 1732, 1733, 1734, 1749, 1751, 1753, 1808, 1809, 1811), license-held (1716 CC-BY-4.0 note, 1815 cmux GPL/BUSL).
- Do-not-install (25): Grade F/C/D critical findings (1759, 1758, 1772, 1795, 1735, 1737), critical-finding Grade B (1743, 1744, 1757, 1826), curl install.sh deploy (1810), browser automation (1708, 1742, 1760, 1770, 1789, 1802, 1812), offensive Decepticon set (1818, 1819, 1821, 1822, 1823, 1825, 1827). Plus UNVERIFIED offensive/scraping 1754/1817/1820/1824 — do-not-install regardless of future grade.
- Unverified-hold (13): 1710, 1719, 1724, 1736, 1754, 1766, 1783, 1784, 1788, 1803, 1817, 1820, 1824 — no grade shown; left NOT RATED in the discovery CSV.

**Status: INSTALLED 10 of 10 text-only 2026-12-31** (5,962 → 5,972), zero collisions/overwrites, bundled scripts/bin/agents files excluded, nothing executed.

# Grade-Check 801–900 — Report (2026-12-31, Batch 10)

Candidates 801–900 = ranks 1708–1827 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–9 slugs). Each public skillsdirectory page fetched sequentially in two halves; zero 429 rate-limit hits, zero fetch failures. Grades/scores/dates recorded exactly as shown — blank where the page showed the letter in the title only; never invented.

## Counts

- Grades: **A 74, B 7, C 3, D 2, F 1, UNVERIFIED 13** (sum 100). Scores shown: 100/100 ×44, 96/100 ×3, 92/100 ×4, 88/100 ×4, 71/100 ×2, 69/100 ×1, 10/100 ×1; 28 title-only grades with blank score/date.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 32**, **hold 20**, **do-not-install 25**, **unverified-hold 13** (sum 100).
- UNVERIFIED (no grade anywhere on page): 1710, 1719, 1724, 1736, 1754, 1766, 1783, 1784, 1788, 1803, 1817, 1820, 1824.
- DISCOVERY-BATCH-1.csv updated for the 87 verified rows only (`Grade-verified 2026-12-31 (Batch 10)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade10.csv` kept local (gitignored).
- Candidates grade-checked now **900/2,971**; installed unchanged at 5,962.

## Repository concentration (honest warning)

alirezarezvani/claude-skills 39, davila7/claude-code-templates 12, BitterSecurity/Decepticon 11, every-app/open-seo 5, garrytan/gbrain 4, yikart/AiToEarn 4, labring/FastGPT 4, iOfficeAI/OfficeCLI 3, and 18 more across 14 repos (22 total). The Decepticon cluster is an offensive red-team catalog (C2 channels, container/K8s escape, RBAC abuse, LLM poisoning) — do-not-install under the defensive-only policy regardless of letter grade. Many alirezarezvani entries are routers/personas overlapping owned skills — manual-inspection, not proposed. gbrain/open-seo/FastGPT/sim/cmux entries are largely repo-internal workflows — held.

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub (2026-12-31, 22 repos): MIT — alirezarezvani, davila7, garrytan, every-app, yikart, nanocoai, qwibitai, openai, abiosoft, Yeachan-Heo, alchaincyf, supermemoryai, gastownhall; Apache-2.0 — iOfficeAI, jackwener, topoteretes, simstudioai, vercel, BitterSecurity. Held on license: labring/FastGPT (Apache-2.0 with additional FastGPT conditions — multi-tenant SaaS/logo restrictions) and manaflow-ai/cmux (GPL-3.0-or-later, BUSL-1.1 for server directories). Regulatory Threat Model (1716) page notes CC-BY-4.0 for the skill inside an MIT repo — held pending verification.

Critical findings (do-not-install regardless of letter grade):

- **Convert To Docker (1759, Grade F 10/100)** — shell-pipe, remote-script execution, destructive ops, startup-script persistence.
- **9router Embeddings / Image (1743/1744, Grade B 88/100)** — critical credential-exfiltration-via-HTTP pattern.
- **Add AnyDoc (1757, Grade B 88/100)** — critical downloads-and-executes-remote-scripts.
- **Add Rtk (1758, Grade C 71/100)** — shell-pipe + remote-script execution + installs a PreToolUse hook.
- **Docker Development (1772, Grade C 69/100)** — critical sensitive-directory access, high destructive filesystem ops.
- **Security Pen Testing (1795, Grade C 71/100)** — offensive pentesting, critical sensitive-directory access.
- **K8s Pod Escape (1826, Grade B 88/100)** — offensive privilege escalation, critical credential-exfiltration finding.
- **Officecli Data Dashboard / Xlsx (1735/1737, Grade D title-only)** — require installing a binary via remote shell script.
- **Deploy (1810, Grade A 96/100)** — downloads and runs install.sh via curl, returns root credentials.

Do-not-install (25): the critical-finding skills above, browser automation (1708, 1742, 1760, 1770, 1789, 1802, 1812), and the offensive Decepticon set (1818, 1819, 1821, 1822, 1823, 1825, 1826, 1827). UNVERIFIED offensive/scraping skills 1754 (social-media crawling/downloading incl. YouTube), 1817 (C2 channels), 1820 (data/model poisoning) and 1824 (improper output handling) are do-not-install regardless of any future grade.

Paid keys / credentials / account actions held: Railway deploys/services (1715, 1721), Sora/OpenAI key (1723), gbrain DB/storage credentials (1732, 1734), Supermemory API key (1748, Grade B), OpenSEO paid credits/MCP (1751, 1752), AiToEarn paid generation credits (1756, 1806), Vercel AI Gateway keys (1816, Grade B).

## Recommended installs (distinct, text-only install)

### Core (6) — Grade A 100/100

- Rag Milvus (1714, davila7, MIT) → `rag-milvus`
- Colima (1761, abiosoft, MIT) → `colima`
- Design Qa (1771, alirezarezvani, MIT) → `design-qa`
- Fda Consultant Specialist (1774, alirezarezvani, MIT) → `fda-consultant-specialist`
- Kubernetes Operator (1777, alirezarezvani, MIT) → `kubernetes-operator`
- Memory Engineering (1785, alirezarezvani, MIT) → `memory-engineering`

### Optional (4)

- Deslop (1750, every-app, MIT, Grade A title-only) → `deslop`
- Marketing Context (1778, alirezarezvani, MIT, A 100/100) → `marketing-context`
- Pw Review (1790, alirezarezvani, MIT, A 100/100) → `pw-review`
- Beads (1814, gastownhall, MIT, A 100/100) → `beads`

All 10 proposed folders verified free against the 5,962 owned skill folders (zero collisions). Nothing installed or pushed yet — awaiting user approval. See PROPOSED-INSTALL-BATCH-10.md.

**Install outcome 2026-12-31:** all 10 proposed skills installed text-only (5,962 → 5,972), zero overwrites.

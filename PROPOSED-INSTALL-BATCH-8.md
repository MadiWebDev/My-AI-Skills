# Proposed Install Batch 8 — 10 skills (2026-12-31, INSTALLED 10 of 10)

Grade-check of candidates 601–700 (ranks 1465–1580): A 79, B 4, C 1, UNVERIFIED 16. Proposed below: 10 Grade-A distinct-capability text-only skills (9 at A 100/100, 1 defensive at A 96/100), MIT/Apache-2.0, zero folder collisions. This batch is repo-internal-heavy (PostHog 23, Tabler/Langfuse/WeKnora internal) with a 9-skill Oracle→Postgres family proposed once — the list is **not padded** with internal, paid-key, browser-automation, offensive, or duplicate-family skills.

## Core (6) — Grade A 100/100, distinct, text-only

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 1468 | Ios Testing Debugging | `ios-testing-debugging` | github/awesome-copilot | MIT | SKILL.md, 4 references/*.md |
| 1469 | Java Debugging | `java-debugging` | github/awesome-copilot | MIT | SKILL.md, references/stack-traces.md |
| 1481 | Qdrant Monitoring | `qdrant-monitoring` | github/awesome-copilot | MIT | SKILL.md, debugging/SKILL.md, setup/SKILL.md |
| 1483 | React Container Presentation Component | `react-container-presentation-component` | github/awesome-copilot | MIT | SKILL.md, 2 references/*.md |
| 1513 | Sql Code Review | `sql-code-review` | github/awesome-copilot | MIT | SKILL.md (no file list shown) |
| 1514 | Clean Data Xls | `clean-data-xls` | anthropics/financial-services | Apache-2.0 | SKILL.md (no file list shown) |

Notes: 1468 covers Swift Testing/XCTest/XCUIAutomation/Instruments debugging. 1469 is systematic Java debugging (JDWP/jdb/IDE attach, Spring Boot/Quarkus) — guidance only, nothing bundled. 1481 is Qdrant Prometheus/Grafana/health-check observability (no owned qdrant skills). 1483 is the React Container/Presentation pattern with TypeScript/SCSS rules. 1513 is cross-dialect SQL security/quality review. 1514 cleans messy spreadsheets (whitespace, casing, numbers-as-text, dates, duplicates) — generic, not finance-specific.

## Optional (4) — Grade A, text-only

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 1480 | Qdrant Deployment Options | `qdrant-deployment-options` | github/awesome-copilot | MIT | SKILL.md (no file list shown) |
| 1492 | Agent Owasp Compliance | `agent-owasp-compliance` | github/awesome-copilot | MIT | SKILL.md (no file list shown) |
| 1503 | Migrating Oracle To Postgres Stored Procedures | `migrating-oracle-to-postgres-stored-procedures` | github/awesome-copilot | MIT | SKILL.md (no file list shown) |
| 1548 | Typescript Best Practices | `typescript-best-practices` | Yeachan-Heo/oh-my-claudecode | MIT | SKILL.md, references/patterns.md |

Notes: 1480 pairs with 1481 (Docker vs Cloud vs embedded Qdrant selection). 1492 audits an AI-agent codebase against the OWASP Agentic Top 10 — defensive, A 96/100 with a medium installs-packages finding, so install text-only and never run runtime installs from it. 1503 is the single representative of the 9-skill Oracle→Postgres family (PL/SQL → PL/pgSQL). 1548 is schema-first TypeScript type discipline; overlaps owned TypeScript skills but is a focused reference.

## Proof / method

- Selection: DISCOVERY-BATCH-1.csv, Already Owned = No, Rank order, excluding slugs in GRADE-CHECK-TOP100/101-200/201-300/301-400/401-500/501-600 → ranks 1465–1580.
- Each skillsdirectory page fetched sequentially via browser.open in two halves; zero 429s, zero failures. Grades/scores/dates copied exactly; blank where title-only (24 A + 2 B); 16 pages with no grade recorded UNVERIFIED, never invented.
- Licenses verified from source-repo LICENSE files via GitHub (13 repos): MIT / MIT-outside-ee (PostHog, Langfuse) / Apache-2.0 only — no license holds this batch.
- Zero-collision proof: all 10 proposed folder names checked against the `~/workspace/custom-skills` listing (5,942 owned skill folders) on 2026-12-31 — `ios-testing-debugging`, `java-debugging`, `qdrant-monitoring`, `react-container-presentation-component`, `sql-code-review`, `clean-data-xls`, `qdrant-deployment-options`, `agent-owasp-compliance`, `migrating-oracle-to-postgres-stored-procedures`, `typescript-best-practices` all absent. Re-check at install time.
- Install rule if approved: text-only (SKILL.md + references/assets + LICENSE), no scripts/hooks/MCP/keys executed or installed, one batch, counts verified before/after — same as Batches 3–7. Note github/awesome-copilot triggered the security execution-risk check in Batch 7 and needed the user's explicit blocked-repo yes; expect the same. If any source repo triggers that check on clone, stop and ask for a fresh explicit yes naming that repo.

## Not proposed — reasons (summary)

- Manual-inspection (28): title-only/overlap (1470, 1471, 1484, 1486, 1489, 1491, 1499, 1505, 1508, 1516, 1549), bundled scripts (1472, 1485, 1545, 1546, 1551), MCP generators (1502), generic 20-file Tools bundle (1512), financial-services set (1515, 1517, 1519, 1520), Grade B paid Azure (1501), PostHog MCP analytics (1525), WeKnora Shared Grade B credentials (1566), game-studio hook skills (1571, 1572), Defending Llms With Guardrails Grade B critical-pattern finding (1577).
- Hold (34): repo-internal PostHog (1524, 1527–1530, 1532, 1534–1536, 1538, 1540, 1541, 1550), Tabler internal (1509–1511), WeKnora internal/API-key (1564, 1565), Langfuse internal (1567), paid keys/subscriptions (1474, 1475, 1500), Azure account actions (1465, 1466), Oracle→Postgres family duplicates (1473, 1497, 1498, 1504, 1506), PostHog product/billing workflows (1522, 1523, 1537, 1542), niche ingress-nginx backport (1467).
- Do-not-install (12): 1476/1477/1478 Playwright MCP automation, 1488 screenshot automation, 1543 logged-in browser attach, 1544 page scraping, 1569/1570 Playwright browser automation, 1573 offensive assessment, 1574 Grade C critical credential findings, 1576 LLM red-teaming, 1526 Grade B critical credential-exfiltration findings. Plus UNVERIFIED 1575/1578/1579/1580 security/cloud-deception — do-not-install/inspection-only regardless of future grade.
- Unverified-hold (16): 1479, 1482, 1487, 1493, 1495, 1496, 1507, 1521, 1531, 1533, 1539, 1563, 1575, 1578, 1579, 1580 — no grade shown; left NOT RATED in the discovery CSV.

## Install outcome (2026-12-31)

Installed 10 of 10 text-only after user approval, including explicit blocked-repo yes for github/awesome-copilot: ios-testing-debugging, java-debugging, qdrant-monitoring, react-container-presentation-component, sql-code-review, qdrant-deployment-options, agent-owasp-compliance, migrating-oracle-to-postgres-stored-procedures (github/awesome-copilot @ae3bbb4, MIT), clean-data-xls (anthropics/financial-services, Apache-2.0), typescript-best-practices (Yeachan-Heo/oh-my-claudecode, MIT). Repo-root LICENSE added to each. Counts 5,942 → 5,952, zero collisions/overwrites, nothing executed, no scripts/hooks/MCP/executables/package installs.

# Grade-Check 601–700 — Report (2026-12-31, Batch 8)

Candidates 601–700 = ranks 1465–1580 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–7 slugs). Each public skillsdirectory page fetched sequentially in two halves; zero 429 rate-limit hits, zero fetch failures. Grades/scores/dates recorded exactly as shown — blank where the page showed the letter in the title only; never invented.

## Counts

- Grades: **A 79, B 4, C 1, D 0, F 0, UNVERIFIED 16** (sum 100). Scores shown: 100/100 ×49, 96/100 ×2 (1492, 1573), 92/100 ×4 (1474, 1485, 1525, 1576), 84/100 ×1 (1577, Grade B), 75/100 ×1 (1526, Grade B), 71/100 ×1 (1574, Grade C); 24 title-only A and 2 title-only B grades with blank score/date.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 28**, **hold 34**, **do-not-install 12**, **unverified-hold 16** (sum 100).
- UNVERIFIED (no grade anywhere on page): 1479, 1482, 1487, 1493, 1495, 1496, 1507, 1521, 1531, 1533, 1539, 1563, 1575, 1578, 1579, 1580.
- DISCOVERY-BATCH-1.csv updated for the 84 verified rows only (`Grade-verified 2026-12-31 (Batch 8)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade8.csv` kept local (gitignored).
- Candidates grade-checked now **700/2,971**; installed unchanged at 5,942.

## Repository concentration (honest warning)

github/awesome-copilot 43, PostHog/posthog 23, mukul975/Anthropic-Cybersecurity-Skills 8, anthropics/financial-services 6, Yeachan-Heo/oh-my-claudecode 6, tabler/tabler 3, Tencent/WeKnora 3, agentscope-ai/QwenPaw 2, Donchitos/Claude-Code-Game-Studios 2, and 1 each from can1357/oh-my-pi, datalab-to/marker, chakra-ui/chakra-ui, langfuse/langfuse (13 total). Most PostHog/Tabler/Langfuse/WeKnora entries are repo-internal contributor or product workflows — held, not proposed. The Oracle→Postgres migration family (9 skills) is proposed once (1503), not nine times.

## License / policy flags

Licenses verified from source-repo LICENSE files via GitHub (2026-12-31): MIT — awesome-copilot, oh-my-claudecode, tabler, WeKnora, Claude-Code-Game-Studios, oh-my-pi, chakra-ui; MIT outside `ee/` — PostHog, Langfuse; Apache-2.0 — Anthropic-Cybersecurity-Skills, anthropics/financial-services, QwenPaw, marker. No AGPL/GPL/CC-NC/custom-license holds this batch.

Critical findings (do-not-install regardless of letter grade):

- **Debugging Signals Pipeline (1526, Grade B 75/100)** — critical credential-exfiltration + remote-script findings; repo-internal PostHog.
- **Auditing Kubernetes Rbac Privilege Escalation (1574, Grade C 71/100)** — critical sensitive-directory access + sends env vars/credentials externally; offensive.
- **Defending Llms With Guardrails (1577, Grade B 84/100)** — defensive, but critical "ignore previous instructions" pattern finding (example jailbreak payloads) + bundled script: manual-inspection first, not proposed.

Do-not-install (12): Playwright MCP automation (1476, 1477, 1478), Ui Screenshots automation (1488), Browser with logged-in-session attach (1543), Content Anatomy page scraping (1544), Browser Visible En/Zh Playwright automation (1569, 1570), Assessing Vector And Embedding Weaknesses (1573, offensive assessment), Auditing Kubernetes Rbac Privilege Escalation (1574), Continuous Llm Red Teaming (1576, offensive), Debugging Signals Pipeline (1526, critical findings). UNVERIFIED security/cloud-deception skills 1575, 1578, 1579, 1580 are do-not-install/inspection-only regardless of any future grade (defensive-only policy).

Paid keys / credentials / account actions held: Entra Agent User (1465), Foundry Agent Sync (1466), Nano Banana Pro Openrouter (1474, paid OpenRouter key + script), Pinecone Rag (1475), Flowstudio Power Automate Monitoring (1500, paid Pro+), Foundry Hosted Agent Copilotkit (1501, Grade B, paid Azure), Weknora Rag Search/Shared (1565/1566, API key), Analyze Cloud Costs (1567, internal cloud data).

## Recommended installs (Grade A, distinct, text-only, MIT/Apache-2.0)

### Core (6) — all A 100/100

- Ios Testing Debugging (1468, github/awesome-copilot) → `ios-testing-debugging`
- Java Debugging (1469, github/awesome-copilot) → `java-debugging`
- Qdrant Monitoring (1481, github/awesome-copilot) → `qdrant-monitoring`
- React Container Presentation Component (1483, github/awesome-copilot) → `react-container-presentation-component`
- Sql Code Review (1513, github/awesome-copilot) → `sql-code-review`
- Clean Data Xls (1514, anthropics/financial-services, Apache-2.0) → `clean-data-xls`

### Optional (4)

- Qdrant Deployment Options (1480, github/awesome-copilot, A 100/100) → `qdrant-deployment-options`
- Agent Owasp Compliance (1492, github/awesome-copilot, A 96/100, defensive) → `agent-owasp-compliance`
- Migrating Oracle To Postgres Stored Procedures (1503, github/awesome-copilot, A 100/100) → `migrating-oracle-to-postgres-stored-procedures`
- Typescript Best Practices (1548, Yeachan-Heo/oh-my-claudecode, A 100/100) → `typescript-best-practices`

All 10 proposed folders verified free against the 5,942 owned skill folders (zero collisions). Update 2026-12-31: 10 of 10 installed text-only after user approval (incl. explicit blocked-repo yes for github/awesome-copilot), counts 5,942 → 5,952. See PROPOSED-INSTALL-BATCH-8.md.

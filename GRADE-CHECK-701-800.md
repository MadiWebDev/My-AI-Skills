# Grade-Check 701–800 — Report (2026-12-31, Batch 9)

Candidates 701–800 = ranks 1581–1707 from DISCOVERY-BATCH-1.csv (Already Owned = No, Rank order, excluding Batches 2–8 slugs). Each public skillsdirectory page fetched sequentially in two halves; zero 429 rate-limit hits, zero fetch failures. Grades/scores/dates recorded exactly as shown — blank where the page showed the letter in the title only; never invented.

## Counts

- Grades: **A 57, B 9, C 1, D 2, F 2, UNVERIFIED 29** (sum 100). Scores shown: 100/100 ×40, 96/100 ×6, 92/100 ×5, 88/100 ×2, 75/100 ×2, and 89/100, 84/100, 80/100, 51/100 (D), 46/100 (D), 38/100 (F), 17/100 (F) ×1 each; 9 title-only grades (6 A, 2 B, 1 C) with blank score/date.
- Verdicts: **approve 10** (6 core + 4 optional), **manual-inspection 22**, **hold 23**, **do-not-install 16**, **unverified-hold 29** (sum 100).
- UNVERIFIED (no grade anywhere on page): 1581, 1583, 1584, 1588, 1591, 1595, 1597, 1598, 1606, 1611, 1612, 1616, 1617, 1620, 1626, 1628, 1629, 1632, 1633, 1636, 1639, 1640, 1643, 1648, 1652, 1653, 1654, 1656, 1703.
- DISCOVERY-BATCH-1.csv updated for the 71 verified rows only (`Grade-verified 2026-12-31 (Batch 9)`); row count unchanged 4,065; backup `DISCOVERY-BATCH-1.pre-grade9.csv` kept local (gitignored).
- Candidates grade-checked now **800/2,971**; installed unchanged at 5,952.

## Repository concentration (honest warning)

mukul975/Anthropic-Cybersecurity-Skills 78, davila7/claude-code-templates 19, and 1 each from medusajs/medusa, freestylefly/awesome-gpt-image-2, AgriciDaniel/claude-seo (5 total). This is a cybersecurity-heavy batch: most mukul975 entries are defensive detection/forensics/hardening playbooks (many bundling `scripts/agent.py`, excluded on any text-only install), but the offensive ones (exploitation, container escape, Pacu) are do-not-install under the defensive-only policy regardless of letter grade. Davila7 entries include scraping/data-feed and deployment/account-action skills — held or rejected, not proposed.

## License / policy flags

Licenses verified from source-repo LICENSE/README via GitHub (2026-12-31): Apache-2.0 — mukul975/Anthropic-Cybersecurity-Skills; MIT — davila7/claude-code-templates, freestylefly/awesome-gpt-image-2, AgriciDaniel/claude-seo; MIT core with enterprise packages separate — medusajs/medusa. No AGPL/GPL/CC-NC/custom-license holds this batch.

Critical findings (do-not-install regardless of letter grade):

- **Escaping Containers To Host (1582, Grade D 46/100)** — offensive container-escape exploitation; critical shell-pipe + sensitive-directory findings.
- **Detecting Aws Credential Exposure With Trufflehog (1599, Grade D 51/100)** — defensive in intent, but critical shell-pipe + credential-exfiltration-pattern findings.
- **Implementing Canary Tokens for Network Intrusion (1618, Grade F 38/100)** — critical sensitive-directory access findings (×3).
- **Securing Container Registry Images (1655, Grade F 17/100)** — critical shell-pipe, credential-exfiltration-pattern and remote-script findings.
- **Cf Crawl (1679, Grade C title-only)** — website scraping via Cloudflare Browser Rendering API + account key.

Do-not-install (16): the 4 D/F above, Cf Crawl scraping (1679), offensive exploitation/testing (1585 prompt-injection testing, 1602 BOPLA active testing, 1607/1608 API exploitation, 1609 NoSQL injection Grade B, 1634 AWS privilege-escalation assessment, 1641 Pacu cloud pentesting, 1658 mass-assignment probing Grade B, 1659 API pentest), and scraping (1682 Bright Data data feeds, 1686 design-mirror site scraping). UNVERIFIED offensive skills 1583 (Pacu exploitation) and 1606 (API injection exploitation) are do-not-install regardless of any future grade.

Paid keys / credentials / account actions held: MISP feed API key (1593), GuardDuty auto-quarantine (1600), AWS IAM/Macie/KMS/WAF/ZTNA account changes (1613, 1614, 1621, 1623, 1630), Cloudflare DDoS config (1622), cloud forensics/containment admin actions (1637, 1638), Matomo API key (1666), agent-management CLI account actions (1674), Cloudflare/Railway deploys (1680, 1685), Figma token/MCP (1687, 1692), GA4 service-account credentials (1696), ransomware-wallet paid APIs (1590), CSPM cloud credentials (1619).

## Recommended installs (Grade A 100/100, distinct, text-only install)

### Core (6)

- Analyzing Apt Group With Mitre Navigator (1587, mukul975, Apache-2.0) → `analyzing-apt-group-with-mitre-navigator`
- Detecting Anomalies In Industrial Control Systems (1596, mukul975, Apache-2.0) → `detecting-anomalies-in-industrial-control-systems`
- Detecting Compromised Cloud Credentials (1603, mukul975, Apache-2.0) → `detecting-compromised-cloud-credentials`
- Hunting For Living Off The Cloud Techniques (1610, mukul975, Apache-2.0) → `hunting-for-living-off-the-cloud-techniques`
- Performing Network Packet Capture Analysis (1644, mukul975, Apache-2.0) → `performing-network-packet-capture-analysis`
- Performing Nist Csf Maturity Assessment (1645, mukul975, Apache-2.0) → `performing-nist-csf-maturity-assessment`

### Optional (4)

- Securing Serverless Functions (1657, mukul975, Apache-2.0) → `securing-serverless-functions`
- Gpt Image 2 Style Library (1660, freestylefly, MIT) → `gpt-image-2-style-library`
- Excel Analysis (1690, davila7, MIT) → `excel-analysis`
- Otif Analysis (1705, davila7, MIT) → `otif-analysis`

All 10 proposed folders verified free against the 5,952 owned skill folders (zero collisions). Update 2026-12-31: 10 of 10 installed text-only after user approval (incl. explicit blocked-repo yes for mukul975/Anthropic-Cybersecurity-Skills), counts 5,952 → 5,962; bundled scripts/bin/package/agents files excluded. See PROPOSED-INSTALL-BATCH-9.md.

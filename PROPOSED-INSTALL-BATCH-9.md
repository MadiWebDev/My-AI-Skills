# Proposed Install Batch 9 — 10 skills (2026-12-31, INSTALLED 10 of 10)

Grade-check of candidates 701–800 (ranks 1581–1707): A 57, B 9, C 1, D 2, F 2, UNVERIFIED 29. Proposed below: 10 Grade-A 100/100 distinct-capability skills, Apache-2.0/MIT, zero folder collisions, installed text-only (bundled scripts/bin excluded). This batch is cybersecurity-heavy (mukul975 78/100) — the list is **not padded** with offensive, scraping, paid-key, account-action, or duplicate-family skills; only defensive/general skills are proposed.

## Core (6) — Grade A 100/100, defensive, distinct

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 1587 | Analyzing Apt Group With Mitre Navigator | `analyzing-apt-group-with-mitre-navigator` | mukul975/Anthropic-Cybersecurity-Skills | Apache-2.0 | SKILL.md, scripts/agent.py (exclude), LICENSE, references/api-reference.md |
| 1596 | Detecting Anomalies In Industrial Control Systems | `detecting-anomalies-in-industrial-control-systems` | mukul975/Anthropic-Cybersecurity-Skills | Apache-2.0 | SKILL.md, scripts/agent.py (exclude), LICENSE, references/api-reference.md |
| 1603 | Detecting Compromised Cloud Credentials | `detecting-compromised-cloud-credentials` | mukul975/Anthropic-Cybersecurity-Skills | Apache-2.0 | SKILL.md, scripts/agent.py (exclude), LICENSE, references/api-reference.md |
| 1610 | Hunting For Living Off The Cloud Techniques | `hunting-for-living-off-the-cloud-techniques` | mukul975/Anthropic-Cybersecurity-Skills | Apache-2.0 | SKILL.md, scripts/agent.py + process.py (exclude), assets/template.md, LICENSE, 3 references |
| 1644 | Performing Network Packet Capture Analysis | `performing-network-packet-capture-analysis` | mukul975/Anthropic-Cybersecurity-Skills | Apache-2.0 | SKILL.md, scripts/agent.py + process.py (exclude), assets/template.md, LICENSE, 3 references |
| 1645 | Performing Nist Csf Maturity Assessment | `performing-nist-csf-maturity-assessment` | mukul975/Anthropic-Cybersecurity-Skills | Apache-2.0 | SKILL.md, scripts/agent.py + process.py (exclude), assets/template.md, LICENSE, 3 references |

Notes: 1587 maps APT TTPs to MITRE ATT&CK Navigator layers for detection-gap analysis. 1596 is OT/ICS anomaly detection (Modbus/DNP3/OPC UA baselines) — no owned ICS skill. 1603 detects compromised cloud credentials via anomalous API/impossible-travel analysis. 1610 hunts abuse of legitimate cloud/SaaS services for C2/staging/exfiltration. 1644 is PCAP forensics (Wireshark/tshark) for exfiltration/C2/malware delivery. 1645 is NIST CSF 2.0 maturity assessment with tier scoring — no owned NIST CSF skill.

## Optional (4) — Grade A 100/100, text-only install

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 1657 | Securing Serverless Functions | `securing-serverless-functions` | mukul975/Anthropic-Cybersecurity-Skills | Apache-2.0 | SKILL.md, scripts/agent.py (exclude), LICENSE, references/api-reference.md |
| 1660 | Gpt Image 2 Style Library | `gpt-image-2-style-library` | freestylefly/awesome-gpt-image-2 | MIT | SKILL.md, references/style-library.md; exclude bin/install.mjs, package.json, agents/openai.yaml |
| 1690 | Excel Analysis | `excel-analysis` | davila7/claude-code-templates | MIT | SKILL.md (no file list shown) |
| 1705 | Otif Analysis | `otif-analysis` | davila7/claude-code-templates | MIT | SKILL.md (no file list shown) |

Notes: 1657 hardens Lambda/Azure/GCP functions (least-privilege IAM, secrets, input validation). 1660 is a GPT-Image2 visual-style/prompt-template library (generation itself may need paid model access; the skill text does not). 1690 analyzes .xlsx with pandas/pivots/charts — overlaps owned excel-author/excel-automation but is analysis-focused. 1705 audits OTIF delivery performance and measurement-definition gaps.

## Proof / method

- Selection: DISCOVERY-BATCH-1.csv, Already Owned = No, Rank order, excluding slugs in GRADE-CHECK-TOP100/101-200/201-300/301-400/401-500/501-600/601-700 → ranks 1581–1707.
- Each skillsdirectory page fetched sequentially in two halves; zero 429s, zero failures. Grades/scores/dates copied exactly; blank where title-only (9); 29 pages with no grade recorded UNVERIFIED, never invented.
- Licenses verified from source-repo LICENSE/README via GitHub (5 repos): Apache-2.0 (mukul975), MIT (davila7, freestylefly, AgriciDaniel), MIT core/enterprise-separate (medusa) — no license holds this batch.
- Zero-collision proof: all 10 proposed folder names checked against the `~/workspace/custom-skills` listing (5,952 owned skill folders) on 2026-12-31 — `analyzing-apt-group-with-mitre-navigator`, `detecting-anomalies-in-industrial-control-systems`, `detecting-compromised-cloud-credentials`, `hunting-for-living-off-the-cloud-techniques`, `performing-network-packet-capture-analysis`, `performing-nist-csf-maturity-assessment`, `securing-serverless-functions`, `gpt-image-2-style-library`, `excel-analysis`, `otif-analysis` all absent. Re-check at install time.
- Install rule if approved: text-only (SKILL.md + references/assets + LICENSE), exclude scripts/bin/hooks/MCP/package files, nothing executed, no keys, one batch, counts verified before/after — same as Batches 3–8. If any source repo triggers the security execution-risk check on clone, stop and ask for a fresh explicit yes naming that repo.

## Not proposed — reasons (summary)

- Manual-inspection (22): defensive A skills with bundled scripts/overlap (1589, 1601, 1604, 1605, 1627, 1631, 1642, 1649, 1650 title-only, 1651, 1675, 1681 title-only, 1688, 1691, 1695), Grade B defensive/deploy with critical-pattern findings or title-only grade (1592, 1594, 1615, 1624, 1635, 1706, 1707).
- Hold (23): paid keys/account actions (1590, 1593, 1600, 1613, 1614, 1619, 1621, 1622, 1623, 1630, 1637, 1638, 1666, 1674, 1680, 1685, 1687, 1692, 1696), repo-internal Medusa docs (1586), niche OT assessments (1646, 1647), blockchain log-integrity (1625).
- Do-not-install (16): Grade D/F critical findings (1582, 1599, 1618, 1655), Cf Crawl scraping Grade C (1679), offensive exploitation/testing (1585, 1602, 1607, 1608, 1609, 1634, 1641, 1658, 1659), scraping (1682, 1686). Plus UNVERIFIED offensive 1583/1606 — do-not-install regardless of future grade.
- Unverified-hold (29): 1581, 1583, 1584, 1588, 1591, 1595, 1597, 1598, 1606, 1611, 1612, 1616, 1617, 1620, 1626, 1628, 1629, 1632, 1633, 1636, 1639, 1640, 1643, 1648, 1652, 1653, 1654, 1656, 1703 — no grade shown; left NOT RATED in the discovery CSV.

## Install outcome (2026-12-31)

Installed 10 of 10 text-only after user approval, including explicit blocked-repo yes for mukul975/Anthropic-Cybersecurity-Skills @80a9124 (Apache-2.0): analyzing-apt-group-with-mitre-navigator, detecting-anomalies-in-industrial-control-systems, detecting-compromised-cloud-credentials, hunting-for-living-off-the-cloud-techniques, performing-network-packet-capture-analysis, performing-nist-csf-maturity-assessment, securing-serverless-functions; gpt-image-2-style-library (freestylefly/awesome-gpt-image-2 @1622bb6, MIT); excel-analysis, otif-analysis (davila7/claude-code-templates @b104e86, MIT). Excluded 14 files: 10 scripts/*.py, agents/openai.yaml, assets/city-life-system-map.png, bin/install.mjs, package.json. Repo-root LICENSE added where the skill folder had none. Counts 5,952 → 5,962, zero collisions/overwrites, nothing executed, no hooks/MCP/executables/keys.

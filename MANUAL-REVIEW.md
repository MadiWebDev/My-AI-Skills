# Manual Review List

Generated 2026-12-30. Nothing here is approved for install/use without review. Heuristic flags are triage, not a malice verdict (see SECURITY-REPORT.md).

## 1. Owned skills flagged Review-High (319 of 5,894; scan was over Phase-1 5,879)

Rule: obfuscation markers, or credential+network+script combination (see CLASSIFIER.md). Review before relying on these; do not run their scripts automatically.

| Skill ID | Name | Category | Local Folder | Audit Notes |
|---|---|---|---|---|
| OWN-00004 | 007 | Security | `custom-skills/007` | scripts:8(.py:8); credential-keywords; network-patterns; author(fm):renat; files:17; classifier:M/8 |
| OWN-00009 | 2slides-ppt-generator | Documentation | `custom-skills/2slides-ppt-generator` | scripts:7(.py:7); credential-keywords; network-patterns; author(fm):2slides; files:13; classifier:N/10 |
| OWN-00012 | 3d-science-shorts | Other | `custom-skills/3d-science-shorts` | scripts:43(.js:30,.py:13); credential-keywords; network-patterns; files:69; classifier:O/0 |
| OWN-00036 | acceptance | Testing-QA | `custom-skills/acceptance` | scripts:5(.cjs:1,.sh:4); shell-patterns; credential-keywords; network-patterns; version(fm):0.11.0; files:37; classifier:C/5 |
| OWN-00120 | agency-economy-designer | Business | `custom-skills/agency-economy-designer` | obfuscation-markers; files:1; classifier:L/4 |
| OWN-00121 | agency-engineering-ai-data-remediation-engineer | AI-Agents | `custom-skills/agency-engineering-ai-data-remediation-engineer` | network-patterns; obfuscation-markers; files:1; classifier:A/6 |
| OWN-00128 | agency-engineering-cms-developer | Development | `custom-skills/agency-engineering-cms-developer` | network-patterns; obfuscation-markers; files:1; classifier:B/14 |
| OWN-00164 | agency-engineering-pdf-engine-architect | Documentation | `custom-skills/agency-engineering-pdf-engine-architect` | network-patterns; obfuscation-markers; files:1; classifier:N/5 |
| OWN-00328 | agency-security-appsec-engineer | Development | `custom-skills/agency-security-appsec-engineer` | credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:B/10 |
| OWN-00336 | agency-security-senior-secops | Security | `custom-skills/agency-security-senior-secops` | shell-patterns; credential-keywords; obfuscation-markers; files:1; classifier:M/4 |
| OWN-00337 | agency-security-threat-detection-engineer | Security | `custom-skills/agency-security-threat-detection-engineer` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/8 |
| OWN-00338 | agency-security-threat-intelligence-analyst | Security | `custom-skills/agency-security-threat-intelligence-analyst` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/8 |
| OWN-00399 | agent-instructions | AI-Agents | `custom-skills/agent-instructions` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; author(fm):Pawel Huryn; files:10; classifier:A/6 |
| OWN-00424 | agent-skill-guard | AI-Agents | `custom-skills/agent-skill-guard` | credential-keywords; network-patterns; obfuscation-markers; author(fm):bgdnkor; files:2; classifier:A/11 |
| OWN-00425 | agent-skill-security-audit | AI-Agents | `custom-skills/agent-skill-security-audit` | shell-patterns; network-patterns; obfuscation-markers; author(fm):open-data-benchmarks; files:2; classifier:A/10 |
| OWN-00437 | agentic-actions-auditor | AI-Agents | `custom-skills/agentic-actions-auditor` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:A/10 |
| OWN-00481 | ai-engineering-toolkit | AI-Agents | `custom-skills/ai-engineering-toolkit` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):viliawang-pm; files:2; classifier:A/8 |
| OWN-00501 | ai-presenter-video | Video-Generation | `custom-skills/ai-presenter-video` | scripts:3(.py:2,.sh:1); shell-patterns; credential-keywords; network-patterns; author(fm):cclank (https://github.com/cclank/lanshu-create-ai-presente…; version(fm):1.0.0; files:9; classifier:G/4 |
| OWN-00504 | ai-red-teaming | AI-Agents | `custom-skills/ai-red-teaming` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:1; classifier:A/5 |
| OWN-00510 | ai-seo | AI-Agents | `custom-skills/ai-seo` | scripts:1(.mjs:1); credential-keywords; network-patterns; version(fm):2.14.2; files:20; classifier:A/8 |
| OWN-00515 | ai-studio-image | Image-Generation | `custom-skills/ai-studio-image` | scripts:4(.py:4); shell-patterns; credential-keywords; network-patterns; author(fm):renat; files:9; classifier:F/8 |
| OWN-00534 | alint-ruleset | Other | `custom-skills/alint-ruleset` | scripts:4(.ts:4); credential-keywords; network-patterns; files:10; classifier:O/1 |
| OWN-00588 | anti-reversing-techniques | Other | `custom-skills/anti-reversing-techniques` | credential-keywords; network-patterns; obfuscation-markers; files:3; classifier:O/1 |
| OWN-00624 | api-patterns | Development | `custom-skills/api-patterns` | scripts:1(.py:1); credential-keywords; network-patterns; files:13; classifier:B/5 |
| OWN-00628 | api-security-best-practices | Development | `custom-skills/api-security-best-practices` | credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:B/6 |
| OWN-00634 | apify-actor-development | Development | `custom-skills/apify-actor-development` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:9; classifier:B/6 |
| OWN-00636 | apify-audience-analysis | Analytics | `custom-skills/apify-audience-analysis` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:K/5 |
| OWN-00638 | apify-brand-reputation-monitoring | DevOps | `custom-skills/apify-brand-reputation-monitoring` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:D/4 |
| OWN-00639 | apify-competitor-intelligence | Marketing | `custom-skills/apify-competitor-intelligence` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:H/2 |
| OWN-00640 | apify-content-analytics | Marketing | `custom-skills/apify-content-analytics` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:H/5 |
| OWN-00644 | apify-influencer-discovery | Marketing | `custom-skills/apify-influencer-discovery` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:H/4 |
| OWN-00646 | apify-lead-generation | Marketing | `custom-skills/apify-lead-generation` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:H/4 |
| OWN-00648 | apify-market-research | Research | `custom-skills/apify-market-research` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:K/8 |
| OWN-00651 | apify-trend-analysis | Analytics | `custom-skills/apify-trend-analysis` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:K/5 |
| OWN-00652 | apify-ultimate-scraper | AI-Agents | `custom-skills/apify-ultimate-scraper` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:4; classifier:A/3 |
| OWN-00658 | apk-redteam-pipeline | Security | `custom-skills/apk-redteam-pipeline` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-00659 | apk-reverse | Development | `custom-skills/apk-reverse` | scripts:1(.ps1:1); shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:8; classifier:B/2 |
| OWN-00660 | Apollo Automation | AI-Agents | `custom-skills/apollo-automation` | credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:A/5 |
| OWN-00663 | app-store-changelog | Documentation | `custom-skills/app-store-changelog` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; files:5; classifier:N/4 |
| OWN-00664 | app-store-optimization | Testing-QA | `custom-skills/app-store-optimization` | scripts:8(.py:8); credential-keywords; network-patterns; files:14; classifier:C/5 |
| OWN-00691 | argocd-gitops | DevOps | `custom-skills/argocd-gitops` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:1; classifier:D/2 |
| OWN-00752 | audit-skills | Testing-QA | `custom-skills/audit-skills` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):MAIOStudio; files:2; classifier:C/7 |
| OWN-00754 | auteur | Other | `custom-skills/auteur` | scripts:9(.js:1,.mjs:8); shell-patterns; credential-keywords; network-patterns; author(fm):agiwhitelist (https://github.com/agiwhitelist, upstream agi…; version(fm):1.3.1; files:30; classifier:O/1 |
| OWN-00778 | aws-cdk-development | DevOps | `custom-skills/aws-cdk-development` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; files:5; classifier:D/4 |
| OWN-00785 | aws-ec2 | DevOps | `custom-skills/aws-ec2` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:1; classifier:D/6 |
| OWN-00787 | aws-iam | DevOps | `custom-skills/aws-iam` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:1; classifier:D/6 |
| OWN-00788 | aws-iam-best-practices | Security | `custom-skills/aws-iam-best-practices` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/11 |
| OWN-00795 | aws-secrets-rotation | DevOps | `custom-skills/aws-secrets-rotation` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:D/6 |
| OWN-00796 | aws-security-audit | Security | `custom-skills/aws-security-audit` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/8 |
| OWN-00826 | azure-ai-projects-py | AI-Agents | `custom-skills/azure-ai-projects-py` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; files:15; classifier:A/6 |
| OWN-00850 | azure-cosmos-db-py | DevOps | `custom-skills/azure-cosmos-db-py` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; files:12; classifier:D/4 |
| OWN-00863 | azure-eventhub-py | DevOps | `custom-skills/azure-eventhub-py` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; files:7; classifier:D/4 |
| OWN-00873 | azure-keyvault | DevOps | `custom-skills/azure-keyvault` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:2; classifier:D/4 |
| OWN-00921 | azure-servicebus-py | DevOps | `custom-skills/azure-servicebus-py` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; files:7; classifier:D/4 |
| OWN-00933 | azure-storage-queue-py | DevOps | `custom-skills/azure-storage-queue-py` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:D/4 |
| OWN-01026 | binary-diff | Other | `custom-skills/binary-diff` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:O/1 |
| OWN-01140 | blocked-page-recovery | Other | `custom-skills/blocked-page-recovery` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Hermes Agent; version(fm):1.0.0; files:2; classifier:O/1 |
| OWN-01160 | boring-marketing-ads-incrementality-check | Marketing | `custom-skills/boring-marketing-ads-incrementality-check` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:4; classifier:H/9 |
| OWN-01166 | boring-marketing-creative | Marketing | `custom-skills/boring-marketing-creative` | scripts:2(.py:1,.sh:1); shell-patterns; credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:22; classifier:H/6 |
| OWN-01168 | boring-marketing-email-sequences | Marketing | `custom-skills/boring-marketing-email-sequences` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:7; classifier:H/5 |
| OWN-01169 | boring-marketing-find-local-clients | Marketing | `custom-skills/boring-marketing-find-local-clients` | scripts:2(.py:2); credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:6; classifier:H/5 |
| OWN-01170 | boring-marketing-first-screen-check | Marketing | `custom-skills/boring-marketing-first-screen-check` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:5; classifier:H/5 |
| OWN-01173 | boring-marketing-keyword-research | Marketing | `custom-skills/boring-marketing-keyword-research` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:6; classifier:H/6 |
| OWN-01177 | boring-marketing-long-form-article | Marketing | `custom-skills/boring-marketing-long-form-article` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:9; classifier:H/5 |
| OWN-01178 | boring-marketing-meta-ads | Marketing | `custom-skills/boring-marketing-meta-ads` | scripts:3(.js:1,.mjs:2); shell-patterns; credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:12; classifier:H/10 |
| OWN-01187 | boring-marketing-service-area-pages | Marketing | `custom-skills/boring-marketing-service-area-pages` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:5; classifier:H/5 |
| OWN-01188 | boring-marketing-site-audit | Marketing | `custom-skills/boring-marketing-site-audit` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:6; classifier:H/5 |
| OWN-01190 | boring-marketing-speed-to-lead | Marketing | `custom-skills/boring-marketing-speed-to-lead` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:6; classifier:H/5 |
| OWN-01191 | boring-marketing-start-here | Marketing | `custom-skills/boring-marketing-start-here` | scripts:3(.py:3); credential-keywords; network-patterns; author(fm):Boring Marketing, LLC; version(fm):4.1.1; files:20; classifier:H/6 |
| OWN-01223 | break-ai-fix-loops | AI-Agents | `custom-skills/break-ai-fix-loops` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; author(fm):twoicewoo; files:5; classifier:A/10 |
| OWN-01318 | canary | Documentation | `custom-skills/canary` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0.0; files:2; classifier:N/2 |
| OWN-01326 | canvas | Other | `custom-skills/canvas` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):community; version(fm):1.0.0; files:2; classifier:O/1 |
| OWN-01359 | cc-skill-strategic-compact | Other | `custom-skills/cc-skill-strategic-compact` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:O/1 |
| OWN-01384 | chatgpt-plugin | Development | `custom-skills/chatgpt-plugin` | scripts:2(.py:2); credential-keywords; network-patterns; author(fm):Pawel Huryn; files:9; classifier:B/5 |
| OWN-01393 | chrome-extension-developer | Development | `custom-skills/chrome-extension-developer` | credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:B/5 |
| OWN-01400 | cinetic | UI-UX | `custom-skills/cinetic` | scripts:270(.mjs:10,.ts:46,.tsx:214); shell-patterns; credential-keywords; network-patterns; author(fm):Leonxlnx; files:381; classifier:J/2 |
| OWN-01415 | claude-agents | AI-Agents | `custom-skills/claude-agents` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Pawel Huryn; files:5; classifier:A/9 |
| OWN-01417 | claude-api | AI-Agents | `custom-skills/claude-api` | scripts:6(.mjs:2,.py:4); shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:197; classifier:A/8 |
| OWN-01452 | cline-pilot | Development | `custom-skills/cline-pilot` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):gongdear; version(fm):0.3.9; files:10; classifier:B/7 |
| OWN-01459 | cloud-iam-deep | Security | `custom-skills/cloud-iam-deep` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/7 |
| OWN-01470 | cloudflare-temporary-deploy | DevOps | `custom-skills/cloudflare-temporary-deploy` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Hermes Agent; version(fm):1.0.0; files:2; classifier:D/4 |
| OWN-01514 | codebase-audit-pre-push | Development | `custom-skills/codebase-audit-pre-push` | credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:B/8 |
| OWN-01527 | codex-agents | Testing-QA | `custom-skills/codex-agents` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Pawel Huryn; files:5; classifier:C/5 |
| OWN-01542 | comfyui | Image-Generation | `custom-skills/comfyui` | scripts:17(.py:16,.sh:1); shell-patterns; credential-keywords; network-patterns; author(fm):kshitijk4poor, alt-glitch, purzbeats; version(fm):5.1.0; files:33; classifier:F/4 |
| OWN-01559 | competitor-analysis | Research | `custom-skills/competitor-analysis` | scripts:7(.mjs:7); shell-patterns; credential-keywords; network-patterns; author(fm):Browserbase; version(fm):0.2.0; files:17; classifier:K/11 |
| OWN-01604 | connection-auth-rules | Other | `custom-skills/connection-auth-rules` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; version(fm):1.0.0; files:3; classifier:O/1 |
| OWN-01760 | darwinian-evolver | AI-Agents | `custom-skills/darwinian-evolver` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; author(fm):Bihruze (Asahi0x), Hermes Agent; version(fm):0.1.0; files:4; classifier:A/2 |
| OWN-01814 | debugging-code | Testing-QA | `custom-skills/debugging-code` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; files:4; classifier:C/5 |
| OWN-01824 | deep-review | Testing-QA | `custom-skills/deep-review` | scripts:3(.ts:3); credential-keywords; network-patterns; files:31; classifier:C/4 |
| OWN-01849 | deploy-to-vercel | DevOps | `custom-skills/deploy-to-vercel` | scripts:2(.sh:2); shell-patterns; credential-keywords; network-patterns; files:3; classifier:D/5 |
| OWN-01858 | design-how-build-design-system | UI-UX | `custom-skills/design-how-build-design-system` | scripts:6(.mjs:6); credential-keywords; network-patterns; author(fm):Arlan Marat; files:13; classifier:J/6 |
| OWN-01874 | design-spatial | UI-UX | `custom-skills/design-spatial` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:2; classifier:J/4 |
| OWN-01905 | devex-review | Testing-QA | `custom-skills/devex-review` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0.0; files:2; classifier:C/5 |
| OWN-01918 | diagram-generator | Development | `custom-skills/diagram-generator` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; files:6; classifier:B/2 |
| OWN-01923 | diary | Other | `custom-skills/diary` | scripts:4(.py:4); shell-patterns; credential-keywords; network-patterns; files:12; classifier:O/1 |
| OWN-01975 | docs-generator | Documentation | `custom-skills/docs-generator` | scripts:3(.ps1:3); credential-keywords; network-patterns; files:9; classifier:N/4 |
| OWN-02004 | domain-migration | SEO | `custom-skills/domain-migration` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; author(fm):Ilias Ism; files:3; classifier:I/3 |
| OWN-02020 | dotnet-reverse | Development | `custom-skills/dotnet-reverse` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:4; classifier:B/4 |
| OWN-02030 | drawio-diagrams | UI-UX | `custom-skills/drawio-diagrams` | scripts:8(.py:8); shell-patterns; credential-keywords; network-patterns; author(fm):websanya; files:18; classifier:J/3 |
| OWN-02036 | drizzle-migration-conflict | Databases | `custom-skills/drizzle-migration-conflict` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):chaunsin; files:6; classifier:E/6 |
| OWN-02040 | dropbox-automation | AI-Agents | `custom-skills/dropbox-automation` | credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:A/6 |
| OWN-02067 | eas-workflows | Other | `custom-skills/eas-workflows` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; version(fm):1.0.0; files:4; classifier:O/1 |
| OWN-02097 | electron-drive-skill | Testing-QA | `custom-skills/electron-drive-skill` | scripts:4(.mjs:4); shell-patterns; credential-keywords; network-patterns; author(fm):Search-3D; files:9; classifier:C/6 |
| OWN-02118 | embedded-agents-agent-sdk | AI-Agents | `custom-skills/embedded-agents-agent-sdk` | scripts:8(.mjs:2,.ts:6); shell-patterns; credential-keywords; network-patterns; author(fm):Pawel Huryn; files:19; classifier:A/9 |
| OWN-02119 | embedded-agents-messages-api | AI-Agents | `custom-skills/embedded-agents-messages-api` | scripts:9(.mjs:2,.ts:7); credential-keywords; network-patterns; author(fm):Pawel Huryn; files:20; classifier:A/6 |
| OWN-02170 | eu-web-compliance | UI-UX | `custom-skills/eu-web-compliance` | scripts:1(.mjs:1); credential-keywords; network-patterns; author(fm):Florian Guerrier; files:5; classifier:J/6 |
| OWN-02172 | evaluating-llms-harness | AI-Agents | `custom-skills/evaluating-llms-harness` | shell-patterns; network-patterns; obfuscation-markers; author(fm):Orchestra Research; version(fm):1.0.1; files:5; classifier:A/3 |
| OWN-02187 | evm | Blockchain-Web3 | `custom-skills/evm` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Mibayy (@Mibayy), youssefea (@youssefea), ethernet8023 (@et…; version(fm):1.0.0; files:2; classifier:O/4 |
| OWN-02210 | expo-cicd-workflows | Development | `custom-skills/expo-cicd-workflows` | scripts:2(.js:2); shell-patterns; credential-keywords; network-patterns; files:6; classifier:B/4 |
| OWN-02213 | expo-examples | Development | `custom-skills/expo-examples` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:B/4 |
| OWN-02217 | expo-ui | UI-UX | `custom-skills/expo-ui` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:7; classifier:J/4 |
| OWN-02231 | fact-check-x-unified | Other | `custom-skills/fact-check-x-unified` | scripts:9(.py:9); shell-patterns; credential-keywords; network-patterns; files:15; classifier:O/0 |
| OWN-02266 | fedora-hyprland-installer | DevOps | `custom-skills/fedora-hyprland-installer` | scripts:11(.sh:11); shell-patterns; credential-keywords; network-patterns; author(fm):maleksaadi0109; files:22; classifier:D/3 |
| OWN-02281 | file-path-traversal | Testing-QA | `custom-skills/file-path-traversal` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):zebbern; files:2; classifier:C/2 |
| OWN-02294 | find-complementary-founders | Business | `custom-skills/find-complementary-founders` | scripts:8(.py:8); shell-patterns; credential-keywords; network-patterns; author(fm):merc1305; files:17; classifier:L/4 |
| OWN-02322 | fitness-nutrition | Other | `custom-skills/fitness-nutrition` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; author(fm):Hailey Marshall (haileymarshall), Hermes Agent; version(fm):1.0.0; files:4; classifier:O/8 |
| OWN-02342 | flutter-expert | Development | `custom-skills/flutter-expert` | credential-keywords; network-patterns; obfuscation-markers; author(fm):Franklyn-R-Silva; files:3; classifier:B/6 |
| OWN-02402 | frontend-design-direction | UI-UX | `custom-skills/frontend-design-direction` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:2; classifier:J/5 |
| OWN-02416 | frontend-slides-frontend-slides | Documentation | `custom-skills/frontend-slides-frontend-slides` | scripts:3(.mjs:1,.py:1,.sh:1); shell-patterns; credential-keywords; network-patterns; files:6; classifier:N/5 |
| OWN-02455 | gemini-agents | AI-Agents | `custom-skills/gemini-agents` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; author(fm):Pawel Huryn; files:5; classifier:A/4 |
| OWN-02460 | gemini-deep-research | Research | `custom-skills/gemini-deep-research` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):sanjay3290; files:4; classifier:K/10 |
| OWN-02463 | gemini-omni-flash-api | Video-Generation | `custom-skills/gemini-omni-flash-api` | scripts:4(.py:4); shell-patterns; credential-keywords; network-patterns; files:5; classifier:G/3 |
| OWN-02473 | genie-4-live-world | AI-Agents | `custom-skills/genie-4-live-world` | credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:A/2 |
| OWN-02482 | geo-fundamentals | AI-Agents | `custom-skills/geo-fundamentals` | scripts:1(.py:1); credential-keywords; network-patterns; files:3; classifier:A/3 |
| OWN-02519 | ghost-record | Development | `custom-skills/ghost-record` | scripts:1(.mjs:1); shell-patterns; credential-keywords; network-patterns; author(fm):Murat Alpay; files:4; classifier:B/2 |
| OWN-02552 | github-multi-repo | Development | `custom-skills/github-multi-repo` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):Claude Flow Team; version(fm):1.0.0; files:1; classifier:B/9 |
| OWN-02564 | gitops-workflow | AI-Agents | `custom-skills/gitops-workflow` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:4; classifier:A/4 |
| OWN-02596 | godmode | AI-Agents | `custom-skills/godmode` | scripts:4(.py:4); shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):Hermes Agent + Teknium; version(fm):1.0.0; files:9; classifier:A/2 |
| OWN-02621 | golang-testing | Testing-QA | `custom-skills/golang-testing` | shell-patterns; obfuscation-markers; files:1; classifier:C/6 |
| OWN-02639 | google-workspace | Development | `custom-skills/google-workspace` | scripts:5(.py:5); shell-patterns; credential-keywords; network-patterns; author(fm):Nous Research; version(fm):1.2.0; files:8; classifier:B/2 |
| OWN-02680 | GroqCloud Automation | AI-Agents | `custom-skills/groqcloud-automation` | network-patterns; obfuscation-markers; files:1; classifier:A/5 |
| OWN-02681 | grounded-citations | Other | `custom-skills/grounded-citations` | scripts:5(.py:5); shell-patterns; credential-keywords; network-patterns; author(fm):Hermes Agent + Teknium; version(fm):1.3.0; files:9; classifier:O/1 |
| OWN-02759 | guardrail-hooks | Development | `custom-skills/guardrail-hooks` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; author(fm):Pawel Huryn; files:7; classifier:B/3 |
| OWN-02769 | har-derived-api-client | Development | `custom-skills/har-derived-api-client` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; author(fm):Hermes Agent; version(fm):0.1.0; files:4; classifier:B/5 |
| OWN-02794 | helm-chart-scaffolding | DevOps | `custom-skills/helm-chart-scaffolding` | scripts:1(.sh:1); credential-keywords; network-patterns; files:7; classifier:D/5 |
| OWN-02799 | here-now | Other | `custom-skills/here-now` | scripts:2(.sh:2); shell-patterns; credential-keywords; network-patterns; author(fm):here.now; version(fm):1.15.3; files:3; classifier:O/1 |
| OWN-02800 | hermes-agent | AI-Agents | `custom-skills/hermes-agent` | scripts:2(.js:1,.mjs:1); shell-patterns; credential-keywords; network-patterns; author(fm):Hermes Agent + Teknium; version(fm):3.3.0; files:23; classifier:A/13 |
| OWN-02871 | hugging-face-community-evals | Testing-QA | `custom-skills/hugging-face-community-evals` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; files:6; classifier:C/5 |
| OWN-02876 | hugging-face-jobs | AI-Agents | `custom-skills/hugging-face-jobs` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; files:11; classifier:A/4 |
| OWN-02877 | hugging-face-model-trainer | AI-Agents | `custom-skills/hugging-face-model-trainer` | scripts:9(.py:9); credential-keywords; network-patterns; files:21; classifier:A/6 |
| OWN-02878 | hugging-face-paper-publisher | AI-Agents | `custom-skills/hugging-face-paper-publisher` | scripts:1(.py:1); credential-keywords; network-patterns; files:9; classifier:A/4 |
| OWN-02884 | huggingface-community-evals | AI-Agents | `custom-skills/huggingface-community-evals` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; files:7; classifier:A/5 |
| OWN-02889 | huggingface-tool-builder | AI-Agents | `custom-skills/huggingface-tool-builder` | scripts:7(.py:1,.sh:5,.tsx:1); shell-patterns; credential-keywords; network-patterns; files:8; classifier:A/4 |
| OWN-02891 | hugo-to-markdown | Other | `custom-skills/hugo-to-markdown` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; files:8; classifier:O/1 |
| OWN-02898 | hunt-aspnet | Security | `custom-skills/hunt-aspnet` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02910 | hunt-deserialization | Security | `custom-skills/hunt-deserialization` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02917 | hunt-graphql | Development | `custom-skills/hunt-graphql` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:B/4 |
| OWN-02921 | hunt-http-smuggling | Security | `custom-skills/hunt-http-smuggling` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/3 |
| OWN-02922 | hunt-idor | Security | `custom-skills/hunt-idor` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02924 | hunt-k8s | DevOps | `custom-skills/hunt-k8s` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:D/7 |
| OWN-02925 | hunt-laravel | Development | `custom-skills/hunt-laravel` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:B/4 |
| OWN-02927 | hunt-lfi | Security | `custom-skills/hunt-lfi` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02934 | hunt-ntlm-info | Security | `custom-skills/hunt-ntlm-info` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02939 | hunt-rce | Security | `custom-skills/hunt-rce` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/3 |
| OWN-02940 | hunt-saml | Security | `custom-skills/hunt-saml` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02941 | hunt-session | Security | `custom-skills/hunt-session` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02943 | hunt-sharepoint | Security | `custom-skills/hunt-sharepoint` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02944 | hunt-source-leak | Security | `custom-skills/hunt-source-leak` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02946 | hunt-springboot | Development | `custom-skills/hunt-springboot` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:B/6 |
| OWN-02947 | hunt-sqli | Security | `custom-skills/hunt-sqli` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02949 | hunt-ssti | Security | `custom-skills/hunt-ssti` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02953 | hunt-xss | Security | `custom-skills/hunt-xss` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/4 |
| OWN-02954 | hunt-xxe | Security | `custom-skills/hunt-xxe` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/3 |
| OWN-02962 | hyperexecute-skill | Testing-QA | `custom-skills/hyperexecute-skill` | scripts:4(.js:4); credential-keywords; network-patterns; files:7; classifier:C/2 |
| OWN-02982 | ida-reverse | Analytics | `custom-skills/ida-reverse` | scripts:3(.ps1:3); shell-patterns; network-patterns; obfuscation-markers; files:8; classifier:K/2 |
| OWN-02987 | idea-refine | Testing-QA | `custom-skills/idea-refine` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; files:5; classifier:C/2 |
| OWN-02989 | idea-to-blueprint | Business | `custom-skills/idea-to-blueprint` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):iniesohidham; files:18; classifier:L/5 |
| OWN-03005 | image-ocr | Image-Generation | `custom-skills/image-ocr` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):AssetFeed; files:2; classifier:F/4 |
| OWN-03008 | imagen | Image-Generation | `custom-skills/imagen` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; files:4; classifier:F/8 |
| OWN-03024 | incident-response | Security | `custom-skills/incident-response` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:2; classifier:M/7 |
| OWN-03029 | independent-review | Testing-QA | `custom-skills/independent-review` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Pawel Huryn; files:6; classifier:C/4 |
| OWN-03046 | inspecting-hermes-desktop-dom | Development | `custom-skills/inspecting-hermes-desktop-dom` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):Hermes Agent; version(fm):1.0.0; files:1; classifier:B/2 |
| OWN-03049 | instagram | Marketing | `custom-skills/instagram` | scripts:20(.py:20); shell-patterns; credential-keywords; network-patterns; author(fm):renat; files:31; classifier:H/4 |
| OWN-03112 | ito-baskets | Other | `custom-skills/ito-baskets` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:O/2 |
| OWN-03141 | js-reverse | Other | `custom-skills/js-reverse` | credential-keywords; network-patterns; obfuscation-markers; files:13; classifier:O/1 |
| OWN-03157 | kanban-video-orchestrator | AI-Agents | `custom-skills/kanban-video-orchestrator` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; author(fm):SHL0MS, alt-glitch; version(fm):1.0.0; files:12; classifier:A/6 |
| OWN-03207 | kryptera-preflight-guard | AI-Agents | `custom-skills/kryptera-preflight-guard` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):KrypteraGP; files:2; classifier:A/3 |
| OWN-03215 | kubernetes-patterns | DevOps | `custom-skills/kubernetes-patterns` | shell-patterns; credential-keywords; obfuscation-markers; files:7; classifier:D/4 |
| OWN-03243 | last30days | Other | `custom-skills/last30days` | scripts:186(.js:10,.mjs:1,.py:169,.sh:6); shell-patterns; credential-keywords; network-patterns; author(fm):mvanhorn; version(fm):5.1.2; files:223; classifier:O/1 |
| OWN-03248 | launch-check | Development | `custom-skills/launch-check` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; author(fm):Ces107; files:4; classifier:B/5 |
| OWN-03349 | linux-privilege-escalation | Security | `custom-skills/linux-privilege-escalation` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):zebbern; files:3; classifier:M/5 |
| OWN-03356 | liuguang-banlan-ui | UI-UX | `custom-skills/liuguang-banlan-ui` | scripts:14(.js:5,.py:9); credential-keywords; network-patterns; author(fm):3516027002att-ui; files:26; classifier:J/6 |
| OWN-03384 | lobe-design | UI-UX | `custom-skills/lobe-design` | scripts:34(.mjs:13,.ts:2,.tsx:19); shell-patterns; credential-keywords; network-patterns; version(fm):6.3.1; files:83; classifier:J/7 |
| OWN-03410 | loki-mode | Testing-QA | `custom-skills/loki-mode` | scripts:362(.js:1,.py:328,.sh:16,.ts:10,.tsx:7); credential-keywords; network-patterns; files:1105; classifier:C/2 |
| OWN-03427 | lore | AI-Agents | `custom-skills/lore` | scripts:6(.py:6); credential-keywords; network-patterns; author(fm):TheaDust; files:20; classifier:A/6 |
| OWN-03430 | lovable-cleanup | Image-Generation | `custom-skills/lovable-cleanup` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; author(fm):whoisabhishekadhikari; version(fm):2.0.0; files:3; classifier:F/3 |
| OWN-03444 | mac-maintenance | DevOps | `custom-skills/mac-maintenance` | scripts:13(.py:13); credential-keywords; network-patterns; author(fm):sickn33; files:21; classifier:D/2 |
| OWN-03450 | macos-spm-app-packaging | Development | `custom-skills/macos-spm-app-packaging` | scripts:7(.sh:7); shell-patterns; credential-keywords; network-patterns; files:18; classifier:B/6 |
| OWN-03491 | makepad-splash | Development | `custom-skills/makepad-splash` | network-patterns; obfuscation-markers; files:1; classifier:B/2 |
| OWN-03493 | malware-analysis | Security | `custom-skills/malware-analysis` | shell-patterns; network-patterns; obfuscation-markers; files:4; classifier:M/4 |
| OWN-03494 | malware-analyst | Security | `custom-skills/malware-analyst` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/6 |
| OWN-03538 | matematico-tao | Development | `custom-skills/matematico-tao` | scripts:2(.py:2); credential-keywords; network-patterns; author(fm):renat; files:9; classifier:B/5 |
| OWN-03552 | mcp-oauth-remote-gateway | AI-Agents | `custom-skills/mcp-oauth-remote-gateway` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Ben Barclay (benbarclay), Hermes Agent; version(fm):1.0.0; files:3; classifier:A/5 |
| OWN-03554 | mcp-security-check | AI-Agents | `custom-skills/mcp-security-check` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):NorthlineSystems; files:2; classifier:A/7 |
| OWN-03555 | mcp-security-evidence-audit | AI-Agents | `custom-skills/mcp-security-evidence-audit` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):aoodiakdiro0001-ops; files:1; classifier:A/7 |
| OWN-03566 | media-use | Other | `custom-skills/media-use` | scripts:92(.mjs:87,.py:5); shell-patterns; credential-keywords; network-patterns; files:140; classifier:O/1 |
| OWN-03580 | memory-forensics | Security | `custom-skills/memory-forensics` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/2 |
| OWN-03600 | metasploit-framework | Development | `custom-skills/metasploit-framework` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):zebbern; files:2; classifier:B/5 |
| OWN-03616 | minecraft-bukkit-pro | Development | `custom-skills/minecraft-bukkit-pro` | network-patterns; obfuscation-markers; files:2; classifier:B/6 |
| OWN-03637 | mobile-design | UI-UX | `custom-skills/mobile-design` | scripts:2(.py:2); credential-keywords; network-patterns; files:16; classifier:J/6 |
| OWN-03638 | mobile-developer | Development | `custom-skills/mobile-developer` | network-patterns; obfuscation-markers; files:3; classifier:B/11 |
| OWN-03641 | mobile-reverse | Other | `custom-skills/mobile-reverse` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:4; classifier:O/1 |
| OWN-03642 | mobile-security-coder | Security | `custom-skills/mobile-security-coder` | credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/4 |
| OWN-03677 | monte-carlo-push-ingestion | DevOps | `custom-skills/monte-carlo-push-ingestion` | scripts:60(.py:60); credential-keywords; network-patterns; author(fm):monte-carlo-data; files:70; classifier:D/2 |
| OWN-03680 | monte-carlo-validation-notebook | Testing-QA | `custom-skills/monte-carlo-validation-notebook` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):monte-carlo-data; files:5; classifier:C/6 |
| OWN-03697 | movie-coupon | Other | `custom-skills/movie-coupon` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):moooai; files:5; classifier:O/2 |
| OWN-03704 | mtls-configuration | Other | `custom-skills/mtls-configuration` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:O/1 |
| OWN-03714 | multi-source-search | Research | `custom-skills/multi-source-search` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):sandbaseai; files:3; classifier:K/6 |
| OWN-03725 | n8n-binary-and-data | AI-Agents | `custom-skills/n8n-binary-and-data` | credential-keywords; network-patterns; obfuscation-markers; author(fm):Romuald Czlonkowski; files:5; classifier:A/5 |
| OWN-03778 | new-relic | DevOps | `custom-skills/new-relic` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:1; classifier:D/2 |
| OWN-03813 | noosphere | AI-Agents | `custom-skills/noosphere` | credential-keywords; network-patterns; obfuscation-markers; author(fm):GoodyGoodyGoody; files:2; classifier:A/6 |
| OWN-03818 | notebooklm | AI-Agents | `custom-skills/notebooklm` | scripts:11(.py:11); shell-patterns; credential-keywords; network-patterns; files:22; classifier:A/2 |
| OWN-03825 | npm-supply-chain-check | Security | `custom-skills/npm-supply-chain-check` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):salemalem; files:1; classifier:M/5 |
| OWN-03847 | obtain-coupons-all-in-one | Other | `custom-skills/obtain-coupons-all-in-one` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):moooai; files:4; classifier:O/3 |
| OWN-03894 | omnipdf | Documentation | `custom-skills/omnipdf` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):sickn33; version(fm):2.2.0; files:5; classifier:N/7 |
| OWN-03895 | Omnisend Automation | AI-Agents | `custom-skills/omnisend-automation` | network-patterns; obfuscation-markers; files:1; classifier:A/5 |
| OWN-03896 | omp-delegate | AI-Agents | `custom-skills/omp-delegate` | scripts:1(.mjs:1); shell-patterns; credential-keywords; network-patterns; version(fm):0.5.0; files:8; classifier:A/3 |
| OWN-03899 | onboard | Development | `custom-skills/onboard` | scripts:2(.mjs:2); credential-keywords; network-patterns; author(fm):Keviniscool-boy; files:3; classifier:B/4 |
| OWN-03925 | openclaw-github-repo-commander | Testing-QA | `custom-skills/openclaw-github-repo-commander` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; author(fm):wd041216-bit; files:2; classifier:C/11 |
| OWN-03931 | opencode-delegate | AI-Agents | `custom-skills/opencode-delegate` | scripts:1(.mjs:1); shell-patterns; credential-keywords; network-patterns; version(fm):0.5.0; files:8; classifier:A/3 |
| OWN-03988 | oss-forensics | Security | `custom-skills/oss-forensics` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Teknium (teknium1), Hermes Agent; version(fm):1.0.0; files:8; classifier:M/3 |
| OWN-04000 | outreachgenie-list-audit | Testing-QA | `custom-skills/outreachgenie-list-audit` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; author(fm):Outreachgenie; files:8; classifier:C/6 |
| OWN-04019 | paper-research | Research | `custom-skills/paper-research` | scripts:6(.py:6); shell-patterns; credential-keywords; network-patterns; author(fm):justluan1; files:16; classifier:K/12 |
| OWN-04020 | paperclip | Development | `custom-skills/paperclip` | scripts:3(.mjs:1,.sh:2); shell-patterns; credential-keywords; network-patterns; files:19; classifier:B/2 |
| OWN-04026 | papers-skill | Research | `custom-skills/papers-skill` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):xwmxcz; files:2; classifier:K/3 |
| OWN-04032 | parallel-cli | Testing-QA | `custom-skills/parallel-cli` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Hermes Agent; version(fm):1.2.0; files:2; classifier:C/5 |
| OWN-04037 | parcel-coupon | Development | `custom-skills/parcel-coupon` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):moooai; files:4; classifier:B/4 |
| OWN-04116 | pi-delegate | AI-Agents | `custom-skills/pi-delegate` | scripts:1(.mjs:1); shell-patterns; credential-keywords; network-patterns; version(fm):0.5.0; files:8; classifier:A/3 |
| OWN-04127 | pipecat-friday-agent | AI-Agents | `custom-skills/pipecat-friday-agent` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; files:3; classifier:A/7 |
| OWN-04143 | plan-design-review | UI-UX | `custom-skills/plan-design-review` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):2.0.0; files:9; classifier:J/7 |
| OWN-04144 | plan-devex-review | Testing-QA | `custom-skills/plan-devex-review` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):2.0.0; files:10; classifier:C/5 |
| OWN-04160 | playwright-skill | Testing-QA | `custom-skills/playwright-skill` | scripts:2(.js:2); shell-patterns; credential-keywords; network-patterns; files:7; classifier:C/5 |
| OWN-04164 | podcast-generation | Video-Generation | `custom-skills/podcast-generation` | scripts:1(.py:1); credential-keywords; network-patterns; obfuscation-markers; files:7; classifier:G/5 |
| OWN-04175 | polis-protocol-a-self-optimizing-city-of-agents | AI-Agents | `custom-skills/polis-protocol-a-self-optimizing-city-of-agents` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; files:11; classifier:A/4 |
| OWN-04202 | postgres-readonly-queries | Databases | `custom-skills/postgres-readonly-queries` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):sanjay3290; files:5; classifier:E/9 |
| OWN-04313 | prompt-engineering-patterns | AI-Agents | `custom-skills/prompt-engineering-patterns` | scripts:1(.py:1); credential-keywords; network-patterns; files:10; classifier:A/11 |
| OWN-04334 | puppeteer-skill | AI-Agents | `custom-skills/puppeteer-skill` | credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:A/4 |
| OWN-04341 | pwn-chain | Other | `custom-skills/pwn-chain` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:4; classifier:O/1 |
| OWN-04369 | pytorch-patterns | AI-Agents | `custom-skills/pytorch-patterns` | obfuscation-markers; files:1; classifier:A/5 |
| OWN-04372 | qoder-delegate | AI-Agents | `custom-skills/qoder-delegate` | scripts:1(.mjs:1); shell-patterns; credential-keywords; network-patterns; version(fm):0.5.0; files:8; classifier:A/3 |
| OWN-04410 | rclone-cli | Testing-QA | `custom-skills/rclone-cli` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; files:229; classifier:C/3 |
| OWN-04457 | red-team-tactics | Security | `custom-skills/red-team-tactics` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/4 |
| OWN-04460 | reddit-reading | Other | `custom-skills/reddit-reading` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Teknium (teknium1), Hermes Agent; version(fm):1.0.0; files:2; classifier:O/1 |
| OWN-04468 | redis-patterns | Databases | `custom-skills/redis-patterns` | credential-keywords; obfuscation-markers; files:1; classifier:E/4 |
| OWN-04493 | remote-gpu-trainer | Other | `custom-skills/remote-gpu-trainer` | scripts:9(.py:3,.sh:6); shell-patterns; credential-keywords; network-patterns; files:50; classifier:O/1 |
| OWN-04521 | Replicate Automation | AI-Agents | `custom-skills/replicate-automation` | credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:A/5 |
| OWN-04555 | reverse-engineer | Development | `custom-skills/reverse-engineer` | credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:B/2 |
| OWN-04558 | reverse-engineering | Development | `custom-skills/reverse-engineering` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:25; classifier:B/4 |
| OWN-04610 | run-eval-harbor | Other | `custom-skills/run-eval-harbor` | scripts:11(.js:1,.mjs:1,.py:5,.sh:4); credential-keywords; network-patterns; files:24; classifier:O/1 |
| OWN-04663 | s3-multipart-checksum-audit | Testing-QA | `custom-skills/s3-multipart-checksum-audit` | credential-keywords; network-patterns; obfuscation-markers; author(fm):Koushik-Katkam; files:2; classifier:C/4 |
| OWN-04670 | saas-security-posture | Security | `custom-skills/saas-security-posture` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:1; classifier:M/5 |
| OWN-04700 | sbom-supply-chain | Security | `custom-skills/sbom-supply-chain` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:1; classifier:M/3 |
| OWN-04741 | scrollcraft | Other | `custom-skills/scrollcraft` | scripts:8(.js:1,.mjs:6,.sh:1); shell-patterns; credential-keywords; network-patterns; author(fm):nateherkai (upstream scroll-craft), ported by Hermes Agent; version(fm):1.0.0; files:22; classifier:O/1 |
| OWN-04754 | security-and-hardening | Security | `custom-skills/security-and-hardening` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/6 |
| OWN-04755 | security-arsenal | Security | `custom-skills/security-arsenal` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/6 |
| OWN-04761 | security-bounty-hunter | Security | `custom-skills/security-bounty-hunter` | shell-patterns; network-patterns; obfuscation-markers; version(fm):1.0.0; files:1; classifier:M/5 |
| OWN-04764 | security-review | Security | `custom-skills/security-review` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/5 |
| OWN-04767 | security-scanning-security-hardening | Security | `custom-skills/security-scanning-security-hardening` | credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/7 |
| OWN-04780 | semgrep-rule-creator | Testing-QA | `custom-skills/semgrep-rule-creator` | network-patterns; obfuscation-markers; files:2; classifier:C/2 |
| OWN-04789 | sendgrid-automation | AI-Agents | `custom-skills/sendgrid-automation` | credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:A/6 |
| OWN-04793 | senior-architect | Other | `custom-skills/senior-architect` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; files:8; classifier:O/1 |
| OWN-04798 | seo | SEO | `custom-skills/seo` | scripts:68(.cjs:1,.py:67); shell-patterns; credential-keywords; network-patterns; version(fm):2.6.2; files:92; classifier:I/5 |
| OWN-04832 | seo-fundamentals | SEO | `custom-skills/seo-fundamentals` | scripts:1(.py:1); credential-keywords; network-patterns; files:3; classifier:I/4 |
| OWN-04894 | shift-brief | AI-Agents | `custom-skills/shift-brief` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; version(fm):0.2.0; files:6; classifier:A/2 |
| OWN-04896 | ship-check | Development | `custom-skills/ship-check` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):Pawel Huryn; files:4; classifier:B/2 |
| OWN-04902 | shop | Other | `custom-skills/shop` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):Joe Rinaldi Johnson (joerj123), Hermes Agent; version(fm):1.0.1; files:5; classifier:O/1 |
| OWN-04905 | shopify-development | Development | `custom-skills/shopify-development` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; files:12; classifier:B/10 |
| OWN-04950 | skill-audit | Testing-QA | `custom-skills/skill-audit` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):aptratcn; files:1; classifier:C/7 |
| OWN-04959 | skill-installer | DevOps | `custom-skills/skill-installer` | scripts:4(.py:4); shell-patterns; credential-keywords; network-patterns; author(fm):renat; files:8; classifier:D/2 |
| OWN-04962 | skill-porter | AI-Agents | `custom-skills/skill-porter` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; author(fm):Pranav-Nexus; files:4; classifier:A/7 |
| OWN-04965 | skill-scanner | Other | `custom-skills/skill-scanner` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:8; classifier:O/1 |
| OWN-04969 | skill-sentinel | Testing-QA | `custom-skills/skill-sentinel` | scripts:17(.py:17); shell-patterns; credential-keywords; network-patterns; author(fm):renat; files:24; classifier:C/5 |
| OWN-05006 | soc2-compliance | Security | `custom-skills/soc2-compliance` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:1; classifier:M/4 |
| OWN-05021 | solana | Blockchain-Web3 | `custom-skills/solana` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Deniz Alagoz (gizdusum), enhanced by Hermes Agent; version(fm):0.2.0; files:2; classifier:O/6 |
| OWN-05087 | stability-ai | Image-Generation | `custom-skills/stability-ai` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; author(fm):renat; files:9; classifier:F/6 |
| OWN-05088 | stac-catalog-validation | Testing-QA | `custom-skills/stac-catalog-validation` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):Koushik-Katkam; files:4; classifier:C/6 |
| OWN-05116 | stocks | Other | `custom-skills/stocks` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):Mibay (Mibayy), Hermes Agent; version(fm):0.1.0; files:2; classifier:O/1 |
| OWN-05138 | subagent-orchestrator | AI-Agents | `custom-skills/subagent-orchestrator` | scripts:1(.js:1); credential-keywords; network-patterns; author(fm):community; version(fm):1.0.0; files:8; classifier:A/12 |
| OWN-05152 | supply-chain-attack-recon | Security | `custom-skills/supply-chain-attack-recon` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:2; classifier:M/3 |
| OWN-05153 | supply-chain-attack-response | Security | `custom-skills/supply-chain-attack-response` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0; files:2; classifier:M/4 |
| OWN-05161 | survey-generator | AI-Agents | `custom-skills/survey-generator` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):DAIR.AI; files:7; classifier:A/4 |
| OWN-05174 | swiftui-expert-skill | Testing-QA | `custom-skills/swiftui-expert-skill` | scripts:13(.py:13); shell-patterns; credential-keywords; network-patterns; files:42; classifier:C/2 |
| OWN-05181 | sybil-inference-optimisation | AI-Agents | `custom-skills/sybil-inference-optimisation` | scripts:4(.py:2,.sh:2); shell-patterns; credential-keywords; network-patterns; author(fm):Sybil Solutions contributors; files:14; classifier:A/7 |
| OWN-05184 | sybil-local-studio-test-t3-mobile | Testing-QA | `custom-skills/sybil-local-studio-test-t3-mobile` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; author(fm):T3 Tools Inc.; files:5; classifier:C/4 |
| OWN-05202 | takeout-coupon | Development | `custom-skills/takeout-coupon` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):moooai; files:6; classifier:B/2 |
| OWN-05214 | task-archive | AI-Agents | `custom-skills/task-archive` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):ichenpipi; version(fm):1.1.0; files:12; classifier:A/7 |
| OWN-05246 | teardown | UI-UX | `custom-skills/teardown` | scripts:20(.cjs:11,.js:9); credential-keywords; network-patterns; author(fm):jakubkrehel; files:32; classifier:J/3 |
| OWN-05253 | telegram-bot-messaging | Other | `custom-skills/telegram-bot-messaging` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; author(fm):sanjay3290; files:3; classifier:O/3 |
| OWN-05256 | telephony | Other | `custom-skills/telephony` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Nous Research; version(fm):1.0.0; files:2; classifier:O/1 |
| OWN-05355 | tldraw-offline | Development | `custom-skills/tldraw-offline` | scripts:3(.js:2,.mjs:1); shell-patterns; credential-keywords; network-patterns; author(fm):Teknium + Hermes Agent; version(fm):1.0.0; files:4; classifier:B/5 |
| OWN-05391 | train-sentence-transformers | Other | `custom-skills/train-sentence-transformers` | scripts:15(.py:15); shell-patterns; credential-keywords; network-patterns; files:32; classifier:O/1 |
| OWN-05406 | trip-coupon | Other | `custom-skills/trip-coupon` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):moooai; files:6; classifier:O/3 |
| OWN-05457 | ui-design | UI-UX | `custom-skills/ui-design` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):Pawel Huryn; files:8; classifier:J/13 |
| OWN-05458 | ui-diff | UI-UX | `custom-skills/ui-diff` | scripts:46(.mjs:1,.ts:45); shell-patterns; credential-keywords; network-patterns; author(fm):Murat Alpay; version(fm):2.1.0; files:58; classifier:J/5 |
| OWN-05474 | ui-ux-pro-max | UI-UX | `custom-skills/ui-ux-pro-max` | scripts:3(.py:3); shell-patterns; credential-keywords; network-patterns; files:28; classifier:J/14 |
| OWN-05478 | unbroker | Other | `custom-skills/unbroker` | scripts:19(.py:19); shell-patterns; credential-keywords; network-patterns; author(fm):SHL0MS (github.com/SHL0MS); version(fm):1.0.0; files:56; classifier:O/1 |
| OWN-05524 | unslop-ui | UI-UX | `custom-skills/unslop-ui` | scripts:2(.mjs:2); credential-keywords; network-patterns; author(fm):Damir Sokolovsky; files:15; classifier:J/5 |
| OWN-05536 | upstash-redis | Databases | `custom-skills/upstash-redis` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):CahidArda; files:1; classifier:E/6 |
| OWN-05546 | usage-engineer | Testing-QA | `custom-skills/usage-engineer` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; author(fm):noamshorts22-prog; files:2; classifier:C/4 |
| OWN-05553 | using-lwc | Development | `custom-skills/using-lwc` | scripts:2(.sh:2); shell-patterns; credential-keywords; network-patterns; author(fm):JanYork; files:26; classifier:B/9 |
| OWN-05572 | varlock | Other | `custom-skills/varlock` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; version(fm):1.0.0; files:2; classifier:O/1 |
| OWN-05588 | vercel-optimize | DevOps | `custom-skills/vercel-optimize` | scripts:90(.mjs:89,.ts:1); shell-patterns; credential-keywords; network-patterns; files:153; classifier:D/4 |
| OWN-05604 | vibe-code-auditor | Development | `custom-skills/vibe-code-auditor` | credential-keywords; network-patterns; obfuscation-markers; version(fm):2.0.0; files:2; classifier:B/6 |
| OWN-05606 | vibe-delegate | AI-Agents | `custom-skills/vibe-delegate` | scripts:1(.mjs:1); shell-patterns; credential-keywords; network-patterns; version(fm):0.5.0; files:8; classifier:A/3 |
| OWN-05622 | videodb | Video-Generation | `custom-skills/videodb` | scripts:1(.py:1); shell-patterns; credential-keywords; network-patterns; files:12; classifier:G/2 |
| OWN-05625 | vidnavigator-watch | Video-Generation | `custom-skills/vidnavigator-watch` | scripts:1(.mjs:1); shell-patterns; credential-keywords; network-patterns; author(fm):vidnavigator; files:3; classifier:G/6 |
| OWN-05653 | vulnerability-scanner | Security | `custom-skills/vulnerability-scanner` | scripts:1(.py:1); credential-keywords; network-patterns; obfuscation-markers; files:4; classifier:M/6 |
| OWN-05662 | warp-delegate | AI-Agents | `custom-skills/warp-delegate` | scripts:1(.mjs:1); shell-patterns; credential-keywords; network-patterns; version(fm):0.5.0; files:8; classifier:A/3 |
| OWN-05680 | weaviate | Databases | `custom-skills/weaviate` | scripts:14(.py:14); shell-patterns; credential-keywords; network-patterns; author(fm):Weaviate; files:30; classifier:E/7 |
| OWN-05688 | web-pentest | Security | `custom-skills/web-pentest` | scripts:1(.sh:1); shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):Teknium (teknium1), Hermes Agent; version(fm):1.0.0; files:9; classifier:M/4 |
| OWN-05690 | web-perimeter-owasp-2025-audit | Security | `custom-skills/web-perimeter-owasp-2025-audit` | shell-patterns; credential-keywords; network-patterns; obfuscation-markers; files:1; classifier:M/4 |
| OWN-05703 | webflow-automation | AI-Agents | `custom-skills/webflow-automation` | network-patterns; obfuscation-markers; files:2; classifier:A/7 |
| OWN-05719 | whatsapp-cloud-api | Development | `custom-skills/whatsapp-cloud-api` | scripts:12(.py:7,.ts:5); shell-patterns; credential-keywords; network-patterns; author(fm):renat; files:33; classifier:B/4 |
| OWN-05736 | windows-agent-shell | AI-Agents | `custom-skills/windows-agent-shell` | scripts:2(.py:2); shell-patterns; credential-keywords; network-patterns; obfuscation-markers; author(fm):Pawel Huryn; files:6; classifier:A/5 |
| OWN-05759 | work-humanizer | Development | `custom-skills/work-humanizer` | scripts:1(.py:1); credential-keywords; network-patterns; author(fm):Pawel Huryn; files:4; classifier:B/2 |
| OWN-05771 | wp-acf-to-blocks | Development | `custom-skills/wp-acf-to-blocks` | scripts:1(.mjs:1); credential-keywords; network-patterns; author(fm):Florian Guerrier; files:5; classifier:B/8 |
| OWN-05789 | writing-skills | Testing-QA | `custom-skills/writing-skills` | scripts:1(.js:1); shell-patterns; credential-keywords; network-patterns; files:13; classifier:C/4 |
| OWN-05835 | youtube-notetaker | Video-Generation | `custom-skills/youtube-notetaker` | scripts:10(.py:5,.sh:5); shell-patterns; credential-keywords; network-patterns; author(fm):DAIR.AI; files:12; classifier:G/7 |
| OWN-05846 | zcode-delegate | AI-Agents | `custom-skills/zcode-delegate` | scripts:1(.mjs:1); shell-patterns; credential-keywords; network-patterns; version(fm):0.5.0; files:8; classifier:A/3 |

## 2. Top 50 new discovery candidates needing grade check

All Security Grade = NOT RATED, registry-verified = 0 in sample, stars are registry-reported/repository-level and implausibly large for some repos — ranking signal only. Grade-check on public skill pages / source repos before any install approval (Batch 2).

| Rank | Name | Discipline | Stars (registry) | Source | Repository |
|---|---|---|---|---|---|
| 63 | Project Architecture Guidelines | C - Testing / Playwright / Debugging / Code Review | 330862 | https://www.skillsdirectory.com/skills/affaan-m-project-guidelines-example-7a9ffca7 | https://github.com/affaan-m/ECC |
| 64 | Project Guidelines Example | C - Testing / Playwright / Debugging / Code Review | 330862 | https://www.skillsdirectory.com/skills/affaan-m-project-guidelines-example-6af7e6fe | https://github.com/affaan-m/ECC |
| 149 | Debugging Hermes Tui Commands | B - Python / TypeScript / React / Next.js | 276009 | https://www.skillsdirectory.com/skills/nousresearch-debugging-hermes-tui-commands | https://github.com/NousResearch/hermes-agent |
| 150 | Kanban Codex Lane | C - Testing / Playwright / Debugging / Code Review | 276009 | https://www.skillsdirectory.com/skills/nousresearch-kanban-codex-lane | https://github.com/NousResearch/hermes-agent |
| 151 | Native Mcp | A - AI Agents / MCP / RAG / Prompt Engineering | 276009 | https://www.skillsdirectory.com/skills/nousresearch-native-mcp | https://github.com/NousResearch/hermes-agent |
| 152 | Duckduckgo Search | B - Python / TypeScript / React / Next.js | 275379 | https://www.skillsdirectory.com/skills/nousresearch-duckduckgo-search | https://github.com/NousResearch/hermes-agent |
| 153 | Pinecone Research | A - AI Agents / MCP / RAG / Prompt Engineering | 275379 | https://www.skillsdirectory.com/skills/nousresearch-pinecone-research | https://github.com/NousResearch/hermes-agent |
| 154 | Touchdesigner Mcp | A - AI Agents / MCP / RAG / Prompt Engineering | 275379 | https://www.skillsdirectory.com/skills/nousresearch-touchdesigner-mcp-hermes-agent | https://github.com/NousResearch/hermes-agent |
| 155 | Orca CLI | C - Testing / Playwright / Debugging / Code Review | 220778 | https://www.skillsdirectory.com/skills/stablyai-orca-cli | https://github.com/stablyai/orca |
| 156 | Orca Plugin Authoring | B - Python / TypeScript / React / Next.js | 220778 | https://www.skillsdirectory.com/skills/stablyai-orca-plugin-authoring | https://github.com/stablyai/orca |
| 157 | Orchestration | C - Testing / Playwright / Debugging / Code Review | 220778 | https://www.skillsdirectory.com/skills/stablyai-orchestration | https://github.com/stablyai/orca |
| 169 | Banner Design | G - Video Generation / Animation / YouTube | 175018 | https://www.skillsdirectory.com/skills/nextlevelbuilder-banner-design | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| 170 | Brand | H - Marketing / Copywriting / Email Marketing | 175018 | https://www.skillsdirectory.com/skills/nextlevelbuilder-brand | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| 171 | Design | F - Image Generation / Midjourney / ComfyUI / Logo Design | 175018 | https://www.skillsdirectory.com/skills/nextlevelbuilder-design | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| 172 | Slides | H - Marketing / Copywriting / Email Marketing | 175018 | https://www.skillsdirectory.com/skills/nextlevelbuilder-slides | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| 173 | UI Styling | J - UI Design / Figma / UX | 175018 | https://www.skillsdirectory.com/skills/nextlevelbuilder-ui-styling | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill |
| 176 | Connect App | A - AI Agents / MCP / RAG / Prompt Engineering | 163897 | https://www.skillsdirectory.com/skills/langgenius-connect-app | https://github.com/langgenius/dify |
| 181 | New App | A - AI Agents / MCP / RAG / Prompt Engineering | 163897 | https://www.skillsdirectory.com/skills/langgenius-new-app | https://github.com/langgenius/dify |
| 182 | Moneyprinterturbo Video | G - Video Generation / Animation / YouTube | 151314 | https://www.skillsdirectory.com/skills/harry0703-skill | https://github.com/harry0703/MoneyPrinterTurbo |
| 188 | Design Motion | J - UI Design / Figma / UX | 146259 | https://www.skillsdirectory.com/skills/garrytan-design-motion | https://github.com/garrytan/gstack |
| 189 | Digital Twin | C - Testing / Playwright / Debugging / Code Review | 146259 | https://www.skillsdirectory.com/skills/garrytan-digital-twin | https://github.com/garrytan/gstack |
| 190 | Golden | C - Testing / Playwright / Debugging / Code Review | 146259 | https://www.skillsdirectory.com/skills/garrytan-golden | https://github.com/garrytan/gstack |
| 191 | Gstack | C - Testing / Playwright / Debugging / Code Review | 146259 | https://www.skillsdirectory.com/skills/garrytan-gstack-gstack | https://github.com/garrytan/gstack |
| 193 | Setup Gbrain | A - AI Agents / MCP / RAG / Prompt Engineering | 145957 | https://www.skillsdirectory.com/skills/garrytan-setup-gbrain-gstack | https://github.com/garrytan/gstack |
| 194 | Document Generate | N - Documentation / Education | 145829 | https://www.skillsdirectory.com/skills/garrytan-document-generate | https://github.com/garrytan/gstack |
| 196 | Voicestudio | A - AI Agents / MCP / RAG / Prompt Engineering | 137339 | https://www.skillsdirectory.com/skills/debpalash-voicestudio | https://github.com/debpalash/VoiceStudio |
| 197 | Voicestudio Maintainer | B - Python / TypeScript / React / Next.js | 137339 | https://www.skillsdirectory.com/skills/debpalash-voicestudio-maintainer | https://github.com/debpalash/VoiceStudio |
| 198 | Character | B - Python / TypeScript / React / Next.js | 133647 | https://www.skillsdirectory.com/skills/leonxlnx-character | https://github.com/Leonxlnx/taste-skill |
| 199 | Signal | H - Marketing / Copywriting / Email Marketing | 133647 | https://www.skillsdirectory.com/skills/leonxlnx-signal | https://github.com/Leonxlnx/taste-skill |
| 200 | Taste Copywriting | H - Marketing / Copywriting / Email Marketing | 133647 | https://www.skillsdirectory.com/skills/leonxlnx-taste-copywriting | https://github.com/Leonxlnx/taste-skill |
| 202 | Cavecrew | C - Testing / Playwright / Debugging / Code Review | 128320 | https://www.skillsdirectory.com/skills/juliusbrussee-cavecrew | https://github.com/JuliusBrussee/caveman |
| 203 | Caveman Review | C - Testing / Playwright / Debugging / Code Review | 128320 | https://www.skillsdirectory.com/skills/juliusbrussee-caveman-review | https://github.com/JuliusBrussee/caveman |
| 212 | Agent Developer | H - Marketing / Copywriting / Email Marketing | 125070 | https://www.skillsdirectory.com/skills/paperclipai-agent-developer | https://github.com/paperclipai/paperclip |
| 213 | Create Connector | A - AI Agents / MCP / RAG / Prompt Engineering | 125070 | https://www.skillsdirectory.com/skills/paperclipai-create-connector | https://github.com/paperclipai/paperclip |
| 214 | Create External Bot Integration | A - AI Agents / MCP / RAG / Prompt Engineering | 125070 | https://www.skillsdirectory.com/skills/paperclipai-create-external-bot-integration | https://github.com/paperclipai/paperclip |
| 215 | Create Paperclip Bundled Skill | K - Research / Data Analysis / Excel | 125070 | https://www.skillsdirectory.com/skills/paperclipai-create-paperclip-bundled-skill | https://github.com/paperclipai/paperclip |
| 216 | Create Runner Adapter | K - Research / Data Analysis / Excel | 125070 | https://www.skillsdirectory.com/skills/paperclipai-create-runner-adapter | https://github.com/paperclipai/paperclip |
| 217 | Design Guide | J - UI Design / Figma / UX | 125070 | https://www.skillsdirectory.com/skills/paperclipai-design-guide | https://github.com/paperclipai/paperclip |
| 218 | Directions Lab | J - UI Design / Figma / UX | 125070 | https://www.skillsdirectory.com/skills/paperclipai-directions-lab | https://github.com/paperclipai/paperclip |
| 219 | Fix Slow Queries | E - PostgreSQL / MongoDB / Supabase | 125070 | https://www.skillsdirectory.com/skills/paperclipai-fix-slow-queries | https://github.com/paperclipai/paperclip |
| 220 | Prepare MCP Integration | A - AI Agents / MCP / RAG / Prompt Engineering | 125070 | https://www.skillsdirectory.com/skills/paperclipai-prepare-mcp-integration | https://github.com/paperclipai/paperclip |
| 221 | Release | C - Testing / Playwright / Debugging / Code Review | 125070 | https://www.skillsdirectory.com/skills/paperclipai-release | https://github.com/paperclipai/paperclip |
| 222 | Eve Chat Template Eve | A - AI Agents / MCP / RAG / Prompt Engineering | 124463 | https://www.skillsdirectory.com/skills/thedotmack-eve-chat-template-eve | https://github.com/thedotmack/claude-mem |
| 223 | Make Plan | N - Documentation / Education | 124463 | https://www.skillsdirectory.com/skills/thedotmack-make-plan | https://github.com/thedotmack/claude-mem |
| 224 | Repo Index Trace | A - AI Agents / MCP / RAG / Prompt Engineering | 124463 | https://www.skillsdirectory.com/skills/thedotmack-repo-index-trace | https://github.com/thedotmack/claude-mem |
| 225 | Dieter Rams Design Audit | J - UI Design / Figma / UX | 124254 | https://www.skillsdirectory.com/skills/thedotmack-design-is | https://github.com/thedotmack/claude-mem |
| 226 | Browser Use | A - AI Agents / MCP / RAG / Prompt Engineering | 122500 | https://www.skillsdirectory.com/skills/browser-use-browser-use | https://github.com/browser-use/browser-use |
| 227 | Cloud | B - Python / TypeScript / React / Next.js | 122500 | https://www.skillsdirectory.com/skills/browser-use-cloud | https://github.com/browser-use/browser-use |
| 228 | Open Source | B - Python / TypeScript / React / Next.js | 122500 | https://www.skillsdirectory.com/skills/browser-use-open-source | https://github.com/browser-use/browser-use |
| 229 | Taste Skill | J - UI Design / Figma / UX | 122051 | https://www.skillsdirectory.com/skills/leonxlnx-taste-skill | https://github.com/Leonxlnx/taste-skill |

Full candidate list: DISCOVERY-BATCH-1.csv (2,971 new candidates).

## 3. Batch-2 candidate queues (current, 2026-12-30)

From `GRADE-CHECK-TOP100.csv` verdicts — none approved for install without the stated step:

- **Manual-inspection-first: 29** — inspect source files/scripts before any install decision.
- **UNVERIFIED: 29** — 25 hit skillsdirectory rate-limiting, 4 showed no grade; slow sequential re-fetch required, grades never invented.
- **Hold: 16** and **do-not-install-by-default: 10** — stay out unless re-reviewed.
- Installed and closed: 15 Grade-A (Batch 2); Kanban Codex Lane removed upstream, closed with no substitute.

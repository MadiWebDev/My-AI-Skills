# Proposed Install Batch 6 — 10 skills (2026-12-31, INSTALLED 10 of 10)

Grade-check of candidates 401–500 (ranks 694–846): A 90, B 3, D 1, UNVERIFIED 6. Proposed below: 10 Grade-A, distinct-capability, text-only skills with permissive licenses and zero folder collisions. This batch is science-heavy (62/100 from the two K-Dense repos, which now resolve to the same GitHub repo), so the list is **not padded** with overlapping scientific duplicates — 2 core + 8 optional is what honestly qualifies. Installed 2026-12-31 text-only after user approval; counts 5,923 → 5,933, zero overwrites.

## Core (2) — Grade A 100/100, distinct, text-only

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 700 | Deep Study Starter | `deep-study-starter` | HKUDS/DeepTutor | Apache-2.0 | SKILL.md, eduhub.json |
| 710 | Content to Agent Skill | `content-to-skill` | coreyhaines31/marketingskills | MIT | 5 .md files listed (scan header says 6) |

Notes: 700 is an active-recall/Socratic study workflow with a public install command shown. 710 turns existing content into agent skills; its internal folder name is unverified (files are `content-to-skill*.md`, slug is `coreyhaines31-references`) — confirm the installed folder name at install time and rename to `content-to-skill` if needed, checking collisions again first.

## Optional (8) — Grade A 96/100 text-only, plus 1 title-only

| Rank | Skill | Folder | Repository | License | Files (per page) |
|---|---|---|---|---|---|
| 697 | Ui Research | `ui-research` | emilkowalski/skills | MIT | file list not shown; text guidance |
| 754 | Dask | `dask` | K-Dense-AI/scientific-agent-skills | MIT | 8 .md |
| 793 | Aeon | `aeon` | K-Dense-AI/scientific-agent-skills | MIT | 12 .md |
| 805 | CELLxGENE Census | `cellxgene-census` | K-Dense-AI/claude-scientific-skills | MIT | 3 .md |
| 824 | Matchms | `matchms` | K-Dense-AI/claude-scientific-skills | MIT | 5 .md |
| 827 | OMERO Integration | `omero-integration` | K-Dense-AI/claude-scientific-skills | MIT | 9 .md |
| 836 | Scikit-Bio | `scikit-bio` | K-Dense-AI/claude-scientific-skills | MIT | 2 .md |
| 837 | SHAP | `shap` | K-Dense-AI/claude-scientific-skills | MIT | 5 .md |

Notes: 697's grade is title-only (no score/scan date shown) — inspect files at install. The seven K-Dense optionals carry the medium "installs packages at runtime" finding, which is body guidance (`uv pip install …` examples), not bundled code — file lists are text-only. SHAP has no owned explainability neighbour; Dask/Aeon/CELLxGENE/Matchms/OMERO/scikit-bio are distinct library capabilities not already owned. OMERO needs server credentials only when actually used, not at install.

## Proof / method

- Selection: DISCOVERY-BATCH-1.csv, Already Owned = No, Rank order, excluding slugs in GRADE-CHECK-TOP100/101-200/201-300/301-400 → ranks 694–846.
- Each skillsdirectory page fetched sequentially via browser.open (parallel fetching triggered 429 in Batch 2); zero 429s, zero failures. Grades/scores/dates copied exactly; blank where title-only; 6 pages with no grade recorded UNVERIFIED, never invented.
- Licenses verified from source-repo LICENSE files via GitHub read tools, batched per repo (16 repos). Pathway = BSL and Twenty = AGPL-3.0 held; What If Oracle CC BY-NC-SA held.
- Zero-collision proof: all 10 proposed folder names checked against the `~/workspace/custom-skills` listing (5,923 owned skill folders + README.md) on 2026-12-31 — `ui-research`, `deep-study-starter`, `content-to-skill`, `dask`, `aeon`, `cellxgene-census`, `matchms`, `omero-integration`, `scikit-bio`, `shap` all absent. Re-check at install time.
- Install rule if approved: text-only (SKILL.md + references + LICENSE), no scripts/hooks/MCP/keys executed or installed, one batch, counts verified before/after — same as Batches 3–5. If a source repo triggers the security execution-risk check on clone, stop and ask for a fresh explicit yes naming that repo.

## Not proposed — reasons (summary)

- Manual-inspection (41): Grade-A scientific skills with bundled scripts (760, 761, 763, 773, 774, 803, 804, 808, 809, 811, 823, 826, 832, 833), text-only but overlapping owned skills (756 Geomaster vs owned geospatial-python, 777 Vaex, 817 GeoPandas duplicate of 757, 838 Transformers vs ~20 owned Hugging Face skills), Grade B 752/762, Chinese RAG/memory design notes overlapping owned skills (788–790), BMAD Agent PO needing the BMAD runtime (844), Nature Data sibling dependency (840), and similar — eligible only after manual inspection, none needed now.
- Hold (39): BSL Pathway (783–785), AGPL Twenty (749), CC-NC (778), upstream GPL/AGPL/proprietary (764, 772, 798), paid keys/credentials (758, 768, 796, 814, 830, 835, 846), repo-internal workflows (694–696, 698, 699, 701, 741, 751, 800–802), duplicate pairs (757, 767, 821), fictional BMAD Acme fixtures (842, 843), tiny book examples (786, 787), guides index (799), autonomous subagent coordinator (794), PHI/clinical (766, 806), script-heavy niche science (792, 841).
- Do-not-install (4): 816 Geo Database (Grade D), 795 Autoskill (screen-capture daemon + tokens), 769 Opentrons (physical lab robots), 845 Agent Browser (global install + login/scrape).
- Unverified-hold (6): 739, 742, 759, 813, 819, 822 — no grade shown; left NOT RATED in the discovery CSV.

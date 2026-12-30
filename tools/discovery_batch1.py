#!/usr/bin/env python3
"""Discovery Batch 1 for the My-AI-Skills library (local build only).

Queries the public skillsdirectory.com registry API across disciplines A-O,
caches every raw response to disk, dedupes candidates, flags already-owned
skills by normalized-name match against ~/workspace/custom-skills folder
names, and writes DISCOVERY-BATCH-1.csv / .md plus .state/discovery-stats.json.

Safety / scope:
  - Python standard library only (urllib). No third-party packages.
  - No installs, no sign-ups, no API keys, no spending, no GitHub push.
  - No downloaded/third-party scripts are executed; this only reads JSON.
  - Respectful access: ~1 request/second, modest fixed query count, and
    every response is cached under .state/discovery-cache/ so reruns do
    not re-hit the API unless --refresh is passed.
  - Security grades are NOT RATED: the public registry API returns no
    security grade, and this script does not sign up for the v1 grade API.

API shape (probed 2026-12-30 before writing this script, q=python):
  Top-level keys: registry, version, skills, pagination
  pagination keys: total, limit, offset, hasMore
  skill keys: name, slug, description, repository, category, author,
              stars, verified, tags
  Surprise: for non-empty q, pagination.total behaved like a limit+1
  sentinel (limit=2 -> total=3; limit=100 -> total=101, hasMore=true),
  while q="" reported total=891607. So `total` for search queries is
  recorded exactly as returned but is NOT a trustworthy match count.
  Stars also look like repository-level stars repeated across skills
  from the same repo, with some implausibly large values; they are
  recorded as registry-reported only, never as verified facts.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

API_BASE = "https://www.skillsdirectory.com/api/registry"
SKILL_PAGE = "https://www.skillsdirectory.com/skills/{slug}"
USER_AGENT = "My-AI-Skills-Discovery/1.0 (local catalog build; ~1 req/sec; cached)"

# 45 queries covering disciplines A-O. Three subtopics are folded into a
# neighbouring query to stay within the ~30-45 query budget:
#   ux -> "ui design" (J), animation -> "video generation" (G),
#   crm -> "business automation" (L).
DISCIPLINES: dict[str, tuple[str, list[str]]] = {
    "A": ("AI Agents / MCP / RAG / Prompt Engineering",
          ["ai agents", "mcp", "rag", "prompt engineering"]),
    "B": ("Python / TypeScript / React / Next.js",
          ["python", "typescript", "react", "nextjs"]),
    "C": ("Testing / Playwright / Debugging / Code Review",
          ["testing", "playwright", "debugging", "code review"]),
    "D": ("Docker / Kubernetes / AWS / Cloudflare",
          ["docker", "kubernetes", "aws", "cloudflare"]),
    "E": ("PostgreSQL / MongoDB / Supabase",
          ["postgresql", "mongodb", "supabase"]),
    "F": ("Image Generation / Midjourney / ComfyUI / Logo Design",
          ["image generation", "midjourney", "comfyui", "logo design"]),
    "G": ("Video Generation / Animation / YouTube",
          ["video generation", "youtube"]),
    "H": ("Marketing / Copywriting / Email Marketing",
          ["marketing", "copywriting", "email marketing"]),
    "I": ("SEO / Keyword Research",
          ["seo", "keyword research"]),
    "J": ("UI Design / Figma / UX",
          ["ui design", "figma"]),
    "K": ("Research / Data Analysis / Excel",
          ["research", "data analysis", "excel"]),
    "L": ("Business Automation / Project Management / CRM",
          ["business automation", "project management"]),
    "M": ("Cybersecurity / OWASP",
          ["cybersecurity", "owasp"]),
    "N": ("Documentation / Education",
          ["documentation", "education"]),
    "O": ("Blockchain / Finance / Ecommerce / Game Development",
          ["blockchain", "finance", "ecommerce", "game development"]),
}

CSV_COLUMNS = [
    "Rank", "Skill Name", "Slug", "Category (registry)", "Discipline",
    "Description", "Original Source URL", "GitHub Repository",
    "Installation Command", "Security Grade", "Verification Status",
    "Stars", "Author", "Tags", "Already Owned", "Duplicate Status",
]

REPO_RE = re.compile(r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$")


def normalize(text: str) -> str:
    """Lowercase and strip every non-alphanumeric character."""
    return re.sub(r"[^a-z0-9]", "", (text or "").lower())


def query_slug(query: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", query.lower()).strip("-")


def clean_repository(raw) -> str:
    """Return 'owner/repo' if the registry value looks like one, else ''."""
    if not isinstance(raw, str):
        return ""
    value = raw.strip()
    value = re.sub(r"^https?://github\.com/", "", value)
    value = value.removesuffix(".git").strip("/")
    return value if REPO_RE.match(value) else ""


def author_name(raw) -> str:
    if isinstance(raw, dict):
        return str(raw.get("name") or "")
    return str(raw or "")


def fetch_query(query: str, limit: int, sort: str) -> dict:
    """One registry request. Raises urllib errors to the caller."""
    params = urllib.parse.urlencode(
        {"q": query, "limit": limit, "offset": 0, "sort": sort})
    req = urllib.request.Request(
        f"{API_BASE}?{params}",
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--refresh", action="store_true",
                        help="ignore cache and re-query the API")
    parser.add_argument("--limit", type=int, default=100,
                        help="results per query (API max 100; default 100)")
    parser.add_argument("--sort", default="stars",
                        choices=["stars", "votes", "recent"],
                        help="registry sort (default stars; falls back to "
                             "votes once if the API rejects it)")
    parser.add_argument("--throttle", type=float, default=1.0,
                        help="seconds to wait between network requests")
    script_root = Path(__file__).resolve().parent.parent
    parser.add_argument("--root", type=Path, default=script_root,
                        help="library root (default: parent of tools/)")
    parser.add_argument("--owned-dir", type=Path,
                        default=script_root.parent / "custom-skills",
                        help="owned skills folder (default: ../custom-skills)")
    args = parser.parse_args()

    root: Path = args.root
    cache_dir = root / ".state" / "discovery-cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    limit = max(1, min(args.limit, 100))

    # ---- owned set: folder names only (documented method) ----
    owned_folders = sorted(
        p.name for p in args.owned_dir.iterdir() if p.is_dir()) \
        if args.owned_dir.is_dir() else []
    owned_normalized = {normalize(name) for name in owned_folders}
    owned_normalized.discard("")

    # ---- run / load queries ----
    queries = [(letter, label, q)
               for letter, (label, qs) in DISCIPLINES.items() for q in qs]
    query_records: list[dict] = []
    raw_candidates: list[dict] = []
    errors: list[dict] = []
    api_shape: dict = {}
    sort_used = args.sort
    sort_fallback_note = ""
    stop_network = False
    network_requests = 0
    cache_hits = 0

    for letter, label, query in queries:
        cache_path = cache_dir / f"{query_slug(query)}.json"
        record = {"discipline": letter, "discipline_label": label,
                  "query": query, "limit": limit, "sort_requested": args.sort,
                  "source": None, "returned": 0, "pagination": None,
                  "error": None}
        data = None
        if cache_path.is_file() and not args.refresh:
            try:
                data = json.loads(cache_path.read_text(encoding="utf-8"))
                record["source"] = "cache"
                cache_hits += 1
            except (ValueError, OSError) as exc:
                record["error"] = f"unreadable cache: {exc}"
        if data is None and not stop_network:
            if network_requests:
                time.sleep(args.throttle)
            try:
                network_requests += 1
                data = fetch_query(query, limit, sort_used)
                record["source"] = "api"
            except urllib.error.HTTPError as exc:
                # One fallback: if sort=stars is rejected, retry sort=votes.
                if exc.code == 400 and sort_used == "stars":
                    sort_used = "votes"
                    sort_fallback_note = (
                        "sort=stars rejected with HTTP 400; fell back to "
                        "sort=votes for this and remaining queries")
                    time.sleep(args.throttle)
                    try:
                        network_requests += 1
                        data = fetch_query(query, limit, sort_used)
                        record["source"] = "api (votes fallback)"
                    except Exception as exc2:  # noqa: BLE001 - recorded below
                        record["error"] = f"{type(exc2).__name__}: {exc2}"
                else:
                    record["error"] = f"HTTP {exc.code}: {exc.reason}"
                    if exc.code in (401, 403, 429):
                        stop_network = True
                        record["error"] += " (stopped further API requests)"
            except Exception as exc:  # noqa: BLE001 - partial delivery
                record["error"] = f"{type(exc).__name__}: {exc}"
            if data is not None:
                cache_path.write_text(
                    json.dumps(data, ensure_ascii=False, indent=2),
                    encoding="utf-8")
        elif data is None and stop_network:
            record["error"] = "skipped: API access stopped after earlier error"

        record["sort_used"] = sort_used
        if record["error"]:
            errors.append({"query": query, "discipline": letter,
                           "error": record["error"]})
        skills = []
        if isinstance(data, dict):
            if not api_shape:
                first = (data.get("skills") or [{}])[0] \
                    if isinstance(data.get("skills"), list) else {}
                api_shape = {
                    "top_level_keys": sorted(data.keys()),
                    "pagination_keys": sorted(
                        (data.get("pagination") or {}).keys())
                    if isinstance(data.get("pagination"), dict) else [],
                    "skill_keys": sorted(first.keys())
                    if isinstance(first, dict) else [],
                    "registry": data.get("registry"),
                    "version": data.get("version"),
                }
            if isinstance(data.get("skills"), list):
                skills = [s for s in data["skills"] if isinstance(s, dict)]
            record["pagination"] = data.get("pagination")
        record["returned"] = len(skills)
        query_records.append(record)
        for skill in skills:
            raw_candidates.append({
                "skill": skill, "discipline": letter,
                "discipline_label": label, "query": query})

    # ---- dedupe step 1: by slug ----
    by_slug: dict[str, dict] = {}
    slug_dupe_count = 0
    for cand in raw_candidates:
        slug = str(cand["skill"].get("slug") or "").strip()
        key = slug or f"__no_slug__{normalize(str(cand['skill'].get('name') or ''))}"
        if key in by_slug:
            slug_dupe_count += 1
            kept = by_slug[key]
            kept["seen_count"] += 1
            kept["seen_queries"].append(cand["query"])
            kept["seen_disciplines"].add(cand["discipline"])
        else:
            cand = dict(cand)
            cand["seen_count"] = 1
            cand["seen_queries"] = [cand["query"]]
            cand["seen_disciplines"] = {cand["discipline"]}
            cand["repo_name_dupes"] = 0
            by_slug[key] = cand

    # ---- dedupe step 2: by repository + normalized name ----
    def stars_of(cand: dict) -> int:
        value = cand["skill"].get("stars")
        return value if isinstance(value, (int, float)) else -1

    groups: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for cand in by_slug.values():
        repo = clean_repository(cand["skill"].get("repository")).lower()
        name_norm = normalize(str(cand["skill"].get("name") or ""))
        # Only group when both parts exist; otherwise keep as unique.
        key = (repo, name_norm) if repo and name_norm else \
            (f"__unique__{id(cand)}", name_norm)
        groups[key].append(cand)

    deduped: list[dict] = []
    repo_name_dupe_count = 0
    for group in groups.values():
        group.sort(key=lambda c: (-stars_of(c),
                                  not bool(c["skill"].get("verified")),
                                  str(c["skill"].get("slug") or "")))
        kept = group[0]
        if len(group) > 1:
            repo_name_dupe_count += len(group) - 1
            kept["repo_name_dupes"] = len(group) - 1
            for other in group[1:]:
                kept["seen_count"] += other["seen_count"]
                kept["seen_queries"].extend(other["seen_queries"])
                kept["seen_disciplines"].update(other["seen_disciplines"])
        deduped.append(kept)

    # ---- build rows ----
    rows: list[dict] = []
    for cand in deduped:
        skill = cand["skill"]
        name = str(skill.get("name") or "").strip()
        slug = str(skill.get("slug") or "").strip()
        repo = clean_repository(skill.get("repository"))
        description = re.sub(r"\s+", " ",
                             str(skill.get("description") or "")).strip()
        if len(description) > 300:
            description = description[:297].rstrip() + "..."
        verified = bool(skill.get("verified"))
        tags = skill.get("tags")
        tags_text = "; ".join(str(t) for t in tags) \
            if isinstance(tags, list) else str(tags or "")
        dupe_parts = []
        if cand["seen_count"] > 1 and cand["repo_name_dupes"] == 0:
            dupe_parts.append(
                f"Duplicate slug seen {cand['seen_count']}x across queries "
                f"({', '.join(sorted(set(cand['seen_queries'])))}); kept once")
        if cand["repo_name_dupes"]:
            dupe_parts.append(
                f"Duplicate repository+name x{cand['repo_name_dupes'] + 1} "
                f"(different slugs); kept highest-stars entry")
            if cand["seen_count"] > cand["repo_name_dupes"] + 1:
                dupe_parts.append(
                    f"seen {cand['seen_count']}x total across queries "
                    f"({', '.join(sorted(set(cand['seen_queries'])))})")
        rows.append({
            "Skill Name": name,
            "Slug": slug,
            "Category (registry)": str(skill.get("category") or ""),
            "Discipline": f"{cand['discipline']} - {cand['discipline_label']}",
            "_discipline_letter": cand["discipline"],
            "Description": description,
            "Original Source URL": SKILL_PAGE.format(slug=slug) if slug else "",
            "GitHub Repository": f"https://github.com/{repo}" if repo else "",
            "Installation Command": (
                f'npx -y skills add {repo} --skill "{name}" '
                f"--agent claude-code [UNVERIFIED]") if repo and name else "",
            "Security Grade": "NOT RATED",
            "Verification Status": "Registry-verified" if verified
                                   else "Registry-unverified",
            "Stars": skill.get("stars") if isinstance(
                skill.get("stars"), (int, float)) else "",
            "Author": author_name(skill.get("author")),
            "Tags": tags_text,
            "Already Owned": "Yes" if normalize(name) in owned_normalized
                             else "No",
            "Duplicate Status": "; ".join(dupe_parts) if dupe_parts
                                else "Unique in batch",
            "_verified": verified,
        })

    rows.sort(key=lambda r: (-(r["Stars"] if isinstance(r["Stars"], (int, float))
                               else -1),
                             not r["_verified"],
                             r["Skill Name"].lower(), r["Slug"]))
    for i, row in enumerate(rows, start=1):
        row["Rank"] = i

    # ---- counts + reconciliation ----
    raw_returned = len(raw_candidates)
    duplicates_removed = slug_dupe_count + repo_name_dupe_count
    owned_count = sum(1 for r in rows if r["Already Owned"] == "Yes")
    new_count = len(rows) - owned_count
    per_discipline = Counter(r["_discipline_letter"] for r in rows)
    per_discipline_new = Counter(r["_discipline_letter"] for r in rows
                                 if r["Already Owned"] == "No")
    total_sentinel_queries = sum(
        1 for q in query_records
        if isinstance(q["pagination"], dict)
        and q["pagination"].get("total") == limit + 1
        and q["pagination"].get("hasMore"))
    reconciliation = {
        "raw_minus_dupes_equals_deduped":
            raw_returned - duplicates_removed == len(rows),
        "owned_plus_new_equals_deduped": owned_count + new_count == len(rows),
    }

    stats = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "api_base": API_BASE,
        "api_shape": api_shape,
        "sort_requested": args.sort,
        "sort_used": sort_used,
        "sort_fallback_note": sort_fallback_note or None,
        "limit_per_query": limit,
        "throttle_seconds": args.throttle,
        "network_requests": network_requests,
        "cache_hits": cache_hits,
        "queries_planned": len(queries),
        "queries_with_results": sum(1 for q in query_records if q["returned"]),
        "queries": query_records,
        "errors": errors,
        "owned_folder_count": len(owned_folders),
        "owned_match_method": (
            "normalized skill name (lowercase, strip non-alnum) matched "
            "against normalized folder names in custom-skills; SKILL.md "
            "names not read"),
        "raw_returned": raw_returned,
        "slug_duplicates_removed": slug_dupe_count,
        "repository_name_duplicates_removed": repo_name_dupe_count,
        "duplicates_removed": duplicates_removed,
        "deduped_candidates": len(rows),
        "already_owned": owned_count,
        "new_candidates": new_count,
        "registry_verified": sum(1 for r in rows if r["_verified"]),
        "registry_unverified": sum(1 for r in rows if not r["_verified"]),
        "per_discipline_deduped": {k: per_discipline.get(k, 0)
                                   for k in DISCIPLINES},
        "per_discipline_new": {k: per_discipline_new.get(k, 0)
                               for k in DISCIPLINES},
        "pagination_total_sentinel_queries": total_sentinel_queries,
        "pagination_total_note": (
            "For non-empty q the API reported pagination.total == limit+1 "
            "with hasMore=true (probe: limit=2 -> total=3, limit=100 -> "
            "total=101), while q='' reported 891607. Totals below are "
            "recorded exactly as returned and are not trustworthy match "
            "counts for search queries."),
        "stars_note": (
            "Stars are registry-reported and appear to be repository-level "
            "stars repeated across skills from the same repo; some values "
            "are implausibly large. Treat as unverified ranking signal only."),
        "reconciliation": reconciliation,
    }

    # ---- write CSV ----
    csv_path = root / "DISCOVERY-BATCH-1.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=CSV_COLUMNS,
                                extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)

    # Verify the CSV parses back and row count matches.
    with csv_path.open(newline="", encoding="utf-8") as fh:
        parsed = list(csv.DictReader(fh))
    stats["csv_rows_parsed_back"] = len(parsed)
    assert len(parsed) == len(rows), "CSV round-trip row count mismatch"
    assert all(reconciliation.values()), f"reconciliation failed: {stats}"

    # ---- write stats ----
    stats_path = root / ".state" / "discovery-stats.json"
    stats_path.write_text(json.dumps(stats, ensure_ascii=False, indent=2),
                          encoding="utf-8")

    # ---- write Markdown summary ----
    top_new = [r for r in rows if r["Already Owned"] == "No"][:30]
    md: list[str] = []
    md.append("# Discovery Batch 1 — skillsdirectory.com registry\n")
    md.append(f"Generated: {stats['generated_at_utc']} (UTC) by "
              "`tools/discovery_batch1.py`. Local build only: nothing "
              "installed, no sign-up/key/spending, no GitHub push.\n")
    md.append("## Counts\n")
    md.append(f"- Queries planned: {len(queries)} "
              f"(limit {limit} each, sort={sort_used}"
              + (f"; {sort_fallback_note}" if sort_fallback_note else "")
              + f"; this run: network requests {network_requests}, "
              f"cache hits {cache_hits})")
    md.append(f"- Raw candidates returned: {raw_returned}")
    md.append(f"- Duplicates removed: {duplicates_removed} "
              f"(slug {slug_dupe_count} + repository+name "
              f"{repo_name_dupe_count})")
    md.append(f"- Deduped candidates: {len(rows)} "
              f"(check: {raw_returned} - {duplicates_removed} = "
              f"{raw_returned - duplicates_removed})")
    md.append(f"- Already owned (normalized-name match vs "
              f"{len(owned_folders)} custom-skills folders): {owned_count}")
    md.append(f"- New candidates: {new_count} "
              f"(check: {owned_count} + {new_count} = "
              f"{owned_count + new_count})")
    md.append(f"- Registry-verified: {stats['registry_verified']} · "
              f"Registry-unverified: {stats['registry_unverified']} "
              "(from the registry `verified` flag only)")
    md.append("- Security Grade for every row: NOT RATED (public registry "
              "API returns no grade; no v1 API key sign-up was done)")
    if errors:
        md.append(f"- API errors: {len(errors)} (see stats JSON)")
    md.append("")
    md.append("## Queries\n")
    md.append("| Discipline | Query | Returned | Total reported by API | "
              "hasMore | Source |")
    md.append("|---|---|---:|---:|---|---|")
    for q in query_records:
        pag = q["pagination"] if isinstance(q["pagination"], dict) else {}
        md.append(f"| {q['discipline']} | {q['query']} | {q['returned']} | "
                  f"{pag.get('total', '')} | {pag.get('hasMore', '')} | "
                  f"{q['source'] or ('error: ' + str(q['error']))} |")
    md.append("")
    md.append("> Pagination warning: " + stats["pagination_total_note"])
    md.append("")
    md.append("> Stars warning: " + stats["stars_note"])
    md.append("")
    md.append("## Per-discipline counts (deduped; first-seen query group)\n")
    md.append("| Discipline | Label | Deduped | New (not owned) |")
    md.append("|---|---|---:|---:|")
    for letter, (label, _qs) in DISCIPLINES.items():
        md.append(f"| {letter} | {label} | {per_discipline.get(letter, 0)} "
                  f"| {per_discipline_new.get(letter, 0)} |")
    md.append("")
    md.append("## Top 30 new candidates (by registry-reported stars)\n")
    md.append("| Rank | Skill | Discipline | Stars | Verified | Repository |")
    md.append("|---:|---|---|---:|---|---|")
    for r in top_new:
        md.append(f"| {r['Rank']} | [{r['Skill Name']}]"
                  f"({r['Original Source URL']}) | "
                  f"{r['_discipline_letter']} | {r['Stars']} | "
                  f"{r['Verification Status']} | {r['GitHub Repository']} |")
    md.append("")
    md.append("## Method and coverage limits\n")
    md.append("- Source: public registry API "
              "`GET https://www.skillsdirectory.com/api/registry` "
              f"(q, limit={limit}, offset=0, sort={sort_used}), throttled "
              f"~{args.throttle:g} req/sec, every response cached under "
              "`.state/discovery-cache/<query-slug>.json`; reruns use the "
              "cache unless `--refresh` is passed.")
    md.append(f"- API shape observed: top-level keys "
              f"{api_shape.get('top_level_keys')}, pagination keys "
              f"{api_shape.get('pagination_keys')}, skill keys "
              f"{api_shape.get('skill_keys')} "
              f"(registry={api_shape.get('registry')}, "
              f"version={api_shape.get('version')}).")
    md.append("- 45 queries cover disciplines A-O. Folded subtopics: "
              "ux -> `ui design` (J), animation -> `video generation` (G), "
              "crm -> `business automation` (L). Only the first page "
              f"(top {limit} by {sort_used}) of each query was taken; "
              "deeper pages were not fetched in this batch.")
    md.append("- Dedupe: first by slug, then by repository + normalized "
              "name (keeping the highest-stars entry). A candidate found "
              "by several queries keeps its first-seen discipline; all "
              "queries that saw it are noted in Duplicate Status.")
    md.append("- Already-owned check: normalized skill name (lowercase, "
              "strip non-alphanumeric) matched against normalized folder "
              f"names of the {len(owned_folders)} folders in "
              "`~/workspace/custom-skills`. SKILL.md names were not read, "
              "so renamed/forked copies of owned skills can appear as "
              "\"new\" — overlap is a floor, not an exact count.")
    md.append("- Installation commands use the observed pattern "
              "`npx -y skills add <owner/repo> --skill \"<name>\" "
              "--agent claude-code` and are labelled [UNVERIFIED]; none "
              "were run. Confirm the real skill name in the source repo "
              "before any install.")
    md.append("- **Coverage is explicitly partial.** skillsdirectory.com "
              "indexed 891,607 skills on 2026-12-30, mostly "
              "duplicates/forks. This batch samples the top "
              f"{limit} results of {len(queries)} discipline queries only; "
              "it is not a complete catalog, and absence here does not "
              "mean a skill does not exist in the index.")
    md.append("- Relevance caveat: sort=stars surfaces skills from a few "
              "very-high-star repositories across many unrelated queries, "
              "and query matching appears loose (name/description/tags). "
              "Discipline in the CSV is the first-seen query group, not a "
              "verified topical classification — expect off-topic rows, "
              "especially near the top of the stars ranking.")
    md.append("- Nothing in this batch is verified beyond the registry's "
              "own `verified` flag: descriptions, stars, authors and "
              "repositories are registry-reported and were not checked "
              "against GitHub. Security review is still owed per skill "
              "before any install (grade: NOT RATED).")
    (root / "DISCOVERY-BATCH-1.md").write_text("\n".join(md) + "\n",
                                               encoding="utf-8")

    print(json.dumps({
        "queries": len(queries), "network_requests": network_requests,
        "cache_hits": cache_hits, "raw_returned": raw_returned,
        "duplicates_removed": duplicates_removed,
        "slug_duplicates_removed": slug_dupe_count,
        "repository_name_duplicates_removed": repo_name_dupe_count,
        "deduped": len(rows), "already_owned": owned_count,
        "new_candidates": new_count, "errors": len(errors),
        "csv_rows_parsed_back": len(parsed),
        "reconciliation": reconciliation,
    }, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

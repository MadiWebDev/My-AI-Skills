#!/usr/bin/env python3
"""My-AI-Skills update checker (Python standard library only).

Re-queries the skillsdirectory.com registry API for a configured query list,
diffs the results against DISCOVERY-BATCH-1.csv + SKILLS-CATALOG.csv, and
writes UPDATE-REPORT-<date>.md (new candidates, disappeared, changed
stars/description where detectable).

It NEVER installs, replaces, or edits anything. The report is for a human
to review; installs happen only through the confirm-everything installer.

Examples:
    python update_check.py                      # online, default queries
    python update_check.py --offline            # cache only, no network
    python update_check.py --limit 20 --query seo --query react
    python update_check.py --queries queries.txt --throttle 2
"""
from __future__ import annotations

import argparse
import csv
import datetime
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

REGISTRY_URL = "https://www.skillsdirectory.com/api/registry"

# Edit this list, or pass --query / --queries. Keep it small and throttled.
DEFAULT_QUERIES = [
    "seo", "react", "nextjs", "python", "marketing",
    "security", "testing", "database", "devops", "ai agents",
]

LIBRARY_ROOT = Path(__file__).resolve().parent.parent


def normalize(value: str) -> str:
    """Lowercase, collapse non-alphanumerics to single hyphens."""
    s = re.sub(r"[^a-z0-9]+", "-", (value or "").strip().lower())
    return s.strip("-")


def cache_path(cache_dir: Path, query: str, limit: int) -> Path:
    digest = hashlib.sha1(f"{query}|{limit}".encode("utf-8")).hexdigest()[:10]
    return cache_dir / f"registry-{normalize(query) or 'all'}-{limit}-{digest}.json"


def extract_items(payload) -> list[dict]:
    """Tolerate list payloads and common dict wrappers."""
    if isinstance(payload, list):
        return [x for x in payload if isinstance(x, dict)]
    if isinstance(payload, dict):
        for key in ("skills", "results", "data", "items", "entries"):
            val = payload.get(key)
            if isinstance(val, list):
                return [x for x in val if isinstance(x, dict)]
    return []


def item_slug(item: dict) -> str:
    for key in ("slug", "name", "id", "skill", "title"):
        if item.get(key):
            return normalize(str(item[key]))
    return ""


def item_stars(item: dict):
    for key in ("stars", "stargazers", "star_count", "github_stars"):
        if item.get(key) is not None:
            try:
                return int(item[key])
            except (TypeError, ValueError):
                return None
    return None


def item_description(item: dict) -> str:
    for key in ("description", "summary", "desc"):
        if item.get(key):
            return str(item[key]).strip()
    return ""


def fetch_query(query: str, limit: int, timeout: float) -> list[dict]:
    params = urllib.parse.urlencode({"q": query, "limit": limit, "sort": "stars"})
    req = urllib.request.Request(
        f"{REGISTRY_URL}?{params}",
        headers={"User-Agent": "My-AI-Skills update_check (report-only)",
                 "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:  # noqa: S310 - fixed https URL
        payload = json.loads(resp.read().decode("utf-8", "replace"))
    return extract_items(payload)


def load_cache(path: Path):
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if isinstance(data, dict) and isinstance(data.get("items"), list):
        return data["items"]
    # Discovery Batch 1 cache format: raw registry payload in <query-slug>.json
    items = extract_items(data)
    return items or None


def save_cache(path: Path, query: str, limit: int, items: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({
        "query": query, "limit": limit,
        "fetched_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "items": items,
    }, indent=2), encoding="utf-8")


def load_known(csv_paths: list[Path]) -> tuple[dict[str, dict], list[str]]:
    """Known slugs/names from catalog + discovery CSVs (tolerant columns)."""
    known: dict[str, dict] = {}
    notes: list[str] = []
    for path in csv_paths:
        if not path.exists():
            notes.append(f"{path.name} not found at {path} (skipped)")
            continue
        try:
            with path.open(newline="", encoding="utf-8-sig") as fh:
                rows = list(csv.DictReader(fh))
        except OSError as exc:
            notes.append(f"Could not read {path.name}: {exc}")
            continue
        count = 0
        for row in rows:
            if not row:
                continue
            lowered = {normalize(k): (v or "").strip() for k, v in row.items() if k}
            name = (lowered.get("name") or lowered.get("skill-name")
                    or lowered.get("slug") or "")
            slug = normalize(lowered.get("slug") or name)
            if not slug:
                continue
            stars = None
            for key in ("stars", "github-stars", "star-count"):
                if lowered.get(key):
                    try:
                        stars = int(float(lowered[key].replace(",", "")))
                    except ValueError:
                        stars = None
                    break
            known[slug] = {
                "name": name or slug, "source": path.name,
                "stars": stars,
                "description": lowered.get("description", ""),
            }
            count += 1
        notes.append(f"{path.name}: {count} known skills")
    return known, notes


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--query", action="append", default=[],
                    help="registry query (repeatable); overrides defaults")
    ap.add_argument("--queries", type=Path,
                    help="file with one query per line (# = comment)")
    ap.add_argument("--limit", type=int, default=100, help="results per query (default 100)")
    ap.add_argument("--cache-dir", type=Path,
                    default=LIBRARY_ROOT / ".state" / "discovery-cache")
    ap.add_argument("--offline", action="store_true",
                    help="use cache only; never touch the network")
    ap.add_argument("--catalog", type=Path, default=LIBRARY_ROOT / "SKILLS-CATALOG.csv")
    ap.add_argument("--discovery", type=Path, default=LIBRARY_ROOT / "DISCOVERY-BATCH-1.csv")
    ap.add_argument("--output-dir", type=Path, default=LIBRARY_ROOT)
    ap.add_argument("--throttle", type=float, default=1.0,
                    help="seconds to wait between online queries (default 1.0)")
    ap.add_argument("--timeout", type=float, default=20.0)
    ap.add_argument("--date", default=datetime.date.today().isoformat(),
                    help="report date stamp YYYY-MM-DD (default today)")
    args = ap.parse_args(argv)

    queries = list(args.query)
    if args.queries:
        if args.queries.exists():
            queries += [ln.strip() for ln in args.queries.read_text(encoding="utf-8").splitlines()
                        if ln.strip() and not ln.strip().startswith("#")]
        else:
            print(f"WARNING: queries file not found: {args.queries}", file=sys.stderr)
    if not queries:
        queries = list(DEFAULT_QUERIES)

    known, notes = load_known([args.catalog, args.discovery])

    registry: dict[str, dict] = {}
    previous: dict[str, dict] = {}
    errors: list[str] = []
    used_cache_only = 0

    for idx, query in enumerate(queries):
        cpath = cache_path(args.cache_dir, query, args.limit)
        cached = load_cache(cpath)
        if cached is None:
            # Fall back to discovery_batch1.py cache naming: <query-slug>.json
            cached = load_cache(args.cache_dir / f"{normalize(query)}.json")
        if cached is not None:
            for item in cached:
                slug = item_slug(item)
                if slug:
                    previous[slug] = item
        items = None
        if args.offline:
            if cached is None:
                errors.append(f"query '{query}': no cache at {cpath} (offline mode)")
                continue
            items = cached
            used_cache_only += 1
        else:
            if idx > 0 and args.throttle > 0:
                time.sleep(args.throttle)
            try:
                items = fetch_query(query, args.limit, args.timeout)
                save_cache(cpath, query, args.limit, items)
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as exc:
                if cached is not None:
                    errors.append(f"query '{query}': fetch failed ({exc}); used cache")
                    items = cached
                else:
                    errors.append(f"query '{query}': fetch failed ({exc}); no cache")
                    continue
        for item in items or []:
            slug = item_slug(item)
            if slug and slug not in registry:
                registry[slug] = item

    new = sorted(s for s in registry if s not in known)
    disappeared = sorted(s for s in known if s not in registry) if registry else []
    changed: list[str] = []
    for slug in sorted(set(registry) & set(known)):
        now_stars, old_stars = item_stars(registry[slug]), known[slug].get("stars")
        if now_stars is not None and old_stars is not None and now_stars != old_stars:
            changed.append(f"- `{slug}`: stars {old_stars} -> {now_stars} (vs catalog)")
        now_desc, old_desc = item_description(registry[slug]), known[slug].get("description", "")
        if now_desc and old_desc and normalize(now_desc) != normalize(old_desc):
            changed.append(f"- `{slug}`: description changed (vs catalog)")
    for slug in sorted(set(registry) & set(previous)):
        if slug in known:
            continue
        a, b = item_stars(previous[slug]), item_stars(registry[slug])
        if a is not None and b is not None and a != b:
            changed.append(f"- `{slug}`: stars {a} -> {b} (vs previous cache)")

    lines = [
        f"# Update report — {args.date}",
        "",
        "Report only. Nothing was installed, replaced, or edited. Review each",
        "candidate (source, scripts, license, grade) before any install.",
        "",
        f"- Mode: {'offline (cache only)' if args.offline else 'online'}",
        f"- Queries: {', '.join(queries)} (limit {args.limit} each)",
        f"- Registry skills seen: {len(registry)}",
        f"- Known skills (catalog + discovery): {len(known)}",
    ]
    lines += [f"- {n}" for n in notes]
    if errors:
        lines += ["", "## Problems", ""] + [f"- {e}" for e in errors]
    if not registry:
        lines += ["", "## No registry data",
                  "",
                  "No registry results were available (empty cache in offline mode,",
                  "or every fetch failed). Run once online to populate the cache:",
                  "",
                  "    python tools/update_check.py --limit 100",
                  ""]
    lines += ["", f"## New candidates ({len(new)})", ""]
    if new:
        for slug in new:
            item = registry[slug]
            stars = item_stars(item)
            desc = item_description(item)[:160]
            lines.append(f"- `{slug}`" + (f" — {stars} stars" if stars is not None else "")
                         + (f" — {desc}" if desc else ""))
    else:
        lines.append("- None.")
    lines += ["", f"## Disappeared / not in latest results ({len(disappeared)})", "",
              "Caveat: 'disappeared' only means not present in these query results",
              "(limit/sort can hide skills). It is NOT proof of deletion. Verify",
              "manually before removing anything from the catalog.", ""]
    lines += [f"- `{s}` ({known[s]['source']})" for s in disappeared] or ["- None."]
    lines += ["", f"## Changed ({len(changed)})", ""]
    lines += changed or ["- None detectable."]
    lines.append("")

    args.output_dir.mkdir(parents=True, exist_ok=True)
    out = args.output_dir / f"UPDATE-REPORT-{args.date}.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {out}")
    print(f"registry={len(registry)} known={len(known)} new={len(new)} "
          f"disappeared={len(disappeared)} changed={len(changed)} errors={len(errors)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

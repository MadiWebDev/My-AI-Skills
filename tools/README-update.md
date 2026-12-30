# Update checker — `update_check.py`

Report-only. It re-queries the skillsdirectory.com registry API, diffs
against `SKILLS-CATALOG.csv` + `DISCOVERY-BATCH-1.csv`, and writes
`UPDATE-REPORT-<date>.md` in the library root. **It never installs,
replaces, or edits anything.** Python 3 standard library only; no keys.

## Usage

```powershell
python tools\update_check.py                     # online, default queries
python tools\update_check.py --offline           # cache only, no network
python tools\update_check.py --limit 20 --query seo --query react
python tools\update_check.py --queries queries.txt --throttle 2
```

- Queries: edit `DEFAULT_QUERIES` at the top of the script, pass `--query`
  (repeatable), or `--queries <file>` (one per line, `#` = comment).
- Cache: `.state/discovery-cache/` in the library root (`--cache-dir` to
  change). `--offline` uses cache only and exits gracefully with a clear
  report if the cache is empty.
- Throttling: `--throttle` seconds between online queries (default 1.0).
- Report sections: new candidates, disappeared/not-in-results (not proof of
  deletion — limit/sort can hide skills), changed stars/description where
  detectable (vs catalog values or previous cache).

## Scheduling (optional)

- Windows: `Installation-Scripts\Windows\Register-UpdateTask.ps1`
  (shows the exact task and asks before registering).
- Linux/macOS cron:

```cron
# Mondays 09:00 — report only, never installs
0 9 * * 1 cd /path/to/My-AI-Skills && python3 tools/update_check.py --limit 100
```

Review each report by hand: check the source repo, scripts, license, and
grade before adding anything to the catalog or installing it.

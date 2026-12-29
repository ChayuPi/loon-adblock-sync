#!/usr/bin/env python3
"""Sync upstream Loon adblock plugins listed in sources.json into plugins/.
Keeps a provenance header comment. Run manually or via GitHub Actions / cron."""
import json, urllib.request, pathlib, datetime
root = pathlib.Path(__file__).resolve().parent.parent
sources = json.loads((root/"sources.json").read_text(encoding="utf-8"))
for s in sources:
    req = urllib.request.Request(s["url"], headers={"User-Agent":"loon-adblock-sync"})
    try:
        data = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    except Exception as e:
        print("FAIL", s["file"], e); continue
    header = f"# Source: {s['url']}\n# Name: {s['name']}\n# Synced: {datetime.date.today().isoformat()} (upstream content below, unmodified except this header)\n"
    (root/"plugins"/s["file"]).write_text(header+data, encoding="utf-8")
    print("OK", s["file"], len(data))

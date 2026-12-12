#!/usr/bin/env python3
"""List Google Search ranking updates and incidents from the live Search Status Dashboard.

Use it to line up a traffic drop with Google's updates before diagnosing anything.

Usage:  ranking_updates.py                       every incident in the live feed (about the last 12 months)
        ranking_updates.py --near 2026-11-03     incidents active within 21 days of that date
        ranking_updates.py --near 2026-11-03 --days 10
        ranking_updates.py --file incidents.json  read a saved copy instead of the live feed

Source: https://status.search.google.com/incidents.json (the dashboard's own JSON history).
Older history (2022 onwards) is on https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history
and in references/06-ranking/search-status-dashboard-ranking-update-history.md.
Needs Python 3 only (standard library).
"""
import datetime as dt
import json
import sys
import urllib.request

FEED = "https://status.search.google.com/incidents.json"


def arg(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def day(s):
    return dt.date.fromisoformat(s[:10]) if s else None


def main():
    if {"-h", "--help", "help"} & set(sys.argv[1:]):
        print(__doc__.strip())
        return
    if arg("--file"):
        data = json.load(open(arg("--file"), encoding="utf-8"))
    else:
        req = urllib.request.Request(FEED, headers={"User-Agent": "google-seo-skill"})
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
    near = day(arg("--near")) if arg("--near") else None
    span = dt.timedelta(days=int(arg("--days", "21")))
    oldest = min(day(i["begin"]) for i in data)
    if near and near < oldest:
        print(f"The live feed starts at {oldest}. For older dates use the dashboard history page or"
              " references/06-ranking/search-status-dashboard-ranking-update-history.md.")
        return
    rows = []
    for i in data:
        begin, end = day(i.get("begin")), day(i.get("end"))
        if near and not (begin - span <= near <= (end or dt.date.today()) + span):
            continue
        product = ", ".join(p["title"] for p in i.get("affected_products", [])) or i.get("service_name", "")
        name = i.get("external_desc", "").strip()
        kind = "spam" if "spam" in name.lower() else "core" if "core" in name.lower() else "other"
        length = f"{(end - begin).days + 1} d" if end else "ongoing"
        rows.append((begin, end, length, product, kind, name))
    rows.sort(reverse=True)
    if not rows:
        print("No incidents in that window. Look for a technical, manual-action or demand cause.")
        return
    print(f"{'start':<11} {'end':<11} {'length':<8} {'product':<9} {'kind':<6} name")
    for begin, end, length, product, kind, name in rows:
        print(f"{begin!s:<11} {(str(end) if end else '-'):<11} {length:<8} {product:<9} {kind:<6} {name}")
    if near:
        print(f"\nDrop date {near}: an update overlapping it is a lead, not proof. Compare the drop's start with the"
              " rollout window, then follow guide/20-spam-detection-and-sudden-drops.md.")


if __name__ == "__main__":
    main()

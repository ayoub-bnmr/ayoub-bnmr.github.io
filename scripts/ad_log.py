"""Append one ad-review entry to data/ad-review-log.json.

The log exists so that, if Ayoub ever asks what ran on his site, the answer
exists. Keep entries factual and category-level: no creative copy, no
screenshots in the repo (the repo is public).

Usage:
    python3 scripts/ad_log.py --page / --placement top-banner --served 1 \
        --flags adult,dating --note "scareware-style fake security alert"

    --flags takes a comma list of: gambling, adult, dating, alcohol, interest,
    scareware, piracy, other. Use "-" for none.
"""
import argparse
import datetime
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOG = ROOT / "data" / "ad-review-log.json"

ap = argparse.ArgumentParser()
ap.add_argument("--page", required=True)
ap.add_argument("--placement", required=True)
ap.add_argument("--served", type=int, default=1)
ap.add_argument("--flags", default="-")
ap.add_argument("--note", default="")
args = ap.parse_args()

entries = json.loads(LOG.read_text()) if LOG.exists() else []
entries.append({
    "at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "page": args.page,
    "placement": args.placement,
    "creatives_served": args.served,
    "flags": [] if args.flags in ("-", "") else [f.strip() for f in args.flags.split(",") if f.strip()],
    "note": args.note,
})
LOG.write_text(json.dumps(entries, indent=1) + "\n")
print(f"logged: {len(entries)} entries")

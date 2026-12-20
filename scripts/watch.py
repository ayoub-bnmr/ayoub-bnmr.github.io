"""Hourly defacement and uptime check for the published pages.

Compares a hash of each watched page against data/watch-state.json. A change is
expected only in the minutes after the hourly publish job (cron :20), so any
other change, or a page that does not return 200, is reported by opening an
issue. Nothing is ever modified by this script except the state file.
"""
import datetime
import hashlib
import json
import os
import pathlib
import subprocess
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATE = ROOT / "data" / "watch-state.json"
PAGES = [
    "https://ayoub-bnmr.github.io/en/",
    "https://ayoub-bnmr.github.io/en/post/email-aliases/",
    "https://ayoub-bnmr.github.io/malaabnow/en/",
]

now = datetime.datetime.now(datetime.timezone.utc)
# The publish job runs at :20 and takes a couple of minutes; allow for it.
expected_window = now.minute in (20, 21, 22, 23, 24, 25)

state = json.loads(STATE.read_text()) if STATE.exists() else {}
problems = []
fresh = dict(state)

for url in PAGES:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "site-watch/1"})
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read()
            code = r.status
        digest = hashlib.sha256(body).hexdigest()
    except Exception as exc:  # network failure is itself a finding
        problems.append("%s did not answer: %s" % (url, exc))
        continue
    if code != 200:
        problems.append("%s returned HTTP %s" % (url, code))
    old = state.get(url)
    if old and old != digest and not expected_window:
        problems.append("%s changed outside the publish window (hash %s -> %s)" % (url, old[:12], digest[:12]))
    fresh[url] = digest

STATE.write_text(json.dumps(fresh, indent=1) + "\n")

if problems:
    title = "Page watch: %d unexpected change(s) %s" % (len(problems), now.strftime("%Y-%m-%dT%H:%MZ"))
    body = "\n".join("- " + p for p in problems)
    print(body)
    subprocess.run(["gh", "issue", "create", "--title", title, "--body", body], check=False)
else:
    print("all watched pages unchanged")

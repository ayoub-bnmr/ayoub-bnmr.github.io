"""Ping IndexNow (Bing, Yandex, Naver, Seznam) with every URL in the sitemap.

Free, needs no account, and tells the engines a page changed instead of
waiting for a crawl. Run after a build; harmless to run when nothing changed.
"""
import json
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
KEY = (ROOT / "data" / "indexnow.key").read_text().strip()
BASE = "https://ayoub-bnmr.github.io"
HOST = "ayoub-bnmr.github.io"

def locs(xml):
    return [c.split("</loc>")[0].strip() for c in xml.split("<loc>")[1:]]

urls = [BASE + "/"]
sitemap = (ROOT / "sitemap.xml").read_text()
for loc in locs(sitemap):
    if loc.endswith(".xml"):  # sitemap index: expand each child sitemap from disk
        child = ROOT / loc.rsplit("/", 1)[-1]
        if child.exists():
            for u in locs(child.read_text()):
                if u and u not in urls:
                    urls.append(u)
    elif loc and loc not in urls:
        urls.append(loc)

payload = {
    "host": HOST,
    "key": KEY,
    "keyLocation": f"{BASE}/{KEY}.txt",
    "urlList": urls[:10000],
}
req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=json.dumps(payload).encode(),
    headers={"Content-Type": "application/json; charset=utf-8"},
)
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow: {r.status} for {len(urls)} urls")
except Exception as exc:  # never fail the publish because a ping failed
    print(f"IndexNow ping failed (ignored): {exc}")

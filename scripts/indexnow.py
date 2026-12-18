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

urls = [BASE + "/"]
sitemap = (ROOT / "sitemap.xml").read_text()
for chunk in sitemap.split("<loc>")[1:]:
    loc = chunk.split("</loc>")[0].strip()
    if loc and loc not in urls:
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

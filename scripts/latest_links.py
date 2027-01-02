#!/usr/bin/env python3
"""Regenerate the "latest articles" block on the root home page.

Pulls the newest article from each of the ten sites (the tech site itself plus
the nine path-based sites) out of their sitemaps, and writes plain <a> links
into index.html between LATEST markers. Static HTML on purpose: crawlers must
see the links without running JavaScript.

Run after build.py wrote index.html, or standalone.
"""
import concurrent.futures
import os
import re
import sys
import urllib.request

BASE = "https://ayoub-bnmr.github.io"
SITES = [
    ("tech", "/en/", "Tech", "/sitemap-en.xml"),
    ("arssi", "/arssi/", "العَرسي", "/arssi/sitemap.xml"),
    ("darsghira", "/darsghira/", "دار السغيرة", "/darsghira/sitemap.xml"),
    ("choghlmaroc", "/choghlmaroc/", "شغل المغرب", "/choghlmaroc/sitemap.xml"),
    ("wirdi", "/wirdi/", "ورد المسلم", "/wirdi/sitemap.xml"),
    ("mizaniya", "/mizaniya/", "ميزانية", "/mizaniya/sitemap.xml"),
    ("dar-matbakh", "/dar-matbakh/", "دار المطبخ", "/dar-matbakh/sitemap.xml"),
    ("bac-maroc", "/bac-maroc/", "باك المغرب", "/bac-maroc/sitemap.xml"),
    ("rihla-morocco", "/rihla-morocco/", "رحلة المغرب", "/rihla-morocco/sitemap.xml"),
]
SKIP = ("/about/", "/contact/", "/privacy/", "/feed", "/archive/", "/page/",
        "/tag/", "/category/", "/search", "/app-privacy", "/data-deletion")

START = "<!-- LATEST:START -->"
END = "<!-- LATEST:END -->"


def fetch(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 latest-links"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


LOCAL_SITEMAPS = {"/sitemap-en.xml": "sitemap-en.xml"}


def newest(prefix, smap):
    """Return (url, lastmod) of the newest article under prefix, or None."""
    xml = None
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    local = LOCAL_SITEMAPS.get(smap)
    if local:
        try:
            with open(os.path.join(here, local), encoding="utf-8") as fh:
                xml = fh.read()
        except Exception:  # noqa: BLE001
            xml = None
    if xml is None:
        try:
            xml = fetch(BASE + smap)
        except Exception as exc:  # noqa: BLE001
            print("sitemap failed %s: %s" % (prefix, exc))
            return None
    best = None
    for loc, lastmod in re.findall(
            r"<loc>([^<]+)</loc>\s*(?:<lastmod>([^<]+)</lastmod>)?", xml):
        path = loc.replace(BASE, "")
        if not path.startswith(prefix) or any(s in path for s in SKIP):
            continue
        if path.rstrip("/") + "/" == prefix:
            continue
        if "/fr/" in path or "/es/" in path or "/ar/" in path.replace(prefix, "", 1):
            continue
        key = lastmod or ""
        if best is None or key > best[1]:
            best = (loc, key)
    return best


def title_of(url):
    try:
        html = fetch(url, timeout=12)
    except Exception:  # noqa: BLE001
        return None
    m = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    if not m:
        return None
    t = re.sub(r"\s+", " ", m.group(1)).strip()
    t = re.split(r"\s+[|\u2014\u00b7-]\s+", t)[0].strip()
    return t or None


def slug_title(url):
    slug = url.rstrip("/").rsplit("/", 1)[-1]
    words = slug.replace("-", " ").replace("_", " ").strip()
    return words[:1].upper() + words[1:] if words else url


HUB_TOTAL = [0]


def build_block():
    picks = []
    for _sid, prefix, label, smap in SITES:
        got = newest(prefix, smap)
        if got:
            picks.append((got[1], got[0], label))
    picks.sort(key=lambda p: p[0], reverse=True)
    picks = picks[:10]
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        titles = list(pool.map(lambda p: title_of(p[1]), picks))
    items = []
    for (lastmod, url, label), title in zip(picks, titles):
        text = title or slug_title(url)
        text = (text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
        items.append('<li><a href="%s">%s</a> <span class="src">%s</span></li>'
                     % (url.replace(BASE, ""), text, label))
    return START + '<section class="latest"><h2>آخر المقالات</h2><ul>' + \
        "".join(items) + '</ul><p><a href="/sites/">كل المقالات — %d مقال</a></p></section>' % HUB_TOTAL[0] + END


def main():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(here, "index.html")
    with open(path, encoding="utf-8") as fh:
        html = fh.read()
    HUB_TOTAL[0] = build_hub()
    block = build_block()
    if START in html and END in html:
        html = re.sub(re.escape(START) + r".*?" + re.escape(END), block, html, flags=re.S)
    else:
        html = html.replace("</main>", block + "\n</main>", 1)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("latest block: %d links" % block.count("<li>"))




# ---- hub page: every article on every site, grouped by site ----
import json

CACHE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                     "data", "article-titles.json")


def all_articles(prefix, smap):
    try:
        xml = fetch(BASE + smap)
    except Exception:  # noqa: BLE001
        return []
    out = []
    for loc, lastmod in re.findall(
            r"<loc>([^<]+)</loc>\s*(?:<lastmod>([^<]+)</lastmod>)?", xml):
        path = loc.replace(BASE, "")
        if not path.startswith(prefix) or any(s in path for s in SKIP):
            continue
        if path.rstrip("/") + "/" == prefix:
            continue
        out.append((lastmod or "", path))
    out.sort(key=lambda p: p[0], reverse=True)
    return out


def build_hub():
    cache = {}
    if os.path.exists(CACHE):
        try:
            cache = json.load(open(CACHE, encoding="utf-8"))
        except Exception:  # noqa: BLE001
            cache = {}
    sections, total = [], 0
    for _sid, prefix, label, smap in SITES:
        arts = all_articles(prefix, smap)
        if not arts:
            continue
        total += len(arts)
        missing = [p for _lm, p in arts if p not in cache]
        if missing:
            with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
                got = list(pool.map(lambda p: title_of(BASE + p), missing))
            for p, t in zip(missing, got):
                cache[p] = t or slug_title(BASE + p)
        items = "".join(
            '<li><a href="%s">%s</a></li>' % (p, cache[p].replace("&", "&amp;"))
            for _lm, p in arts)
        sections.append('<section class="hubsite"><h2>%s</h2><p class="small">%d</p><ul>%s</ul></section>'
                        % (label, len(arts), items))
    json.dump(cache, open(CACHE, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    head = ('<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>كل المقالات — %d مقال</title>'
            '<link rel="canonical" href="%s/sites/">'
            '<link rel="stylesheet" href="/assets/style.css"></head><body>'
            '<header class="site"><div class="wrap"><a class="brand" href="/">Ayoub Bnmr Tech</a></div></header>'
            '<main class="wrap"><h1>كل المقالات</h1><p class="small">%d مقال من %d مواقع</p>'
            % (total, BASE, total, len(sections)))
    os.makedirs(os.path.join(os.path.dirname(CACHE), "..", "sites"), exist_ok=True)
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "sites", "index.html")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(head + "".join(sections) + "</main></body></html>")
    print("hub: %d articles, %d sites" % (total, len(sections)))
    return total


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Static site builder for the tech blog. Reads data/*.json and writes HTML."""
import json, os, html, datetime, pathlib, re, hashlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

def load(name, default):
    p = DATA / name
    if not p.exists():
        return default
    return json.loads(p.read_text(encoding="utf-8"))

site = load("site.json", {})
posts = load("posts.json", [])
ads = load("ads.json", {})
products = load("products.json", {})

SITE_NAME = site.get("name", "Ayoub Bnmr Tech")
TAGLINE = site.get("tagline", "Practical technology, explained simply")
BASE = site.get("base_url", "https://ayoub-bnmr.github.io").rstrip("/")
CONTACT = site.get("contact_email", "")
CADENCE = int(site.get("posts_per_day", 10))
START = datetime.datetime.fromisoformat(site.get("start_at", "2026-12-17T08:00:00+00:00"))
NOW = datetime.datetime.now(datetime.timezone.utc)
# The scheduled job runs hourly; treat a post due within the next hour as published
# so it is never late by more than the gap between runs.
EFFECTIVE = NOW + datetime.timedelta(minutes=59)
STEP = datetime.timedelta(minutes=1440.0 / max(CADENCE, 1))

def esc(s):
    return html.escape(s, quote=True)

def fmt_date(dt):
    return dt.strftime("%B %-d, %Y") if os.name != "nt" else dt.strftime("%B %d, %Y")

def schedule():
    out = []
    for i, p in enumerate(posts):
        p = dict(p)
        p["publish_at"] = START + STEP * i
        out.append(p)
    return out

SCHED = schedule()
PUBLISHED = [p for p in SCHED if p["publish_at"] <= EFFECTIVE]

def _topics():
    seen = []
    for _p in PUBLISHED:
        if _p["category"] not in seen:
            seen.append(_p["category"])
    return " &middot; ".join(chip(c) for c in sorted(seen))


PUBLISHED.sort(key=lambda p: p["publish_at"], reverse=True)

def mini_md(text):
    blocks = [b.strip() for b in text.strip().split("\n\n") if b.strip()]
    out = []
    for b in blocks:
        if b.startswith("## "):
            out.append("<h2>%s</h2>" % esc(b[3:].strip()))
        elif b.startswith("- "):
            items = [esc(l[2:].strip()) for l in b.split("\n") if l.startswith("- ")]
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in items))
        else:
            out.append("<p>%s</p>" % esc(" ".join(b.split())))
    return "\n".join(out)


def inline_product(p):
    """A single relevant product link inside the article body, not a banner."""
    key = p.get("product")
    prod = products.get(key) if key else None
    if not prod:
        return ""
    return ('<p class="product-link"><span class="pl-label">%s:</span> %s '
            '<a href="%s" rel="noopener">%s &rarr;</a></p>'
            % (esc(prod["label"]), esc(prod["text"]), esc(prod["url"]), esc(prod["cta"])))

def ad_slot(slot, seed=""):
    """Ad markup for a slot: network code if configured, plus a house ad for our own products."""
    parts = []
    for net in ads.get("networks", []):
        code = (net.get("slots") or {}).get(slot)
        if code:
            parts.append('<div class="ad" data-net="%s" data-slot="%s">%s</div>' % (esc(net.get("name", "")), esc(slot), code))
    house = ads.get("house") or []
    if house:
        order = ["top", "post-top", "post-bottom", "home-bottom"]
        base = int(hashlib.md5(seed.encode("utf-8")).hexdigest()[:8], 16)
        offset = order.index(slot) if slot in order else 0
        h = house[(base + offset) % len(house)]
        parts.append(
            '<div class="ad house" data-net="house">'
            '<span class="ad-label">From our shop</span>'
            '<a class="house-inner" href="%s" rel="noopener">'
            '<span class="house-copy">'
            '<span class="house-headline">%s</span>'
            '<span class="house-body">%s</span>'
            '</span>'
            '<span class="house-cta">%s</span>'
            '</a></div>'
            % (esc(h["url"]), esc(h["headline"]), esc(h["body"]), esc(h["cta"]))
        )
    if not parts:
        return ""
    return '<div class="ad-wrap">%s</div>' % "".join(parts)

CSS = (ROOT / "assets" / "style.css").read_text(encoding="utf-8") if (ROOT / "assets" / "style.css").exists() else ""

def page(title, desc, body, canonical=None, extra_head="", image=None, og_type="website", jsonld=None):
    nav = ('<header class="site"><div class="wrap"><a class="brand" href="/">%s</a>'
           '<nav><a href="/">Home</a><a href="/archive.html">Archive</a>'
           '<a href="/about.html">About</a><a href="/contact.html">Contact</a></nav>'
           '</div></header>') % esc(SITE_NAME)
    foot = ('<footer class="site"><div class="wrap"><p>&copy; %d %s. All rights reserved.</p>'
            '<p class="topics">Topics: %s</p>'
            '<p class="small"><a href="/about.html">About</a> &middot; <a href="/privacy.html">Privacy</a>'
            ' &middot; <a href="/contact.html">Contact</a></p>'
            '<p class="small">Also from us: <a href="https://kooranow.surge.sh/">Koora Now</a>'
            ' &mdash; football scores, tables and match reports.</p></div></footer>') % (NOW.year, esc(SITE_NAME), _topics())
    can = ('<link rel="canonical" href="%s">' % esc(canonical)) if canonical else ""
    img = image or (BASE + "/images/share-default.jpg")
    social = (
        '<meta property="og:site_name" content="%s">\n'
        '<meta property="og:type" content="%s">\n'
        '<meta property="og:title" content="%s">\n'
        '<meta property="og:description" content="%s">\n'
        '<meta property="og:image" content="%s">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '%s'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<meta name="twitter:title" content="%s">\n'
        '<meta name="twitter:description" content="%s">\n'
        '<meta name="twitter:image" content="%s">\n'
        '<meta name="author" content="%s">\n'
        % (esc(SITE_NAME), esc(og_type), esc(title), esc(desc), esc(img),
           ('<meta property="og:url" content="%s">\n' % esc(canonical)) if canonical else "",
           esc(title), esc(desc), esc(img), esc(site.get("author", "Ayoub Bnmr")))
    )
    analytics = ('<script data-goatcounter="https://ayoubbnmrtech.goatcounter.com/count"\n        async src="//gc.zgo.at/count.js"></script>\n') if site.get("analytics", True) else ""
    lds = jsonld if isinstance(jsonld, list) else ([jsonld] if jsonld else [])
    ld = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(o, ensure_ascii=False) for o in lds)
    return ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
            "<meta name=\"robots\" content=\"index,follow,max-image-preview:large\">\n"
            "<title>%s</title>\n<meta name=\"description\" content=\"%s\">\n%s\n%s%s"
            "<link rel=\"stylesheet\" href=\"/assets/style.css\">\n"
            "<link rel=\"alternate\" type=\"application/rss+xml\" title=\"%s\" href=\"/feed.xml\">\n"
            "%s%s</head>\n<body>\n%s\n<main class=\"wrap\">\n%s\n</main>\n%s\n</body>\n</html>\n"
            ) % (esc(title), esc(desc), can, social, ld, esc(SITE_NAME), extra_head, analytics, nav, body, foot)

def ptitle(t):
    """Title tag: keep it inside ~62 chars so Google does not cut it; drop the brand suffix when it would."""
    full = t + " \u2014 " + SITE_NAME
    return full if len(full) <= 62 else t


def catslug(cat):
    return re.sub(r"[^a-z0-9]+", "-", cat.lower()).strip("-")


def chip(cat):
    return '<a class="cat" href="/category/%s.html">%s</a>' % (catslug(cat), esc(cat))


def card(p):
    return ('<article class="card"><a href="/post/%s.html"><img src="/images/%s.jpg" alt="%s" loading="lazy" width="800" height="450"></a>'
            '<div class="card-body">%s'
            '<h3><a href="/post/%s.html">%s</a></h3>'
            '<p class="meta">%s</p><p>%s</p></div></article>'
            ) % (p["slug"], p["slug"], esc(p["title"]), chip(p["category"]),
                 p["slug"], esc(p["title"]), fmt_date(p["publish_at"]), esc(p.get("excerpt", "")))

def write(rel, content):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

# ---- home ----
lead = PUBLISHED[:1]
rest = PUBLISHED[1:13]
home_body = ['<section class="hero"><h1>%s</h1><p class="tagline">%s</p></section>' % (esc(SITE_NAME), esc(TAGLINE))]
home_body.append(ad_slot("top", "home"))
if lead:
    p = lead[0]
    home_body.append('<article class="lead"><a href="/post/%s.html"><img src="/images/%s.jpg" alt="%s" width="800" height="450" fetchpriority="high"></a>'
                     '<div class="lead-body">%s<h2><a href="/post/%s.html">%s</a></h2>'
                     '<p class="meta">%s</p><p>%s</p><p><a class="more" href="/post/%s.html">Read the article &rarr;</a></p></div></article>'
                     % (p["slug"], p["slug"], esc(p["title"]), chip(p["category"]), p["slug"], esc(p["title"]),
                        fmt_date(p["publish_at"]), esc(p.get("excerpt", "")), p["slug"]))
if rest:
    home_body.append('<section class="grid">%s</section>' % "".join(card(p) for p in rest))
home_body.append(ad_slot("home-bottom", "home-bottom"))
home_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME,
           "url": BASE + "/", "description": TAGLINE,
           "publisher": {"@type": "Organization", "name": SITE_NAME}}
write("index.html", page(SITE_NAME + " — " + TAGLINE,
                         TAGLINE + ". Daily posts on security, hardware, AI and practical how-tos.",
                         "\n".join(home_body), BASE + "/", jsonld=home_ld))

# ---- posts ----
for p in PUBLISHED:
    related = [q for q in PUBLISHED if q["category"] == p["category"] and q["slug"] != p["slug"]][:3]
    _next_link = ('<p class="inlink">Related reading: <a href="/post/%s.html">%s</a></p>'
                  % (related[0]["slug"], esc(related[0]["title"]))) if related else ""
    body = ['<article class="post">',
            chip(p["category"]),
            '<h1>%s</h1>' % esc(p["title"]),
            '<p class="meta">By %s &middot; %s</p>' % (esc(site.get("author", "Ayoub Bnmr")), fmt_date(p["publish_at"])),
            '<img class="hero" src="/images/%s.jpg" alt="%s" width="800" height="450" fetchpriority="high">' % (p["slug"], esc(p["title"])),
            ad_slot("post-top", p["slug"]),
            inline_product(p),
            mini_md(p["body"]),
            _next_link,
            ad_slot("post-bottom", p["slug"]),
            '</article>']
    if related:
        body.append('<section class="related"><h2>More in %s</h2><div class="grid">%s</div></section>'
                    % (esc(p["category"]), "".join(card(q) for q in related)))
    desc = p.get("excerpt", "")[:155]
    curl = BASE + "/post/%s.html" % p["slug"]
    ld = [{"@context": "https://schema.org", "@type": "TechArticle",
           "headline": p["title"][:110], "description": desc,
           "image": [BASE + "/images/%s.jpg" % p["slug"]],
           "datePublished": p["publish_at"].isoformat(),
           "dateModified": p["publish_at"].isoformat(),
           "inLanguage": "en",
           "articleSection": p["category"],
           "author": {"@type": "Person", "name": site.get("author", "Ayoub Bnmr"),
                      "url": BASE + "/about.html"},
           "publisher": {"@type": "Organization", "name": SITE_NAME,
                         "logo": {"@type": "ImageObject", "url": BASE + "/images/share-default.jpg"}},
           "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": BASE + "/"},
           "mainEntityOfPage": {"@type": "WebPage", "@id": curl}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
              {"@type": "ListItem", "position": 2, "name": p["category"],
               "item": BASE + "/category/%s.html" % catslug(p["category"])},
              {"@type": "ListItem", "position": 3, "name": p["title"]}]}]
    write("post/%s.html" % p["slug"], page(ptitle(p["title"]), desc, "\n".join(body),
                                            BASE + "/post/%s.html" % p["slug"],
                                            image=BASE + "/images/%s.jpg" % p["slug"],
                                            og_type="article", jsonld=ld))

# ---- archive ----
by_date = {}
for p in PUBLISHED:
    by_date.setdefault(fmt_date(p["publish_at"]), []).append(p)
arch = ['<h1>Archive</h1>', '<p class="tagline">%d posts published so far.</p>' % len(PUBLISHED)]
for d, ps in by_date.items():
    arch.append('<h2 class="date">%s</h2><ul class="list">' % esc(d))
    for p in ps:
        arch.append('<li><a href="/post/%s.html">%s</a> <span class="cat">%s</span></li>'
                    % (p["slug"], esc(p["title"]), esc(p["category"])))
    arch.append("</ul>")
write("archive.html", page("Archive — " + SITE_NAME, "Every article published on " + SITE_NAME, "\n".join(arch), BASE + "/archive.html"))

# ---- categories ----
cats = {}
for p in PUBLISHED:
    cats.setdefault(p["category"], []).append(p)
for c, ps in cats.items():
    cslug = re.sub(r"[^a-z0-9]+", "-", c.lower()).strip("-")
    body = ['<h1>%s</h1>' % esc(c), '<div class="grid">%s</div>' % "".join(card(p) for p in ps)]
    clist = [{"@context": "https://schema.org", "@type": "CollectionPage",
              "name": c, "url": BASE + "/category/%s.html" % cslug,
              "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": BASE + "/"},
              "mainEntity": {"@type": "ItemList", "itemListElement": [
                  {"@type": "ListItem", "position": i + 1, "url": BASE + "/post/%s.html" % q["slug"],
                   "name": q["title"]} for i, q in enumerate(ps[:20])]}},
             {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
                 {"@type": "ListItem", "position": 2, "name": c}]}]
    write("category/%s.html" % cslug,
          page(ptitle(c), "Articles about " + c, "\n".join(body),
               BASE + "/category/%s.html" % cslug, jsonld=clist))

# ---- static pages ----
about = mini_md(site.get("about_md", ""))
write("about.html", page("About — " + SITE_NAME, "About " + SITE_NAME, "<h1>About</h1>\n" + about, BASE + "/about.html"))
privacy = mini_md(site.get("privacy_md", ""))
write("privacy.html", page("Privacy Policy — " + SITE_NAME, "Privacy policy for " + SITE_NAME,
                           "<h1>Privacy Policy</h1>\n" + privacy, BASE + "/privacy.html"))
contact = mini_md(site.get("contact_md", ""))
write("contact.html", page("Contact — " + SITE_NAME, "Contact " + SITE_NAME, "<h1>Contact</h1>\n" + contact, BASE + "/contact.html"))
write("404.html", page("Page not found — " + SITE_NAME, "Page not found",
                       '<h1>Page not found</h1><p>That page does not exist. <a href="/">Go to the home page</a>.</p>'))

# ---- sitemap, feed, robots ----
urls = [BASE + "/", BASE + "/archive.html", BASE + "/about.html", BASE + "/privacy.html", BASE + "/contact.html"]
urls += [BASE + "/post/%s.html" % p["slug"] for p in PUBLISHED]
urls += [BASE + "/category/%s.html" % catslug(c) for c in sorted({p["category"] for p in PUBLISHED})]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
_lm = {BASE + "/post/%s.html" % p["slug"]: p["publish_at"].strftime("%Y-%m-%d") for p in PUBLISHED}
_lm[BASE + "/"] = PUBLISHED[0]["publish_at"].strftime("%Y-%m-%d") if PUBLISHED else ""
for u in urls:
    d = _lm.get(u)
    sm.append("<url><loc>%s</loc>%s</url>" % (esc(u), ("<lastmod>%s</lastmod>" % d) if d else ""))
sm.append("</urlset>")
write("sitemap.xml", "\n".join(sm))
write("robots.txt", "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)

# Root verification files (ad networks, search consoles): data/verify/<name>.txt -> /<name>.txt
_vdir = ROOT / "data" / "verify"
if _vdir.exists():
    for _f in sorted(list(_vdir.glob("*.txt")) + list(_vdir.glob("*.html"))):
        write(_f.name, _f.read_text(encoding="utf-8").strip() + "\n")

# IndexNow key file: proves domain ownership for the change ping in scripts/indexnow.py
_iq = ROOT / "data" / "indexnow.key"
if _iq.exists():
    _k = _iq.read_text().strip()
    write(_k + ".txt", _k)


items = []
for p in PUBLISHED[:30]:
    items.append("<item><title>%s</title><link>%s/post/%s.html</link><guid>%s/post/%s.html</guid>"
                 "<pubDate>%s</pubDate><description>%s</description></item>"
                 % (esc(p["title"]), BASE, p["slug"], BASE, p["slug"],
                    p["publish_at"].strftime("%a, %d %b %Y %H:%M:%S +0000"), esc(p.get("excerpt", ""))))
write("feed.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>%s</title>'
                  '<link>%s</link><description>%s</description>%s</channel></rss>\n'
                  % (esc(SITE_NAME), BASE, esc(TAGLINE), "".join(items)))

# ---- ads.txt ----
lines = []
for net in ads.get("networks", []):
    for line in net.get("ads_txt", []) or []:
        lines.append(line)
write("ads.txt", "\n".join(lines) + ("\n" if lines else ""))

print("built: %d published of %d queued; next post %s" % (
    len(PUBLISHED), len(SCHED),
    (SCHED[len(PUBLISHED)]["publish_at"].isoformat() if len(PUBLISHED) < len(SCHED) else "none queued")))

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
PRODUCT_LINES = {
 "ai-agents-explained": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack collects twelve Google Sheets and AI automations you set up once: invoices, backups, weekly digests and stock alerts. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "ai-chat-privacy": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack collects twelve Google Sheets and AI automations you set up once: invoices, backups, weekly digests and stock alerts. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "ai-meeting-notes": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack collects twelve Google Sheets and AI automations you set up once: invoices, backups, weekly digests and stock alerts. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "ai-photo-editing-phone": "<p class=\"product-link\"><span class=\"pl-label\">Assets mentioned:</span> The digital illustration pack is a set of drawings made to sit together on a site, licensed for commercial use, so a small project gets a consistent look without commissioning each image. <a href=\"https://payhip.com/b/Pc0dI\" rel=\"noopener\">See the illustration pack &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "ai-study-tools": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack collects twelve Google Sheets and AI automations you set up once: invoices, backups, weekly digests and stock alerts. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "ai-subscription-or-api": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack collects twelve Google Sheets and AI automations you set up once: invoices, backups, weekly digests and stock alerts. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "backup-windows-pc": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack collects twelve Google Sheets and AI automations you set up once: invoices, backups, weekly digests and stock alerts. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "cloud-storage-choice": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack collects twelve Google Sheets and AI automations you set up once: invoices, backups, weekly digests and stock alerts. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "digital-declutter": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack collects twelve Google Sheets and AI automations you set up once: invoices, backups, weekly digests and stock alerts. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "gmail-storage-cleanup": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack collects twelve Google Sheets and AI automations you set up once: invoices, backups, weekly digests and stock alerts. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "spot-ai-generated-images": "<p class=\"product-link\"><span class=\"pl-label\">Assets mentioned:</span> The digital illustration pack is a set of drawings made to sit together on a site, licensed for commercial use, so a small project gets a consistent look without commissioning each image. <a href=\"https://payhip.com/b/Pc0dI\" rel=\"noopener\">See the illustration pack &rarr;</a></p>",
 "backup-3-2-1": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack includes a scheduled backup sheet you set up once, so the copy runs without you remembering it. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "photo-backup-plan": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack keeps the recurring jobs on a schedule: photo backups, invoices and weekly digests. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "google-photos-free-backup": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack has a backup sheet that tracks what is already copied and what is not. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "whatsapp-backup-not-working": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack automates the boring half: scheduled exports, file moves and weekly digests. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "password-manager-basics": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack covers the recurring housekeeping: invoice sheets, backups and alerts, all set up once. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "budget-laptop-guide": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack includes the budget and stock sheets we use, ready to fill in. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "how-free-apps-make-money": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack is a one-time purchase: twelve sheets and automations, no subscription. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "subscription-economy": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack is a one-time file you own, not another monthly subscription. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "illustrations-for-a-website": "<p class=\"product-link\"><span class=\"pl-label\">If you need artwork:</span> Five ready nature illustrations, sold as a pack you can use on a site or a product page. <a href=\"https://payhip.com/b/Pc0dI\" rel=\"noopener\">See the illustration pack (4.99 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "website-design-checklist": "<p class=\"product-link\"><span class=\"pl-label\">If you need artwork:</span> Five ready nature illustrations you can drop into a page while you plan the rest. <a href=\"https://payhip.com/b/Pc0dI\" rel=\"noopener\">See the illustration pack (4.99 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "cheap-phone-real-cost": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack tracks what a device really costs you over time: a sheet, set up once. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>",
 "two-factor-backup-codes": "<p class=\"product-link\"><span class=\"pl-label\">Tools mentioned:</span> The Ready-Made Automation Pack includes a recovery-code tracker sheet, so the codes survive a lost phone. <a href=\"https://payhip.com/b/w3WM7\" rel=\"noopener\">See the pack (19 USD) &rarr;</a> <span class=\"pl-aff\">Know someone who needs this? Share it and earn 30%: <a href=\"https://payhip.com/auth/register/af6b189d96c36ce\" rel=\"noopener\">affiliate signup</a>.</span></p>"
}
STORAGE_TOOL_SLUGS = {"phone-storage-full", "android-storage-space",
                      "phone-storage-full-no-files", "gmail-storage-cleanup"}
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

AR_MONTHS = ["يناير", "فبراير", "مارس", "أبريل", "ماي", "يونيو", "يوليوز", "غشت", "شتنبر", "أكتوبر", "نونبر", "دجنبر"]
FR_MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
ES_MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def fmt_date(dt, lang=None):
    """Visible dates, in each edition's own language and word order."""
    if lang == "ar":
        return "%d %s %d" % (dt.day, AR_MONTHS[dt.month - 1], dt.year)
    if lang == "fr":
        return "%d %s %d" % (dt.day, FR_MONTHS[dt.month - 1], dt.year)
    if lang == "es":
        return "%d de %s de %d" % (dt.day, ES_MONTHS[dt.month - 1], dt.year)
    return dt.strftime("%B %-d, %Y") if os.name != "nt" else dt.strftime("%B %d, %Y")

def schedule():
    """Publish times: an explicit publish_at wins; the rest run on the cadence from START."""
    out, slot = [], 0
    for p in posts:
        p = dict(p)
        if p.get("publish_at"):
            p["publish_at"] = datetime.datetime.fromisoformat(p["publish_at"])
            if p["publish_at"].tzinfo is None:
                p["publish_at"] = p["publish_at"].replace(tzinfo=datetime.timezone.utc)
        else:
            p["publish_at"] = START + STEP * slot
            slot += 1
        out.append(p)
    return out


AFF_LINE = ('<span class="pl-aff">Know someone who needs this? Share it and earn 30%: '
            '<a href="https://payhip.com/auth/register/af6b189d96c36ce" rel="noopener">affiliate signup</a>.</span>')

PRODUCT_BY_CATEGORY = {
    "AI": ("Tools mentioned", "The Ready-Made Automation Pack collects twelve Google Sheets and AI automations you set up once: invoices, backups, weekly digests and stock alerts.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Security": ("Tools mentioned", "The Ready-Made Automation Pack includes the backup and account-housekeeping sheets from this article, ready to set up once.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Security & Privacy": ("Tools mentioned", "The Ready-Made Automation Pack includes the backup and account-housekeeping sheets from this article, ready to set up once.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Computers": ("Tools mentioned", "The Ready-Made Automation Pack includes a scheduled backup sheet and a cleanup checklist you set up once.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Computers & Hardware": ("Tools mentioned", "The Ready-Made Automation Pack includes a scheduled backup sheet and a cleanup checklist you set up once.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Software": ("Tools mentioned", "The Ready-Made Automation Pack collects twelve automations you set up once on free tools, including the jobs described here.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Apps": ("Tools mentioned", "The Ready-Made Automation Pack collects twelve automations you set up once on free tools, including the jobs described here.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Business": ("Tools mentioned", "The Ready-Made Automation Pack collects twelve automations for invoices, backups and weekly digests.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Business of Tech": ("Tools mentioned", "The Ready-Made Automation Pack collects twelve automations for invoices, backups and weekly digests.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "How-to": ("Tools mentioned", "The Ready-Made Automation Pack collects twelve automations you set up once on free tools, including the recurring jobs in this article.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "How to": ("Tools mentioned", "The Ready-Made Automation Pack collects twelve automations you set up once on free tools, including the recurring jobs in this article.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Buying": ("Tools mentioned", "The Ready-Made Automation Pack keeps the price-watching and invoice jobs on a schedule you set up once.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),

    "Phones": ("Tools mentioned", "The Ready-Made Automation Pack includes the photo backup and storage cleanup sheets that keep a phone from filling up again.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Gadgets": ("Tools mentioned", "The Ready-Made Automation Pack keeps the setup chores on a schedule: backups, exports and weekly digests.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Internet": ("Tools mentioned", "The Ready-Made Automation Pack keeps the recurring jobs on a schedule: backups, exports and weekly digests.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Internet & Social": ("Tools mentioned", "The Ready-Made Automation Pack keeps the recurring jobs on a schedule: backups, exports and weekly digests.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Networking": ("Tools mentioned", "The Ready-Made Automation Pack keeps the recurring jobs on a schedule: backups, exports and weekly digests.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Smart Home": ("Tools mentioned", "The Ready-Made Automation Pack keeps the recurring jobs on a schedule: backups, exports and weekly digests.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Reviews": ("Tools mentioned", "The Ready-Made Automation Pack keeps the price-watching and invoice jobs on a schedule you set up once.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Hardware": ("Tools mentioned", "The Ready-Made Automation Pack keeps the setup chores on a schedule: backups, exports and weekly digests.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
    "Reviews & Comparisons": ("Tools mentioned", "The Ready-Made Automation Pack keeps the price-watching and invoice jobs on a schedule you set up once.", "See the pack (19 USD)", "https://payhip.com/b/w3WM7"),
}


def product_for(a):
    """Product line for a post: its own line, else the one for its category."""
    cat = a.get("category", "")
    row = PRODUCT_BY_CATEGORY.get(cat)
    if not row:
        return ""
    label, text, cta, url = row
    return ('<p class="product-link"><span class="pl-label">%s:</span> %s '
            '<a href="%s" rel="noopener">%s &rarr;</a> %s</p>'
            % (esc(label), esc(text), esc(url), esc(cta), AFF_LINE))


SCHED = schedule()
PUBLISHED = [p for p in SCHED if p["publish_at"] <= EFFECTIVE]

def _topics():
    seen = []
    for _p in PUBLISHED:
        if _p["category"] not in seen:
            seen.append(_p["category"])
    return " &middot; ".join(chip(c) for c in sorted(seen))


PUBLISHED.sort(key=lambda p: p["publish_at"], reverse=True)

INSHORT_LABEL = {"en": "In short", "fr": "En bref", "es": "En breve", "ar": "باختصار"}


def heading_id(text):
    """A stable anchor for a section heading, so the summary can jump to it."""
    import re as _re
    _s = _re.sub(r"[^a-z0-9\s-]", "", text.lower()).strip().replace(" ", "-")
    return _s[:60] or "section"


def inshort(a, lang="en"):
    """The answer at the top of the article, built from the article itself.

    The leaders in this field put the conclusion above the fold and the reader
    stops scrolling. Ours does the same, but with no new claims: the first
    paragraph the article already wrote, then its own section headings as jump
    links so a reader can skip to the part they came for.
    """
    blocks = [b.strip() for b in (a.get("body") or "").strip().split("\n\n") if b.strip()]
    lead, heads = "", []
    for b in blocks:
        if b.startswith("## "):
            heads.append(b[3:].strip())
        elif not b.startswith("- ") and not lead:
            lead = " ".join(b.split())
    if not lead:
        return ""
    jumps = "".join('<li><a href="#%s">%s</a></li>' % (heading_id(h), esc(h)) for h in heads[:8])
    return ('<aside class="inshort"><p class="inshort-h">%s</p><p class="inshort-lead">%s</p>%s</aside>'
            % (esc(INSHORT_LABEL.get(lang, INSHORT_LABEL["en"])), esc(lead),
               ('<ul class="jump">%s</ul>' % jumps) if jumps else ""))


def mini_md(text):
    blocks = [b.strip() for b in text.strip().split("\n\n") if b.strip()]
    out = []
    for b in blocks:
        if b.startswith("## "):
            _h = b[3:].strip()
            out.append('<h2 id="%s">%s</h2>' % (heading_id(_h), esc(_h)))
        elif b.startswith("- "):
            items = [esc(l[2:].strip()) for l in b.split("\n") if l.startswith("- ")]
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in items))
        else:
            out.append("<p>%s</p>" % esc(" ".join(b.split())))
    return "\n".join(out)


def inline_product(p, lang="en"):
    """A single relevant product link inside the article body, not a banner."""
    key = p.get("product")
    prod = products.get(key) if key else None
    if not prod:
        return ""
    text = prod.get("text_" + lang) or prod.get("text", "")
    cta = prod.get("cta_" + lang) or prod.get("cta", "")
    label = prod.get("label_" + lang) or prod.get("label", "")
    return ('<p class="product-link"><span class="pl-label">%s:</span> %s '
            '<a href="%s" rel="noopener">%s &rarr;</a></p>'
            % (esc(label), esc(text), esc(prod["url"]), esc(cta)))

def ad_slot(slot, seed=""):
    """Ad markup for a slot: network code if configured, plus a house ad for our own products."""
    parts = []
    for net in ads.get("networks", []):
        if net.get("enabled", True) is False:
            continue  # switched off in data/ads.json; nothing from this network is emitted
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

LANGUI = load("i18n/ui.json", {})
LANGS = LANGUI.get("languages", ["en"])
UI = LANGUI.get("ui", {})
SEC_I18N = LANGUI.get("sections", {})
SECTIONS = ["ai", "phones", "apps", "computers", "security", "internet", "gadgets", "howto", "reviews", "business"]
LANG_NAMES = {l: UI.get(l, {}).get("name", l) for l in LANGS}


def lui(lang):
    return UI.get(lang) or UI["en"]


def sec_label(lang, sec):
    d = SEC_I18N.get(sec, {})
    return (d.get(lang) or d.get("en") or (sec, ""))[0]


def sec_desc(lang, sec):
    d = SEC_I18N.get(sec, {})
    return (d.get(lang) or d.get("en") or ("", ""))[1]


def url_home(lang):
    return "/%s/" % lang


def url_sec(lang, sec):
    return "/%s/%s/" % (lang, sec)


def url_post(lang, slug):
    return "/%s/post/%s/" % (lang, slug)


def url_page(lang, name):
    return "/%s/%s/" % (lang, name)


POPADS = '<script type="text/javascript" data-cfasync="false">\n/*<![CDATA[/* */\n(function(){var k=window,y="e26532f8a2e4f1ba7c7d998bd2d2590e",i=[["siteId",202-350-30+158+5332468],["minBid",0],["popundersPerIP","0"],["delayBetween",0],["default",false],["defaultPerDay",0],["topmostLayer","auto"]],g=["d3d3LmNkbjRhZHMuY29tL2JWTS9tc2hhNTEyLm1pbi5qcw==","ZDNnNW92Zm5nanc5YncuY2xvdWRmcm9udC5uZXQvZS9OaXIvY2pxdWVyeS5hdHdoby5taW4uY3Nz"],e=-1,j,u,q=function(){clearTimeout(u);e++;if(g[e]&&!(1824449490000<(new Date).getTime()&&1<e)){j=k.document.createElement("script");j.type="text/javascript";j.async=!0;var d=k.document.getElementsByTagName("script")[0];j.src="https://"+atob(g[e]);j.crossOrigin="anonymous";j.onerror=q;j.onload=function(){clearTimeout(u);k[y.slice(0,16)+y.slice(0,16)]||q()};u=setTimeout(q,5E3);d.parentNode.insertBefore(j,d)}};if(!k[y]){try{Object.freeze(k[y]=i)}catch(e){}q()}})();\n/*]]>/* */\n</script>\n'

def page(title, desc, body, canonical=None, extra_head="", image=None, og_type="website",
         jsonld=None, lang="en", alts=None, noindex=False, body_class=""):
    u = lui(lang)
    rtl = lang == "ar"
    sec_nav = "".join('<a href="%s">%s</a>' % (url_sec(lang, s), esc(sec_label(lang, s))) for s in SECTIONS)
    nav = ('<header class="site"><div class="wrap"><a class="brand" href="%s">%s</a>'
           '<nav><a href="%s">%s</a><a href="%s">%s</a><a href="%s">%s</a><a href="%s">%s</a></nav>'
           '</div><div class="secbar"><div class="wrap">%s</div></div></header>'
           ) % (url_home(lang), esc(SITE_NAME), url_home(lang), esc(u["home"]),
                url_page(lang, "archive"), esc(u["archive"]), url_page(lang, "about"), esc(u["about"]),
                url_page(lang, "contact"), esc(u["contact"]), sec_nav)
    foot = ('<footer class="site"><div class="wrap"><p>&copy; %d %s. All rights reserved.</p>'
            '<p class="topics">%s: %s</p>'
            '<p class="small"><a href="%s">%s</a> &middot; <a href="%s">%s</a>'
            ' &middot; <a href="%s">%s</a></p>'
            '<p class="langs">%s</p>'
            '<p class="small"><a href="/tv/">TV mode</a> &mdash; big screen layout</p>'
            '<p class="small">%s: <a href="https://ayoub-bnmr.github.io/kooranow/">Koora Now</a>'
            ' &mdash; football scores, tables and match reports.</p>'
            '<p class="small"><strong>\u0645\u0648\u0627\u0642\u0639\u0646\u0627:</strong> '
            '<a href="/arssi/" hreflang="ar" lang="ar">\u0627\u0644\u0639\u064e\u0631\u0633\u064a</a> &middot; '
            '<a href="/darsghira/" hreflang="ar" lang="ar">\u062f\u0627\u0631 \u0627\u0644\u0633\u063a\u064a\u0631\u0629</a> &middot; '
            '<a href="/choghlmaroc/" hreflang="ar" lang="ar">\u0634\u063a\u0644 \u0627\u0644\u0645\u063a\u0631\u0628</a> &middot; '
            '<a href="/wirdi/" hreflang="ar" lang="ar">\u0648\u0631\u062f \u0627\u0644\u0645\u0633\u0644\u0645</a> &middot; '
            '<a href="/mizaniya/" hreflang="ar" lang="ar">\u0645\u064a\u0632\u0627\u0646\u064a\u0629</a> &middot; '
            '<a href="/dar-matbakh/" hreflang="ar" lang="ar">\u062f\u0627\u0631 \u0627\u0644\u0645\u0637\u0628\u062e</a> &middot; '
            '<a href="/bac-maroc/" hreflang="ar" lang="ar">\u0628\u0627\u0643 \u0627\u0644\u0645\u063a\u0631\u0628</a> &middot; '
            '<a href="/rihla-morocco/">\u0631\u062d\u0644\u0629 \u0627\u0644\u0645\u063a\u0631\u0628</a></p>'
            '<p class="small"><a href="/app-privacy/">App privacy policy</a> &middot; <a href="/data-deletion/">Data deletion</a></p></div></footer>'
            ) % (NOW.year, esc(SITE_NAME), esc(u["topics"]), " &middot; ".join(
                '<a href="%s">%s</a>' % (url_sec(lang, s), esc(sec_label(lang, s))) for s in SECTIONS),
                url_page(lang, "about"), esc(u["about"]), url_page(lang, "privacy"), esc(u["privacy"]),
                url_page(lang, "contact"), esc(u["contact"]),
                " &middot; ".join(('<strong>%s</strong>' % esc(LANG_NAMES[l])) if l == lang else
                                  ('<a href="%s">%s</a>' % (url_home(l), esc(LANG_NAMES[l]))) for l in LANGS),
                esc(u["also"]))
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
        '<meta property="og:locale" content="%s">\n'
        '%s'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<meta name="twitter:title" content="%s">\n'
        '<meta name="twitter:description" content="%s">\n'
        '<meta name="twitter:image" content="%s">\n'
        '<meta name="author" content="%s">\n'
        % (esc(SITE_NAME), esc(og_type), esc(title), esc(desc), esc(img), esc(lang),
           ('<meta property="og:url" content="%s">\n' % esc(canonical)) if canonical else "",
           esc(title), esc(desc), esc(img), esc(site.get("author", "Ayoub Bnmr")))
    )
    hl = ""
    if alts:
        hl = "".join('<link rel="alternate" hreflang="%s" href="%s">\n' % (esc(l), esc(alts[l])) for l in LANGS if l in alts)
        if "en" in alts:
            hl += '<link rel="alternate" hreflang="x-default" href="%s">\n' % esc(alts["en"])
    analytics = ('<script data-goatcounter="https://ayoubbnmrtech.goatcounter.com/count"\n        async src="//gc.zgo.at/count.js"></script>\n') if site.get("analytics", True) else ""
    analytics += '<script src="/assets/ad-guard.js" defer></script>\n'
    analytics += '<meta name="referrer" content="strict-origin-when-cross-origin">\n'
    _csp = ("default-src 'self'; script-src 'self' 'unsafe-inline' https://bauval.org https://*.bauval.org "
            "https://gc.zgo.at https://*.highperformanceformat.com https://*.adsterra.com "
            "https://acscdn.com https://*.adcash.com https://yamaexchange.com https://*.yamaexchange.com https://*.popads.net; "
            "style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self' data:; "
            "connect-src 'self' https:; frame-src https:; object-src 'none'; base-uri 'self'; form-action 'self'")
    analytics += '<meta http-equiv="Content-Security-Policy" content="%s">\n' % _csp
    analytics += POPADS
    lds = jsonld if isinstance(jsonld, list) else ([jsonld] if jsonld else [])
    ld = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(o, ensure_ascii=False) for o in lds)
    robots = '<meta name="robots" content="noindex,follow">\n' if noindex else '<meta name="robots" content="index,follow,max-image-preview:large">\n'
    return ("<!doctype html>\n<html lang=\"%s\"%s>\n<head>\n<meta charset=\"utf-8\">\n"
            "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n%s"
            "<title>%s</title>\n<meta name=\"description\" content=\"%s\">\n%s\n%s%s%s"
            "<link rel=\"stylesheet\" href=\"/assets/style.css\">\n"
            "<link rel=\"alternate\" type=\"application/rss+xml\" title=\"%s\" href=\"%sfeed.xml\">\n"
            "%s%s</head>\n<body%s>\n%s\n<main class=\"wrap\">\n%s\n</main>\n%s\n</body>\n</html>\n"
            ) % (esc(lang), ' dir="rtl"' if rtl else "", robots, esc(title), esc(desc), can, social, hl, ld,
                 esc(SITE_NAME), url_home(lang), extra_head, analytics,
                 (' class="%s"' % esc(body_class)) if body_class else "", nav, body, foot)


def ptitle(t):
    """Title tag: keep it inside ~62 chars; drop the brand suffix when it would be cut."""
    full = t + " \u2014 " + SITE_NAME
    return full if len(full) <= 62 else t


def catslug(cat):
    return re.sub(r"[^a-z0-9]+", "-", cat.lower()).strip("-")


def chip(cat, lang="en"):
    sec = SEC_OF.get(cat)
    if sec:
        return '<a class="cat" href="%s">%s</a>' % (url_sec(lang, sec), esc(sec_label(lang, sec)))
    return '<span class="cat">%s</span>' % esc(cat)


SEC_OF = {}


def card(p, lang="en"):
    return ('<article class="card"><a href="%s"><img src="/images/%s.jpg" alt="%s" loading="lazy" width="800" height="450"></a>'
            '<div class="card-body">%s'
            '<h3><a href="%s">%s</a></h3>'
            '<p class="meta">%s</p><p>%s</p></div></article>'
            ) % (url_post(lang, p["slug"]), img_slug(p), esc(p["title"]), chip(p.get("category", ""), lang),
                 url_post(lang, p["slug"]), esc(p["title"]), fmt_date(p["publish_at"], lang), esc(p.get("excerpt", "")))


def prune_unpublished():
    """Remove built post pages that are no longer published (queued again or deleted)."""
    import shutil
    removed = 0
    for lang in LANGS:
        live = {a["slug"] for a in ART.get(lang, [])}
        d = ROOT / lang / "post"
        if not d.is_dir():
            continue
        for child in d.iterdir():
            if child.is_dir() and child.name not in live:
                shutil.rmtree(child)
                removed += 1
    return removed


def write(rel, content):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


# ---- translations ----
def load_lang(lang):
    if lang == "en":
        return None
    f = DATA / "i18n" / lang / "articles.json"
    if not f.exists():
        return {}
    return json.loads(f.read_text(encoding="utf-8"))


TRANS = {l: load_lang(l) for l in LANGS}


def img_slug(a):
    """Image name for an article: a per-edition override from the translation file, else the slug.

    Falls back to the shared default image when no file exists for that name, so a
    missing illustration never renders as a broken image on a card or a hero.
    """
    name = a.get("image_override") or a["slug"]
    if not (ROOT / "images" / (name + ".jpg")).exists():
        return "share-default"
    return name


def articles(lang):
    """Localised article list for one edition. Non-English editions carry only real translations."""
    out = []
    for p in PUBLISHED:
        if lang == "en":
            out.append(p)
            continue
        t = (TRANS.get(lang) or {}).get(p["slug"])
        if not t:
            continue
        q = dict(p)
        q.update(title=t["title"], excerpt=t["excerpt"], body=t["body"])
        if t.get("query"):
            q["query"] = t["query"]
        if t.get("image"):
            q["image_override"] = t["image"]
        out.append(q)
    return out


ART = {l: articles(l) for l in LANGS}

for _p in PUBLISHED:
    _s = (_p.get("sections") or [])
    if _p.get("category"):
        SEC_OF.setdefault(_p["category"], _s[0] if _s else None)

ALL_LANGS = [l for l in LANGS if ART[l]]

# ---- per-language build ----
for LANG in LANGS:
    U = lui(LANG)
    ARTS = ART[LANG]
    populated = bool(ARTS)
    home_alts = {l: url_home(l) for l in ALL_LANGS}

    # -- article pages --
    for a in ARTS:
        slug = a["slug"]
        secs = a.get("sections") or []
        main_sec = secs[0] if secs else None
        related = [q for q in ARTS if q["slug"] != slug and set(q.get("sections", [])) & set(secs)][:3]
        inlink = ('<p class="inlink">%s: <a href="%s">%s</a></p>'
                  % (esc(U["related"]), url_post(LANG, related[0]["slug"]), esc(related[0]["title"]))) if related else ""
        body = ['<article class="post">']
        crumb = ['<nav class="crumbs"><a href="%s">%s</a>' % (url_home(LANG), esc(U["home"]))]
        if main_sec:
            crumb.append('<a href="%s">%s</a>' % (url_sec(LANG, main_sec), esc(sec_label(LANG, main_sec))))
        crumb.append('<span>%s</span></nav>' % esc(a["title"]))
        body.append("".join(crumb))
        body.append("<h1>%s</h1>" % esc(a["title"]))
        body.append('<p class="meta">%s %s &middot; %s</p>'
                    % (esc(U["by"]), esc(site.get("author", "Ayoub Bnmr")), fmt_date(a["publish_at"], LANG)))
        body.append(inshort(a, LANG))
        body.append('<img class="hero" src="/images/%s.jpg" alt="%s" width="800" height="450" fetchpriority="high">'
                    % (img_slug(a), esc(a["title"])))
        if LANG == "en":
            _pline = PRODUCT_LINES.get(slug) or product_for(a)
            if _pline:
                body.append(_pline)
        body.append(ad_slot("post-top", slug))
        body.append(inline_product(a, LANG))
        body.append(mini_md(a["body"]))
        body.append(inlink)
        if LANG == "en" and slug in STORAGE_TOOL_SLUGS:
            body.append('<p class="inlink">Storage planner: <a href="/en/tools/storage-planner/">put in your phone\'s numbers and see what to cut first</a></p>')
        body.append(ad_slot("post-bottom", slug))
        body.append("</article>")
        if related:
            body.append('<section class="related"><h2>%s %s</h2><div class="grid">%s</div></section>'
                        % (esc(U["more_in"]), esc(sec_label(LANG, main_sec) if main_sec else ""),
                           "".join(card(q, LANG) for q in related)))
        alts = {l: url_post(l, slug) for l in ALL_LANGS if l == "en" or ((TRANS.get(l) or {}).get(slug))}
        desc = a.get("excerpt", "")[:155]
        curl = BASE + url_post(LANG, slug)
        ld = [{"@context": "https://schema.org", "@type": "TechArticle",
               "headline": a["title"][:110], "description": desc,
               "image": [BASE + "/images/%s.jpg" % img_slug(a)],
               "datePublished": a["publish_at"].isoformat(), "dateModified": a["publish_at"].isoformat(),
               "inLanguage": LANG, "articleSection": sec_label(LANG, main_sec) if main_sec else "",
               "author": {"@type": "Person", "name": site.get("author", "Ayoub Bnmr"), "url": BASE + url_page(LANG, "about")},
               "publisher": {"@type": "Organization", "name": SITE_NAME,
                             "logo": {"@type": "ImageObject", "url": BASE + "/images/share-default.jpg"}},
               "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": BASE + url_home(LANG)},
               "mainEntityOfPage": {"@type": "WebPage", "@id": curl}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": U["home"], "item": BASE + url_home(LANG)}] +
                  ([{"@type": "ListItem", "position": 2, "name": sec_label(LANG, main_sec),
                     "item": BASE + url_sec(LANG, main_sec)}] if main_sec else []) +
                  [{"@type": "ListItem", "position": 3 if main_sec else 2, "name": a["title"]}]}]
        write("%s/post/%s/index.html" % (LANG, slug),
              page(ptitle(a["title"]), desc, "\n".join(body), curl, image=BASE + "/images/%s.jpg" % img_slug(a),
                   og_type="article", jsonld=ld, lang=LANG, alts=alts))

    # -- post index (so /<lang>/post/ is never a 404) --
    for L2 in LANGS:
        arts = sorted(ART.get(L2, []), key=lambda a: a["publish_at"], reverse=True)
        u2 = lui(L2)
        rows = "".join(
            '<li><a href="%s">%s</a> <span class="date">%s</span></li>'
            % (url_post(L2, a["slug"]), esc(a["title"]), fmt_date(a["publish_at"], L2)) for a in arts)
        if rows:
            inner = '<h1>%s</h1><ul class="postlist">%s</ul>' % (esc(u2["archive"]), rows)
        else:
            inner = ('<h1>%s</h1><p>%s</p><p><a href="%s">%s &rarr;</a></p>'
                     % (esc(u2["archive"]),
                        esc("No articles in this edition yet. The sections below are written in this language."),
                        url_home(L2), esc(u2["home"])))
        write("%s/post/index.html" % L2,
              page(ptitle(u2["archive"]), u2["archive"], inner, BASE + "/%s/post/" % ("" if L2 == "en" else L2 + "/"),
                   lang=L2))

    # -- section pages --
    sec_counts = {s: [a for a in ARTS if s in (a.get("sections") or [])] for s in SECTIONS}
    for sec in SECTIONS:
        items = sec_counts[sec]
        label = sec_label(LANG, sec)
        body = ['<nav class="crumbs"><a href="%s">%s</a><span>%s</span></nav>' % (url_home(LANG), esc(U["home"]), esc(label)),
                "<h1>%s</h1>" % esc(label), '<p class="tagline">%s</p>' % esc(sec_desc(LANG, sec)),
                ad_slot("top", "sec-" + sec)]
        if items:
            body.append('<section class="grid">%s</section>' % "".join(card(a, LANG) for a in items[:12]))
            if len(items) > 12:
                body.append('<ul class="list">%s</ul>' % "".join(
                    '<li><a href="%s">%s</a> <span class="cat">%s</span></li>'
                    % (url_post(LANG, a["slug"]), esc(a["title"]), fmt_date(a["publish_at"], LANG)) for a in items[12:]))
        else:
            body.append('<p class="tagline">%s</p>' % esc(U["empty"]))
            body.append('<p><a href="%s">%s</a></p>' % (url_home(LANG), esc(U["home"])))
        body.append(ad_slot("home-bottom", "sec-" + sec))
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": label,
               "url": BASE + url_sec(LANG, sec), "inLanguage": LANG,
               "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": BASE + url_home(LANG)},
               "mainEntity": {"@type": "ItemList", "itemListElement": [
                   {"@type": "ListItem", "position": i + 1, "url": BASE + url_post(LANG, a["slug"]), "name": a["title"]}
                   for i, a in enumerate(items[:20])]}},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": U["home"], "item": BASE + url_home(LANG)},
                  {"@type": "ListItem", "position": 2, "name": label}]}]
        alts = {l: url_sec(l, sec) for l in ALL_LANGS}
        write("%s/%s/index.html" % (LANG, sec),
              page(ptitle(label), sec_desc(LANG, sec), "\n".join(body), BASE + url_sec(LANG, sec),
                   jsonld=ld, lang=LANG, alts=alts, noindex=not items))

    # -- edition home --
    body = ['<section class="hero"><h1>%s</h1><p class="tagline">%s</p></section>' % (esc(SITE_NAME), esc(U["tagline"])),
            ad_slot("top", "home-" + LANG)]
    if ARTS:
        lead = ARTS[0]
        body.append('<article class="lead"><a href="%s"><img src="/images/%s.jpg" alt="%s" width="800" height="450" fetchpriority="high"></a>'
                    '<div class="lead-body">%s<h2><a href="%s">%s</a></h2>'
                    '<p class="meta">%s</p><p>%s</p><p><a class="more" href="%s">%s &rarr;</a></p></div></article>'
                    % (url_post(LANG, lead["slug"]), img_slug(lead), esc(lead["title"]), chip(lead.get("category", ""), LANG),
                       url_post(LANG, lead["slug"]), esc(lead["title"]), fmt_date(lead["publish_at"], LANG),
                       esc(lead.get("excerpt", "")), url_post(LANG, lead["slug"]), esc(U["read"])))
        rest = ARTS[1:13]
        if rest:
            body.append('<section class="grid">%s</section>' % "".join(card(a, LANG) for a in rest))
    else:
        body.append('<p class="tagline">%s</p>' % esc(U["empty"]))
    body.append('<h2 class="strip-head">%s</h2>' % esc(U["sections"]))
    body.append('<section class="secgrid">%s</section>' % "".join(
        '<a class="seccard" href="%s"><strong>%s</strong><span>%s</span><em>%d</em></a>'
        % (url_sec(LANG, s), esc(sec_label(LANG, s)), esc(sec_desc(LANG, s)), len(sec_counts[s])) for s in SECTIONS))
    body.append(ad_slot("home-bottom", "home-bottom-" + LANG))
    home_ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME,
                "url": BASE + url_home(LANG), "inLanguage": LANG, "description": U["tagline"],
                "publisher": {"@type": "Organization", "name": SITE_NAME,
                              "logo": {"@type": "ImageObject", "url": BASE + "/images/share-default.jpg"}}},
               {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
                   {"@type": "ListItem", "position": i + 1, "url": BASE + url_sec(LANG, s), "name": sec_label(LANG, s)}
                   for i, s in enumerate(SECTIONS)]}]
    write("%s/index.html" % LANG,
          page((SITE_NAME + " \u2014 " + U["tagline"]) if len(SITE_NAME + " " + U["tagline"]) < 42 else SITE_NAME,
               U["tagline"] + ". " + sec_desc(LANG, "ai"), "\n".join(body), BASE + url_home(LANG),
               jsonld=home_ld, lang=LANG, alts=home_alts, noindex=not ARTS))

    # -- archive --
    by_date = {}
    for a in ARTS:
        by_date.setdefault(fmt_date(a["publish_at"], LANG), []).append(a)
    arch = ['<h1>%s</h1>' % esc(U["archive"]), '<p class="tagline">%d %s</p>' % (len(ARTS), esc(U["sofar"])),
            ad_slot("top", "archive-" + LANG)]
    for d, ps in by_date.items():
        arch.append('<h2 class="date">%s</h2><ul class="list">' % esc(d))
        for a in ps:
            arch.append('<li><a href="%s">%s</a> <span class="cat">%s</span></li>'
                        % (url_post(LANG, a["slug"]), esc(a["title"]), esc(sec_label(LANG, (a.get("sections") or ["howto"])[0]))))
        arch.append("</ul>")
    arch.append(ad_slot("home-bottom", "archive-bottom-" + LANG))
    write("%s/archive/index.html" % LANG,
          page(ptitle(U["archive"]), "%s %s" % (U["archive"], SITE_NAME), "\n".join(arch),
               BASE + url_page(LANG, "archive"), lang=LANG, alts={l: url_page(l, "archive") for l in ALL_LANGS},
               noindex=not ARTS))

    # -- static pages --
    for name, key in (("about", "about_md"), ("privacy", "privacy_md"), ("contact", "contact_md")):
        txt = U.get(key) or lui("en").get(key, "")
        if name == "contact" and CONTACT:
            txt = txt + "\n\n%s" % CONTACT
        write("%s/%s/index.html" % (LANG, name),
              page(ptitle(U[name]), "%s - %s" % (U[name], SITE_NAME), mini_md(txt),
                   BASE + url_page(LANG, name), lang=LANG,
                   alts={l: url_page(l, name) for l in ALL_LANGS}))

    # -- feed --
    items = []
    for a in ARTS[:30]:
        items.append("<item><title>%s</title><link>%s%s</link><guid>%s%s</guid>"
                     "<pubDate>%s</pubDate><description>%s</description></item>"
                     % (esc(a["title"]), BASE, url_post(LANG, a["slug"]), BASE, url_post(LANG, a["slug"]),
                        a["publish_at"].strftime("%a, %d %b %Y %H:%M:%S +0000"), esc(a.get("excerpt", ""))))
    write("%s/feed.xml" % LANG,
          '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>%s</title>'
          '<link>%s%s</link><description>%s</description><language>%s</language>%s</channel></rss>\n'
          % (esc(SITE_NAME), BASE, url_home(LANG), esc(U["tagline"]), esc(LANG), "".join(items)))

# ---- root: language picker ----
pick = ['<section class="hero"><h1>%s</h1><p class="tagline">%s</p></section>' % (esc(SITE_NAME), esc(UI["en"]["picker_line"])),
        '<section class="secgrid">%s</section>' % "".join(
            '<a class="seccard" href="%s"><strong>%s</strong><span>%s</span><em>%d</em></a>'
            % (url_home(l), esc(LANG_NAMES[l]), esc(lui(l)["tagline"]), len(ART[l])) for l in LANGS)]
write("index.html", page(SITE_NAME, UI["en"]["picker_line"], ad_slot("top", "picker") + "\n" + "\n".join(pick), BASE + "/",
                         lang="en", alts=home_alts,
                         extra_head='<meta name="p:domain_verify" content="04c209a4db5cfd1ecd406dd6b497faf3"/>\n'
                                   '<meta name="ff7cb95e2e63bce2567c91923725b62f96014f68" content="ff7cb95e2e63bce2567c91923725b62f96014f68"/>\n'))

# ---- TV mode: one big-screen page, crawlable ----
_tv = ['<section class="hero"><h1>%s</h1><p class="tagline">%s</p>'
       '<p class="tagline">Big-screen mode: arrow keys or a remote move between items, Enter opens.</p></section>'
       % (esc(SITE_NAME), esc(UI["en"]["tagline"])),
       '<h2 class="strip-head">%s</h2>' % esc(UI["en"]["sections"]),
       '<section class="secgrid tv-secs">%s</section>' % "".join(
           '<a class="seccard" href="%s"><strong>%s</strong><span>%s</span><em>%d</em></a>'
           % (url_sec("en", s2), esc(sec_label("en", s2)), esc(sec_desc("en", s2)),
              len([a for a in ART["en"] if s2 in (a.get("sections") or [])])) for s2 in SECTIONS),
       '<h2 class="strip-head">%s</h2>' % esc(UI["en"]["latest"]),
       '<section class="grid">%s</section>' % "".join(card(a, "en") for a in ART["en"][:9]),
       '<p class="small"><a href="/en/">%s</a> &middot; <a href="/en/archive/">%s</a></p>'
       % (esc(UI["en"]["home"]), esc(UI["en"]["archive"]))]
write("tv/index.html",
      page("Ayoub Bnmr Tech on a TV screen", "Big-screen layout of " + SITE_NAME
           + ": large type, large targets and arrow-key navigation for TV browsers.",
           "\n".join(_tv), BASE + "/tv/", lang="en", body_class="tv",
           extra_head='<script src="/assets/tv.js" defer></script>\n'))

# ---- sitemaps ----
for LANG in ALL_LANGS:
    urls = [BASE + url_home(LANG), BASE + url_page(LANG, "archive"),
            BASE + url_page(LANG, "about"), BASE + url_page(LANG, "privacy"), BASE + url_page(LANG, "contact")]
    urls += [BASE + url_sec(LANG, s) for s in SECTIONS if any(s in (a.get("sections") or []) for a in ART[LANG])]
    urls += [BASE + url_post(LANG, a["slug"]) for a in ART[LANG]]
    if LANG == "en":
        urls.append(BASE + "/tv/")
    lm = {BASE + url_post(LANG, a["slug"]): a["publish_at"].strftime("%Y-%m-%d") for a in ART[LANG]}
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        d = lm.get(u)
        sm.append("<url><loc>%s</loc>%s</url>" % (esc(u), ("<lastmod>%s</lastmod>" % d) if d else ""))
    sm.append("</urlset>")
    write("sitemap-%s.xml" % LANG, "\n".join(sm))

smi = ['<?xml version="1.0" encoding="UTF-8"?>',
       '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for LANG in ALL_LANGS:
    smi.append("<sitemap><loc>%s/sitemap-%s.xml</loc></sitemap>" % (BASE, LANG))
smi.append("<sitemap><loc>%s/sitemap-apps.xml</loc></sitemap>" % BASE)
SITES_SITEMAPS = ["arssi", "darsghira", "choghlmaroc", "wirdi", "mizaniya", "dar-matbakh", "bac-maroc", "rihla-morocco"]
for _s in SITES_SITEMAPS:
    smi.append("<sitemap><loc>%s/%s/sitemap.xml</loc></sitemap>" % (BASE, _s))
smi.append("</sitemapindex>")
write("sitemap.xml", "\n".join(smi))
write("robots.txt", "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\nSitemap: %s/sitemap-apps.xml\nSitemap: https://ayoub-bnmr.github.io/malaabnow/sitemap.xml\n" % (BASE, BASE))

# ---- redirect stubs for the old English URLs ----
for a in PUBLISHED:
    write("post/%s.html" % a["slug"],
          '<!doctype html><html lang="en"><head><meta charset="utf-8">'
          '<meta http-equiv="refresh" content="0; url=%s">'
          '<link rel="canonical" href="%s"><meta name="robots" content="noindex,follow">'
          '<title>%s</title></head><body><p>This article has moved to '
          '<a href="%s">%s</a>.</p></body></html>'
          % (url_post("en", a["slug"]), BASE + url_post("en", a["slug"]), esc(a["title"]),
             url_post("en", a["slug"]), url_post("en", a["slug"])))
for _old, _new in (("archive.html", "archive"), ("about.html", "about"),
                   ("privacy.html", "privacy"), ("contact.html", "contact")):
    write(_old, '<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<meta http-equiv="refresh" content="0; url=%s">'
                '<link rel="canonical" href="%s"><meta name="robots" content="noindex,follow">'
                '<title>Moved</title></head><body><p><a href="%s">Continue</a></p></body></html>'
                % (url_page("en", _new), BASE + url_page("en", _new), url_page("en", _new)))
for _p in sorted((ROOT / "category").glob("*.html")) if (ROOT / "category").exists() else []:
    _p.write_text('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                  '<meta http-equiv="refresh" content="0; url=%s">'
                  '<link rel="canonical" href="%s"><meta name="robots" content="noindex,follow">'
                  '<title>Moved</title></head><body><p><a href="%s">Continue</a></p></body></html>'
                  % (url_home("en"), BASE + url_home("en"), url_home("en")))

# ---- ads.txt, verification files, IndexNow key ----
lines = []
for net in ads.get("networks", []):
    for line in net.get("ads_txt", []) or []:
        lines.append(line)
write("ads.txt", "\n".join(lines) + ("\n" if lines else ""))

_vdir = DATA / "verify"
if _vdir.exists():
    for _f in sorted(list(_vdir.glob("*.txt")) + list(_vdir.glob("*.html"))):
        write(_f.name, _f.read_text(encoding="utf-8").strip() + "\n")

_iq = DATA / "indexnow.key"
if _iq.exists():
    _k = _iq.read_text().strip()
    write(_k + ".txt", _k)

# ---- storage planner tool (field work, 25 Dec) ----
_SP_CSS = """
.sp{max-width:44rem}
.sp fieldset{border:1px solid #e5e5e5;border-radius:10px;padding:.9rem 1rem;margin:0 0 1rem}
.sp legend{font-weight:600;padding:0 .35rem}
.sp .row{display:flex;flex-wrap:wrap;gap:.6rem 1rem;align-items:center;margin:.35rem 0}
.sp .row label{flex:1 1 12rem;font-size:.95rem}
.sp input[type=number],.sp select{width:7.5rem;padding:.35rem .45rem;border:1px solid #ccc;border-radius:6px;font:inherit}
.sp .hint{font-size:.85rem;color:#666;margin:.2rem 0 .6rem}
.sp .out{margin-top:1rem;padding:1rem;border-radius:10px;background:#f6f7f9}
.sp .big{font-size:1.25rem;font-weight:700;margin:.2rem 0}
.sp .ok{color:#0a7a3f}
.sp .warn{color:#a33}
.sp ol{margin:.4rem 0 .2rem 1.2rem}
.sp .bar{height:10px;background:#e3e3e3;border-radius:6px;overflow:hidden;margin:.4rem 0 .8rem}
.sp .bar span{display:block;height:100%;background:#2b6cb0}
.sp button{margin-top:.4rem;padding:.4rem .8rem;border:1px solid #ccc;border-radius:6px;background:#fff;font:inherit;cursor:pointer}
"""
_SP_JS = """
(function(){
  var f=document.getElementById('sp-form'); if(!f) return;
  var ids=['total','free','photos','video','apps','chat','music','games','system','target'];
  function num(id){var v=parseFloat(document.getElementById('sp-'+id).value);return isFinite(v)&&v>=0?v:0;}
  function gb(v){return (Math.round(v*10)/10).toFixed(1)+' GB';}
  function setTargetDefault(){
    var t=num('total'); var el=document.getElementById('sp-target');
    if(!el.dataset.touched){ el.value=(Math.round(t*0.1*10)/10); }
  }
  function calc(){
    setTargetDefault();
    var total=num('total'), free=num('free'), target=num('target');
    var cats=[['Photos',num('photos'),1],['Video',num('video'),1],['Apps',num('apps'),0],
              ['Chat and downloads',num('chat'),1],['Music and audio',num('music'),1],
              ['Games',num('games'),0],['System and other',num('system'),0]];
    var listed=cats.reduce(function(s,c){return s+c[1];},0);
    var used=Math.max(0,total-free);
    var rest=Math.max(0,used-listed);
    var out=document.getElementById('sp-out');
    if(!total){out.innerHTML='<p class="hint">Put in the total storage first.</p>';return;}
    var pct=total?Math.round(used/total*100):0;
    var need=Math.max(0,target-free);
    var h=[];
    h.push('<div class="big">'+gb(used)+' used of '+gb(total)+' &middot; '+gb(free)+' free ('+pct+'% full)</div>');
    h.push('<div class="bar"><span style="width:'+Math.min(100,pct)+'%"></span></div>');
    if(rest>0.05){h.push('<p class="hint">Unlisted categories take '+gb(rest)+' of the used space. Add them to one of the lines above if you know where they belong.</p>');}
    if(need<=0.05){
      h.push('<p class="big ok">You are above your target: '+gb(free)+' free, target '+gb(target)+'.</p>');
      h.push('<p class="hint">Nothing has to go today. Recheck when free space drops under '+gb(target)+'.</p>');
    } else {
      h.push('<p class="big warn">To reach '+gb(target)+' free you have to free '+gb(need)+'.</p>');
      var mov=cats.filter(function(c){return c[2];}).sort(function(a,b){return b[1]-a[1];});
      var acc=0, li=[];
      for(var i=0;i<mov.length;i++){
        if(acc>=need) break;
        var take=Math.min(mov[i][1], need-acc);
        acc+=take;
        li.push('<li><strong>'+mov[i][0]+'</strong> ('+gb(mov[i][1])+'): free '+gb(take)+(take<mov[i][1]?' of it':'')+'</li>');
      }
      h.push('<p>Largest reclaimable first:</p><ol>'+li.join('')+'</ol>');
      var moveable=cats.filter(function(c){return c[2];}).reduce(function(s,c){return s+c[1];},0);
      if(moveable+0.05>=need){
        h.push('<p class="hint">Moveable files (photos, video, music, chat) add up to '+gb(moveable)+', so moving files is enough and nothing has to be deleted.</p>');
      } else {
        h.push('<p class="hint">Moveable files add up to only '+gb(moveable)+'. Moving alone does not reach the target: you also have to uninstall or clear apps and games.</p>');
      }
      h.push('<p class="hint">The split above is arithmetic on your own numbers: it does not assume how much of a category can be cleared, only that you clear whole categories, largest first.</p>');
    }
    out.innerHTML=h.join('');
  }
  f.addEventListener('input',calc);
  f.addEventListener('change',calc);
  var t=document.getElementById('sp-target');
  t.addEventListener('input',function(){t.dataset.touched='1';});
  document.getElementById('sp-reset').addEventListener('click',function(){
    f.reset(); t.dataset.touched=''; calc();
  });
  calc();
})();
"""
_sp_rows = [
    ("total", "Total storage the phone came with (GB)", "128"),
    ("free", "Free space now, as the phone shows it (GB)", "12"),
    ("photos", "Photos (GB)", "0"),
    ("video", "Video (GB)", "0"),
    ("apps", "Apps (GB)", "0"),
    ("chat", "Chat and downloads, e.g. WhatsApp media (GB)", "0"),
    ("music", "Music and audio (GB)", "0"),
    ("games", "Games (GB)", "0"),
    ("system", "System and other, if the phone lists it (GB)", "0"),
    ("target", "Free space you want to keep (GB)", "13"),
]
_sp_body = ['<article class="post sp">',
            '<h1>Phone Storage Planner: What to Free, and Whether It Is Enough</h1>',
            '<p class="lead">Open Settings, then Storage, and read the same numbers your phone shows there. '
            'The planner tells you how much has to go and which category to clear first. '
            'It uses only your own numbers: no average, no price, no estimate of how big a photo or a video is.</p>',
            '<form id="sp-form">',
            '<fieldset><legend>What the phone shows</legend>',
            '<p class="hint">Every value is in GB. Leave a line at 0 if the phone does not list that category separately.</p>']
for _id, _label, _def in _sp_rows:
    _sp_body.append('<div class="row"><label for="sp-%s">%s</label>'
                    '<input type="number" min="0" step="0.1" id="sp-%s" value="%s"></div>' % (_id, _label, _id, _def))
_sp_body.append('<button type="button" id="sp-reset">Reset to the starting numbers</button>')
_sp_body.append('</fieldset>')
_sp_body.append('<div class="out" id="sp-out" aria-live="polite"></div>')
_sp_body.append('</form>')
_sp_body.append('<h2>How to read the answer</h2>')
_sp_body.append('<p>The total minus free is what is actually used. The categories you typed are subtracted from it, '
                'and anything left over is shown as unlisted. The target is the free space you want to keep, and the '
                'difference between that and your free space is what has to go.</p>')
_sp_body.append('<p>If moving files is enough, the answer says so. If it is not, the answer says that apps and games '
                'have to go as well. Nothing on this page assumes how much of a folder you can clear, and no number here '
                'comes from us: every figure is one you read off your own phone.</p>')
_sp_body.append('<p class="small">More on where the space hides: '
                '<a href="/en/post/phone-storage-full/">what is actually using it</a> &middot; '
                '<a href="/en/post/phone-storage-full-no-files/">full but no files</a> &middot; '
                '<a href="/en/post/android-storage-space/">freeing space on Android</a>.</p>')
_sp_body.append('</article>')
write("en/tools/storage-planner/index.html",
      page(ptitle("Phone Storage Planner: What to Free, and Whether It Is Enough"),
           "Put in the numbers your phone's storage screen shows: the planner says how much has to be freed, which category to clear first, and whether moving files is enough.",
           "\n".join(_sp_body), BASE + "/en/tools/storage-planner/", lang="en",
           extra_head="<style>%s</style>\n<script src=\"/en/tools/storage-planner/planner.js\" defer></script>\n" % _SP_CSS))
write("en/tools/storage-planner/planner.js", _SP_JS)

print("pruned unpublished:", prune_unpublished())
print("built: editions=%s english=%d | %s" % (
    ",".join("%s:%d" % (l, len(ART[l])) for l in LANGS), len(ART["en"]),
    "next post %s" % (SCHED[len(PUBLISHED)]["publish_at"].isoformat() if len(PUBLISHED) < len(SCHED) else "none queued")))

try:
    import latest_links
    latest_links.main()
except Exception as _e:
    print("latest_links skipped:", _e)

# Security notes

What we have added to these sites, so nothing is discovered months later.

## Deploy keys we hold

| Where | Key name on GitHub | Added | What it can do | How to remove |
| --- | --- | --- | --- | --- |
| repo `ayoub-bnmr/malaabnow` (football site, served at /malaabnow/) | `agent publishing (football site)` | 2026-12-20 | write, so the ad guard could be deployed | GitHub: repo Settings -> Deploy keys -> delete that key. Local private key: `~/.ssh/gh_malaabnow` |
| repo `ayoub-bnmr/arssi` (Arssi (Moroccan weddings), served at /arssi/) | `agent publishing (arssi) 20 Dec` | 2026-12-20 | write, so the site could move from surge.sh to github.io and be verified in Search Console | GitHub: repo Settings -> Deploy keys -> delete that key. Local private key: `~/.ssh/gh_arssi` |
| repo `ayoub-bnmr/darsghira` (Darsghira (small apartments), served at /darsghira/) | `agent publishing (darsghira) 20 Dec` | 2026-12-20 | write, so the site could move from surge.sh to github.io and be verified in Search Console | GitHub: repo Settings -> Deploy keys -> delete that key. Local private key: `~/.ssh/gh_darsghira` |
| repo `ayoub-bnmr/choghlmaroc` (Choghlmaroc (first job), served at /choghlmaroc/) | `agent publishing (choghlmaroc) 20 Dec` | 2026-12-20 | write, so the site could move from surge.sh to github.io and be verified in Search Console | GitHub: repo Settings -> Deploy keys -> delete that key. Local private key: `~/.ssh/gh_choghlmaroc` |
| repo `ayoub-bnmr/wirdi` (Wirdi (daily Islamic practice), served at /wirdi/) | `agent publishing (wirdi) 20 Dec` | 2026-12-20 | write, so the site could move from surge.sh to github.io and be verified in Search Console | GitHub: repo Settings -> Deploy keys -> delete that key. Local private key: `~/.ssh/gh_wirdi` |
| repo `ayoub-bnmr/mizaniya` (Mizaniya (halal personal finance), served at /mizaniya/) | `agent publishing (mizaniya) 20 Dec` | 2026-12-20 | write, so the site could move from surge.sh to github.io and be verified in Search Console | GitHub: repo Settings -> Deploy keys -> delete that key. Local private key: `~/.ssh/gh_mizaniya` |
| repo `ayoub-bnmr/dar-matbakh` (Dar Matbakh (Moroccan cooking), served at /dar-matbakh/) | `agent publishing (dar-matbakh) 20 Dec` | 2026-12-20 | write, so the site could move from surge.sh to github.io and be verified in Search Console | GitHub: repo Settings -> Deploy keys -> delete that key. Local private key: `~/.ssh/gh_dar-matbakh` |
| repo `ayoub-bnmr/ayoub-bnmr.github.io` (this site) | read-only deploy key used for publishing (key comment `agent-publishing`) | before 2026-12-17 | read only; pushes to this repo use the same key and are accepted | GitHub: repo Settings -> Deploy keys -> delete it. Local private key: `~/.ssh/gh_deploy` |

If a private key file is lost or leaked, delete the key on GitHub first, then generate a new pair and add it back. Do not keep using a key whose file may have left the machine.

## Sites that moved off surge.sh (2026-12-20)

Six sites were served from `*.surge.sh`. Surge replaces every subdomain's `robots.txt` with its own, which contains `Disallow: /` and the line "surge.sh subdomains are not indexed by search engines", so none of them could ever be indexed. They now serve from `https://ayoub-bnmr.github.io/<name>/` with canonical and sitemap pointing there. The old surge copies are left in place and are not linked from anywhere; they cannot rank.

## Standing rules

- No account-level changes (deploy keys, tokens, sessions, recovery details, permissions) without asking first.
- No secrets in this repository, in any branch or in history. Ad network keys in `data/ads.json` are public publisher-side keys, not credentials.
- `data/ad-blocklist.json` is data, and the guard generated from it only removes tiles; it never loads foreign script.

## Sitemaps: external check, 2026-12-20

Search Console shows "Impossible de récupérer le sitemap" (could not fetch) for every sitemap on this host. Checked from outside on 2026-12-20 with a Googlebot user agent, because that error gets re-investigated every few weeks otherwise:

- `https://ayoub-bnmr.github.io/sitemap.xml` returns HTTP 200, `content-type: application/xml`, no redirect, and parses as a valid sitemapindex with 9 children.
- Every child fetches the same way: sitemap-en (69 URLs), -ar (23), -fr (18), -es/-de/-it/-pt/-tr (12 each), sitemap-apps (9). `/malaabnow/sitemap.xml` is also a valid index whose six children return 400, 400, 400, 400, 400 and 236 URLs.
- `robots.txt` allows all and names both sitemaps. No `x-robots-tag`, no `noindex` on the pages, canonical points at the github.io address.
- The six migrated sites (`/arssi/` and the rest) each serve their own `robots.txt` with `Allow: /` and their own valid sitemap.

Conclusion: nothing on our side refuses Googlebot. The failure is on Google's fetch side, most likely because the properties were unverified when the sitemaps were first submitted. Do not change the sitemaps again for this reason; re-check the Search Console status instead, and only investigate further if pages still show as not fetched after a few days.

## Sales sample page

`/sample-restaurant/` (source: `sample-restaurant/` in this repo) is a sales sample we send to restaurant prospects, not part of the site. It is not linked from any navigation, not in any sitemap, and the build does not touch it. It contains no phone number, no WhatsApp link, no map embed and no external requests; every button on it is non-clickable and labelled as a sample. See `sample-restaurant/README.md`.

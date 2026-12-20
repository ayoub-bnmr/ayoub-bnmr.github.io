# Security notes

What we have added to these sites, so nothing is discovered months later.

## Deploy keys we hold

| Where | Key name on GitHub | Added | What it can do | How to remove |
| --- | --- | --- | --- | --- |
| repo `ayoub-bnmr/malaabnow` (football site, served at /malaabnow/) | `agent publishing (football site)` | 2026-12-20 | write, so the ad guard could be deployed | GitHub: repo Settings -> Deploy keys -> delete that key. Local private key: `~/.ssh/gh_malaabnow` |
| repo `ayoub-bnmr/ayoub-bnmr.github.io` (this site) | read-only deploy key used for publishing (key comment `agent-publishing`) | before 2026-12-17 | read only; pushes to this repo use the same key and are accepted | GitHub: repo Settings -> Deploy keys -> delete it. Local private key: `~/.ssh/gh_deploy` |

If a private key file is lost or leaked, delete the key on GitHub first, then generate a new pair and add it back. Do not keep using a key whose file may have left the machine.

## Standing rules

- No account-level changes (deploy keys, tokens, sessions, recovery details, permissions) without asking first.
- No secrets in this repository, in any branch or in history. Ad network keys in `data/ads.json` are public publisher-side keys, not credentials.
- `data/ad-blocklist.json` is data, and the guard generated from it only removes tiles; it never loads foreign script.

## Sales sample page

`/sample-restaurant/` (source: `sample-restaurant/` in this repo) is a sales sample we send to restaurant prospects, not part of the site. It is not linked from any navigation, not in any sitemap, and the build does not touch it. It contains no phone number, no WhatsApp link, no map embed and no external requests; every button on it is non-clickable and labelled as a sample. See `sample-restaurant/README.md`.

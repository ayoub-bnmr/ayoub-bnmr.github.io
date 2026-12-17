# ayoub-bnmr.github.io

Source for the Ayoub Bnmr Tech site.

- `data/posts.json` — the content queue. Posts are published in order, 10 per day.
- `data/site.json` — site settings, static page text.
- `data/ads.json` — advertising network codes injected into the templates.
- `scripts/build.py` — builds the HTML into the repository root.
- `.github/workflows/publish.yml` — rebuilds and commits every two hours, so queued posts go live on schedule.

Local build: `python3 scripts/build.py`

## Publishing credentials

Updates are pushed with a deploy key scoped to this repository only (`agent publishing (repo only)`, Settings → Deploy keys). No personal access token is needed.


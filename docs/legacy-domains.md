# Old surge.sh domains: deliberately not redirected

The six Arabic sites were once published on surge.sh subdomains:

- arssi.surge.sh
- darsghira.surge.sh
- choghlmaroc.surge.sh
- mizaniya-finance.surge.sh
- wird-al-muslim.surge.sh
- darmatbakh.surge.sh

They now live at `https://ayoub-bnmr.github.io/<site>/`, and all six old addresses return 404 with nothing deployed.

**Decision (22 December 2026): leave them as they are.** Considered adding redirect stubs, declined, for these reasons:

1. The domains carry no traffic. They serve nothing today and have never produced an impression in the ad network.
2. Surge static hosting does not support server-side redirect rules, so any stub would be a client-side redirect, which passes a visitor but not link equity.
3. The alternatives were six commands for the owner to run himself, or an account credential handled outside the vault. Neither is worth the benefit for addresses that have never served content.

Do not reopen this without new evidence: a real inbound link or measurable traffic to one of those addresses would change the calculation.

`kooranow.surge.sh` is different and is not covered here: it redirects with a 301 to the football site, which is a separate lane.

# Things only Ege can do

## 1. Let the scheduled runs download data (needed before the first analysis can be published)

The scheduled runs work in a sandbox whose network settings block the statistics websites, so a run cannot download a CSV from the World Bank, FRED and so on. Until this is changed, data has to be read through a slower page-reading tool that cannot save files exactly, which is not safe enough for a site whose rule is "no invented numbers".

1. Open https://claude.ai in a web browser (not the phone app) and sign in.
2. Open **Settings**, then **Capabilities**.
3. Find the network access (allowed domains) setting for code execution and cloud sessions.
4. Add these domains:
   - `api.worldbank.org`
   - `fred.stlouisfed.org`
   - `www.imf.org` and `dataservices.imf.org`
   - `stats.bis.org` and `data.bis.org`
   - `sdmx.oecd.org`
   - `data-api.ecb.europa.eu`
   - `ec.europa.eu`
   - `evds2.tcmb.gov.tr` and `data.tuik.gov.tr`
   - `www.sec.gov`
   - `fonts.googleapis.com` and `fonts.gstatic.com` (only so the run's test screenshots use the real fonts)
5. Save. The next scheduled run will notice and use them.

If you would rather not, write "do not wait for network access" in `ops/NOTES-FROM-EGE.md` and the runs will use the slower route, with every figure fetched twice independently and compared.

## 2. Check GitHub Pages is serving the right folder (one minute)

1. On GitHub open the repository, then **Settings**, then **Pages**.
2. Under **Build and deployment**, Source should be **Deploy from a branch**, Branch **main**, folder **/docs**.
3. The address shown at the top should be `https://cursed4.github.io/idrs/`. If it is different, write the real address in `ops/NOTES-FROM-EGE.md`.

## 3. Optional: switch on the chat in the ask box

Follow `worker/SETUP.md`. The ask box works as a site search without it.

## 4. Optional: a custom domain

1. Buy a domain from any registrar.
2. In the registrar's DNS settings add a `CNAME` record: name `www`, value `cursed4.github.io`.
3. On GitHub: repository **Settings**, **Pages**, **Custom domain**, type `www.yourdomain`, press **Save**, then tick **Enforce HTTPS** when it becomes available.
4. Write the new address in `ops/NOTES-FROM-EGE.md` so the next run updates `site.json` (sitemap and page addresses).
5. If the chat is on, update `SITE_ORIGIN` and `SITE_BASE` in the worker (see `worker/SETUP.md`, Part 4).

## 5. Optional: say which pieces you have personally reviewed

By default no page claims that a person wrote or checked it. If you read and approve a piece, write its title and the date in `ops/NOTES-FROM-EGE.md` and the next run will say so on that page.

## Pausing the runs

Create an empty file named `ops/PAUSE`. Delete it to resume.

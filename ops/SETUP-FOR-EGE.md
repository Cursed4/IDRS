# Things only Ege can do

## 1. Let the scheduled runs download data

**Status, 17 December 2026: done. Thank you.** The run of that day downloaded directly from FRED, the World Bank, the ECB, Eurostat and the FAO, and the fonts load. Nothing more is needed here unless a later log entry says a host is refused. (`www.sec.gov` still answers 403; that is the site's own choice, and company reports will be taken from the companies' own sites.) The steps below are kept for reference.

The scheduled runs work in a sandbox whose network settings block the statistics websites, so a run cannot download a CSV from the World Bank, FRED and so on. Until this is changed, data has to be read through a slower page-reading tool that cannot save files exactly, which is not safe enough for a site whose rule is "no invented numbers".

1. Open https://claude.ai/code in a web browser and sign in.
2. On the screen where you start a new session, select the first control in the row under the message box. This is the environment selector.
3. Under **Cloud**, hover over your environment (usually **Default**) and select the settings icon on its right.
4. Select **Network access** and choose **Limited**. Leave **Allow package managers** checked.
5. In **Allowed domains**, add these, one per line:
   - `api.worldbank.org`
   - `fred.stlouisfed.org`
   - `www.imf.org`
   - `dataservices.imf.org`
   - `stats.bis.org`
   - `data.bis.org`
   - `sdmx.oecd.org`
   - `data-api.ecb.europa.eu`
   - `ec.europa.eu`
   - `evds2.tcmb.gov.tr`
   - `data.tuik.gov.tr`
   - `www.sec.gov`
   - `fonts.googleapis.com`
   - `fonts.gstatic.com` (the two font hosts are only so test screenshots use the real fonts)
6. Select **Save changes**. The next scheduled run will notice and use them.

The same Network access control also appears in the scheduled task's own editor. Reference: https://code.claude.com/docs/en/cloud-environments

If you would rather not, write "do not wait for network access" in `ops/NOTES-FROM-EGE.md` and the runs will use the slower route, with every figure fetched twice independently and compared.

## 2. GitHub Pages (done)

Confirmed on 16 December 2026: Pages serves branch **main**, folder **/docs**. The site address is `https://cursed4.github.io/IDRS/`. Capital letters matter: `/idrs/` does not work.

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

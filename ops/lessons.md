# Lessons for future runs

## Data access (checked 2026-12-16)
- The shell cannot reach any statistics site (proxy returns 403 for api.worldbank.org, fred.stlouisfed.org, stats.bis.org, www.imf.org, sdmx.oecd.org, data-api.ecb.europa.eu, tcmb, tuik). Only package registries and GitHub (raw.githubusercontent.com works). Re-test with one `curl` at the start of the run: Ege has been asked to allow these hosts (ops/SETUP-FOR-EGE.md, item 1).
- The page-reading agent (web-fetch) reached: FRED `fredgraph.csv?id=...`, BIS `stats.bis.org/api/v2/data/...?format=csv`, Eurostat JSON API. It failed on: World Bank API (generic server error, JSON and zip), ECB data API (robots unreachable), OECD SDMX (client error). IMF DataMapper returned an empty stub.
- The page-reading agent does not save text responses to disk and may serve a copy several days old. It transcribes; it does not download. If it must be used for data: keep series short (annual), have two separate agents read the same URL, save only where both agree exactly, and record the retrieval date the agent reports in SOURCES.md.
- Google Fonts is blocked in the sandbox, so test screenshots use fallback fonts. Real-font layout is slightly different in width; leave slack.

## Getting data when the shell is blocked (worked 2026-12-16)
- The page reader only opens an address that a web search in the same session has returned (or that is in the prompt of a scheduled run). A made-up or edited address is refused, and after one refusal every later made-up address is refused at once. So: search first, e.g. `"Table Data" <series title> <CODE> fred.stlouisfed.org/data` with the domain limited to fred.stlouisfed.org, and use the `https://fred.stlouisfed.org/data/<CODE>` link it returns. Not every series comes back (EXMXUS and TWEXAFEGSMTH did not).
- `fredgraph.csv` and `fredgraph.xls` addresses are never returned by search, so they cannot be used this way.
- To get a table into a file: start a general-purpose agent per series that reads the page and writes `date,value` rows to a scratch CSV; start a second, separate agent for the same page writing to another file; `cmp` the two. About 250 monthly rows per series is fine (the agent reads in five-year ranges). 14 series took two batches of parallel agents and every pair matched.
- Pages are stored copies up to five weeks old; record the copy date. FRED marks the current month of G.5 rates as preliminary: drop it.
- Daily series (VIX, daily dollar indices) are too long for this route. Prefer monthly codes (EX..US, GS2, KCFSI, P...INDEXM).

## Charts
- Bar charts: category labels wrap to the slot width. For more than four bars give a short-label column and set `"xm": "<column>"` in charts.json; phones use it.
- The rail lists the first three datasets and links to the data page for the rest. Put the most useful three first.
- "How much co-movement is left" must be measured with covariance, not a ratio of correlations (reviewers caught this). Residual months must come from the same regression the sentence talks about.

## Site address (confirmed 2026-12-16)
- GitHub Pages is on and serves `main` / `docs`. The live address is `https://cursed4.github.io/IDRS/`. The path is case-sensitive: `/idrs/` returns 404. `site.json` and the worker files use the correct address.
- The allowed-domains setting for these runs is on the cloud environment (Network access), not in Settings > Capabilities. Steps are in ops/SETUP-FOR-EGE.md item 1.

## Build
- `python build.py` refuses to touch docs/ until a piece has `status: published`. Preview with `python build.py --drafts --out _preview --check` (the folder is git-ignored).
- Sources of truth: templates/assets/site.css and site.js (copied to docs/assets on build). docs/assets/config.js is created once and never overwritten, because Ege edits it. docs/data/ is edited in place.
- Numbers in text: write `{{v:key}}` in piece.md and charts.json; the analysis script writes content/<section>/<slug>/values.json. This keeps text and data in step.
- Piece format reference: ops/piece-format.md.
- To look at pages, serve the output under /IDRS/ (copy it to a folder named IDRS and run `python3 -m http.server` one level up) so the 404 page's absolute links resolve.
- No fixture data is kept in the repository. To exercise the build, copy the repo to the scratchpad and add synthetic pieces there.

## Design decisions made in setup
- Byline reads "IDRS research, directed by Ege Ozat" instead of the reference's "By Ege Ozat", because a plain "By" would imply he wrote the piece (evidence rules outrank the design).
- List pages (all analyses, all companies) use a compact rail (ask box only) so the rows start directly under the heading.

# Lessons for future runs

## Data access (checked 2026-12-16)
- The shell cannot reach any statistics site (proxy returns 403 for api.worldbank.org, fred.stlouisfed.org, stats.bis.org, www.imf.org, sdmx.oecd.org, data-api.ecb.europa.eu, tcmb, tuik). Only package registries and GitHub (raw.githubusercontent.com works). Re-test with one `curl` at the start of the run: Ege has been asked to allow these hosts (ops/SETUP-FOR-EGE.md, item 1).
- The page-reading agent (web-fetch) reached: FRED `fredgraph.csv?id=...`, BIS `stats.bis.org/api/v2/data/...?format=csv`, Eurostat JSON API. It failed on: World Bank API (generic server error, JSON and zip), ECB data API (robots unreachable), OECD SDMX (client error). IMF DataMapper returned an empty stub.
- The page-reading agent does not save text responses to disk and may serve a copy several days old. It transcribes; it does not download. If it must be used for data: keep series short (annual), have two separate agents read the same URL, save only where both agree exactly, and record the retrieval date the agent reports in SOURCES.md.
- Google Fonts is blocked in the sandbox, so test screenshots use fallback fonts. Real-font layout is slightly different in width; leave slack.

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

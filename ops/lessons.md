# Lessons for future runs

## Data access (direct download works since 2026-12-17, run 7)
- From the shell, HTTP 200 on 2026-12-17: fred.stlouisfed.org, alfred.stlouisfed.org, api.worldbank.org, data-api.ecb.europa.eu, ec.europa.eu (Eurostat API), www.fao.org, fonts.googleapis.com, live.euronext.com, ourbrand.asml.com, global.canon, www.nikon.com, www.tel.com, www.afm.nl. Refused by the site (403): www.sec.gov, data.sec.gov, investor.asml.com (www.asml.com investor pages redirect there), www.globenewswire.com, ir.appliedmaterials.com. No connection: www.nasdaq.com, filings.xbrl.org. Not tested with a real query: BIS, IMF, OECD.
- www.federalreserve.gov serves plain `curl` but refuses Python's urllib (403). Save the page with curl and parse the saved copy (see `analysis/dollar-and-em-currencies/fetch.py`). Do not change the client's name to get round a refusal: that is working around it, and the session blocks it.
- FRED: `https://fred.stlouisfed.org/graph/fredgraph.csv?id=CODE&cosd=2006-01-01`; add `&fq=Monthly&fas=avg` to turn a daily series into monthly averages. About 10 to 20 seconds a series: run fetch scripts in the background. `vintage_date` is ignored there; past vintages come from `https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=CODE&vintage_date=YYYY-MM-DD` (useful when a series is re-estimated or revised: KCFSI every month, PPI for four months, CPI seasonal factors).
- Each piece should have a `fetch.py` next to `analyse.py` so data can be refreshed with one command. The dollar piece has one; the food piece does not yet.
- US CPI has no value for October 2025. Eurostat HICP series on FRED begin in January 2020 (2025 = 100); use Eurostat directly for longer history. The IMF commodity series on FRED lag by about six weeks.

## Company deep dives (first one: ASML, run 8)
- investor.asml.com and sec.gov refuse the shell (HTTP 403, a refusal by the site, not by the session). Do not retry or change the client. Official routes that work: **Euronext's regulated-news archive** for any Euronext-listed company (`https://live.euronext.com/en/listview/company-press-release/<ISIN>` lists releases; each is at `/ajax/node/company-press-release/<id>` with the statements PDF attached; goes back about three years), and the company's own asset host (for ASML `ourbrand.asml.com`; find file addresses with a web search restricted to that domain).
- Euronext also gives a dated closing price as CSV (`/en/ajax/AwlHistoricalPrice/getFullDownloadAjax/<ISIN>-XAMS?format=csv&decimal_separator=.&date_form=d/m/Y&startdate=...&enddate=...`) and shares admitted to trading (`/en/ajax/getFactsheetInfoBlock/STOCK/<ISIN>-XAMS/fs_tradinginfo_block`). The live quote endpoints are encrypted; ignore them. Market value = close x admitted shares; say that this includes repurchased shares not yet cancelled.
- Japanese companies (Canon: global.canon, Nikon: nikon.com) serve their results PDFs to the shell. Canon's results page can list a link for a period not yet published (404): check the status code.
- Results presentations often carry five-year tables as text and the yearly breakdowns as chart images. Render the slide (`pdftoppm -f N -l N -r 100 -png`), read the image, type the numbers, and make the analysis script assert that parts add to printed totals. Every hand-typed file needs such a check and a page reference.
- Quarterly statement PDFs change layout over time (titles, wrapped labels, renamed rows, two tables on one page). `analysis/asml/fetch.py` has a parser that copes: reuse its `quarter_labels` and `row` for other companies.
- Growth rates next to rounded billions can disagree with the company's own (32.7/28.3 gives 15.5%, the exact figure is 15.6%). Quote millions beside any growth rate, or use `agree()` in `analysis/asml/analyse.py`, which fails when the two differ.
- Tables with many numbers: let the script build the whole markdown table as one value (`{{v:table_financials}}`); `fill` runs before the markdown is split into blocks.
- Do not set a disproof threshold from memory: Nikon sold 11 immersion machines in its year to March 2024, which would already have met a "ten machines" test. A share threshold (10% of the class) above the highest share seen (6%) was used instead.

## If the shell is blocked again (the route used on 16 and 17 December 2026)
- Search first, then read: the page reader only opens addresses a web search returned in the same session (`https://fred.stlouisfed.org/data/<CODE>` table pages come back for most series; `fredgraph.csv` never does). A request for any other address fails with "PROVENANCE_REQUIRED"; do not retry.
- One agent per series transcribes `date,value` rows to a scratch CSV, a second separate agent does the same, `cmp` the two, keep only identical pairs, record the stored copy's date. Monthly series only (about 250 rows).
- This route was later checked against direct downloads for all 22 series used: every value matched the source as it stood on the copy date. It can be trusted if needed, and must be disclosed.

## Charts
- The lead chart must end above 900px at 1440 wide: standfirst at most three lines (about 190 characters), lead chart title two lines, the line under it two lines (about 230 characters), bar labels short enough for one or two lines. Measure the SVG's bottom edge in the headless browser.
- Axis ticks now print as many decimals as the step needs (0.25 no longer shows as 0.3).
- Two-series bar charts and two-line charts work as they are; on phones two-series bars drop the value labels.
- Bar charts: category labels wrap to the slot width. For more than four bars give a short-label column and set `"xm": "<column>"` in charts.json; phones use it.
- `xm` short labels now work when they have no words ("3m"); every bar is labelled on phones when `xm` is given.
- Line-end labels have about 150px: keep series names under about 20 characters.
- The rail lists the first three datasets and links to the data page for the rest. Put the most useful three first.
- "How much co-movement is left" must be measured with covariance, not a ratio of correlations (reviewers caught this). Residual months must come from the same regression the sentence talks about.

## Analysis mistakes to avoid
- Run the "better yardstick" listed under limits BEFORE defending a claim. In the dollar piece it overturned the hypothesis one day after publication.
- A simple correlation with a constructed variable (a cross rate, a difference) can vanish while its contribution is intact, if it becomes correlated with another regressor. Report what a variable ADDS once the others are in (increment in share explained, partial correlation), and check the correlation between regressors period by period.
- If a test's sign depends on the control (the yen inside "the majors" absorbed the yield effect), show it under two or three controls and say "not settled".
- Disproof tests: a claim about a past period cannot be disproved by the future, so date the claim and put the test on the part that looks forward. Do not set a threshold below everything already seen. Never quietly change a published test: keep its conditions, report where they stand, add new ones openly.
- Give headline shares a range (moving-block bootstrap, six-month blocks, 1,000 draws, fixed seed: about 20 seconds in pure Python).
- Monthly averages of daily rates have autocorrelated changes; say that t statistics are overstated.
- Cite the academic literature when a result restates it (verify title, journal and DOI by search this run).
- If a regressor is a SUM of monthly changes over a block of lags, the long-run effect is the sum of coefficients weighted by block length, not the plain sum. The food piece got this wrong by a factor of three until a reviewer simulated a step. Always check a long-run figure by feeding a lasting 1% step through the fitted model (the food script asserts this).
- Ask reviewers to recompute regression figures "by an independent method", not only to re-run the same sums. Round 1 confirmed the wrong figure because the prompt described the method.
- Tell reviewers the house rule that sums in the text use the rounded figures shown, or they report rounding as mismatches.
- A disproof test must separate the claim from its rivals: compute what each rival predicts for the same observation before choosing the threshold.
- Drafts overrun 2,500 words once review fixes go in. Leave 300 words of room in the first draft.
- Month names written in prose come from the data; list them in notes.md and check them against values.json before publishing.

## Site address (confirmed 2026-12-16)
- GitHub Pages is on and serves `main` / `docs`. The live address is `https://cursed4.github.io/IDRS/`. The path is case-sensitive: `/idrs/` returns 404. `site.json` and the worker files use the correct address.
- The allowed-domains setting for these runs is on the cloud environment (Network access), not in Settings > Capabilities. Steps are in ops/SETUP-FOR-EGE.md item 1.

## Build
- Home lead and "Recently revised": on a shared date a revision of an older piece ranks above a first publication (`Piece.order` in build.py).
- Shell: a command with `rm -rf` on a path built from a variable is blocked by a safety check. Use a new scratch folder name instead of deleting.
- Review round 2: resume the same two reviewers with a message (they keep their code and check whether their own fixes were dealt with). Count prose words before each review: `piece.md` body before "## Sources", table rows and chart markers excluded; this piece overran twice.
- `python build.py` refuses to touch docs/ until a piece has `status: published`. Preview with `python build.py --drafts --out _preview --check` (the folder is git-ignored).
- Sources of truth: templates/assets/site.css and site.js (copied to docs/assets on build). docs/assets/config.js is created once and never overwritten, because Ege edits it. docs/data/ is edited in place.
- Numbers in text: write `{{v:key}}` in piece.md and charts.json; the analysis script writes content/<section>/<slug>/values.json. This keeps text and data in step.
- Piece format reference: ops/piece-format.md.
- To look at pages, serve the output under /IDRS/ (copy it to a folder named IDRS and run `python3 -m http.server` one level up) so the 404 page's absolute links resolve.
- No fixture data is kept in the repository. To exercise the build, copy the repo to the scratchpad and add synthetic pieces there.

## Design decisions made in setup
- Byline reads "IDRS research, directed by Ege Ozat" instead of the reference's "By Ege Ozat", because a plain "By" would imply he wrote the piece (evidence rules outrank the design).
- List pages (all analyses, all companies) use a compact rail (ask box only) so the rows start directly under the heading.

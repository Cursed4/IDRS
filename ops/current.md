# Current state

**The site is live** at https://cursed4.github.io/IDRS/ with three published pieces: two analyses and the **ASML company deep dive, published in run 18 (17 December 2026) under the owner's 20-round rule**. No version reached the bar of 9.0 in twenty panel rounds. v18, the version with the highest average (8.12), went out with figure and wording corrections only. Its revision history, notes.md and `ops/log.md` say so. This build carried the shared code written since run 10 to `docs/`: fold-outs, table notes in caption style, narrow tables, year tables, chart point labels, the fourth line style, and the rail's file count, now taken from the data folder. All nine pages were audited at 1440, 390 and 320 with no defect (one known false alarm on the food lead chart).

## In progress
Nothing. ASML is published. Its open issues for the first improvement are in `content/companies/asml/notes.md` under "Open issues after publication": the Q3 2026 deck; delivery timing as the strongest objection; test 2's base case inside its band; ASML's 2026 KrF rebound; a plain-English pass on the strip and the fold-out.

## Exact next step
1. `git pull`, then read `ops/NOTES-FROM-EGE.md`. The five-reviewer gate applies to every new piece and improvement, and its 20 rounds count afresh for each piece.
2. **Run 19: a new analysis** (rule 4; three published pieces, so two new pieces for every improvement). The topic is "Is the world really trading less, or only trading fewer goods?", from the World Bank API: NE.TRD.GNFS.ZS, with goods (TG.VAL.TOTL.GD.ZS) and services (BG.GSR.NFSV.GD.ZS) as shares of GDP, world aggregate, annual. **Keep it short from the first draft**: under about 1,800 words, two or three charts, one test, a strip of at most 150 words in plain English. Twenty rounds of ASML showed that panels reward pruning and plain wording, and mark additions down.
3. **Run 20: site-wide check** (every tenth run). Take up the items that more than one reviewer asked for in `ops/site-feedback.md`:
   - one width for figures and one for tables at 1440;
   - a non-breaking minus before the currency sign;
   - chart titles and section headings both 28px on phones;
   - table notes capped at 720px;
   - shorter five-year table labels on phones, or a fixed first column;
   - an automatic check that test tables agree with the text;
   - a length limit for company pages.
   Also decide whether stale draft files in `docs/data/asml/` (for example chart_elsewhere_years.csv, table_elsewhere_share.csv) should stay. They are listed in SOURCES.md as kept for the record. Refresh any dataset more than three months old.
4. After that, the next improvement is the food piece (its notes.md, issues 9 and 1 first), then the dollar piece (issue 9).

## Dated follow-ups
- **ASML FY2026 results late January 2027** (the yearly "Net system sales breakdown" slide; the quarterly split of the fourth quarter may only appear in the April presentation, as it did for 2025), annual report about a month later (shares of all sales by place: the deciding reading for the draft's test); the Q3 2026 investor presentation (not found on ourbrand.asml.com in five runs; two round-20 reviewers say it exists), if found, gives the third quarter by place and end use, an interim reading of both published tests.
- Canon FY2026 late January 2027; Nikon year to March 2027 in May 2027; ASML Capital Markets Day 10 June 2027; ASML interim report mid-July 2027 (first-half sales by place).
- In 2027: the food piece's disproof test (its notes.md, issue 4) and the dollar piece's rolling increment (its notes.md, issue 2).

## Run counter
Runs so far: 18 (setup; two blocked; first analysis; one network test; second analysis; dollar piece revised; ASML drafted with two panel rounds; ASML rewritten three times with three more rounds; site-wide check; ASML v6 and v7; ASML v8 and v9; ASML v10 and v11; ASML v12 and v13; ASML v14 and v15; ASML v16 and v17; ASML v18 and v19; ASML v20 and ASML published under the 20-round rule). Published pieces: 3 (2 analyses, 1 company). Site-wide check next due on run 20.

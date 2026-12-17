# Current state

**The site is live** at https://cursed4.github.io/IDRS/ with two published analyses. Run 10 (17 December 2026) was the site-wide check: `docs/` now runs the shared assets of runs 8 to 10, the food piece carries two last-digit corrections, and the data page lists every raw file. The live site and the repository are in step.

## In progress
**ASML company deep dive** (`content/companies/asml/`, status `draft`). Stage 4 under the owner's publishing gate (ops/NOTES-FROM-EGE.md: five fresh reviewers, average 9.0 or more, none below 8.0, at most 20 rounds across runs).

- Panel rounds used: **5 of 20**. v1 7.6, v2 7.6, v3 8.0, v4 8.1, v5 7.9 (7.8, 7.7, 7.2, 8.9, 8.1). Every report is summarised in `_review/asml/scores.md`; snapshots in `_review/asml/v1` to `v5`.
- No fact-checker has found a figure that disagrees with its source in any of the five rounds. The figures are sound. What holds the score down is the argument: each claim tried so far started from a flattering base year or measured places while speaking of customers.
- `piece.md` and `charts.json` are **v5**. It is not to be polished further: v6 changes the claim.

## Exact next step
1. `git pull`, read `ops/NOTES-FROM-EGE.md`, then `content/companies/asml/notes.md`: "The claims tried, and why each was dropped" and **"Plan for v6"** (the claim, the documents to fetch with their addresses, the tests, every open detail and design fix; the paragraph after it lists the design fixes already made in the shared code in run 10). Read round 5 in `_review/asml/scores.md` for the reviewers' own words.
2. `python analysis/asml/fetch.py` (rebuilds `analysis/asml/_cache/`, about 60 files, including the three interim reports), add the quarterly presentations listed in the plan to its `SOURCES`, then `python analysis/asml/analyse.py`.
3. Write v6 to the plan. Before round 6, work out what each disproof test returns under a mechanical outcome, and compute every headline share from the year before the base year as well. `python build.py --drafts --out _preview --check` must print no NOTE line for ASML (strip at most 150 words, no paragraph over 120) and no CHECK FAILED (a chart value stored as a half at its label's precision now fails: store one more decimal).
4. `sh tools/snapshot.sh companies asml 6 <scratch>`, copy `_review/BRIEF.md` with the paths (round 5's filled brief is the model: it lists the cache contents and tells reviewers not to open `ops/`, `_review/` or `notes.md`), five fresh reviewers in the background, record the round in `_review/asml/scores.md` and `ops/site-feedback.md`.
5. When the bar is met: set `status: published`, `python build.py --check`, look at ALL pages at 1440, 390 and 320 (the contact-sheet method in ops/lessons.md, "Charts"), commit, pull, push. The home page's company section then shows one wide card: look at it.
6. After ASML: **next new piece is an analysis**, "Is the world really trading less, or only trading fewer goods?" (World Bank API: NE.TRD.GNFS.ZS and the goods and services splits). **Next improvement: the food piece** (its notes.md, issues 9 and 1 first: cut the strip from 299 words to under 150, refresh the revised factory-gate series, "December 2019" in the strip, the fitted trend for the ratio). Then the dollar piece (its notes.md, issue 9). Both go through the five-reviewer panel.
7. The next site-wide check is run 20.

## Dated follow-ups
- ASML FY2026 results late January 2027, annual report about a month later; Canon FY2026 late January 2027; Nikon year to March 2027 in May 2027; ASML Capital Markets Day 10 June 2027.
- In 2027: the food piece's disproof test (its notes.md, issue 4) and the dollar piece's rolling increment (its notes.md, issue 2).

## Run counter
Runs so far: 10 (setup; two blocked; first analysis; one network test; second analysis; dollar piece revised; ASML drafted with two panel rounds; ASML rewritten three times with three more panel rounds, not published; site-wide check with corrections to the food piece). Published pieces: 2 (2 analyses, 0 companies). ASML panel rounds used: 5 of 20. Site-wide check next due on run 20.

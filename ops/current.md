# Current state

**The site is live** at https://cursed4.github.io/IDRS/ with two published analyses. Run 11 (17 December 2026) worked only on the ASML draft: two new versions and two panel rounds, not published. `docs/` was not rebuilt, so the live pages are as run 10 left them; the shared stylesheet, chart script and `build.py` in the repository are slightly ahead of the live site (narrow tables keep to the text width; year labels on narrow charts), and the next rebuild of `docs/` must look at the published pages' tables at 1440, 390 and 320px.

## In progress
**ASML company deep dive** (`content/companies/asml/`, status `draft`). Stage 4 under the owner's publishing gate (ops/NOTES-FROM-EGE.md: five fresh reviewers, average 9.0 or more, none below 8.0, at most 20 rounds across runs).

- Panel rounds used: **7 of 20**. v1 7.6, v2 7.6, v3 8.0, v4 8.1, v5 7.9, v6 8.1, v7 8.1 (tutor 8.3, finance 8.2, economist 7.4, fact-checker 8.9, designer 7.7). Every report is summarised in `_review/asml/scores.md`; snapshots in `_review/asml/v1` to `v7`.
- No fact-checker has found a figure that disagrees with a source document in any round. Round 6 found a chart title that miscounted (fixed in v7); round 7 found three figures that a reader could not redo from the numbers displayed (fixed in the draft after the round).
- `piece.md` and `charts.json` are **v7 plus those corrections**. That state has not been through a panel.
- The score has sat at 7.9 to 8.1 for five rounds. The fact-checker and the two practitioners are at 8.2 to 8.9; the economist (7.2 to 7.6) and the designer (7.7 to 8.2) hold it down. If no version reaches the bar, the owner's rule publishes the best-scoring version after round 20.

## Exact next step
1. `git pull`, read `ops/NOTES-FROM-EGE.md` (it may have changed the gate), then `content/companies/asml/notes.md`: "The claims tried", "What v6 and v7 added", "Done after round 7" and **"Plan for v8"** (nine numbered items: the claim worded as "in step", the residual split into the United States, Japan and Europe, one basis in the headline, the EUV test reported as not supporting the hypothesis, break-even and unbanked readings for the test, company economics, length, customers on both bases, a search for FY2021 and FY2022 slides). Read rounds 6 and 7 in `_review/asml/scores.md` for the reviewers' own points.
2. `python analysis/asml/fetch.py` (rebuilds `analysis/asml/_cache/`, about 66 files, including the eight quarterly presentations and two tax reports), then `python analysis/asml/analyse.py`.
3. Write v8 to the plan. `python build.py --drafts --out _preview --check` must print no NOTE line for ASML and no CHECK FAILED.
4. Stop any old preview server, `sh tools/snapshot.sh companies asml 8 <scratch>`, copy `_review/BRIEF.md` and add the paths (as described at the end of the plan), five fresh reviewers in the background, record the round in `_review/asml/scores.md` and `ops/site-feedback.md`.
5. When the bar is met (or at round 20): set `status: published`, `python build.py --check`, look at ALL pages at 1440, 390 and 320 (the contact-sheet method in ops/lessons.md, "Charts"), commit, pull, push. The home page's company section then shows one wide card: look at it.
6. After ASML: **next new piece is an analysis**, "Is the world really trading less, or only trading fewer goods?" (World Bank API: NE.TRD.GNFS.ZS and the goods and services splits). **Next improvement: the food piece** (its notes.md, issues 9 and 1 first: cut the strip from 299 words to under 150, refresh the revised factory-gate series, "December 2019" in the strip, the fitted trend for the ratio). Then the dollar piece (its notes.md, issue 9). Both go through the five-reviewer panel.
7. The next site-wide check is run 20.

## Dated follow-ups
- **ASML FY2026 results late January 2027** (the yearly "Net system sales breakdown" slide gives machine sales by place: the early reading of the draft's test), annual report about a month later (shares of all sales by place: the deciding reading); the Q3 2026 investor presentation, if it appears on ourbrand.asml.com, gives the third quarter by place.
- Canon FY2026 late January 2027; Nikon year to March 2027 in May 2027; ASML Capital Markets Day 10 June 2027; ASML interim report mid-July 2027 (first-half sales by place).
- In 2027: the food piece's disproof test (its notes.md, issue 4) and the dollar piece's rolling increment (its notes.md, issue 2).

## Run counter
Runs so far: 11 (setup; two blocked; first analysis; one network test; second analysis; dollar piece revised; ASML drafted with two panel rounds; ASML rewritten three times with three more panel rounds; site-wide check with corrections to the food piece; ASML v6 and v7 with two more panel rounds, not published). Published pieces: 2 (2 analyses, 0 companies). ASML panel rounds used: 7 of 20. Site-wide check next due on run 20.

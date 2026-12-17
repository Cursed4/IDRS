# Current state

**The site is live** at https://cursed4.github.io/IDRS/ with two published analyses. Nothing changed on the live site in run 8.

## In progress
**ASML company deep dive** (`content/companies/asml/`, status `draft`). Stages 1 to 3 are done (data, analysis, text and charts). It is at stage 4 under the owner's new publishing gate (ops/NOTES-FROM-EGE.md, 17 December 2026: five fresh reviewers, average 9.0 or more, none below 8.0, at most 20 rounds across runs).

- Panel rounds used: **2 of 20**. v1 averaged 7.6 (7.7, 7.7, 6.9, 8.9, 7.0); v2 averaged 7.6 (7.8, 7.6, 6.6, 8.7, 7.4). Scores and every main point: `_review/asml/scores.md`. Snapshots: `_review/asml/v1/`, `_review/asml/v2/`.
- The fact-checker found **no figure that fails to match the data** in either round (about 95 figures each time). The figures are sound; the argument and the length hold the score down.
- `piece.md` and `charts.json` are v2 plus one wording fix.

## Exact next step
1. `git pull`, read `ops/NOTES-FROM-EGE.md` (the gate), then `content/companies/asml/notes.md`, section "Plan for v3". It gives the claim to make, the objection, three dated tests, the facts to get right and the design changes, with page references. Read `_review/asml/scores.md` round 2 for the reviewers' own words.
2. `python analysis/asml/fetch.py` to rebuild the document cache (about 55 files; Euronext, ourbrand.asml.com, Canon, Nikon). Then `python analysis/asml/analyse.py`.
3. Write v3 to the plan: new claim built on both FY2024 and FY2025, one financial table, a shorter strip (about 35 words a column), about 2,000 words, lead chart that points at the top two classes.
4. `sh tools/snapshot.sh companies asml 3 <scratch dir>`; copy `_review/BRIEF.md` to the scratch folder with the paths filled in; start five fresh reviewers in the background (tutor, finance professional, sceptical economist, fact-checker, designer); record the round in `_review/asml/scores.md` and site opinions in `ops/site-feedback.md`.
5. If the bar is met: set `status: published`, `python build.py --check`, look at ALL pages at 1440 and 390 (the shared `site.js` and `site.css` changed in run 8: phone tables, bar labels, card spacing; the two published analyses have not yet been rebuilt with them), commit, pull, push. If not: apply the fixes that would most raise the score and run the next round, or save and continue next run.
6. After ASML is published or the run ends: the job order in section 2 resumes. **Next new piece: an analysis**, "Is the world really trading less, or only trading fewer goods?" (World Bank API: NE.TRD.GNFS.ZS and the goods and services splits). The site-wide check counts runs: run 10. Next improvement: the food piece (its notes.md, issue 1). Every new piece and every improvement now goes through the five-reviewer panel, so read the "review panel" lessons in ops/lessons.md BEFORE drafting.

## Dated follow-ups
- ASML FY2026 results late January 2027, annual report about a month later; Canon FY2026 late January 2027; Nikon year to March 2027 in May 2027; ASML Capital Markets Day 10 June 2027.
- In 2027: the food piece's disproof test (its notes.md, issue 4) and the dollar piece's rolling increment (its notes.md, issue 2).

## Run counter
Runs so far: 8 (setup; two blocked; first analysis; one network test; second analysis; dollar piece revised; ASML deep dive drafted, two panel rounds, not yet published). Published pieces: 2 (2 analyses, 0 companies). Site-wide check is due on run 10.

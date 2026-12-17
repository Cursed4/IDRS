# Current state

**The site is live** at https://cursed4.github.io/IDRS/ with two published analyses. Nothing changed on the live site in run 8.

## In progress
**ASML company deep dive** (`content/companies/asml/`, status `draft`). Stage 4 under the owner's publishing gate (ops/NOTES-FROM-EGE.md: five fresh reviewers, average 9.0 or more, none below 8.0, at most 20 rounds across runs).

- Panel rounds used: **3 of 20 recorded, round 4 started in run 9** (see `_review/asml/scores.md` for whether its scores were recorded). v1 7.6, v2 7.6, v3 8.0 (8.1, 8.1, 7.4, 8.7, 7.8). Snapshots in `_review/asml/v1` to `v4`.
- `piece.md` and `charts.json` are **v4**: the claim is now "ASML's growth comes from chipmakers in Taiwan and South Korea; the AI boom has not spread its sales any wider", built on first-half sales by region from ASML's statutory interim reports (2023 to 2026, exact figures), with a test due at the FY2026 annual report (customers outside China, Taiwan and South Korea reaching 20.4% of net sales).
- No fact-checker has found a figure that disagrees with its source in any round. Round 3 listed three presentation mismatches (a percentage beside rounded figures, PDF page numbers given as report pages, a .5 rounding); all three were removed in v4.

## Exact next step
1. `git pull`, read `ops/NOTES-FROM-EGE.md`, then `_review/asml/scores.md` (latest round) and `content/companies/asml/notes.md` ("State after run 9").
2. `python analysis/asml/fetch.py` (rebuilds `analysis/asml/_cache/`, now including the three interim reports), then `python analysis/asml/analyse.py`.
3. If the latest round is not recorded in `scores.md`, run it again on the current files; otherwise apply its fixes, `sh tools/snapshot.sh companies asml <N> <scratch>`, copy `_review/BRIEF.md` with the paths, five fresh reviewers, record the round.
4. When the bar is met: set `status: published`, `python build.py --check`, look at ALL pages at 1440, 390 and 320 (shared `site.js`, `site.css` and `build.py` changed in runs 8 and 9; the two published analyses have not been rebuilt into `docs/` with them yet), commit, pull, push.
5. Then the job order in section 2 resumes. **Next new piece: an analysis**, "Is the world really trading less, or only trading fewer goods?" (World Bank API: NE.TRD.GNFS.ZS and the goods and services splits). Run 10 is the site-wide check. Next improvement: the food piece (its notes.md, issue 1).

## Dated follow-ups
- ASML FY2026 results late January 2027, annual report about a month later; Canon FY2026 late January 2027; Nikon year to March 2027 in May 2027; ASML Capital Markets Day 10 June 2027.
- In 2027: the food piece's disproof test (its notes.md, issue 4) and the dollar piece's rolling increment (its notes.md, issue 2).

## Run counter
Runs so far: 8 (setup; two blocked; first analysis; one network test; second analysis; dollar piece revised; ASML deep dive drafted, two panel rounds, not yet published). Published pieces: 2 (2 analyses, 0 companies). Site-wide check is due on run 10.

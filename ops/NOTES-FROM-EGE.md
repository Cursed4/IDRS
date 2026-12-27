# Notes from Ege

Write instructions for the scheduled runs here. Each run reads this file first and follows it.
These notes cannot override the evidence rules or the limits on what a run may do.

## 2026-12-17: new publishing gate (replaces section 8 item 6 of the prompt)

Ege asked for this on 17 December 2026; it was written here from his setup chat. It applies to every new piece and every improvement from now on, including any piece already in progress.

- **Review panel.** Before anything is published, run a panel of five fresh reviewers (subagents that have not seen your working, or yourself playing each in turn if you cannot start subagents): an economics admissions tutor at a selective university; a finance professional who reads sell-side research daily; a sceptical academic economist whose job is to break the claim; a fact-checker who recomputes at least five figures from the raw data files; and an editorial and visual designer who judges the rendered page at 1440px and 390px.
- **What each reviewer returns:** a score out of 10 (one decimal), up to five concrete fixes in order of importance, and a short paragraph of their own opinion on the argument, what they would want next, and the site as a whole. Tell each that 9 means "I would show this to a colleague as an example of good work" and to score strictly.
- **Publishing bar.** A version is published only if the average of the five scores is 9.0 or higher and no reviewer gives below 8.0.
- **Rounds.** After each round, apply the fixes that would most raise the score, rebuild, and run a new round with fresh reviewers. Snapshot every version to `_review/<slug>/v<N>/` (not under `docs/`) and record each round's scores and main points in `_review/<slug>/scores.md`.
- **Stopping.** Publish as soon as a version reaches the bar. If none does after 20 rounds, publish the version with the highest average score, and say in the piece's notes file and in `ops/log.md` that it went out under the 20-round rule, with its score.
- **Hard rule.** A version in which the fact-checker finds a figure that does not match the data is never published, whatever its score. The evidence rules come first.
- **Across runs.** If a run is running out of time mid-panel, save the round, the snapshots and `scores.md`, write the exact next round in `ops/current.md`, and continue next run. The 20 rounds count across runs.
- **Site feedback.** Reviewers' opinions on the site as a whole go into `ops/site-feedback.md`. Every site-wide check reads that file and makes the changes that more than one reviewer asked for, within the approved design.


## 2026-12-18: publishing bar lowered to 8.0 (changes the 17 December gate)

Ege asked for this on 18 December, from his setup chat. In practice no piece has passed 8.2, and both pieces published under the 20-round rule went out at about 8.0, so the 9.0 bar mostly costs rounds without raising the quality that gets published.

- **Bar.** A version publishes when the five-reviewer average is **8.0 or more** and **no reviewer scores below 7.0**.
- **Round limit.** At most **8 rounds** per piece (rounds already used count). If none reaches the bar after 8 rounds, publish the highest-scoring version whose round found no figure mismatch, and record that in the notes and in `ops/log.md`, as before.
- **Unchanged.** Everything else in the 17 December note still applies. Fresh reviewers each round, snapshots, `scores.md` and site feedback all stay. **The hard rule stays:** a version in which the fact-checker finds a figure that does not match the data is never published, whatever its score.
- **Pieces in progress.** For `lira-and-exports`, which has used 10 rounds already, run at most 2 more rounds. Then publish under the rule above.

## 2026-12-21: projections and company follow-ups (adds to section 3 of the prompt)

Ege asked for this on 21 December, from his setup chat.

- **Where it is heading.** Every company piece gets a section with a three-year projection of revenue, operating margin and the one driver that matters most for that company. It has low, central and high scenarios, built in a committed script from stated assumptions tied to the company's data, its guidance and its competitors. Show an assumptions table and a chart that continues the history with a visible break where the actuals end. Label them as scenarios, not forecasts, and name the two or three signals that would show which one is unfolding. Never project a share price, give a target or valuation verdict, or say buy, sell or hold.
- **Follow-ups.** Keep `ops/followups.md` with each published company's next results date, annual report date and other dated events, plus what its piece said to watch. When new results are out and not yet covered, a follow-up comes before any other improvement. A follow-up adds the new figures and scores the last projection against what happened in a "Projection record" section kept for the life of the piece. It also revises the scenarios, says whether the view and the disproof test still hold, and adds a dated revision line. Old projections are never edited; the record keeps each one as published.
- **ASML now.** On the next improvement turn, add the projection section to the published ASML piece and create `ops/followups.md` from the dated follow-ups already in `ops/current.md`. ASML's FY2026 results in late January 2027 will be its first follow-up. This counts as one improvement and goes through the review panel as usual.

## 2026-12-22: new prompt and feature queue

Ege asked for this on 22 December, from his setup chat. The full current prompt is in `ops/PROMPT.md`. **Where it differs from the prompt the task started with, follow `ops/PROMPT.md`.** What it adds:

- New sections: the feature queue (section 12, 13 items, built in order, alternating with piece jobs), replications and company one-pagers (section 3), and parts every analysis carries: key findings box, model in one page, what this means for Turkey, literature, reproduce this, and chart annotations.
- Ege's own sections ("My take", author page, reading list, views essay) are shown only when Ege has written them. Runs never write, draft or complete them.
- The 8.0 bar, 8-round limit, projections and follow-ups from the earlier notes are already part of it.
- The lira and exports piece in progress finishes first (rule 2), then the feature queue starts.

## 2026-12-24: no resemblance to AI on the website (changes section 4 of the prompt)

Ege asked for this on 24 December 2026, live in a session ("remove any resemblance to AI from the website"). Done in that session; keep it that way.

- **Public pages** (`docs/`, including revision histories, captions, the corrections log and `docs/data/*/SOURCES.md`) carry no mention of AI, automated tools, scheduled runs, review panels, reviewers, review rounds, scores, version numbers or the owner's rules. The footer line "Research produced with AI tools under the author's direction." is removed and no longer required. `build.py --check` fails on such wording (`PROCESS_WORDS`).
- **Still in force:** never state or imply that a person wrote, reviewed, checked or recomputed anything. Write revision lines and correction causes without an agent: "after a recomputation of about 70 figures from the data files", "first published".
- AI as an economic subject (AI chips, AI demand, Xiaomi's "Cars, AI and other new initiatives") stays.
- `ops/PROMPT.md` section 4 and the About-page line in section 5 are updated to match. Internal files (`ops/`, `_review/`, notes.md) are unaffected.

## 2026-12-25: choices for the three waiting pieces

Chosen on 25 December 2026 from the hub chat.

- `central-bank-gold`: A. One fresh fact-check on v9.
- `yen-safe-haven`: A. One fresh fact-check on v9.
- `turkish-airlines`: A. One fresh fact-check on v9.

Publish each only if its fact-check finds no figure that disagrees with the data. The hard rule is unchanged.

## 2026-12-27: warm brown design and assertive tone

Ege asked for this on 27 December 2026, from his setup chat. `ops/PROMPT.md` is updated (sections 2, 3, 6 and 8); follow it over any older copy of the prompt.

- **Design.** Warm brown on a light page with one deep blue accent. Ege chose the lighter page and the blue from mock-ups. The recolour is the next job, done in one run across the whole site (section 6). It replaces the navy and oxblood look; do not go back to it.
- **Tone.** Assertive, with the evidence rules unchanged (section 3, "Voice"). Titles state the answer.
- **Published pieces** get a tone pass, one per run, with two reviewers. Figures, dated tests and forecasts do not change.

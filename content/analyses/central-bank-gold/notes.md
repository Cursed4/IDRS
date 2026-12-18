# Notes: central-bank-gold

**Question.** Have central banks really been buying more gold since 2022? (From v4; started as the owner's "Why have central banks been buying so much gold since 2022?".)

**Stage.** Draft v6 (run 35, 18 December 2026); panel rounds 1–6: 7.06, 7.12, 7.42, 7.80, 7.84, 7.76; not published (bar 8.0, none below 7.0, at most 8 rounds; every round found a mismatch, from round 3 on wording or basis only). Next: v7 and round 7 (plan in `ops/current.md`). Scores in `_review/central-bank-gold/scores.md`.

## Data
All IMF, read 18 December 2026 through `https://api.imf.org/external/sdmx/2.1` (no key): International Liquidity (IL) for gold by volume and value, PCPS for the gold price (COFER currency shares were used in v1 and dropped in v2). `fetch.py` then `analyse.py`. The old IFS address (dataservices.imf.org) no longer answers; the new API serves SDMX CSV with `Accept: application/vnd.sdmx.data+csv;version=1.0.0`. World Gold Council figures typed from its Full Year 2025 PDFs (industry estimates; used only as the comparison). NBP's site and its PDFs answer the shell and the page reader with a bot check (not worked around); the UN Digital Library answers 202 with no content (so UN votes, as an alignment measure, could not be used).

## What changed my mind on the way
- First idea: central banks buy on dips, so they cushion gold's falls (quarterly correlation of all reported purchases with the price change since 2022: −0.55). It does not survive: without China and Turkey the correlation is about zero (−0.02 to −0.10 depending on the panel), and Turkey's two big sales sit in rally quarters. China alone times its buying (−0.41). The claim became the opposite for everyone else: price-blind.
- The premise of the question: reported net purchases were 351 t a year in 2022–25 against 389 in 2010–21. The "over 1,000 t" figures are the World Gold Council's, which add an estimate of unreported buying (1,092 t in 2024 against 305 t reported). The page leads with this.
- Russia stopped (net +27 t since March 2020); without Russia reported buying rose 37%, but most of that rise was already there in 2019–21 (355, 262, 361 t), before the freeze of Russia's reserves. So the timing does not single out the freeze; the page says so.
- The dollar's share of allocated FX reserves fell at about the same pace before and after 2021 (−4.8 points in six years, −3.1 in 19 quarters); the renminbi's fell. Dollar flight is not what the gold buying shows.
- Poland's NBP set a tonnage target (700 t, January 2026) after a share target (30%, raised from 20% in October 2025 per the World Gold Council); it reached 700.3 t in November 2026. Poland is left out of the disproof test because of that.

## Open issues
- The test's lower line (14 t a quarter) was met once in 17 past spans, in a rally (three quarters to 2024 Q2), which fits price-sensitivity, not price-blindness. Said on the page.
- 2026 coverage: 98 reporters for January–September 2026 against 121 for 2025.
- Before 2022 the others bought less in rising quarters (−0.24), driven by Kazakhstan and Uzbekistan (−0.05 without them); their motive is not examined.

- v2–v6 (run 35): China's pacing holds within its three buying runs (−0.69; 0 of 109 placebo shifts; every gap rule and cut-off pair keeps the order) but not over its whole record (−0.23; 44 cheap months without buying; purchases reported in 76% of dear months against 40% of months below zero). The same-month and next-month premiums fit as well as the month before, so timing is not shown; run age explains run 1; the 2024–26 one-tonne months look like a reporting routine. Effective sample about 9.
- Reviewers repeatedly call the reported-versus-estimated finding the fair, publishable part, and the China claim one episode with honest caveats. Four of them asked for the page to lead with it.

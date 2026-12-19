# Notes: Is the yen still a safe haven? (`yen-safe-haven`)

Started run 49 (19 December 2026), from the topic raised by the dollar piece ("is the yen still a safe haven?").

## Question
Does the yen still gain against the dollar when US stocks fall, and if not, did Japan change or did the dollar?

## Data (all free, primary or official republication)
ALFRED (H.10 DEXJPUS, DEXSZUS, DEXUSEU; H.15 DGS2; NASDAQCOM), Cboe VIX history file, MoF JGB yield curve, MoF weekly International Transactions in Securities, MoF International Investment Position (End of 2025). ALFRED returned no data for SP500 on 19 Dec 2026; CFTC's positioning files refused the shell (403): not used.
`docs/data/yen-safe-haven/` is NOT committed until publication; regenerate with
`python3 analysis/yen-safe-haven/fetch.py && python3 analysis/yen-safe-haven/analyse.py` (about 30 seconds). Snapshots with data: `_review/yen-safe-haven/v<N>/data/`.

## What the first analysis found (run 49)
- The embarrassing result for the first idea ("the yen is still a haven, the 2022 fall was rates"): the yen's sell-off gain against the dollar is about zero since 2020 in every sub-period, including 2020–21 (gap small) and 2025–26 (rate link back to normal).
- The franc lost as much against the dollar; the euro turned from a small gain to a loss; the yen against the euro kept about half its gain. Japanese flows in sell-off weeks unchanged. Hence the claim: mostly the dollar.
- Base sensitivity: against 2008–19 the yen-euro response fell 3.05 → 0.63 (euro crisis years); the euro-dollar response barely changed. The franc's 2008–19 figure is distorted by the 2011–15 floor. The page uses Feb 2015–Dec 2019 as the base for that reason; reviewers may press on it.
- Rate channel: 0.83 of 1.80 in 2015–19; −0.55 in 2022–24.

## Open issues
- A broad dollar index (Fed broad, daily from 2006) as a third check on "mostly the dollar".
- Weekly regressions vs worst-week tails (quantile or threshold version).

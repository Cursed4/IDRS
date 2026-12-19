# Notes: Is the yen still a safe haven? (`yen-safe-haven`)

Started run 49 (19 December 2026), from the topic raised by the dollar piece ("is the yen still a safe haven?").

## Status
Draft, **not published**. All eight panel rounds used in run 49 (`_review/yen-safe-haven/scores.md`): 7.14, 7.38, 7.34, 7.52, 7.84, 8.18, 8.02, 7.98. Rounds 6 and 7 met the bar on scores; every round found at least one derived-figure, label or wording mismatch, though no number disagreed with the data in any round. Publication waits for Ege (`ops/log.md`, run 49, Needs Ege). v9 in `content/` (round-8 corrections only, unreviewed) is snapshotted in `_review/yen-safe-haven/v9/` with its data.

## Data
ALFRED (H.10 DEXJPUS, DEXSZUS, DEXUSEU, DTWEXBGS, DTWEXAFEGS; H.15 DGS2; NASDAQCOM), Cboe VIX history, MoF JGB yield curve, MoF weekly International Transactions in Securities, MoF International Investment Position (End of 2025), Bank of Japan statement of 21 September 2016 (cited). `docs/data/yen-safe-haven/` is NOT committed until publication; regenerate with
`python3 analysis/yen-safe-haven/fetch.py && python3 analysis/yen-safe-haven/analyse.py` (about 1 minute; the bootstrap takes most of it).

## How the claim evolved (each change forced by a panel)
- v1: "mostly the dollar" (yen and franc lost their gain against the dollar). Broken by base-period choice.
- v2: broad basket; "mainly the yen's own". Broken by the advanced-economy basket and by "now" vs the 2020–22 trough.
- v3: two kinds of sell-off (US yields up/down). Fragile at the cut-off; 2008–19 contradicted "before 2020 either".
- v4–v5: own gain net of the week's US yield move; step after 2019 vs the rate gap.
- v6–v9: two-step regression; break search (October 2016 best; LR band July 2016 to March 2018); the gap's share of the fall since 2023 as a range (0% to 70% at point estimates, up to 93% at interval ends); test over 2027–29 with bootstrap error rates.

## Open issues (for the first improvement or for v9's fact-check)
- The 2013–19 baseline leans on August 2015 to February 2016 (without it 0.83, fall 1.2 se); the test's power falls to 49% on that baseline.
- Tutor (round 8): add the plain count (yen up against the basket in 17 of 18 weeks with a 3%+ Nasdaq fall in 2013–19, 26 of 47 since 2020) from the data; consider putting the baseline-fragility objection in the strip.
- Yield-curve control as the dated candidate: a YCC-period step test needs the end date from a BoJ primary source.
- Positioning (CFTC refused the shell) and Japanese life insurers' hedge ratios would test the hypothesis.

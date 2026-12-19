# Notes: Who paid for the euro area's rate rises: borrowers, savers or banks?

Started and published in run 43 (18 December 2026), from the owner's starting topic "Who pays when central banks raise rates at the same time?", narrowed to the euro area.

## Publication
Published under the owner's eight-round rule (ops/NOTES-FROM-EGE.md, 18 December 2026): no round reached 8.0 with none below 7.0. Rounds 1–8: 7.20, 7.52, 7.68, **7.70**, 7.54, 7.36, 7.60, 7.86. The published text is **v4 (7.70)**, the highest-scoring version whose round found no figure that disagrees with the data, with round-4 wording corrections only (listed in `_review/who-paid-for-rate-rises/scores.md`). v8 (7.86) was blocked by two figures that do not reproduce from what is shown (z 1.6 from rounded inputs, 1.4 unrounded; 0.19 − 0.08 shown as 0.10).

## What the published page says
- Euro account (households and firms), June 2022 to May 2024: interest charged +€191bn a year, paid +€140bn, net customer interest +€51bn; cuts and pause −10, −49, +39. Deposit facility −€3bn to €129bn a year (partial: current accounts and TLTROs left out).
- Household margin: variable-rate group +2.27 (rises), −0.96 (cuts); fixed-rate group −0.38, +0.68. Robust to weights, mix, dates and leaving out any country.
- Cross-country panel (351 country-years, up to 18 countries, year effects, clustered): +0.24 per point of new-less-existing mortgage gap, starting margin −0.02. Test: the slope for the year to October 2027 is zero or below (positive in 18 of 21 past years on that specification).

## Open issues for the first improvement (start from `_review/who-paid-for-rate-rises/v8/`)
1. v8's text is better tested: panel with variable share × ECB-move controls, loan and deposit legs separately, by period and within countries (table_panel.csv, table_yearly.csv already written by analyse.py). Fix its two round-8 mismatches first: compute z from unrounded estimates in the script (1.4) and show within-country coefficients to three decimals or note that the legs need not add.
2. The published test is a sign test that the round-4 economist showed can fail for the wrong reason (2026 rises widen variable-rate margins). Better tests proposed: deposit slope below half the loan slope with the margin slope at least 0.10; or the four high-gap countries (DE, BE, FR, NL) widening more than the six negative-gap ones. Pre-register one before October 2027 data arrive (ECB, about early December 2027).
3. Within countries, 2022–26: loan +0.19 (0.08), deposit +0.08 (0.09), margin +0.10 (0.10): the cross-country result rests on differences between countries. Add a deposit-market control (deposits/loans in BSI; concentration from the ECB's structural financial indicators, if free).
4. Reserves: net the TLTRO (ILM longer-term refinancing operations, same API) and the current-account charge (minimum reserves and the exempt tier) before saying anything about banks' total gain.
5. Reconcile the customer margin with reported net interest income (ECB supervisory banking statistics) for the fixed-rate countries; hedging is the untested objection every finance reviewer raised.
6. Deposit pass-through by product (overnight 0.00 → 0.39 for euro-area households; fixed-term much more) and regulated savings (France, Belgium) as a rival, from data, not memory.
7. Bulgaria joined the U2 aggregate in January 2026 (about €1–2bn a year in the euro figures after that date); Ireland's household overnight rate is missing June 2010 to November 2014 (SOURCES.md should say so).

## Revision, run 50 (19 December 2026): published v13 at 8.10
Started from v8. New: the ECB's supervisory banking statistics (SUP, I2120, net interest margin of all supervised institutions by country, quarterly from 2020; `raw_ecb_sup_nim.csv`, fetched by `fetch.py --sup`) set against the customer margin averaged over the same first halves; household deposits over loans as a panel control; yearly slopes charted; the 2027 test given an undecided band (0 to 0.10), its identifying countries (Malta, Germany, Slovakia and Luxembourg carry 70% of the gap's residual variation), a repricing rule (a support reading with a loan slope at or below zero counts as undecided) and error rates computed from the displayed standard error (0.17). Revision rounds 1–5: 7.88 (blocked, tie-rounding), 7.94, 8.02 (blocked, error rates from an unrounded standard error), 7.96 (blocked, a remainder cell and a count), **8.10** (no mismatch; published with wording corrections only). Details: `_review/who-paid-for-rate-rises/scores.md`.

What the revision found: across countries, reported margins moved with customer margins (slopes 0.54 and 0.51), but mainly as a difference between variable-rate and fixed-rate countries (with the variable-rate share: 0.23, se 0.16, in the rises; 0.41, se 0.18, in the cuts); the fitted intercepts (+0.40 rises, −0.22 cuts) move with the ECB's rate; in total, in the cuts, reported margins fell (banking union −0.08) while the euro-area customer margin widened (+0.17). The pooled 2022–26 margin slope (+0.25) halves without 2023 (+0.13, se 0.05).

## Open issues for the next improvement
1. Error rates ignore year-to-year variation in the true slope (sd about 0.15 from 2014–26; the round-5 economist gets about 14% fail / 74% support for the pooled row). Show a row with total error.
2. Pre-register the deposit leg directly (deposit slope below half the loan slope, loan slope at least 0.10), and give the without-Malta standard error (about 0.21) and its error rates now.
3. Asset-side swaps and covered-bond funding as the leading explanation for the fixed-rate group's flat reported margin; a swap-rate benchmark (ECB yield-curve data, YC dataset) for loan and deposit margins; the structural deposit hedge's sign.
4. Size the reserve effect: deposit-facility interest over interest-earning assets (SUP total assets or interest-earning assets, new series); net the TLTRO (ILM longer-term refinancing operations) against the €132bn.
5. Deposit-market rival: bank concentration (ECB structural financial indicators, if free); Belgium's state note of September 2023 and Italy's retail government bonds as dated deposit shocks (primary sources needed).
6. Density: the dek (about 70 words) and the reported-margin section need cutting; several qualitative statements were removed in the round-5 corrections because no source was saved (hedge sizes by country, business abroad by group, levy countries).
7. Shared chart code (reference lines, whiskers, group dividers, scatter): see `ops/site-feedback.md`, run 50.

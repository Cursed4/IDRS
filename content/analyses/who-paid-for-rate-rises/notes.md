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

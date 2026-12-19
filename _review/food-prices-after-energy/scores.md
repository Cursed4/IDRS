# Review panel: food-prices-after-energy (revision of 18 December 2026, run 44)

The page was published on 17 December 2026 under the earlier two-reviewer rule. This file records the five-reviewer panel (owner's gate, `ops/NOTES-FROM-EGE.md`: bar 8.0 average, none below 7.0, at most 8 rounds) for its first substantive revision. Each `v<N>/` holds piece.md, charts.json, values.json, the built page and, under `data/`, the data files of that version (the live `docs/data/` keeps the published version until the revision passes).

## Round 1 (v1), 18 December 2026, run 44: average 7.64, blocked
| Tutor | Finance | Economist | Fact-checker | Designer |
|---|---|---|---|---|
| 8.0 | 7.7 | 6.9 | 8.0 | 7.6 |

- Mismatches (hard rule): FAO rise since December 2019 30.9% (31.0% unrounded; script took it from the two-decimal chart value); drift 9.6 beside "1.4% a year" (redone 9.7) and 5.7 beside "0.8%" (redone 5.5): print 1.39 and 0.82; table note "−2.0 against 4.5" (should be −4.5); standfirst "meat, never fell" (fell 13% June 2022 to January 2024; rose over March 2022 to December 2025 only).
- Economist (6.9): the five-part model fits worse (BIC, AIC; 12-month out-of-sample RMSE 3.57 against 3.16); meat not significant in either half of the fit (0.53, t 0.7; 0.87, t 1.7); fall effect depends on grouping (1.4 to 2.9); possible double-counting of US meat in the FAO meat index; 24- and 36-lag pass-through 1.77; "minority" close to built in (share 35% to Dec 2021, 29% to Dec 2022, 16% now); disproof test rare (three episodes); ratio-trend figure ranges −3.5% to +5.9% by trend choice.
- Finance (7.7): five-part fall effect −2.3 has s.e. 1.0, so "not 3.7" is unsupported; dairy and sugar noise adds +0.6 (−2.9 without); 24-month lags undisclosed; meat as hypothesis; check the ratio against all-employee earnings.
- Tutor (8.0): standfirst outruns the regression ("further down the chain" is a residual); farm-price PPI (WPU01) as the rival for the residual; drift decimals; minus signs and units.
- Designer (7.6): meat title not shown by its chart; ratio title breaks on "post-"; table headers wrap on phones; strip jargon; h3s repeat chart titles; "independent recomputation" in the revision history may imply a person.
- Response in v2: meat demoted to a hedged secondary result; claim and lead finding put back on the commodity share, now charted across six estimates (16% to 32%); 24-month lags reported; fall effect with its s.e.; all-employee ratio (0.4% cheaper, against 3.0% for production workers); trend sentence given as a range; drift to two decimals; minus signs; shorter table headers.

## Round 2 (v2), 18–19 December 2026, run 44: average 8.00, none below 7.0, BLOCKED by the hard rule
| Tutor | Finance | Economist | Fact-checker | Designer |
|---|---|---|---|---|
| 8.1 | 7.4 | 7.8 | 8.7 | 8.0 |

- Mismatch (hard rule): the screen-reader description of the out-of-sample chart ("lowest 100 in 3 periods"; "highest 115 in 4 periods from 2026-08") came from chart_outofsample.csv stored to one decimal and rounded again (true: 2 periods; 5 from 2026-07). Fix: two decimals. Also flagged: ratio title "highest since 2020" (last as high February 2018); AHETPI vintage header.
- Process fault: the working tree was changed during the round (v3 edits and a stash/pull), which the fact-checker saw. Do not touch `docs/` or `content/` while a round is running; prepare the next version in a copy.
- Finance (7.4): measure US farm prices (WPU01) and say "world prices as the FAO measures them"; "narrow band" for 16–32%; print the 12-month forecast; gas +200% in 2026; "10% rise" is 10 log points; ~1.0 of the 4.6 comes from pre-2020 FAO moves.
- Economist (7.8): "at most 49%" is a 95% limit; 36/48-month lags (whole-sample 26%, 34%, top 51%); the direct error-correction test of the wage anchor fails (pre +0.010, t 1.1; whole −0.012, t −1.3); break down the title's window (commodities 0.0, drift 5.2, actual 13.0); disproof fails could be US-only shocks.
- Tutor (8.1): put the 3.7-point answer in the short answer; farm prices; reply non sequitur; oil causal wording with s.e.; gas.
- Designer (8.0): shares chart emphasis on the wrong bar and no ranges; ratio title; lead subtitle for the band and Brent's 2026 rise; table headings and bold totals; plainer strip.
- Response in v3: US farm prices added (29% before 2020, 33% whole sample; 25% and 31% beside the FAO index); 36- and 48-month lags; twelve estimates, 16% to 34%, claim "about a sixth to a third"; main estimate dark and last; window breakdown in the short answer; error-correction test reported and the hypothesis called weak; forecast and gas; five-part table cut to a paragraph; prose cut to about 2,280 words; two-decimal chart files.

## Round 3 (v3), 19 December 2026, run 44: average 7.84, CLEAN (no figure mismatch)
| Tutor | Finance | Economist | Fact-checker | Designer |
|---|---|---|---|---|
| 8.0 | 7.6 | 7.8 | 8.4 | 7.4 |

- Fact-checker: about 75 figures and about 2,000 raw values against live sources, no mismatch; one misleading sentence (−3.5% to +5.9% read as one trend path); 12 charted against 14 quoted estimates; "% a year" for log-point rates; the lead annotation colour.
- Economist (7.8): combining variants breaks "about a third" (farm prices with 36/48-month lags 38–39% whole sample; 36-month lags since 2020 44%); since-2020 fits leave nothing unexplained by construction; the wage side of the anchor has the wrong sign; "of the 33.7% rise" should be log points.
- Finance (7.6): test the general-inflation rival with core CPI; "minority" is near arithmetic; margins; factory-gate prices as a leading reading; mark in-sample estimates.
- Tutor (8.0): standfirst logic ("because ... so"); "adds"/"shifts" are causal; test core CPI; disproof escape clause.
- Designer (7.4): standfirst grammar; plain short answer; shares chart labels and count; subheads out of step with charts; lead annotation colour.
- Response in v4: the full 36-model grid (12 per fitting period; before 2020 16% to 36%, upper limit 46%; 2006–2026 20% to 47%; 2020–2026 26% to 69%), charted as lowest and highest per period; core CPI added (groceries +9.2% against core by December 2022, +4.3% now; no pull-back detected); wage-side test (wrong sign); hypothesis changed to a step in the relative price of food that nothing pulls back; plain short answer; causal verbs replaced; units in log points; lead series reordered so the grocery line and its label share a colour.

## Round 4 (v4), 19 December 2026, run 44: average 7.80, BLOCKED by the hard rule
| Tutor | Finance | Economist | Fact-checker | Designer |
|---|---|---|---|---|
| 8.2 | 7.6 | 7.0 | 8.4 | 7.8 |

- Mismatches (hard rule): groceries against core prices "4.3%" and "9.2%" redo from the displayed rises (133.7/128.1, 123.8/113.3) as 4.4% and 9.3% (unrounded 4.35, 9.23): print the index levels to two decimals or compute from displayed. Also: "worth about 3½%" against 22% × 0.145 = 3.2 (print 3.6 log points and the 25.2 log fall).
- Three reviewers (tutor, finance, economist, designer too): the relative-price conclusions ("against pay it has gone; against other prices half remains") depend on December 2019 as base. Against pre-2020 fitted trends: against production-worker pay +2.0% (5.9% on a 2010–19 trend; all-employee pay +4.8%); against core prices −0.4% (December 2019 sat about 5% below the core trend). Against 2015–19 average the core ratio is +0.1%. Before 2020 the 83-month change in the grocery/core ratio had s.d. 5.9 (range −9.7 to +7.4), so 4.3% does not "contradict" general inflation.
- Economist (7.0): a 12-month-horizon pull-back regression has the error-correcting sign (gap to pay trend −0.45, t −3.0 whole sample; −0.22, t −1.3 before 2020; core −0.33, t −2.1; overlapping months inflate t), so "nothing pulls it back" is not robust. A mechanical cost index fitted to 2006–19 twelve-month changes (farm prices plus wages, or plus core prices) predicts 21–27 of the 29.0 log points: the "unexplained" half is mostly ordinary cost growth above trend, the page's own fourth explanation, untested. The grid cannot fail "minority" (needs pass-through above about 0.5); lag fits use different start months; on a common 2010–19 sample the range is 13% to 31%.
- Finance (7.6): base-date dependence; claim wording "has not reversed" against body "half reversed"; test persistence of the relative price itself (AR(1) half-life); retailer-margin PPI, food-manufacturing labour costs, USDA food-dollar farm share (new data); print the 1.7 ± 2.4 forecast as a dated band.
- Designer (7.8): grocery prices change colour between charts (oxblood in the lead, ink in the predictions chart); ratio chart should carry the core ratio and the pre-2020 trend; shares chart title contradicts its middle bars ("only fits to the shock itself"); "April 2022" beside a March title; curly quotes; a table for the pull-back coefficients.
- Fact-checker (8.4): 1,564 BLS values, the FAO file, Brent and EU food all match live sources; Sources list omits CPILFESL; monthly_data.csv is not "all series"; "the wrong sign" applies to all three positive coefficients; grid fits with 36/48 lags start in July 2007/2008; "before December 2019" should be "up to".

## State after run 44
Best clean version: **v3 (7.84)**. Rounds used: 4 of 8. Next: v5 as set out in `ops/current.md`.

## Round 5 (v5), 19 December 2026, run 45: average 7.98, clean (no figure mismatch), below the bar
| Tutor | Finance | Economist | Fact-checker | Designer |
|---|---|---|---|---|
| 8.3 | 7.8 | 7.3 | 8.7 | 7.8 |

- Mismatches: none in figures (fact-checker ~70 figures with independent code; tutor ~45; finance ~45; economist reproduced all 506 values; designer recomputed the main ones). Documentation only: SOURCES.md entries for chart_ratio.csv (still described as the ratio, now gaps to trend) and chart_outofsample.csv (farm-and-pay column missing); chart_eu.csv "since 18 December" against a 19 December revision; the oil-beside-FAO specification (two six-month blocks) not described.
- Economist (7.3): "back on trend" depends on the first year of the fitted line: against core −0.4 (2005), +5.4 (2008), +8.5 (2010), +14.0 (2012); against pay −3.5, +0.1, +2.5. The twelve-month pull-back regressions are what detrended random walks give (median −0.52; observed pre-2020 values show less reversion than 90–94% of draws). "Because" is causal; cost index fragile. Disproof rarity comes from the 24-month calm window (18 with a 12-month window).
- Tutor (8.3) and finance (7.8): the claim's "because" is near-circular/causal and contradicts the hypothesis' direction; lead the evidence with the robust result; "a sixth" vs 13% common-sample minimum; disproof test does not test the relative-price claim; "Rival three fails" overstates; "April 2022" vs March in the title.
- Designer (7.8): lead chart should show pay; same style means different series across charts (dashed red = Brent and farm-and-pay; oxblood = groceries and "against core"); phone tables wrap; "pre-/2020" title break; title % against subtitle log points; "the earlier draft's own".


## Round 6 (v6), 19 December 2026, run 45: average 8.16, MET THE BAR (none below 7.0; fact-checker found no figure that disagrees with the data) — PUBLISHED
| Tutor | Finance | Economist | Fact-checker | Designer |
|---|---|---|---|---|
| 8.3 | 8.1 | 7.8 | 8.8 | 7.8 |

- Fact-checker (8.8, ~120 figures with independent code): no figure mismatch. Notes: ratio-chart title's 4.4%/9.3% were redone from rises printed only in the text (CSV gives 4.35/9.23); SOURCES.md said vintages were in "the file's column header" (fetch.py renames it `value`); name the random seed.
- Tutor (8.3): pass-through figures were described as the effect of a "10% rise" but are per 10 log points (a true 10% gives 1.39, not 1.45) — present on the live page since 17 December; standfirst "a seventh" gives 3.6 not 3.7; the 18.7 sentence reads as belonging to the 2022–25 window; margins rival answered too strongly; disproof test weak.
- Finance (8.1): margins tested with the wrong instrument (suggests BLS supermarket margin PPI PCU445110445110); claim mixed two samples ("an eighth" from the common sample); standfirst 3.7 vs window 0.0 reads as a contradiction; disproof weak.
- Economist (7.8): "pay has caught up" against trend lines holds only for early start years (2011 line +6.6, 2015 +18.1); 47% in the strip omits the 69% of 2020–26 fits; report the omitted one-month anchor tests and the placebo; standfirst picks the smallest pass-through (give 3.7 to 4.5).
- Designer (7.8): lead chart can't show its own title (pay and groceries 3 points apart); same encodings across charts; h3s repeat chart titles; cost-table header wraps on phones; factory-gate step has no chart.

### Published version: v6 with round-6 corrections only (no new data, no new figures beyond values already computed by the script)
Pass-through relabelled "per 10 log points" (numbers unchanged; revision history says so); standfirst prints the elasticity (0.145, up to 0.177) and the 3.7–4.5 range; claim "about a sixth to just over a third" and "since December 2019 pay has risen more than grocery prices"; strip objection adds 69% (2020 to 2026); the 18.7 sentence says "since December 2019"; the start-year sentence now says lines from 2011 on put groceries well above trend (data file extended to every start year 2005–2015) and the argument says the pay result against trend holds only for lines starting before 2008; ratio-chart title without the 4.4/9.3 figures; margins rival softened (comparison cannot see a retail mark-up); "a pass is weak evidence"; oil specification named; random seed named; SOURCES.md header wording; band label adds pay +17%; "surprise" heading reworded.
Not done (for the next improvement, files in `_review/food-prices-after-energy/next-improvement/`): BLS supermarket margin index (PCU445110445110: +44.6% Dec 2019–Nov 2026 vs groceries +33.7%, but on its 2005–19 trend of +1.5 log points a year it is back at 0.0% after +7.2% in March 2020); a factory-gate chart; lead-chart legibility; one-month anchor tests and the placebo on the page; pre-2005 history for the trend lines.

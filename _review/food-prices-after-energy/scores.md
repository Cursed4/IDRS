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

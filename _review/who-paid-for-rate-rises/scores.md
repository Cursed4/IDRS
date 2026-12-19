# Review scores: who-paid-for-rate-rises

Owner's gate (ops/NOTES-FROM-EGE.md, 18 Dec 2026): publish at an average of 8.0 or more with no reviewer below 7.0, at most 8 rounds; never publish a version in which the fact-checker finds a figure that disagrees with the data.

## Round 1 (v1, run 43, 18 Dec 2026): average 7.20, blocked
| Reviewer | Score |
|---|---:|
| Admissions tutor | 7.4 |
| Finance professional | 7.0 |
| Sceptical economist | 6.5 |
| Fact-checker | 7.6 |
| Designer | 7.5 |

Mismatches: net June 2022 shown as €202bn and, at constant stocks, €201bn (same quantity); fixed-group cuts +0.42 against loan 0.00 and deposit −0.43 on the bar chart (+0.43). Wording: "savers everywhere got about a quarter" (country range 8% to 50%); "only once the ECB was cutting" (firms' margin in the fixed group widened in the rises); "loan rates did not fall at all" (mortgages +0.39, firms −0.61); Limits said households and firms could not be separated (the script separates them); "Slovakia is the exception" (Belgium too); Malta's notice-deposit gap not listed.
Main points: answer "who paid" in euros with four parties (borrowers, savers, banks, Eurosystem on reserves); make the household/firm split the main exhibit; rival 1 (end of the negative-rate squeeze) overlaps slow repricing and should be conceded as inseparable; the forward test (+0.10 against a 0.13 miss) is weak and stated two ways; regulated savings rates (France) untested; phone chart squashed at tablet widths (shared code).
Process: analyse.py was changed while the round ran (rounding rule), which the fact-checker caught. Do not touch files during a round.

v2: four-party euro table; lead chart is the fixed-rate group's household and firm margins; margins computed as rounded loan rate less rounded deposit rate (all changes add up); test on the household margin (forecast +0.20, typical miss 0.19, about one in seven chance of failing if right) conditional on the ECB within half a point of 2.50%; rival 1 conceded; country range for deposit pass-through; Slovakia's mortgage-rate rise; Malta and Luxembourg noted; phases bar chart dropped.

## Round 2 (v2, run 43): average 7.52, blocked
| Reviewer | Score |
|---|---:|
| Admissions tutor | 7.4 |
| Finance professional | 7.0 |
| Sceptical economist | 7.4 |
| Fact-checker | 8.2 |
| Designer | 7.6 |

Mismatch: fixed-group overall margin in the rises +0.06 on the page, 0.05 in table_robustness.csv (the table averaged country margins, the page group-average rates); the lead chart's firm figures were country-margin averages too. Eurosystem line counted the deposit facility only (€4.05tn sat in current accounts in June 2022, charged below an exempt tier; TLTRO interest left out), so "−€3bn" and "+132" are partial and the ranking "borrowers, savers, the central bank, banks" was wrong (banks 51 + 132 = 183 > savers 140). "The two measures differ because banks hold more deposits than loans": wrong (loan rates rose only 1.60). Reply in the strip conceded the objection (household widening in the cuts was half deposits: +0.35 loans, −0.33 deposits). Forward test too easy (any rise passes; R² of the gap alone 0.24; forecast +0.11 to +0.34 dropping one year); "survives" other dates hid +0.23; firms' +0.06 not robust (weighted firm margin in the rises +0.06, not +0.56); 86%/30% undated; Malta period; Austria; units mixed.
Design: phone labels on the lead chart lost their subject; colours of the same group changed between charts; page long on phones.

v3: one method throughout (group-average rates, rounded) for every margin, chart and robustness row; lead chart = household margin, fixed against variable group; firms described as the weaker case with both averages; Eurosystem moved out of the account table into a paragraph saying it is deposit-facility interest only; ranking removed; the 25%/73% explanation corrected; volume effect (+50, +24 at June 2022 stocks); test has a second leg (household loan rate at least 0.10 higher) and states the 14% chance of no widening and the leave-one-year-out range; rival 1 conceded as inseparable in the regression, timing kept; France tested by leaving it out; "same 2.00%" table dropped; group chart dropped.

## Round 3 (v3, run 43): average 7.68, blocked
| Reviewer | Score |
|---|---:|
| Admissions tutor | 8.0 |
| Finance professional | 7.3 |
| Sceptical economist | 7.3 |
| Fact-checker | 8.2 |
| Designer | 7.6 |

Mismatches: "2023 −0.36" in the model's record (chart CSV gives 1.78 → 1.41, −0.37: the model used unrounded margins); "On deposit-facility interest alone, banks gained more in the rises than savers did" (+132 < +140; true only with the €51bn added). Wording: "reserves in current accounts were charged below an exempt tier" (backwards); "at June 2022 stocks" (totals, not each category: +78/+15 with mix held); "savers paid as much as borrowers" (in rate terms only); margins in % in one place; "retail deposit rates never went below zero" (firms' did); firm range understated (+0.06 to +1.12); Rival 3 switched to the overall margin.
Main point (three reviewers): the forward test passed under the boring outcome and under the squeeze rival alike. The economist proposed a cross-country test (gap order against margin-level order). Finance: split the margin into deposit and loan legs against the ECB rate; name the payer of reserve interest.

v4: claim and test rebuilt on a cross-country panel (18 countries, 2004–2026, 351 country-years, year effects, errors clustered by country): each point of gap +0.24 (s.e. 0.05) to the next year's household-margin change, starting margin −0.02 (0.02); year-by-year slope positive in 18 of 21 years. Test: the slope for the year to October 2027 is zero or below. Group time-series model dropped. Deposit and loan legs against the ECB rate; taxpayers named; €183bn sum written out; constant-mix figures; Rival 3 on the household margin (+0.60 without France); lead-chart cuts label in ink; flows chart band figures; heading renamed; ECB now 2.50% stated.

## Round 4 (v4, run 43): average 7.70, no figure mismatch (none below 7.0)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 7.4 |
| Finance professional | 7.3 |
| Sceptical economist | 7.4 |
| Fact-checker | 8.6 |
| Designer | 7.8 |

First round with no figure mismatch: v4 is the fallback under the owner's eight-round rule.
Main points: "the ECB's moves are common to all and taken out by the year constants" is wrong (rises widen margins where mortgages float; slope for the year to October 2026 was +0.02); the gap result is close to accounting (loan leg +0.29, deposit leg +0.05 per point): the real content is that deposits do not offset the book roll; the reply on the squeeze rival overstated (starting margin −0.05 to −0.09 under other specifications); the €183bn > €140bn comparison leaves out TLTRO, current-account charges and bond funding; "18 countries" (9 to 18); "one year in seven by chance"; France "fell most" only within the fixed group; sign wording on the legs against the ECB rate; country chart used the overall margin.
Checks that held: country effects (gap 0.24, s.e. 0.07), other window months (0.18 to 0.31), without crisis years, dropping any country (0.21 to 0.28), new and existing rates entered separately (+0.24, −0.24).

v5: claim restated on the deposit side ("banks do not pass mortgage repricing back to savers"); panel with controls for the starting margin and variable share × the ECB's move (during the year and the six months before): per point of gap, loan rates +0.19 (0.03), deposit rates +0.04 (0.02), margin +0.15 (0.03); starting margin −0.05 (0.01), conceded as partial recovery; yearly slope with controls positive in 16 of 21 years, at least +0.16 each year since 2022; a slope under 0.05 counts as no support; €183bn comparison dropped; country chart now the household margin; firms described with their full range; wording fixes.

## Round 5 (v5, run 43): average 7.54, blocked (economist below 7.0)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 7.6 |
| Finance professional | 7.6 |
| Sceptical economist | 6.3 |
| Fact-checker | 8.6 |
| Designer | 7.6 |

No figure on the page disagreed with the data (fact-checker). Tutor and designer noted that group changes (from group-average rates) differ by 0.01 from the average of the country bars (−0.38/−0.39, +0.68/+0.69, −0.96/−0.95, +0.60/+0.61): a method note was added.
Main points: "the deposit half is a choice" not earned — before 2015 deposit rates followed most of the repricing (deposit +0.11 of loan +0.16; margin +0.05, s.e. 0.08), so the pooled result comes from 2015–26 and could reflect the zero floor; no model says deposit rates should follow the loan book; the margin test mostly measures the loan leg; "16 of 21" against the page's own 0.05 bar is 12 of 21; "as it will" states a forecast as fact; "a third as much" compares raw coefficients (per s.d.: 0.08 against 0.04); Eurosystem missing from the short answer; "Kept by banks" reads like profit; "because most loans are fixed" not shown by the files; mix effect reverses in the cuts.

v6: claim limited to "since 2015 deposit rates have not followed the repricing of mortgage books"; panel by period in a table (2004–14 / 2015–21 / 2022–26 / country effects), with 2022–26 (deposit rates off the floor) as the informative period: loan +0.28, deposit +0.03; test threshold 0.05 (12 of 21 past years, every year since 2022); rival 1 per standard deviation; Eurosystem in the short answer; "net customer interest"; mix effect by phase; wording fixes.

## Round 6 (v6, run 43): average 7.36, blocked (economist below 7.0; mix figure misdescribed)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 7.6 |
| Finance professional | 7.2 |
| Sceptical economist | 6.6 |
| Fact-checker | 7.8 |
| Designer | 7.6 |

Fact-checker: no figure disagreeing with the data. Finance: "in the cuts the mix moved the other way (€15bn)": €15bn is the constant-mix change; the mix effect is €24bn − €15bn = €9bn (a reader redoing the sum gets 9): treated as a mismatch. Main points: the "since 2015" break is not statistically clear (deposit slope 0.11 → 0.03, z about 1.4; within-country 2022–26 deposits +0.08 of +0.19, s.e. 0.09); pre-2015 deposit result rests on crisis years; the 0.05 threshold was missed in four of seven years 2015–21, when the claim says deposits did not follow; yearly deposit slopes swing (0.01, 0.18, −0.08, −0.31, 0.21 in 2022–26); the disproof strip omitted the controls (without them the 2026 slope is −0.03); reserves caveat had the direction wrong (current accounts were charged in June 2022, so leaving them out understates the swing); Bulgaria in U2 from 2026; "mostly well above zero" generous; the "cuts" phase includes 11 months of pause (+0.49 ending June 2025).

v7: pruned. Claim: margins widen where the book still reprices upward because deposits catch up with only part of it; no 2015 break claimed (difference "not statistically clear"); yearly table published with deposit slopes shown as unstable; within-country 2022–26 figures stated; test is a sign test with controls named (positive every year since 2014; single years noisy); phase renamed "cuts and pause" with the June 2025 figure; mix effect €28bn/€9bn; reserves caveat corrected; Bulgaria noted.

## Round 7 (v7, run 43): average 7.60, blocked (figure mislabelled)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 7.4 |
| Finance professional | 7.8 |
| Sceptical economist | 7.4 |
| Fact-checker | 7.8 |
| Designer | 7.6 |

Mismatches: "Ending that phase at the last cut, in June 2025, the widening is +0.49": +0.49 is the robustness row that also starts in December 2023; May 2024 to June 2025 gives +0.45. "Malta (variable, little change)": on the household chart Malta moved −0.61 in the rises (the description was left over from the all-customer chart). Within-country 2022–26 figures were not in any CSV and the margin estimate (+0.10, s.e. 0.10) was left out. The strip's reply used 2026, a year in which deposits still lagged.
Main points: the within-country result does not rule out full catch-up; the test is a sign test on one noisy estimate; the start year "since 2014" was chosen after seeing the data (16 of 21 overall); in 2025 the margin widened through deposits, not loans; Belgium should be left out as well as France; deposit-market structure untested; plain wording of "gap"; phase names inconsistent; Eurosystem not named as a payer in the short answer.

v8 (final round under the eight-round rule): +0.45; Malta and Luxembourg described from the household chart, with the firms/all-customer contrast; within-country row added to table_panel.csv and reported with all three standard errors ("full catch-up cannot be ruled out"); z for the period difference computed (1.6); years in which deposits kept up (2006, 2009, 2011) in the reply and the test; record "16 of 21, all 13 since 2014, 12 at 0.05 or more"; 2025 deposit-driven widening stated; Belgium left out (+0.69); household overnight rate 0.00 → 0.39 (9%); Eurosystem in the short answer; phase names "cuts and pause" throughout; limits add deposit-market structure.

## Round 8 (v8, run 43, final round): average 7.86, blocked (two figures do not reproduce)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 8.0 |
| Finance professional | 7.8 |
| Sceptical economist | 7.3 |
| Fact-checker | 8.6 |
| Designer | 7.6 |

Fact-checker mismatches: "z = 1.6" was computed from the displayed (rounded) coefficients and standard errors; from the unrounded estimates it is 1.4. Within-country "+0.19, +0.08, +0.10": a reader computing 0.19 − 0.08 gets 0.11 (unrounded 0.104); the same in the 2026 yearly row (0.36 − 0.21 = 0.15 against 0.16).
Main points: test still a sign test (suggested: deposit slope below half the loan slope and margin slope at least 0.10, or the four high-gap countries widening more than the negative-gap ones); reserve swing (about €132bn on the deposit facility) should be in the dek; the reply's catch-up years are individually noisy; Austria and Italy also widened in the cuts; regulated savings (Livret A, Belgian rules) and deposit-market structure untested; yearly slopes deserve a chart.

## Outcome under the owner's eight-round rule (ops/NOTES-FROM-EGE.md, 18 December 2026)
No round reached the bar (8.0 average, none below 7.0). Rounds whose reviewers found no figure disagreeing with the data: round 4 (v4, 7.70) and round 5 (v5, 7.54, economist 6.3). Highest-scoring of these: **v4, 7.70**. Published v4 in run 43 with corrections of wording only, all from round 4's own points and using only figures already in v4's values (all 92 reproduce unchanged from the current script): "up to 18 countries"; "was associated with"; the reply softened ("predicts little … the gap predicts more"); the wrong sentence on year constants replaced by the round-4 economist's correction (rate rises work against the prediction); the €183bn comparison removed and the reserves caveat corrected in direction; France "fell most in the fixed-rate group"; "one year in seven by chance" replaced by the past count and "weak test"; sign wording of the deposit and loan legs; "savers and firms"; the hypothesis marked as a prediction. v8 holds the better-tested text for the first improvement.

# Revision (run 50, 19 December 2026), started from v8

The revision's rounds are counted afresh under the owner's eight-round rule for an improvement (as the food revision did in runs 44–45). Bar: average 8.0 or more, none below 7.0, and no figure that disagrees with the data.

v9: reported net interest margins by country (ECB supervisory statistics, SUP I2120, all supervised institutions, first halves of 2022, 2024, 2026) against the customer margin averaged over the same months: slopes 0.54 (rises, 18 countries, correlation 0.78) and 0.51 (cuts and pause, 17, 0.81); household deposits over loans added to the panel (gap slope 0.25 unchanged; the ratio lowers deposit rates, −0.10, se 0.04); yearly slopes charted; test with an undecided band (0 to 0.10) and error rates (6% false fail at the pooled 0.25; 50% fail with no effect); margin slopes shown as loan slope less deposit slope, both rounded (fixes round 8's 0.19 − 0.08 mismatch); z from unrounded estimates (1.4), stated as "less than two standard errors"; Austria and Italy noted; reserves swing in the standfirst.

## Revision round 1 (v9, run 50): average 7.88, blocked (one figure from tie-rounding)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 7.9 |
| Finance professional | 7.4 |
| Sceptical economist | 7.1 |
| Fact-checker | 9.2 |
| Designer | 7.8 |

Mismatch (fact-checker): the cuts' leave-one-out maximum 0.56 should be 0.55; six-month averages that end in an exact half were rounded by binary accident (Austria rises 1.03 against 1.04, Belgium cuts 0.40 against 0.41, Slovakia cuts 0.26 against 0.27 in table_nim.csv). About 120 other figures confirmed.
Main points: the reported-margin link is largely between groups (allowing for the variable share: rises 0.23, se 0.16; cuts 0.41, se 0.18); deposits over loans add in the rises (Malta); in total and in the fixed-rate group reported margins fell or stayed flat in the cuts while the customer margin widened (SSM total −0.08 against euro-area customer +0.17), so "did not hide it" overstated; structural deposit hedges unnamed; consolidation abroad: Finland and Luxembourg; TLTRO in the H1 2022 baseline; the group-bar chart's title contradicted by two of its four pairs (chart by country asked for); yearly chart title overstates the small positive years, needs the 0 and 0.10 lines; the test's standard error should come from the October 2026 design (gap tied to the variable share, R² 72%), and its error rates assume 2022–26 carries over; strip reply garbled; subheads sitting on charts look like captions; revision-history entry self-contradictory; robustness range should include the June 2025 ending (+0.45).

v10: reported-margin section rewritten (controls for the variable share and deposits over loans; without Finland and Luxembourg; SSM total against the euro-area customer margin; the fixed-rate group's reported margin did not follow; TLTRO baseline; structural hedges in the objection); claim no longer says reported margins follow; country chart for the rises replaces the group bars; yearly chart retitled ("by 0.10 or more in only 8 of 13") with supportive years dark; test standard error from the October 2026 design (0.17) with rates under the 2022–26 and 2015–21 slopes; half-up decimal rounding of six-month averages; strip reply rewritten; subheads given a lead sentence; revision history and download dates corrected; robustness range from +0.45.

## Revision round 2 (v10, run 50): average 7.94, blocked (below the bar; one wording claim false)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 8.0 |
| Finance professional | 7.6 |
| Sceptical economist | 7.4 |
| Fact-checker | 8.9 |
| Designer | 7.8 |

No number disagreed with the data (the fact-checker redid about 100). Wording: "Each country's household margin moved one way in the rises and the other way in the cuts" is false for Austria, Italy and Slovakia (15 of 18); "reserve income outweighed it" in the objections stated an untested reason; +0.45 not in the robustness table.
Main points: the disproof in the strip must name its controls (without them the 2026 slope is −0.03); error rates mixed the panel's pooled slopes with the single-year test (yearly averages give 1%/94% and 36%/41%); a reported-margin slope near a half is what accounting gives even with full pass-through, so "about half" says nothing; split the fixed group's margin against the ECB rate (loan leg +2.35, deposit leg −1.67 in the cuts) to show why reported margins stayed flat; B01 is the banking-union total; strip reply should concede the fixed-rate cuts and cite the catch-up years' deposit slopes; claim's "because" should be marked a hypothesis; yearly chart title overstates (only 2019, 2022, 2023 two standard errors above zero); country chart lacks group markers; TLTRO netting and bank levies (new data); a scatter for the slope.

v11: strip disproof names its controls; claim states the mechanism as a hypothesis; reply cites deposit slopes 0.67, 0.70, 0.48 and concedes the fixed-rate cuts; standfirst in testable form; error rates from the average yearly slopes in a small table; "about half" dropped with an accounting note; fixed-rate group split against the ECB rate; euro account's deposit-facility fall (€84bn) against net customer interest (+€39bn); banking-union label; 15 of 18 countries; +0.45 "computed separately"; within-country legs named; yearly chart retitled ("clearly above zero in only 3"); levies in limits; "In 2004–14".

## Revision round 3 (v11, run 50): average 8.02, blocked (three error rates do not reproduce from the figures shown)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 7.8 |
| Finance professional | 7.8 |
| Sceptical economist | 7.4 |
| Fact-checker | 9.3 |
| Designer | 7.8 |

Met the bar on scores (8.02, none below 7.0) but the tutor found a figure mismatch: the error-rate table used the unrounded standard error (0.166) while the page shows 0.17; from 0.17 a reader gets 2% (not 1%), 28% (not 27%) and 41% (not 40%). Not published (hard rule). The fact-checker (about 120 figures, none wrong) flagged wording: "the gauge matters for deposits, not for the result" (the deposit ratio lowers loan and deposit rates alike, −0.10 each); +0.47 comes from a model whose customer slope is 0.24 (0.14), not the 0.23 (0.16) quoted beside it; 2019 is only just two standard errors; "on average" for the fixed group; revision-history labels.
Main points: the 2027 test is identified mainly by Malta, Germany, Slovakia and Luxembourg (70% of the gap's residual variation), not by the fixed-rate group; a support reading without loan repricing (2015, 2025) shows no mechanism; error rates too favourable (2024–26 average 0.23; year-to-year variation; t distribution); the reported-margin link is mainly between groups; "the reason shows" overstates an identity; the ECB rate is the wrong benchmark for long fixed mortgages (swap rates; new data); "margin" read by analysts as net interest margin; wholesale funding costs absent; cuts-phase group chart; dashed 0.10 line and standard errors on the yearly chart (shared chart code); country chart group dividers.

v12: error rates computed from the displayed standard error, with an undecided column and a 2024–26 row; the test's identifying countries named, a leave-Malta-out reading and a repricing condition committed (8 supportive years on that rule); deposit-ratio sentence corrected; model-consistent slope beside +0.47; "consistent with" for the ECB-rate split, with the benchmark caveat; the reported-margin link qualified as mainly between groups; the "slope near a half" sentence replaced; short answer opens with the €191bn/€140bn/€51bn split; taxpayer inference softened; "mostly followed"; "2019 only just"; revision-history labels.

## Revision round 4 (v12, run 50): average 7.96, blocked (one table cell and one count)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 7.8 |
| Finance professional | 7.6 |
| Sceptical economist | 7.5 |
| Fact-checker | 9.3 |
| Designer | 7.6 |

Mismatches: the error table's "Undecided 4%" for 2022–26 was the remainder (4.6% computed, so 5%; found by four reviewers); "in 15 of 18 … which way depended on its mortgages" is 13 (Malta and Luxembourg flip against type); "z = 1.4 from the unrounded estimates" cannot be redone from the figures shown (1.6); the yearly caption's list of years two standard errors above zero omitted 2010 (the list is since 2014).
Main points: the fixed-rate group sits on the cross-country line in the cuts (common fall of about 0.22 in every country), so it is not an exception and the causal "deposits became less profitable" reading was unsupported; the ECB-rate split is near an identity and the wrong benchmark; the pooled +0.25 rests on 2023 (0.13 without it); the error table's +0.36 is optimistic (pooled +0.25 gives 7%/81%); structural deposit hedges have the opposite sign to the one implied; figures from the new models were in no downloadable file; the strip reply's three years were selective (use 2004–14 pooled); cuts-phase chart missing.

v13: every error-table cell computed on its own, with a pooled-panel row; 13 of 18; z removed ("less than two standard errors of the difference"); caption "since 2014"; fixed-rate group described as on the line with a common fall; ECB-rate split removed; 2023 dependence stated (0.13 without it, also in table_panel.csv); hedge signs stated; table_nim_fits.csv and table_deposit_control.csv added; strip reply on 2004–14 pooled slopes; monthly euro-flow chart replaced by a group chart of reported against customer margins in both phases; key-rates file note in SOURCES.md.

## Revision round 5 (v13, run 50): average 8.10, MET THE BAR, published
| Reviewer | Score |
|---|---:|
| Admissions tutor | 7.9 |
| Finance professional | 7.8 |
| Sceptical economist | 7.8 |
| Fact-checker | 9.1 |
| Designer | 7.9 |

No reviewer found a figure that disagrees with the data (the fact-checker redid about 130, the others 20–60 each). Wording points from the fact-checker: "about one time in four" for 28%; the 0.01 differences between group figures and the average of the country bars (disclosed in the method; now also in the chart caption); unsourced qualitative claims (hedge sizes by country, business abroad by group, TLTRO holders, levy countries, central-bank profits); "firms, whose loans mostly float" without its euro-area basis.
Main points for the next improvement: report the rises' intercept (+0.40) beside the cuts' (−0.22) (done in the published corrections); error rates ignore year-to-year variation in the true slope (about 0.15; pooled row would be about 14%/12%/74%); the pass condition partly re-tests the loan leg (pre-register the deposit slope below half the loan slope); without Malta the standard error is 0.21; asset-side swaps and covered-bond funding as the leading explanation for the fixed-rate group's flat reported margin; the €132bn is gross of TLTRO terms; Belgium's state note (September 2023) and Italy's retail bonds as deposit shocks; bank concentration as a deposit-market rival; the dek and several paragraphs are too dense; yearly chart title relies on standard errors not drawn; country chart title picks Lithuania.

Published: v13 with round-5 corrections only (wording; no new analysis): the fitted intercepts named in the strip, short answer and body with both phases (+0.40 and −0.22, already in values); "a little more than one time in four"; unsourced country lists removed or marked as assumptions; the euro-area floating share of new loans to firms (86%, already in values) for "mostly float"; "gross of their other dealings with the ECB" on the €132bn; the taxpayer inference removed; the group-rounding note in the country chart's caption; intercept rows added to table_nim_fits.csv.

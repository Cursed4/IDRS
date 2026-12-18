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

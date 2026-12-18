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

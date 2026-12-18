# Review panel scores: Does a weaker lira lift Turkish exports? (`lira-and-exports`)

Publishing gate (ops/NOTES-FROM-EGE.md, 17 December 2026): five fresh reviewers each round; publish when the average is 9.0 or higher and no score is below 8.0; a version in which the fact-checker finds a figure that does not match the data is never published; at most 20 rounds, counted across runs.

Each version is snapshotted in `_review/lira-and-exports/v<N>/` (piece.md, charts.json, values.json, the built page and its text).

## Round 1 (18 December 2026, run 29, v1)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.5 |
| Finance professional | 7.4 |
| Sceptical academic economist | 7.3 |
| Fact-checker | 8.0 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.56** |

Not published. **Figure mismatches (hard rule):** changes quoted beside figures the page does not show: vehicles +36.9% (raw 37.0%), clothing −15.9% (−15.8%), nominal lira −58.4% since 2022 (58.5%), 1995–2008 share +19.5% and real lira +65.4% (19.4%, 65.5%); "4.6 points" is per cent; Russia 1.6% without its base year (1.5% on 2025); "1.3 times the usual error" not redoable (12.0 − 0.2)/9.9 = 1.2, and the √3 error is not an observed one; trend quoted as 1.5% a year but the forward test uses the full-sample 1.0%. Every regression figure, index level, table row and the Eurostat and Comtrade totals reproduced.

Main points:
- **All three analytical reviewers:** the disproof test cannot fail or separate rivals (rule −1.4% against trend +2.1%, two-year error about 7.9%; H1 2026 already −8.1%; the OECD's own projection −8.2% for 2027).
- **Finance, economist:** RPXGS (relative export prices) is on file and unused; it rose 15.5% over 2022–25 (CPI rate 24.5%); the rule on it gives 7.0% per 10% (t 1.8); "a cost measure would probably show a larger rise" is a guess, and RPXGS says smaller. The 2023–26 policy context (tightening, real appreciation as a disinflation anchor, minimum wage) is missing (finance).
- **Tutor, economist:** fragile to lags (same year only 2.1%, lag only 2.4%, three years 2.8%, t 1.4) and periods (1998–2008 1.8%, 2009–25 5.8%); levels with trend 1.7% (t 3.4); HAC t 3.6–3.9; quarterly Eurostat 4.0% (t 2.8). 2022 is the share's peak: from 2019 the real lira is 7% cheaper and the share 4% lower. The 2023–25 miss is mostly 2023 (earthquake not mentioned).
- **Economist:** "nominal predicts nothing" is close to an identity: splitting the real change into nominal and relative-inflation parts gives equal coefficients. At an 8% cut-off 2022 (−8.3%) is followed by a loss; windows overlap; with a 1% trend a gain after a fall has about 60% odds anyway.
- **Fact-checker:** "Only the real lira": in the joint regression the real effect has t 1.7; "leaves the effect at 4.6%" (it rises); 95% range should use t(25): 0.6–8.0%; Comtrade chapters sum to the total exactly.
- **Designer:** phone lead-chart band label loses "real lira +24.5%"; plot below the first phone screen; subheads repeat chart titles; nominal bar darkest; no whiskers; table 884px wide; "122.0" collides on chart 3; uneven x ticks on the lead chart.
- **Wording (several):** "My hypothesis" (first person, against site rules); "4% more of Turkey's export markets" reads as points; "turned up in 2022" (rise starts 2023); dollar goods values set against goods-and-services volumes.

## Round 2 (18 December 2026, run 29, v2)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 7.6 |
| Editorial and visual designer | 7.4 |
| **Average** | **7.56** |

Not published. **Figure mismatches (hard rule, rounding):** real lira 2022–25 "+24.5%" computed from 55.0 and 68.5, but 55.0 is shown only in the screen-reader text (unrounded 24.6%); real lira 2019–25 "7.3% cheaper" from a 2019 value the page does not show (unrounded 7.2%). Every regression, path, record and count otherwise reproduced (about 45 figures). SOURCES.md: raw_oecd_eo_tur.csv is reshaped, not "exactly as served"; the as_rule_says column is not described.

Main points:
- **All five:** "the real lira accounts for 4.6% of that fall" reads as 4.6% *of* 12.0%; it is 4.6 points, about two-fifths. Chart 3's "predicted −0.2%, of which the lira −4.6%" has a part bigger than the whole.
- **Tutor, fact-checker, economist:** the hypothesis does not add up: a stopped trend removes a gain, it does not make a loss; the share is 7.7% below even the lira-only path (116.4 to 107.4). Say that about 7–8% is unexplained.
- **Tutor, finance, economist:** the domestic boom can be tested with data on hand: the demand-augmented rule fitted to 1998–2022 predicts +2.0% for 2023–25, making the miss larger. Report it instead of "not tested". Finance: also mention the 2012 jump and the 3.5% without 2012 and 2020–21.
- **All five:** the table uses 10% but the text 8%, so 2020 and the one failure (2022) are missing; rises at 8%: four of eight followed by a loss. Fair base rate against the 2.1% trend is 17 of 29 spans (p of 6 of 7 about 0.14; about four independent episodes).
- **Economist, finance, tutor:** both disproof tests have little power (an 8% fall fails the event test about 34% of the time under the rule and 50% with no effect; the 2027 residual is ≥0 about 43% of the time if the trend has ended). Suggested: cumulative 2023–27 residuals below about −12% (one sd), or falls set against the rule's predicted gain (about 5.5% for an 8% fall). "All nine are positive" is not independent evidence (nested variants on the same 28 years); lead with the 95% range 0.6–8.0%; the RPXGS bar is not comparable per 10% (RPXGS moves 3.8% a year against 9.0%; per one-sd move its effect is smaller); the long-run level effect is about 2% (levels 1.8%, error-correction −0.19). Newey-West t 3.4–3.9 (DW 2.7).
- **Fact-checker, finance:** "inflation has nearly always caught up" is too strong: fully offset in 13 of 27 years with a nominal fall, less than half in five; the decomposition slopes (−0.18, −0.20) are on two-year sums, not comparable with −0.39 (about −0.36 and −0.40 on the rule's basis). "Mirrored" rests on a levels correlation of two trending series (changes −0.52, detrended −0.39).
- **Finance:** reconcile dollar records with falling volume ($254.2bn to $273.2bn goods, +7.5%, against volume −2.5%, relative export prices +15.5%); policy context (real appreciation as the disinflation anchor, credit caps) and producer-price or unit-labour-cost real rates from the central bank are the biggest gaps.
- **Designer:** desktop bar labels collide ("2009–2025Home demand", "(t" wraps); mark the main estimate; t<2 bars in a lighter tint; lead title's first clause contradicted by 1995–2008 ("Since 2008…"); band label colour and phone truncation; "122.0" on the line; table needs a title and 720px width; short answer repeats the standfirst; about 14 phone screens at 390.

## Round 3 (18 December 2026, run 30, v3)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.3 |
| Finance professional | 7.7 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 8.6 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.96** |

Not published. **Mismatches (hard rule, wording):** "the correlation of the two indices is −0.91" is the correlation of their logs (indices −0.94; found by four reviewers); "exports to Russia fell from $10.9bn to $6.7bn, 1.6% of 2023's total" (1.6% is the fall; $6.7bn is 2.6%). Also: 2026 real lira +5.3% is against the 2025 full-year average (5.2% on the same months); the bar chart's source line names RPXGS, which no bar uses. About 60 other figures reproduced by the fact-checker, all matching.

Main points:
- **Economist:** "every method leaves at least 6.8%" and "at most 8.0" are spreads of point estimates; with parameter uncertainty the lira's part of 2022–25 has a 95% range of about −10.2% to +1.4% and the miss is 1.1 forecast errors: the data cannot reject the lira explaining most of the fall. State it as a point estimate with its interval. **Denominator rival** (global shocks cheapen the lira and shrink world imports): on export volume alone the effect is 1.7% (t 0.7), markets −2.4%; export volume on the lira with market growth as a regressor gives 4.7% (t 2.6), market elasticity 1.17: the claim survives the proper test; add it. NW t 3.9 only because residuals alternate (ρ −0.38): drop or caveat (HC t 2.6); levels t 3.4 is OLS with DW 1.2 (NW 2.8). The decomposition parts have t 1.5 and 1.7. Lead with the change correlation (levels −0.91 is mostly shared trend; detrended −0.39). "Relative export prices rose" is not a rise in dollar export prices.
- **Tutor:** "lifts" in the claim is causal while Limits says correlation; use "has come with". The cost-based falsifier at 60% is set for "the whole fall"; the hypothesis is about most, so test at half. Strip reply should carry the 14% and 20% luck odds. Decomposition: the rule with trend expected −0.2% against −12.0%; say the lira and the trend roughly cancelled. The 9.1% refit sentence loses a bright 17-year-old.
- **Finance:** the CBRT publishes PPI- and ULC-based real rates (needs new data); 2022 is both the share's peak and the lira's trough; NW t should not be offered as support; name the minimum wage, policy turn and euro–dollar as untested rivals; bar title "within two years" but bars include three years and levels.
- **Designer:** strip arithmetic (3.3–8.0 points plus at least 6.8% does not add to 12.0; 6.8 is against each method's path with trend); chart 3 title "−0.2%: the lira −4.6%, the trend +4.6%" adds to 0.0; say the parts compound; three trend figures (1.0% a year, 1.5% a year, 2.1% over two years) need labels (1.0 × 2 ≠ 2.1); the lead band annotation is in the real-lira colour; the table's "Share over" column wraps on phones; about 16 phone screens.

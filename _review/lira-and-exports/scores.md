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

## Round 4 (18 December 2026, run 30, v4)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.0 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.90** |

Not published. No numerical mismatch (the fact-checker and the economist each rebuilt every figure from the raw files). **Labelling mismatches (treated as blocking):** per cent changes called "points" ("4.6 of the 12.0 points"; in index points the fall is 14.6 and the lira's part 5.6; found by four reviewers); "That miss … 1.1 times the forecast error … largest three-year miss 12.7%" sits after the 7.7% gap but belongs to the unstated 11.8% gap against the rule with trend (against the lira-only path the ratio is 0.7); "from 2019 the real lira fell from 73.9 to 68.5" reads as 2019–22 (say "from 2019 to 2025"); the −0.88 correlation has no window (1997–2025; −0.87 on 1998–2025); heading "Inflation has offset most nominal falls" against fully in 13 of 27 (more than half in 22 of 27).

Main points:
- **Economist, tutor (the headline):** "about two-fifths" depends on sample and baseline. 2009–2022 fit: 0.65 of the fall in logs; 2003–2022: 0.54; full sample 0.42; against the rule's own trend counterfactual (127.6 in 2025) the lira is about 27%; from 2021 11%, from 2023 74%. On relative export prices the 1998–2022 rule gives 6.6 points, 53% (computed, not shown). Put the range (a quarter to two-thirds) in the standfirst and strip.
- **Economist:** the first disproof test is on the share, which the global-shock rival also moves (markets −2.4% per 10%); set it on export volume with market growth held (the 4.7% specification), and add a nearer single-year test. About 60% of the miss is 2023, when the real lira rose only 3.7%: say the base year drives the attribution. Russia's 1.6% is about an eighth of the fall, not nothing, and re-routing is ignored.
- **Finance, tutor:** test the common-shock rival with peers' XPERF from the same OECD release (fetched in run 30: 2022–25 Poland +6.2%, Czechia +3.4%, Korea +2.3%, Spain +1.7%, Hungary −3.1%, Mexico −5.7%, Italy −6.6%; Turkey −12.0%). Tutor: pandemic gain unwinding (lagged share change −0.39, t 2.1; the dynamic rule with it still predicts −0.4% for 2022–25, computed in run 30). Finance: the policy regime (the real lira partly a policy choice tied to the credit tightening; not exogenous) deserves a paragraph; add interval whiskers on the bars.
- **Tutor:** the strip's objection is not the strongest: the CPI-based measure under 50–80% inflation, or tightening that raised the real lira and cut exporters' credit at once, both unanswered; explain t, log points, forecast error; give one number as the answer (4% at two years, nearer 2% lasting).
- **Designer:** bar labels collide at 1440 ("2009–2025Home demand") and overprint at 768 ("1998–20082009–2025"); lead band annotation cut on phones and "+24.5%" lost; band edge through "122.0" and "55.0"; claim "two-fifths" pulls against chart 3's "roughly cancel"; split the table into falls and rises; shorter lead title; 15.7 phone screens at 390.

## Round 5 (18 December 2026, run 31, v5)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.0 |
| Finance professional | 7.8 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.6 |
| Editorial and visual designer | 8.2 |
| **Average** | **8.04** |

Not published. No wrong number (all five rebuilt the figures from the raw files). **Labelling mismatches (blocking):** "correlation … 1997–2025. In 13 of the 27 years … more than half in 22" (the counts are for 1996–2025; on 1997–2025 they are 12, 26 and 21; found by three reviewers); "24.5%" in free-standing prose where the unrounded rise is 24.6% (24.5% redoes only from the lead chart's 55.0 and 68.5); "a three-year fall of 12% or more" when Turkey's own is 11.96%; the 17 of 29 two-year spans had no window.

Main points:
- **Economist, tutor (headline):** "a quarter to two-thirds" mixes two denominators (fall; shortfall from the trend path) and is a spread of specifications, not the uncertainty (95% range on the central fit: about −11% to 85% of the fall); the hypothesis "not the main cause" is already crossed by four of ten readings, including export prices (53%); the page's own pre-2008 break argument favours the 2009–2022 fit (65%). Base-year sensitivity deserves a table (2019: the lira predicts a gain; 2020: 95%).
- **Economist, finance:** make the peers a test with their own BIS real rates (free on FRED): Poland +27.5% real and +6.2% share; a pooled peer rule gives 1.5% per 10% (t 2.3), about a third of Turkey's.
- **Finance:** the cost objection runs one way only; Turkish producer prices rose less than consumer prices in 2023–25, so a producer-price real lira may have risen less (Eurostat has both for Türkiye: in run 31 the approximation rose 15.2% against 24.6%, but earlier, so through the rule it gives the lira 45–60%, more, not less). Goods versus services; name the 2023 candidates (earthquakes, election, June 2023 policy turn).
- **Tutor:** "explains" is causal; the lagged-share model (t 2.1) suggests the main rule omits a term (long-run 3.8%, t 3.0); the disproof test is weak (7% against 25%) and slow.
- **Economist:** the first disproof test lacks a demand term; the Chow test cannot tell 1998–2008 from 2009–2025 apart (p about 0.5); the White t should be HC1.
- **Designer:** lead band label "export share −12.0%" in oxblood (the lira's colour) and the lira's +24.5% lost on phones; uneven x ticks at 1440 (1995, 2000, 2004…); no uncertainty on the effect bars; tables too wide at 1440 and wrapping on phones; third chart title three lines; bold run includes "to"; 18 phone screens at 390.

What v6 does: the claim becomes "at most two-thirds; at least a third is something else" (every central reading 17% to 65%); one denominator (share of the fall); table by rule with a producer-price column (Eurostat approximation) and the peers' pooled rule; base-year table; peers chart with each country's real rate; volume disproof test with home demand; the cost-based 32% line dropped (it ignored timing); windows named; heading and wording fixes; band label colour opt-in (`figInk`) and wider two-series bar groups in site.js.

## Round 6 (18 December 2026, run 31, v6)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.1 |
| Finance professional | 7.6 |
| Sceptical academic economist | 6.6 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.66** |

Not published. No wrong number (about 70 figures confirmed by the fact-checker; every regression rebuilt by the economist). **Labelling mismatches (blocking):** the 2022–25 real lira rise is "24.5%" (lead, strip, peers chart, from 55.0 and 68.5) and "24.6%" (producer-price paragraph, unrounded) on one page (all five); "fell −8.3%" (double negative); "Before 2008 the share grew whatever the price" (the share fell over 1998–99 and 2005–08 while the lira rose; the page's own rises table shows it); the bar caption says 1998–2025 but the levels bar uses 1995–2025; SOURCES.md still describes a White t and RPXGS per-standard-deviation figures that v6 removed from the page.

Main points:
- **Economist (the claim breaks):** "at most two-thirds" depends on the start year: fits from 2004–2010 give 62–77% (2006–22: 77%; 2009–25: 73%; 2007–25: 75%). The producer-price column uses consumer-price slopes; refitting on the producer-price proxy gives 87% (2007–22) and 99% (2007–25); holding partners' producer-to-consumer ratio flat instead of the EU's, the proxy rises 4.6%, not 15.2%. Peers' slopes split (Korea and Italy carry the pool; Hungary wrong sign); central European real appreciation is partly productivity catch-up. Sample from 1996: 3.3% (t 1.7); from 1997: 4.0% (t 2.3). The two-year error from overlapping in-sample sums understates; √2 scaling gives about 8.1% (fail odds 33% and 11%). The labour-cost leg cannot separate the claim from minimum-wage rises. Proposes the 2026 out-of-sample reading as a pre-registered test.
- **Tutor:** "accounts for" is causal; the trend's role in the attribution is unexplained (against the rule with trend almost all of the fall is unexplained); reconcile the peers' 1.5% with Turkey's 4.2% rather than using it only to shrink the lira's part.
- **Finance:** the 2023 shock is "not tested" although the data are held: Eurostat quarters can date the break; Comtrade chapters show iron and steel (ch. 72) $14.7bn → $8.9bn in 2022–23 and clothing down while vehicles and machinery rose. Home-demand coefficient sign (+0.28, t 1.0) should be reported as a weak test. Russia from 2022 ($9.3bn): 1.0% of exports, about a twelfth. Name gold for 2012.
- **Designer:** the two moves tables cost 2.5 phone screens (replace with a sentence and the CSV); h3s echo the chart titles below them; peers chart: Turkey not distinguished, no % on desktop labels, three-line title; lead band label runs into the margin on phones and drops "real lira +24.5%"; attribution table wraps badly at 320 (year ranges break, long row labels). 19 phone screens at 390.

Lesson: two rounds in a row the attribution claim was the weak point; each tighter wording ("a quarter to two-thirds", "at most two-thirds") was broken by a new sweep. v7 should lead with the effect and present the 2022–25 attribution as an openly wide range, with new evidence on 2023 (quarters, products) rather than a bound.

## Round 7 (18 December 2026, run 32, v7)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.4 |
| Sceptical academic economist | 6.8 |
| Fact-checker | 8.0 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.48** |

Not published. No figure wrong against the data (about 45 recomputed by the fact-checker; every regression rebuilt by the economist). **Mismatch (blocking):** "those to everywhere else changed by −0.1%" was computed from rounded dollar totals not shown on the page (unrounded −0.03%). Wording problems all five found: the EU fall dated four ways ("from 2025", "late 2025", "held through 2024", "nothing was lost"; 2025 Q2 was already 96.7); "my hypothesis" (first person, against the site rule); causal verbs in the strip's claim; "over sixteen quarters 3.0% against 3.5% over eight" beside a bar of 4.3% for eight quarters (different fits; full sample, so not "in the past"); "two years late" (one to two); "run 32" and "not on the page since run 32" process notes in Sources and SOURCES.md.

Main points:
- **Economist (the new claim cannot fail):** the quarterly ratio divides Turkey's exports to everyone by EU imports. A uniform 4.4% loss of share in every market gives total exports −2.3%, exactly what was observed, so "sales against EU demand did not fall" and "the 2023 loss sits outside the EU" are not tested by it; only the dollar split bears on location, and it mixes gold (+$3.4bn) and steel prices. The quarterly rule behind the lira-only path, fitted to 1997–2022, has t 0.9 and missed by about 6 points for eight quarters; it "matches" only without its trend (57% unexplained with it). The 3–6% range is 15 overlapping fits; the effect is a post-2009 one (1998–2008: 1.8%, t 0.4). Home-demand rule: lagged demand +0.39, so it cannot detect crowding-out.
- **Tutor:** the same mislabelling; the quarterly "match" is post hoc; plainer terms and a worked example of "the lira's part".
- **Finance:** the same; test sector rivals with the saved HS-chapter file (labour-intensive 61–64 against autos and metals); say the 2022–25 miss is only about 1.1–1.3 forecast errors; dollar values flatter the EU (euro rose in 2023).
- **Fact-checker:** see mismatches; table_lira_part's producer-price column (consumer-price slopes) disagrees with the page's refitted 11–99%.
- **Designer:** title figures not on charts (27% and 77% on the sweep; −10.2% and −9.5% on the quarterly); lead band's edge strikes through 122.0 and 55.0, phone drops "+24.5%" and cuts "export share"; uneven x ticks on the lead (1995, 2000, 2004 …); h3s stacked over chart titles that say the same; peers chart told apart by shade only, no % on desktop (suggests a scatter); evidence should carry the main estimate and its 95% range; 17 phone screens at 390.

v8 (same run) answered: location claim dropped; series named "total exports over EU import volume" everywhere and compared on yearly averages against 2022 (−0.7%, −1.4%, −5.4%, −14.4% in H1 2026); quarterly rule's own t (0.9) stated and "consistent with, does not show"; effect headlined as about 4% with its 95% range, post-2009; product split from the HS file (textiles, clothing and footwear −12.8% in dollars 2022–25, vehicles +36.9%, machinery +20.1%) as the new evidence for a lagged cost squeeze (lira or wages, not separated); the miss stated as 1.1 forecast errors; home-demand sign disclosed; first person and causal verbs removed; process notes removed; sweep labels at 1996 and 2006.

## Round 8 (18 December 2026, run 32, v8)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.9 |
| Finance professional | 7.4 |
| Sceptical academic economist | 7.3 |
| Fact-checker | 8.3 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.70** |

Not published. About 40 figures recomputed by the fact-checker and every regression rebuilt by the economist: no figure wrong against the data. **Mismatches (blocking):** "vehicles rose 36.9%" and "machinery 20.1%" were computed from rounded dollar totals the page does not show (raw 37.0% and 20.0%; tutor, fact-checker, economist); "Iron and steel fell 19.0%, most of it in 2023" (the 2023 fall alone was 25.0%, partly regained since); "the losses were in labour-intensive goods" while steel lost slightly more dollars ($4.83bn against $4.71bn); "when its price fell" has no price series on file (economist).

Main points:
- **Economist and fact-checker (the logic runs the wrong way):** the sixteen-quarter result (2.3% after eight quarters, 0.6% after sixteen) is evidence against a lagged lira effect, yet it was used against the rival. On the OECD share and on textiles' dollars the biggest fall was 2023, so "deepened from 2025" holds only for exports over EU imports, and about half of the 2026 drop in that ratio is EU imports rising. Product split cannot separate the squeeze from a vehicle-supply rebound (vehicles −0.4% in 2019–22 while total exports rose 40%), a long textile decline (share of goods exports 16.3% to 14.4% in 2019–22, while the lira cheapened) or Chinese diversion into Europe (untested; needs Eurostat Comext by partner and chapter). Show 2019–22 beside 2022–25. Strip should carry 11–99% with 27–77%, say neither disproof test can decide, and state the peers' implication (Poland +27.5% real, +6.2% share; four of seven single-country slopes near zero): causes specific to Turkey. Lead headline uses the extreme base; give 2019 too (real lira −7.2%, share −3.7%, rule +4.6%).
- **Finance:** the February 2023 earthquake hit textile and carpet centres: test chapter 57 against other textile chapters, 2022–23 (data on file); textiles' 2022 level was a post-pandemic high ($29.5bn in 2019); dollar values cannot show share: use Turkey's share of EU extra-EU imports by chapter (Comext) or TurkStat volume indices; CBRT PPI and ULC real rates.
- **Tutor:** the 14% luck figure treats seven overlapping falls as independent (count by episode: 3 of 4, or drop); put the peers' implication in the argument; draw the t 0.9 path with a caveat in its label; one worked example; claim says "since 2009" beside 1998–2025 evidence.
- **Designer:** lead chart on phones still drops "+24.5%" and runs to 318px at 320; four-line lead subtitle; quarterly text quotes changes against the 2022 average while the chart is on 2022 Q4 (use one base); uneven lead ticks; 17.3 phone screens at 390; peers desktop labels lack %; name the fit years of the 4.3% bar and the 3.2% path; the sweep's 77% label sits where both lines meet.

Lesson: dropping a claim that could not fail (v7's location) and replacing it with a softer story (v8's lagged squeeze) raised the average by 0.2 but the economist again found the page's own evidence against the timing. v9 should present the post-2022 loss as Turkey-specific and open, state which evidence cuts against each story, and bring in new data (Comext shares by chapter) rather than re-word.

## Round 9 (18 December 2026, run 33, v9)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.2 |
| Finance professional | 7.8 |
| Sceptical academic economist | 6.8 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.76** |

Not published. v9 brought in new data: Eurostat Comext (EU imports by HS chapter from Türkiye, China and outside the EU, euros and kg, 2005 to October 2026) and rebuilt the post-2022 half around Turkey's share of EU clothing imports by weight (9.83% to 6.16%, 2022–25) and its premium per kilo over non-Chinese rivals (17.9% to 42.3%). About 70 figures recomputed by the fact-checker and every regression rebuilt by the economist and tutor: no figure wrong against the data. **Mismatches (blocking):** the clothing trends were quoted as log constants (−5.5%, −2.8% a year) where the page converts every other slope with exp() (−5.4%, −2.7%); "last year's demand carries 0.39" is from a 1998–2022 fit the page does not name (the shown rule has 0.32); "three of 20 years" counts 2012, whose premium rose 0.01 point (27.4 both years as displayed); "a third" for a 37.3% fall; SOURCES.md's "within 2%" holds for groups, not chapters; the phone legend and alt text give 6.2% beside a title of 6.16%.

Main points:
- **Economist (6.8):** 2022 is an extreme base (share peak, lira trough, freight peak): from 2019 the real lira is 7.2% cheaper in 2025, yet the clothing share fell 29% and the premium rose 24.5% to 42.3%; among peers Turkey is not an outlier from 2019 (Mexico −7.4%, Italy −6.0%). The premium is unrelated to the real lira in levels (slope −0.02, t 0.5), only in yearly changes (t 2.7): frame as Turkish costs, not "the dearer lira". EU import values are CIF, so freight sits in the premium (untested). By value the sales-weighted EU share rose 7.3% in 2022–25 (−8.6% by weight). Neither disproof test can realistically fail or separates rivals; suggests the premium falling below 30% without the share recovering.
- **Finance (7.8):** same weight-versus-value point (machinery −14.4% by weight, +10.3% by value; vehicles +1.4% and +33.0%): "machinery lost share" is a weight artefact. Clothing chart on a 0–50% axis hides the share's fall: index to 2022 or separate scales. Add within-chapter premiums (61: 21.7% to 54.2%; 62: 9.9% to 35.0%; 63: 42.7% to 52.7%) and the near-identical chapter mix as the reply to the mix objection. Second disproof test has a likelihood ratio of 1.5.
- **Tutor (8.2):** standfirst "most in clothing" not supported by the fair 2007–22 fit (5.2%, t 1.7); causal wording ("taking 4.6% off", "the lira's part", "China took share"); write "Hypothesis" in the claim; fixed-mix premium 19.0% to 45.7%; the overall disproof test cannot be checked for about ten years.
- **Fact-checker (8.4):** see mismatches.
- **Designer (7.6):** clothing chart labels 17.9% and 9.83% overlap at 2022 up to 768px; lead chart phone annotation clipped at 320 and drops "+24.5%"; three section headings sit straight on chart titles (move first paragraph above); text lines 87–94 characters; Evidence cell has no subject; 2022–25 bars should be the dark ones; peers desktop labels lack %; uneven x ticks; 18 phone screens.

v10 (same run) answered round 9: value shares beside weight (sales-weighted −8.6% by weight, +7.3% by value; groups chart by weight and value); clothing chart as indices, 2022 = 100; the 2019 base (clothing share −29.2%, premium 24.5% to 42.3%, real lira dearer in 2019; peers from 2019); premium by chapter and at a fixed mix; premium against the real lira in levels (t 0.5) and changes (t 2.7); freight named as an untested rival; trends as percentages; two-leg disproof test on clothing; "Hypothesis" in the claim.

## Round 10 (18 December 2026, run 33, v10)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.8 |
| Finance professional | 7.8 |
| Sceptical academic economist | 7.3 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.82** |

Not published. Over 100 figures recomputed (fact-checker) and every regression rebuilt (economist, tutor, finance): no figure wrong against the data. **Mismatches (blocking):** "2022 was the share's high point" is false for the clothing share the paragraph discusses (10.08% in 2021; 11–12.7% in 2005–07); the clothing chart's alt text says the share "rises to 100 in 2022" (102.5 in 2021); value changes computed from two-decimal shares the page does not show (clothing −26.0% beside 11.5% → 8.5%, which redoes to −26.1%; machinery +10.5%, unrounded +10.3%; steel 3.6% against 3.5%); "14% of sales … 5.3 points of 8.6%" redoes to 5.2; "the rule on that share gives 6.9% (t 2.5)" is the in-sample 2007–25 fit beside an out-of-sample 5.2% (2007–22 gives 3.2%, t 1.0); 2019–22 sentence says 2022 weights but uses 2019's.

Main points:
- **Economist (7.3) and finance (7.8): the "price loss" label is not supported by the page's own price measure.** Regressing yearly changes in the clothing share by weight on changes in (1 + premium), 2006–22 or 2006–25, gives an elasticity of −0.4 to −0.64; the 20.7% relative-price rise then predicts about −11%, against −37.3%. Price explains about a quarter of the loss; matching it needs an elasticity near 2.5. Turkey's own euro price rose only 8.5% (below EU HICP +11.8%) against a 24.5% real appreciation, so exporters absorbed most of it (margin squeeze), and half or more of the premium move is rivals getting cheaper (−10.1%). Suggested restatement: "a loss of volume far larger than price explains" (candidates: capacity leaving Turkey, buyers diversifying, margins squeezed). The disproof test on levels is close to an identity (unit value = value/kg) and mislabels outcomes; test changes against the slope, or value shares by chapter. Clothing rule by start year: 1.4% (t 0.4) from 2010, 5.8% from 2006: give the range, drop "close to the overall estimate". EU "dearer and lighter" depends on base: from 2019 the share rose by weight (+4.5%) and value (+13.1%). "From 2019 Turkey does not stand out" is contradicted by its own rule (predicted +4.6%, actual −3.7%). Rivals' price is a mix-sensitive residual (UK, Morocco, Bangladesh…): needs partner-level Comext.
- **Tutor (7.8):** lead-chart title invites a causal reading while the 1998–2022 rule expected −0.2%; unit value is not price: HS6/CN8 unit values on fixed weights (same Comext dataset) would settle mix and should be the strongest objection; dropping 2018 and 2021 together gives 3.3% (t 1.6): say the significance rests on the two crises; plain glosses for "the rule" and "t-statistic"; a quicker test for the 4% claim.
- **Designer (7.8):** strip numbers not introduced (say 6.16% is 2025's share; 5.71% in Jan–Oct 2026); lead-chart phone annotation (clips at 320, drops +24.5%, band line through 122.0 and 55.0); peers desktop labels lack %; uneven x ticks and no 2022 marker on the clothing chart; move Data and method below Findings to shorten the path to the charts on phones (second chart at 5,326px at 320); 33 screens at 320.
- **Fact-checker (8.4):** see mismatches; "Europe's" should be "the EU's (from outside the EU)".

Lesson: new data (Comext) lifted the fact-checker and designer and kept the average flat (7.76, 7.82). Every round since 7 has found the page's own data contradicting the post-2022 hypothesis of the moment (lagged lira, location, price loss). v11 should describe the clothing loss as a volume loss far larger than its price explains, test that with the share-on-premium slope, and not name a cause the files cannot test.

## Round 11 (18 December 2026, run 34, v11)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.3 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 8.5 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.72** |

Not published. v11 brought in new data: Eurostat Comext clothing imports by fourteen suppliers and by four-digit heading (2005–25), and every six-digit clothing line (2019–25 and January–October 2025 and 2026). About 120 figures recomputed by the fact-checker and every estimate rebuilt by the economist, tutor and finance reviewer: no figure wrong against the data. **Mismatches (blocking):** the elasticity range 0.22–1.26 was described as covering start years 2005–2010 but came from two chosen start years per method (every start year gives 0.16–1.37, predicted falls 3.0% to 22.7%); SOURCES.md said "six fits" and listed five; the supplier table's "all other suppliers" row was 100 minus rounded shares (6.01, −7.7% against 6.00, −7.5%). Wording: "more than a third" without "by weight" (by value 26.0%); "almost every product line" (by count 85% by weight, 74% by value; by sales 99% and 97%); "covering all" of sales (99.8%); "suppliers near the EU lost far less" (Tunisia −21.2%); home card quoted 98.9%, not on the page.

Main points:
- **Tutor, finance, economist (the product-line reading is wrong):** a flat value share across bands is what a quantity elasticity near 1 produces (value slope = σ − 1; Turkey's own range predicts +0.78 to −0.26), so it is not evidence against price. By weight the slope is −0.62 (t 3.7), partly mechanical. The evidence for the hypothesis is the common fall at zero relative price change (intercept −32.5% by weight, −28.1% by value). The no-rise band (6% of sales) is 31% one catch-all line, 630790; without it −29.2%. Disproof threshold (value slope −0.5) means σ ≈ 1.5 and has little power: unit-value noise attenuates line slopes (successive changes correlate −0.31 to −0.45); the economist's instrumented slope (2023–24 change as instrument) is +0.41 (95% −0.27 to 1.24), which rules out σ ≈ 2.5; the 2022–25 price change does not predict the 2025–26 loss (0.10, t 1.2). The supplier cross-section rests on the UK (t 0.8 without it): uninformative. From 2019 Turkey's own unit value has slope −0.50 (t 3.1) on value share by line.
- **Finance:** show the money (Turkey's EU clothing sales €13.0bn → €9.4bn; EU extra-EU clothing imports −2.6% by value, +6% by weight); test supply against buyers with Comtrade clothing exports EU versus rest of world (world −16% in dollars, 2022–25).
- **Tutor:** gloss elasticity, six-digit line, unit value; Evidence cell has six numbers; Egypt +28% could be relocated Turkish production; price and share jointly determined (losing cheap orders raises unit value).
- **Designer (7.8):** lead chart shows the half that does not carry the claim (promote the clothing chart with a band); phone lead annotation drops "+24.5%"; clothing chart's title figures only as indices; product-line chart's dark bars (weight) run against its title; desktop band labels break mid-phrase; body measure about 90 characters; uneven x ticks.

Lesson: new six-digit data lifted nobody because the page read the flat value bars as evidence against price. Before quoting a value-share result as a test of price, work out what a given quantity elasticity predicts for it (value slope = σ − 1); test the common (intercept) component, and check its robustness to unit-value noise (instrument with a non-overlapping change).

v12 (same run) answered round 11: the clothing chart became the lead (with a 2022–25 band); the elasticity range from a full start-year sweep (0.16–1.37, predicted falls 3.0% to 22.7%); the product-line evidence restated as the common loss at zero relative price change (32.5% by weight, 28.1% by value; weight slope −0.62, t 3.7, within Turkey's own range); the value slope's expected range from the elasticities (σ − 1); an instrumented slope (2023–24 change as instrument: 0.38, 95% −0.36 to 1.13) and a delayed-price check (0.01, t 0.1); 630790 named; the money (€13.0bn → €9.4bn); Turkey's own clothing exports by market (UN Comtrade, new file: −18.4% to the EU, −13.2% elsewhere, in dollars); disproof test on the 2026 common loss (under 5% fails; January–October reading 6.5%); supplier cross-section dropped; supplier table residual fixed.

## Round 12 (18 December 2026, run 34, v12)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.8 |
| Finance professional | 7.7 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 8.6 |
| Editorial and visual designer | 8.1 |
| **Average** | **7.92** |

Not published. About 120 figures recomputed by the fact-checker and every fit rebuilt by the economist, tutor and finance reviewer: no figure wrong against the data. **Mismatches (blocking):** "16 fits" counts one fit twice (`els["chg06"]` duplicates `chg2006`): 15; the line chart's title "by weight the loss deepens as price rises" is false for the no-rise band (−36.9% against −28.5% in the 0–10% band); "elasticities that large are common in long-run trade studies" has no saved source; Sources says Comtrade "2019 to 2025" (no 2020 on file). SOURCES.md's band description read as log cuts at 0.10 (the code cuts at log 1.10, i.e. 10%): clarify. Bootstrap ranges should be called simulated.

Main points:
- **Economist and finance (the non-EU evidence points the other way once split):** the UK fell 30.0% ($2.07bn → $1.45bn), Israel went to zero (Turkey's own embargo), and markets outside the EU, UK and Israel were flat in dollars ($6.18bn both years; −8.0% without the UK). So the market split points at least as much to European buyers moving orders as to Turkish supply. Show EU, UK, Israel and the rest.
- **Tutor, economist, finance (the common loss does not separate supply from a country-level price response):** retailers choose a sourcing country; a buyer reacting to Turkey's overall cost rise cuts every line, which is the measured constant. The hypothesis must be stated as a fall in demand for (or rationing of) Turkish clothing not driven by line prices, and the page must say the constant cannot tell capacity, buyer diversification and a country-level cost response apart.
- **Economist:** the 2026 test sits within one standard error of its line (6.5%, se 1.7; unweighted 5.0%); set the line from the price-only prediction plus two standard errors and say a reading between is undecided; yearly constants 10.5% (2023–24) and 16.5% (2024–25). The instrument is weak (first-stage t 2.5): report the Anderson–Rubin set (−0.54 to 1.79, still excludes −1.5) and the 2019–21 instrument (−0.37, se 0.57). Value shares (no kilos) fell 26%, needing an elasticity of about 2.6: lead on "beyond Turkey's own record", not beyond plausible elasticities. Attacks that failed: rivals including China (constant unchanged), base years (19% from 2019, 33% from 2021), demand shift to cheap suppliers.
- **Finance:** the lead uses weight; add the value share. Double negative "by −18.4%".
- **Tutor:** explain value slope = 1 − elasticity in one sentence; "several times" is 1.6 times against the top prediction; Egypt's gain is 0.16 points against Turkey's 3.67 (give the size); explain why China is left out of the rival price (against China alone Turkey's relative price rose about 16%).
- **Designer (8.1):** weight/value colours swap between the group and line charts (use one mapping); lead-chart year labels collide with the 2022 band edge; phone callouts drop the second number; home card's sparkline note "from 12.74 in 2005" not on the page (use 2022); 18 phone screens, claim arrives at screen 7.6; band sales shares add to 101%; % dropped on bar labels at 768.

Lesson: splitting a residual ("everywhere else") is lesson 27 again: the non-EU total hid the UK (Europe-like) and an embargo (Israel). Split every comparison group before reading it as evidence.

## Final fact-check (22 December 2026, run 67, v13): option A, published

Ege's note of 22 December 2026 asked for the lira piece to be finished before the feature queue. Run 67 took option A from run 34 (the option that keeps the hard rule): one fresh fact-checker on v13, publish if it finds no figure that disagrees with the data. No further panel rounds (the 18 December note allowed at most two more after round 10; rounds 11 and 12 were those).

| Reviewer | Score |
|---|---:|
| Fact-checker | 8.7 |

About 75 figures recomputed from the raw files with the fact-checker's own scripts; analyse.py rerun in scratch reproduced all 16 derived CSVs byte for byte and values.json on all 822 keys. **Figure mismatches: none found.**

Fixes applied before publishing (documentation and wording only, no figure changed):
- SOURCES.md described an older layout: "the lead chart" for chart_share_and_real_lira.csv (now the first chart under Findings; the lead is the clothing chart), "the bar chart" (three bar charts), table_large_real_moves.csv "linked from the text" (it is not), a lira-only part of chart_rule_since_2022.csv "quoted" (it is not), Russia's share "used" (it is not); "the 16" fits corrected to 15.
- "Without 2018 and 2021, the two currency crises" implied there were only two (2001 had the largest real move in the sample): now "Without the 2018 and 2021 currency crises".
- Product-line chart band labels added to 101% of sales: now one decimal (6.0, 10.5, 20.1, 37.5, 25.8), as in the CSV.
- Sources line: Comtrade totals 2019 and 2021–25, by partner 2021–25.

Not added (would be unreviewed figures): the fit without 2001, 2018 and 2021 (fact-checker: 3.4%, t 1.6) and without 2001 alone (4.3%, t 2.4). First in the notes for the first improvement.

Fact-checker's opinion: the pipeline reproduces exactly and every figure reachable from the raw files is right; documentation lagged the restructured page. Next: buyer-side evidence (EU retailers' sourcing disclosures) to test "orders moving" directly.

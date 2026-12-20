# Review panel scores: Is the world really trading less, or only trading fewer goods? (`world-trade`)

Publishing gate (ops/NOTES-FROM-EGE.md, 17 December 2026): five fresh reviewers each round; publish when the average is 9.0 or higher and no score is below 8.0; a version in which the fact-checker finds a figure that does not match the data is never published; at most 20 rounds, counted across runs.

Each version is snapshotted in `_review/world-trade/v<N>/` (piece.md, charts.json, values.json, the built page and its text).

## Round 1 (17 December 2026, v1)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.0 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 7.8 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.48** |

Not published. Every recomputed figure matched the raw files (fact-checker: 130 of 130 raw values sampled match the API). Wording found wrong: "17.8% of the total" is of the panel's GDP (16.7% of world GDP); "China publishes no trade volumes" (the WDI holds UNCTAD goods-volume indices for China; no national-accounts volumes).

Main points:
- **All four analytical reviewers:** the split of China's 3.38 points into weight (1.92) and own share (1.46) depends on the order of decomposition (other order: 0.08 and 3.34; Shapley about 1.0 and 2.4). Quote only China's combined figure (about 90%, robust) and drop "in its size".
- **All five:** "World" means three things (WDI ratio 60.4→57.4, WLD sums, panel 57.4→53.7); 57.4 appears for two different years. The 90% is of the panel's fall, not the WDI's (against which it would be 114%). Rename the series "panel total".
- **Tutor, finance, economist:** the rival is a straw man. Slowbalisation means a stall, not a fall; since 2018 volume elasticity is about 1.1 (2.2% against 2.0% a year). The disproof test is on a different measure and panel from the claim, and the stall would pass it too.
- **Finance:** the flat ex-China line hides opposite moves: US weight up (26.7% to 33.9% of ex-China GDP) with US trade down; ex-China-and-US 67.5→73.5; fixed 2008 weights 57.5→58.8; median economy −1.6 points, 52% of economies fell. Show China's UNCTAD goods volume (40.5→31.5% of real GDP).
- **Economist:** WLD constant-price trade/GDP is flat (55.9, 56.1, 56.0 in 2008, 2019, 2024); the volume rise outside China is a high-income result (53.1→61.9; others 57.9→55.3: India, Indonesia, Türkiye down). Alternative panels confirm the value result (WLD minus China 61.2→61.1; national-accounts-only 153 economies 59.6→59.7).
- **Tutor:** without the hubs, value panel 53.3→52.1 and services offset about 66%, not 83%. Ireland, Belgium, UAE, Austria are missing from the value panel. Pick one answer to the title question.
- **Fact-checker:** 2020 (51.6) is missing from the list of dips; "then stopped rising" ignores 62.1% in 2022; volume share has fallen since 2022 (61.2 to 60.4).
- **Designer:** "54.0%" label struck through by both lines on the volume chart; "57.5%" on the China line at narrow widths; end markers overlap in chart 3; "What I infer" implies a person; straight double quotes; chart 2 title needs "points".

## Round 2 (17 December 2026, v2)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.9 |
| Finance professional | 7.7 |
| Sceptical academic economist | 6.9 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.74** |

Not published. **Data-handling error found by the economist:** the API gives Venezuela's exports and imports as 0 (not blank) for 1991–2011, so Venezuela entered the panel trading nothing in 2008. Every published-to-draft figure built on the panel moved (outside China 57.5→57.8 in 2008; panel fall 3.76→4.03; China's part 90%→84–86%; "at most 1.2"→1.5). The script now treats a zero as a gap. The fact-checker (426 rows checked against the API, all identical) found wording mismatches: "as in 2008" (57.5 vs 57.1), "nine-tenths" pinned to the WDI headline fall (it is of the panel's fall), one name for two panels, "its 2016 low" (lowest only among non-recession years from 2011).

Main points:
- **Finance, economist:** "outside China" includes trade with China. China's own trade rose from 4.8% to 8.2% of the other economies' GDP, so trade among the other economies (approximately, from the mirror) fell about 4 points. A rival reading: trade among the rest was replaced by trade with China.
- **Tutor, finance, economist:** the volume gain since 2018 is Ireland (without it 58.9 in 2018 and 2024); the high-income rise drives the rest; the China goods-volume sentence uses an index the page itself calls rough. Drop "not only prices".
- **Economist, tutor:** the robustness claim is selective: 2024 weights give 58.6→57.1 (−1.5); equal weights mean −1.1, median −1.7. Disproof lines too loose or confounded (value line 3.8 points below 2024; volume drifts up as trade prices fall). Tie the lines to the claim.
- **Finance:** US weight rise is mostly prices and the dollar (at constant prices 31.0→31.5); cite Baldwin's 2022 VoxEU "peak globalisation myth" columns, which made the China and services points.
- **Economist:** "the panel leaves out economies whose shares rose" is mostly wrong: WLD sums fall 3.6 points, the headline ratio 3.0; most of the gap is how the headline is built.
- **Designer:** lead chart cannot confirm "as in 2008"; volume panel's current-price line (59.9) versus 57.1 confuses; h3 headings duplicate chart titles; tables of different widths; hyphen-minus in "-1.6".

## Round 3 (17 December 2026, v3)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 8.3 |
| Editorial and visual designer | 8.1 |
| **Average** | **7.80** |

Not published. Fact-checker: all page figures reproduce; one factual error in a table note ("adds Ireland, Belgium and the UAE": the UAE has no 2000 trade figures and is not in the national-accounts panel, which adds 41 economies); SOURCES.md still gave the v2 counts (112/111/127 for 111/110/126); "barely moved since 2018" (56.5 in 2020, 61.2 in 2022); "flat or slightly down" over a table where two of eight countings rise; Constantinescu et al. trace only part of the slowdown to supply chains.

Main points:
- **Tutor, finance, economist:** the value disproof line (55.8%) was already crossed in 2015, 2016 and 2017 by prices alone; the two-year rule does not screen out a commodity cycle.
- **All three:** the reply ("None is near China's own fall of 18.7 points") compares China's own ratio with weighted aggregates. Compare contributions to the fall; trade among the rest net of China fell about as much as the whole panel.
- **Finance, tutor:** the volume panel (126) is not the value panel (110; 96 in both); "volumes outside China have not fallen" ignores the 75 non-high-income economies (57.5→55.3).
- **Economist:** the World Bank's world volume share is flat (55.9, 56.1, 56.0): in volume the world is not trading less, and the value fall is largely relative prices. With 2006 as base the panel share is unchanged; 2006–08 against 2022–24 averages fall only 0.7. Data-coding oddities: Sudan, Aruba, Slovenia.
- **Finance:** commodity-price statements rest on no saved data; the real story is China as a hub.
- **Designer:** lead chart does not mark 2008; table headings; strip too compressed; y-axis bottom label touches the first year label on every chart; home card sparkline should compare with 2008.

## Round 4 (17 December 2026, v4)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.5 |
| Finance professional | 7.6 |
| Sceptical academic economist | 6.9 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.64** |

Not published. Fact-checker: every figure and table cell reproduces; 8 series checked against the API, no mismatch. Wording wrong: "between 41.5% (2016) and 49.8% (2022) outside recession years" (35.1% in 2002; true only since 2010); lead title "about 56% since 2008" (2009 50.6%, 2020 52.7%); SOURCES.md's volume-panel definition omits that the script also needs current-price trade and GDP (the stated rule gives 129 economies).

Main points:
- **Tutor, finance, economist:** inconsistent end-points. The page defends the total with 2006–08 and 2022–24 averages but measures goods from the 2008 peak. On the averages, goods outside China were 45.5% and 46.0% (no fall), services 11.7% and 15.0%, trade outside China 55.3% and 59.0%. Services were added on top of goods, not swapped for them.
- **Finance, economist:** the flat world volume line is a measured rise plus a modelled fall. The 126 measured economies rose from 53.9% to 60.4%; the estimated remainder (mostly China, Russia) fell from 65.8% to 42.7% while growing from 16% to 25% of world real GDP. With 2008 weights world volume in 2024 would be 57.5%. Put this in the strip.
- **All three:** the disproof test can barely fail: preliminary 2025 is already 57.2%; one-sided (a renewed rise is not caught); a recession voids it; a quarter of the statistic is estimates. Use 2026 and 2027, two-sided lines, on measured volumes.
- **Economist:** size is the mechanical null for China (large economies trade less; size alone predicts China at 46–50%, against 38%); treat import substitution as the residual.
- **Finance, economist:** the "price" index is goods and services, value share over volume share (an implied deflator ratio), not a goods price; reconcile the headline ratio (60.4%) with summed totals (60.9%).
- **Designer:** label 2008 on the China chart; first table to 720px; the answer is stated four times before the evidence; "4.03" and decomposition language; "2022–24" breaks across lines; first year and 2008 unlabelled on the lead chart's axis; subheads at phone widths outrank chart titles.

## Round 5 (17 December 2026, run 20, v5)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.4 |
| Finance professional | 7.4 |
| Sceptical academic economist | 7.3 |
| Fact-checker | 7.4 |
| Editorial and visual designer | 7.4 |
| **Average** | **7.38** |

Not published. v5 reframed the page on three-year averages and split the world volume total into 126 measured economies (52.7→60.5) and the rest of the world, mostly China (67.4→43.0), with a size test and a two-leg disproof test. Every reviewer reproduced the figures (fact-checker: about 60 figures with independent code, all matching to the displayed decimal; one raw row checked against the API before it returned 502s). Not arithmetic errors, but listed by the fact-checker under (a): "126 economies with constant-price trade in every year" (129 qualify on those series; the 126 also need current-price data); "78% of world GDP in 2024" is current dollars (75.4% at the 2015 prices the lead chart uses, so a reader adds 78 + 24 = 102); chart 2's screen-reader text names "the whole panel", not drawn. Wording: "the Gulf states" are in the rest (Saudi Arabia, Oman and Bahrain are measured); "every comparison is between averages" (chart titles, size test and test lines use single years); "goods included" (goods only in value, for the 110, +0.5); "Partly" for trade with China (the mirror says all of the value rise); "nearly a fifth" is at 2015 prices (16.7% in dollars); Kee and Tang study processing exporters in 2000–07.

Main points:
- **Economist, tutor, finance:** the size test has no power. Prediction bands run from about 17% to over 140%; the 2024 slope is insignificant at $50bn and $100bn; the US (25.0 against 41–59) and Japan sit below the same line. Moving China along a fixed line (its dollar GDP grew 4.0×) takes 56.7% to 38.8–52.9%: size could account for 4 to 18 of the 18.7 points, all of it on the 2008 line at $250bn. The sentence "from above to below the line" is noise.
- **Economist, finance:** the measured rise is mostly the EU (27 members 75.4→100.1, much of it trade among members); outside the EU 45.2→49.4; outside the EU and hubs 40.5→44.3; the 75 non-high-income flat.
- **Economist, tutor:** the price rival is not tested for China (a dollar ratio is what prices move). UNCTAD goods volume at 2015 prices: China 40.9→31.0 against 59.5→33.2 in value, so perhaps half is relative prices. Measured economies in value 57.1→61.9 is the fair price test.
- **Tutor:** answer the title for the world: world goods (WLD sums) 49.0→46.2, services 12.1→14.4; all of the goods fall is China's.
- **Finance:** the China leg (above 42%) would be triggered by an export boom that fits the hypothesis; use imports. China exports 32.1→20.4 (2008→2024), imports 24.6→17.5; 2025 21.1 and 16.9.
- **Economist:** the disproof line needs a 2.4-point fall; a US-only tariff shock would move the group by under a point; say what a rebase of constant prices does (2008 prices 58.5→68.4; 2023 prices 53.2→61.2: the rise survives).
- **Designer:** 2008 labels collide with lines; shade the two windows; draw the 58.0% line; h3 headings directly over longer chart titles; table headers break at 320 ("2006–/08"); chart 2's title ("moved with prices around its pre-crisis level") contradicts the averages (+3.7).

## Round 6 (17–18 December 2026, run 20, v6)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.0 |
| Sceptical academic economist | 6.8 |
| Fact-checker | 8.2 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.44** |

Not published. v6 answered the title for the world (world goods 49.0→46.2% of world GDP; without China 48.4→48.9), led with a goods chart, split the EU out, showed China's exports and imports and its goods volume, and gave size as an unrejected rival (3.8 to 17.9 of 18.7 points). Fact-checker: about 45 figures recomputed, five raw values checked against the API, **no figure mismatch**; citations exist as described. Wording beyond the data: "two years in a row of the largest fall" (60.4 − 2.4 = 58.0 lands on the line; unrounded 57.96); "more than doubled" is true in dollars (6.3→17.2 on the windows) but only 2.00× at 2015 prices; "a little over a quarter" is the US in volume (25.0% is its value figure); lead title "the same share of output as in 2006–08" holds on the windows only (2024: 46.6 against 48.4; the 2022 spike, 52.6, lifts 2022–24).

Main points:
- **Tutor, finance, economist (all three, independently):** "without China" removes China's own flows but keeps everyone's trade *with* China. Goods trade among the non-China economies (world less twice China's goods, over world GDP less China's) fell from **44.4% to 42.0%** on the windows (46.5 in 2008, 39.9 in 2024), almost the world's −2.8; the others' goods trade with China rose from 3.9% to 6.9% of their GDP. "The fall is all China's" does not survive; restate as: the others trade fewer goods with each other and more with China, and services grew. The 2024 value (39.9) is already below the 43.0 disproof line if the line were set on that measure.
- **Economist:** the size test treats income as size. With log population and log GDP per head as separate regressors, moving China gives 46.7–68.5% (size explains nothing on the 2024 fits); on population alone China's predicted ratio is about 27–32% in both years, so 2008 was the outlier and 2024 a return towards normal. Needs SP.POP.TOTL (to fetch). Median economy outside China lost 2.7 points of goods/GDP; 54% fell. About two-thirds of the measured +7.8 is the EU (without Ireland 73.9→95.0).
- **Finance:** the fragmentation rival (rerouting through connector economies) predicts rising ratios outside China, so rising ratios do not reject it; needs bilateral data. The test resolves only in 2028 and on an aggregate only IDRS computes; report the 2025 early reading and name a series a reader can follow monthly (CPB World Trade Monitor; China customs), both new data. Window choice: 2005–07 gives 46.1, 2011–13 49.7, 2023–24 47.1 for goods without China: say "level within about ±2 points".
- **Tutor:** the US fell in value (28.3→25.6) while rising in volume; Indonesia 56.7→43.3 in value: "not a price effect" is true for the panel only. The strongest objection (2008 as base) is too easy; use trade with China or the estimates.
- **Designer:** the lead chart shows no window averages, so its 2024 end label (46.6) reads as a fall against a title that says "the same"; draw the averages; h3 subheads sit directly over longer chart titles; band labels vanish on phones; China chart y-axis starts at 15%; China chart alt text names one window; the rail says "All 11 files" with two stale files from v4 (chart_goods_services.csv says 43.6% where the page says 46.6%) — removed after the round.

## Round 7 (18 December 2026, run 21, v7)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.4 |
| Finance professional | 7.6 |
| Sceptical academic economist | 6.6 |
| Fact-checker | 7.8 |
| Editorial and visual designer | 7.3 |
| **Average** | **7.34** |

Not published. **One figure mismatch (hard rule):** "on other windows (2005–07, 2011–13, 2023–24) and in 2024 it stays within 1.8 points of the 2006–08 level": 2005–07 gives 46.1 against 48.4, a gap of 2.3; the script's maximum left 2005–07 out. Every other figure reproduced (fact-checker: table, charts, text, refitted regressions; nine raw values against the API). v7 rebuilt the piece around goods trade among the other economies against their trade with China, and China's "normal level" from a cross-country line on log population and log GDP per head ($100bn floor; 2.39× in 2006, 1.24× in 2024).

Main points:
- **Tutor, finance, economist:** "the cause is China" is an identity, not a cause, and depends on the window: on 2015–25 averages the others' goods trade was 46.7% (48.4 in 2006–08) and China accounts for about two-thirds of the world's fall; on 2008–15 (the lead title's years) the others' trade with each other did most of the falling. Show the shift-share split.
- **Finance, economist:** about half of China's goods fall is relative prices (UNCTAD volume 40.9→31.0 against 59.5→33.2 in dollars): real appreciation is a rival, not a footnote. The processing-trade mechanism is untested (needs customs processing shares or TiVA).
- **All three analysts:** the test only checks persistence (China 34–44 has a probability near zero of failing; world goods below 41 needs more than the whole fall). Tighten it to the post-2015 range.
- **Economist, fact-checker:** "size... normal level has not fallen" is false on two of the four lines (all economies 35.1→25.6; $250bn 30.6→27.3); base year switches (2006 in the title, 2008 in the text); the gap narrowed after 2015 only because the normal level rose; the line's prediction range is wide.
- **All five:** "My hypothesis" implies a person wrote it; "by -2.4 points"; three dates for the end of the shift (2014, by 2015, around 2015); "held level" for a series that ranged 41.3–49.3; China went on falling to 34.3 in 2020.
- **Designer, tutor, finance:** the lead chart set China's goods and services over its own GDP against world goods over world GDP; band label in China's colour for a world series; 51.1/44.1 labels on lines; h3 above a chart title; the home sparkline ("44.8% in 2025, from 38.8% in 2000") tells the opposite story.

## Round 8 (18 December 2026, run 21, v8)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.8 |
| Finance professional | 7.4 |
| Sceptical academic economist | 7.0 |
| Fact-checker | 8.5 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.66** |

Not published. **One figure mismatch (hard rule):** "by up to 4.2 points" (the size rival): the all-economies line's window averages are 30.86 and 26.73, a fall of 4.1; 4.2 came from rounded averages the page does not print (found by the fact-checker and the finance reviewer; corrected in the draft after the round, so the live draft says 4.1). Everything else reproduced: 60+ figures, ten raw values against the API, the split (115–118%, 67–70%), the prediction range (10.9–86.3), ranks, test arithmetic. v8: goods measured alike on the lead chart, accounting split in both orders, the line's prediction range, prices as half of China's goods fall, test on 2026–27 averages.

Main points:
- **Tutor, economist:** the attribution depends on the base: 2006–08 to 2022–24 China 115–118%; 2006–08 to 2023–25 73–76%; 2011–13 to 2023–25 48–52% (tutor); 2008 against 2024 42–48% (economist). Grouped by flow, trade involving China rose 7.4→11.4% of world GDP and trade among the others fell 41.7→34.8. State the sensitivity; "most, on a 2006–08 base".
- **Economist:** the normal level moves because the yearly line is refitted (income slope −0.09 in 2006, +0.15 in 2024; the nominal $100bn floor admits 35 then 68 economies). A pooled line with year effects gives 26.4 (2006), 25.3 (2015), 25.4 (2024): "the gap narrowed after 2015 because the normal level rose" is an artefact. Use a pooled line or a fixed-share floor; for size, a gravity benchmark ((1−s) 0.937→0.828) predicts about 7 of China's 23.1-point fall.
- **Finance:** on the UNCTAD indices China's export volume rose 73.5% from 2015 to 2025 and import volume 32.3% while real GDP rose 72%: the steady dollar ratio is import replacement plus export prices falling, not "settled at an ordinary level". Economist: exports fell faster than imports between the windows (34.2→20.0 against 26.3→17.4), against pure import substitution.
- **All analysts:** the test still mostly checks persistence (nine of ten two-year averages since 2015 inside 35–41); the 42% world line allows a fall bigger than the whole fall explained; a 2015–16 oil-and-dollar shock would fail it for reasons unrelated to China. Suggested: China's goods volume at 2015 prices (31.0–35.0 since 2015; 31.8 in 2025) in a band; others with each other at or above about 40%; world line about 43.5%.
- **All five:** goods (63.1) and goods-and-services (63.6) figures for China side by side without labels; refit the line on goods (economist: 3rd of 53 in 2006, 19th of 70 in 2024).
- **Wording:** "only because" → "mostly"; "added a little" (they offset 15–18%); "about half" needs its basis (logs 52%, points 63%); "a range covering about 95% of economies of China's population and income" → "the line's 95% prediction interval"; home teaser ties 44.4% to China; "The world is not trading less" true on these windows and in volume (value 2024 57.2, 2015–25 56.1).
- **Designer:** China red on chart 1, navy on chart 2; range lines cut the 63.6% label; draw the range as one band; lead title of 33 words pushes the plot below the fold on phones and at 1100px; add the world goods line; "moved sideways since 2015" five times.

## Round 9 (18 December 2026, run 22, v9)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.3 |
| Fact-checker | 8.2 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.66** |

Not published. No figure mismatch: the fact-checker rebuilt about 60 figures by an independent method and checked 168 raw values against the API (two calls timed out). **One wording error:** the strip's "two of nine past two-year spans did, both before 2021", where one span is 2019–21 (should read "both ending by 2021"). v9 measured goods throughout in dollars and at 2015 prices (UNCTAD volume indices), gave China's part of the world's goods fall on six bases (34–55% at 2015 prices; 42–118% in dollars), the others' trade with each other against their trade with China in volume (−6.0 and +2.9 points of their GDP), and a new hypothesis: import replacement in China since 2021, with a test of import volume against real GDP and investment (NE.GDI.TOTL.KD, new). The yearly normal-level line was dropped.

Main points:
- **All five:** the test passes on base rates. Import volume lagged both GDP and investment in 3 of 5 two-year spans ending by 2021 and in 14 of 19 since 2005–07 (finance); a slow structural lag would pass too (economist: import/GDP growth ratio about 0.84 in 2015–21). Tighten: e.g. import growth under half of GDP growth, against the record.
- **Tutor, economist:** the strip states the hypothesis as fact ("Since 2021 it has been replacing imports"); 2021 is the import peak (from 2019: imports +10.1%, GDP +33.1%, investment +20.8%); the fall since 2021 is all 2022 (−7.2%), imports rose in 2023–25 (fact-checker).
- **Economist:** China's part depends on the grouping. By flow at 2015 prices, trade with China at one end rose 7.6→11.6% of world GDP and trade among the others fell 38.3→29.5, more than the whole fall. Part of China's by-country share is size (its weight 9–31% of the fall). Report China's part net of size, or lead with the robust finding. Re-exports through Hong Kong inflate "others with each other".
- **Tutor, finance, economist:** goods (49.0) plus services (12.1) do not add to the 58.7 total (different bases), and the two volume sources disagree (goods and services at 2015 prices rose 55.0→56.3 while goods fell 46.0→41.1, implying services +6 points in volume): say so.
- **Finance:** add export volume (+24.8% 2021–25); the two halves of the claim cover different years (China's ratio at 2015 prices was 31.8% in both 2019 and 2025).
- **Designer and all four others:** the lead-chart title gives 2006 values without years (table: window averages); the 42.0% label is struck through by the World line; the bases table is cut off at 320px and its "434–482%" cell contradicts its note; the flow sentence gives dollar figures in a 2015-prices paragraph; tables need titles; the phone axis on chart 2 hides 2021; the rivals paragraph would read better as a list.

## Round 10 (18 December 2026, run 22, v10)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.4 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.3 |
| Fact-checker | 7.4 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.50** |

Not published. **Words beyond the figures (hard rule, found by all three analysts and the fact-checker):** the standfirst's "at least half of the goods fall is other economies…" and the short answer's "most of the goods fall is not China" fail on the page's own 2005–07 base (others 45–50%, China 50–55%); "at least 45% … on every base" is 44.51% unrounded (the script's assertion tested the rounded figure). Every table cell, chart label and growth figure reproduced (fact-checker: both tables in full, screen-reader text, nine raw series against the API). v10 led with the others' part of the goods fall at 2015 prices (45–66% by country on six bases; 136–214% by flow), split China's part into weight (9–31%) and own ratio (16–42%), tightened the test to import volume under half of real GDP growth and under investment (11 of 15 spans ending by 2021 would have failed; all four since passed), rebased China's chart to 2019 with exports added.

Main points:
- **All five:** the claim mislabels its number. The 45–66% is the change in the others' ratio with *all* partners (46.5→43.4 at 2015 prices), net of their rising trade with China; "trading less with each other" is the flow quantity (136–214%). Say "the other economies' own goods trade ratio fell".
- **Tutor, economist:** apply the size (gravity) argument to the others too. Economist's frictionless benchmark on 191 real GDP shares: China's growth alone cuts the others' trade with each other by 9.9% (4.2 of the 6.0 points) and doubles their trade with China (observed ×1.69), while their all-partner ratio should be flat (×1.015) and in fact fell (×0.933): that fall is the genuine finding.
- **Economist:** the price base is a hidden choice. Others' part (Shapley) on 2008 prices 73–80%, 2010 prices 67–76%, 2015 prices 47–63%, 2024 prices 51–66%; the claim survives and strengthens on earlier bases; say the level is a 2015-base level. Unit values miss quality gains in imported chips and machinery (understating import growth) and any overstatement of China's real GDP raises the test's bar: both favour the hypothesis; name them.
- **All three analysts:** the test can only refute. Every pre-2021 pass was a downturn (2007–09, 2013–16, 2017–19); three of four passes since contain 2022 (imports −7.2%); the elasticity was 0.34 over 2019–25, so continuing on trend passes; 2018–20 failed by 0.6 points and 2022–24 passed by 0.7. Add a leg that separates the building slump: imports by product (UN Comtrade or China customs: ores and fuels against machinery and parts).
- **Finance:** the headline (others ≥45%) has no disproof of its own and rests wholly on the volume indices (in dollars the others' all-partner ratio rose, 48.4→48.9): put that in the strip. Size Hong Kong (goods trade about 1.2% of world GDP in both windows) instead of "not used". Literature stops at 2022; nothing on 2025 tariff front-loading or China's falling GDP deflator.
- **Fact-checker, finance:** the page's world totals (58.7/58.4) differ from the WDI's own NE.TRD.GNFS.ZS (59.2 both) and services 12.1 against BG.GSR.NFSV.GD.ZS 11.9: say the page divides world totals itself. SOURCES.md said every series was last updated 16 December; China's real GDP is stamped 11 November (corrected after the round).
- **Designer:** lead-chart end labels pushed off their lines (35.9 reads as China's); bases table wraps its period labels to four lines and cuts the last column at 320px; lead title states no figure; chart 2's 2019 = 100 rule is navy like Real GDP and the title's % changes are not on the chart (labels are index levels); tables wider than the lead chart; the 9–31/16–42/136–214 paragraph is the hardest on the page; home sparkline is in dollars beside a 2015-prices sentence.

## Round 11 (18 December 2026, run 23, v11)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.3 |
| Sceptical academic economist | 5.4 |
| Fact-checker | 8.1 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.20** |

Not published. **Figure mismatch (hard rule; tutor, economist, fact-checker):** "about half of China's own fall in dollars (52%)" was computed from rounded dollar ratios (59.5, 33.2) the page did not show; unrounded it is 52.8%, so 53%. v11 led with the other economies' goods ratio at 2015 prices against a size benchmark (46.5→43.4% where size predicts 46.5), their part of the world's goods fall (45–66% on six bases, 49–83% at 2008, 2010 and 2024 prices), China's raw-material tonnages from UN Comtrade (new data), and test margins.

Main points:
- **Economist (5.4): the others' fall is the EU's, and a deflator story.** A shift-share over 182 economies puts the within-country fall at −3.38 points, −3.37 of it in the EU27; the non-EU others' ratio rose (36.8→37.7 at 2015 prices). For the EU, UNCTAD goods volume over GDP falls 75.3→62.8 while its national-accounts trade at constant prices rises 75.4→100.1 (France 53.9→34.7 against 56.0→67.7). Confirmed in run 23 (also without Ireland: 75.0→62.8 against 73.9→95.0).
- **Economist, fact-checker: "at least 44% … on every base" holds only on the six bases shown** (17 of 35 three-year pairs and 17 of 63 single-year pairs fall below 44%; 2005 to 2025 gives 23%).
- **All three analysts and the fact-checker:** the size benchmark is flat by construction, so "size predicts 46.5%" is the 2006–08 level (the pre-crisis peak). The claim's "this" pointed at the shortfall while the 44% is the change in the own ratio. The strip printed the same 44.51% as 44 and 45.
- **Tutor, finance:** the strongest objection to the headline is the price measure (in dollars the others' ratio rose; national accounts rise), not the building slump; it belonged in the strip.
- **Finance, tutor, economist:** rising raw-material tonnes do not rule out a building slump (steel exports, stockbuilding, coal policy); test chapters tied to construction and manufactures directly (economist: wood −27%, iron and steel articles −14%, vehicles −45%, plastics −21%, organic chemicals −14%, instruments −23% in dollars 2019–25). Finance: name foreign export controls as a rival.
- **Designer, economist, tutor:** "since 2021 … 16.1% … 8.4%" were 2022–25 figures; Background's 2.7% a year is national accounts (goods and services), which Limits said the page did not use; date ranges break on phones; the second chart's title ran to three lines.

## Round 12 (18 December 2026, run 23, v12)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.6 |
| Sceptical academic economist | 6.3 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.54** |

Not published (below the bar). **No figure mismatch** against the raw files (fact-checker: every number in the strip, both tables, both charts and the alt text; World Bank and Comtrade rows checked against the APIs). v12 led with China: import volume +10.1% against real GDP +33.1% over 2019–25; in dollars a $205bn import shortfall against keeping the 2019 share of GDP, $243bn of it in four groups of manufactures; the world's goods fall at constant prices shown as a question of Europe's price indices (EU 75.3→62.8 on UNCTAD, national accounts 75.4→100.1).

Main points:
- **Economist, finance: an HS-edition break.** HS 2022 moved flat-panel display modules from 9013 (chapter 90) to the new heading 8524 (chapter 85): 9013 was $26.9bn in 2021 and $3.0bn in 2022; 8524 $39.8bn in 2022 and $38.4bn in 2025. With consistent headings instruments change about 0% to +14% (shortfall $20–34bn, not $59bn) and machinery and electrical about +22–24% (shortfall $67–81bn), which undercuts the export-controls reply. The four-group total is unaffected.
- **Tutor, economist: "raw materials kept pace" is true only against total import volume.** Against real GDP (+33.1%) four of the six lag in tonnes (crude +14.5, LNG +14.8, iron ore +19.4, soya +26.3); say "lagged output less than manufactures". Fuels (chapter 27) alone fell short (+$23bn); the negative bars are ores, copper and gold (price-driven; gold $37bn of the −$63bn "metals" bar). Show fuels and gold separately.
- **Tutor, economist, fact-checker: "since 2019" is a continuation, not a break.** Manufactured imports fell 18.6→7.8% of GDP over 2005–19 (about 6% a year) and 7.8→6.5% over 2019–25 (about 3% a year); flat 2019–21 and since 2023. Import volume grew 0.44 times as fast as real GDP over 2013–19 and 0.40 over 2017–23. The shortfall is $90bn for 2019–24 against $205bn for 2019–25. The volume gap opens after 2021. Drop "stronger" beside Kee and Tang.
- **Economist, tutor, finance: the test.** Its investment condition never binds (investment grew more than half of real GDP in all 19 spans); it passed in the 2013–16 slump; add a condition on manufactures or product mix (finance: manufactures below 6.5% of GDP in 2026–27 while raw-material tonnes grow), or mirror data from Japan, Korea, Germany.
- **Finance, economist: answer size with a number:** China's share of world GDP in dollars was 16.4% in both 2019 and 2025.
- **Fact-checker:** the "shift of output towards China" (1.6) is mostly the EU's falling share (1.18) against China's rise (0.70) and the rest (−0.26). Bar subtitle reads as ×0.339 (say ×1.339). Goods 49.0 plus services 12.1 exceed the 58.7 total with no word on the different sources (also designer). Bar alt text names four groups above zero, six are. HS 71 is gold, stones and jewellery; "all other chapters" includes HS 99 ($11bn).
- **Designer:** phone bar labels collide at 320px ("Raw" includes food); bar colours unexplained; the page reads as two essays (world, China) under one title; the lead chart title reads off values instead of making the point.
- Supporting evidence the page does not yet show (economist): car imports (8703) halved, $47.1bn to $23.1bn; polyethylene (3901) −21%; chip-making tools (8486) $26.4bn to $50.3bn (stockpiling ahead of controls?). UNCTAD's France index implies export unit values in dollars +65% over 2015–25 against a GDP deflator +23%.

## Round 13 (18 December 2026, run 24, v13)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.4 |
| Finance professional | 7.0 |
| Sceptical academic economist | 6.6 |
| Fact-checker | 7.8 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.28** |

Not published. **One labelling mismatch (hard rule; fact-checker, economist):** "gold alone $37bn" is the shortfall of all of chapter 71 (precious metals and stones, jewellery); gold (7108, not in the saved files) was $43.9bn → $102.2bn per the fact-checker's API pull. Every other figure (about 70 recomputed by the fact-checker, 20+ by finance, all by the tutor and economist) matched. v13 led with China's manufactured imports other than chips and chip-making tools as % of GDP in dollars (15.1% in 2005, 5.5% in 2019, 4.1% in 2025) as a twenty-year trend; machinery and instruments as one group across the HS 2022 break; chips and tools apart (+42.9%); a test of import volume against half of real GDP and of manufactures against GDP in dollars.

Main points:
- **All four analysts: the "twenty-year trend" is mostly prices before 2013.** China's GDP in dollars over GDP at 2015 prices went 0.513 (2005) → 0.993 (2013), flat after (0.999 in 2019, 1.005 in 2025): renminbi appreciation and rising non-traded prices inflate the denominator. Import volume over real GDP was flat 2005–13 (index 101 → 100) and fell about 3.1–3.3% a year in 2013–19 and 2019–25 (5% a year 2021–25). So the volume lag dates from about 2013 and has sped up, not slowed; "not a new break" and "at a slower pace" are true only of the dollar share.
- **All four analysts: the test contradicts the claimed history.** Leg one would have refuted the hypothesis in 11 of 15 spans during the trend offered as support; leg two passed 16 of 17 spans, including 2005–13 when volumes kept pace, and passes under a pure price rival and under weak demand. "Both legs can only refute: the trend passes them" is false for leg one.
- **Tutor, finance, economist: the discriminating evidence is unused.** 2019–25 export volume +50.5% against import volume +10.1% (goods surplus $421bn → $1,183bn); manufactured imports against exports in dollars 45.9% (2005), 31.9% (2019), 21.1% (2025). Weak demand or assembly moving abroad would cut exports too; name relocation of assembly as a rival; Made in China 2025 (2015) as the policy rival.
- **Tutor, finance, economist: rivals answered with dollars.** Raw materials' rise is price and chapter 71; without 71 raw materials went 5.2 → 5.5% of GDP; iron ore in tonnes +19.4% against real GDP +33.1% fits a building slump; concede it and answer with machinery and car units.
- **Finance, economist, tutor: the "Manufactures" label overreaches** (HS 28–40, 84–92 leaves out 41–70 and 93–97; "raw materials" 71–83 includes steel articles and tools). Rename "chemicals, machinery and vehicles" or show a wider definition (shortfall $296bn against $273bn; leg-two record unchanged, per the economist).
- **Fact-checker:** "part of the rise in dollars is price" compares tonnes with real GDP; compare dollars with tonnes (dollars grew faster for five of six; coal the reverse). "The world is not trading less" (58.7 → 58.4) should be "about as much", or show 55.0 → 56.3 at constant prices. Polyethylene −21% is dollars (tonnes −17.4%). 2005–06 manufactures include chip tools: say so on the chart. CSV ratio 0.3043 against the page's 0.31 (rounded figures).
- **Economist:** UNCTAD's France index implies export unit values in dollars +65% 2015–25 and volume −18% against national-accounts exports +24%: say the index looks broken, or say why China's UNCTAD import index deserves more trust.
- **Designer:** bar values vanish at 320px and phone labels (Mach, Metal) are unexplained; axis ±$200 wastes height; gap of about 175px under the lead chart at 1440 (rail taller than chart); "5.5%" label ambiguous where lines cross at 2019 (add markers); Findings needs subheads (world, Europe, China); periods table cut at 320 and wrapping at 390; "all four since passed, some narrowly" cites spans before 2020; footer apostrophe straight.

## Round 14 (18 December 2026, run 24, v14)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 6.8 |
| Finance professional | 6.8 |
| Sceptical academic economist | 6.8 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.3 |
| **Average** | **7.22** |

Not published (below the bar). **No figure mismatch** (fact-checker: every figure in the strip, titles, tables and bars, about 60 more in the text; World Bank and Comtrade rows against the APIs; CSV downloads byte-identical). v14 led with China's export volume (+50.5%) against import volume (+10.1%) since 2019, after the two moved together in 2013–19, and with imports of chemicals, machinery and vehicles (CMV) as a share of exports (31.9% → 21.1%); test on import against export volume and on that share.

Main points:
- **All three analysts: the 2019 break is on the export side, so "the data fit its resuming after 2019, faster" is contradicted by the page.** Import volume fell against real GDP 3.3% a year in 2013–19 and 3.1% in 2019–25; CMV over GDP fell faster before 2019 (8.20 → 5.48%, −33%) than after (5.48 → 4.08%, −26%); CMV over total imports has stopped falling (30.7, 30.5, 30.8% in 2023–25; 41.0% 2013, 38.4% 2019, 30.7% 2025 per the tutor). CMV imports were flat in dollars ($799bn 2013, $798bn 2019, $795bn 2025): about two-thirds of the 10.8-point fall in the export share is the export boom.
- **All three analysts: weak domestic demand and overcapacity fit at least as well, and the test cannot separate them.** Real investment +20.8% against real GDP +33.1% (41.8% → 37.9% of real GDP), surplus $421bn → $1,183bn; both legs pass under any export boom. Finance: a real depreciation, China's dollar price level relative to the world's 0.962 (2019) → 0.846 (2025), with world export volume +13.4% against China's +50.5%. Economist: against fixed investment in dollars (NE.GDI.FTOT.CD, +19.9%, not yet fetched) the machinery shortfall is about $67bn, not $132bn (finance: about $72bn against real investment). Separate tests suggested: CMV against GDP, investment or total imports; machinery against investment; CMV imports rising if investment recovers; import penetration (needs NBS output or input-output data).
- **The strip's objection is a straw man** ("China can make no more than before"); the fair rival is weak domestic absorption plus overcapacity.
- **Wording (fact-checker, all analysts):** the strip omits "imports of" ("Chemicals, machinery and vehicles … fell from 31.9% of China's exports"); "five times as fast" divides cumulative changes (7.0–7.1% a year against 1.6%, 4.4 times; 3.9 times for 2019–24); "Chinese export prices have fallen too" is contradicted by the page's data (implied export unit value +0.3% 2019–25; −16% from the 2022 peak); "as much of its output as in 2008" (2008 alone 60.9%; say 2006–08); "the lag is largest in machinery and chemicals" holds in dollars only (vehicles −37%, 71% of their 2019 value); "chapter 71 … $37bn" is its part of the shortfall, not its imports ($118bn); 24.0% is the Comtrade sum, the WDI gives 24.5% (shortfall about $196bn on that basis); price level "flat since 2013" end to end only (1.12 in 2021); "four … as a building slump would predict" (only iron ore is a building input).
- **Designer:** the headline question has no chart (chart_goods_groups.csv is unused); about 220px of empty column under the lead chart at 1440 because the rail is longer (also tutor, economist); bar values vanish at 320 and lose "$" at 390; sort the grey bars; phone-label key shown on desktop; tables wrap "2006–/08" and cut the "Dollars, %" column at 320; marker missing at the "31.9%" label; "The world and Europe" heading over a table that includes China.

## Round 15 (18 December 2026, run 25, v15)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 6.8 |
| Sceptical academic economist | 7.0 |
| Fact-checker | 8.8 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.60** |

Not published (below the bar). v15 is the first version under the new title, "Is China now making what it used to import?": imports of chemicals, machinery and vehicles less computing hardware $752bn (2013) → $701bn (2025) against manufacturing value added +64.3% and computing hardware imports +98.2%; test on that share of manufacturing value added (fail if it falls by less than 1 point over 2025–27). **Fact-checker: no figure mismatch** (about 60 figures recomputed; raw rows checked against both APIs; CSVs byte-identical). **One count error in the Sources text, found by the economist:** "eight headings and five subheadings" (six subheadings). Counted here as a mismatch for the 20-round rule, to be safe. Unsupported words: "mostly gold" (no heading 7108 in the files); "the same at both ends" (0.99 and 1.00).

Main points:
- **All three analysts: the test does not separate substitution from weak demand.** It passed in the slumps of 2021–23 and 2022–24 and fails in recoveries whatever substitution does (2016–18: imports +21.5%, value added +22.7%); a dearer renminbi or falling import prices pass it; a repeat of 2023–25 (weak investment, export-led value added) passes. Against fixed investment the ratio nearly stalled in 2024–25 (9.55 → 9.51). Suggested: a demand-conditioned test (tutor), a quantity leg (economist), net trade by chapter from Comtrade exports (finance).
- **Tutor, economist: the reply uses 2021, when the price level was 1.12.** Use 2013–19 (imports −0.7%, value added +30.3%, investment +43.3%).
- **Finance, economist: split chemicals.** Organic chemicals (29) −25% and plastics (39) −22%; pharmaceuticals (30) $15bn → $40bn and cosmetics (33) $2.4bn → $16.3bn did the rising.
- **Tutor, finance, economist: vehicles fell only after 2021** (car imports $47.5bn, $47.1bn, $52.9bn in 2013, 2019, 2021, then $23.1bn; 0.93m cars in 2021) and include aircraft (88: $23.2bn → $18.0bn).
- **Tutor, finance, economist: computing hardware is a weak control** (chips feed re-exported electronics; servers and tool stockpiling in 2023–25; computing rose only 5.3% in 2021–25). Rely on food, ores and fuels for domestic absorption.
- **Economist:** chapter 99 holds $104.7bn in 2013 (5.4% of imports; $7.1bn in 2015), an anomaly in the base year; from 2015, imports +1.1% against value added +50.6%. "Manufacturing output" is value added. "Raw-material tonnes, so prices do not explain" does not follow (only cars do that work). Leaving 8471/8473 in, CMV −0.5%.
- **Fact-checker:** the WDI's own world ratio (NE.TRD.GNFS.ZS) averages 59.2% in both windows against the page's 58.7/58.4; "barely grew" for +14.8%; "the result is the same" for start years 2011–16 (imports fell from 2011–14 starts, rose 1.1% and 6.6% from 2015 and 2016).
- **Designer:** lead title three lines (cut to one or two), subtitle four lines; the test is never drawn; reference rules for GDP and value added on the bar chart; phone bar labels cryptic and lose "%"; lead axis has no 2013 tick and runs to 50 on phones.

## Round 16 (18 December 2026, run 25, v16)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.8 |
| Finance professional | 7.3 |
| Sceptical academic economist | 6.8 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.4 |
| **Average** | **7.54** |

Not published (below the bar). **No figure mismatch** (fact-checker: every number on the page; 20 World Bank cells and 302 Comtrade rows against the APIs; CSVs byte-identical; chart coordinates mapped back to the CSVs; the Sources counts now right). v16 added China's exports by chapter (industrial chemicals net −$27bn → +$166bn; vehicles balanced → +$277bn), split medicines and cosmetics out in the bar chart, moved the reply to 2013–19, disclosed chapter 99 with a 2015 base, added the ratio chart from 2005 and a second test leg (share of fixed investment must fall).

Main points:
- **All analysts again: the test passes under the rival.** A 1-point fall needs only a 6.9–7.4% rise of value added over imports: about 7% renminbi appreciation, 7% cheaper imports, or export-led value-added growth with flat imports all pass. Economist: state the test in real terms (imports deflated by the import unit value index, value added by the price level; both in raw_wdi_china_extra.csv) or add a quantity leg (cars, polyethylene). Tutor: say a pass is weak support; a rival-failing test would be falling imports with rising exports in the same four-digit headings (more Comtrade pulls). Finance: net balance or imports ÷ (imports + exports) by group.
- **All analysts and the fact-checker: "Weak demand does not turn China into a net exporter" contradicts "weak demand at home and spare capacity fit that surge".** And machinery was already a $312bn net export in 2013 (the three groups +$284bn): only chemicals and vehicles turned; machinery's surplus nearly trebled.
- **Tutor, finance, economist, fact-checker, designer: medicines and cosmetics (30, 33; $17bn → $57bn) sit inside the headline group but are called consumer goods and coloured dark at +225%.** Without them −12.3% ($735bn → $645bn); the table does not reconcile with the strip total.
- **Tutor, finance, designer: the computing exclusion helps the claim.** With all computing hardware in, the group rose 22.2% ($1,040bn → $1,271bn); "Left in" must say computers and parts only. Argue the exclusion openly.
- **Economist:** the import unit value index (114.3 → 97.6 over 2013–19) and total import volume (+21.3%) are unused, so "imports fell 0.7%" may hide volume growth; ch. 89 includes ships ($63.8bn of 2025 exports); "ores" includes manufactured metals 72–83; the ratio fell faster in 2005–13, so "since about 2013" is framing; placebo: all other imports (excluding computing and ch. 99) held 27.4% → 26.9% of value added.
- **Fact-checker words:** "kept growing" (food and fuels peaked in 2022); "flat until 2021" (range $87–121bn); the 2021 car count is in no derived CSV; lead subtitle omits computer parts.
- **Designer:** the dashed computing line is the most eye-catching and the falling line is below the fold on phones (make computing a light context line; band 2013–19); mark 2013 on the ratio chart; end labels run past the panel at 768–1440; rail lists two near-duplicate ratio files and omits the bar chart and test record; phone bar values vanish at 320; table headings too long at 390.

## Round 17 (18 December 2026, run 26, v17)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.2 |
| Finance professional | 7.3 |
| Sceptical academic economist | 7.0 |
| Fact-checker | 8.6 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.78** |

Not published (below the bar). **Figure mismatches (hard rule; v17 is not a fallback candidate):** the placebo's "fell 6.2% at constant prices" came from rounded levels (24.3, 22.8) the page never showed (unrounded 6.0%; tutor, finance, fact-checker); "46.8% … against 49.1%" compared an unrounded figure with one computed from displayed levels (48.9% like for like); the placebo was described as "every other import … less computing hardware and chapter 99" but also left out medicines (28.0% → 28.1% as described). v17 made the headline group producer goods ($735bn → $645bn, −12.3%; medicines out), added constant prices (imports over the World Bank's MUV index, value added over China's price level: imports −17.0%, value added +62.3%; share 22.2% → 11.3%) and one test at constant prices (fail below a 5% two-year fall; 6 of 19 past spans fail, 5 before 2013, 1 of 11 since).

Main points:
- **Economist: the 2013 break depends on the deflator.** With China's export unit value index (closer to factory prices) deflating value added, the share fell 42.3% in 2005–13 and 52.8% in 2013–25; only 2 of 8 pre-2013 spans fail. Finance: value added over the GDP deflator is not real manufacturing output; give a sensitivity on export prices.
- **All analysts: the test still passes under an investment slump; 10 of 11 spans since 2013 pass (a momentum test).** Suggested: relative to other imports (tutor), a condition on investment (finance), composition by chapter (economist: four chapters, 87, 90, 29 and 39, carry $96bn of falls; r = −0.22 between import and export changes by chapter).
- **Finance and economist: relative prices are an unnamed rival** (MUV over China's export unit value +13.1% 2013–25, +17% 2019–25; expenditure switching passes the test).
- **Finance: chemicals deflated by the MUV are mostly an oil-price story:** polyethylene import tonnes rose 64% (9.7 → 15.9 Mt) while its unit value fell 33%; the turn in tonnes came after 2019.
- **Tutor and finance: the placebo deflated food, fuel and ores by a manufactures index**; use tonnes (oil +105%, ore +56%, soya +76%).
- **Economist: chips back in, 8 of 11 spans since 2013 fail;** the investment figure in the weak-demand reply contradicts the housing objection; iron ore against a building slump does not follow.
- **Wording:** "Producer goods fell; what China consumes grew" (fuels and ores are inputs); the assembly rival stated backwards (it predicts falling exports; machinery exports rose $746bn → $1,303bn); "computers and parts carry the rise since 2023" names no series ($439bn → $482bn is machinery with computers in); "5 of them before 2013" includes spans ending after 2013.
- **Designer:** subsection headings repeat the chart titles; bar chart on phones loses values at 320 and "%" at 390, with cryptic short labels; bar title should cover every bar ("every other group grew"); lead plot below the first phone screen (balance the title); "drawn light" should be "dashed"; "24.4%" label sits on the line at 390.

## Round 18 (18 December 2026, run 26, v18)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.3 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.1 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.84** |

Not published (below the bar). Fact-checker: no figure mismatch (about 75 figures; Comtrade, World Bank and Pink Sheet rows against the sources; CSVs byte-identical). **Rounding against the house rule, found by the designer and the finance reviewer, counted here as a mismatch to be safe (as in round 15), so v18 is not a fallback candidate:** "22.2% … 11.3% … 25.1% … 11.9%: a fall of 48.9% or 52.8%" (from the shares shown 49.1% and 52.6%); "imports −5.9%, value added +8.9%, a fall of 13.7%" (13.6% from the figures shown); designer also: "$735bn → $645bn" beside −12.3% (12.2% from the figures shown). v18 tested on two deflators for value added (price level, China's export unit value): fail if the share at constant prices falls by less than 5% on either; 9 of 19 past spans fail, 4 of 11 since 2013. It dropped the dating of the start, named relative prices as a rival, used tonnes and a dollar placebo with medicines named.

Main points:
- **Economist, finance: the test fails about a third of the time when the hypothesis holds (4 of 11 since 2013) and passes under an export-led slump, so "a fail would count heavily" is wrong.** Economist: test that weak demand fails: if fixed investment at constant prices grows by X% over 2025–27, these imports must grow by less than half as much. Tutor: a test conditioned on an investment recovery, or tied to the net-trade swing.
- **Economist: "a dearer renminbi … cancels in both" is false for the export-price deflator** (pass-through below one); the fall on that deflator correlates 0.82 with MUV over China's export unit value across spans (0.60 on the price level). From 2021 to 2025 imports at constant prices fall 23.8% on the MUV, 10.8% on China's import unit value.
- **Finance, economist: rest the claim openly on 2013–19.** The share fell 19.1% (price level) or 24.5% (export prices) in 2013–19, 36.8% or 37.5% in 2019–25; 63–68% of the log fall is after 2019, when the rivals are strongest. In dollars the split is even (27.1%, 26.8%). Economist: in 2013–19 fixed investment rose 43% in dollars while these imports fell 5.1% (share of investment −34%); 2014–16 was itself a slump; 2016–19 still shows a 9.6% fall at constant prices.
- **Tutor, finance, economist: computers and parts need their own reason** (export controls cover chips and tools); with them in −5.5%. "Mostly yes" should say: outside semiconductors.
- **Tutor, fact-checker: the placebo includes chapter 71 (gold, $18.3bn → $118.0bn)**; without it other imports 26.8% → 24.5%. "Everything outside this group, medicines, …" reads as a list of things included.
- **Tutor, fact-checker: chemicals "much of that is price" is supported only for plastics** (polyethylene $1,535 → $1,033 a tonne, 64% more tonnes, value +10%; nothing for chapter 29). Tutor: show machinery plus vehicles separately at constant prices; scope the chemicals claim to net exports.
- **Fact-checker:** "producer goods" includes cars ($24bn of the $90bn fall; without cars about −9.6%) and consumer electronics; "every other group grew" holds for the groups shown (the left-out chapters less 71 fell 6.6%); Sources omit TX.UVI.MRCH.XD.WD and list NE.GDI.FTOT.CD, unused; the UVI's base is 2014; "exported 1.10 million and then 8.44 million" lacks years; 8486 covers display-making machines too.
- **Finance: the assembly reply is weak** (phones and displays could move to Vietnam while EVs and batteries grow): mark untested (needs customs regime or headings 8517, 8541).
- **Designer:** lead title three lines at 1440, five at 390, plot below the first phone screen; subtitle "…, dashed" reads as if the imports line is dashed; table heading "Exports of the same goods" over a half-imports table, row labels wrap to three lines on phones; ratio chart "25.1%" sits on the line at 390, end markers overlap at 2025, 320 axis shows only 2010 and 2020; method bullets dense; bar chart at 320 loses values (horizontal bars under about 500px).

## Round 19 (18 December 2026, run 27, v19)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.2 |
| Finance professional | 7.8 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.98** |

Not published (below the bar). Best average of nineteen rounds, but **figure mismatches (hard rule; v19 is not a fallback candidate):** "With chips and chip-making machines in the group, 4 of the 11 since 2013 fail" is 5 of 11 (economist: the script's share branch for 2023–25 used the group without chips; with chips the share fell 4.94%); "investment, which has been weak since the 2021 property slump" is contradicted by the page's own data (fact-checker: +6.4% in 2021–23 and 2022–24, +9.6% in 2021–25; only 2023–25 was below 5%). The fact-checker matched every other figure, five WDI series and eleven Comtrade rows against the live APIs, and the MUV values against the Pink Sheet. v19 replaced the share test with a rule that weak demand fails (if investment at constant prices grows 5% or more over 2025–27, these imports must grow less than half as fast; 1 of 10 spans since 2013 fail, 3 to 5 of 8 before), kept the 5% share rule as a weaker branch, rested the evidence on 2013–19, recomputed every change beside displayed figures with assertions, and took gold out of the placebo.

Main points:
- **Tutor, finance, economist: the 0.82 correlation between the relative price and the fall on the export-price deflator is built in** (the export-price share is the dollar share × XUV/MUV). Against the dollar share it is 0.24 (0.05 since 2013).
- **Economist: since 2013 imports at constant prices do move with investment, around a falling trend** (two-year spans: imports ≈ −15.3 + 1.27 × investment); the rule fails under that relationship only above about 20% investment growth. The level fall is all after 2021 (+8.9% 2013–21, −23.9% 2021–25). The record depends on the import deflator (China's import unit value: 4 of 10 since 2013). "A general change in manufactures prices cancels on both deflators" is false for the price level.
- **Finance, economist: −20.8% for 2019–25 is −7.6% in dollars**; the MUV's rise does most of it; "as" implies cause. Finance: the all-in constant-price share still falls 28.8% / 34.2%; state why medicines are out in advance; total fixed investment is mostly property; the GDP deflator probably understates real factory growth (works against the claim).
- **Tutor:** disproof and reply read as fragments; overlapping spans (about five independent readings); flag the import unit value's 2020 jump as a probable break; print the price level to three decimals (62.3% is not reproducible from 0.99 and 1.00).
- **Fact-checker:** lead chart 87.7 against "12.2% less"; bar −3% against text 2.5%; 2021 car imports and 2025 car exports are Comtrade estimates; SOURCES.md opens "All raw data come from the World Bank" and says cars use 2013, 2019 and 2025 only.
- **Designer:** the lead chart is in dollars while the strip is at constant prices (put the constant-price story on the lead chart and drop the dashed computing line); bar chart loses values at 320; 24.4% label near the lines at 320–390; method section before any finding (fold it); split "The test"; band label "before the property slump" ends 2019 while the objection dates the slump 2021.

## Round 20 (18 December 2026, run 27, v20)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.0 |
| Finance professional | 8.0 |
| Sceptical academic economist | 7.8 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 7.6 |
| **Average** | **8.02** |

Below the bar (9.0), but **no figure mismatch** (fact-checker: every figure on the page recomputed independently, live checks of WDI and Comtrade rows exact; all five reviewers found none). The best clean version of twenty rounds, so **v20 is published under the owner's 20-round rule**, with wording and attribution corrections only: "foreign manufactures" → "world manufactures" (the MUV includes China; economist); the share rule says "on both deflators" (finance); the test no longer says it is "built so that weak demand fails it" (tutor, finance, economist: on the post-2013 line it fails only above about 20% investment growth); "a weaker check" reworded; true minus sign in the fitted line; polyethylene years named; chart source lines list TX.UVI (lead) and the WDI series (bars) and "Read 17–18 Dec 2026"; SOURCES.md says which WDI files feed nothing printed; two chart labels nudged off lines. v20 put the lead chart at constant prices (imports, value added, fixed investment), fixed the chips count, dropped the built-in relative-price correlation, added the post-2013 fit and its break-even, the import unit value check with its 2020 break, and folded the method.

Main points (open issues for the first revision):
- **Tutor, finance, economist: the forward test can hardly fail** (on imports ≈ −15.3 + 1.27 × investment it fails only above about 20% investment growth; the largest since 2013 was 17.7%). Finance: judge 2027 against the residual from the 2013–25 line (past residuals −11.7 to +8.2), or a share level (price-level share below 10.5% in 2027). Tutor: apply the share rule as well when investment grows. Economist: say "it fails if the post-2013 downward drift stops".
- **Economist: most of the $90bn fall is electronic parts** (chapter 85 less chips and 8524, 207 → 163; display modules 9013 + 8524, 55 → 41; together about $59bn) and cars ($24bn); chapter 84 machines barely fell (115 → 107), instruments other than 9013 rose $22bn. Those are inputs to assembly for re-export, so the assembly rival is the open question (needs processing-trade data). Deflating imports by China's export unit value instead gives −6.1% (2013–25) and −7.2% (2019–25): a bound. Before 2013 the import–investment slope is about zero; in current dollars the rule fails 2 of 8 before and 3 of 6 since.
- **Finance:** most of the 2019–25 constant-price fall is the MUV; give the current-dollar share (25.0 → 13.4) as the deflator-free measure; constant-price shares are rebased to 2015 (the lines meet in 2015), so only changes carry meaning; manufacturing investment (NBS) is the right yardstick.
- **Designer:** bar chart on phones (horizontal bars with full names; values gone at 320); strip much heavier than the reference; "104.8" struck by the 100 baseline, "142.4" on the dashed line; label 2013 and 2025 on the x-axis; three names for the machinery group; the test paragraph carries about twelve figures; chart widths differ (828 against 884).
- **Fact-checker:** source lines incomplete (lead lacks TX.UVI; bars lack the WDI); SOURCES.md says the world aggregate is used; "Read 18 Dec" where the text says 17 and 18.

# First revision (run 57, 19 December 2026), from v20 as published

Owner's rule of 18 December: bar 8.0 average with none below 7.0, at most 8 rounds, hard rule on figure mismatches.

## Revision round 1 (19 December 2026, run 57, v21)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.8 |
| Sceptical academic economist | 6.8 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.74** |

Below the bar (average under 8.0; economist below 7.0). Fact-checker (about 110 figures, six live Comtrade values): no figure that does not match the data. Tutor, economist and designer flagged "phones and network gear fell 16.0% since 2021" (from levels not printed; 15.8% unrounded) and the strip's −20.0% and +10.2% (computed from rounded levels not shown in the strip).

v21 added: the group's 2013–25 change in twelve parts; China's imports and exports of electronic components, displays and car parts against its exports of assembled phones, computers and TVs (assembly rival); a deflator bound (China's export unit value: −6.1%, −7.2%); a new forward test against the 2013–25 line through investment (fail if imports beat it by more than 7.7 points).

Main points:
- **Economist: re-imports.** China's imports from China itself (bonded-zone round-tripping) are inside the group: about $100bn in 2013 and $39bn in 2025 in the group's chapters; 8517 $25.5bn → $6.9bn is most of the phones bar; 9013 $11.3bn → $0.2bn. Net of re-imports the group falls about 4.7% in dollars and 9.8% at constant prices; the share of value added still falls about 45%. The decomposition's "mostly inputs to assembly" does not survive as written.
- **Economist, fact-checker, tutor: component exports ×2.5 is half batteries** (8507 $7.7bn → $82.1bn), and 8541 includes solar cells; component exports are also what assembly abroad predicts. Remove it from the evidence box.
- **All but the fact-checker: the constant (15.3) is too precise.** OLS se 5.1; non-overlapping spans give −11.1 (b 0.90) and −21.4 (b 1.77); spans ending by 2019 give −7.8 (b 0.80): the shortfall predates the slump but its size is uncertain. On China's export unit value, a = −11.8 (economist). Give a range.
- **Tutor, economist: the "weak demand" column is a straw man** (forced through zero the best slope is −0.08); frame the test as "does the shortfall persist?"; a pass is consistent with the claim, not proof.
- **Tutor, designer: the hypothesis box still states the old rule**; the MUV objection quotes the first rule's 4 of 10.
- **Finance, economist: headline uses the deflator with the biggest fall** (−17% MUV, −13.6% import UVI, −6.1% export UV): give the range in the short answer and lead subtitle.
- **Finance, fact-checker: net against gross** ($58bn + $32bn = the whole net fall; gross falls $137bn).
- **Tutor: cars are consumer goods** while medicines are left out for that reason; show the test without cars (constant −13.8 without cars).
- **Designer:** a chart for the test; bars grouped by family with one-decimal labels; heading for the assembly test; denser paragraph to cut; disproof phrasing ("fall by less than 3.9%").
- **Fact-checker:** "since 2021 both have fallen" (displays rose); 8541 label should name solar cells; stale comments and docstring in analyse.py.

## Revision round 2 (19 December 2026, run 57, v22)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.2 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.98** |

Below the bar (7.98; none below 7.0). Fact-checker (90+ figures, eight live Comtrade values incl. partner 156): every figure matches the data. **Designer: the test table is not reproducible from the line as printed** (−15.7 + 1.44 × 6 = −7.1, page −7.0, from unrounded coefficients): a derived-figure mismatch, fixed in v23 (table computed from the printed line). Fact-checker: the strip's −44.5%/−48.6% and the history's 12.2%/4.7% are from rounded levels not shown beside them.

v22 took re-imports (partner 156) out of every import value: the group's dollar fall became 4.7% ($633bn → $603bn; 12.2% with re-imports), mostly cars; electrical gear from abroad flat; the share of factory value added still falls 44–49%. Test reframed as a shortfall.

Main points:
- **Tutor, finance, economist, fact-checker: the claim's range (11.0 to 22.3) mixes intercepts from fits with different slopes**; at the fitted slope 1.44 the shortfall is 14.8/16.8 on alternate spans and 14.4 on spans ending by 2019 (tutor). Economist: the intercept's interval is wide; elasticity-1 version gives 11.4.
- **Economist: the test is judged on the MUV only, and the post-2019 fall at constant prices is mostly the deflator** (−17.9% MUV, −3.7% on China's export prices 2019–25). On export prices the line is −12.0 + 1.28x and 2023–25 already falls below half the shortfall (5.4 against 6.0): report the verdict on both deflators.
- **Finance: test the price rival** (relative price in the span regression: shortfall 14.0 instead of 15.7, price coefficient −0.34); second yardstick (imports over fixed investment, 14.7% → 8.2%); composition rival (value-added growth in sectors that never used these imports); chips' exclusion more prominent.
- **Tutor: the latest spans move towards failure** (shortfall 25.6, 19.9, 10.9); the relative-price rival is muddled (cheaper Chinese goods is substitution; the rival is a passing price advantage or a wrong deflator); disproof box too technical; one objection only.
- **Designer:** headings inconsistent; families not shown in the parts chart; horizontal groups chart on desktop; lead-chart labels collide at 320; prose repeats figures (the page text about 4,100 words); the rail lists two of four chart files.

## Revision round 3 (19 December 2026, run 57, v23)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.9 |
| Sceptical academic economist | 7.7 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 8.2 |
| **Average** | **8.02** |

Met the score bar (8.02, none below 7.0), but **held back**: the tutor (and the designer) found the strip's "with chips and computers in, −24.7% to −30.5%" was the figure with computing hardware *and medicines* in (computing only: −27.0% to −32.6%), and the tutor and finance found the test table's fail line set 7.9 above the hypothesis line (a shortfall under 7.8) where the text says a shortfall under 7.9 (−3.5% against −3.6% at +3%). The fact-checker (110 figures, live Comtrade and WDI) found no figure that disagrees with the data. Both corrected in v24.

Main points:
- **Economist, tutor, finance: "its size is steady" holds only at the full-sample slope**; refits give 9.4 (to 2019, slope 1.05), 14.5 (from 2019, 1.13), 11.0 and 22.3 (alternate spans); give both error rates; the "if the trend stops" alternative was never observed (imports never grew 1.44 times investment), so a pass at high investment means little; pre-specify what a split verdict between deflators means; add a line driven by manufacturing value added (−14.0 + 1.48x).
- **Finance:** headline volume figure set by the deflator (lead with the share); real manufacturing output; promote the control (other imports −7.9% against −42.1%) to the strip; CIF values include freight.
- **Designer:** a scatter of the spans for the test; family subtotals on the parts chart; horizontal desktop bars for the groups chart; round the strip to whole numbers; mark 2013 on the share chart.
- **Fact-checker:** "before 2013" slope included the 2012–14 span (on spans ending by 2013: −0.03); "electrical gear" includes 9013; 8473 also out of chapter 84 machines.

## Revision round 4 (20 December 2026, run 58, v24)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.8 |
| Finance professional | 7.7 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.3 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.80** |

Below the bar, and **figure mismatches (hard rule; v24 is not a fallback candidate)**: the twelve-part bars were differences of one-decimal levels the page never prints (organic chemicals −16.4 for −16.33, phones −2.3 for −2.36, machines −4.8 for −4.85, other vehicles −7.6 for −7.53; economist and fact-checker); "$633bn to $603bn" beside a $29.2bn fall (designer); "$954bn" machinery surplus from separately rounded rows (fact-checker; allowed by the house rule per the tutor). The raw Comtrade re-import and assembly files were refetched this run and reproduce v24's values exactly.

Main points:
- **Tutor, finance: polyethylene tonnes (+64%) kept pace with real value added (+62%)**: no substitution in plastics, and the MUV (+5.7%) overstates the constant-price fall for goods whose price fell 33%. Narrow the chemicals claim.
- **All analysts: "roughly 15 points" is too precise**: intercept s.e. 4.9 (understated: overlapping spans), 95% interval about 4.6–26.8 with the 7.9 fail mark inside; the test is read at investment growth below every past span (min 3.0%). State the claim as "more than 7.9 points".
- **Economist: 72% (log) of the share's fall is after 2019** (price level: −15% 2013–19, −35% 2019–25), when both rivals worked; show the split. Start-year sensitivity (current dollars −42% from 2013, −31% from 2015). GCF at constant prices (+70.0%) is on file, so "no fixed investment at constant prices" needs care.
- **Finance: the share without cars** still falls 42.2% (price level), 46.6% (export prices), 39.6% (dollars): put it on the page. Strip's chips-and-computers variant (−27/−33) was not in the body (also designer, fact-checker).
- **Tutor: the shortfall is a residual trend** (processing trade, investment mix, deflator drift); a pass does not single out substitution.
- **Designer:** "2 of 11 … about 15%" reads as a contradiction (18%); refit variants into a small table; groups chart horizontal at every width; lead label 109.8 on the 100 line; rail omits the share chart's CSV; "this file" link text.

v25: bars are the true changes rounded once (they add to −29.2); dollar levels at one decimal ($632.7bn → $603.5bn, −4.6%); surplus labelled as from the rounded table; claim "more than 7.9 points (15.7 on the line, with a wide margin of error)"; strip evidence leads with the 2013–19 share fall (15–21%) and gives the no-cars and chips-in ranges; short answer says most of the fall came after 2019; polyethylene paragraph says plainly it shows no substitution; hypothesis excludes plastics; start-year range 2011–16 with a CSV; fits table with the intercept's s.e. and interval; the residual caveat; 18% beside the 15%; GCF check in Limits; groups chart horizontal; rail lists the share CSV.

## Revision round 5 (20 December 2026, run 58, v25)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.9 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.8 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 8.1 |
| **Average** | **7.96** |

Below the bar, and **two derived-figure mismatches (hard rule; v25 is not a fallback candidate)**: "fell 15.2% (or 20.8%) in 2013–19 and 34.6% (or 35.1%) in 2019–25" were computed from 2019 shares rounded to one decimal that the page never printed (unrounded 20.9% and 34.5%; fact-checker, economist). Everything else (about 120 figures; live Comtrade and WDI) matched.

Main points:
- **Economist: the free-slope constant is not specific to substitution.** The same line for other imports (everything outside the group less medicines, computing, gold, chapter 99, over the MUV) gives slope 3.23 and a constant of −22.3; at a slope of one the group's gap is 11.4 points against 0.9 for other imports. Test at a slope of one or against the control. Newey–West s.e. 4.6, so "understates" was wrong.
- **Finance: chapter 29's dollar fall is what flat volumes look like when oil falls**; get tonnes (290243, 2901–2909). Aircraft (88: $23.1bn → $17.9bn) is in the vehicles bar. Slope 1.44 has no economic basis. Claim wording: "points of what".
- **Tutor:** the polyethylene check argues against a general deflator; get tonnes for organic chemicals; the dek should say the headline excludes computing (27–33% with it); the claim reads like a regression constant; three "export-price" constructions confuse.
- **Designer:** labels on lines at 768 and 320–390; shaded bands unexplained; "their share" has no referent; "imports stopped following investment before it" reads backwards; "other imports grew 41%" should be "other groups shown".
- **Fact-checker:** the claim is wider than the evidence (chemicals and machinery barely moved in dollars); strip too dense; state how the 15% is computed.

v26: test at a slope of one (gap 11.4 points every two years since 2013, other imports 0.9; fail below 5.7; normal-approximation false-fail 21%; 4 of 11 past spans below, all before 2020); free-slope fits demoted to a table with the control row; chemicals in tonnes from a new Comtrade fetch (2901 +145%, 2905 +60%, 3901 +64%; 2917 −88%, 2926 −94%, 3902 −28%, 3903 −43%): substitution moves up the chain, polyethylene the exception; claim narrowed to machinery, vehicles and processed chemicals; 2019 shares printed; aircraft named; dek gives the chips-in range; bands explained.

## Revision round 6 (20 December 2026, run 58, v26)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.0 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 8.0 |
| **Average** | **7.92** |

Below the bar, and **two false sentences (counted as mismatches; v26 is not a fallback candidate)**: "4 of 11 past spans were below the fail mark (…, 2019–21), all before 2020" (2019–21 runs into 2021; tutor, finance, economist, fact-checker); "Most of the change is phones and network gear … and 9013" (49% of the $61.1bn fall in the group's re-imports; fact-checker). No figure disagreed with the data (about 120 recomputed; live Comtrade and WDI).

Main points:
- **Finance, economist: the record is worse than "one time in five"**: 4 of 11 spans below 5.7 (36%); with the export-price reading as a second condition, 6 of 11 fail at least one. Report the record beside the approximation. The yardstick comes partly from the slump years (8.7 on spans starting 2013–17, 13.7 from 2019; half the earlier = 4.4).
- **Economist, finance: "other imports" is a weak control** (fuels, ores and food over a manufactures index; spread 15.8). China's all-goods import volume index (TM.QTY) gives a gap of 4.4 on average, widening to 10.5 and 10.8 in 2020–22 and 2021–23: the slump held back all imports.
- **Economist: the deflator range leans one way**: imports over China's export prices with value added over its price level gives a fall of 36.8% (37.1% unrounded); quote 37–49%. The 4.9 s.e. treats eleven overlapping spans as independent (about 6.6 on six readings; the interval then includes zero). Chemical weights are mostly Comtrade estimates.
- **Tutor: at low investment growth the test separates the stories poorly**; the headline rests on 2019–25; "fell 15.2% to 20.8%" reads as a level.
- **Finance: the claim is wider than the evidence for machinery** (flat in dollars; the share fell because output grew): say so.
- **Designer:** kicker against h3 subheads; share-chart shading means a different thing from the lead chart's; labels on lines at 320; "21.6%" stands for two lines; density of the short answer; the 18 December revision line reads as internal process.

v27: "all starting before 2020"; "about half"; claim narrowed (cars and processed chemicals; fewer imported machines per unit of output); a verdict rule for a split between deflators (open, not a fail) and the record on it (4 fail, 5 supported, 2 open); the gap's earlier and later averages; the all-goods volume control in the strip and the test; a table of the share on four pairs of deflators (falls 36.8% to 48.6%) replacing the bracketed alternatives; the s.e. scaled to six readings; estimated weights in the caption, Limits and Sources; share-chart shading dropped and labels moved; the 18 December line shortened.

## Revision round 7 (20 December 2026, run 58, v27)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.0 |
| Finance professional | 7.8 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.2 |
| Editorial and visual designer | 8.1 |
| **Average** | **7.94** |

Below the bar. Fact-checker: **no figure disagrees with the data** (about 120 recomputed; live Comtrade and WDI). But four statements did not match the page's own data or sources, counted here as mismatches to be safe (as in rounds 15, 18 and revision round 6), so v27 is not a fallback candidate: "taken out of every import figure" (tonnes and car numbers include re-imports); "read on 18 and 19 December" (the chemical tonnes were read on 20 December); "far more of the feedstocks" (cyclic hydrocarbons +5%); "the share halved" (44.5%). Also: "a 95% interval includes zero" holds only with t on 4 degrees of freedom, which the page did not say (designer, fact-checker).

Main points:
- **Economist, finance: the test has little power against "this group behaves like all imports"** (gap 4.4; pass chance about 43%); a difference against the all-goods volume index averages 7.1 (spread 4.9). The pre-2019 fall depends on the years (price level: 10.8% from 2015; to 2018 8.4%).
- **Economist: chemical products rose to 2019 and fell after it**, except headings 2917 and 2926; 2917 is all polycarboxylic acids, and its weights are estimates (value −89%).
- **Tutor:** "fell 15.2% to 23.6%" reads as a rise; the reply should not end on a concession; one fail is weak evidence; the 2005 fall equals the headline fall (44.5%) by coincidence.
- **Finance:** "they fell 27% to 33%" is the share, not the imports; cars belong in the evidence; name what was not substituted.
- **Designer:** lead-chart 2019 labels collide at 768 and 390; the shares table's main column is off-screen on phones; floating "21.6% (two lines)"; prose density (fold the free-slope section).

v28: wording fixed ("by between", "their share", "nearly halved", "ethylene, propylene and methanol", "every import value in dollars", read 18 to 20 December, the interval for the constant −34.0 to +2.6 with t on 4 degrees of freedom); end-year and start-year checks on the pre-2019 fall; polycarboxylic acids and nitriles in dollars, and the timing of the plastics; cars in the evidence; the reply ends on the no-cars range; the pass chance under an all-goods null; free-slope section folded; shares table with the 2013–25 column first and short row labels; lead-chart and share-chart labels cleared.

## Revision round 8 (20 December 2026, run 58, v28): the last under the eight-round rule

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.6 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.84** |

Below the bar. Fact-checker (about 150 figures; live Comtrade and WDI): **no figure or statement that disagrees with the data.** Designer: the electronic-components bar (−5.5, from unrounded values) against the table's 59.6 → 54.0 (−5.6), and Limits' "the row understates the fall" where the display row rose. Tutor, finance, economist: no mismatch.

**Outcome: published under the eight-round rule.** No revision round reached 8.0 with a clean version. The highest-scoring version whose fact-checker found no figure disagreeing with the data was v27 (7.94); its four wrong statements were corrected in v28, which round 8 found clean on the fact-checker's count. v28 published with round-8 corrections only: "at constant prices mostly after 2019" (dek, short answer; current dollars about equal); "depending on the deflators, or none"; the 2013–19 range opens at 10.0% (imports over China's import unit value, economist); the lead title names the deflator ("On world manufactures prices"); shading "before Covid and the property slump"; a caption note that bars are changes in unrounded values; Limits' HS 2022 sentence ("overstates the rise"); and a disclosure that China's export unit value index jumps 9.2% in 2020 while export value over volume rises 0.8%, on which the 2023–25 gap is −2.5. Snapshot `_review/world-trade/v28-published/`.

Main points (for the next improvement; see notes.md items 17–22):
- **Economist, tutor, finance: a pass separates the stories poorly** (79% if true, 43% if the group behaves like all imports); use the group's gap minus the all-goods gap (average 7.1, 10 of 11 positive), or value added as the yardstick.
- **Economist: TX.UVI has a 2020 break like TM.UVI's**; on export value over volume 2015–17 is −4.2 and 2023–25 −2.5.
- **Finance: the trade war is a missing rival** (2017–19 has the largest pre-2020 gap; aircraft stay in every figure); a chemicals unit-value index would bound the deflator problem (a rough bound: share fall near 34%).
- **Tutor: the denominator (composition) rival belongs in the list of rivals**; the lead title should lead with the deflator-free share.
- **Designer:** one heading style under Findings; family gaps on the parts chart; the shares table on phones; the test section's density.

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

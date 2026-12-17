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

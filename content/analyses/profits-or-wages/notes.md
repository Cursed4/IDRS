# Notes: profits-or-wages

**Question.** Did profits or wages drive euro-area inflation in 2022–23, and is 2026's rise in profits per unit of real GDP a repeat?

**Stage.** 3 (written, charted, five panel rounds; run 52, 19 December 2026). Not published. Rounds 1–5: 7.38, 7.50, 7.62, 7.56, **7.70** (v5; fact-checker found no figure on the page that disagrees with the data, but the economist scored 6.9, below the owner's 7.0 floor). Three rounds remain under the owner's eight-round rule. Details: `_review/profits-or-wages/scores.md`; snapshots v1–v5 with scripts and derived data in `_review/profits-or-wages/` (raw nama_10_a64 and nama_10_a64_e files only in v1/data, unchanged since).

## What changed my mind on the way
- First idea, from the quarterly GDP-deflator split: profits led in 2022–23 and again in 2026 Q3 (53% of the deflator's rise).
- The margin on sales (annual accounts by industry) fell to its series low in 2022: profits' share of value added rose because inputs took 2.87 points more of sales and labour's share fell 2.11.
- Base-year trap: 2021 profits were swollen by production subsidies (D39), so 2019 is the base.
- Energy's 2022 squeeze is mostly a swing in other taxes less subsidies on production (EA20 −7.40% → +0.45% of its output; Germany −21.79% → −1.72%).
- The answer to "did margins widen by 2022" depends on the measure: −0.38 to +0.78 across 18 (headline −0.28; market industries without energy, net, imputed self-employed pay +0.78). By 2023 17 of 18 were up; by 2025 −0.44 to +0.20.
- 2023's record yearly rise (+0.70, previous-year weights) is energy (+0.40/+0.41) and real estate (+0.27, half imputed rent): without D and L +0.03; market industries without energy +0.09.
- **Round 5's economist found the key null**: hold each industry's profit share of value added at last year's level. That benchmark alone reproduces the import-price pattern (2022 −0.59, 2023 +0.83). Against it (`table_constant_split.csv`): headline residuals 2021 +0.61, 2022 −0.05, 2023 −0.12, 2024 −0.29, 2025 −0.19 (sd 0.25 over 2000–2025; ≥ +0.30 only in 2021); **before production subsidies**: 2021 +0.60, **2022 +0.55**, 2023 −0.06, 2024 −0.34, 2025 −0.20. So on the pre-subsidy measure firms did take a larger share of value added than the constant split in 2021 AND 2022, and gave it back in 2024–25; on the headline measure only 2021 stands out.

## Next step (v6; rounds 6–8)
1. Rebuild the argument around two benchmarks that bracket behaviour: constant margin on sales (fixed markup over all costs) and constant split of value added (profits and the rest keep their shares). Report actual against both, year by year, on the headline and pre-subsidy measures. Decide which measure is right for the claim and argue it (subsidies on production are income to firms but not pricing; the pre-subsidy measure is the pricing measure).
2. Likely honest claim: in 2021–22 firms' pricing (pre-subsidy) took a larger share of value added than a constant split implies, by about 1.15 points of output over two years, while margins on sales did not widen; the gain was given back in 2024–25. Test it with the 2026 accounts against the constant-split benchmark (pre-subsidy residual), with stated error rates from the 2000–2025 residuals.
3. Year chart: plot the residual against the constant-split benchmark (both measures if possible), highlight 2021–22; drop the "never rose 0.15" rule; drop "prices follow costs with a lag" (lag coefficient +0.07, se 0.12; −0.23, se 0.15 without 2022–23).
4. Reproducibility from round 5: background "21.04 ÷ 45.14" gives 46.61 (write "about 46.6%"); lead title add "net production taxes 0.13"; deflator chart title "per unit of real GDP"; "from 2000" not "since 2000"; show the regression equation if a regression stays; SOURCES: DE/FR have no income items, NL income items end 2026 Q2, no version talk.
5. Design from rounds 3–5: markers on the lead and deflator lines (labour and profits are both solid); a reference line on the year chart (no shared support for bar reference lines yet: describe the threshold in the caption, or add the feature at a site-wide check); country table header "VA share"; label 2022 values in the lead chart or mark end labels as 2025.
6. Optional evidence the reviewers asked for: business-cycle control (real GDP growth in the regression: import effect −0.49 per 10%, se 0.14; growth +0.07 per point, se 0.03; tutor round 5); extra-euro-area import prices (Eurostat industrial import prices, non-euro area); a paragraph comparing with the ECB's and IMF's published unit-profit decompositions (needs those documents read, not recalled).

## Choices made without asking
- Profits = B1G − D1 − D29X39 (gross operating surplus and mixed income); margin on sales = profits ÷ output (P1), sections A–T summed.
- Base 2019; within-industry at the starting year's weights; totals summed unrounded and rounded once; industries chart rounded so its parts add to the totals.
- The 2026 test kept on the annual accounts by industry (expected during 2027; 2025 was on file by December 2026).

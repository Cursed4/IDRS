# Notes: food-prices-after-energy

**Question.** Why did shop prices for food stay high after energy and farm commodity prices fell from their 2022 peaks?

**Stage.** 4, published 2026-12-17.

## What changed my mind on the way
- First idea: it is a lag. Wrong: pass-through from the FAO index to US grocery prices is about 85% complete within a year.
- Second idea: commodities are so small a share that their fall was worth only 1%. Wrong by a factor of about three: a scaling error (see below). The corrected figure is about 3.7 log points for the 22% fall, 1.45% per 10%.
- What survived both rounds: commodities explain 16% to 30% of the rise in grocery prices since 2019 (95% range on the post-2020 estimate 12% to 47%), oil adds nothing beyond the FAO index, and the non-commodity part did not reverse.

## Review scores
- Round 1: economics tutor 6.5/10, finance professional 7/10. Fixes applied: wage link demoted from claim to hypothesis; factory-gate decomposition added; post-2020 estimates reported; ratio peak month and EU wording corrected; 2026 energy rebound stated early.
- Round 2: tutor 5/10, finance professional 8/10. The tutor found a real error: the long-run pass-through was reported as the plain sum of the lag-block coefficients, but each regressor is a sum over a 3- or 6-month block, so the long-run effect is the sum weighted by block length. Corrected in the script (with a step-simulation assert) and everywhere in the text; the decomposition, factory-gate sums and wage figures were unaffected because they run through the design matrix. Other round-2 fixes applied: disproof test rebuilt (grocery inflation minus wage growth with a ceiling on the FAO index, 2 of 238 historical windows) because the forecast-based one could not discriminate; range on the post-2020 share; meat sub-index conceded; the factory-gate pause of June 2022 to December 2023 described; reconciliation and unit tidy-ups.
- Published after two rounds of fixes, as the rule allows. The corrected figures match the tutor's own corrected table exactly (1.45, 2.69, 1.78, lag path, 2.99, 0.63, 2.88 against 1.20 with t 1.6). No third review was run on the final text.
- Both reviewers recomputed 20 to 30 quoted figures from the raw files each round; arithmetic matched every time apart from the scaling issue.

## Open issues (for a future improvement run)
1. DONE 2026-12-17 (run 7): direct download now works and all eight transcribed raw files were checked. Seven are identical to today's download; raw_PCU311311.csv is identical to its 1 December 2026 ALFRED vintage (the repeated 271.923 is real in that vintage) and BLS has since revised July to October 2026 (273.484, 271.947, 272.234, 272.373). Recorded in SOURCES.md. STILL TO DO in this piece's improvement run: write a fetch.py like the dollar piece's, re-download every series (current vintage, latest month), re-run analyse.py, check every hard-coded month name, replace the method paragraph that says direct download was not available, and add a revision-history line. Expect small changes in the factory-gate figures.
2. Model the FAO sub-indices separately (meat rose while cereals and oils fell); reviewer's rough estimate is that meat carries the largest pass-through.
3. A wage series for food manufacturing or food retail would be a better test of the hypothesis than all-private-sector pay. An EU wage or labour-cost series would let the wage comparison be repeated for Europe. EU HICP series on FRED now start in 2020 (2025 = 100); Eurostat directly would give the longer history.
4. Run the disproof test: check each quarter of 2027 the twelve-month rise in food at home against AHETPI and the FAO level (ceiling 139 for October 2027). November 2026 (outside the sample) was +0.6% in one month.
5. The piece is at the upper word limit (about 2,500 words). Any addition needs a cut.
6. Asymmetry since 2020 (2.88 up, 1.20 down, t 1.6) deserves a retest as more months arrive.
7. The text hard-codes a few month names that come from the data (October 2022 commodity-contribution peak, November 2009, winter 2022 to 2023 ratio peak, June 2008 to March 2009, February 2011 to January 2016, October 2022 to May 2025 for EU energy). If the data are refreshed, check them against values.json (comm_cum_max_month, usf_12m_min_month, ratio_peak_month, fao08_peak_month, fao09_trough_month, fao11_month, fao16_month, eu_energy_peak_month, eu_energy_trough_month).

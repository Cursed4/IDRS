---
title: Why did food prices stay high after energy prices fell?
topic: Inflation
standfirst: Because world commodity prices explain only a sixth to a third of the rise in shop prices, so even a large fall in them could undo little of it. A 10% move in world food commodity prices shifts US grocery prices by about 1.5%. The rest of the rise is not explained by world commodities, and it did not reverse; pay then caught up with prices.
summary: World food commodity prices explain {{v:share_min}}% to {{v:share_max}}% of the rise in US grocery prices since 2019 across six estimates, and oil nothing beyond that; the rest has not reversed, while pay has caught up.
description: Twenty years of monthly data show that a 10% move in world food commodity prices shifts US grocery prices by about 1.5%, and that commodities explain a sixth to a third of the rise in shop prices since 2019 on every estimate tried.
claim: Food prices stayed high because world commodity prices explain only a sixth to a third of their rise since 2019, so even a large commodity fall could undo little of it. The rest of the rise has not reversed.
evidence: A 10% rise in world food commodity prices adds **{{v:lr_10}}%** to US grocery prices within 18 months ({{v:lr_10_24m}}% within 24). Of the {{v:oos_actual_rise}}% rise from December 2019 to November 2026, world commodities explain **{{v:share_min}}% to {{v:share_max}}%** across six estimates.
objection: The FAO index weights foods by world trade, and calm years understate a shock this large: fitted since 2020, pass-through is {{v:lr_10_post}}%.
reply: Even at the top of the widest 95% range, {{v:sub_comm_hi_share_full}}%, commodities are under half the rise. And since 2022 pay has overtaken grocery prices.
disproof: US grocery prices rising more than 2 points faster than hourly wages in the year to October 2027 while the FAO food index stays below {{v:fao_cap}}. That happened in {{v:excess_over2_calm_n}} of {{v:excess_n}} twelve-month periods since 2007.
disproof_short: US grocery prices rising over 2 points faster than hourly wages in the year to October 2027 while the FAO food index stays below {{v:fao_cap}}.
questions: How much of the rise in grocery prices came from commodity prices? | Do grocery prices ever fall?
status: published
published: 2026-12-17
revised: 2026-12-18
run: 44
revised_note: data to November 2026; six estimates of the commodity share
---

## The short answer

Between March 2022 and December 2025 the price of Brent crude fell {{v:brent_peak_trough}}%, European natural gas {{v:gas_peak_trough}}% and the United Nations' index of world food commodity prices {{v:fao_peak_trough}}%. Over the same months consumer prices for food bought to eat at home rose {{v:usf_peak_trough}}% in the United States and {{v:eu_food_peak_trough}}% in the European Union.

The usual explanation is delay: shop prices will follow commodities down in the end. The data give it little support. In the thirteen and a half years to the end of 2019, changes in world food commodity prices reached American grocery prices mostly within a year, and diluted: a 10% move shifted grocery prices by {{v:lr_10}}% within 18 months. Oil added nothing measurable once food commodities were counted.

So commodities could only ever explain a minority of the rise in grocery prices since 2019: {{v:share_min}}% to {{v:share_max}}% on six different estimates. The rest is not explained by world commodity prices, and it did not come back down. By November 2026 grocery prices were {{v:usf_since2019}}% above December 2019. Hourly pay rose faster: {{v:oos_wage_rise}}% for production and non-supervisory workers and {{v:allwage_rise}}% for all private employees. Measured in hours of their work, groceries cost {{v:ratio_end_fall}}% and {{v:ratio_all_end_fall}}% less than before the pandemic.

## Background

Three explanations are in circulation for why food stayed dear. **Delay**: costs pass slowly through contracts and stocks, so the fall has yet to show. **Rockets and feathers**: sellers pass cost rises on quickly and cost falls slowly. **Margins**: retailers widened their mark-up in 2022 and kept it. A fourth is less dramatic: commodities are a small share of the shelf price, and the larger share follows the general level of costs, chiefly pay, which almost never falls in money terms.

## Data and method

All series are monthly, from January 2005 to November 2026.

- **World food commodities:** the FAO Food Price Index and its five parts (meat, dairy, cereals, vegetable oils, sugar), trade-weighted indices of international prices in US dollars.
- **Energy:** Brent crude oil and European natural gas, from the IMF's Primary Commodity Prices.
- **Shop prices:** the US consumer price index for food at home, seasonally adjusted (Bureau of Labor Statistics), called "grocery prices" below; and the EU harmonised indices of consumer prices for food and for energy (Eurostat), which as now published begin in January 2020.
- **Other costs:** US average hourly earnings of production and non-supervisory employees and of all private employees, and the producer price index for food manufacturing, which measures prices at the factory gate.

Changes are log changes times 100 ("log points"), close to percentages for small moves and additive over time; the {{v:oos_actual_rise}}% rise in grocery prices is {{v:dec_actual}} log points. Where figures are added or subtracted in the text, the sums use the rounded figures shown.

The main tool regresses the monthly change in grocery prices on the change in the FAO index over the previous 18 months, in five blocks of lags, with a constant for the average drift from everything else; the long-run effect is the sum of the block coefficients weighted by block length. It is fitted to July 2006 to December 2019 ({{v:n_fit}} months) and asked to predict January 2020 to November 2026. Variants add a block of lags to 24 months, fit other periods, or give each of the five parts of the index its own three six-month blocks. Standard errors are Newey-West with twelve lags. The estimates describe association, not cause.

Every series was downloaded on 18 December 2026 from the FAO data file, the IMF and Eurostat data services, and ALFRED, the archive of FRED, for the Bureau of Labor Statistics series (the vintages are dated in SOURCES.md). The October 2025 value of the US grocery index was never published; it is filled with the geometric mean of the months either side. The raw files and the scripts are on the [data page](../../data/).

## Findings

### Commodities reach the shelf diluted, mostly within a year

{{chart:passthrough}}

A 10% rise in the FAO index is followed by a rise of {{v:pt_6m}}% in grocery prices after six months, {{v:pt_12m}}% after twelve and {{v:pt_18m}}% after eighteen (95% range {{v:lr_10_lo}}% to {{v:lr_10_hi}}%), so {{v:pt_12m_share}}% of the 18-month effect is in place within a year. The cut-off matters a little: with lags to 24 months the total is {{v:lr_10_24m}}%, of which {{v:pt_12m_share_24m}}% arrives within a year. Factory-gate prices respond about twice as much, {{v:ppi_lr_10}}%.

The size is less settled than the timing. Fitted to the whole sample the figure is {{v:lr_10_full}}%; on January 2020 to November 2026 alone it is {{v:lr_10_post}}% (standard error {{v:lr_10_post_se}}), from {{v:n_test}} months dominated by one episode. Before 2020 falls passed through as much as rises ({{v:asym_up_pre}}% for a 10% rise, {{v:asym_dn_pre}}% for a 10% fall). Since 2020 the estimates are {{v:asym_up_post}}% and {{v:asym_dn_post}}% (t statistic for the difference {{v:asym_t_post}}): the way rockets and feathers predicts, but not statistically reliable.

Oil matters when it is the only variable ({{v:oil_alone_10}}% for a 10% rise), because oil and food commodities move together. Once the FAO index is included, the oil effect is {{v:oil_10}}% before 2020, {{v:oil_10_post}}% since and {{v:oil_10_full}}% over the whole sample, none of them distinguishable from zero. Oil reaches the shelf through the food commodities it helps to move; the data show no second route that bypasses them.

Grocery prices can fall: in the twelve months to November 2009, after the FAO index had dropped {{v:fao08_fall}}% in nine months, they fell {{v:usf_12m_min}}% ({{v:actual_12m_min_log}} log points; the regression gives {{v:pred_12m_min}}).

### On every estimate, a sixth to a third of the rise

{{chart:oos}}

| Rise in US grocery prices, December 2019 to November 2026 | Log points | Share |
|---|---:|---:|
| Drift at the 2006 to 2019 average rate ({{v:const_annual}}% a year) | {{v:dec_trend}} | {{v:dec_trend_share}}% |
| World food commodity prices | {{v:dec_comm}} | {{v:dec_comm_share}}% |
| Not explained by either | {{v:dec_gap}} | {{v:dec_gap_share}}% |
| Actual | {{v:dec_actual}} | 100% |

{{chart:shares}}

The commodity line is the robust part of this table. Fitted another way, it moves within a narrow band: {{v:dec_comm_24m_share}}% with 24 months of lags, {{v:dec_comm_full_share}}% fitted to the whole sample, {{v:dec_comm_post_share}}% fitted only since 2020 (95% range {{v:dec_comm_post_lo_share}}% to {{v:dec_comm_post_hi_share}}%), and {{v:sub_comm_share_pre}}% and {{v:sub_comm_share_full}}% when the five parts of the index are weighted separately (the second with a 95% range of {{v:sub_comm_lo_share_full}}% to {{v:sub_comm_hi_share_full}}%).

That commodities are a minority is close to built in: at about 1.5% per 10%, only a far larger rise in commodities than the FAO index's {{v:fao_since2019}}% could have explained most of the rise. Their share was larger while the rise was young ({{v:comm_share_to_2021}}% of it to December 2021, {{v:comm_share_to_2022}}% to December 2022) and has shrunk because the rest of the rise stayed.

The split between drift and "not explained" is the weakest part. Drift stands in for costs the model does not see, and it is not constant: fitted to 2012, the model predicts a rise of {{v:placebo_pred}} log points over 2013 to 2019 and the actual rise was {{v:placebo_actual}}, because drift slowed from {{v:placebo_const_annual}}% a year to {{v:late_const_annual}}%. At the slower rate drift accounts for {{v:dec_trend_late}} log points and the unexplained part is {{v:dec_gap_late}}.

### What the parts of the index add, and what they do not

The headline index weights foods by world trade, not by what American food makers buy, so the five parts were also given separate weights. Fitted before 2020, meat has the largest effect: a 10% rise in world meat prices goes with {{v:sub_meat_lr10_pre}}% on grocery prices (t statistic {{v:sub_meat_t_pre}}).

That result is fragile. Meat is not clearly significant in either half of the fitting period ({{v:sub_meat_lr10_a}}%, t {{v:sub_meat_t_a}}, for 2006 to 2012; {{v:sub_meat_lr10_b}}%, t {{v:sub_meat_t_b}}, for 2013 to 2019), and the five-part model predicts 2020 onwards no better than the single index (twelve-month errors of {{v:oos_rmse12_five}} against {{v:oos_rmse12_one}} log points, root mean square).

| Part | Pass-through (% per 10%) | t | Change (log pts) | Effect (log pts) |
|---|---:|---:|---:|---:|
| Meat | {{v:sub_meat_lr10_pre}} | {{v:sub_meat_t_pre}} | {{v:fao_meat_fall_log}} | {{v:sub_meat_falleff_pre}} |
| Vegetable oils | {{v:sub_oils_lr10_pre}} | {{v:sub_oils_t_pre}} | {{v:fao_oils_fall_log}} | {{v:sub_oils_falleff_pre}} |
| Cereals | {{v:sub_cereals_lr10_pre}} | {{v:sub_cereals_t_pre}} | {{v:fao_cereals_fall_log}} | {{v:sub_cereals_falleff_pre}} |
| Dairy | {{v:sub_dairy_lr10_pre}} | {{v:sub_dairy_t_pre}} | {{v:fao_dairy_fall_log}} | {{v:sub_dairy_falleff_pre}} |
| Sugar | {{v:sub_sugar_lr10_pre}} | {{v:sub_sugar_t_pre}} | {{v:fao_sugar_fall_log}} | {{v:sub_sugar_falleff_pre}} |
| All five | | | | {{v:sub_fall_effect_pre}} |
| Headline index | {{v:lr_10}} | | {{v:fao_fall_log_signed}} | {{v:fall_effect_signed}} |

^ March 2022 to December 2025; pass-through fitted to July 2006 to December 2019. Effect = pass-through ÷ 10 × change. Dairy's and sugar's negative pass-through is noise; without those two rows the total is {{v:sub_fall_effect_pre_nonoise}}. Fitted to the whole sample, the five parts give {{v:sub_fall_effect_full}} against {{v:fall_effect_full_signed}} for the headline index.

The table asks what the 2022 to 2025 fall was worth. Cereals and vegetable oils fell by more than a third, but world meat prices ended the window higher than they began it. Weighted part by part, the fall took {{v:sub_fall_effect_pre_abs}} log points off grocery prices (standard error {{v:sub_fall_effect_pre_se}}) against {{v:fall_effect}} on the headline index. The shelf probably saw less than the headline fall, but the difference is within the error. The FAO meat index also includes American export prices, so part of the meat result may be US meat prices appearing on both sides.

### Much of the surprise arose before the shop

Factory-gate food prices rose {{v:ppi_actual}} log points from December 2019 to November 2026. Their own pre-2020 relationship with the FAO index explains {{v:ppi_comm}} of that ({{v:ppi_comm_share}}%), drift {{v:ppi_trend}}, and {{v:ppi_gap}} is unexplained. They also moved first: by June 2021 they were up {{v:ppi_rise_2021_06}}% against {{v:usf_rise_2021_06}}% for grocery prices, and by June 2022 {{v:ppi_rise_2022_06}}% against {{v:usf_rise_2022_06}}%. The pre-2020 link from factory-gate to grocery prices predicts {{v:ppi_to_cpi_pred}} of the {{v:dec_actual}} log points, leaving {{v:ppi_to_cpi_gap}}. So much of what the commodity model misses was already in what food makers charged: either world prices understate their input costs (domestic farm prices, packaging, energy), or their other costs and margins rose. These data cannot say which.

Then the shop caught up. From June 2022 to December 2023 factory-gate prices slipped {{v:ppi_pause_abs}}% while grocery prices rose {{v:usf_pause}}%, closing a gap of {{v:ppi_usf_gap_2022_06}} index points. Over the whole period retail margins do not show up: factory-gate and grocery prices both rose {{v:usf_since2019}}%.

### What did not reverse, and the part played by wages

Hourly wages of production and non-supervisory workers rose {{v:wage_actual}} log points from December 2019 to November 2026. At their 2006 to 2019 pace of {{v:wage_trend_annual}} log points a year, over those {{v:wage_months}} months, they would have risen {{v:wage_excess}} points less. That is close to the {{v:dec_gap}} points the commodity model cannot explain, but the match should not be leaned on: with the slower drift the unexplained part is {{v:dec_gap_late}}.

The timing does not show wages driving the rise. In 2022 grocery prices rose {{v:usf_2022}}% and wages {{v:wage_2022}}%. Since December 2022 the order is reversed: grocery prices are up {{v:usf_2023on}}% and wages {{v:wage_2023on}}%.

{{chart:ratio}}

Groceries became {{v:ratio_peak_rise}}% dearer relative to these wages by the winter of 2022 to 2023 (the ratio is at {{v:ratio_peak}} from November to January) and have since become cheaper, to {{v:ratio_end_fall}}% below December 2019; against the pay of all private employees the fall is {{v:ratio_all_end_fall}}%. The ratio was drifting down before 2020 ({{v:ratio_trend_fit_annual}}% a year on a fitted trend), and whether it now sits above or below that path depends on how the path is drawn: from {{v:ratio_vs_fitted_line}}% against the fitted line itself to +{{v:ratio_above_trend_2010}}% against a 2010 to 2019 trend projected from December 2019.

Europe shows the same shape more sharply. EU consumer energy prices fell {{v:eu_energy_fall}}% from October 2022 to May 2025 while food prices rose {{v:eu_food_same}}%; by November 2026 energy was back above its 2022 high, and food was {{v:eu_food_since2020_1}}% above January 2020. EU food inflation peaked at {{v:eu_food_12m_max}}% a year, against {{v:usf_12m_peak}}% in the United States.

## The argument

The data show that world commodity prices, as the FAO index measures them, are a minority input to the grocery price level: {{v:share_min}}% to {{v:share_max}}% of the rise since 2019 on six estimates, with no separate effect of oil. They show that much of the remainder was already present at the factory gate. And they show that the remainder was not reversed, while grocery prices, having run ahead of wages in 2022, were overtaken by them afterwards.

> Hypothesis. The level of grocery prices is anchored to the level of domestic costs, of which pay is the largest. In 2021 and 2022 prices jumped ahead of those costs, starting at the factory gate, for reasons these data cannot separate: larger-than-usual pass-through, input costs the FAO index does not measure, or wider margins among food makers. What made the jump permanent was that wages then rose to meet it. Once pay had caught up, the higher price level was no longer out of line with costs, and nothing was left to pull it down.

The hypothesis is inferred from sizes and sequence, not tested by regression. Adding wage growth to the model before 2020, when it barely varied, gives a coefficient of {{v:wage_coef_pre}} with a standard error of {{v:wage_coef_pre_se}}, so the link rests on one episode. Wages catching up after a burst of inflation is also what sticky wages produce under any shock. A rival reading is that prices and wages both followed a third thing, the general inflation of 2021 to 2023, and that neither anchors the other. These data cannot separate the two. For the question in the title they give the same answer: the part of the price that is not commodities moved with the general level of prices and pay, which did not come back down.

## Objections and replies

**Calm years understate a large shock, and the FAO index understates input costs.** This is the strongest objection, and the data partly support it: pass-through is higher on post-2020 data, factory-gate prices rose early and by more than commodities explain, and falls may have passed through less than rises since 2020. Reply: take the widest range on the page, the five parts fitted to the whole sample. Commodities then account for at most {{v:sub_comm_hi_share_full}}% of the rise. Nor would a larger input-cost share explain persistence without help: it needs falls to pass through less than rises, which the recent data hint at and cannot establish.

**Shop prices simply track commodities in the long run: both are about a third above December 2019** (the FAO index {{v:fao_since2019}}%, grocery prices {{v:usf_since2019}}%). Reply: the match is a coincidence of the base date. From February 2011 to January 2016 the FAO index fell {{v:fao11_16_fall}}% and grocery prices rose {{v:usf11_16_rise}}%, in step with wages ({{v:wage11_16_rise}}%).

**Energy is rising again.** From December 2025 to November 2026 Brent rose {{v:brent_2026_rise}}%, the FAO index {{v:fao_2026_rise}}% and grocery prices {{v:usf_2026_rise}}%. If oil had a route to the shelf that bypasses food commodities, grocery prices should now outrun wages while the FAO index stays calm. In the year to November 2026 they rose {{v:usf_12m_end}}% and wages {{v:wage_12m_end}}%.

Since 2007 grocery prices have beaten wages by more than 2 points in {{v:excess_over2_n}} of {{v:excess_n}} twelve-month periods, all in three episodes (2007 to 2009, 2011 to 2012, 2022 to 2023), and in only {{v:excess_over2_calm_n}} of those, both at the end of a spike, had the FAO index risen less than 10% over the previous two years. The disproof test, unchanged since this page was first published, uses that pattern: the index was {{v:fao_oct25}} in October 2025, so the ceiling for October 2027 is {{v:fao_cap}}. Because the event is rare, a pass shows only that no new route has opened; a fail would be strong evidence against the page.

## Limits

- The estimates are for the United States. The EU comparison covers consumer prices only, from 2020.
- The FAO index and its parts are in dollars and weighted by world trade; separate weights for the parts do not measure what American food makers pay. Domestic farm prices are not modelled.
- The five-part model is noisy and fits no better out of sample; its meat result is a lead, not a finding.
- Margins are tested only at the retail stage, by comparing two price indices. Food makers' margins are not observed.
- The wage link rests on one episode, and the ratio's position against its old trend depends on how the trend is drawn.

## Sources

- Food and Agriculture Organization of the United Nations, [FAO Food Price Index](https://www.fao.org/worldfoodsituation/foodpricesindex/en/), monthly data file with the five sub-indices.
- International Monetary Fund, [Primary Commodity Prices](https://data.imf.org/), Brent crude (POILBRE) and EU natural gas (PNGASEU), monthly, US dollars.
- US Bureau of Labor Statistics, via ALFRED: consumer price index for food at home, [CUSR0000SAF11](https://fred.stlouisfed.org/series/CUSR0000SAF11); producer price index for food manufacturing, [PCU311311](https://fred.stlouisfed.org/series/PCU311311); average hourly earnings, [AHETPI](https://fred.stlouisfed.org/series/AHETPI) and [CES0500000003](https://fred.stlouisfed.org/series/CES0500000003).
- Eurostat, [harmonised indices of consumer prices](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table), food (CP011) and energy, European Union, 2025 = 100.
- Every file, with its link and the date it was downloaded, is listed in [SOURCES.md](../../data/food-prices-after-energy/SOURCES.md). The file names of the IMF and Eurostat series keep the FRED codes under which they were first read; SOURCES.md explains why.

## Revision history

- 17 December 2026: first published.
- 17 December 2026: corrections after a separate AI check recomputed about 110 figures from the raw files. Two figures changed in the last digit because they had been worked out from rounded index values the page did not print (grocery prices June 2022 to December 2023, 5.5% not 5.6%; the ratio against its old trend, 3.5% not 3.4%); the European chart's end label read 137 for food, not 138; the note on the data reported the check against direct downloads. Nothing in the argument changed.
- 18 December 2026: corrections after a second AI recomputation. The standfirst's statement that oil never fell back to where it started was withdrawn (Brent was below its December 2019 level in December 2025); Brent's 2026 rise was dated instead of stated in the present tense; two figures were printed to one more decimal so that the sums after them could be redone. Nothing in the argument changed.
- 18 December 2026: revised. All series downloaded again and extended to November 2026; Brent, gas and the EU indices now come directly from the IMF and Eurostat, and the factory-gate series takes in the publisher's revisions of July to October 2026. The commodity share is now shown on six estimates ({{v:share_min}}% to {{v:share_max}}%; the claim reads "a sixth to a third", was "a sixth to three-tenths"), including 24 months of lags and a model that weights the five parts of the FAO index separately; that model's meat result and its smaller estimate of the 2022 to 2025 fall are reported with their weaknesses. The ratio of grocery prices to wages is also shown against the pay of all private employees, and its position against the old trend is given as a range instead of one figure. The European chart was replaced by the chart of estimates, with its figures kept in the text. The twelve-month comparisons now start from November 2025, a published month, instead of the filled October value. The disproof test is unchanged.

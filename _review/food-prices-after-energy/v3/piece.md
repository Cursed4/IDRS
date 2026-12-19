---
title: Why did food prices stay high after energy prices fell?
topic: Inflation
standfirst: Because commodity prices explain only about a sixth to a third of the rise in shop prices, so even a large fall in them could undo little of it. A 10% move in world food commodity prices shifts US grocery prices by about 1.5%. The rest of the rise is not explained by world or American farm prices, and it did not reverse.
summary: World and US farm commodity prices explain {{v:share_min}}% to {{v:share_max}}% of the rise in US grocery prices since 2019 across {{v:n_estimates}} estimates, and oil nothing beyond them; the rest has not reversed, while pay has caught up.
description: Twenty years of monthly data show that a 10% move in world food commodity prices shifts US grocery prices by about 1.5%, and that world and US farm prices explain about a sixth to a third of the rise in shop prices since 2019 on every estimate tried.
claim: Food prices stayed high because commodity prices, world or American, explain only about a sixth to a third of their rise since 2019. The rest of the rise has not reversed.
evidence: A 10% rise in world food commodity prices adds **{{v:lr_10}}%** to US grocery prices within 18 months. Of the {{v:oos_actual_rise}}% rise from December 2019 to November 2026, commodity prices explain **{{v:share_min}}% to {{v:share_max}}%** across {{v:n_estimates}} estimates.
objection: Calm years may understate a shock this large: fitted since 2020 alone, pass-through is {{v:lr_10_post}}%. And world prices may miss American farm costs.
reply: Fitted since 2020, on US farm prices or with lags to four years, the share is still {{v:share_max}}% or less; the highest upper 95% limit is about half ({{v:lag48_share_hi_full}}%).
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

The usual explanation is delay: shop prices will follow commodities down in the end. The data give it little support. Before 2020, changes in world food commodity prices reached American grocery prices mostly within a year, and diluted: a 10% move shifted grocery prices by {{v:lr_10}}% within 18 months. Oil added nothing measurable once food commodities were counted.

So the 2022 to 2025 fall in world food prices was worth only about {{v:fall_effect}} log points (roughly 3½%) off grocery prices. Over the window itself the model's commodity contribution was {{v:win_comm}}, because lagged rises from 2021 and early 2022 offset the fall; grocery prices rose {{v:win_actual}} log points, of which drift accounts for {{v:win_drift}} and {{v:win_gap}} is unexplained.

Since 2019 as a whole, commodities explain only a minority of the rise: {{v:share_min}}% to {{v:share_max}}% on {{v:n_estimates}} estimates, using world prices or American farm prices. The rest did not come back down. By November 2026 grocery prices were {{v:usf_since2019}}% above December 2019, while hourly pay rose {{v:oos_wage_rise}}% for production and non-supervisory workers and {{v:allwage_rise}}% for all private employees. In hours of their work, groceries cost {{v:ratio_end_fall}}% and {{v:ratio_all_end_fall}}% less than before the pandemic.

## Background

Three explanations are common. **Delay**: costs pass slowly through contracts and stocks. **Rockets and feathers**: sellers pass cost rises on quickly and falls slowly. **Margins**: retailers widened their mark-up in 2022 and kept it. A fourth is plainer: commodities are a small share of the shelf price, and the rest follows the general level of costs, chiefly pay, which almost never falls in money terms.

## Data and method

Series are monthly, January 2005 to November 2026 (from March 2006 for all-employee pay and January 2020 for the EU).

- **Commodities:** the FAO Food Price Index and its five parts (meat, dairy, cereals, vegetable oils, sugar), world trade prices in US dollars; and the US producer price index for farm products.
- **Energy:** Brent crude and European natural gas (IMF Primary Commodity Prices).
- **Shop prices:** the US consumer price index for food at home, seasonally adjusted ("grocery prices" below); EU harmonised consumer prices for food and energy, which begin in January 2020.
- **Other costs:** US average hourly earnings of production and non-supervisory employees and of all private employees; the producer price index for food manufacturing ("factory-gate prices").

Changes are log changes times 100 ("log points"), close to percentages for small moves and additive; the {{v:oos_actual_rise}}% rise in grocery prices is {{v:dec_actual}} log points, and a "10% rise" in the regressions is 10 log points. Sums in the text use the rounded figures shown.

The main model regresses the monthly change in grocery prices on the change in the FAO index over the previous 18 months, in five blocks of lags, with a constant for drift from everything else. It is fitted to July 2006 to December 2019 ({{v:n_fit}} months) and asked to predict January 2020 to November 2026. Variants use lags to 48 months, other periods, the five parts of the index weighted separately, or US farm prices. Standard errors are Newey-West with twelve lags. The estimates describe association, not cause.

Every series was downloaded on 18 December 2026 from the FAO, IMF and Eurostat, and from ALFRED, FRED's archive, for the Bureau of Labor Statistics series. The unpublished October 2025 value of the US grocery index is filled with the geometric mean of the months either side. Files and scripts are on the [data page](../../data/).

## Findings

### Commodities reach the shelf diluted, mostly within a year

{{chart:passthrough}}

A 10% rise in the FAO index is followed by a rise of {{v:pt_6m}}% in grocery prices after six months, {{v:pt_12m}}% after twelve and {{v:pt_18m}}% after eighteen (95% range {{v:lr_10_lo}}% to {{v:lr_10_hi}}%), so {{v:pt_12m_share}}% of the 18-month effect is in place within a year. With lags to 24 months the total is {{v:lr_10_24m}}%, {{v:pt_12m_share_24m}}% of it within a year. Factory-gate prices respond about twice as much, {{v:ppi_lr_10}}%.

The size is less settled than the timing: {{v:lr_10_full}}% fitted to the whole sample and {{v:lr_10_post}}% (standard error {{v:lr_10_post_se}}) on the {{v:n_test}} months since 2020 alone. Since 2020 rises seem to pass through more than falls ({{v:asym_up_post}}% against {{v:asym_dn_post}}%, t statistic for the difference {{v:asym_t_post}}), as rockets and feathers predicts, but not reliably; before 2020 they did not ({{v:asym_up_pre}}% against {{v:asym_dn_pre}}%).

Oil alone shows an effect ({{v:oil_alone_10}}% for a 10% rise), because oil and food commodities move together. Once the FAO index is included, oil shows no separate association with grocery prices: {{v:oil_10}}% before 2020 (standard error {{v:oil_10_se}}), {{v:oil_10_post}}% since ({{v:oil_10_se_post}}) and {{v:oil_10_full}}% over the whole sample ({{v:oil_10_se_full}}).

### On every estimate, about a sixth to a third of the rise

{{chart:oos}}

| Rise in US grocery prices, December 2019 to November 2026 | Log points | Share |
|---|---:|---:|
| Drift at the 2006 to 2019 average rate ({{v:const_annual}}% a year) | {{v:dec_trend}} | {{v:dec_trend_share}}% |
| World food commodity prices | {{v:dec_comm}} | {{v:dec_comm_share}}% |
| Not explained by either | {{v:dec_gap}} | {{v:dec_gap_share}}% |
| **Actual** | **{{v:dec_actual}}** | **100%** |

The commodity line is the robust part of the table above; about {{v:dec_comm_from_pre2020_moves}} of its {{v:dec_comm}} log points come from FAO moves before December 2019 that were still passing through. The drift line is the weakest: fitted to 2012, the model overpredicts 2013 to 2019 ({{v:placebo_pred}} log points against {{v:placebo_actual}}) because drift slowed from {{v:placebo_const_annual}}% a year to {{v:late_const_annual}}%. At the slower rate drift accounts for {{v:dec_trend_late}} log points and the unexplained part is {{v:dec_gap_late}}.

{{chart:shares}}

Fitted other ways, the commodity share varies within a wide band whose top is about a third: {{v:dec_comm_24m_share}}%, {{v:lag36_share_pre}}% and {{v:lag48_share_pre}}% with lags to 24, 36 and 48 months before 2020; {{v:dec_comm_full_share}}%, {{v:lag36_share_full}}% and {{v:lag48_share_full}}% with 18, 36 and 48 months over the whole sample; {{v:dec_comm_post_share}}% fitted since 2020 (95% range {{v:dec_comm_post_lo_share}}% to {{v:dec_comm_post_hi_share}}%). That it is a minority is close to built in: at about 1.5% per 10%, only a far larger rise in commodities than the FAO index's {{v:fao_since2019}}% could have explained most of the rise. The share was larger while the rise was young ({{v:comm_share_to_2021}}% to December 2021, {{v:comm_share_to_2022}}% to December 2022) and shrank because the rest stayed.

American farm prices are the obvious rival measure: they rose {{v:farm_since2019}}% from December 2019 and include beef cattle, eggs and produce that world trade prices miss. In place of the FAO index they explain {{v:farm_share_pre}}% of the rise fitted before 2020 and {{v:farm_share_full}}% fitted to the whole sample (95% range {{v:farm_share_lo_full}}% to {{v:farm_share_hi_full}}%); beside it, {{v:both_share_pre}}% and {{v:both_share_full}}%. They lift the share to the top of the range, not past it.

Weighting the FAO index's five parts separately gives {{v:sub_comm_share_pre}}% and {{v:sub_comm_share_full}}% (95% range to {{v:sub_comm_hi_share_full}}%). Meat has the largest effect ({{v:sub_meat_lr10_pre}}% per 10%, t {{v:sub_meat_t_pre}}, before 2020), and meat ended 2025 higher than in March 2022, so this model values the 2022 to 2025 fall at {{v:sub_fall_effect_pre_abs}} log points rather than {{v:fall_effect}} (standard error {{v:sub_fall_effect_pre_se}}). The result is fragile: meat is not clearly significant in either half of the fitting period (t {{v:sub_meat_t_a}} and {{v:sub_meat_t_b}}), the model predicts 2020 onwards worse than the single index (twelve-month errors {{v:oos_rmse12_five}} against {{v:oos_rmse12_one}} log points), and the FAO meat index includes American export prices.

### Much of the surprise arose before the shop

Factory-gate food prices rose {{v:ppi_actual}} log points from December 2019 to November 2026; their pre-2020 link with the FAO index explains {{v:ppi_comm}} ({{v:ppi_comm_share}}%), drift {{v:ppi_trend}}, and {{v:ppi_gap}} is unexplained. They moved first: by June 2021 they were up {{v:ppi_rise_2021_06}}% against {{v:usf_rise_2021_06}}% for grocery prices, by June 2022 {{v:ppi_rise_2022_06}}% against {{v:usf_rise_2022_06}}%. The pre-2020 link from factory-gate to grocery prices predicts {{v:ppi_to_cpi_pred}} of the {{v:dec_actual}} log points. So much of what commodities miss was already in what food makers charged, from input costs the commodity indices do not cover (packaging, energy, labour) or from wider margins; these data cannot say which.

Then the shop caught up. From June 2022 to December 2023 factory-gate prices slipped {{v:ppi_pause_abs}}% while grocery prices rose {{v:usf_pause}}%, turning a gap of {{v:ppi_usf_gap_2022_06}} index points into {{v:ppi_usf_gap_2023_12}}. Over the whole period retail margins do not show up: factory-gate and grocery prices both rose {{v:usf_since2019}}%.

### What did not reverse, and the part played by wages

Hourly wages of production and non-supervisory workers rose {{v:wage_actual}} log points from December 2019 to November 2026, {{v:wage_excess}} more than their 2006 to 2019 pace of {{v:wage_trend_annual}} a year would have given over those {{v:wage_months}} months. That is close to the {{v:dec_gap}} points the model cannot explain, but the match should not be leaned on ({{v:dec_gap_late}} with the slower drift). The timing does not show wages driving prices: in 2022 grocery prices rose {{v:usf_2022}}% and wages {{v:wage_2022}}%; since December 2022 grocery prices are up {{v:usf_2023on}}% and wages {{v:wage_2023on}}%.

{{chart:ratio}}

Relative to these wages, groceries were {{v:ratio_peak_rise}}% dearer than in December 2019 by the winter of 2022 to 2023 (the ratio is at {{v:ratio_peak}} from November to January, a level last reached in February 2018) and are now {{v:ratio_end_fall}}% cheaper; against the pay of all private employees, {{v:ratio_all_end_fall}}% cheaper. Whether the ratio sits above or below its pre-2020 downward path ({{v:ratio_trend_fit_annual}}% a year, fitted) depends on how the path is drawn: from {{v:ratio_vs_fitted_line}}% to +{{v:ratio_above_trend_2010}}%.

Europe shows the same shape more sharply: EU energy prices fell {{v:eu_energy_fall}}% from October 2022 to May 2025 while food rose {{v:eu_food_same}}%, and EU food inflation peaked at {{v:eu_food_12m_max}}% a year against {{v:usf_12m_peak}}% in the United States.

## The argument

The data show that commodity prices, world or American, are a minority input to the grocery price level: {{v:share_min}}% to {{v:share_max}}% of the rise since 2019, with no separate effect of oil. Much of the remainder was already present at the factory gate, and it was not reversed, while grocery prices, having run ahead of wages in 2022, were overtaken by them afterwards.

> **Hypothesis.** The level of grocery prices is anchored to the level of domestic costs, of which pay is the largest. In 2021 and 2022 prices jumped ahead of those costs, starting at the factory gate, for reasons these data cannot separate: larger pass-through, costs the commodity indices miss, or wider margins among food makers. Wages then rose to meet the jump, and once pay had caught up nothing was left to pull prices down.

The one direct test does not support the anchor. If prices were anchored to pay, a gap between the grocery-to-wage ratio and its old trend should pull grocery inflation back the next month; added to the model, the gap has a coefficient of {{v:ecm_coef_pre}} before 2020 (t {{v:ecm_t_pre}}, the wrong sign) and {{v:ecm_coef_full}} over the whole sample (t {{v:ecm_t_full}}). Wages catching up after an inflation burst is also what sticky wages produce under any shock, and a rival reading, that prices and wages both followed the general inflation of 2021 to 2023, fits as well. So the hypothesis is weak. For the title's question both readings give the same answer: the part of the price that is not commodities moved with the general level of prices and pay, which did not come back down.

## Objections and replies

**Calm years understate a large shock, and world prices miss American input costs.** This is the strongest objection, and the data partly support it: pass-through is higher since 2020 and with long lags over the whole sample, factory-gate prices rose by more than commodities explain, and falls may now pass through less than rises. Reply: no estimate on the page, including US farm prices, puts the share above {{v:share_max}}%, and the highest upper 95% limit is {{v:lag48_share_hi_full}}%. Commodities could at most be about half the story, and a larger share would still need falls to pass through less than rises to explain why prices stayed.

**Shop prices simply track commodities: both are about a third above December 2019** (the FAO index {{v:fao_since2019}}%, grocery prices {{v:usf_since2019}}%). Reply: a coincidence of the base date. From February 2011 to January 2016 the FAO index fell {{v:fao11_16_fall}}% while grocery prices rose {{v:usf11_16_rise}}%, in step with wages ({{v:wage11_16_rise}}%).

**Energy is rising again.** From December 2025 to November 2026 Brent rose {{v:brent_2026_rise}}% and European gas {{v:gas_2026_rise}}%, so the title's premise no longer holds; the FAO index rose {{v:fao_2026_rise}}% and grocery prices {{v:usf_2026_rise}}%. With the FAO index held at its November level, the model expects grocery prices to rise about {{v:forecast_12m}} log points over the next twelve months (typical error {{v:resid_12m_sd}}). If energy had a route to the shelf that bypasses food commodities, grocery prices should now outrun wages while the FAO index stays calm; in the year to November 2026 they rose {{v:usf_12m_end}}% and wages {{v:wage_12m_end}}%.

The disproof test, unchanged since first publication, watches for that. Grocery prices beat wages by more than 2 points in {{v:excess_over2_n}} of {{v:excess_n}} overlapping twelve-month periods since 2007, all in three episodes (2007 to 2009, 2011 to 2012, 2022 to 2023), and only {{v:excess_over2_calm_n}}, both at the end of a spike, came with the FAO index up less than 10% over two years. The ceiling for October 2027 is {{v:fao_cap}}, 10% above October 2025's {{v:fao_oct25}}. A pass shows only that no new route has opened; a fail would need checking against shocks confined to the United States (the cattle cycle, bird flu, tariffs) before it counted against the claim.

## Limits

- The estimates are for the United States; the EU comparison covers consumer prices only, from 2020.
- World commodity prices are in dollars and weighted by world trade; US farm prices enter as one aggregate. Food makers' packaging, transport, energy and labour costs are not modelled, and their margins are not observed.
- The five-part model is noisy and predicts worse out of sample; its meat result is a lead, not a finding.
- The wage link rests on one episode and fails the direct test; the ratio's position against its old trend depends on how the trend is drawn.

## Sources

- Food and Agriculture Organization of the United Nations, [FAO Food Price Index](https://www.fao.org/worldfoodsituation/foodpricesindex/en/), monthly data file with the five sub-indices.
- International Monetary Fund, [Primary Commodity Prices](https://data.imf.org/), Brent crude (POILBRE) and EU natural gas (PNGASEU), monthly, US dollars.
- US Bureau of Labor Statistics, via ALFRED: consumer price index for food at home, [CUSR0000SAF11](https://fred.stlouisfed.org/series/CUSR0000SAF11); producer price index for food manufacturing, [PCU311311](https://fred.stlouisfed.org/series/PCU311311); average hourly earnings, [AHETPI](https://fred.stlouisfed.org/series/AHETPI) and [CES0500000003](https://fred.stlouisfed.org/series/CES0500000003); producer price index for farm products, [WPU01](https://fred.stlouisfed.org/series/WPU01).
- Eurostat, [harmonised indices of consumer prices](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table), food (CP011) and energy, European Union, 2025 = 100.
- Every file, with its link and the date it was downloaded, is listed in [SOURCES.md](../../data/food-prices-after-energy/SOURCES.md). The file names of the IMF and Eurostat series keep the FRED codes under which they were first read; SOURCES.md explains why.

## Revision history

- 17 December 2026: first published.
- 17 December 2026: corrections after a separate AI check recomputed about 110 figures from the raw files. Two figures changed in the last digit because they had been worked out from rounded index values the page did not print (grocery prices June 2022 to December 2023, 5.5% not 5.6%; the ratio against its old trend, 3.5% not 3.4%); the European chart's end label read 137 for food, not 138; the note on the data reported the check against direct downloads. Nothing in the argument changed.
- 18 December 2026: corrections after a second AI recomputation. The standfirst's statement that oil never fell back to where it started was withdrawn (Brent was below its December 2019 level in December 2025); Brent's 2026 rise was dated instead of stated in the present tense; two figures were printed to one more decimal so that the sums after them could be redone. Nothing in the argument changed.
- 18 December 2026: revised. All series downloaded again and extended to November 2026; Brent, gas and the EU indices now come directly from the IMF and Eurostat, and the factory-gate series takes in the publisher's revisions of July to October 2026. The commodity share is now shown on {{v:n_estimates}} estimates ({{v:share_min}}% to {{v:share_max}}%; the claim reads "about a sixth to a third", was "a sixth to three-tenths"), including lags to 24, 36 and 48 months, US farm prices as a second commodity measure, and a model that weights the five parts of the FAO index separately; that model's meat result and its smaller estimate of the 2022 to 2025 fall are reported with their weaknesses. The wage hypothesis is now tested directly (an error-correction term) and found weak. The ratio of grocery prices to wages is also shown against the pay of all private employees, and its position against the old trend is given as a range instead of one figure. The European chart was replaced by the chart of estimates, with its figures kept in the text; the table of the five parts was replaced by a paragraph. The twelve-month comparisons now start from November 2025, a published month, instead of the filled October value. The disproof test is unchanged.

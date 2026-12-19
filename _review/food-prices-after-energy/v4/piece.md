---
title: Why did food prices stay high after energy prices fell?
topic: Inflation
standfirst: Only about a seventh of a move in world food commodity prices shows up in US grocery prices, so their 22% fall from 2022 was worth about 3½% off the shelf. Most of the rise since 2019 came from further down the chain. Against pay it has since gone; against other prices about half of it remains.
summary: Models fitted before 2020 attribute {{v:grid_pre_min}}% to {{v:grid_pre_max}}% of the rise in US grocery prices since 2019 to world or US farm commodity prices; against other consumer prices groceries are still {{v:core_ratio_end}}% dearer than in 2019, while pay has caught up.
description: Twenty years of monthly data show that a 10% move in world food commodity prices is followed by about 1.5% on US grocery prices, and that commodities explain a sixth to just over a third of the rise in shop prices since 2019 on every model fitted before 2020.
claim: Food prices stayed high because commodity prices, world or American, explain only a sixth to just over a third of their rise since 2019, and the rest has not reversed against other prices.
evidence: A 10% rise in world food commodity prices is followed by **{{v:lr_10}}%** on US grocery prices. Of their {{v:dec_actual}} log-point ({{v:oos_actual_rise}}%) rise since December 2019, the {{v:grid_per_n}} models fitted before 2020 attribute **{{v:grid_pre_min}}% to {{v:grid_pre_max}}%** to commodities. Against core prices groceries are still **{{v:core_ratio_end}}%** dearer.
objection: Models fitted to the years of the shock give commodities more: up to {{v:grid_whole_max}}% fitted to 2006 to 2026, and {{v:grid_post_max}}% fitted to 2020 to 2026 alone.
reply: Those fits learn from the rise they explain, and the 2020 to 2026 ones leave nothing unexplained by construction. Over 2006 to 2026 commodities stay under half.
disproof: US grocery prices rising more than 2 points faster than hourly wages in the year to October 2027 while the FAO food index is below {{v:fao_cap}} that month. That happened in {{v:excess_over2_calm_n}} of {{v:excess_n}} twelve-month periods since 2007.
disproof_short: US grocery prices rising over 2 points faster than hourly wages in the year to October 2027 while the FAO food index is below {{v:fao_cap}}.
questions: How much of the rise in grocery prices came from commodity prices? | Do grocery prices ever fall?
status: published
published: 2026-12-17
revised: 2026-12-18
run: 44
revised_note: data to November 2026; 36 models of the commodity share; core prices
---

## The short answer

Between March 2022 and December 2025 Brent crude fell {{v:brent_peak_trough}}%, European natural gas {{v:gas_peak_trough}}% and the United Nations' index of world food commodity prices {{v:fao_peak_trough}}%. Over the same months consumer prices for food bought to eat at home rose {{v:usf_peak_trough}}% in the United States and {{v:eu_food_peak_trough}}% in the European Union.

The usual explanation is delay: shop prices will follow commodities down in the end. The data give it little support. Before 2020, moves in world food commodity prices were followed by moves in American grocery prices mostly within a year, and only about a seventh as large. On that basis the 2022 to 2025 fall in world food prices was worth roughly 3½% off grocery prices, and in those years it was offset by earlier rises still coming through. Oil added nothing once food commodities were counted.

So commodities explain only a minority of the rise in grocery prices since 2019: a sixth to just over a third on every model fitted before 2020, using world prices or American farm prices. The rest arose further down the chain, much of it at the factory gate. It has not come back down. By November 2026 grocery prices were {{v:usf_since2019}}% above December 2019, against {{v:core_since2019}}% for other consumer prices and {{v:oos_wage_rise}}% for the pay of production and non-supervisory workers ({{v:allwage_rise}}% for all private employees). Against pay the jump of 2022 has gone; against other prices about half of it remains.

## Background

Three explanations are common. **Delay**: costs pass slowly through contracts and stocks. **Rockets and feathers**: sellers pass cost rises on quickly and falls slowly. **Margins**: retailers widened their mark-up in 2022 and kept it. A fourth is plainer: commodities are a small share of the shelf price, and the rest follows other costs.

## Data and method

Series are monthly, January 2005 to November 2026 (from March 2006 for all-employee pay and January 2020 for the EU).

- **Commodities:** the FAO Food Price Index and its five parts (meat, dairy, cereals, vegetable oils, sugar), world trade prices in US dollars; and the US producer price index for farm products.
- **Energy:** Brent crude and European natural gas (IMF Primary Commodity Prices).
- **Shop prices:** the US consumer price index for food at home ("grocery prices") and for all items less food and energy ("core prices"), both seasonally adjusted; EU harmonised consumer prices for food and energy.
- **Other costs:** US average hourly earnings of production and non-supervisory employees and of all private employees; the producer price index for food manufacturing ("factory-gate prices", not seasonally adjusted).

Changes are log changes times 100 ("log points"), close to percentages for small moves and additive; the {{v:oos_actual_rise}}% rise in grocery prices is {{v:dec_actual}} log points, a "10% rise" in the regressions is 10 log points, and rates "a year" are in log points. Sums in the text use the rounded figures shown.

The main model regresses the monthly change in grocery prices on the change in the FAO index over the previous 18 months, in five blocks of lags, with a constant for drift from everything else. It is fitted to July 2006 to December 2019 ({{v:n_fit}} months) and asked to predict January 2020 to November 2026. The same model is also run with US farm prices or both measures, with lags to 18, 24, 36 or 48 months, and fitted to three periods: {{v:grid_n}} models in all. Standard errors are Newey-West with twelve lags. The estimates describe association, not cause.

Every series was downloaded on 18 December 2026 from the FAO, IMF and Eurostat, and from ALFRED, FRED's archive, for the Bureau of Labor Statistics series. The unpublished October 2025 values of the US consumer price indices are filled with the geometric mean of the months either side. Files and scripts are on the [data page](../../data/).

## Findings

### About a seventh of a commodity move, mostly within a year

{{chart:passthrough}}

A 10% rise in the FAO index is followed by a rise of {{v:pt_6m}}% in grocery prices after six months, {{v:pt_12m}}% after twelve and {{v:pt_18m}}% after eighteen (95% range {{v:lr_10_lo}}% to {{v:lr_10_hi}}%), so {{v:pt_12m_share}}% of the 18-month effect comes within a year. With lags to 24 months the total is {{v:lr_10_24m}}%, {{v:pt_12m_share_24m}}% of it within a year. Factory-gate prices respond about twice as much, {{v:ppi_lr_10}}%.

The size is less settled than the timing: {{v:lr_10_full}}% fitted to the whole sample and {{v:lr_10_post}}% (standard error {{v:lr_10_post_se}}) on the {{v:n_test}} months since 2020 alone. Since 2020 rises seem to pass through more than falls ({{v:asym_up_post}}% against {{v:asym_dn_post}}%, t statistic for the difference {{v:asym_t_post}}), as rockets and feathers predicts, but not reliably; before 2020 they did not ({{v:asym_up_pre}}% against {{v:asym_dn_pre}}%).

Oil alone shows an effect ({{v:oil_alone_10}}% for a 10% rise), because oil and food commodities move together. Once the FAO index is included, oil shows no separate association with grocery prices: {{v:oil_10}}% before 2020 (standard error {{v:oil_10_se}}), {{v:oil_10_post}}% since ({{v:oil_10_se_post}}) and {{v:oil_10_full}}% over the whole sample ({{v:oil_10_se_full}}).

### Commodities explain a minority on every model fitted before 2020

{{chart:shares}}

The chart summarises {{v:grid_n}} models: three commodity measures (the FAO index, US farm prices, both together), four lag lengths (18 to 48 months) and three fitting periods. Fitted before 2020 and asked to predict, the models attribute {{v:grid_pre_min}}% to {{v:grid_pre_max}}% of the rise to commodities, with upper 95% limits up to {{v:grid_pre_hi}}%. The main model gives the lowest figure; US farm prices, which rose {{v:farm_since2019}}% against {{v:fao_since2019}}% for the FAO index and include cattle, eggs and produce that world prices miss, give all the higher ones, alone or beside the FAO index.

Fitted to 2006 to 2026 the range is {{v:grid_whole_min}}% to {{v:grid_whole_max}}%; fitted to 2020 to 2026 alone, {{v:grid_post_min}}% to {{v:grid_post_max}}%. Those last fits have only {{v:n_test}} months, learn from the rise they explain, and with their own drift term leave nothing unexplained by construction. Every cell, with its upper limit, is in the grid file on the data page.

That commodities are a minority is close to arithmetic: at about 1.5% per 10%, only a far larger rise than the FAO index's {{v:fao_since2019}}% could have explained most of the rise. Weighting the index's five parts separately gives {{v:sub_comm_share_pre}}% and {{v:sub_comm_share_full}}%; meat carries the largest effect, but it is not clearly significant in either half of the fitting period (t {{v:sub_meat_t_a}} and {{v:sub_meat_t_b}}) and that model predicts 2020 onwards worse than the single index.

### What the main model cannot explain

{{chart:oos}}

| Rise in US grocery prices, December 2019 to November 2026 | Log points | Share |
|---|---:|---:|
| Drift at the 2006 to 2019 average rate ({{v:const_annual}} log points a year) | {{v:dec_trend}} | {{v:dec_trend_share}}% |
| World food commodity prices | {{v:dec_comm}} | {{v:dec_comm_share}}% |
| Not explained by either | {{v:dec_gap}} | {{v:dec_gap_share}}% |
| **Actual** | **{{v:dec_actual}}** | **100%** |

About {{v:dec_comm_from_pre2020_moves}} of the {{v:dec_comm}} commodity log points come from FAO moves before December 2019 that were still passing through. Over the window in the title, April 2022 to December 2025, the commodity contribution was {{v:win_comm}}: grocery prices rose {{v:win_actual}} log points, drift accounts for {{v:win_drift}} and {{v:win_gap}} is unexplained.

The size of the unexplained part rests on the drift assumption. Fitted to 2012, the model overpredicts 2013 to 2019 ({{v:placebo_pred}} log points against {{v:placebo_actual}}) because drift slowed from {{v:placebo_const_annual}} to {{v:late_const_annual}} log points a year; at the slower rate the unexplained part is {{v:dec_gap_late}} log points. A model fitted since 2020 has a drift of {{v:const_annual_post}} a year and leaves nothing unexplained.

### Much of the surprise arose before the shop

Factory-gate food prices rose {{v:ppi_actual}} log points from December 2019 to November 2026; their pre-2020 link with the FAO index explains {{v:ppi_comm}} ({{v:ppi_comm_share}}%), drift {{v:ppi_trend}}, and {{v:ppi_gap}} is unexplained. They moved first: by June 2021 they were up {{v:ppi_rise_2021_06}}% against {{v:usf_rise_2021_06}}% for grocery prices, by June 2022 {{v:ppi_rise_2022_06}}% against {{v:usf_rise_2022_06}}%. The pre-2020 link from factory-gate to grocery prices predicts {{v:ppi_to_cpi_pred}} of the {{v:dec_actual}} log points. So much of what commodities miss was already in what food makers charged, from costs the commodity indices do not cover (packaging, energy, labour) or from wider margins; these data cannot say which.

Then the shop caught up. From June 2022 to December 2023 factory-gate prices slipped {{v:ppi_pause_abs}}% while grocery prices rose {{v:usf_pause}}%, turning a gap of {{v:ppi_usf_gap_2022_06}} index points into {{v:ppi_usf_gap_2023_12}}. Over the whole period retail margins do not show up: factory-gate and grocery prices both rose {{v:usf_since2019}}% (33.72% and 33.65% unrounded).

### Against pay the jump has gone; against other prices half remains

{{chart:ratio}}

Relative to the pay of production and non-supervisory workers, groceries were {{v:ratio_peak_rise}}% dearer than in December 2019 by the winter of 2022 to 2023 (the ratio is at {{v:ratio_peak}} from November to January, a level last reached in February 2018) and are now {{v:ratio_end_fall}}% cheaper; against the pay of all private employees, {{v:ratio_all_end_fall}}% cheaper. Relative to core prices, groceries were {{v:core_ratio_peak}}% dearer by December 2022 and are still {{v:core_ratio_end}}% dearer: from December 2019 to December 2022 they rose {{v:usf_to2022}}% against {{v:core_2022}}%, and since then {{v:usf_2023on}}% against {{v:core_2023on}}%.

Neither comparison shows a force pulling grocery prices back. Added to the main model, last month's gap between groceries and their pre-2020 trend against pay has a coefficient of {{v:ecm_coef_pre}} before 2020 (t {{v:ecm_t_pre}}, the wrong sign) and {{v:ecm_coef_full}} over the whole sample (t {{v:ecm_t_full}}); against core prices, {{v:ecm_core_coef_pre}} (t {{v:ecm_core_t_pre}}) and {{v:ecm_core_coef_full}} (t {{v:ecm_core_t_full}}). Nor does pay respond: when groceries are dear relative to pay, wage growth the next month is if anything slower ({{v:ecm_wage_coef_pre}}, t {{v:ecm_wage_t_pre}}, before 2020; {{v:ecm_wage_coef_full}}, t {{v:ecm_wage_t_full}}, over the whole sample).

Europe shows the same shape more sharply: EU energy prices fell {{v:eu_energy_fall}}% from October 2022 to May 2025 while food rose {{v:eu_food_same}}%, and EU food inflation peaked at {{v:eu_food_12m_max}}% a year against {{v:usf_12m_peak}}% in the United States.

## The argument

The data show that commodity prices, world or American, are a minority input to the grocery price level: {{v:grid_pre_min}}% to {{v:grid_pre_max}}% of the rise since 2019 on models fitted before it, with no separate effect of oil. Much of the remainder was already present at the factory gate. It has not reversed against other consumer prices, and pay has caught up with it.

> **Hypothesis.** The jump of 2021 and 2022 was a step in the relative price of food, set at the factory gate by costs the commodity indices miss or by wider margins. Once set, nothing in these data pulls it back: no error correction against pay or core prices. So it fades only as other prices and pay rise past it, which against pay has happened and against other prices is about half done.

This is a hypothesis, not a finding: the absence of a pull is a failure to detect one in short and noisy samples, and grocery prices, wages and core prices do not move together reliably enough over 2005 to 2019 for a long-run relationship to be established. Its rival, that grocery prices are anchored to pay and pay rose to meet them, is not supported on either side: neither prices nor wages respond to the gap. A second rival, that groceries simply followed general inflation, is contradicted by the {{v:core_ratio_end}}% that remains against core prices.

## Objections and replies

**Calm years understate a large shock, and world prices miss American input costs.** This is the strongest objection, and the data partly support it: pass-through is higher since 2020 and with long lags over the whole sample, US farm prices give higher shares than the FAO index, and falls may now pass through less than rises. Reply: on every model fitted before 2020 the share is at most {{v:grid_pre_max}}%; on the whole period, {{v:grid_whole_max}}%. Only models fitted to the shock alone go higher, and they explain all of it by construction.

**Shop prices simply track commodities: both are about a third above December 2019** (the FAO index {{v:fao_since2019}}%, grocery prices {{v:usf_since2019}}%). Reply: a coincidence of the base date. From February 2011 to January 2016 the FAO index fell {{v:fao11_16_fall}}% while grocery prices rose {{v:usf11_16_rise}}%, in step with wages ({{v:wage11_16_rise}}%).

**Energy is rising again.** From December 2025 to November 2026 Brent rose {{v:brent_2026_rise}}% and European gas {{v:gas_2026_rise}}%, so the title's premise no longer holds; the FAO index rose {{v:fao_2026_rise}}%, US farm and factory-gate prices {{v:farm_2026_rise}}% and {{v:ppi_2026_rise}}%, and grocery prices {{v:usf_2026_rise}}%. Factory-gate prices led shop prices in 2021; they are the reading to watch. With the FAO index held at its November level, the model expects grocery prices to rise about {{v:forecast_12m}} log points over the next twelve months (typical error {{v:resid_12m_sd}}).

The disproof test, unchanged since first publication, watches for energy reaching the shelf by another route: grocery prices outrunning wages while world food prices stay calm. Grocery prices beat wages by more than 2 points in {{v:excess_over2_n}} of {{v:excess_n}} overlapping twelve-month periods ending from 2007, all in three episodes (2007 to 2009, 2011 to 2012, 2022 to 2023); only {{v:excess_over2_calm_n}}, both at the end of a spike, came with the FAO index up less than 10% on two years earlier. The ceiling for October 2027 is {{v:fao_cap}}, 10% above October 2025's {{v:fao_oct25}}.

A pass is weak evidence and does not test the commodity share. A fail with the FAO index calm would count against the page unless a shock confined to the United States, such as the cattle cycle, bird flu or tariffs, visibly accounts for it.

## Limits

- The estimates are for the United States; the EU comparison covers consumer prices only, from 2020.
- World commodity prices are in dollars and weighted by world trade; US farm prices enter as one aggregate. Food makers' packaging, transport, energy and labour costs are not modelled, and their margins are not observed.
- The unexplained part depends on the drift assumption, and the fits on 2020 to 2026 alone cannot separate drift from the shock.
- The tests of a pull back are weak in samples this short; "no pull detected" is not "no pull".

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
- 18 December 2026: revised. All series downloaded again and extended to November 2026; Brent, gas and the EU indices now come directly from the IMF and Eurostat, and the factory-gate series takes in the publisher's revisions of July to October 2026.
- 18 December 2026 (same revision): the commodity share is now estimated on {{v:grid_n}} models, adding US farm prices as a second commodity measure, lags to 48 months and three fitting periods; the claim reads "a sixth to just over a third" on models fitted before 2020 (was "a sixth to three-tenths" on one model). Core consumer prices and all-employee pay are added as yardsticks, and the pull-back of grocery prices towards pay and towards core prices is tested directly. The hypothesis changed: the earlier one (prices anchored to pay) is not supported, and the page now proposes a step in the relative price of food that nothing pulls back. The European chart was replaced by the chart of models, with its figures kept in the text. Twelve-month comparisons start from November 2025, a published month. The disproof test is unchanged; its wording now says, as was always tested, that the FAO index is read in October 2027.

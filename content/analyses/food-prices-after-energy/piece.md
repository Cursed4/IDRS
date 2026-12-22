---
title: Why did food prices stay high after energy prices fell?
topic: Inflation
standfirst: US grocery prices move only about {{v:lr_per}} log points for each log point of world food commodity prices (up to {{v:lr_full_per}} on the whole sample), so the commodities' fall from 2022 to 2025, {{v:fao_fall_log}} log points, was worth {{v:fall_effect}} to {{v:fall_effect_full}} off the shelf. The rest of the rise did not reverse, but since December 2019 pay has risen more than grocery prices.
summary: Models fitted before 2020 attribute {{v:grid_pre_min}}% to {{v:grid_pre_max}}% of the rise in US grocery prices since 2019 to commodity prices; since then pay has risen at least as much as groceries.
description: Twenty years of monthly data show that US grocery prices move about 0.145 log points per log point of world food commodity prices, that commodities explain about a sixth to just over a third of the rise since 2019, and that pay has since risen more than groceries.
claim: Commodities explain only about a sixth to just over a third of the rise in US grocery prices since 2019, so their fall could not undo it; the rest has not reversed, but since December 2019 pay has risen more than grocery prices.
evidence: Models fitted before 2020 attribute **{{v:grid_pre_min}}% to {{v:grid_pre_max}}%** of the rise to commodities ({{v:grid_common_min}}% to {{v:grid_common_max}}% on a common 2010 to 2019 sample). Since December 2019 grocery prices rose **{{v:usf_since2019}}%**, production-worker pay **{{v:oos_wage_rise}}%** and core prices {{v:core_since2019}}%.
objection: Fits that include the shock give commodities up to {{v:grid_whole_max}}% (2006 to 2026) and {{v:grid_post_max}}% (2020 to 2026), and a cost index of farm prices and pay predicts {{v:cost_farmwage_pre_pred}} log points fitted from 2006 but {{v:cost_farmwage_late_pred}} from 2010.
reply: The 2020 to 2026 fits explain everything by construction. The point about pay needs no model, only the published indices.
disproof: US grocery prices rising more than 2 points faster than hourly wages in the year to October 2027 while the FAO food index is below {{v:fao_cap}} that month. That happened in {{v:excess_over2_calm_n}} of {{v:excess_n}} twelve-month periods since 2007.
disproof_short: US grocery prices rising over 2 points faster than hourly wages in the year to October 2027 while the FAO food index is below {{v:fao_cap}}.
questions: How much of the rise in grocery prices came from commodity prices? | Are groceries still dear compared with pay?
headline_number: {{v:grid_pre_min}}–{{v:grid_pre_max}}%
headline_label: of the rise in US grocery prices since 2019 attributed to world food commodities by models fitted before 2020
findings: Between March 2022 and December 2025 the UN’s index of world food commodity prices fell {{v:fao_peak_trough}}% while US grocery prices rose {{v:usf_peak_trough}}%. | Before 2020 commodity moves reached US grocery prices mostly within a year and only about a seventh as large, so the 2022–25 fall was worth about {{v:fall_effect}} log points off grocery prices. | By November 2026 grocery prices were {{v:usf_since2019}}% above December 2019, against {{v:oos_wage_rise}}% for the pay of production and non-supervisory workers and {{v:core_since2019}}% for core prices.
confidence: medium
confidence_reason: The commodity share holds on every model fitted before 2020, but whether the rest is a lasting rise depends on what counts as normal in December 2019, and the test uses US data only.
status: published
published: 2026-12-17
revised: 2026-12-19
run: 45
revised_note: data to November 2026; 36 models of the commodity share; pay and core prices as yardsticks; pass-through labelled in log points
---

## The short answer

Between March 2022 and December 2025 Brent crude fell {{v:brent_peak_trough}}%, European natural gas {{v:gas_peak_trough}}% and the United Nations' index of world food commodity prices {{v:fao_peak_trough}}%. Over the same months consumer prices for food bought to eat at home rose {{v:usf_peak_trough}}% in the United States and {{v:eu_food_peak_trough}}% in the European Union, where food inflation peaked at {{v:eu_food_12m_max}}% a year against {{v:usf_12m_peak}}% in the United States. This page analyses the American case, where the data are longest.

The usual explanation is delay: shop prices will follow commodities down in the end. The data give it little support, and energy mattered through food commodities, not separately. Before 2020, moves in world food commodity prices reached American grocery prices mostly within a year, and only about a seventh as large. On that basis the fall of 2022 to 2025 was worth about {{v:fall_effect}} log points off grocery prices, and in those years it was offset by earlier rises still coming through. Oil added nothing once food commodities were counted.

Commodities explain about a sixth to just over a third of the rise in grocery prices since 2019 on every model fitted before 2020. The rest arose further down the chain, much of it at the factory gate, and has not come back down.

What changed is pay. By November 2026 grocery prices were {{v:usf_since2019}}% above December 2019, against {{v:oos_wage_rise}}% for the pay of production and non-supervisory workers, {{v:allwage_rise}}% for all private employees and {{v:core_since2019}}% for core consumer prices. Against pay, the jump of 2022 has gone. Against other prices about {{v:core_ratio_end}}% remains on a December 2019 base, and whether that is a lasting rise depends on what counts as normal: December 2019 was a low point on long trend lines and an ordinary month on short ones.

## Background

Three explanations are common. **Delay**: costs pass slowly through contracts and stocks. **Rockets and feathers**: sellers pass cost rises on quickly and falls slowly. **Margins**: retailers widened their mark-up in 2022 and kept it. A fourth is plainer: commodities are a small share of the shelf price, and the rest follows wages and other costs, which rarely fall.

## Data and method

Series are monthly, January 2005 to November 2026 (from March 2006 for all-employee pay and January 2020 for the EU).

- **Commodities:** the FAO Food Price Index and its five parts, world trade prices in US dollars; the US producer price index for farm products ("US farm prices").
- **Energy:** Brent crude and European natural gas (IMF Primary Commodity Prices).
- **Shop prices:** the US consumer price index for food at home ("grocery prices") and for all items less food and energy ("core prices"), both seasonally adjusted; EU harmonised consumer prices for food and energy.
- **Other costs:** US average hourly earnings of production and non-supervisory employees ("pay") and of all private employees; the producer price index for food manufacturing ("factory-gate prices").

Changes are log changes times 100 ("log points"): close to percentages for small moves, and additive. The {{v:oos_actual_rise}}% rise in grocery prices is {{v:dec_actual}} log points. Sums in the text use the rounded figures shown.

The main model regresses the monthly change in grocery prices on the change in the FAO index over the previous 18 months, in five blocks of lags, with a constant for drift. It is fitted to July 2006 to December 2019 ({{v:n_fit}} months) and asked to predict January 2020 to November 2026 ({{v:n_test}} months). Variants use US farm prices or both measures, lags to 24, 36 or 48 months, and three fitting periods: {{v:grid_n}} models. Trends are least-squares lines through the log of each ratio, January 2005 to December 2019. Standard errors are Newey-West with twelve lags. The estimates describe association, not cause.

Every series was downloaded on 18 December 2026: from the FAO, the IMF and Eurostat, and from ALFRED, FRED's archive, for the Bureau of Labor Statistics. The unpublished October 2025 values of the US consumer price indices are filled with the geometric mean of the months either side. Files and scripts are on the [data page](../../data/).

## Findings

### About a seventh of a commodity move, mostly within a year

Figures in this section are log points of grocery prices per 10 log points of the commodity index (10 log points is a rise of about 10.5%).

{{chart:passthrough}}

A rise of 10 log points in the FAO index is followed by {{v:pt_6m}} in grocery prices after six months, {{v:pt_12m}} after twelve and {{v:pt_18m}} after eighteen (95% range {{v:lr_10_lo}} to {{v:lr_10_hi}}), so {{v:pt_12m_share}}% of the 18-month effect comes within a year. With lags to 24 months the total is {{v:lr_10_24m}}, {{v:pt_12m_share_24m}}% of it within a year. Factory-gate prices respond about twice as much, {{v:ppi_lr_10}}.

The size is less settled than the timing: {{v:lr_10_full}} fitted to the whole sample and {{v:lr_10_post}} (standard error {{v:lr_10_post_se}}) since 2020 alone. Since 2020 rises seem to pass through more than falls ({{v:asym_up_post}} against {{v:asym_dn_post}}, t {{v:asym_t_post}} for the difference), as rockets and feathers predicts, but not reliably; before 2020 they did not.

Oil alone shows an effect ({{v:oil_alone_10}} per 10 log points) because oil and food commodities move together; beside the FAO index, entered as two six-month blocks, it shows none ({{v:oil_10}} before 2020, standard error {{v:oil_10_se}}).

### Commodities explain a minority on every model fitted before 2020

{{chart:shares}}

Fitted before 2020 and asked to predict, the {{v:grid_per_n}} models attribute {{v:grid_pre_min}}% to {{v:grid_pre_max}}% of the rise to commodities, with upper 95% limits up to {{v:grid_pre_hi}}%. The longer-lag models start later ({{v:grid_first_24_label}}, {{v:grid_first_36_label}} and {{v:grid_first_48_label}} for 24, 36 and 48 months); fitted on one common sample, January 2010 to December 2019, the range is {{v:grid_common_min}}% to {{v:grid_common_max}}%. Models with the FAO index alone give {{v:grid_pre_fao_min}}% to {{v:grid_pre_fao_max}}%; models with US farm prices, which rose {{v:farm_since2019}}% against {{v:fao_since2019}}% and include cattle, eggs and produce that world prices miss, {{v:grid_pre_farm_min}}% to {{v:grid_pre_farm_max}}%.

Fitted to 2006 to 2026 the range is {{v:grid_whole_min}}% to {{v:grid_whole_max}}%; fitted to 2020 to 2026 alone, {{v:grid_post_min}}% to {{v:grid_post_max}}%. Those last fits learn from the rise they explain and, with their own drift term, leave nothing unexplained by construction. Every cell, with its upper limit, is in the grid file on the data page.

This result is close to arithmetic: at about {{v:lr_per}} per log point, the FAO index's {{v:fao_since2019}}% rise could not explain most of the rise in grocery prices; only a pass-through several times larger could, and no model finds one. Weighting the index's five parts separately gives {{v:sub_comm_share_pre}}%.

### What commodities miss, and what pay and farm prices predict

{{chart:oos}}

| Rise in US grocery prices, December 2019 to November 2026 | Log points | Share |
|---|---:|---:|
| Drift at the 2006 to 2019 average rate ({{v:const_annual}} a year) | {{v:dec_trend}} | {{v:dec_trend_share}}% |
| World food commodity prices | {{v:dec_comm}} | {{v:dec_comm_share}}% |
| Not explained by either | {{v:dec_gap}} | {{v:dec_gap_share}}% |
| **Actual** | **{{v:dec_actual}}** | **100%** |

Over the window in the title, March 2022 to December 2025 (monthly changes from April 2022), the commodity contribution was {{v:win_comm}}: grocery prices rose {{v:win_actual}} log points, drift accounts for {{v:win_drift}} and {{v:win_gap}} is unexplained. The unexplained part of the rise since December 2019 depends on the drift: at the slower rate of 2013 to 2019 ({{v:late_const_annual}} a year) it is {{v:dec_gap_late}} log points.

A cost index answers what the drift stands for. Grocery prices are regressed on US farm prices (the same lags) and on the past year's growth in pay or in core prices, fitted before 2020:

| Predicted rise, December 2019 to November 2026, log points (95% range) | Fitted July 2006 to December 2019 | Fitted January 2010 to December 2019 |
|---|---:|---:|
| US farm prices and pay | {{v:cost_farmwage_pre_pred}} ({{v:cost_farmwage_pre_lo}} to {{v:cost_farmwage_pre_hi}}) | {{v:cost_farmwage_late_pred}} ({{v:cost_farmwage_late_lo}} to {{v:cost_farmwage_late_hi}}) |
| US farm prices and core prices | {{v:cost_farmcore_pre_pred}} ({{v:cost_farmcore_pre_lo}} to {{v:cost_farmcore_pre_hi}}) | {{v:cost_farmcore_late_pred}} ({{v:cost_farmcore_late_lo}} to {{v:cost_farmcore_late_hi}}) |
| Actual | {{v:dec_actual}} | {{v:dec_actual}} |

Fitted from 2006, farm prices and pay leave {{v:cost_farmwage_pre_gap}} log points unexplained; fitted from 2010, {{v:cost_farmwage_late_gap}}, because pay grew too steadily in the 2010s for its link with food prices to be measured (coefficient {{v:cost_farmwage_late_pay_lr}}, standard error {{v:cost_farmwage_late_pay_lr_se}}, against {{v:cost_farmwage_pre_pay_lr}} and {{v:cost_farmwage_pre_pay_lr_se}} from 2006). Ordinary cost growth may explain most of the remainder, but these data cannot pin it down.

### Much of the unexplained rise arose before the shop

Factory-gate food prices moved first: by June 2021 they were up {{v:ppi_rise_2021_06}}% on December 2019 against {{v:usf_rise_2021_06}}% for grocery prices, by June 2022 {{v:ppi_rise_2022_06}}% against {{v:usf_rise_2022_06}}%. Then the shop caught up: from June 2022 to December 2023 factory-gate prices slipped {{v:ppi_pause_abs}}% while grocery prices rose {{v:usf_pause}}%. Over the whole period shop prices did not outrun their suppliers' prices: both rose {{v:usf_since2019}}% (33.72% and 33.65% unrounded), while shops' own labour costs rose more (pay +{{v:oos_wage_rise}}%). The producer index covers all food manufacturing, not only goods sold in shops, and leaves out fresh produce, so this is a rough check. Of the factory-gate rise ({{v:ppi_actual}} log points), the FAO index explains {{v:ppi_comm}} and drift {{v:ppi_trend}}; the rest came from costs the commodity indices miss (packaging, energy, labour) or from wider margins, and these data cannot say which.

### Against pay the jump has gone; against other prices it depends on the yardstick

{{chart:ratio}}

Relative to production-worker pay, groceries were {{v:ratio_peak_rise}}% dearer than in December 2019 by the winter of 2022 to 2023 and are now {{v:ratio_end_fall}}% cheaper; relative to all-employee pay, {{v:ratio_all_end_fall}}% cheaper. Relative to core prices they were {{v:core_ratio_peak}}% dearer by December 2022 (they rose {{v:usf_to2022}}% against {{v:core_2022}}%) and are still {{v:core_ratio_end}}% dearer.

December 2019 is one month, so the table also measures the ratios against least-squares trend lines through their logs, each ending in December 2019:

| Groceries relative to | Since Dec 2019 | Line from 2005 | from 2008 | from 2010 | from 2012 |
|---|---:|---:|---:|---:|---:|
| Pay, production workers | {{v:ratio_end_fall_signed}}% | {{v:ts_pay_2005_end}}% | {{v:ts_pay_2008_end}}% | {{v:ts_pay_2010_end}}% | {{v:ts_pay_2012_end}}% |
| Pay, all employees | {{v:ratio_all_end_fall_signed}}% | {{v:ts_allpay_2005_end}}% | {{v:ts_allpay_2008_end}}% | {{v:ts_allpay_2010_end}}% | {{v:ts_allpay_2012_end}}% |
| Core prices | +{{v:core_ratio_end}}% | {{v:ts_core_2005_end}}% | {{v:ts_core_2008_end}}% | {{v:ts_core_2010_end}}% | {{v:ts_core_2012_end}}% |

^ Values for November 2026. "Since Dec 2019" is redone from the rises printed in the text: grocery prices +{{v:usf_since2019}}%, production-worker pay +{{v:oos_wage_rise}}%, all-employee pay +{{v:allwage_rise}}%, core prices +{{v:core_since2019}}%. Other columns: gap to the trend line fitted from January of that year (all-employee pay from March 2006) to December 2019, in per cent of the line. Every line, month by month, is in the data files.

Against pay, groceries are cheaper than in December 2019 and within {{v:ts_pay_maxabs_3}} points of the lines fitted from 2005, 2008 or 2010. Lines starting in {{v:ts_pay_first_big}} or later, which lean on years when falling commodity prices made food steadily cheaper relative to everything, put them well above it (up to {{v:ts_pay_max}}% from 2015; every start year from 2005 to 2015 is in the data file), because they assume that fall would have continued. Against core prices the answer turns on the line: {{v:ts_core_2005_end}}% on the line from 2005, +{{v:ts_core_2012_end}}% on the line from 2012. With no line at all, groceries relative to core prices are {{v:core_vs_avg_2015_2019}}% above their 2015 to 2019 average and {{v:core_vs_avg_2005_2019_abs}}% below their 2005 to 2019 average.

Nor can the data say whether a gap pulls itself shut. Regressing the change in the gap to the 2005 line over the next twelve months on the gap now gives the closing sign ({{v:pb_pay_pre}} against pay and {{v:pb_core_pre}} against core prices, fitted before 2020), but random walks of the same volatility, detrended the same way, give stronger closing in {{v:rw_pay_share_stronger}}% and {{v:rw_core_share_stronger}}% of 400 draws (fixed seed, in the script). These tests cannot tell a slow return from none.

## The argument

The data show that commodities, world or American, are a minority input to grocery prices: {{v:grid_pre_min}}% to {{v:grid_pre_max}}% of the rise since 2019 on models fitted before it, and no separate effect of oil. Most of the rest was already present at the factory gate, and none of it has reversed in money terms. Since December 2019 pay has risen more than grocery prices. Against trend lines that holds only for lines starting before {{v:ts_pay_first_above_all}}; lines from {{v:ts_pay_first_above_all}} to 2010 put groceries {{v:ts_pay_2008_end}}% to {{v:ts_pay_2010_end}}% above trend, and later ones more. Against other prices the answer turns on the line.

> **Hypothesis.** The jump of 2021 and 2022 was a rise in the relative price of food that came through the factory gate faster than pay could follow, from commodity costs and from costs the commodity indices miss. Grocery prices did not fall back because most of what they pay for (labour, American farm produce, packaging, transport) did not fall. Against pay the jump has unwound, measured from December 2019, because pay rose faster, not because food got cheaper.

This is an inference, not a finding: the cost index that would measure the second sentence is fragile. Three rivals:

- **Margins:** shops widened their mark-up and kept it. Grocery and factory-gate prices rose by the same {{v:usf_since2019}}% over the whole period, so shop prices did not outrun their suppliers'; but that comparison cannot see a retail mark-up directly, and a wider margin at the factory gate cannot be ruled out either.
- **Delay:** shop prices will still follow commodities down. Most pass-through comes within a year, and over March 2022 to December 2025 the commodity contribution was {{v:win_comm}}.
- **A permanent step** in the relative price of food: against pay the data support it only on lines starting in {{v:ts_pay_first_big}} or later; against core prices they cannot rule it out.

## Objections and replies

**Calm years understate a large shock.** The data partly agree: pass-through is higher since 2020 and falls may now pass through less than rises. Reply: over 2006 to 2026 the share is at most {{v:grid_whole_max}}%; only fits to the shock alone go higher, and they explain all of it by construction.

**Shop prices simply track commodities: both are about a third above December 2019** (the FAO index {{v:fao_since2019}}%, grocery prices {{v:usf_since2019}}%). Reply: a coincidence of the base date. From February 2011 to January 2016 the FAO index fell {{v:fao11_16_fall}}% while grocery prices rose {{v:usf11_16_rise}}%, in step with pay ({{v:wage11_16_rise}}%).

**Energy rose again in 2026.** From December 2025 to November 2026 Brent rose {{v:brent_2026_rise}}% and European gas {{v:gas_2026_rise}}%, so the title's premise no longer holds; the FAO index rose {{v:fao_2026_rise}}%, US farm and factory-gate prices {{v:farm_2026_rise}}% each, and grocery prices {{v:usf_2026_rise}}%. Factory-gate prices led shop prices in 2021 and are the reading to watch. With the FAO index held at its November 2026 level, the main model expects grocery prices to rise {{v:forecast_lo}} to {{v:forecast_hi}} log points from December 2026 to November 2027 ({{v:forecast_12m}}, plus or minus one typical twelve-month error).

The disproof test, unchanged since first publication, watches for grocery prices outrunning pay while world food prices stay calm, which the hypothesis says should not happen.

Grocery prices beat pay by more than 2 points in {{v:excess_over2_n}} of {{v:excess_n}} overlapping twelve-month periods ending from 2007, in three episodes (2007 to 2009, 2011 to 2012, 2022 to 2023); only {{v:excess_over2_calm_n}}, both at the end of a spike, came with the FAO index up less than 10% on two years earlier. The two-year window matches the pass-through, most of which arrives within 18 months; against one year earlier, {{v:excess_over2_calm12_n}} would count as calm. The ceiling for October 2027 is {{v:fao_cap}}, 10% above October 2025's {{v:fao_oct25}}. A pass is weak evidence: the event is rare under any explanation, and margins or delay would also pass. A fail would count against the page unless a shock confined to the United States, such as the cattle cycle, bird flu or tariffs, visibly accounts for it.

## Limits

- The estimates are for the United States; the EU comparison covers consumer prices only, from 2020.
- World commodity prices are in dollars and weighted by world trade; US farm prices enter as one aggregate. Packaging, transport, energy and labour costs of food makers are not modelled, and their margins are not observed.
- The cost index depends on its fitting years; pay's link with food prices is not identified in the 2010s.
- The trend comparisons depend on the years the line is fitted to, and the pull-back tests cannot separate a slow return from none.

## Sources

- Food and Agriculture Organization of the United Nations, [FAO Food Price Index](https://www.fao.org/worldfoodsituation/foodpricesindex/en/), monthly data file with the five sub-indices.
- International Monetary Fund, [Primary Commodity Prices](https://data.imf.org/), Brent crude (POILBRE) and EU natural gas (PNGASEU), monthly, US dollars.
- US Bureau of Labor Statistics, via ALFRED: consumer price indices for food at home, [CUSR0000SAF11](https://fred.stlouisfed.org/series/CUSR0000SAF11), and all items less food and energy, [CPILFESL](https://fred.stlouisfed.org/series/CPILFESL); producer price indices for food manufacturing, [PCU311311](https://fred.stlouisfed.org/series/PCU311311), and farm products, [WPU01](https://fred.stlouisfed.org/series/WPU01); average hourly earnings, [AHETPI](https://fred.stlouisfed.org/series/AHETPI) and [CES0500000003](https://fred.stlouisfed.org/series/CES0500000003).
- Eurostat, [harmonised indices of consumer prices](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table), food (CP011) and energy, European Union, 2025 = 100.
- Every file, with its link and the date it was downloaded, is listed in [SOURCES.md](../../data/food-prices-after-energy/SOURCES.md). The file names of the IMF and Eurostat series keep the FRED codes under which they were first read; SOURCES.md explains why.

## Revision history

- 17 December 2026: first published.
- 17 December 2026: corrections after a separate AI check recomputed about 110 figures from the raw files. Two figures changed in the last digit because they had been worked out from rounded index values the page did not print (grocery prices June 2022 to December 2023, 5.5% not 5.6%; the ratio against its old trend, 3.5% not 3.4%); the European chart's end label read 137 for food, not 138; the note on the data reported the check against direct downloads. Nothing in the argument changed.
- 18 December 2026: corrections after a second AI recomputation. The standfirst's statement that oil never fell back to where it started was withdrawn (Brent was below its December 2019 level in December 2025); Brent's 2026 rise was dated instead of stated in the present tense; two figures were printed to one more decimal so that the sums after them could be redone. Nothing in the argument changed.
- 19 December 2026: a heading in the present tense (“Energy is rising again”) dated to 2026 after an AI recomputation of about 75 figures, which found no figure that disagrees with the data; Brent fell in November 2026, the latest month.
- 19 December 2026: revised. Pass-through figures, which had been described as the effect of a 10% rise, are now labelled as log points per 10 log points of the commodity index (a 10% rise is 9.5 log points, so the effect of a true 10% rise is about 5% smaller); the numbers did not change. All series downloaded again and extended to November 2026; Brent, gas and the EU indices now come directly from the IMF and Eurostat, and the factory-gate series takes in the publisher's revisions of July to October 2026. The commodity share is now estimated on {{v:grid_n}} models (US farm prices as a second measure, lags to 48 months, three fitting periods, and a common 2010 to 2019 sample); the claim reads "about a sixth to just over a third" (was "a sixth to three-tenths" on one model). Core consumer prices and all-employee pay are added as yardsticks, measured against pre-2020 trends as well as from December 2019, and a cost index of US farm prices and pay is reported with its fragility. Pay was added to the lead chart; the ratio chart now shows groceries against both pay and core prices. The claim now says that pay has risen more than grocery prices since December 2019, and the page shows how comparisons against trend lines depend on the years chosen. The European chart was replaced by the chart of models, with its main figures kept in the text. The disproof test is unchanged; its wording now says, as was always tested, that the FAO index is read in October 2027.
- 22 December 2026: key findings box added under the headline (three findings, the headline number and a confidence rating with its reason, every figure drawn from the page’s own data); no claim or figure changed.

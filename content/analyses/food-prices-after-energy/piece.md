---
title: Why did food prices stay high after energy prices fell?
topic: Inflation
standfirst: Because oil and farm commodities are a minority of the price on the shelf, and farm commodities never fell back to where they started. A 10% move in world food commodity prices shifts American grocery prices by about 1.5%. Most of the rise came from further down the chain and did not reverse; instead, pay caught up with prices.
summary: World food commodity prices account for {{v:dec_comm_share}}% to {{v:dec_comm_post_share}}% of the rise in US grocery prices since 2019, and oil for nothing beyond that; measured against hourly wages, groceries are {{v:ratio_end_fall}}% cheaper than they were then.
description: Twenty years of monthly data show that a 10% move in world food commodity prices shifts US grocery prices by about 1.5%, and that commodities explain a minority of the rise in shop prices since 2019.
claim: Shop prices for food stayed high because commodities and energy explain a minority of them. World food commodity prices account for between a sixth and three-tenths of the rise in US grocery prices since 2019, so their partial fall could not undo it. The larger part arose further down the chain and has not reversed.
evidence: A 10% rise in world food commodity prices added **{{v:lr_10}}%** to US grocery prices within 18 months before 2020, and {{v:lr_10_post}}% on data since 2020. Oil added nothing further. Commodities explain **{{v:dec_comm}} to {{v:dec_comm_post}}** of the {{v:dec_actual}} log points by which grocery prices rose from December 2019 to October 2026, and are themselves still {{v:fao_since2019}}% above their 2019 level. Hourly wages rose {{v:wage_actual}} log points.
objection: The FAO index is a poor measure of what American food makers pay, and calm years understate a shock this large. Factory-gate food prices rose first and fastest, only {{v:ppi_comm_share}}% of their rise is explained, and since 2020 falls seem to pass through less than rises. The input-cost share may be much bigger.
reply: It may be: on post-2020 data the commodity share could be as high as {{v:dec_comm_post_hi_share}}%. That still leaves most of the rise elsewhere, and it does not explain why prices stayed. Factory-gate prices paused for eighteen months after June 2022 and shop prices used the pause to catch up, not to fall. What moved afterwards was pay: groceries have fallen {{v:ratio_end_fall}}% against wages since 2019.
disproof: Oil rose {{v:brent_2026_rise}}% from December 2025 to October 2026. If US grocery prices rise more than 2 percentage points faster than hourly wages in the twelve months to October 2027 while the FAO Food Price Index stays below {{v:fao_cap}}, energy is reaching the shelf by a route this piece says is closed. That has happened in {{v:excess_over2_calm_n}} of {{v:excess_n}} twelve-month periods since 2007.
disproof_short: US grocery prices rising over 2 points faster than hourly wages in the year to October 2027 while the FAO food index stays below {{v:fao_cap}}.
questions: How much of the rise in grocery prices came from commodity prices? | Do grocery prices ever fall?
status: published
published: 2026-12-17
revised: 2026-12-17
revised_note: two figures corrected in the last digit
---

## The short answer

Between March 2022 and December 2025 the price of Brent crude fell {{v:brent_peak_trough}}%, European natural gas {{v:gas_peak_trough}}% and the United Nations' index of world food commodity prices {{v:fao_peak_trough}}%. Over the same months consumer prices for food bought to eat at home rose {{v:usf_peak_trough}}% in the United States and {{v:eu_food_peak_trough}}% in the European Union.

The usual explanation is delay: shop prices will follow commodities down in the end. The data give it little support. In the thirteen and a half years to the end of 2019, changes in world food commodity prices reached American grocery prices within about a year, and they arrived diluted: a 10% move in commodities shifted grocery prices by {{v:lr_10}}%. Oil added nothing measurable once food commodities were counted.

Two things follow. Commodities fell, but not back to where they began: in October 2026 the FAO index was still {{v:fao_since2019}}% above December 2019. And they account for a minority of the rise in grocery prices over that period, {{v:dec_comm_share}}% on the pre-2020 estimate and {{v:dec_comm_post_share}}% on a higher one from the years since. The rest came from what happens between the farm and the shelf (processing, packaging, transport, rent, labour), and those prices rose and did not come back. By October 2026 grocery prices were {{v:usf_since2019}}% above December 2019 and hourly wages {{v:oos_wage_rise}}% above. Measured in hours of work, groceries cost {{v:ratio_end_fall}}% less than before the pandemic.

Energy has not stayed down. From December 2025 to October 2026 Brent rose {{v:brent_2026_rise}}%, which sets up the test of this argument described below.

## Background

Three explanations are in circulation for why food stayed dear. **Delay**: costs pass slowly through contracts and stocks, so the fall has yet to show. **Rockets and feathers**: sellers pass cost rises on quickly and cost falls slowly. **Margins**: retailers widened their mark-up in 2022 and kept it.

A fourth is less dramatic. Commodities are a small share of the shelf price, and the larger share follows the general level of costs in the economy, chiefly pay, which almost never falls in money terms.

## Data and method

All series are monthly, from January 2005 to October 2026.

- **World food commodities:** the FAO Food Price Index, a trade-weighted index of international prices for cereals, vegetable oils, dairy, meat and sugar, in US dollars.
- **Energy:** Brent crude oil and European natural gas, from the IMF's Primary Commodity Prices.
- **Shop prices:** the US consumer price index for food at home, seasonally adjusted (Bureau of Labor Statistics), called "grocery prices" below; and the EU harmonised indices of consumer prices for food and for energy (Eurostat). The EU series as now published begin in January 2020, so the estimates use American data.
- **Other costs:** US average hourly earnings of production and non-supervisory employees, and the producer price index for food manufacturing, which measures prices at the factory gate.

Changes are log changes times 100 ("log points"), which are close to percentages for small moves and add up over time; a {{v:oos_actual_rise}}% rise is {{v:dec_actual}} log points. Where figures are added or subtracted in the text, the sums use the rounded figures shown.

The main tool is a regression of the monthly change in grocery prices on the change in the FAO index over the previous 18 months, grouped into five blocks of lags, with a constant that captures the average drift in grocery prices from everything else. Each block is the sum of the monthly changes in it, so the long-run effect of a lasting rise is the sum of the block coefficients weighted by the number of months in each block. It is estimated on July 2006 to December 2019 ({{v:n_fit}} months) and then asked to predict January 2020 to October 2026, a period it has not seen. Standard errors allow for serial correlation over twelve months (Newey-West). The estimates describe association; nothing here is an experiment.

Two notes on the data. The October 2025 value of the US index is missing from the published series and is filled with the geometric mean of the months either side. And direct download was not available, so each series was read from its source page by two separate AI page-reading passes and kept only where the two transcriptions agreed exactly, which they did throughout. That showed only that the transcription was consistent. Direct download has since become possible, and all eight files were compared with their sources: seven are identical, and the factory-gate series is identical to the source as it stood on 1 December 2026 (its last four months have since been revised, which is not yet taken in). The pages were stored copies dated 20 November to 16 December 2026. The raw files and a link to the script are on the [data page](../../data/).

## Findings

### Commodity prices reach the shelf within a year, diluted

{{chart:passthrough}}

A 10% rise in the FAO index is followed by a rise of {{v:pt_6m}}% in grocery prices after six months, {{v:pt_12m}}% after twelve and {{v:pt_18m}}% after eighteen (95% range {{v:lr_10_lo}}% to {{v:lr_10_hi}}%). About {{v:pt_12m_share}}% of the effect is in place within a year. Factory-gate prices respond about twice as much, {{v:ppi_lr_10}}%.

The size is less settled than the timing. With 24 months of lags, or estimated over the whole sample to 2026, the figure is {{v:lr_10_full}}%; on January 2020 to October 2026 alone it is {{v:lr_10_post}}% (standard error {{v:lr_10_post_se}}), from {{v:n_test}} months dominated by one episode. Pass-through seems to have been higher in the recent shock. Both figures are carried through what follows.

Before 2020 falls passed through as much as rises: {{v:asym_up_pre}}% for a 10% rise and {{v:asym_dn_pre}}% for a 10% fall (t statistic for the difference {{v:asym_t_pre}}). Since 2020 the estimates are {{v:asym_up_post}}% and {{v:asym_dn_post}}% (t statistic {{v:asym_t_post}}). That leans the way the rockets-and-feathers story predicts, without being statistically reliable on so short a period.

Oil does matter when it is the only variable, with {{v:oil_alone_10}}% for a 10% rise, because oil and food commodities move together. Once the FAO index is included, the oil effect is {{v:oil_10}}% before 2020 (t statistic {{v:oil_t}}), {{v:oil_10_post}}% since ({{v:oil_t_post}}) and {{v:oil_10_full}}% over the whole sample ({{v:oil_t_full}}). Oil still reaches the shelf through the food commodities it helps to move; what the data do not show is a second route that bypasses them.

The fall in the FAO index from March 2022 to December 2025 was {{v:fao_peak_trough}}%, or {{v:fao_fall_log}} log points. Fully passed through, that is worth {{v:fall_effect}} log points off grocery prices on the pre-2020 estimate and {{v:fall_effect_post}} on the post-2020 one. The fall was uneven, though. Cereals fell {{v:fao_cereals_window}}% and vegetable oils {{v:fao_oils_window}}%, while the meat index rose {{v:fao_meat_window}}%.

Grocery prices can fall. In the twelve months to November 2009, after the FAO index had dropped {{v:fao08_fall}}% in nine months, they fell {{v:usf_12m_min}}%, and the regression gives {{v:pred_12m_min}} log points against an actual {{v:actual_12m_min_log}}.

### Commodities explain a sixth to three-tenths of the rise since 2019

{{chart:oos}}

| Rise in US grocery prices, December 2019 to October 2026 | Log points | Share |
|---|---:|---:|
| Drift at the 2006 to 2019 average rate ({{v:const_annual}}% a year) | {{v:dec_trend}} | {{v:dec_trend_share}}% |
| World food commodity prices | {{v:dec_comm}} | {{v:dec_comm_share}}% |
| Not explained by either | {{v:dec_gap}} | {{v:dec_gap_share}}% |
| Actual | {{v:dec_actual}} | 100% |

The commodity contribution peaked at {{v:comm_cum_max}} log points in October 2022 and has since given back only {{v:comm_giveback}}: part of the earlier rise was still arriving as the fall began, and the index rose {{v:fao_2026_rise}}% again from December 2025 to October 2026. With the whole-sample pass-through the commodity share is {{v:dec_comm_full_share}}%, and with the post-2020 estimate it is {{v:dec_comm_post}} log points, or {{v:dec_comm_post_share}}%. That last figure is imprecise: its 95% range runs from {{v:dec_comm_post_lo_share}}% to {{v:dec_comm_post_hi_share}}%. Commodities are a minority of the rise on every estimate, though not by much at the top of that range.

The split between "drift" and "not explained" is the weakest part of this table. Drift is a stand-in for costs the model does not see, and it is not constant: fitted to 2012, the model predicts a rise of {{v:placebo_pred}} log points over 2013 to 2019 and the actual rise was {{v:placebo_actual}}, because drift slowed from {{v:placebo_const_annual}}% a year to {{v:late_const_annual}}%. With the slower rate, drift accounts for {{v:dec_trend_late}} log points instead of {{v:dec_trend}}, and the unexplained part since 2019 is {{v:dec_gap_late}} instead of {{v:dec_gap}}. The commodity line does not depend on this choice.

### Much of the surprise arose before the shop

The producer price index for food manufacturing lets the same sums be done one stage earlier. Factory-gate prices rose {{v:ppi_actual}} log points from December 2019 to October 2026. Their own pre-2020 relationship with the FAO index explains {{v:ppi_comm}} of that ({{v:ppi_comm_share}}%), drift {{v:ppi_trend}}, and {{v:ppi_gap}} is unexplained. They also moved first: by June 2021 they were up {{v:ppi_rise_2021_06}}% against {{v:usf_rise_2021_06}}% for grocery prices, and by June 2022 {{v:ppi_rise_2022_06}}% against {{v:usf_rise_2022_06}}%.

Going the other way, the pre-2020 link from factory-gate prices to grocery prices predicts {{v:ppi_to_cpi_pred}} of the {{v:dec_actual}} log points by which grocery prices rose, leaving {{v:ppi_to_cpi_gap}}. So a good part of what the commodity model cannot explain was already present in what food makers charged. Either the FAO index understates their input costs, or their other costs and margins rose; these data cannot say which.

There is delay at this stage. From June 2022 to December 2023 factory-gate prices slipped {{v:ppi_pause_abs}}% while grocery prices rose {{v:usf_pause}}%, which closed a gap of {{v:ppi_usf_gap_2022_06}} index points between them. Shop prices spent that pause catching up with what food makers already charged. Over the whole period retail margins do not show up: factory-gate prices rose {{v:ppi_since2019}}% and grocery prices {{v:usf_since2019}}%, {{v:ppi_usf_pts}} points less.

### What did not reverse, and the part played by wages

Hourly wages rose {{v:wage_actual}} log points from December 2019 to October 2026. At their 2006 to 2019 pace of {{v:wage_trend_annual}} log points a year, over those {{v:wage_months}} months, they would have risen {{v:wage_excess}} points less. That is close to the {{v:dec_gap}} points the commodity model cannot explain, but the match should not be leaned on: with the slower drift the unexplained part is {{v:dec_gap_late}}.

The timing does not show wages driving the rise. In 2022 grocery prices rose {{v:usf_2022}}% and wages {{v:wage_2022}}%. Since December 2022 the order is reversed: grocery prices are up {{v:usf_2023on}}% and wages {{v:wage_2023on}}%.

{{chart:ratio}}

The ratio of the two shows the sequence. Groceries became {{v:ratio_peak_rise}}% dearer relative to wages by the winter of 2022 to 2023 (the ratio is at {{v:ratio_peak}} from November to January), and have since become cheaper, to {{v:ratio_end_fall}}% below the December 2019 level. Before 2020 the ratio fell by about {{v:ratio_trend_annual}}% a year and since then by {{v:ratio_since_annual}}% a year, so although it is lower than in 2019 it is {{v:ratio_above_trend}}% higher than a continuation of the old trend would have made it.

### Europe shows the same shape, more sharply

{{chart:eu}}

EU consumer energy prices reached their 2022 high in October and fell {{v:eu_energy_fall}}% by May 2025; by October 2026 they were above that high again. Food prices rose {{v:eu_food_same}}% over those months and are up {{v:eu_food_since2020_1}}% since January 2020. Their annual rate of increase peaked at {{v:eu_food_12m_max}}%, against {{v:usf_12m_peak}}% in the United States.

## The argument

The data show that world commodity prices, as the FAO index measures them, are a minority input to the grocery price level: {{v:dec_comm_share}}% to {{v:dec_comm_post_share}}% of the rise since 2019, depending on which period's pass-through is used, with no separate effect of oil. They show that commodities themselves gave back only part of their rise. They show that much of the remainder was already present at the factory gate. And they show that the remainder was not reversed when commodities and energy fell, while grocery prices, having run ahead of wages in 2022, were overtaken by them afterwards.

> Hypothesis. The level of grocery prices is anchored to the level of domestic costs, of which pay is the largest. In 2021 and 2022 prices jumped ahead of those costs, starting at the factory gate, for reasons these data cannot separate: larger-than-usual pass-through, input costs the FAO index does not measure, or wider margins among food makers. What made the jump permanent was that wages then rose to meet it. Once pay had caught up, the higher price level was no longer out of line with costs, and nothing was left to pull it down.

The hypothesis is inferred from sizes and sequence, not tested by regression. Adding wage growth to the model before 2020, when it barely varied, gives a coefficient of {{v:wage_coef_pre}} with a standard error of {{v:wage_coef_pre_se}}, so the link rests on one episode. A rival reading is that prices and wages both followed a third thing, the general inflation of 2021 to 2023, and that neither anchors the other. These data cannot separate the two. For the question in the title they give the same answer: the part of the price that is not commodities moved with the general level of prices and pay, which did not come back down.

## Objections and replies

**The FAO index understates input costs, and calm years understate a large shock.** This is the strongest objection and the evidence above partly supports it. Pass-through is higher on post-2020 data, factory-gate prices rose early and by more than commodities explain, falls may have passed through less than rises since 2020, and world meat prices did not fall at all. Reply: grant all of it and take the top of the post-2020 range. Commodities then account for {{v:dec_comm_post_hi_share}}% of the rise, and more than half is still elsewhere. Nor would a larger input-cost share explain persistence without help: it needs falls to pass through less than rises, which the recent data hint at and cannot establish. What the data do show is that when factory-gate prices paused, shop prices rose to meet them, and that pay then rose faster than either.

**The lead chart shows grocery prices and food commodities ending at the same level, so shop prices simply track commodities in the long run.** Both are about a third above December 2019. Reply: the match is a coincidence of the base date. From February 2011 to January 2016 the FAO index fell {{v:fao11_16_fall}}% and grocery prices rose {{v:usf11_16_rise}}%, in step with wages ({{v:wage11_16_rise}}%).

**Energy is rising again.** From December 2025 to October 2026 Brent rose {{v:brent_2026_rise}}% and the FAO index {{v:fao_2026_rise}}%. Grocery prices are up {{v:usf_2026_rise}}% so far, with most of the usual lag still to run; the November figure, outside this sample, adds {{v:usf_nov26}}% in one month. If oil has a route to the shelf that bypasses food commodities, grocery prices should now outrun wages while the FAO index stays calm. In the year to October 2026 they rose {{v:usf_12m_end}}% and wages {{v:wage_12m_end}}%. Since 2007 grocery prices have beaten wages by more than 2 points in {{v:excess_over2_n}} of {{v:excess_n}} twelve-month periods, and in only {{v:excess_over2_calm_n}} of those had the FAO index risen less than 10% over the two years to the same date. The disproof test uses that pattern: the index was {{v:fao_oct25}} in October 2025, so the ceiling for October 2027 is {{v:fao_cap}}.

## Limits

- The estimates are for the United States. The EU comparison covers consumer prices only, from 2020.
- The FAO index is in dollars and weights foods by world trade, not by an American basket, which biases measured pass-through downwards. Its parts are not modelled separately.
- Margins are tested only at the retail stage, by comparing two price indices. Food makers' margins are not observed.
- The wage series covers production and non-supervisory workers across the private sector, and its link to prices rests on one episode.
- Pass-through differs between periods and drift is unstable, so the commodity share and the unexplained part are ranges.

## Sources

- Food and Agriculture Organization of the United Nations, [FAO Food Price Index](https://www.fao.org/worldfoodsituation/foodpricesindex/en/), monthly data file.
- International Monetary Fund, Primary Commodity Prices, via FRED: [POILBREUSDM](https://fred.stlouisfed.org/data/POILBREUSDM), [PNGASEUUSDM](https://fred.stlouisfed.org/data/PNGASEUUSDM).
- US Bureau of Labor Statistics, via FRED: consumer price index for food at home, [CUSR0000SAF11](https://fred.stlouisfed.org/data/CUSR0000SAF11); producer price index for food manufacturing, [PCU311311](https://fred.stlouisfed.org/data/PCU311311); average hourly earnings, [AHETPI](https://fred.stlouisfed.org/data/AHETPI).
- Eurostat, harmonised indices of consumer prices, via FRED: [CP0110EUCCM086NEST](https://fred.stlouisfed.org/data/CP0110EUCCM086NEST), [ENRGY0EUCCM086NEST](https://fred.stlouisfed.org/data/ENRGY0EUCCM086NEST).
- Every file, with its link and the date of the copy read, is listed in [SOURCES.md](../../data/food-prices-after-energy/SOURCES.md).

## Revision history

- 17 December 2026: first published.
- 17 December 2026: corrections after an independent recomputation of about 110 figures from the raw files. Two figures changed in the last digit because they had been worked out from rounded index values that the page does not print: grocery prices rose {{v:usf_pause}}% from June 2022 to December 2023 (was 5.6%), and the ratio of grocery prices to wages is {{v:ratio_above_trend}}% above a continuation of its old trend (was 3.4%). The end label on the European chart reads 137 for food (was 138; the value is 137.49, and its file now carries two decimals). "Fourteen years before 2020" now reads thirteen and a half, the length of the estimation sample. The note on the data now reports the check against direct downloads, and the drift figure behind the {{v:dec_gap_late}} log points is printed. No other figure, and nothing in the argument, changed.
- 18 December 2026: corrections after a second independent recomputation (site-wide check). The standfirst said oil and farm commodities never fell back to where they started; that holds for farm commodities only (Brent was below its December 2019 level in December 2025), and it now says so. Brent's rise since December 2025 is now dated to October 2026, the last month in this sample, instead of being stated in the present tense. The log fall in the FAO index is printed to one decimal ({{v:fao_fall_log}}) and the wage pace to two ({{v:wage_trend_annual}} log points a year), so that the {{v:fall_effect}}, {{v:fall_effect_post}} and {{v:wage_excess}} points that follow can be redone from the page; none of those three figures changed. The ratio chart's title now says the winter of 2022 to 2023 was the high since 2020, not the series' peak (which was in 2008). Nothing in the argument changed.

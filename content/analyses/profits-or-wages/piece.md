---
title: Did profits or wages drive euro-area inflation?
topic: Inflation
standfirst: Counted per unit of real GDP, profits supplied half the rise in domestic prices in 2022. Margins on sales did not widen, but profits did take an unusually large share of value added that year, more than growth explains. By 2025 that gain had gone.
summary: Within euro-area industries, profits before production subsidies gained {{v:cp_2022}} points of output in value added from 2019 to 2022; in 2022 alone the gain was {{v:p_2022}} against {{v:f_2022}} that growth predicts, the largest miss in 2000–2025. By 2025 the gain since 2019 was {{v:cp_2025}}.
description: Eurostat’s national accounts by industry show that euro-area profits took an unusually large share of value added in 2022, more than growth explains and in each of the five largest economies, but the gain was temporary: by 2025 it was back below its 2019 level.
claim: Euro-area profits took an unusually large share of value added in 2022, more than the recovery explains, but the gain was temporary: by 2025 it was back below its 2019 level.
evidence: Within industries, before production subsidies, profits’ gain since 2019 peaked at **{{v:cp_2022}} points of output** in 2022 (about {{v:cp_2022_va}} points of value added). In 2022 alone it was **{{v:p_2022}}** against **{{v:f_2022}}** predicted from growth: a miss {{v:u_sd_n_2022}} times the typical one, the largest in 2000–2025. By 2025 the gain was **{{v:cp_2025}}**.
objection: Against the growth yardstick rather than the 2019 level, **{{v:cu_2025}}** of the gain remains in 2025; the “reversal” rests on the yardstick drifting down.
reply: That remainder is smaller than the typical spread of six years’ misses added together ({{v:sd6}}), and both this measure and the whole-economy share of pay and profits are back at their 2019 levels.
disproof: The 2026 accounts by industry (due 2027) show profits before production subsidies gaining **{{v:t6}} points of output or more**. Growth predicts **{{v:g_pred_2026}}**; that gain has about a {{v:t6_fa_pct}}% chance if the claim is right, and about {{v:t6_power_pct}}% if 2022’s excess recurs.
disproof_short: The 2026 accounts by industry (due 2027) showing euro-area profits before production subsidies gaining 0.20 points of output or more in value added.
questions: Did greedflation happen in the euro area? | Why did profits rise in 2022 if margins did not?
status: draft
published: 2026-12-19
run: 53
---

## The short answer

Counted the usual way, per unit of real GDP, profits supplied about half the rise in the euro area’s domestic prices in 2022. The GDP deflator rose {{v:a_deflator_2022}}% that year; per unit of real GDP, profits contributed {{v:a_profits_2022}} points, labour costs {{v:a_labour_2022}} and taxes {{v:a_taxes_2022}} (the rounded parts add up to {{v:a_sumparts_2022}}). In 2023 labour supplied slightly more than profits ({{v:a_labour_2023}} against {{v:a_profits_2023}}). That split is an accounting identity: it says where the money went, not why.

Two other measures say more. Margins on sales were lower in 2022 than in 2019 ({{v:within_19_22}} points within industries). But profits did take a larger share of value added, the income left after paying for inputs: in 2022 by more than the year’s growth explains, and by more than in any year since 2000 on that yardstick. It did not last. By 2025 profits’ share of value added within industries was below its 2019 level.

## Background

A firm’s sales pay for its inputs, its staff, taxes on production (less subsidies), and what is left, its gross profit. Value added is sales less inputs. In 2019 every 100 euros of euro-area output paid {{v:inputs_2019}} for inputs, {{v:labour_2019}} for labour and {{v:taxes_2019}} in net production taxes, leaving {{v:profits_2019}} of profit (the parts are rounded); value added was {{v:va_out_2019}} euros, so profit was {{v:profit_va_2019}}% of it. In 2022 the same 100 euros paid {{v:inputs_2022}}, {{v:labour_2022}} and {{v:taxes_2022}}, leaving {{v:profits_2022}} of profit from {{v:va_out_2022}} euros of value added (by coincidence the same figure as 2019’s profit share): {{v:profit_va_2022}}% of it. Profit took less of each euro of sales but more of value added.

This is why the two common measures disagree. When inputs get dearer, a firm that keeps its split of value added between pay and profit sees its margin on sales fall, and one that keeps its margin on sales sees its share of value added rise. The test this page uses holds the split fixed and measures what changes.

## Data and method

All figures come from Eurostat’s national accounts, downloaded on 19 December 2026 and saved as CSV files on this site, with every figure on the page in `table_values.csv`.

- **Annual accounts by industry** (nama_10_a64), 1999 to 2025, current prices, 20 euro countries and Germany, France, Italy, Spain and the Netherlands. The 20 NACE sections add up to the published total in every year.
- **Quarterly national accounts** (namq_10_gdp), seasonally adjusted, to {{v:lastq}}: the deflator split, real GDP and the import deflator.
- **Profit before production subsidies** is value added less pay: gross operating surplus and mixed income plus other taxes less subsidies on production. It is the measure for pricing, because the production subsidies of 2020–22 raised income without touching prices. The headline margin on sales is profit after those taxes and subsidies, over output.
- **Profits’ gain.** For each year and each of the 20 industries, the change in the margin on sales less the change it would have had if profits kept last year’s share of the industry’s value added. That is the change in profits’ share of value added, in points of output; one point of output is about {{v:pt_to_va_2022}} points of value added, and was about €{{v:eur_bn_per_point_2022}}bn in 2022. Industries are weighted by last year’s output. Yearly values are rounded once, and sums over several years add the rounded yearly values.
- **The growth yardstick.** The yearly gain regressed on real GDP growth over the {{v:y_n}} years 2000–2025 outside 2020–23, so the episode does not shape its own prediction; import prices are left out of it, because they are what the rival explanation says matters.

## Findings

{{chart:lead}}

**Profits took more of value added, in 2021 and 2022.** Before production subsidies, profits’ gain was {{v:p_2020}} points of output in 2020, {{v:p_2021}} in 2021 and {{v:p_2022}} in 2022: {{v:cp_2022}} since 2019 (about €{{v:eur_bn_cp_2022}}bn at 2022 output). 2020’s loss is mostly subsidies: net production taxes went from {{v:taxes_2019}}% of output to {{v:taxes_2020}}%. After those taxes and subsidies the gain was {{v:h_2021}} in 2021 and {{v:h_2022}} in 2022, as pandemic support ended.

**2021 looks like the recovery; 2022 does not.** In the yardstick years each point of real GDP growth goes with {{v:y_b}} points of gain (standard error {{v:y_se}}). With growth of {{v:gr_2021_n}}% the yardstick predicts {{v:f_2021}} for 2021, close to the actual {{v:p_2021}}. For 2022, with growth of {{v:gr_2022_n}}%, it predicts {{v:f_2022}}; the actual gain was {{v:p_2022}}, a miss of {{v:u_2022}}, {{v:u_sd_n_2022}} times the yardstick’s typical miss ({{v:g_s}}). No yardstick year missed by as much; the largest was {{v:y_max_fit_miss}} ({{v:y_max_fit_miss_year}}). The 2022 miss is about €{{v:eur_bn_u_2022}}bn. Measured fourth quarter on fourth quarter, 2022’s growth was only {{v:q4_gr_2022}}% and the miss {{v:q4_u_2022}}; adding import prices to the yardstick makes it {{v:yi_u_2022}}.

| Points of output | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---:|---:|---:|---:|---:|---:|
| GDP growth, % | {{v:gr_2020}} | {{v:gr_2021}} | {{v:gr_2022}} | {{v:gr_2023}} | {{v:gr_2024}} | {{v:gr_2025}} |
| Gain | {{v:p_2020}} | {{v:p_2021}} | {{v:p_2022}} | {{v:p_2023}} | {{v:p_2024}} | {{v:p_2025}} |
| Predicted | {{v:f_2020}} | {{v:f_2021}} | {{v:f_2022}} | {{v:f_2023}} | {{v:f_2024}} | {{v:f_2025}} |
| Miss | {{v:u_2020}} | {{v:u_2021}} | {{v:u_2022}} | {{v:u_2023}} | {{v:u_2024}} | {{v:u_2025}} |
| Gain since 2019 | {{v:cp_2020}} | {{v:cp_2021}} | {{v:cp_2022}} | {{v:cp_2023}} | {{v:cp_2024}} | {{v:cp_2025}} |
| Miss since 2019 | {{v:cu_2020}} | {{v:cu_2021}} | {{v:cu_2022}} | {{v:cu_2023}} | {{v:cu_2024}} | {{v:cu_2025}} |

*Profits before production subsidies. Predicted: from that year’s real GDP growth, fitted outside 2020–23. Every year from 2000 is in `table_split_cycle.csv`.*

**Then it went back.** Profits lost {{v:p_2023_abs}} in 2023, {{v:p_2024_abs}} in 2024 and {{v:p_2025_abs}} in 2025, more than growth predicts in 2024 (a miss of {{v:u_2024}}) and 2025 ({{v:u_2025}}). The gain since 2019 fell from {{v:cp_2022}} to {{v:cp_2025}}. The whole-economy figures agree: profits’ share of pay plus profits in the first three quarters of each year was {{v:qs_2019}}% in 2019, {{v:qs_2022}}% in 2022, {{v:qs_2023}}% in 2023 (it peaks a year later because industries’ weights shift), {{v:qs_2025}}% in 2025 and {{v:qs_2026}}% in 2026.

**The same pattern in the five largest economies.** Profits gained in 2022 in each of them, and in four of the five the gain since 2019 was gone by 2025:

| Points of output | 2021 | 2022 | Since 2019, at 2022 | Since 2019, at 2025 |
|---|---:|---:|---:|---:|
| Germany | {{v:cp_DE_2021}} | {{v:cp_DE_2022}} | {{v:cc22_DE}} | {{v:cc25_DE}} |
| France | {{v:cp_FR_2021}} | {{v:cp_FR_2022}} | {{v:cc22_FR}} | {{v:cc25_FR}} |
| Italy | {{v:cp_IT_2021}} | {{v:cp_IT_2022}} | {{v:cc22_IT}} | {{v:cc25_IT}} |
| Spain | {{v:cp_ES_2021}} | {{v:cp_ES_2022}} | {{v:cc22_ES}} | {{v:cc25_ES}} |
| Netherlands | {{v:cp_NL_2021}} | {{v:cp_NL_2022}} | {{v:cc22_NL}} | {{v:cc25_NL}} |
| **Euro area** | **{{v:p_2021}}** | **{{v:p_2022}}** | **{{v:cp_2022}}** | **{{v:cc25_EA20}}** |

*Profits before production subsidies, gain in share of value added. Since 2019 includes 2020’s loss. Every year is in `table_countries_split.csv`.*

Growth does not explain the differences between countries. Germany grew least in 2022 ({{v:cg_DE_2022}}%) but gained most; France gained least and is the one country above its 2019 level in 2025. Across the five countries and the years 2000–2025 ({{v:pn_n}} observations), the growth link is {{v:pn_b_c}} (standard error {{v:pn_se_c}}) allowing for country differences, but {{v:pn_b_cy}} ({{v:pn_se_cy}}) once each year’s common shock is also allowed for. So the euro-area link with growth is a link between years: it describes how profits’ share moves in good and bad years, not why.

{{chart:shares}}

**Margins on sales were lower in 2022 than in 2019.** From 2019 to 2022 inputs’ share of output rose {{v:d_inputs_2019_2022_abs}} points. Labour’s share gave up {{v:d_labour_2019_2022_abs}} and profits’ {{v:d_profits_2019_2022_abs}}. Within industries the headline margin moved {{v:hist_2020}} in 2020, {{v:hist_2021}} in 2021 and {{v:hist_2022}} in 2022: {{v:within_19_22}} over the three years, and between {{v:mx_min_2022}} and {{v:mx_max_2022}} on 18 variants (all in `table_measures.csv`). It moved {{v:hist_2023}} in 2023, the most in 2000–2025, but that is mostly arithmetic: inputs got cheaper, and a constant split of value added alone gives {{v:nl_2023}}.

{{chart:industries}}

**Energy, a subsidy story in 2022.** Energy’s headline margin fell from {{v:m_D_2019}}% to {{v:m_D_2022}}%, but its other taxes less subsidies on production went from {{v:tx_D_EA20_2019}}% of its output to {{v:tx_D_EA20_2022}}%. Before them its margin went from {{v:pre_D_EA20_2019}}% to {{v:pre_D_EA20_2022}}%. A hypothesis, not tested here: support for renewable producers shrinks when wholesale prices rise, so market revenue replaced subsidy.

{{chart:deflator}}

**The deflator view, and 2026.** Per unit of real GDP, profits rose {{v:g_upr_2022}}% in 2022 and unit labour costs {{v:g_ulc_2022}}%. In {{v:lastq}} profits again supplied {{v:q_profit_share_lastq_pct}}% of the deflator’s rise ({{v:q_profits_2026Q3}} of {{v:q_deflator_2026Q3}} points). That is one quarter: over 2026’s first three quarters, profits’ share of pay plus profits ({{v:qs_2026}}%) was below 2025’s.

## The argument

What the data show: margins on sales were lower in 2022 than in 2019; profits’ share of value added rose in 2021, about as the recovery predicts, and again in 2022, by more than growth explains and in each of the five largest economies; by 2025 the gain since 2019 was gone in four of them and in the euro area as a whole.

> **Hypothesis.** In 2022 prices rose ahead of pay. Firms passed on the cost shock quickly, with some room to spare, while pay, set in contracts and wage rounds, followed a year or two later. As pay caught up in 2024–25, profits’ share fell back.

Two readings fit the data less well. **Pure recovery**, in which profits’ share simply followed growth, fits 2021 but misses 2022 by {{v:u_2022}}, and cannot explain why Germany, which grew least, gained most. **A lasting shift to profits**, the strong form of “greedflation”, predicts that the gain stays; it had gone by 2025 everywhere but France.

The hypothesis is close to the account often called sellers’ inflation, in which profits lead first and wages catch up later. The page does not separate firms pricing the shock deliberately from pay simply lagging prices; in these accounts the two look the same. What it adds is the size and the duration: about {{v:u_2022}} points of output (about {{v:u_2022_va}} points of value added) more than growth explains in 2022, reversed within three years.

The test is 2026. Growth in the first three quarters was {{v:gr_2026_ytd}}% and import prices were up {{v:imp_2026_ytd}}%. The yardstick predicts {{v:g_pred_2026}}; a gain of {{v:t6}} or more would mean profits taking a larger share again in a slow year, and has about a {{v:t6_fa_pct}}% chance if the claim is right. In 2000–2025 the gain reached {{v:t6}} in {{v:t6_years_hist}}. A repeat of 2022’s excess would cross the line about {{v:t6_power_pct}}% of the time; an import-price reading (the gain fitted on import prices alone predicts {{v:i_pred_2026}}) about {{v:i_power_pct}}%. So the test is mainly of “temporary”.

## Objections and replies

**“Profits per unit of real GDP rose faster than prices: that is profit-led inflation.”** For 2022 the page agrees that profits took more than growth explains. It disagrees that this was a lasting shift.

**“The yardstick is a correlation.”** It is. Growth is not a cause the page has isolated, and across countries the link vanishes once common year effects are allowed for. The yardstick is used only to say which years were ordinary for profits’ share; 2022 was not.

**“Classical standard errors on 22 yearly points are too small.”** Misses in successive years are correlated ({{v:y_ac}}), so they may understate the uncertainty. The 2022 miss is still larger than any in the yardstick years.

**“Margins on sales widened before 2022.”** Within industries they moved {{v:hist_2020}} in 2020 and {{v:hist_2021}} in 2021, which is why the page says only that they were lower in 2022 than in 2019.

## Limits

- “Before production subsidies” removes other subsidies on production only. Subsidies on products stay inside output at basic prices and are not removed.
- Output includes sales between firms, so margins on sales average over long and short supply chains; the split of value added does not have that problem.
- The sections are broad, and euro-area manufacturing detail is not published in every year.
- Annual data give few points: {{v:y_n}} yardstick years, one episode.
- This page does not compare its results with firm-level studies of markups or with central banks’ published decompositions.
- In real estate, {{v:l68a_share}}% of output in {{v:l68a_year}} was rent that owner-occupiers are deemed to pay themselves.

## Sources

- Eurostat, [National accounts aggregates by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64/default/table), nama_10_a64: P1, P2, B1G, D1, D29X39, B2A3N, current prices, million euro.
- Eurostat, [National accounts employment data by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64_e/default/table), nama_10_a64_e: EMP_DC, SAL_DC, thousand persons.
- Eurostat, [GDP and main components (output, expenditure and income), quarterly](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table), namq_10_gdp: B1GQ, D1, B2A3G, D2X3, P7, seasonally and calendar adjusted.
- Every file, series code and calculation: [data sources for this piece](../../data/profits-or-wages/SOURCES.md).

## Revision history

- 19 December 2026: first draft.

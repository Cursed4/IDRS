---
title: Did profits or wages drive euro-area inflation?
topic: Inflation
standfirst: Counted per unit of output, profits supplied half the rise in domestic prices in 2022. But firms’ margins on sales moved by tenths of a point while dearer inputs took nearly three points more of every hundred euros of sales. Profits’ bigger share came from that arithmetic and from wages falling behind, not from wider margins.
summary: From 2019 to 2022 inputs’ share of euro-area sales rose {{v:d_inputs_2019_2022_abs}} points and labour’s fell {{v:d_labour_2019_2022_abs}}; margins within industries changed by {{v:mx_min_2022}} to {{v:mx_max_2022}} points across 12 measures, and widened a little in 2023 before falling back by 2025.
description: Eurostat’s national accounts by industry show that euro-area firms’ margins on sales barely changed in the 2022 cost shock while inputs took 2.87 points more of sales; profits’ rising share of value added was the arithmetic of dearer inputs and lagging wages. Margins widened modestly in 2023 and were back by 2025.
claim: In the euro area’s cost shock, firms’ margins on sales moved by tenths of a point while inputs took {{v:d_inputs_2019_2022_abs}} points more of sales: profits’ bigger share of value added came from dearer inputs and lagging wages, not wider margins. 2026’s rise in profits per unit of output will likewise not lift margins {{v:t3}} points or more above 2025.
evidence: Margin on sales within industries, 2019 to 2022: **{{v:mx_min_2022}} to {{v:mx_max_2022}} points** across 12 measures (median **{{v:mx_median_2022}}**). Had every industry kept its 2019 margin, profits’ share of value added would have risen **{{v:bm_d_2022}} points**; it rose **{{v:d_profit_va_2019_2022}}**. Yet profits supplied **{{v:a_profits_2022}}** of the GDP deflator’s **{{v:a_deflator_2022}}%** rise in 2022.
objection: Margins did widen, just not at the peak: by 2023 every one of the 12 measures was up on 2019, by **{{v:mx_min_2023}} to {{v:mx_max_2023}} points**, and in market industries with self-employed pay imputed the rise had come by 2022 ({{v:mx_after_imputed_market_no_energy_22}}).
reply: A widening of a few tenths of a point of sales, against an input shock of {{v:d_inputs_2019_2022_abs}} points, came after costs peaked and was gone by 2025: {{v:mx_min_2025}} to {{v:mx_max_2025}} points against 2019.
disproof: Eurostat’s first annual accounts by industry for 2026 (due during 2027) show the margin on sales within industries up **{{v:t3}} points or more** on 2025 (headline measure, previous-year weights): seen in {{v:t3_n_above}} of {{v:test_n_hist}} years since 2000 ({{v:t3_years}}) and in none of the {{v:tx_imp2_n}} years when import prices rose 2% or more.
disproof_short: The 2026 annual accounts by industry (due 2027) showing the euro-area margin on sales within industries up 0.30 points or more on 2025.
questions: Did greedflation happen in the euro area? | Why did profits rise in 2022 if margins did not?
status: draft
published: 2026-12-19
run: 52
---

## The short answer

Counted the usual way, per unit of real output, profits supplied about half the rise in the euro area’s domestic prices in 2022 and 2023. The GDP deflator, the price of what the economy itself produces, rose {{v:a_deflator_2022}}% in 2022; profits contributed {{v:a_profits_2022}} points, labour costs {{v:a_labour_2022}} and taxes {{v:a_taxes_2022}} (the rounded parts add up to {{v:a_sumparts_2022}}). In the {{v:lastq_words}} profits again supplied {{v:q_profits_2026Q3}} of {{v:q_deflator_2026Q3}} points.

That count cannot tell a firm that raised its margin from one that kept its margin on a bigger bill. Measured against whole sales, the shock looks different. From 2019 to 2022, intermediate inputs (energy, materials, bought-in services) took {{v:d_inputs_2019_2022_abs}} points more of every hundred euros of output. Labour’s share fell {{v:d_labour_2019_2022_abs}} points. Firms’ margins, industry by industry, moved between {{v:mx_min_2022}} and {{v:mx_max_2022}} points depending on how profit is measured. Had every industry simply kept its 2019 margin, profits’ share of value added would have risen more than it did.

So profits did far better than wages, but not by widening margins. Margins did widen a little in 2023, after costs peaked, and were back near their 2019 level by 2025.

## Background

A firm’s sales pay for its inputs, its staff, taxes on production (less subsidies), and what is left, its gross profit. Value added is sales less inputs. In 2019 every 100 euros of euro-area output paid {{v:inputs_2019}} for inputs, {{v:labour_2019}} for labour and {{v:taxes_2019}} in net production taxes, leaving {{v:profits_2019}} of profit: {{v:profit_va_2019}}% of value added. In 2022 the same 100 euros paid {{v:inputs_2022}}, {{v:labour_2022}} and {{v:taxes_2022}}, leaving {{v:profits_2022}}. Profit took less of each euro of sales, yet {{v:profit_va_2022}}% of value added, because value added had shrunk to {{v:va_out_2022}} of the 100.

That is why the standard split of the GDP deflator, which runs on value added, can show profits “leading” inflation with no change in margins. The margin on sales separates the two. In national-accounts terms, profit here is gross operating surplus plus the mixed income of the self-employed, sales are output at basic prices (what producers receive), and a within-industry change holds each industry’s share of output fixed so that a shift between industries does not count.

## Data and method

All figures come from Eurostat’s national accounts, downloaded on 19 December 2026 and saved as CSV files on this site.

- **Annual accounts by industry** (nama_10_a64), 1999 to 2025, current prices, for the 20 euro countries and for Germany, France, Italy, Spain and the Netherlands: output, intermediate consumption, gross value added, compensation of employees (wages and employers’ contributions), other taxes less subsidies on production, and net operating surplus. The 20 NACE sections add up to the published total in every year.
- **Quarterly national accounts** (namq_10_gdp), seasonally adjusted, to {{v:lastq}}, for the deflator split and import prices.
- **Twelve measures.** The headline margin is profit after other taxes and subsidies on production, over output. Because subsidies swung sharply in 2020–22, the same change is also computed before them; with an imputed wage for the self-employed (their number times pay per employee in the same industry); and for all industries, without energy, and for market industries without energy (leaving out real estate, the public services and households as employers, reweighted).
- **Weights.** 2019 to a later year uses 2019 output weights; single years use the previous year’s. Totals are summed unrounded and rounded once.
- **Base year.** 2019, before pandemic support: in 2021 net production taxes were {{v:taxes_2021}}% of output against {{v:taxes_2019}}% in 2019, which swelled operating surplus.

## Findings

{{chart:deflator}}

**On value added, profits led.** The deflator rose {{v:a_deflator_2022}}% in 2022 and {{v:a_deflator_2023}}% in 2023. Profits per unit of real output rose {{v:g_upr_2022}}% and {{v:g_upr_2023}}%; labour costs per unit {{v:g_ulc_2022}}% and {{v:g_ulc_2023}}%. Profits’ share of value added went from {{v:profit_va_2019}}% in 2019 to {{v:profit_va_2022}}% in 2022.

**On sales, the change was small.** In the lead chart, inputs’ share of output went from {{v:inputs_2019}}% to {{v:inputs_2022}}% between 2019 and 2022. Labour’s share gave up {{v:d_labour_2019_2022_abs}} points ({{v:labour_part_2022_pct}}% of the inputs’ rise) and the margin on sales {{v:d_profits_2019_2022_abs}}, to {{v:profits_2022}}%, the lowest in the series from {{v:first_year}}. That low is mostly composition: real estate, a high-margin industry, shrank from {{v:w_L_2019}}% to {{v:w_L_2022}}% of output, which alone took {{v:btw_L_abs}} points off the average (all shifts between industries together: {{v:btw_total}}). Within industries, the measures range as follows:

| Change in margin on sales since 2019, points | to 2022 | to 2023 | to 2025 |
|---|---:|---:|---:|
| After subsidies (headline), all industries | {{v:mx_after_all_22}} | {{v:mx_after_all_23}} | {{v:mx_after_all_25}} |
| After subsidies, without energy | {{v:mx_after_no_energy_22}} | {{v:mx_after_no_energy_23}} | {{v:mx_after_no_energy_25}} |
| After subsidies, market industries without energy | {{v:mx_after_market_no_energy_22}} | {{v:mx_after_market_no_energy_23}} | {{v:mx_after_market_no_energy_25}} |
| Self-employed pay imputed, all industries | {{v:mx_after_imputed_all_22}} | {{v:mx_after_imputed_all_23}} | {{v:mx_after_imputed_all_25}} |
| Self-employed pay imputed, market without energy | {{v:mx_after_imputed_market_no_energy_22}} | {{v:mx_after_imputed_market_no_energy_23}} | {{v:mx_after_imputed_market_no_energy_25}} |
| Before subsidies, all industries | {{v:mx_before_all_22}} | {{v:mx_before_all_23}} | {{v:mx_before_all_25}} |
| Before subsidies, without energy | {{v:mx_before_no_energy_22}} | {{v:mx_before_no_energy_23}} | {{v:mx_before_no_energy_25}} |
| Before subsidies, market without energy | {{v:mx_before_market_no_energy_22}} | {{v:mx_before_market_no_energy_23}} | {{v:mx_before_market_no_energy_25}} |
| All 12 measures, lowest to highest | {{v:mx_min_2022}} to {{v:mx_max_2022}} | {{v:mx_min_2023}} to {{v:mx_max_2023}} | {{v:mx_min_2025}} to {{v:mx_max_2025}} |

*Rows with self-employed pay imputed are after subsidies. The other four of the 12 measures are in the data file. Market industries leave out real estate, public services and households as employers.*

To 2022, {{v:mx_pos_2022}} of the 12 measures rose and the median change is {{v:mx_median_2022}}. The measures that rise are those that impute a wage to the self-employed in market industries such as trade and transport. By 2023 all 12 were up; by 2025, {{v:mx_pos_2025}} were above 2019, none by more than {{v:mx_max_2025}}.

{{chart:benchmark}}

**The mechanical benchmark.** Hold each industry’s 2019 margin on sales and let its output and value added take their actual values. Profits’ share of value added would then have been {{v:bm_2022}}% in 2022, a change of {{v:bm_d_2022}} points on 2019; it was {{v:profit_va_2022}}%, a change of {{v:d_profit_va_2019_2022}}. The whole rise is the arithmetic of dearer inputs, with room to spare. In 2021 and 2023 the actual share was {{v:bm_gap_2021}} and {{v:bm_gap_2023}} points above the benchmark: those are the years margins were wider.

{{chart:industries}}

**Energy was a subsidy story.** On the headline measure energy’s margin fell from {{v:m_D_2019}}% to {{v:m_D_2022}}%, supplying {{v:c1922_D}} of the {{v:within_19_22}} change. But its other taxes less subsidies on production went from {{v:tx_D_EA20_2019}}% of its output to {{v:tx_D_EA20_2022}}% (in Germany from {{v:tx_D_DE_2019}}% to {{v:tx_D_DE_2022}}%). The accounts do not say which payments these were. Before those taxes and subsidies, energy’s margin went from {{v:pre_D_EA20_2019}}% to {{v:pre_D_EA20_2022}}%, a contribution of only {{v:c1922_D_pre}}; Germany’s rose ({{v:pre_D_DE_2019}}% to {{v:pre_D_DE_2022}}%) and France’s fell ({{v:pre_D_FR_2019}}% to {{v:pre_D_FR_2022}}%).

**Refining, where the rival view would look.** Coke and refined petroleum is not published separately for the euro area. In the countries checked its margin rose from 2019 to 2022 in Italy ({{v:m_IT_C19_2019}}% to {{v:m_IT_C19_2022}}%), Spain ({{v:m_ES_C19_2019}}% to {{v:m_ES_C19_2022}}%) and the Netherlands ({{v:m_NL_C19_2019}}% to {{v:m_NL_C19_2022}}%), and fell in Germany ({{v:m_DE_C19_2019}}% to {{v:m_DE_C19_2022}}%) and France ({{v:m_FR_C19_2019}}% to {{v:m_FR_C19_2022}}%). It is a small industry; within manufacturing these moves are averaged in.

**2023 and after.** As import prices fell {{v:a_imports_2023_abs}}%, the headline margin within industries rose {{v:within_22_23}} points, the largest yearly rise since 2000; {{v:top3_22_23}} supplied {{v:top3_22_23_sum}} between them. By 2025 it was {{v:within_19_25}} against 2019, and labour’s share of output was back to {{v:labour_2025}}%.

{{chart:years}}

**Across {{v:test_n_hist}} years.** The yearly change has a standard deviation of {{v:hist_sd}} points. It reached +{{v:t3}} or more only in {{v:t3_years}}. In the {{v:tx_imp2_n}} years when import prices rose 2% or more, the largest rise was {{v:imp2_max_all}} ({{v:imp2_max_all_year}}). A 10% rise in import prices goes with {{v:reg_b_imp10}} points the same year (standard error {{v:reg_se_imp10}}), but only {{v:reg_ex_b_imp10}} (standard error {{v:reg_ex_se_imp10}}) without 2022–23: most of the evidence is one episode.

**Five countries**, headline measure, 2019 to 2022:

| | Margin, 2019 | 2022 | Change | Within industries | Profit share of value added (pts) |
|---|---:|---:|---:|---:|---:|
| Germany | {{v:cty_m_DE_2019}}% | {{v:cty_m_DE_2022}}% | {{v:cty_dm_DE}} | {{v:cty_within_DE}} | {{v:cty_dv_DE}} |
| France | {{v:cty_m_FR_2019}}% | {{v:cty_m_FR_2022}}% | {{v:cty_dm_FR}} | {{v:cty_within_FR}} | {{v:cty_dv_FR}} |
| Italy | {{v:cty_m_IT_2019}}% | {{v:cty_m_IT_2022}}% | {{v:cty_dm_IT}} | {{v:cty_within_IT}} | {{v:cty_dv_IT}} |
| Spain | {{v:cty_m_ES_2019}}% | {{v:cty_m_ES_2022}}% | {{v:cty_dm_ES}} | {{v:cty_within_ES}} | {{v:cty_dv_ES}} |
| Netherlands | {{v:cty_m_NL_2019}}% | {{v:cty_m_NL_2022}}% | {{v:cty_dm_NL}} | {{v:cty_within_NL}} | {{v:cty_dv_NL}} |
| **Euro area** | **{{v:cty_m_EA20_2019}}%** | **{{v:cty_m_EA20_2022}}%** | **{{v:cty_dm_EA20}}** | **{{v:within_19_22}}** | **{{v:cty_dv_EA20}}** |

The Netherlands stands out: its mining and quarrying industry, which includes gas extraction, went from a {{v:m_NL_B_2019}}% margin to {{v:m_NL_B_2022}}%.

## The argument

The data show two things that look contradictory and are not. Per unit of real output, profits rose faster than prices in 2022 and on that count led inflation. As a share of sales, they barely moved. Both are true because inputs became a much larger part of sales.

> **Hypothesis.** In a cost shock, euro-area firms pass dearer inputs on in proportion, so their margin on sales stays roughly where it was; wages, mostly set in advance, do not keep up. Profits’ share of value added rises as arithmetic. Any widening of margins comes later, is small and fades.

The rival is that firms used the shock to raise margins. On the timing it predicts, margins widen as costs jump; in 2022 the median measure was unchanged and the benchmark shows profits’ share of value added rising less than constant margins imply. The rival does better on 2023, when every measure was up, and in market industries with self-employed pay imputed ({{v:mx_after_imputed_market_no_energy_22}} by 2022). On size it does worse: a few tenths of a point of sales, against {{v:d_inputs_2019_2022_abs}} points taken by inputs, gone by 2025.

What the data cannot show is intent, or whether firms could have absorbed more of the shock. Proportional pass-through protected profits and left wages behind; if that is what “sellers’ inflation” means, the data support it.

The same reading applies to 2026. Import prices in the first {{v:n_q26}} quarters were {{v:imp_2026_ytd}}% above a year earlier ({{v:q_imports_2026Q3}}% in the third quarter), when profits supplied {{v:q_profit_share_lastq_pct}}% of the deflator’s rise. The hypothesis says 2026 margins within industries will not rise {{v:t3}} points or more above 2025; the import-price regression forecasts {{v:pred_2026}}, with a typical error of {{v:resid_sd}}.

## Objections and replies

**“Profits kept pace and wages did not: that is profit-led inflation.”** On the split of income, yes: labour’s share of sales fell {{v:d_labour_2019_2022_abs}} points, profits’ {{v:d_profits_2019_2022_abs}}. The question this page answers is narrower: did firms raise their margins over costs? In 2022, not measurably.

**“Margins widened in 2021 and 2023.”** In 2021 the headline change was {{v:imp2_max_all}} ({{v:tx_2021}} without energy). In 2023 they rose {{v:within_22_23}} within industries. Both are small against the input shock and neither lasted.

**“The answer depends on the measure.”** It does, for 2022, which is why the page shows all twelve. None of them shows a widening by 2022 larger than {{v:mx_max_2022}} points, and by 2025 the range is {{v:mx_min_2025}} to {{v:mx_max_2025}}.

## Limits

- Output includes sales between firms, so the margin is an average over long and short supply chains.
- The sections are broad; manufacturing’s detail is not published for the euro area in every year.
- Gross profit includes depreciation. Net of it the margin went from {{v:net_2019}}% to {{v:net_2022}}%; depreciation was {{v:cfc_2019}}% of output in 2019 and {{v:cfc_2022}}% in 2022.
- The test rests heavily on 2022–23 and does not compare its results with firm-level studies of markups.
- In real estate, {{v:l68a_share}}% of output in {{v:l68a_year}} was rent that owner-occupiers are deemed to pay themselves.

## Sources

- Eurostat, [National accounts aggregates by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64/default/table), nama_10_a64: P1, P2, B1G, D1, D29X39, B2A3N, current prices, million euro.
- Eurostat, [National accounts employment data by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64_e/default/table), nama_10_a64_e: EMP_DC, SAL_DC, thousand persons.
- Eurostat, [GDP and main components (output, expenditure and income), quarterly](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table), namq_10_gdp: B1GQ, D1, B2A3G, D2X3, P3, P7, seasonally and calendar adjusted.
- Every file, series code and calculation: [data sources for this piece](../../data/profits-or-wages/SOURCES.md).

## Revision history

- 19 December 2026: first draft.

---
title: Did profits or wages drive euro-area inflation?
topic: Inflation
standfirst: Counted per unit of real GDP, profits supplied half the rise in domestic prices in 2022. But margins on sales did not widen while costs rose: dearer inputs took nearly three points more of every hundred euros of sales, and wages bore most of it. Margins widened afterwards, in 2023, by more than in any year since 2000, and that is where the case against firms lies.
summary: From 2019 to 2022 inputs’ share of euro-area sales rose {{v:d_inputs_2019_2022_abs}} points and labour’s fell {{v:d_labour_2019_2022_abs}}, while margins within industries moved {{v:within_19_22}} on the headline measure; in 2023, as import prices fell, margins rose {{v:within_22_23}}, the most since 2000.
description: Eurostat’s national accounts by industry show that euro-area margins on sales did not widen during the 2022 cost shock, when inputs took 2.87 points more of sales and wages bore most of it, but widened by a record amount in 2023 as import prices fell, before easing by 2025.
claim: Euro-area margins on sales move against input costs: they narrow when import prices rise and widen when they fall. 2022–23 followed that pattern, with no widening while costs rose and a record widening once they fell. So 2026’s rise in import prices will not widen margins.
evidence: In the {{v:imp2_n}} years since 2000 when import prices rose 2% or more, the headline margin within industries changed by **{{v:rise2_mean}} points** on average and never rose 0.15 or more; in {{v:fallx_n}} years of falling import prices outside 2009, by **{{v:fallx_mean}}**. 2022: **{{v:hist_2022}}**; 2023: **{{v:hist_2023}}**.
objection: The 2023 widening is too big to be lag: **{{v:hist_2023}} points**, against **{{v:hist_2015}}** in 2015 when import prices fell about as much ({{v:imp_2015}}%). Firms raised prices with costs and did not cut them when costs fell, which is the asymmetric form of sellers’ inflation.
reply: The page accepts that 2023 is the best evidence for it. But the widening was partly reversed by 2025 ({{v:within_19_25}} within industries against 2019), which a lasting gain in pricing power would not show, and the asymmetric view must also explain 2015.
disproof: Eurostat’s first annual accounts by industry for 2026 (due during 2027) show the headline margin on sales within industries up **{{v:t4}} points or more** on 2025: not seen in any of the {{v:imp2_n}} years since 2000 when import prices rose 2% or more; about a {{v:p_false_alarm_pct}}% chance on the page’s regression if the claim is right.
disproof_short: The 2026 annual accounts by industry (due 2027) showing the euro-area margin on sales within industries up 0.15 points or more on 2025.
questions: Did greedflation happen in the euro area? | Why did profits rise in 2022 if margins did not?
status: draft
published: 2026-12-19
run: 52
---

## The short answer

Counted the usual way, per unit of real GDP, profits supplied about half the rise in the euro area’s domestic prices in 2022 and 2023. The GDP deflator, the price of what the economy itself produces, rose {{v:a_deflator_2022}}% in 2022; per unit of real GDP, profits contributed {{v:a_profits_2022}} points, labour costs {{v:a_labour_2022}} and taxes {{v:a_taxes_2022}} (the rounded parts add up to {{v:a_sumparts_2022}}). That split is an accounting identity: it says where the money went, not what caused the inflation, and it cannot tell a firm that raised its margin from one that kept its margin on a bigger bill.

Measured against whole sales, the shock looks different. From 2019 to 2022, intermediate inputs took {{v:d_inputs_2019_2022_abs}} points more of every hundred euros of output and labour’s share fell {{v:d_labour_2019_2022_abs}}. Margins within industries moved {{v:within_19_22}} on the headline measure, and between {{v:mx_min_2022}} and {{v:mx_max_2022}} on 18 measures. Then in 2023, as import prices fell, margins rose {{v:within_22_23}} points in one year, the most since 2000, before easing by 2025.

## Background

A firm’s sales pay for its inputs, its staff, taxes on production (less subsidies), and what is left, its gross profit. Value added is sales less inputs. In 2019 every 100 euros of euro-area output paid {{v:inputs_2019}} for inputs, {{v:labour_2019}} for labour and {{v:taxes_2019}} in net production taxes, leaving {{v:profits_2019}} of profit (the parts are rounded): {{v:profit_va_2019}}% of value added. In 2022 the same 100 euros paid {{v:inputs_2022}}, {{v:labour_2022}} and {{v:taxes_2022}}, leaving {{v:profits_2022}}. Profit took less of each euro of sales, yet a larger share of value added, {{v:profit_va_2022}}%, because value added had shrunk to {{v:va_out_2022}} euros of every 100.

The deflator split runs on value added: the price of a unit of real GDP equals wages plus profits plus taxes per unit, so each part’s growth, weighted by its share, adds up to the deflator’s change. It can show profits “leading” inflation with no change in margins. The margin on sales separates the two. A constant percentage margin is what a firm adding a fixed markup to its costs shows; a firm passing on costs euro for euro, keeping profit per unit fixed, would see its percentage margin fall, so against that benchmark holding the margin is itself a gain.

In the national accounts, profit here is gross operating surplus plus the mixed income of the self-employed, sales are output at basic prices (what producers receive, before taxes on products), and a within-industry change holds each industry’s share of output fixed, so that a shift between industries does not count. One point of euro-area output was about €{{v:eur_bn_per_point_2022}}bn in 2022.

## Data and method

All figures come from Eurostat’s national accounts, downloaded on 19 December 2026 and saved as CSV files on this site, with every figure on the page in `table_values.csv`.

- **Annual accounts by industry** (nama_10_a64), 1999 to 2025, current prices, for the 20 euro countries and for Germany, France, Italy, Spain and the Netherlands: output, intermediate consumption, gross value added, compensation of employees, other taxes less subsidies on production, and net operating surplus. The 20 NACE sections add up to the published total in every year.
- **Quarterly national accounts** (namq_10_gdp), seasonally adjusted, to {{v:lastq}}, for the deflator split and the import deflator (all imports, including trade between member countries).
- **Eighteen measures.** The headline margin is profit after other taxes and subsidies on production, over output. Because subsidies swung sharply in 2020–22 and the self-employed’s income is partly pay, the change is also computed before those taxes and subsidies, net of depreciation, and with an imputed wage for the self-employed (their number times pay per employee in the same industry); each for all industries, without energy, and for market industries without energy (leaving out real estate, the public services and households as employers), reweighted to the industries kept.
- **Weights.** 2019 to a later year uses 2019 output weights; single years use the previous year’s. Totals are summed unrounded and rounded once.
- **Base year.** 2019, before pandemic support: in 2021 net production taxes were {{v:taxes_2021}}% of output against {{v:taxes_2019}}% in 2019, which swelled operating surplus. From each base year 2010 to 2019, the headline change to 2022 within industries is negative ({{v:rob10_gross_lo}} to {{v:rob10_gross_hi}}).

## Findings

{{chart:deflator}}

**On value added, profits led.** Profits per unit of real GDP rose {{v:g_upr_2022}}% in 2022 and {{v:g_upr_2023}}% in 2023; labour costs per unit {{v:g_ulc_2022}}% and {{v:g_ulc_2023}}%. Profits’ share of value added went from {{v:profit_va_2019}}% in 2019 to {{v:profit_va_2022}}% in 2022.

**On sales, not while costs rose.** In the lead chart, inputs’ share of output went from {{v:inputs_2019}}% to {{v:inputs_2022}}% between 2019 and 2022. Labour’s share gave up {{v:d_labour_2019_2022_abs}} points ({{v:labour_part_2022_pct}}% of the inputs’ rise): with margins steady, the other shares must absorb dearer inputs, so this is arithmetic as much as behaviour. The margin on sales fell {{v:d_profits_2019_2022_abs}}, to {{v:profits_2022}}%, the lowest in the series from {{v:first_year}}, but mostly through composition: shifts between industries took {{v:btw_total}} points off it, chiefly real estate, a high-margin industry, shrinking from {{v:w_L_2019}}% to {{v:w_L_2022}}% of output.

Within industries, the change from 2019 to 2022 on each measure:

| Points, 2019 to 2022 | All | No energy | Market, no energy |
|---|---:|---:|---:|
| Headline | {{v:mx_after_all_22}} | {{v:mx_after_no_energy_22}} | {{v:mx_after_market_no_energy_22}} |
| Headline, imputed pay | {{v:mx_after_imputed_all_22}} | {{v:mx_after_imputed_no_energy_22}} | {{v:mx_after_imputed_market_no_energy_22}} |
| Before subsidies | {{v:mx_before_all_22}} | {{v:mx_before_no_energy_22}} | {{v:mx_before_market_no_energy_22}} |
| Before subsidies, imputed pay | {{v:mx_before_imputed_all_22}} | {{v:mx_before_imputed_no_energy_22}} | {{v:mx_before_imputed_market_no_energy_22}} |
| Net of depreciation | {{v:mx_net_all_22}} | {{v:mx_net_no_energy_22}} | {{v:mx_net_market_no_energy_22}} |
| Net, imputed pay | {{v:mx_net_imputed_all_22}} | {{v:mx_net_imputed_no_energy_22}} | {{v:mx_net_imputed_market_no_energy_22}} |

*Market: without real estate, public services and households as employers. Changes to 2023 and 2025 are in the data file.*

{{v:mx_pos_2022}} of the 18 rose to 2022; {{v:mx_rise_impute_n}} of those {{v:mx_pos_2022}} impute a wage to the self-employed, whose imputed pay follows employees’ pay, which lagged. The largest, {{v:mx_net_imputed_market_no_energy_22}}, is in market industries net of depreciation with imputed pay. By 2023, {{v:mx_pos_2023}} of 18 were up on 2019 ({{v:mx_min_2023}} to {{v:mx_max_2023}}); by 2025 the range was {{v:mx_min_2025}} to {{v:mx_max_2025}}, with {{v:mx_pos_2025}} above zero.

{{chart:benchmark}}

**The same result in value-added terms.** Hold each industry’s 2019 margin on sales and let its output and value added take their actual values: profits’ share of value added would have been {{v:bm_2022}}% in 2022, a change of {{v:bm_d_2022}} points on 2019; it was {{v:profit_va_2022}}%, a change of {{v:d_profit_va_2019_2022}}. This restates the within-industry change rather than adding evidence: the whole rise in profits’ share is what constant margins on dearer inputs produce. The actual share ran {{v:bm_gap_2021}} points above the benchmark in 2021, but that was subsidies (before them, margins within industries were {{v:pre_all_19_21}} on 2019); in 2023, {{v:bm_gap_2023}} above, and that was wider margins.

{{chart:industries}}

**Energy, a subsidy story in 2022.** Energy’s margin fell from {{v:m_D_2019}}% to {{v:m_D_2022}}% on the headline measure, but its other taxes less subsidies on production went from {{v:tx_D_EA20_2019}}% of its output to {{v:tx_D_EA20_2022}}% (in Germany from {{v:tx_D_DE_2019}}% to {{v:tx_D_DE_2022}}%). Before them, its margin went from {{v:pre_D_EA20_2019}}% to {{v:pre_D_EA20_2022}}%, and Germany’s rose ({{v:pre_D_DE_2019}}% to {{v:pre_D_DE_2022}}%). A hypothesis, not tested here: support for renewable producers shrinks when wholesale prices rise, so market revenue replaced subsidy. Before subsidies, energy’s margin did widen in 2023, to {{v:pre_D_EA20_2023}}%.

**Refining.** Coke and refined petroleum is not published separately for the euro area. Its margin rose from 2019 to 2022 in Italy ({{v:m_IT_C19_2019}}% to {{v:m_IT_C19_2022}}%), Spain ({{v:m_ES_C19_2019}}% to {{v:m_ES_C19_2022}}%) and the Netherlands ({{v:m_NL_C19_2019}}% to {{v:m_NL_C19_2022}}%), and fell in Germany ({{v:m_DE_C19_2019}}% to {{v:m_DE_C19_2022}}%) and France ({{v:m_FR_C19_2019}}% to {{v:m_FR_C19_2022}}%).

{{chart:years}}

**Margins move against import prices.** In the {{v:imp2_n}} years since 2000 when import prices rose 2% or more, the headline margin within industries fell in {{v:rise2_below0_n}} and changed by {{v:rise2_mean}} points on average; the largest rise was {{v:imp2_max_all}} ({{v:imp2_max_all_year}}). In the {{v:fallx_n}} years when import prices fell, leaving out the 2009 recession ({{v:fall_2009}}), it rose in {{v:fallx_pos_n}} and changed by {{v:fallx_mean}} on average ({{v:fallx_mean_ex23}} without 2023). Prices follow costs with a lag, both ways. Across all years a 10% rise in import prices goes with {{v:reg_b_imp10}} points the same year (standard error {{v:reg_se_imp10}}); without 2022–23 the same-year effect is {{v:reg_ex_b_imp10}} (standard error {{v:reg_ex_se_imp10}}) and the next-year effect {{v:reg_ex_b_lag10}} (standard error {{v:reg_ex_se_lag10}}): outside this episode the link is weak.

**2023 was large even so.** Margins rose {{v:hist_2023}} in 2023 as import prices fell {{v:a_imports_2023_abs}}%, against {{v:hist_2015}} in 2015 when they fell {{v:imp_2015_abs}}%. Energy, real estate and manufacturing supplied {{v:top3_22_23_sum}} of it. By 2025 the headline margin within industries stood {{v:within_19_25}} against 2019, and labour’s share of output had recovered to {{v:labour_2025}}% ({{v:labour_2019}}% in 2019).

**Five countries**, headline measure, 2019 to 2022:

| | Margin 2019 | Margin 2022 | Change | Within | VA share, change |
|---|---:|---:|---:|---:|---:|
| Germany | {{v:cty_m_DE_2019}}% | {{v:cty_m_DE_2022}}% | {{v:cty_dm_DE}} | {{v:cty_within_DE}} | {{v:cty_dv_DE}} |
| France | {{v:cty_m_FR_2019}}% | {{v:cty_m_FR_2022}}% | {{v:cty_dm_FR}} | {{v:cty_within_FR}} | {{v:cty_dv_FR}} |
| Italy | {{v:cty_m_IT_2019}}% | {{v:cty_m_IT_2022}}% | {{v:cty_dm_IT}} | {{v:cty_within_IT}} | {{v:cty_dv_IT}} |
| Spain | {{v:cty_m_ES_2019}}% | {{v:cty_m_ES_2022}}% | {{v:cty_dm_ES}} | {{v:cty_within_ES}} | {{v:cty_dv_ES}} |
| Netherlands | {{v:cty_m_NL_2019}}% | {{v:cty_m_NL_2022}}% | {{v:cty_dm_NL}} | {{v:cty_within_NL}} | {{v:cty_dv_NL}} |
| **Euro area** | **{{v:cty_m_EA20_2019}}%** | **{{v:cty_m_EA20_2022}}%** | **{{v:cty_dm_EA20}}** | **{{v:within_19_22}}** | **{{v:cty_dv_EA20}}** |

*Changes in percentage points. Within: within industries. VA share: profits’ share of value added.*

The Netherlands stands out: its mining and quarrying industry, which includes gas extraction, went from a {{v:m_NL_B_2019}}% margin to {{v:m_NL_B_2022}}%.

## The argument

Per unit of real GDP, profits rose faster than prices in 2022 and on that count led inflation. As a share of sales they did not rise while costs were climbing. Both are true because inputs became a much larger part of sales, and wages, not margins, gave way.

> **Hypothesis.** Euro-area firms price off their costs with a lag. When input costs jump, margins on sales are squeezed or hold, and wages absorb most of the rise in inputs’ share; when costs fall, prices lag again and margins widen. Profits’ larger share of value added in 2022 was the arithmetic of steady margins on dearer inputs.

There are two rivals. The first, that firms used the cost shock to widen margins, predicts a widening while costs rise: the headline measure fell in 2022 and, in years of import-price rises since 2000, never rose 0.15 or more. The second, asymmetric pass-through, says firms raise prices with costs but cut them slowly, so margins widen once costs fall and stay wide. It fits 2023 well, and the size of the 2023 rise, well above 2015’s, is its best evidence. Against it: margins eased by 2025, and the lag account also explains 2015 and the other years of falling import prices.

What the accounts cannot show is intent, or why wages lagged: with margins steady, labour’s share of sales had to fall. If “sellers’ inflation” means firms passing on costs in full while wages lag, the data support it.

The test is for 2026. Import prices in the first {{v:n_q26}} quarters were {{v:imp_2026_ytd}}% above a year earlier ({{v:q_imports_2026Q3}}% in the third quarter), a mild rise like 2005 or 2006. The hypothesis predicts no widening; the import-price regression, taking the first three quarters’ rise for the year, gives {{v:pred_2026}} (residual standard error {{v:resid_sd}}), so the {{v:t4}}-point line would be crossed by chance about {{v:p_false_alarm_pct}}% of the time if the hypothesis is right. The first rival predicts a widening. A later test of the second is the first year import prices fall by 2% or more: the hypothesis says margins widen then and ease within two years.

## Objections and replies

**“Profits kept pace and wages did not: that is profit-led inflation.”** On the split of income, yes: labour’s share of sales fell {{v:d_labour_2019_2022_abs}} points, profits’ {{v:d_profits_2019_2022_abs}}. The question this page answers is narrower: did firms raise their percentage margins while costs rose? On the headline measure, no.

**“The answer depends on the measure.”** For 2022 it does: {{v:mx_pos_2022}} of 18 measures rose, most of them by imputing pay to the self-employed. That is why all are shown. By 2023 nearly all were up, which the page counts as the strongest evidence against itself.

**“Margins widened in 2021.”** On the headline measure they were {{v:after_all_19_21}} above 2019 in 2021, but before subsidies {{v:pre_all_19_21}}: that gap was pandemic support, not pricing.

## Limits

- Output includes sales between firms, so the margin is an average over long and short supply chains, and inputs include other euro-area firms’ margins.
- The sections are broad; manufacturing’s detail is not published for the euro area in every year.
- The import deflator covers all imports, including trade between euro countries and imports of finished goods; it is a proxy for input costs.
- Most of the evidence is one episode, and this page does not compare its results with firm-level studies of markups or with central banks’ published decompositions.
- In real estate, {{v:l68a_share}}% of output in {{v:l68a_year}} was rent that owner-occupiers are deemed to pay themselves.

## Sources

- Eurostat, [National accounts aggregates by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64/default/table), nama_10_a64: P1, P2, B1G, D1, D29X39, B2A3N, current prices, million euro.
- Eurostat, [National accounts employment data by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64_e/default/table), nama_10_a64_e: EMP_DC, SAL_DC, thousand persons.
- Eurostat, [GDP and main components (output, expenditure and income), quarterly](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table), namq_10_gdp: B1GQ, D1, B2A3G, D2X3, P3, P7, seasonally and calendar adjusted.
- Every file, series code and calculation: [data sources for this piece](../../data/profits-or-wages/SOURCES.md).

## Revision history

- 19 December 2026: first draft.

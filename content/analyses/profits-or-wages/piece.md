---
title: Did profits or wages drive euro-area inflation?
topic: Inflation
standfirst: Counted per unit of real GDP, profits supplied half the rise in domestic prices in 2022. But firms’ margins on sales moved by tenths of a point while dearer inputs took nearly three points more of every hundred euros of sales. Profits’ bigger share came from that arithmetic, with wages falling behind, not from wider margins.
summary: From 2019 to 2022 inputs’ share of euro-area sales rose {{v:d_inputs_2019_2022_abs}} points and labour’s fell {{v:d_labour_2019_2022_abs}}; margins within industries changed by {{v:mx_min_2022}} to {{v:mx_max_2022}} points across 12 measures, and widened a little in 2023 before falling back by 2025.
description: Eurostat’s national accounts by industry show that euro-area firms’ margins on sales barely changed in the 2022 cost shock while inputs took 2.87 points more of sales; profits’ rising share of value added was the arithmetic of dearer inputs and lagging wages. Margins widened modestly in 2023 and were back by 2025.
claim: When input costs jump, euro-area firms keep their percentage margin on sales roughly unchanged and pass dearer inputs on in proportion; profits’ bigger share of value added is that arithmetic, with wages behind. 2026’s rise in import prices will not widen margins either.
evidence: Within industries, 2019 to 2022, the margin on sales changed by **{{v:mx_min_2022}} to {{v:mx_max_2022}} points** across 12 measures; on the headline measure **{{v:within_19_22}}**. Meanwhile inputs’ share of sales rose **{{v:d_inputs_2019_2022}}** (imports’ **{{v:imp_out_d}}**) and labour’s fell **{{v:d_labour_2019_2022_abs}}**. Profits still supplied **{{v:a_profits_2022}}** of the GDP deflator’s **{{v:a_deflator_2022}}%** rise in 2022.
objection: Margins did widen, just not at the peak: by 2023 all 12 measures were up on 2019, by **{{v:mx_min_2023}} to {{v:mx_max_2023}} points**, and in market industries with self-employed pay imputed the rise had come by 2022 (**{{v:mx_after_imputed_market_no_energy_22}}**, about €{{v:eur_bn_market_054}}bn a year).
reply: That widening came after costs peaked, as import prices fell, and by 2025 the 12 measures stood at {{v:mx_min_2025}} to {{v:mx_max_2025}} points against 2019. The rival view predicts widening during cost shocks; 2026 is one.
disproof: Eurostat’s first annual accounts by industry for 2026 (due during 2027) show the margin on sales within industries up **{{v:t4}} points or more** on 2025 (headline measure, previous-year weights): a rise seen in {{v:t4_n_above}} of {{v:test_n_hist}} years since 2000 and in none of the {{v:imp2_n}} years when import prices rose 2% or more.
disproof_short: The 2026 annual accounts by industry (due 2027) showing the euro-area margin on sales within industries up 0.15 points or more on 2025.
questions: Did greedflation happen in the euro area? | Why did profits rise in 2022 if margins did not?
status: draft
published: 2026-12-19
run: 52
---

## The short answer

Counted the usual way, per unit of real GDP, profits supplied about half the rise in the euro area’s domestic prices in 2022 and 2023. The GDP deflator, the price of what the economy itself produces, rose {{v:a_deflator_2022}}% in 2022; profits contributed {{v:a_profits_2022}} points, labour costs {{v:a_labour_2022}} and taxes {{v:a_taxes_2022}} (the rounded parts add up to {{v:a_sumparts_2022}}). In the {{v:lastq_words}} profits again supplied {{v:q_profits_2026Q3}} of {{v:q_deflator_2026Q3}} points. That split is an accounting identity: it says where the money went, not what caused the inflation.

It also cannot tell a firm that raised its margin from one that kept its margin on a bigger bill. Measured against whole sales, the shock looks different. From 2019 to 2022, intermediate inputs (energy, materials, bought-in services) took {{v:d_inputs_2019_2022_abs}} points more of every hundred euros of output. Labour’s share fell {{v:d_labour_2019_2022_abs}} points. Firms’ margins, industry by industry, moved between {{v:mx_min_2022}} and {{v:mx_max_2022}} points depending on how profit is measured.

So profits did far better than wages, but not by widening their percentage margins. Margins did widen a little in 2023, after costs peaked, and were back near their 2019 level by 2025.

## Background

A firm’s sales pay for its inputs, its staff, taxes on production (less subsidies), and what is left, its gross profit. Value added is sales less inputs. In 2019 every 100 euros of euro-area output paid {{v:inputs_2019}} for inputs, {{v:labour_2019}} for labour and {{v:taxes_2019}} in net production taxes, leaving {{v:profits_2019}} of profit: {{v:profit_va_2019}}% of value added. In 2022 the same 100 euros paid {{v:inputs_2022}}, {{v:labour_2022}} and {{v:taxes_2022}}, leaving {{v:profits_2022}}. Profit took less of each euro of sales, yet {{v:profit_va_2022}}% of value added (on unrounded figures), because value added had shrunk to {{v:va_out_2022}} euros of every 100.

The standard split of the GDP deflator runs on value added, so it can show profits “leading” inflation with no change in margins. The margin on sales separates the two. A constant percentage margin is the benchmark used here because it is what firms that add a fixed markup to their costs would show, and because in normal years the euro-area margin moves in a narrow band ({{v:margin_min}}% to {{v:margin_max}}% over {{v:n_years}} years) while prices and costs move a lot. A firm passing on costs euro for euro, keeping profit per unit fixed, would instead see its percentage margin fall; against that benchmark, holding the margin is itself a gain.

In national-accounts terms, profit here is gross operating surplus plus the mixed income of the self-employed, sales are output at basic prices (what producers receive), and a within-industry change holds each industry’s share of output fixed, so that a shift between industries does not count. One point of euro-area output was about €{{v:eur_bn_per_point_2022}}bn in 2022.

## Data and method

All figures come from Eurostat’s national accounts, downloaded on 19 December 2026 and saved as CSV files on this site, with every figure on the page in `table_values.csv`.

- **Annual accounts by industry** (nama_10_a64), 1999 to 2025, current prices, for the 20 euro countries and for Germany, France, Italy, Spain and the Netherlands: output, intermediate consumption, gross value added, compensation of employees (wages and employers’ contributions), other taxes less subsidies on production, and net operating surplus. The 20 NACE sections add up to the published total in every year.
- **Quarterly national accounts** (namq_10_gdp), seasonally adjusted, to {{v:lastq}}, for the deflator split and imports.
- **Twelve measures.** The headline margin is profit after other taxes and subsidies on production, over output. Because subsidies swung sharply in 2020–22, the change is also computed before them; with an imputed wage for the self-employed (their number times pay per employee in the same industry); and for all industries, without energy, and for market industries without energy (leaving out real estate, the public services and households as employers). Groups that leave industries out are reweighted to the industries kept.
- **Weights.** 2019 to a later year uses 2019 output weights; single years use the previous year’s. Totals are summed unrounded and rounded once.
- **Base year.** 2019, before pandemic support: in 2021 net production taxes were {{v:taxes_2021}}% of output against {{v:taxes_2019}}% in 2019, which swelled operating surplus. From each base year 2010 to 2019, the headline change to 2022 within industries is negative ({{v:rob10_gross_lo}} to {{v:rob10_gross_hi}}); with self-employed pay imputed it ranges from {{v:rob10_gross_self_employed_imputed_lo}} to {{v:rob10_gross_self_employed_imputed_hi}}.

## Findings

{{chart:deflator}}

**On value added, profits led.** The deflator rose {{v:a_deflator_2022}}% in 2022 and {{v:a_deflator_2023}}% in 2023. Profits per unit of real GDP rose {{v:g_upr_2022}}% and {{v:g_upr_2023}}%; labour costs per unit {{v:g_ulc_2022}}% and {{v:g_ulc_2023}}%. Profits’ share of value added went from {{v:profit_va_2019}}% in 2019 to {{v:profit_va_2022}}% in 2022.

**On sales, the change was small.** In the lead chart, inputs’ share of output went from {{v:inputs_2019}}% to {{v:inputs_2022}}% between 2019 and 2022; imports alone rose from {{v:imp_out_2019}}% to {{v:imp_out_2022}}% of output. Labour’s share gave up {{v:d_labour_2019_2022_abs}} points ({{v:labour_part_2022_pct}}% of the inputs’ rise). That is arithmetic as much as behaviour: with margins steady, the other shares of sales must absorb dearer inputs. The margin on sales fell {{v:d_profits_2019_2022_abs}}, to {{v:profits_2022}}%, the lowest in the series from {{v:first_year}}, but that low is mostly composition: shifts between industries took {{v:btw_total}} points off it, chiefly real estate, a high-margin industry, shrinking from {{v:w_L_2019}}% to {{v:w_L_2022}}% of output. Within industries:

| Change in margin since 2019, points | 2022 | 2023 | 2025 |
|---|---:|---:|---:|
| Headline: all | {{v:mx_after_all_22}} | {{v:mx_after_all_23}} | {{v:mx_after_all_25}} |
| Headline: no energy | {{v:mx_after_no_energy_22}} | {{v:mx_after_no_energy_23}} | {{v:mx_after_no_energy_25}} |
| Headline: market, no energy | {{v:mx_after_market_no_energy_22}} | {{v:mx_after_market_no_energy_23}} | {{v:mx_after_market_no_energy_25}} |
| Imputed pay: all | {{v:mx_after_imputed_all_22}} | {{v:mx_after_imputed_all_23}} | {{v:mx_after_imputed_all_25}} |
| Imputed pay: no energy | {{v:mx_after_imputed_no_energy_22}} | {{v:mx_after_imputed_no_energy_23}} | {{v:mx_after_imputed_no_energy_25}} |
| Imputed pay: market, no energy | {{v:mx_after_imputed_market_no_energy_22}} | {{v:mx_after_imputed_market_no_energy_23}} | {{v:mx_after_imputed_market_no_energy_25}} |
| Pre-subsidy: all | {{v:mx_before_all_22}} | {{v:mx_before_all_23}} | {{v:mx_before_all_25}} |
| Pre-subsidy: no energy | {{v:mx_before_no_energy_22}} | {{v:mx_before_no_energy_23}} | {{v:mx_before_no_energy_25}} |
| Pre-subsidy: market, no energy | {{v:mx_before_market_no_energy_22}} | {{v:mx_before_market_no_energy_23}} | {{v:mx_before_market_no_energy_25}} |
| Pre-subsidy, imputed: all | {{v:mx_before_imputed_all_22}} | {{v:mx_before_imputed_all_23}} | {{v:mx_before_imputed_all_25}} |
| Pre-subsidy, imputed: no energy | {{v:mx_before_imputed_no_energy_22}} | {{v:mx_before_imputed_no_energy_23}} | {{v:mx_before_imputed_no_energy_25}} |
| Pre-subsidy, imputed: market, no energy | {{v:mx_before_imputed_market_no_energy_22}} | {{v:mx_before_imputed_market_no_energy_23}} | {{v:mx_before_imputed_market_no_energy_25}} |

*Headline: profit after other taxes and subsidies on production. Imputed pay: less a wage for the self-employed. Pre-subsidy: before other taxes and subsidies on production. Market: without real estate, public services and households as employers.*

To 2022, {{v:mx_pos_2022}} of the 12 rose; {{v:mx_rise_impute_n}} of those {{v:mx_pos_2022}} impute a wage to the self-employed, whose imputed pay follows employees’ pay, which lagged. By 2023 all 12 were up; by 2025, {{v:mx_pos_2025}} were above zero at two decimals, none by more than {{v:mx_max_2025}}. In money, the widest 2022 reading, {{v:mx_after_imputed_market_no_energy_22}} points of market industries’ output, is about €{{v:eur_bn_market_054}}bn a year.

{{chart:benchmark}}

**The same result from the other side.** Hold each industry’s 2019 margin on sales and let its output and value added take their actual values. Profits’ share of value added would then have been {{v:bm_2022}}% in 2022, a change of {{v:bm_d_2022}} points on 2019; it was {{v:profit_va_2022}}%, a change of {{v:d_profit_va_2019_2022}}. This is the within-industry margin change restated in value-added terms, not separate evidence: the whole rise in profits’ share is what constant margins on dearer inputs produce. In 2021 the actual share ran {{v:bm_gap_2021}} points above the benchmark, but that was subsidies: before them, margins within industries were {{v:pre_all_19_21}} on 2019. In 2023 it was {{v:bm_gap_2023}} above, and that was wider margins.

{{chart:industries}}

**Energy, a subsidy story in 2022.** On the headline measure energy’s margin fell from {{v:m_D_2019}}% to {{v:m_D_2022}}%, the largest single contribution to the {{v:within_19_22}} change. But its other taxes less subsidies on production went from {{v:tx_D_EA20_2019}}% of its output to {{v:tx_D_EA20_2022}}% (in Germany from {{v:tx_D_DE_2019}}% to {{v:tx_D_DE_2022}}%). Before those taxes and subsidies its margin went from {{v:pre_D_EA20_2019}}% to {{v:pre_D_EA20_2022}}%, a contribution of {{v:c1922_D_pre}}; Germany’s rose ({{v:pre_D_DE_2019}}% to {{v:pre_D_DE_2022}}%) and France’s fell ({{v:pre_D_FR_2019}}% to {{v:pre_D_FR_2022}}%). A hypothesis, not tested here: support paid to renewable producers shrinks when wholesale prices rise, so market revenue replaced subsidy, and the pre-subsidy measure is the fairer one for energy. On that measure energy’s margin did widen in 2023, to {{v:pre_D_EA20_2023}}%.

**Refining, where the rival view would look.** Coke and refined petroleum is not published separately for the euro area. In the countries checked its margin rose from 2019 to 2022 in Italy ({{v:m_IT_C19_2019}}% to {{v:m_IT_C19_2022}}%), Spain ({{v:m_ES_C19_2019}}% to {{v:m_ES_C19_2022}}%) and the Netherlands ({{v:m_NL_C19_2019}}% to {{v:m_NL_C19_2022}}%), and fell in Germany ({{v:m_DE_C19_2019}}% to {{v:m_DE_C19_2022}}%) and France ({{v:m_FR_C19_2019}}% to {{v:m_FR_C19_2022}}%). It is a small industry; within manufacturing these moves are averaged in.

**2023 and after.** As import prices fell {{v:a_imports_2023_abs}}%, the headline margin within industries rose {{v:within_22_23}} points, the largest yearly rise since 2000; {{v:top3_22_23}} supplied {{v:top3_22_23_sum}} between them. By 2025 it was {{v:within_19_25}} against 2019, and labour’s share of output had recovered to {{v:labour_2025}}% ({{v:labour_2019_v}}% in 2019).

{{chart:years}}

**Across {{v:test_n_hist}} years.** The yearly change has a standard deviation of {{v:hist_sd}} points. It reached +{{v:t4}} or more in {{v:t4_years}}. In the {{v:imp2_n}} years when import prices rose 2% or more, the largest rise was {{v:imp2_max_all}} ({{v:imp2_max_all_year}}). A 10% rise in import prices goes with {{v:reg_b_imp10}} points the same year (standard error {{v:reg_se_imp10}}), but only {{v:reg_ex_b_imp10}} (standard error {{v:reg_ex_se_imp10}}) without 2022–23: most of the evidence is one episode.

**Five countries**, headline measure, 2019 to 2022:

| | Margin 2019 | Margin 2022 | Change | Within industries | Profit share of VA, change |
|---|---:|---:|---:|---:|---:|
| Germany | {{v:cty_m_DE_2019}}% | {{v:cty_m_DE_2022}}% | {{v:cty_dm_DE}} | {{v:cty_within_DE}} | {{v:cty_dv_DE}} |
| France | {{v:cty_m_FR_2019}}% | {{v:cty_m_FR_2022}}% | {{v:cty_dm_FR}} | {{v:cty_within_FR}} | {{v:cty_dv_FR}} |
| Italy | {{v:cty_m_IT_2019}}% | {{v:cty_m_IT_2022}}% | {{v:cty_dm_IT}} | {{v:cty_within_IT}} | {{v:cty_dv_IT}} |
| Spain | {{v:cty_m_ES_2019}}% | {{v:cty_m_ES_2022}}% | {{v:cty_dm_ES}} | {{v:cty_within_ES}} | {{v:cty_dv_ES}} |
| Netherlands | {{v:cty_m_NL_2019}}% | {{v:cty_m_NL_2022}}% | {{v:cty_dm_NL}} | {{v:cty_within_NL}} | {{v:cty_dv_NL}} |
| **Euro area** | **{{v:cty_m_EA20_2019}}%** | **{{v:cty_m_EA20_2022}}%** | **{{v:cty_dm_EA20}}** | **{{v:within_19_22}}** | **{{v:cty_dv_EA20}}** |

*Changes in percentage points; VA: value added.*

The Netherlands stands out: its mining and quarrying industry, which includes gas extraction, went from a {{v:m_NL_B_2019}}% margin to {{v:m_NL_B_2022}}%.

## The argument

The data show two things that look contradictory and are not. Per unit of real GDP, profits rose faster than prices in 2022 and on that count led inflation. As a share of sales, they barely moved. Both are true because inputs became a much larger part of sales.

> **Hypothesis.** In a cost shock, euro-area firms pass dearer inputs on in proportion, so their percentage margin on sales stays roughly where it was; the other shares of sales, wages above all, absorb the rise. Profits’ share of value added rises as arithmetic. Any widening of margins comes after costs peak, is small and fades.

The rival is that firms use cost shocks to raise margins. It predicts margins widening while costs jump. In 2022 the headline measure fell within industries, and only {{v:mx_pos_2022}} of the 12 measures rose, {{v:mx_rise_impute_n}} of them through the imputed wage. The rival does better on 2023, when all 12 were up, and on market industries with self-employed pay imputed. On size and persistence it does worse: by 2025 the widening had gone.

Two limits on what this shows. The test is of percentage margins: against a constant profit per unit in euros, holding the margin while costs rose was a gain for profits. And whether wages fell behind because they are set in advance, or because firms held their margins, the accounts cannot say: with margins steady, labour’s share of sales had to fall. If “sellers’ inflation” means firms passing costs on in full, the data support it.

The test is for 2026. Import prices in the first {{v:n_q26}} quarters were {{v:imp_2026_ytd}}% above a year earlier ({{v:q_imports_2026Q3}}% in the third quarter). The rival predicts margins widening; the hypothesis predicts no widening, and the import-price regression, taking the first three quarters’ rise for the year, gives {{v:pred_2026}} (residual standard error {{v:resid_sd}}). A rise of {{v:t4}} points or more, above every year of rising import prices since 2000, would count against the hypothesis.

## Objections and replies

**“Profits kept pace and wages did not: that is profit-led inflation.”** On the split of income, yes: labour’s share of sales fell {{v:d_labour_2019_2022_abs}} points, profits’ {{v:d_profits_2019_2022_abs}}. The question this page answers is narrower: did firms raise their percentage margins? In 2022, not measurably.

**“Margins widened in 2021 and 2023.”** In 2021 the headline margin within industries was {{v:after_all_19_21}} on 2019, but before subsidies {{v:pre_all_19_21}}: subsidies, not pricing. In 2023 margins did widen, {{v:within_22_23}} within industries in one year, and it did not last.

**“The answer depends on the measure.”** For 2022 it does, which is why all twelve are shown. None shows a widening by 2022 larger than {{v:mx_max_2022}} points, and by 2025 the range is {{v:mx_min_2025}} to {{v:mx_max_2025}}.

## Limits

- Output includes sales between firms, so the margin is an average over long and short supply chains, and inputs include other euro-area firms’ margins.
- The sections are broad; manufacturing’s detail is not published for the euro area in every year.
- Gross profit includes depreciation. Net of it, the margin went from {{v:net_2019}}% to {{v:net_2022}}%, also the lowest in the series.
- Most of the evidence is one episode, and this page does not compare its results with firm-level studies of markups or with central banks’ published decompositions.
- In real estate, {{v:l68a_share}}% of output in {{v:l68a_year}} was rent that owner-occupiers are deemed to pay themselves.

## Sources

- Eurostat, [National accounts aggregates by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64/default/table), nama_10_a64: P1, P2, B1G, D1, D29X39, B2A3N, current prices, million euro.
- Eurostat, [National accounts employment data by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64_e/default/table), nama_10_a64_e: EMP_DC, SAL_DC, thousand persons.
- Eurostat, [GDP and main components (output, expenditure and income), quarterly](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table), namq_10_gdp: B1GQ, D1, B2A3G, D2X3, P3, P7, seasonally and calendar adjusted.
- Every file, series code and calculation: [data sources for this piece](../../data/profits-or-wages/SOURCES.md).

## Revision history

- 19 December 2026: first draft.

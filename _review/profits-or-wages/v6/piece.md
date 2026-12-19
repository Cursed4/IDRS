---
title: Did profits or wages drive euro-area inflation?
topic: Inflation
standfirst: Counted per unit of real GDP, profits supplied half the rise in domestic prices in 2022. But margins on sales did not widen, and profits’ larger share of value added in 2021–22 was about what a recovery of that speed predicts. By 2025 the gain had gone.
summary: Within euro-area industries, profits before production subsidies took {{v:two_2122}} points of output more of value added in 2021–22 than a constant split implies; real GDP growth and import prices predict all but {{v:two_u_2122}} of it, and by 2025 the gain since 2019 was {{v:cp_2025}}.
description: Eurostat’s national accounts by industry show that euro-area profits took a larger share of value added in 2021–22, but about as much as the recovery’s growth predicts; import prices add nothing measurable once growth is allowed for, margins on sales did not widen, and the gain had gone by 2025.
claim: Profits’ larger share of euro-area value added in 2021–22 was about what the recovery’s growth predicts, and temporary: not a lasting gain from pricing the cost shock.
evidence: Within industries, before production subsidies, profits gained **{{v:two_2122}} points of output** on a constant split of value added in 2021–22, the most for any two years in 2000–2025. Growth and import prices predict all but **{{v:two_u_2122}}**. The gain since 2019 peaked at **{{v:cp_2022}}** and was **{{v:cp_2025}}** by 2025.
objection: A profit share that rises when demand is strong is pricing power by another name; allowing for growth hides it.
reply: Outside 2020–23 the same growth link holds ({{v:gx_b_gdp}} points per point of growth), so 2021–22 behaved like an ordinary recovery, and the gain reversed by 2025.
disproof: The 2026 accounts by industry (due 2027) show profits before production subsidies gaining **{{v:t6}} points of output or more** on a constant split. The regression predicts **{{v:g_pred_2026}}**; a miss that large has about a {{v:t6_fa_pct}}% chance if the claim is right.
disproof_short: The 2026 accounts by industry (due 2027) showing euro-area profits before production subsidies gaining 0.30 points of output or more on a constant split of value added.
questions: Did greedflation happen in the euro area? | Why did profits rise in 2022 if margins did not?
status: draft
published: 2026-12-19
run: 53
---

## The short answer

Counted the usual way, per unit of real GDP, profits supplied about half the rise in the euro area’s domestic prices in 2022 and 2023. The GDP deflator rose {{v:a_deflator_2022}}% in 2022; per unit of real GDP, profits contributed {{v:a_profits_2022}} points, labour costs {{v:a_labour_2022}} and taxes {{v:a_taxes_2022}} (the rounded parts add up to {{v:a_sumparts_2022}}). That split is an accounting identity: it says where the money went, not why.

Two other measures say more. Margins on sales did not widen while costs rose: from 2019 to 2022 they moved {{v:within_19_22}} points within industries. Profits did take a larger share of value added, the income left after paying for inputs. But the gain in 2021–22 was about what an economy growing {{v:gr_2021_n}}% and {{v:gr_2022_n}}% would be expected to show, and it had gone by 2025. On these data the 2022 episode looks like a fast recovery in which pay lagged output and prices for a while, not a lasting shift of income to profits.

## Background

A firm’s sales pay for its inputs, its staff, taxes on production (less subsidies), and what is left, its gross profit. Value added is sales less inputs. In 2019 every 100 euros of euro-area output paid {{v:inputs_2019}} for inputs, {{v:labour_2019}} for labour and {{v:taxes_2019}} in net production taxes, leaving {{v:profits_2019}} of profit (the parts are rounded): about {{v:profit_va_2019}}% of value added. In 2022 the same 100 euros paid {{v:inputs_2022}}, {{v:labour_2022}} and {{v:taxes_2022}}, leaving {{v:profits_2022}}. Profit took less of each euro of sales but more of value added, {{v:profit_va_2022}}%, because value added had shrunk to {{v:va_out_2022}} euros of every 100.

This is why the two common measures disagree. When inputs get dearer, a firm that keeps its split of value added between pay and profit sees its margin on sales fall, and one that keeps its margin on sales sees its share of value added rise. Neither is evidence of behaviour on its own. The test this page uses holds the split fixed and asks what is left over.

## Data and method

All figures come from Eurostat’s national accounts, downloaded on 19 December 2026 and saved as CSV files on this site, with every figure on the page in `table_values.csv`.

- **Annual accounts by industry** (nama_10_a64), 1999 to 2025, current prices, 20 euro countries and Germany, France, Italy, Spain and the Netherlands: output, intermediate consumption, value added, compensation of employees, other taxes less subsidies on production, net operating surplus. The 20 NACE sections add up to the published total in every year.
- **Quarterly national accounts** (namq_10_gdp), seasonally adjusted, to {{v:lastq}}: the deflator split, real GDP and the import deflator (all imports, including trade between member countries).
- **Profit.** Gross operating surplus plus the mixed income of the self-employed. The headline margin on sales is that profit over output. **Before production subsidies** adds back other taxes less subsidies on production, so profit is simply value added less pay; it is the pricing measure, because the subsidies of 2020–22 raised income without touching prices.
- **The constant-split benchmark.** For each year and each of the 20 industries: the margin on sales the industry would have had if profits kept last year’s share of its value added while its sales and inputs took their actual values. The actual margin change less the benchmark’s is the change in profits’ share of value added, in points of output. Industries are weighted by last year’s output; totals are summed unrounded, and yearly values are rounded once. Sums over several years on this page add the rounded yearly values. One point of output was about €{{v:eur_bn_per_point_2022}}bn in 2022.
- **The cycle.** The yearly values, {{v:g_first}} to 2025, regressed by least squares on that year’s real GDP growth and import-deflator change ({{v:g_n}} years; classical standard errors).

## Findings

{{chart:shares}}

**Margins on sales did not widen while costs rose.** From 2019 to 2022 inputs’ share of output rose {{v:d_inputs_2019_2022_abs}} points. Labour’s share gave up {{v:d_labour_2019_2022_abs}}, profits’ {{v:d_profits_2019_2022_abs}}. Within industries the headline margin moved {{v:within_19_22}}, and between {{v:mx_min_2022}} and {{v:mx_max_2022}} on 18 variants (before or after production subsidies, net of depreciation, with pay imputed to the self-employed, with and without energy and the non-market industries; all are in `table_measures.csv`). Shifts between industries took a further {{v:btw_total}} points off the whole-economy margin, chiefly real estate, a high-margin industry, shrinking from {{v:w_L_2019}}% to {{v:w_L_2022}}% of output.

**Profits did take more of value added, in 2021 and 2022.** Against the constant split, before production subsidies, profits gained {{v:p_2021}} points of output in 2021 and {{v:p_2022}} in 2022, after losing {{v:p_2020}} in 2020. The two-year gain, {{v:two_2122}}, is the largest in 2000–2025; the next, in years that do not overlap 2021–23, was {{v:two_next}} in {{v:two_next_years}}. In 2023–25 profits gave back {{v:p_2324}}. After production subsidies the pattern is the same but earlier: {{v:h_2021}} in 2021, {{v:h_2022}} in 2022, as pandemic support ended.

{{chart:lead}}

**Most of it is the recovery.** Profits’ share of value added rises in fast-growth years and falls in slumps. One reason, not tested here: output can rise faster than pay when staff kept on through a slump are put back to full use. Over 2000–2025 each point of real GDP growth goes with {{v:g_b_gdp}} points (standard error {{v:g_se_gdp}}). Once growth is in the regression, a 10% rise in import prices goes with {{v:g_b_imp10}} (standard error {{v:g_se_imp10}}); without growth it is {{v:i_b_imp10}} (standard error {{v:i_se_imp10}}). In other words, years of dearer imports have been years of strong growth, and it is growth that tracks profits’ share. In the {{v:g_ex_n}} years without 2020–23 the growth link is {{v:gx_b_gdp}} (standard error {{v:gx_se_gdp}}) and the import link {{v:gx_b_imp10}} (standard error {{v:gx_se_imp10}}).

| Points of output | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---:|---:|---:|---:|---:|---:|
| Real GDP growth, % | {{v:gr_2020}} | {{v:gr_2021}} | {{v:gr_2022}} | {{v:gr_2023}} | {{v:gr_2024}} | {{v:gr_2025}} |
| Profits’ gain, actual | {{v:p_2020}} | {{v:p_2021}} | {{v:p_2022}} | {{v:p_2023}} | {{v:p_2024}} | {{v:p_2025}} |
| Predicted | {{v:f_2020}} | {{v:f_2021}} | {{v:f_2022}} | {{v:f_2023}} | {{v:f_2024}} | {{v:f_2025}} |
| Unexplained | {{v:u_2020}} | {{v:u_2021}} | {{v:u_2022}} | {{v:u_2023}} | {{v:u_2024}} | {{v:u_2025}} |
| Since 2019, actual | {{v:cp_2020}} | {{v:cp_2021}} | {{v:cp_2022}} | {{v:cp_2023}} | {{v:cp_2024}} | {{v:cp_2025}} |
| Since 2019, unexplained | {{v:cu_2020}} | {{v:cu_2021}} | {{v:cu_2022}} | {{v:cu_2023}} | {{v:cu_2024}} | {{v:cu_2025}} |

*Profits before production subsidies; gain on a constant split of value added. Predicted: from that year’s real GDP growth and import-price change. Every year from 2000 is in `table_split_cycle.csv`.*

**What is left over is small and went back.** The unexplained part was {{v:u_2021}} in 2021 and {{v:u_2022}} in 2022, {{v:u_sd_n_2022}} times the regression’s typical miss ({{v:g_s}}) in 2022; {{v:u_ge_years}} had larger ones ({{v:u_ge_vals}}). Added up since 2019 it reached {{v:cu_2022}} in 2022 (about €{{v:eur_bn_cu_2022}}bn at 2022 output) and {{v:cu_2023}} in 2023, then fell to {{v:cu_2025}} by 2025 as pay caught up: {{v:u_2024}} in 2024 and {{v:u_2025}} in 2025.

**The whole-economy figures agree.** In the quarterly accounts, profits’ share of pay plus profits in the first three quarters of each year was {{v:qs_2019}}% in 2019, {{v:qs_2022}}% in 2022 and {{v:qs_2023}}% in 2023, then {{v:qs_2025}}% in 2025 and {{v:qs_2026}}% in 2026. It peaks in 2023, a year later than the within-industry measure, which holds each industry’s weight fixed.

**2023’s record margin widening is mostly arithmetic.** Margins on sales rose {{v:hist_2023}} points within industries in 2023, the most in 2000–2025. But import prices fell, inputs took less of sales, and a constant split of value added alone gives {{v:nl_2023}}. Without energy and real estate the 2023 rise was {{v:noDL_22_23}}.

{{chart:industries}}

**Energy, a subsidy story in 2022.** Energy’s headline margin fell from {{v:m_D_2019}}% to {{v:m_D_2022}}%, but its other taxes less subsidies on production went from {{v:tx_D_EA20_2019}}% of its output to {{v:tx_D_EA20_2022}}%. Before them its margin went from {{v:pre_D_EA20_2019}}% to {{v:pre_D_EA20_2022}}%. A hypothesis, not tested here: support for renewable producers shrinks when wholesale prices rise, so market revenue replaced subsidy.

{{chart:deflator}}

**The deflator view, and 2026.** Per unit of real GDP, profits rose {{v:g_upr_2022}}% in 2022 and unit labour costs {{v:g_ulc_2022}}%. In {{v:lastq}} profits again supplied {{v:q_profit_share_lastq_pct}}% of the deflator’s rise ({{v:q_profits_2026Q3}} of {{v:q_deflator_2026Q3}} points). That is one quarter: over 2026’s first three quarters profits’ share of pay plus profits, {{v:qs_2026}}%, was below 2025’s.

**Five countries**, headline margin on sales, 2019 to 2022:

| | Margin 2019 | Margin 2022 | Change | Within | VA share |
|---|---:|---:|---:|---:|---:|
| Germany | {{v:cty_m_DE_2019}}% | {{v:cty_m_DE_2022}}% | {{v:cty_dm_DE}} | {{v:cty_within_DE}} | {{v:cty_dv_DE}} |
| France | {{v:cty_m_FR_2019}}% | {{v:cty_m_FR_2022}}% | {{v:cty_dm_FR}} | {{v:cty_within_FR}} | {{v:cty_dv_FR}} |
| Italy | {{v:cty_m_IT_2019}}% | {{v:cty_m_IT_2022}}% | {{v:cty_dm_IT}} | {{v:cty_within_IT}} | {{v:cty_dv_IT}} |
| Spain | {{v:cty_m_ES_2019}}% | {{v:cty_m_ES_2022}}% | {{v:cty_dm_ES}} | {{v:cty_within_ES}} | {{v:cty_dv_ES}} |
| Netherlands | {{v:cty_m_NL_2019}}% | {{v:cty_m_NL_2022}}% | {{v:cty_dm_NL}} | {{v:cty_within_NL}} | {{v:cty_dv_NL}} |
| **Euro area** | **{{v:cty_m_EA20_2019}}%** | **{{v:cty_m_EA20_2022}}%** | **{{v:cty_dm_EA20}}** | **{{v:within_19_22}}** | **{{v:cty_dv_EA20}}** |

*Changes in percentage points. Within: within industries. VA share: change in profits’ share of value added.*

The Netherlands stands out: its mining and quarrying industry, which includes gas extraction, went from a {{v:m_NL_B_2019}}% margin to {{v:m_NL_B_2022}}%.

## The argument

What the data show: margins on sales did not widen in the cost shock; profits’ share of value added rose in 2021–22 by more than in any two years since 2000; growth that fast has always gone with a rising profit share, and once growth is allowed for, dearer imports add nothing measurable; and the gain was reversed by 2025.

> **Hypothesis.** Profits’ share of value added rose in 2021–22 because output and prices recovered faster than pay, which is set in contracts and wage rounds that adjust late. As pay caught up in 2024–25, the share fell back. Firms did not use the cost shock to take a lasting larger share.

There are two rivals. **Sellers’ inflation**, in which firms used the shock as cover to raise prices by more than costs, predicts that dearer imports raise profits’ share whatever growth does, and that the gain lasts. In these data the import link disappears once growth is included, and the gain did not last. **Constant markups**, in which firms simply pass on costs at a fixed percentage, predicts margins on sales that do not move; within industries they fell {{v:hist_2022_abs}} in 2022 and rose {{v:hist_2023}} in 2023.

What the data cannot show is why profits’ share moves with growth. Strong demand may let firms raise prices faster than wages adjust; that is one reading of “pricing power”, and the page does not rule it out. It says only that 2021–22 looked like other recoveries, not like a new regime.

The test is 2026. Growth in the first three quarters was {{v:gr_2026_ytd}}% and import prices were up {{v:imp_2026_ytd}}%. The regression predicts {{v:g_pred_2026}} points; a gain of {{v:t6}} or more would be a miss of about two standard errors (a {{v:t6_fa_pct}}% chance if the hypothesis is right) and would mean profits taking more of value added in a slow year. Only {{v:t6_years_hist}} reached {{v:t6}} in 2000–2025. If 2026 instead repeated 2021–22’s average gain ({{v:m2122}}), the test would catch it about {{v:t6_power_pct}}% of the time. It cannot separate the rivals’ views of 2022 itself; that needs a large import-price rise in a year of slow growth.

## Objections and replies

**“Profits per unit of real GDP rose faster than prices: that is profit-led inflation.”** On the split of income, yes. The question here is narrower: did firms take a lasting larger share, beyond what a recovery produces? On these data, no.

**“The regression is circular: growth and profits are both outcomes.”** Real GDP growth is not a cause that the page has isolated, and the link is a correlation. It is used as a yardstick: the same yardstick in years with no price shock gives the same answer.

**“2020 makes 2021 look good.”** Before production subsidies, 2021’s gain follows 2020’s loss ({{v:p_2020}}), a year when net production taxes went from {{v:taxes_2019}}% of output to {{v:taxes_2020}}% as pandemic subsidies were paid. That is why the page counts from 2019, and also shows the after-subsidy series, in which 2021’s gain ({{v:h_2021}}) does not follow a fall ({{v:h_2020}} in 2020).

**“The answer depends on the measure.”** For margins on sales to 2022 it does ({{v:mx_pos_2022}} of 18 variants rose, most of them by imputing pay to the self-employed), which is why all are shown. The split of value added does not depend on that imputation: before subsidies it is value added less pay.

## Limits

- Output includes sales between firms, so margins on sales average over long and short supply chains; the split of value added does not have that problem.
- The sections are broad, and euro-area manufacturing detail is not published in every year.
- The import deflator covers all imports, including trade between euro countries and finished goods.
- {{v:g_n}} yearly observations, two of them (2020 and 2021) very large, drive the growth link; without 2020–23 it is similar.
- This page does not compare its results with firm-level studies of markups or with central banks’ published decompositions.
- In real estate, {{v:l68a_share}}% of output in {{v:l68a_year}} was rent that owner-occupiers are deemed to pay themselves.

## Sources

- Eurostat, [National accounts aggregates by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64/default/table), nama_10_a64: P1, P2, B1G, D1, D29X39, B2A3N, current prices, million euro.
- Eurostat, [National accounts employment data by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64_e/default/table), nama_10_a64_e: EMP_DC, SAL_DC, thousand persons.
- Eurostat, [GDP and main components (output, expenditure and income), quarterly](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table), namq_10_gdp: B1GQ, D1, B2A3G, D2X3, P7, seasonally and calendar adjusted.
- Every file, series code and calculation: [data sources for this piece](../../data/profits-or-wages/SOURCES.md).

## Revision history

- 19 December 2026: first draft.

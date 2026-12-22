---
title: Did profits or wages drive euro-area inflation?
topic: Inflation
standfirst: Profits’ share of euro-area value added rose in 2022 by more than the year’s growth explains, consistent with prices outrunning pay. It did not last: by 2025 the share was back at its 2019 level, the lowest of 1999–2019.
summary: Before production subsidies, profits’ share of euro-area value added went from {{v:pre_va_2019}}% in 2019 to {{v:pre_va_2022}}% in 2022 and {{v:pre_va_2025}}% in 2025; within industries the 2022 rise was {{v:p_2022}} points of output against {{v:f_2022}} that growth predicts.
description: Eurostat’s national accounts by industry show that euro-area profits took a larger share of value added in 2022 than growth explains, but the rise did not last: by 2025 the share was back at its 2019 level. With the evidence on subsidies, five countries and a test for 2026.
claim: Euro-area profits’ share of value added rose in 2022 by more than growth explains, but the rise did not last: by 2025 the share was back at its 2019 level, the lowest of 1999–2019.
evidence: Before production subsidies, profits’ share of value added within industries gained **{{v:p_2022}} points of output** (about {{v:p_2022_va}} points of value added) in 2022 against **{{v:f_2022}}** predicted from growth, a miss {{v:u_sd_n_2022}} times the typical one and the largest in 2000–2025. Their share of value added went from **{{v:pre_va_2019}}%** in 2019 to **{{v:pre_va_2022}}%** in 2022 and **{{v:pre_va_2025}}%** in 2025.
objection: Count production subsidies and 2022 is not unusual. After them, profits’ gain was {{v:h_2022}} in 2022; the gain before them is close to the **{{v:tx_swing_2022_abs}}** points of output by which net production taxes rose as pandemic support ended.
reply: Partly conceded: after subsidies 2022 was {{v:ha_u_2022}} against the yardstick. But manufacturing and transport, where those taxes barely changed, supplied **{{v:ind22_CH}}** of the 2022 gain before subsidies: suggestive evidence of more than support unwinding.
disproof: The 2026 accounts by industry (due 2027) show profits before production subsidies gaining **{{v:t6}} points of output or more** (to two decimals). Growth predicts **{{v:g_pred_2026}}**; the chance of that gain is about {{v:t6_fa_pct}}% if the claim is right.
disproof_short: The 2026 accounts by industry (due 2027) showing euro-area profits before production subsidies gaining 0.20 points of output or more in value added.
questions: Did greedflation happen in the euro area? | Why did profits rise in 2022 if margins did not?
headline_number: {{v:pre_va_2025}}%
headline_label: profits’ share of euro-area value added before production subsidies in 2025, against {{v:pre_va_2019}}% in 2019 and {{v:pre_va_2022}}% in 2022
findings: Counted per unit of real GDP, profits supplied {{v:a_profits_2022}} points of the {{v:a_deflator_2022}}% rise in the euro area’s GDP deflator in 2022, about half, but that split is an accounting identity, not a cause. | Before production subsidies, profits’ share within industries gained {{v:p_2022}} points of output in 2022 against {{v:f_2022}} predicted from growth, a miss {{v:u_sd_n_2022}} times the typical one and the largest of 2000–2025. | The rise did not last: profits’ share of value added went from {{v:pre_va_2019}}% in 2019 to {{v:pre_va_2022}}% in 2022 and {{v:pre_va_2025}}% in 2025, about the 2019 level, the lowest of 1999–2019.
confidence: medium
confidence_reason: The rise and its reversal are in the national accounts, but margins on sales were lower in 2022 than in 2019, and the 2022 miss is a single year.
status: published
published: 2026-12-19
run: 53
---

## The short answer

Counted the usual way, per unit of real GDP, profits supplied about half the rise in the euro area’s domestic prices in 2022: the GDP deflator rose {{v:a_deflator_2022}}%, and profits contributed {{v:a_profits_2022}} points, labour costs {{v:a_labour_2022}} and taxes {{v:a_taxes_2022}} (the rounded parts add up to {{v:a_sumparts_2022}}). In 2023 labour supplied slightly more than profits ({{v:a_labour_2023}} against {{v:a_profits_2023}}). That split is an accounting identity: it says where the money went, not why.

Two other measures say more. Margins on sales were lower in 2022 than in 2019. But profits’ share of value added, the income left after paying for inputs, rose in 2022 by more than the year’s growth explains: prices outran pay. The rise did not last. Before production subsidies, profits took {{v:pre_va_2019}}% of value added in 2019, {{v:pre_va_2022}}% in 2022 and {{v:pre_va_2025}}% in 2025, about the 2019 level, which was the lowest of 1999–2019.

## Background

A firm’s sales pay for its inputs, its staff, taxes on production (less subsidies), and what is left, its gross profit. Value added is sales less inputs. In 2019 every 100 euros of euro-area output paid {{v:inputs_2019}} for inputs, {{v:labour_2019}} for labour and {{v:taxes_2019}} in net production taxes, leaving {{v:profits_2019}} of profit (the parts are rounded). Value added was {{v:va_out_2019}} euros, so profit after those taxes was {{v:profit_va_2019}}% of it, and before them (value added less pay) {{v:pre_va_2019}}%. In 2022 the same 100 euros paid {{v:inputs_2022}}, {{v:labour_2022}} and {{v:taxes_2022}}, leaving {{v:profits_2022}} of profit (again rounded) from {{v:va_out_2022}} euros of value added: {{v:profit_va_2022}}% after those taxes, {{v:pre_va_2022}}% before. Profit took less of each euro of sales but more of value added.

This is why the two common measures disagree. When inputs get dearer, a firm that keeps its split of value added between pay and profit sees its margin on sales fall, and one that keeps its margin on sales sees its share of value added rise. This page holds the split fixed and measures what changes.

## Data and method

All figures come from Eurostat’s national accounts, downloaded on 19 December 2026 and saved as CSV files on this site, with every figure on the page in `table_values.csv`.

- **Annual accounts by industry** (nama_10_a64), 1999 to 2025, current prices, 20 euro countries and Germany, France, Italy, Spain and the Netherlands. The 20 NACE sections add up to the published total in every year.
- **Quarterly national accounts** (namq_10_gdp), seasonally adjusted, to {{v:lastq}}: the deflator split, real GDP and the import deflator.
- **Profit before production subsidies** is value added less pay: gross operating surplus and mixed income plus other taxes less subsidies on production. It is the pricing measure, because the production subsidies of 2020–22 raised income without touching prices. Every result is also shown after those taxes and subsidies.
- **Profits’ gain.** For each year and each of the 20 industries, the change in the margin on sales less the change it would have had if profits kept last year’s share of the industry’s value added: the change in profits’ share of value added, in points of output. One point of output is about {{v:pt_to_va_2022}} points of value added, and was about €{{v:eur_bn_per_point_2022}}bn in 2022. Industries are weighted by last year’s output. Yearly values are rounded once, and sums over several years add the rounded yearly values.
- **The growth yardstick.** The yearly gain regressed on real GDP growth over the {{v:y_n}} years 2000–2025 outside 2020–23, so the episode does not shape its own prediction. A “miss” is the gain less the prediction. Import prices are left out, because they are what the rival explanation says matters.

## Findings

{{chart:lead}}

**2021 looks like the recovery; 2022 does not.** In the yardstick years each point of real GDP growth goes with {{v:y_b}} points of gain (standard error {{v:y_se}}). For 2021, with growth of {{v:gr_2021_n}}%, the yardstick predicts {{v:f_2021}}, close to the actual {{v:p_2021}}. For 2022, with growth of {{v:gr_2022_n}}%, it predicts {{v:f_2022}}; the gain was {{v:p_2022}}, a miss of {{v:u_2022}} (about €{{v:eur_bn_u_2022}}bn), {{v:u_sd_n_2022}} times the typical miss of {{v:g_s}}. No yardstick year missed by as much; the largest miss was {{v:y_max_fit_miss}} ({{v:y_max_fit_miss_year}}).

**The 2022 miss survives other choices.** With growth measured fourth quarter on fourth quarter ({{v:q4_gr_2022}}% in 2022) the miss is {{v:q4_u_2022}}. Adding import prices makes it larger, {{v:yi_u_2022}}, because in the yardstick years dearer imports went with a lower profit share ({{v:gx_b_imp10}} points per 10% rise, standard error {{v:gx_se_imp10}}): in normal years firms absorbed part of a cost shock. In 2022 they did not.

| Points of output | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---:|---:|---:|---:|---:|---:|
| GDP growth, % | {{v:gr_2020}} | {{v:gr_2021}} | {{v:gr_2022}} | {{v:gr_2023}} | {{v:gr_2024}} | {{v:gr_2025}} |
| Gain | {{v:p_2020}} | {{v:p_2021}} | {{v:p_2022}} | {{v:p_2023}} | {{v:p_2024}} | {{v:p_2025}} |
| Predicted | {{v:f_2020}} | {{v:f_2021}} | {{v:f_2022}} | {{v:f_2023}} | {{v:f_2024}} | {{v:f_2025}} |
| Miss | {{v:u_2020}} | {{v:u_2021}} | {{v:u_2022}} | {{v:u_2023}} | {{v:u_2024}} | {{v:u_2025}} |
| Gain since 2019 | {{v:cp_2020}} | {{v:cp_2021}} | {{v:cp_2022}} | {{v:cp_2023}} | {{v:cp_2024}} | {{v:cp_2025}} |
| Miss since 2019 | {{v:cu_2020}} | {{v:cu_2021}} | {{v:cu_2022}} | {{v:cu_2023}} | {{v:cu_2024}} | {{v:cu_2025}} |

*Profits before production subsidies. Predicted: from that year’s real GDP growth, fitted outside 2020–23. Every year from 2000 is in `table_split_cycle.csv`.*

{{chart:level}}

**The rise did not last.** Profits’ gain was {{v:p_2023}} in 2023, {{v:p_2024}} in 2024 and {{v:p_2025}} in 2025; the gain since 2019 went from {{v:cp_2022}} to {{v:cp_2025}}. In the whole economy, profits’ share of value added before subsidies rose to {{v:pre_va_2023}}% in 2023, then fell to {{v:pre_va_2025}}% in 2025. The quarterly accounts agree: profits’ share of pay plus profits in the first three quarters was {{v:qs_2019}}% in 2019, {{v:qs_2022}}% in 2022, {{v:qs_2023}}% in 2023, {{v:qs_2025}}% in 2025 and {{v:qs_2026}}% in 2026.

Two cautions. 2019 is a low base: its share, {{v:pre_va_2019}}%, was the lowest of 1999–2019 (average {{v:pre_va_mean_9919}}%). And against the growth yardstick the reversal is partial: the miss since 2019 peaked at {{v:cu_2023}} in 2023 and was {{v:cu_2025}} in 2025, about {{v:cu25_share_of_cu23_pct}}% of the peak. That remainder is small against the spread of a six-year sum of misses ({{v:sd6_ar}}, allowing for the correlation between successive years), so the data cannot say whether it is real.

**Subsidies decide the timing, not the total.** After production taxes and subsidies, profits gained {{v:h_2021}} in 2021 and {{v:h_2022}} in 2022: the rise came a year earlier, while pandemic support was still being paid. Within industries net production taxes rose {{v:tx_swing_2022_abs}} points of output in 2022 as those subsidies were withdrawn, close to the before-subsidy gain. One thing suggests the 2022 gain was more than support unwinding, though it is not proof. Manufacturing ({{v:ind22_C}}) and transport ({{v:ind22_H}}), where net production taxes rose only {{v:indtx22_C}} and {{v:indtx22_H}}, supplied {{v:ind22_CH}} of it; accommodation and food ({{v:ind22_I}}, with {{v:indtx22_I}} of subsidy withdrawn) is the clearest case of unwinding. Over 2020–22 together profits ran ahead of the yardstick on both measures, by {{v:cu_2022}} before subsidies and {{v:ha_cu_2022}} after, but after subsidies the excess is all in 2020 ({{v:ha_u_2020}}), while support was being paid; 2022 itself was {{v:ha_u_2022}}.

**Five countries, each against its own yardstick.** Each country’s gain is set against a yardstick fitted on its own growth, outside 2020–23:

| Points of output | 2022 gain | 2022 miss | Typical miss | Miss since 2019, at 2025 | Gain since 2019, at 2025 |
|---|---:|---:|---:|---:|---:|
| Germany | {{v:cp_DE_2022}} | {{v:cm22_DE}} | {{v:cs_DE}} | {{v:cmc25_DE}} | {{v:cc25_DE}} |
| France | {{v:cp_FR_2022}} | {{v:cm22_FR}} | {{v:cs_FR}} | {{v:cmc25_FR}} | {{v:cc25_FR}} |
| Italy | {{v:cp_IT_2022}} | {{v:cm22_IT}} | {{v:cs_IT}} | {{v:cmc25_IT}} | {{v:cc25_IT}} |
| Spain | {{v:cp_ES_2022}} | {{v:cm22_ES}} | {{v:cs_ES}} | {{v:cmc25_ES}} | {{v:cc25_ES}} |
| Netherlands | {{v:cp_NL_2022}} | {{v:cm22_NL}} | {{v:cs_NL}} | {{v:cmc25_NL}} | {{v:cc25_NL}} |

*Profits before production subsidies. 2020–25 are in `table_countries_split.csv`; the yardsticks are computed in `analyse.py`.*

The 2022 gain beat its own yardstick in four of the five, by most in Germany and Spain; France is the exception. Spain’s yardstick slopes the wrong way ({{v:cb_ES}} per point of growth, against {{v:cb_DE}} to {{v:cb_NL}} elsewhere), so its miss is the least reliable. By 2025 the gain since 2019 was below zero in four of the five, France again the exception. Against their own yardsticks the picture is mixed: Spain and the Netherlands are below, Germany ({{v:cmc25_DE}}), France and Italy above. Across the five countries and the years 2000–2025 ({{v:pn_n}} observations), the growth link is {{v:pn_b_c}} (standard error {{v:pn_se_c}}) allowing for country differences, but {{v:pn_b_cy}} ({{v:pn_se_cy}}) once each year’s common shock is allowed for: the yardstick describes good and bad years, not why profits move with them.

{{chart:shares}}

**Margins on sales were lower in 2022 than in 2019.** From 2019 to 2022 inputs’ share of output rose {{v:d_inputs_2019_2022_abs}} points; labour’s share gave up {{v:d_labour_2019_2022_abs}} and profits’ {{v:d_profits_2019_2022_abs}}. Within industries the headline margin moved {{v:hist_2020}} in 2020, {{v:hist_2021}} in 2021 and {{v:hist_2022}} in 2022, each at the previous year’s weights (together {{v:hist_sum_20_22}}); from 2019 to 2022 at 2019 weights it moved {{v:within_19_22}}, and between {{v:mx_min_2022}} and {{v:mx_max_2022}} on 18 variants (all in `table_measures.csv`). In 2023 it moved {{v:hist_2023}}, the most in 2000–2025, but that is mostly arithmetic: inputs got cheaper, and a constant split of value added alone gives {{v:nl_2023}}.

{{chart:industries}}

**Energy, a subsidy story in 2022.** Energy’s headline margin fell from {{v:m_D_2019}}% to {{v:m_D_2022}}%, but its other taxes less subsidies on production went from {{v:tx_D_EA20_2019}}% of its output to {{v:tx_D_EA20_2022}}%. Before them its margin went from {{v:pre_D_EA20_2019}}% to {{v:pre_D_EA20_2022}}%. A hypothesis, not tested here: support for renewable producers shrinks when wholesale prices rise, so market revenue replaced subsidy.

{{chart:deflator}}

**The deflator view, and 2026.** Per unit of real GDP, profits rose {{v:g_upr_2022}}% in 2022 and unit labour costs {{v:g_ulc_2022}}%. In {{v:lastq}} profits again supplied {{v:q_profit_share_lastq_pct}}% of the deflator’s rise ({{v:q_profits_2026Q3}} of {{v:q_deflator_2026Q3}} points). That is one quarter: over 2026’s first three quarters, profits’ share of pay plus profits ({{v:qs_2026}}%) was {{v:qs_d_25_26_abs}} points below 2025’s.

## The argument

What the data show: margins on sales were lower in 2022 than in 2019; profits’ share of value added rose in 2021 about as the recovery predicts and in 2022 by more, before subsidies; over 2020–22 it ran ahead of growth on both treatments of subsidies; and by 2025 the share was back at its 2019 level, though against the yardstick about {{v:cu25_gone_pct}}% of the excess has gone.

> **Hypothesis.** In 2022 prices rose ahead of pay. Firms passed on the cost shock quickly, and more fully than in normal years, while pay, set in contracts and wage rounds, followed a year or two later. As pay caught up in 2024–25, profits’ share fell back.

Two readings fit the data less well. **Pure recovery**, in which profits’ share simply followed growth, fits 2021 but misses 2022 by {{v:u_2022}}, and cannot explain why Germany, which grew least in 2022 ({{v:cg_DE_2022}}%), gained most. **A lasting shift to profits**, the strong form of “greedflation”, predicts that the share stays high; in 2025 it was about its 2019 level, the lowest of 1999–2019.

The hypothesis is close to the account often called sellers’ inflation, in which profits lead and wages catch up. The page does not separate firms pricing the shock deliberately from pay simply lagging prices; in these accounts the two look the same. What it adds is a size, about {{v:u_2022}} points of output in 2022 (about {{v:u_2022_va}} points of value added) more than growth explains, and a duration: back to the 2019 level by 2025.

The test is 2026. Growth in the first three quarters was {{v:gr_2026_ytd}}% and import prices were up {{v:imp_2026_ytd}}%. The yardstick predicts {{v:g_pred_2026}}. A gain of {{v:t6}} or more, to two decimals, would mean profits taking a larger share again in a slow year: about a {{v:t6_fa_pct}}% chance if the claim is right (with the yardstick’s own uncertainty, {{v:t6_fa_pct_pe}}%). In 2000–2025 the gain was {{v:t6}} or more, to two decimals, in {{v:t6_years_hist}}. A repeat of 2022’s miss would cross the line about {{v:t6_power_pct}}% of the time. The quarterly accounts already point to a pass, so the test is a check on “did not last” rather than an open question.

## Objections and replies

**“Profits per unit of real GDP rose faster than prices: that is profit-led inflation.”** For 2022 the page agrees that profits took more than growth explains. It disagrees that this was a lasting shift.

**“The yardstick is a correlation.”** It is. Growth is not a cause the page has isolated, and across countries the link vanishes once common year effects are allowed for. The yardstick is used only to say which years were ordinary for profits’ share; 2022 was not.

**“Classical standard errors on 22 yearly points are too small.”** Misses in successive years are correlated ({{v:y_ac}}), so they may understate the uncertainty, and the page allows for that in the six-year spread. The 2022 miss is still larger than any in the yardstick years.

## Limits

- “Before production subsidies” removes other subsidies on production only. Subsidies on products stay inside output at basic prices and are not removed.
- Output includes sales between firms, so margins on sales average over long and short supply chains; the split of value added does not have that problem.
- The sections are broad, and euro-area manufacturing detail is not published in every year.
- Annual data give few points: {{v:y_n}} yardstick years and one episode.
- This page does not compare its results with firm-level studies of markups or with central banks’ published decompositions, and does not test pay against prices directly.
- In real estate, {{v:l68a_share}}% of output in {{v:l68a_year}} was rent that owner-occupiers are deemed to pay themselves.

## Sources

- Eurostat, [National accounts aggregates by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64/default/table), nama_10_a64: P1, P2, B1G, D1, D29X39, B2A3N, current prices, million euro.
- Eurostat, [National accounts employment data by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64_e/default/table), nama_10_a64_e: EMP_DC, SAL_DC, thousand persons.
- Eurostat, [GDP and main components (output, expenditure and income), quarterly](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table), namq_10_gdp: B1GQ, D1, B2A3G, D2X3, P7, seasonally and calendar adjusted.
- Every file, series code and calculation: [data sources for this piece](../../data/profits-or-wages/SOURCES.md).

## Revision history

- 19 December 2026: first published after eight rounds of review by a panel of five AI reviewers, under the owner’s eight-round rule, with corrections from the eighth round.
- 22 December 2026: key findings box added under the headline (three findings, the headline number and a confidence rating with its reason, every figure drawn from the page’s own data); no claim or figure changed.

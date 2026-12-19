---
title: Did profits or wages drive euro-area inflation?
topic: Inflation
standfirst: Profits, counted per unit of output. But firms did not price above their costs: outside energy, their margin on sales held in 2022 while dearer inputs took a bigger slice of every euro. Profits came through the shock far better than wages, without margins widening.
summary: From 2019 to 2022 inputs’ share of euro-area sales rose {{v:d_inputs_2019_2022_abs}} points; labour’s share fell {{v:d_labour_2019_2022_abs}} and the margin on sales {{v:d_profits_2019_2022_abs}}, to its lowest in the series from {{v:first_year}}; outside energy, margins within industries were unchanged ({{v:noD_19_22}} points).
description: Eurostat’s national accounts by industry show that euro-area firms’ margin on sales fell to its lowest since the series began in 1999 in 2022, and held outside energy, even as profits’ share of value added rose: dearer inputs squeezed labour’s share of sales far more than profits’.
claim: Outside energy, euro-area firms pass a rise in input costs on in proportion and no more, so their margin on sales holds while wages fall behind. On that reading, 2026’s rise in profits per unit of output will not show up as wider margins outside energy.
evidence: Margin on sales: **{{v:profits_2019}}%** in 2019, **{{v:profits_2022}}%** in 2022, the lowest since {{v:first_year}}; within industries **{{v:within_19_22}} points**, of which energy **{{v:c1922_D}}**. Inputs’ share of sales **{{v:d_inputs_2019_2022}}**; labour’s **{{v:d_labour_2019_2022}}**, profits’ **{{v:d_profits_2019_2022}}** (**−{{v:prop_labour}}** and **−{{v:prop_profits}}** if shared in proportion to value added).
objection: Passing costs on in proportion is what “sellers’ inflation” means: profits kept pace with prices while wages fell behind, and profits’ share of value added rose **{{v:d_profit_va_2019_2022_abs}} points**. And outside energy, margins widened in 2023 (**{{v:noD_22_23}}**).
reply: On how income was split, agreed: profits were protected and wages were not. What did not happen is pricing above total costs: the markup over costs was {{v:markup_2019}}% in 2019 and {{v:markup_2022}}% in 2022. The 2023 rise came as import prices fell and was gone by 2025.
disproof: Eurostat’s first annual accounts by industry for 2026 (due during 2027) show the margin on sales outside energy up **{{v:tx_thresh}} points or more** on 2025 (previous-year weights): seen in {{v:tx_n_above}} of {{v:test_n_hist}} years since 2000, and in {{v:tx_imp2_above_n}} of the {{v:tx_imp2_n}} years when import prices rose 2% or more.
disproof_short: The 2026 annual accounts by industry (due 2027) showing the euro-area margin on sales outside energy up 0.20 points or more on 2025.
questions: Did greedflation happen in the euro area? | Why did profits rise in 2022 if margins fell?
status: draft
published: 2026-12-19
run: 52
---

## The short answer

Counted the usual way, per unit of real output, profits supplied about half the rise in the euro area’s domestic prices in 2022 and 2023. The GDP deflator, the price of what the economy itself produces, rose {{v:a_deflator_2022}}% in 2022; profits contributed {{v:a_profits_2022}} points, labour costs {{v:a_labour_2022}} and taxes {{v:a_taxes_2022}} (the parts are rounded and add up to {{v:a_sumparts_2022}}). In the {{v:lastq_words}} profits again supplied {{v:q_profits_2026Q3}} of {{v:q_deflator_2026Q3}} points.

But a firm’s profit per unit of output can rise without its margin rising. Measured against whole sales, the picture changes. From 2019 to 2022, intermediate inputs (energy, materials, bought-in services) took {{v:d_inputs_2019_2022_abs}} points more of every hundred euros of output. Labour’s share fell {{v:d_labour_2019_2022_abs}} points and profits’ share, the margin on sales, {{v:d_profits_2019_2022_abs}}, to {{v:profits_2022}}%, the lowest in the series from {{v:first_year}}. Within industries the margin fell {{v:within_19_22_abs}} points, almost all of it in energy; elsewhere it held.

So the answer depends on the question. Did firms price above their costs? Outside energy, no. Did profits do better than wages? Yes, clearly: had the squeeze been shared in proportion to each one’s part of value added, labour would have lost {{v:prop_labour}} points of sales and profits {{v:prop_profits}}; labour lost {{v:d_labour_2019_2022_abs}} and profits {{v:d_profits_2019_2022_abs}}.

## Background

A firm’s sales pay for four things: its inputs, its staff, taxes on production, and what is left, its gross profit. Value added is sales less inputs. When inputs get dearer and a firm keeps the same percentage markup over all its costs, its profit rises in euros and its margin on sales stays the same: with a markup μ over costs, the margin on sales is μ ÷ (1 + μ). Its share of value added rises, though, because value added has become a smaller part of sales.

That matters for the usual test. The standard split of the GDP deflator into labour costs, profits and taxes per unit of output runs on value added. It is exact arithmetic, but it cannot tell a firm that raised its markup from one that kept its markup on a bigger bill. The margin on sales can. The value-added split answers a different question: how income was divided between profits and wages.

## Data and method

All figures come from Eurostat’s national accounts, downloaded on 19 December 2026 and saved as CSV files on this site.

- **Annual accounts by industry** (nama_10_a64), 1999 to 2025, current prices, for the 20 euro countries and for Germany, France, Italy, Spain and the Netherlands: output (P1), intermediate consumption (P2), gross value added (B1G), compensation of employees (D1, wages and employers’ social contributions), other taxes less subsidies on production (D29X39) and net operating surplus and mixed income (B2A3N). Profits are value added less compensation less those taxes: gross operating surplus plus the mixed income of the self-employed. The margin on sales is profits over output. The 20 NACE sections add up to the published total in every year.
- **Quarterly national accounts** (namq_10_gdp), seasonally adjusted, to {{v:lastq}}: GDP, compensation, gross operating surplus and mixed income, and taxes less subsidies on production and imports, at current prices, real GDP and the import deflator. Each income per unit of real GDP gives the deflator split.
- **Within industries.** A fall in the margin could come from output shifting towards low-margin industries, energy above all in 2022. So each industry’s share of output is held at the starting year’s value and the changes in each industry’s own margin are added up. 2019 to 2022 uses 2019 weights; single years use the previous year’s. Totals are summed unrounded and rounded once.
- **Self-employed pay.** Mixed income is partly a wage. As a check, an imputed wage is subtracted: the number of self-employed times compensation per employee in the same industry (nama_10_a64_e).
- **Base year.** The comparison starts in 2019, not 2021. In 2020 and 2021 subsidies on production, such as pandemic wage support, ran far above normal (net production taxes fell from {{v:taxes_2019}}% of output to {{v:taxes_2021}}%), which swelled operating surplus; their end in 2022 would count as a fall in margins from 2021 ({{v:within_21_22}} points within industries). Other base years give the same sign: in {{v:rob_2022_neg_n}} of {{v:rob_n}} combinations of base year (2015 to 2019) and measure (gross, net, self-employed pay imputed), the margin within industries was lower in 2022.

## Findings

{{chart:deflator}}

**On value added, profits led.** The deflator rose {{v:a_deflator_2022}}% in 2022 and {{v:a_deflator_2023}}% in 2023. Profits per unit of real output rose {{v:g_upr_2022}}% and {{v:g_upr_2023}}%; labour costs per unit {{v:g_ulc_2022}}% and {{v:g_ulc_2023}}%. Profits’ share of value added rose from {{v:profit_va_2019}}% in 2019 to {{v:profit_va_2022}}% in 2022, though most of that came by 2021 ({{v:profit_va_2021}}%), when subsidies were high. By 2025 it was {{v:profit_va_2025}}%.

**On sales, they did not.** The lead chart shows it. Between 2019 and 2022 inputs’ share of output went from {{v:inputs_2019}}% to {{v:inputs_2022}}%. Of the {{v:d_inputs_2019_2022_abs}} points, labour’s share gave up {{v:d_labour_2019_2022_abs}} ({{v:labour_part_2022_pct}}%) and the margin on sales {{v:d_profits_2019_2022_abs}} ({{v:profit_part_2022_pct}}%), with net production taxes the rest. The markup over total costs went from {{v:markup_2019}}% to {{v:markup_2022}}%. Net of depreciation the margin went from {{v:net_2019}}% to {{v:net_2022}}%, also the lowest in the series; depreciation fell from {{v:cfc_2019}}% to {{v:cfc_2022}}% of output.

**Energy, and nothing else.** With industries’ shares of output held at 2019 values, the margin fell {{v:within_19_22_abs}} points to 2022. Energy (electricity, gas and steam) supplied {{v:c1922_D}}: its margin fell from {{v:m_D_2019}}% to {{v:m_D_2022}}% as its inputs rose from {{v:ic_D_2019}}% to {{v:ic_D_2022}}% of its output. The other industries together moved {{v:noD_19_22}}. Trade ({{v:c1922_G}}) and transport ({{v:c1922_H}}) widened their margins, the best evidence for the rival view; information and health ({{v:c1922_J}}, {{v:c1922_Q}}) narrowed theirs. With the self-employed wage imputed, the whole economy moved {{v:within_adj_2019_2022}}; in market industries without real estate, the public services and energy, reweighted, {{v:within_mktnoD_2019_2022}}.

{{chart:industries}}

**Energy’s squeeze was not euro-wide.** Its margin fell from {{v:m_FR_D_2019}}% to {{v:m_FR_D_2022}}% in France and from {{v:m_DE_D_2019}}% to {{v:m_DE_D_2022}}% in Germany, but rose in Spain ({{v:m_ES_D_2019}}% to {{v:m_ES_D_2022}}%) and the Netherlands ({{v:m_NL_D_2019}}% to {{v:m_NL_D_2022}}%). The accounts do not say why. Differences in regulated prices are one possible reason, which these data cannot test.

**Margins widened in 2023.** As import prices fell {{v:a_imports_2023_abs}}% in 2023, the margin on sales rose {{v:d_profits_2022_2023_abs}} points, to {{v:profits_2023}}%; within industries (2022 weights) {{v:within_22_23}}. {{v:top3_22_23}} supplied {{v:top3_22_23_sum}} between them. Energy’s margin went back to {{v:m_D_2023}}%, about its 2019 level. Real estate’s rose from {{v:m_L_2022}}% in 2022 to {{v:m_L_2023}}% as its inputs fell from {{v:ic_L_2022}}% to {{v:ic_L_2023}}% of its output. Manufacturing’s, {{v:m_C_2019}}% in 2019, reached {{v:m_C_2023}}% and was {{v:m_C_2025}}% in 2025. Outside energy the 2023 rise was {{v:noD_22_23}}.

**And narrowed again by 2025.** The margin on sales was {{v:profits_2025}}% in 2025, slightly below {{v:profits_2019}}% in 2019; within industries the change since 2019 is {{v:within_19_25}} points, and {{v:noD_19_25}} outside energy. Labour’s share of output came back to {{v:labour_2025}}%, from {{v:labour_2022}}% in 2022.

{{chart:years}}

**The pattern across {{v:test_n_hist}} years.** The yearly change in the margin within industries has a standard deviation of {{v:hist_sd}} points. It fell {{v:hist_2022_abs}} in 2022 (from 2021, so including the end of the subsidies), the largest fall since 2000, and rose {{v:hist_2023}} in 2023, the largest rise. In the {{v:shock_n}} years when import prices rose 4% or more ({{v:shock_years}}), the changes were {{v:shock_changes}}. Across 2001–2025, a 10% rise in import prices goes with a change in the margin of {{v:reg_b_imp10}} points in the same year (standard error {{v:reg_se_imp10}}) and {{v:reg_b_lag10}} the year after (standard error {{v:reg_se_lag10}}). Without 2022 and 2023 the same-year link is weak ({{v:reg_ex_b_imp10}}, standard error {{v:reg_ex_se_imp10}}), and there is no sign of margins catching up the year after ({{v:reg_ex_b_lag10}}, standard error {{v:reg_ex_se_lag10}}). Most of the evidence comes from one episode.

**Five countries.** From 2019 to 2022 the margin on sales fell in {{v:cty_margin_fell_n}} of the five countries checked:

| | Margin, 2019 | 2022 | Change | Within industries | Profit share of value added, change |
|---|---:|---:|---:|---:|---:|
| Germany | {{v:cty_m_DE_2019}}% | {{v:cty_m_DE_2022}}% | {{v:cty_dm_DE}} | {{v:cty_within_DE}} | {{v:cty_dv_DE}} |
| France | {{v:cty_m_FR_2019}}% | {{v:cty_m_FR_2022}}% | {{v:cty_dm_FR}} | {{v:cty_within_FR}} | {{v:cty_dv_FR}} |
| Italy | {{v:cty_m_IT_2019}}% | {{v:cty_m_IT_2022}}% | {{v:cty_dm_IT}} | {{v:cty_within_IT}} | {{v:cty_dv_IT}} |
| Spain | {{v:cty_m_ES_2019}}% | {{v:cty_m_ES_2022}}% | {{v:cty_dm_ES}} | {{v:cty_within_ES}} | {{v:cty_dv_ES}} |
| Netherlands | {{v:cty_m_NL_2019}}% | {{v:cty_m_NL_2022}}% | {{v:cty_dm_NL}} | {{v:cty_within_NL}} | {{v:cty_dv_NL}} |
| **Euro area** | **{{v:cty_m_EA20_2019}}%** | **{{v:cty_m_EA20_2022}}%** | **{{v:cty_dm_EA20}}** | **{{v:within_19_22}}** | **{{v:cty_dv_EA20}}** |

*Margin: profits as a share of output. Changes 2019 to 2022, percentage points; within industries at 2019 weights.* In Germany and Italy profits’ share of value added rose while their margin on sales fell. The Netherlands is the exception: its mining and quarrying industry, which includes gas extraction, saw its margin go from {{v:m_NL_B_2019}}% to {{v:m_NL_B_2022}}%.

## The argument

The data show two things that look contradictory and are not. Per unit of real output, profits rose faster than prices in 2022, and on that count they led inflation. As a share of sales, profits fell, to their lowest since {{v:first_year}}. Both are true because inputs became a much larger part of sales.

> **Hypothesis.** Outside energy, euro-area firms passed dearer inputs on in proportion and no more: their markup over total costs held. Wages, mostly set in advance, did not keep up, so labour’s share of sales fell most. This is the simplest account that fits 2022, and it makes a forecast for 2026.

The rival is that firms used a general rise in costs to raise their markups. It predicts margins on sales widening as costs jump. In 2022 they did not: they fell in energy and held elsewhere. The rival fits 2023 better, when margins rose outside energy ({{v:noD_22_23}}) as input prices fell; but that rise had gone by 2025.

Two things this does not settle. First, proportional pass-through is itself a choice: firms could have absorbed part of the shock, and outside energy, on average, they did not. If “sellers’ inflation” means that, the data support it. Second, the data cannot show intent; a margin that held could reflect firms pricing to what the market would bear. The test below is about outcomes.

The same reading applies to 2026. Import prices in the first {{v:n_q26}} quarters were {{v:imp_2026_ytd}}% above a year earlier, rising to {{v:q_imports_2026Q3}}% in the third quarter, when profits supplied {{v:q_profit_share_lastq_pct}}% of the deflator’s rise. If firms are passing costs on in proportion, the annual accounts for 2026 will show margins outside energy flat. A rise of {{v:tx_thresh}} points or more, which has happened in {{v:tx_n_above}} of {{v:test_n_hist}} years since 2000 ({{v:tx_years_above}}), would count against the hypothesis.

## Objections and replies

**“Profits kept pace and wages did not: that is profit-led inflation.”** On the split of income, yes, and the proportional benchmark shows how far: profits gave up {{v:d_profits_2019_2022_abs}} points of sales against {{v:prop_profits}} in proportion. But the question most often asked is whether firms raised prices beyond their costs. Outside energy, in 2022, they did not.

**“Margins did widen, in 2023.”** They did: {{v:within_22_23}} points within industries, the largest yearly rise since 2000, and {{v:noD_22_23}} outside energy. By 2025 the margin within industries was {{v:within_19_25_abs}} points below 2019. A lasting rise in market power would not reverse within two years.

**“Mixed income is not profit.”** Imputing a wage to the self-employed lowers the level of profits and turns the 2019–2022 fall within industries into no change ({{v:within_adj_2019_2022}}). It does not turn it into a rise.

**“Gross profit includes depreciation.”** Net of it, the margin fell from {{v:net_2019}}% to {{v:net_2022}}% ({{v:d_net_2019_2022}} points, against {{v:d_profits_2019_2022}} gross), and {{v:within_net_2019_2022}} within industries.

## Limits

- Output is valued at basic prices and includes sales between firms, so the margin is an average over long and short supply chains.
- The sections are broad. Manufacturing covers food, chemicals and cars; a finer split is not published for the euro area in every year to 2025.
- In real estate, {{v:l68a_share}}% of output in {{v:l68a_year}} was rent that owner-occupiers are deemed to pay themselves; public services are valued mostly at cost. The 2022 result holds without them ({{v:within_mkt_2019_2022}} points, reweighted).
- The test rests heavily on 2022–23. In other years the link between import prices and margins is weak.
- Annual data cannot show the order of events within a year; the quarterly accounts do not publish output by industry. This page does not compare its results with firm-level studies of markups.

## Sources

- Eurostat, [National accounts aggregates by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64/default/table), nama_10_a64: P1, P2, B1G, D1, D29X39, B2A3N, current prices, million euro.
- Eurostat, [National accounts employment data by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64_e/default/table), nama_10_a64_e: EMP_DC, SAL_DC, thousand persons.
- Eurostat, [GDP and main components (output, expenditure and income), quarterly](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table), namq_10_gdp: B1GQ, D1, B2A3G, D2X3, P3, P7, seasonally and calendar adjusted.
- Every file, series code and calculation: [data sources for this piece](../../data/profits-or-wages/SOURCES.md).

## Revision history

- 19 December 2026: first draft.

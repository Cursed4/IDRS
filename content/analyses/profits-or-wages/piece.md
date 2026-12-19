---
title: Did profits or wages drive euro-area inflation?
topic: Inflation
standfirst: Neither, quite. Counted per unit of output, profits supplied half the rise in domestic prices in 2022. But firms’ margins on sales did not widen: dearer energy and materials took a bigger slice of every euro of sales, and it came mostly out of wages’ slice.
summary: From 2019 to 2022 inputs’ share of euro-area sales rose {{v:d_inputs_2019_2022_abs}} points; labour’s share fell {{v:d_labour_2019_2022_abs}} and the margin on sales {{v:d_profits_2019_2022_abs}}, to its lowest since {{v:first_year}}, though profits’ share of value added rose {{v:d_profit_va_2019_2022_abs}}.
description: Eurostat’s national accounts by industry show that euro-area firms’ profit margins on sales fell to their lowest since 1999 in 2022 even as profits’ share of value added rose: dearer inputs squeezed wages’ share of sales, not profits’. Margins widened in 2023 as input prices fell and were back at their 2019 level by 2025.
claim: When input prices jump, euro-area firms’ margins on sales hold or narrow, and the profit-led rise in domestic prices that the GDP deflator shows comes from dearer inputs and lagging wages. On that reading, 2026’s profit-led rise will not show up as wider margins either.
evidence: Margin on sales (profits over output): **{{v:profits_2019}}%** in 2019, **{{v:profits_2022}}%** in 2022, the lowest since {{v:first_year}}; within industries **{{v:within_19_22}} points**. Inputs’ share of output **{{v:d_inputs_2019_2022}} points**, labour’s **{{v:d_labour_2019_2022}}**. Yet profits supplied **{{v:a_profits_2022}}** of the GDP deflator’s **{{v:a_deflator_2022}}%** rise in 2022.
objection: A margin on sales is the wrong yardstick: a fixed markup on dearer inputs still swells profits in euros, which is profit-led inflation. And margins did widen in 2023, by **{{v:hist_2023}} points**, the most since 2000.
reply: Profits in euros did rise; what did not happen in 2022 is pricing above the rise in costs. The 2023 widening came as import prices fell {{v:a_imports_2023_abs}}%, led by energy’s recovery from its 2022 squeeze, and by 2025 margins within industries were {{v:within_19_25_abs}} points below 2019.
disproof: Eurostat’s first annual accounts by industry for 2026 (due during 2027) show the euro area’s margin on sales, within industries, up **{{v:test_thresh}} points or more** on 2025: a rise seen in {{v:test_n_above}} of {{v:test_n_hist}} years since 2000 and in none of the {{v:shock_n}} years when import prices rose 4% or more.
disproof_short: The 2026 annual accounts by industry (due 2027) showing the euro-area margin on sales up 0.40 points or more on 2025, within industries.
questions: Did greedflation happen in the euro area? | Why did profits rise in 2022 if margins fell?
status: draft
published: 2026-12-19
run: 52
---

## The short answer

Neither, quite. In 2022 the euro area’s GDP deflator, the price of what the economy itself produces, rose {{v:a_deflator_2022}}%. Counted the usual way, per unit of real output, profits supplied {{v:a_profits_2022}} points of that, labour costs {{v:a_labour_2022}} and taxes {{v:a_taxes_2022}}. On that count profits drove half the rise, and they did so again in the {{v:lastq_words}} ({{v:q_profits_2026Q3}} of {{v:q_deflator_2026Q3}} points).

But a firm’s profit per unit of output can rise without its margin rising. Look at whole sales rather than value added and the picture turns over. From 2019 to 2022, intermediate inputs (energy, materials, bought-in services) took {{v:d_inputs_2019_2022_abs}} points more of every hundred euros of output. Labour’s share fell {{v:d_labour_2019_2022_abs}} points and profits’ share, the margin on sales, fell {{v:d_profits_2019_2022_abs}}, to {{v:profits_2022}}%, the lowest in the {{v:n_years}} years on file. Firms did not widen their margins in 2022. Wages, set in advance, fell behind.

Margins did widen in 2023, as input prices fell, and by 2025 they were back at their 2019 level. My reading is that firms price off their costs with a lag, so margins are squeezed when input costs jump and recover when they fall. That is a hypothesis, tested below against the rival that firms used the shock to raise margins.

## Background

A firm’s sales pay for four things: its inputs, its staff, taxes on production, and what is left, its gross profit. Value added is sales less inputs. So when inputs get dearer and a firm keeps the same percentage margin on its sales, profits rise in euros, and their share of value added rises too, because value added has become a smaller part of sales. Nothing in that needs a firm to raise its margin.

That matters for the usual test. The standard split of the GDP deflator into labour costs, profits and taxes per unit of output runs on value added. It is exact arithmetic, but it cannot tell a firm that widened its margin from one that kept its margin on a bigger bill. The margin on sales can.

## Data and method

All figures come from Eurostat’s national accounts, downloaded on 19 December 2026 and saved as CSV files on this site.

- **Annual accounts by industry** (nama_10_a64), 1999 to 2025, current prices, for the 20 euro countries and for Germany, France, Italy, Spain and the Netherlands: output (P1), intermediate consumption (P2), gross value added (B1G), compensation of employees (D1) and other taxes less subsidies on production (D29X39). Profits are value added less compensation less those taxes, which is gross operating surplus plus the mixed income of the self-employed. The margin on sales is profits over output. The 20 NACE sections, agriculture to households as employers, add up to the published total in every year.
- **Quarterly national accounts** (namq_10_gdp), seasonally adjusted, to {{v:lastq}}: GDP, compensation of employees, gross operating surplus and mixed income, and taxes less subsidies on production and imports, at current prices and in chain-linked volumes, and the import deflator. Each income per unit of real GDP gives the deflator split.
- **Within industries.** A fall in the margin could come from output shifting towards low-margin industries, energy above all in 2022. So I also hold each industry’s share of output fixed and add up the changes in each industry’s own margin.
- **Self-employed pay.** Mixed income is partly a wage. As a check I subtract an imputed wage for the self-employed: their number times compensation per employee in the same industry (nama_10_a64_e).
- **Base year.** I compare with 2019, not 2021. In 2020 and 2021 subsidies on production, such as pandemic wage support, ran far above normal (net production taxes fell from {{v:taxes_2019}}% of output to {{v:taxes_2021}}%), which swelled operating surplus; their end in 2022 would count as a fall in margins from 2021 ({{v:within_21_22}} points within industries).

## Findings

{{chart:deflator}}

**On value added, profits did lead.** The deflator rose {{v:a_deflator_2022}}% in 2022 and {{v:a_deflator_2023}}% in 2023. Profits per unit of real output rose {{v:g_upr_2022}}% and {{v:g_upr_2023}}%; labour costs per unit {{v:g_ulc_2022}}% and {{v:g_ulc_2023}}%. Profits’ share of value added rose from {{v:profit_va_2019}}% in 2019 to {{v:profit_va_2022}}% in 2022 and {{v:profit_va_2023}}% in 2023, though most of that rise came by 2021 ({{v:profit_va_2021}}%), when subsidies were high. By 2025 it was {{v:profit_va_2025}}%.

**On sales, they did not.** The lead chart shows the turn. Between 2019 and 2022 inputs’ share of output went from {{v:inputs_2019}}% to {{v:inputs_2022}}%. Of the {{v:d_inputs_2019_2022_abs}} points, labour’s share gave up {{v:d_labour_2019_2022_abs}} ({{v:labour_part_2022_pct}}%) and the margin on sales {{v:d_profits_2019_2022_abs}} ({{v:profit_part_2022_pct}}%), with net production taxes the rest. A margin of {{v:profits_2022}}% was the lowest since {{v:first_year}}; the highest was {{v:margin_max}}% in {{v:margin_max_year}}.

**Not a quirk of the mix of industries.** With industries’ shares of output held at 2019 values, the margin fell {{v:within_19_22_abs}} points to 2022; {{v:up_19_22_n}} of {{v:n_sections}} industries had a higher margin in 2022 than in 2019. Energy, whose margin fell from {{v:m_D_2019}}% to {{v:m_D_2022}}% as its inputs rose from {{v:ic_D_2019}}% to {{v:ic_D_2022}}% of its output, supplied {{v:c1922_D}} points; without energy the change is {{v:within_noD_2019_2022}}. Imputing a wage to the self-employed gives {{v:within_adj_2019_2022}}; leaving out real estate and the public services, whose output is mostly valued at cost or imputed, {{v:within_mkt_2019_2022}}. Trade ({{v:c1922_G}}) and transport ({{v:c1922_H}}) widened their margins, and they are the case for the rival view; they were outweighed elsewhere.

{{chart:industries}}

**Margins widened in 2023.** As import prices fell {{v:a_imports_2023_abs}}% in 2023, the margin on sales rose {{v:d_profits_2022_2023_abs}} points, to {{v:profits_2023}}%; within industries {{v:within_22_23}} at 2019 weights. {{v:top3_22_23}} supplied {{v:top3_22_23_sum}} points between them. Energy’s margin went back to {{v:m_D_2023}}%, about where it had been in 2019. Manufacturing’s rose from {{v:m_C_2019}}% in 2019 to {{v:m_C_2023}}% and was still {{v:m_C_2025}}% in 2025. Real estate’s rose from {{v:m_L_2022}}% to {{v:m_L_2023}}% as its inputs fell from {{v:ic_L_2022}}% to {{v:ic_L_2023}}% of its output.

**And narrowed again by 2025.** The margin on sales was {{v:profits_2025}}% in 2025, against {{v:profits_2019}}% in 2019; within industries the change since 2019 is {{v:within_19_25}} points ({{v:within_adj_2019_2025}} with the self-employed wage imputed). Labour’s share of output came back to {{v:labour_2025}}%, from {{v:labour_2022}}% in 2022.

{{chart:years}}

**The pattern across 26 years.** The yearly change in the margin, within industries, has a standard deviation of {{v:hist_sd}} points. It fell {{v:hist_2022_abs}} in 2022, the largest fall since 2000, and rose {{v:hist_2023}} in 2023, the largest rise. In the {{v:shock_n}} years when import prices rose 4% or more ({{v:shock_years}}), the changes were {{v:shock_changes}}: none above {{v:shock_max}}. Across 2001–2025, a 10% rise in import prices goes with a change in the margin of {{v:reg_b_imp10}} points the same year (standard error {{v:reg_se_imp10}}), controlling for the year before. Without 2022 and 2023 the link is weak: {{v:reg_ex_b_imp10}} (standard error {{v:reg_ex_se_imp10}}). So most of the evidence comes from one episode.

**Five countries.** From 2019 to 2022 the margin on sales fell in {{v:cty_margin_fell_n}} of the five countries checked:

| | Margin, 2019 | 2022 | Change | Within industries | Share of value added, change |
|---|---:|---:|---:|---:|---:|
| Germany | {{v:cty_m_DE_2019}}% | {{v:cty_m_DE_2022}}% | {{v:cty_dm_DE}} | {{v:cty_within_DE}} | {{v:cty_dv_DE}} |
| France | {{v:cty_m_FR_2019}}% | {{v:cty_m_FR_2022}}% | {{v:cty_dm_FR}} | {{v:cty_within_FR}} | {{v:cty_dv_FR}} |
| Italy | {{v:cty_m_IT_2019}}% | {{v:cty_m_IT_2022}}% | {{v:cty_dm_IT}} | {{v:cty_within_IT}} | {{v:cty_dv_IT}} |
| Spain | {{v:cty_m_ES_2019}}% | {{v:cty_m_ES_2022}}% | {{v:cty_dm_ES}} | {{v:cty_within_ES}} | {{v:cty_dv_ES}} |
| Netherlands | {{v:cty_m_NL_2019}}% | {{v:cty_m_NL_2022}}% | {{v:cty_dm_NL}} | {{v:cty_within_NL}} | {{v:cty_dv_NL}} |
| Euro area | {{v:cty_m_EA20_2019}}% | {{v:cty_m_EA20_2022}}% | {{v:cty_dm_EA20}} | {{v:within_19_22}} | {{v:cty_dv_EA20}} |

Margin: profits as a share of output. Share of value added: profits’ share. Changes in percentage points. In Germany and Italy profits’ share of value added rose while their margin on sales fell; the Netherlands is the exception, with both up.

## The argument

The data show two things that look contradictory and are not. Per unit of real output, profits rose faster than prices in 2022, and on that count they led inflation. As a share of sales, profits fell, to their lowest since {{v:first_year}}. Both are true because inputs became a much larger part of sales, so value added became a smaller one.

> **Hypothesis.** Euro-area firms set prices off their costs with a lag. When input costs jump, they pass them on in euros but not in full at once, so the margin on sales narrows; wages, mostly set in advance, lag further, so labour’s share of sales falls most. When input costs fall, prices lag again and margins recover. The rise in profits per unit of output in 2022 was the arithmetic of a near-constant margin on a bigger bill.

The rival is sellers’ inflation: that firms used a general rise in costs as cover to price above it. It predicts margins on sales widening when costs jump. In 2022 they narrowed, within industries and in four of the five countries checked. The rival fits 2023 better: margins rose as costs fell. But that is also what lagged pricing predicts, and the 2023 rise was concentrated in energy, which was regaining its 2019 margin, and in real estate, half of whose output is rent that owner-occupiers are deemed to pay themselves. Without energy the 2023 rise is {{v:within_noD_2022_2023}} points.

What the data cannot show is intent. A margin that barely moved while import prices rose {{v:a_imports_2022}}% is consistent with firms pricing up to whatever the market would bear, if the market would bear no more. The test below is about outcomes, not motives.

The same reading applies to 2026. Import prices in the first {{v:n_q26}} quarters were {{v:imp_2026_ytd}}% above a year earlier, rising to {{v:q_imports_2026Q3}}% in the third quarter, and profits again supplied {{v:q_profit_share_lastq_pct}}% of the deflator’s rise in that quarter. If firms are pricing off costs, the annual accounts for 2026 will show the margin on sales flat or lower.

## Objections and replies

**“A constant margin on dearer inputs is itself profit-led inflation.”** In euros, yes: firms that add a fixed percentage to their costs earn more euros when costs rise. But the question people ask is whether firms raised prices beyond their costs. In 2022 they did not, on average: the margin fell. Profits’ euro gain came with a smaller slice of each euro of sales.

**“Margins did widen, in 2023.”** They did, by {{v:hist_2023}} points within industries, the largest yearly rise since 2000. Relative to 2019 the margin was {{v:within_19_23}} points higher within industries in 2023 ({{v:within_adj_2019_2023}} with the self-employed wage imputed). By 2025 it was {{v:within_19_25}}. A lasting rise in market power would not reverse within two years.

**“Mixed income is not profit.”** Imputing a wage to the self-employed lowers the level of profits but does not change the 2022 result: within industries {{v:within_adj_2019_2022}} points.

**“Gross profit includes depreciation.”** It does; the margin here is gross of the consumption of fixed capital, which I have not taken out. If depreciation rose as a share of output, the net margin fell by more than the gross one.

**“Energy distorts everything.”** Without the energy industry, the margin within the rest moved {{v:within_noD_2019_2022}} points from 2019 to 2022 and {{v:within_noD_2022_2023}} in 2023: flat, then up.

## Limits

- Output is valued at basic prices and includes sales between firms, so the margin is an average over long and short supply chains. An industry’s margin can fall because its inputs rose, while the supplier’s margin rose; the within-industry sum includes both.
- The sections are broad. Manufacturing covers food, chemicals and cars; a finer split is not published for the euro area in every year to 2025.
- In real estate, {{v:l68a_share}}% of output in {{v:l68a_year}} was the rent owner-occupiers are deemed to pay themselves; public services are valued mostly at cost. The 2022 result holds without them ({{v:within_mkt_2019_2022}} points).
- The test of the hypothesis rests heavily on 2022–23. In the other years the link between import prices and margins is weak.
- Annual data cannot show the order of events within a year, and the quarterly accounts do not publish output by industry.

## Sources

- Eurostat, [National accounts aggregates by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64/default/table), nama_10_a64: P1, P2, B1G, D1, D29X39, current prices, million euro.
- Eurostat, [National accounts employment data by industry (up to NACE A*64)](https://ec.europa.eu/eurostat/databrowser/view/nama_10_a64_e/default/table), nama_10_a64_e: EMP_DC, SAL_DC, thousand persons.
- Eurostat, [GDP and main components (output, expenditure and income), quarterly](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table), namq_10_gdp: B1GQ, D1, B2A3G, D2X3, P3, P6, P7, seasonally and calendar adjusted.
- Eurostat, Gross value added and income by A*10 industry breakdowns, quarterly, namq_10_a10, and employment, namq_10_a10_e (saved for the quarterly industry figures in the data files).
- Every file, series code and calculation: [data sources for this piece](../../data/profits-or-wages/SOURCES.md).

## Revision history

- 19 December 2026: first draft.

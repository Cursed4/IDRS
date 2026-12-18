---
title: Do countries with variable-rate mortgages feel rate rises faster?
topic: Monetary policy
standfirst: In household budgets, yes. When the ECB raised rates in 2022–23, borrowers in the euro countries where mortgages float paid more within months; in fixed-rate countries the rise is still arriving. In house prices, no: they fell further where mortgages are fixed. The type of mortgage decided who paid and when; there is no sign that it decided how far housing fell.
summary: From December 2021 to December 2023 the rate on existing mortgages rose {{v:hi_rise}} points in six variable-rate euro countries and {{v:lo_rise}} in five fixed-rate ones, yet real house prices fell {{v:hp_lo_abs}}% in the fixed-rate group and rose {{v:hp_hi}}% in the variable-rate one.
description: ECB data for 18 euro countries show that the 2022–23 rate rises reached existing borrowers' interest bills within months where mortgages are variable and only slowly where they are fixed, but house prices fell no faster and no further in the variable-rate countries.
claim: Variable-rate mortgages passed {{v:hi_pass_r1}}% of the ECB’s 2022–23 rise to existing borrowers by December 2023 (fixed: {{v:lo_pass_r1}}%), yet house prices did not fall further where loans float: across 18 euro countries they did better on average.
evidence: Rate on existing mortgages, December 2021 to December 2023: **+{{v:hi_rise}} points** in six variable-rate countries, **+{{v:lo_rise}}** in five fixed-rate ones (on new loans +{{v:hi_new_rise}} and +{{v:lo_new_rise}}). Real house prices, 2022 Q2 to 2024 Q4: **+{{v:hp_hi}}%** and **{{v:hp_lo}}%**.
objection: The variable-rate countries mostly grew fast (the Baltic states, Portugal, Cyprus). Among the {{v:mature_n}} slower-growing economies, more variable lending went with weaker prices (correlation {{v:mature_corr}}); Finland’s fell {{v:hp_abs_FI}}%.
reply: Granted for comparable economies. Across all 18, allowing for growth, the most variable-rate countries still come out {{v:hp_slope85_ctrl}} points higher, though the 95% range ({{v:hp_slope85_ctrl_lo}} to +{{v:hp_slope85_ctrl_hi}}) includes a modest drag.
disproof: After the ECB’s 2026 rises (+{{v:dfr_rise_26}} points): real house prices in the variable-rate group **3 points or more worse** than in the fixed-rate group from 2026 Q2 to 2027 Q2, whichever one country is left out (Eurostat, about October 2027). Seen in {{v:test_robust_n}} of {{v:test_windows}} such spans since 2008, none since 2012.
disproof_short: Real house prices in the six variable-rate euro countries doing 3 points or more worse than in the five fixed-rate ones from 2026 Q2 to 2027 Q2, with any one country left out.
questions: How fast did the ECB’s rate rises reach mortgage payments? | Did house prices fall more in variable-rate countries?
status: draft
published: 2026-12-18
---

## The short answer

In household budgets, yes. Between July 2022 and September 2023 the European Central Bank raised its deposit rate from {{v:dfr_before}}% to {{v:dfr_top}}%, the same for every country using the euro. In the six countries where most mortgages carry variable rates ({{v:hi_names}}), the average rate on existing mortgages rose {{v:hi_rise}} points from December 2021 to December 2023, about {{v:hi_pass_r1}}% of the ECB’s rise, and half of that had arrived by {{v:hi_half_month}}, {{v:hi_half_after}} months after the first increase. In the five where most are fixed ({{v:lo_names}}) it rose {{v:lo_rise}} points, about {{v:lo_pass_r1}}%.

In house prices, no. Adjusted for consumer prices, they fell {{v:hp_lo_abs}}% on average in the fixed-rate group between the second quarter of 2022 and the end of 2024 and rose {{v:hp_hi}}% in the variable-rate group. All {{v:hp_lo_fell_n}} fixed-rate countries saw falls; {{v:hp_hi_fell_n}} of the six variable-rate ones did. The variable-rate countries were mostly growing faster, and among the slower-growing economies the sign reverses, so a modest drag cannot be ruled out. In the previous rise, in 2006–08, the variable-rate group did worse, because the Baltic housing booms burst. Which group falls further seems to follow booms and busts, not the type of loan.

The hypothesis offered here is that the type of mortgage sets the speed of one channel, the payments of people who already owe money, and that in the euro area this channel was too small to set the course of house prices.

## Background

A rise in interest rates reaches housing in two ways. Households that already have a mortgage pay more, if their rate can change: the cash-flow channel. And buyers can borrow less for the same monthly payment, whatever kind of loan they take. Only the first depends on whether mortgages are fixed or variable, which is why variable-rate countries are expected to “feel” a rise sooner and harder.

The euro area is an unusually clean test: one policy rate, very different mortgage markets. In Finland {{v:expo_FI}}% of new mortgages from 2003 to 2021 were at variable rates (floating, or fixed for at most a year); in France {{v:expo_FR}}%. The rises of 2022–23, {{v:dfr_rise}} points in fourteen months, were the largest since the euro began.

## Data and method

- **Mortgage type.** The ECB’s share of variable-rate loans in new lending for house purchase, averaged from the start of each country’s series to December 2021, since the loans outstanding in 2022 were made over those years. Most series start in 2003; Slovenia’s in 2007, Cyprus’s and Malta’s in 2008, Slovakia’s in 2009, Estonia’s in 2011, Latvia’s in 2014 and Lithuania’s in 2015. The six countries at {{v:hi_expo_min}}% or more form the variable-rate group, the five at {{v:lo_expo_max}}% or less the fixed-rate group; seven lie between.
- **Mortgage rates.** The ECB’s average rates on all outstanding bank mortgages to households (what existing borrowers are charged) and on new ones, monthly to October 2026. Changes run from December 2021, when the euro-area rate on new mortgages ({{v:u2_new_r0}}%) was within 0.02 points of its low ({{v:u2_new_low}}% in {{v:u2_new_low_months}}), to December 2023.
- **House prices.** Eurostat’s house price index for all dwellings over the quarterly consumer price index, 2022 Q2 (the quarter before the first rise) to 2024 Q4.
- **Spending, lending and debt service.** Eurostat’s household consumption at constant prices; the ECB’s growth rate of mortgage lending; the BIS debt service ratio, published for eight of the countries.

Group figures are simple averages, so Latvia counts as much as Germany; weighting by each country’s stock of mortgages in December 2021 widens both gaps (rates on existing loans +{{v:w_r_hi}} and +{{v:w_r_lo}} points; real house prices {{v:w_hp_hi}}% and {{v:w_hp_lo}}%). With 18 countries the comparisons describe association, not cause. Greece is left out because the ECB has not published its rate on outstanding mortgages since April 2021; Croatia because it joined the euro in 2023. Every series was downloaded on 18 December 2026; files and script are on the [data page](../../data/).

## Findings

### Interest bills rose within months where loans float

The variable-rate group’s rate on existing mortgages went from {{v:hi_r0}}% in December 2021 to {{v:hi_r_dec22}}% a year later and {{v:hi_r1}}% two years later; the fixed-rate group’s from {{v:lo_r0}}% to {{v:lo_r_dec22}}% and {{v:lo_r1}}%.

{{chart:rates}}

Rates on new mortgages rose almost everywhere, by {{v:new_rise_min}} points (Ireland) to {{v:new_rise_max}} (Estonia), and by more in the variable-rate group ({{v:new_rise_hi_mean}} on average) than in the fixed-rate group ({{v:new_rise_lo_mean}}): new variable loans follow short-term market rates, which rose with the ECB’s, and new fixed loans follow longer-term rates, which rose less. Rates on existing loans rose nearly as much as new ones only where loans float: {{v:stock_rise_hi_min}} to {{v:stock_rise_hi_max}} points in the variable-rate group, {{v:stock_rise_lo_min}} to {{v:stock_rise_lo_max}} in the fixed-rate group. The correlation between mortgage type and the rise on existing loans is {{v:corr_expo_stock}} across the 18 ({{v:corr_expo_stock_xmt}} without Malta, whose mostly variable rates barely moved: {{v:mt_stock_rise}} points on existing loans).

On a loan of €100,000 the extra interest from January 2022 to October 2026 comes to about €{{v:extra_hi}} at the variable-rate group’s average rate and €{{v:extra_lo}} at the fixed-rate group’s. The second figure is not what a fixed-rate borrower paid: one who fixed before 2022 paid nothing extra, and the group’s average rises only as new loans replace old ones.

That process is still running. After the ECB began cutting in June 2024 the variable-rate group’s rate fell from its peak of {{v:hi_peak}}% ({{v:hi_peak_month}}) to {{v:hi_r_dec25}}% in December 2025, while the fixed-rate group’s went on rising, to {{v:lo_rn}}% in October 2026, still {{v:lo_gap_new_stock_rn}} points below its rate on new loans. The ECB’s 2026 rises have again reached the variable-rate group first: from {{v:hi_r_dec25}}% to {{v:hi_rn}}% by October 2026, against {{v:lo_r_dec25}}% to {{v:lo_rn}}%.

### The squeeze on income was modest where it is measured

{{chart:dsr}}

The BIS debt service ratio covers two of the six variable-rate countries. Finland’s rose from {{v:dsr0_FI}}% of disposable income at the end of 2021 to {{v:dsrpk_FI}}% in {{v:dsr_fi_pk_quarters}}, Portugal’s from {{v:dsr0_PT}}% to {{v:dsrpk_PT}}% ({{v:dsr_pt_pk_quarters}}). In Spain and Italy it rose by at most {{v:dsr_rise_IT}} points over 2022–24; in Germany, France, Belgium and the Netherlands it stayed at or below its end-2021 level. The ratio is blunt: the BIS builds it from total household debt, income and the average interest rate with an assumed repayment period, so it includes consumer credit and households with no mortgage, and cannot see longer loan terms. Spain’s did not rise although its rate on existing mortgages rose {{v:stock_rise_ES}} points, and the Baltic states are not covered.

### House prices fell no sooner and no further

{{chart:prices}}

By 2022 Q4 the fixed-rate group’s real house prices stood at {{v:ghp_lo_2022-Q4}} (2022 Q2 = 100) and the variable-rate group’s at {{v:ghp_hi_2022-Q4}}; by 2023 Q4, {{v:ghp_lo_2023-Q4}} and {{v:ghp_hi_2023-Q4}}. The variable-rate group was higher in {{v:hi_above_lo_quarters}} of the {{v:quarters_after_p0}} quarters to 2026 Q2; in the other, 2022 Q3, both stood at 99.1. Taking each country’s lowest point, prices fell {{v:hp_tr_lo}}% on average in the fixed-rate countries and {{v:hp_tr_hi}}% in the variable-rate ones. Across the 18 the correlation between mortgage type and the change in real house prices is {{v:hp_corr}} (rank correlation {{v:hp_spearman}}), the opposite of what the cash-flow story predicts; it is also positive for nominal prices ({{v:hp_corr_nom}}) and to 2026 Q2 ({{v:hp_corr_latest}}).

Finland and Germany make the point in one pair. Finland’s rate on existing mortgages rose {{v:stock_rise_FI}} points and Germany’s {{v:stock_rise_DE}}, yet real house prices fell {{v:hp_abs_FI}}% in Finland and {{v:hp_abs_DE}}% in Germany, and by 2026 Q2 both were more than a fifth below their 2022 level ({{v:hp_latest_FI}}% and {{v:hp_latest_DE}}%).

### The previous rise pointed the other way

The ECB also raised its deposit rate from {{v:dfr_2005}}% to {{v:dfr_2008}}% between December 2005 and July 2008. Eurostat’s house prices cover {{v:prev_2009_n}} of the 18 countries then ({{v:prev_missing}} are missing). From 2006 Q1 to 2009 Q4 real house prices fell {{v:prev_2009_hi}}% on average in the {{v:prev_2009_hi_n}} variable-rate countries covered and rose {{v:prev_2009_lo}}% in the {{v:prev_2009_lo_n}} fixed-rate ones (correlation across the {{v:prev_2009_n}}: {{v:prev_2009_corr}}).

That fall was the collapse of the Baltic booms, and most of it came in 2009, after the ECB had begun cutting in October 2008: to 2008 Q4 the figures were {{v:prev_2008_hi}}% and {{v:prev_2008_lo}}%. Without Estonia, Latvia and Lithuania the variable-rate countries ({{v:prev_2009_hi_xbaltic_names}}) rose {{v:prev_2009_hi_xbaltic}}% to 2009 Q4, close to the fixed-rate group. Across the two episodes the sign flips, and in both it is set by which economies were booming or bursting.

### Spending and lending: no clear difference

Household spending at constant prices rose {{v:cons_hi}}% on average in the variable-rate group from 2022 Q2 to 2024 Q4 and {{v:cons_lo}}% in the fixed-rate group, but Cyprus and Portugal carry the first figure: the medians are {{v:cons_hi_med}}% and {{v:cons_lo_med}}%, and {{v:cons_hi_fell_n}} variable-rate countries saw spending fall against {{v:cons_lo_fell_n}} of the fixed-rate ones. Allowing for spending growth before 2020, each extra point on the rate on existing mortgages goes with a change of {{v:cons_stock_coef}} points in spending growth (95% range {{v:cons_stock_lo}} to {{v:cons_stock_hi}}); over the {{v:stock_gap_grp}}-point gap between the groups that is {{v:cons_implied}} points, not small but too imprecise to tell from zero. Mortgage lending growth slowed by {{v:loan_dg_hi}} points in the variable-rate group between June 2022 and December 2023 and by {{v:loan_dg_lo}} in the fixed-rate group.

## The argument

The data show that mortgage type decided how fast the ECB’s rises reached existing borrowers. They do not show variable rates making house prices fall sooner or further, in 2022–24 or, once the Baltic busts are set aside, in 2006–09.

> Hypothesis. The type of mortgage sets the speed of the cash-flow channel, but in the euro area that channel was too small to set the course of house prices. Where it is measured, debt service rose by little more than one point of income, and few owners need to sell when a bill rises by that much. Prices followed the pace of each economy instead. A mechanism not tested here may have worked the other way in fixed-rate countries: owners holding cheap fixed loans have a reason not to move, which keeps homes off the market.

One obvious alternative fails on these data. If prices were set by what buyers could borrow, the variable-rate countries should have done worse, since their rates on new loans rose more. They did better. The change in real house prices correlates {{v:hp_corr_new}} with the rise in new-loan rates ({{v:hp_corr_new_xmt}} without Malta) and {{v:hp_corr_pre}} with household spending growth in 2015–19, a rough gauge of how fast each economy was growing; price rises before 2022 explain little ({{v:hp_corr_run}}). Spending is a proxy: household income would be a better control and is not used.

The rival is that variable rates did weigh on prices and catch-up growth hid it. The data partly support it. Among the {{v:mature_n}} economies whose spending grew more slowly than the euro area’s ({{v:ea_pre}}% a year) in 2015–19 ({{v:mature_names}}), more variable lending went with weaker prices (correlation {{v:mature_corr}}; {{v:mature2_corr}} with Germany and the Netherlands, both at {{v:pre_DE}}%). Five or seven countries are few, but the sign is the one the cash-flow story predicts.

Allowing for 2015–19 growth across all 18, the {{v:expo_range}}-point range of variable shares goes with prices {{v:hp_slope85_ctrl}} points higher (95% range {{v:hp_slope85_ctrl_lo}} to {{v:hp_slope85_ctrl_hi}}; {{v:hp_slope85_ctrl_hc3_lo}} to {{v:hp_slope85_ctrl_hc3_hi}} with HC3 errors). It stays positive whichever one or two countries are left out (lowest {{v:hp_lto_min}}, without {{v:hp_lto_min_c}}), but leaving out three can turn it negative ({{v:hp_l3o_min}} without {{v:hp_l3o_min_c}}).

It stays positive with the rise in new-loan rates added ({{v:hp_slope85_ctrl_new}}), with mortgage type measured over 2015–21 ({{v:hp_slope85_ctrl_1521}}) or 2018–21 ({{v:hp_slope85_ctrl_1821}}, each over its own range), and with the realised rise in existing-loan rates as the exposure ({{v:hp_per_pt_stock}} points of real house prices per point, 95% range {{v:hp_per_pt_stock_lo}} to {{v:hp_per_pt_stock_hi}}). Without the Baltic states, Cyprus and Malta ({{v:rest_n}} countries) it is {{v:hp_slope85_rest}}, with a range of {{v:hp_slope85_rest_lo}} to {{v:hp_slope85_rest_hi}}. The estimate across all 18 is positive but fragile; among comparable economies a drag cannot be ruled out.

**The test.** The ECB raised its deposit rate again in 2026, from {{v:dfr_low25}}% to {{v:dfr_now}}%. The claim fails if, from 2026 Q2 to 2027 Q2, real house prices in the six variable-rate countries do 3 points or more worse than in the five fixed-rate ones, whichever one country is left out (Eurostat publishes the second quarter in about October). Of the {{v:test_windows}} four-quarter spans since {{v:test_first_window}} that happened in {{v:test_robust_n}}, all starting between {{v:test_robust_first}} and {{v:test_robust_last}}, as real house prices fell by a third or more in a year in Estonia ({{v:baltic_0809_EE}}%), Latvia ({{v:baltic_0809_LV}}%) and Lithuania ({{v:baltic_0809_LT}}%) from 2008 Q3 to 2009 Q3; none since 2012.

In the {{v:test_years_n}} non-overlapping years from one second quarter to the next, the gap reached 3 points against the variable-rate group {{v:test_years_fail}} times ({{v:test_years_fail_list}}). Across the 54 spans since 2012 the gap has a standard deviation of {{v:test_sd_since2012}} points ({{v:test_sd_all}} across all {{v:test_windows}}); the leave-one-out condition keeps one small market from deciding the result.

The test is weak in one direction. The 2026 rises are a ninth the size of those of 2022–23, and a pass is expected on this argument and on its rival alike. A fail would not by itself prove the cash-flow channel; it would call for a country-by-country explanation before it counted against the claim.

## Objections and replies

**Variable shares in new lending misstate what households owed in 2022.** Spain and Portugal moved towards fixed rates after 2015 ({{v:expo1521_ES}}% and {{v:expo1521_PT}}% variable in 2015–21, against {{v:expo_ES}}% and {{v:expo_PT}}% over the whole period). Reply: the rise in rates on existing loans tracks the measure closely ({{v:corr_expo_stock}}), and later windows leave the house-price result positive, if smaller.

**The fixed-rate countries’ pain is still to come.** True of interest bills. But their house prices had already fallen further by 2024, and stood at {{v:ghp_lo_2026-Q2}} in 2026 Q2 against {{v:ghp_hi_2026-Q2}} for the variable-rate group.

**Relief schemes, lending limits or cash buyers held prices up in the variable-rate countries.** Longer loan terms lower payments at the same rate, and the BIS ratio would not show them; limits on lending relative to income differ between countries, and so does the weight of buyers who need no mortgage. None is measured here. Each would help explain why prices did not respond to the cash-flow channel; none would show that variable rates made housing feel the rises faster.

## Limits

- Two episodes, 18 countries and 13 countries, compared by averages and correlations. Nothing here is an experiment.
- House price indices differ in method between countries, are not seasonally adjusted, and move a great deal in small markets.
- Mortgage type comes from new lending, not the stock of loans, and only as floating or fixed for up to a year: loans whose rate resets after more than a year count as fixed.
- In Finland much housing debt is borrowed by housing corporations and recorded as company loans, outside the household figures used here ([Bank of Finland](https://www.suomenpankki.fi/en/statistics/statistical-news/mfi-balance-sheet/2024/growth-of-housing-corporations-loan-stock-has-slowed-down/)).
- Arrears and forced sales, which would show distress directly, are not measured; nor are savers’ deposit rates, the other side of the household interest bill.

## Sources

- European Central Bank, Data Portal: MFI interest rate statistics (MIR: M.*cc*.B.A22.A.R.A.2250.EUR.O and M.*cc*.B.A2C.A.R.A.2250.EUR.N); risk assessment indicators (RAI: M.*cc*.SVLHPHH.EUR.MIR.Z); balance sheet items (BSI: M.*cc*.N.A.A22.A.1.U2.2250.Z01.E and M.*cc*.N.A.A22.A.I.U2.2250.Z01.A); key interest rates (FM: D.U2.EUR.4F.KR.DFR.LEV). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/).
- Eurostat: house price index (prc_hpi_q), harmonised index of consumer prices (prc_hicp_minr), household final consumption expenditure (namq_10_fcs). [ec.europa.eu/eurostat](https://ec.europa.eu/eurostat/data/database).
- Bank for International Settlements: debt service ratios (WS_DSR, households and NPISHs). [data.bis.org](https://data.bis.org/topics/DSR).
- Bank of Finland, statistical release on housing corporations’ loans (2024).
- Every file, with its address and the date it was read, is listed in [SOURCES.md](../../data/variable-rate-mortgages/SOURCES.md).

## Revision history

- 18 December 2026: first published.

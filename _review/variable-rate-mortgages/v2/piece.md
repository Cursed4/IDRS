---
title: Do countries with variable-rate mortgages feel rate rises faster?
topic: Monetary policy
standfirst: In household budgets, yes. When the ECB raised rates in 2022–23, borrowers in the euro countries where mortgages float paid more within months; in fixed-rate countries the rise is still arriving. In house prices, no: they fell further where mortgages are fixed. The type of mortgage decided who paid and when; it was not what decided how far housing fell.
summary: From December 2021 to December 2023 the rate on existing mortgages rose {{v:hi_rise}} points in six variable-rate euro countries and {{v:lo_rise}} in five fixed-rate ones, yet real house prices fell {{v:hp_lo_abs}}% in the fixed-rate group and rose {{v:hp_hi}}% in the variable-rate one.
description: ECB data for 18 euro countries show that the 2022–23 rate rises reached existing borrowers' interest bills within months where mortgages are variable and only slowly where they are fixed, but house prices fell no faster and no further in the variable-rate countries.
claim: Variable-rate mortgages carried the ECB’s 2022–23 rises into existing borrowers’ interest bills about twelve times as fast, but house prices did not fall further where loans float: across 18 euro countries they did better.
evidence: Rate on existing mortgages, December 2021 to December 2023: **+{{v:hi_rise}} points** in six variable-rate countries, **+{{v:lo_rise}}** in five fixed-rate ones (on new loans +{{v:hi_new_rise}} and +{{v:lo_new_rise}}). Real house prices, 2022 Q2 to 2024 Q4: **+{{v:hp_hi}}%** and **{{v:hp_lo}}%**.
objection: The variable-rate countries mostly grew fast (the Baltic states, Portugal, Cyprus). Among the {{v:mature_n}} slower-growing economies, more variable lending went with weaker prices (correlation {{v:mature_corr}}); Finland’s fell {{v:hp_abs_FI}}%.
reply: Granted: among comparable economies a drag cannot be ruled out. But nothing shows a faster fall: across all 18, allowing for growth, the most variable-rate countries’ prices come out {{v:hp_slope85_ctrl}} points above the least (95% range {{v:hp_slope85_ctrl_lo}} to +{{v:hp_slope85_ctrl_hi}}).
disproof: After the ECB’s 2026 rises (+{{v:dfr_rise_26}} points): real house prices in the variable-rate group **3 points or more worse** than in the fixed-rate group from 2026 Q2 to 2027 Q2, whichever one country is left out (Eurostat, about October 2027). Seen in {{v:test_robust_n}} of {{v:test_windows}} such spans since 2008, none since 2012.
disproof_short: Real house prices in the six variable-rate euro countries doing 3 points or more worse than in the five fixed-rate ones from 2026 Q2 to 2027 Q2, with any one country left out.
questions: How fast did the ECB's rate rises reach mortgage payments? | Did house prices fall more in variable-rate countries?
status: draft
published: 2026-12-18
---

## The short answer

In household budgets, yes, by a wide margin. Between July 2022 and September 2023 the European Central Bank raised its deposit rate from {{v:dfr_before}}% to {{v:dfr_top}}%, the same rise for every country using the euro. In the six countries where most mortgages carry variable rates ({{v:hi_names}}), the average rate on existing mortgages rose {{v:hi_rise}} points from December 2021 to December 2023, and half of that rise had arrived by {{v:hi_half_month}}, {{v:hi_half_after}} months after the first increase. In the five where most are fixed ({{v:lo_names}}) it rose {{v:lo_rise}} points; the variable-rate group’s rise was {{v:rise_ratio}} times as large.

On a loan of €100,000 the extra interest from January 2022 to October 2026 comes to about €{{v:extra_hi}} at the variable-rate group’s average rate and €{{v:extra_lo}} at the fixed-rate group’s.

In house prices, no. Adjusted for consumer prices, they fell {{v:hp_lo_abs}}% on average in the fixed-rate group between the second quarter of 2022 and the end of 2024 and rose {{v:hp_hi}}% in the variable-rate group. All {{v:hp_lo_fell_n}} fixed-rate countries saw falls; {{v:hp_hi_fell_n}} of the six variable-rate ones did. Across all 18 countries in the comparison, more variable lending went with stronger house prices, not weaker. The variable-rate countries were mostly growing faster, though, and among the slower-growing economies the sign reverses, so the data cannot rule out a modest drag.

The hypothesis offered here is that the type of mortgage sets the speed of one channel, the payments of people who already owe money, and that in the euro area this channel was too small to set the course of house prices, which followed the general pace of each economy instead.

## Background

A rise in interest rates reaches housing in two ways. Households that already have a mortgage pay more, if their rate can change: economists call this the cash-flow channel. And people who want to buy can borrow less for the same monthly payment, whatever kind of loan they take. Only the first depends on whether a country’s mortgages are fixed or variable. The common expectation is that variable-rate countries therefore “feel” a rise sooner and harder, in spending and in house prices.

The euro area offers an unusually clean test. Its members share one policy rate, but their mortgage markets are very different. In Finland {{v:expo_FI}}% of new mortgages from 2003 to 2021 were at variable rates (floating, or fixed for at most a year); in France {{v:expo_FR}}%. The ECB’s rises of 2022–23, {{v:dfr_rise}} points in fourteen months, were the largest since the euro began.

## Data and method

- **Mortgage type.** The ECB’s share of variable-rate loans in new lending for house purchase, by country, monthly. A country’s exposure is the average from the start of its series to December 2021, because the loans outstanding in 2022 were made over those years. Most series start in 2003; Cyprus’s and Malta’s in 2008, Slovakia’s in 2009, Estonia’s in 2011, Latvia’s in 2014 and Lithuania’s in 2015. Six countries had {{v:hi_expo_min}}% or more and form the variable-rate group; five had {{v:lo_expo_max}}% or less and form the fixed-rate group; seven lie between.
- **Mortgage rates.** The ECB’s interest rate statistics: the average rate on all outstanding bank loans to households for house purchase (what existing borrowers are charged) and on new loans, monthly to October 2026. Changes run from December 2021, when the euro-area rate on new mortgages ({{v:u2_new_r0}}%) was within 0.02 points of its low ({{v:u2_new_low}}% in {{v:u2_new_low_months}}), to December 2023, three months after the last rise.
- **House prices.** Eurostat’s house price index for all dwellings, divided by the quarterly average of the harmonised consumer price index, from 2022 Q2 (the quarter before the first rise) to 2024 Q4.
- **Spending, lending and debt service.** Eurostat’s household consumption at constant prices; the ECB’s annual growth rate of mortgage lending; and the Bank for International Settlements’ debt service ratio, which it publishes for eight of the countries.

Group figures are simple averages of their countries, so Latvia counts as much as Germany; weighting by each country’s stock of mortgages in December 2021 makes both gaps wider, not narrower (rates on existing loans +{{v:w_r_hi}} and +{{v:w_r_lo}} points; real house prices {{v:w_hp_hi}}% and {{v:w_hp_lo}}%). Comparisons across 18 countries are correlations and small regressions; with one episode and 18 observations they describe association, not cause. Greece is left out because the ECB has not published its rate on outstanding mortgages since April 2021, and Croatia because it joined the euro in January 2023. Every series was downloaded from its publisher on 18 December 2026; the files and the script are on the [data page](../../data/).

## Findings

### Interest bills rose within months, and twelve times as much

The lead chart shows the two groups. The variable-rate group’s rate on existing mortgages went from {{v:hi_r0}}% in December 2021 to {{v:hi_r_dec22}}% a year later and {{v:hi_r1}}% two years later; the fixed-rate group’s went from {{v:lo_r0}}% to {{v:lo_r_dec22}}% and {{v:lo_r1}}%. Measured against the ECB’s {{v:dfr_rise}}-point rise, about {{v:hi_pass_r1}}% had reached existing borrowers in the variable-rate group by December 2023 and {{v:lo_pass_r1}}% in the fixed-rate group.

{{chart:rates}}

The country detail shows where the difference comes from. Rates on new mortgages rose almost everywhere, by {{v:new_rise_min}} points (Ireland) to {{v:new_rise_max}} (Estonia), and by more in the variable-rate group ({{v:new_rise_hi_mean}} points on average) than in the fixed-rate group ({{v:new_rise_lo_mean}}). Rates on existing loans rose by nearly as much as new rates only where loans float: {{v:stock_rise_hi_min}} to {{v:stock_rise_hi_max}} points in the variable-rate group, {{v:stock_rise_lo_min}} to {{v:stock_rise_lo_max}} in the fixed-rate group. Across the 18 countries the correlation between mortgage type and the rise on existing loans is {{v:corr_expo_stock}} ({{v:corr_expo_stock_xmt}} without Malta), and between mortgage type and the rise on new loans {{v:corr_expo_new}}.

Malta is the exception: its mortgages are mostly variable, but its rates barely moved, {{v:mt_new_rise}} points on new loans and {{v:mt_stock_rise}} on existing ones.

The fixed-rate countries are still catching up. After the ECB began cutting in June 2024, the variable-rate group’s rate fell {{v:hi_fall_since_peak}} points from its peak of {{v:hi_peak}}% ({{v:hi_peak_month}}) to {{v:hi_r_dec25}}% in December 2025. The fixed-rate group’s kept rising as old loans were repaid and new ones made at higher rates: {{v:lo_rise_since_r1}} points more from December 2023 to {{v:lo_rn}}% in October 2026, still {{v:lo_gap_new_stock_rn}} points below the {{v:lo_new_rn}}% charged on its new loans. The gap between the two groups narrowed from {{v:gap_r1}} points to {{v:gap_rn}}. The ECB’s 2026 rises show the same pattern on a small scale: from December 2025 to October 2026 the variable-rate group’s rate rose from {{v:hi_r_dec25}}% to {{v:hi_rn}}% and the fixed-rate group’s from {{v:lo_r_dec25}}% to {{v:lo_rn}}%.

### The squeeze on income was real, and modest where it is measured

{{chart:dsr}}

The BIS debt service ratio (interest and repayments as a share of disposable income) covers only two of the six variable-rate countries. In both it rose: Finland’s from {{v:dsr0_FI}}% at the end of 2021 to {{v:dsrpk_FI}}% in {{v:dsr_fi_pk_quarters}}, Portugal’s from {{v:dsr0_PT}}% to {{v:dsrpk_PT}}% ({{v:dsrpk_q_PT}}). In Spain and Italy it rose by at most {{v:dsr_rise_IT}} points over 2022–24; in Germany, France, Belgium and the Netherlands it stayed at or below its end-2021 level throughout. Across the eight countries the correlation between mortgage type and the rise to each country’s 2022–24 peak is {{v:dsr_corr}}.

The ratio is a blunt measure. The BIS builds it from total household debt, income and the average interest rate, with an assumed repayment period, so it covers consumer credit and households without a mortgage, and it cannot see longer loan terms or payment holidays. Spain’s did not rise at all although its rate on existing mortgages rose {{v:stock_rise_ES}} points. The Baltic states, where rates rose most, are not covered.

### House prices fell no sooner and no further

{{chart:prices}}

The fixed-rate countries’ real house prices fell faster from the start: by 2022 Q4 the fixed-rate group’s average stood at {{v:ghp_lo_2022-Q4}} (2022 Q2 = 100) and the variable-rate group’s at {{v:ghp_hi_2022-Q4}}; by 2023 Q4 the figures were {{v:ghp_lo_2023-Q4}} and {{v:ghp_hi_2023-Q4}}. The variable-rate group was higher in {{v:hi_above_lo_quarters}} of the {{v:quarters_after_p0}} quarters to 2026 Q2, and level in the other. Taking each country’s lowest point in the window, prices in the fixed-rate countries fell {{v:hp_tr_lo}}% on average and in the variable-rate countries {{v:hp_tr_hi}}%.

The correlation across all 18 countries between mortgage type and the change in real house prices is {{v:hp_corr}} (rank correlation {{v:hp_spearman}}): positive, the opposite of what the cash-flow story predicts. It is positive for nominal prices ({{v:hp_corr_nom}}), for each country’s lowest point ({{v:hp_corr_trough}}), from a 2021 Q4 start ({{v:hp_corr_from21}}), with mortgage type measured over 2015–21 only ({{v:hp_corr_1521}}), and to 2026 Q2 ({{v:hp_corr_latest}}).

Finland and Germany make the point in one pair. Finland’s rate on existing mortgages rose {{v:stock_rise_FI}} points; Germany’s {{v:stock_rise_DE}}. Real house prices fell {{v:hp_abs_FI}}% in Finland (as in Luxembourg) and {{v:hp_abs_DE}}% in Germany, and by 2026 Q2 both were more than a fifth below their 2022 level ({{v:hp_latest_FI}}% and {{v:hp_latest_DE}}%).

### Spending and lending: no clear difference, and a possible drag on spending

Household spending at constant prices rose {{v:cons_hi}}% on average in the variable-rate group from 2022 Q2 to 2024 Q4 and {{v:cons_lo}}% in the fixed-rate group, but two large rises (Cyprus and Portugal) carry the first figure: the medians are {{v:cons_hi_med}}% and {{v:cons_lo_med}}%, and {{v:cons_hi_fell_n}} variable-rate countries saw spending fall against {{v:cons_lo_fell_n}} of the fixed-rate ones.

Across the 18 countries, allowing for each one’s spending growth before 2020, each extra point on the rate on existing mortgages goes with a change of {{v:cons_stock_coef}} points in spending growth (95% range {{v:cons_stock_lo}} to {{v:cons_stock_hi}}). Over the {{v:stock_gap_grp}}-point gap between the groups that is {{v:cons_implied}} points: not small, but too imprecise to tell from zero. Annual growth of mortgage lending slowed by {{v:loan_dg_hi}} points on average in the variable-rate group between June 2022 and December 2023 and by {{v:loan_dg_lo}} in the fixed-rate group.

## The argument

What the data show: mortgage type decided how fast and how far the ECB’s rises reached existing borrowers’ interest rates. It did not make house prices fall sooner or further: they fell further, and sooner, in the fixed-rate countries. Spending may have been held back where loans float, but the data cannot separate that from zero.

> Hypothesis. The type of mortgage sets the speed of the cash-flow channel, but in the euro area that channel was too small to set the course of house prices. Where it is measured, debt service rose by little more than one point of income, and few owners need to sell when a bill rises by that much. Prices followed the pace of each economy instead, which differs far more across the euro area than the way old loans are priced. A further mechanism, not tested here, may have worked the other way in fixed-rate countries: owners holding cheap fixed loans have a reason not to move, which keeps homes off the market.

One part of the obvious alternative fails on these data. If house prices were set by what buyers could borrow, the variable-rate countries should have done worse, because their rates on new loans rose more ({{v:new_rise_hi_mean}} points on average against {{v:new_rise_lo_mean}}). They did better. Across the 18 countries the change in real house prices correlates {{v:hp_corr_new}} with the rise in rates on new loans and {{v:hp_corr_pre}} with household spending growth in 2015–19, a rough gauge of how fast each economy was growing before the shock. Price rises before 2022, a gauge of overvaluation, explain little ({{v:hp_corr_run}}). Spending growth is a proxy; household incomes would be a better control, and are not used here.

The rival reading is that variable rates did weigh on house prices, and that catch-up growth in the Baltic states, Portugal and Cyprus hid it. The data partly support it. Among the {{v:mature_n}} economies whose household spending grew more slowly than the euro area’s ({{v:ea_pre}}% a year) in 2015–19 ({{v:mature_names}}), more variable lending went with weaker prices (correlation {{v:mature_corr}}; {{v:mature2_corr}} if Germany and the Netherlands, both at {{v:pre_DE}}%, are added). Five or seven countries are too few to lean on, but the sign is the one the cash-flow story predicts.

Allowing for growth before 2020 across all 18 countries, the difference between the least and the most variable-rate countries in the sample (85 points of the share) goes with prices {{v:hp_slope85_ctrl}} points higher, with a 95% range of {{v:hp_slope85_ctrl_lo}} to {{v:hp_slope85_ctrl_hi}} ({{v:hp_slope85_ctrl_hc3_lo}} to {{v:hp_slope85_ctrl_hc3_hi}} with errors robust to unequal variance).

The estimate stays positive when any one country is left out (lowest {{v:hp_loo_min}}, without {{v:hp_loo_min_c}}), when the rise in rates on new loans is added ({{v:hp_slope85_ctrl_new}}), and with mortgage type measured over 2015–21 ({{v:hp_slope85_ctrl_1521}}) or 2018–21 ({{v:hp_slope85_ctrl_1821}}). Without the Baltic states, Cyprus and Malta ({{v:rest_n}} countries) it is {{v:hp_slope85_rest}}, but the range widens to {{v:hp_slope85_rest_lo}} to {{v:hp_slope85_rest_hi}}, which includes a drag as large as the whole gap between the groups. So: no sign anywhere that variable rates made prices fall faster; among comparable economies a drag cannot be ruled out.

**The test.** The ECB raised its deposit rate again in 2026, from {{v:dfr_low25}}% to {{v:dfr_now}}% in June and September, and the variable-rate countries’ interest bills have again moved first. On this argument their house prices should not do worse. The claim fails if, from 2026 Q2 to 2027 Q2, real house prices in the six variable-rate countries do 3 points or more worse than in the five fixed-rate ones, and still do so whichever one country is left out (Eurostat publishes the second quarter in about October).

Of the {{v:test_windows}} four-quarter spans since {{v:test_first_window}}, that happened in {{v:test_robust_n}}, all starting between {{v:test_robust_first}} and {{v:test_robust_last}}, when real house prices fell by a third or more in a year in Estonia ({{v:baltic_0809_EE}}%), Latvia ({{v:baltic_0809_LV}}%) and Lithuania ({{v:baltic_0809_LT}}%) from 2008 Q3 to 2009 Q3; in none of the {{v:test_windows_since2012}} since 2012. The gap between the groups varies with a standard deviation of {{v:test_sd_since2012}} points from one span to the next, so the leave-one-out condition is there to keep a single small market from deciding the result.

The test is weak in one direction. The 2026 rises are a ninth the size of those of 2022–23, and the page’s own estimates predict almost no difference from them, so a pass would add little. A fail would not by itself prove the cash-flow channel either; it would call for a country-by-country explanation before it counted against the claim.

## Objections and replies

**Variable shares in new lending are a poor measure of what households owed in 2022.** Spain and Portugal moved towards fixed rates after 2015 ({{v:expo1521_ES}}% and {{v:expo1521_PT}}% variable in 2015–21, against {{v:expo_ES}}% and {{v:expo_PT}}% over the whole period), so their stock of loans was more variable than recent lending. Reply: the measure is checked by the outcome it should predict. The rise in rates on existing loans tracks it closely ({{v:corr_expo_stock}}), and measuring it over later years leaves the house-price result positive, if smaller.

**Two years is too short; the fixed-rate countries’ pain is still to come.** True of interest bills: the fixed-rate group’s rate on existing loans was still rising in October 2026, {{v:lo_gap_new_stock_rn}} points below its rate on new loans. It does not rescue the house-price prediction, because the fixed-rate countries’ prices had already fallen further by 2024, and stood at {{v:ghp_lo_2026-Q2}} in 2026 Q2 against {{v:ghp_hi_2026-Q2}} for the variable-rate group.

**Relief schemes and longer loan terms softened the blow in variable-rate countries.** They may have. Longer terms lower payments at the same rate, and the BIS ratio, built from averages, would not show them. If so, that helps explain why house prices held up in those countries; it does not support the view that variable rates made housing feel the rises faster.

## Limits

- One episode and 18 countries, compared by simple averages and correlations. Nothing here is an experiment.
- House price indices differ in method between national statistics offices, and small markets (Cyprus, Malta, the Baltic states) move a great deal.
- Mortgage type is measured from new lending, not from the stock of loans, which the ECB does not publish by type of rate for each country.
- In Finland a large part of housing debt is borrowed by housing corporations and recorded as company loans, so the household figures used here leave it out ([Bank of Finland](https://www.suomenpankki.fi/en/statistics/statistical-news/mfi-balance-sheet/2024/growth-of-housing-corporations-loan-stock-has-slowed-down/)).
- The debt service ratio is modelled, covers eight countries and all household debt. Arrears and forced sales, which would show distress directly, are not measured here.
- The other side of households’ interest bill is not counted: in variable-rate countries savers’ deposit rates may also have risen faster, and banks’ margins differ.

## Sources

- European Central Bank, Data Portal: MFI interest rate statistics (MIR: series M.*cc*.B.A22.A.R.A.2250.EUR.O and M.*cc*.B.A2C.A.R.A.2250.EUR.N); risk assessment indicators (RAI: M.*cc*.SVLHPHH.EUR.MIR.Z); balance sheet items (BSI: M.*cc*.N.A.A22.A.1.U2.2250.Z01.E and M.*cc*.N.A.A22.A.I.U2.2250.Z01.A); key interest rates (FM: D.U2.EUR.4F.KR.DFR.LEV). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/).
- Eurostat: house price index (prc_hpi_q), harmonised index of consumer prices (prc_hicp_minr), household final consumption expenditure (namq_10_fcs). [ec.europa.eu/eurostat](https://ec.europa.eu/eurostat/data/database).
- Bank for International Settlements: debt service ratios for the private non-financial sector (WS_DSR, households and NPISHs). [data.bis.org](https://data.bis.org/topics/DSR).
- Bank of Finland, statistical release on housing corporations’ loans (2024), for the limit noted above.
- Every file, with its address and the date it was read, is listed in [SOURCES.md](../../data/variable-rate-mortgages/SOURCES.md).

## Revision history

- 18 December 2026: first published.

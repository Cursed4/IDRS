---
title: Do countries with variable-rate mortgages feel rate rises faster?
topic: Monetary policy
standfirst: In household budgets, yes: when the ECB raised rates in 2022–23, borrowers where mortgages float paid more within months, while in fixed-rate countries the rise is still arriving. In house prices, no sign of it: on average they fell further where mortgages are fixed, and within each country prices followed the rate on new loans, not on existing ones.
summary: From December 2021 to December 2023 the rate on existing mortgages rose {{v:hi_rise}} points in six variable-rate euro countries and {{v:lo_rise}} in five fixed-rate ones, yet real house prices fell {{v:hp_lo_abs}}% on average in the fixed-rate group and rose {{v:hp_hi}}% in the variable-rate one.
description: ECB data for 18 euro countries show the 2022–23 rate rises reached existing borrowers within months where mortgages are variable and only slowly where they are fixed, but house prices fell no further in the variable-rate countries; within countries, prices followed new-loan rates rather than existing-loan rates.
claim: The type of mortgage set how fast the ECB’s rises reached existing borrowers (about {{v:hi_pass_r1}}% of the 2022–23 rise by December 2023 where loans float, {{v:lo_pass_r1}}% where they are fixed), but not how far house prices fell: prices followed what new buyers pay.
evidence: Real house prices, 2022 Q2 to 2024 Q4: **+{{v:hp_hi}}%** in six variable-rate countries, **{{v:hp_lo}}%** in five fixed-rate ones. Within countries since 2016, a 1-point rise in new-loan rates is followed by **{{v:panel_new_only}} points** of real house-price growth over the next year (s.e. {{v:panel_new_only_se}}); in existing-loan rates, **+{{v:panel_old_only}}** ({{v:panel_old_only_se}}).
objection: The variable-rate countries mostly grew fast (the Baltic states, Portugal, Cyprus). Among the {{v:mature_n}} slower-growing economies, more variable lending went with weaker prices (correlation {{v:mature_corr}}).
reply: A drag of up to about {{v:hp_slope85_ctrl_lo_abs}} points cannot be ruled out across the 18. But the within-country test, which takes out each country’s own trend, shows no cash-flow effect on prices.
disproof: If, across the 18, the rise in existing-mortgage rates from December 2025 to June 2027 correlates **−0.4 or lower** with the change in real house prices from 2026 Q2 to 2027 Q2 (Eurostat, about October 2027), the cash-flow channel is moving prices and the claim fails. For 2022–24 it was +{{v:hp_corr_stock}}.
disproof_short: Across 18 euro countries, the 2026–27 rise in existing-mortgage rates correlating −0.4 or lower with the change in real house prices from 2026 Q2 to 2027 Q2.
questions: How fast did the ECB’s rate rises reach mortgage payments? | Did house prices fall more in variable-rate countries?
status: draft
published: 2026-12-18
---

## The short answer

In household budgets, yes. Between July 2022 and September 2023 the European Central Bank raised its deposit rate from {{v:dfr_before}}% to {{v:dfr_top}}%, the same for every country using the euro. In the six countries where most mortgages carry variable rates ({{v:hi_names}}), the average rate on existing mortgages rose {{v:hi_rise}} points from December 2021 to December 2023, equal to about {{v:hi_pass_r1}}% of the deposit-rate rise, and half of it had arrived by {{v:hi_half_month}}. In the five where most are fixed ({{v:lo_names}}) it rose {{v:lo_rise}} points, about {{v:lo_pass_r1}}%.

In house prices, no sign of it. Adjusted for consumer prices, they fell {{v:hp_lo_abs}}% on average in the fixed-rate group between the second quarter of 2022 and the end of 2024 and rose {{v:hp_hi}}% in the variable-rate group. That comparison is muddied by growth: the variable-rate countries were mostly growing faster, and among slower-growing economies the sign reverses. A comparison within each country is cleaner, and it points the same way. Since 2016, house prices have grown more slowly after rises in the rate on new mortgages, which every buyer faces, and not after rises in the rate on existing mortgages, which is what variable-rate borrowers pay.

The hypothesis offered here is that the type of mortgage decides who pays and when, while house prices follow what new buyers pay.

## Background

A rise in interest rates reaches housing in two ways. Households that already have a mortgage pay more if their rate can change: the cash-flow channel. And buyers can borrow less for the same monthly payment. Mortgage type matters for both, but far more for the first: new variable loans follow short-term market rates, new fixed ones longer-term rates, and both rose in 2022–23, whereas the rate on existing fixed loans hardly moves at all.

The euro area is an unusually clean test: one policy rate, very different mortgage markets. In Finland {{v:expo_FI}}% of new mortgages from 2003 to 2021 were at variable rates (floating, or fixed for at most a year); in France {{v:expo_FR}}%. The rises of 2022–23, {{v:dfr_rise}} points in fourteen months, were the largest since the euro began.

## Data and method

- **Mortgage type.** The ECB’s share of variable-rate loans in new lending for house purchase, averaged from the start of each country’s series to December 2021. Most series start in 2003; Slovenia’s in 2007, Cyprus’s and Malta’s in 2008, Slovakia’s in 2009, Estonia’s in 2011, Latvia’s in 2014 and Lithuania’s in 2015; some have gaps (listed in the sources file). Countries at {{v:hi_cut}}% or more form the variable-rate group (six), those at {{v:lo_cut}}% or less the fixed-rate group (five); seven lie between, including Malta at {{v:expo_MT}}%.
- **Mortgage rates.** The ECB’s average rates on all outstanding bank mortgages to households (what existing borrowers are charged) and on new ones, monthly to October 2026. Changes run from December 2021, when the euro-area rate on new mortgages ({{v:u2_new_r0}}%) was within 0.02 points of its low, to December 2023.
- **House prices.** Eurostat’s house price index for all dwellings over the quarterly consumer price index. The cross-country comparison runs from 2022 Q2, the quarter before the first rise, to 2024 Q4.
- **Spending and debt service.** Eurostat’s household consumption at constant prices; the BIS debt service ratio, published for eight of the countries.

Group figures are simple averages; weighting by each country’s stock of mortgages widens both gaps (existing-loan rates +{{v:w_r_hi}} and +{{v:w_r_lo}} points; real house prices {{v:w_hp_hi}}% and {{v:w_hp_lo}}%). Greece is left out because the ECB has not published its rate on outstanding mortgages since April 2021; Croatia because it joined the euro in 2023. Every series was downloaded on 18 December 2026; files and script are on the [data page](../../data/).

## Findings

### Interest bills rose within months where loans float

The variable-rate group’s rate on existing mortgages went from {{v:hi_r0}}% in December 2021 to {{v:hi_r_dec22}}% a year later and {{v:hi_r1}}% two years later; the fixed-rate group’s from {{v:lo_r0}}% to {{v:lo_r_dec22}}% and {{v:lo_r1}}%.

{{chart:rates}}

Rates on new mortgages rose almost everywhere, by {{v:new_rise_min}} points (Ireland) to {{v:new_rise_max}} (Estonia), and by more in the variable-rate group ({{v:new_rise_hi_mean}} on average) than in the fixed-rate group ({{v:new_rise_lo_mean}}). Rates on existing loans rose by about as much as new ones, or more, only where loans float: {{v:stock_rise_hi_min}} to {{v:stock_rise_hi_max}} points in the variable-rate group, {{v:stock_rise_lo_min}} to {{v:stock_rise_lo_max}} in the fixed-rate group. The correlation between mortgage type and the rise on existing loans is {{v:corr_expo_stock}} across the 18 ({{v:corr_expo_stock_xmt}} without Malta, whose mostly variable rates barely moved).

On a loan of €100,000 the extra interest from January 2022 to October 2026 comes to about €{{v:extra_hi}} at the variable-rate group’s average rate and €{{v:extra_lo}} at the fixed-rate group’s. The second figure is not what a fixed-rate borrower paid: one who fixed before 2022 paid nothing extra, and the group’s average rises only as new loans replace old ones.

That process is still running. After the ECB began cutting in June 2024 the variable-rate group’s rate fell from its peak of {{v:hi_peak}}% ({{v:hi_peak_month}}) to {{v:hi_r_dec25}}% in December 2025, while the fixed-rate group’s went on rising, to {{v:lo_rn}}% in October 2026 against {{v:lo_new_rn}}% on its new loans. The ECB’s 2026 rises have again reached the variable-rate group first: from {{v:hi_r_dec25}}% to {{v:hi_rn}}% by October 2026, against {{v:lo_r_dec25}}% to {{v:lo_rn}}%.

### The squeeze on income was modest where it is measured

The BIS estimates what households spend on interest and repayments as a share of their income. It covers two of the six variable-rate countries.

{{chart:dsr}}

Finland’s ratio rose from {{v:dsr0_FI}}% at the end of 2021 to {{v:dsrpk_FI}}% in {{v:dsr_fi_pk_quarters}}, Portugal’s from {{v:dsr0_PT}}% to {{v:dsrpk_PT}}% ({{v:dsr_pt_pk_quarters}}). In Spain and Italy it rose by at most {{v:dsr_rise_IT}} points over 2022–24; in Germany, France, Belgium and the Netherlands it stayed at or below its end-2021 level. The ratio is blunt: it is built from total household debt, income and the average interest rate with an assumed repayment period, so it includes consumer credit and households with no mortgage. Spain’s did not rise although its rate on existing mortgages rose {{v:stock_rise_ES}} points.

### Across countries, house prices fell no further where loans float

{{chart:prices}}

By 2022 Q4 the fixed-rate group’s real house prices stood at {{v:ghp_lo_2022-Q4}} (2022 Q2 = 100) and the variable-rate group’s at {{v:ghp_hi_2022-Q4}}; by 2023 Q4, {{v:ghp_lo_2023-Q4}} and {{v:ghp_hi_2023-Q4}}. Taking each country’s lowest point to 2024 Q4, prices fell {{v:hp_tr_lo}}% on average in the fixed-rate countries and {{v:hp_tr_hi}}% in the variable-rate ones ({{v:hp_tr26_lo}}% and {{v:hp_tr26_hi}}% to 2026 Q2). Across the 18 the correlation between mortgage type and the change in real house prices is {{v:hp_corr}}. The indices are not seasonally adjusted; comparing like quarters gives the same picture ({{v:ss_q2q2_hi}}% against {{v:ss_q2q2_lo}}% from 2022 Q2 to 2024 Q2; {{v:ss_q4q4_hi}}% against {{v:ss_q4q4_lo}}% from 2022 Q4 to 2024 Q4). Without the Baltic states the variable-rate countries ({{v:hp_hi_xbaltic_names}}) rose {{v:hp_hi_xbaltic}}%.

Finland and Germany make the point in one pair. Finland’s rate on existing mortgages rose {{v:stock_rise_FI}} points and Germany’s {{v:stock_rise_DE}}, yet real house prices fell {{v:hp_abs_FI}}% in Finland and {{v:hp_abs_DE}}% in Germany.

But the comparison cannot separate mortgage type from growth. Among the {{v:mature_n}} economies whose household spending grew more slowly than the euro area’s ({{v:ea_pre}}% a year) in 2015–19 ({{v:mature_names}}), more variable lending went with weaker prices (correlation {{v:mature_corr}}). Allowing for 2015–19 spending growth across all 18, the {{v:expo_range}}-point range of variable shares goes with prices {{v:hp_slope85_ctrl}} points higher, with a 95% range of {{v:hp_slope85_ctrl_lo}} to {{v:hp_slope85_ctrl_hi}}; without the Baltic states, Cyprus and Malta the range is {{v:hp_slope85_rest_lo}} to {{v:hp_slope85_rest_hi}}. The estimate stays positive whichever one or two countries are left out (lowest {{v:hp_lto_min}}), but leaving out three can turn it negative ({{v:hp_l3o_min}} without {{v:hp_l3o_min_c}}). Across countries, then: no sign of a faster fall, and a drag of up to about {{v:hp_slope85_ctrl_lo_abs}} points not ruled out.

### Within countries, prices follow new-loan rates

A panel separates the two channels better. For each country and each quarter from {{v:panel_q0}} to {{v:panel_q1}} ({{v:panel_n}} observations), it compares real house-price growth over the following year with the change over the previous year in the rate on new mortgages and in the rate on existing ones, with a separate allowance for every country and every quarter, so that each country’s own trend and the shocks common to all are taken out. Standard errors allow for correlation within each country.

| Real house-price growth over the next year, per 1-point rise in | Alone | Together |
|---|---:|---:|
| Rate on new mortgages | {{v:panel_new_only}} (s.e. {{v:panel_new_only_se}}) | {{v:panel_new}} (s.e. {{v:panel_new_se}}) |
| Rate on existing mortgages | {{v:panel_old_only}} (s.e. {{v:panel_old_only_se}}) | {{v:panel_old}} (s.e. {{v:panel_old_se}}) |

Prices grow more slowly after rises in what new buyers pay. After rises in what existing borrowers pay they do not: the estimate is positive, the wrong sign for the cash-flow channel. Read together, the two rates move closely in variable-rate countries, so the split between them is less certain than each alone, but neither version shows the cash-flow channel at work.

### The earlier and later episodes

In the previous rise, from {{v:dfr_2005}}% in 2005 to {{v:dfr_2008}}% in July 2008, the comparison is weaker still. Among the {{v:mem_n}} countries then in the euro with price data from 2006 ({{v:mem_names}}), the variable share of new lending before 2006 correlates {{v:mem_corr}} with the change in real house prices from 2006 Q1 to 2009 Q4, a result carried by Ireland’s bust ({{v:mem_hp_IE}}%). Adding the countries that joined later makes the variable-rate group fall {{v:prev_2009_hi_abs}}% against a rise of {{v:prev_2009_lo}}% for the fixed-rate group, but that rests on the Baltic busts and on countries that did not then face the ECB’s rates (Slovakia’s real prices rose {{v:sk_boom}}% to 2008 Q4 under its own central bank).

Since the ECB began cutting, the pattern across countries has looked like the cash-flow channel. From December 2024 to June 2026 rates on existing loans fell {{v:ease_dr_hi_abs}} points on average in the variable-rate group and rose {{v:ease_dr_lo}} in the fixed-rate group, and real house prices rose {{v:ease_hp_hi}}% and {{v:ease_hp_lo}}% (2024 Q4 to 2026 Q2); across the 18 the correlation is {{v:ease_corr}}. But these are the same countries that did better while their rates were rising, which points to growth rather than the cash-flow channel.

## The argument

The data show that mortgage type decided how fast the ECB’s rises reached existing borrowers. They do not show it deciding how far house prices fell: across countries the variable-rate group did better on average, and within countries prices followed new-loan rates, not existing-loan rates.

> Hypothesis. The type of mortgage decides who pays for a rise in rates and when: existing borrowers at once where loans float, new buyers and refinancers over years where they are fixed. House prices respond to what new buyers pay, which rises everywhere. Debt service rose by about one point of income at most where it is measured, and few owners need to sell when a bill rises by that much. A mechanism not tested here may work the other way in fixed-rate countries: owners holding cheap fixed loans have a reason not to move, which keeps homes off the market.

The rival is that variable rates do weigh on house prices and catch-up growth hid it in 2022–24. The cross-country data partly support it (the {{v:mature_corr}} among slower-growing economies; a range reaching {{v:hp_slope85_ctrl_lo}}). The within-country panel, which takes out each country’s own trend, does not. Spending growth is a rough gauge of each economy’s pace; household incomes would be better and are not used.

**The test.** The ECB raised its deposit rate again in 2026, from {{v:dfr_low25}}% to {{v:dfr_now}}%, and existing-loan rates are again rising faster where loans float. On the rival, the countries whose existing-loan rates rise most should now see the weakest prices; on this argument, prices will follow growth and new-loan rates instead. The claim fails if, across the 18, the rise in existing-mortgage rates from December 2025 to June 2027 correlates −0.4 or lower with the change in real house prices from 2026 Q2 to 2027 Q2 (Eurostat publishes the second quarter in about October 2027). Measured the same way for 2022–24 (rates to December 2023, prices 2022 Q2 to 2024 Q4) it was +{{v:hp_corr_stock}}; in the easing since 2024, when the two readings predict the same sign, it was {{v:ease_corr}}.

## Objections and replies

**Variable shares in new lending misstate what households owed in 2022.** Spain and Portugal moved towards fixed rates after 2015 ({{v:expo1521_ES}}% and {{v:expo1521_PT}}% variable in 2015–21, against {{v:expo_ES}}% and {{v:expo_PT}}% over the whole period). Reply: the rise in rates on existing loans tracks the measure closely ({{v:corr_expo_stock}}), and the panel uses the rates themselves, not the shares.

**The fixed-rate countries’ pain is still to come.** True of interest bills. But their house prices had already fallen further by 2024, and stood at {{v:ghp_lo_2026-Q2}} in 2026 Q2 against {{v:ghp_hi_2026-Q2}} for the variable-rate group (2022 Q2 = 100).

**Relief schemes, lending limits or cash buyers held prices up in the variable-rate countries.** Longer loan terms lower payments at the same rate, limits on lending relative to income differ between countries, and so does the weight of buyers who need no mortgage. None is measured here. Each would help explain why prices did not respond to the cash-flow channel; none would show that they did.

## Limits

- Eighteen countries, one main episode, compared by averages, correlations and a panel. Nothing here is an experiment.
- House price indices differ in method between countries and move a great deal in small markets.
- Mortgage type comes from new lending, not the stock of loans, and only as floating or fixed for up to a year: loans whose rate resets after more than a year count as fixed.
- In Finland much housing debt is borrowed by housing corporations and recorded as company loans, outside the household figures used here ([Bank of Finland](https://www.suomenpankki.fi/en/statistics/statistical-news/mfi-balance-sheet/2024/growth-of-housing-corporations-loan-stock-has-slowed-down/)).
- Arrears, forced sales, transactions and savers’ deposit rates are not measured; valuations (prices against rents) are not tested.

## Sources

- European Central Bank, Data Portal: MFI interest rate statistics (MIR: M.*cc*.B.A22.A.R.A.2250.EUR.O and M.*cc*.B.A2C.A.R.A.2250.EUR.N); risk assessment indicators (RAI: M.*cc*.SVLHPHH.EUR.MIR.Z); balance sheet items (BSI: M.*cc*.N.A.A22.A.1.U2.2250.Z01.E and M.*cc*.N.A.A22.A.I.U2.2250.Z01.A); key interest rates (FM: D.U2.EUR.4F.KR.DFR.LEV). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/).
- Eurostat: house price index (prc_hpi_q), harmonised index of consumer prices (prc_hicp_minr), household final consumption expenditure (namq_10_fcs). [ec.europa.eu/eurostat](https://ec.europa.eu/eurostat/data/database).
- Bank for International Settlements: debt service ratios (WS_DSR, households and NPISHs). [data.bis.org](https://data.bis.org/topics/DSR).
- Bank of Finland, [“Growth of housing corporations’ loan stock has slowed down”](https://www.suomenpankki.fi/en/statistics/statistical-news/mfi-balance-sheet/2024/growth-of-housing-corporations-loan-stock-has-slowed-down/) (2024).
- Every file, with its address and the date it was read, is listed in [SOURCES.md](../../data/variable-rate-mortgages/SOURCES.md).

## Revision history

- 18 December 2026: first published.

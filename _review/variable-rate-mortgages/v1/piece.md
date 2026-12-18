---
title: Do countries with variable-rate mortgages feel rate rises faster?
topic: Monetary policy
standfirst: In household budgets, yes. When the ECB raised rates in 2022–23, borrowers in the euro countries where mortgages float paid more within months; in fixed-rate countries the rise is still arriving. In house prices, no: they fell further where mortgages are fixed. The type of mortgage decided who paid and when, not how far housing fell.
summary: From December 2021 to December 2023 the rate on existing mortgages rose {{v:hi_rise}} points in six variable-rate euro countries and {{v:lo_rise}} in five fixed-rate ones, yet real house prices fell {{v:hp_lo_abs}}% in the fixed-rate group and rose {{v:hp_hi}}% in the variable-rate one.
description: ECB data for 18 euro countries show that the 2022–23 rate rises reached existing borrowers' interest bills within months where mortgages are variable and only slowly where they are fixed, but house prices fell no faster and no further in the variable-rate countries.
claim: Whether a country's mortgages are variable or fixed decided how fast the ECB's 2022–23 rises reached households' interest bills, not how far its house prices fell.
evidence: Rate on existing mortgages, December 2021 to December 2023: **+{{v:hi_rise}} points** in six variable-rate countries, **+{{v:lo_rise}}** in five fixed-rate ones (on new loans +{{v:hi_new_rise}} and +{{v:lo_new_rise}}). Real house prices, 2022 Q2 to 2024 Q4: **+{{v:hp_hi}}%** and **{{v:hp_lo}}%**.
objection: The variable-rate countries mostly grew fast (the Baltics, Portugal, Cyprus). Among the {{v:mature_n}} slower-growing economies, more variable lending went with weaker prices (correlation {{v:mature_corr}}); Finland’s fell {{v:hp_abs_FI}}%.
reply: A small drag cannot be excluded: allowing for growth, the range runs from {{v:hp_slope85_ctrl_lo}} to +{{v:hp_slope85_ctrl_hi}} points. A large one can: Germany, with almost no variable lending, fell further than Finland.
disproof: After the ECB’s 2026 rises (+{{v:dfr_rise_26}} points), real house prices in the variable-rate group doing **3 points or more worse** than in the fixed-rate group from 2026 Q2 to 2027 Q2 (Eurostat, about October 2027). Seen in {{v:test_le3}} of {{v:test_windows}} such spans since 2008, none since 2012.
disproof_short: Real house prices in the six variable-rate euro countries doing 3 points or more worse than in the five fixed-rate ones from 2026 Q2 to 2027 Q2.
questions: How fast did the ECB's rate rises reach mortgage payments? | Did house prices fall more in variable-rate countries?
status: draft
published: 2026-12-18
---

## The short answer

In household budgets, yes, by a wide margin. Between July 2022 and September 2023 the European Central Bank raised its deposit rate from {{v:dfr_before}}% to {{v:dfr_top}}%, the same rise for every country using the euro. In the six countries where most mortgages carry variable rates ({{v:hi_names}}), the average rate on existing mortgages rose {{v:hi_rise}} points from December 2021 to December 2023, and half of that rise had arrived by {{v:hi_half_month}}, {{v:hi_half_after}} months after the first increase. In the five where most are fixed ({{v:lo_names}}) it rose {{v:lo_rise}} points, so the variable-rate group's rise was {{v:rise_ratio}} times as large.

On a loan of €100,000 the extra interest from January 2022 to October 2026 comes to about €{{v:extra_hi}} at the variable-rate group's average rate and €{{v:extra_lo}} at the fixed-rate group's.

In house prices, no. Adjusted for consumer prices, they fell {{v:hp_lo_abs}}% on average in the fixed-rate group between the second quarter of 2022 and the end of 2024 and rose {{v:hp_hi}}% in the variable-rate group. All {{v:hp_lo_fell_n}} fixed-rate countries saw falls; {{v:hp_hi_fell_n}} of the six variable-rate ones did. Across all 18 countries in the comparison, more variable lending went with *stronger* house prices, not weaker.

The hypothesis offered here is that the type of mortgage sets the speed of one channel, the payments of people who already owe money, and that in the euro area this channel was too small to drive house prices. At its worst it added {{v:dsr_rise_FI}} points to the share of income Finnish households spent on their debts. Prices followed what new buyers could borrow and how fast incomes grew, and those differ between countries for reasons that have little to do with how old loans are priced.

## Background

A rise in interest rates reaches housing in two ways. Households that already have a mortgage pay more, if their rate can change: economists call this the cash-flow channel. And people who want to buy can borrow less for the same monthly payment, whatever kind of loan they take. Only the first depends on whether a country's mortgages are fixed or variable. The common expectation is that variable-rate countries therefore "feel" a rise sooner and harder, in spending and in house prices.

The euro area offers an unusually clean test. Its members share one policy rate, but their mortgage markets are very different. In Finland {{v:expo_FI}}% of new mortgages from 2003 to 2021 were at variable rates (floating, or fixed for at most a year); in France {{v:expo_FR}}%. The ECB's rises of 2022–23, {{v:dfr_rise}} points in fourteen months, were the largest since the euro began.

## Data and method

- **Mortgage type.** The ECB's share of variable-rate loans in new lending for house purchase, by country, monthly. A country's exposure is the average from 2003 (later where the series starts later) to December 2021, because the loans outstanding in 2022 were made over those years. Six countries had at least {{v:hi_expo_min}}% and form the variable-rate group; five had at most {{v:lo_expo_max}}% and form the fixed-rate group; seven lie between.
- **Mortgage rates.** The ECB's interest rate statistics: the average rate on all outstanding bank loans to households for house purchase (what existing borrowers are charged) and on new loans, monthly to October 2026. Changes run from December 2021, when the euro-area rate on new mortgages ({{v:u2_new_r0}}%) was still within 0.02 points of its low ({{v:u2_new_low}}% in {{v:u2_new_low_month}}), to December 2023, three months after the last rise.
- **House prices.** Eurostat's house price index for all dwellings, divided by the quarterly average of the harmonised consumer price index, from 2022 Q2 (the quarter before the first rise) to 2024 Q4.
- **Spending, lending and debt service.** Eurostat's household consumption at constant prices; the ECB's annual growth rate of mortgage lending; and the Bank for International Settlements' debt service ratio (interest and principal as a share of disposable income), which it publishes for eight of the countries.

Group figures are simple averages of their countries, so Latvia counts as much as Germany. Comparisons across 18 countries are correlations and small regressions; with one episode and 18 observations they describe association, not cause. Greece is left out because the ECB has not published its rate on outstanding mortgages since April 2021, and Croatia because it joined the euro in January 2023. Every series was downloaded from its publisher on 18 December 2026; the files and the script are on the [data page](../../data/).

## Findings

### Interest bills rose a year sooner, and twelve times as much

The lead chart shows the two groups. The variable-rate group's rate on existing mortgages went from {{v:hi_r0}}% in December 2021 to {{v:hi_r1}}% two years later; by December 2022 it had already risen {{v:hi_rise_2022}} points, against {{v:lo_rise_2022}} for the fixed-rate group. Measured against the ECB's {{v:dfr_rise}}-point rise, about {{v:hi_pass_r1}}% had reached existing borrowers in the variable-rate group by December 2023 and {{v:lo_pass_r1}}% in the fixed-rate group.

{{chart:rates}}

The country detail shows where the difference comes from. Rates on new mortgages rose almost everywhere, by {{v:new_rise_min}} points (Ireland) to {{v:new_rise_max}} (Estonia), and by more in the variable-rate group ({{v:new_rise_hi_mean}} points on average) than in the fixed-rate group ({{v:new_rise_lo_mean}}). Rates on existing loans rose by nearly as much as new rates only where loans float: {{v:stock_rise_hi_min}} to {{v:stock_rise_hi_max}} points in the variable-rate group, {{v:stock_rise_lo_min}} to {{v:stock_rise_lo_max}} in the fixed-rate group. Across the 18 countries the correlation between mortgage type and the rise on existing loans is {{v:corr_expo_stock}} ({{v:corr_expo_stock_xmt}} without Malta), and between mortgage type and the rise on new loans {{v:corr_expo_new}}.

Malta is the exception: its mortgages are mostly variable, but its rates barely moved, {{v:mt_new_rise}} points on new loans and {{v:mt_stock_rise}} on existing ones.

The fixed-rate countries are still catching up. After the ECB began cutting in June 2024, the variable-rate group's rate fell {{v:hi_fall_since_peak}} points from its peak of {{v:hi_peak}}% ({{v:hi_peak_month}}) to December 2025. The fixed-rate group's kept rising as old loans were repaid and new ones made at higher rates: {{v:lo_rise_since_r1}} points more from December 2023 to {{v:lo_rn}}% in October 2026, still {{v:lo_gap_new_stock_rn}} points below the {{v:lo_new_rn}}% charged on its new loans.

The gap between the two groups narrowed from {{v:gap_r1}} points to {{v:gap_rn}}. The 2026 rises show the same pattern on a small scale: from December 2025 to October 2026 the variable-rate group's rate rose {{v:hi_rise_26}} points and the fixed-rate group's {{v:lo_rise_26}}.

### The squeeze on income was real, and small

{{chart:dsr}}

Debt service rose most where loans float. Finland's households spent {{v:dsr0_FI}}% of disposable income on interest and repayments at the end of 2021 and {{v:dsrpk_FI}}% at the peak in {{v:dsrpk_q_FI}}; Portugal's went from {{v:dsr0_PT}}% to {{v:dsrpk_PT}}%. In Spain and Italy the ratio rose by at most {{v:dsr_rise_IT}} points; in Germany, France, Belgium and the Netherlands it never rose above its end-2021 level, as incomes grew faster than interest bills. Across the eight countries the correlation between mortgage type and the rise in debt service is {{v:dsr_corr}}. So the cash-flow channel worked as expected, and at its strongest it added {{v:dsr_rise_FI}} points of income.

### House prices fell no sooner and no further

{{chart:prices}}

The fixed-rate countries' real house prices fell faster from the start: by 2022 Q4 the fixed-rate group's average stood at {{v:ghp_lo_2022-Q4}} (2022 Q2 = 100) and the variable-rate group's at {{v:ghp_hi_2022-Q4}}; by 2023 Q4 the figures were {{v:ghp_lo_2023-Q4}} and {{v:ghp_hi_2023-Q4}}. At their lowest point in the window, prices in the fixed-rate countries were {{v:hp_tr_lo}}% below 2022 Q2 on average, and in the variable-rate countries {{v:hp_tr_hi}}% below.

The correlation across all 18 countries between mortgage type and the change in real house prices is {{v:hp_corr}} (rank correlation {{v:hp_spearman}}): positive, the opposite of what the cash-flow story predicts. It holds for nominal prices ({{v:hp_corr_nom}}), for each country's lowest point ({{v:hp_corr_trough}}), from a 2021 Q4 start ({{v:hp_corr_from21}}), with mortgage type measured over 2015–21 only ({{v:hp_corr_1521}}), and to 2026 Q2 ({{v:hp_corr_latest}}).

The clearest single comparison is Finland and Germany. Finland's rate on existing mortgages rose {{v:stock_rise_FI}} points; Germany's {{v:stock_rise_DE}}. Real house prices fell {{v:hp_abs_FI}}% in Finland and {{v:hp_abs_DE}}% in Germany, and by 2026 Q2 both were more than a fifth below their 2022 level ({{v:hp_latest_FI}}% and {{v:hp_latest_DE}}%).

### Spending and lending show no clear difference either

Household spending at constant prices rose {{v:cons_hi}}% on average in the variable-rate group from 2022 Q2 to 2024 Q4 and {{v:cons_lo}}% in the fixed-rate group. Allowing for each country's spending growth before 2020, each extra point on the rate on existing mortgages goes with a change of {{v:cons_stock_coef}} points in spending growth (95% range {{v:cons_stock_lo}} to {{v:cons_stock_hi}}): the expected sign, too imprecise to tell from nothing. Annual growth of mortgage lending slowed by {{v:loan_dg_hi}} points on average in the variable-rate group between June 2022 and December 2023 and by {{v:loan_dg_lo}} in the fixed-rate group.

## The argument

What the data show: mortgage type decided how fast and how far the ECB's rises reached existing borrowers' interest rates, by a factor of about twelve over the first two years, and it shows in debt service. It did not decide how far house prices fell: they fell further, and sooner, in the fixed-rate countries. Spending and lending did not differ in any way these data can detect.

> Hypothesis. The type of mortgage sets the speed of the cash-flow channel, but in the euro area that channel was too small to move house prices. Even in Finland debt service rose by {{v:dsr_rise_FI}} points of household income at the peak, and few owners need to sell a home when a bill rises by that much. Prices are set by buyers, and buyers everywhere faced higher rates on new loans. What separated countries was how fast incomes were growing, which differs far more across the euro area than the way old loans are priced.

The second half of the hypothesis has support but leaves much unexplained. Across the 18 countries, the change in real house prices correlates {{v:hp_corr_pre}} with spending growth in 2015–19, a rough gauge of how fast each economy was growing before the shock, and {{v:hp_corr_new}} with the rise in rates on new loans. Price rises before 2022, a gauge of overvaluation, explain little ({{v:hp_corr_run}}).

The rival reading is that variable rates did weigh on house prices, and that catch-up growth in the Baltics, Portugal and Cyprus hid it. The data partly support it: among the {{v:mature_n}} economies whose household spending grew more slowly than the euro area's ({{v:ea_pre}}% a year) in 2015–19, {{v:mature_names}}, more variable lending went with weaker prices (correlation {{v:mature_corr}}; {{v:mature2_corr}} if Germany and the Netherlands, at {{v:pre_DE}}% and {{v:pre_NL}}%, are added). Five or seven countries are too few to lean on, but the sign is the one the cash-flow story predicts.

Allowing for growth before 2020 across all 18 countries, the difference between all-variable and all-fixed lending (85 points of the share) goes with prices {{v:hp_slope85_ctrl}} points higher, with a 95% range of {{v:hp_slope85_ctrl_lo}} to {{v:hp_slope85_ctrl_hi}}. A drag of a few points cannot be excluded; a drag on the scale of the gap in interest bills, which would have put the variable-rate group well below the fixed-rate one, can.

**The test.** The ECB raised its deposit rate again in 2026, from {{v:dfr_low25}}% to {{v:dfr_now}}% in June and September. On this argument the variable-rate countries' interest bills should again move first, and they have begun to: from December 2025 to October 2026 that group's rate on existing mortgages rose {{v:hi_rise_26}} points and the fixed-rate group's {{v:lo_rise_26}}. Their house prices should not do worse. The claim fails if, from 2026 Q2 to 2027 Q2, real house prices in the six variable-rate countries do 3 points or more worse than in the five fixed-rate ones (Eurostat publishes the second quarter in about October).

Of the {{v:test_windows}} four-quarter spans since {{v:test_first_window}}, the gap reached 3 points against the variable-rate group in {{v:test_le3}}, all starting between {{v:test_le3_from_first}} and {{v:test_le3_from_last}}, when real house prices fell by a third or more in a year in Estonia ({{v:baltic_0809_EE}}%), Latvia ({{v:baltic_0809_LV}}%) and Lithuania ({{v:baltic_0809_LT}}%) from 2008 Q3 to 2009 Q3; in none of the {{v:test_windows_since2012}} since 2012. Since 2022 the smallest gap was {{v:test_min_since22}} points in the variable-rate group's favour.

A pass would be weak support, because the 2026 rises are a ninth the size of those of 2022–23. A fail, with a rise that small, would be hard to explain without the cash-flow channel.

## Objections and replies

**Variable shares in new lending are a poor measure of what households owed in 2022.** Spain and Portugal moved towards fixed rates after 2015, so their stock of loans was more variable than recent lending. Reply: the measure is checked by the outcome it should predict. The rise in rates on existing loans tracks it closely ({{v:corr_expo_stock}}), and measuring it over 2015–21 instead leaves the house-price correlation positive ({{v:hp_corr_1521}}).

**Two years is too short; the fixed-rate countries' pain is still to come.** True of interest bills: the fixed-rate group's rate on existing loans was still rising in October 2026, {{v:lo_gap_new_stock_rn}} points below its rate on new loans. It does not rescue the house-price prediction, because the fixed-rate countries' house prices had already fallen further by 2024, and were {{v:ghp_lo_2026-Q2}} in 2026 Q2 against {{v:ghp_hi_2026-Q2}} for the variable-rate group.

**Relief schemes and longer loan terms softened the blow in variable-rate countries.** Some of the softening would not show in interest rates, since a longer term lowers payments at the same rate. It would show in debt service, which is what the BIS ratio measures, and that rose only {{v:dsr_rise_FI}} points of income in Finland and less elsewhere. Either way, softening would explain why house prices held up; it would not restore the claim that variable rates make housing feel rises faster.

## Limits

- One episode and 18 countries, compared by simple averages and correlations. Nothing here is an experiment.
- House price indices differ in method between national statistics offices, and small markets (Cyprus, Malta, the Baltics) move a great deal.
- Mortgage type is measured from new lending, not from the stock of loans, which the ECB does not publish by type of rate for each country.
- The debt service ratio covers eight countries and includes repayments of principal. Arrears and forced sales, which would show distress directly, are not measured here.
- Other parts of the same channel are not counted: in variable-rate countries savers' deposit rates may also have risen faster, and banks' margins differ.

## Sources

- European Central Bank, Data Portal: MFI interest rate statistics (MIR: series M.*cc*.B.A22.A.R.A.2250.EUR.O and M.*cc*.B.A2C.A.R.A.2250.EUR.N); risk assessment indicators (RAI: M.*cc*.SVLHPHH.EUR.MIR.Z); balance sheet items (BSI: M.*cc*.N.A.A22.A.1.U2.2250.Z01.E and .I…A); key interest rates (FM: D.U2.EUR.4F.KR.DFR.LEV). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/).
- Eurostat: house price index (prc_hpi_q), harmonised index of consumer prices (prc_hicp_minr), household final consumption expenditure (namq_10_fcs). [ec.europa.eu/eurostat](https://ec.europa.eu/eurostat/data/database).
- Bank for International Settlements: debt service ratios for the private non-financial sector (WS_DSR, households and NPISHs). [data.bis.org](https://data.bis.org/topics/DSR).
- Every file, with its address and the date it was read, is listed in [SOURCES.md](../../data/variable-rate-mortgages/SOURCES.md).

## Revision history

- 18 December 2026: first published.

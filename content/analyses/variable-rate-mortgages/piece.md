---
title: Do countries with variable-rate mortgages feel rate rises faster?
topic: Monetary policy
standfirst: In household budgets, yes: where mortgages float, the ECB’s 2022–23 rises reached borrowers within months; where they are fixed, the rise is still arriving. In house prices, no sign of it: prices tracked the rate on new loans more closely than the rate on existing ones.
summary: From December 2021 to December 2023 the rate on existing mortgages rose {{v:hi_rise}} points in six variable-rate euro countries and {{v:lo_rise}} in five fixed-rate ones, yet real house prices fell {{v:hp_lo_abs}}% on average in the fixed-rate group and rose {{v:hp_hi}}% in the variable-rate one.
description: ECB data for 18 euro countries show the 2022–23 rate rises reached existing borrowers within months where mortgages are variable and only slowly where they are fixed, but house prices fell no further in the variable-rate countries; in a country-quarter panel, prices followed new-loan rates rather than existing-loan rates.
claim: The type of mortgage set how fast the ECB’s rises reached existing borrowers, not how far house prices fell: in a panel of countries, prices tracked what new buyers pay.
evidence: Existing-loan rates, December 2021 to December 2023: **+{{v:hi_rise}} points** in six variable-rate countries, **+{{v:lo_rise}}** in five fixed-rate ones. Real house prices, 2022 Q2 to 2024 Q4: **+{{v:hp_hi}}%** and **{{v:hp_lo}}%**. In a panel of 18 countries, 2016–25, real house-price growth over the next year: **{{v:panel_new_only}} points** per point of rise in new-loan rates, **+{{v:panel_old_only}}** in existing-loan rates.
objection: Catch-up growth in the Baltic states, Portugal and Cyprus hid a cash-flow drag on prices. Among the {{v:mature_n}} slower-growing economies, more variable lending went with weaker prices (correlation {{v:mature_corr}}, carried by Finland).
reply: Possible, but no sign of it in the panel: if growth does not bias the existing-loan estimate, it rules out a drag of more than about {{v:panel_old_only_drag}} points over the variable-rate group’s rise (95%). Across countries a drag of up to about {{v:hp_slope85_ctrl_lo_abs}} points cannot be excluded.
disproof: Re-estimated with house prices to 2028 Q2 (Eurostat, about October 2028), adding quarters whose yearly rate changes cover the end of the 2024–25 cuts and the ECB’s 2026 rises, the panel’s estimate for existing-loan rates falls **below −1.2 points** per point (now +{{v:panel_old_only}}, s.e. {{v:panel_old_only_se}}).
disproof_short: The panel estimate for existing-mortgage rates, re-estimated with house prices to 2028 Q2, falling below −1.2 points of real house-price growth per point.
questions: How fast did the ECB’s rate rises reach mortgage payments? | Did house prices fall more in variable-rate countries?
status: published
published: 2026-12-18
run: 39
---

## The short answer

In household budgets, yes. The European Central Bank raised its deposit rate from {{v:dfr_before}}% to {{v:dfr_top}}% between July 2022 and September 2023, the same for every country using the euro. In the six countries where most mortgages carry variable rates ({{v:hi_names}}), the average rate on existing mortgages rose {{v:hi_rise}} points from December 2021 to December 2023, and half of that had arrived by {{v:hi_half_month}}. In the five where most are fixed ({{v:lo_names}}) it rose {{v:lo_rise}} points.

In house prices, no sign of it. Adjusted for consumer prices, they fell {{v:hp_lo_abs}}% on average in the fixed-rate group between the second quarter of 2022 and the end of 2024 and rose {{v:hp_hi}}% in the variable-rate group. That comparison is muddied by growth, so a panel of countries and quarters, which takes out what all countries share each quarter, matters more. It points the same way, with less force than it first appears: prices grew more slowly after rises in the rate on new mortgages, which every buyer faces, and not after rises in the rate on existing ones, which is what variable-rate borrowers pay.

## Background

A rise in interest rates reaches housing in two ways. Households that already have a mortgage pay more if their rate can change: the cash-flow channel. And buyers can borrow less for the same monthly payment. Mortgage type matters for both, but far more for the first: new variable loans follow short-term market rates and new fixed ones longer-term rates, and both rose in 2022–23, whereas the rate on existing fixed loans hardly moves.

The euro area is an unusually clean test: one policy rate, very different mortgage markets. In Finland {{v:expo_FI}}% of new mortgages from 2003 to 2021 were at variable rates (floating, or fixed for at most a year); in France {{v:expo_FR}}%. The rises of 2022–23, {{v:dfr_rise}} points in fourteen months, were the largest since the euro began.

## Data and method

- **Mortgage type.** The ECB’s share of variable-rate loans in new lending for house purchase, averaged from the start of each country’s series to December 2021. Most series start in 2003; Slovenia’s in 2007, Cyprus’s and Malta’s in 2008, Slovakia’s in 2009, Estonia’s in 2011, Latvia’s in 2014 and Lithuania’s in 2015; some have gaps (listed in the sources file). Countries at {{v:hi_cut}}% or more form the variable-rate group (six), those at {{v:lo_cut}}% or less the fixed-rate group (five); seven lie between, including Malta at {{v:expo_MT}}%.
- **Mortgage rates.** The ECB’s average rates on all outstanding bank mortgages to households (what existing borrowers are charged) and on new ones, monthly to October 2026. Changes run from December 2021, when the euro-area rate on new mortgages ({{v:u2_new_r0}}%) was within 0.02 points of its low, to December 2023.
- **House prices.** Eurostat’s house price index for all dwellings over the quarterly consumer price index.
- **Spending and debt service.** Eurostat’s household consumption at constant prices; the BIS debt service ratio, published for eight of the countries.

Group figures are simple averages. Weighted by each country’s stock of mortgages in December 2021 the gaps widen: existing-loan rates +{{v:w_r_hi}} and +{{v:w_r_lo}} points, real house prices {{v:w_hp_hi}}% and {{v:w_hp_lo}}% (Finland and Portugal hold {{v:w_fi_pt_share}}% of the variable-rate group’s stock). Greece is left out because the ECB has not published its rate on outstanding mortgages since April 2021; Croatia because it joined the euro in 2023. Every series was downloaded on 18 December 2026; files and script are on the [data page](../../data/).

## Findings

### Interest bills rose within months where loans float

The lead chart shows the two groups; the shaded months are the two years over which the changes are measured.

{{chart:rates}}

Rates on new mortgages rose by at least {{v:new_rise_min}} points (Ireland) and up to {{v:new_rise_max}} (Estonia) in every country but Malta ({{v:mt_new_rise}}), and by more in the variable-rate group ({{v:new_rise_hi_mean}} on average) than in the fixed-rate group ({{v:new_rise_lo_mean}}). Rates on existing loans rose about as much as new ones, or more, in five of the six variable-rate countries and in Spain (Cyprus: {{v:cy_stock_rise}} against {{v:cy_new_rise}}); in the fixed-rate group they rose {{v:stock_rise_lo_min}} to {{v:stock_rise_lo_max}} points. The correlation between mortgage type and the rise on existing loans is {{v:corr_expo_stock}} across the 18 ({{v:corr_expo_stock_xmt}} without Malta).

On a loan of €100,000 the extra interest from January 2022 to October 2026 comes to about €{{v:extra_hi}} at the variable-rate group’s average rate and €{{v:extra_lo}} at the fixed-rate group’s. Both assume the balance stays the same. The second figure is not what a fixed-rate borrower paid: one who fixed before 2022 paid nothing extra, and the group’s average rises only as new loans replace old ones.

That process is still running. After the ECB began cutting in June 2024 the variable-rate group’s rate fell from its peak of {{v:hi_peak}}% ({{v:hi_peak_month}}) to {{v:hi_r_dec25}}% in December 2025, while the fixed-rate group’s went on rising, to {{v:lo_rn}}% in October 2026 against {{v:lo_new_rn}}% on its new loans. Around the ECB’s 2026 rises, from May to October 2026, the variable-rate group’s rate rose from {{v:hi_r_may26}}% to {{v:hi_rn}}% and the fixed-rate group’s from {{v:lo_r_may26}}% to {{v:lo_rn}}%.

### The squeeze on income was modest where it is measured

The BIS estimates what households spend on interest and repayments as a share of their income. It covers two of the six variable-rate countries.

{{chart:dsr}}

Finland’s ratio rose from {{v:dsr0_FI}}% at the end of 2021 to {{v:dsrpk_FI}}% in {{v:dsr_fi_pk_quarters}}, a rise of {{v:dsr_rise_FI}} points; Portugal’s from {{v:dsr0_PT}}% to {{v:dsrpk_PT}}%. In Spain and Italy it rose by at most {{v:dsr_rise_IT}} points over 2022–24, and in Germany, France, Belgium and the Netherlands it stayed at or below its end-2021 level. The ratio is blunt: it is built from total household debt, income and the average interest rate, so it includes consumer credit and households with no mortgage.

Household spending gives no clearer signal. At constant prices it rose {{v:cons_hi}}% on average in the variable-rate group from 2022 Q2 to 2024 Q4 and {{v:cons_lo}}% in the fixed-rate group, but the medians are {{v:cons_hi_med}}% and {{v:cons_lo_med}}%, and {{v:cons_hi_fell_n}} variable-rate countries saw spending fall against {{v:cons_lo_fell_n}} of the fixed-rate ones. Allowing for each country’s spending growth before 2020, each point of rise in existing-loan rates goes with {{v:cons_stock_coef}} points of spending growth (95% range {{v:cons_stock_lo}} to {{v:cons_stock_hi}}), or about {{v:cons_implied}} points over the {{v:stock_gap_grp}}-point gap between the groups: not small, but too imprecise to tell from zero.

### Across countries, house prices fell no further where loans float

{{chart:prices}}

By 2022 Q4 the fixed-rate group’s real house prices stood at {{v:ghp_lo_2022-Q4}} (2022 Q2 = 100) and the variable-rate group’s at {{v:ghp_hi_2022-Q4}}; by 2023 Q4, {{v:ghp_lo_2023-Q4}} and {{v:ghp_hi_2023-Q4}}. Across the 18 the correlation between mortgage type and the change in real house prices is {{v:hp_corr}}; the change correlates {{v:hp_corr_new}} with the rise in new-loan rates and +{{v:hp_corr_stock}} with the rise in existing-loan rates. Comparing like quarters, since the indices are not seasonally adjusted, gives the same picture ({{v:ss_q2q2_hi}}% against {{v:ss_q2q2_lo}}% from 2022 Q2 to 2024 Q2), and so does leaving out the Baltic states (the other three variable-rate countries, {{v:hp_hi_xbaltic_names}}, rose {{v:hp_hi_xbaltic}}%). Finland’s rate on existing mortgages rose {{v:stock_rise_FI}} points and Germany’s {{v:stock_rise_DE}}, yet real house prices fell {{v:hp_abs_FI}}% in Finland and {{v:hp_abs_DE}}% in Germany.

But the comparison cannot separate mortgage type from growth. Among the {{v:mature_n}} economies whose household spending grew more slowly than the euro area’s ({{v:ea_pre}}% a year) in 2015–19 ({{v:mature_names}}), more variable lending went with weaker prices (correlation {{v:mature_corr}}). Allowing for 2015–19 spending growth across all 18, the {{v:expo_range}}-point range of variable shares goes with prices {{v:hp_slope85_ctrl}} points higher, with a 95% range of {{v:hp_slope85_ctrl_lo}} to {{v:hp_slope85_ctrl_hi}}. The estimate stays positive whichever one or two countries are left out (lowest {{v:hp_lto_min}}), but leaving out three can turn it negative ({{v:hp_l3o_min}} without {{v:hp_l3o_min_c}}).

### A country-quarter panel

A panel uses every country and quarter. For each country and quarter from {{v:panel_q0}} to {{v:panel_q1}}, it relates real house-price growth over the following year to the change over the previous year in the rate on new mortgages and in the rate on existing ones, with a separate allowance for every country (its average growth) and every quarter (shocks common to all, such as the ECB’s own moves). Quarters count when all three months of both rates are published: {{v:panel_n}} observations, {{v:panel_full_q}} quarters for most countries ({{v:panel_short}}). Standard errors allow for correlation within each country.

| Points of real house-price growth over the next year, per 1-point rise in | Alone | Together |
|---|---:|---:|
| Rate on new mortgages | {{v:panel_new_only}} (s.e. {{v:panel_new_only_se}}) | {{v:panel_new}} (s.e. {{v:panel_new_se}}) |
| Rate on existing mortgages | +{{v:panel_old_only}} (s.e. {{v:panel_old_only_se}}) | +{{v:panel_old}} (s.e. {{v:panel_old_se}}) |

Prices grew more slowly after rises in what new buyers pay, and not after rises in what existing borrowers pay. Because the quarter allowance removes what all countries share, these estimates come from differences between countries in the same quarter. The lower end of the 95% range for existing-loan rates is {{v:panel_old_only_lo}} per point (a normal approximation; with 18 countries a t-distribution would widen it), so if growth does not bias the estimate, the data rule out a drag of more than about {{v:panel_old_only_drag}} points over the variable-rate group’s {{v:hi_rise}}-point rise. With a separate trend for each country the estimate is +{{v:panel_old_trend}} (s.e. {{v:panel_old_trend_se}}).

The panel is less independent than it looks. Almost all the variation in existing-loan rates comes from 2022–24 (the spread of yearly changes was {{v:panel_sd_old_pre}} points before mid-2021 and {{v:panel_sd_old_post}} after), so it rests on the same episode as the cross-country comparison, and the country allowance removes each country’s average growth, not its growth in those years. The “together” column shows the strain: within the variable-rate group the two rates move almost as one (correlation {{v:panel_within_corr_hi}} once country and quarter averages are removed), and a significantly positive estimate for existing-loan rates is more likely a sign of something left out, such as growth, than a real effect. A 1-point rise in both together goes with {{v:panel_both_sum}} points.

### Earlier and later episodes

In the previous rise, from {{v:dfr_2005}}% in 2005 to {{v:dfr_2008}}% in July 2008, the comparison is weaker still. Among the {{v:mem_n}} countries then in the euro with price data from 2006, the variable share of new lending before 2006 correlates {{v:mem_corr}} with the change in real house prices from 2006 Q1 to 2009 Q4, a result carried by Ireland’s bust ({{v:mem_hp_IE}}%). Including countries that joined later gives a larger gap (the variable-rate group fell {{v:prev_2009_hi_abs}}%, the fixed-rate group rose {{v:prev_2009_lo}}%), but that rests on the Baltic busts and on countries not then subject to the ECB.

Since the ECB began cutting, the cross-country pattern has looked like the cash-flow channel: from December 2024 to June 2026 existing-loan rates fell {{v:ease_dr_hi_abs}} points in the variable-rate group and rose {{v:ease_dr_lo}} in the fixed-rate group, real house prices rose {{v:ease_hp_hi}}% and {{v:ease_hp_lo}}% (2024 Q4 to 2026 Q2), and across the 18 the change in existing-loan rates correlates {{v:ease_corr}} with the change in real house prices. But these countries also did better while their rates were rising, which points to growth.

## The argument

The data show that mortgage type decided how fast the ECB’s rises reached existing borrowers. They do not show it deciding how far house prices fell: across countries the variable-rate group did better on average, and in the panel prices tracked new-loan rates, though that evidence rests mainly on one episode, and across countries new-loan rates rose more in the variable-rate group, which did better.

> Hypothesis. The type of mortgage decides who pays for a rise in rates and when: existing borrowers at once where loans float, new buyers and refinancers over years where they are fixed. House prices respond to what new buyers pay, which rises everywhere. Where it is measured, debt service rose by at most {{v:dsr_rise_FI}} points of income (Finland), and few owners need to sell when a bill rises by that much. A mechanism not tested here may work the other way in fixed-rate countries: owners holding cheap fixed loans have a reason not to move, which keeps homes off the market.

The rival is that variable rates do weigh on house prices and catch-up growth hid it. The cross-country data leave room for it (the {{v:mature_corr}} among slower-growing economies; a range reaching {{v:hp_slope85_ctrl_lo}}). If growth does not bias it, the panel narrows that room to a drag of at most about {{v:panel_old_only_drag}} points, on evidence from the same years. Household incomes would be a better growth control than spending and are not used.

**The test.** The ECB raised its deposit rate again in 2026, from {{v:dfr_low25}}% to {{v:dfr_now}}% by October, where these data end (it has since announced a further rise, to {{v:dfr_announced}}% from {{v:dfr_announced_date}}), and existing-loan rates again rose faster where loans float. The panel compares each quarter’s rates with a year earlier and prices with a year later, so house prices to 2028 Q2 (published about October 2028) add the quarters 2025 Q3 to 2027 Q2, whose yearly rate changes cover the end of the 2024–25 cuts and then the 2026 rises; the panel can be re-estimated then. If the estimate for existing-loan rates alone falls below −1.2 points per point (about two standard errors below zero), the cash-flow channel is moving prices and the claim fails. The test has little power: a few quarters and a small rise will move the estimate little, so a pass would add little. A fail would be hard to explain away.

## Objections and replies

**Variable shares in new lending misstate what households owed in 2022.** Spain and Portugal moved towards fixed rates after 2015 ({{v:expo1521_ES}}% and {{v:expo1521_PT}}% variable in 2015–21, against {{v:expo_ES}}% and {{v:expo_PT}}% over the whole period). Reply: the rise in rates on existing loans tracks the measure closely ({{v:corr_expo_stock}}), and the panel uses the rates themselves.

**The fixed-rate countries’ pain is still to come.** True of interest bills. But their house prices had already fallen further by 2024, and stood at {{v:ghp_lo_2026-Q2}} in 2026 Q2 against {{v:ghp_hi_2026-Q2}} for the variable-rate group (2022 Q2 = 100).

**Relief schemes, lending limits or cash buyers held prices up in the variable-rate countries.** Longer loan terms lower payments at the same rate, limits on lending relative to income differ between countries, and so does the weight of buyers who need no mortgage. None is measured here. Each would help explain why prices did not respond to the cash-flow channel; none would show that they did.

## Limits

- Eighteen countries and essentially one episode, compared by averages, correlations and a panel. Nothing here is an experiment, and mortgage type is not assigned at random: it reflects how banks fund themselves, past inflation and who owns the banks.
- Variable loans are priced off market rates such as Euribor, which moved before the deposit rate did; the deposit rate is used here only as a common yardstick.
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

- 19 December 2026: the ECB’s newly announced rise (deposit rate {{v:dfr_announced}}% from {{v:dfr_announced_date}}, from the ECB’s key-rates page) added to the sentence on the 2026 rises; no figure changed. An AI recomputation of about 60 figures found no figure that disagrees with the data.
- 18 December 2026: first published, under the owner’s rule for pieces that reach no publishable round in eight: this is the fifth version (average score 7.98 from five AI reviewers), the highest-scoring version whose fact-check found no figure that disagrees with the data. Before publication its test was re-dated (the quarters needed to see the 2026 rises run to house prices for 2028 Q2, not 2027 Q2) and some wording corrected as that AI review asked: Malta’s and Cyprus’s rates, the spending estimate stated per point, the weighted group’s make-up, the panel described as a comparison across countries within each quarter and its bound as conditional on growth not biasing it. No figure changed.

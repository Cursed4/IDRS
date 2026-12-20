---
title: Do countries with variable-rate mortgages feel rate rises faster?
topic: Monetary policy
standfirst: In interest bills, yes: where mortgages float, the ECB’s 2022–23 rises reached borrowers within months; where they are fixed, the rise is still arriving. In house prices, no sign of it: they fell no further where loans float, though a slowdown of a few points a year cannot be excluded.
summary: From December 2021 to December 2023 the rate on existing mortgages rose {{v:hi_rise}} points in six variable-rate euro countries and {{v:lo_rise}} in five fixed-rate ones, yet real house prices fell {{v:hp_lo_abs}}% on average in the fixed-rate group and rose {{v:hp_hi}}% in the variable-rate one.
description: ECB data for 18 euro countries show the 2022–23 rate rises reached existing borrowers within months where mortgages are variable and only slowly where they are fixed; house prices fell no further where loans float, and a panel finds no sign of a drag, though it cannot exclude a slowdown of a few points a year.
claim: The type of mortgage set how fast the ECB’s rises reached existing borrowers’ interest bills; house prices show no sign that it set how far they fell, though a slowdown in house-price growth of up to {{v:grid_max}} points a year cannot be excluded.
evidence: Existing-loan rates rose **{{v:hi_rise}} points** where most mortgages float and **{{v:lo_rise}}** where most are fixed, 2021–23. Real house prices rose **{{v:hp_hi}}%** in the first group and fell **{{v:hp_lo_abs}}%** in the second (Finland −{{v:hp_abs_FI}}%). In all {{v:grid_n}} versions of a comparison by exposure fixed in advance, prices grew faster afterwards where more loans float, not slower; at worst the data allow **{{v:grid_max}} points** a year slower.
objection: The more exposed countries were growing faster for reasons GDP does not capture, and that hid a slowdown. With quarters to 2023 Q4 only, their prices grew significantly faster after the rises (p {{v:w_exrise_p}}), which no effect of the loans can explain.
reply: Agreed that something pushes the estimates up. That is why the claim stops at “no sign” and quotes the widest slowdown any version tried leaves open, not the narrowest.
disproof: With house prices to 2028 Q2 (about October 2028), on the eight new quarters alone, prices grow more slowly where more mortgages float by more than **{{v:ex_test_line}} points per point of exposure**: about {{v:bench21}} points a year at the 2022–23 gap, the slowdown the new-loan rate implied over that episode.
disproof_short: With house prices to 2028 Q2, prices growing more slowly where more mortgages float, on the new quarters alone, by more than the new-loan rate implied over 2021–25.
questions: How fast did the ECB’s rate rises reach mortgage payments? | Did house prices fall more in variable-rate countries?
status: published
published: 2026-12-18
revised: 2026-12-20
revised_note: exposure fixed in advance, bootstrap ranges, growth controls; the house-price claim narrowed
run: 61
---

## The short answer

In interest bills, yes. The European Central Bank raised its deposit rate from {{v:dfr_before}}% to {{v:dfr_top}}% between July 2022 and September 2023, the same for every country using the euro. In the six countries where most mortgages carry variable rates ({{v:hi_names}}), the average rate on existing mortgages rose {{v:hi_rise}} points from December 2021 to December 2023, and half of that had arrived by {{v:hi_half_month}}. In the five where most are fixed ({{v:lo_names}}) it rose {{v:lo_rise}} points. Measured against the ECB’s deposit rate, which rose {{v:dfr_rise}} points, the variable-rate group’s borrowers saw about {{v:pass_dfr}}% of the rise within two years (their loans reset on market rates such as Euribor, which are not used here).

In house prices, no sign of it. Adjusted for consumer prices, they fell {{v:hp_lo_abs}}% on average in the fixed-rate group between the second quarter of 2022 and the end of 2024 and rose {{v:hp_hi}}% in the variable-rate group, though Finland, the most variable of all, fell {{v:hp_abs_FI}}%. A panel of countries and quarters, measuring each country’s exposure in advance as its share of variable loans times the change in the ECB’s rate, finds that prices grew faster after rises where loans float, though not significantly. It cannot exclude a slowdown in house-price growth of a few points a year (up to {{v:grid_max}} across the versions tried), partly because faster growth in the exposed countries seems to push the estimates up.

## Background

A rise in interest rates reaches housing in two ways. Households that already have a mortgage pay more if their rate can change: the cash-flow channel. And buyers can borrow less for the same monthly payment. Mortgage type matters for both, but far more for the first: new variable loans follow short-term market rates and new fixed ones longer-term rates, and both rose in 2022–23, whereas the rate on existing fixed loans hardly moves.

The euro area offers a useful comparison: one policy rate, very different mortgage markets. In Finland, on average {{v:expo_FI}}% of each month’s new mortgages from 2003 to 2021 were at variable rates (floating, or fixed for at most a year); in France {{v:expo_FR}}%. The rises of 2022–23, {{v:dfr_rise}} points in fourteen months, were the largest since the euro began.

## Data and method

- **Mortgage type.** The ECB’s share of variable-rate loans in new lending for house purchase, averaged from the start of each country’s series to December 2021. Most series start in 2003; Slovenia’s in 2007, Cyprus’s and Malta’s in 2008, Slovakia’s in 2009, Estonia’s in 2011, Latvia’s in 2014 and Lithuania’s in 2015; some have gaps (listed in the sources file). Countries at {{v:hi_cut}}% or more form the variable-rate group (six), those at {{v:lo_cut}}% or less the fixed-rate group (five); seven lie between, including Malta at {{v:expo_MT}}%.
- **Mortgage rates.** The ECB’s average rates on all outstanding bank mortgages to households (what existing borrowers are charged) and on new ones, monthly to October 2026. Changes run from December 2021, when the euro-area rate on new mortgages ({{v:u2_new_r0}}%) was within 0.02 points of its low, to December 2023.
- **House prices.** Eurostat’s house price index for all dwellings over the quarterly consumer price index.
- **Spending, debt service and growth.** Eurostat’s household consumption and GDP at constant prices; the BIS debt service ratio, published for eight of the countries.

Group figures are simple averages. Weighted by each country’s stock of mortgages in December 2021 the gaps widen: existing-loan rates +{{v:w_r_hi}} and +{{v:w_r_lo}} points, real house prices {{v:w_hp_hi}}% and {{v:w_hp_lo}}% (Finland and Portugal hold {{v:w_fi_pt_share}}% of the variable-rate group’s stock). Greece is left out because the ECB has not published its rate on outstanding mortgages since April 2021; Croatia because it joined the euro in 2023. The ECB, BIS and price series were downloaded on 18 December 2026 and GDP on 20 December; files and script are on the [data page](../../data/).

## Findings

### Interest bills rose within months where loans float

The lead chart shows the two groups; the shaded months are the two years over which the changes are measured.

{{chart:rates}}

Rates on new mortgages rose by at least {{v:new_rise_min}} points (Ireland) and up to {{v:new_rise_max}} (Estonia) in every country but Malta ({{v:mt_new_rise}}), and by more in the variable-rate group ({{v:new_rise_hi_mean}} on average) than in the fixed-rate group ({{v:new_rise_lo_mean}}). Rates on existing loans rose about as much as new ones, or more, in five of the six variable-rate countries and in Spain (Cyprus: {{v:cy_stock_rise}} against {{v:cy_new_rise}}); in the fixed-rate group they rose {{v:stock_rise_lo_min}} to {{v:stock_rise_lo_max}} points. The correlation between mortgage type and the rise on existing loans is {{v:corr_expo_stock}} across the 18 ({{v:corr_expo_stock_xmt}} without Malta).

On a loan of €100,000 the extra interest from January 2022 to October 2026 comes to about €{{v:extra_hi}} at the variable-rate group’s average rate and €{{v:extra_lo}} at the fixed-rate group’s, if the balance stays the same. The second figure is not what a fixed-rate borrower paid: one who fixed before 2022 paid nothing extra, and the group’s average rises only as new loans replace old ones.

That process is still running. After the ECB began cutting in June 2024 the variable-rate group’s rate fell from its peak of {{v:hi_peak}}% ({{v:hi_peak_month}}) to {{v:hi_r_dec25}}% in December 2025, while the fixed-rate group’s rose in all but one month, to {{v:lo_rn}}% in October 2026, against {{v:lo_new_rn}}% on its new loans. From May to October 2026, around the ECB’s 2026 rises, the two groups’ rates went from {{v:hi_r_may26}}% to {{v:hi_rn}}% and from {{v:lo_r_may26}}% to {{v:lo_rn}}%.

### The squeeze on income was modest where it is measured

The BIS estimates what households spend on interest and repayments as a share of income; it covers two of the six variable-rate countries.

{{chart:dsr}}

Finland’s ratio rose from {{v:dsr0_FI}}% at the end of 2021 to {{v:dsrpk_FI}}% in {{v:dsr_fi_pk_quarters}}, a rise of {{v:dsr_rise_FI}} points; Portugal’s from {{v:dsr0_PT}}% to {{v:dsrpk_PT}}%. In Spain and Italy it rose by at most {{v:dsr_rise_IT}} points over 2022–24, and in Germany, France, Belgium and the Netherlands it stayed at or below its end-2021 level.

Household spending gives no clearer signal. At constant prices it rose {{v:cons_hi}}% on average in the variable-rate group from 2022 Q2 to 2024 Q4 and {{v:cons_lo}}% in the fixed-rate group (medians {{v:cons_hi_med}}% and {{v:cons_lo_med}}%). Allowing for each country’s spending growth before 2020, each point of rise in existing-loan rates goes with {{v:cons_stock_coef}} points of spending growth (95% range {{v:cons_stock_lo}} to {{v:cons_stock_hi}}): too imprecise to tell from zero. Mortgage lending has since grown faster in the variable-rate group: {{v:loan_g_hi_2024}}% against {{v:loan_g_lo_2024}}% a year in December 2024, and {{v:loan_g_hi_2025}}% against {{v:loan_g_lo_2025}}% in December 2025.

### Across countries, house prices fell no further where loans float

The fixed-rate countries’ real house prices fell further and turned later: their average was lowest in {{v:fixed_low_q}} ({{v:fixed_low}}, 2022 Q2 = 100) and still {{v:fixed_last}} in 2026 Q2.

{{chart:prices}}

By 2023 Q4 the fixed-rate group’s real house prices stood at {{v:ghp_lo_2023-Q4}} (2022 Q2 = 100) and the variable-rate group’s at {{v:ghp_hi_2023-Q4}}. Across the 18 the correlation between mortgage type and the change in real house prices is {{v:hp_corr}}; the change correlates {{v:hp_corr_new}} with the rise in new-loan rates and +{{v:hp_corr_stock}} with the rise in existing-loan rates. Like quarters give the same picture ({{v:ss_q2q2_hi}}% against {{v:ss_q2q2_lo}}% from 2022 Q2 to 2024 Q2), and so does leaving out the Baltic states (the other three variable-rate countries rose {{v:hp_hi_xbaltic}}%). Consumer prices rose by similar amounts in the two groups ({{v:infl_hi}}% and {{v:infl_lo}}%); in nominal terms house prices rose {{v:hp_nom_hi}}% and {{v:hp_nom_lo}}%.

But the comparison cannot separate mortgage type from growth. Among the {{v:mature_n}} economies whose household spending grew more slowly than the euro area’s ({{v:ea_pre}}% a year) in 2015–19 ({{v:mature_names}}), more variable lending went with weaker prices (correlation {{v:mature_corr}}). Allowing for 2015–19 spending growth across all 18, the {{v:expo_range}}-point range of variable shares goes with prices {{v:hp_slope85_ctrl}} points higher, with a 95% range of {{v:hp_slope85_ctrl_lo}} to {{v:hp_slope85_ctrl_hi}}.

### A country-quarter panel

A panel uses every country and quarter. For each from {{v:panel_q0}} to {{v:panel_q1}}, it relates real house-price growth over the following year to the change over the previous year in mortgage rates (quarterly averages of the monthly rates), with an allowance for every country (its average growth) and every quarter (shocks common to all, such as the ECB’s own moves). Quarters count when all three months of both rates are published: {{v:panel_n}} observations ({{v:panel_short}}; {{v:panel_full_q}} quarters for the rest). With 18 countries or fewer, ordinary clustered standard errors are too narrow, so the ranges and p-values below come from a wild cluster bootstrap, which reweights each country’s residuals as a block, with the null imposed, and finds each range by inverting the test (where a standard error is given instead, it is the ordinary clustered one). With five or six countries even this is unreliable.

| Points of yearly house-price growth, per 1-point rise in | Alone | Together |
|---|---:|---:|
| Rate on new mortgages | {{v:w_new_only_b}} (p {{v:w_new_only_ptxt}}) | {{v:w_tog_new_b}} (p {{v:w_tog_new_ptxt}}) |
| Rate on existing mortgages | +{{v:w_main_b}} (p {{v:w_main_ptxt}}) | +{{v:w_tog_old_b}} (p {{v:w_tog_old_ptxt}}) |

Prices grew more slowly after rises in what new buyers pay, and not after rises in what existing borrowers pay. Put together, the two rates pull in opposite directions, and the existing-loan rate’s estimate becomes significantly positive. With country and quarter averages across all 18 removed, the two rates correlate {{v:panel_within_corr_hi}} within the variable-rate group. A significant rise in prices after a rise in what existing borrowers pay is not believable as an effect of the loans; like the exposure results below, it points to something left out. The new-loan link itself comes mainly from the quiet years: {{v:pp_quiet_new}} (s.e. {{v:pp_quiet_new_se}}) from 2016 to mid-2021, when differences between countries were mostly banks’ margins, and {{v:pp_ep_new}} ({{v:pp_ep_new_se}}) from 2021 Q3.

**The rate on existing loans is a weak measure of exposure.** In fixed-rate countries it rises as new loans at higher rates replace old ones, so it moves with turnover in the housing market. The five fixed-rate countries alone give +{{v:w_five_b}} per point (range {{v:w_five_lo}} to +{{v:w_five_hi}}, p {{v:w_five_p}}), an implausibly large link that appears only as the 2024–25 quarters are added (+{{v:drift_five_20234}} with prices to the year after 2023 Q4, +{{v:drift_five_20252}} to 2025 Q2). Allowing for past growth of mortgage lending leaves it at +{{v:w_fivelend_b}}, so lending volume is not the explanation; what is, these data cannot say.

**Exposure fixed in advance.** The cleaner measure is each country’s variable share (2003–21) times the yearly change in the ECB’s deposit rate (quarterly averages of month-end rates): it is fixed before 2022 and cannot respond to the housing market. On 2016–25 it gives +{{v:w_ex_b}} (range {{v:w_ex_lo}} to +{{v:w_ex_hi}}, p {{v:w_ex_p}}), and +{{v:w_exgdp_b}} with each country’s GDP growth over the previous year. The largest yearly gap in this measure between the groups was {{v:exgap}}: {{v:shgap}} points of variable share (the groups average {{v:sh_hi}}% and {{v:sh_lo}}%) times the deposit rate’s {{v:ddfr}}-point rise in the year to {{v:ddfr_q}}. At that gap, the lower end of the range rules out a drag of more than {{v:w_ex_drag}} points of yearly house-price growth.

Only the version with a GDP control is more favourable ({{v:w_exgdp_drag}}). The bound depends on which quarters set each country’s normal growth (starting in 2011: {{v:w_ex11s_drag}} points; from 2021 Q3 only: {{v:w_ex21_drag}}), on single countries (up to {{v:ex_loo_max}} without {{v:ex_loo_max_c}}) and on timing: with prices over the same year as the rate change the range runs from {{v:w_exh0_lo}} to +{{v:w_exh0_hi}}, leaving open {{v:w_exh0_drag}} points. With prices two or three years ahead it leaves open {{v:ex_h2_drag}} and {{v:ex_h3_drag}} points of two- and three-year growth. On 2006–15 exposure gives +{{v:w_exearly_b}} (range {{v:w_exearly_lo}} to +{{v:w_exearly_hi}}), which leaves open far more.

Across a grid of four start dates (2008, 2011, 2016 and mid-2021), prices over the same or the next year, and with or without GDP growth, all {{v:grid_n}} estimates are positive and the slowdown left open runs from {{v:grid_min}} to {{v:grid_max}} points a year, widest from {{v:grid_max_start}} with prices over {{v:grid_max_prices}} (range from {{v:grid_max_lo}}; the grid is on the data page).

For scale: if extra interest on existing loans weighed on prices as much as the new-loan rate appears to, the {{v:gap4}}-point yearly gap between the groups’ existing-loan rates would mean a slowdown of {{v:bench}} points a year using the 2016–25 link ({{v:w_new_only_b}} per point), or {{v:bench21}} using the link from 2021 Q3 ({{v:w_new21_b}}). With its own uncertainty the first runs from {{v:bench_lo}} to {{v:bench_hi}}. The data cannot rule out a slowdown of either size.

{{chart:bounds}}

**Every version: estimate, 95% range and p-value**

| Version | Estimate | 95% range | p |
|---|---:|---:|---:|
| Exposure, 2016–25 | +{{v:w_ex_b}} | {{v:w_ex_lo}} to +{{v:w_ex_hi}} | {{v:w_ex_p}} |
| Exposure + GDP | +{{v:w_exgdp_b}} | {{v:w_exgdp_lo}} to +{{v:w_exgdp_hi}} | {{v:w_exgdp_p}} |
| Exposure, 11 grouped only | +{{v:w_ex11_b}} | {{v:w_ex11_lo}} to +{{v:w_ex11_hi}} | {{v:w_ex11_p}} |
| Exposure from 2011 | +{{v:w_ex11s_b}} | {{v:w_ex11s_lo}} to +{{v:w_ex11s_hi}} | {{v:w_ex11s_p}} |
| Exposure from 2021 Q3 | +{{v:w_ex21_b}} | {{v:w_ex21_lo}} to +{{v:w_ex21_hi}} | {{v:w_ex21_p}} |
| Exposure, prices same year | +{{v:w_exh0_b}} | {{v:w_exh0_lo}} to +{{v:w_exh0_hi}} | {{v:w_exh0_p}} |
| Existing rate, 2016–25 | +{{v:w_main_b}} | {{v:w_main_lo}} to +{{v:w_main_hi}} | {{v:w_main_p}} |
| Existing + GDP | +{{v:w_gdp_b}} | {{v:w_gdp_lo}} to +{{v:w_gdp_hi}} | {{v:w_gdp_p}} |
| Existing + lending | +{{v:w_lend_b}} | {{v:w_lend_lo}} to +{{v:w_lend_hi}} | {{v:w_lend_p}} |
| Existing, 11 grouped only | +{{v:w_eleven_b}} | {{v:w_eleven_lo}} to +{{v:w_eleven_hi}} | {{v:w_eleven_p}} |
| Existing from 2011 | +{{v:w_from2011_b}} | {{v:w_from2011_lo}} to +{{v:w_from2011_hi}} | {{v:w_from2011_p}} |
| Existing from 2021 Q3 | +{{v:w_from2021_b}} | {{v:w_from2021_lo}} to +{{v:w_from2021_hi}} | {{v:w_from2021_p}} |
| Existing, no Baltic states | +{{v:w_nobaltic_b}} | {{v:w_nobaltic_lo}} to +{{v:w_nobaltic_hi}} | {{v:w_nobaltic_p}} |
| *Not in the chart:* | | | |
| Exposure, 2006–15 | +{{v:w_exearly_b}} | {{v:w_exearly_lo}} to +{{v:w_exearly_hi}} | {{v:w_exearly_p}} |
| Existing, 2006–15 | {{v:w_early_b}} | {{v:w_early_lo}} to +{{v:w_early_hi}} | {{v:w_early_p}} |
| Existing, 2006–15 + GDP | {{v:w_earlygdp_b}} | {{v:w_earlygdp_lo}} to +{{v:w_earlygdp_hi}} | {{v:w_earlygdp_p}} |
| Six variable alone | +{{v:w_six_b}} | {{v:w_six_lo}} to +{{v:w_six_hi}} | {{v:w_six_p}} |
| Five fixed alone | +{{v:w_five_b}} | {{v:w_five_lo}} to +{{v:w_five_hi}} | {{v:w_five_p}} |

Points of yearly house-price growth per point of exposure (rows beginning “Exposure”) or of rise in the existing-loan rate; 18 countries, 2016–25, unless stated; “11 grouped” is the six variable-rate and five fixed-rate countries. The 2006–15 rows are left out of the chart because its scales come from 2022–23; the six and the five alone compare countries only within one group. Bootstrap: Webb weights, every combination for six countries or fewer, otherwise 99,999 draws. Source: as for the chart above.

No exposure or existing-loan version finds a significant drag (the new-loan rate is another matter, above). The versions in the chart built on existing-loan rates leave open slowdowns of {{v:wb_drag_min_old}} to {{v:wb_drag_max_2016}} points over that measure’s largest yearly gap between the groups ({{v:gap4}} points, {{v:gap4_q}}); on 2006–15 they leave open up to {{v:w_earlygdp_drag}}. The six variable-rate countries on their own say almost nothing: with quarter allowances they compare the six only with one another, and after the allowances their yearly rate changes vary by {{v:six_resid_sd}} points (against {{v:six_raw_sd}} before), so their range, {{v:w_six_lo}} to +{{v:w_six_hi}}, is wide. Their estimate also swings with the horizon, from {{v:six_h0_b}} for prices over the same year to +{{v:six_h3_b}} for three years ahead, none of it significant.

Some results lean the wrong way for a causal reading. With quarters to 2023 Q4 only, exposure gives +{{v:w_exrise_b}} (p {{v:w_exrise_p}}): prices grew significantly faster after rises where loans float, which no effect of the loans explains, and points to something left out, perhaps growth that GDP misses. A placebo is clean: exposure dated two years later, on quarters whose price windows end before the first rise, gives +{{v:ex_fwd_pre_b}} (p {{v:ex_fwd_pre_p}}). From 2024 Q4 the six’s own estimate fell, from +{{v:drift_six_20244}} with prices to the year after 2024 Q4 to +{{v:w_six_b}} to 2025 Q2, as their rates fell and prices rose: the direction the cash-flow channel predicts in an easing, but within the noise.

## The argument

The data show that mortgage type decided how fast the ECB’s rises reached existing borrowers. They show no sign that it decided how far house prices fell: the variable-rate group did better on average, and with exposure fixed in advance prices grew faster after rises, not slower, though not significantly. What they cannot do is exclude a slowdown of a few points a year, up to {{v:grid_max}} across the versions tried, as large as the new-loan rate’s link with prices would imply, because something appears to push the estimates up.

> Hypothesis. The type of mortgage decides who pays for a rise in rates and when: existing borrowers at once where loans float, new buyers and refinancers over years where they are fixed. House prices respond mainly to what new buyers pay, which rises everywhere. A {{v:hi_rise}}-point rise adds about €{{v:extra_year_100k}} a year in interest on a €100,000 balance, a real squeeze for a borrower. The BIS ratio rose by at most {{v:dsr_rise_FI}} points of income where it is measured, but it averages over all households, with and without a mortgage, and counts repayments as well as interest, so it understates the squeeze on those who borrow. The new-buyer half of this hypothesis rests on the quiet years; in 2022–23 it is untested.

The rival is that variable rates do weigh on house prices and faster growth in the variable-rate countries hid it. GDP growth does not do it: it moves the exposure estimate from +{{v:w_ex_b}} to +{{v:w_exgdp_b}}. Growth that GDP misses, such as credit or migration, could, and the significantly positive estimate on the 2022–23 rises alone suggests something of the kind is at work. That is why the claim stops at “no sign”.

**The test.** The ECB raised its deposit rate again in June and September 2026, from {{v:dfr_low25}}% to {{v:dfr_now}}%, and has announced a further rise, to {{v:dfr_announced}}% from {{v:dfr_announced_date}}; existing-loan rates again rose faster where loans float. House prices to 2028 Q2 (published about October 2028) add the quarters 2025 Q3 to 2027 Q2: about half measure the end of the 2024–25 cuts (the variable-rate group’s yearly change in existing-loan rates stays below zero until 2026 Q3), the rest the 2026 rises.

The claim fails if, on those eight quarters alone, exposure fixed in advance gives an estimate below {{v:ex_test_line}} per point: a slowdown of about {{v:bench21}} points a year at the 2022–23 gap, the size the new-loan rate implied over that episode. Adding eight quarters to the whole sample would barely move it, which is why the test uses the new quarters alone. Eight quarters are noisy: the last eight now on file (2023 Q3 to 2025 Q2) give +{{v:ex_last8_b}} (range {{v:ex_last8_lo}} to +{{v:ex_last8_hi}}), so a fail could be chance, and a pass would show only that the 2026 rises brought no slowdown of that size.

## Objections and replies

**Variable shares in new lending misstate what households owed in 2022.** Spain and Portugal moved towards fixed rates after 2015 ({{v:expo1521_ES}}% and {{v:expo1521_PT}}% variable in 2015–21, against {{v:expo_ES}}% and {{v:expo_PT}}% over the whole period). Reply: the rise in rates on existing loans tracks the measure closely ({{v:corr_expo_stock}}), and the panel uses the rates themselves.

**GDP is a crude control for a housing boom.** Fair: it catches income growth, not credit or migration, and the bound is conditional on what it misses. Lending growth, the one credit measure on file, leaves the existing-loan estimate where it was (+{{v:w_lend_b}} against +{{v:w_main_b}}).

**Relief schemes, lending limits or cash buyers held prices up in the variable-rate countries.** None is measured here. Each would help explain why prices did not respond to the cash-flow channel; none would show that they did.

## Limits

- Eighteen countries and essentially one episode; six in the group that matters most. Mortgage type is not assigned at random: it reflects how banks fund themselves, past inflation and who owns the banks.
- Variable loans follow market rates such as Euribor, which moved before the deposit rate; the deposit rate is only a common yardstick.
- House price indices differ in method between countries and swing widely in small markets.
- Mortgage type comes from new lending, not the stock of loans, and counts loans whose rate resets after more than a year as fixed.
- Household figures leave out Finnish housing corporations’ loans ([Bank of Finland](https://www.suomenpankki.fi/en/statistics/statistical-news/mfi-balance-sheet/2024/growth-of-housing-corporations-loan-stock-has-slowed-down/)) and mortgages held outside banks.
- Arrears, forced sales, transactions, deposit rates and valuations are not measured.

## Sources

- European Central Bank, Data Portal: MFI interest rate statistics (MIR: M.*cc*.B.A22.A.R.A.2250.EUR.O and M.*cc*.B.A2C.A.R.A.2250.EUR.N); risk assessment indicators (RAI: M.*cc*.SVLHPHH.EUR.MIR.Z); balance sheet items (BSI: M.*cc*.N.A.A22.A.1.U2.2250.Z01.E and M.*cc*.N.A.A22.A.I.U2.2250.Z01.A); key interest rates (FM: D.U2.EUR.4F.KR.DFR.LEV) and the [key ECB interest rates page](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/).
- Eurostat: house price index (prc_hpi_q), harmonised index of consumer prices (prc_hicp_minr), household final consumption expenditure (namq_10_fcs), GDP at chain-linked volumes (namq_10_gdp, B1GQ). [ec.europa.eu/eurostat](https://ec.europa.eu/eurostat/data/database).
- Bank for International Settlements: debt service ratios (WS_DSR, households and NPISHs). [stats.bis.org](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.FI.H?format=csv).
- Bank of Finland, [“Growth of housing corporations’ loan stock has slowed down”](https://www.suomenpankki.fi/en/statistics/statistical-news/mfi-balance-sheet/2024/growth-of-housing-corporations-loan-stock-has-slowed-down/) (2024).
- Every file, with its address and the date it was read, is listed in [SOURCES.md](../../data/variable-rate-mortgages/SOURCES.md).

## Revision history

- 20 December 2026: first revision. The panel now leads with exposure fixed in advance (variable share times the change in the deposit rate), with wild cluster bootstrap ranges for every version; GDP-growth and lending-growth controls (Eurostat GDP, new file); other windows, horizons and countries; a chart and table of the versions; a new test on the 2026 rises; “household budgets” narrowed to interest bills. The house-price claim is narrowed to “no sign” of a slowdown, with up to {{v:grid_max}} points a year not excluded, where the first version said a drag above {{v:panel_old_only_drag}} was ruled out.
- 19 December 2026: the ECB’s newly announced rise (deposit rate {{v:dfr_announced}}% from {{v:dfr_announced_date}}, from the ECB’s key-rates page) added to the sentence on the 2026 rises; no figure changed. An AI recomputation of about 60 figures found no figure that disagrees with the data.
- 18 December 2026: first published: of eight versions checked by AI reviewers, the best-scoring one in which no figure disagreed with the data; its test was re-dated and some wording corrected before publication. No figure changed.

---
title: Do countries with variable-rate mortgages feel rate rises faster?
topic: Monetary policy
standfirst: In interest bills, yes: where mortgages float, the ECB’s 2022–23 rises reached borrowers within months; where they are fixed, the rise is still arriving. In house prices, no clear sign of it, though a slowdown of several points a year cannot be excluded.
summary: From December 2021 to December 2023 the rate on existing mortgages rose {{v:hi_rise}} points in six variable-rate euro countries and {{v:lo_rise}} in five fixed-rate ones, yet real house prices fell {{v:hp_lo_abs}}% on average in the fixed-rate group and rose {{v:hp_hi}}% in the variable-rate one.
description: ECB data for 18 euro countries show the 2022–23 rate rises reached existing borrowers within months where mortgages are variable and only slowly where they are fixed; no version of a cross-country panel finds a significant slowdown in house prices where loans float, though it cannot exclude one of several points a year.
claim: The type of mortgage set how fast the ECB’s rises reached existing borrowers’ interest bills; house prices show no clear sign that it set how far they fell, though a slowdown of several points a year cannot be excluded.
evidence: Existing-loan rates rose **{{v:hi_rise}} points** where most mortgages float and **{{v:lo_rise}}** where most are fixed (December 2021 to December 2023), about {{v:pass_eur}}% of the rise in 12-month Euribor. Real house prices, 2022 Q2 to 2024 Q4: **+{{v:hp_hi}}%** against **{{v:hp_lo}}%** (Finland −{{v:hp_abs_FI}}%). Comparing 18 countries by how exposed they were to the ECB’s rises, none of {{v:ex_n}} versions finds prices growing significantly more slowly where more loans float, and {{v:ex_pos_n}} point the other way.
objection: Countries with more variable loans were growing faster for reasons GDP does not capture, which could hide a slowdown: up to 2023 Q4 their house prices grew significantly faster after the rises, which no effect of the loans can explain.
reply: Agreed, so the claim stops at “no clear sign” and gives no tight bound. Depending on timing and window, the slowdown the data cannot rule out runs from {{v:w_exgdp_drag}} to {{v:all_max}} points a year; dating exposure a year earlier, the central estimate is itself a slowdown of {{v:exlag21_central}}.
disproof: When house prices to mid-2028 are out (about October 2028): the comparison on the quarters from 2021 Q3 finds prices growing significantly more slowly where loans float (95% range wholly below zero), or on the eight new quarters alone it finds them growing **{{v:bench21}} points a year or more** slower (an estimate below {{v:ex_test_line}}).
disproof_short: With house prices to mid-2028, a significant slowdown where loans float from 2021 Q3, or one of {{v:bench21}} points a year or more on the new quarters alone.
questions: How fast did the ECB’s rate rises reach mortgage payments? | Did house prices fall more in variable-rate countries?
status: published
published: 2026-12-18
revised: 2026-12-20
revised_note: exposure fixed in advance, bootstrap ranges, growth controls; the house-price claim narrowed
run: 61
---

## The short answer

In interest bills, yes. The European Central Bank raised its deposit rate from {{v:dfr_before}}% to {{v:dfr_top}}% between July 2022 and September 2023, the same for every country using the euro. In the six countries where most mortgages carry variable rates ({{v:hi_names}}), the average rate on existing mortgages rose {{v:hi_rise}} points from December 2021 to December 2023, and half of that had arrived by {{v:hi_half_month}}. In the five where most are fixed ({{v:lo_names}}) it rose {{v:lo_rise}} points. Variable loans reset on market rates such as Euribor. 12-month Euribor rose {{v:eur12_rise}} points over the same two years ({{v:eur12_r0}}% to {{v:eur12_r1}}%): the variable-rate group’s borrowers saw about {{v:pass_eur}}% of that rise, or {{v:pass_dfr}}% of the deposit rate’s. Malta’s rate on outstanding mortgages barely moved despite its high variable share, for reasons these data do not show.

In house prices, no clear sign of it. Adjusted for consumer prices, they fell {{v:hp_lo_abs}}% on average in the fixed-rate group between the second quarter of 2022 and the end of 2024 and rose {{v:hp_hi}}% in the variable-rate group, though Finland, the most variable of all, fell {{v:hp_abs_FI}}%; that comparison is confounded by growth. A panel of countries and quarters, measuring each country’s exposure in advance as its share of variable loans times the change in the ECB’s rate, finds no version in which prices grew significantly more slowly where loans float; most point the other way. It cannot give a tight bound: depending on timing and window, the slowdown it cannot rule out runs from {{v:w_exgdp_drag}} to {{v:all_max}} points a year, and something, perhaps growth that GDP misses, seems to push the estimates up.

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

**The rate on existing loans is a weak measure of exposure.** In fixed-rate countries it rises as new loans at higher rates replace old ones, so it moves with turnover in the housing market. The five fixed-rate countries alone give an implausibly large +{{v:w_five_b}} per point (p {{v:w_five_p}}), and the six variable-rate countries alone, compared only with one another, give a range too wide to use ({{v:w_six_lo}} to +{{v:w_six_hi}}).

**Exposure fixed in advance.** The cleaner measure is each country’s variable share (2003–21) times the yearly change in the ECB’s deposit rate (quarterly averages of month-end rates): it is fixed before 2022 and cannot respond to the housing market. The main version uses the window of the first version of this page, 2016–25, with prices over the next year. It gives +{{v:w_ex_b}} (range {{v:w_ex_lo}} to +{{v:w_ex_hi}}, p {{v:w_ex_p}}). The largest yearly gap in this measure between the groups was {{v:exgap}}: {{v:shgap}} points of variable share (the groups average {{v:sh_hi}}% and {{v:sh_lo}}%) times the deposit rate’s {{v:ddfr}}-point rise in the year to {{v:ddfr_q}}. At that gap its range reaches a slowdown of only {{v:w_ex_drag}} points of yearly house-price growth, but that holds only if nothing left out pushes the estimate up, and the evidence below says something does.

Controls move it somewhat: with GDP growth +{{v:w_exgdp_b}}, with past-year house-price growth (momentum) +{{v:w_exmom_b}}, with a separate trend for each country +{{v:w_extr_b}}. Measured on 12-month Euribor instead of the deposit rate it gives +{{v:w_exeur_b}}. Weighting the share by each country’s mortgage debt relative to GDP in 2021 (from {{v:lev_LT}}% in Lithuania to {{v:lev_FI}}% in Finland) gives {{v:w_exlev_b}}, with a range too wide to use ({{v:w_exlev_lo}} to +{{v:w_exlev_hi}}).

Windows and timing move it more. From 2021 Q3 alone the range leaves open {{v:w_ex21_drag}} points; with prices over the same year as the rate change, {{v:w_exh0_drag}}, and {{v:w_ex21h0_drag}} from 2021 Q3. Dating exposure a year earlier (the deposit rate’s change from two years to one year before), the estimate falls to +{{v:w_exlag_b}}, and from 2021 Q3 to {{v:w_exlag21_b}} (range {{v:w_exlag21_lo}} to +{{v:w_exlag21_hi}}; {{v:w_exlag21g_b}} with GDP): a central slowdown of {{v:exlag21_central}} points at the gap, not significant, leaving open up to {{v:all_max}}. Housing studies often find rate effects with that kind of lag, so this family deserves weight.

On 2006–15 alone (16 countries) exposure gives +{{v:w_exearly_b}} (range {{v:w_exearly_lo}} to +{{v:w_exearly_hi}}). A grid of {{v:grid_n}} versions for 2008–25 (four start dates, prices over the same or the next year, with or without GDP growth) is on the data page: every estimate in it is positive, and the slowdown left open runs from {{v:grid_min}} to {{v:grid_max}} points, median {{v:grid_median}}. These versions overlap heavily: almost all the variation in exposure comes from 2022–25, so they are one episode looked at in different ways, not independent confirmations.

For scale: the new-loan rate’s link with prices, {{v:w_new_only_b}} per point (range {{v:w_new_only_lo}} to {{v:w_new_only_hi}}), applied to the {{v:gap4}}-point yearly gap between the groups’ existing-loan rates, would mean a slowdown of {{v:bench}} points a year ({{v:bench_lo}} to {{v:bench_hi}}); measured from 2021 Q3 the link is {{v:w_new21_b}} (range {{v:w_new21_lo}} to +{{v:w_new21_hi}}, not significant) and the slowdown {{v:bench21}}. The main version and the three with controls rule out both; versions from 2021 Q3 and those dated a year earlier leave both open.

Each bar in the next chart is the biggest slowdown that version cannot rule out.

{{chart:bounds}}

**Every version: estimate, 95% range and p-value**

| Version | Estimate | 95% range | p |
|---|---:|---:|---:|
| Main | +{{v:w_ex_b}} | {{v:w_ex_lo}} to +{{v:w_ex_hi}} | {{v:w_ex_p}} |
| + GDP | +{{v:w_exgdp_b}} | {{v:w_exgdp_lo}} to +{{v:w_exgdp_hi}} | {{v:w_exgdp_p}} |
| + momentum | +{{v:w_exmom_b}} | {{v:w_exmom_lo}} to +{{v:w_exmom_hi}} | {{v:w_exmom_p}} |
| + trends | +{{v:w_extr_b}} | {{v:w_extr_lo}} to +{{v:w_extr_hi}} | {{v:w_extr_p}} |
| 11 grouped | +{{v:w_ex11_b}} | {{v:w_ex11_lo}} to +{{v:w_ex11_hi}} | {{v:w_ex11_p}} |
| Euribor | +{{v:w_exeur_b}} | {{v:w_exeur_lo}} to +{{v:w_exeur_hi}} | {{v:w_exeur_p}} |
| Debt-weighted | {{v:w_exlev_b}} | {{v:w_exlev_lo}} to +{{v:w_exlev_hi}} | {{v:w_exlev_p}} |
| From 2011 | +{{v:w_ex11s_b}} | {{v:w_ex11s_lo}} to +{{v:w_ex11s_hi}} | {{v:w_ex11s_p}} |
| From 2021 | +{{v:w_ex21_b}} | {{v:w_ex21_lo}} to +{{v:w_ex21_hi}} | {{v:w_ex21_p}} |
| Euribor 2021 | +{{v:w_exeur21_b}} | {{v:w_exeur21_lo}} to +{{v:w_exeur21_hi}} | {{v:w_exeur21_p}} |
| Debt-wtd 2021 | {{v:w_exlev21_b}} | {{v:w_exlev21_lo}} to +{{v:w_exlev21_hi}} | {{v:w_exlev21_p}} |
| Same year | +{{v:w_exh0_b}} | {{v:w_exh0_lo}} to +{{v:w_exh0_hi}} | {{v:w_exh0_p}} |
| 2021 same yr | +{{v:w_ex21h0_b}} | {{v:w_ex21h0_lo}} to +{{v:w_ex21h0_hi}} | {{v:w_ex21h0_p}} |
| Earlier | +{{v:w_exlag_b}} | {{v:w_exlag_lo}} to +{{v:w_exlag_hi}} | {{v:w_exlag_p}} |
| Earlier 2021 | {{v:w_exlag21_b}} | {{v:w_exlag21_lo}} to +{{v:w_exlag21_hi}} | {{v:w_exlag21_p}} |
| Earlier 2021 + GDP | {{v:w_exlag21g_b}} | {{v:w_exlag21g_lo}} to +{{v:w_exlag21g_hi}} | {{v:w_exlag21g_p}} |
| Existing | +{{v:w_main_b}} | {{v:w_main_lo}} to +{{v:w_main_hi}} | {{v:w_main_p}} |
| Existing 11 | +{{v:w_eleven_b}} | {{v:w_eleven_lo}} to +{{v:w_eleven_hi}} | {{v:w_eleven_p}} |
| Existing 2021 | +{{v:w_from2021_b}} | {{v:w_from2021_lo}} to +{{v:w_from2021_hi}} | {{v:w_from2021_p}} |
| New-loan 2016–25 | {{v:w_new_only_b}} | {{v:w_new_only_lo}} to {{v:w_new_only_hi}} | {{v:w_new_only_ptxt}} |
| New-loan 2021 | {{v:w_new21_b}} | {{v:w_new21_lo}} to +{{v:w_new21_hi}} | {{v:w_new21_p}} |
| *Not in the chart:* | | | |
| To 2023 Q4 | +{{v:w_exrise_b}} | {{v:w_exrise_t_lo}} to +{{v:w_exrise_t_hi}} | {{v:w_exrise_p}} |
| Exposure, 2006–15 | +{{v:w_exearly_b}} | {{v:w_exearly_lo}} to +{{v:w_exearly_hi}} | {{v:w_exearly_p}} |
| Existing, 2006–15 + GDP | {{v:w_earlygdp_b}} | {{v:w_earlygdp_lo}} to +{{v:w_earlygdp_hi}} | {{v:w_earlygdp_p}} |
| Six variable alone | +{{v:w_six_b}} | {{v:w_six_lo}} to +{{v:w_six_hi}} | {{v:w_six_p}} |
| Five fixed alone | +{{v:w_five_b}} | {{v:w_five_lo}} to +{{v:w_five_hi}} | {{v:w_five_p}} |

Rows in the order of the chart, with its short labels. Points of yearly house-price growth per point of exposure, or (rows beginning “Existing” or “New-loan”, and the six and the five alone) per point of rise in that mortgage rate; 18 countries, 2016–25, unless stated (“11” is the six variable-rate and five fixed-rate countries; 2006–15 has 16). The chart’s last two bars are central estimates (estimate × gap), not range ends. The 2006–15 rows are left out of the chart because its gaps come from 2022–23, outside their period; on that scale they would leave open {{v:w_exearly_drag}} and {{v:w_earlygdp_drag}} points. The six and the five alone compare countries only within one group. Bootstrap: Webb weights, every combination for six countries or fewer, otherwise 99,999 draws; the ends move by a few hundredths between draws. Every result quoted on this page is in table_versions.csv on the data page.

No exposure or existing-loan version finds a significant slowdown; the new-loan rate is the only significant negative link (above). Some results lean the wrong way for a causal reading. Up to 2023 Q4 only, exposure gives +{{v:w_exrise_b}} (p {{v:w_exrise_p}}): prices grew significantly faster after rises where loans float, which no effect of the loans explains and which points to something left out, perhaps growth that GDP misses. A placebo, exposure dated two years later, is clean on quarters whose price windows end before the first rise (+{{v:ex_fwd_pre_b}}, p {{v:ex_fwd_pre_p}}); on all quarters it gives {{v:ex_fwd_b}} (p {{v:ex_fwd_p}}), but those windows overlap the real rises and cuts.

## The argument

The data show that mortgage type decided how fast the ECB’s rises reached existing borrowers. They show no clear sign that it decided how far house prices fell: the variable-rate group did better on average, and comparing countries by exposure fixed in advance, no version finds prices growing significantly more slowly where loans float, and most point the other way. What they cannot do is give a tight bound. The slowdown left open runs from {{v:w_exgdp_drag}} to {{v:all_max}} points a year depending on timing and window, the versions with exposure dated a year earlier lean towards a slowdown, and something appears to push the estimates up.

> Hypothesis. The type of mortgage decides who pays for a rise in rates and when: existing borrowers at once where loans float, new buyers and refinancers over years where they are fixed. House prices respond mainly to what new buyers pay, which rises everywhere. A {{v:hi_rise}}-point rise adds about €{{v:extra_year_100k}} a year in interest on a €100,000 balance; on a 25-year repayment loan of that size, going from {{v:pay_r0}}% to {{v:pay_r1}}% raises the yearly payment (paid monthly) by about €{{v:pay_rise}}, a real squeeze for a borrower. The BIS ratio rose by at most {{v:dsr_rise_FI}} points of income where it is measured, but it averages over all households, with and without a mortgage, and counts repayments as well as interest, so it understates the squeeze on those who borrow. The new-buyer half of this hypothesis rests on the quiet years, and one fact cuts against it: new-loan rates rose more in the variable-rate group ({{v:new_rise_hi_mean}} against {{v:new_rise_lo_mean}}), whose prices did better.

The rival is that variable rates do weigh on house prices and faster growth in the variable-rate countries hid it. GDP growth does not do it: it moves the exposure estimate from +{{v:w_ex_b}} to +{{v:w_exgdp_b}}. Growth that GDP misses, such as credit or migration, could, and the significantly positive estimate up to 2023 Q4 suggests something of the kind is at work. That is why the claim stops at “no clear sign”.

**The test.** The ECB raised its deposit rate again in June and September 2026, from {{v:dfr_low25}}% to {{v:dfr_now}}%, and has announced a further rise, to {{v:dfr_announced}}% from {{v:dfr_announced_date}}; existing-loan rates again rose faster where loans float. House prices to 2028 Q2 (published about October 2028) add the quarters 2025 Q3 to 2027 Q2.

The claim fails if either of two things happens. First, the comparison by exposure fixed in advance, on the quarters from 2021 Q3 to 2027 Q2, finds prices growing significantly more slowly where loans float: its 95% range lies wholly below zero (today +{{v:w_ex21_b}}, range {{v:w_ex21_lo}} to +{{v:w_ex21_hi}}). Second, on the eight new quarters alone, it gives an estimate below {{v:ex_test_line}}: house-price growth {{v:bench21}} points a year or more slower at the 2022–23 gap, the slowdown the new-loan rate implied over that episode.

Both are weak, and the page says so. The first adds eight quarters of small rate changes to a window dominated by 2022–23. In the second, the deposit rate is below its level a year earlier in four of the eight quarters, and those quarters carry {{v:test_cut_share}}% of the window’s variation in rate changes, so it mostly measures the end of the cuts and assumes cuts and rises act alike.

The window’s yearly changes vary about half as much as in the last eight quarters on file ({{v:test_sd_dfr}} against {{v:last_sd_dfr}} points, standard deviations, holding the announced 2.75% to mid-2027). Those last eight quarters give a bootstrap range of {{v:ex_last8_lo}} to +{{v:ex_last8_hi}}, a standard error of about {{v:last8_se_b}} (the range’s width over 3.92); scaled by the ratio of the two spreads, the second test’s standard error is about {{v:test_se_b}}. With no effect at all it fails by chance about {{v:test_false_fail_b}}% of the time, and with an effect of exactly the benchmark’s size about half the time.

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
- Arrears, forced sales, housing transactions, new-lending volumes, the 2022–23 shift of new lending towards fixed rates in Portugal and Spain, deposit rates and valuations are not measured.

## Sources

- European Central Bank, Data Portal: MFI interest rate statistics (MIR: M.*cc*.B.A22.A.R.A.2250.EUR.O and M.*cc*.B.A2C.A.R.A.2250.EUR.N); risk assessment indicators (RAI: M.*cc*.SVLHPHH.EUR.MIR.Z); balance sheet items (BSI: M.*cc*.N.A.A22.A.1.U2.2250.Z01.E and M.*cc*.N.A.A22.A.I.U2.2250.Z01.A); key interest rates (FM: D.U2.EUR.4F.KR.DFR.LEV) and the [key ECB interest rates page](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/).
- Eurostat: house price index (prc_hpi_q), harmonised index of consumer prices (prc_hicp_minr), household final consumption expenditure (namq_10_fcs), GDP at chain-linked volumes (namq_10_gdp, B1GQ). [ec.europa.eu/eurostat](https://ec.europa.eu/eurostat/data/database).
- Bank for International Settlements: debt service ratios (WS_DSR, households and NPISHs). [stats.bis.org](https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.FI.H?format=csv).
- Bank of Finland, [“Growth of housing corporations’ loan stock has slowed down”](https://www.suomenpankki.fi/en/statistics/statistical-news/mfi-balance-sheet/2024/growth-of-housing-corporations-loan-stock-has-slowed-down/) (2024).
- Every file, with its address and the date it was read, is listed in [SOURCES.md](../../data/variable-rate-mortgages/SOURCES.md).

## Revision history

- 20 December 2026: first revision. The panel now leads with exposure fixed in advance (variable share times the change in the deposit rate), with wild cluster bootstrap ranges for every version; GDP, momentum, lending and trend controls (Eurostat GDP, new file); Euribor (new file) for pass-through and exposure; exposure weighted by mortgage debt; other windows, horizons and timings, including exposure dated a year earlier; a chart and table of the versions; a new two-part test; “household budgets” narrowed to interest bills; the payment on a repayment loan. The house-price claim is narrowed to “no clear sign”, with a slowdown of several points a year not excluded, where the first version said a drag above {{v:panel_old_only_drag}} points was ruled out.
- 19 December 2026: the ECB’s newly announced rise (deposit rate {{v:dfr_announced}}% from {{v:dfr_announced_date}}, from the ECB’s key-rates page) added to the sentence on the 2026 rises; no figure changed. An AI recomputation of about 60 figures found no figure that disagrees with the data.
- 18 December 2026: first published: of eight versions checked by AI reviewers, the best-scoring one in which no figure disagreed with the data; its test was re-dated and some wording corrected before publication. No figure changed.

---
title: Do countries with variable-rate mortgages feel rate rises faster?
topic: Monetary policy
standfirst: In interest bills, yes: where mortgages float, the ECB’s 2022–23 rises reached borrowers within months; where they are fixed, the rise is still arriving. In house prices, no sign of it, though these data cannot rule out a sizeable drag.
summary: From December 2021 to December 2023 the rate on existing mortgages rose {{v:hi_rise}} points in six variable-rate euro countries and {{v:lo_rise}} in five fixed-rate ones, yet real house prices fell {{v:hp_lo_abs}}% on average in the fixed-rate group and rose {{v:hp_hi}}% in the variable-rate one.
description: ECB data for 18 euro countries show the 2022–23 rate rises reached existing borrowers within months where mortgages are variable and only slowly where they are fixed; house prices fell no further where loans float, but with few countries the data cannot rule out a sizeable drag.
claim: The type of mortgage set how fast the ECB’s rises reached existing borrowers’ interest bills; it did not make house prices fall further where loans float, though these data cannot say whether it slowed them.
evidence: Existing-loan rates, December 2021 to December 2023: **+{{v:hi_rise}} points** (six variable-rate countries) against **+{{v:lo_rise}}** (five fixed-rate), about {{v:pass_dfr}}% of the deposit rate’s rise against under a tenth. Real house prices, 2022 Q2 to 2024 Q4: **+{{v:hp_hi}}%** against **{{v:hp_lo}}%**. In a country-quarter panel no version finds a significant drag.
objection: The panel cannot see a drag. Its tight versions lean on the fixed-rate countries, which alone give **+{{v:w_five_b}}** per point (bootstrap p {{v:w_five_p}}); the six variable-rate countries alone give **+{{v:w_six_b}}**, with a 95% range of {{v:w_six_lo}} to +{{v:w_six_hi}}.
reply: Agreed: the panel cannot rule out a drag of up to {{v:w_six_drag}} points of yearly house-price growth in the variable-rate countries. The claim rests on what it can show: no sign of one, and prices that did better where loans float.
disproof: With house prices to 2028 Q2 (about October 2028), which add the ECB’s 2026 rises, the six variable-rate countries’ estimate is significantly negative (bootstrap p below 0.05), or the 18-country estimate falls **below {{v:test_line}} points** per point (now +{{v:t_old_only}}).
disproof_short: With house prices to 2028 Q2, a significantly negative estimate for existing-mortgage rates in the six variable-rate countries, or below {{v:test_line}} points per point across all 18.
questions: How fast did the ECB’s rate rises reach mortgage payments? | Did house prices fall more in variable-rate countries?
status: published
published: 2026-12-18
revised: 2026-12-20
revised_note: growth control, bootstrap ranges and a test on the variable-rate countries
run: 61
---

## The short answer

In interest bills, yes. The European Central Bank raised its deposit rate from {{v:dfr_before}}% to {{v:dfr_top}}% between July 2022 and September 2023, the same for every country using the euro. In the six countries where most mortgages carry variable rates ({{v:hi_names}}), the average rate on existing mortgages rose {{v:hi_rise}} points from December 2021 to December 2023, and half of that had arrived by {{v:hi_half_month}}. In the five where most are fixed ({{v:lo_names}}) it rose {{v:lo_rise}} points. The deposit rate rose {{v:dfr_rise}} points, so the variable-rate group’s borrowers saw about {{v:pass_dfr}}% of it within two years.

In house prices, no sign of it, but no proof of its absence either. Adjusted for consumer prices, prices fell {{v:hp_lo_abs}}% on average in the fixed-rate group between the second quarter of 2022 and the end of 2024 and rose {{v:hp_hi}}% in the variable-rate group. A panel of countries and quarters finds no slower price growth after rises in what existing borrowers pay, with or without an allowance for GDP growth. But with eighteen countries, and six in the group that matters, it can rule out only a large drag: in the six variable-rate countries on their own, anything up to {{v:w_six_drag}} points of yearly house-price growth.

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

The fixed-rate countries’ real house prices fell further and recovered later.

{{chart:prices}}

By 2023 Q4 the fixed-rate group’s real house prices stood at {{v:ghp_lo_2023-Q4}} (2022 Q2 = 100) and the variable-rate group’s at {{v:ghp_hi_2023-Q4}}. Across the 18 the correlation between mortgage type and the change in real house prices is {{v:hp_corr}}; the change correlates {{v:hp_corr_new}} with the rise in new-loan rates and +{{v:hp_corr_stock}} with the rise in existing-loan rates. Like quarters give the same picture ({{v:ss_q2q2_hi}}% against {{v:ss_q2q2_lo}}% from 2022 Q2 to 2024 Q2), and so does leaving out the Baltic states (the other three variable-rate countries rose {{v:hp_hi_xbaltic}}%). Consumer prices rose by similar amounts in the two groups ({{v:infl_hi}}% and {{v:infl_lo}}%); in nominal terms house prices rose {{v:hp_nom_hi}}% and {{v:hp_nom_lo}}%.

But the comparison cannot separate mortgage type from growth. Among the {{v:mature_n}} economies whose household spending grew more slowly than the euro area’s ({{v:ea_pre}}% a year) in 2015–19 ({{v:mature_names}}), more variable lending went with weaker prices (correlation {{v:mature_corr}}). Allowing for 2015–19 spending growth across all 18, the {{v:expo_range}}-point range of variable shares goes with prices {{v:hp_slope85_ctrl}} points higher, with a 95% range of {{v:hp_slope85_ctrl_lo}} to {{v:hp_slope85_ctrl_hi}}.

### A country-quarter panel, and how much it can rule out

A panel uses every country and quarter. For each from {{v:panel_q0}} to {{v:panel_q1}}, it relates real house-price growth over the following year to the change over the previous year in the rate on new mortgages and in the rate on existing ones, with an allowance for every country (its average growth) and every quarter (shocks common to all, such as the ECB’s own moves). Quarters count when all three months of both rates are published: {{v:panel_n}} observations ({{v:panel_short}}; {{v:panel_full_q}} quarters for the rest). Standard errors allow for correlation within each country.

| Points of real house-price growth over the next year, per 1-point rise in | Alone | Together |
|---|---:|---:|
| Rate on new mortgages | {{v:t_new_only}} (s.e. {{v:t_new_only_se}}) | {{v:t_new}} (s.e. {{v:t_new_se}}) |
| Rate on existing mortgages | +{{v:t_old_only}} (s.e. {{v:t_old_only_se}}) | +{{v:t_old}} (s.e. {{v:t_old_se}}) |

House prices did not grow more slowly after rises in what existing borrowers pay. Because the quarter allowance removes what all countries share, the estimate comes from differences between countries in the same quarter, so the relevant scale is the {{v:gap_grp}}-point gap between the groups’ rises. If the effect lasts a year and nothing biases the estimate, its 95% range (+{{v:t_old_only}} less {{v:t17}} times {{v:t_old_only_se}}, with 17 degrees of freedom for 18 countries) rules out a drag of more than {{v:ps_main_drag}} points over that gap.

**A growth control.** The standard objection is that the variable-rate countries grew faster, hiding a drag. Adding each country’s real GDP growth over the year before each quarter, which is known before prices move, leaves the estimate at +{{v:r_g_main}} (s.e. {{v:r_g_main_se}}); adding growth over the same year as prices too gives +{{v:r_g_both}} ({{v:r_g_both_se}}). In 2016–25, growth measured this way does not explain the result. In 2006–15 it does move the estimate, from {{v:pe_old}} to {{v:r_g_early}}.

**Few countries.** Standard errors clustered by country are too narrow when there are few countries, so every version below is also run as a wild cluster bootstrap, which redraws each country’s residuals as a block. On that basis the main estimate has a 95% range of {{v:w_main_lo}} to +{{v:w_main_hi}} (p = {{v:w_main_p}}), so a drag of more than {{v:w_main_drag}} points over the {{v:gap_grp}}-point gap is ruled out, if the estimate is unbiased.

**Is it unbiased?** The five fixed-rate countries on their own should show little, because their existing-loan rates barely move. They give +{{v:w_five_b}} per point (bootstrap range {{v:w_five_lo}} to +{{v:w_five_hi}}, p = {{v:w_five_p}}): not significant, but large, and it appears only as the 2024–25 quarters are added (+{{v:drift_five_20234}} with prices to the year after 2023 Q4, +{{v:drift_five_20243}} to 2024 Q3, +{{v:drift_five_20252}} to 2025 Q2). With so little movement in the regressor, a small confounder in the timing of each country’s price recovery is magnified per point. Our hypothesis is that this, not an effect of the loans, lifts the pooled estimate; it cannot be tested with these data.

{{chart:bounds}}

| Version | Estimate | Bootstrap 95% range | p | Drag left open |
|---|---:|---:|---:|---:|
| Main: 2016–25, prices over the next year | +{{v:w_main_b}} | {{v:w_main_lo}} to +{{v:w_main_hi}} | {{v:w_main_p}} | {{v:w_main_drag}} |
| With GDP growth over the year before | +{{v:w_gdp_b}} | {{v:w_gdp_lo}} to +{{v:w_gdp_hi}} | {{v:w_gdp_p}} | {{v:w_gdp_drag}} |
| From 2021 Q3 only | +{{v:w_from2021_b}} | {{v:w_from2021_lo}} to +{{v:w_from2021_hi}} | {{v:w_from2021_p}} | {{v:w_from2021_drag}} |
| Starting in 2011 | +{{v:w_from2011_b}} | {{v:w_from2011_lo}} to +{{v:w_from2011_hi}} | {{v:w_from2011_p}} | {{v:w_from2011_drag}} |
| Without the Baltic states (15) | +{{v:w_nobaltic_b}} | {{v:w_nobaltic_lo}} to +{{v:w_nobaltic_hi}} | {{v:w_nobaltic_p}} | {{v:w_nobaltic_drag}} |
| 13 countries at least half variable | +{{v:w_float_b}} | {{v:w_float_lo}} to +{{v:w_float_hi}} | {{v:w_float_p}} | {{v:w_float_drag}} |
| The same 13, from 2021 Q3 | {{v:w_float21_b}} | {{v:w_float21_lo}} to +{{v:w_float21_hi}} | {{v:w_float21_p}} | {{v:w_float21_drag}} |
| The six variable-rate countries alone | +{{v:w_six_b}} | {{v:w_six_lo}} to +{{v:w_six_hi}} | {{v:w_six_p}} | {{v:w_six_drag}} |
| 2006 Q1 to 2015 Q4 (16) | {{v:w_early_b}} | {{v:w_early_lo}} to +{{v:w_early_hi}} | {{v:w_early_p}} | {{v:w_early_drag}} |
| 2006–15 with GDP growth (16) | {{v:w_earlygdp_b}} | {{v:w_earlygdp_lo}} to +{{v:w_earlygdp_hi}} | {{v:w_earlygdp_p}} | {{v:w_earlygdp_drag}} |
| *Placebo: the five fixed-rate countries alone* | +{{v:w_five_b}} | {{v:w_five_lo}} to +{{v:w_five_hi}} | {{v:w_five_p}} | |

Estimates per point of rise in existing-loan rates; 18 countries unless stated. Drag left open: −(lower end) × {{v:gap_grp}}.

No version shows a significant effect either way. In the six variable-rate countries, where existing-loan rates did move, the range runs from {{v:w_six_lo}} to +{{v:w_six_hi}}: a drag of up to {{v:w_six_drag}} points over the gap is left open. That is an extrapolation too, since the six’s own rises ran only from {{v:stock_rise_CY}} to {{v:stock_rise_EE}} points. Their estimate also depends on which country is left out ({{v:six_loo_min}} without {{v:six_loo_min_c}}, +{{v:six_loo_max}} without {{v:six_loo_max_c}}) and on the horizon: {{v:six_h0_b}} for prices over the same year, +{{v:six_h1_b}} for the next year, +{{v:six_h2_b}} for two years ahead and +{{v:six_h3_b}} for three (bootstrap p {{v:six_h0_p}}, {{v:six_h1_p}}, {{v:six_h2_p}} and {{v:six_h3_p}}). None of this points to a drag, and none of it rules one out.

The same 2024–25 quarters that lift the fixed-rate countries’ estimate lower the six’s, from +{{v:drift_six_20243}} with prices to the year after 2024 Q3 to +{{v:w_six_b}} to 2025 Q2, as their rates fell and prices rose. That is the direction the cash-flow channel predicts in an easing, but it is within the estimate’s noise and may reflect the same timing. A version that measures exposure in advance, each country’s variable share times the yearly change in the deposit rate, gives +{{v:px_b}} (s.e. {{v:px_se}}, bootstrap p {{v:px_p}}): if anything, prices grew faster after rises where loans float.

The link with new-loan rates in the first table comes mainly from the quiet years: {{v:pp_quiet_new}} (s.e. {{v:pp_quiet_new_se}}) from 2016 to mid-2021, when differences between countries in new-loan rates were mostly banks’ margins, and {{v:pp_ep_new}} ({{v:pp_ep_new_se}}) from 2021 Q3.

## The argument

The data show that mortgage type decided how fast the ECB’s rises reached existing borrowers. They show that it did not make house prices fall further where loans float: the variable-rate group did better, and no version of the panel finds slower price growth after rises in existing-loan rates. What they cannot do is say whether it slowed prices at all. The tight bounds lean on the fixed-rate countries, whose own estimate looks confounded; where rates actually moved, there are six countries, and the data leave open a drag of up to {{v:w_six_drag}} points a year.

> Hypothesis. The type of mortgage decides who pays for a rise in rates and when: existing borrowers at once where loans float, new buyers and refinancers over years where they are fixed. House prices respond mainly to what new buyers pay, which rises everywhere. A {{v:hi_rise}}-point rise adds about €{{v:extra_year_100k}} a year in interest on a €100,000 balance, a real squeeze for a borrower, but the BIS ratio, which averages over all households, rose by at most {{v:dsr_rise_FI}} points of income where it is measured: too little to move a whole market.

The rival is that variable rates do weigh on house prices and something hid it. In 2016–25, growth measured by GDP is not that something: it moves the estimate from +{{v:t_old_only}} to +{{v:r_g_main}}. The rival survives in the width of the six countries’ range and in the fall of their estimate as the easing quarters arrived. The quarters of the 2026 rises will test it.

**The test.** The ECB raised its deposit rate again in June and September 2026, from {{v:dfr_low25}}% to {{v:dfr_now}}%, and has announced a further rise, to {{v:dfr_announced}}% from {{v:dfr_announced_date}}; existing-loan rates again rose faster where loans float. House prices to 2028 Q2 (published about October 2028) add the quarters 2025 Q3 to 2027 Q2: about half measure the end of the 2024–25 cuts (the variable-rate group’s yearly change in existing-loan rates stays below zero until 2026 Q3), the rest the 2026 rises.

The claim fails if, re-estimated then, the six variable-rate countries’ estimate is negative with a bootstrap p below 0.05, or the 18-country estimate falls below {{v:test_line}} points per point ({{v:t17}} times today’s clustered standard error below zero). Either would mean the cash-flow channel is moving prices.

## Objections and replies

**Variable shares in new lending misstate what households owed in 2022.** Spain and Portugal moved towards fixed rates after 2015 ({{v:expo1521_ES}}% and {{v:expo1521_PT}}% variable in 2015–21, against {{v:expo_ES}}% and {{v:expo_PT}}% over the whole period). Reply: the rise in rates on existing loans tracks the measure closely ({{v:corr_expo_stock}}), and the panel uses the rates themselves.

**GDP is a crude control for a housing boom.** Fair: it catches income growth, not credit or migration. That is one reason the page does not lean on the tight bounds from all 18 countries, and quotes the six variable-rate countries’ much wider range.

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

- 20 December 2026: first revision. A growth control (Eurostat GDP, new file) added to the panel; the fixed-rate and variable-rate countries estimated on their own, and the drag the page says is left open is now the variable-rate countries’ ({{v:w_six_drag}} points, in place of {{v:panel_old_only_drag}}); a chart and table of ten versions of the panel; how the estimate moved as 2025 quarters were added; the 2006–15 stretch with a growth control; the six countries by horizon; the test line computed from the standard error. Wild cluster bootstrap ranges for every version; a test on the six variable-rate countries’ own estimate; “household budgets” narrowed to interest bills. The claim now says the data cannot tell whether mortgage type slowed house prices. Checked by five AI reviewers before publication.
- 19 December 2026: the ECB’s newly announced rise (deposit rate {{v:dfr_announced}}% from {{v:dfr_announced_date}}, from the ECB’s key-rates page) added to the sentence on the 2026 rises; no figure changed. An AI recomputation of about 60 figures found no figure that disagrees with the data.
- 18 December 2026: first published, under the owner’s rule for pieces that reach no publishable round in eight: this is the fifth version (average score 7.98 from five AI reviewers), the highest-scoring version whose fact-check found no figure that disagrees with the data. Before publication its test was re-dated (the quarters needed to see the 2026 rises run to house prices for 2028 Q2, not 2027 Q2) and some wording corrected as that AI review asked: Malta’s and Cyprus’s rates, the spending estimate stated per point, the weighted group’s make-up, the panel described as a comparison across countries within each quarter and its bound as conditional on growth not biasing it. No figure changed.

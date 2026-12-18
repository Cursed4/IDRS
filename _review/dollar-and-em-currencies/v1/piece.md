---
title: When the dollar strengthens, why do emerging-market currencies fall together?
topic: Currencies
standfirst: Over twenty years the dollar's own move is a third to a half of the answer, depending on how rates are sampled; a second factor, shared with the Australian dollar, is most of the rest. Since 2020 the dollar's part is larger and the second factor smaller.
summary: From 2006 to 2026 the dollar's move against the euro, yen and pound accounts for {{v:cov_removed_dollar}}% (monthly averages) to {{v:rob_eom_usd}}% (month-end rates) of what seven emerging-market currencies share; a second factor, shared with the Australian dollar, adds {{v:rob_eom_aud_added}} to {{v:audx_added}} points, and has shrunk since 2020.
description: Twenty years of monthly data on seven emerging-market currencies, checked on month-end rates and a ten-currency basket. The dollar's own strength accounts for a third to a half of their shared movement, and a factor shared with the Australian dollar for most of the rest.
claim: From 2006 to 2026 the dollar's own move accounts for a third to a half of what emerging-market currencies share, and a second factor, shared with the Australian dollar, for most of the rest. Since 2020 the dollar's part has grown and the second factor shrunk.
evidence: Against the euro, yen and pound, the dollar removes **{{v:cov_removed_dollar}}%** of seven currencies' shared movement on monthly averages and **{{v:rob_eom_usd}}%** on month-end rates. The Australian dollar's rate against the same three, with no US dollar in it, adds {{v:audx_added}} and {{v:rob_eom_aud_added}} points.
objection: The Australian dollar is just the dollar, reaching some currencies harder than others.
reply: Then each currency's links to the two would stand in one ratio. The real and rand's exceeds the Asian five's by {{v:ratio_diff}} (averages) and {{v:rob_eom_ratio_diff}} (month-end); neither 95% range includes zero.
disproof: The Australian dollar's rate adding fewer than 15 points over 2027 to 2031 on monthly averages. Latest five years: {{v:lastw_aud_added}}; on month-end rates only {{v:rob_eom_lastw_aud_added}}, so the margin is thin.
disproof_short: The Australian dollar's rate adding fewer than 15 points of shared movement over 2027 to 2031. It adds {{v:lastw_aud_added}} in the latest five years on monthly averages, {{v:rob_eom_lastw_aud_added}} on month-end rates.
questions: How much of the fall in emerging-market currencies does the dollar explain? | What does the Australian dollar have to do with emerging-market currencies?
status: published
published: 2026-12-16
revised: 2026-12-18
run: 41
revised_note: Month-end rates and a ten-currency basket added
---

## The short answer

When the dollar rises sharply, emerging-market currencies do fall together. In the {{v:up2_months}} months since 2006 in which the dollar gained more than 2% against the euro, yen and pound, it also gained against a basket of seven emerging-market currencies by {{v:up2_em}}% on average, and {{v:up2_fell}}% of the individual currency moves in those months were falls.

The usual explanation is that this is the dollar's doing. The data only half agree. Measured against the euro, yen and pound, the dollar's move accounts for {{v:cov_removed_dollar}}% of what the seven have in common on monthly averages of daily rates and {{v:rob_eom_usd}}% on month-end rates. A second factor accounts for most of the rest, and it is not an emerging-market affair: it shows up in the Australian dollar's rate against the euro, yen and pound, which has no US dollar in it. With that rate added, {{v:usdaud_cov_removed}}% (averages) or {{v:rob_eom_usdaud}}% (month-end) of the shared movement is accounted for.

The balance has shifted. Since 2020 the dollar's move alone accounts for {{v:post_usd_cov_removed}}% to {{v:rob_eom_post_usd}}% of the shared movement, against {{v:pre_usd_cov_removed}}% to {{v:rob_eom_pre_usd}}% before, and the second factor adds {{v:rob_eom_post_aud_added}} to {{v:post_aud_added}} points, against {{v:rob_eom_pre_aud_added}} to {{v:pre_aud_added}}. It is smaller, and on month-end rates it is close to the line this piece set for it.

## Background

If the rand, the won and the real are all quoted against the dollar, anything that lifts the dollar against everything pushes all three down at once, with no need for the economies to have anything in common. Call this the denominator explanation: once the dollar's general move is removed, the three should be close to unrelated. In the rival explanations they share something besides the dollar (appetite for riskier currencies, commodity prices or US interest rates) and keep moving together after it is removed.

## Data and method

All series are monthly, from January 2006, downloaded on 18 December 2026 from FRED, the Federal Reserve Bank of St. Louis's database, which republishes them from their original sources, and from the European Central Bank.

- **Seven emerging-market currencies** against the dollar, monthly averages of daily rates from the Federal Reserve Board's G.5 release: the Brazilian real, South African rand, South Korean won, Indian rupee, Malaysian ringgit, Thai baht and Taiwan dollar. The Mexican peso is used as a check.
- **The dollar against the majors**: the equal-weighted average of the dollar's change against the euro, the yen and the pound.
- **Other yardsticks**: six more advanced-economy currencies and the Federal Reserve's index of the dollar against seven advanced economies.
- **The Australian dollar against the majors**: the dollar's change against the Australian dollar minus its average change against the euro, yen and pound. The US dollar cancels.
- **Checks**: month-end rates (the last business day's noon rate in New York, G.5 daily series) for the seven currencies, the majors and the Australian dollar; and a ten-currency basket that adds the Chinese renminbi (G.5) and the Turkish lira and Indonesian rupiah, whose dollar rates are built from the ECB's monthly average reference rates against the euro.
- **Rival explanations**: monthly changes in the Kansas City Fed Financial Stress Index, the IMF's all-commodities price index and the two-year US Treasury yield; as further checks, the VIX and the ten-year yield.

Changes are log changes times 100, close to percentage changes; positive means the dollar rose. The basket is the simple average of the seven. The sample is {{v:first_month}} to {{v:last_month}}, {{v:n_months}} months; the commodity index ends there. Figures are on monthly averages unless they say month-end.

"Explains" means the share of variance accounted for in an ordinary least squares regression (R squared): association, not cause. For co-movement, each currency's change is regressed on the explanation in question and the covariance of the leftovers is averaged across the 21 pairs; as a share of the raw figure, that is the "shared movement" left. Correlations overstate what is left, because the leftovers also have smaller swings. A t statistic above about 2 marks a result unlikely to be chance (those quoted are somewhat overstated; see Limits). Ranges in brackets are 95% ranges from a bootstrap that redraws six-month blocks of months {{v:boot_draws}} times.

## Findings

### The pattern is real

{{chart:buckets}}

Sorted by the dollar's move against the majors, the months form a staircase. In the {{v:dn2_months}} months when the dollar fell more than 2%, it fell {{v:dn2_em}}% against the basket; in the {{v:flat_months}} when it moved less than 0.5% either way, the basket barely moved ({{v:flat_em}}%). Across all months, a 1% rise in the dollar against the majors goes with a {{v:basket_beta}}% rise against the basket.

### But the dollar explains a minority of the movement

The dollar's move against the majors explains {{v:basket_r2}}% of the basket's variance. Two of the rivals do nearly as well by themselves: financial stress explains {{v:stress_r2}}% and commodity prices {{v:comm_r2}}%. The change in the two-year Treasury yield explains almost nothing ({{v:rate_r2}}% to the nearest point), and the ten-year yield no more. All four together reach {{v:all_r2}}%.

### The co-movement survives

The average correlation between pairs of the seven currencies is {{v:pair_corr}}. If the denominator explanation were the whole story, removing the dollar's move would take the shared movement towards zero. On monthly averages it removes {{v:cov_removed_dollar}}% of the average covariance (95% range {{v:cov_removed_dollar_lo}}% to {{v:cov_removed_dollar_hi}}%), leaving {{v:cov_left_dollar}}%, and the correlation goes to {{v:resid_pair_corr}}. With stress, commodity prices and yields removed as well, {{v:cov_left_all}}% is left.

### A second factor, shared with the Australian dollar

{{chart:yardsticks}}

The euro, yen and pound are a narrow yardstick, and the yen is the reason: used alone it removes {{v:one_jpy_cov_removed}}% of the shared movement, while the euro and pound averaged remove {{v:noyen_cov_removed}}%. Five advanced-economy currencies (euro, yen, pound, franc, krona), each allowed its own weight in the regression, remove {{v:low5_cov_removed}}%. So {{v:cov_removed_dollar}}% is the lowest of the reasonable figures on monthly averages.

Beyond that, the gain comes from two currencies: the Federal Reserve's index of seven, in which the Canadian dollar has {{v:afe_w_canada}}% of the weight ({{v:afe_w_year}} trade weights), removes {{v:afe_cov_removed}}%, and the Australian dollar alone {{v:aud_cov_removed}}%. Added to the five, it takes {{v:low5_cov_removed}}% to {{v:low5aud_cov_removed}}%.

Is the Australian dollar simply a cleaner gauge of the dollar? If every currency took the dollar's move one for one plus noise of its own, the share of the basket a gauge explains would fall in proportion to the variance of its swings against the dollar. The Australian dollar's monthly changes have a standard deviation of {{v:sd_aud}}%, the euro's {{v:sd_eur}}%. Given the euro's {{v:one_eur_r2}}%, the Australian dollar should explain about {{v:aud_r2_if_gauge}}% of the basket's variance ({{v:one_eur_r2}} × ({{v:sd_eur}}/{{v:sd_aud}})²). It explains {{v:aud_r2}}%.

A more direct test takes the US dollar out. The Australian dollar's rate against the euro, yen and pound has no US dollar in it, so on that account it would be unrelated to the basket. Its correlation with the basket is {{v:audx_corr}}, a little above the dollar's own {{v:basket_corr}} ({{v:audx_ep_corr}} without the yen); the New Zealand dollar, Norwegian krone and Canadian dollar give {{v:nzdx_corr}}, {{v:nokx_corr}} and {{v:cadx_corr}}. The dollar's move and the Australian dollar's rate together explain {{v:usdaud_r2}}% of the basket's variance and remove {{v:usdaud_cov_removed}}% of the shared movement (the lead chart; 95% range {{v:usdaud_cov_removed_lo}}% to {{v:usdaud_cov_removed_hi}}%), against {{v:cov_removed_all}}% for the dollar with stress, commodities and yields.

### Not every currency is equally exposed

| Currency | Move per 1% dollar move | Variance explained by the dollar | With the Australian dollar added |
|---|---:|---:|---:|
| South African rand | {{v:beta_south_africa}} | {{v:r2_south_africa}}% | {{v:r2aud_south_africa}}% |
| South Korean won | {{v:beta_south_korea}} | {{v:r2_south_korea}}% | {{v:r2aud_south_korea}}% |
| Brazilian real | {{v:beta_brazil}} | {{v:r2_brazil}}% | {{v:r2aud_brazil}}% |
| Malaysian ringgit | {{v:beta_malaysia}} | {{v:r2_malaysia}}% | {{v:r2aud_malaysia}}% |
| Thai baht | {{v:beta_thailand}} | {{v:r2_thailand}}% | {{v:r2aud_thailand}}% |
| Taiwan dollar | {{v:beta_taiwan}} | {{v:r2_taiwan}}% | {{v:r2aud_taiwan}}% |
| Indian rupee | {{v:beta_india}} | {{v:r2_india}}% | {{v:r2aud_india}}% |

The second factor matters most for the rand and the real, but also for the won and the rupee, whose economies buy commodities; allowing for commodity prices leaves their link to the Australian dollar where it was ({{v:baud_comm_south_korea}} and {{v:baud_comm_india}} per 1%, against {{v:baud_south_korea}} and {{v:baud_india}}).

### On month-end rates the dollar's share is larger and the second factor smaller

| Version | Dollar removes | With Australian dollar | Australian dollar adds | Since 2020: dollar | Since 2020: Australian dollar adds |
|---|---:|---:|---:|---:|---:|
| Seven, monthly averages | {{v:rob_base_usd}}% | {{v:rob_base_usdaud}}% | {{v:rob_base_aud_added}} | {{v:rob_base_post_usd}}% | {{v:rob_base_post_aud_added}} |
| Seven, month-end rates | {{v:rob_eom_usd}}% | {{v:rob_eom_usdaud}}% | {{v:rob_eom_aud_added}} | {{v:rob_eom_post_usd}}% | {{v:rob_eom_post_aud_added}} |
| Ten: plus renminbi, lira, rupiah | {{v:rob_ten_usd}}% | {{v:rob_ten_usdaud}}% | {{v:rob_ten_aud_added}} | {{v:rob_ten_post_usd}}% | {{v:rob_ten_post_aud_added}} |
| Nine: the ten without the lira | {{v:rob_nolira_usd}}% | {{v:rob_nolira_usdaud}}% | {{v:rob_nolira_aud_added}} | {{v:rob_nolira_post_usd}}% | {{v:rob_nolira_post_aud_added}} |

^ Share of the shared movement (average covariance between pairs of currencies' monthly changes) removed, {{v:first_month}} to {{v:last_month}} and January 2020 to {{v:last_month}}; both dollars against the euro, yen and pound. Points added are the difference of the rounded percentages shown. [Download the table](../../data/dollar-and-em-currencies/chart_robustness.csv).

Monthly averages smooth the data. The basket's monthly change has a correlation of {{v:ac1_basket}} with the previous month's on averages and {{v:ac1_basket_eom}} on month-end rates. On month-end rates the dollar's move removes {{v:rob_eom_usd}}% of the shared movement (95% range {{v:rob_eom_usd_lo}}% to {{v:rob_eom_usd_hi}}%) and the Australian dollar's rate adds {{v:rob_eom_aud_added}} points ({{v:rob_eom_aud_added_lo}} to {{v:rob_eom_aud_added_hi}}). So the dollar's share is a third to a half, depending on how rates are sampled, and the second factor is most of what the dollar leaves on either basis ({{v:rest_share_avg}}% and {{v:rest_share_eom}}%). Why the two bases differ is not tested here.

Since 2020 the month-end figures are less kind to the second factor: it adds {{v:rob_eom_post_aud_added}} points, and {{v:rob_eom_lastw_aud_added}} in the latest five years. In {{v:rob_eom_roll_under15}} of the {{v:rob_eom_roll_n}} five-year windows it has added fewer than 15, never fewer than {{v:rob_eom_roll_gap_min}} (the five years to {{v:rob_eom_roll_gap_min_end}}).

The wider basket changes little. The dollar's general move explains less of the lira's, rupiah's and renminbi's monthly variance ({{v:r2_try}}%, {{v:r2_idr}}% and {{v:r2_cny}}%) than of most of the seven's. Over the whole period the ten-currency figures are within two points of the seven's; since 2020 the dollar's share is {{v:rob_ten_post_usd}}% rather than {{v:rob_base_post_usd}}%.

### Since 2020 the dollar's share has risen and the second factor has shrunk

{{chart:rolling}}

On monthly averages the dollar's move removed {{v:pre_usd_cov_removed}}% of the shared movement in 2006 to 2019 and {{v:lastw_usd_cov_removed}}% in the latest five years ({{v:roll_last_start}} to {{v:roll_last_end}}); the Australian dollar's rate added {{v:pre_aud_added}} and then {{v:lastw_aud_added}} points. The dividing line at 2020 was set before these tests were run, and the rise shows on the five-currency yardstick too ({{v:pre_low5_cov_removed}}% to {{v:post_low5_cov_removed}}%).

The second factor is smaller but present. A simple correlation would miss it: between the basket and the Australian dollar's rate it has fallen from {{v:roll_first_aud}} in the first five-year window to {{v:roll_last_aud}} in the latest, because that rate has become negatively related to the dollar's move ({{v:lastw_audx_major_corr}}, against {{v:first_audx_major_corr}}). With the dollar's move held fixed, the correlation is {{v:lastw_aud_partial}} in the latest window (t statistic {{v:lastw_aud_partial_t}}), against {{v:first_aud_partial}} in the first.

{{chart:groups}}

The dollar's rise is concentrated in Asia. Its move explained {{v:asia_pre_r2_dollar}}% of the variance of the five Asian currencies' average in 2006 to 2019 and {{v:asia_post_r2_dollar}}% since 2020; for the average of the real and the rand, {{v:hy_pre_r2_dollar}}% and then {{v:hy_post_r2_dollar}}%. What changed in Asia is the link to the yen: the Asian average's correlation with the dollar's move against the yen went from {{v:asia_pre_yen_corr}} to {{v:asia_post_yen_corr}}, and with its move against the euro from {{v:asia_pre_eur_corr}} to {{v:asia_post_eur_corr}}.

The second factor shrank in both groups: the Australian dollar's rate added {{v:hy_pre_aud_r2_added}} and then {{v:hy_post_aud_r2_added}} points to the variance explained for the real and the rand, {{v:asia_pre_aud_r2_added}} and then {{v:asia_post_aud_r2_added}} for the Asian average. In Asia the dollar took its place; for the real and the rand nothing did (unexplained: {{v:hy_pre_unexplained}}% then {{v:hy_post_unexplained}}%).

## The argument

What follows is inference from the findings.

> Hypothesis. Besides the dollar, currencies sort along a second line: those that investors buy when confident and sell when cautious, and the rest. The Australian dollar, the real, the rand and, to a lesser degree, the Asian currencies sit on the same side of it.

The Australian dollar's rate against the majors does move with gauges of caution (correlation {{v:audx_vix_corr}} with the change in the VIX, {{v:audx_stress_corr}} with financial stress, {{v:audx_comm_corr}} with commodity prices), but they account for only {{v:audx_measures_r2}}% of its variance. The rest is not identified, so the hypothesis is not proven.

This two-factor picture is close to one already in the academic literature, which describes a dollar factor and a second factor tied to global risk (Lustig, Roussanov and Verdelhan, 2011; Verdelhan, 2018). This piece does not test those models.

One explanation for the change in Asia, that the Asian currencies began to trade on the gap between American and local interest rates, is not settled. Since 2020 a one-point rise in the two-year Treasury yield has gone with a {{v:asia_post_rate_coef_none}}% rise of the dollar against the Asian average (t statistic {{v:asia_post_rate_t_none}}); allowing for the dollar's move against the euro leaves {{v:asia_post_rate_coef_eur}}% (t {{v:asia_post_rate_t_eur}}), and against all three majors the sign turns ({{v:asia_post_rate_coef}}%, t {{v:asia_post_rate_t}}), because the yen itself moves with US yields (correlation {{v:yen_rate_corr_post}}). The data do not separate the two.

## Objections and replies

**The Australian dollar is the dollar by another name.** This is the strongest objection. Its simple form, that the Australian dollar is a cleaner gauge, fails the two checks above. The subtler form is that the dollar's moves reach some currencies harder than others.

If one factor with uneven reach drove everything, each currency's covariance with the Australian dollar's rate would stand in the same ratio to its covariance with the dollar's move. The ratio runs from {{v:ratio_min}} for the baht to {{v:ratio_max}} for the real. It is {{v:ratio_hy}} for the real and rand together and {{v:ratio_asia}} for the Asian five, a difference of {{v:ratio_diff}} (95% range {{v:ratio_diff_lo}} to {{v:ratio_diff_hi}}). With the yen left out of both measures the difference is {{v:ratio_ep_diff}} ({{v:ratio_ep_diff_lo}} to {{v:ratio_ep_diff_hi}}); on month-end rates it is {{v:rob_eom_ratio_diff}} ({{v:rob_eom_ratio_diff_lo}} to {{v:rob_eom_ratio_diff_hi}}). Smaller each time, never zero. One factor is not enough.

**The last five years refute the claim.** For the dollar's share they do, which is why the claim is dated: over {{v:roll_last_start}} to {{v:roll_last_end}} the dollar removes {{v:lastw_usd_cov_removed}}% of the shared movement on monthly averages and {{v:rob_eom_lastw_usd}}% on month-end rates. The second factor has not gone, but it is weak there ({{v:lastw_aud_added}} and {{v:rob_eom_lastw_aud_added}} points). That is why the forward test is close.

**Two crises drive everything.** Without September 2008 to June 2009 and February to June 2020 ({{v:calm_dropped}} months), the dollar explains {{v:calm_r2}}% instead of {{v:basket_r2}}%, and the dollar with the Australian dollar's rate removes {{v:usdaud_calm_cov_removed}}% of the shared movement instead of {{v:usdaud_cov_removed}}%.

**Seven currencies are not the emerging world.** True; the ten-currency check above and the Mexican peso (eight currencies: {{v:em8_cov_removed}}% and {{v:em8_usdaud_cov_removed}}%) give much the same split.

## Limits

- Averages and month-end rates give different splits, and neither is the true one: averages describe moves sustained over a month, month-end rates changes from one day to another a month later. The charts use averages; their t statistics are overstated, because successive months are related.
- Five of the seven currencies are Asian, so the shift since 2020 is largely a statement about those five. In the ten-currency check the lira's and rupiah's dollar rates are the ECB's monthly average rates against the euro divided by its dollar rate, close to but not the same as the average of daily cross rates, and the renminbi was closely managed for much of the period.
- "Explains", "removes" and "accounts for" describe association throughout, not cause.
- The Australian dollar test shows a factor that is not the dollar's general move. It does not say what the factor is, and it is not special to Australia. Appetite for risk, commodity prices and China's business cycle all fit, and they are not separated here.
- Five-year windows overlap, so the date of the shift is approximate; the stress index and the VIX are built from US markets.

## Sources

- Board of Governors of the Federal Reserve System, G.5 Foreign Exchange Rates, monthly, via FRED: [EXBZUS](https://fred.stlouisfed.org/series/EXBZUS), EXSFUS, EXKOUS, EXINUS, EXMAUS, EXTHUS, EXTAUS, EXMXUS, EXUSEU, EXJPUS, EXUSUK, EXSZUS, EXSDUS, EXCAUS, EXUSAL, EXUSNZ, EXNOUS, EXCHUS; the daily series DEXBZUS, DEXSFUS, DEXKOUS, DEXINUS, DEXMAUS, DEXTHUS, DEXTAUS, DEXUSEU, DEXJPUS, DEXUSUK and DEXUSAL, taken at the last business day of each month; and the nominal dollar indices against advanced foreign economies, [TWEXAFEGSMTH](https://fred.stlouisfed.org/series/TWEXAFEGSMTH), and emerging-market economies, [TWEXEMEGSMTH](https://fred.stlouisfed.org/series/TWEXEMEGSMTH).
- Board of Governors of the Federal Reserve System, [trade weights of the dollar indices](https://www.federalreserve.gov/releases/h10/weights/default.htm).
- Board of Governors of the Federal Reserve System, H.15 Selected Interest Rates, via FRED: [GS2](https://fred.stlouisfed.org/series/GS2), [GS10](https://fred.stlouisfed.org/series/GS10).
- Federal Reserve Bank of Kansas City, Financial Stress Index, via FRED: [KCFSI](https://fred.stlouisfed.org/series/KCFSI).
- Hanno Lustig, Nikolai Roussanov and Adrien Verdelhan, "Common Risk Factors in Currency Markets", *Review of Financial Studies* 24(11), 2011, [doi:10.1093/rfs/hhr068](https://doi.org/10.1093/rfs/hhr068); Adrien Verdelhan, "The Share of Systematic Variation in Bilateral Exchange Rates", *Journal of Finance* 73(1), 2018, [doi:10.1111/jofi.12587](https://doi.org/10.1111/jofi.12587). Cited for context; no figure here comes from them.
- International Monetary Fund, Global Price Index of All Commodities, via FRED: [PALLFNFINDEXM](https://fred.stlouisfed.org/series/PALLFNFINDEXM).
- Chicago Board Options Exchange, Volatility Index and Emerging Markets ETF Volatility Index, monthly averages of daily closes, via FRED: [VIXCLS](https://fred.stlouisfed.org/series/VIXCLS), [VXEEMCLS](https://fred.stlouisfed.org/series/VXEEMCLS).
- European Central Bank, euro reference exchange rates, monthly averages: [EXR.M.TRY.EUR.SP00.A](https://data.ecb.europa.eu/data/datasets/EXR/EXR.M.TRY.EUR.SP00.A), EXR.M.IDR.EUR.SP00.A, EXR.M.USD.EUR.SP00.A.
- Every file, with its link and the date it was fetched, is listed in [SOURCES.md](../../data/dollar-and-em-currencies/SOURCES.md).

## Revision history

- 18 December 2026: revised. Data extended to November 2026. New checks on month-end rates (11 daily series) and on a ten-currency basket with the renminbi, lira and rupiah. What changed: on month-end rates the dollar's share is {{v:rob_eom_usd}}%, not {{v:cov_removed_dollar}}%, so the claim now says a third to a half; the second factor adds {{v:rob_eom_aud_added}} points on that basis rather than {{v:audx_added}}, and only {{v:rob_eom_lastw_aud_added}} in the latest five years, so the forward test (unchanged) is now described as close. The argument strip was shortened. Figures carried over moved by at most a point or two with the extra month.
- 17 December 2026: substantially revised. All data are now downloaded directly from the source; the 14 series transcribed for the first version were checked and every value matched the source as it stood when read. New tests: the Federal Reserve's advanced-economy dollar index and six more advanced-economy currencies as yardsticks, the Australian dollar's rate against the euro, yen and pound, the Mexican peso, the ten-year yield, the VIX and an emerging-market volatility index, five-year rolling windows, and bootstrap ranges. What changed in the argument: the dollar's share is now given as a third to just under half instead of a third to two-fifths, because a five-currency yardstick gives {{v:low5_cov_removed}}%; the hypothesis that the currencies share an emerging-market factor of their own did not survive, because the Australian dollar shares it; and the claim is now dated to 2006 to 2026, because the latest five years already meet the first version's disproof test for the dollar being the smaller part. The forward test is now on the second factor. The figures carried over from the first version are unchanged. The charts of variance explained, of sensitivity by currency and of correlations by period were replaced; their data files remain on the data page.
- 16 December 2026: first published.

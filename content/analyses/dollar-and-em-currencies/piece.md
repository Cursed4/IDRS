---
title: When the dollar strengthens, why do emerging-market currencies fall together?
topic: Currencies
standfirst: Over twenty years, being priced in dollars is under half the answer; a second factor, shared with the Australian dollar, is much of the rest. Since 2020 the dollar's part is more than half.
summary: Over twenty years the dollar's move against the euro, yen and pound accounts for {{v:cov_removed_dollar}}% of what seven emerging-market currencies share; a second factor, shared with the Australian dollar, adds {{v:audx_added}} points, and still adds {{v:post_aud_added}} since 2020, when the dollar's own share rose to {{v:post_usd_cov_removed}}%.
description: Twenty years of monthly data on seven emerging-market currencies. The dollar's own strength accounts for a third to just under half of their shared movement, and a factor shared with the Australian dollar for much of the rest.
claim: Over 2006 to 2026 the dollar's own strength accounts for a third to just under half of the shared movement of emerging-market currencies, depending on the yardstick, and a second factor adds {{v:low5_aud_added}} to {{v:audx_added}} points. That factor is not specific to emerging markets: the Australian dollar shares it. Since 2020 the dollar's share is more than half, and the second factor is smaller but still present.
evidence: Over {{v:n_months}} months the dollar's move against the euro, yen and pound removes **{{v:cov_removed_dollar}}%** of the average covariance between pairs of seven currencies (95% range {{v:cov_removed_dollar_lo}}% to {{v:cov_removed_dollar_hi}}%); against five advanced-economy currencies it removes {{v:low5_cov_removed}}%. Adding the Australian dollar's rate against the euro, yen and pound, which contains no US dollar, takes the first figure to **{{v:usdaud_cov_removed}}%** ({{v:usdaud_cov_removed_lo}}% to {{v:usdaud_cov_removed_hi}}%) and the second to {{v:low5aud_cov_removed}}%.
objection: The Australian dollar is the dollar by another name: the dollar's moves reach some currencies harder than others, and the Australian dollar is one of those.
reply: If one factor with uneven reach drove everything, each currency's link to the Australian dollar's rate would stand in the same proportion to its link to the dollar's move. The ratio is {{v:ratio_hy}} for the real and rand and {{v:ratio_asia}} for the five Asian currencies (difference {{v:ratio_diff}}, 95% range {{v:ratio_diff_lo}} to {{v:ratio_diff_hi}}). There is more than one factor. What the second one is, these data do not say.
disproof: The second factor is the part that can still fail. If over 2027 to 2031 adding the Australian dollar's rate removes fewer than 15 further points of shared movement, it has gone. It adds {{v:lastw_aud_added}} points in the latest five years and added as few as {{v:roll_gap_min}} in the five years to {{v:roll_gap_min_end}}. The first version's test of the dollar as the smaller part (the dollar's move explaining over half of the basket's variance, with under 0.20 of pairwise correlation left) is already met by the latest five years, at {{v:roll_last_r2}}% and {{v:roll_last_resid_pair}}. That is why the claim is now dated.
disproof_short: The Australian dollar's rate adding fewer than 15 points of shared movement over 2027 to 2031. The first version's test, of the dollar as the smaller part, is already met by the latest five years.
questions: How much of the fall in emerging-market currencies does the dollar explain? | What does the Australian dollar have to do with emerging-market currencies?
status: published
published: 2026-12-16
revised: 2026-12-17
revised_note: Australian dollar test added; hypothesis changed
---

## The short answer

When the dollar rises sharply, emerging-market currencies do fall together. In the {{v:up2_months}} months since 2006 in which the dollar gained more than 2% against the euro, yen and pound, it also gained against a basket of seven emerging-market currencies by {{v:up2_em}}% on average, and {{v:up2_fell}}% of the individual currency moves in those months were falls.

The usual explanation is that this is the dollar's doing. The data only half agree. How much the dollar accounts for depends on what it is measured against: {{v:cov_removed_dollar}}% of what the seven have in common against the euro, yen and pound, {{v:low5_cov_removed}}% against five advanced-economy currencies taken separately. A second factor accounts for much of the rest, and it is not an emerging-market affair. The Australian dollar shares it, and it shows up in the Australian dollar's rate against the euro, yen and pound, which has no US dollar in it. With that rate added, {{v:usdaud_cov_removed}}% of the shared movement is accounted for.

The balance has shifted. Since 2020 the dollar's move alone accounts for {{v:post_usd_cov_removed}}% of the shared movement, against {{v:pre_usd_cov_removed}}% before, and the second factor adds {{v:post_aud_added}} points, against {{v:pre_aud_added}}. It is smaller, not gone.

## Background

If the rand, the won and the real are all quoted against the dollar, anything that lifts the dollar against everything will push all three down at once, with no need for the three economies to have anything in common. Call this the denominator explanation. It predicts that once the dollar's general move is accounted for, the three should be close to unrelated.

In the rival explanations the currencies share something besides the dollar: investors' appetite for riskier currencies as a class, commodity prices, or US interest rates. These predict that the currencies will keep moving together after the dollar's general move is removed.

## Data and method

All series are monthly, from January 2006, downloaded on 17 December 2026 from FRED, the Federal Reserve Bank of St. Louis's database, which republishes them from their original sources.

- **Seven emerging-market currencies** against the dollar, monthly averages of daily rates from the Federal Reserve Board's G.5 release: the Brazilian real, South African rand, South Korean won, Indian rupee, Malaysian ringgit, Thai baht and Taiwan dollar. The Mexican peso is used as a check. Leaving out one currency at a time moves the share of the basket's variance explained by the dollar only between {{v:loo_r2_min}}% and {{v:loo_r2_max}}%.
- **The dollar against the majors**: the equal-weighted average of the dollar's change against the euro, the yen and the pound.
- **Other yardsticks**: the Swiss franc, Swedish krona, Canadian, Australian and New Zealand dollars and Norwegian krone, and the Federal Reserve's index of the dollar against seven advanced economies.
- **The Australian dollar against the majors**: the dollar's change against the Australian dollar minus its average change against the euro, yen and pound. The US dollar cancels, leaving the move of the three majors against the Australian dollar.
- **Rival explanations**: monthly changes in the Kansas City Fed Financial Stress Index, the IMF's all-commodities price index and the two-year US Treasury yield; as further checks, the VIX, the ten-year yield and an index of expected volatility in emerging-market shares.

Changes are log changes times 100, close to percentage changes; positive means the dollar rose. The basket is the simple average of the seven. The sample is {{v:first_month}} to {{v:last_month}}, {{v:n_months}} months; the commodity index ends there.

"Explains" below means the share of variance accounted for in an ordinary least squares regression (R squared): a statement about association, not proof of cause. To measure co-movement, each currency's change is regressed on the explanation in question and the covariance of the leftovers is averaged across the 21 pairs. That average, as a share of the raw figure, is the "shared movement" left. Correlations are given too, but they overstate what is left, because the leftovers also have smaller swings. A t statistic above about 2 marks a result unlikely to be chance (those quoted are somewhat overstated; see Limits). Ranges in brackets are 95% ranges from a bootstrap that redraws six-month blocks of months {{v:boot_draws}} times.

The first version of this piece used tables transcribed by AI page readers, because direct download was not available. All 14 series have now been downloaded directly, and every transcribed value matches the source as it stood when read.

## Findings

### The pattern is real

{{chart:buckets}}

Sorting the months by the dollar's move against the majors gives a staircase. In the {{v:dn2_months}} months when the dollar fell more than 2%, it fell {{v:dn2_em}}% against the basket; in the {{v:flat_months}} when it moved less than 0.5% either way, the basket barely moved ({{v:flat_em}}%). Across all months, a 1% rise in the dollar against the majors goes with a {{v:basket_beta}}% rise against the basket.

### But the dollar explains a minority of the movement

The dollar's move against the majors explains {{v:basket_r2}}% of the basket's variance. Two of the rivals do nearly as well by themselves: financial stress explains {{v:stress_r2}}% and commodity prices {{v:comm_r2}}%. The change in the two-year Treasury yield explains almost nothing ({{v:rate_r2}}% to the nearest point), and the ten-year yield no more. All four together reach {{v:all_r2}}%.

### The co-movement survives

The average correlation between pairs of the seven currencies is {{v:pair_corr}}. If the denominator explanation were the whole story, removing the dollar's move would take the shared movement towards zero. It removes {{v:cov_removed_dollar}}% of the average covariance (95% range {{v:cov_removed_dollar_lo}}% to {{v:cov_removed_dollar_hi}}%), leaving {{v:cov_left_dollar}}%, and the correlation goes to {{v:resid_pair_corr}}. With stress, commodity prices and yields removed as well, {{v:cov_left_all}}% is left. A gauge of nerves about emerging markets in particular, the expected volatility of their shares, exists from 2011; over those {{v:vxe_n}} months it cuts what the four leave only from {{v:vxe_base_cov_left}}% to {{v:vxe_with_cov_left}}%.

### A second factor, shared with the Australian dollar

{{chart:yardsticks}}

The euro, yen and pound are a narrow yardstick, and the yen is the reason: used alone it removes {{v:one_jpy_cov_removed}}% of the shared movement, while the euro and pound averaged remove {{v:noyen_cov_removed}}%. Five advanced-economy currencies (euro, yen, pound, franc, krona), each allowed its own weight in the regression, remove {{v:low5_cov_removed}}%. So {{v:cov_removed_dollar}}% is the lowest of the reasonable figures, and a third to just under half is the fair range.

Beyond that, the gain comes from two currencies. The Federal Reserve's index of seven advanced economies, in which the Canadian dollar has {{v:afe_w_canada}}% of the weight, removes {{v:afe_cov_removed}}%. All seven separately remove {{v:seven_cov_removed}}%, and the Australian dollar alone {{v:aud_cov_removed}}%. Added to the five, the Australian dollar takes {{v:low5_cov_removed}}% to {{v:low5aud_cov_removed}}%.

Is the Australian dollar simply a cleaner gauge of the dollar? Suppose every currency took the dollar's move one for one and added noise of its own. The share of the basket a gauge explains would then fall in proportion to the variance of its swings against the dollar. The Australian dollar's monthly changes have a standard deviation of {{v:sd_aud}}%, the euro's {{v:sd_eur}}%. Given the euro's {{v:one_eur_r2}}%, the Australian dollar should explain about {{v:aud_r2_if_gauge}}% of the basket's variance ({{v:one_eur_r2}} × ({{v:sd_eur}}/{{v:sd_aud}})²). It explains {{v:aud_r2}}%.

A more direct test takes the US dollar out. The Australian dollar's rate against the euro, yen and pound has no US dollar in it, so on that one-for-one account it would be unrelated to the basket. Its correlation with the basket is {{v:audx_corr}}, a little above the dollar's own {{v:basket_corr}}, and {{v:audx_ep_corr}} if the yen is left out of the rate. The New Zealand dollar and the Norwegian krone give {{v:nzdx_corr}} and {{v:nokx_corr}} on the same test, the Canadian dollar {{v:cadx_corr}}. The dollar's move and the Australian dollar's rate together explain {{v:usdaud_r2}}% of the basket's variance and remove {{v:usdaud_cov_removed}}% of the shared movement (the lead chart; 95% range {{v:usdaud_cov_removed_lo}}% to {{v:usdaud_cov_removed_hi}}%), against {{v:cov_removed_all}}% for the dollar with stress, commodities and yields.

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

The second factor matters most for the rand and the real, but also for the won and the rupee, whose economies buy commodities. Allowing for commodity prices leaves the won's and the rupee's link to the Australian dollar where it was ({{v:baud_comm_south_korea}} and {{v:baud_comm_india}} per 1%, against {{v:baud_south_korea}} and {{v:baud_india}}), so this is not only a commodity story.

### Since 2020 the dollar's share has risen and the second factor has shrunk

{{chart:rolling}}

In 2006 to 2019 the dollar's move removed {{v:pre_usd_cov_removed}}% of the shared movement and the Australian dollar's rate a further {{v:pre_aud_added}} points. Since 2020 the figures are {{v:post_usd_cov_removed}}% and {{v:post_aud_added}} points, and in the latest five years ({{v:roll_last_start}} to {{v:roll_last_end}}) {{v:lastw_usd_cov_removed}}% and {{v:lastw_aud_added}}. The dividing line at 2020 was set in the first version of this piece, before these tests were run. The dollar's rise shows on other yardsticks too: from {{v:pre_eur_cov_removed}}% to {{v:post_eur_cov_removed}}% against the euro alone, from {{v:pre_low5_cov_removed}}% to {{v:post_low5_cov_removed}}% on the five currencies and from {{v:pre_afe_cov_removed}}% to {{v:post_afe_cov_removed}}% on the Federal Reserve's index.

The second factor is smaller but plainly present. A simple correlation would miss it: between the basket and the Australian dollar's rate it has fallen from {{v:roll_first_aud}} in the first five-year window to {{v:roll_last_aud}} in the latest, because that rate has become negatively related to the dollar's move ({{v:lastw_audx_major_corr}}, against {{v:first_audx_major_corr}}). With the dollar's move held fixed, the correlation is {{v:lastw_aud_partial}} in the latest window (t statistic {{v:lastw_aud_partial_t}}), against {{v:first_aud_partial}} in the first.

{{chart:groups}}

The dollar's rise is concentrated in Asia. Its move explained {{v:asia_pre_r2_dollar}}% of the variance of the five Asian currencies' average in 2006 to 2019 and {{v:asia_post_r2_dollar}}% since 2020; for the average of the real and the rand, {{v:hy_pre_r2_dollar}}% and then {{v:hy_post_r2_dollar}}%. What changed in Asia is the link to the yen: the Asian average's correlation with the dollar's move against the yen went from {{v:asia_pre_yen_corr}} to {{v:asia_post_yen_corr}}, and with its move against the euro from {{v:asia_pre_eur_corr}} to {{v:asia_post_eur_corr}}.

The second factor shrank in both groups. The Australian dollar's rate added {{v:hy_pre_aud_r2_added}} points to the variance explained for the real and the rand before 2020 and {{v:hy_post_aud_r2_added}} since; for the Asian average, {{v:asia_pre_aud_r2_added}} and then {{v:asia_post_aud_r2_added}}. In Asia the dollar took its place. For the real and the rand nothing did: the share left unexplained rose from {{v:hy_pre_unexplained}}% to {{v:hy_post_unexplained}}%.

## The argument

What the data show is in the findings above. What follows is inference.

> Hypothesis (revised). Besides the dollar, currencies sort along a second line: those that investors buy when confident and sell when cautious, and the rest. The Australian dollar, the real, the rand and, to a lesser degree, the Asian currencies sit on the same side of it. The first version of this piece called this an emerging-market factor; the Australian dollar is not an emerging-market currency, so that label was too narrow.

The Australian dollar's rate against the majors does move with gauges of caution: its correlation is {{v:audx_vix_corr}} with the change in the VIX, {{v:audx_stress_corr}} with the change in financial stress and {{v:audx_comm_corr}} with commodity prices. Yet those gauges account for only {{v:audx_measures_r2}}% of its variance. What the Australian dollar carries besides them is not identified, so the hypothesis is not proven.

This two-factor picture is close to one already in the academic literature, which describes a dollar factor and a second factor tied to global risk (Lustig, Roussanov and Verdelhan, 2011; Verdelhan, 2018). This piece does not test those models; it adds a plain check on public data and the measurement since 2020.

One explanation for the change in Asia was tried and is not settled. If the Asian currencies had begun to trade on the gap between American and local interest rates, the dollar should rise against them when US yields rise, over and above its general move. Since 2020 a one-point rise in the two-year Treasury yield has gone with a {{v:asia_post_rate_coef_none}}% rise of the dollar against the Asian average (t statistic {{v:asia_post_rate_t_none}}). Allowing for the dollar's move against the euro leaves {{v:asia_post_rate_coef_eur}}% (t {{v:asia_post_rate_t_eur}}). Allowing for its move against all three majors turns the sign ({{v:asia_post_rate_coef}}%, t {{v:asia_post_rate_t}}), because the yen itself moves with US yields (a correlation of {{v:yen_rate_corr_post}} since 2020). The data do not separate an Asian interest-rate effect from the dollar's own. Why the Asian currencies now move with the yen is left open.

## Objections and replies

**The Australian dollar is the dollar by another name.** This is the strongest objection. Its simple form, that the Australian dollar is a cleaner gauge, fails the two checks above. A subtler form says the dollar's moves reach some currencies harder than others. That can be tested as well. If one factor with uneven reach drove everything, each currency's covariance with the Australian dollar's rate would stand in the same ratio to its covariance with the dollar's move. The ratio runs from {{v:ratio_min}} for the baht to {{v:ratio_max}} for the real. It is {{v:ratio_hy}} for the real and rand together and {{v:ratio_asia}} for the Asian five, a difference of {{v:ratio_diff}} (95% range {{v:ratio_diff_lo}} to {{v:ratio_diff_hi}}). With the yen left out of both measures the difference is {{v:ratio_ep_diff}} ({{v:ratio_ep_diff_lo}} to {{v:ratio_ep_diff_hi}}): smaller, still not zero. One factor is not enough.

**The last five years refute the claim.** For the dollar's share they do, which is why the claim is dated. Over {{v:roll_last_start}} to {{v:roll_last_end}} the dollar explains {{v:roll_last_r2}}% of the basket's variance and the leftover pairwise correlation is {{v:roll_last_resid_pair}}, which meets the first version's test; it removes {{v:lastw_usd_cov_removed}}% of the shared movement on the three majors and {{v:lastw_low5_cov_removed}}% on the five currencies. The second factor has not gone: the Australian dollar still adds {{v:lastw_aud_added}} points there.

**Two crises drive everything.** Reply: without September 2008 to June 2009 and February to June 2020 ({{v:calm_dropped}} months), the dollar explains {{v:calm_r2}}% instead of {{v:basket_r2}}%, and the dollar with the Australian dollar's rate removes {{v:usdaud_calm_cov_removed}}% of the shared movement instead of {{v:usdaud_cov_removed}}%.

**Seven currencies are not the emerging world.** True. With the Mexican peso added, the dollar removes {{v:em8_cov_removed}}% of the shared movement of the eight and the dollar with the Australian dollar {{v:em8_usdaud_cov_removed}}%.

## Limits

- Monthly averages of daily rates are smoother than month-end rates. Swings are smaller than month-end figures would show, and successive months are related (the basket's change has a correlation of {{v:ac1_basket}} with the previous month's), so the t statistics quoted are overstated.
- The basket has no Turkish lira, Indonesian rupiah or Chinese renminbi (whose rate was closely managed for much of the period), and five of its seven members are Asian. The shift since 2020 is largely a statement about those five.
- "Explains", "removes" and "accounts for" describe association throughout, not cause.
- The Australian dollar test shows a factor that is not the dollar's general move. It does not say what the factor is, and it is not special to Australia. Appetite for risk, commodity prices and China's business cycle all fit, and they are not separated here.
- Five-year windows overlap, so the date of the shift is approximate; the stress index and the VIX are built from US markets.

## Sources

- Board of Governors of the Federal Reserve System, G.5 Foreign Exchange Rates, monthly, via FRED: [EXBZUS](https://fred.stlouisfed.org/series/EXBZUS), EXSFUS, EXKOUS, EXINUS, EXMAUS, EXTHUS, EXTAUS, EXMXUS, EXUSEU, EXJPUS, EXUSUK, EXSZUS, EXSDUS, EXCAUS, EXUSAL, EXUSNZ, EXNOUS; and the nominal dollar indices against advanced foreign economies, [TWEXAFEGSMTH](https://fred.stlouisfed.org/series/TWEXAFEGSMTH), and emerging-market economies, [TWEXEMEGSMTH](https://fred.stlouisfed.org/series/TWEXEMEGSMTH).
- Board of Governors of the Federal Reserve System, [trade weights of the dollar indices](https://www.federalreserve.gov/releases/h10/weights/default.htm).
- Board of Governors of the Federal Reserve System, H.15 Selected Interest Rates, via FRED: [GS2](https://fred.stlouisfed.org/series/GS2), [GS10](https://fred.stlouisfed.org/series/GS10).
- Federal Reserve Bank of Kansas City, Financial Stress Index, via FRED: [KCFSI](https://fred.stlouisfed.org/series/KCFSI).
- Hanno Lustig, Nikolai Roussanov and Adrien Verdelhan, "Common Risk Factors in Currency Markets", *Review of Financial Studies* 24(11), 2011, [doi:10.1093/rfs/hhr068](https://doi.org/10.1093/rfs/hhr068); Adrien Verdelhan, "The Share of Systematic Variation in Bilateral Exchange Rates", *Journal of Finance* 73(1), 2018, [doi:10.1111/jofi.12587](https://doi.org/10.1111/jofi.12587). Cited for context; no figure here comes from them.
- International Monetary Fund, Global Price Index of All Commodities, via FRED: [PALLFNFINDEXM](https://fred.stlouisfed.org/series/PALLFNFINDEXM).
- Chicago Board Options Exchange, Volatility Index and Emerging Markets ETF Volatility Index, monthly averages of daily closes, via FRED: [VIXCLS](https://fred.stlouisfed.org/series/VIXCLS), [VXEEMCLS](https://fred.stlouisfed.org/series/VXEEMCLS).
- Every file, with its link and the date it was fetched, is listed in [SOURCES.md](../../data/dollar-and-em-currencies/SOURCES.md).

## Revision history

- 17 December 2026: substantially revised. All data are now downloaded directly from the source; the 14 series transcribed for the first version were checked and every value matched the source as it stood when read. New tests: the Federal Reserve's advanced-economy dollar index and six more advanced-economy currencies as yardsticks, the Australian dollar's rate against the euro, yen and pound, the Mexican peso, the ten-year yield, the VIX and an emerging-market volatility index, five-year rolling windows, and bootstrap ranges. What changed in the argument: the dollar's share is now given as a third to just under half instead of a third to two-fifths, because a five-currency yardstick gives {{v:low5_cov_removed}}%; the hypothesis that the currencies share an emerging-market factor of their own did not survive, because the Australian dollar shares it; and the claim is now dated to 2006 to 2026, because the latest five years already meet the first version's disproof test for the dollar being the smaller part. The forward test is now on the second factor. The figures carried over from the first version are unchanged. The charts of variance explained, of sensitivity by currency and of correlations by period were replaced; their data files remain on the data page.
- 16 December 2026: first published.

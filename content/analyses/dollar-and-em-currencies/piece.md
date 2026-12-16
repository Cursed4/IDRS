---
title: When the dollar strengthens, why do emerging-market currencies fall together?
topic: Currencies
standfirst: Part of the answer is arithmetic: every one of them is priced in dollars. But the dollar's own move explains little more than a quarter of the swings in a basket of seven, and accounts for a third to two-fifths of what they have in common.
summary: The dollar's move against the euro, yen and pound explains {{v:basket_r2}}% of the monthly swings in a basket of seven emerging-market currencies and {{v:cov_removed_dollar}}% of what they share; the rest comes from somewhere else.
description: Twenty years of monthly data on seven emerging-market currencies show that the dollar's own strength explains about a quarter of their swings and a third of their shared movement.
claim: The dollar's own strength is the smaller part of the story. What the dollar does against the euro, yen and pound accounts for a third to two-fifths of the shared movement of emerging-market currencies; most of it is associated with things they have in common with each other.
evidence: Over {{v:n_months}} months the dollar's move against the majors explains **{{v:basket_r2}}%** of the variance of a seven-currency basket and removes **{{v:cov_removed_dollar}}%** of the average covariance between pairs of currencies (their correlation goes from {{v:pair_corr}} to {{v:resid_pair_corr}}). With financial stress, commodity prices and US yields added, {{v:cov_left_all}}% of the covariance is still left.
objection: The dollar against three majors is a noisy yardstick. The euro, yen and pound have shocks of their own, and in a panic the yen rises, so the measure understates the dollar's role.
reply: It does understate it, though the variants tried do not close the gap. Dropping the yen, or entering the three majors separately, raises the explained share to {{v:noyen_r2}}% or {{v:sep_r2}}% and the covariance removed to {{v:sep_cov_removed}}%. The claim is weaker since 2020, when the share was {{v:p2020_r2}}%.
disproof: If over 2027 to 2031 the dollar's move against the euro, yen and pound explains more than half of the basket's monthly variance, and the average pairwise correlation left after removing it is below 0.20, the claim no longer holds. The 2020 to 2026 figures, {{v:p2020_r2}}% and {{v:p2020_resid_pair}}, are already close.
disproof_short: The dollar's move explaining over half of the basket's variance in 2027 to 2031, with under 0.20 of pairwise correlation left.
questions: How much of the fall in emerging-market currencies does the dollar explain? | Which currency is most sensitive to the dollar?
status: published
published: 2026-12-16
---

## The short answer

When the dollar rises sharply, emerging-market currencies do fall together. In the {{v:up2_months}} months since 2006 in which the dollar gained more than 2% against the euro, yen and pound, it also gained against a basket of seven emerging-market currencies by {{v:up2_em}}% on average, and {{v:up2_fell}}% of the individual currency moves in those months were falls.

The usual explanation is that this is the dollar's doing. The data only half agree. The dollar's move against the major currencies accounts for {{v:basket_r2}}% of the month-to-month variance of the basket. More telling, the seven currencies keep moving with each other after that move is removed. It takes away {{v:cov_removed_dollar}}% of the average covariance between pairs of currencies, and their average correlation drops only from {{v:pair_corr}} to {{v:resid_pair_corr}}. Most of what makes them fall together is associated with something they share as a group, not with the dollar's strength against the other large currencies.

## Background

An exchange rate has two sides. If the rand, the won and the real are all quoted against the dollar, anything that lifts the dollar against everything will push all three down at once, with no need for the three economies to have anything in common. Call this the denominator explanation. It predicts that once the dollar's general move is accounted for, the three should be close to unrelated.

There are rival explanations in which the currencies share something of their own. One is risk: when investors turn cautious they sell emerging-market assets as a class. A second is commodity prices, which matter to exporters such as Brazil and South Africa. A third is US interest rates: higher yields in America pull money out of higher-risk markets. These predict that the currencies will keep moving together after the dollar's general move is removed, and that measures of stress, commodity prices or yields will explain what is left.

## Data and method

All series are monthly and come from FRED, the database of the Federal Reserve Bank of St. Louis, which republishes them from their original sources.

- **Seven emerging-market currencies** against the dollar, monthly averages of daily rates from the Federal Reserve Board's G.5 release: the Brazilian real, South African rand, South Korean won, Indian rupee, Malaysian ringgit, Thai baht and Taiwan dollar. The choice was partly forced: the release also covers the Mexican peso, but its table page could not be read when this piece was made, and China is left out because its rate was closely managed for much of the period. Some classifications count South Korea and Taiwan as advanced economies; the result does not hinge on any one member, since leaving out one currency at a time moves the share of the basket's variance explained by the dollar only between {{v:loo_r2_min}}% and {{v:loo_r2_max}}%.
- **The dollar against the majors**: the equal-weighted average of the dollar's change against the euro, the yen and the pound, from the same release. Using the majors keeps the yardstick free of the currencies being explained.
- **Rival explanations**: the monthly change in the Kansas City Fed Financial Stress Index, the change in the IMF's all-commodities price index, and the change in the two-year US Treasury yield (H.15 release).

Changes are log changes times 100, which are close to percentage changes. A positive number means the dollar rose against that currency. The basket is the simple average of the seven. The sample runs from {{v:first_month}} to {{v:last_month}}, {{v:n_months}} months; November 2026 is left out because the source marks its newest month as preliminary.

"Explains" below means the share of variance accounted for in an ordinary least squares regression (R squared). It is a statement about association, not proof of cause. To measure co-movement, each currency's change is regressed on the explanation in question, and two averages are taken across the 21 pairs of leftovers: the covariance, which measures how much shared movement is left, and the correlation. The covariance is the better guide to "how much is left", because the leftovers also have smaller swings, which flatters a correlation.

One point on how the data were gathered. Direct download from the source was not available when this piece was made, so each series was read from its FRED table page by two separate AI page-reading passes and kept only where the two transcriptions agreed exactly, which they did for every value. The pages were stored copies dated between 7 November and 16 December 2026. The raw files and the script are on the [data page](../../data/).

## Findings

### The pattern is real

{{chart:buckets}}

Sorting the {{v:n_months}} months by the dollar's move against the majors gives a staircase. In the {{v:dn2_months}} months when the dollar fell more than 2%, it fell {{v:dn2_em}}% against the basket and {{v:dn2_rose}}% of individual currency moves were gains against the dollar. In the {{v:flat_months}} months when the dollar barely moved, the basket barely moved ({{v:flat_em}}%) and the currencies split almost evenly, {{v:flat_fell}}% falling. In the {{v:up2_months}} months when it rose more than 2%, {{v:up2_fell}}% fell.

Across all months, a 1% rise in the dollar against the majors goes with a {{v:basket_beta}}% rise against the basket. The slope is {{v:beta_up}} in the {{v:n_up}} months when the dollar rose and {{v:beta_dn}} in the {{v:n_dn}} months when it fell, which hints that these currencies give up more when the dollar climbs than they get back when it drops. The gap is not statistically reliable, though (a t statistic of {{v:asym_t}}), so it is no more than a hint.

### But the dollar explains a minority of the movement

{{chart:models}}

The dollar's move against the majors explains {{v:basket_r2}}% of the basket's variance, which leaves {{v:basket_unexplained}}% for something else. Two of the rivals do nearly as well by themselves: financial stress explains {{v:stress_r2}}% and commodity prices {{v:comm_r2}}%. The change in the two-year Treasury yield explains almost nothing alone ({{v:rate_r2}}% to the nearest point). That is weak evidence against the simple interest-rate story, not a refutation: yields tend to fall in the same panics that hurt these currencies, which can cancel out the effect of months when yields rise, and the two-year yield misses moves in longer-dated yields. All four together reach {{v:all_r2}}%.

The dollar and the rivals are not the same thing under different names. The dollar's move against the majors has a correlation of only {{v:major_stress_corr}} with the change in financial stress, and adding stress and commodities to the dollar lifts the explained share by {{v:sc_added}} percentage points.

October 2008 shows the gap. The dollar rose {{v:oct08_major}}% against the majors that month, held back by a {{v:oct08_yen}}% rise in the yen against the dollar. The regression would predict a {{v:oct08_pred}}% rise against the emerging-market basket. The actual rise was {{v:oct08_basket}}%. In March 2020 the dollar moved {{v:mar20_major}}% against the majors and {{v:mar20_basket}}% against the basket.

### The co-movement survives

The lead chart is the central result. The average correlation between pairs of the seven currencies is {{v:pair_corr}}, and the lowest of the 21 pairs is {{v:pair_corr_min}}. In {{v:same_dir_share}}% of months at least six of the seven moved in the same direction; seven independent coin tosses would do that {{v:same_dir_chance}}% of the time.

If the denominator explanation were the whole story, and the majors measured the dollar exactly, removing the dollar's move would take the shared movement towards zero. It removes {{v:cov_removed_dollar}}% of the average covariance, leaving {{v:cov_left_dollar}}%, and the correlation goes to {{v:resid_pair_corr}}. Stress, commodity prices and yields take away a further {{v:cov_removed_others}} points. After all four, {{v:cov_left_all}}% of the covariance is left and the correlation is {{v:resid4_pair_corr}}. So the four explanations together account for a little over half of what the currencies share, and the dollar for about a third on the main measure.

What is left is not a regional effect. After all four explanations are removed, the average correlation among the ten pairs of Asian currencies is {{v:res4_asia_corr}}, and among the ten pairs that match an Asian currency with the real or the rand it is {{v:res4_cross_corr}}. The real and the rand themselves have {{v:res4_brza_corr}}.

### Not every currency is equally exposed

{{chart:betas}}

| Currency | Move per 1% dollar move | Variance explained by the dollar |
|---|---:|---:|
| South African rand | {{v:beta_south_africa}} | {{v:r2_south_africa}}% |
| South Korean won | {{v:beta_south_korea}} | {{v:r2_south_korea}}% |
| Brazilian real | {{v:beta_brazil}} | {{v:r2_brazil}}% |
| Malaysian ringgit | {{v:beta_malaysia}} | {{v:r2_malaysia}}% |
| Thai baht | {{v:beta_thailand}} | {{v:r2_thailand}}% |
| Taiwan dollar | {{v:beta_taiwan}} | {{v:r2_taiwan}}% |
| Indian rupee | {{v:beta_india}} | {{v:r2_india}}% |

The rand and the real react strongly to the dollar, yet the dollar explains little of their variance ({{v:r2_south_africa}}% and {{v:r2_brazil}}%), because they have large swings of their own. The Asian currencies react less but more reliably.

### The dollar matters more than it used to

{{chart:periods}}

The result is not stable. In 2013 to 2019 the dollar's move explained {{v:p2013_r2}}% of the basket's variance and removing it left the pairwise correlation almost untouched ({{v:p2013_pair}} to {{v:p2013_resid_pair}}). In 2020 to 2026 it explained {{v:p2020_r2}}% and removing it cut the correlation from {{v:p2020_pair}} to {{v:p2020_resid_pair}}. On the most recent third of the sample the denominator explanation does roughly half the work.

## The argument

The data show three things. Emerging-market currencies do fall when the dollar rises. The dollar's move against the major currencies accounts for a minority of their monthly variance over twenty years, and for about a third of their shared movement. And {{v:cov_left_all}}% of that shared movement is still there once the dollar, financial stress, commodity prices and US yields are all taken out.

> Hypothesis. The seven currencies share an emerging-market factor of their own: investors hold and sell them as one asset class, so a change in appetite for that class moves all of them at once, whatever the dollar is doing against the euro and the yen. A stronger dollar and a weaker emerging-market basket would then often arrive together because the same shocks drive both, not because one produces the other.

Two pieces of evidence fit the hypothesis and count against its rivals. The leftover co-movement is as strong across regions as within Asia ({{v:res4_cross_corr}} against {{v:res4_asia_corr}}), which a story about regional trade links would not predict. And the five months in which the basket was weakest relative to what all four explanations predict, {{v:worst4_months}}, do not share a single trigger that these measures capture. Three of them coincide with events specific to emerging markets rather than to the dollar: the 2013 sell-off that followed talk of the Federal Reserve slowing its bond purchases, and the weeks after China's devaluation in August 2015. April 2020 may partly be late-March falls carried into the next month's average. October 2008 and March 2020 are not among the five, because the stress index accounts for those. The hypothesis is not proven by this. No series here measures investor flows, so the asset-class factor is inferred from what the other explanations fail to account for.

## Objections and replies

**The yardstick understates the dollar.** This is right in direction. The euro, yen and pound have shocks of their own (the yen tends to rise in a panic), so their average is a noisy measure of the dollar, and noise in an explanatory variable pulls R squared down and leaves correlation behind even if the denominator story were true. Reply: two variants gauge the problem, though neither removes the majors' own noise. With the yen dropped, the explained share rises from {{v:basket_r2}}% to {{v:noyen_r2}}%; with the three majors entered separately, so that each can take its own weight, it is {{v:sep_r2}}%. The dollar then removes {{v:noyen_cov_removed}}% and {{v:sep_cov_removed}}% of the average covariance instead of {{v:cov_removed_dollar}}%, and the leftover correlations are {{v:noyen_resid_pair}} and {{v:sep_resid_pair}}. Neither reaches half, which is why the claim is put as a third to two-fifths.

**Two crises drive everything.** Reply: leaving out September 2008 to June 2009 and February to June 2020 ({{v:calm_dropped}} months) gives a slope of {{v:calm_beta}} and an explained share of {{v:calm_r2}}%, close to the full-sample {{v:basket_beta}} and {{v:basket_r2}}%.

**The broad dollar is itself a gauge of global risk, so separating "the dollar" from "risk" is artificial.** This is the strongest objection and it is partly right. A broad dollar index that includes emerging-market currencies would explain far more, but only because it contains the thing being explained. Measured against the majors, the dollar and financial stress are nearly unrelated month to month (correlation {{v:major_stress_corr}}). The claim here is the narrower one that dollar strength against the other large currencies is not what makes emerging-market currencies move as a group.

**Seven currencies are not the emerging world.** True, and it is a limit. As a check, the equal-weighted basket's monthly changes have a correlation of {{v:fed_em_corr}} with the Federal Reserve's own trade-weighted emerging-market dollar index, which covers more countries, and the dollar's move against the majors explains {{v:fed_em_r2}}% of that index's variance.

## Limits

- Monthly averages blur timing. A move late in one month shows up partly in the next, which lowers measured correlations and R squared for every explanation alike.
- The basket has no Mexican peso, Turkish lira, Indonesian rupiah or Chinese renminbi, and four of its seven members are Asian manufacturers.
- R squared describes association, and the biases run both ways. A shock that moves the dollar and emerging-market currencies together is counted as "explained by the dollar" even if the dollar did not cause it, which flatters the denominator explanation. Against that, the three majors measure the dollar with noise, which understates it; the variants above put the explained share at up to {{v:sep_r2}}%. A broad advanced-economy dollar index would be a better yardstick and was not available for this piece.
- Exchange-rate changes ignore interest earned. Nothing here says whether holding these currencies paid.
- The financial stress index is built from US markets. A measure of emerging-market risk appetite would be a better test and might absorb much of the leftover.
- The relationship has shifted over time. The full-sample figures should not be read as a constant of nature, and the latest period leans towards the dollar.

## Sources

- Board of Governors of the Federal Reserve System, G.5 Foreign Exchange Rates, monthly, via FRED: [EXBZUS](https://fred.stlouisfed.org/series/EXBZUS), EXSFUS, EXKOUS, EXINUS, EXMAUS, EXTHUS, EXTAUS, EXUSEU, EXJPUS, EXUSUK; and the Nominal Emerging Market Economies U.S. Dollar Index, [TWEXEMEGSMTH](https://fred.stlouisfed.org/data/TWEXEMEGSMTH).
- Board of Governors of the Federal Reserve System, H.15 Selected Interest Rates, two-year Treasury constant maturity, monthly, via FRED: [GS2](https://fred.stlouisfed.org/data/GS2).
- Federal Reserve Bank of Kansas City, Kansas City Financial Stress Index, via FRED: [KCFSI](https://fred.stlouisfed.org/data/KCFSI).
- International Monetary Fund, Global Price Index of All Commodities, via FRED: [PALLFNFINDEXM](https://fred.stlouisfed.org/data/PALLFNFINDEXM).
- Every file, with its link and the date of the copy read, is listed in [SOURCES.md](../../data/dollar-and-em-currencies/SOURCES.md).

## Revision history

- 16 December 2026: first published.

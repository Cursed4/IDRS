---
title: Is the yen still a safe haven?
topic: Currencies
standfirst: Yes, but about half the haven it was in the 2010s, and less in 2020–22. Set aside what US yields do in a sell-off: the yen's own gain when US stocks fall dropped in the late 2010s and has not come back. On these data the wider gap between US and Japanese interest rates is not the main reason.
summary: Net of the move in US yields, the yen gained {{v:2013_19_yenbroad_own}}% against a broad basket in a week when US stocks fell 5% in 2013–19 and {{v:2020_26_yenbroad_own}}% since 2020. A post-2019 step survives the rate gap in the same regression; the gap's own effect is close to zero.
description: Weekly data from 1990 to 2026 on the yen against the dollar and two Federal Reserve currency baskets, US stocks, US and Japanese yields and Japanese investors' foreign purchases. Net of US yields, the yen's own sell-off gain dropped in the late 2010s, and the wider rate gap is not the main reason.
claim: Net of what US yields do, the yen's own gain in US sell-offs dropped in the late 2010s to about half its 2013–19 size or less, and has not recovered. On these data the wider US–Japan rate gap is not the main reason.
evidence: Against a broad basket, in a week when the Nasdaq falls 5%: **{{v:2013_19_yenbroad_own}}%** in 2013–19, **{{v:2020_26_yenbroad_own}}%** since 2020 ({{v:own_change_2026_z_abs}} standard errors apart). In one regression from 2010, a post-2019 step is **{{v:step10}}** points (standard error {{v:step10_se}}) and each point of rate gap {{v:step10_gap}} ({{v:step10_gap_se}}).
objection: Within 2013–19 a wider gap did go with a smaller gain ({{v:2013_19_within_gap}} per point, {{v:2013_19_within_gap_se}}), and in 2018–19, with the gap at {{v:y2018_gap}} points, the gain had already fallen to {{v:y2018_own}}%. The step may be the gap in disguise.
reply: In 2020–21 the gap was narrow ({{v:y2020_gap}} points) and the gain lower still. With the gap in the regression the step stays at {{v:step10_z_abs}} standard errors; the gap could explain up to two-thirds of the fall since 2023, centrally none.
disproof: The yen's own sell-off gain against the broad basket at {{v:own_line}}% or more over 2027–28, halfway back to its 2013–19 size. In resampled data that happens by chance {{v:own_false_alarm}}% to {{v:own_false_alarm23}}% of the time if nothing changes, and {{v:own_power}}% of the time if the 2013–19 haven returns.
disproof_short: The yen's own sell-off gain against a broad basket, net of US yields, at {{v:own_line}}% or more over 2027–28 (since 2020: {{v:2020_26_yenbroad_own}}%).
questions: Does the yen still rise when stock markets fall? | Is the wider US–Japan rate gap why the yen stopped being a haven?
status: draft
published: 2026-12-19
run: 49
---

## The short answer

Still, but much less than in the 2010s. In a week when the Nasdaq Composite falls 5%, the yen gained {{v:2013_19_yenbroad_abs}}% against the Federal Reserve's broad basket of currencies in 2013–19, relative to a flat week. Since 2020 it has gained {{v:2020_26_yenbroad_abs}}%.

Part of any yen gain in a sell-off comes through US yields: sell-offs usually bring lower US yields, and the yen rises when US yields fall. Holding that week's yield move constant leaves the yen's own gain. It was {{v:2013_19_yenbroad_own}}% in 2013–19 and {{v:2020_26_yenbroad_own}}% since 2020, {{v:own_keep_2020_26}}% of its earlier size and {{v:own_change_2026_z_abs}} standard errors lower. In two-year blocks it was 1.2% or more in every block from 2008–09 to 2016–17 and below 0.8% in every block since. The timing is less certain: the blocks put the drop after 2016–17, and a search over break dates fits October 2016 best, barely better than January 2020.

The popular explanation is the rate gap: with US rates far above Japan's, the yen became a currency to borrow in, not to hide in. On these data the gap is not the main reason. When a step after 2019 and the gap enter the same regression on weeks from 2010, the step is {{v:step10}} points (standard error {{v:step10_se}}) and a point of gap {{v:step10_gap}} ({{v:step10_gap_se}}).

The gap may still account for part of the fall since 2023 (see the argument below). In 2020–21 the gap was narrower than in any two years since 2014 ({{v:y2020_gap}} points), and the yen's own gain was the smallest of all ({{v:y2020_own}}%, standard error {{v:y2020_own_se}}), though that block includes the scramble for dollars of March 2020. Why the step happened, the data here cannot say.

## Background

A safe-haven currency is one that gains value when riskier assets lose it. The yen's most dramatic test came in the 2008 crisis: in the week to 24 October 2008 the Nasdaq fell {{v:ep3_stk_abs}}% and the yen rose {{v:ep3_yen_abs}}% against the dollar.

Three explanations are usually given. Japan's residents own far more abroad than foreigners own in Japan (¥{{v:iip_net_2025_trn}} trillion more at the end of 2025, on the Ministry of Finance's count), so in a crisis they can sell foreign assets and bring the money home. Investors who borrow cheaply in yen to buy higher-yielding assets, the carry trade, buy yen back when they cut risk. And sell-offs that bring expectations of US rate cuts narrow the gap between US and Japanese rates and lift the yen.

The yen has since fallen far, from {{v:jpy_end2021}} yen per dollar at the end of 2021 to {{v:jpy_last}} in the week to {{v:end_week}}, a {{v:jpy_fall_since_2021_abs}}% fall in its dollar value. A long fall says nothing by itself about a haven, which is about what happens in the bad weeks. This piece looks at the bad weeks.

## Data and method

All series are weekly to the week to {{v:end_week}}, taking each series' last value in a week ending on Friday: {{v:n_weeks}} weeks from January 1990 for the yen, US stocks and yields; the baskets from 2006; Japanese flows from the week of {{v:flow_first_week}}.

- **Exchange rates**: the Federal Reserve Board's H.10 noon rates in New York for the yen against the US dollar, and its nominal broad and advanced-economy dollar indices, trade-weighted baskets that include the yen (FRED codes DEXJPUS, DTWEXBGS, DTWEXAFEGS, from ALFRED, the St. Louis Fed's archive). The yen's change against a basket is computed from its change against the dollar and the basket's. The baskets take the dollar's own moves out of the comparison.
- **US stocks**: the Nasdaq Composite (NASDAQCOM, via ALFRED), whose daily history in the file used runs back to 1971. Because it leans to technology shares, the Cboe VIX index, from Cboe's own file, is used as a check.
- **Yields**: the US 2-year Treasury yield (H.15, DGS2) and Japan's 2-year government bond yield from the Ministry of Finance's yield-curve file.
- **Flows**: the Ministry of Finance's weekly report of Japanese residents' net purchases of foreign equity and long-term debt securities, from the large financial institutions that must report.

**The measure.** A currency's sell-off gain is its change in a week in which the Nasdaq falls 5%, relative to a week in which it is flat. It comes from a regression of each week's per-cent change on the Nasdaq's change in which falls and rises have separate slopes, with robust standard errors; the gain is minus five times the slope on falls (a fall is a negative change). Weeks with no Japanese yield on file, such as Japanese public holidays, are left out.

**The split.** The week's change in the US 2-year yield is added to the regression. The slope on falls then gives the yen's own gain; the yen's response to the yield times the yield's response to a sell-off is the part through US yields. The two add up exactly to the total. Both the yen and yields react to the same news within the week, so the split is an accounting, not a measure of cause, and holding the yield constant removes one of the ways a haven works. It isolates the part of the yen's gain that is not simply a bet on lower US rates.

**The periods** do not overlap: 2008–12 (the financial and euro crises), 2013–19, 2020–22 (the pandemic and the start of the rate rises) and 2023 to December 2026, with two-year blocks for the timing.

## Findings

{{chart:parts}}

**The yen's own gain is much lower after 2019: clearly against the broad basket, less surely against the advanced-economy one.** Net of US yields, against the broad basket: {{v:2008_12_yenbroad_own}}% in 2008–12, {{v:2013_19_yenbroad_own}}% ({{v:2013_19_yenbroad_own_se}}) in 2013–19, {{v:2020_22_yenbroad_own}}% ({{v:2020_22_yenbroad_own_se}}) in 2020–22 and {{v:2023_26_yenbroad_own}}% ({{v:2023_26_yenbroad_own_se}}) since 2023, standard errors in brackets. The 2008–12 figure rests on the crash of late 2008; without September to December 2008 it is {{v:2008_12_x08_own}}%, about the same as 2013–19.

Against the advanced-economy basket, which leaves out the managed renminbi and the emerging-market currencies that fall in sell-offs, the figures are {{v:2008_12_yenafe_own}}%, {{v:2013_19_yenafe_own}}%, {{v:2020_22_yenafe_own}}% and {{v:2023_26_yenafe_own}}%: from 2013–19 to 2020–26 a change of {{v:afe_change}} points with a standard error of {{v:afe_change_se}}, the same direction but less sure.

With the change in the US–Japan gap as the control instead of the US yield, the own gain is {{v:2013_19_own_gapctl}}% in 2013–19 and {{v:2023_26_own_gapctl}}% since 2023, {{v:own_gapctl_keep}}% of the earlier size. With the VIX in place of the Nasdaq, the yen's gain against the basket in a week when the VIX rises 10 points fell from {{v:2013_19_yenbroad_vix}}% in 2013–19 to {{v:2020_26_yenbroad_vix}}% since 2020. Net of US yields the VIX version falls from {{v:2013_19_yenbroad_vix_own}}% to {{v:2020_26_yenbroad_vix_own}}%.

*Change in a week with a 5% Nasdaq fall, relative to a flat week, per cent. Basket is the yen against the broad basket; Net and Via yields split it exactly before rounding (2023–26: {{v:2023_26_own3}} and {{v:2023_26_via3}}, total {{v:2023_26_tot3}}). Dollar is the dollar's own gain against the same basket; Yen/$ is not exactly Basket less Dollar, because the yen's change against the basket compounds its change against the dollar with the basket's, which matters in large weeks. Gap is the average US less Japanese 2-year yield, percentage points.*

| Period | Yen/$ | Basket | Net | Via yields | Dollar | Gap |
|---|---:|---:|---:|---:|---:|---:|
| 2008–12 | {{v:2008_12_yen}} | {{v:2008_12_yenbroad}} | {{v:2008_12_yenbroad_own}} | {{v:2008_12_yenbroad_via}} | {{v:2008_12_dollar}} | {{v:2008_12_gap_avg}} |
| 2013–19 | {{v:2013_19_yen}} | {{v:2013_19_yenbroad}} | {{v:2013_19_yenbroad_own}} | {{v:2013_19_yenbroad_via}} | {{v:2013_19_dollar}} | {{v:2013_19_gap_avg}} |
| 2020–22 | {{v:2020_22_yen}} | {{v:2020_22_yenbroad}} | {{v:2020_22_yenbroad_own}} | {{v:2020_22_yenbroad_via}} | {{v:2020_22_dollar}} | {{v:2020_22_gap_avg}} |
| 2023–26 | {{v:2023_26_yen}} | {{v:2023_26_yenbroad}} | {{v:2023_26_yenbroad_own}} | {{v:2023_26_yenbroad_via}} | {{v:2023_26_dollar}} | {{v:2023_26_gap_avg}} |
| 2020–26 | {{v:2020_26_yen}} | {{v:2020_26_yenbroad}} | {{v:2020_26_yenbroad_own}} | {{v:2020_26_yenbroad_via}} | {{v:2020_26_dollar}} | {{v:2020_26_gap_avg}} |

**The dollar's own swings explain the bilateral rate, not the drop.** Against the dollar the yen's sell-off gain swung from {{v:2013_19_yen}}% in 2013–19 to {{v:2020_22_yen}}% in 2020–22, more than against the basket, because the dollar itself gained {{v:2020_22_dollar}}% in a 2020–22 sell-off against {{v:2013_19_dollar}}% in 2013–19. Since 2023 the dollar's own gain is back to {{v:2023_26_dollar}}%. The drop in the yen's own gain shows against the baskets, which remove the dollar.

{{chart:yields}}

**The part through US yields was positive in every period, and near zero only in 2020–22.** A 5% Nasdaq fall brought a fall in the US 2-year yield of {{v:2008_12_yfall_abs}} basis points in 2008–12, {{v:2013_19_yfall_abs}} in 2013–19 and {{v:2023_26_yfall_abs}} since 2023, but only {{v:2020_22_yfall_abs}} (standard error {{v:2020_22_yfall_se}}) in 2020–22, when sell-offs often came with rising yields. So the part through yields was {{v:2020_22_yenbroad_via}}% in 2020–22 and {{v:2023_26_yenbroad_via}}% since 2023. It deepened the 2020–22 trough; it does not explain why the own gain stayed low afterwards.

{{chart:flows}}

**Japanese flows cannot settle the repatriation story.** In 2015–19 Japanese residents' net purchases of foreign securities were {{v:flow_2015_19_flat}} billion yen in a flat week and {{v:flow_2015_19_in_fall}} billion in a week with a 5% Nasdaq fall; since 2020, {{v:flow_2020_26_flat}} and {{v:flow_2020_26_in_fall}} billion. The difference between the two periods' pull-backs, {{v:flow_diff}} billion, has a standard error of {{v:flow_diff_se}}, so the data cannot tell whether the pull-back grew or vanished. In 2008–12 purchases in a sell-off week were {{v:flow_2008_12_selloff_abs}} billion yen higher than in a flat week (standard error {{v:flow_2008_12_selloff_se}}), not lower.

**The largest sell-offs.** The ten worst weeks for the Nasdaq since 2008, and the week to 2 August 2024, when a sharp yen rise came with a smaller fall in stocks. Weekly per-cent changes, and changes in 2-year yields in basis points:

| Week to | Nasdaq | Yen/$ | Yen/bskt | US 2y | Japan 2y |
|---|---:|---:|---:|---:|---:|
| {{v:ep1_week}} | {{v:ep1_stk}} | {{v:ep1_yen}} | {{v:ep1_yenbroad}} | {{v:ep1_dus2}} | {{v:ep1_djgb2}} |
| {{v:ep2_week}} | {{v:ep2_stk}} | {{v:ep2_yen}} | {{v:ep2_yenbroad}} | {{v:ep2_dus2}} | {{v:ep2_djgb2}} |
| {{v:ep3_week}} | {{v:ep3_stk}} | {{v:ep3_yen}} | {{v:ep3_yenbroad}} | {{v:ep3_dus2}} | {{v:ep3_djgb2}} |
| {{v:ep4_week}} | {{v:ep4_stk}} | {{v:ep4_yen}} | {{v:ep4_yenbroad}} | {{v:ep4_dus2}} | {{v:ep4_djgb2}} |
| {{v:ep5_week}} | {{v:ep5_stk}} | {{v:ep5_yen}} | {{v:ep5_yenbroad}} | {{v:ep5_dus2}} | {{v:ep5_djgb2}} |
| {{v:ep6_week}} | {{v:ep6_stk}} | {{v:ep6_yen}} | {{v:ep6_yenbroad}} | {{v:ep6_dus2}} | {{v:ep6_djgb2}} |
| {{v:ep7_week}} | {{v:ep7_stk}} | {{v:ep7_yen}} | {{v:ep7_yenbroad}} | {{v:ep7_dus2}} | {{v:ep7_djgb2}} |
| {{v:ep8_week}} | {{v:ep8_stk}} | {{v:ep8_yen}} | {{v:ep8_yenbroad}} | {{v:ep8_dus2}} | {{v:ep8_djgb2}} |
| {{v:ep9_week}} | {{v:ep9_stk}} | {{v:ep9_yen}} | {{v:ep9_yenbroad}} | {{v:ep9_dus2}} | {{v:ep9_djgb2}} |
| {{v:ep10_week}} | {{v:ep10_stk}} | {{v:ep10_yen}} | {{v:ep10_yenbroad}} | {{v:ep10_dus2}} | {{v:ep10_djgb2}} |
| {{v:ep11_week}} | {{v:ep11_stk}} | {{v:ep11_yen}} | {{v:ep11_yenbroad}} | {{v:ep11_dus2}} | {{v:ep11_djgb2}} |

The single weeks are mixed. The large yen rises since 2020 (the weeks to 28 February 2020, 2 August 2024 and 4 April 2025) all came with the US 2-year yield down 20 basis points or more. But in the week to 20 November 2026 the US yield fell {{v:ep11_dus2_abs}} basis points and the yen gained only {{v:ep11_yen_abs}}% against the dollar, and in the week to 20 March 2020 the yen fell {{v:ep8_yen_abs}}% against the dollar while the US yield fell {{v:ep8_dus2_abs}} basis points.

## The argument

What the data show: net of what US yields do, the yen's gain in a US sell-off dropped in the late 2010s, clearly against the broad basket and in the same direction against the advanced-economy one, and has stayed low since. Before that it was steady from 2010–11 to 2016–17 once the 2008 crash is set aside. The part through US yields has been positive throughout, except near zero in 2020–22. The dollar's own strength in 2020–22 made the yen's fall against the dollar look sudden, but the drop shows without the dollar.

The rival explanation, the carry trade, says the yen stopped being a haven because the US–Japan rate gap widened. It has support: taken alone across weeks since 2008, a wider gap goes with a smaller own gain ({{v:own_gap_only}} points per point of gap, standard error {{v:own_gap_only_se}}), and within 2013–19 the same holds ({{v:2013_19_within_gap}}, {{v:2013_19_within_gap_se}}). In 2018–19 the gap was {{v:y2018_gap}} points and the own gain {{v:y2018_own}}%.

But the gap does not track the drop. In 2020–21 the gap fell back to {{v:y2020_gap}} points and the own gain was the lowest of any two years ({{v:y2020_own}}%); in 2022–23 the gap was {{v:y2022_gap}} points and the gain {{v:y2022_own}}%. When a step after 2019 and the gap enter one regression on weeks from 2010, the step stays large ({{v:step10}}, standard error {{v:step10_se}}) and the gap's central effect is close to zero ({{v:step10_gap}}, {{v:step10_gap_se}}); from 2008, with the 2008 crash in the baseline, the step is {{v:step}}.

But the gap's interval reaches {{v:step10_gap_low}} per point. Times the gap's rise of {{v:gap_rise_1319_2326}} points from 2013–19 to 2023–26, that is {{v:gap_low_part}}, about {{v:gap_low_share}}% of the {{v:own_fall_1319_2326}}-point fall in the own gain. So the gap may account for part of the fall since 2023; it does not account for the drop in 2020–21, when it was narrow. The repatriation story cannot be tested on these flows.

A further rival is that sell-offs changed kind. Since 2020 about half of the weeks in which the Nasdaq fell also saw US yields rise, against about a third in 2008–19, and a linear control for yields may not fully absorb that. Split that way, the yen's gain against the basket in sell-offs with falling US yields was {{v:2023_26_yenbroad_ratefall}}% since 2023 against {{v:2015_19_yenbroad_ratefall}}% in 2015–19, about two-thirds of its earlier size: a smaller fall than the own-gain measure shows, in the same direction.

What is inferred, as a hypothesis: something changed in the late 2010s in how investors use the yen in a sell-off, other than the level of rates, such as a shift in how Japanese and foreign investors hold and hedge yen positions. The data here cannot identify it. Investors' positions in yen futures and the currency hedging of Japanese institutions would test it; neither is used here.

## Objections and replies

**"The change since 2013–19 could be noise."** The fall from {{v:2013_19_yenbroad_own}}% to {{v:2020_26_yenbroad_own}}% is {{v:own_change_2026_abs}} points with a standard error of {{v:own_change_2026_se}}, {{v:own_change_2026_z_abs}} standard errors. Every two-year block since 2018–19 is below every block from 2010–11 to 2016–17.

**"Taking out US yields removes part of what a haven is."** It does. The total gain against the basket fell too, from {{v:2013_19_yenbroad}}% to {{v:2020_26_yenbroad}}%. The split asks a narrower question: whether the yen still gains when US rates are not expected to fall.

**"The yen still jumps in a real crisis."** It rose {{v:ep9_yen_abs}}% against the dollar in the week to 2 August 2024 and {{v:ep10_yen_abs}}% in the week to 4 April 2025. Single weeks can still be large; the averages say they are rarer.

**"A tech-heavy index is the wrong measure of risk."** The VIX, which measures expected swings in the broader S&P 500, shows the same fall.

## Limits

- The split into an own part and a part through yields is an accounting within the week, not a causal estimate.
- The 5% scale extrapolates from mostly smaller falls: there were {{v:2013_19_n_falls5}} weeks with a Nasdaq fall of 5% or more in 2013–19 and {{v:2023_26_n_falls5}} since 2023. The measure is linear, so a 3% scale gives the same comparisons at three-fifths the size.
- The timing is poorly identified: a search over monthly break dates from 2014 to 2022 fits October 2016 best (residual sum of squares {{v:break_best_rss}}, against {{v:break_2020_rss}} for January 2020), and the data cannot tell a sharp break from a decline over several years.
- The baskets include the yen, which slightly understates the yen's moves against them.
- The H.10 rates are noon New York rates; stock and VIX figures are closing values.
- The flows cover reporting institutions only, are net, and do not show hedging.
- Positions in yen futures could not be downloaded from the regulator's site and are not used.
- None of this is a statement about where the yen will go.

## Sources

- Board of Governors of the Federal Reserve System, H.10 Foreign Exchange Rates and H.15 Selected Interest Rates, via the Federal Reserve Bank of St. Louis's archive ALFRED: [DEXJPUS](https://fred.stlouisfed.org/series/DEXJPUS), [DTWEXBGS](https://fred.stlouisfed.org/series/DTWEXBGS), [DTWEXAFEGS](https://fred.stlouisfed.org/series/DTWEXAFEGS), [DGS2](https://fred.stlouisfed.org/series/DGS2); also [DEXSZUS](https://fred.stlouisfed.org/series/DEXSZUS) and [DEXUSEU](https://fred.stlouisfed.org/series/DEXUSEU) in the downloadable tables.
- Nasdaq Composite index, [NASDAQCOM](https://fred.stlouisfed.org/series/NASDAQCOM), via ALFRED.
- Cboe Global Markets, [VIX index daily history](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv).
- Ministry of Finance, Japan, [JGB interest rates](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/index.htm), historical and current-month files.
- Ministry of Finance, Japan, [International Transactions in Securities](https://www.mof.go.jp/english/policy/international_policy/reference/itn_transactions_in_securities/index.htm), weekly, based on reports from designated major investors.
- Ministry of Finance, Japan, [International Investment Position of Japan (End of 2025)](https://www.mof.go.jp/english/policy/international_policy/reference/iip/e2025.htm).

All data files and the script that computes every figure are on the [data page](../../data/) and in `analysis/yen-safe-haven/`.

## Revision history

- 19 December 2026: first published.

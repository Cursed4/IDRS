---
title: Is the yen still a safe haven?
topic: Currencies
standfirst: Still, but a weaker one, and not because of interest rates. Set aside what US yields do in a sell-off, and the yen's own gain when US stocks fall has shrunk to about a quarter of its 2008–12 size. The wider gap between US and Japanese rates does not explain the decline.
summary: Net of the move in US yields, the yen gained {{v:2008_12_yenbroad_own}}% against a broad basket in a week when US stocks fell 5% in 2008–12, {{v:2013_19_yenbroad_own}}% in 2013–19 and {{v:2023_26_yenbroad_own}}% since 2023. The wider US–Japan rate gap does not account for the fall.
description: Weekly data from 1990 to 2026 on the yen against the dollar and two Federal Reserve currency baskets, US stocks, US and Japanese yields and Japanese investors' foreign purchases. The yen's own sell-off gain, net of US yields, has declined since 2008–12, and not with the rate gap.
claim: The yen's own gain in US sell-offs, net of what US yields do, has been lower in each period after 2008–12, and since 2023 is about half its 2013–19 size. The wider US–Japan rate gap does not explain the fall.
evidence: Against a broad basket, in a week when the Nasdaq falls 5%, net of the US 2-year yield's move: **{{v:2008_12_yenbroad_own}}%** in 2008–12, **{{v:2013_19_yenbroad_own}}%** in 2013–19, {{v:2020_22_yenbroad_own}}% in 2020–22, **{{v:2023_26_yenbroad_own}}%** since 2023. With a time trend allowed, each point of rate gap changes it by {{v:own_gap_with_trend}} ({{v:own_gap_with_trend_se}}).
objection: The rate gap and time rose together, so the trend may stand in for the gap; and the fall since 2013–19, {{v:own_change_abs}} points, is under two standard errors ({{v:own_change_se}}).
reply: In 2020–22 the gap ({{v:2020_22_gap_avg}} points) was barely wider than in 2013–19 ({{v:2013_19_gap_avg}}), yet the own gain had already fallen to {{v:2020_22_yenbroad_own}}%. The advanced-economy basket shows the same fall.
disproof: The yen's own sell-off gain against the broad basket over 2027–28 at {{v:own_line}}% or more, half way back to its 2013–19 size. If it is still {{v:2023_26_yenbroad_own}}%, the test fires about {{v:own_false_alarm}}% of the time; if back at {{v:2013_19_yenbroad_own}}%, about {{v:own_power}}%.
disproof_short: The yen's own sell-off gain against a broad basket, net of US yields, at {{v:own_line}}% or more over 2027–28 (since 2023: {{v:2023_26_yenbroad_own}}%).
questions: Does the yen still rise when stock markets fall? | Is the wider US–Japan rate gap why the yen stopped being a haven?
status: draft
published: 2026-12-19
run: 49
---

## The short answer

The yen still rises when US stocks fall, but by much less than it did, and the usual explanation for that does not fit. In a week when the Nasdaq Composite falls 5%, the yen gained {{v:2008_12_yenbroad}}% against the Federal Reserve's broad basket of currencies in 2008–12 and {{v:2013_19_yenbroad}}% in 2013–19, relative to a flat week. It gained {{v:2020_22_yenbroad}}% in 2020–22 and {{v:2023_26_yenbroad}}% since 2023.

Part of a yen gain in a sell-off comes through US yields: sell-offs usually bring lower US yields, and the yen rises when US yields fall. Taking that part out leaves the yen's own gain. That fell from {{v:2008_12_yenbroad_own}}% in 2008–12 to {{v:2013_19_yenbroad_own}}% in 2013–19, {{v:2020_22_yenbroad_own}}% in 2020–22 and {{v:2023_26_yenbroad_own}}% since 2023: {{v:own_keep_2008_12}}% of its 2008–12 size and {{v:own_keep_2023_26}}% of its 2013–19 size. The part through yields was small in 2020–22, the one period in which sell-offs did not bring lower US yields, and is back to {{v:2023_26_yenbroad_via}} since 2023.

The popular explanation is the rate gap: with US rates far above Japan's, the yen became a currency to borrow in, not to hide in. On these data the gap does not explain the decline. The yen's own gain fell between 2013–19 and 2020–22 with no change in the gap, and once a steady trend is allowed for, the gap adds nothing. A slow, steady decline is what the data show; why, they cannot say.

## Background

A safe-haven currency is one that gains value when riskier assets lose it. The yen's most dramatic test came in the 2008 crisis: in the week to 24 October 2008 the Nasdaq fell {{v:ep3_stk_abs}}% and the yen rose {{v:ep3_yen_abs}}% against the dollar.

Three explanations are usually given. Japan's residents own far more abroad than foreigners own in Japan (¥{{v:iip_net_2025_trn}} trillion more at the end of 2025, on the Ministry of Finance's count), so in a crisis they can sell foreign assets and bring the money home. Investors who borrow cheaply in yen to buy higher-yielding assets, the carry trade, buy yen back when they cut risk. And sell-offs that bring expectations of US rate cuts narrow the gap between US and Japanese rates and lift the yen.

The yen has since fallen far, from {{v:jpy_end2021}} yen per dollar at the end of 2021 to {{v:jpy_last}} in the week to {{v:end_week}}, a {{v:jpy_fall_since_2021_abs}}% fall in its dollar value. A long fall says nothing by itself about a haven, which is about what happens in the bad weeks. This piece looks at the bad weeks.

## Data and method

All series are weekly to the week to {{v:end_week}}, taking each series' last value in a week ending on Friday: {{v:n_weeks}} weeks from January 1990 for the yen, US stocks and yields; the euro from 1999; the baskets from 2006; Japanese flows from the week of {{v:flow_first_week}}.

- **Exchange rates**: the Federal Reserve Board's H.10 noon rates in New York for the yen against the US dollar, and its nominal broad and advanced-economy dollar indices, trade-weighted baskets that include the yen (FRED codes DEXJPUS, DTWEXBGS, DTWEXAFEGS, from ALFRED, the St. Louis Fed's archive). The yen's change against a basket is computed from its change against the dollar and the basket's. The baskets take the dollar's own moves out of the comparison.
- **US stocks**: the Nasdaq Composite (NASDAQCOM, via ALFRED), whose daily history in the file used runs back to 1971. Because it leans to technology shares, the Cboe VIX index, from Cboe's own file, is used as a check.
- **Yields**: the US 2-year Treasury yield (H.15, DGS2) and Japan's 2-year government bond yield from the Ministry of Finance's yield-curve file.
- **Flows**: the Ministry of Finance's weekly report of Japanese residents' net purchases of foreign equity and long-term debt securities, from the large financial institutions that must report.

**The measure.** A currency's sell-off gain is its change in a week in which the Nasdaq falls 5%, relative to a week in which it is flat. It comes from a regression of each week's per-cent change on the Nasdaq's change in which falls and rises have separate slopes, with robust standard errors; the gain is five times the slope on falls.

**The split.** The week's change in the US 2-year yield is added to the regression. The slope on falls then gives the yen's own gain; the rest, the yen's response to the yield times the yield's response to a sell-off, is the part through US yields. The two add up exactly to the total. Both the yen and yields react to the same news within the week, so the split is an accounting, not a measure of cause.

**The periods** do not overlap: 2008–12 (the financial and euro crises), 2013–19, 2020–22 (the pandemic and the start of the rate rises) and 2023 to December 2026. They hold {{v:2008_12_big}}, {{v:2013_19_big}}, {{v:2020_22_big}} and {{v:2023_26_big}} weeks with a Nasdaq fall of 3% or more.

## Findings

{{chart:rollown}}

**The yen's own gain has fallen period by period.** Net of US yields, against the broad basket: {{v:2008_12_yenbroad_own}}% ({{v:2008_12_yenbroad_own_se}}) in 2008–12, {{v:2013_19_yenbroad_own}}% ({{v:2013_19_yenbroad_own_se}}) in 2013–19, {{v:2020_22_yenbroad_own}}% ({{v:2020_22_yenbroad_own_se}}) in 2020–22 and {{v:2023_26_yenbroad_own}}% ({{v:2023_26_yenbroad_own_se}}) since 2023, standard errors in brackets.

Against the advanced-economy basket, which leaves out the managed renminbi and the emerging-market currencies that fall in sell-offs, the figures are {{v:2008_12_yenafe_own}}%, {{v:2013_19_yenafe_own}}%, {{v:2020_22_yenafe_own}}% and {{v:2023_26_yenafe_own}}%. Over rolling three-year windows, {{v:rown_pre_share_above_post_max}}% of the windows ending 2009–19 were above the highest window ending since 2023.

| Period | Yen/$ | Yen/basket | Net of yields | Through yields | Dollar's own gain | Rate gap |
|---|---:|---:|---:|---:|---:|---:|
| 2008–12 | {{v:2008_12_yen}} | {{v:2008_12_yenbroad}} | {{v:2008_12_yenbroad_own}} | {{v:2008_12_yenbroad_via}} | {{v:2008_12_dollar}} | {{v:2008_12_gap_avg}} |
| 2013–19 | {{v:2013_19_yen}} | {{v:2013_19_yenbroad}} | {{v:2013_19_yenbroad_own}} | {{v:2013_19_yenbroad_via}} | {{v:2013_19_dollar}} | {{v:2013_19_gap_avg}} |
| 2020–22 | {{v:2020_22_yen}} | {{v:2020_22_yenbroad}} | {{v:2020_22_yenbroad_own}} | {{v:2020_22_yenbroad_via}} | {{v:2020_22_dollar}} | {{v:2020_22_gap_avg}} |
| 2023–26 | {{v:2023_26_yen}} | {{v:2023_26_yenbroad}} | {{v:2023_26_yenbroad_own}} | {{v:2023_26_yenbroad_via}} | {{v:2023_26_dollar}} | {{v:2023_26_gap_avg}} |

*Change in a week with a 5% Nasdaq fall, relative to a flat week, per cent; "net of yields" and "through yields" split the yen's gain against the basket; the dollar's own gain is against the same basket. The rate gap is the average US less Japanese 2-year yield, percentage points.*

**The dollar's own swings explain the bilateral rate, not the decline.** Against the dollar the yen's sell-off gain swung from {{v:2013_19_yen}}% in 2013–19 to {{v:2020_22_yen}}% in 2020–22, a larger swing than against the basket, because the dollar itself gained {{v:2020_22_dollar}}% in a 2020–22 sell-off against {{v:2013_19_dollar}}% in 2013–19. Since 2023 the dollar's own gain is back to {{v:2023_26_dollar}}%. The decline in the yen's own gain shows against the baskets, which remove the dollar.

{{chart:yields}}

**The part through US yields comes and goes.** A 5% Nasdaq fall brought a fall in the US 2-year yield of {{v:2008_12_yfall_abs}} basis points in 2008–12, {{v:2013_19_yfall_abs}} in 2013–19 and {{v:2023_26_yfall_abs}} since 2023, but only {{v:2020_22_yfall_abs}} in 2020–22, when sell-offs often came with rising yields. That is why the part through yields almost vanished in 2020–22 ({{v:2020_22_yenbroad_via}}) and came back afterwards ({{v:2023_26_yenbroad_via}}). It explains the depth of the 2020–22 trough, not the decline across periods.

{{chart:flows}}

**Japanese flows cannot settle the repatriation story.** In 2015–19 Japanese residents' net purchases of foreign securities were {{v:flow_2015_19_flat}} billion yen in a flat week and {{v:flow_2015_19_in_fall}} billion in a week with a 5% Nasdaq fall; since 2020, {{v:flow_2020_26_flat}} and {{v:flow_2020_26_in_fall}} billion. The difference between the two periods' pull-backs, {{v:flow_diff}} billion, has a standard error of {{v:flow_diff_se}}, so the data cannot tell whether the pull-back grew or vanished. In 2008–12, the yen's strongest years against the basket, purchases in a sell-off week were {{v:flow_2008_12_selloff_abs}} billion yen higher than in a flat week, not lower.

**The largest sell-offs.** The ten worst weeks for the Nasdaq since 2008, and the week to 2 August 2024, when a sharp yen rise came with a smaller fall in stocks. Weekly per-cent changes, and changes in 2-year yields in basis points:

| Week to | Nasdaq | Yen/$ | Yen/basket | US 2y | Japan 2y |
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

What the data show: net of what US yields do, the yen's gain in a US sell-off has been lower in each period after 2008–12, against both baskets, with its low in 2020–22. The part that comes through US yields was steady except in 2020–22. The dollar's own strength in 2020–22 made the yen's fall against the dollar look sudden, but the decline shows without the dollar.

The rival explanation, the carry trade, says the yen stopped being a haven because the US–Japan rate gap widened. Taken alone, a wider gap does go with a smaller own gain: {{v:own_gap_only}} points per point of gap ({{v:own_gap_only_se}}) across weeks since 2008. But the gap and time rose together. With a steady trend in the regression as well, the gap's effect is {{v:own_gap_with_trend}} ({{v:own_gap_with_trend_se}}) and the trend is {{v:own_trend}} points a year ({{v:own_trend_se}}).

The sharpest single test points the same way: from 2013–19 to 2020–22 the gap barely moved ({{v:2013_19_gap_avg}} to {{v:2020_22_gap_avg}} points) while the own gain fell from {{v:2013_19_yenbroad_own}}% to {{v:2020_22_yenbroad_own}}%. The repatriation story cannot be tested on these flows.

What is inferred, as a hypothesis: the yen's haven role is eroding slowly for a reason that is not the rate regime, such as a gradual change in how Japanese and foreign investors hold and hedge yen positions. The data here cannot identify that reason. Investors' positions in yen futures and the currency hedging of Japanese institutions would test it; neither is used here.

## Objections and replies

**"The fall since 2013–19 is not statistically significant."** It is {{v:own_change_abs}} points with a standard error of {{v:own_change_se}}, so a 95% interval runs from {{v:own_ci_low}} to {{v:own_ci_high}} points: from a fall of over a point to about no change. The fall since 2008–12 is larger and clearer, and both baskets show the same order of periods.

**"A trend is not an explanation."** Agreed. The claim is that the gap is not the explanation; the trend is what is left once the gap is tested, and the hypothesis above is offered only as a hypothesis.

**"The yen still jumps in a real crisis."** It rose {{v:ep9_yen_abs}}% against the dollar in the week to 2 August 2024 and {{v:ep10_yen_abs}}% in the week to 4 April 2025. Single weeks can still be large; the averages say they are now rarer.

**"A tech-heavy index is the wrong measure of risk."** With the VIX, which measures expected swings in the broader S&P 500, the yen's gain against the dollar in a week when the VIX rises 10 points fell from {{v:2013_19_yen_vix}}% in 2013–19 to {{v:2020_26_yen_vix}}% since 2020.

## Limits

- The split into an own part and a part through yields is an accounting within the week, not a causal estimate.
- The periods are short: {{v:2023_26_big}} weeks with a Nasdaq fall of 3% or more since 2023.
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

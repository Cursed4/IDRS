---
title: Is the yen still a safe haven?
topic: Currencies
standfirst: Yes, but a weaker one. Set aside what US yields do in a sell-off, and the yen's own gain when US stocks fall is two-fifths to a half of its 2013–19 size. The drop most likely began between mid-2016 and early 2018. The wider US–Japan rate gap rose at the same time and cannot be ruled out as part of the story, but on its own it fits the data less well than a one-off shift.
summary: Net of the move in US yields, the yen gained {{v:own_13_16}}% against a broad basket in a week when US stocks fell 5% from January 2013 to September 2016, and {{v:2020_26_yenbroad_own}}% since 2020. A one-off shift around 2016–17 fits better than the wider rate gap.
description: Weekly data from 1990 to 2026 on the yen against the dollar and two Federal Reserve currency baskets, US stocks, US and Japanese yields and Japanese investors' foreign purchases. Net of US yields, the yen's own sell-off gain dropped around 2016–17 and has stayed lower; the wider rate gap is not needed to explain it.
claim: Net of what US yields do, the yen's own gain in US sell-offs dropped, most likely between mid-2016 and early 2018, and has stayed at two-fifths to a half of its 2013–19 size. A one-off shift fits the data better than the wider US–Japan rate gap, though the two cannot be fully separated.
evidence: Against a broad basket, in a week when the Nasdaq falls 5%: **{{v:own_13_16}}%** from 2013 to September 2016, **{{v:own_16_19}}%** from then to 2019, **{{v:2020_26_yenbroad_own}}%** since 2020. Allowing for the rate gap, the drop at October 2016 is **{{v:two_step16}}** points (standard error {{v:two_step16_se}}); a wider gap went with a slightly larger gain, {{v:two_step_gap}} ({{v:two_step_gap_se}}).
objection: Within 2013–19 a wider gap did go with a smaller gain ({{v:2013_19_within_gap}} per point, standard error {{v:2013_19_within_gap_se}}). Applied to the gap's rise of {{v:gap_rise_1319_2326}} points since then, that slope predicts a fall of {{v:objection_part}}, more than the whole fall since 2023.
reply: With separate sell-off slopes for each period the gap's slope is {{v:within_gap}} ({{v:within_gap_se}}), and the gain was lowest in 2020–21, when the gap was narrow. The gap may still explain part of the fall since 2023.
disproof: The yen's own sell-off gain against the broad basket at {{v:own_line}}% or more over 2027–29, halfway back to its 2013–19 size. In simulations that happens by chance {{v:own_false_alarm}}% to {{v:own_false_alarm26_high}}% of the time if nothing changes, and {{v:own_power26}}% to {{v:own_power}}% of the time if the 2013–19 haven returns.
disproof_short: The yen's own sell-off gain against a broad basket, net of US yields, at {{v:own_line}}% or more over 2027–29 (since 2020: {{v:2020_26_yenbroad_own}}%).
questions: Does the yen still rise when stock markets fall? | Is the wider US–Japan rate gap why the yen stopped being a haven?
status: draft
published: 2026-12-19
run: 49
---

## The short answer

Yes, but a weaker one. In a week when the Nasdaq Composite falls 5%, the yen gained {{v:2013_19_yenbroad_abs}}% against the Federal Reserve's broad basket of currencies in 2013–19, relative to a flat week. Since 2020 it has gained {{v:2020_26_yenbroad_abs}}%.

Part of any yen gain in a sell-off comes through US yields: sell-offs usually bring lower US yields, and the yen rises when US yields fall. Holding that week's yield move constant leaves the yen's own gain. It was {{v:2013_19_yenbroad_own}}% in 2013–19 and {{v:2020_26_yenbroad_own}}% since 2020, {{v:own_keep_2020_26}}% of its earlier size and {{v:own_change_2026_z_abs}} standard errors lower.

Measured since 2023 against 2013–19, the share is {{v:own_keep_2023_26}}% on this measure and {{v:own_gapctl_keep}}% with the US–Japan gap as the control instead; the total gain in sell-offs with falling US yields only, which includes the part through yields, is {{v:kind13_keep}}%. Since 2023 alone the own gain is {{v:2023_26_yenbroad_own}}%, {{v:own_change_z_abs}} standard errors below 2013–19, so the lack of recovery is the less certain half of the finding.

The drop came earlier than 2020. A search over break dates fits October 2016 best; on a standard likelihood-ratio band any month from {{v:break_lr_first}} to {{v:break_lr_last}} fits about as well, and a break as late as January 2020 cannot be firmly rejected. The own gain was {{v:own_13_16}}% (standard error {{v:own_13_16_se}}) from January 2013 to September 2016 and {{v:own_16_19}}% ({{v:own_16_19_se}}) from October 2016 to 2019.

The popular explanation is the rate gap: with US rates far above Japan's, the yen became a currency to borrow in, not to hide in. The gap did widen across the break, from an average of {{v:gap_avg_13_16}} points (January 2013 to September 2016) to {{v:gap_avg_16_19}} (October 2016 to 2019), but a one-off shift fits better (residual sum of squares {{v:break_best_rss}} against {{v:rss_gap_only}} with the gap alone).

In one regression on weeks from 2010 with a step (a one-off shift) in October 2016, another in January 2020 and the gap, the 2016 step is {{v:two_step16}} points (standard error {{v:two_step16_se}}), the 2020 step {{v:two_step20}} ({{v:two_step20_se}}) and a point of gap {{v:two_step_gap}} ({{v:two_step_gap_se}}). Without such a step the gap can claim up to about {{v:g3_alone_share}}% of the fall since 2023, so the two cannot be fully separated. Why the drop happened, the data here cannot say.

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

**The measure.** A currency's sell-off gain is its change in a week in which the Nasdaq falls 5%, relative to a week in which it is flat. It comes from a regression of each week's per-cent change on the Nasdaq's change in which falls and rises have separate slopes, with robust standard errors; the gain is minus five times the slope on falls (a fall is a negative change). Weeks with no Japanese yield on file, are left out together with the week after each; since 2008 that removes two weeks, both in May 2019.

**The split.** The week's change in the US 2-year yield is added to the regression. The slope on falls then gives the yen's own gain; the yen's response to the yield times the yield's response to a sell-off is the part through US yields. The two add up exactly to the total. Both the yen and yields react to the same news within the week, so the split is an accounting, not a measure of cause, and holding the yield constant removes one of the ways a haven works. It isolates the part of the yen's gain that is not simply a bet on lower US rates.

**The periods** do not overlap: 2008–12 (the financial and euro crises), 2013–19, 2020–22 (the pandemic and the start of the rate rises) and 2023 to December 2026, with two-year blocks for the timing.

## Findings

{{chart:parts}}

**The yen's own gain is much lower after 2019: clearly against the broad basket, less surely against the advanced-economy one.** Net of US yields, against the broad basket: {{v:2008_12_yenbroad_own}}% in 2008–12, {{v:2013_19_yenbroad_own}}% ({{v:2013_19_yenbroad_own_se}}) in 2013–19, {{v:2020_22_yenbroad_own}}% ({{v:2020_22_yenbroad_own_se}}) in 2020–22 and {{v:2023_26_yenbroad_own}}% ({{v:2023_26_yenbroad_own_se}}) since 2023, standard errors in brackets. The 2008–12 figure rests on the crash of late 2008; without September to December 2008 it is {{v:2008_12_x08_own}}%, about the same as 2013–19.

Against the advanced-economy basket, which leaves out the managed renminbi and the emerging-market currencies that fall in sell-offs, the figures are {{v:2008_12_yenafe_own}}%, {{v:2013_19_yenafe_own}}%, {{v:2020_22_yenafe_own}}% and {{v:2023_26_yenafe_own}}%: {{v:2020_26_yenafe_own}}% (standard error {{v:2020_26_yenafe_own_se}}) over 2020–26 as a whole: from 2013–19 a change of {{v:afe_change}} points with a standard error of {{v:afe_change_se}}, the same direction but less sure.

With the change in the US–Japan gap as the control instead of the US yield, the own gain is {{v:2013_19_own_gapctl}}% in 2013–19 and {{v:2023_26_own_gapctl}}% since 2023, {{v:own_gapctl_keep}}% of the earlier size. With the VIX in place of the Nasdaq, the yen's gain against the basket in a week when the VIX rises 10 points fell from {{v:2013_19_yenbroad_vix}}% in 2013–19 to {{v:2020_26_yenbroad_vix}}% since 2020. Net of US yields the VIX version falls from {{v:2013_19_yenbroad_vix_own}}% to {{v:2020_26_yenbroad_vix_own}}%.

*Change in a week with a 5% Nasdaq fall, relative to a flat week, per cent. Basket is the yen against the broad basket; Net and Via yields split it exactly before rounding (2023–26: {{v:2023_26_own4}} and {{v:2023_26_via4}}, total {{v:2023_26_tot4}}). Dollar is the change in the Federal Reserve's broad dollar index itself in the same kind of week. Yen/$ is not exactly Basket less Dollar, because the changes compound, which matters in large weeks. Gap is the average US less Japanese 2-year yield, percentage points.*

| Period | Yen/$ | Basket | Net | Via yields | Dollar | Gap |
|---|---:|---:|---:|---:|---:|---:|
| 2008–12 | {{v:2008_12_yen}} | {{v:2008_12_yenbroad}} | {{v:2008_12_yenbroad_own}} | {{v:2008_12_yenbroad_via}} | {{v:2008_12_dollar}} | {{v:2008_12_gap_avg}} |
| 2013–19 | {{v:2013_19_yen}} | {{v:2013_19_yenbroad}} | {{v:2013_19_yenbroad_own}} | {{v:2013_19_yenbroad_via}} | {{v:2013_19_dollar}} | {{v:2013_19_gap_avg}} |
| 2020–22 | {{v:2020_22_yen}} | {{v:2020_22_yenbroad}} | {{v:2020_22_yenbroad_own}} | {{v:2020_22_yenbroad_via}} | {{v:2020_22_dollar}} | {{v:2020_22_gap_avg}} |
| 2023–26 | {{v:2023_26_yen}} | {{v:2023_26_yenbroad}} | {{v:2023_26_yenbroad_own}} | {{v:2023_26_yenbroad_via}} | {{v:2023_26_dollar}} | {{v:2023_26_gap_avg}} |
| 2020–26, all | {{v:2020_26_yen}} | {{v:2020_26_yenbroad}} | {{v:2020_26_yenbroad_own}} | {{v:2020_26_yenbroad_via}} | {{v:2020_26_dollar}} | {{v:2020_26_gap_avg}} |

**The dollar's own swings explain the bilateral rate, not the drop.** Against the dollar the yen's sell-off gain swung from {{v:2013_19_yen}}% in 2013–19 to {{v:2020_22_yen}}% in 2020–22, more than against the basket, because the dollar itself gained {{v:2020_22_dollar}}% in a 2020–22 sell-off against {{v:2013_19_dollar}}% in 2013–19. Since 2023 the dollar's own gain is back to {{v:2023_26_dollar}}%. The drop in the yen's own gain shows against the baskets, which remove the dollar.

{{chart:yields}}

**The part through US yields was positive in every period, and near zero only in 2020–22.** A 5% Nasdaq fall brought a fall in the US 2-year yield of {{v:2008_12_yfall_abs}} basis points in 2008–12, {{v:2013_19_yfall_abs}} in 2013–19 and {{v:2023_26_yfall_abs}} since 2023, but only {{v:2020_22_yfall_abs}} (standard error {{v:2020_22_yfall_se}}) in 2020–22, when sell-offs often came with rising yields. So the part through yields was {{v:2020_22_yenbroad_via}}% in 2020–22 and {{v:2023_26_yenbroad_via}}% since 2023. It deepened the 2020–22 trough; it does not explain why the own gain stayed low afterwards.

{{chart:flows}}

**Japanese flows cannot settle the repatriation story.** In 2013–19 Japanese residents' net purchases of foreign securities were {{v:flow_2013_19_flat}} billion yen in a flat week and {{v:flow_2013_19_in_fall}} billion in a week with a 5% Nasdaq fall; since 2020, {{v:flow_2020_26_flat}} and {{v:flow_2020_26_in_fall}} billion. The sell-off effect was {{v:flow_2013_19_selloff}} billion (standard error {{v:flow_2013_19_selloff_se}}) in 2013–19 and {{v:flow_2020_26_selloff}} billion ({{v:flow_2020_26_selloff_se}}) since 2020; the change, {{v:flow_diff}} billion, has a standard error of {{v:flow_diff_se}}, so the data cannot tell whether Japanese investors pull back more or less than before. In 2008–12 purchases in a sell-off week were {{v:flow_2008_12_selloff_abs}} billion yen higher than in a flat week (standard error {{v:flow_2008_12_selloff_se}}), not lower.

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

What the data show: net of what US yields do, the yen's gain in a US sell-off dropped around 2016–17, clearly against the broad basket and in the same direction against the advanced-economy one, and has stayed lower since. The two-year blocks put the drop after 2016–17 because that block mixes the large gains of early 2016 with smaller ones after. The part through US yields has been positive throughout, near zero in 2020–22.

The baseline leans on one episode. Without the weeks from August 2015 to February 2016, which carry much of the 2013–19 estimate, the 2013–19 own gain is {{v:own1319x}}% (standard error {{v:own1319x_se}}), and its fall to 2020–26 is {{v:own1319x_change}} points ({{v:own1319x_change_se}}), {{v:own1319x_z_abs}} standard errors: same direction, much less sure.

The rival explanation, the carry trade, says the yen stopped being a haven because the US–Japan rate gap widened, so that investors who borrow in yen no longer need to buy it back in a sell-off. It has support: taken alone across weeks since 2010, a wider gap goes with a smaller own gain ({{v:gap10_only}} points per point of gap, standard error {{v:gap10_only_se}}), and within 2013–19 the same holds ({{v:2013_19_within_gap}}, {{v:2013_19_within_gap_se}}). Applied to the gap's rise of {{v:gap_rise_1319_2326}} points from 2013–19 to 2023–26, the first slope gives {{v:g3_alone_part}}, about {{v:g3_alone_share}}% of the {{v:own_fall_1319_2326}}-point fall in the own gain.

But the gap does not track the timing well. It rose with the drop, from {{v:gap_avg_13_16}} to {{v:gap_avg_16_19}} points across October 2016, yet in 2020–21 the gap fell back to {{v:y2020_gap}} points and the own gain was the lowest of any two years ({{v:y2020_own}}%; {{v:y2020x_own}}% without February to April 2020).

With separate sell-off slopes for each period, a point of gap moves the own gain by {{v:within_gap}} ({{v:within_gap_se}}). With the two steps in the regression its effect is {{v:two_step_gap}} ({{v:two_step_gap_se}}), and {{v:two_step_gap_x2021}} ({{v:two_step_gap_x2021_se}}) without 2020–21.

The gap cannot be ruled out for the years since 2023. With a single step in January 2020 its estimate is {{v:g3_step10}} per point (standard error {{v:g3_step10_se}}), so the low end of its 95% range is {{v:g3_step10_low}}; applied to the gap's rise of {{v:gap_rise_1319_2326}} points that is {{v:g3_step10_low_part}}, about {{v:g3_step10_low_share}}% of the fall. With separate slopes by period the low end is {{v:g3_within_low}}, which gives {{v:g3_within_low_part}} ({{v:g3_within_low_share}}%). So the gap may account for anything from none to most of the fall since 2023; it does not account for the drop of 2016–17 or for 2020–21.

A second test follows: if the gap narrows by a point or more in 2027–29 and the own gain rises with it, the carry reading gains ground. The repatriation story cannot be tested on these flows.

A further rival is that sell-offs changed kind. In 2013–19, US yields rose in {{v:2013_19_share_raterise}}% of the weeks in which the Nasdaq fell; since 2023, in {{v:2023_26_share_raterise}}%. A linear control for yields may not fully absorb that. Split that way, the yen's gain against the basket in sell-offs with falling US yields was {{v:2013_19_yenbroad_ratefall}}% in 2013–19 and {{v:2023_26_yenbroad_ratefall}}% since 2023, {{v:kind13_keep}}% of its earlier size (a change of {{v:kind13_change}} points, standard error {{v:kind13_change_se}}); in sell-offs with rising yields it was {{v:2013_19_yenbroad_raterise}}% and {{v:2023_26_yenbroad_raterise}}%. On this split the fall is smaller and less certain, though in the same direction.

What is inferred, as a hypothesis: something changed around 2016–17 in how investors use the yen in a sell-off. One candidate is dated: the Bank of Japan began controlling Japanese bond yields on 21 September 2016, just before the best-fitting break (October 2016), which changed what holding yen assets meant for Japanese and foreign investors. Another is a shift in how they hedge yen positions. The data here cannot identify it. Investors' positions in yen futures and the currency hedging of Japanese institutions would test it; neither is used here.

## Objections and replies

**"The change since 2013–19 could be noise."** The fall from {{v:2013_19_yenbroad_own}}% to {{v:2020_26_yenbroad_own}}% is {{v:own_change_2026_abs}} points with a standard error of {{v:own_change_2026_se}}, {{v:own_change_2026_z_abs}} standard errors. Every two-year block since 2018–19 is below every block from 2010–11 to 2016–17. Since 2023 alone the fall is {{v:own_change_abs}} points ({{v:own_change_se}}), {{v:own_change_z_abs}} standard errors.

**"Taking out US yields removes part of what a haven is."** It does. The total gain against the basket fell too, from {{v:2013_19_yenbroad}}% to {{v:2020_26_yenbroad}}%. The split asks a narrower question: whether the yen still gains when US rates are not expected to fall.

**"The yen still jumps in a real crisis."** It rose {{v:ep9_yen_abs}}% against the dollar in the week to 2 August 2024 and {{v:ep10_yen_abs}}% in the week to 4 April 2025. Single weeks can still be large; the averages say they are rarer.

**"A tech-heavy index is the wrong measure of risk."** The VIX, which measures expected swings in the broader S&P 500, shows the same fall, net of US yields as well as in total.

## Limits

- The split into an own part and a part through yields is an accounting within the week, not a causal estimate.
- The 5% scale extrapolates from mostly smaller falls: there were {{v:2013_19_n_falls5}} weeks with a Nasdaq fall of 5% or more in 2013–19 and {{v:2023_26_n_falls5}} since 2023. The measure is linear, so a 3% scale gives the same comparisons at three-fifths the size.
- Of the {{v:own_windows_since2020}} three-year windows wholly after 2019, {{v:own_windows_above}}% were at or above the test's line (highest {{v:own_windows_max}}%); the test therefore uses all of 2027–29 as one window, not the best stretch within it.
- The test's power assumes the 2013–19 figure; without August 2015 to February 2016 in that baseline it falls to {{v:own_power_x}}% (8-week blocks), so the test is weak in that direction.
- The test's error rates depend on how the simulation keeps clusters of sell-off weeks together: {{v:own_false_alarm}}% to {{v:own_false_alarm23}}% false alarms and {{v:own_power}}% power with 8-week blocks, {{v:own_false_alarm26_low}}% to {{v:own_false_alarm26_high}}% and {{v:own_power26}}% with 26-week blocks.
- The timing rests on a search over monthly break dates from 2014 to 2022, which fits October 2016 best (residual sum of squares {{v:break_best_rss}}, against {{v:break_2020_rss}} for January 2020), with {{v:break_near_n}} of the 12 months from {{v:break_near_first}} to {{v:break_near_last}} within 2 units of the best and a likelihood-ratio band from {{v:break_lr_first}} to {{v:break_lr_last}} (January 2020: {{v:break_lr_2020}}, above the band); the data cannot tell a sharp break from a decline over a few years.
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
- Bank of Japan, [New Framework for Strengthening Monetary Easing: QQE with Yield Curve Control](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2016/k160921a.pdf), 21 September 2016.
- Ministry of Finance, Japan, [International Investment Position of Japan (End of 2025)](https://www.mof.go.jp/english/policy/international_policy/reference/iip/e2025.htm).

All data files and the script that computes every figure are on the [data page](../../data/) and in `analysis/yen-safe-haven/`.

## Revision history

- 19 December 2026: first published.

---
title: Is the yen still a safe haven?
topic: Currencies
standfirst: Since 2020 the yen has stopped gaining on the dollar when US stocks fall. So has the Swiss franc, and Japanese investors still pull back from foreign securities in sell-offs as much as before. The change looks like the dollar's, not Japan's.
summary: From 2015 to 2019 the yen gained {{v:2015_19_yen}}% on the dollar in a week when US stocks fell 10%; since 2020 it has averaged {{v:2020_26_yen}}%. The Swiss franc lost almost as much, and the drop in Japanese investors' foreign purchases in sell-off weeks has not shrunk.
description: Weekly data from 1990 to 2026 on the yen, the Swiss franc, the euro, US stocks, the US–Japan rate gap and Japanese investors' foreign purchases. The yen no longer rises against the dollar in US sell-offs, but neither does the franc: the change is mostly in the dollar.
claim: The yen no longer gains on the dollar when US stocks fall, but the change since 2020 is mostly in the dollar, not in Japan. The Swiss franc lost its gain as well, and the dollar now also rises against the euro in sell-offs.
evidence: In a week when the Nasdaq falls 10%, the yen gained **{{v:2015_19_yen}}%** on the dollar in 2015–19 and **{{v:2020_26_yen}}%** since 2020; the franc **{{v:2015_19_chf}}%** and **{{v:2020_26_chf}}%**; the euro {{v:2015_19_eur}}% and {{v:2020_26_eur}}%. Against the euro the yen still gains **{{v:2020_26_yeneur}}%**.
objection: The yen and the franc are both low-interest currencies, and US rates have risen far above theirs. A wide rate gap could stop any low-yielder from rising in a sell-off, with no change in the dollar.
reply: Each point of US–Japan gap lowers the yen's sell-off gain by {{v:carry_all_per_point_abs}} points, so the gap's {{v:carry_gap_rise}}-point rise accounts for {{v:carry_implied_abs}} of the {{v:yen_change_1519_2026_abs}}-point fall; and in 2020–21, with the gap at {{v:2020_21_gap_avg}} points, the gain had already gone.
disproof: Over 2027–28, the franc and the euro returning to their 2015–19 sell-off gains against the dollar ({{v:2015_19_chf}}% and {{v:2015_19_eur}}% or more per 10% Nasdaq fall) while the yen's stays below +0.5%: the change would then be Japan's.
disproof_short: The franc and the euro regaining their 2015–19 sell-off gains against the dollar in 2027–28 while the yen's stays below +0.5%.
questions: Does the yen still rise when stock markets fall? | Did Japanese investors stop bringing money home in a crisis?
status: draft
published: 2026-12-19
run: 49
---

## The short answer

For most of the 2010s the yen was the textbook safe haven: in a week when US stocks fell, it rose against the dollar. From February 2015 to December 2019 it gained {{v:2015_19_yen}}% on average in a week in which the Nasdaq Composite fell 10%. Since January 2020 the same figure is {{v:2020_26_yen}}%. In every three-year window ending since January 2023 the yen's sell-off gain has been between {{v:roll_post_min_yen}}% and {{v:roll_post_max_yen}}%; in the windows ending from 2008 to 2019 it was above 1% {{v:roll_0819_share_above1}}% of the time.

So, measured against the dollar, the yen is no longer a haven. But the usual explanations for that are about Japan: that its rates are too low, that its investors no longer bring money home in a crisis. The data point the other way. The Swiss franc, the other classic haven, lost its sell-off gain against the dollar too, from {{v:2015_19_chf}}% to {{v:2020_26_chf}}%. The euro, which is no haven, used to gain a little on the dollar in sell-offs ({{v:2015_19_eur}}% in 2015–19) and now loses ({{v:2020_26_eur}}%). Against the euro the yen still gains, {{v:2020_26_yeneur}}% per 10% fall. And Japanese investors cut their purchases of foreign securities in sell-off weeks by as much as before, or more.

My reading, which is a hypothesis: what changed is mostly the dollar, which now holds its value in US sell-offs against nearly everything, rather than the yen.

## Background

A safe-haven currency is one that gains value when riskier assets lose it. The yen earned the name in the 2008 crisis: in the week to 24 October 2008 the Nasdaq fell {{v:ep3_stk_abs}}% and the yen rose {{v:ep3_yen_abs}}% against the dollar. Three explanations are usually given. Japan's residents own far more abroad than foreigners own in Japan (¥{{v:iip_net_2025_trn}} trillion more at the end of 2025, on the Ministry of Finance's count), so in a crisis they can sell foreign assets and buy yen to bring the money home. Investors who borrowed cheaply in yen to buy higher-yielding assets (the carry trade) buy yen back when they cut risk. And sell-offs used to bring expectations of US rate cuts, which narrow the gap between US and Japanese rates and so lift the yen.

The yen has since fallen far: from {{v:jpy_end2021}} yen per dollar at the end of 2021 to {{v:jpy_last}} in the week to {{v:end_week}}, a {{v:jpy_fall_since_2021_abs}}% fall in its dollar value. A fall over years says nothing by itself about a haven, which is about what happens in the bad weeks. This piece looks at the bad weeks.

## Data and method

All series are weekly, from January 1990 to the week to {{v:end_week}}, taking each series' last value in a week ending on Friday ({{v:n_weeks}} weeks).

- **Exchange rates**: the Federal Reserve Board's H.10 noon buying rates in New York for the yen, the Swiss franc and the euro against the US dollar (FRED codes DEXJPUS, DEXSZUS, DEXUSEU, from ALFRED, the St. Louis Fed's archive). The yen against the euro is computed from the first and third.
- **US stocks**: the Nasdaq Composite (NASDAQCOM, via ALFRED), used because ALFRED returned no data for the S&P 500 on 19 December 2026. The Cboe VIX index, from Cboe's own file, is used as a check.
- **Rates**: the US 2-year Treasury yield (H.15, DGS2) less Japan's 2-year government bond yield from the Ministry of Finance's yield-curve file.
- **Flows**: the Ministry of Finance's weekly report of Japanese residents' net purchases of foreign equity and long-term debt securities, from the major financial institutions that must report (from the week of {{v:flow_first_week}}).

The measure throughout is a currency's **sell-off gain**: its average per-cent change against the dollar in a week when the Nasdaq falls 10%, from a regression of weekly changes on the Nasdaq's weekly change (minus ten times the slope), with robust standard errors. A positive number means the currency rises in a sell-off. The main comparison is February 2015 to December 2019 against January 2020 to December 2026, because the Swiss National Bank held the franc at 1.20 per euro from September 2011 to January 2015, which tied the franc to the euro.

## Findings

{{chart:measures}}

**The yen's sell-off gain against the dollar has gone.** It fell from {{v:2015_19_yen}}% (standard error {{v:2015_19_yen_se}}) to {{v:2020_26_yen}}% ({{v:2020_26_yen_se}}); the difference is {{v:z_yen_2015_19_abs}} standard errors. Using the VIX instead of stocks gives the same answer: the yen's average gain in a week when the VIX rises 10 points fell from {{v:2015_19_yen_vix}}% to {{v:2020_26_yen_vix}}%.

**The franc lost about as much, and the euro turned from a small gain to a loss.** The franc went from {{v:2015_19_chf}}% to {{v:2020_26_chf}}% ({{v:z_chf_2015_19_abs}} standard errors), a fall of {{v:chf_change_1519_2026_abs}} points against the yen's {{v:yen_change_1519_2026_abs}}. The euro's went from {{v:2015_19_eur}}% to {{v:2020_26_eur}}%, {{v:eur_change_1519_2026_abs}} points lower. Measured against the euro rather than the dollar, the yen's sell-off gain fell only {{v:yeneur_change_1519_2026_abs}} points, from {{v:2015_19_yeneur}}% to {{v:2020_26_yeneur}}%, and is still positive. Most of what the yen lost against the dollar, the euro lost too.

{{chart:rates}}

**The rate gap explains part of the old haven, and moved the wrong way in 2022–24.** In 2015–19 a 10% stock fall came with a fall of {{v:2015_19_gap_fall_abs}} basis points in the US–Japan 2-year gap, and the yen rose about {{v:2015_19_yen_per_point_abs}}% for each point the gap narrowed, so {{v:2015_19_rate}} of the yen's {{v:2015_19_yen}}% came through rates. In 2022–24, when sell-offs came with rising US yields, a 10% fall came with a rise of {{v:2022_24_gap_fall_abs}} basis points in the gap, and the rate channel subtracted {{v:2022_24_rate_abs}} points. In 2025–26 the gap narrowed in sell-offs again ({{v:2025_26_gap_fall}} basis points per 10% fall), but the yen gained only {{v:2025_26_yen}}% ({{v:2025_26_yen_se}}).

{{chart:flows}}

**Japanese investors still pull back from foreign securities in sell-offs.** In 2015–19, net purchases of foreign securities in a week when the Nasdaq fell 10% were {{v:flow_2015_19_per_fall_abs}} billion yen below the average week (standard error {{v:flow_2015_19_per_fall_se}}). Since 2020 they are {{v:flow_2020_26_per_fall_abs}} billion below ({{v:flow_2020_26_per_fall_se}}). What did change is the average week: net purchases fell from {{v:flow_2015_19_mean}} billion yen to {{v:flow_2020_26_mean}} billion.

**The largest sell-offs.** The ten worst weeks for the Nasdaq since 2008 show the same shift, less cleanly. The yen rose in all {{v:eps_pre_n}} before 2020 and in {{v:eps_post_up}} of the {{v:eps_post_n}} since; the two falls came in March 2020, when investors sold almost everything for dollars.

| Week to | Nasdaq | Yen/$ | Franc/$ | Yen/€ | Rate gap, bp |
|---|---:|---:|---:|---:|---:|
| {{v:ep1_week}} | {{v:ep1_stk}}% | {{v:ep1_yen}}% | {{v:ep1_chf}}% | {{v:ep1_yeneur}}% | {{v:ep1_dgap}} |
| {{v:ep2_week}} | {{v:ep2_stk}}% | {{v:ep2_yen}}% | {{v:ep2_chf}}% | {{v:ep2_yeneur}}% | {{v:ep2_dgap}} |
| {{v:ep3_week}} | {{v:ep3_stk}}% | {{v:ep3_yen}}% | {{v:ep3_chf}}% | {{v:ep3_yeneur}}% | {{v:ep3_dgap}} |
| {{v:ep4_week}} | {{v:ep4_stk}}% | {{v:ep4_yen}}% | {{v:ep4_chf}}% | {{v:ep4_yeneur}}% | {{v:ep4_dgap}} |
| {{v:ep5_week}} | {{v:ep5_stk}}% | {{v:ep5_yen}}% | {{v:ep5_chf}}% | {{v:ep5_yeneur}}% | {{v:ep5_dgap}} |
| {{v:ep6_week}} | {{v:ep6_stk}}% | {{v:ep6_yen}}% | {{v:ep6_chf}}% | {{v:ep6_yeneur}}% | {{v:ep6_dgap}} |
| {{v:ep7_week}} | {{v:ep7_stk}}% | {{v:ep7_yen}}% | {{v:ep7_chf}}% | {{v:ep7_yeneur}}% | {{v:ep7_dgap}} |
| {{v:ep8_week}} | {{v:ep8_stk}}% | {{v:ep8_yen}}% | {{v:ep8_chf}}% | {{v:ep8_yeneur}}% | {{v:ep8_dgap}} |
| {{v:ep9_week}} | {{v:ep9_stk}}% | {{v:ep9_yen}}% | {{v:ep9_chf}}% | {{v:ep9_yeneur}}% | {{v:ep9_dgap}} |
| {{v:ep10_week}} | {{v:ep10_stk}}% | {{v:ep10_yen}}% | {{v:ep10_chf}}% | {{v:ep10_yeneur}}% | {{v:ep10_dgap}} |

Weekly per-cent changes; the rate gap is the US less the Japanese 2-year yield.

## The argument

What the data show: since 2020 the yen does not rise against the dollar in a US sell-off, on average; the franc does not either; the euro falls more than it did; and the yen still rises against the euro, by about half as much as in 2015–19.

What I infer, as a hypothesis: the change is mostly on the dollar's side. If something about Japan had broken the yen's haven role, the franc should have kept its own, the euro's behaviour should not have changed, and the yen should have lost as much against the euro as against the dollar. None of the three holds. On the dollar's side, the rate channel accounts for the worst of it, 2022–24, when sell-offs came with higher US yields rather than lower. It does not account for 2020–21 or for 2025–26, so the rest of the dollar's new strength in sell-offs has no explanation in these data.

The rival explanations put the change in Japan. The first is repatriation: Japanese investors no longer sell foreign assets in a crisis. The flows rule it out in its simple form: the drop in their net purchases in a sell-off week is as large since 2020 as it was in 2015–19. The second is the carry trade: with US rates far above Japan's, the yen has become a currency people borrow in, not one they hold. Taken across 1990 to 2026, the yen's sell-off gain does fall as the gap widens, by {{v:carry_all_per_point_abs}} points per point of gap ({{v:carry_all_per_point_se}}), but the gap's rise between the two periods, {{v:carry_gap_rise}} points, accounts for {{v:carry_implied_abs}} of the {{v:yen_change_1519_2026_abs}}-point fall, about {{v:carry_implied_share}}%.

## Objections and replies

**"Both havens are low-interest currencies. US rates rose above both, so the gap explains both."** The gap's measured effect is too small to do it, as above. And the timing is wrong: in 2020–21 the US–Japan gap averaged {{v:2020_21_gap_avg}} points, below 2015–19's {{v:2015_19_gap_avg}}, and the yen's sell-off gain was already {{v:2020_21_yen}}% ({{v:2020_21_yen_se}}), or {{v:2020_21x_yen}}% leaving out February to April 2020.

**"2020–26 is one long event: the pandemic and then the inflation shock."** Partly true, which is why the hypothesis is stated with its gap. The split by sub-period shows the yen's gain near zero or below in each of 2020–21 ({{v:2020_21_yen}}%), 2022–24 ({{v:2022_24_yen}}%) and 2025–26 ({{v:2025_26_yen}}%), three different kinds of sell-off. The standard errors in each are wide ({{v:2020_21_yen_se}}, {{v:2022_24_yen_se}} and {{v:2025_26_yen_se}}).

**"The yen still jumps in a real crisis: look at April 2025."** It rose {{v:ep9_yen}}% against the dollar in the week to {{v:ep9_week}}, but the franc rose as much ({{v:ep9_chf}}%), and against the euro the yen gained only {{v:ep9_yeneur}}%: that week the dollar itself fell, and US yields rose while stocks fell (the gap widened {{v:ep9_dgap_abs}} basis points). One week does not overturn the averages, and it fits a dollar-side story as well as a Japanese one.

**"A tech-heavy index is the wrong measure of risk."** The VIX, which measures expected swings in the broader S&P 500, gives the same fall in the yen's gain ({{v:2015_19_yen_vix}}% to {{v:2020_26_yen_vix}}% per 10 points).

## Limits

- Weekly regressions average over calm and stressed weeks. A haven may matter most in the few worst weeks, and only {{v:eps_post_n}} of the ten worst weeks since 2008 fall after 2019.
- The H.10 rates are noon New York rates, the stock and VIX data are closing values; within a week the timing difference is small but not nil.
- "Mostly the dollar" rests on comparing the yen with two other currencies. A broad dollar index against many currencies would be a stronger test; the Fed's daily broad index starts only in 2006.
- The flows cover reporting institutions only, are net figures, and do not show hedging: an investor who keeps foreign bonds but sells dollars forward buys yen without appearing as a seller.
- The rate split uses 2-year yields; expected policy rates over a shorter horizon might show a larger rate channel.
- None of this is a statement about where the yen will go.

## Sources

- Board of Governors of the Federal Reserve System, H.10 Foreign Exchange Rates and H.15 Selected Interest Rates, via the Federal Reserve Bank of St. Louis's archive ALFRED: [DEXJPUS](https://fred.stlouisfed.org/series/DEXJPUS), [DEXSZUS](https://fred.stlouisfed.org/series/DEXSZUS), [DEXUSEU](https://fred.stlouisfed.org/series/DEXUSEU), [DGS2](https://fred.stlouisfed.org/series/DGS2).
- Nasdaq Composite index, [NASDAQCOM](https://fred.stlouisfed.org/series/NASDAQCOM), via ALFRED.
- Cboe Global Markets, [VIX index daily history](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv).
- Ministry of Finance, Japan, [JGB interest rates](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/index.htm), historical and current-month files.
- Ministry of Finance, Japan, [International Transactions in Securities](https://www.mof.go.jp/english/policy/international_policy/reference/itn_transactions_in_securities/index.htm), weekly, based on reports from designated major investors.
- Ministry of Finance, Japan, [International Investment Position of Japan (End of 2025)](https://www.mof.go.jp/english/policy/international_policy/reference/iip/e2025.htm).
- Swiss National Bank, minimum exchange rate of CHF 1.20 per euro, 6 September 2011 to 15 January 2015: [speech by Thomas Jordan, 24 April 2015](https://www.snb.ch/en/publications/communication/speeches/2015/ref_20150424_tjn).

All data files and the script that computes every figure are on the [data page](../../data/) and in `analysis/yen-safe-haven/`.

## Revision history

- 19 December 2026: first published.

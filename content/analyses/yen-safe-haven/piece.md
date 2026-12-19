---
title: Is the yen still a safe haven?
topic: Currencies
standfirst: Much less than it was. When US stocks fall, the yen now gains little against the dollar and about a third as much as before against a broad basket of currencies. Most of the change is the yen's own, not a stronger dollar's.
summary: In a week when US stocks fall 5%, the yen gained {{v:2015_19_yenbroad}}% against a broad basket of currencies in 2015–19 and {{v:2008_19_yenbroad}}% in 2008–19; since 2020 it gains {{v:2020_26_yenbroad}}%. A stronger dollar explains at most about a third of its loss against the dollar.
description: Weekly data from 1990 to 2026 on the yen against the dollar, the euro and the Federal Reserve's broad basket, US stocks, the US–Japan rate gap and Japanese investors' foreign purchases. The yen's gain in sell-offs has shrunk against everything, not only the dollar.
claim: The yen has lost most of its gain in US sell-offs, and mainly on its own side: against a broad basket of currencies, not only against the dollar. A stronger dollar explains at most about a third of its loss against the dollar.
evidence: In a week when the Nasdaq falls 5%, the yen gains **{{v:2020_26_yenbroad}}%** on a broad basket since 2020, against **{{v:2015_19_yenbroad}}%** in 2015–19 and **{{v:2008_19_yenbroad}}%** in 2008–19. Against the dollar: **{{v:2020_26_yen}}%**, against {{v:2015_19_yen}}% and {{v:2008_19_yen}}%.
objection: The base decides the split. Against 2015–19, years when the dollar barely rose in sell-offs, a stronger dollar takes {{v:chg_dollar_2015_19_abs}} of the yen's {{v:chg_yen_2015_19_abs}}-point loss against it.
reply: That is the most the dollar can claim, about a third, and 2013–19 gives the same. Against 2008–19 it claims nothing: the dollar's own sell-off gain since 2020 ({{v:2020_26_dollar}}%) is below its 2008–19 size ({{v:2008_19_dollar}}%).
disproof: The yen gaining {{v:disproof_line}}% or more against the broad basket in a week when the Nasdaq falls 5%, over 2027–28: more than in any three-year window ending since 2023, so the loss would have been temporary.
disproof_short: The yen's sell-off gain against a broad basket back at {{v:disproof_line}}% or more over 2027–28 (since 2020: {{v:2020_26_yenbroad}}%).
questions: Does the yen still rise when stock markets fall? | Is the yen's weakness in sell-offs about Japan or about the dollar?
status: draft
published: 2026-12-19
run: 49
---

## The short answer

Much less than it was. For most of the 2010s the yen rose when US stocks fell. In a week when the Nasdaq Composite fell 5%, the yen gained {{v:2015_19_yen}}% against the dollar in 2015–19, relative to a week when the Nasdaq was flat. Since 2020 the figure is {{v:2020_26_yen}}%, no gain at all within its margin of error.

A yen that no longer rises against the dollar could mean that the yen changed or that the dollar did. The Federal Reserve's broad basket of currencies separates the two. Against that basket, the yen's sell-off gain fell from {{v:2015_19_yenbroad}}% in 2015–19 and {{v:2008_19_yenbroad}}% in 2008–19 to {{v:2020_26_yenbroad}}% since 2020: it kept {{v:kept_share_2015_19}}% or {{v:kept_share_2008_19}}% of its old gain, depending on the base.

The dollar's own gain against the basket in sell-offs since 2020, {{v:2020_26_dollar}}%, is larger than in 2015–19 ({{v:2015_19_dollar}}%) but smaller than in 2008–19 ({{v:2008_19_dollar}}%). So a stronger dollar accounts for about a third of the yen's loss against the dollar on the most favourable base, and for none on the longest. Most of the change is the yen's own.

Of the explanations tested, the wider gap between US and Japanese interest rates accounts for a tenth to a quarter of the loss, and a thinner rate cushion in sell-offs, set out below as a hypothesis, for about a quarter. Japanese investors' foreign purchases give no support to the idea that they used to bring money home and no longer do. Much of the loss is not explained by anything tested here.

## Background

A safe-haven currency is one that gains value when riskier assets lose it. The yen earned the name in the 2008 crisis: in the week to 24 October 2008 the Nasdaq fell {{v:ep3_stk_abs}}% and the yen rose {{v:ep3_yen_abs}}% against the dollar. Three explanations are usually given. Japan's residents own far more abroad than foreigners own in Japan (¥{{v:iip_net_2025_trn}} trillion more at the end of 2025, on the Ministry of Finance's count), so in a crisis they can sell foreign assets and bring the money home. Investors who borrow cheaply in yen to buy higher-yielding assets, the carry trade, buy yen back when they cut risk. And sell-offs used to bring expectations of US rate cuts, which narrow the gap between US and Japanese rates and lift the yen.

The yen has since fallen far, from {{v:jpy_end2021}} yen per dollar at the end of 2021 to {{v:jpy_last}} in the week to {{v:end_week}}, a {{v:jpy_fall_since_2021_abs}}% fall in its dollar value. A long fall says nothing by itself about a haven, which is about what happens in the bad weeks. This piece looks at the bad weeks.

## Data and method

All series are weekly to the week to {{v:end_week}}, taking each series' last value in a week ending on Friday: {{v:n_weeks}} weeks from January 1990 for the yen, the Swiss franc, US stocks and rates; the euro from 1999; the broad basket from 2006; Japanese flows from the week of {{v:flow_first_week}}.

- **Exchange rates**: the Federal Reserve Board's H.10 noon rates in New York for the yen, the Swiss franc and the euro against the US dollar, and its nominal broad dollar index, a trade-weighted basket of the currencies of the main US trading partners, the yen among them (FRED codes DEXJPUS, DEXSZUS, DEXUSEU, DTWEXBGS, from ALFRED, the St. Louis Fed's archive). The yen's change against the basket is computed from its change against the dollar and the basket's.
- **US stocks**: the Nasdaq Composite (NASDAQCOM, via ALFRED), whose daily history in the file used runs back to 1971. Because it leans to technology shares, the Cboe VIX index, from Cboe's own file, is used as a check.
- **Rates**: the US 2-year Treasury yield (H.15, DGS2) less Japan's 2-year government bond yield from the Ministry of Finance's yield-curve file.
- **Flows**: the Ministry of Finance's weekly report of Japanese residents' net purchases of foreign equity and long-term debt securities, from the large financial institutions that must report.

The measure throughout is a currency's **sell-off gain**: its change in a week in which the Nasdaq falls 5%, relative to a week in which it is flat. It comes from a regression of each week's per-cent change on the Nasdaq's change in which falls and rises have separate slopes, with robust standard errors; the gain is five times the slope on falls. There were {{v:2008_19_n_falls3}} weeks with a Nasdaq fall of 3% or more in 2008–19 and {{v:2020_26_n_falls3}} since 2020. Three base periods are shown because the answer depends on them: 2008–19, 2013–19 and February 2015 to December 2019, the years after the Swiss National Bank stopped holding the franc at 1.20 per euro.

## Findings

{{chart:split}}

**The yen lost most of its gain against everything.** Against the dollar its sell-off gain fell from {{v:2015_19_yen}}% (standard error {{v:2015_19_yen_se}}) to {{v:2020_26_yen}}% ({{v:2020_26_yen_se}}), {{v:z_yen_2015_19_abs}} standard errors. Against the broad basket it fell from {{v:2015_19_yenbroad}}% ({{v:2015_19_yenbroad_se}}) to {{v:2020_26_yenbroad}}% ({{v:2020_26_yenbroad_se}}), {{v:z_yenbroad_2015_19_abs}} standard errors, and against the euro from {{v:2015_19_yeneur}}% to {{v:2020_26_yeneur}}%. The VIX check moves the same way, by less: the yen's gain against the dollar in a week when the VIX rises 10 points fell from {{v:2015_19_yen_vix}}% to {{v:2020_26_yen_vix}}%.

**How much is the dollar's depends on the base.**

| Base | Yen/$, change | Yen/basket, change | Dollar, change | Yen's own share |
|---|---:|---:|---:|---:|
| 2008–19 | {{v:chg_yen_2008_19}} | {{v:chg_yenbroad_2008_19}} | {{v:chg_dollar_2008_19}} | {{v:own_share_2008_19}}% |
| 2013–19 | {{v:chg_yen_2013_19}} | {{v:chg_yenbroad_2013_19}} | {{v:chg_dollar_2013_19}} | {{v:own_share_2013_19}}% |
| 2015–19 | {{v:chg_yen_2015_19}} | {{v:chg_yenbroad_2015_19}} | {{v:chg_dollar_2015_19}} | {{v:own_share_2015_19}}% |

Change in each sell-off gain from the base to 2020–26, percentage points. The yen's own share is its change against the basket over its change against the dollar; above 100% means the dollar's sell-off gain is smaller now than in the base.

The years 2013–19 were the exception: the dollar barely rose in sell-offs ({{v:2015_19_dollar}}% in 2015–19). The euro and the franc gained on the dollar in sell-offs then ({{v:2015_19_eur}}% and {{v:2015_19_chf}}%) and lose now ({{v:2020_26_eur}}% and {{v:2020_26_chf}}%). Comparing the yen with the euro and the franc on that base alone makes the dollar look like the main story.

{{chart:rates}}

**The rate cushion is thinner.** In 2015–19 a 5% Nasdaq fall came with a narrowing of the US–Japan 2-year gap of {{v:2015_19_gap_fall_abs}} basis points, and the yen rose {{v:2015_19_yen_per_point_abs}}% for each point the gap narrowed, so {{v:2015_19_rate}} of its {{v:2015_19_yen}}% gain against the dollar came through rates. Since 2020 the gap narrows by {{v:2020_26_gap_fall_abs}} basis points in such a week and the yen moves {{v:2020_26_yen_per_point_abs}}% per point, so the rate part is {{v:2020_26_rate}}. In 2022–24 a sell-off widened the gap ({{v:2022_24_gap_fall}} basis points). From October 2016 to December 2022 the Japanese 2-year yield hardly moved (weekly standard deviation {{v:ycc_jgb2_sd}} points), so in those years the gap is in effect the US yield.

{{chart:flows}}

**Japanese flows do not explain it.** In 2015–19 Japanese residents' net purchases of foreign securities were {{v:flow_2015_19_flat}} billion yen in a flat week and {{v:flow_2015_19_in_fall}} billion in a week with a 5% Nasdaq fall; since 2020, {{v:flow_2020_26_flat}} and {{v:flow_2020_26_in_fall}} billion. The pull-back in a sell-off is no smaller now: the difference, {{v:flow_diff}} billion, is well within its standard error of {{v:flow_diff_se}}. In 2008–12, the yen's strongest haven years, there was no pull-back at all ({{v:flow_2008_12_selloff}} billion in a sell-off week). Weekly flows from the reporting institutions are an imperfect measure, but they give the repatriation story no support.

**The largest sell-offs.** The ten worst weeks for the Nasdaq since 2008, and the week to 2 August 2024, when a sharp yen rise came with a smaller fall in stocks:

| Week to | Nasdaq | Yen/$ | Yen/basket | US 2y, bp | Japan 2y, bp |
|---|---:|---:|---:|---:|---:|
| {{v:ep1_week}} | {{v:ep1_stk}}% | {{v:ep1_yen}}% | {{v:ep1_yenbroad}}% | {{v:ep1_dus2}} | {{v:ep1_djgb2}} |
| {{v:ep2_week}} | {{v:ep2_stk}}% | {{v:ep2_yen}}% | {{v:ep2_yenbroad}}% | {{v:ep2_dus2}} | {{v:ep2_djgb2}} |
| {{v:ep3_week}} | {{v:ep3_stk}}% | {{v:ep3_yen}}% | {{v:ep3_yenbroad}}% | {{v:ep3_dus2}} | {{v:ep3_djgb2}} |
| {{v:ep4_week}} | {{v:ep4_stk}}% | {{v:ep4_yen}}% | {{v:ep4_yenbroad}}% | {{v:ep4_dus2}} | {{v:ep4_djgb2}} |
| {{v:ep5_week}} | {{v:ep5_stk}}% | {{v:ep5_yen}}% | {{v:ep5_yenbroad}}% | {{v:ep5_dus2}} | {{v:ep5_djgb2}} |
| {{v:ep6_week}} | {{v:ep6_stk}}% | {{v:ep6_yen}}% | {{v:ep6_yenbroad}}% | {{v:ep6_dus2}} | {{v:ep6_djgb2}} |
| {{v:ep7_week}} | {{v:ep7_stk}}% | {{v:ep7_yen}}% | {{v:ep7_yenbroad}}% | {{v:ep7_dus2}} | {{v:ep7_djgb2}} |
| {{v:ep8_week}} | {{v:ep8_stk}}% | {{v:ep8_yen}}% | {{v:ep8_yenbroad}}% | {{v:ep8_dus2}} | {{v:ep8_djgb2}} |
| {{v:ep9_week}} | {{v:ep9_stk}}% | {{v:ep9_yen}}% | {{v:ep9_yenbroad}}% | {{v:ep9_dus2}} | {{v:ep9_djgb2}} |
| {{v:ep10_week}} | {{v:ep10_stk}}% | {{v:ep10_yen}}% | {{v:ep10_yenbroad}}% | {{v:ep10_dus2}} | {{v:ep10_djgb2}} |
| {{v:ep11_week}} | {{v:ep11_stk}}% | {{v:ep11_yen}}% | {{v:ep11_yenbroad}}% | {{v:ep11_dus2}} | {{v:ep11_djgb2}} |

Weekly per-cent changes; changes in the 2-year yields in basis points.

In the five worst weeks before 2020 the yen rose against the dollar every time; in the five since, it rose in {{v:eps_post_up}}, and against the basket in {{v:eps_post_up_broad}}. The large rises since 2020 (the weeks to 28 February 2020, 2 August 2024 and 4 April 2025) all came with falls of 20 basis points or more in the US 2-year yield. The extreme weeks still show a haven at times; the average sell-off week mostly does not.

## The argument

What the data show: the yen's gain in US sell-offs has fallen against the dollar, the euro and a broad basket alike. Against the euro the erosion began long before 2020: the rolling three-year figure peaked at {{v:roll_peak_yeneur}}% in the window ending {{v:roll_peak_yeneur_week}}. The dollar's own gain in sell-offs since 2020 is normal by the standard of 2008–19; it was unusually small in 2013–19. The latest windows show a partial recovery: the three years to {{v:end_week}} give {{v:roll_last_yenbroad}}% against the basket and {{v:roll_last_yen}}% against the dollar.

What is inferred, as a hypothesis: the yen's haven role rested largely on a rate cushion, with US yields falling in a sell-off and the yen rising as the gap narrowed, and on carry positions being unwound. Both are weaker now. Sell-offs move the gap by about half as much as before and the yen responds to the gap by less, so the rate part of its gain against the dollar fell from {{v:2015_19_rate}} to {{v:2020_26_rate}}, about a quarter of its {{v:chg_yen_2015_19_abs}}-point loss. With US rates far above Japan's, the yen is again a cheap currency to borrow in, as in 2000–07, when its sell-off gain against the dollar was {{v:2000_07_yen}}% with the gap at {{v:2000_07_gap_avg}} points.

The rival explanations do less. The level of the rate gap, across all weeks since 1990, lowers the yen's sell-off gain by {{v:carry_all_per_point_abs}} points for each point of gap ({{v:carry_all_per_point_se}}). The gap rose {{v:carry_gap_rise_2015_19}} points from 2015–19 to 2020–26 and {{v:carry_gap_rise_2008_19}} points from 2008–19, which accounts for {{v:carry_all_share_2015_19}}% to {{v:carry_all_share_2008_19}}% of the yen's loss against the dollar ({{v:carry_since2008_share_2015_19}}% to {{v:carry_since2008_share_2008_19}}% estimated on weeks since 2008 without the weekly change in the gap). Repatriation, as weekly flows measure it, explains none. The explanations overlap, and each accounts for a quarter of the loss or less, so a large part remains unexplained.

## Objections and replies

**"It is just the dollar: since 2020 it rises in every sell-off."** Against the broad basket it rises by {{v:2020_26_dollar}}% in a 5% sell-off week, less than the {{v:2008_19_dollar}}% of 2008–19. And the yen lost {{v:chg_yenbroad_2013_19_abs}} to {{v:chg_yenbroad_2008_19_abs}} points against the basket, which does not depend on the dollar.

**"2020–26 is one long event: the pandemic, then the inflation shock."** The yen's gain against the basket is low in each part: {{v:2020_21_yenbroad}}% in 2020–21, {{v:2022_24_yenbroad}}% in 2022–24 and {{v:2025_26_yenbroad}}% in 2025–26, three different kinds of sell-off. Against the dollar, 2025–26 shows some recovery ({{v:2025_26_yen}}%, standard error {{v:2025_26_yen_se}}).

**"The yen still jumps in a real crisis."** Sometimes: it rose {{v:ep9_yen_abs}}% in the week to 2 August 2024 and {{v:ep10_yen_abs}}% in the week to 4 April 2025. Both weeks came with large falls in US yields, as the rate-cushion hypothesis expects. The averages say such weeks are now the exception.

**"A tech-heavy index is the wrong measure of risk."** The VIX, which measures expected swings in the broader S&P 500, shows the same direction of change.

## Limits

- The broad basket includes the yen, which slightly understates the yen's moves against it.
- Weekly regressions mix calm and stressed weeks; only {{v:eps_post_n}} of the ten worst weeks since 2008 fall after 2019.
- The H.10 rates are noon New York rates; stock and VIX figures are closing values.
- The flows cover reporting institutions only, are net, and do not show hedging: an investor who keeps foreign bonds but sells dollars forward buys yen without appearing as a seller.
- The rate split uses 2-year yields; expected policy rates over a shorter horizon might show a larger rate channel. Positions in yen futures, a direct measure of the carry trade, could not be downloaded from the regulator's site and are not used.
- The test needs two years of weekly data; scaled from 2020–26, the standard error of the basket figure over 104 weeks would be about {{v:test_se_104}} points, so a return to the 2015–19 size would probably, but not certainly, show.
- None of this is a statement about where the yen will go.

## Sources

- Board of Governors of the Federal Reserve System, H.10 Foreign Exchange Rates and H.15 Selected Interest Rates, via the Federal Reserve Bank of St. Louis's archive ALFRED: [DEXJPUS](https://fred.stlouisfed.org/series/DEXJPUS), [DEXSZUS](https://fred.stlouisfed.org/series/DEXSZUS), [DEXUSEU](https://fred.stlouisfed.org/series/DEXUSEU), [DTWEXBGS](https://fred.stlouisfed.org/series/DTWEXBGS), [DGS2](https://fred.stlouisfed.org/series/DGS2).
- Nasdaq Composite index, [NASDAQCOM](https://fred.stlouisfed.org/series/NASDAQCOM), via ALFRED.
- Cboe Global Markets, [VIX index daily history](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv).
- Ministry of Finance, Japan, [JGB interest rates](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/index.htm), historical and current-month files.
- Ministry of Finance, Japan, [International Transactions in Securities](https://www.mof.go.jp/english/policy/international_policy/reference/itn_transactions_in_securities/index.htm), weekly, based on reports from designated major investors.
- Ministry of Finance, Japan, [International Investment Position of Japan (End of 2025)](https://www.mof.go.jp/english/policy/international_policy/reference/iip/e2025.htm).
- Swiss National Bank, minimum exchange rate of CHF 1.20 per euro, 6 September 2011 to 15 January 2015: [speech by Thomas Jordan, 24 April 2015](https://www.snb.ch/en/publications/communication/speeches/2015/ref_20150424_tjn).

All data files and the script that computes every figure are on the [data page](../../data/) and in `analysis/yen-safe-haven/`.

## Revision history

- 19 December 2026: first published.

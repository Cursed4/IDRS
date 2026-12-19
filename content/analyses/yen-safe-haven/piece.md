---
title: Is the yen still a safe haven?
topic: Currencies
standfirst: Yes, in one kind of sell-off. When falling US stocks bring falling US yields, the yen still rises against other currencies. When they bring rising yields, it does not, and did not before 2020 either. Since 2020 the second kind has become far more common.
summary: In a week when US stocks fall 5% and US yields fall, the yen gains {{v:2023_26_yenbroad_ratefall}}% on a broad basket since 2023 ({{v:2015_19_yenbroad_ratefall}}% in 2015–19); when yields rise, {{v:2023_26_yenbroad_raterise}}%. Rising-yield weeks are {{v:2020_26_share_raterise}}% of falling-stock weeks since 2020, against {{v:2008_19_share_raterise}}% in 2008–19.
description: Weekly data from 1990 to 2026 on the yen against the dollar, the euro and the Federal Reserve's broad basket, US stocks, US and Japanese yields and Japanese investors' foreign purchases. The yen still rises when sell-offs bring lower US yields; such sell-offs have become rarer.
claim: The yen is still a haven in US sell-offs that bring lower US yields, and was not one in those that bring higher yields before 2020 either. Its average sell-off gain shrank mainly because, since 2020, half of such weeks have brought higher yields.
evidence: In a week when the Nasdaq falls 5% and the US 2-year yield falls, the yen gains **{{v:2023_26_yenbroad_ratefall}}%** on a broad basket since 2023, **{{v:2015_19_yenbroad_ratefall}}%** in 2015–19. When the yield rises: **{{v:2023_26_yenbroad_raterise}}%** and {{v:2015_19_yenbroad_raterise}}%. Rising-yield weeks: **{{v:2020_26_share_raterise}}%** of falling-stock weeks since 2020, {{v:2008_19_share_raterise}}% in 2008–19.
objection: The haven has weakened as well: the gain in falling-yield sell-offs is {{v:kind_keep}}% of its 2015–19 size, and in 2020–22 the yen gained only {{v:2020_22_yenbroad_ratefall}}% even in those.
reply: The fall since 2015–19, {{v:kind_change_abs}} points, is within 1.5 standard errors ({{v:kind_change_se}}). 2020–22, which includes the weeks of March 2020 when the yen fell against the dollar as US yields fell, is the exception the claim does not cover.
disproof: Over 2027–28, the yen gaining less than {{v:kind_line}}% (half its 2015–19 size) against the broad basket in falling-yield sell-off weeks. Under 2008–19 behaviour, two-year windows fell below that line {{v:kind_false_fire}}% of the time.
disproof_short: The yen's gain against a broad basket in falling-yield sell-offs below {{v:kind_line}}% over 2027–28 (since 2023: {{v:2023_26_yenbroad_ratefall}}%).
questions: Does the yen still rise when stock markets fall? | Why did the yen stop rising in sell-offs after 2020?
status: draft
published: 2026-12-19
run: 49
---

## The short answer

Yes, in one kind of sell-off. Averaged over all weeks in which US stocks fell, the yen's gain shrank after 2019. In a week when the Nasdaq Composite fell 5%, it gained {{v:2015_19_yenbroad}}% against the Federal Reserve's broad basket of currencies in 2015–19, relative to a flat week, and {{v:2020_26_yenbroad}}% since 2020. Against the dollar the gain went from {{v:2015_19_yen}}% to {{v:2020_26_yen}}%.

Sorting sell-off weeks by what US 2-year yields did in the same week explains most of that. When yields fell with stocks, the yen gained {{v:2015_19_yenbroad_ratefall}}% against the basket in 2015–19 and {{v:2023_26_yenbroad_ratefall}}% since 2023. When yields rose, it gained nothing in either period ({{v:2015_19_yenbroad_raterise}}% and {{v:2023_26_yenbroad_raterise}}%). What changed most is how often each kind occurs: yields rose in {{v:2008_19_share_raterise}}% of the weeks in which the Nasdaq fell in 2008–19 and in {{v:2020_26_share_raterise}}% since 2020.

In rising-yield sell-offs the dollar itself gains: {{v:2023_26_dollar_raterise}}% against the basket since 2023, against {{v:2023_26_dollar_ratefall}}% in falling-yield ones. The working hypothesis is that the yen protects against growth scares, in which markets expect lower US rates, and the dollar against rate scares, in which they expect higher ones. 2020–22 does not fit cleanly: the yen gained little even in falling-yield weeks.

## Background

A safe-haven currency is one that gains value when riskier assets lose it. The yen's most dramatic test came in the 2008 crisis: in the week to 24 October 2008 the Nasdaq fell {{v:ep3_stk_abs}}% and the yen rose {{v:ep3_yen_abs}}% against the dollar.

Three explanations are usually given. Japan's residents own far more abroad than foreigners own in Japan (¥{{v:iip_net_2025_trn}} trillion more at the end of 2025, on the Ministry of Finance's count), so in a crisis they can sell foreign assets and bring the money home. Investors who borrow cheaply in yen to buy higher-yielding assets, the carry trade, buy yen back when they cut risk. And sell-offs that bring expectations of US rate cuts narrow the gap between US and Japanese rates and lift the yen.

The yen has since fallen far, from {{v:jpy_end2021}} yen per dollar at the end of 2021 to {{v:jpy_last}} in the week to {{v:end_week}}, a {{v:jpy_fall_since_2021_abs}}% fall in its dollar value. A long fall says nothing by itself about a haven, which is about what happens in the bad weeks. This piece looks at the bad weeks.

## Data and method

All series are weekly to the week to {{v:end_week}}, taking each series' last value in a week ending on Friday: {{v:n_weeks}} weeks from January 1990 for the yen, the Swiss franc, US stocks and yields; the euro from 1999; the baskets from 2006; Japanese flows from the week of {{v:flow_first_week}}.

- **Exchange rates**: the Federal Reserve Board's H.10 noon rates in New York for the yen, the Swiss franc and the euro against the US dollar, and its nominal broad and advanced-economy dollar indices, trade-weighted baskets that include the yen (FRED codes DEXJPUS, DEXSZUS, DEXUSEU, DTWEXBGS, DTWEXAFEGS, from ALFRED, the St. Louis Fed's archive). The yen's change against a basket is computed from its change against the dollar and the basket's.
- **US stocks**: the Nasdaq Composite (NASDAQCOM, via ALFRED), whose daily history in the file used runs back to 1971. Because it leans to technology shares, the Cboe VIX index, from Cboe's own file, is used as a check.
- **Yields**: the US 2-year Treasury yield (H.15, DGS2) and Japan's 2-year government bond yield from the Ministry of Finance's yield-curve file.
- **Flows**: the Ministry of Finance's weekly report of Japanese residents' net purchases of foreign equity and long-term debt securities, from the large financial institutions that must report.

The measure throughout is a currency's **sell-off gain**: its change in a week in which the Nasdaq falls 5%, relative to a week in which it is flat. It comes from a regression of each week's per-cent change on the Nasdaq's change in which falls and rises have separate slopes, with robust standard errors; the gain is five times the slope on falls. For the two kinds of sell-off, the slope on falls is estimated separately for weeks in which the US 2-year yield rose and weeks in which it fell or was unchanged. The split describes the kind of week; it does not say that yields caused the yen's move, since both react to the same news.

There were {{v:2008_19_big}} weeks with a Nasdaq fall of 3% or more in 2008–19 and {{v:2020_26_big}} since 2020. The periods are 2008–19, February 2015 to December 2019 (after the Swiss National Bank stopped holding the franc at 1.20 per euro), 2020–22 and 2023 to December 2026.

## Findings

{{chart:mix}}

**Sell-offs with rising US yields became common.** In 2008–19, yields rose in {{v:2008_19_share_raterise}}% of the weeks in which the Nasdaq fell; in 2020–22, {{v:2020_22_share_raterise}}%; since 2023, {{v:2023_26_share_raterise}}%. Among falls of 3% or more the change is sharper: {{v:2008_19_big_raterise}} of {{v:2008_19_big}} in 2008–19, {{v:2020_22_big_raterise}} of {{v:2020_22_big}} in 2020–22 and {{v:2023_26_big_raterise}} of {{v:2023_26_big}} since 2023.

**The yen's behaviour within each kind changed less.**

| Period | Yen/basket, yields fall | Yen/basket, yields rise | Dollar/basket, yields fall | Dollar/basket, yields rise |
|---|---:|---:|---:|---:|
| 2008–19 | {{v:2008_19_yenbroad_ratefall}} | {{v:2008_19_yenbroad_raterise}} | {{v:2008_19_dollar_ratefall}} | {{v:2008_19_dollar_raterise}} |
| 2015–19 | {{v:2015_19_yenbroad_ratefall}} | {{v:2015_19_yenbroad_raterise}} | {{v:2015_19_dollar_ratefall}} | {{v:2015_19_dollar_raterise}} |
| 2020–22 | {{v:2020_22_yenbroad_ratefall}} | {{v:2020_22_yenbroad_raterise}} | {{v:2020_22_dollar_ratefall}} | {{v:2020_22_dollar_raterise}} |
| 2023–26 | {{v:2023_26_yenbroad_ratefall}} | {{v:2023_26_yenbroad_raterise}} | {{v:2023_26_dollar_ratefall}} | {{v:2023_26_dollar_raterise}} |

*Change in a week with a 5% Nasdaq fall, relative to a flat week, per cent. Standard errors are in the downloadable table; for the yen in falling-yield weeks they are {{v:2015_19_yenbroad_ratefall_se}} (2015–19) and {{v:2023_26_yenbroad_ratefall_se}} (2023–26).*

In 2015–19 and since 2023 the pattern is the same: the yen gains in falling-yield sell-offs and the dollar in rising-yield ones. Since 2023 the yen's falling-yield gain is {{v:kind_keep}}% of its 2015–19 size, {{v:kind_change_abs}} points lower with a standard error of {{v:kind_change_se}}. In 2008–19 as a whole, which includes the 2008 crisis, the yen gained in both kinds, though rising-yield weeks were few and that estimate is loose. 2020–22 breaks the pattern: the dollar gained most in falling-yield weeks ({{v:2020_22_dollar_ratefall}}%), the kind of week that includes the scramble for dollars in March 2020.

{{chart:rolling}}

**Averaged over all sell-offs, the yen lost ground against everything, then partly recovered.** The pooled sell-off gain against the basket fell from {{v:2015_19_yenbroad}}% in 2015–19 to {{v:2020_22_yenbroad}}% in 2020–22 and was {{v:2023_26_yenbroad}}% in 2023–26; the three years to {{v:end_week}} give {{v:roll_last_yenbroad}}%. The VIX check moves the same way: the yen's gain against the dollar in a week when the VIX rises 10 points fell from {{v:2015_19_yen_vix}}% in 2015–19 to {{v:2020_26_yen_vix}}% since 2020.

**A stronger dollar is part of the story, by an amount that depends on the yardstick and the base.**

| Base | Yen/$, change | Yen/broad, change | Yen/advanced, change | Dollar's share, broad | Dollar's share, advanced |
|---|---:|---:|---:|---:|---:|
| 2008–19 | {{v:chg_yen_2008_19}} | {{v:chg_yenbroad_2008_19}} | {{v:chg_yenafe_2008_19}} | {{v:dollar_share_2008_19}}% | {{v:dollar_share_afe_2008_19}}% |
| 2013–19 | {{v:chg_yen_2013_19}} | {{v:chg_yenbroad_2013_19}} | {{v:chg_yenafe_2013_19}} | {{v:dollar_share_2013_19}}% | {{v:dollar_share_afe_2013_19}}% |
| 2015–19 | {{v:chg_yen_2015_19}} | {{v:chg_yenbroad_2015_19}} | {{v:chg_yenafe_2015_19}} | {{v:dollar_share_2015_19}}% | {{v:dollar_share_afe_2015_19}}% |

*Change in the pooled sell-off gain from each base to 2020–26, percentage points. The dollar's share is 100% less the yen's change against the basket over its change against the dollar; a negative share means the dollar's own sell-off gain is smaller now than in the base. The broad basket includes the managed renminbi and emerging-market currencies that fall in sell-offs; the advanced-economy basket does not.*

On the bases from the 2010s the dollar's own strength accounts for a third to a half of the yen's loss against it; on 2008–19, none. Either way the yen also lost ground against both baskets, and the split into two kinds of sell-off accounts for much of that.

{{chart:flows}}

**Japanese flows cannot settle the repatriation story.** In 2015–19 Japanese residents' net purchases of foreign securities were {{v:flow_2015_19_flat}} billion yen in a flat week and {{v:flow_2015_19_in_fall}} billion in a week with a 5% Nasdaq fall; since 2020, {{v:flow_2020_26_flat}} and {{v:flow_2020_26_in_fall}} billion. The difference between the two periods' pull-backs, {{v:flow_diff}} billion, has a standard error of {{v:flow_diff_se}}, so the data cannot tell whether the pull-back grew or vanished. In 2008–12, the yen's strongest years against the basket, purchases in a sell-off week were {{v:flow_2008_12_selloff_abs}} billion yen higher than in a flat week, not lower.

**The largest sell-offs.** The ten worst weeks for the Nasdaq since 2008, and the week to 2 August 2024, when a sharp yen rise came with a smaller fall in stocks:

| Week to | Nasdaq | Yen/$ | Yen/basket | US 2y (bp) | Japan 2y (bp) |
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

*Weekly per-cent changes; changes in the 2-year yields in basis points.*

The single weeks are mixed. The large yen rises since 2020 (the weeks to 28 February 2020, 2 August 2024 and 4 April 2025) all came with the US 2-year yield down 20 basis points or more. But in the week to 20 November 2026 the US yield fell {{v:ep11_dus2_abs}} basis points and the yen gained only {{v:ep11_yen_abs}}% against the dollar, and in the week to 20 March 2020 the yen fell {{v:ep8_yen_abs}}% against the dollar while the US yield fell {{v:ep8_dus2_abs}} basis points.

## The argument

What the data show: the yen's average sell-off gain fell after 2019 against the dollar and against both baskets, and has partly recovered since 2023. Split by what US yields did, the yen still gains in falling-yield sell-offs, by two-thirds of its 2015–19 size, and gained nothing in rising-yield sell-offs in 2015–19 or since 2023. Rising-yield sell-offs went from a third of falling-stock weeks to a half.

What is inferred, as a hypothesis: the yen is a haven against growth scares, sell-offs in which markets expect lower US rates, and the dollar against rate scares, sell-offs driven by expectations of higher US rates. The yen's role did not so much end as meet a run of the wrong kind of sell-off. A rival reading is that the yen's own haven role has decayed, because the gap between US and Japanese rates is wider (the carry trade) or because Japanese investors no longer bring money home.

The rivals do less than they seem to. The level of the US–Japan rate gap, across all weeks since 1990, lowers the yen's sell-off gain against the dollar by {{v:carry_all_per_point_abs}} points for each point of gap ({{v:carry_all_per_point_se}}); estimated on weeks since 2008 the effect is {{v:carry_since2008g_per_point}} ({{v:carry_since2008g_per_point_se}}), indistinguishable from zero. Even the larger estimate puts the gap's rise behind only {{v:carry_all_share_2015_19}}% to {{v:carry_all_share_2008_19}}% of the yen's loss against the dollar. The flows cannot tell either way. The decay reading does fit one fact: the falling-yield gain since 2023 is a third smaller than in 2015–19, though not by more than the noise allows.

## Objections and replies

**"Sorting weeks by US yields sorts them by the answer."** The yields used are American, not Japanese, and the sorting rule is the same in every period, so it cannot by itself produce a change between periods. It is still a description of kinds of week, not a measure of cause.

**"It is just the dollar."** In rising-yield sell-offs the dollar does gain against the basket ({{v:2023_26_dollar_raterise}}% since 2023), and on the 2010s bases it accounts for a third to a half of the yen's loss against it. But the yen also gained nothing against the basket in those weeks, so the dollar is not the whole story.

**"The yen still jumps in a real crisis."** It rose {{v:ep9_yen_abs}}% in the week to 2 August 2024 and {{v:ep10_yen_abs}}% in the week to 4 April 2025, both falling-yield weeks, as the hypothesis expects.

**"A tech-heavy index is the wrong measure of risk."** The VIX, which measures expected swings in the broader S&P 500, shows the same direction of change in the pooled figures.

## Limits

- The split uses the same week's yield move; it classifies weeks and cannot show what caused what.
- The samples are small: {{v:2023_26_big_raterise}} rising-yield and {{v:2023_26_big_ratefall}} falling-yield weeks with a Nasdaq fall of 3% or more since 2023. Two-year windows since 2023 put the falling-yield gain anywhere from {{v:kind_recent_min}}% to {{v:kind_recent_max}}%.
- The baskets include the yen, which slightly understates the yen's moves against them.
- The H.10 rates are noon New York rates; stock and VIX figures are closing values.
- The flows cover reporting institutions only, are net, and do not show hedging.
- Positions in yen futures, a direct measure of the carry trade, could not be downloaded from the regulator's site and are not used.
- None of this is a statement about where the yen will go.

## Sources

- Board of Governors of the Federal Reserve System, H.10 Foreign Exchange Rates and H.15 Selected Interest Rates, via the Federal Reserve Bank of St. Louis's archive ALFRED: [DEXJPUS](https://fred.stlouisfed.org/series/DEXJPUS), [DEXSZUS](https://fred.stlouisfed.org/series/DEXSZUS), [DEXUSEU](https://fred.stlouisfed.org/series/DEXUSEU), [DTWEXBGS](https://fred.stlouisfed.org/series/DTWEXBGS), [DTWEXAFEGS](https://fred.stlouisfed.org/series/DTWEXAFEGS), [DGS2](https://fred.stlouisfed.org/series/DGS2).
- Nasdaq Composite index, [NASDAQCOM](https://fred.stlouisfed.org/series/NASDAQCOM), via ALFRED.
- Cboe Global Markets, [VIX index daily history](https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv).
- Ministry of Finance, Japan, [JGB interest rates](https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/index.htm), historical and current-month files.
- Ministry of Finance, Japan, [International Transactions in Securities](https://www.mof.go.jp/english/policy/international_policy/reference/itn_transactions_in_securities/index.htm), weekly, based on reports from designated major investors.
- Ministry of Finance, Japan, [International Investment Position of Japan (End of 2025)](https://www.mof.go.jp/english/policy/international_policy/reference/iip/e2025.htm).
- Swiss National Bank, minimum exchange rate of CHF 1.20 per euro, 6 September 2011 to 15 January 2015: [speech by Thomas Jordan, 24 April 2015](https://www.snb.ch/en/publications/communication/speeches/2015/ref_20150424_tjn).

All data files and the script that computes every figure are on the [data page](../../data/) and in `analysis/yen-safe-haven/`.

## Revision history

- 19 December 2026: first published.

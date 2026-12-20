---
title: Are bond markets judging euro-area governments by their deficits?
topic: Bond markets
standfirst: Yes, again, though far more gently than in the debt crisis. What has changed most is who the big borrowers are: the members expected to borrow most now pay more than the rest, after paying less for years.
summary: Deficits have ordered euro-area bond spreads in every year since 2021 (rank correlation {{v:rc_now_min}}–{{v:rc_now_max}}), after barely doing so in 2017–20 ({{v:rc_calm_min}}–{{v:rc_calm_max}}); the members expected to borrow most in 2026–28 have paid more than the rest since October 2024.
description: Ten-year spreads of the 19 euro-area members other than Germany against their deficits, every year from 2009 to 2026: strong in the debt crisis, weak in 2017–20, back since 2021, with the north and east now the large borrowers. A test for October–November 2027.
claim: Deficits are back in euro-area bond prices, at a fraction of their crisis weight. In October–November 2027 the rank correlation between members’ spreads and their 2026 deficits will be at least {{v:line}}, as in every year since 2021 and in none of 2017–20.
evidence: Rank correlation of spreads with the previous year’s deficit: **{{v:rc_crisis_min}}–{{v:rc_crisis_max}}** in 2009–16, **{{v:rc_calm_min}}–{{v:rc_calm_max}}** in 2017–20, **{{v:rc_now_min}}–{{v:rc_now_max}}** in 2021–26. The seven members expected to borrow most in 2026–28 have paid more than the other twelve **every month since October 2024**, after paying less in October–November of every year from 2009 to 2023.
objection: The flip is the south’s crisis premia fading, not deficits being priced.
reply: Holding each member’s 2019 spread fixed, a point of 2025 deficit still comes with {{v:fit_19_act_b}} points more spread (robust t {{v:fit_19_act_t}}). From spring 2024 alone the link is weaker (t {{v:fit_sp24_act_t}}).
disproof: In October–November 2027 the rank correlation between the 19 members’ ten-year spreads and their 2026 deficits (Eurostat, April 2027) is below {{v:line}}.
disproof_short: Rank correlation of October–November 2027 spreads with 2026 deficits below {{v:line}}.
questions: Why does France now pay more than Italy to borrow? | Which euro-area governments pay most to borrow?
status: draft
published: 2026-12-20
run: 60
---

## The short answer

Yes, again, though far more gently than in the debt crisis. In each year since 2021, members that ran larger deficits the year before have tended to pay more to borrow for ten years than members that ran smaller ones. The rank correlation between the two was {{v:rc_now_min}} to {{v:rc_now_max}}. In 2017–20 it was {{v:rc_calm_min}} to {{v:rc_calm_max}}; in the debt crisis, {{v:rc_crisis_min}} to {{v:rc_crisis_max}}. The price is modest: since 2021 each point of GDP of deficit has come with {{v:b_now_min}} to {{v:b_now_max}} points of extra spread, against up to {{v:b_crisis_max}} in the crisis years.

What has changed most is who borrows. The seven members the European Commission expects to run deficits of {{v:seven_fc_min}}% to {{v:seven_fc_max}}% of GDP a year in 2026–28 ({{v:seven_names}}) paid less than the other twelve in October–November of every year from 2009 to 2023. They have paid more in every month since October 2024.

## Background

All euro-area governments borrow in the same currency under one central bank, so the gap between their bond yields is the market’s price for lending to one government rather than another. In the debt crisis of 2010–12 that price followed public finances closely, and for a decade afterwards it carried the crisis with it: from 2013 to 2022 the five members with the highest average spreads over Germany were {{v:top5}}. By 2025 Greece, Portugal and Cyprus were running surpluses, while France, Belgium, Finland and others ran larger deficits.

The European Central Bank’s deposit rate was below zero throughout {{v:dfr_neg_years}}. It has not been below {{v:dfr_low}}% since {{v:dfr_2pct_since}}, despite {{v:n_cuts}} cuts from {{v:dfr_from}}% between June 2024 and June 2025, and it was raised to {{v:dfr_now}}% in 2026.

## Data and method

Yields are the ECB’s ten-year government bond yields used for the euro’s convergence criteria, monthly averages, January 2007 to November 2026. A **spread** is a member’s yield less Germany’s. The 19 members are those other than Germany that used the euro throughout 2023–26 (Bulgaria, a member since 2026, is left out); for each earlier year a member counts from the year it adopted the euro, and Estonia only from 2020, its first full year with a yield.

For each year the script takes each member’s average spread in October and November and its general-government deficit for the year before, as Eurostat now publishes it (October 2026 notification); a first estimate of each year’s deficit is published the following April. The **rank correlation** between the two measures how well deficits order spreads without letting one country’s size dominate; the **slope** of a straight line through them gives the extra spread per point of GDP of deficit. Standard errors are robust to unequal scatter (HC3).

## Findings

The lead chart shows three periods. In 2009–16 deficits ordered spreads strongly. In 2017–20 they barely did. Since 2021 they have done so again, in every year above the test line. The latest year is the weakest of the six: {{v:rc_2026}}, with a slope of {{v:b_2026}} points (robust t {{v:t_2026}}).

{{chart:groups}}

Behind this lies a change of borrowers. Group the members by the Commission’s Autumn 2026 forecasts for 2026–28: seven at {{v:seven_fc_min}}% of GDP or more, twelve at {{v:twelve_fc_max}}% or less. The seven’s median spread was below the twelve’s in October–November of every year from 2009 to 2023, by {{v:hist_gap_max_abs}} to {{v:hist_gap_min_abs}} points (deepest in {{v:hist_gap_min_year}}). It crossed in October 2024 and has been above in all {{v:n_since}} months from then to November 2026, by as little as {{v:gap_min_since}} points ({{v:gap_min_months}}). In November 2026 the medians were {{v:nov_seven}} and {{v:nov_twelve}} points.

These groups are chosen with hindsight, by today’s forecasts, so the flip shows that the members now borrowing most used to be cheap, not that the market prices deficits more than it did. The table shows how much the flip depends on choices made here.

{{v:table_variants}}

^ November 2026 medians (averages in the second row) of ten-year spreads over Germany, percentage points, three decimals. Larger borrowers: forecast deficit at or above the line (4.0% of GDP unless stated). Months at or below zero: of the {{v:n_since}} months from October 2024 to November 2026. Data file: table_variants.csv.

{{v:table_members}}

^ Ten-year spread over Germany, percentage points, average of each window’s monthly figures: 2019 (the year), spring 2024 (March–May), autumn 2026 (October–November). Estonia has no yield for 2019; Croatia had not yet adopted the euro. Forecast deficit: European Commission, Autumn 2026, average of 2026–28; deficit 2025: Eurostat; both per cent of GDP (negative: a surplus).

## The argument

What the data show: since 2021 deficits have ordered euro-area spreads in every year, after four years in which they barely did, and the members borrowing most are no longer the ones that paid most in the crisis.

> The hypothesis here is that, 2017–20 aside, the market has charged for deficits all along, and that what is new is not its judgement but the borrowers it is judging. Why 2017–20 was different is not tested here: the ECB’s rate was negative then, but it was negative in 2021 too, when deficits already ordered spreads again.

The main rival is that nothing new is being priced: the south’s premia from the crisis are wearing off, and the north and east happen to be where the deficits now are. If so, a member’s spread today should depend on where it started, not on its deficit. The table puts both in one straight-line fit across members.

{{v:table_fits}}

^ Least squares across members: autumn 2026 spread on the member’s spread at the start (2019 or spring 2024) and its deficit (the Commission’s forecast for 2026–28, or Eurostat’s actual 2025 figure). Robust (HC3) t. The 2019 rows leave out Estonia and Croatia; “Germany added” includes Germany at a spread of zero and a forecast of {{v:DE_fc}}%. All coefficients: table_fits.csv.

From 2019 the deficit carries weight in every version, including on the 2025 figure alone, which was published before the autumn 2026 yields. From spring 2024 the link is weaker and not clearly different from zero: much of the reordering had happened by then.

## Objections and replies

**The rank correlation is noisy with 19 members.** It is, and 2026’s {{v:rc_2026}} is close to the line. That is why the test is set between the two regimes, below every year since 2021 and above every year of 2017–20, and why it can fail.

**It is all France.** France now pays more than Italy in some months ({{v:fr_above_it_n}} since December 2025, the first in data back to 2007), and its spread rose most. But the flip holds without France, and the 2019 fit gives {{v:fit_19_nofr_b}} without it.

**Germany would be one of the seven.** Its forecast deficit is {{v:DE_fc}}% of GDP, and it pays least. Germany is the benchmark here, so its own deficit cannot move its spread; added to the fit at a spread of zero, it leaves the result unchanged ({{v:fit_19_de_b}}).

**The Baltic states and Finland border Russia.** Without the four, the flip is larger, not smaller.

## Limits

Nineteen members are few and the Baltic bond markets are small. The rank correlation weighs Malta like France. Nothing here measures ratings, politics or the ECB’s bond holdings. The Commission’s older forecasts could not be downloaded, so the yearly record uses actual deficits, not what investors expected at the time.

## Sources

- European Central Bank, Data Portal: long-term interest rates for convergence purposes (IRS) and the deposit facility rate (FM). Read 20 December 2026.
- Eurostat, government deficit and debt (gov_10dd_edpt1), October 2026 notification. Read 20 December 2026.
- European Commission, AMECO database, Autumn 2026 (net lending under the excessive deficit procedure, UBLGE; gross debt, UDGG). Read 20 December 2026.
- European Central Bank, [Which countries use the euro](https://www.ecb.europa.eu/euro/intro/html/index.en.html) (the year each member adopted the euro). Read 20 December 2026.
- Data and the script for every figure: [data page](../../data/#euro-yields-and-deficits), `analysis/euro-yields-and-deficits/`.

## Revision history

- 20 December 2026: first published.

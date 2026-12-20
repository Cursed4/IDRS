---
title: Are bond markets judging euro-area governments by their deficits?
topic: Bond markets
standfirst: Only weakly. Since spring 2024 the extra yield members pay over Germany has fallen and risen as a block, and how much each government is set to borrow explains little of who moved most. France is the exception.
summary: From spring 2024 to summer 2026, {{v:n_fell1}} of {{v:n_members}} euro-area spreads over Germany fell (median {{v:med_p1}}%), and {{v:n_rose2}} rose in the autumn 2026 sell-off (median +{{v:med_p2}}%); the Commission’s deficit forecasts explain {{v:fit_p1_fdef_all_r2}}% and {{v:fit_p2_fdef_all_r2}}% of the differences.
description: Ten-year yields of the 19 euro-area members other than Germany against the European Commission’s Autumn 2026 deficit forecasts, spring 2024 to November 2026, with the 2008–2025 record and a test on the year to October–November 2027.
claim: Since spring 2024 the bond market has moved euro-area borrowing costs as a block and has barely re-ranked governments by their deficits, France aside. Over the year to October–November 2027, deficit forecasts will again explain less than a third of the differences between members.
evidence: Spreads over Germany fell for **{{v:n_fell1}} of {{v:n_members}}** members from spring 2024 to summer 2026 (median {{v:med_p1}}%) and rose for **{{v:n_rose2}}** in the autumn sell-off (median +{{v:med_p2}}%). Forecast deficits explain **{{v:fit_p1_fdef_all_r2}}%** and **{{v:fit_p2_fdef_all_r2}}%** of the differences; {{v:fit_p1_fdef_nofr_r2}}% and {{v:fit_p2_fdef_nofr_r2}}% without France.
objection: A common swing is itself fiscal pricing: spreads already reflect each government’s finances.
reply: True of levels, so changes are measured in per cent of each spread. In 2009–10 deficits explained {{v:hist_0910_r2}}% of a year’s changes; since 2024, at most {{v:max_r2_fdef}}%.
disproof: Autumn 2026 deficit forecasts explain more than a third of members’ percentage spread changes from October–November 2026 to October–November 2027, with a slope above {{v:line_b}}% a point of GDP. On actual deficits, {{v:hist_hits}} of the {{v:hist_n}} years since 2008 did.
disproof_short: Deficit forecasts explain more than a third of members’ spread changes from October–November 2026 to October–November 2027.
questions: Why does France now pay more than Italy to borrow? | Did euro-area yields rise while the ECB cut?
status: draft
published: 2026-12-20
run: 60
---

## The short answer

Not much. Every euro-area government pays some extra yield over Germany to borrow for ten years. Between spring 2024 and summer 2026 that spread fell for {{v:n_fell1}} of the {{v:n_members}} members, by a median {{v:med_p1_abs}}%. In the sell-off of autumn 2026 it rose for {{v:n_rose2}}, by a median {{v:med_p2}}%. Members with big deficits mostly moved with the rest: of the {{v:n_big}} that the European Commission expects to borrow 4% of GDP a year or more in 2026–28, {{v:n_big_fell}} saw their spreads fall, by {{v:fell1_min_big}}% to {{v:fell1_max_big}}% against a median of {{v:med_p1_abs}}%.

The Commission’s deficit forecasts explain {{v:fit_p1_fdef_all_r2}}% of the differences between members in the first phase and {{v:fit_p2_fdef_all_r2}}% in the second. France carries much of even that. Its spread rose {{v:FR_p1_abs}}% in the first phase when the line fitted on the other members predicts {{v:fr_pred_p1}}%, and since December 2025 France has at times paid more than Italy, for the first time in data back to 2007.

## Background

The euro-area members share one central bank and one policy rate, so differences in their borrowing costs come from the market’s view of each government, from the size and liquidity of its bond market, and from the euro-wide appetite for risk. The question here is how much of the movement since 2024 reflects a judgement on public finances.

Spring 2024 is the natural starting point: the European Central Bank cut its deposit rate for the first time on 12 June 2024 and made {{v:n_cuts}} cuts in all, from {{v:dfr_spring24}}% to {{v:dfr_low}}% by June 2025, before raising it to {{v:dfr_now}}% in two steps in June and September 2026. Over the same span the ten-year yield of every member rose, by {{v:min_yield_chg}} ({{v:min_yield_name}}) to {{v:max_yield_chg}} points; Germany’s rose {{v:DE_yield_chg}} points, more than all but {{v:n_above_DE_chg}} of the others. The rise sat at the long end: on the ECB’s curve for AAA-rated government bonds, the ten-year yield rose {{v:aaa10_chg}} points and the two-year {{v:aaa2_chg}}.

{{chart:curve}}

## Data and method

Ten-year yields are the ECB’s long-term interest rates for convergence purposes, monthly averages for each member, from January 2007 to November 2026. A member’s **spread** is its yield less Germany’s. Three windows are compared: **spring 2024** (March–May, the three months before the first cut), **summer 2026** (June–August, before the sell-off) and **autumn 2026** (October–November, the latest months). Changes are in per cent of each member’s own spread, so that a market-wide move that scales every spread up or down by the same proportion counts as no re-ranking at all.

The fiscal measures are the Commission’s Autumn 2026 forecast of each government’s deficit, averaged over 2026–28 (AMECO, November 2026), and gross debt at the end of 2025 (Eurostat’s October 2026 notification). The forecasts stand in for what investors expected; the Commission’s earlier vintages could not be downloaded. The 19 members are those, other than Germany, that used the euro throughout 2024–26; Bulgaria, a member since 2026, is left out. Each fit is a straight line across the 19 members, and its R² is the share of the differences between members that the line accounts for.

## Findings

The lead chart shows the pattern: the median spread of the members other than France and Italy fell from {{v:med17_s0}} to {{v:med17_s1}} points and rose back to {{v:med17_s2}}; Italy’s followed it down and up, while France’s rose throughout, from {{v:FR_s0}} to {{v:FR_s1}} and then {{v:FR_s2}} points. (The chart’s end labels are November’s monthly figures; the text uses window averages.)

{{chart:phases}}

The bar chart gives each member’s two changes. In the first phase, three members broke from the pack: France ({{v:FR_p1}}%), Lithuania ({{v:LT_p1}}%) and Belgium (no change). All three are among the larger borrowers in the Commission’s forecast. But so are Estonia, Finland, Latvia and Slovakia, whose spreads fell by between {{v:fell1_min_big}}% and {{v:fell1_max_big}}%, while Greece, the most indebted member and forecast to run a surplus, fell by less than the median ({{v:GR_p1}}%).

{{v:table_fits}}

^ Straight-line fits across members. Change in each member’s spread over Germany, per cent, on the measure shown. Slope: percentage points of change per point of GDP. The Baltic states’ ten-year markets are small, so they are also left out in turn. Full results, with standard errors: data file table_fits.csv.

In the autumn sell-off the tilt was towards debt rather than deficits: Italy’s spread rose {{v:IT_p2}}%, Belgium’s {{v:BE_p2}}% and France’s {{v:FR_p2}}%, and debt explains {{v:fit_p2_debt_all_r2}}% of the differences ({{v:fit_p2_debt_nobal_r2}}% without the Baltic states). Even here, the members moved together more than apart: {{v:n_rose2}} of {{v:n_members}} spreads rose, and only {{v:not_rose2}} did not.

{{v:table_members}}

^ Spreads over Germany, percentage points, average of each window’s monthly figures. Deficit forecast: European Commission, Autumn 2026, average of 2026–28, per cent of GDP. Debt: Eurostat, end-2025, per cent of GDP. Sorted by the deficit forecast.

## The argument

What the data show: since spring 2024 the euro-area spreads have moved mostly as one, and the differences between members line up only loosely with what the Commission expects them to borrow. Two-thirds or more of the differences are left unexplained in every fit in the table, and without France the deficit forecasts never explain more than {{v:fit_p1_fdef_nofr_r2}}%.

> The hypothesis here is that, outside a crisis, euro-area spreads are driven by one euro-wide appetite for sovereign risk, applied to a ranking of governments that changes slowly, and that new fiscal information moves a member only when it is large and persistent and the market doubts it will be corrected. France, with a forecast deficit of {{v:FR_fdef}}% and debt of {{v:FR_debt}}% of GDP, is the case where it did. This is an inference from the pattern, not something the data prove: why France and not Belgium, with almost the same figures, is not answered here.

The main rival is that the market does price fiscal news, and the forecasts used here are a poor measure of it. That rival predicts a clear slope on any reasonable fiscal measure; the slope on forecast deficits is positive but weak (t {{v:fit_p1_fdef_all_t}} in the first phase, {{v:fit_p1_fdef_nofr_t}} without France), and on debt it is weaker still in the first phase (R² {{v:fit_p1_debt_all_r2}}%, {{v:fit_p1_debt_nobal_r2}}% without the Baltic states).

The record since 2008 shows what re-ranking looks like. For each year from October–November to October–November, the script fits percentage spread changes on that year’s actual deficits. Only one year, 2009–10, when the debt crisis began, shows a fit with an R² above a third and a slope above {{v:line_b}}% a point ({{v:hist_0910_r2}}%, {{v:hist_0910_b}}% a point). In the latest year, October–November 2025 to October–November 2026, the R² was {{v:hist_last_r2}}%.

## Objections and replies

**Spreads are measured against Germany, whose own borrowing plans moved its yield.** Germany’s forecast deficit for 2026–28 is {{v:DE_fdef}}% of GDP and its yield rose more than most. Measured instead against the median member’s change in yield, with Germany included, each point of forecast deficit came with {{v:pts_b}} basis points more on the ten-year yield from spring 2024 to autumn 2026 (t {{v:pts_t}}, R² {{v:pts_r2}}%) and {{v:pts_nofr_b}} without France (t {{v:pts_nofr_t}}, R² {{v:pts_nofr_r2}}%). The answer does not depend on the benchmark.

**Nineteen members are too few to find a modest effect.** Partly true: a slope of a few per cent a point could exist and be missed. The claim is about size, not existence: whatever the true slope, the differences it would explain are small next to the common moves.

**The forecasts were made after the moves.** The Commission’s November 2026 forecasts include the cost of higher yields, which pushes forecast deficits up most where yields rose most. That would make the fit look stronger, not weaker.

**The test uses forecasts, the record uses actual deficits.** Yes; the Commission’s older forecasts could not be downloaded. Actual deficits are what forecasts aim at, so the record shows how often re-ranking of this size occurred, not exactly how the test would have scored.

## Limits

Percentage changes are noisy where spreads are small: the Netherlands’ spread fell from {{v:NL_s0}} to {{v:NL_s1}} points, which is {{v:NL_p1}}%. The fits weight every member equally, whatever the size of its debt. Nothing here measures political events, ratings or the ECB’s purchases and backstop, any of which could lie behind France’s premium or the common moves. The windows are averages of monthly yields, so moves within a month are not seen.

## Sources

- European Central Bank, Data Portal: long-term interest rates for convergence purposes (IRS), euro-area yield curve for AAA-rated government bonds (YC), deposit facility rate (FM). Read 20 December 2026.
- Eurostat, government deficit and debt (gov_10dd_edpt1), October 2026 notification. Read 20 December 2026.
- European Commission, AMECO database, Autumn 2026 vintage (net lending under the excessive deficit procedure, UBLGE; gross debt, UDGG). Read 20 December 2026.
- European Central Bank, [Which countries use the euro](https://www.ecb.europa.eu/euro/intro/html/index.en.html) (Bulgaria from 2026). Read 20 December 2026.
- Data and the script for every figure: [data page](../../data/#euro-yields-and-deficits), `analysis/euro-yields-and-deficits/`.

## Revision history

- 20 December 2026: first published.

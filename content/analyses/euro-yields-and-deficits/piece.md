---
title: Are bond markets judging euro-area governments by their deficits?
topic: Bond markets
standfirst: Mostly not. Among the large euro-area borrowers, spreads have followed debt, not deficits, in every year since 2011, and they still do. France, which now pays the most of the ten with only the third-highest debt, is the exception.
summary: Among the ten euro-area members with debt above €200bn, spreads over Germany have ranked more closely with debt than with deficits in every year since 2011 (rank correlation {{v:ten_debt_min}} to {{v:ten_debt_max}}; {{v:ten_debt_2026}} in 2026); France is the exception.
description: Ten-year spreads of the ten largest euro-area borrowers against their debt, their deficits and their deficits before interest, every year from 2009 to 2026, with all 19 members as a check, France’s break from the order, and a test for October–November 2027.
claim: Among the euro area’s large borrowers, the bond market ranks governments by their debt, not their deficits, and will still do so in October–November 2027. France is the exception.
evidence: For the ten members with debt above €200bn, the rank correlation of spreads with debt was **{{v:ten_debt_min}} to {{v:ten_debt_max}}** in every year from 2011 to 2026, above that with deficits every year. In 2026: **{{v:ten_debt_2026}}** for debt, {{v:ten_def_2026}} for deficits, {{v:ten_prim_2026}} for deficits before interest.
objection: France and Belgium, with the largest deficits, have seen the largest rises: the market is starting to judge deficits.
reply: Holding debt fixed, deficits add to the ranking in October–November of 2024–26 ({{v:pdef_ten_2024_2026}}) but not on whole-year averages ({{v:pdef_ten_2024_2026_year}}), and the debt ranking has not weakened.
disproof: In October–November 2027 the ten’s spreads rank with their 2026 debt (Eurostat, April 2027) at below {{v:line}}, or less closely than with their 2026 deficits. That happened in 2009 and 2010, and in no year since.
disproof_short: The ten’s spreads rank with 2026 debt below {{v:line}}, or less closely than with deficits, in October–November 2027.
questions: Why does France now pay more than Italy to borrow? | Which euro-area governments pay most to borrow?
status: draft
published: 2026-12-20
run: 60
---

## The short answer

Mostly not. Take the ten euro-area members whose governments owe more than €200bn ({{v:ten_names}}). In every year from 2011 to 2026, the order of their ten-year borrowing costs over Germany followed the order of their debt more closely than the order of their deficits. The rank correlation with debt was {{v:ten_debt_min}} to {{v:ten_debt_max}}, where 1 would mean the same order exactly; in 2026 it was {{v:ten_debt_2026}}, against {{v:ten_def_2026}} for deficits and {{v:ten_prim_2026}} for deficits before interest.

France is the exception. It now pays the most of the ten, though its debt is the third-highest, and since December 2025 it has at times paid more than Italy, in {{v:fr_above_it_n}} months: the first in data back to 2007. Greece breaks the order the other way, paying fourth-most with the highest debt and a surplus.

## Background

All euro-area governments borrow in the same currency under one central bank, so the extra yield one pays over Germany is the market’s price for its risk. Two measures of public finances compete for the explanation. Debt is the stock: what a government owes, relative to its economy. The deficit is the flow: how much it adds each year. The question here is which of the two the market’s ranking of governments follows.

## Data and method

Yields are the ECB’s ten-year government bond yields used for the euro’s convergence criteria, monthly averages, 2007 to November 2026. A **spread** is a member’s yield less Germany’s; a year’s spread is its October–November average, with whole-year averages as a check. Debt, deficit and interest are Eurostat’s figures for the year before, as now published (October 2026 notification); the deficit before interest is the deficit less interest paid.

The main sample is **the ten** members whose government debt was above €200bn at the end of 2025 (AMECO, Autumn 2026). All ten used the euro throughout. The other nine members have far smaller government debts, and four of them adopted the euro after 2009; they are shown as a check. The measure is the **rank correlation** (Spearman’s) across members, which asks only whether the order matches, so a single large spread such as Greece’s in 2012 does not dominate it. A **partial** correlation holds debt fixed and asks whether deficits add anything.

## Findings

The lead chart shows the pattern. In 2009 and 2010, as the debt crisis began, deficits ordered spreads better than debt did ({{v:ten_def_2009}} and {{v:ten_def_2010}}, against {{v:ten_debt_2009}} and {{v:ten_debt_2010}}). From 2011 debt took over and has stayed ahead every year. Deficits mattered more in some years than others (2017–23: {{v:ten_def_2017_2023}}), and deficits before interest, which strip out the higher interest bills that high spreads themselves cause, matter least of all.

{{chart:ten}}

In autumn 2026, {{v:n_within_one}} of the ten sit within one place of where their debt would put them. The two that do not are France and Greece.

{{v:table_ten}}

^ Debt and deficits: Eurostat, 2025, per cent of GDP (negative deficit: a surplus). Spreads over Germany, percentage points: 2019 average and October–November 2026 average. Ranks from 1 (highest).

The table below repeats the yearly measure in three ways. With whole-year averages the picture is the same from 2012; in 2011 deficits rank slightly ahead ({{v:y2011_def}} against {{v:y2011_debt}}). Across all 19 members it is weaker: spreads follow debt less closely ({{v:all_debt_min}} to {{v:all_debt_max}} since 2011), and in 2026 debt ranks them only a little better than deficits do ({{v:all_debt_2026}} and {{v:all_def_2026}}).

{{v:table_robust}}

^ Rank correlation of spreads with each measure of the year before, lowest to highest over the years shown. “Deficit, debt held”: partial rank correlation of spreads with deficits holding debt fixed. Every year and version: table_yearly_all_versions.csv.

## The argument

What the data show: the market’s ranking of the large euro-area borrowers has followed their debt since 2011, through the calm of 2017–20, the pandemic and the rate rises, and it still does. Deficits, and especially deficits before interest, track the ranking less well.

> The hypothesis here is that investors treat the debt ratio as the slow-moving measure of whether a government can pay, and a single year’s deficit as noise around it, unless the deficit is large, lasting and seen as hard to cut. France, with a deficit of {{v:FR_def}}% of GDP in 2025 and a spread that rose from {{v:FR_s19}} points in 2019 to {{v:FR_s26}} in autumn 2026, may be that case. Belgium, with almost the same deficit ({{v:BE_def}}%) and lower debt, pays less than France and sits close to its debt rank, so a deficit alone does not explain France.

The main rival is that the market has started to judge deficits: the members with the largest deficits, France and Belgium, saw the largest rises. Held against debt, deficits do add something in October–November of 2024–26 ({{v:pdef_ten_2024_2026}}), after adding little in 2017–23 ({{v:pdef_ten_2017_2023}}). But on whole-year averages the same measure is {{v:pdef_ten_2024_2026_year}}, and the debt ranking has not weakened. The rival is not ruled out; the test is built to catch it.

## Objections and replies

**Ten members are too few.** A rank correlation of ten is noisy, which is why the claim is about sixteen years, not one, and why the test line sits well below every year since 2011. Leaving out any one member, the lowest debt correlation since 2011 is {{v:ten_loo_min}}.

**Debt and spreads feed each other.** Higher spreads raise interest bills and, over time, debt. That would strengthen the link with debt over time, so the link is not proof of a judgement. For the deficit the same loop is faster, through the interest bill, which is why the deficit before interest is shown.

**The test only checks that nothing changes.** It checks that the order still follows debt, which is the claim. It would have failed in 2009 and 2010, when deficits took over, and it fails if they take over again.

## Limits

The sample is ten members, chosen by the size of their debt today. Nothing here measures ratings, politics, the ECB’s bond holdings or market liquidity, any of which could lie behind France’s position. The deficits are the figures as now published, not the first estimates investors saw at the time.

## Sources

- European Central Bank, Data Portal: long-term interest rates for convergence purposes (IRS). Read 20 December 2026.
- Eurostat, government deficit and debt (gov_10dd_edpt1): net lending, gross debt and interest payable, October 2026 notification. Read 20 December 2026.
- European Commission, AMECO database, Autumn 2026 (gross debt in euros, UDGG). Read 20 December 2026.
- European Central Bank, [Which countries use the euro](https://www.ecb.europa.eu/euro/intro/html/index.en.html) (the year each member adopted the euro). Read 20 December 2026.
- Data and the script for every figure: [data page](../../data/#euro-yields-and-deficits), `analysis/euro-yields-and-deficits/`.

## Revision history

- 20 December 2026: first published.

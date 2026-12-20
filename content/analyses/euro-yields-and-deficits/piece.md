---
title: Are bond markets judging euro-area governments by their deficits?
topic: Bond markets
standfirst: For the direction, yes; for the level, no. Among the large euro-area borrowers, debt still sets the order of spreads over Germany, but since 2019 the spreads of governments borrowing more before interest have risen more, every year.
summary: Among the ten euro-area members with debt above €200bn, spreads have followed debt in every year since 2011, while since 2019 their yearly changes have followed deficits before interest (rank correlation {{v:chg_recent_min}} to {{v:chg_recent_max}}, positive in every year).
description: Ten-year spreads of the ten largest euro-area borrowers against their debt and deficits, 2009 to 2026: levels follow debt, and since 2019 changes follow deficits before interest. Robust to size cut-offs, windows and leaving members out; weaker across all members. A test for the year to October–November 2027.
claim: Among the euro area’s large borrowers, debt sets the order of spreads and, since 2019, deficits set the direction. In the year to October–November 2027, spreads will again rise more where 2026 deficits before interest were larger.
evidence: For the ten members with debt above €200bn, spreads have ranked with debt at **{{v:ten_debt_min}} to {{v:ten_debt_max}}** in every year since 2011. Their yearly changes have ranked positively with the previous year’s deficit before interest in **every year from 2019 to 2026** ({{v:chg_recent_min}} to {{v:chg_recent_max}}), against {{v:chg_early_pos}} years in {{v:chg_early_n}} before.
objection: The direction is only the south’s crisis premia fading: members with high debt and small deficits started from high spreads.
reply: Holding each year’s starting spread fixed, the link stays positive in every year since 2019 ({{v:chg_recent_partial_min}} to {{v:chg_recent_partial_max}}).
disproof: From October–November 2026 to October–November 2027, the change in the ten’s spreads ranks at zero or below with their 2026 deficits before interest (Eurostat, April 2027). That happened in {{v:chg_early_nonpos}} of {{v:chg_early_n}} years from 2011 to 2018, and in none since.
disproof_short: The ten’s spread changes to October–November 2027 rank at zero or below with their 2026 deficits before interest.
questions: Why does France now pay more than Italy to borrow? | Which euro-area governments pay most to borrow?
status: draft
published: 2026-12-20
run: 60
---

## The short answer

For the direction, yes; for the level, no. Take the ten euro-area members whose governments owe more than €200bn ({{v:ten_names}}). The order of their ten-year borrowing costs over Germany has followed the order of their debt in every year since 2011, more closely than the order of their deficits. But the year-to-year moves have followed deficits. In every year from 2019 to 2026, members that ran larger deficits before interest the year before saw their spreads rise more, or fall less, than the others.

So France, with the third-highest debt of the ten but a deficit before interest of {{v:FR_prim}}% of GDP in 2025, now pays the most, and since December 2025 it has at times paid more than Italy, which runs a surplus before interest ({{v:IT_prim}}%). In data back to 2007 that had not happened before.

## Background

All euro-area governments borrow in the same currency under one central bank, so the extra yield one pays over Germany is the market’s price for its risk. Two measures of public finances compete. Debt is the stock: what a government owes, relative to its economy. The deficit is the flow: what it adds each year. The deficit before interest (the primary deficit) leaves out interest payments, which depend partly on the spread itself, and shows whether a government is adding to its debt through its own spending and taxes.

## Data and method

Yields are the ECB’s ten-year government bond yields used for the euro’s convergence criteria, monthly averages, 2007 to November 2026. A **spread** is a member’s yield less Germany’s; a year’s spread is its October–November average. Debt is Eurostat’s figure at the end of the year before; deficits and interest are for that year, as now published (October 2026 notification).

The main sample is **the ten** members whose government debt was above €200bn at the end of 2025 (AMECO, Autumn 2026); all ten used the euro throughout. The other nine have far smaller debts, and four of them adopted the euro after 2009; they are a check. The measure is the **rank correlation** (Spearman’s) across members, which asks only whether two orderings match, so one extreme spread cannot dominate. For **levels**, it compares each year’s spreads with debt and with the deficit. For **changes**, it compares each member’s change in spread over the year with its deficit before interest the year before.

## Findings

The lead chart shows the changes. From 2011 to 2018 the link between a year’s change in spread and the deficit before interest went either way: positive in {{v:chg_early_pos}} years of {{v:chg_early_n}}. From 2019 it has been positive every year, {{v:chg_recent_min}} to {{v:chg_recent_max}} ({{v:chg_2026}} in 2026). Over the whole span from 2019 to autumn 2026, the change in spread ranks at {{v:long_prim}} with the 2025 deficit before interest and at {{v:long_debt}} with debt.

{{chart:levels}}

The levels tell a different story. In 2009 and 2010, as the debt crisis began, deficits ordered spreads better than debt did ({{v:ten_def_2009}} and {{v:ten_def_2010}}, against {{v:ten_debt_2009}} and {{v:ten_debt_2010}}). From 2011 debt has stayed ahead every year, at {{v:ten_debt_min}} to {{v:ten_debt_max}}; in 2026, {{v:ten_debt_2026}} against {{v:ten_def_2026}}. In autumn 2026, {{v:n_within_one}} of the ten sit within one place of their rank by debt; the two that do not are France (first by spread, third by debt) and Greece (fourth by spread, first by debt).

{{v:table_ten}}

^ Debt and deficit before interest: Eurostat, 2025, per cent of GDP (negative: a surplus before interest). Spread over Germany, percentage points: October–November 2026 average, and its change from the 2019 average.

The table below repeats both counts under other choices. Among the large borrowers the pattern largely survives: whatever the size cut-off, averaging or member left out, the levels follow debt ahead of deficits in {{v:large_lev_min}} to {{v:large_lev_max}} of 16 years, and the changes are positive in {{v:large_chg_min}} to {{v:large_chg_max}} of 8. Across all members of the time it is weaker: the levels follow debt ahead of deficits in only {{v:rob_all_levels}} of 16 years (deficits ranked ahead in {{v:all_def_ahead}}, including 2021–25), and the changes are positive in {{v:rob_all_changes}} of 8.

{{v:table_robust}}

^ Levels: years from 2011 to 2026 in which spreads rank more closely with debt than with the deficit. Changes: years from 2019 to 2026 in which the one-year change in spread ranks positively with the previous year’s deficit before interest. Size cut-offs use government debt in euros at the end of 2025. Every year, every version: data files.

## The argument

What the data show: among the large borrowers, debt has set the order of spreads since 2011, and since 2019 the deficit before interest has set which way each spread moves. The first is a stable fact; the second is eight years old and modest in size, with rank correlations no higher than {{v:chg_recent_max}}.

> The hypothesis here is that the market sets the level of a government’s premium by what it owes, and moves it by whether the debt is being brought under control. A government that runs a surplus before interest, as Italy, Greece and Portugal did in 2025, is seen as paying its way even with high debt; one that runs a deficit before interest, as France and Belgium did, is adding to it. Why this has mattered since 2019 and not before is not tested here.

The main rival is that nothing is being judged: the south’s premia from the debt crisis are wearing off, and it is the south that now runs surpluses. If so, the moves should depend on where spreads started, not on deficits. Holding each year’s starting spread fixed, the link stays positive in every year since 2019 ({{v:chg_recent_partial_min}} to {{v:chg_recent_partial_max}}), so the fading of old premia does not account for it.

## Objections and replies

**Ten members are too few.** Each year’s figure is noisy, which is why the claim rests on eight years in a row rather than one. Leaving out any one member, the changes are positive in at least {{v:loo_c_min}} of the 8 years.

**Spreads and deficits feed each other.** Higher spreads raise interest bills and so the deficit. The deficit before interest leaves that out, and the change is set against the year before.

**A pass in 2027 proves little.** True: the link was positive in {{v:chg_early_pos}} of 8 years before 2019. The test is built so that a failure would count against the claim; a pass only extends the run.

## Limits

The sample is ten members, chosen by the size of their debt today, and the pattern is weaker across all members. Nothing here measures ratings, politics, the ECB’s bond holdings or market liquidity, any of which could lie behind France’s rise. The deficits are the figures as now published, not the first estimates investors saw at the time.

## Sources

- European Central Bank, Data Portal: long-term interest rates for convergence purposes (IRS). Read 20 December 2026.
- Eurostat, government deficit and debt (gov_10dd_edpt1): net lending, gross debt and interest payable, October 2026 notification. Read 20 December 2026.
- European Commission, AMECO database, Autumn 2026 (gross debt in euros, UDGG). Read 20 December 2026.
- European Central Bank, [Which countries use the euro](https://www.ecb.europa.eu/euro/intro/html/index.en.html) (the year each member adopted the euro). Read 20 December 2026.
- Data and the script for every figure: [data page](../../data/#euro-yields-and-deficits), `analysis/euro-yields-and-deficits/`.

## Revision history

- 20 December 2026: first published.

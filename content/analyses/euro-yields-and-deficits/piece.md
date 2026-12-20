---
title: Are bond markets judging euro-area governments by their deficits?
topic: Bond markets
standfirst: Only at the margin. Among the large euro-area borrowers, debt still matches the order of spreads over Germany. Since 2019, spreads have tended to rise more, or fall less, where governments borrowed more before paying interest, but the link is modest and leans on France.
summary: Among the ten euro-area members other than Germany with debt above €200bn, spreads have ranked with debt in every year since 2011; since 2019 their yearly changes have gone with deficits before interest (about {{v:pool_recent}} basis points per point of GDP), a modest link that leans on France.
description: Ten-year spreads of the ten largest euro-area borrowers after Germany against their debt and deficits, 2009 to 2026: levels match debt; since 2019, changes have gone modestly with deficits before interest. Robustness across cut-offs, windows, measures and members, and a test for the year to October–November 2027.
claim: Among the large euro-area borrowers, debt matches the order of spreads, and since 2019 the moves have gone with deficits before interest. Holding starting spreads fixed, that will hold again in the year to October–November 2027.
evidence: For the ten members after Germany with debt above €200bn, spreads ranked with debt at **{{v:ten_debt_min}} to {{v:ten_debt_max}}** every year since 2011. Since 2019 their yearly changes have gone with deficits before interest, by about **{{v:pool_recent}} basis points** per point of GDP ({{v:pool_lo}} to {{v:pool_hi}}), against {{v:pool_early}} in 2011–18.
objection: It is France, and luck: modest yearly links on ten members, from a start year chosen after looking.
reply: Partly. Without France the yearly link since 2023 is near zero; relabelling the members at random gives eight positive years in {{v:perm_p}}% of draws.
disproof: Holding starting spreads fixed, the change from October–November 2026 to 2027 ranks at zero or below with 2026 deficits before interest (Eurostat, April 2027). That happened in {{v:partial_early_nonpos}} of 8 years in 2011–18, and none since.
disproof_short: Holding starting spreads fixed, the ten’s spread changes to October–November 2027 rank at zero or below with 2026 deficits before interest.
questions: Why does France now pay more than Italy to borrow? | Which euro-area governments pay most to borrow?
status: draft
published: 2026-12-20
run: 60
---

## The short answer

Only at the margin. Take the ten euro-area members other than Germany whose governments owe more than €200bn ({{v:ten_names}}). The order of their ten-year borrowing costs over Germany has matched the order of their debt in every year since 2011, more closely than the order of their deficits.

What deficits have gone with is the direction. From October–November 2019 to October–November 2026, the members that borrowed more before paying interest saw their spreads rise more, or fall less: the change ranks {{v:long_prim}} with the 2025 deficit before interest. Year by year the link is modest, about {{v:pool_recent}} basis points of spread for each point of GDP, and since 2023 it rests on France. France, with the third-highest debt of the ten but a deficit before interest of {{v:FR_prim}}% of GDP in 2025, now pays the most, and since December 2025 it has at times paid more than Italy, which ran a surplus before interest of {{v:IT_prim_abs}}% of GDP. In data back to 2007 that had not happened before.

## Background

All euro-area governments borrow in the same currency under one central bank, so the extra yield one pays over Germany is the market’s price for its risk. Two measures of public finances compete. Debt is the stock: what a government owes, relative to its economy. The deficit is the flow: what it adds each year. The deficit before interest (the primary deficit) leaves out interest payments, which depend partly on the spread itself, and shows whether a government is adding to its debt through its own spending and taxes.

## Data and method

Yields are the ECB’s ten-year government bond yields used for the euro’s convergence criteria, monthly averages, 2007 to November 2026. A **spread** is a member’s yield less Germany’s; a year’s spread is its October–November average. Debt is Eurostat’s figure at the end of the year before; deficits and interest are for that year, as now published (October 2026 notification).

The main sample is **the ten**: the members other than Germany, the benchmark, whose government debt was above €200bn at the end of 2025 (AMECO, Autumn 2026). All ten used the euro throughout. The other nine members have far smaller debts, and four of them adopted the euro after 2009; they are a check.

The measure is the **rank correlation** (Spearman’s, ties averaged) across members, which asks only whether two orderings match. For **levels**, it compares each year’s spreads with debt and with the deficit. For **changes**, it compares each member’s change in spread over the year with its deficit before interest the year before, and the **partial** version holds each member’s starting spread fixed, so that spreads moving in proportion to their level, or old premia fading, do not count. A pooled fit across all members and years, with the starting spread and a separate constant for each year, gives the size in basis points.

## Findings

The lead chart shows the yearly changes. From 2011 to 2018 the link between a year’s change in spread and the deficit before interest went either way: positive in {{v:chg_early_pos}} years of {{v:chg_early_n}}. From 2019 it has been positive every year, {{v:chg_recent_min}} to {{v:chg_recent_max}}, and so has the partial version ({{v:chg_recent_partial_min}} to {{v:chg_recent_partial_max}}).

These are modest figures: with ten members no single year’s correlation is far from chance, and the eight years are not independent, because the members with deficits before interest were much the same each year. Relabelling which member carries which deficit record at random, keeping each record intact, gives eight positive years in a row in {{v:perm_p}}% of {{v:perm_draws}} draws.

The pooled fit puts the size at about {{v:pool_recent}} basis points of extra spread change a year for each point of GDP of deficit before interest in 2019–26 (country-resampled range {{v:pool_lo}} to {{v:pool_hi}}), against {{v:pool_early}} in 2011–18. Without France it is {{v:pool_recent_nofr}}. Over the whole span from October–November 2019 to 2026 the change ranks {{v:long_prim}} with the 2025 deficit before interest ({{v:long_prim_nofr}} without France, {{v:long_partial}} holding the 2019 spread) and {{v:long_debt}} with debt. But year by year, without France, the link for 2023–26 is {{v:nofr_2023_2026}}, and in 2026 the year’s change ranked more closely with debt ({{v:chg_debt_2026}}) than with deficits.

{{chart:levels}}

The levels tell a different story. In 2009 and 2010, as the debt crisis began, deficits ordered spreads better than debt did ({{v:ten_def_2009}} and {{v:ten_def_2010}}, against {{v:ten_debt_2009}} and {{v:ten_debt_2010}}). From 2011 debt has stayed ahead every year, at {{v:ten_debt_min}} to {{v:ten_debt_max}}; in 2026, {{v:ten_debt_2026}} against {{v:ten_def_2026}}. In autumn 2026, {{v:n_within_one}} of the ten sit within one place of their rank by debt; the two that do not are France (first by spread, third by debt) and Greece (fourth by spread, first by debt).

{{v:table_ten}}

^ Sorted by debt. Debt and deficit before interest: Eurostat, 2025 (negative: a surplus before interest). Spread over Germany: October–November 2026 average, and its change from October–November 2019.

The table below repeats the counts under other choices. Among the large borrowers the levels result survives almost every version. The changes are more fragile: with the headline deficit, which includes interest, they are positive in {{v:rob_head_changes}} of 8 years, and without France and Greece in {{v:rob_nofrgr_changes}}. Holding the starting spread fixed, they stay positive in at least 6 of 8 in every version. Across all members of the time both results are weaker: levels follow debt ahead of deficits in only {{v:rob_all_levels}} of 16 years.

{{v:table_robust}}

^ Levels: years from 2011 to 2026 in which spreads rank more closely with debt than with the deficit. Changes: years from 2019 to 2026 in which the one-year change in spread ranks positively with the previous year’s deficit (before interest unless stated). Starting spread held: the same, holding each member’s spread at the start of the year fixed. Whole year: January–December, January–November for 2026. Size cut-offs use government debt in euros at the end of 2025, Germany excluded.

## The argument

What the data show: among the large borrowers, debt has matched the order of spreads since 2011, and since 2019 the moves have gone, modestly, with deficits before interest. The second finding is eight years old, about {{v:pool_recent}} basis points per point of GDP, and in its latest years mostly a French one.

> The hypothesis here is that the market sets the level of a government’s premium by what it owes, and adjusts it by whether the debt is being brought under control. A government running a surplus before interest, as Italy, Greece and Portugal did in 2025, is seen as paying its way even with high debt; one running a deficit before interest, as France and Belgium did, is adding to it. If deficits were fully priced when published, spreads would not drift with them year after year; a steady drift suggests the market learns slowly, or that something not measured here, such as politics or ratings, moves with deficits. Why the link appeared in 2019 is not tested.

The main rival is that nothing is being judged: the south’s premia from the debt crisis are wearing off, and it is the south that now runs surpluses. If so, the moves should depend on where spreads started, not on deficits. Holding each year’s starting spread fixed, the link stays positive in every year since 2019, so the fading of old premia does not by itself explain it.

## Objections and replies

**Spreads and deficits feed each other.** Higher spreads raise interest bills and so the deficit. The deficit before interest leaves that out, and the change is set against the year before.

**The test barely separates the claim from chance.** A pass is weak evidence: the partial was positive in {{v:partial_early_pos}} of 8 years before 2019. The test is built so that a failure would count against the claim, while a pass only extends the run.

**Greece’s and Ireland’s debt ratios mislead.** Much of Greece’s debt is long-dated official lending, and Ireland’s GDP is inflated by multinationals’ accounts. Leaving out any one member, the levels still follow debt ahead of deficits in at least 14 of 16 years.

## Limits

The sample is ten members, chosen by the size of their debt today, and the results are weaker across all members. Nothing here measures ratings, politics, the ECB’s bond holdings, market liquidity or any scarcity premium in German bonds, any of which could lie behind France’s rise. The deficits are the figures as now published, not the first estimates investors saw at the time.

## Sources

- European Central Bank, Data Portal: long-term interest rates for convergence purposes (IRS). Read 20 December 2026.
- Eurostat, government deficit and debt (gov_10dd_edpt1): net lending, gross debt and interest payable, October 2026 notification. Read 20 December 2026.
- European Commission, AMECO database, Autumn 2026 (gross debt in euros, UDGG). Read 20 December 2026.
- European Central Bank, [Which countries use the euro](https://www.ecb.europa.eu/euro/intro/html/index.en.html) (the year each member adopted the euro). Read 20 December 2026.
- Data and the script for every figure: [data page](../../data/#euro-yields-and-deficits), `analysis/euro-yields-and-deficits/`.

## Revision history

- 20 December 2026: first published.

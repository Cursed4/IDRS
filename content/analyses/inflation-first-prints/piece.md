---
title: Does the first print of US core inflation run low?
topic: Inflation
standfirst: For 25 years it did: 24 of 25 annual revisions from 2001 to 2025 raised past core PCE inflation. The September 2026 revision cut it, by {{v:u26_2026avg_abs}} points for 2026’s months. A break, or one bad year?
summary: From 2001 to 2025, {{v:n_up_pos}} of {{v:n_hist}} annual revisions of US core PCE inflation raised the previous two years’ rates on average (median {{v:u_med}} points); the 30 September 2026 revision lowered them by {{v:u2026_abs}}, and by {{v:u26_2026avg_abs}} for January–July 2026.
description: Every vintage of the US core PCE price index since 2000 (ALFRED): first prints revised up a year later on average in every calendar year from 2000 to 2025, and 24 of 25 annual revisions raising past inflation, until September 2026 cut it. With tests of three rival readings and a test on the 2027 revision.
claim: The 2026 cut was one bad year: the next annual revision, due around September 2027, will again raise core PCE inflation over the 24 months before it, by **{{v:test_pass}} points or more** on average (to two decimals).
evidence: **{{v:n_up_pos}} of {{v:n_hist}}** annual revisions from 2001 to 2025 raised the past 24 months’ core rate (median {{v:u_med}}); the other was {{v:u2003}}. A year on, first prints had been revised up on average in **all {{v:cy_n}}** calendar years from 2000 to 2025, whether inflation was falling ({{v:fall_mean}}) or rising ({{v:rise_mean}}).
objection: The 2026 revision changed three deflators and lowered the older months too ({{v:age_old26}}); the lean may have lived in the old methods.
reply: Possible, and the test can catch it: if so, a pass comes only about one time in four. But six of 2026’s seven monthly changes were revised down, which points to new data on 2026.
disproof: The 2027 annual revision changes core PCE’s 12-month rates over its 24-month window by **{{v:test_fail}} or less** on average.
disproof_short: The 2027 annual revision lowers (or leaves unchanged) core PCE inflation over the previous 24 months on average.
questions: Is US inflation revised up after it is first published? | What did the September 2026 revision do to core PCE inflation?
status: draft
published: 2026-12-21
run: 66
---

## The short answer

Yes, until this year. Core PCE inflation is the 12-month rise in US consumer prices excluding food and energy. A year after its first print it had been revised up in {{v:yr_n_up}} of the {{v:n_yr}} months from {{v:yr_first}} to {{v:yr_last}}, by {{v:yr_mean}} points on average, and on average in every one of the {{v:cy_n}} calendar years. Nearly all of that ({{v:yr_at_upd}} of the {{v:yr_mean}}) came at the annual revision each summer or autumn. From 2001 to 2025, {{v:n_up_pos}} of {{v:n_hist}} annual revisions raised the past two years’ inflation on average; the other, in December 2003, was flat ({{v:u2003}}).

The revision of 30 September 2026 cut it by {{v:u2026_abs}} points over August 2024 to July 2026, the largest cut on record, and by {{v:u26_2026avg_abs}} for January to July 2026; July’s rate fell from {{v:b202607}}% to {{v:a202607}}%. This page argues that 2026 was one bad year, not a new pattern, and sets a test the next revision, around September 2027, can fail.

## Background

The Bureau of Economic Analysis (BEA) publishes the PCE price index near the end of the following month. The Federal Reserve defines its 2% goal on it: inflation “measured by the annual change in the price index for personal consumption expenditures” (statement of longer-run goals, reaffirmed in January 2026). The core index is often read as the underlying trend.

A first print uses the source data available at the time. Later monthly releases revise the recent past a little; once a year BEA’s annual revision (it calls it the annual update) brings in fuller data and, in some years, new methods, and reaches several years back (the 2026 revision went back to January 2021). If first prints were only noisy, revisions would be up as often as down.

## Data and method

The Federal Reserve Bank of St Louis keeps every published version (vintage) of the PCE price indexes in its ALFRED archive: {{v:n_vintages}} vintages from August 2000 to {{v:latest_vintage}}. One, dated {{v:short_vintage}}, holds only eight months and is left out; the December 2003 revision is measured between the full vintages either side of it. For each month the script takes the 12-month rate in the first vintage that carries it (the **first print**), in the first vintage at least a year later (**a year on**), and in the newest (**now published**).

An **annual revision** is a vintage that changes the 12-month rates of the previous 24 months by at least 0.03 points on average, ignoring sign. Exactly one such vintage falls in each year from 2001 to 2026 (the smallest {{v:min_upd_ma}}); no other vintage moved them by more than {{v:max_other}}. The change a revision makes is the average, over those 24 months, of the new rate less the old.

## Findings

{{v:n_up_pos}} of {{v:n_hist}} annual revisions from 2001 to 2025 raised core inflation over the previous 24 months (lead chart): median {{v:u_med}} points, largest {{v:u_max}} ({{v:u_max_year}}). The exception was December 2003 ({{v:u2003}}), one of {{v:n_full}} revisions that rewrote the whole history on file ({{v:full_vals}}). Of the {{v:n_months_hist}} month-revisions inside the windows, {{v:n_months_raised_hist}} ({{v:pct_months_raised_hist}}%) were up.

| Revision | Core, 24 months | Core, 12 months | Core, 36 months | All items, 24 months |
|---|---:|---:|---:|---:|
{{v:table_updates}}

^ Average change to the 12-month rate over the months before each revision, percentage points; medians from unrounded values. Full record, 2001–2026, in table_annual_updates.csv.

Other measures show the same lean, less uniformly: {{v:n_pos_w12}} of {{v:n_hist}} revisions raised the past 12 months (not {{v:neg_w12_years}}), {{v:n_pos_w36}} the past 36 (not {{v:neg_w36_years}}), and {{v:mm_pos}} raised the average annualised monthly rate over 24 months (median {{v:mm_med}}). The 2026 revision was negative on every one: {{v:u2026_w12}}, {{v:u2026_w36}}, {{v:mm2026}}, and {{v:uh2026}} for all-items PCE.

{{chart:update2026}}

In earlier revisions the newest seven months were usually raised most (median {{v:age_new_med}} points, against {{v:age_old_med}} for the 17 before). In 2026 they were cut by {{v:u26_2026avg_abs}}, about twice the deepest earlier cut (2003, {{v:age2003_new}}), and the 17 older months fell too ({{v:age_old26}}), as before only in {{v:age_old_neg}}.

{{chart:periods}}

The lean held in every era, from the low inflation of 2013–19 to the surge of 2021–23. In 2021–23 the first prints were {{v:gap2123_abs}} points below today’s figures on average; September 2022 was first printed at {{v:f202209}}% and now stands at {{v:l202209}}%. In January–July 2026 they were {{v:gap26_abs}} above.

{{chart:firstlatest}}

## The argument

**What the data show.** For 25 years the first print of US core inflation was, on average, too low, and the correction came at the annual revision. In 2026 the revision cut instead, by more than any before. Three rival readings can be checked.

**Rival 1: revisions follow the direction of inflation.** If first prints lagged turning points, rising inflation would be revised up and falling inflation down. It was not: months in which inflation was falling when first printed ({{v:fall_n}}) were revised up by {{v:fall_mean}} a year on, rising months ({{v:rise_n}}) by {{v:rise_mean}}. (Revision on the real-time change in inflation: slope {{v:dir_b}}, t {{v:dir_t}} with Newey–West errors; Decembers only, {{v:dec_b}}, t {{v:dec_t}}; each revision’s size on the change over its window, {{v:upd_b}}, t {{v:upd_t}}.) Nor does it fit 2026: inflation was rising when January–July 2026 were first printed, and they now stand {{v:now26_abs}} below their first prints, where the average month a year on gained {{v:yr_mean}}.

**Rival 2: the 2025 government shutdown.** September 2025 was first printed on {{v:sep25_first}} and October on {{v:oct25_first}}. If imputation in those months caused the cut, it would sit in their monthly changes. The revision lowered October’s by {{v:sh_oct_abs}} and November’s by {{v:sh_nov_abs}}; keeping both as they were still leaves January–July 2026 cut by {{v:sh_cut_without_abs}} on average. The shutdown months carry about a third ({{v:sh_share}}%) of the cut; {{v:n26_mom_neg}} of 2026’s seven monthly changes were also revised down.

**Rival 3: the lean lived in methods BEA has now changed.** The 2026 revision changed how BEA deflates spending on portfolio management and investment advice and on legal services (two services) and on computer software (a good). If those methods carried the lean, the 2027 revision should be centred near zero.

> **Hypothesis (not tested here).** First prints lean low because the fuller data that arrive later have tended to show prices rising faster than the monthly stand-ins used first. In 2026 the new data pointed the other way: BEA attributes its quarterly revisions to core PCE prices since 2020 mainly to “updated BLS CPIs”. On this reading the lean returns in 2027.

**The test.** The 2027 annual revision separates hypothesis and rival 3. The statistic is its average change to the 24 months before it, rounded to two decimals. At {{v:test_pass}} or more the claim survives: {{v:n_hist_above_pass}} of {{v:n_hist}} earlier revisions reached it, and {{v:hyp_fail_n}} was at or below zero. At {{v:test_fail}} or below the lean has gone. If rival 3 is right and the revision is centred on zero with the record’s own spread ({{v:sd_hist}}), it passes about {{v:rival_pass}}% of the time and fails about {{v:rival_fail}}%. So a fail would be strong evidence; a pass, modest support. Successive revisions do not rebound mechanically: on the months two revisions share, their changes are uncorrelated ({{v:overlap_corr}}).

## Objections and replies

**“The methods changed, so the lean is gone.”** The strongest case, and the older months’ fall supports it. Past revisions that rewrote the whole history were mixed ({{v:full_vals}}). The 2027 revision is the test.

**“An average over 24 months hides a few large months.”** In the 25 revisions to 2025, {{v:pct_months_raised_hist}}% of month-revisions were up: a broad lean, not a few outliers.

**“A tenth of a point does not matter.”** For one month it rarely does. But the lean is one-sided ({{v:yr_n_up}} months up, {{v:yr_n_down}} down a year on), and in 2021–23 the first prints showed core inflation {{v:gap2123_abs}} points below today’s figures on average.

## Limits

- The record starts with ALFRED’s first vintage in August 2000.
- Revisions in late July or early August (to 2021) and late September (from 2022) cover different calendar months; the 12- and 36-month windows and monthly rates check this.
- The page measures the index, not its components; BEA’s component tables by vintage would show where the lean lives.
- The months first printed since the 2026 revision ({{v:post_first}} to {{v:post_last}}: {{v:pf202608}}%, {{v:pf202609}}%, {{v:pf202610}}%, now {{v:pl202608}}%, {{v:pl202609}}%, {{v:pl202610}}%) say little yet.
- One revision cannot settle a pattern that took 25 years to form: a pass keeps the claim, it does not prove the hypothesis.

## Sources

- Federal Reserve Bank of St Louis, ALFRED: [PCEPILFE](https://alfred.stlouisfed.org/series?seid=PCEPILFE) and [PCEPI](https://alfred.stlouisfed.org/series?seid=PCEPI), every vintage from August 2000 to 25 November 2026. Underlying data: US Bureau of Economic Analysis, National Income and Product Accounts. Read 21 December 2026.
- BEA, Lisa Mataloni, [“The 2026 Annual Update of the National Economic Accounts”](https://apps.bea.gov/scb/issues/2026/09-september/0926-nea-annual-update.htm), *Survey of Current Business*, 30 September 2026.
- BEA, [Personal Income and Outlays, August 2026](https://www.bea.gov/news/2026/personal-income-and-outlays-august-2026) (the release that carried the 2026 annual update).
- Federal Open Market Committee, [Statement on Longer-Run Goals and Monetary Policy Strategy](https://www.federalreserve.gov/monetarypolicy/files/FOMC_LongerRunGoals.pdf), reaffirmed effective 27 January 2026.
- Data files and definitions: [data for this piece](../../data/inflation-first-prints/SOURCES.md).

## Revision history

- 21 December 2026: first published.

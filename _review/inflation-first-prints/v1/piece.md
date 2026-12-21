---
title: Does the first print of US core inflation run low?
topic: Inflation
standfirst: For a quarter of a century it did: every annual revision from 2001 to 2025 raised the past two years’ core PCE inflation. The September 2026 revision cut it instead, by {{v:u2026_abs}} points on average and {{v:u26_2026avg_abs}} for 2026’s months. A break, or one bad year?
summary: Each of the {{v:n_updates_hist}} annual revisions of US core PCE inflation from 2001 to 2025 raised the previous two years’ rates on average (median {{v:u_med}} points); the 30 September 2026 revision lowered them by {{v:u2026_abs}}, and by {{v:u26_2026avg_abs}} for January–July 2026.
description: Every vintage of the US core PCE price index since 2000 (ALFRED) shows first prints revised up a year later in {{v:yr_pct_up}}% of months and every annual revision from 2001 to 2025 raising past inflation, until September 2026 lowered it. With a test of the inflation-direction rival and a test on the 2027 revision.
claim: The 2026 cut was one bad year: the next annual revision, due around September 2027, will again raise core PCE inflation over the 24 months before it, by **{{v:test_pass}} points or more** on average.
evidence: All **{{v:n_updates_hist}}** annual revisions from 2001 to 2025 raised the past 24 months’ core rate (median {{v:u_med}} points). A year on, **{{v:yr_pct_up}}%** of first prints from 2000 to 2025 had been revised up, whether inflation was falling ({{v:fall_mean}}) or rising ({{v:rise_mean}}).
objection: The 2026 revision changed three services deflators and also lowered the older months ({{v:age_old26}}); the lean may have lived in the old methods.
reply: Possible, and the test is built to catch it. But BEA put the core revisions mainly down to updated price data, and most of the cut fell on 2026’s months ({{v:u26_2026avg}}).
disproof: The 2027 annual revision changes core PCE’s 12-month rates over its 24-month window by **{{v:test_fail}} or less** on average.
disproof_short: The 2027 annual revision lowers (or leaves unchanged) core PCE inflation over the previous 24 months on average.
questions: Is US inflation revised up after it is first published? | What did the September 2026 revision do to core PCE inflation?
status: draft
published: 2026-12-21
run: 66
---

## The short answer

Yes, until this year. The first published figure for core PCE inflation, the 12-month rise in US consumer prices excluding food and energy, was revised up within a year in {{v:yr_pct_up}}% of the {{v:n_yr}} months from {{v:yr_first}} to {{v:yr_last}}, by {{v:yr_mean}} points on average. Nearly all of that ({{v:yr_at_upd}} of the {{v:yr_mean}}) came at the annual revision each summer or autumn, and every one of those revisions from 2001 to 2025 raised the past two years’ inflation on average.

The revision of 30 September 2026 broke the run. It lowered the 12-month rates of August 2024 to July 2026 by {{v:u2026_abs}} points on average, and those of January to July 2026 by {{v:u26_2026avg_abs}}; July’s fell from {{v:b202607}}% to {{v:a202607}}%. This page argues that 2026 was one bad year rather than a new pattern, and sets a test that the next revision, around September 2027, can fail.

## Background

The PCE price index is published by the Bureau of Economic Analysis (BEA) near the end of the following month. The Federal Reserve defines its 2% goal on it: inflation “measured by the annual change in the price index for personal consumption expenditures” (the Federal Open Market Committee’s statement of longer-run goals, reaffirmed in January 2026). The core index, without food and energy, is often read as the underlying trend.

A first print is built on whatever source data exist at the time. Each later month’s release can revise the recent past a little; once a year an annual update brings in fuller annual and quarterly data and, some years, new methods, and revises several years back (the 2026 update went back to January 2021). If the first print were simply noisy, the revisions would be up as often as down. The question is whether they lean one way.

## Data and method

The Federal Reserve Bank of St Louis keeps every published version (vintage) of the two PCE price series in its ALFRED archive: {{v:n_vintages}} vintages from August 2000 to {{v:latest_vintage}}. For each month the script takes the 12-month rate in the first vintage that carries it (the **first print**), in the first vintage at least a year later (**a year on**), and in the newest vintage (**now published**). Months first printed before ALFRED’s first vintage are left out, so the record starts with {{v:first_month}}.

The **annual update** of each year is the vintage, dated July to mid-October, that changes the 12-month rates of the previous 24 months the most. It is found in every year from 2001 except 2003, when BEA made no summer update (that year’s largest change, on {{v:v2003}}, averaged {{v:ma2003}} points). The change an update makes is the average, over those 24 months, of the new rate less the old one. Windows of 12 and 36 months, and the all-items index, are given as checks.

## Findings

Every annual update from 2001 to 2025 raised core inflation over the previous 24 months (lead chart): the median change was {{v:u_med}} points, the smallest {{v:u_min}} ({{v:u_min_years}}) and the largest {{v:u_max}} ({{v:u_max_year}}). Of the {{v:n_months_hist}} month-revisions inside those windows, {{v:n_months_raised_hist}} ({{v:pct_months_raised_hist}}%) were up. On the checks the record is nearly as clean: {{v:n_pos_w12}} of {{v:n_updates_hist}} updates raised the past 12 months (not {{v:neg_w12_years}}), {{v:n_pos_w36}} the past 36 (not {{v:neg_w36_years}}), and {{v:n_pos_head}} raised all-items PCE inflation (the exception was {{v:head_neg_years}}).

| Update | Core, 24 months | Core, 12 months | Core, 36 months | All items, 24 months |
|---|---:|---:|---:|---:|
{{v:table_updates}}

^ Average change to the 12-month rate over the months before each update, percentage points. Full record, 2001–2026, in table_annual_updates.csv.

The 2026 update was the first in the record to lower the 24-month window: by {{v:u2026_abs}} points for core PCE ({{v:u2026_w12}} over 12 months, {{v:u2026_w36}} over 36) and {{v:uh2026}} for all items. It lowered {{v:u2026_lowered}} of the 24 months. The cut was largest in the newest months.

{{chart:update2026}}

In earlier updates the newest seven months were usually raised most (median {{v:age_new_med}} points, against {{v:age_old_med}} for the 17 before). In 2026 they were cut by {{v:u26_2026avg_abs}}, more than three times the deepest earlier cut ({{v:age_new_min}}), and the 17 older months were lowered too ({{v:age_old26}}), as happened before only in {{v:age_old_neg}}.

The lean is not confined to one era. Over a year from first print, core inflation was revised up on average in each of six periods, from the low inflation of 2013–19 to the surge of 2021–23.

{{chart:periods}}

{{chart:firstlatest}}

In 2021–23 the first prints understated core inflation by {{v:gap2123_abs}} points on average against today’s figures; September 2022 was first printed at {{v:f202209}}% and now stands at {{v:l202209}}%. In January–July 2026 they overstated it by {{v:gap26_abs}}.

## The argument

**What the data show.** For 25 years the first print of US core inflation was, on average, too low, and the correction arrived at the annual update. In 2026, for the first time on this record, the update cut instead.

**A rival tested: revisions follow the direction of inflation.** If first prints simply lagged turning points, they would be revised up when inflation was rising and down when it was falling. They were not.

Regressing each month’s revision a year on against the change in its 12-month rate over the previous year, as known at the first print, gives a slope of {{v:dir_b}} (t {{v:dir_t}}, Newey–West, 12 lags; Decembers only, {{v:dec_b}}, t {{v:dec_t}}). Months in which inflation was falling when first printed ({{v:fall_n}} of them) were revised up by {{v:fall_mean}} on average, {{v:fall_up}}% of them up; rising months by {{v:rise_mean}}. The size of each update is no better explained by the change in inflation over its window (slope {{v:upd_b}}, t {{v:upd_t}}). Nor does direction explain 2026: inflation was rising when January–July 2026 were first printed ({{v:rise26}} points on the year before), and the fitted line predicts a revision of {{v:pred26}}; the update gave {{v:u26_2026avg}}.

> **Hypothesis (mine, not tested here).** The first print leans low because the fuller data that arrive later have tended to show some services prices rising faster than the monthly stand-ins used first. 2026 is one year in which the new data pointed the other way, with BEA naming updated consumer price indexes as the main source of its core revisions. On that reading the lean returns in 2027.

**The rival reading** is that the lean lived in methods BEA has now changed: the 2026 update replaced the deflators for portfolio management and investment advice, legal services, and computer software. If so, the 2027 update should be centred near zero, or lean down.

**The test.** The 2027 annual update separates the two. At {{v:test_pass}} or more, the claim survives; {{v:n_hist_above_pass}} of the {{v:n_updates_hist}} earlier updates reached that line ({{v:years_below_pass}} fell short, all still positive). At {{v:test_fail}} or below, the lean has gone. In between, undecided.

## Objections and replies

**“The method changes removed the lean for good.”** This is the strongest case, and the older months’ fall ({{v:age_old26}}) supports it. But BEA attributes the quarterly revisions to core PCE prices mainly to “updated BLS CPIs”, which is new source data rather than new methods, and most of the cut fell on the seven newest months. The 2027 update is the test.

**“An average over 24 months hides a few large months.”** In the 24 years to 2025, {{v:pct_months_raised_hist}}% of month-revisions were up; it is a broad lean, not a few outliers.

**“A tenth of a point does not matter.”** For one month it rarely does. But the lean is one-sided: a year on, {{v:yr_n_up}} of {{v:n_yr}} months had been revised up and {{v:yr_n_down}} down. Over 2021–23 the first prints showed less core inflation than today’s figures by {{v:gap2123_abs}} points on average.

## Limits

- The record begins with ALFRED’s first vintage in 2000; earlier first prints are not on file.
- The update window is the 24 months before each update. Updates in late July or early August (to 2021) and late September (from 2022) cover different calendar months; the 12- and 36-month checks show the result does not hang on the window.
- The page measures revisions to the index; it does not show which components carry them. BEA’s component tables by vintage would.
- {{v:post_first}} to {{v:post_last}} were first printed after the 2026 update ({{v:pf202608}}%, {{v:pf202609}}%, {{v:pf202610}}%; now {{v:pl202608}}%, {{v:pl202609}}%, {{v:pl202610}}%). Monthly revisions outside the annual update are small ({{v:yr_other}} points a year on average), so these say little yet.
- One test, on one revision, cannot settle a pattern that took 25 years to form: a pass keeps the claim, it does not prove the hypothesis.

## Sources

- Federal Reserve Bank of St Louis, ALFRED: [PCEPILFE](https://alfred.stlouisfed.org/series?seid=PCEPILFE) and [PCEPI](https://alfred.stlouisfed.org/series?seid=PCEPI), every vintage from August 2000 to 25 November 2026. Underlying data: US Bureau of Economic Analysis, National Income and Product Accounts. Read 21 December 2026.
- BEA, Lisa Mataloni, [“The 2026 Annual Update of the National Economic Accounts”](https://apps.bea.gov/scb/issues/2026/09-september/0926-nea-annual-update.htm), *Survey of Current Business*, 30 September 2026.
- BEA, [Personal Income and Outlays, August 2026](https://www.bea.gov/news/2026/personal-income-and-outlays-august-2026) (the release that carried the 2026 annual update).
- Federal Open Market Committee, [Statement on Longer-Run Goals and Monetary Policy Strategy](https://www.federalreserve.gov/monetarypolicy/files/FOMC_LongerRunGoals.pdf), reaffirmed effective 27 January 2026.
- Data files and definitions: [data for this piece](../../data/inflation-first-prints/SOURCES.md).

## Revision history

- 21 December 2026: first published.

---
title: Does the first print of US core inflation run low?
topic: Inflation
standfirst: For 25 years it did: 24 of 25 annual revisions from 2001 to 2025 raised the past two years’ 12-month core PCE rates. The September 2026 revision cut those rates by {{v:u2026_abs}} points on average, and by {{v:u26_2026avg_abs}} for January–July 2026. A break, or one bad year?
summary: From 2001 to 2025, {{v:n_up_pos}} of {{v:n_hist}} annual revisions of US core PCE inflation raised the previous two years’ 12-month rates on average (median {{v:u_med}} points); the 30 September 2026 revision lowered them by {{v:u2026_abs}}, and by {{v:u26_2026avg_abs}} for January–July 2026.
description: Every vintage of the US core PCE price index since 2000 (ALFRED): first prints revised up a year later on average in every calendar year from 2000 to 2025, and 24 of 25 annual revisions raising past inflation, until September 2026 cut it. With tests of three rival readings and a test on the 2027 revision.
claim: The 2026 cut was one bad year: the next annual revision, due around September 2027, will again raise core PCE inflation over the 24 months before it, by **{{v:test_pass}} points or more** on average (to two decimals).
evidence: **{{v:n_up_pos}} of {{v:n_hist}}** annual revisions from 2001 to 2025 raised the past 24 months’ core rate (median {{v:u_med}}); the other was {{v:u2003}}. A year on, first prints had gained {{v:yr_mean}} on average, whether inflation was falling ({{v:fall_mean}}) or rising ({{v:rise_mean}}).
objection: The 2026 revision changed methods, three deflators among them, and also lowered the older months (by {{v:age_old26_abs}} points): the lean may have lived in the old methods.
reply: Possible; the test is set to show it. If the lean has gone, a rise of +0.05 or more comes about one time in four ({{v:rival_pass}}%), a fall to zero or below about one in two.
disproof: The 2027 annual revision changes core PCE’s 12-month rates over its 24-month window by **{{v:test_fail}} or less** on average (+0.01 to +0.04: undecided).
disproof_short: The 2027 annual revision lowers (or leaves unchanged) core PCE inflation over the previous 24 months on average.
questions: Is US inflation revised up after it is first published? | What did the September 2026 revision do to core PCE inflation?
headline_number: {{v:n_up_pos}} of {{v:n_hist}}
headline_label: annual revisions from 2001 to 2025 that raised US core PCE inflation over the 24 months before them
findings: From 2001 to 2025, {{v:n_up_pos}} of {{v:n_hist}} annual revisions raised the past 24 months’ 12-month core PCE rates, by a median {{v:u_med}} points; the other, in December 2003, was {{v:u2003}}. | A year after its first print, core PCE inflation had been revised up in {{v:yr_n_up}} of {{v:n_yr}} months, by {{v:yr_mean}} points on average, whether inflation was falling or rising. | The revision of 30 September 2026 cut the window by {{v:u2026_abs}} points and January–July 2026 by {{v:u26_2026avg_abs}}, taking July’s rate from {{v:b202607}}% to {{v:a202607}}%.
confidence: medium
confidence_reason: The record is long and one-sided, but the 2026 cut came with new methods, and one more revision is needed to tell whether the lean survives them.
status: published
published: 2026-12-21
run: 66
---

## The short answer

Yes, until this year. Core PCE inflation is the 12-month rise in the prices of what US households consume, and of what is bought on their behalf, excluding food and energy. The **lean** on this page is the tendency of its first print to be revised up. A year after its first print it had been revised up in {{v:yr_n_up}} of the {{v:n_yr}} months from {{v:yr_first}} to {{v:yr_last}}, by {{v:yr_mean}} points on average. Counting monthly price changes instead, which do not overlap, {{v:ya_m_up}} were revised up and {{v:ya_m_down}} down.

Nearly all of that ({{v:yr_at_upd}} of the {{v:yr_mean}}) came at the annual revision each summer or autumn. From 2001 to 2025, {{v:n_up_pos}} of {{v:n_hist}} annual revisions raised the past two years’ 12-month rates on average; the other, in December 2003, was flat ({{v:u2003}}).

The revision of 30 September 2026 cut the 12-month rates of August 2024 to July 2026 by {{v:u2026_abs}} points on average, the only clear cut on record (the other, in 2003, was {{v:u2003}}), and by {{v:u26_2026avg_abs}} for January to July 2026; July’s rate fell from {{v:b202607}}% to {{v:a202607}}%. For January–July as a whole, the monthly releases had first added {{v:br_monthly}} points to the first prints; the revision took off {{v:u26_2026avg_abs}}, so they now stand {{v:now26_abs}} below them. This page argues that 2026 was one bad year, not a new pattern, and sets a test the next revision, around September 2027, can fail.

## Background

The Bureau of Economic Analysis (BEA) publishes the PCE price index near the end of the following month. The Federal Reserve defines its 2% goal on it: inflation “measured by the annual change in the price index for personal consumption expenditures” (statement of longer-run goals, reaffirmed in January 2026). The core index is often read as the underlying trend.

A first print uses the source data available at the time. Later monthly releases revise the recent past a little; once a year BEA’s annual revision (it calls it the annual update) brings in fuller data and, in some years, new methods, and reaches several years back (the 2026 revision went back to January 2021).

If first prints were only noisy, revisions would be up as often as down. They are not: Dean Croushore of the University of Richmond, in a 2008 Philadelphia Fed working paper, found that the first PCE inflation figures tended to be too low and were likely to be revised up. This page asks whether that still held up to 2025, and what the 2026 revision did to it.

## Data and method

The Federal Reserve Bank of St Louis keeps every published version (vintage) of the PCE price indexes in its ALFRED archive: {{v:n_vintages}} vintages from August 2000 to {{v:latest_vintage}}. One, dated {{v:short_vintage}}, holds only eight months and is left out ({{v:n_used}} are used); the December 2003 revision is measured between the full vintages either side of it. For each month the script takes the 12-month rate in the first vintage that carries it (the **first print**), in the first vintage at least a year later (**a year on**), and in the newest (**now published**).

An **annual revision** is a vintage that changes the 12-month rates of the previous 24 months by at least 0.03 points on average, ignoring sign. Exactly one such vintage falls in each year from 2001 to 2026 (the smallest {{v:min_upd_ma}}; a January vintage counts to the year before, so the December 2003 revision is first seen on 5 January 2004); no other vintage moved them by more than {{v:max_other}}. The change a revision makes is the average, over those 24 months, of the new rate less the old.

## Findings

{{v:n_up_pos}} of {{v:n_hist}} annual revisions from 2001 to 2025 raised core inflation over the previous 24 months (lead chart): median {{v:u_med}} points, largest {{v:u_max}} ({{v:u_max_year}}). The exception was December 2003 ({{v:u2003}}), one of {{v:n_full}} revisions that moved 12-month rates (by 0.005 points or more) as far back as this file goes: to 1991, or 1996 for 2009, whose ALFRED vintage starts in 1995. They gave {{v:full_vals}}. If up and down were equally likely and the revisions independent, 24 or more rises in 25 would happen about {{v:p_sign}} times; that is on the 24-month window, which was picked after looking, and other windows give longer odds.

| Revision | Core, 24 months | Core, 12 months | Core, 36 months | All items, 24 months |
|---|---:|---:|---:|---:|
{{v:table_updates}}

^ Average change to the 12-month rate over the months before each revision, percentage points; medians from unrounded values. Full record, 2001–2026, in table_annual_updates.csv.

Other windows show the same lean, less uniformly: over the past 6, 12, 36, 48 and 60 months, {{v:w6_pos}}, {{v:w12_pos}}, {{v:w36_pos}}, {{v:w48_pos}} and {{v:w60_pos}} of the {{v:n_hist}} revisions raised the rates (24 months gives the cleanest record; all are in table_windows.csv).

The 2026 cut is the largest on record for windows up to {{v:largest_upto}} months; over 48 and 60 months, 2013’s was larger. Counted on monthly price changes rather than 12-month rates, {{v:mm_up}} of the {{v:mm_tot}} inside the 24-month windows were raised ({{v:mm_up_pct}}%), and {{v:mm_pos}} of {{v:n_hist}} revisions raised the average annualised monthly rate (median {{v:mm_med}}). The 2026 revision was negative on every measure: {{v:u2026_w12}} over 12 months, {{v:u2026_w36}} over 36, {{v:mm2026}} on monthly rates, and {{v:uh2026}} for all-items PCE.

{{chart:update2026}}

In earlier revisions the newest seven months were usually raised most (median {{v:age_new_med}} points, against {{v:age_old_med}} for the 17 before), though they were also cut more often ({{v:n_age_new_neg}} of 25 revisions, against {{v:n_age_old_neg}} for the older months). In 2026 they were cut by {{v:u26_2026avg_abs}}, about twice the deepest earlier cut (2003, {{v:age2003_new}}), and the 17 older months fell too ({{v:age_old26}}), as before only in {{v:age_old_neg}}.

{{chart:periods}}

The lean was positive in every period, from the low inflation of 2013–19 to the surge of 2021–23, though barely so in 2020 ({{v:p2020_mean}}). In 2021–23 the first prints were {{v:gap2123_abs}} points below today’s figures on average; September 2022 was first printed at {{v:f202209}}% and now stands at {{v:l202209}}%. In January–July 2026 they were {{v:gap26_abs}} above.

{{chart:firstlatest}}

## The argument

**What the data show.** For 25 years the first print of US core inflation was, on average, too low, and the correction came at the annual revision. In 2026 the revision cut instead, by more than any before over windows up to {{v:largest_upto}} months. Its {{v:u2026_3}} lies {{v:z2026_abs}} standard deviations ({{v:sd_hist3}}) below the 2001–25 mean ({{v:mean_h3}}), but only {{v:z2026_0_abs}} standard deviations below zero. On 2026 alone, a break is the likelier reading. This page takes the other side, on the strength of 25 years, and names the result that would prove it wrong. Three rival readings can be checked.

**Rival 1: revisions follow the direction of inflation.** If first prints lagged turning points, rising inflation would be revised up and falling inflation down. It was not. Call a month falling if, at its first print, its 12-month rate was below the rate twelve months earlier: the {{v:fall_n}} falling months were revised up by {{v:fall_mean}} a year on, the {{v:rise_n}} rising months by {{v:rise_mean}}. How fast inflation had moved made no measurable difference to the later revision.

In a regression of each month’s revision a year on against the real-time change in inflation, the slope is {{v:dir_b}} (t {{v:dir_t}}, Newey–West errors); on Decembers only, {{v:dec_b}} (t {{v:dec_t}}, ordinary errors); and each revision’s size on the change in inflation over its window gives {{v:upd_b}} (t {{v:upd_t}}). Nor does it fit 2026: inflation was rising on average when January–July 2026 were first printed ({{v:rise26}} points on the year), and so far they have lost {{v:now26_abs}} against their first prints, where the average month gained {{v:yr_mean}} a year on.

**Rival 2: the 2025 government shutdown.** The shutdown delayed the figures for September to November 2025: September was first printed on {{v:sep25_first}}, October and November together on {{v:oct25_first}}. If thin source data for those months caused the cut, it would sit in their monthly price changes. The revision changed them by {{v:sh_sep}} (September), {{v:sh_oct}} (October) and {{v:sh_nov}} (November) points.

Keeping all three as they were before the revision still leaves January–July 2026 cut by {{v:sh_cut_without_abs}} on average, against {{v:u26_2026avg_abs}}: the shutdown months’ own price changes carry about {{v:sh_share}}% of the cut, and {{v:n26_mom_neg}} of 2026’s seven monthly changes were revised down. Restoring only October and November, the two months released together in January, leaves a cut of {{v:sh2_cut_abs}}, because September’s change had been revised up. Either way the direct effect through those months is under a third of the cut; an effect that ran on into 2026 cannot be excluded.

**Rival 3: the lean lived in methods BEA has now changed.** Among its changes of method, the 2026 revision changed how BEA deflates spending on portfolio management and investment advice and on legal services (two services) and on computer software (a good). If those methods carried the lean, the 2027 revision should be centred near zero. The record offers context rather than a test: after each earlier revision that rewrote the whole history, the next revision still raised the rates ({{v:after_full}}, 2004 at the median and the other three below it). But those revisions reached back to 1991 or 1996, the 2026 one only to 2021, and they changed other methods, so the analogy is loose.

> **Hypothesis (not tested here).** First prints lean low because the fuller data that arrive later have tended to show prices rising faster than the monthly stand-ins used first. On this reading, in 2026 the new data happened to point the other way, and the lean returns in 2027. BEA’s own account, of the quarter-to-quarter revisions since 2020, names “updated BLS CPIs” as the main source; it does not say what moved the 12-month rates, and the cause of the 2026 cut is unexplained here.

**The test.** The 2027 annual revision separates hypothesis and rival 3. Compare the vintage of the BEA release that carries the 2027 annual update with the vintage just before it, over the last 24 months of the earlier one (on the recent timetable, August 2025 to July 2027). The statistic is the average change to their 12-month rates, rounded to two decimals. If BEA makes no annual update in 2027, the test moves to the next one.

At {{v:test_pass}} or more the claim survives: {{v:n_hist_above_pass}} of {{v:n_hist}} earlier revisions reached it, and {{v:hyp_fail_n}} was at or below zero. At {{v:test_fail}} or below the lean has gone. From +0.01 to +0.04 the test is undecided.

If rival 3 is right and the revision is centred on zero with the record’s own spread ({{v:sd_hist3}} points), it passes about {{v:rival_pass}}% of the time and fails about {{v:rival_fail}}%; with the spread of the record without 2005 ({{v:sd_no05}}) or a robust measure ({{v:sd_mad}}), it passes {{v:rival_pass_mid}}% or {{v:rival_pass_lo}}% of the time.

If the lean has only halved, a pass comes about half the time. If the claim is right, a fail comes about {{v:hyp_fail_norm}}% of the time on a normal curve with the record’s mean and spread ({{v:hyp_fail_n}} of {{v:n_hist}} in the record). So a fail is about four times as likely if the lean has gone as if it holds ({{v:rival_fail}}% against {{v:hyp_fail_norm}}%): moderate evidence against the claim. A pass is less telling ({{v:hyp_pass_norm}}% against {{v:rival_pass}}%), and cannot rule out a smaller lean. There is no sign of a mechanical rebound: on the 12 months that two successive revisions both revise, their changes are uncorrelated ({{v:overlap_corr}}).

## Objections and replies

**“The methods changed, so the lean is gone.”** The strongest case, and the older months’ fall supports it. But three of the four earlier revisions that rewrote the whole history still raised the rates, and every revision that followed one did too. The 2027 revision is the test.

**“The 24-month average flatters the record.”** Partly: it is the cleanest window, and on monthly price changes the lean is modest ({{v:mm_up_pct}}% raised). But every window from 6 to 60 months has at least {{v:w6_pos}} of 25 revisions raising, and the 25 revisions, not the overlapping months, are the real sample.

**“A tenth of a point does not matter.”** For one month it rarely does. But it is one-sided: in hindsight, anyone forecasting the figure a year later would have done better, from 2000 to 2025, by adding about {{v:yr_mean}} to the first print. In 2021–23 the first prints showed core inflation {{v:gap2123_abs}} points below today’s figures on average. After 2026 that rule of thumb is in doubt, which is why the test matters.

## Limits

- The record starts with ALFRED’s first vintage in August 2000.
- The 24-month window, the cleanest of those tried, was picked after looking; on 12 months the record is {{v:w12_pos}} of {{v:n_hist}}. Revisions came in late July or early August until 2021 (December in 2003) and in late September since 2022, so their windows end in different calendar months. Other windows give a weaker record: over the newest 6 months, {{v:w6_pos}} of {{v:n_hist}} revisions raised the rates (table_windows.csv).
- The page measures the index, not its components; BEA’s component tables by vintage would show where the lean lives.
- The months first printed in or since the 2026 revision ({{v:post_first}} to {{v:post_last}}: {{v:pf202608}}%, {{v:pf202609}}%, {{v:pf202610}}%, now {{v:pl202608}}%, {{v:pl202609}}%, {{v:pl202610}}%) say little yet.
- One revision cannot settle a pattern that took 25 years to form: a pass keeps the claim, it does not prove the hypothesis.

## Sources

- Federal Reserve Bank of St Louis, ALFRED: [PCEPILFE](https://alfred.stlouisfed.org/series?seid=PCEPILFE) and [PCEPI](https://alfred.stlouisfed.org/series?seid=PCEPI), every vintage from August 2000 to 25 November 2026. Underlying data: US Bureau of Economic Analysis, National Income and Product Accounts. Read 21 December 2026.
- Dean Croushore, [“Revisions to PCE Inflation Measures: Implications for Monetary Policy”](https://www.philadelphiafed.org/-/media/frbp/assets/working-papers/2008/wp08-8.pdf), Federal Reserve Bank of Philadelphia Working Paper 08-8, May 2008.
- BEA, Lisa Mataloni, [“The 2026 Annual Update of the National Economic Accounts”](https://apps.bea.gov/scb/issues/2026/09-september/0926-nea-annual-update.htm), *Survey of Current Business*, 30 September 2026.
- BEA, [Personal Income and Outlays, August 2026](https://www.bea.gov/news/2026/personal-income-and-outlays-august-2026) (the release that carried the 2026 annual update).
- Federal Open Market Committee, [Statement on Longer-Run Goals and Monetary Policy Strategy](https://www.federalreserve.gov/monetarypolicy/files/FOMC_LongerRunGoals.pdf), reaffirmed effective 27 January 2026.
- Data files and definitions: [data for this piece](../../data/inflation-first-prints/SOURCES.md).

## Revision history

- 21 December 2026: first published.
- 22 December 2026: key findings box added under the headline (three findings, the headline number and a confidence rating with its reason, every figure drawn from the page’s own data); no claim or figure changed.

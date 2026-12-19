---
title: Have the first US jobs figures started running too high?
topic: Labour markets
standfirst: Since 2022, yes. The two revisions that follow each monthly estimate have cut it by {{v:p4_mean_abs}} thousand jobs on average, where in 2000–15 they added {{v:p2_mean_abs}} thousand. A smaller shortfall goes back to 2016. Whether the first figures now run high whatever the pace of hiring, or only fall further when hiring slows, the data cannot yet say.
summary: From April 2022 to August 2026 the first two revisions to US payroll growth averaged {{v:p4_mean}} thousand jobs a month, against {{v:p2_mean}} thousand in 2000–15; every year to March since 2023 was revised down, by {{v:s23_mean_abs}} thousand a year on average.
description: Every vintage of US nonfarm payrolls since 1964 (Philadelphia Fed real-time data) shows the first two revisions turning negative since 2022, after averaging +11.9 thousand a month in 2000–15. With the break test, the rival reading, and a test on September 2026 to August 2027.
claim: Since 2022 the first estimates of US payroll growth have run too high on average, and the first two revisions to September 2026 – August 2027 will again fall well short of their old pattern.
evidence: First two revisions, average per month: **{{v:p4_mean}} thousand** from April 2022 to August 2026 (t {{v:p4_t}}; {{v:p4_down}}% of months revised down), against {{v:p2_mean}} in 2000–15 ({{v:p2_down}}%). Every year to March since 2023 was cut, by **{{v:s23_mean_abs}} thousand** a year on average.
objection: Hiring slowed in every one of those years, and slow years have tended to be revised down relative to fast ones.
reply: Partly fair: the data cannot yet separate the two. But before 2016 slow years averaged {{v:slow_pre_mean}} thousand; 2023–26 averaged −{{v:s23_mean_abs}}.
disproof: The first two revisions to September 2026 – August 2027 come in above a line {{v:w_line23}} thousand below the 1985–2015 pattern for that year’s pace. With no change since 2015 that would happen {{v:w_ok23}}% of the time; with the shift seen since 2023, {{v:w_err23}}%.
disproof_short: First two revisions to September 2026 – August 2027 above a line {{v:w_line23}} thousand below their 1985–2015 pattern.
questions: Why are US jobs numbers revised so much? | Were the 2025 payroll revisions unusual?
status: draft
published: 2026-12-19
run: 55
---

## The short answer

Each month’s first estimate of US payroll growth is revised twice over the next two months. From 2000 to 2015 those first two revisions added {{v:p2_mean_abs}} thousand jobs a month on average: the first figure was, if anything, too low. From April 2022 to August 2026 they took off {{v:p4_mean_abs}} thousand a month, and {{v:p4_down}}% of months were revised down. Every year to March since 2023 lost jobs in these revisions, {{v:s23_mean_abs}} thousand a year on average.

A smaller shortfall began earlier: allowing for the pace of hiring, the years to March 2016–19 also came in below their 1985–2015 pattern, by {{v:r1619_mean_abs}} thousand a year on average. When the change started, and whether it is a lower average or a sharper reaction to slowdowns, eight years cannot settle.

## Background

The Bureau of Labor Statistics estimates the monthly change in nonfarm payroll jobs from a survey of employers. The first estimate uses the returns in by the publication date. The second and third, a month and two months later, add late returns. Once a year an annual benchmark resets the level to a near-complete count from unemployment-insurance tax records. All figures here are seasonally adjusted, so any change in seasonal factors between estimates is counted too.

There are two textbook views of revisions. If the first estimate is a noisy reading, revisions undo the noise, so a first estimate that looks high tends to be revised down. If it is an efficient forecast, revisions are news: unpredictable at the time, and zero on average.

## Data and method

The Federal Reserve Bank of Philadelphia keeps every published vintage of the payroll series in its Real-Time Data Set for Macroeconomists: the whole history as it stood each month from December 1964 to {{v:latest_vintage}}. The script takes each month’s change in the first, second and third vintage that carries it. It skips the {{v:dup_vintage}} vintage, which repeats September’s because no figures were released during the government shutdown. It reproduces all {{v:xchk_n}} first, second and third estimates in the bank’s own release table.

The **first two revisions** of a month are its third estimate less its first. March 2020 to March 2022 is left out throughout: March 2020 alone was revised from {{v:pan_m2020_first}} to {{v:pan_m2020_third}} thousand. For yearly figures, years run from April to March, the month the benchmark is set on, and the **change in pace** is the sum of a year’s first estimates less the sum for the year before. The **1985–2015 pattern** is a straight-line fit of each year’s first two revisions on its change in pace over the {{v:pre_n}} years to March 1985–2015: {{v:pre_a}} thousand plus {{v:pre_b}} thousand per 100,000 change in pace, with a typical miss of {{v:pre_sd}} thousand.

## Findings

The lead chart needs no fitted line. Over 2000–15 the first two revisions added {{v:p2_mean_abs}} thousand a month and cut jobs in {{v:p2_down}}% of months. From 2016 to February 2020 the average was {{v:p3_mean}}, a fall too small to tell from chance (t {{v:p3_diff_t}} for the difference). From April 2022 it has been {{v:p4_mean}}, {{v:p4_diff_abs}} thousand below 2000–15 (t {{v:p4_diff_t}}), with standard errors that allow for neighbouring months. Most of it comes from the third estimate: {{v:p4_r3}} thousand a month, against {{v:p4_r2}} from the second (2000–15: {{v:p2_r3}} and {{v:p2_r2}}).

{{chart:years}}

Yearly figures allow for the pace of hiring, which matters: years whose first estimates slowed have tended to be revised less. Against the 1985–2015 pattern all {{v:recent_n}} years to March since 2016 are below: by {{v:r1619_mean_abs}} thousand on average in 2016–19 and {{v:r23_mean_abs}} thousand in 2023–26. This has happened before. The years to March 1985 to 1989 were five in a row below the same line, by {{v:res8589_abs}} thousand on average, and the next year was above it.

| Year to March | First two revisions | Less the 1985–2015 pattern | Change in pace |
|---|---:|---:|---:|
| 2016 | {{v:s2016}} | {{v:res2016}} | {{v:dF2016}} |
| 2017 | {{v:s2017}} | {{v:res2017}} | {{v:dF2017}} |
| 2018 | {{v:s2018}} | {{v:res2018}} | {{v:dF2018}} |
| 2019 | {{v:s2019}} | {{v:res2019}} | {{v:dF2019}} |
| 2023 | {{v:s2023}} | {{v:res2023}} | {{v:dF2023}} |
| 2024 | {{v:s2024}} | {{v:res2024}} | {{v:dF2024}} |
| 2025 | {{v:s2025}} | {{v:res2025}} | {{v:dF2025}} |
| 2026 | {{v:s2026}} | {{v:res2026}} | {{v:dF2026}} |

^ Thousands of jobs, seasonally adjusted, sums over April to March. Each cell is rounded on its own.

The link with the pace is steady: {{v:h_b}} thousand per 100,000 over 1985–2026 (t {{v:h_t_nw}} allowing for neighbouring years), positive in all {{v:n_specs_all}} samples in the data files, from 1967 or 1995, without recession years, without 2009, without benchmark months, in calendar years. But month by month a revision cannot be predicted from its own first estimate (t {{v:m_first_t}}) or from how far that sits from the previous twelve (t {{v:m_dev_t}}). One release-day guide does work: the average revision of the twelve months already through their third estimate (slope {{v:trail_b}}, t {{v:trail_t}}). Revisions do line up with the third estimate (t {{v:m_third_t}}), so they are not just noise being undone.

## The argument

What the data show: since April 2022 the first estimates have been revised down on average, by an amount that would be unlikely if they were efficient forecasts, whose revisions average zero. A smaller, less certain shortfall goes back to 2016.

> Hypothesis: the first estimate now rests on a different mix of employers’ returns, so the late returns added over the next two months pull it down on average. The data here cannot test this: it would need the survey’s returns by reporting date.

The rival reading is that nothing has changed but the economy: every year since 2023 slowed, and slow years have tended to be revised down relative to fast ones. The data cannot yet rule it out. Allowing both a step and a steeper slope from 2016, the step is {{v:ss_step}} thousand a year (t {{v:ss_step_t}}) and the extra slope {{v:ss_slope}} per 100,000 (t {{v:ss_slope_t}}): neither is clear on its own. Against the rival, slow years before 2016 still averaged {{v:slow_pre_mean}} thousand, while 2023–26 averaged −{{v:s23_mean_abs}}.

When did it start? Adding a step to the pattern from each start year from {{v:brk_first_k}} to {{v:brk_last_k}}, the largest starts in {{v:brk_best}} ({{v:brk_best_size}} thousand a year, t {{v:brk_t2}}). Because the search picks the year, the bar is higher: in 2,000 simulated histories without a break, {{v:brk_p1}}% reach that t, so it falls just short of the usual 5% bar. If misses persist from year to year as they seem to (correlation {{v:brk_rho}}), the bar rises to {{v:brk_crit_ar}} and {{v:brk_p_ar}}% reach it. A steady downward trend fits less well than a step from 2016 (share of variation explained {{v:r2_trend}} against {{v:r2_step16}}).

The test is the twelve months from September 2026 to August 2027. None has a third estimate yet, though September’s first two estimates are out ({{v:sep26_first}} and then {{v:sep26_second}} thousand). On the same twelve months of each year, the 1985–2015 pattern is {{v:w_a}} thousand plus {{v:w_b}} thousand per 100,000 change in pace (typical miss {{v:w_sd}}). The {{v:w_shift23_n}} such windows since 2023 all fell below it, by {{v:w_shift23_abs}} thousand on average. The line sits halfway, {{v:w_line23}} thousand below the pattern at the window’s own pace. Below it, the shortfall has persisted; above it, the claim fails. It cannot tell a lower average from a sharper reaction to slowdowns unless hiring speeds up.

## Objections and replies

**March 2020 drives it.** It cannot: March 2020 to March 2022 is left out of every figure.

**It is the benchmark.** Leaving out every month whose second or third estimate came out with the annual benchmark, {{v:benchB_below}} of the {{v:recent_n}} years since 2016 are still below the pattern.

**It is the 2025 shutdown.** The skipped vintage is not counted as a release, and the years to March 2023–25, before the shutdown, were already {{v:r2325_min_abs}} to {{v:r2325_max_abs}} thousand below the pattern.

## Limits

- One survey and seasonally adjusted data only: changes in seasonal factors are part of the revisions and cannot be separated here.
- The test is wrong about {{v:w_err23}}% of the time each way, and the shift it is set on comes from four windows (standard error about {{v:w_shift23_se}} thousand).
- Survey response rates, the obvious test of the hypothesis, are not in these files: bls.gov refused the download.
- Later revisions, including the annual benchmark, are not the subject here. For the year to March 2025 they came to {{v:lat2025}} thousand, on top of {{v:s2025}} from the first two revisions.

## Sources

- Federal Reserve Bank of Philadelphia, [Real-Time Data Set for Macroeconomists: nonfarm payroll employment (EMPLOY)](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/employ), monthly vintages and first-, second- and third-release values; data from the US Bureau of Labor Statistics, Current Employment Statistics.
- Federal Reserve Bank of St Louis, ALFRED, [USREC](https://alfred.stlouisfed.org/series?seid=USREC): recession months from the NBER’s business-cycle dates, vintage 1 December 2026.
- Every file, series code and calculation: [data sources for this piece](../../data/payroll-revisions/SOURCES.md).

## Revision history

- 19 December 2026: first published.

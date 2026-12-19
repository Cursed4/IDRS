---
title: Have the first US jobs figures started running too high?
topic: Labour markets
standfirst: Since 2023, yes. The two revisions that follow each monthly estimate took off {{v:p4_mean_abs}} thousand jobs a month on average from January 2023 to August 2026, where in 2000–15 they added {{v:p2_mean_abs}} thousand. The shortfall peaked in 2025 and was small in early 2026.
summary: From January 2023 to August 2026 the first two revisions to US payroll growth averaged {{v:p4_mean}} thousand jobs a month, against {{v:p2_mean}} thousand in 2000–15; every year to March 2023–26 was revised down, by {{v:s23_mean_abs}} thousand a year on average, more than the slowdown in hiring explains.
description: Every vintage of US nonfarm payrolls since 1964 (Philadelphia Fed real-time data) shows the first two revisions turning negative from 2023, after averaging +11.9 thousand a month in 2000–15. With the rival reading, the break test, and a test on September 2026 to August 2027.
claim: Since 2023 the first estimates of US payroll growth have run too high, by more than the slowdown in hiring explains; the first two revisions to September 2026 – August 2027 will again fall more than {{v:w_line23}} thousand below their 1985–2015 pattern.
evidence: First two revisions, average a month: **{{v:p4_mean}} thousand** from January 2023 to August 2026 (t {{v:p4_t}} against zero), against {{v:p2_mean}} in 2000–15. Lowest in 2025 ({{v:cy2025}}); January–August 2026, {{v:cy2026}}. Years to March 2023–26: **{{v:r23_mean_abs}} thousand** a year below the 1985–2015 pattern.
objection: Hiring slowed in each of those years, and slowing years have tended to be revised down.
reply: That cannot be ruled out. But the seven years before 2016 whose pace fell by over 500,000 slowed more (by {{v:slow_pre_dF_abs}} thousand on average, against {{v:dF23_mean_abs}}), and {{v:slow_pre_pos}} of them were revised up.
disproof: The first two revisions to September 2026 – August 2027 come in above {{v:w_a}} + {{v:w_b}} × (change in pace ÷ 100,000) − {{v:w_line23}} thousand: above {{v:w_line0}} thousand if the pace is unchanged.
disproof_short: First two revisions to September 2026 – August 2027 above {{v:w_line23}} thousand below their 1985–2015 pattern ({{v:w_line0}} thousand at an unchanged pace).
questions: Why are US jobs numbers revised so much? | Were the 2025 payroll revisions unusual?
status: draft
published: 2026-12-19
run: 55
---

## The short answer

Each month’s first estimate of US payroll growth is revised twice over the next two months. From 2000 to 2015 those first two revisions added {{v:p2_mean_abs}} thousand jobs a month on average: the first figure was, if anything, too low. From January 2023 to August 2026 they took off {{v:p4_mean_abs}} thousand a month, {{v:p4_diff_abs}} thousand less than in 2000–15 (t {{v:p4_diff_t}}), and {{v:p4_down}}% of months were revised down. The worst year was 2025, when every month was revised down; in January–August 2026 the average was {{v:cy2026}}.

Hiring slowed over the same years, and slow years have tended to be revised down. Allowing for that, every year to March 2023–26 still came in below the 1985–2015 pattern, by {{v:r23_mean_abs}} thousand a year on average. A smaller, less certain shortfall shows in 2016–19.

## Background

The Bureau of Labor Statistics estimates the monthly change in nonfarm payroll jobs from a survey of employers. The first estimate uses the returns in by the publication date; the second and third, a month and two months later, add late returns. Once a year an annual benchmark resets the level to a near-complete count from unemployment-insurance tax records. All figures here are seasonally adjusted, so any change in seasonal factors between estimates is counted too.

Why would revisions follow the pace of hiring? Two possible reasons, neither tested here: late returns may come disproportionately from firms that are shrinking or closing, and the estimates for firms opening and closing lean on recent trends, so they lag at turning points.

## Data and method

The Federal Reserve Bank of Philadelphia keeps every published vintage of the payroll series in its Real-Time Data Set for Macroeconomists: the whole history as it stood each month from December 1964 to {{v:latest_vintage}}. The script takes each month’s change in the first, second and third vintage that carries it, and skips the {{v:dup_vintage}} vintage, which repeats September’s because no figures were released during the government shutdown. It reproduces all {{v:xchk_n}} first, second and third estimates in the bank’s own release table.

The **first two revisions** of a month are its third estimate less its first. Revisions for March 2020 to March 2022 are left out of every average and fit: March 2020 alone was revised from {{v:pan_m2020_first}} to {{v:pan_m2020_third}} thousand. Yearly figures run from April to March, the month the benchmark is set on. The **change in pace** is the sum of a year’s first estimates less the sum for the year before; for the year to March 2023 it is measured against the reopening year to March 2022.

The **1985–2015 pattern** is a straight-line fit of each year’s first two revisions on its change in pace over the {{v:pre_n}} years to March 1985–2015: {{v:pre_a}} thousand plus {{v:pre_b}} thousand per 100,000 change in pace, with a typical miss of {{v:pre_sd}} thousand.

## Findings

The lead chart needs no fitted line. The first two revisions averaged {{v:p1_mean}} thousand a month in 1985–99, {{v:p2_mean}} in 2000–15 and {{v:p3_mean}} from 2016 to February 2020, a fall too small to tell from chance (t {{v:p3_diff_t}} against 2000–15). April–December 2022 averaged {{v:p22_mean}} (t {{v:p22_t}}). 

The clear break is in 2023: {{v:cy2023}} that year, {{v:cy2024}} in 2024 and {{v:cy2025}} in 2025, then {{v:cy2026}} in January–August 2026, with {{v:cy2026_down}}% of months revised down, close to the 2000–15 share of {{v:p2_down}}%. Most of the shortfall since 2023 comes in the second revision (third less second estimate): {{v:p4_r3}} thousand a month, against {{v:p4_r2}} in the first (2000–15: {{v:p2_r3}} and {{v:p2_r2}}).

{{chart:years}}

Allowing for the pace of hiring, all four years to March 2023–26 came in below the 1985–2015 pattern, by {{v:r2325_min_abs}} to {{v:r23_max_abs}} thousand. The years to March 2016–19 were below it too, by {{v:r1619_mean_abs}} thousand on average, each by less than a typical miss. Runs like that have happened before: 1985 to 1989 were five years in a row below the same line, by {{v:res8589_abs}} thousand on average, and 1990 was above it.

| Year to March | First two revisions | Less the 1985–2015 pattern | Change in pace |
|---|---:|---:|---:|
| 2016 | {{v:s2016}} | {{v:res2016}} | {{v:dF2016}} |
| 2017 | {{v:s2017}} | {{v:res2017}} | {{v:dF2017}} |
| 2018 | {{v:s2018}} | {{v:res2018}} | {{v:dF2018}} |
| 2019 | {{v:s2019}} | {{v:res2019}} | {{v:dF2019}} |
| 2020–22 | left out | | |
| 2023 | {{v:s2023}} | {{v:res2023}} | {{v:dF2023}} |
| 2024 | {{v:s2024}} | {{v:res2024}} | {{v:dF2024}} |
| 2025 | {{v:s2025}} | {{v:res2025}} | {{v:dF2025}} |
| 2026 | {{v:s2026}} | {{v:res2026}} | {{v:dF2026}} |

^ Thousands of jobs, seasonally adjusted, sums over April to March. Each cell is rounded on its own.

The link with the pace is positive in all {{v:n_specs_all}} samples in the data files, though its size varies, from {{v:slope_min}} to {{v:slope_max}} thousand per 100,000 ({{v:h_b}} over 1985–2026, t {{v:h_t_nw}} allowing for neighbouring years). Month by month, a revision cannot be predicted from its own first estimate (t {{v:m_first_t}}) or from how far that sits from the previous twelve (t {{v:m_dev_t}}), and revisions line up with the third estimate (t {{v:m_third_t}}): they are not just noise being undone.

## The argument

What the data show: since 2023 the first two revisions have been negative on average, {{v:p4_diff_abs}} thousand a month below their 2000–15 level, and more negative than the slowdown in hiring explains. The first estimates were never quite efficient forecasts, since their revisions did not average zero before either; what is new is the change in sign.

> Hypothesis: the first estimate now rests on a different mix of employers’ returns, for example because fewer employers reply in time, so the late returns pull it down on average. The data here cannot test this: it would need the survey’s returns by reporting date.

The rival reading is that the payroll survey has not changed and only the economy has: the revisions simply react more strongly to slowdowns than they used to. That is still a change in how revisions behave, and the data cannot yet tell it from a lower average. Allowing both from 2016, the step is {{v:ss_step}} thousand a year (t {{v:ss_step_t}}) and the extra slope {{v:ss_slope}} per 100,000 (t {{v:ss_slope_t}}): neither is clear alone, but together they reject “no change” (F {{v:joint_F}}, p {{v:joint_p}}%). Nor were the 2023–26 slowdowns unusually large: each was smaller than 2009’s ({{v:dF2009}} thousand).

+++ When did it start? The break test in detail
Adding a step to the pattern from each start year from {{v:brk_first_k}} to {{v:brk_last_k}}, the largest starts in {{v:brk_best}} ({{v:brk_best_size}} thousand a year, t {{v:brk_t2}}). Because the search picks the year, the bar is higher: in 2,000 simulated histories with no break, {{v:brk_p1}}% reach that t, so it sits at the usual 5% bar, within simulation error. If misses persist from year to year as they did in 1985–2015 (correlation {{v:brk_rho}}), the bar rises to {{v:brk_crit_ar}} and {{v:brk_p_ar}}% reach it. A steady downward trend fits less well than a step from 2016 (share of variation explained {{v:r2_trend}} against {{v:r2_step16}}).
+++

The test is the twelve months from September 2026 to August 2027. None has a third estimate yet, though September’s first two estimates are out ({{v:sep26_first}} and then {{v:sep26_second}} thousand). On the same twelve months of each year, the 1985–2015 pattern is {{v:w_a}} thousand plus {{v:w_b}} per 100,000 change in pace (typical miss {{v:w_sd}}). The {{v:w_shift23_n}} such windows since 2023 all fell below it, by {{v:w_shift23_abs}} thousand on average. The line sits halfway, {{v:w_line23}} thousand below the pattern: {{v:w_line0}} thousand if the pace is unchanged. Below the line, the shortfall has persisted; above it, the claim fails.

+++ How reliable the test is
If nothing has changed since 2015 and misses were independent, revisions would fall below the line {{v:w_err23}}% of the time; because misses persist (correlation {{v:w_rho}} between windows in 1985–2015, and the last window was {{v:w_last}}), the figure is about {{v:w_err_ar}}%. A run of misses like 1985–89 would look the same. If the shift since 2023 continues, revisions come in above the line {{v:w_err23}}% of the time. The test also separates a lower average from a stronger reaction to slowdowns unless the window’s pace falls by more than about {{v:w_sep_thr}} thousand.
+++

## Objections and replies

**March 2020 drives it.** It cannot: its revisions and those of every month to March 2022 are left out.

**It is the benchmark.** Leaving out every month whose second or third estimate came out with the annual benchmark, {{v:benchB_below}} of the {{v:recent_n}} years since 2016 are still below the pattern.

**It is the 2025 shutdown.** The skipped vintage is not counted as a release, and 2023 and 2024 were already {{v:r2325_min_abs}} and {{v:r2024_abs}} thousand below the pattern.

## Limits

- One survey and seasonally adjusted data only: changes in seasonal factors are part of the revisions and cannot be separated here.
- Four windows set the test’s line (standard error of the shift about {{v:w_shift23_se}} thousand), and early 2026 ran close to it.
- Survey response rates, the obvious test of the hypothesis, are not in these files: bls.gov refused the download.
- Later revisions, including the annual benchmark, are not the subject here. For the year to March 2025 they came to {{v:lat2025}} thousand, on top of {{v:s2025}} from the first two revisions.

## Sources

- Federal Reserve Bank of Philadelphia, [Real-Time Data Set for Macroeconomists: nonfarm payroll employment (EMPLOY)](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/employ), monthly vintages and first-, second- and third-release values; data from the US Bureau of Labor Statistics, Current Employment Statistics.
- Federal Reserve Bank of St Louis, ALFRED, [USREC](https://alfred.stlouisfed.org/series?seid=USREC): recession months from the NBER’s business-cycle dates, vintage 1 December 2026.
- Every file, series code and calculation: [data sources for this piece](../../data/payroll-revisions/SOURCES.md).

## Revision history

- 19 December 2026: first published.

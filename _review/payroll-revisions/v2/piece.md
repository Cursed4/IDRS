---
title: Are the first US jobs figures too high when hiring slows?
topic: Labour markets
standfirst: They have become so. From 1985 to 2015 the first two revisions to US payroll growth usually added jobs, and added fewer when hiring slowed. Since 2016 they have come in below that pattern in every year outside the pandemic, and since 2023 they have cut jobs every year.
summary: The first two revisions to US payroll growth fell below their 1985–2015 pattern in all {{v:recent_n}} years to March since 2016 outside the pandemic, by {{v:recent_mean_abs}} thousand jobs a year on average; the average monthly revision went from {{v:p2_mean}} thousand in 2000–15 to {{v:p4_mean}} thousand since April 2022.
description: Every vintage of US nonfarm payrolls since 1964 (Philadelphia Fed real-time data) shows the first two revisions falling below their 1985–2015 pattern since 2016, whatever the pace of hiring. Month by month the revisions look like news, not a biased first estimate. With a test on September 2026 to August 2027.
claim: Since 2016 the first two revisions to US payroll growth have run below their 1985–2015 pattern whatever the pace of hiring: a fall in the average revision, not a stronger reaction to slowdowns.
evidence: All **{{v:recent_n}} of {{v:recent_n}}** years to March since 2016 (pandemic left out) came in below the 1985–2015 pattern, by **{{v:recent_mean_abs}} thousand** a year on average, including 2018 and 2019, when hiring sped up. Average monthly revision: {{v:p2_mean}} thousand in 2000–15, **{{v:p4_mean}}** since April 2022.
objection: The start year was picked after looking, and a formal search for the break only just clears the 5% bar.
reply: True. The sign holds for any start from 2014 to 2019; the size does not. The test below checks it on months not yet revised.
disproof: The first two revisions to September 2026 – August 2027 come in less than {{v:w_line_gap}} thousand below the 1985–2015 pattern for that year’s pace. Without the drift that happens {{v:w_pass_new}}% of the time; with it, {{v:w_pass_old}}%.
disproof_short: First two revisions to September 2026 – August 2027 within {{v:w_line_gap}} thousand of their 1985–2015 pattern, or above it.
questions: Why are US jobs numbers revised so much? | Were the 2025 payroll revisions unusual?
status: draft
published: 2026-12-19
run: 55
---

## The short answer

For thirty years the first estimate of US payroll growth was, if anything, too low. From 1985 to 2015 the two monthly revisions that follow each estimate added jobs in most years, and added fewer in years when hiring slowed.

That changed around 2016. In all {{v:recent_n}} years to March since then, leaving out the pandemic, the two revisions came in below their 1985–2015 pattern: by {{v:recent_mean_abs}} thousand jobs a year on average, and by {{v:r23_min_abs}} to {{v:r23_max_abs}} thousand in each year since 2023. Month by month, the average revision went from {{v:p2_mean}} thousand in 2000–15 to {{v:p4_mean}} thousand since April 2022.

So the first figures are now too high when hiring slows, but not only then: the drift showed in 2018 and 2019 too, when hiring sped up. When it started is uncertain; a formal search only just finds a break.

## Background

Each month the Bureau of Labor Statistics estimates the change in nonfarm payroll jobs from a survey of employers. The first estimate uses the returns in by the publication date. The second and third estimates, a month and two months later, add late returns and update seasonal adjustment. Once a year an annual benchmark resets the level to a near-complete count from unemployment-insurance tax records.

There are two textbook views of revisions. If the first estimate is a noisy reading, revisions undo the noise, so a first estimate that looks high tends to be revised down. If it is an efficient forecast, revisions bring news nobody could have known at the time, and cannot be predicted from the first estimate.

## Data and method

The Federal Reserve Bank of Philadelphia keeps every published vintage of the payroll series in its Real-Time Data Set for Macroeconomists: the whole history as it stood each month from December 1964 to {{v:latest_vintage}}. The script takes each month’s change in the first, second and third vintage that carries it. It skips the {{v:dup_vintage}} vintage, which repeats September’s because no figures were released during the government shutdown. It reproduces all {{v:xchk_n}} first, second and third estimates in the bank’s own release table.

Years run from April to March, the month the benchmark is set on. For each year to March:

- the **two monthly revisions** are the sum of its twelve months’ third estimates less their first estimates;
- the **change in pace** is the sum of its first estimates less the sum for the year before.

The **1985–2015 pattern** is a straight-line fit of the two revisions on the change in pace over the {{v:pre_n}} years to March 1985–2015: {{v:pre_a}} thousand jobs plus {{v:pre_b}} thousand per 100,000 change in pace, with a typical miss of {{v:pre_sd}} thousand. The years to March 2020, 2021 and 2022 are left out throughout: March 2020 alone was revised from {{v:pan_m2020_first}} to {{v:pan_m2020_third}} thousand.

## Findings

{{chart:monthly}}

The simplest view needs no fitted line. Over 2000–15 the two revisions added {{v:p2_mean}} thousand jobs a month on average and cut jobs in {{v:p2_down}}% of months. From 2016 to February 2020 the average was {{v:p3_mean}} thousand; since April 2022 it has been {{v:p4_mean}} thousand, with {{v:p4_down}}% of months revised down.

The lead chart sets each year against the 1985–2015 pattern, which allows for the pace of hiring. All {{v:recent_n}} years since 2016 are below it: by {{v:r1619_mean_abs}} thousand on average in 2016–19 and {{v:r23_mean_abs}} thousand in 2023–26. Runs below the line have happened before: the years to March 1985 to 1989 were five in a row.

| Year to March | Two monthly revisions | Less the 1985–2015 pattern | Change in pace |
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

{{chart:bins}}

Over a year, the revisions also move with the pace. Years whose first estimates slowed by more than 500,000 against the year before averaged {{v:bin_slow_mean}} thousand; years that sped up by as much averaged {{v:bin_fast_mean}}. Before 2016 most slow years still added jobs ({{v:slow_pre_pos}} of {{v:slow_pre_n}}), just fewer. The fitted link over 1985–2026, {{v:h_b}} thousand per 100,000 change in pace, is positive in all {{v:n_specs}} samples tried (the main ones are below).

Month by month, though, the revisions cannot be predicted from what is known when the first estimate comes out. Over {{v:m_n}} months, a month’s two revisions are unrelated to its own first estimate (t {{v:m_first_t}}) and to how far it sits from the previous twelve (t {{v:m_dev_t}}), with standard errors that allow for neighbouring months. That is what news looks like: the yearly link comes from later months’ hiring, which earlier months’ first estimates could not know.

| Sample (years to March unless stated) | Thousand jobs per 100,000 | t |
|---|---:|---:|
| From 1967 | {{v:rob1967_b}} | {{v:rob1967_t}} |
| From 1985 | {{v:rob1985_b}} | {{v:rob1985_t}} |
| From 1995 | {{v:rob1995_b}} | {{v:rob1995_t}} |
| From 1985, no recession years | {{v:robnorec_b}} | {{v:robnorec_t}} |
| From 1985, without 2009 | {{v:robno2009_b}} | {{v:robno2009_t}} |
| From 1985, without benchmark months | {{v:robbench_b}} | {{v:robbench_t}} |
| Calendar years from 1985 | {{v:robcal_b}} | {{v:robcal_t}} |

^ Slope of a year’s two monthly revisions on its change in pace. Years to March 2020–22 left out. Benchmark months: those whose second or third estimate came out with the annual benchmark. All {{v:n_specs}} samples, with standard errors, are in the data files.

## The argument

What the data show: since about 2016 the first two revisions have fallen below their old pattern, and the fall does not depend on the pace of hiring. Month by month, the revisions cannot be predicted from the first estimate itself.

> Hypothesis: the first estimate has come to rest on a different mix of employers’ returns, so the late returns added over the next two months now pull it down on average. The data here cannot test this: it would need the survey’s returns by reporting date.

The rival reading is that nothing has changed except the economy: most years since 2016 were slowdowns, and slow years have always been revised down relative to fast ones. Two facts weigh against it. In 2018 and 2019 the pace rose ({{v:dF2018}} and {{v:dF2019}} thousand) and the revisions still came in below the pattern ({{v:res2018}} and {{v:res2019}}). And the monthly average had already fallen in 2016–20, before the large slowdowns.

How sure is the break? Adding a step to the pattern from each possible start year from {{v:brk_first_k}} to {{v:brk_last_k}}, the largest step starts in {{v:brk_best}} ({{v:brk_best_size}} thousand a year, t {{v:brk_best_t}}); a step from 2016 is {{v:brk_2016_size}} (t {{v:brk_2016_t}}). Because the search picks the start year, the bar is higher: in 2,000 simulated histories with no break, the largest t passes {{v:brk_crit}} in 5% of them. The best step only reaches that bar. A steady downward trend fits about as well ({{v:trend_b}} thousand a year, each year, t {{v:trend_t}}).

The test is the twelve months from September 2026 to August 2027, none of which has a third estimate yet (September’s and October’s first estimates are out: {{v:sep26_first}} and {{v:oct26_first}} thousand). On the same months of each year, the 1985–2015 pattern is {{v:w_a}} thousand plus {{v:w_b}} thousand per 100,000 change in pace (typical miss {{v:w_sd}}). {{v:w_below}} of the {{v:w_n_recent}} such windows since 2016 came in below it, by {{v:w_shift_abs}} thousand on average. The line sits halfway: {{v:w_line_gap}} thousand below the pattern at the window’s own pace. Below the line, the drift is confirmed; above it, the claim fails.

## Objections and replies

**It is just the slowdowns of 2023–26.** They made the misses larger, but 2016–19 were below the pattern too, including two years in which hiring sped up.

**March 2020 drives it.** It cannot: the years to March 2020–22 are left out of every fit and every count.

**It is the benchmark.** Leaving out every month whose second or third estimate came out with the annual benchmark, the link with the pace is {{v:robbench_b}} thousand per 100,000, and {{v:benchB_below}} of the {{v:recent_n}} recent years are still below the pattern.

**Eight years prove little.** Agreed: the formal search puts the break at the edge of the 5% bar. The sign is steady; the size is uncertain. That is why the page sets a test rather than a verdict.

## Limits

- One survey, seasonally adjusted data only: seasonal re-estimation is part of the two revisions and cannot be separated here.
- The test is wrong about {{v:w_pass_old}}% of the time each way: one window moves the odds, it does not settle them.
- Survey response rates, the obvious candidate for the hypothesis, are not in these files: bls.gov refused the download.
- Later revisions, including the annual benchmark, are not the subject here. For the year to March 2025 they came to {{v:lat2025}} thousand, on top of {{v:s2025}} from the two monthly revisions.

## Sources

- Federal Reserve Bank of Philadelphia, [Real-Time Data Set for Macroeconomists: nonfarm payroll employment (EMPLOY)](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/employ), monthly vintages and first-, second- and third-release values; data from the US Bureau of Labor Statistics, Current Employment Statistics.
- Federal Reserve Bank of St Louis, ALFRED, [USREC](https://alfred.stlouisfed.org/series?seid=USREC): recession months from the NBER’s business-cycle dates, vintage 1 December 2026.
- Every file, series code and calculation: [data sources for this piece](../../data/payroll-revisions/SOURCES.md).

## Revision history

- 19 December 2026: first published.

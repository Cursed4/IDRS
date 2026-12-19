---
title: Are the first US jobs figures too high when hiring slows?
topic: Labour markets
standfirst: Yes, and since 2019 by more than the slowdown explains. The first two revisions to US payroll growth have long moved in the direction of the change in hiring pace; in each of the last six years they have also cut more than that pattern predicts.
summary: Since 1985 the first two revisions to a year’s US payroll growth have added about {{v:h_b}} thousand jobs for each 100,000 by which the year’s first estimates beat the year before (and cut as much when they fell short); in all six years since 2019 they cut more than that rule predicts, by {{v:recent_mean_resid_abs}} thousand a year on average.
description: Philadelphia Fed real-time data on every vintage of US nonfarm payrolls since 1964 show that the first two revisions follow the change in hiring pace, and that since 2019 they have cut job growth by more than that pattern predicts. With a test on September 2026 to March 2027.
claim: The first two revisions to US payroll growth follow the change in hiring pace; since 2019 they have also leaned towards cuts, by about {{v:recent_mean_resid_abs}} thousand jobs a year beyond what the pace explains.
evidence: Years to March 1985–2026: **{{v:h_b}} thousand jobs per 100,000** change in first-estimate pace (s.e. {{v:h_se}}); positive in all {{v:n_specs}} samples ({{v:slope_min}} to {{v:slope_max}}). Since 2019 the revisions fell below the 1985–2018 rule in **{{v:recent_neg_resid}} of {{v:recent_n}} years**, by {{v:recent_mean_resid_abs}} thousand a year on average.
objection: Every year since 2023 has slowed, so a stronger pace effect would look exactly like a lean.
reply: Fair: the years since 2019 cannot tell the two apart. They disagree only when hiring speeds up, which is what the test below waits for.
disproof: First estimates for September 2026 to March 2027 total at least {{v:w_prev_F}} thousand (the same months a year earlier) and their two monthly revisions add jobs. With the lean that happens {{v:wpA_pos}}% of the time; without it, {{v:wpB_pos}}%.
disproof_short: First estimates for September 2026 to March 2027 at least as high as a year earlier, with their first two revisions adding jobs.
questions: Why are US jobs numbers revised so much? | Were the 2025 payroll revisions unusual?
status: draft
published: 2026-12-19
run: 55
---

## The short answer

The first estimate of US payroll growth is revised twice in the next two months, as late survey returns arrive. Those two revisions are not random. Over a year, they move in the direction of the change in hiring pace: in the years to March 1985–2026, each 100,000 jobs by which a year’s first estimates fell short of the year before was followed by about {{v:h_b}} thousand more jobs taken off by the two revisions, and about as many added when the pace picked up. The link is positive in all {{v:n_specs}} samples tried.

Since 2019 the revisions have also leaned down. In each of the {{v:recent_n}} years to March since then (leaving out the pandemic years to March 2021 and 2022), they cut more than the 1985–2018 pattern predicts, by {{v:recent_mean_resid_abs}} thousand jobs a year on average. In the year to March 2026 the pattern predicted {{v:rule26}} thousand; the revisions came to {{v:s2026}} thousand.

So the first figures have been too high when hiring slows, and lately by more than the slowdown explains. Whether that lean is new or the pace effect has simply grown stronger cannot be settled from the past: the two readings only disagree in a year when hiring speeds up.

## Background

Each month the Bureau of Labor Statistics estimates the change in nonfarm payroll jobs from a survey of employers. The first estimate uses the returns that have arrived by the publication date; the second and third estimates, a month and two months later, add late returns and update seasonal adjustment. Once a year, an annual benchmark resets the level to a near-complete count from unemployment-insurance tax records, and later estimates change again.

The first estimate is the one markets and policymakers act on. If its errors were pure noise, revisions would not be predictable from anything known when it is published. The question here is whether they are, and which way they run when hiring slows.

## Data and method

The Federal Reserve Bank of Philadelphia keeps every published vintage of the payroll series in its Real-Time Data Set for Macroeconomists: {{v:n_vintages}} monthly vintages from December 1964 to {{v:latest_vintage}}, each the whole history as it stood at that date. From them the script takes each month’s change in the first, second and third vintage that carries it, and in the latest. It reproduces all {{v:xchk_n}} first, second and third estimates in the bank’s own release table.

Years run from April to March, the month the benchmark is set on. For each year to March:

- the **two monthly revisions** are the sum of its twelve months’ third estimates less their first estimates;
- the **change in first-estimate pace** is the sum of its first estimates less the sum for the year before. It is known as soon as March has its first estimate, before either revision;
- **later revisions** are the latest estimates less the third, for years that have been through a benchmark (years to March 2025 and before).

The years to March 2021 and 2022 are left out of the fits: the pandemic swings in pace (first estimates {{v:pan_down_m}} million jobs lower than the year before, then {{v:pan_up_m}} million higher) would decide every slope on their own. The headline sample starts in 1985; other starts are shown. A noise error would bias the link towards a negative slope, not a positive one: a first estimate that is too low makes the year look slower and is then revised up.

## Findings

The lead chart compares each year’s two monthly revisions with a rule fitted on the years to March 1985–2018: about {{v:pre_a}} thousand jobs plus {{v:pre_b}} thousand per 100,000 change in pace (typical miss {{v:pre_sd}} thousand). Since 2019 every year has fallen below it, by {{v:recent_resid_min_abs}} to {{v:recent_resid_max_abs}} thousand. It is not unprecedented: the years to March 1985 to 1989 were also below it, by {{v:res8589_abs}} thousand a year on average.

{{chart:bins}}

Sorting the years shows the pace link without any fitted line. When a year’s first estimates slowed by more than 500,000 jobs against the year before, the two revisions cut jobs in {{v:bin_slow_neg}} of {{v:bin_slow_n}} years. When they sped up by more than 500,000, the revisions added jobs in {{v:bin_fast_pos}} of {{v:bin_fast_n}}. In between, they added jobs in {{v:bin_mid_pos}} of {{v:bin_mid_n}}. About {{v:r2_share}}% of the link arrives with the second estimate, the rest with the third.

{{chart:slopes}}

The link holds across samples: {{v:slope_min}} to {{v:slope_max}} thousand per 100,000 for the two monthly revisions, with t-statistics of {{v:t_min}} to {{v:t_max}}. It is smaller from 1967 than from 1985. Leaving out November and December, whose third estimate comes out with the annual benchmark, gives a similar result. Later revisions lean the same way in most samples but are noisier: {{v:lat_min}} to {{v:lat_max}}, and close to zero once the pandemic years are in.

| Year to March | First estimates | Third estimates | Latest | Change in first-estimate pace | Two monthly revisions | Less the 1985–2018 rule |
|---|---:|---:|---:|---:|---:|---:|
| 2019 | {{v:F2019}} | {{v:T2019}} | {{v:L2019}} | {{v:dF2019}} | {{v:s2019}} | {{v:res2019}} |
| 2020 | {{v:F2020}} | {{v:T2020}} | {{v:L2020}} | {{v:dF2020}} | {{v:s2020}} | {{v:res2020}} |
| 2023 | {{v:F2023}} | {{v:T2023}} | {{v:L2023}} | {{v:dF2023}} | {{v:s2023}} | {{v:res2023}} |
| 2024 | {{v:F2024}} | {{v:T2024}} | {{v:L2024}} | {{v:dF2024}} | {{v:s2024}} | {{v:res2024}} |
| 2025 | {{v:F2025}} | {{v:T2025}} | {{v:L2025}} | {{v:dF2025}} | {{v:s2025}} | {{v:res2025}} |
| 2026 | {{v:F2026}} | {{v:T2026}} | {{v:L2026_now}} | {{v:dF2026}} | {{v:s2026}} | {{v:res2026}} |

^ Thousands of jobs, seasonally adjusted, sums over April to March. Latest: the {{v:latest_vintage}} vintage; the year to March 2026 has not yet been benchmarked. Each cell is rounded on its own.

The year to March 2025 shows the two parts together. Its first estimates added {{v:F2025}} thousand jobs; the latest figures add {{v:L2025}} thousand. Of the {{v:tot2025}} thousand change, {{v:s2025}} came from the two monthly revisions and {{v:lat2025}} from later revisions, mostly the benchmark.

## The argument

What the data show: first estimates understate changes in hiring pace, and the two monthly revisions correct part of the gap. They are not efficient forecasts of the later figures, since their revisions can be predicted from a number published with them.

> Hypothesis: the employers who report late are those whose hiring moves most with the cycle, so the first estimate, built from early reporters, leans towards last year’s pace. The data here cannot test this directly: it would need the survey’s returns by reporting date.

The lean since 2019 has two readings. On the first, something in how the first estimate is made now biases it upwards whatever the pace. On the rival reading, there is no lean: the pace effect is stronger than it used to be, about {{v:B_slope}} thousand per 100,000 if fitted to the years since 2019. Both fit those years, because all but one of them slowed. They disagree when hiring speeds up: the lean still predicts cuts, the rival predicts additions.

The test uses the seven months from September 2026 to March 2027, none of which has a third estimate yet. Fitted the same way on those months of each year, 1985–2018, the rule is {{v:w_a}} thousand plus {{v:w_b}} thousand per 100,000 change in pace (typical miss {{v:w_sd}}). In all six of these windows since 2019 the revisions fell below it, by {{v:w_shift_abs}} thousand on average. If the window’s first estimates total at least {{v:w_prev_F}} thousand, the same months’ total a year earlier, the lean predicts revisions of about {{v:wA_0}} thousand and the rival {{v:wB_0}}. From 1985 to 2018, revisions added jobs in {{v:w_hist_pos}} of the {{v:w_hist_n}} windows whose pace did not fall.

## Objections and replies

**It is regression to the mean.** A year that looks slow at first is likely to look less slow later. That is what noise in the first estimate would do, and it would make the slope negative. The slope is positive: years that look slow at first look slower still.

**It is recessions.** The {{v:rec_years_n}} years to March with a recession month carry large revisions. Without them the slope is still {{v:slope_norec}} thousand per 100,000 (t {{v:t_norec}}).

**The years overlap in their errors.** The fit’s misses are correlated from one year to the next ({{v:h_ac1}}). Allowing for that roughly, the t-statistic of the 1985–2026 slope falls from {{v:h_t}} to about {{v:h_t_adj}}: weaker, still clear.

**It is the benchmark leaking in.** November’s and December’s third estimates come out with the annual benchmark. Without those months the link is {{v:slope_nond}} thousand per 100,000 over ten months, and the recent years are still below the rule.

## Limits

- One country, one survey. Seasonal re-estimation is part of the two monthly revisions, and the data here are seasonally adjusted only, so its share cannot be separated.
- The lean rests on six years, five of them slowdowns, and has one precedent (1985–89). It is a pattern, not yet a finding about method.
- The test window can only decide between the readings if its pace does not fall. If the first estimates come in lower than a year earlier, both readings predict cuts and the test is undecided. One window shifts the odds; it cannot settle them.
- The mechanism is a hypothesis. Survey response rates, which could explain both the lean and the pace link, are not in these files (bls.gov refused the download).

## Sources

- Federal Reserve Bank of Philadelphia, [Real-Time Data Set for Macroeconomists: nonfarm payroll employment (EMPLOY)](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/employ), monthly vintages and first-, second- and third-release values; data from the US Bureau of Labor Statistics, Current Employment Statistics.
- Federal Reserve Bank of St Louis, ALFRED, [USREC](https://alfred.stlouisfed.org/series?seid=USREC): recession months from the NBER’s business-cycle dates, vintage 1 December 2026.
- Every file, series code and calculation: [data sources for this piece](../../data/payroll-revisions/SOURCES.md).

## Revision history

- 19 December 2026: first published.

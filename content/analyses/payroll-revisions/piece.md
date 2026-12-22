---
title: Have the first US jobs figures started running too high?
topic: Labour markets
standfirst: Since 2023 at least, yes, though 2026 so far is mixed. The two revisions that follow each monthly estimate took off {{v:p4_mean_abs}} thousand jobs a month on average from January 2023 to August 2026, where in 2000–15 they added {{v:p2_mean_abs}} thousand. March–August 2026 averaged {{v:p_marAug26}} thousand.
summary: From January 2023 to August 2026 the first two revisions to US payroll growth averaged {{v:p4_mean}} thousand jobs a month, against {{v:p2_mean}} thousand in 2000–15; each year to March 2023–26 fell short of the 1985–2015 relation with the pace of hiring, by {{v:r23_mean_abs}} thousand a year on average.
description: Every vintage of US nonfarm payrolls since 1964 (Philadelphia Fed real-time data) shows the first two revisions turning negative after the pandemic, after averaging +11.9 thousand a month in 2000–15. With the rival reading, the break tests, and a test on September 2026 to August 2027.
claim: Since 2023 the revisions to US payroll growth have fallen short of what their 1985–2015 relation with the pace of hiring predicts, and they will again fall at least {{v:w_line23}} thousand short over September 2026 – August 2027.
evidence: First two revisions, average a month: **{{v:p4_mean}} thousand** from January 2023 to August 2026, against {{v:p2_mean}} in 2000–15. Years to March 2023–26: **{{v:r23_mean_abs}} thousand** a year below the 1985–2015 relation, though a break this clear (t {{v:brk_best_t}}) arises by chance in {{v:brk_p1}}% of simulated histories ({{v:brk_p_ar}}% if misses persist as in 1985–2015).
objection: Hiring slowed in each of those years, and slowing years have tended to be revised up by less.
reply: Partly. Three 1985–2015 slowdowns of similar size ({{v:comp_years}}) were all revised up; but 2008 and 2009 were revised down, and on a 2003–15 base the shortfall is smaller.
disproof: If the pace of hiring is unchanged: the first two revisions to September 2026 – August 2027, summed over the twelve months, come in above {{v:w_line0}} thousand (about {{v:w_line0_m}} a month). The line rises {{v:w_b}} thousand for every 100,000 by which that year’s first estimates beat the year before (the relation fitted on September–August windows).
disproof_short: First two revisions to September 2026 – August 2027 above {{v:w_line0}} thousand summed over the year (at an unchanged pace of hiring).
questions: Why are US jobs numbers revised so much? | Were the 2025 payroll revisions unusual?
headline_number: {{v:p4_mean}} thousand
headline_label: jobs a month: the first two revisions to US payroll growth, January 2023 to August 2026 ({{v:p2_mean}} thousand in 2000–15)
findings: From January 2023 to August 2026 the first two revisions took {{v:p4_mean_abs}} thousand jobs a month off US payroll growth, and {{v:p4_down}}% of months were revised down; in 2000–15 they added {{v:p2_mean_abs}} thousand. | Allowing for slower hiring with the 1985–2015 relation, the years to March 2023–26 fell short of it by {{v:r23_mean_abs}} thousand a year. | A break this clear (t {{v:brk_best_t}}) arises by chance in {{v:brk_p1}}% of simulated histories, and the yearly data cannot say when the change began.
confidence: low
confidence_reason: The shortfall is plain in the averages, but if misses persist as they did in 1985–2015, a break this clear arises by chance in {{v:brk_p_ar}}% of simulated histories.
status: published
published: 2026-12-19
run: 55
---

## The short answer

Each month’s first estimate of US payroll growth is revised twice over the next two months. From 2000 to 2015 those first two revisions added {{v:p2_mean_abs}} thousand jobs a month on average: the first figure was, if anything, too low. From January 2023 to August 2026 they took off {{v:p4_mean_abs}} thousand a month, and {{v:p4_down}}% of months were revised down. The cut was largest in 2025. In 2026 it has faded: the average of the latest twelve months went from {{v:tr_mar26}} thousand in March to {{v:tr_aug26}} in August.

Hiring slowed over the same years, and slowing years have tended to be revised up by less. Allowing for that with the 1985–2015 relation, all eight years to March since 2016 outside the pandemic fell short of it, the four since 2023 by most. When the change began, the yearly data cannot tell.

## Background

The Bureau of Labor Statistics estimates the monthly change in nonfarm payroll jobs from a survey of employers. The first estimate uses the returns received by the publication date; the second and third, a month and two months later, add late returns. Once a year an annual benchmark resets the level to a near-complete count from unemployment-insurance tax records. All figures here are seasonally adjusted, so any change in seasonal factors between estimates is counted too.

Why would revisions follow the pace of hiring? Two possible reasons, neither tested here: late returns may come disproportionately from firms that are shrinking or closing, and the estimates for firms opening and closing lean on recent trends, so they lag at turning points.

## Data and method

The Federal Reserve Bank of Philadelphia keeps every published vintage of the payroll series in its Real-Time Data Set for Macroeconomists: the whole history as it stood each month from December 1964 to {{v:latest_vintage}}. The script takes each month’s change in the first, second and third vintage that carries it, and skips the {{v:dup_vintage}} vintage, which repeats September’s because no figures were released during the government shutdown. It reproduces all {{v:xchk_n}} first, second and third estimates from January 1965 in the bank’s own release table. That table leaves blank the estimates the shutdown disturbed (July to October 2025); the script takes them from the vintages.

The **first two revisions** of a month are its third estimate less its first. Revisions for March 2020 to March 2022 are left out of every average and fit, except one robustness check that is labelled as including them: March 2020 alone was revised from {{v:pan_m2020_first}} to {{v:pan_m2020_third}} thousand. Yearly figures run from April to March, the month the benchmark is set on. The **change in pace** is the sum of a year’s first estimates less the sum for the year before; for the year to March 2023 it is measured against the reopening year to March 2022.

The **1985–2015 relation** is a straight-line fit of each year’s first two revisions on its change in pace over the {{v:pre_n}} years to March 1985–2015: {{v:pre_a}} thousand plus {{v:pre_b}} thousand per 100,000 change in pace, with a typical miss of {{v:pre_sd}} thousand. Its constant means that in those years the first estimates were revised up even when the pace of hiring did not change, so a year with no revision at all now counts as a shortfall.

## Findings

The lead chart shows the averages without any fitted line. The first two revisions averaged {{v:p1_mean}} thousand a month from April 1985 to 1999, {{v:p2_mean}} in 2000–15 and {{v:p3_mean}} from 2016 to February 2020, a fall too small to tell from chance (t {{v:p3_diff_t}} against 2000–15). April–December 2022 averaged {{v:p22_mean}} (t {{v:p22_diff_t}}).

The averages turn sharply in 2023: {{v:cy2023}} that year, {{v:cy2024}} in 2024 and {{v:cy2025}} in 2025, when every month was revised down (July only just: {{v:jul25_rev}} thousand, one of the estimates the bank’s table leaves blank). In January–August 2026 the average was {{v:cy2026}}, but the median month was revised up, by {{v:p26_median}}, and March–August averaged {{v:p_marAug26}}. Individual months swing widely around these averages (standard deviation {{v:p4_sd}} thousand since 2023), so the shortfall is a bias across many months, not a forecast for any one release.

{{chart:years}}

Allowing for the pace of hiring, all four years to March 2023–26 fell short of the 1985–2015 relation, by {{v:r2325_min_abs}} to {{v:r23_max_abs}} thousand ({{v:r23_mean_abs}} on average). The years to March 2016–19 were below it too, by {{v:r1619_mean_abs}} thousand on average, each by less than a typical miss. Runs below the line have happened before: 1985 to 1989 were five years in a row below it, by {{v:res8589_abs}} thousand on average, and 1990 was above it.

| Year to March (April–March) | First two revisions | Less the 1985–2015 relation | Change in pace |
|---|---:|---:|---:|
| 2016 | {{v:s2016}} | {{v:res2016}} | {{v:dF2016}} |
| 2017 | {{v:s2017}} | {{v:res2017}} | {{v:dF2017}} |
| 2018 | {{v:s2018}} | {{v:res2018}} | {{v:dF2018}} |
| 2019 | {{v:s2019}} | {{v:res2019}} | {{v:dF2019}} |
| 2020–22 (left out) | | | |
| 2023 | {{v:s2023}} | {{v:res2023}} | {{v:dF2023}} |
| 2024 | {{v:s2024}} | {{v:res2024}} | {{v:dF2024}} |
| 2025 | {{v:s2025}} | {{v:res2025}} | {{v:dF2025}} |
| 2026 | {{v:s2026}} | {{v:res2026}} | {{v:dF2026}} |

^ Thousands of jobs, seasonally adjusted, sums over April to March. Each cell is rounded on its own.

The base matters. Fitted on 2003–15 instead, the relation is steeper ({{v:b03_b}} thousand per 100,000): the 2023 gap shrinks to {{v:b03_2023}} and the 2023–26 average to {{v:b03_mean23_abs}} below, though all {{v:b03_below}} recent years stay below. The link with the pace is positive in all {{v:n_specs_all}} samples in the data files, from {{v:slope_min}} to {{v:slope_max}} thousand per 100,000 (the 2003–15 fit above is steeper still).

Month by month, a revision is not related to its own first estimate (t {{v:m_first_t}}) but does line up with the third (t {{v:m_third_t}}). If the first figure were a best guess, that is what one would see: revisions bring news it could not contain. That is only half the textbook test, though. The revisions are not news in the full sense: their average has moved, and over a year they relate to figures published earlier ({{v:split_prev}} thousand per 100,000 of the previous year’s first estimates, 1985–2026, t {{v:split_prev_t}}).

## The argument

What the data show: since 2023 the first two revisions have been negative on average, and below what the 1985–2015 relation with the pace of hiring predicts. The first estimates were never quite efficient forecasts, since their revisions did not average zero in 1985–2015 either; what is new is the change in sign.

> Hypothesis: the first estimate now rests on a different mix of employers’ returns, for example because fewer employers reply in time, so the late returns pull it down on average. The data here cannot test this: it would need the survey’s returns by reporting date.

The rival reading is that the survey has not changed: revisions simply react more strongly to slowdowns than they used to. The data cannot yet tell this from a lower average, and past years cannot speak to it; only the test below can, and only if hiring does not slow sharply. Allowing both from 2016, the step is {{v:ss_step}} thousand a year (t {{v:ss_step_t}}) and the extra slope {{v:ss_slope}} per 100,000 (t {{v:ss_slope_t}}). Together they reject “no change” at 5% if misses are independent (p {{v:joint_p}}%); if misses persist, the result is borderline ({{v:joint_p_ar_lo}}–{{v:joint_p_ar_hi}}%).

+++ When did it start? The break tests in detail

Adding a step to the yearly relation from each start year from {{v:brk_first_k}} to {{v:brk_last_k}}, the largest starts in {{v:brk_best}} ({{v:brk_best_size}} thousand a year, t {{v:brk_t2}}), but starts from 2016 to 2019 fit almost as well (t {{v:brk_2016_t}} from 2016). Because the search picks the year, the bar is higher: in 10,000 simulated histories with no break, {{v:brk_p1}}% reach that t, just short of the usual 5% bar. If misses persist from year to year as they did in 1985–2015 (correlation {{v:brk_rho}}), the bar rises to about {{v:brk_crit_ar}} and {{v:brk_p_ar}}% reach it.

Month by month, the averages turn in 2022–23: a shift from April 2022, the first month after the pandemic gap, fits as well as one from January 2023 (t {{v:pA_diff_t}} and {{v:p4_diff_t}} against 2000–15, both with the start chosen after looking).

+++

The test is the twelve months from September 2026 to August 2027. None of them has a third estimate in the bank’s files yet, though September’s first two estimates are there ({{v:sep26_first}} and then {{v:sep26_second}} thousand). The Bureau of Labor Statistics published September’s third estimate on 4 December 2026, after the bank’s November vintage; the test will read it from the bank’s December file, so this page does not yet count it. Fitted on the same September-to-August windows of 1985–2015, the relation is {{v:w_a}} thousand plus {{v:w_b}} per 100,000 change in pace (typical miss {{v:w_sd}}). The four windows since 2023 all fell below it, by {{v:w_shift23_abs}} thousand on average (the first of them measured against a year that included pandemic months).

The test line sits halfway, {{v:w_line23}} thousand below the relation: {{v:w_line0}} thousand over the twelve months, about {{v:w_line0_m}} a month, if the pace is unchanged. Below the line, the shortfall has persisted; above it, the claim fails. The answer comes with August 2027’s third estimate.

+++ How reliable the test is

The test is weak. If nothing had changed since 2015, revisions would fall below the line {{v:w_err23}}% of the time with independent misses, and about {{v:w_err_ar}}% given how misses persist (correlation {{v:w_rho}} between windows in 1985–2015; the last window was {{v:w_last}}). If the shift continues, they would come in above it {{v:w_err23}}% of the time with independent misses, about {{v:w_err_ar_shift}}% with persistent ones. A pass makes the shift two to four times likelier than no change; it cannot rule out a run of misses like 1985–89. The shift itself rests on four windows. The test separates a lower average from a stronger reaction to slowdowns unless the window’s pace falls by more than about {{v:w_sep_thr}} thousand.

+++

## Objections and replies

**March 2020 drives it.** It cannot: its revisions and those of every month to March 2022 are left out.

**It is the benchmark.** Leaving out every month whose second or third estimate came out with the annual benchmark, the first two revisions averaged {{v:tb_p4}} thousand a month from January 2023 to August 2026, against {{v:tb_p2}} in 2000–15.

**It is the 2025 shutdown.** The skipped vintage is not counted as a release, and 2023 and 2024 were already {{v:r2325_min_abs}} and {{v:r2024_abs}} thousand below the relation.

## Limits

- One survey and seasonally adjusted data only: changes in seasonal factors are part of the revisions and cannot be separated here.
- The size of the shortfall depends on the base period (2003–15 gives a smaller one), and 2026 so far does not clearly continue it.
- Survey response rates, the obvious test of the hypothesis, are not in these files: bls.gov refused the download.
- Later revisions, including the annual benchmark, are not the subject here. For the year to March 2025 they came to {{v:lat2025}} thousand, on top of {{v:s2025}} from the first two revisions.

## Sources

- Federal Reserve Bank of Philadelphia, [Real-Time Data Set for Macroeconomists: nonfarm payroll employment (EMPLOY)](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/employ), monthly vintages and first-, second- and third-release values; data from the US Bureau of Labor Statistics, Current Employment Statistics.
- Federal Reserve Bank of St Louis, ALFRED, [USREC](https://alfred.stlouisfed.org/series?seid=USREC): recession months from the NBER’s business-cycle dates, vintage 1 December 2026.
- US Bureau of Labor Statistics, [The Employment Situation, November 2026](https://www.bls.gov/news.release/empsit.nr0.htm), released 4 December 2026, read 20 December 2026 (its release date only; no figure on this page comes from it).
- Every file, series code and calculation: [data sources for this piece](../../data/payroll-revisions/SOURCES.md).

## Revision history

- 22 December 2026: key findings box added under the headline (three findings, the headline number and a confidence rating with its reason, every figure drawn from the page’s own data); no claim or figure changed.
- 20 December 2026: a sentence added to say that the Bureau of Labor Statistics published September 2026’s third estimate on 4 December, after the vintage this page uses; it is not yet counted in the test. No figure changed.
- 19 December 2026: first published (review round 6 of the owner’s eight; five AI reviewers averaged 8.24, none below 7.0; round-6 corrections only).

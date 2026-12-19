# Notes: Are the first US jobs figures too high when hiring slows? (`payroll-revisions`)

Started run 55 (19 December 2026). New analysis (section 2: a new piece after run 54's improvement).

## Question
Are the first estimates of US payroll growth too high when hiring slows, and is anything about their recent revisions new?

## Data
- Philadelphia Fed Real-Time Data Set, EMPLOY: every vintage December 1964 to November 2026 (`employMvMd.xlsx`), and the bank's first/second/third table (cross-check: all 2,214 values reproduced). The workbook's document properties break openpyxl; `fetch.py` reads the XML directly.
- ALFRED USREC vintage 2026-12-01. fred.stlouisfed.org answered 403 on 19 December 2026 (ALFRED answered); bls.gov 403; nber.org 403.

## Method choices (run 55)
- Years to March (benchmark month). Pandemic years to March 2021 and 2022 left out of fits.
- Two monthly revisions = third − first; later = latest − third (years to March 2025 and before).
- Pace = sum of a year's first estimates less the year before (real time).
- Headline sample 1985–2026; other starts shown.
- Checked before round 1: calendar years (slope 3.6 from 1967, t 1.4; 8.4 from 1985, t 2.6; 10.1 from 1995, t 2.9): weaker than years to March. Rolling out-of-sample (training from 1985, predictions 1995–2026): RMSE 298 against 352 for the past mean; from 1967: 337 against 359.

## Open issues
(filled after each round)

## Rounds and outcome (run 55)
Six rounds (scores in `_review/payroll-revisions/scores.md`): 6.94, 7.64, 8.04 (held back: a false method sentence and an unsigned t), 7.80 (fold-out markup broken), 8.12 (held back: a figure under the wrong description, two false sentences), **8.24** (none below 7.0; the fact-checker found no wrong number, only a one-unit rounding of a value whose parts were not shown, corrected). Published v6 with round-6 corrections only (`_review/payroll-revisions/v6-published/`).

How the claim changed: v1 claimed revisions follow the pace and "leaned" down since 2019 (March 2020 drove the 2020 year; the October 2025 vintage was counted as a release). v2 rebuilt on a 1985–2015 rule with 2020–22 out and claimed a drift "whatever the pace". v3–v6 narrowed to what holds: monthly revisions negative since 2023 (−30.4 a month, HAC t −4.0) against +11.9 in 2000–15; every year to March 2023–26 below the 1985–2015 relation with pace; dating and "lower average vs steeper reaction" left open; 2026 so far mixed.

## Open issues for the first improvement
1. **Read the test**: September 2026 – August 2027 window; the answer comes with August 2027's third estimate (Philadelphia Fed vintage of about October 2027). Also refresh the vintages first: the December 2026 vintage (with September 2026's third estimate) was not in the bank's file on 19 December.
2. **The 2003 question** (economist, round 6): starting the break search in 1990 makes 2003 the best break (t −4.01); 2003 brought the NAICS conversion, the probability sample, the birth-death model and concurrent seasonal adjustment (from memory: find a BLS source before writing it). Report mean gaps by period (1990–2002 +151, 2003–15 −54) and consider the 2003–15 base as the main one.
3. News/noise by period (2000–15 slope +0.06, 2016–26 −0.08) and the persistence range at ρ 0.34 for the break search (bar ≈ 4.2, p ≈ 27%).
4. A ±249 typical-miss band on the second chart; chart 2's phone ticks and band labels.
5. Real-time value for a trader: trailing-average forecast barely beats zero (RMSE 46.8 vs 47.7 since 2016, finance round 6); say so.
6. Response rates (bls.gov 403) and not-seasonally-adjusted revisions (ALFRED PAYNSA vintages, one call per vintage) to test the hypothesis.

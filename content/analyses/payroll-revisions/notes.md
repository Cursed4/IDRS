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

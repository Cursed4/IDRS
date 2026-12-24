# Notes: Does the first print of US core inflation run low? (`inflation-first-prints`)

Started run 66 (21 December 2026). Queue item from run 10 ("how far can the first print of a price index be trusted?").

## Question
Are first prints of US core PCE inflation revised systematically, and did the September 2026 annual update break the pattern?

## Data
ALFRED, every vintage of PCEPILFE and PCEPI (318 vintages, 1 August 2000 to 25 November 2026), twelve vintages a call (`analysis/inflation-first-prints/fetch.py`, about 18 minutes for both series). BEA's 2026 annual update article (Survey of Current Business, 30 September 2026) for the method changes and BEA's own attribution; the FOMC statement of longer-run goals (reaffirmed 27 January 2026) for the 2% goal on PCE.

## Findings at v1
- Annual updates (vintage dated 1 July – 15 October with the largest mean absolute change over the previous vintage's last 24 months): 2001, 2002, 2004–2026; none in 2003.
- 24 of 24 updates 2001–2025 raised the 24-month window (median +0.07); 2026 −0.10 (−0.23 for Jan–Jul 2026).
- A year on, 85% of 300 first prints (July 2000 – August 2025) revised up, +0.13 on average, of which +0.12 at annual updates.
- Direction of inflation does not explain the lean (slope about zero).

## Open issues
- Components: which PCE components carry the lean (BEA underlying detail tables by vintage are not on ALFRED; check ALFRED for PCE services and goods price indexes, e.g. DSERRG3M086SBEA, DGDSRG3M086SBEA, and market-based core).
- CPI comparison: CPI is not revised (NSA); a rival is that PCE's lean comes from non-CPI source data.

## Review history (run 66)
Rounds 1–4: 7.34, 8.00 (blocked: vintage count, a share from displayed figures), 8.16 (blocked: 27% beside a displayed 0.07; SOURCES.md shutdown description), 8.24 (held back: 2004 called below the median when it is the median; "as far back as both vintages go"; a SOURCES date range). Details in `_review/inflation-first-prints/scores.md`.

## Open issues for the first improvement (from the panels)
- **Where the lean sits in time** (round-4 economist): split each revision's change to monthly price changes by age at the revision. The lean sits in months 12–23 old (21 of 25 raised, about +0.12 cumulative); the newest 6 months show none (12 of 25); 2026's cut sits almost wholly in the newest 6 months (z about −3) while the 12–23-month group was −0.02. A secondary pre-set test on that group for 2027 would separate "one bad year" from a lost lean better.
- **Q4/Q4 core PCE** (finance, rounds 3–4): the Fed's projection basis; what each revision did to the last full Q4/Q4 rate, and what 2026 did to Q4/Q4 2024 and 2025. Also 3- and 6-month annualised rates.
- **A second test on first prints made under the new methods**: year-on revision of months first printed August 2026 – July 2027 against the historical +0.13.
- **Components by vintage** (every panel): BEA's PCE price tables by vintage (2.4.4U) to see whether the lean sits in non-CPI inputs (PPI health care, portfolio management, imputed financial services) and whether the three re-deflated lines carry the 2026 cut. ALFRED holds goods (DGDSRG3M086SBEA) and services (DSERRG3M086SBEA) vintages from March 2013 (fetched to `analysis/inflation-first-prints/_cache/`, not used yet).
- **July 2026's own monthly change** was cut by 0.119 points, beyond any routine revision of a newest month in 290 non-annual vintages (finance, round 4): separate the routine first revision from the annual update inside the revision vintage.
- monthly_first_prints.csv at three decimals shows three months as 0.000 that are tiny positives (251 v 254): publish four decimals.
- FOMC statement history: a reviewer recalled an August 2025 amendment; the PDF read on 21 December says "Adopted effective January 24, 2012; as reaffirmed effective January 27, 2026". Check the Fed's page before citing anything further.

## Site-wide check, run 69 (24 December 2026)
- BEA's Personal Income and Outlays for November 2026 (23 December 2026) revised July–October 2026. On ALFRED's 23 December vintage the 12-month core rates move: July 2.995 → 2.999, August 3.047 → 3.056, September 3.142 → 3.180, October 3.261 → 3.320 (January–June unchanged), read by a fact-checker, not yet through `analysis/inflation-first-prints/analyse.py`. The page states the 25 November 2026 vintage it reads, so nothing on it is false; the first improvement should fetch the newer vintage and re-run.

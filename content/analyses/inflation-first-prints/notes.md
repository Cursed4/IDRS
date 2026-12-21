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

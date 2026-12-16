# Sources: When the dollar strengthens, why do emerging-market currencies fall together?

All raw series were read from FRED (Federal Reserve Bank of St. Louis) "Table Data" pages on 16 December 2026.

## How the raw files were made

Direct download from fred.stlouisfed.org was not possible from the build environment on 16 December 2026. Each table page was therefore read by an AI page-reading tool, which served a stored copy of the page (its date is in the last column below), and the rows from January 2006 onwards were transcribed to CSV. Every series was transcribed twice by separate, independent passes and the two files were compared by script: all 14 pairs were identical in every row. Values are kept exactly as shown on the page. The files hold January 2006 to the latest month on the copy read; the analysis uses January 2006 to October 2026 (the source describes the newest month as preliminary, and two of the copies end in October 2026).

The November 2026 rows in the raw files are the source's preliminary values for an unfinished month. They are kept as read but are not used in any figure.

Anyone can check a file against its page: open the link and compare.

## Raw files

| File | FRED series code | What it is | Original source | Page read | Date of the copy read |
|---|---|---|---|---|---|
| raw_EXBZUS.csv | EXBZUS | Brazilian Reals to One U.S. Dollar, monthly average | Board of Governors of the Federal Reserve System, G.5 | https://fred.stlouisfed.org/data/EXBZUS | 2026-12-11 |
| raw_EXSFUS.csv | EXSFUS | South African Rand to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/data/EXSFUS | 2026-12-14 |
| raw_EXKOUS.csv | EXKOUS | South Korean Won to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/data/EXKOUS | 2026-12-16 |
| raw_EXINUS.csv | EXINUS | Indian Rupees to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/data/EXINUS | 2026-12-15 |
| raw_EXMAUS.csv | EXMAUS | Malaysian Ringgit to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/data/EXMAUS | 2026-12-15 |
| raw_EXTHUS.csv | EXTHUS | Thai Baht to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/data/EXTHUS | 2026-12-16 |
| raw_EXTAUS.csv | EXTAUS | Taiwan Dollars to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/data/EXTAUS | 2026-12-16 |
| raw_EXUSEU.csv | EXUSEU | U.S. Dollars to One Euro, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/data/exuseu | 2026-12-16 |
| raw_EXJPUS.csv | EXJPUS | Japanese Yen to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/data/exjpus | 2026-12-16 |
| raw_EXUSUK.csv | EXUSUK | U.S. Dollars to One U.K. Pound Sterling, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/data/EXUSUK | 2026-12-15 |
| raw_TWEXEMEGSMTH.csv | TWEXEMEGSMTH | Nominal Emerging Market Economies U.S. Dollar Index, Jan 2006 = 100, monthly | Board of Governors, G.5 | https://fred.stlouisfed.org/data/TWEXEMEGSMTH | 2026-11-14 |
| raw_GS2.csv | GS2 | Market yield on U.S. Treasury securities at 2-year constant maturity, per cent, monthly average | Board of Governors, H.15 | https://fred.stlouisfed.org/data/GS2 | 2026-12-16 |
| raw_KCFSI.csv | KCFSI | Kansas City Financial Stress Index, monthly | Federal Reserve Bank of Kansas City | https://fred.stlouisfed.org/data/KCFSI | 2026-11-07 |
| raw_PALLFNFINDEXM.csv | PALLFNFINDEXM | Global Price Index of All Commodities, 2016 = 100, monthly | International Monetary Fund | https://fred.stlouisfed.org/data/PALLFNFINDEXM | 2026-12-13 |

## Derived files (written by `analysis/dollar-and-em-currencies/analyse.py` from the raw files)

| File | What it is |
|---|---|
| monthly_changes.csv | Monthly log changes times 100, February 2006 to October 2026: the dollar against the euro, yen and pound (equal weights); the dollar against the seven emerging-market currencies (equal weights); each of the seven; the Federal Reserve emerging-market dollar index; and the monthly changes in the two-year yield (percentage points), the Kansas City stress index (index points) and the IMF commodity index (log per cent). Positive = the dollar rises. |
| chart_index.csv | The two dollar baskets cumulated to an index, January 2006 = 100. |
| chart_comovement.csv | Across the 21 pairs of the seven currencies: average covariance left after regressing each currency on the named explanation(s), as a percentage of the raw average covariance, and the average correlation. |
| chart_buckets.csv | Months grouped by the dollar's move against the majors: number of months, average change of the dollar against the emerging-market basket, share of individual currency moves that were falls against the dollar, average dollar move. |
| chart_models.csv | R squared of the emerging-market basket regressed on each explanation and on combinations. |
| chart_betas.csv | For each currency, the slope and R squared from a regression on the dollar's move against the majors. |
| chart_periods.csv | Slope, R squared and pairwise correlations in three sub-periods. |

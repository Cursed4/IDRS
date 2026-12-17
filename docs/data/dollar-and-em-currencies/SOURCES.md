# Sources: When the dollar strengthens, why do emerging-market currencies fall together?

All raw series were downloaded on 17 December 2026: 25 from FRED (Federal Reserve Bank of St. Louis), which republishes them from the original sources named below, and one table from the Federal Reserve Board's own site.

## How the raw files were made

`analysis/dollar-and-em-currencies/fetch.py` downloads each FRED series as CSV from `https://fred.stlouisfed.org/graph/fredgraph.csv?id=<CODE>&cosd=2006-01-01` and writes every date and value as downloaded to `raw_<CODE>.csv`, from January 2006 to the latest month. Two things differ from FRED's file: the header row is renamed to `date,value`, and a month for which FRED gives no value is left out (none of the 25 series has such a month in this period). The two daily series (VIXCLS, VXEEMCLS) are downloaded as monthly averages of the daily closes, which FRED computes when `&fq=Monthly&fas=avg` is added to the address. The trade-weights table was saved from the Federal Reserve Board's page and converted to CSV by the same script.

The analysis uses January 2006 to October 2026. The IMF commodity index ends in October 2026 on this download, so every calculation stops there. The November 2026 rows in the other files are kept as downloaded and are not used in any figure.

## Check of the first version's transcriptions

The first version of this piece (16 December 2026) could not download from FRED. Its 14 raw files were transcribed from FRED table pages by AI page-reading tools, twice each, and kept where the two readings agreed. On 17 December 2026 those files were compared with direct downloads:

- 13 of the 14 are identical to the direct download in every value (EXBZUS, EXSFUS, EXKOUS, EXINUS, EXMAUS, EXTHUS, EXTAUS, EXUSEU, EXJPUS, EXUSUK, TWEXEMEGSMTH, GS2, PALLFNFINDEXM).
- The fourteenth, KCFSI, is re-estimated by its publisher every month, so today's download differs slightly from the page read in November. The transcription is identical in all 250 values to the 7 November 2026 vintage of the series held in ALFRED, FRED's archive (`https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=KCFSI&vintage_date=2026-11-07`). The file here now holds the current vintage; the change altered no published figure at the precision shown.

## Raw files

| File | FRED series code | What it is | Original source | Address |
|---|---|---|---|---|
| raw_EXBZUS.csv | EXBZUS | Brazilian Reals to One U.S. Dollar, monthly average | Board of Governors of the Federal Reserve System, G.5 | https://fred.stlouisfed.org/series/EXBZUS |
| raw_EXSFUS.csv | EXSFUS | South African Rand to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXSFUS |
| raw_EXKOUS.csv | EXKOUS | South Korean Won to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXKOUS |
| raw_EXINUS.csv | EXINUS | Indian Rupees to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXINUS |
| raw_EXMAUS.csv | EXMAUS | Malaysian Ringgit to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXMAUS |
| raw_EXTHUS.csv | EXTHUS | Thai Baht to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXTHUS |
| raw_EXTAUS.csv | EXTAUS | Taiwan Dollars to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXTAUS |
| raw_EXMXUS.csv | EXMXUS | Mexican Pesos to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXMXUS |
| raw_EXUSEU.csv | EXUSEU | U.S. Dollars to One Euro, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXUSEU |
| raw_EXJPUS.csv | EXJPUS | Japanese Yen to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXJPUS |
| raw_EXUSUK.csv | EXUSUK | U.S. Dollars to One U.K. Pound Sterling, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXUSUK |
| raw_EXSZUS.csv | EXSZUS | Swiss Francs to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXSZUS |
| raw_EXSDUS.csv | EXSDUS | Swedish Kronor to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXSDUS |
| raw_EXCAUS.csv | EXCAUS | Canadian Dollars to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXCAUS |
| raw_EXUSAL.csv | EXUSAL | U.S. Dollars to One Australian Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXUSAL |
| raw_EXUSNZ.csv | EXUSNZ | U.S. Dollars to One New Zealand Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXUSNZ |
| raw_EXNOUS.csv | EXNOUS | Norwegian Kroner to One U.S. Dollar, monthly average | Board of Governors, G.5 | https://fred.stlouisfed.org/series/EXNOUS |
| raw_TWEXAFEGSMTH.csv | TWEXAFEGSMTH | Nominal Advanced Foreign Economies U.S. Dollar Index, Jan 2006 = 100, monthly | Board of Governors, G.5 | https://fred.stlouisfed.org/series/TWEXAFEGSMTH |
| raw_TWEXEMEGSMTH.csv | TWEXEMEGSMTH | Nominal Emerging Market Economies U.S. Dollar Index, Jan 2006 = 100, monthly | Board of Governors, G.5 | https://fred.stlouisfed.org/series/TWEXEMEGSMTH |
| raw_GS2.csv | GS2 | Market yield on U.S. Treasury securities at 2-year constant maturity, per cent, monthly average | Board of Governors, H.15 | https://fred.stlouisfed.org/series/GS2 |
| raw_GS10.csv | GS10 | Market yield on U.S. Treasury securities at 10-year constant maturity, per cent, monthly average | Board of Governors, H.15 | https://fred.stlouisfed.org/series/GS10 |
| raw_KCFSI.csv | KCFSI | Kansas City Financial Stress Index, monthly | Federal Reserve Bank of Kansas City | https://fred.stlouisfed.org/series/KCFSI |
| raw_PALLFNFINDEXM.csv | PALLFNFINDEXM | Global Price Index of All Commodities, 2016 = 100, monthly | International Monetary Fund | https://fred.stlouisfed.org/series/PALLFNFINDEXM |
| raw_VIXCLS.csv | VIXCLS | CBOE Volatility Index: VIX, monthly average of daily closes | Chicago Board Options Exchange | https://fred.stlouisfed.org/series/VIXCLS |
| raw_VXEEMCLS.csv | VXEEMCLS | CBOE Emerging Markets ETF Volatility Index, monthly average of daily closes, from April 2011 | Chicago Board Options Exchange | https://fred.stlouisfed.org/series/VXEEMCLS |
| raw_H10_weights.csv | (not a FRED series) | Total trade weights of the broad dollar index by economy, 2006 to 2026, with the seven advanced foreign economies marked | Board of Governors of the Federal Reserve System | https://www.federalreserve.gov/releases/h10/weights/default.htm |

## Derived files (written by `analysis/dollar-and-em-currencies/analyse.py` from the raw files)

Positive changes mean the dollar rises, unless a column says otherwise. "The majors" are the euro, yen and pound, equally weighted. "Shared movement" is the average covariance across the 21 pairs of the seven emerging-market currencies.

| File | What it is |
|---|---|
| monthly_changes.csv | Monthly log changes times 100, February 2006 to October 2026: the dollar against the majors; against the seven emerging-market currencies (equal weights); the Australian dollar against the majors (the majors' rise against it); the dollar against the Australian dollar; the two Federal Reserve dollar indices; changes in the two-year and ten-year yields (percentage points), the Kansas City stress index and the VIX (index points) and the IMF commodity index (log per cent); then each currency. |
| chart_index.csv | The two dollar baskets cumulated to an index, January 2006 = 100. |
| chart_comovement.csv | Shared movement left after regressing each currency on the named explanation(s), as a percentage of the raw figure, and the average pairwise correlation left. |
| chart_buckets.csv | Months grouped by the dollar's move against the majors: number of months, average change of the dollar against the emerging-market basket, share of individual currency moves that were falls against the dollar, average dollar move. |
| chart_models.csv | R squared of the emerging-market basket regressed on each explanation and on combinations. |
| chart_yardsticks.csv | For six ways of measuring the dollar against advanced-economy currencies: R squared of the basket, and the share of shared movement removed. |
| single_currency_yardsticks.csv | The same two figures with each advanced-economy currency used alone, and the standard deviation of that currency's monthly change against the dollar. |
| chart_betas.csv | For each emerging-market currency: slope and R squared on the dollar's move against the majors; R squared with the Australian dollar's rate against the majors added, and its coefficient. |
| chart_periods.csv | In three periods: slope, R squared, pairwise correlations before and after removing the dollar's move, share of shared movement removed by the dollar and by the dollar with the Australian dollar, and the basket's correlation with the Australian dollar's rate against the majors. |
| chart_rolling.csv | In 60-month windows, by last month of the window: share of shared movement removed by the dollar's move alone and by it together with the Australian dollar's rate against the majors; and the basket's correlation with each. |
| chart_groups.csv | For the average of the real and rand and the average of the five Asian currencies, February 2006 to December 2019 and January 2020 to October 2026: variance explained by the dollar's move alone and with the Australian dollar's rate added, and the correlation with each. |

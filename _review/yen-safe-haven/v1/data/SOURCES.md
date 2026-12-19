# Sources: Is the yen still a safe haven?

All raw files were downloaded on 19 December 2026 by `analysis/yen-safe-haven/fetch.py`, which saves each value exactly as served (dates rewritten as YYYY-MM-DD; days with no value left out). `analysis/yen-safe-haven/analyse.py` computes every chart, table and figure on the page from these files.

## Raw files

| File | Series | What it is | Original source | Address | Vintage / coverage |
|---|---|---|---|---|---|
| raw_DEXJPUS.csv | DEXJPUS | Japanese yen to one US dollar, noon buying rate in New York, daily | Board of Governors of the Federal Reserve System, H.10 | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DEXJPUS | ALFRED vintage 15 Dec 2026; 4 Jan 1971 to 11 Dec 2026 |
| raw_DEXSZUS.csv | DEXSZUS | Swiss francs to one US dollar, noon buying rate, daily | Board of Governors, H.10 | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DEXSZUS | vintage 17 Dec 2026; 4 Jan 1971 to 11 Dec 2026 |
| raw_DEXUSEU.csv | DEXUSEU | US dollars to one euro, noon buying rate, daily | Board of Governors, H.10 | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DEXUSEU | vintage 15 Dec 2026; 4 Jan 1999 to 11 Dec 2026 |
| raw_NASDAQCOM.csv | NASDAQCOM | Nasdaq Composite index, daily close | Nasdaq, Inc., via FRED/ALFRED | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=NASDAQCOM | vintage 18 Dec 2026; 5 Feb 1971 to 18 Dec 2026 |
| raw_DGS2.csv | DGS2 | US Treasury 2-year constant-maturity yield, per cent, daily | Board of Governors, H.15 | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DGS2 | vintage 18 Dec 2026; 1 Jun 1976 to 17 Dec 2026 |
| raw_VIX.csv | VIX | Cboe Volatility Index, daily close | Cboe Global Markets | https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv | 2 Jan 1990 to 18 Dec 2026 |
| raw_JGB.csv | 1Y–10Y | Japanese government bond yields by maturity, per cent, daily (the 2-year column is used) | Ministry of Finance, Japan | https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv and .../interest_rate/jgbcme.csv (current month) | 24 Sep 1974 to 17 Dec 2026 |
| raw_MOF_weekly_securities.csv | Portfolio investment assets | Japanese residents' net acquisition of foreign equity and investment fund shares, long-term debt, their subtotal, short-term debt and total, 100 million yen, weeks Sunday to Saturday | Ministry of Finance, Japan, International Transactions in Securities (weekly, based on reports from designated major investors) | https://www.mof.go.jp/policy/international_policy/reference/itn_transactions_in_securities/week.csv | week of 2 Jan 2005 to week of 6 Dec 2026 (file updated 17 Dec 2026) |
| raw_MOF_IIP.csv | Totals | Japan's total external assets, liabilities and net international investment position, billion yen, end-2024 and end-2025 | Ministry of Finance, Japan, International Investment Position of Japan (End of 2025) | https://www.mof.go.jp/english/policy/international_policy/reference/iip/e2025.htm | page read 19 Dec 2026 |

The Swiss National Bank's minimum exchange rate of CHF 1.20 per euro (6 September 2011 to 15 January 2015) sets the franc comparison's base period; dates from the SNB, https://www.snb.ch/en/publications/communication/speeches/2015/ref_20150424_tjn.

## Derived files

| File | What it holds |
|---|---|
| weekly_changes.csv | Every week used: per-cent changes of the yen, franc and euro against the dollar, the yen against the euro, the Nasdaq; VIX change in points; US and Japanese 2-year yields; change in their gap in basis points; Japanese net purchases of foreign equity and long-term debt (billion yen) |
| chart_rolling.csv | Yen and franc: average gain against the dollar in a week when the Nasdaq falls 10%, rolling 156-week windows, dated by the last week |
| chart_measures.csv | The same response for the yen, franc and euro against the dollar and the yen against the euro, February 2015 to December 2019 and January 2020 to December 2026 |
| chart_rates.csv | Change in the US–Japan 2-year gap (basis points) in a week when the Nasdaq falls 10%, and the part of the yen's response that comes through it, by period |
| chart_flows.csv | Japanese net purchases of foreign securities: the average week, and the change in a week when the Nasdaq falls 10%, billion yen |
| table_periods.csv | All responses by period (1990–99, 2000–07, 2008–19, 2020–26 and sub-periods), with robust standard errors, the VIX version and the rate-gap split |
| table_episodes.csv | The ten largest weekly Nasdaq falls since 2008 with the currency and rate-gap moves |

## Method in brief

Weeks end on Friday; each series' value for a week is its last observation in it. Changes are simple per-cent changes; the yen's change is that of its dollar value (a positive number is a yen gain). The response to a 10% fall is minus ten times the ordinary least squares slope of the currency's weekly change on the Nasdaq's, with heteroskedasticity-robust (HC1) standard errors. The rate-gap split adds the weekly change in the US less the Japanese 2-year yield to that regression; the response then divides exactly into a direct part and the yen's slope on the gap times the gap's slope on the Nasdaq. Japanese weekly flows (Sunday to Saturday) are matched to the Friday in their week.

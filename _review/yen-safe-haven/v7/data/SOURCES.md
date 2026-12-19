# Sources: Is the yen still a safe haven?

All raw files were downloaded on 19 December 2026 by `analysis/yen-safe-haven/fetch.py`, which saves each value exactly as served (dates rewritten as YYYY-MM-DD). In the single-series files days with no value are left out; the JGB file keeps the Ministry's "-" where a maturity has no yield, and the analysis skips those. `analysis/yen-safe-haven/analyse.py` computes every chart, table and figure on the page from these files.

## Raw files

| File | Series | What it is | Original source | Address | Vintage / coverage |
|---|---|---|---|---|---|
| raw_DEXJPUS.csv | DEXJPUS | Japanese yen to one US dollar, noon buying rate in New York, daily | Board of Governors of the Federal Reserve System, H.10 | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DEXJPUS | ALFRED vintage 15 Dec 2026; 4 Jan 1971 to 11 Dec 2026 |
| raw_DEXSZUS.csv | DEXSZUS | Swiss francs to one US dollar, noon buying rate, daily | Board of Governors, H.10 | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DEXSZUS | vintage 17 Dec 2026; 4 Jan 1971 to 11 Dec 2026 |
| raw_DEXUSEU.csv | DEXUSEU | US dollars to one euro, noon buying rate, daily | Board of Governors, H.10 | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DEXUSEU | vintage 15 Dec 2026; 4 Jan 1999 to 11 Dec 2026 |
| raw_NASDAQCOM.csv | NASDAQCOM | Nasdaq Composite index, daily close | Nasdaq, Inc., via FRED/ALFRED | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=NASDAQCOM | vintage 18 Dec 2026; 5 Feb 1971 to 18 Dec 2026 |
| raw_DTWEXBGS.csv | DTWEXBGS | Nominal broad US dollar index (trade-weighted), daily | Board of Governors, H.10 | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DTWEXBGS | ALFRED vintage 16 Dec 2026; 2006-01-02 to 2026-12-11 |
| raw_DTWEXAFEGS.csv | DTWEXAFEGS | Nominal advanced foreign economies US dollar index, daily | Board of Governors, H.10 | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DTWEXAFEGS | ALFRED vintage 18 Dec 2026; 2006-01-02 to 2026-12-11 |
| raw_DGS2.csv | DGS2 | US Treasury 2-year constant-maturity yield, per cent, daily | Board of Governors, H.15 | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=DGS2 | vintage 18 Dec 2026; 1 Jun 1976 to 17 Dec 2026 |
| raw_VIX.csv | VIX | Cboe Volatility Index, daily close | Cboe Global Markets | https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv | 2 Jan 1990 to 18 Dec 2026 |
| raw_JGB.csv | 1Y–10Y | Japanese government bond yields by maturity, per cent, daily (the 2-year column is used) | Ministry of Finance, Japan | https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv and .../interest_rate/jgbcme.csv (current month) | 24 Sep 1974 to 17 Dec 2026 |
| raw_MOF_weekly_securities.csv | Portfolio investment assets | Japanese residents' net acquisition of foreign equity and investment fund shares, long-term debt, their subtotal, short-term debt and total, 100 million yen, weeks Sunday to Saturday | Ministry of Finance, Japan, International Transactions in Securities (weekly, based on reports from designated major investors) | https://www.mof.go.jp/policy/international_policy/reference/itn_transactions_in_securities/week.csv | week of 2 Jan 2005 to week of 6 Dec 2026 (file updated 17 Dec 2026) |
| raw_MOF_IIP.csv | Totals | Japan's total external assets, liabilities and net international investment position, billion yen, end-2024 and end-2025 | Ministry of Finance, Japan, International Investment Position of Japan (End of 2025) | https://www.mof.go.jp/english/policy/international_policy/reference/iip/e2025.htm | page read 19 Dec 2026 |

The Swiss National Bank's minimum exchange rate of CHF 1.20 per euro (6 September 2011 to 15 January 2015) sets the franc comparison's base period; dates from the SNB, https://www.snb.ch/en/publications/communication/speeches/2015/ref_20150424_tjn.

## Derived files

| File | What it holds |
|---|---|
| weekly_changes.csv | Every week used: per-cent changes of the yen, franc and euro against the dollar, the yen against the euro, the broad and advanced-economy baskets against the dollar, the yen against the broad basket, the Nasdaq; VIX change in points; US and Japanese 2-year yields; change in their gap in basis points; Japanese net purchases of foreign equity and long-term debt (billion yen) |
| chart_rolling.csv | The yen's sell-off gain against the dollar, the broad basket and the euro, rolling 156-week windows, dated by the last week (not charted) |
| chart_two_year.csv | The yen's own sell-off gain against the broad basket, net of the week's US 2-year yield move, in two-year blocks 2008–09 to 2024–26 (the last block to the latest week) |
| table_two_year.csv | The same with standard errors, the average US–Japan 2-year gap and the number of weeks |
| table_robustness.csv | The own gain by period with the US yield control, with the US–Japan gap control instead, without the crisis weeks (September 2008 to March 2009, February to April 2020), on the advanced-economy basket, and (for 2008–12 and 2020–22 only) without September to December 2008 and without February to April 2020 |
| chart_parts.csv | The yen's sell-off gain against the broad basket split into the part net of the week's US 2-year yield move and the part through it, 2008–12, 2013–19, 2020–22, 2023–26 |
| table_parts.csv | The same split for the yen against the broad basket, the advanced-economy basket and the dollar, eight periods, with standard errors, the yen's change per 100 basis points of US yield and the yield's change in a sell-off week |
| chart_rolling_own.csv | Rolling three-year windows from 2009: the yen's sell-off gain against the broad basket, all and net of US yields (not charted) |
| chart_yields.csv | Change in the US 2-year yield (basis points) in a week with a 5% Nasdaq fall, four periods |
| chart_kinds.csv | The yen's sell-off gain against the broad basket in weeks when the US 2-year yield fell and when it rose, by period (an earlier draft's split; not charted) |
| chart_mix.csv | Share of weeks with a Nasdaq fall in which the US 2-year yield rose, by period (not charted) |
| table_kinds.csv | Both kinds of sell-off for the yen against the dollar, the yen against the broad basket and the dollar against the broad basket, with standard errors and the share of rising-yield weeks, seven periods |
| chart_split.csv | Sell-off gains against the broad basket of the yen and of the US dollar itself, by period (not charted on the page) |
| chart_rates.csv | Change in the US–Japan 2-year gap (basis points) in a sell-off week, and the part of the yen's gain against the dollar that comes through it in a regression accounting, by period (not charted on the page) |
| chart_flows.csv | Japanese net purchases of foreign securities in a flat week and in a week with a 5% Nasdaq fall, billion yen |
| table_periods.csv | Every pooled sell-off gain for 13 periods (1990–99 to 2025–26, including 2020–21 without February to April 2020), with robust standard errors, the one-slope version, the VIX version and the rate-gap split; a currency column is left blank where the series covers fewer than 150 weeks of the period (or, in a period shorter than 150 weeks, fewer than all of them) |
| table_episodes.csv | The ten largest weekly Nasdaq falls since 2008 and the week to 2 August 2024, with currency and yield moves |

## Method in brief

Weeks end on Friday; each series' value for a week is its last observation in it. Changes are simple per-cent changes; the yen's change is that of its dollar value (a positive number is a yen gain). The sell-off gain is minus five times the slope on the Nasdaq's falls in an ordinary least squares regression of the currency's weekly change on the Nasdaq's falls and rises as separate regressors (a week's fall is min(change, 0), its rise max(change, 0)), with heteroskedasticity-robust (HC1) standard errors; it is the change in a week with a 5% fall relative to a flat week. The yen's change against the broad basket is (1 + yen against the dollar) / (1 + basket against the dollar) − 1. The rate-gap split adds the weekly change in the US less the Japanese 2-year yield to that regression; the gain then divides exactly into a direct part and the yen's slope on the gap times the gap's slope on the Nasdaq's falls. The own part of the yen's gain adds the week's change in the US 2-year yield to the regression: the slope on falls is then the own part, and the yen's slope on the yield change times the yield change's slope on falls is the part through yields; the two add up exactly to the total. For the two kinds of sell-off (chart_kinds), the slope on the Nasdaq's falls is estimated separately for weeks in which the US 2-year yield rose and weeks in which it fell or was unchanged (two regressors, plus the slope on rises). Japanese weekly flows (Sunday to Saturday) are matched to the Friday in their week.

The disproof test's error rates come from a block bootstrap in analyse.py: 2,000 samples of 156 weeks, drawn in 8-week blocks with a fixed seed, from 2020–26 and from 2023–26 (the own gain stays at its recent level; two false-alarm rates) and from 2013–19 (it returns to its 2013–19 level; the power); each sample's own gain is compared with the line halfway between the 2020–26 and 2013–19 estimates. The script also reports how many actual 156-week windows since 2020 were at or above the line. The break search refits the own-gain regression (weeks from 2010) with a step in the slope on falls at each month from January 2014 to December 2022 and reports the month with the smallest residual sum of squares.

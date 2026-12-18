# Sources: Do countries with variable-rate mortgages feel rate rises faster?

All files were downloaded on **18 December 2026** by `analysis/variable-rate-mortgages/fetch.py` from the publishers' own data services. Raw files are kept as served, reshaped to long format (`series, country, period, value`). Derived files are written by `analysis/variable-rate-mortgages/analyse.py`. Country codes are ISO two-letter codes; U2 and EA20 are the euro area.

## Raw files

| File | Source | Series | Address |
|---|---|---|---|
| raw_ecb_mir_rates.csv | European Central Bank, MFI interest rate statistics (MIR) | `rate_outstanding`: M.*cc*.B.A22.A.R.A.2250.EUR.O, rate on outstanding loans to households for house purchase, % a year; `rate_new`: M.*cc*.B.A2C.A.R.A.2250.EUR.N, rate on new loans for house purchase, % a year. Monthly from January 2003 (later where a country's series starts later); Greece's outstanding rate ends April 2021. | https://data-api.ecb.europa.eu/service/data/MIR/M.AT+BE+…+U2.B.A22.A.R.A.2250.EUR.O?format=csvdata&startPeriod=2003-01 (and A2C…N) |
| raw_ecb_variable_share.csv | ECB, risk assessment indicators (RAI) | M.*cc*.SVLHPHH.EUR.MIR.Z: share of variable-rate loans (floating or with an initial fixation of up to one year) in new loans to households for house purchase, %. Monthly. Series with gaps (months on file of those from the first observation to December 2021): Cyprus 131 of 168; Estonia 110 of 132; Luxembourg 206 of 228; Latvia 73 of 96; Malta 99 of 166; Greece 181 of 228. | https://data-api.ecb.europa.eu/service/data/RAI/M.AT+…+U2.SVLHPHH.EUR.MIR.Z?format=csvdata&startPeriod=2003-01 |
| raw_ecb_housing_loans.csv | ECB, balance sheet items (BSI) | `stock_eur_m`: M.*cc*.N.A.A22.A.1.U2.2250.Z01.E, loans for house purchase to euro-area households by MFIs, EUR millions; `growth_yoy_pct`: M.*cc*.N.A.A22.A.I.U2.2250.Z01.A, annual growth rate (adjusted for reclassifications and other changes that are not transactions), %. Monthly. | https://data-api.ecb.europa.eu/service/data/BSI/… |
| raw_ecb_dfr.csv | ECB, key interest rates (FM) | D.U2.EUR.4F.KR.DFR.LEV, deposit facility rate, %; only the dates on which it changed are kept. | https://data-api.ecb.europa.eu/service/data/FM/D.U2.EUR.4F.KR.DFR.LEV?format=csvdata&startPeriod=1999-01-01 |
| raw_bis_dsr.csv | Bank for International Settlements, debt service ratios (WS_DSR) | Q.*cc*.H: households and non-profit institutions serving households, interest and principal as % of disposable income. Quarterly; Belgium, Germany, Spain, Finland, France, Italy, Netherlands, Portugal. | https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.FI.H?format=csv&startPeriod=1999 (one call per country) |
| raw_eurostat_hpi.csv | Eurostat, house price index (prc_hpi_q) | purchase=TOTAL (all dwellings), unit=I15_Q (2015 = 100). Quarterly from 2005 Q1 (later for some countries; every country in the two groups from 2008 Q1). | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hpi_q?purchase=TOTAL&unit=I15_Q&geo=… |
| raw_eurostat_hicp.csv | Eurostat, harmonised index of consumer prices (prc_hicp_minr, ECOICOP version 2) | coicop18=TOTAL, unit=I25 (2025 = 100). Monthly from January 2005. (The older table prc_hicp_midx, 2015 = 100, stops in December 2025.) | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_minr?coicop18=TOTAL&unit=I25&geo=… |
| raw_eurostat_consumption.csv | Eurostat, quarterly national accounts (namq_10_fcs) | na_item=P31_S14 (household final consumption expenditure), unit=CLV10_MEUR (chain-linked volumes, 2010 EUR millions), s_adj=SCA. Quarterly from 2015 Q1. | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/namq_10_fcs?na_item=P31_S14&unit=CLV10_MEUR&s_adj=SCA&geo=… |

## Derived files (analyse.py)

| File | What it holds |
|---|---|
| chart_lead_rates.csv | Simple average of the rate on outstanding mortgages in the variable-rate group (FI, LV, LT, PT, CY, EE) and the fixed-rate group (NL, BE, DE, SK, FR), each rounded to two decimals, and the deposit facility rate in force at the end of each month, January 2021 to October 2026. |
| chart_rates_by_country.csv | Change in the rates on outstanding and new mortgages, December 2021 to December 2023, percentage points, by country, ordered by the 2003–21 variable share. |
| chart_house_prices_by_country.csv | Change in real house prices (house price index over the quarterly average of the HICP), 2022 Q2 to 2024 Q4, %, by country. |
| table_countries.csv | Every figure used for each of the 18 countries: variable share (2003–21 and 2015–21, with the first month and number of months), rates, house prices (real, nominal, lowest point, to 2026 Q2), household spending, spending growth 2015–19 (yearly rate over 19 quarters), real house price rise 2015 Q1–2022 Q2, mortgage lending growth. |
| table_house_prices_groups.csv | Simple average of each group's real house price index, 2022 Q2 = 100, quarterly 2021 Q1 to 2026 Q2. |
| chart_debt_service.csv | BIS debt service ratios of Finland, Portugal and Germany, 2019 Q1 to 2026 Q2. |
| table_test_windows.csv | For every four-quarter span from 2008 Q1: the average of the variable-rate countries' percentage changes in real house prices less the average of the fixed-rate countries', percentage points; and the same with whichever one country is left out makes the gap least adverse to the variable-rate group. |
| table_panel.csv | For each country and quarter, 2016 Q1 to 2025 Q2: real house price growth over the next four quarters (%), and the change over the previous four quarters in the quarterly average rate on new and on existing mortgages (percentage points). The page's panel regresses the first on the others with country and quarter dummies, standard errors clustered by country. |

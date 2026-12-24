# Sources: Why did food prices stay high after energy prices fell?

All raw series were downloaded on 18 December 2026 by `analysis/food-prices-after-energy/fetch.py` (run it from the repository root to download them again). The analysis uses January 2005 to November 2026, the last month present in every series.

## Raw files

| File | Series code | What it is | Original source | Downloaded from | Downloaded |
|---|---|---|---|---|---|
| raw_FAO_food_price_index.csv | FAO Food Price Index | Food Price Index and its five sub-indices (meat, dairy, cereals, vegetable oils, sugar), 2014-2016 = 100, monthly, nominal US dollars | Food and Agriculture Organization of the United Nations | https://www.fao.org/media/docs/worldfoodsituationlibraries/wfs-library/food_price_indices_data.csv?download=true (landing page: https://www.fao.org/worldfoodsituation/foodpricesindex/en/) | 2026-12-18 |
| raw_POILBREUSDM.csv | PCPS POILBRE | Brent crude, US dollars a barrel, monthly average | International Monetary Fund, Primary Commodity Prices | https://api.imf.org/external/sdmx/2.1/data/IMF.RES,PCPS/G001.POILBRE.USD.M | 2026-12-18 |
| raw_PNGASEUUSDM.csv | PCPS PNGASEU | Natural gas, EU, US dollars per million British thermal units, monthly average | International Monetary Fund, Primary Commodity Prices | https://api.imf.org/external/sdmx/2.1/data/IMF.RES,PCPS/G001.PNGASEU.USD.M | 2026-12-18 |
| raw_CUSR0000SAF11.csv | CUSR0000SAF11 | Consumer price index for all urban consumers, food at home, US city average, 1982-84 = 100, seasonally adjusted, monthly (vintage of 15 December 2026) | US Bureau of Labor Statistics | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=CUSR0000SAF11 | 2026-12-18 |
| raw_PCU311311.csv | PCU311311 | Producer price index by industry, food manufacturing, December 1984 = 100, not seasonally adjusted, monthly (vintage of 17 December 2026) | US Bureau of Labor Statistics | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=PCU311311 | 2026-12-18 |
| raw_AHETPI.csv | AHETPI | Average hourly earnings of production and non-supervisory employees, total private, dollars an hour, seasonally adjusted, monthly (latest vintage when downloaded on 18 December 2026; the downloaded file's column header then read AHETPI_20261218, later AHETPI_20261217, with identical values; fetch.py saves the column as `value`) | US Bureau of Labor Statistics | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=AHETPI | 2026-12-18 |
| raw_CES0500000003.csv | CES0500000003 | Average hourly earnings of all employees, total private, dollars an hour, seasonally adjusted, monthly from March 2006 (vintage of 4 December 2026) | US Bureau of Labor Statistics | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=CES0500000003 | 2026-12-18 |
| raw_WPU01.csv | WPU01 | Producer price index by commodity, farm products, 1982 = 100, not seasonally adjusted, monthly (vintage dated 18 December 2026 in the column header of the downloaded file, which fetch.py saves as `value`) | US Bureau of Labor Statistics | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=WPU01 | 2026-12-18 |
| raw_CPILFESL.csv | CPILFESL | Consumer price index for all urban consumers, all items less food and energy, US city average, 1982-84 = 100, seasonally adjusted, monthly (vintage dated 11 December 2026 in the column header of the downloaded file, which fetch.py saves as `value`) | US Bureau of Labor Statistics | https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=CPILFESL | 2026-12-18 |
| raw_CP0110EUCCM086NEST.csv | prc_hicp_minr, coicop18 CP011, geo EU, unit I25 | Harmonised index of consumer prices, food, European Union, 2025 = 100, monthly | Eurostat | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_minr?geo=EU&coicop18=CP011&unit=I25 | 2026-12-18 |
| raw_ENRGY0EUCCM086NEST.csv | prc_hicp_minr, coicop18 NRG, geo EU, unit I25 | Harmonised index of consumer prices, energy, European Union, 2025 = 100, monthly | Eurostat | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_minr?geo=EU&coicop18=NRG&unit=I25 | 2026-12-18 |

Notes on particular files:

- The two IMF files and the two Eurostat files keep the names they had when they were read from FRED (the FRED codes of the same series), so that earlier links still work. Up to October 2026 their values are identical to the FRED copies used before 18 December 2026 (checked by script; the Eurostat files drop trailing zeros, such as 74.6 for 74.60).
- `raw_CUSR0000SAF11.csv` and `raw_CPILFESL.csv`: October 2025 is missing at the source (no survey that month) and is kept as "."; the analysis script fills it with the geometric mean of September and November 2025.
- `raw_PCU311311.csv`: the 17 December 2026 vintage includes the publisher's revisions of July to October 2026 (273.484, 271.947, 272.234 and 272.373, against 273.491, 271.923, 271.923 and 272.294 in the 1 December vintage used until 18 December 2026).
- The EU series as published begin in January 2020.
- On 18 December 2026 fred.stlouisfed.org answered "Access Denied" to the build environment after a few requests and the BLS public API had reached its daily limit; FRED's archive (ALFRED), from the same publisher, served the latest vintage of each BLS series. Anyone can check a file against its source by opening the link.

## Derived files (written by `analysis/food-prices-after-energy/analyse.py` from the raw files)

| File | What it is |
|---|---|
| monthly_data.csv | The main series side by side (FAO index, Brent, EU gas, US food at home, food-manufacturing producer prices, production-worker hourly earnings, EU food and energy; US farm prices, core prices and all-employee earnings are in their raw files), January 2005 to November 2026, with the monthly log change (times 100) in US food-at-home prices and the change predicted by the lag model fitted to July 2006 to December 2019. October 2025 food at home is the filled value. |
| chart_levels.csv | Brent crude, the FAO Food Price Index, US food-at-home prices and average hourly earnings of production and non-supervisory employees, December 2019 = 100, two decimals. |
| chart_passthrough.csv | Cumulative response of US food-at-home prices, in log points, to a rise of 10 log points in the FAO index after 3, 6, 9, 12 and 18 months (regression fitted to July 2006 to December 2019). |
| subindex_contributions.csv | Columns contribution_logpts_fitted_2006_2019 and contribution_logpts_fitted_2006_2026: contribution of each of the FAO index's five parts to the rise in US food-at-home prices from December 2019 to November 2026, in log points, from a regression in which each part has its own three six-month lag blocks, fitted to July 2006 to December 2019 and to July 2006 to November 2026. |
| chart_shares.csv | Lowest and highest share of the rise in US food-at-home prices from December 2019 to November 2026 attributed to commodity prices, in per cent, among the 12 models fitted in each of three periods (2006 to 2019, 2006 to 2026, 2020 to 2026). |
| chart_shares_grid.csv | All 36 models: commodity measure (FAO index, US farm prices, both), lag length (18, 24, 36 or 48 months), fitting period, months fitted, share of the rise in per cent and its upper 95% limit. |
| chart_outofsample.csv | US food-at-home prices; the path predicted from the regression's constant and the FAO index; average hourly earnings; and the path predicted from US farm prices (same lag blocks) and the previous twelve months' growth in hourly earnings, fitted to July 2006 to December 2019. December 2019 = 100, two decimals. |
| chart_decomposition.csv | The rise in US food-at-home prices from December 2019 to November 2026, in log points, split into drift at the 2006 to 2019 average rate, the commodity contribution and the remainder (the rows of the page's table). |
| chart_ratio.csv | US food-at-home prices divided by average hourly earnings of production and non-supervisory employees, and divided by consumer prices for all items less food and energy (CPILFESL), December 2019 = 100, two decimals. |
| chart_trend_gaps.csv | The two ratios of chart_ratio.csv as gaps to their least-squares log-linear trends fitted to January 2005 to December 2019, in per cent of the trend, three decimals. |
| trend_start_sensitivity.csv | For trend lines fitted from January of each year 2005 to 2015 (all-employee earnings from March 2006 at the earliest) to December 2019: the gap of each grocery ratio (production-worker pay, all-employee pay, core prices) to its line in November 2026 and the highest gap since June 2020, in per cent. |
| chart_eu.csv | EU consumer prices for food and for energy, rebased to January 2020 = 100, two decimals (no longer charted on the page from the revision of 19 December 2026). |

## Earlier versions

The page was first published on 17 December 2026 from copies of the same series read from FRED's "Table Data" pages and the FAO file (copies dated 20 November to 16 December 2026, each read twice and the two readings compared, then compared with direct downloads the same day). Recomputations of the page's figures on 17 and 18 December 2026 found two last-digit errors and a wording error, corrected on the page (see its revision history). The files of that version are in the repository's history.

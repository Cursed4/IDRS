# Sources: Why did food prices stay high after energy prices fell?

All raw series were read on 17 December 2026: seven from FRED (Federal Reserve Bank of St. Louis) "Table Data" pages and one from the data file of the FAO Food Price Index.

## How the raw files were made

Direct download from the source sites was not possible from the build environment on 17 December 2026. Each page was therefore read by an AI page-reading tool, which served a stored copy of the page (its date is in the last column below), and the rows from January 2005 onwards were transcribed to CSV. Every series was transcribed twice by separate, independent passes and the two files were compared by script: all 8 pairs were identical in every row. That showed the transcription was consistent; the check against direct downloads is in the next section. Values are kept exactly as shown on the page. The analysis uses January 2005 to October 2026, the last month present in every series.

## Check against direct downloads, 17 December 2026

Later on 17 December 2026 direct download became possible, and each transcribed file was compared with its source:

- Six files are identical in every value to the direct download: `raw_FAO_food_price_index.csv` (against the FAO data file), `raw_POILBREUSDM.csv`, `raw_PNGASEUUSDM.csv`, `raw_AHETPI.csv`, `raw_CP0110EUCCM086NEST.csv` and `raw_ENRGY0EUCCM086NEST.csv` (against `https://fred.stlouisfed.org/graph/fredgraph.csv?id=<CODE>`).
- `raw_CUSR0000SAF11.csv` is identical; October 2025 is missing at the source.
- `raw_PCU311311.csv` is identical to the 1 December 2026 vintage of the series in ALFRED, FRED's archive (`https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=PCU311311&vintage_date=2026-12-01`), including the repeated value for August and September 2026. The Bureau of Labor Statistics has since revised July to October 2026 (to 273.484, 271.947, 272.234 and 272.373). The file here still holds the vintage the published figures were computed from; it will be replaced when the piece is next revised.

Notes on particular files:

- `raw_CUSR0000SAF11.csv`: the value for October 2025 is shown as "." (missing) on the source page and is kept that way. The analysis script fills it with the geometric mean of September and November 2025.
- `raw_CP0110EUCCM086NEST.csv` and `raw_ENRGY0EUCCM086NEST.csv`: the series as published on the page begin in January 2020 (index 2025 = 100).
- `raw_FAO_food_price_index.csv`: the source file has a few unlabelled values to the right of the Sugar column on some rows; they are outside the six named columns and were not transcribed. The Oils column has two decimals up to April 2021 and one from May 2021, as in the source.
- `raw_PCU311311.csv`: August and September 2026 show the same value (271.923). Both transcriptions and a repeat reading agree that this is what the stored copy of the page shows, and the 1 December 2026 vintage in ALFRED shows the same repeated value (see the check above). The publisher has since revised both months.
- November 2026 rows (FAO, food at home, hourly earnings) are kept as read but not used.

Anyone can check a file against its page: open the link and compare.

## Raw files

| File | Series code | What it is | Original source | Page read | Date of the copy read |
|---|---|---|---|---|---|
| raw_FAO_food_price_index.csv | FAO Food Price Index | Food Price Index and its five sub-indices (meat, dairy, cereals, vegetable oils, sugar), 2014-2016 = 100, monthly, nominal | Food and Agriculture Organization of the United Nations | https://www.fao.org/media/docs/worldfoodsituationlibraries/wfs-library/food_price_indices_data.csv?sfvrsn=523ebd2a_86&download=true (landing page: https://www.fao.org/worldfoodsituation/foodpricesindex/en/) | 2026-12-15 |
| raw_POILBREUSDM.csv | POILBREUSDM | Global price of Brent Crude, US dollars per barrel, monthly | International Monetary Fund, Primary Commodity Prices | https://fred.stlouisfed.org/data/POILBREUSDM | 2026-12-16 |
| raw_PNGASEUUSDM.csv | PNGASEUUSDM | Global price of Natural gas, EU, US dollars per million metric British thermal units, monthly | International Monetary Fund, Primary Commodity Prices | https://fred.stlouisfed.org/data/PNGASEUUSDM | 2026-12-16 |
| raw_CUSR0000SAF11.csv | CUSR0000SAF11 | Consumer Price Index for All Urban Consumers: Food at Home in U.S. City Average, 1982-84 = 100, seasonally adjusted, monthly | U.S. Bureau of Labor Statistics | https://fred.stlouisfed.org/data/CUSR0000SAF11 | 2026-12-16 |
| raw_PCU311311.csv | PCU311311 | Producer Price Index by Industry: Food Manufacturing, Dec 1984 = 100, not seasonally adjusted, monthly | U.S. Bureau of Labor Statistics | https://fred.stlouisfed.org/data/PCU311311 | 2026-12-15 |
| raw_AHETPI.csv | AHETPI | Average Hourly Earnings of Production and Nonsupervisory Employees, Total Private, dollars per hour, seasonally adjusted, monthly | U.S. Bureau of Labor Statistics | https://fred.stlouisfed.org/data/AHETPI | 2026-12-16 |
| raw_CP0110EUCCM086NEST.csv | CP0110EUCCM086NEST | Harmonized Index of Consumer Prices: Food for European Union, 2025 = 100, not seasonally adjusted, monthly | Eurostat | https://fred.stlouisfed.org/data/CP0110EUCCM086NEST | 2026-11-23 |
| raw_ENRGY0EUCCM086NEST.csv | ENRGY0EUCCM086NEST | Harmonized Index of Consumer Prices: Energy for European Union, 2025 = 100, not seasonally adjusted, monthly | Eurostat | https://fred.stlouisfed.org/data/ENRGY0EUCCM086NEST | 2026-11-20 |

## Derived files (written by `analysis/food-prices-after-energy/analyse.py` from the raw files)

| File | What it is |
|---|---|
| monthly_data.csv | All series side by side, January 2005 to October 2026, with the monthly log change (times 100) in US food-at-home prices and the change predicted by the lag model fitted to July 2006 to December 2019. October 2025 food at home is the filled value. |
| chart_levels.csv | Brent crude, the FAO Food Price Index and US food-at-home prices, December 2019 = 100. Two decimals since 17 December 2026 (one before), so that a whole-number label is rounded once. |
| chart_passthrough.csv | Cumulative response of US food-at-home prices, in per cent, to a 10% rise in the FAO index after 3, 6, 9, 12 and 18 months (regression fitted to July 2006 to December 2019). |
| chart_outofsample.csv | US food-at-home prices, the path predicted from the regression's constant and the FAO index, and average hourly earnings, December 2019 = 100. |
| chart_decomposition.csv | The rise in US food-at-home prices from December 2019 to October 2026, in log points, split into the pre-2020 drift, the commodity contribution and the remainder. |
| chart_ratio.csv | US food-at-home prices divided by average hourly earnings, December 2019 = 100. |
| chart_eu.csv | EU consumer prices for food and for energy, rebased to January 2020 = 100. Two decimals since 17 December 2026 (one before), so that a whole-number label is rounded once. |

## Independent recomputation, 17 December 2026

At the site-wide check of 17 December 2026 a separate reviewer recomputed about 110 of the page's figures from the raw files with its own code and compared all eight raw files with live downloads (the FAO file; ALFRED for the seven FRED series). The raw files were identical except `raw_PCU311311.csv` for July to October 2026, revised by the publisher as noted above. Two published figures differed in the last digit and were corrected the same day (see the page's revision history). On the revised factory-gate data, the rise in factory-gate prices since December 2019 would read 34.2% instead of 34.1%; the page keeps the vintage it was computed from until its next revision.

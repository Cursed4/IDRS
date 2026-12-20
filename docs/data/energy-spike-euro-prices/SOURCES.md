# Sources for "Has the 2026 energy spike spread to other euro-area prices?"

All files read on 20 Dec 2026 by `analysis/energy-spike-euro-prices/fetch.py`; derived files written by `analysis/energy-spike-euro-prices/analyse.py`.
Rates are 12-month changes of monthly indices, in per cent; changes in rates are in percentage points.

## Raw files

- `raw_hicp_ea.csv`: Eurostat, HICP monthly indices, 2025 = 100 (dataset prc_hicp_minr, unit I25, geo EA, the euro
  area in its changing composition, EA21 from 2026), January 1996 to November 2026 (IGD_NNRG, SERV and
  TOT_X_NRG_FOOD from 1999-12).
  https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table . Codes (coicop18):
  - TOTAL: Total
  - CP0451: Electricity (ND)
  - CP0452: Gas (ND)
  - CP0722: Fuels and lubricants for personal transport equipment (ND)
  - CP0733: Passenger transport by air (S)
  - CP074: Transport services for goods
  - FOOD: Food including alcohol and tobacco
  - FOOD_P: Processed food including alcohol and tobacco
  - FOOD_NP: Unprocessed food
  - IGD_NNRG: Non-energy industrial goods
  - NRG: Energy
  - ELC_GAS: Electricity, gas, solid fuels and heat energy
  - FUEL: Liquid fuels and fuels for personal transport equipment
  - SERV: Services (overall index excluding goods)
  - SERV_TRA: Services related to transport
  - TOT_X_NRG_FOOD: Overall index excluding energy, food, alcohol and tobacco
- `raw_hicp_ct_ea.csv`: Eurostat, HICP at constant tax rates, monthly index 2015 = 100 (prc_hicp_cind, unit I15,
  geo EA), December 2002 to December 2025 (the dataset stops there). Codes: CP00 all items, NRG energy, IGD_NNRG
  non-energy industrial goods, SERV services, FOOD_P processed food, TOT_X_NRG_FOOD all items excluding energy,
  food, alcohol and tobacco. https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_cind/default/table
- `raw_ppi_ea20.csv`: Eurostat, producer prices in industry, domestic market, monthly, unadjusted, 2021 = 100
  (sts_inppd_m, indic_bt PRC_PRR_DOM, s_adj NSA, unit I21, geo EA20), to October 2026.
  https://ec.europa.eu/eurostat/databrowser/view/sts_inppd_m/default/table . Codes (nace_r2):
  - B-E36: Industry (except construction, sewerage, waste management and remediation activities)
  - MIG_ING: MIG - intermediate goods
  - MIG_NRG: MIG - energy
  - MIG_CAG: MIG - capital goods
  - MIG_COG_X_FOOD: MIG - consumer goods (except food, beverages and tobacco)
  - MIG_DCOG: MIG - durable consumer goods
  - MIG_NDCOG: MIG - non-durable consumer goods
  - C10: Manufacture of food products
  - C19: Manufacture of coke and refined petroleum products
  - D35: Electricity, gas, steam and air conditioning supply
- `raw_imf_pcps.csv`: IMF, Primary Commodity Prices (dataflow IMF.RES,PCPS), monthly: POILBRE Brent crude, US$ a
  barrel; PNGASEU EU natural gas, US$ per million British thermal units; PFOOD food price index and PMETA metals
  price index (2016 = 100, in US dollars). https://api.imf.org/external/sdmx/2.1/data/IMF.RES,PCPS/
- `raw_ecb_usd.csv`: European Central Bank, euro reference rate, US dollars per euro, monthly average
  (EXR.M.USD.EUR.SP00.A). https://data-api.ecb.europa.eu/service/data/EXR/M.USD.EUR.SP00.A
  Commodity prices in euros are the dollar price divided by this rate, month by month.

## Derived files

- `chart_pipeline.csv`: each stage's 12-month rate in February and October of 2021 and 2026, and the change
  between them (from the unrounded rates; the rates are shown to three decimals). For 2021, shop prices (goods, processed food, services)
  are at constant tax rates; producer prices have no tax.
- `table_inputs.csv`: the same for energy and commodity inputs (producer prices of energy, of electricity and
  gas supply (D35) and of refined petroleum products (C19); Brent, EU gas, metals and food commodities in euros;
  energy in shops, official HICP).
- `table_months_check.csv`: the rise in the 12-month rate of intermediate-goods producer prices divided by the
  rise in that of energy producer prices, for five windows of months, 2021 and 2026, and for February-October with
  energy taken three months earlier (November-July); rises from rates rounded to two decimals.
- `chart_pipeline_monthly.csv`: monthly 12-month rates, January 2019 to November 2026: producer prices of
  energy, intermediate goods and consumer goods other than food; non-energy industrial goods (official and at
  constant tax rates), core and processed food and services in shops.
- `chart_test.csv`: non-energy industrial goods inflation (official HICP) from January 2025, and three paths for
  January-June 2027. No new pressure: from the November 2026 index, each month's change equals the average change
  of the same calendar month in 2024 and 2025 (December: 2023 and 2024); 12-month rates read off. Pre-2020 pace and
  2021-23 pace: that path plus a slope times the rise in intermediate-goods producer inflation nine months earlier
  (April-September 2026, average 5.89%) over its average for December 2025-February 2026, the months
  nine before September-November 2026 (1.11%). Slopes are least-squares fits of goods inflation in shops at
  constant tax rates on intermediate-goods inflation nine months earlier: 0.0385 over January 2004-December
  2019 (192 months, R-squared 0.14) and 0.2309 over January 2021-December 2023
  (36 months, R-squared 0.97). Test line 1.6%: the midpoint of the two January-June 2027
  averages (1.18% and 2.10%, each rounded to two decimals), rounded to one decimal. The November 2026 row of the
  three path columns repeats the actual value, and December 2026 is computed the same way, so the lines join.
- `table_yardsticks.csv`: the same for lags of 6 to 12 months, three measures of factory prices (intermediate
  goods, energy, consumer goods other than food) and two no-new-pressure paths (months of 2024-25, or of 2025
  alone); blank where a month of 2027 needs factory prices not yet published. Backtests (in the text) use the
  constant-tax index throughout, with the no-new-pressure path built from the 24 months before each start month.

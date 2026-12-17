# Sources: Is the world really trading less, or only trading fewer goods?

All raw data come from the World Bank's World Development Indicators (WDI), read through the World Bank API on 17 December 2026 (the API reported the series as last updated on 16 December 2026). `analysis/world-trade/fetch.py` downloads them again; `analysis/world-trade/analyse.py` turns them into the derived files below.

## Raw files

| File | What it is | Source and address | Read |
|---|---|---|---|
| raw_wdi_countries.csv | One row per economy and year, 1990 to 2025, for the 217 economies the World Bank lists (its regional and income aggregates are left out). Columns: NY.GDP.MKTP.CD (GDP, current US$), NE.EXP.GNFS.CD and NE.IMP.GNFS.CD (exports and imports of goods and services, current US$), NY.GDP.MKTP.KD, NE.EXP.GNFS.KD and NE.IMP.GNFS.KD (the same at constant 2015 US$), TX.VAL.MRCH.CD.WT and TM.VAL.MRCH.CD.WT (merchandise exports and imports, current US$, WTO), BX.GSR.NFSV.CD and BM.GSR.NFSV.CD (service exports and imports, current US$, balance of payments), TX.QTY.MRCH.XD.WD and TM.QTY.MRCH.XD.WD (merchandise export and import volume indices, 2015 = 100, UNCTAD). An empty cell means the API has no value. | World Bank API, `https://api.worldbank.org/v2/country/all/indicator/<CODE>?format=json&per_page=20000&date=1990:2025`; economy list from `https://api.worldbank.org/v2/country?format=json&per_page=400` | 2026-12-17 |
| raw_wdi_world.csv | The World Bank's own "World" aggregate (code WLD) of the same series, plus NE.TRD.GNFS.ZS (trade, % of GDP), TG.VAL.TOTL.GD.ZS (merchandise trade, % of GDP) and BG.GSR.NFSV.GD.ZS (trade in services, % of GDP), every year the API has. | World Bank API, `https://api.worldbank.org/v2/country/WLD/indicator/<CODE>?format=json&per_page=100` | 2026-12-17 |

Notes:
- The WDI's 2025 values were incomplete when read: there were no 2025 trade figures for the United States, Japan and several other large economies. The analysis stops at 2024. The WLD value of NE.TRD.GNFS.ZS for 2025 (69.7%) is far above world trade divided by world GDP for the same year (58.2%), which shows the gap.
- China has no constant-price trade series (NE.EXP.GNFS.KD, NE.IMP.GNFS.KD) in the WDI, so it is not in the volume panel.

## Derived files (written by `analysis/world-trade/analyse.py`)

| File | What it is |
|---|---|
| chart_trade_share.csv | Exports plus imports of goods and services as % of GDP, current US$, 2000 to 2024: the panel of 112 economies with complete data ("all 112"), the same without China, and China. Each is a total over a total. |
| chart_goods_services.csv | Merchandise trade and services trade (exports plus imports) as % of GDP, current US$, 2000 to 2024, for the 111 panel economies other than China. |
| chart_volume.csv | Exports plus imports as % of GDP at constant 2015 prices and at current prices, 2000 to 2024, for the 127 economies with constant-price data in every year (China has none). |
| table_base_years.csv | The shares in the lead chart and the goods and services shares outside China in 2008, 2011, 2014, 2019 and 2024. Other countings quoted in the text (2008 weights, national accounts only, World Bank totals less China, without hubs, without the United States, by income group) are computed by the script from the raw files and written to content/analyses/world-trade/values.json. |
| panel_economies.csv | Which economies are in the value panel and in the volume panel. |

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

The counts below are those of the data read on 17 December 2026; `panel_economies.csv` lists the members. A zero in the raw files is treated as a gap (the API gives Venezuela's exports and imports as 0 for 1991 to 2011, and Tuvalu's goods exports as 0).

| File | What it is |
|---|---|
| chart_world.csv | World exports plus imports of goods and services as % of world GDP, 1990 to 2024, from the World Bank's world aggregates (WLD): at constant 2015 prices (NE.EXP.GNFS.KD + NE.IMP.GNFS.KD over NY.GDP.MKTP.KD) and at current prices (the .CD series). The constant-price totals include the World Bank's estimates for economies that publish no constant-price trade, among them China. |
| chart_trade_share.csv | Exports plus imports as % of GDP, current US$, 2000 to 2024: the panel of 111 economies with complete data, the 110 other than China, and China. Each is a total over a total. |
| chart_goods_services.csv | Merchandise trade and services trade (exports plus imports) as % of GDP, current US$, 2000 to 2024, for the 110 panel economies other than China. |
| table_world_years.csv | World value and volume shares, and the panel shares outside China and for China, in 2006, 2008, 2011, 2014, 2019 and 2024. |
| table_base_years.csv | Panel shares (trade, goods and services outside China; the whole panel; China) in 2008, 2011, 2014, 2019 and 2024. |
| panel_economies.csv | Which economies are in the value panel (111) and in the volume panel (126 economies with constant-price trade and GDP in every year from 2000 to 2024). |

Other figures quoted in the text (other weightings, the national-accounts panel, the world totals less China, the panel without hubs, the mirror estimate of trade with China, volume by income group) are computed by the script from the raw files and written to `content/analyses/world-trade/values.json`.

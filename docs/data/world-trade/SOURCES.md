# Sources: Is the world really trading less, or only trading fewer goods?

All raw data come from the World Bank's World Development Indicators (WDI), read through the World Bank API on 17 December 2026, again on 18 December 2026 when the population series was added, and again on 18 December 2026 (run 22) when China's investment series was added. The API's last-updated stamps were 16 December 2026 for the all-economy requests (some single series carry earlier stamps, such as 11 November 2026 for China's real GDP), and every value read earlier was unchanged at each later reading (checked cell by cell). `analysis/world-trade/fetch.py` downloads them again; `analysis/world-trade/analyse.py` turns them into the derived files below.

## Raw files

| File | What it is | Source and address | Read |
|---|---|---|---|
| raw_wdi_countries.csv | One row per economy and year, 1990 to 2025, for the 217 economies the World Bank lists (its regional and income aggregates are left out). Columns: NY.GDP.MKTP.CD (GDP, current US$), NE.EXP.GNFS.CD and NE.IMP.GNFS.CD (exports and imports of goods and services, current US$), NY.GDP.MKTP.KD, NE.EXP.GNFS.KD and NE.IMP.GNFS.KD (the same at constant 2015 US$), TX.VAL.MRCH.CD.WT and TM.VAL.MRCH.CD.WT (merchandise exports and imports, current US$, WTO), BX.GSR.NFSV.CD and BM.GSR.NFSV.CD (service exports and imports, current US$, balance of payments), TX.QTY.MRCH.XD.WD and TM.QTY.MRCH.XD.WD (merchandise export and import volume indices, 2015 = 100, UNCTAD), SP.POP.TOTL (population; read but not used by this version) and NE.GDI.TOTL.KD (gross capital formation, constant 2015 US$, added in run 22). An empty cell means the API has no value. | World Bank API, `https://api.worldbank.org/v2/country/all/indicator/<CODE>?format=json&per_page=20000&date=1990:2025`; economy list from `https://api.worldbank.org/v2/country?format=json&per_page=400` | 2026-12-17; 2026-12-18 |
| raw_wdi_world.csv | The World Bank's own "World" aggregate (code WLD) of the same series, plus NE.TRD.GNFS.ZS (trade, % of GDP), TG.VAL.TOTL.GD.ZS (merchandise trade, % of GDP) and BG.GSR.NFSV.GD.ZS (trade in services, % of GDP), every year the API has. | World Bank API, `https://api.worldbank.org/v2/country/WLD/indicator/<CODE>?format=json&per_page=100` | 2026-12-17; 2026-12-18 |

Notes:
- The WDI's 2025 national-accounts trade figures were incomplete when read (none for the United States, Japan and several other large economies), so goods and services in total stop at 2024. The 2025 goods figures (customs basis) and the UNCTAD volume indices cover 2025 for the world and for China.
- China has no constant-price trade in the national accounts (NE.EXP.GNFS.KD, NE.IMP.GNFS.KD) in the WDI; its goods volume comes from the UNCTAD indices.
- Earlier drafts also wrote `table_world_years.csv`, `table_base_years.csv`, `chart_trade_share.csv`, `chart_goods_services.csv`, `chart_china.csv`, `chart_volume_split.csv`, `chart_world.csv`, `table_size_line.csv`, `chart_china_norm.csv`, `table_china_norm.csv`, `chart_others_goods.csv` and `panel_economies.csv`; they were removed on 17 and 18 December 2026 as the draft changed.

## Derived files (written by `analysis/world-trade/analyse.py`)

"Goods" are merchandise exports plus imports (TX.VAL.MRCH.CD.WT + TM.VAL.MRCH.CD.WT, customs basis). "At 2015 prices", goods are each year's UNCTAD volume index (TX.QTY.MRCH.XD.WD, TM.QTY.MRCH.XD.WD, 2015 = 100) divided by 100 and multiplied by the 2015 dollar value of the same flow, over GDP at constant 2015 US$ (NY.GDP.MKTP.KD). "The other economies" are the world (WDI aggregate WLD) less China: their goods trade with China is China's own goods exports plus imports, and with each other it is world goods less twice China's, both over world GDP less China's. A zero in the raw files is treated as a gap.

| File | What it is |
|---|---|
| chart_goods_volume.csv | The lead chart. Goods at 2015 prices as % of GDP at 2015 prices, 2005 to 2025: the world, China, the other economies with each other, and the other economies with China. |
| chart_goods_world.csv | The same four series in current US$ (goods over GDP, NY.GDP.MKTP.CD), 2005 to 2025. |
| chart_china_volumes.csv | China's import volume (TM.QTY.MRCH.XD.WD), investment (gross capital formation at 2015 US$, NE.GDI.TOTL.KD), real GDP (NY.GDP.MKTP.KD) and export volume (TX.QTY.MRCH.XD.WD), each as an index with 2019 = 100, 2015 to 2025. |
| table_windows.csv | Averages of 2006–08, 2011–13 and 2022–24, and the 2025 value, for each row of the page's first table. |
| table_bases.csv | For each pair of periods in the page's second table: world goods trade at 2015 prices (% of world GDP) at the start and end; China's part of the change by country (its own ratio plus its weight; both orders of calculation), and separately its own ratio and its weight, in % of the change; the change in goods trade among the other economies, grouped by flow (world goods less twice China's, over world GDP), in % of the change; and the same start, end and China's part in current US$. |
| spark_world_goods.csv | World goods trade as % of world GDP, current US$, 2006 to 2025, for the line on the home page. |

The other figures quoted in the text (growth over two-year spans, the world's goods and services in total, the size benchmark, the share of China's fall that is prices) are computed by the script from the raw files and written to `content/analyses/world-trade/values.json`.

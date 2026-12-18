# Sources: Is the world really trading less, or only trading fewer goods?

All raw data come from the World Bank's World Development Indicators (WDI), read through the World Bank API on 17 December 2026, and again on 18 December 2026 when the population series was added (the API reported the series as last updated on 16 December 2026 both times; every value read on 17 December was unchanged on 18 December). `analysis/world-trade/fetch.py` downloads them again; `analysis/world-trade/analyse.py` turns them into the derived files below.

## Raw files

| File | What it is | Source and address | Read |
|---|---|---|---|
| raw_wdi_countries.csv | One row per economy and year, 1990 to 2025, for the 217 economies the World Bank lists (its regional and income aggregates are left out). Columns: NY.GDP.MKTP.CD (GDP, current US$), NE.EXP.GNFS.CD and NE.IMP.GNFS.CD (exports and imports of goods and services, current US$), NY.GDP.MKTP.KD, NE.EXP.GNFS.KD and NE.IMP.GNFS.KD (the same at constant 2015 US$), TX.VAL.MRCH.CD.WT and TM.VAL.MRCH.CD.WT (merchandise exports and imports, current US$, WTO), BX.GSR.NFSV.CD and BM.GSR.NFSV.CD (service exports and imports, current US$, balance of payments), TX.QTY.MRCH.XD.WD and TM.QTY.MRCH.XD.WD (merchandise export and import volume indices, 2015 = 100, UNCTAD) and SP.POP.TOTL (population, added on 18 December 2026). An empty cell means the API has no value. | World Bank API, `https://api.worldbank.org/v2/country/all/indicator/<CODE>?format=json&per_page=20000&date=1990:2025`; economy list from `https://api.worldbank.org/v2/country?format=json&per_page=400` | 2026-12-17; 2026-12-18 |
| raw_wdi_world.csv | The World Bank's own "World" aggregate (code WLD) of the same series, plus NE.TRD.GNFS.ZS (trade, % of GDP), TG.VAL.TOTL.GD.ZS (merchandise trade, % of GDP) and BG.GSR.NFSV.GD.ZS (trade in services, % of GDP), every year the API has (and world population, added on 18 December 2026, not used). | World Bank API, `https://api.worldbank.org/v2/country/WLD/indicator/<CODE>?format=json&per_page=100` | 2026-12-17; 2026-12-18 |

Notes:
- The WDI's 2025 national-accounts trade figures were incomplete when read: there were none for the United States, Japan and several other large economies, so trade in total, services and volume stop at 2024. The 2025 goods figures (customs basis) cover 204 economies, as many as 2024's, so world goods trade and China's own trade are given for 2025.
- Earlier drafts also wrote `table_world_years.csv`, `table_base_years.csv`, `chart_trade_share.csv`, `chart_goods_services.csv`, `chart_china.csv`, `chart_volume_split.csv`, `chart_world.csv` and `table_size_line.csv`; they were removed on 17 and 18 December 2026 as the draft changed.
- China has no constant-price trade series (NE.EXP.GNFS.KD, NE.IMP.GNFS.KD) in the WDI, so it is not in the volume panel.

## Derived files (written by `analysis/world-trade/analyse.py`)

A zero in the raw files is treated as a gap (the API gives Venezuela's exports and imports as 0 for 1991 to 2011, and Tuvalu's goods exports as 0). "The other economies" are the world less China.

| File | What it is |
|---|---|
| chart_goods_world.csv | The lead chart. Goods exports plus imports (TX.VAL.MRCH.CD.WT + TM.VAL.MRCH.CD.WT, customs basis) as % of GDP (NY.GDP.MKTP.CD), current US$, 2000 to 2025: the other economies with all partners (world totals less China's, over world GDP less China's), China (its own figures), the other economies with each other (world goods less twice China's, over world GDP less China's), and the world (world totals); plus world services (BX.GSR.NFSV.CD + BM.GSR.NFSV.CD) as % of world GDP, 2000 to 2024. |
| spark_world_goods.csv | World goods trade as % of world GDP, 2006 to 2025, for the line on the home page (the same values as the world column of chart_goods_world.csv). |
| chart_china_norm.csv | China's trade (NE.EXP.GNFS.CD + NE.IMP.GNFS.CD) as % of its GDP, its normal level, and the top and bottom of the range around it, 2000 to 2024. Each year, a least-squares line of log(trade/GDP) on log(population) (SP.POP.TOTL) and log(GDP per head) is fitted across every economy other than China with the data and with GDP of at least $100bn (current US$); the normal level is the line's value at China's population and GDP per head. The range is that value ± two standard errors of prediction for one economy (residual standard deviation and the uncertainty of the line at China's values). |
| table_china_norm.csv | China's trade and its normal level on four lines (floors of $100bn, $50bn and $250bn, and all economies with the square of log(population) added), with the number of economies in each fit and China's rank (1 = furthest above its own line, among those economies and China), plus the bottom and top of the range on the $100bn line, 2000 to 2024. |
| table_windows.csv | Averages of 2006 to 2008 and of 2022 to 2024, and the 2024 value, for the shares in the page's table: world trade in value and in volume (NE.EXP.GNFS.KD + NE.IMP.GNFS.KD over NY.GDP.MKTP.KD, world totals, which include the World Bank's estimates for economies without constant-price data, China among them), world goods and services; China's trade and its share of world GDP; the other economies' goods trade with all partners (world less China's), with China (China's own goods exports plus imports) and with each other (world less twice China's), each over world GDP less China's; and the trade volume of the 126 measured economies. |
| chart_others_goods.csv | The other economies' goods trade with all partners, with China and with each other (defined as in table_windows.csv), % of their GDP, 2000 to 2025. |
| panel_economies.csv | The 126 measured economies: those with GDP, exports and imports both at constant 2015 US$ and in current US$ in every year from 2000 to 2024. |

The other figures quoted in the text (other windows, ranges since 2014 and 2015, China's exports and imports, China's goods volume from the UNCTAD indices, the size of past falls, the test lines) are computed by the script from the raw files and written to `content/analyses/world-trade/values.json`.

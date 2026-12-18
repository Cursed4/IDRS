# Sources: Does a weaker lira lift Turkish exports?

All raw files were read on 18 December 2026 by `analysis/lira-and-exports/fetch.py`; `analysis/lira-and-exports/analyse.py` turns them into the derived files below and writes every figure the page quotes.

## Raw files

| File | What it is | Source and address | Read |
|---|---|---|---|
| raw_oecd_eo_tur.csv | Türkiye, annual, 1995 to 2028, exactly as served, from OECD *Economic Outlook* No 120: XPERF (export performance for goods and services, volume: export volume over export market), XMKT (export market for goods and services, volume in US dollars: partners' imports weighted by Türkiye's exports), XGSV (exports of goods and services, volume, national accounts, chain-linked lira), XGSVD (the same in US dollars), MGSV (imports, volume), RPXGS (relative price of exported goods and services), EXCHEB (nominal effective exchange rate), EXCHUD (lira per US dollar), TDDV (total domestic demand, volume), GDPV (GDP, volume). **Values for 2026 onwards are the OECD's projections and are not used.** The competitiveness indicators CPIDR and ULCDR were requested and returned no values for Türkiye. | OECD data API, `https://sdmx.oecd.org/public/rest/data/OECD.ECO.MAD,DSD_EO@DF_EO,/TUR.<MEASURE>.A?startPeriod=1995&format=csvfilewithlabels` | 2026-12-18 |
| raw_bis_lira_monthly.csv | Bank for International Settlements, broad effective exchange rates of the Turkish lira, monthly averages, 2020 = 100 as served: RBTRBIS (real, CPI-based) and NBTRBIS (nominal), January 1994 to November 2026. Higher means a dearer lira. | FRED, `https://fred.stlouisfed.org/graph/fredgraph.csv?id=RBTRBIS` and `...?id=NBTRBIS` (source: BIS) | 2026-12-18 |
| raw_eurostat_quarterly.csv | Eurostat quarterly national accounts (namq_10_gdp), chain-linked volumes (2010) in million euro, seasonally and calendar adjusted (CLV10_MEUR, SCA): TR_P6 (Türkiye, exports of goods and services), TR_P7 (Türkiye, imports), TR_B1GQ (Türkiye, GDP), EU27_2020_P7 (EU imports of goods and services, including imports from other member states). 1995-Q1 to the latest quarter served (2026-Q2 for Türkiye, 2026-Q3 for the EU). | Eurostat API, `https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/namq_10_gdp?geo=<TR or EU27_2020>&na_item=<P6, P7 or B1GQ>&unit=CLV10_MEUR&s_adj=SCA&format=JSON&lang=EN` | 2026-12-18 |
| raw_comtrade_tur_exports.csv | UN Comtrade, Türkiye's goods exports as Türkiye reports them, US dollars, 2019 and 2021 to 2025: every HS chapter to all partners (partnerCode 0), the total to all partners, and the total to Russia (partnerCode 643). Chapters sum to the total exactly; the page uses only the totals and the Russia rows (the chapters fed an earlier draft). | UN Comtrade public preview API, `https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=792&period=<YEAR>&partnerCode=<0 or 643>&cmdCode=<AG2 or TOTAL>&flowCode=X` | 2026-12-18 |

## Derived files (written by `analyse.py`)

| File | What it is |
|---|---|
| chart_share_and_real_lira.csv | The lead chart. XPERF and the yearly average of RBTRBIS (twelve months), each as an index with 2015 = 100, 1995 to 2025. |
| chart_effect_per_10pct_fall.csv | The bar chart. Change in the export share (per cent) after a 10% fall in the lira, by method, with each estimate's t-statistic. Yearly regressions, 1998 to 2025, of the change in log XPERF on a constant and changes in the log exchange rate: Main (RBTRBIS this year and last; the two slopes summed, s; change after a 10% fall = exp(s × ln 0.9) − 1); this year only; three years (this year and the two before); 1998–2008 only; 2009–2025 only; home demand held constant (TDDV this year and last added); relative export prices (RPXGS in place of RBTRBIS); levels with a trend (log XPERF on a constant, the year and log RBTRBIS, 1995–2025; ordinary least squares t-statistic, which overstates precision when errors are persistent); quarterly (change in log TR_P6 over EU27_2020_P7 from raw_eurostat_quarterly.csv on eight quarterly changes in the log quarterly average of RBTRBIS, 1997-Q2 to 2026-Q2); nominal lira (NBTRBIS this year and last).
| table_large_real_moves.csv | Every year from 1997 to 2025 in which the yearly average of RBTRBIS changed by 10% or more, with the change in XPERF from the year before to the year after (to 2025 at the latest). |
| chart_rule_since_2022.csv | XPERF as an index (2015 = 100), 2015 to 2025, and its path from 2022 predicted by the real-lira regression fitted to 1998–2022, with the constant (trend) and without it. |

Notes:
- Yearly averages of the BIS indices use the twelve monthly values; 2026 has eleven (January to November) and is used only for the forward test.
- The Eurostat first reading for 2026 compares the sum of the first two quarters of 2026 with the same quarters of 2025.

# Sources: Did profits or wages drive euro-area inflation?

All raw files were downloaded on **19 December 2026** by `analysis/profits-or-wages/fetch.py` from Eurostat's dissemination API (SDMX 2.1, CSV), https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/. Eurostat's "last update" stamp on the national accounts files was 18 December 2026 (employment by industry, annual: 2 December 2026). Raw files keep Eurostat's codes and values as served (columns: unit, s_adj, nace_r2, na_item, geo, period, value, flag); empty observations are dropped. Derived files are written by `analysis/profits-or-wages/analyse.py`. EA20 is the euro area of 20 countries (Eurostat's fixed composition, back-calculated to 1999).

## Raw files

| File | Source | Series | Address |
|---|---|---|---|
| raw_eurostat_nama_10_a64.csv | Eurostat, national accounts aggregates by industry (up to NACE A*64), annual | CP_MEUR (current prices, million euro), every NACE code served: P1 output, P2 intermediate consumption, B1G gross value added (basic prices), D1 compensation of employees, D29X39 other taxes less other subsidies on production. EA20, DE, FR, IT, ES, NL, 1999 to 2025 (later years for some codes are not published for EA20). | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nama_10_a64/A.CP_MEUR..P1+P2+B1G+D1+D29X39.EA20+DE+FR+IT+ES+NL?format=SDMX-CSV&startPeriod=1999 |
| raw_eurostat_nama_10_a64_e.csv | Eurostat, national accounts employment data by industry (up to NACE A*64), annual | THS_PER (thousand persons), EMP_DC total employment and SAL_DC employees, domestic concept, every NACE code served, same countries, 1999 to 2025. | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/nama_10_a64_e/A.THS_PER..EMP_DC+SAL_DC.EA20+DE+FR+IT+ES+NL?format=SDMX-CSV&startPeriod=1999 |
| raw_eurostat_namq_10_gdp.csv | Eurostat, GDP and main components (output, expenditure and income), quarterly | SCA (seasonally and calendar adjusted); CP_MEUR and CLV20_MEUR (chain-linked volumes, reference year 2020, million euro): B1GQ GDP, D1 compensation of employees, B2A3G gross operating surplus and mixed income, D2X3 taxes less subsidies on production and imports, P3 final consumption expenditure, P31_S14_S15 household and NPISH final consumption, P6 exports, P7 imports (income items at current prices only). EA20, DE, FR, IT, ES, NL, 1999 Q1 to 2026 Q3. | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/namq_10_gdp/Q.CP_MEUR+CLV20_MEUR.SCA.B1GQ+D1+B2A3G+D2X3+P3+P31_S14_S15+P6+P7.EA20+DE+FR+IT+ES+NL?format=SDMX-CSV&startPeriod=1999-Q1 |
| raw_eurostat_namq_10_a10.csv | Eurostat, gross value added and income by A*10 industry breakdowns, quarterly | SCA; CP_MEUR and CLV20_MEUR: B1G and D1 for TOTAL, A, B-E, C, F, G-I, J, K, L, M_N, O-Q, R-U. EA20, 1999 Q1 to 2026 Q3. Saved for the quarterly industry view; no figure on the page uses it. | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/namq_10_a10/Q.CP_MEUR+CLV20_MEUR.SCA.TOTAL+A+B-E+C+F+G-I+J+K+L+M_N+O-Q+R-U.B1G+D1.EA20?format=SDMX-CSV&startPeriod=1999-Q1 |
| raw_eurostat_namq_10_a10_e.csv | Eurostat, employment by A*10 industry breakdowns, quarterly | SCA; THS_PER and THS_HW (thousand hours worked): EMP_DC and SAL_DC, same industries, EA20. Saved for the quarterly industry view; no figure on the page uses it. | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/namq_10_a10_e/Q.THS_PER+THS_HW.TOTAL+A+B-E+C+F+G-I+J+K+L+M_N+O-Q+R-U.SCA.EMP_DC+SAL_DC.EA20?format=SDMX-CSV&startPeriod=1999-Q1 |

## Calculations

- **Profits** = B1G − D1 − D29X39 = gross operating surplus plus mixed income, by industry. **Margin on sales** = profits ÷ P1. **Profit share of value added** = profits ÷ B1G. Shares of output: P2, D1, D29X39 and profits ÷ P1; the four add up to 100.
- **Euro-area totals** are the sums of the 20 NACE sections A to T (U, extra-territorial organisations, has no output). The script checks that the sums match Eurostat's published TOTAL for every year 1999–2025 (to within rounding).
- **Within industries**: Σ over sections of w(s) × (margin(s, year 1) − margin(s, year 0)), with w(s) a section's share of the 20 sections' output in the weight year: 2019 in `chart_industries.csv` and `table_industries.csv` (so 2019→2022 and 2022→2023 add up to 2019→2023), the previous year in `chart_years.csv` and `table_test.csv`. Totals on the page are sums of the contributions rounded to two decimals, as displayed.
- **Self-employed pay imputed**: in each section, (EMP_DC − SAL_DC) × D1 ÷ SAL_DC is subtracted from profits.
- **Market sectors**: all sections except L (real estate), O, P, Q (public administration, education, health) and T (households as employers).
- **GDP deflator split** (quarterly, `chart_deflator.csv`): with Y nominal GDP, R real GDP and P = Y/R, the contribution of income X is (X_t/R_t − X_{t−4}/R_{t−4}) ÷ P_{t−4} × 100; labour (D1), profits (B2A3G) and taxes (D2X3) add up to the deflator's change. Annual versions (`table_deflator_annual.csv`, `table_unit_costs.csv`) use sums of the four seasonally adjusted quarters. Import, export and consumption deflators: current-price value ÷ chain-linked volume.
- **Regression** (values only, on the page): yearly within-industry margin change (previous-year weights) on the same year's and the previous year's annual import-deflator change, 2001–2025, least squares with a constant, classical standard errors; and the same without 2022 and 2023.
- **Rounding**: shares are rounded to two decimals and changes are differences of the rounded shares.

## Derived files

| File | What it holds |
|---|---|
| table_shares.csv | Euro area, 1999–2025: output (€bn), shares of output of inputs, labour, production taxes and profits; profits' and labour's shares of value added; profits less imputed self-employed pay as shares of output and of value added. |
| chart_lead_shares.csv | Change since 2019 in the shares of inputs, labour and profits in output, and in profits' share of value added, percentage points, 2010–2025. |
| chart_deflator.csv | Quarterly contributions to the GDP deflator's yearly change (labour costs, profits, taxes), the deflator's change, import and consumption deflators' changes and real GDP growth, 2019 Q1–2026 Q3. |
| table_deflator_annual.csv | The same split by year, 2000–2025, with the import deflator. |
| table_unit_costs.csv | Yearly growth of the GDP deflator, unit labour costs, unit profits and unit taxes, and labour's and profits' shares of GDP in the previous year. |
| chart_industries.csv / table_industries.csv | Each section's margin on sales (2019, 2021–2025), share of output in 2019, and contribution to the within-industry change, 2019→2022, 2022→2023, 2019→2023, 2019→2025. |
| chart_years.csv / table_test.csv | Yearly within-industry change in the margin on sales (previous-year weights), 2000–2025, with the annual import-deflator change. |
| chart_countries.csv / table_countries.csv | Germany, France, Italy, Spain, the Netherlands and the euro area: margin on sales, profit share of value added, labour's and inputs' shares of output, 2019 and 2021–2025; changes 2019→2022. |

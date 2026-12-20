# Sources: Are bond markets judging euro-area governments by their deficits?

Raw files were downloaded on 20 December 2026 by `analysis/euro-yields-and-deficits/fetch.py` (no key needed); `analysis/euro-yields-and-deficits/analyse.py` turns them into the derived files below.

## Raw files

| File | What it is | Source and address | Read |
|---|---|---|---|
| raw_ecb_irs.csv | Ten-year government bond yields used for the convergence criteria, per cent a year, monthly averages, 20 members (the euro area without Bulgaria), January 2007 to November 2026 (Estonia from June 2020). Series IRS.M.<country>.L.L40.CI.0000.EUR.N.Z. | European Central Bank Data Portal, `https://data-api.ecb.europa.eu/service/data/IRS/M.AT+BE+...+SK.L.L40.CI.0000.EUR.N.Z?format=csvdata&startPeriod=2007-01` | 2026-12-20 |
| raw_ecb_yc.csv | Euro-area yield curve, AAA-rated central-government bonds, Svensson model, spot rates for two, five and ten years (YC.B.U2.EUR.4F.G_N_A.SV_C_YM.SR_2Y, SR_5Y, SR_10Y), per cent, business days from 4 January 2021 to 17 December 2026. | ECB Data Portal, `https://data-api.ecb.europa.eu/service/data/YC/B.U2.EUR.4F.G_N_A.SV_C_YM.SR_2Y+SR_5Y+SR_10Y?format=csvdata&startPeriod=2021-01-01` | 2026-12-20 |
| raw_ecb_dfr.csv | ECB deposit facility rate (FM.D.U2.EUR.4F.KR.DFR.LEV): each date from which a new level applied, from January 2019. | ECB Data Portal, `https://data-api.ecb.europa.eu/service/data/FM/D.U2.EUR.4F.KR.DFR.LEV?format=csvdata&startPeriod=2019-01-01` | 2026-12-20 |
| raw_eurostat_edp.csv | General government net lending (+) or borrowing (−) (B9) and gross debt (GD), per cent of GDP, 2007–2025, all reporting countries (Eurostat code EL is Greece). Dataset updated 21 October 2026 (the October 2026 notification). | Eurostat, `https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/gov_10dd_edpt1/A.PC_GDP.S13.B9+GD.?format=SDMX-CSV&startPeriod=2007` | 2026-12-20 |
| raw_ameco_forecasts.csv | European Commission AMECO database, Autumn 2026 vintage (files dated November 2026): net lending (+) or borrowing (−) of general government under the excessive deficit procedure (code <ISO3>.1.0.319.0.UBLGE) and general government gross debt (<ISO3>.1.0.319.0.UDGG), per cent of GDP, 2022–2028; 2026–2028 are the Commission's forecasts. | European Commission, `https://ec.europa.eu/economy_finance/db_indicators/ameco/documents/ameco0.zip` (files AMECO16.TXT and AMECO17.TXT) | 2026-12-20 |

Not used: the Commission's archived AMECO vintages (Spring 2024 and others) on economy-finance.ec.europa.eu answered with a bot check (HTTP 429) and were not downloaded.

## Derived files (written by `analysis/euro-yields-and-deficits/analyse.py`)

Spread: a member's ten-year yield less Germany's in the same month, percentage points. Windows: spring 2024 = March–May 2024; summer 2026 = June–August 2026; autumn 2026 = October–November 2026; a window's spread is the average of its monthly spreads, rounded to two decimals. Percentage changes are computed from those rounded spreads and rounded to whole per cent. Deficit forecast: minus the average of AMECO UBLGE for 2026, 2027 and 2028, rounded to one decimal. Fits: ordinary least squares with a constant across the members named, one measure at a time.

| File | What it is |
|---|---|
| chart_lead.csv | Lead chart: France's and Italy's spreads, and the median spread of the other 17 members (the 19 less France and Italy), monthly, January 2023 to November 2026. |
| chart_phases.csv | Second chart: each member's percentage change in spread, spring 2024 to summer 2026 and summer to autumn 2026. |
| chart_curve.csv | Third chart: the deposit facility rate on the last business day of each month on the yield-curve file, and monthly averages of the two- and ten-year AAA spot yields, January 2023 to November 2026. |
| table_members.csv | The table on the page: each member's spreads in the three windows, the two percentage changes, the deficit forecast and 2025 debt. |
| table_fits.csv | Every fit: the change in spread (first phase, second phase, whole span) on the deficit forecast or on 2025 debt, for all 19 members, without France, and without Estonia, Latvia and Lithuania; slope, standard error, t and R². |
| table_yield_changes.csv | Each of the 20 members' change in yield, spring to autumn (points), and that change less the median member's change (basis points), with the unrounded deficit forecast: the benchmark-free check. |
| table_history.csv | For each year from October–November 2008 to October–November 2025: the members with a spread of more than 0.05 points at the start, their median percentage change in spread over the following year, and the fit of those changes on the year's actual deficit (Eurostat, the start year); whether the fit meets the test's bar (R² above one third and a slope above 10% a point). |

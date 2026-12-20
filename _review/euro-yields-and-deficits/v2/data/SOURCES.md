# Sources: Are bond markets judging euro-area governments by their deficits?

Raw files were downloaded on 20 December 2026 by `analysis/euro-yields-and-deficits/fetch.py` (no key needed); `analysis/euro-yields-and-deficits/analyse.py` turns them into the derived files below.

## Raw files

| File | What it is | Source and address | Read |
|---|---|---|---|
| raw_ecb_irs.csv | Ten-year government bond yields used for the convergence criteria, per cent a year, monthly averages, 20 members (the euro area without Bulgaria), January 2007 to November 2026 (Estonia from June 2020; Greece has no figure for July 2015). Series IRS.M.<country>.L.L40.CI.0000.EUR.N.Z. | European Central Bank Data Portal, `https://data-api.ecb.europa.eu/service/data/IRS/M.AT+BE+...+SK.L.L40.CI.0000.EUR.N.Z?format=csvdata&startPeriod=2007-01` | 2026-12-20 |
| raw_ecb_dfr.csv | ECB deposit facility rate (FM.D.U2.EUR.4F.KR.DFR.LEV): each date from which a new level applied, from January 2019. | ECB Data Portal, `https://data-api.ecb.europa.eu/service/data/FM/D.U2.EUR.4F.KR.DFR.LEV?format=csvdata&startPeriod=2019-01-01` | 2026-12-20 |
| raw_eurostat_edp.csv | General government net lending (+) or borrowing (−) (B9) and gross debt (GD), per cent of GDP, 2007–2025, all reporting countries (Eurostat code EL is Greece). Dataset updated 21 October 2026 (the October 2026 notification). | Eurostat, `https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/gov_10dd_edpt1/A.PC_GDP.S13.B9+GD.?format=SDMX-CSV&startPeriod=2007` | 2026-12-20 |
| raw_ameco_forecasts.csv | European Commission AMECO database, Autumn 2026 vintage (files dated November 2026): net lending (+) or borrowing (−) of general government under the excessive deficit procedure (code <ISO3>.1.0.319.0.UBLGE) and general government gross debt (<ISO3>.1.0.319.0.UDGG), per cent of GDP, 2022–2028; 2026–2028 are the Commission's forecasts. | European Commission, `https://ec.europa.eu/economy_finance/db_indicators/ameco/documents/ameco0.zip` (files AMECO16.TXT and AMECO17.TXT) | 2026-12-20 |

Not used: the Commission's archived AMECO vintages (Spring 2024 and others) on economy-finance.ec.europa.eu answered with a bot check (HTTP 429) and were not downloaded. The year each member adopted the euro is from the ECB's page "Which countries use the euro" (https://www.ecb.europa.eu/euro/intro/html/index.en.html, read 20 December 2026), written into the script.

## Derived files (written by `analysis/euro-yields-and-deficits/analyse.py`)

Spread: a member's ten-year yield less Germany's in the same month, percentage points. Forecast deficit: minus the average of AMECO UBLGE for 2026, 2027 and 2028, rounded to one decimal. The seven: members with a forecast deficit of 4.0 or more (Belgium, Estonia, Finland, France, Latvia, Lithuania, Slovakia); the twelve: the other 12 of the 19 members (all but Germany and Bulgaria). Gap: median yield of the seven less median yield of the twelve (equal to the gap between their median spreads). Windows: 2019 = January–December 2019; spring 2024 = March–May 2024; autumn 2026 = October–November 2026; a member's window figure is the average of its monthly figures. All rounding is half up on decimal arithmetic from the raw strings.

| File | What it is |
|---|---|
| chart_lead.csv | Lead chart: the median spread of the seven and of the twelve, and their difference, monthly, January 2023 to November 2026, rounded once to two decimals. |
| chart_yearly.csv | Second chart: for each year 2009–2026, the number of the seven and of the twelve that had adopted the euro by that year (and have yields), the gap between the groups' median October–November yields (two decimals), and the Spearman rank correlation across those members between their October–November yields and their forecast deficits. |
| chart_members.csv | Third chart: each member's change in spread from spring 2024 to autumn 2026 (the difference of the two window spreads as printed in table_members.csv), sorted by forecast deficit. |
| table_members.csv | The table on the page: each member's spread in 2019 (blank for Estonia, which has no yield, and Croatia, which adopted the euro in 2023), spring 2024 and autumn 2026, the change, the forecast deficit and 2025 debt (Eurostat). |
| table_fits.csv | Ordinary least squares across members of the autumn 2026 spread on the spread at the start (2019 or spring 2024) and the forecast deficit (one sample adds 2025 debt): constant, coefficients, standard errors and t. The 2019 samples leave out Estonia and Croatia. The four bordering Russia: Estonia, Finland, Latvia, Lithuania. |

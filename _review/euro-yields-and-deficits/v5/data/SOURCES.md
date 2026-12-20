# Sources: Are bond markets judging euro-area governments by their deficits?

Raw files were downloaded on 20 December 2026 by `analysis/euro-yields-and-deficits/fetch.py` (no key needed); `analysis/euro-yields-and-deficits/analyse.py` turns them into the derived files below.

## Raw files

| File | What it is | Source and address | Read |
|---|---|---|---|
| raw_ecb_irs.csv | Ten-year government bond yields used for the convergence criteria, per cent a year, monthly averages, 20 members (the euro area without Bulgaria), January 2007 to November 2026 (Estonia from June 2020; Greece has no figure for July 2015). Series IRS.M.<country>.L.L40.CI.0000.EUR.N.Z. | European Central Bank Data Portal, `https://data-api.ecb.europa.eu/service/data/IRS/M.AT+BE+...+SK.L.L40.CI.0000.EUR.N.Z?format=csvdata&startPeriod=2007-01` | 2026-12-20 |
| raw_eurostat_edp.csv | General government net lending (+) or borrowing (−) (B9), gross debt (GD) and interest payable (D41PAY), per cent of GDP, 2007–2025, all reporting countries (Eurostat code EL is Greece). Dataset updated 21 October 2026 (the October 2026 notification). | Eurostat, `https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/gov_10dd_edpt1/A.PC_GDP.S13.B9+GD+D41PAY.?format=SDMX-CSV&startPeriod=2007` | 2026-12-20 |
| raw_ameco_forecasts.csv | European Commission AMECO database, Autumn 2026 vintage (files dated November 2026): general government gross debt in EUR billion (UDGG_EUR_BN, AMECO code <ISO3>.1.0.99.0.UDGG) and per cent of GDP (UDGG, <ISO3>.1.0.319.0.UDGG), and net lending under the excessive deficit procedure (UBLGE, per cent of GDP), 2022–2028 (2026–2028 are forecasts). Only the 2025 debt in euros is used, to pick the ten largest borrowers. | European Commission, `https://ec.europa.eu/economy_finance/db_indicators/ameco/documents/ameco0.zip` | 2026-12-20 |

Not used: the Commission's archived AMECO vintages on economy-finance.ec.europa.eu answered with a bot check (HTTP 429). The year each member adopted the euro is from the ECB's page "Which countries use the euro" (https://www.ecb.europa.eu/euro/intro/html/index.en.html, read 20 December 2026), written into the script.

## Derived files (written by `analysis/euro-yields-and-deficits/analyse.py`)

Spread: a member's ten-year yield less Germany's in the same month, percentage points; a year's spread is the average of its October and November spreads (or of all its months in the year, as a check; Greece's 2015 average leaves out July). Debt, deficit (B9 with the sign flipped) and deficit before interest (deficit less D41PAY) are for the year before. The ten: members with 2025 government debt above EUR 200bn (France, Italy, Spain, Belgium, the Netherlands, Austria, Greece, Portugal, Finland, Ireland). All 19: every member but Germany and Bulgaria, each counted from the year it adopted the euro and only when it has the year's yields. Rank correlation: Spearman, ties averaged. Partial: the Spearman partial correlation of spreads with the deficit, holding debt fixed. Rounding is half up.

| File | What it is |
|---|---|
| chart_changes.csv | Lead chart, the ten, 2011–2026: number of members; rank correlation between each member's change in spread from October–November of the year before to October–November of the year and its deficit before interest in the year before; the same with its debt at the end of the year before; and the partial rank correlation with the deficit before interest holding the starting spread fixed. |
| chart_yearly.csv | Second chart, the ten, 2009–2026: number of members; rank correlation of October–November spreads with debt at the end of the year before, with the deficit in the year before and with the deficit before interest; the lowest debt correlation found when any one of the ten is left out. |
| table_ten.csv | The ten's 2025 debt, deficit before interest and deficit, their 2019 and October–November 2026 spreads, the change between them, and their rank by debt and by spread. |
| table_robustness.csv | For each version (the ten on October–November or whole-year spreads, or with a three-year average deficit for the levels; members above EUR 50bn, 250bn or 300bn of debt; all members of the time; the ten leaving out each member in turn): the number of years 2011–2026 in which spreads rank more closely with debt than with the deficit, and the number of years 2019–2026 in which the one-year change ranks positively with the previous year's deficit before interest. |
| table_yearly_all_versions.csv | Every year 2009–2026 for the ten and for all members of the time, October–November and whole-year spreads: members, rank correlations of spreads with debt, deficit and deficit before interest, and the partial correlation with the deficit holding debt fixed. |

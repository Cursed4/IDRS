# Sources: Do remittances cushion a country when its currency falls?

Every raw file comes from the IMF's public data API (SDMX 2.1, `https://api.imf.org/external/sdmx/2.1`, no key), read on 18 December 2026 by `analysis/remittances-and-currency-falls/fetch.py`. `analysis/remittances-and-currency-falls/analyse.py` turns them into the derived files below. The World Bank's API (api.worldbank.org) answered with its firewall's error page on 18 December 2026, so its remittance series are not used.

## Raw files

| File | What it is | Source and address | Read |
|---|---|---|---|
| raw_imf_bop_remittances.csv | Credits of personal transfers (D752_S1W) and compensation of employees (D1), US$, quarterly from 2005 Q1, every reporting economy (columns: IMF country code, indicator, quarter, US$). | IMF, Balance of Payments (BOP, IMF.STA), `.../data/IMF.STA,BOP/.CD_T.D752_S1W+D1.USD.Q?startPeriod=2005&detail=dataonly` | 2026-12-18 |
| raw_imf_er_monthly.csv | Domestic currency per US dollar, monthly average (XDC_USD, PA_RT), from January 2004, economies in the BOP file plus Russia and South Africa (whose currencies the piece compares with). | IMF, Exchange Rates (ER, IMF.STA), `.../data/IMF.STA,ER/.XDC_USD.PA_RT.M?startPeriod=2004-01&detail=dataonly` | 2026-12-18 |
| raw_imf_cpi_quarterly.csv | Consumer price index, all items (CPI._T.IX), quarterly from 2004, economies in the BOP file. | IMF, Consumer Price Index (CPI, IMF.STA), `.../data/IMF.STA,CPI/.CPI._T.IX.Q?startPeriod=2004&detail=dataonly` | 2026-12-18 |
| raw_imf_weo_gdp_usd.csv | GDP in current US$ (NGDPD), annual from 2004, economies in the BOP file, as served on the read date (with projections to 2031); only years to 2025 are used. | IMF, World Economic Outlook (WEO, IMF.RES), `.../data/IMF.RES,WEO/.NGDPD.A?startPeriod=2004&detail=dataonly` | 2026-12-18 |
| raw_imf_weo_russia_growth.csv | Russia's real GDP growth, per cent (NGDP_RPCH), annual from 2004, as served (outturns to 2025 are used). | IMF, World Economic Outlook (WEO, IMF.RES), `.../data/IMF.RES,WEO/RUS.NGDP_RPCH.A?startPeriod=2004&detail=dataonly` | 2026-12-18 |
| raw_imf_cper_premium.csv | Premium of the crypto-based parallel exchange rate over the official rate, per cent (BIT_SHD_PT), monthly, every economy in the dataset (Nigeria: January 2019 to October 2025). An IMF working-paper dataset. | IMF, Crypto-based Parallel Exchange Rates (WPCPER, IMF.STA), `.../data/IMF.STA,WPCPER/..BIT_SHD_PT.M?detail=dataonly` | 2026-12-18 |
| raw_imf_country_names.csv | Names for the IMF's country codes (code list CL_COUNTRY). | IMF, BOP data structure, `.../dataflow/IMF.STA/BOP/latest?references=descendants` | 2026-12-18 |

Notes:
- The BOP file includes the euro area as a whole (code G163); the script leaves it out, as an aggregate.
- Remittances are personal transfers plus compensation of employees received; a quarter needs personal transfers, and compensation of employees is added where reported (Egypt reports none).
- A quarter's exchange rate is the average of its three monthly averages. The exchange-rate file holds one month after the read date (Zimbabwe, 2027-M03), which the script ignores.

## Derived files (written by `analysis/remittances-and-currency-falls/analyse.py`)

A sharp fall is the first quarter in which a currency's dollar value is at least 20% below its value four quarters earlier; another fall in the same country needs eight quarters without one first. The sample keeps falls from 2006 Q1 in economies whose remittances were at least 2% of GDP in the year before the fall's year, with data for the year from the fall and the two-year window (the four quarters just before the fall have data for 44 of the 46; the lead chart's year before the slide, for 40). Changes compare four-quarter sums: the year after (the fall's quarter and the three after it) against the four quarters before it; over two years, the four quarters a year later against the same base. The gap is the country's change less the median change of every other economy with data over the same quarters.

| File | What it is |
|---|---|
| chart_lead_groups.csv | The lead chart: the median gap, percentage points, in the year before the slide (the four quarters ending five quarters before the fall against the four before those; 28 and 12 falls with data), the year after and over two years, for the 34 falls outside the former Soviet economies and the 12 inside them (Armenia, Azerbaijan, Belarus, Georgia, Kyrgyzstan, Moldova, Tajikistan, Ukraine, Uzbekistan). |
| chart_rouble.csv | Remittances received by the nine former Soviet economies, US dollars, four-quarter sums, index four quarters to 2013 Q4 = 100; the rouble's dollar value, four-quarter average of quarterly average rates, index 2013 = 100. Quarterly, 2007 Q4 to 2025 Q4 (the last quarter with all nine reporting). |
| table_rouble_record.csv | Every quarter in which the rouble's four-quarter average dollar value was 15% or more below its value four quarters earlier: the rouble's change, the nine economies' combined remittance change over the same four quarters, the median change of every other economy, and the gap. |
| table_rouble_years.csv | For each year 2008 to 2025 (four quarters to the fourth quarter): the nine former Soviet economies' combined remittance growth less the median of every other economy, in log points; the log change in the rouble's four-quarter average dollar value; Russia's real GDP growth. The page regresses the first on the second, and on both the second and third (ordinary least squares with a constant). |
| table_timing.csv | The median gap and the number of falls followed by faster growth than elsewhere, for all 46 falls and the 34 outside the former Soviet economies, in five windows: the fall's quarter and the three after against the four before; the after-window moved one and two quarters later (same base); the four quarters after the fall's quarter against the four ending with it; the four quarters a year after the fall against the four before it. |
| table_panel_caps.csv | Panel estimates (see below) with years left out when the currency's four-quarter average dollar value moved by more than 18%, 39% or 50% (log change 0.2, 0.5, 0.7) in the same or the previous year, and with none left out: per cent change in remittance dollars for a 10% fall, same year, next year and the two together, with standard errors. |
| chart_lead_distribution.csv | Kept from the first draft, not on the page: number of the 46 falls by gap, percentage points, in the year after and over two years. |
| chart_medians.csv | Kept from the first draft, not on the page. Median change in remittances, per cent: the countries whose currency fell, and the median over those cases of the other economies' median, in the year before the fall (the four quarters before it against the four before those), the year after and over two years. |
| chart_egypt.csv | Figures quoted in the text. Egypt: personal transfers received, US$ billion a quarter, and the official rate, pounds per dollar (quarterly average), 2015 Q1 to 2026 Q2. |
| chart_nigeria.csv | Figures quoted in the text. Nigeria: remittances received, US$ billion a quarter, and the quarterly average of the monthly parallel premium, per cent (blank where a month is missing), 2019 Q1 to 2026 Q2. |
| table_events.csv | Every fall in the sample: country, quarter, fall, remittances as % of GDP in the year before, the change in the year after, the other economies' median, the gap in the year after and over two years, the change in purchasing power (remittances times the exchange rate over the consumer price index; blank without price data), and whether the fall lies in 2008 Q4–2009 Q4 or 2014 Q3–2016 Q1. |
| table_robustness.csv | The median gap and the number of cases that grew faster than others, in the year after and over two years, for falls of at least 15%, 20%, 25% and 30% and remittances of at least 1%, 2% and 5% of GDP. |

Panel estimates: yearly changes (four quarters to each fourth quarter, 2006 to 2025) in economies whose remittances were at least 2% of GDP the year before, outside the former Soviet economies; log change in remittance dollars on the log change in the home currency's dollar value (four-quarter average against the four-quarter average a year earlier) in the same year and the year before, country and year effects removed by repeated demeaning, standard errors clustered by country with a small-sample factor G/(G − 1). Coefficients are turned into the per cent change for a 10% fall (exp(b × ln 0.9) − 1). The page's main estimates leave out years in which either currency change exceeded 0.5 in log terms (more than 39%). Earlier drafts also used the change from one fourth quarter to the next (values pan_*, cap_* in values.json). The former Soviet panel regresses the same yearly change on the home currency's and the rouble's log changes (fourth quarter to fourth quarter), with country effects only.

The rouble record and chart use the rouble's four-quarter average dollar value (the inverse of the average of four quarterly average rates) against the same a year earlier.

## Other source

| Item | Source and address | Read |
|---|---|---|
| Date of Egypt's exchange-rate unification (6 March 2024): "Started with unification of the exchange rate between the official and parallel markets." | IMF, Press Release No. 24/69, 6 March 2024 (the number as printed on the page; the address says pr-2459), `https://www.imf.org/en/news/articles/2024/03/06/pr-2459-egypt-staff-and-authorities-reach-agreement-on-reviews-under-the-eff-arrangement` (the Central Bank of Egypt's own release of the same day says the rate will be "determined by market forces"; its site did not serve the page to the shell). | 2026-12-18 |

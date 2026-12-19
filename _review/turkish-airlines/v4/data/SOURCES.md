# Sources: Turkish Airlines

All files fetched 19 December 2026 by `analysis/turkish-airlines/fetch.py`, read by `analysis/turkish-airlines/extract.py` (raw files below) and turned into chart files and page figures by `analysis/turkish-airlines/analyse.py`. Company figures are US dollars, IFRS, fiscal years ending 31 December. Turkish Airlines' investor relations site: https://investor.turkishairlines.com

| File | What it holds | Source |
|---|---|---|
| raw_year_end_reports.csv | Revenue, fuel, personnel and total operating expenses (note "Expenses by nature") and the average number of employees (note 1), 2012 to 2025 | Consolidated financial statements in US dollars for the years ended 31 December 2014 to 2025 (`/documents/financial-results/31_12_<year>_eng_usd.pdf` and similar; addresses in fetch.py). Each year comes from its own statements; 2012 and 2013 from the comparatives in the 2014 statements. The column `restated_personnel_next_report` gives the next year's comparative where it exists (none differ). The 2018 average headcount is 33,034 in the 2018 statements and 33,347 in the 2019 statements' comparative; analyse.py uses the restated 33,347 (column `restated_avg_employees_next_report`), the same latest-statements rule as for operating cash flow. No other headcount or personnel figure differs. |
| raw_nine_months.csv | The same items for the nine months to 30 September 2025 and 2026 | Interim consolidated financial statements to 30 September 2026 (note 17, note 1); revenue from the historical financials workbook |
| historical_financials.csv | Every figure of the company's "Historical Financials Summary" workbook, 2022 to 9M 2026, long format | `/documents/thyao-historical-financials_2022-3q26_vpub.xlsx`. The workbook says its figures are not reviewed by the auditor; those used on the page (revenue, net operating profit, profit, net debt, seat-km) agree with the statements where both exist. |
| raw_traffic_ask.csv | Available seat-kilometres by year (sum of months) | Monthly traffic workbooks: `/documents/turkish-airlines-traffic-december-2022.xlsx`, `/documents/trafik/turkish-airlines-traffic-december_2023.xlsx`, `/documents/turkish-airlines-traffic-december_2024.xlsx`, `/documents/trafik/turkish-airlines-traffic-dec_2025.xlsx`, `/documents/trafik/turkish-airlines-traffic-november_2026.xlsx` |
| raw_passengers_2025.csv | Passengers and international-to-international transfer passengers, 2025 | Traffic workbook December 2025 |
| macro_monthly.csv | Lira per US dollar (monthly average), consumer price indices for Türkiye and the United States | IMF SDMX API: `IMF.STA,ER/TUR.XDC_USD.PA_RT.M` and `IMF.STA,CPI/TUR+USA.CPI._T.IX.M`. The US index has no October 2025 value; the 2025 US average uses eleven months. Exchange rates run to September 2026. |
| market_value.csv | Closing price of THYAO on 18 December 2026, shares in issue, dollar rate | Borsa Istanbul equity market daily bulletin `https://www.borsaistanbul.com/data/thb/2026/12/thb202612181.zip` (column KAPANIS FIYATI); shares: issued capital of TL 1,380,000,000 at TL 1 a share (interim statements); Central Bank of the Republic of Türkiye, indicative US dollar buying rate published 18 December 2026 (`https://www.tcmb.gov.tr/kurlar/202612/18122026.xml`). Market value = price × shares in issue, including repurchased shares not cancelled (0.55% of capital at 30 September 2026, interim statements). |
| peers_exfuel_cask.csv | Ex-fuel cost per seat-km, 2019 and latest twelve months, six airlines, with changes in capacity, aircraft and staff | Typed from slide 16 of Turkish Airlines' investor presentation 3Q 2026 (`/documents/ir-presentation-3q26.pdf`). Compiled by the company from the airlines' reports; not recomputed here. |
| facts_investor_presentation.csv | Fleet, destinations, AJet aircraft | Same presentation, slides as listed in the file |
| raw_cash_flow.csv | Net cash from operating activities, 2019 to 2025 (each year from the latest statements reporting it; 2024 was restated in the 2025 statements) and 9M 2025, 9M 2026 | Statements of cash flows in the US$ statements |
| raw_cash_flow_first_reported.csv | Net cash from operating activities for 2024 as first reported (3,840; restated to 4,484 in the 2025 statements) | 2024 US$ statements, statement of cash flows. The company's workbook computes its 2024 free cash flow from the first-reported figure. |
| raw_fx_sensitivity_2025.csv | Effect on pre-tax profit and equity of a 10% rise or fall of the lira, euro, yen, Swiss franc and other currencies against the dollar, on monetary items at 31 December 2025 | 2025 US$ statements (`/documents/raporlar/final-31_12_2025-usd-ifrs-rapor_mzasiz.pdf`), note 34 (b.4.1), page 86 |
| raw_2021_extra.csv | Operating profit before investment activities, 2021 and 2022 | 2022 US$ statements |
| facts_earnings_call.csv | Statements from the 3Q 2026 earnings call | `/documents/presentations/thyao-3q26-earnings-call-transcript.pdf` (call of 4 November 2026); each row carries the phrase, which extract.py checks is in the transcript |

## Files computed by analyse.py

| File | What it holds |
|---|---|
| chart_lead.csv | Contributions to the change in pay as a share of revenue, 2022 to 2025 (log points): the lira's real rate, US prices, real lira pay, staff per seat-km, revenue per seat-km (the split for 2019 to 2022 is in the page's table) |
| chart_lag.csv | For 2013–2019, 2023–2025 and 9M 2026: the change in the lira's real rate in the year before, and the change in real lira pay per employee (log points) |
| table_out_of_sample.csv | The 2013–19 pattern (real lira pay change on the previous year's real-rate change) applied to 2020–2025 and 9M 2026, with the outturns |
| chart_yearly_changes.csv | Yearly changes (log points) in the lira's real rate, US prices, real lira pay per employee and dollar pay per employee (dollar = the other three) |
| chart_shares.csv | Pay and fuel as shares of revenue, and the operating margin, 2012 to 2025 |
| chart_bridge.csv | Changes in cost shares and margin, 2022 to 2025 and 9M 2025 to 9M 2026 |
| chart_peers.csv | The peer comparison with percentage changes |
| chart_mix_2025.csv, table_regions_2025.csv | Revenue by type and by region, 2025 |
| chart_spark.csv | Pay as a share of revenue (home-page sparkline) |

## Method

- **Pay** is the "Personnel" line of expenses by nature (all personnel costs in cost of sales, marketing and administration). **Pay per employee** divides it by the average number of employees the statements report. **Operating expenses** are the total of expenses by nature; **operating margin** is revenue less operating expenses over revenue (the company's "net operating profit"; it excludes other operating income and expense, investment income and the share of joint ventures).
- **The lira's real exchange rate against the dollar** = (Turkish CPI ÷ US CPI) ÷ lira per dollar, each a yearly (or nine-month) average of monthly values. A rise is a dearer lira.
- Changes are in log points (100 × natural log of the ratio). Dollar pay per employee = real lira pay × real exchange rate × US prices, so its log change splits exactly into those three parts; real lira pay is the remainder after the other two.
- **Real lira pay per employee** = dollar pay per employee × lira per dollar ÷ Turkish CPI; equivalently dollar pay ÷ (real rate × US CPI). Averages use the months in which all three monthly series exist (eleven in 2025: the IMF US CPI has no October 2025 value; nine for the January–September comparisons).
- **The claim's statistics**: least-squares fits on the ten non-pandemic years 2013–2019 and 2023–2025. Real lira pay change on the same year's real-rate change: slope 0.05 (standard error 0.14; 95% interval with t(8) = 2.306: −0.27 to 0.37); mean change +2.7, standard deviation 3.6. Pay held in dollars implies a slope of −1.
- **The lag** (2013–2019; the first lag is 2012's real change, from 2011 and 2012 IMF averages): constant −0.6, slope −0.39 (0.10), residual standard deviation 1.6; same-year only −0.05 (0.22); both together: same year −0.03 (0.13), year before −0.39 (0.12). Leave-one-out slopes −0.47 to −0.32; converting lira pay at the harmonic mean of monthly rates −0.47 (0.15); on the ten years −0.22 (0.12). Out of sample (table_out_of_sample.csv): sums for 2024, 2025 and 9M 2026 from the rounded values shown: lags 22.4, pattern −10.7, outturn +10.2.
- **Rivals to the lag**: indexation in January to the previous December-on-December Turkish CPI change, less this year's yearly-average inflation (real gain if inflation falls): alone, slope 0.39 (0.44); with the lag, −0.17 (0.31) and lag −0.43 (0.13). Profit-sharing: real lira pay on last year's net operating margin, slope 0.39 (0.25); predictions for 2024, 2025 and 2026 (margins of 2023–2025) sum to +11.1. Separate slopes on lagged falls and rises (ten years): −0.24 (0.19) and −0.17 (0.37).
- **Pay as a share of revenue** = (dollar pay per employee) × (average employees ÷ seat-km) ÷ (revenue ÷ seat-km); its log change splits exactly into the real rate, US prices, real lira pay, staff per seat-km and (minus) revenue per seat-km.
- **The test** for 2026: half way between no response (the ten-year mean, +2.7) and pay held in dollars (real lira pay falls by the real rise plus US inflation: −10.5 on the first nine months) = −3.9; computed from the rounded values shown. Each forecast is 1.8 standard deviations (3.6) from the line.
- **Lira exposure** (facts_investor_presentation.csv): the company's 9M 2026 split of expenses and revenue by currency applied to the interim statements' operating expenses and revenue; lira pay as a share of lira costs is personnel expenses over that amount.
- The 10% sensitivity uses a slope of 1 (no same-year response of real lira pay): 10% of the 2025 pay bill.
- Typed presentation facts are checked by extract.py to appear on the PDF page named in the file.
- The nine months of 2026 were not used in any fit.
- **Personnel cost per seat-km** = pay ÷ available seat-km (traffic workbooks).

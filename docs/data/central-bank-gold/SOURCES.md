# Sources: Have central banks really been buying more gold since 2022?

Every raw file except `ext_wgc_estimates.csv` comes from the IMF's public data API (SDMX 2.1, `https://api.imf.org/external/sdmx/2.1`, no key), read on 18 December 2026 by `analysis/central-bank-gold/fetch.py`. `analysis/central-bank-gold/analyse.py` turns them into the derived files below.

## Raw files

| File | What it is | Source and address | Read |
|---|---|---|---|
| raw_imf_il_gold_ounces.csv | Gold reserves by volume, fine troy ounces, monthly from January 2005, for every economy, central bank and IMF country group in the dataset (columns: IMF country code, period, ounces). Series RGV_REVS, unit FTO. | IMF, International Liquidity (IL, IMF.STA), `.../data/IMF.STA,IL/.RGV_REVS.FTO.M?startPeriod=2005-01&detail=dataonly` | 2026-12-18 |
| raw_imf_il_reserve_values.csv | Gold reserves at market value (RGOLDMV_REVS, SDR) and total reserves with gold at market value (TRGMV_REVS, SDR and US$), monthly from January 2005, for the world (G001), advanced economies (G110) and emerging and developing economies (G200). The page uses the world rows for gold's share of reserves, December 2021 and September 2026. | IMF, International Liquidity, `.../data/IMF.STA,IL/.<INDICATOR>.<UNIT>.M?startPeriod=2005-01&detail=dataonly` | 2026-12-18 |
| raw_imf_pcps_gold_price.csv | Gold price, US$ per troy ounce, monthly average, from January 2005. | IMF, Primary Commodity Prices (PCPS, IMF.RES), series G001.PGOLD.USD.M | 2026-12-18 |
| raw_imf_country_names.csv | Names for the IMF's country codes (code list CL_IL_COUNTRY). | IMF, IL data structure, `.../dataflow/IMF.STA/IL/latest?references=descendants` | 2026-12-18 |
| ext_wgc_estimates.csv | Industry estimates of central banks’ net gold purchases, which add an estimate of unreported buying to reported changes: 1,082 tonnes in 2022 and 1,037 tonnes in 2023 (2023 press release: 1,037t, "down just 45t" on 2022), 1,092.4 tonnes in 2024 and 863.3 tonnes in 2025 ("central banks and other institutions"), and an average of 473 tonnes a year in 2010–21. Typed from the documents; not a primary source, used only to compare with the reported figures. | World Gold Council, Gold Demand Trends Full Year 2025: executive summary (demand table), `https://www.gold.org/download/file/20432/GDT-Full-Year-2025-Exec-Summary.pdf`; central banks chapter (text beside chart 12, which also reports Poland's share target raised from 20% to 30% in October 2025 and the 700-tonne goal in January), `https://www.gold.org/sites/default/files/downloads/2026-01/GDT-Full-Year-2025-Central-Banks.pdf`; Full Year 2023 press release, `https://www.gold.org/download/file/18440/press-release-gold-demand-trends-FY-2023.pdf` | 2026-12-18 |

Notes:
- Tonnes are fine troy ounces divided by 32,150.7466.
- The IMF and the BIS are left out of every sum (they are not central banks). The European Central Bank (code EZB) and the BCEAO (BCE) are in.
- Reporting is uneven at the end of the data: 121 central banks reported both December 2024 and December 2025; 98 reported both December 2025 and September 2026. Russia's latest month is November 2025, Kyrgyzstan's June 2026, Uzbekistan's July 2026, Iraq's August 2026.
- Poland's figures agree with Narodowy Bank Polski's own: 550.2 tonnes at the end of 2025, 102.0 tonnes added in 2025 (NBP, financial statement for 2025, as listed by a web search on 18 December 2026). NBP's pages answered the shell and the page reader with a bot check on 18 December 2026, so the decision to raise holdings to 700 tonnes is cited from the title of NBP's announcement (`https://nbp.pl/prof-adam-glapinski-prezes-nbp-narodowy-bank-polski-podjal-decyzje-o-dalszym-zwiekszeniu-rezerw-zlota-do-poziomu-700-ton/`) and the World Gold Council's central banks chapter, which dates it to January 2026.

## Derived files (written by `analysis/central-bank-gold/analyse.py`)

A quarter's purchases are the change in holdings between quarter-end months, summed over the central banks that report both months; a year's purchases are the sum of its four quarters. Purchases are net of sales. "The others" means every reporter except China, Turkey and Russia.

| File | What it is |
|---|---|
| chart_china_by_premium.csv | The lead chart. China's average monthly net purchases, tonnes, in its three buying runs (July 2015–October 2016, December 2018–September 2019, November 2022–October 2026; 74 months), in three groups of months by gold's premium in the month before (the IMF monthly price over its average in the twelve months to then, less 1): 5% or less, over 5% to 15%, over 15%; with the number of months. A run runs from a first purchase to the last before a gap of more than six months. |
| chart_china_monthly.csv | China's net purchases each month, tonnes, July 2015 to October 2026, with gold's premium in the month before, %, and whether the month is inside a run (1) or not (0). |
| chart_premium.csv | Gold's premium for each month's purchases (the month before's price over its twelve-month average, less 1), %, July 2015 to December 2026 (November and December 2026 use the October and November prices), with the run flag. |
| table_reported_vs_estimate.csv | Reported net purchases (all reporters but the IMF and the BIS) against the World Gold Council's estimate, tonnes a year: 2010–21 average, 2022, 2023, 2024, 2025, and the ratio. |
| chart_top_buyers.csv | The twelve largest changes in holdings from December 2021 to each reporter's latest month, tonnes. |
| table_quarters.csv | Every quarter from 2010 Q1 to 2026 Q3: average gold price, its % change from the previous quarter, and purchases in tonnes by China, Turkey, Russia, Poland, Kazakhstan and Uzbekistan together, and all other reporters (`others_t`, as the fold-out's "Others"); these six add up to `all_t`; and the number of reporters. |
| chart_reported_by_year.csv | Reported net purchases by year (sums of quarters), 2010 to 2025: all reporters, then China, Turkey, Russia, Poland, Kazakhstan and Uzbekistan together, and all other reporters, tonnes; the six groups add up to the total. |
| table_change_by_reporter.csv | Every reporter with holdings in December 2021 and a report in 2025 or 2026: holdings in December 2021 and in its latest month, and the change, tonnes. |
| table_china_test_record.csv | The disproof test's past record, overlapping spans inside runs: every six months with gold's premium at 5% or less in each month (China's average monthly purchases against the 12-tonne line), and every three months with the premium over 10% in each month (against the 10-tonne line). |

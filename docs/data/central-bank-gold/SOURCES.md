# Sources: Why have central banks been buying so much gold since 2022?

Every raw file except `ext_wgc_estimates.csv` comes from the IMF's public data API (SDMX 2.1, `https://api.imf.org/external/sdmx/2.1`, no key), read on 18 December 2026 by `analysis/central-bank-gold/fetch.py`. `analysis/central-bank-gold/analyse.py` turns them into the derived files below.

## Raw files

| File | What it is | Source and address | Read |
|---|---|---|---|
| raw_imf_il_gold_ounces.csv | Gold reserves by volume, fine troy ounces, monthly from January 2005, for every economy, central bank and IMF country group in the dataset (columns: IMF country code, period, ounces). Series RGV_REVS, unit FTO. | IMF, International Liquidity (IL, IMF.STA), `.../data/IMF.STA,IL/.RGV_REVS.FTO.M?startPeriod=2005-01&detail=dataonly` | 2026-12-18 |
| raw_imf_il_reserve_values.csv | Gold reserves at market value (RGOLDMV_REVS, SDR) and total reserves with gold at market value (TRGMV_REVS, SDR and US$), monthly from January 2005, for the world (G001), advanced economies (G110) and emerging and developing economies (G200). The page uses the world rows. | IMF, International Liquidity, `.../data/IMF.STA,IL/.<INDICATOR>.<UNIT>.M?startPeriod=2005-01&detail=dataonly` | 2026-12-18 |
| raw_imf_pcps_gold_price.csv | Gold price, US$ per troy ounce, monthly average, from January 2005. | IMF, Primary Commodity Prices (PCPS, IMF.RES), series G001.PGOLD.USD.M | 2026-12-18 |
| raw_imf_cofer.csv | Currency composition of official foreign-exchange reserves, world, quarterly from 2010: allocated reserves by currency (AFXRA) in US$ (NV_USD) and as shares of allocated reserves (SHRO_PT), and total reserves (TFXRA). Renminbi shares begin in 2016 Q4. | IMF, COFER (IMF.STA), `.../data/IMF.STA,COFER/all?startPeriod=2010&detail=dataonly` | 2026-12-18 |
| raw_imf_country_names.csv | Names for the IMF's country codes (code list CL_IL_COUNTRY). | IMF, IL data structure, `.../dataflow/IMF.STA/IL/latest?references=descendants` | 2026-12-18 |
| ext_wgc_estimates.csv | Industry estimates of central banks’ net gold purchases, which add an estimate of unreported buying to reported changes: 1,092.4 tonnes in 2024 and 863.3 tonnes in 2025 ("central banks and other institutions"), and an average of 473 tonnes a year in 2010–21. Typed from the documents; not a primary source, used only to compare with the reported figures. | World Gold Council, Gold Demand Trends Full Year 2025: executive summary (demand table), `https://www.gold.org/download/file/20432/GDT-Full-Year-2025-Exec-Summary.pdf`; central banks chapter (text beside chart 12), `https://www.gold.org/sites/default/files/downloads/2026-01/GDT-Full-Year-2025-Central-Banks.pdf` | 2026-12-18 |

Notes:
- Tonnes are fine troy ounces divided by 32,150.7466.
- The IMF and the BIS are left out of every sum (they are not central banks). The European Central Bank (code EZB) and the BCEAO (BCE) are in.
- Reporting is uneven at the end of the data: 121 central banks reported both December 2024 and December 2025; 98 reported both December 2025 and September 2026. Russia's latest month is November 2025, Uzbekistan's July 2026, Iraq's August 2026.
- Poland's figures agree with Narodowy Bank Polski's own: 550.2 tonnes at the end of 2025, 102.0 tonnes added in 2025 (NBP, financial statement for 2025, as listed by a web search on 18 December 2026). NBP's pages answered the shell and the page reader with a bot check on 18 December 2026, so the decision to raise holdings to 700 tonnes is cited from the title of NBP's announcement (`https://nbp.pl/prof-adam-glapinski-prezes-nbp-narodowy-bank-polski-podjal-decyzje-o-dalszym-zwiekszeniu-rezerw-zlota-do-poziomu-700-ton/`) and the World Gold Council's central banks chapter, which dates it to January 2026.

## Derived files (written by `analysis/central-bank-gold/analyse.py`)

A purchase over a period is the change in holdings from the last month of the previous period to the last month of this one, summed over the central banks that report both months. Purchases are net of sales. "The rest" or "the others" means every reporter except China, Turkey and Russia.

| File | What it is |
|---|---|
| chart_buyers_by_year.csv | The lead chart. Reported net purchases, tonnes, by China, Turkey, the others and all reporters, 2019 to 2025 and January to September 2026, with the year's average gold price (US$ an ounce) and the number of reporters. |
| chart_quarters_by_price.csv | Average quarterly purchases by China and by the others, 2022 Q1 to 2026 Q3, in three groups of quarters by the change in gold's average price from the previous quarter: fell (below 0%), rose 0–10%, rose more than 10%. |
| chart_top_buyers.csv | The twelve largest changes in holdings from December 2021 to each reporter's latest month, tonnes. |
| chart_gold_share.csv | Gold at market value as a share of total reserves (gold at market value), world (IMF group G001), %, December 2005 to December 2025 and September 2026. Both values in SDR. |
| table_quarters.csv | Every quarter from 2010 Q1 to 2026 Q3: average gold price, its change from the previous quarter (%), purchases by China, Turkey, Poland, the others (Poland included) and all reporters, tonnes, and the number of reporters. |
| table_reported_by_year.csv | Reported net purchases by year, 2010 to 2025: all reporters, Russia, China, Turkey and the others, tonnes, with the number of reporters and the average gold price. |
| table_change_by_reporter.csv | Every reporter with holdings in December 2021 and a report in 2025 or 2026: holdings in December 2021 and in its latest month, and the change, tonnes. |
| table_test_record.csv | The disproof test's past record: three-quarter averages of the others' purchases less Poland's, tonnes a quarter, for each three quarters ending 2022 Q3 to 2026 Q3, with the test's lines (a third and double of the 2025 average, rounded). |
| table_cofer_shares.csv | Shares of the US dollar, the euro and the renminbi in allocated foreign-exchange reserves, world, %, quarterly from 2016 Q4. |

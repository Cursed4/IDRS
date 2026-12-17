# Sources: ASML company deep dive

All documents were fetched on 17 December 2026. ASML figures are US GAAP, in euros, for fiscal years ending 31 December.

## Where the documents came from

ASML's investor website (investor.asml.com) and the US Securities and Exchange Commission's filing system (sec.gov) refuse automated requests (HTTP 403), and nothing was taken from them. The same documents were fetched from two other official places:

- **Euronext's regulated-news archive.** ASML is listed on Euronext Amsterdam, which republishes the company's results press releases with the "Financial statements US GAAP" PDF attached. Release list: https://live.euronext.com/en/listview/company-press-release/NL0010273215 . Each release is at `https://live.euronext.com/ajax/node/company-press-release/<id>`; the ids are in `analysis/asml/fetch.py`.
- **ASML's own document host**, ourbrand.asml.com, for the results presentations and annual report sections (addresses below).

Canon's and Nikon's figures come from their own investor pages.

## How each raw file was made

`analysis/asml/fetch.py` downloads the documents and writes five of the raw files by reading the text of the PDFs with `pdftotext`. Five more were typed from the same documents, because the figures sit in chart images or in sentences; each typed file is checked by sums in `analysis/asml/analyse.py` (the script stops if a check fails).

| File | What it is | Document(s) | How made | Check |
|---|---|---|---|---|
| raw_asml_quarterly.csv | Quarterly sales, costs, income, earnings per share, gross margin, machines sold, net bookings (to Q4 2025; not published for 2026), employees, cash flow and balance sheet items, Q4 2022 to Q3 2026, € million | ASML "Financial statements US GAAP", twelve releases Q4 2023 to Q3 2026 (Euronext); each has a five-quarter summary, and the latest release that covers a quarter is used | Parsed by script | Quarters add to the annual totals for 2023, 2024 and 2025 (sales, system sales, machines, operating cash flow; bookings to within €1m: the quarters of FY2023 add to 20,040 and the January 2026 table prints 20,041; those of FY2025 add to 28,034 against 28,035) |
| raw_asml_annual.csv | Five-year tables: sales, gross profit and margin, R&D, SG&A, income from operations, net income, earnings per share, machines sold, net bookings; cash flow and balance sheet to FY2024 | ASML press conference presentation, 28 Jan 2026, page 27: https://ourbrand.asml.com/m/e333f07a490e187a/original/2026_01_28-Presentation-ASML-Press-Conference-Q4FY2025.pdf ; ASML investor presentation, 29 Jan 2025, pages 19, 21, 23: https://ourbrand.asml.com/m/62a213cac2117ee6/original/2025_01_29-Presentation-Investor-Relations-Q4-FY-2024.pdf | Parsed by script (the later presentation overrides the earlier where both give a year) | Against the quarterly file, as above |
| raw_asml_enduse.csv | Net sales by end use (logic machines, memory machines, Installed Base Management), FY2021 to FY2025, € million | Press conference presentation, 28 Jan 2026, page 26 (bar chart with printed values) | Read from the chart image and typed | The three parts add exactly to the total printed on the chart and to the five-year table, every year; machines add to net system sales in the statements |
| raw_asml_breakdown.csv | Net system sales by class of machine, end use and region (whole percentages) and machines sold by class, FY2023 to FY2025 | Press conference presentation, 28 Jan 2026, page 25 (FY2025, FY2024); investor presentation, 29 Jan 2025, page 11 (FY2024, FY2023) | Read from the chart images and typed | Machines by class add to the total in the five-year table; percentages add to 100 within rounding; FY2024 is identical in the two presentations |
| raw_asml_concentration.csv | Share of total net sales by customers in China, Taiwan and South Korea; sales to the largest customer and its share; share of the two largest customers | ASML Annual Report 2025 (US GAAP), strategic report section, PDF pages 66 to 67: https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf ; ASML Annual Report 2024 (US GAAP), strategic report section, PDF pages 68 and 72: https://ourbrand.asml.com/m/5f0bf644f7e26c9a/original/2024-Strategic-report-section.pdf | Typed from sentences in the risk section (the page of each figure is in the file) | Sales to the largest customer divided by total net sales reproduces the printed share |
| raw_asml_other.csv | Backlog, EUV and DUV system sales and machines, guidance for 2026 at each of four dates, the 2030 range and the date of the next update, stated capacity, the buy-back programme, the sales bridge for FY2025, and the Canon and Nikon segment figures and exchange rates | Named row by row in the file, with page or place. Press releases are those of 24 Jan 2024, 28 Jan, 15 Apr, 15 Jul and 14 Oct 2026 (Euronext). The sales bridge is the chart on PDF page 7 (report page 55) of https://ourbrand.asml.com/m/419103cb23dfeaa4/original/asml-2025-annual-report-financial-performance-section.pdf | Typed | EUV and DUV machines add to the class counts; the bridge adds to the change in net sales; full-year guidance less nine months of sales equals the fourth-quarter guidance |
| raw_canon_units.csv | Canon semiconductor lithography machines sold (KrF, i-line), FY2021 to FY2025 (calendar years) | Canon results presentation material, FY2022 to FY2025: https://global.canon/en/ir/conference/pdf/conf2025e.pdf (and conf2024e.pdf, conf2023e.pdf, conf2022e.pdf), table "Lithography Equipment (Units)" | Typed | KrF and i-line add to the printed total |
| raw_nikon_units.csv | Nikon semiconductor lithography machines sold by class, years to March 2022 to March 2026, including refurbished machines | Nikon "Consolidated Financial and Business Data" for each year, section 6: https://www.nikon.com/content/dam/web-assets/nikoncom/company/local/global/en/ir/ir_library/result/pdf/2026/26_4qf_d_e.pdf (and 2025/25_4qf_d_e.pdf, 2024/24_4qf_d_e.pdf, 2023/23_4qf_d_e.pdf, 2022/22_4qf_d_e.pdf) | Parsed by script | Classes add to the total in section 4 of the same document |
| raw_asml_shares_admitted.csv | Shares admitted to trading on Euronext Amsterdam (388,147,751 on 17 December 2026) | "Trading information" block of the Euronext instrument page: https://live.euronext.com/en/ajax/getFactsheetInfoBlock/STOCK/NL0010273215-XAMS/fs_tradinginfo_block | Parsed by script | none |
| raw_asml_share_price.csv | Daily closing price of ASML Holding on Euronext Amsterdam, in euros | Euronext historical price download for NL0010273215-XAMS: https://live.euronext.com/en/product/equities/NL0010273215-XAMS | Downloaded by script | none |

Other figures typed into raw_asml_other.csv from Canon and Nikon: Canon Industrial business unit sales and average euro rate for FY2025 (Canon "FY 2025 Results Supplementary Data", section 1: https://global.canon/en/ir/results/2025/rslt2025-s.pdf); Nikon Precision Equipment revenue and average euro rate for the year to March 2026 (the Nikon document above, sections 1 and 2). Canon's statement on nanoimprint is paraphrased from its FY2025 "Presentation Material and Speech Summary" (https://global.canon/en/ir/conference/pdf/conf2025e-note.pdf, optical equipment page). Canon's statement that its 2025 unit sales were driven largely by back-end (packaging) equipment and equipment for memory chips is from the same page. ASML's first packaging machine (TWINSCAN XT:260) is on pages 17 and 24 of the January 2026 presentation.

## Notes

- Fiscal years differ. Canon's is the calendar year. Nikon's ends on 31 March: in the comparison with ASML's calendar 2025, Nikon's year to March 2026 is used.
- ASML's machine counts are "sales of lithography systems", new and used, and exclude metrology and inspection machines. Nikon's counts include refurbished machines. Canon's table does not say whether used machines are included.
- ASML's "net bookings" are machine orders accepted, including inflation-related adjustments, as defined in its releases. The 2026 quarterly statements do not carry this line.
- The regional split of **system** sales (raw_asml_breakdown.csv, by ship-to location, whole percentages) is a different measure from the regional share of **total** net sales (raw_asml_concentration.csv, one decimal). The piece says which it uses.
- The FY2025 cash flow figures are the sums of the four quarters in raw_asml_quarterly.csv, because the five-year presentation table of cash flows stops at FY2024.
- Market value is the closing price multiplied by the shares admitted to trading, which include shares ASML has bought back and not yet cancelled. The piece also gives the figure on the weighted average number of shares in the third quarter of 2026.

## Derived files (written by `analysis/asml/analyse.py` from the raw files)

- financials_five_years.csv: the five-year table shown in the piece.
- chart_units_2025.csv: machines sold in 2025 by class, ASML against Canon and Nikon.
- chart_older_machines.csv: KrF and i-line machines sold by the three makers, 2023 to 2025, and ASML's share.
- chart_cover_fy2024.csv: change in ASML's sales from FY2023 to FY2024 by ship-to region (regional share of net system sales, a whole percentage, multiplied by net system sales, so each bar is approximate) and for service. The bars add to the change in total net sales.
- chart_sales_by_end_use.csv, chart_orders_and_sales.csv, chart_quarterly.csv, chart_concentration.csv: the data behind the other charts and the concentration figures.

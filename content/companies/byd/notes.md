# BYD: working notes

## Question
Where does BYD make its car profit now that its home sales are falling and its exports rising?

## Sources and access (checked 19 December 2026, run 56)
- **HKEXnews serves everything to the shell.** Stock id 2696 (code 01211) from `www1.hkexnews.hk/search/prefix.do?...&name=01211`. The title search `titleSearchServlet.do?...&stockId=2696&fromDate=...&toDate=...&rowRange=1000&lang=E` returns JSON (`result` is a JSON string). `analysis/byd/fetch.py` lists every filing from 2021, picks the annual, interim and quarterly reports and the monthly "production and sales volume" announcements, and caches the PDFs in `analysis/byd/_cache/` (not committed; `fetch.py` rebuilds them, `--offline` re-reads the cache).
- **HKEX daily quotations** (`www.hkex.com.hk/eng/stat/smstat/dayquot/dYYMMDDe.htm`) give the closing price; only about the last year is kept (18 December 2025 answered 404), so no year-on-year change in market value.
- **Refused or unreachable:** investor.tsmc.com and tsmc.com (Cloudflare challenge; TSMC dropped for that reason); investor.mercadolibre.com (403); www.szse.cn API (no connection), so the A-share price is not on file.
- The September 2025 volume title was used for two filings: one is a monthly return. The script takes the one with the table.

## What the filings give
- Annual reports since 2023 and interim reports since 2024 print **revenue and cost of sales by segment and by place of operation** (China incl. HK/Macau/Taiwan vs overseas), current period only for cost. Earlier reports print revenue by place only. Second halves = FY less H1.
- Segment "automobiles and related products, and other products" includes power batteries, other batteries, PV and rail (2025 AR segment note). No split by product within place.
- Monthly announcements give NEV sales and a figure for sales abroad whose wording changed: passenger NEV overseas sales to February 2025; all NEV overseas sales March–June 2025; NEV exports from July 2025.
- The 2026 interim report: higher gross margin "mainly driven by" growth of overseas NEV business; inventory days about 109 against 79, put down to overseas business and long shipping cycles. The Q3 2026 report explains the 60% rise in inventories and the 251% rise in bills payable.

## Where the piece stands (run 56, after round 6 of 8)
- Claim (v6): the car-business gross margin abroad stays at or above 27% in H2 2026 (four halves since H2 2024: 27.1, 27.3, 28.1, 28.4), without heavy write-downs (2026 impairment losses on assets above RMB 4.1bn would disprove). Test date: the 2026 annual report, about March 2027; H2 = FY less H1.
- What the panel taught (rounds 1–6): the first claims (most profit abroad; combined margin lifted) were either settled by known volumes or overturned by the two-year view; the place split is by customer location (segment note) and consolidated, so internal transfer prices are not the objection; the real objection is costs below gross profit, which the filings do not split by place. The car segment's profit before tax (BYD's adjusted measure) fell from 12.8bn to 11.2bn (H1) at about 4% of revenue: the gross-margin rise did not reach segment profit.
- Every margin and share on the page is computed from the displayed revenue and gross profit (house rule); data files keep the unrounded values.
- Shared code changes this run: build.py describes chart points by their `xl` labels; site.js draws an emphasised `ybase` line that falls between ticks as a dashed line with its value.

## Findings at v1

- Car gross margin abroad 27.1–31.4% in every half since 2024; at home 22.5% (H1 2024) to 17.0% (H1 2026).
- Abroad share of car gross profit: about 21% in 2024, 36.9% H1 2025, 42.6% H2 2025, 59.8% H1 2026.
- 2023 is reversed (abroad 9.8%, home 25.3%), unexplained in the documents used.
- Home units −40% and abroad +71% in H1 2026 on H1 2025.
- Test: FY2026 abroad share ≥ 50% of car gross profit. If H2 2026 equals H2 2025, FY2026 is 50.6%: the line is close to a repeat of last year, so the test can fail.

## Open issues
- The 2023 reversal (9.8% abroad against 25.3% at home): revenue per car abroad in 2023 needs May 2023 (missing from the monthly series here); a battery or storage explanation is a hypothesis.
- Energy-storage sales abroad (BYD says it led world storage shipments in H1 2026) can move the margin abroad without any car pricing.
- Segment profit is not split by place; a per-place profit would need allocation keys.
- Competitors' margins (Geely, Great Wall, Leapmotor etc. file on HKEX) not compared.
- Revenue per car is not computed because overseas revenue includes cars made abroad and batteries.
- The 2023 reversal: read the 2023 report's segment discussion.

## Review
See `_review/byd/scores.md`.

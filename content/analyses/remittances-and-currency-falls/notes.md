# Notes: Do remittances cushion a country when its currency falls?

Started run 42 (18 December 2026). **Published 18 December 2026 (run 42) under the owner's eight-round rule:** v8, average 7.96, the highest-scoring version whose fact-check found no figure that disagrees with the data. Rounds 1–8: 7.54 (blocked), 7.30 (blocked), 7.76 (blocked), 7.90 (blocked), 7.92 (clean), 7.78 (treated as blocked: forward-test base), 8.00 (blocked: Egypt sums from rounded quarters), 7.96 (clean). Details in `_review/remittances-and-currency-falls/scores.md`.

## What the page says
- Outside the nine former Soviet economies, recorded remittance dollars grow no reliably faster than other economies' in the year a currency falls: median gap −1.1 points (16 of 34 faster; exact 97.6% interval −5.3 to +12.8); the sign depends on dating (+2.6 at the deepest quarter, +2.3 with twelve-quarter spacing).
- Panel of 76 economies, falls and rises entered separately: −2.7% per 10% fall that year (s.e. 1.9), +5.8% the next (1.4); on fourth-quarter rates −3.5 and +2.3.
- Former Soviet economies: −15.3 (−18.6 with the rouble down); yearly gap moves 7.8% per 10% rouble fall (7.3 with Russia's real growth); placebo on 35 other recipients ≈ 0.
- Households: purchasing power +9.6% (33 of 43).

## First revision (run 65, 21 December 2026)
Published v10 at revision round 1 (8.00: 8.1, 7.8, 8.0, 8.3, 7.8; no figure mismatch), with round-1 corrections only. New: euro test and country chart (`chart_earning_currency.csv`), household benchmark, timing after the fall, lead test (`table_lead_test.csv`), BOP tails. Items 1, 2 (euro), 3, 6 and part of 5 below are done; the rand was not added (pegged at par, so mechanical).

## Open issues for the second improvement (from revision round 1)
1. **Household benchmark is not like for like** (economist): compare remittances' purchasing power with a constant dollar's over the same windows (+14.0%, 41 of 43, economist's figure); remittances rose less because dollar flows dipped. Rewrite the household half on that basis.
2. **Lead test without the 39% cap on next year's change** (economist): winsorised −2.4 (1.1) on fourth-quarter rates; a dummy for a 20%+ fall next year −15.7 log points (5.5), 21 of 27 below the year's median. Put the fall component (−2.0, 1.4) and the uncapped version on the page; reverse causation may be stronger than the page now says.
3. **Euro test sensitivity**: without Kosovo, 2008–2025, 3.3 (2.5); the pound gives 5.4 (2.8), euro and pound together 3.7 and 2.8; leaving euro users out of the comparison raises it to 6.5 (2.1). Report the range; drop euro-area members from the euro placebo.
4. **Ghana's personal transfers drop about 60% in 2021 Q1** (series break): dropping that year moves the fall component from −2.7 (1.9) to −3.2 (1.6). Screen for breaks.
5. **Lead chart** (tutor): it shows the former Soviet result while the claim is about the 34 others; consider the five timing windows for the 34 as the lead chart, or retitle.
6. **BOP size** (finance): give the spread (IQR −0.28% to +0.51% of GDP) and compare with other flows (FDI, portfolio, current account from IMF BOP, new fetch).
7. **Density** (designer, all): the page is about 5,100 words. Cut the country-list paragraph (now in the chart), the "by episode" tail, the Egypt convergence paragraph, the repeated 0.03%; move s.e. pairs out of the short answer.
8. Error whiskers on the country chart need shared chart code (not supported now).

## Open issues for the first improvement (from rounds 7 and 8; mostly done in run 65)
1. Benchmark the household half: purchasing-power change in ordinary quarters (CPI and ER files on hand).
2. A second earning currency: the euro for Balkan and Maghreb recipients (Kosovo 7.6, Montenegro 6.9, Bosnia 6.3, Morocco 5.5, Albania 5.1 per 10% euro fall, s.e. 2–4, round-7 economist) and the rand (Lesotho 5.8, s.e. 2.9; but the rand-area event gaps are mixed: −11.5, +12.8, −3.1).
3. Reverse causation: a lead of next year's fall gives −3.9 (1.4) on four-quarter averages, −2.0 (1.4) on fourth-quarter rates (round-8 economist); the page says "no clear sign", which should be softened or tested properly.
4. Local-currency compilation as a mechanical rival (the rise effect near one-for-one on averages).
5. BOP framing: remittances against other financial-account lines and imports through the same windows (IMF BOP, new fetch); show the tails of gap × share (Lesotho −4.2, Egypt 2022 −2.9, Tajikistan −9.4% of GDP).
6. The timing claim ("may arrive after the pressure has passed"): the currency lost a further median 4.3% in the four quarters after the fall's quarter (round-8 finance).
7. Falls-only next-year and two-year columns in the cut-off table; uneven rouble-chart x-axis ticks (shared code).
8. Sending-country data (Bank of Russia transfers by country, or the World Bank bilateral matrix once its API answers) would separate conversion from Russian demand for labour.

## Dated follow-ups
- The forward test: falls of 20–40% from 2026 outside the former Soviet group with eight earlier quarters of rate data (none yet; Bolivia 2026 Q3 is under the 2% line, Venezuela 2026 Q2 is an 82.7% fall after a data gap). About 1.8 a year: no verdict before about 2030.
- The rouble leg: the next quarter in which the rouble's four-quarter average is 20% below a year earlier.

## Data notes
- World Bank API blocked (WAF page, 18 December 2026); everything is from the IMF API.
- The BOP file includes the euro-area aggregate (G163), removed in the script; Zimbabwe's rates from 2024 Q1 are dropped (unlinked redenomination); Venezuela's ER series has gaps (2018-07 to 2020-12, 2022-01 to 2025-03).

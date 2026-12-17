# Notes: ASML deep dive

## Question
What kind of risk does ASML carry: a competitor taking its customers, or something else?

## What the first idea was, and what the data did to it
First idea: "ASML dominates lithography." The machine counts say something narrower. By number of machines ASML is 56% of the three makers' sales, and in KrF and i-line its share fell from 53% (2023) to 34% (2025) while Canon's count rose. It is alone only in EUV and, in 2025, immersion. Those two classes are 90% of its system sales, so the narrow monopoly is nearly the whole business. The position taken: the exposure is concentration (customers, economies, export rules), not competition.

## Rival readings tested
1. Growth won from rivals: rejected. Share of contested machines fell 19 points while sales rose 18.5% (FY2023 to FY2025).
2. Growth from charging captive customers more: gross margin moved 2.3 points over FY2021 to FY2025, which does not fit; the 2026 rise to 55.0% (nine months) fits it and also fits ASML's own explanation (upgrades, mix). Reported as not separable.

## Data route
investor.asml.com and sec.gov refuse automated requests. Used Euronext's regulated-news archive (press releases with statements PDFs, January 2024 onwards) and ourbrand.asml.com (presentations, annual report sections). FY2021 and FY2022 come from the five-year tables in the January 2026 presentation. Canon and Nikon from their own investor pages.

## Figures typed by hand (all checked by sums in analyse.py)
- raw_asml_enduse.csv, raw_asml_breakdown.csv: read from chart images (pages 25 and 26 of the January 2026 presentation, page 11 of the January 2025 one).
- raw_asml_concentration.csv, raw_asml_other.csv, raw_canon_units.csv: typed from text.

## Open issues for the next revision
0. The disproof tests are numbered in the strip; never renumber or soften them. Report where each stands at every revision.
1. FY2026 results (due late January 2027) and the FY2026 annual report (about a month later): update the five-year table to FY2022 to FY2026 and run disproof test two (two largest customers below 25% of sales?). Also China, Taiwan and South Korea shares for FY2026.
2. Disproof test one needs Nikon's year to March 2027 (May 2027) and Canon's FY2026 (late January 2027).
3. FY2021 and FY2022 regional and customer shares need the older annual reports, which are only on the refused hosts. If access opens, extend the concentration series back.
4. The hypothesis that part of the 2026 order surge is queue-securing is untested. Possible test once FY2026 backlog is published: backlog against stated capacity.
5. Peers outside lithography (Applied Materials, Lam Research, Tokyo Electron, KLA) are not compared; their investor sites were not all reachable. A margin comparison would strengthen "Position against competitors".
6. The backlog does not reconcile to bookings less system sales (gap €702m in FY2025). Look for ASML's explanation in the full annual report.
7. Market value uses shares admitted to trading (includes repurchased shares not yet cancelled).

## Review
- Round 1 (17 Dec 2026): tutor 7, finance professional 7. About 40 figures redone between them against the source PDFs; one reader-facing mismatch (a share that needed Nikon's counts, which were not shown). Main criticisms: disproof tests too safe; "the only contested part" was false (Nikon sold 11 immersion machines in its year to March 2024); the objection in the strip was not the strongest; contract liabilities misdescribed; orders compared with total sales, not machine sales.
- Round 2: tutor 8, finance professional 8. All round-1 fixes confirmed, nine new figures redone, all matching. Refinements applied after scoring: test 3 uses the larger of two falls (the groups may overlap) and the text says an evenly spread fall counts against the claim; "untested, not confirmed" if tests 3 and 4 never trigger; one base date in the hypothesis paragraph; debt and "top two places" caveats.

## Hard-coded words that depend on the data (check against values.json at each revision)
"nine-tenths" (top_two_share_25 = 90), "Three-quarters / one quarter" (service_share_25 = 25.1), "Four-fifths" (three_25 = 79.6), "a seventh" (top1_fall_24_pct_sales = 14.8), "less than a fifth" (asserted in analyse.py), "nearly four to one" (iline_ratio_25 = 3.9), "Four of the 48" (exe_n_25 = 4), "barely more than half" (asml_unit_share_25 = 56), dates "27 September 2026" and "10 June 2027".

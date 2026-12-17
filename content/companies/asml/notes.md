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

## STATUS: draft, not published. Panel rounds used: 2 of 20 (see _review/asml/scores.md)

The owner's five-reviewer gate (ops/NOTES-FROM-EGE.md) arrived during run 8. v1 scored 7.6 and v2 scored 7.6 on average; the bar is 9.0 with nothing below 8.0. The fact-checker found no figure mismatch in either round, so the numbers are sound. The argument is what holds it back. `piece.md` and `charts.json` in this folder are v2 (plus one wording fix). The next run writes v3 from the plan below and runs round 3.

## Plan for v3 (do this before round 3)

### The claim v3 should make
Two claims were tried and both failed on the same point: a general statement ("concentration makes sales fragile", then "one buyer's retreat is always covered") resting on FY2024 alone. Build v3 on what the data measure in BOTH directions, and give it a test that falls due at the next annual report:

> ASML's sales are set by what its two largest customers spend. They supplied about 86% of FY2025's rise in net sales (everyone else grew 3%), and when the largest cut back in FY2024 machine sales fell. No rival reported a sale in the two classes that bring in 90% of system sales, so competition explains none of it at the top.

- Title idea: "ASML: no rivals at the top, two buyers that set the pace". Do not say "no rival sells" or "no competitor limits": say "no rival REPORTED a sale in its latest year" and scope every competition statement to EUV and immersion.
- Strongest objection to print: FY2024. The largest customer bought at least EUR 4.1bn less and total net sales still rose 2.6%; and ASML says AI demand is now spreading across a broad customer base. Reply with the three offsets, sized, and say they were specific to that year: (a) net system sales FELL 0.8% (21,939 to 21,769); the total rose only because service and field-option sales rose EUR 0.9bn; (b) by end use: logic machines -2.8bn, memory machines +2.6bn (raw_asml_enduse.csv); (c) ASML's Annual Report 2024, strategic section PDF page 33: lower demand from key customers was offset by increased shipments to China "supported by a high backlog built over previous years", after which it expected more normalised sales to China. So the year was covered by an old backlog and the memory cycle. Paraphrase; quote at most that one phrase.
- Dated disproof test (falls due about February 2027, can fail, computable from printed figures): **the FY2026 annual report shows the two largest customers supplying less than half of FY2026's rise in net sales** (they supplied about 86% of FY2025's; compute as printed share x net sales in each year). If so, growth has broadened as ASML says and the claim is wrong. Give the arithmetic of the threshold on the page.
- Second test, for a fall: net sales fall, and the fall in the printed two-largest figure is less than half of it. (Use the printed figure for each year's own two largest; say that the identity may change, and that a change of identity makes the true cut larger: "at least".)
- Competition test: Nikon reports more than 11 immersion machines in a fiscal year (its five-year maximum; it forecasts 3), or any maker reports an EUV machine. Say that makers who publish nothing cannot trip it.
- Drop the backlog-months test or show it on both bases: EUR 38.8bn is 19 months of FY2025 machine sales but only about 14 months of guided FY2026 machine sales, and the implied series is about 32 (end-FY2022: 39.0 - 20.0 + 21.9 = 40.9bn), 21, 20, 19 months while sales rose every year. A euro threshold is better than a ratio whose denominator jumps.
- Rival readings to check explicitly (these are rivals for "what sets sales", so test each against both FY2024 and FY2025): (1) cycles out of phase, logic against memory; (2) a factory-limited seller working through a queue (fits 2026 on ASML's statements, and FY2024's China shipments came from a backlog; does not explain 86%); (3) growth won from rivals (upper bound: about a third of the rise in machine sales, less than a fifth of all sales; say "not the main source", and note ASML's immersion count rose 6 while Nikon's fell 11); (4) pricing: not rejected; sales per EUV machine +28% in a year.
- Where rivals DO sell, say what it cost: KrF and i-line went from about 11% of system sales in FY2023 (about EUR 2.4bn) to about 5% in FY2025 (about EUR 1.2bn), ASML's own breakdown shows -1.1bn in FY2025, and Canon's plus Nikon's KrF and i-line count rose from 214 to 258. ASML's report says DUV competitors "may impact" its sales: check the wording in ar2025_strategic.pdf before using it.

### Things to get right in the text
- "Service" is "net service and field option sales": service AND upgrades. Annual Report 2025, strategic section PDF page 50: NXE:3800E field upgrades shifted a substantial part of EUV system revenue into installed-base revenue. So upgrades are capacity bought by the same few buyers, the EUV machine count and the average per machine understate EUV business, and the "service +0.9bn" bar is partly upgrades. Relabel everywhere ("service and upgrades") and add the caveat once.
- Define any coined word at first use ("cover" was not). Mark as inference anything like "since FY2025 the cover has been a queue".
- Two bases for regions: by customer location, share of total net sales, one decimal (annual report); by ship-to location, share of system sales, whole percentages (presentations). Label the base at every use. FY2024 on the first basis: Taiwan and South Korea about -4.2bn; on the second: about -4.9bn of machines. "Just under half from China" is 2.6 of the 5.6bn of increases, not of the 4.9bn fall: name the denominator.
- "At least EUR 4.1bn" for the largest customer's cut, with the identity caveat at first use.
- Guidance was "raised twice and narrowed upward once" (43-45 to 44-45), not "raised three times".
- The 2030 range dates from the November 2022 investor day and was restated in 2024 (fixed in the draft).
- Net bookings and backlog are ASML's measures, not US GAAP: fix the orders chart sub-line.
- Sales per machine: the 69% rise mixes inspection-machine sales into the numerator (lithography-only FY2025 is about EUR 72.3m, not 74.8m). Either compute lithography-only or drop the figure.
- Free cash flow FY2021 prints as 9,906 (10,847 - 940 = 9,907): add "as ASML prints it" to the table note.
- From the Q3 2026 statements, beside contract liabilities: operating cash flow EUR 11,798m, above the quarter's sales; receivables 9,253m against 3,023m in December.
- Label fiscal years on "36.1% to 29.1%" wherever it appears; "its KrF and i-line count" must read as ASML's.

### Design and length (designer scored 7.0 then 7.4)
- Strip: about 35 words a column (v2 had 43, 47, 75, 68). No bracketed lists of past values in the strip. The tests appear in full once, in The view; the strip carries one or two.
- Lead chart: the eye goes to the rivals' 208 i-line bar, the opposite of the title. Options within the design: make the lead chart the class shares of ASML's system sales (single series, five bars: 48, 42, 2, 4, 1) with the rivals' counts in the labels, or keep units and add a band or annotation over EUV and immersion ("90% of ASML's system sales; rivals reported none"). `bands` exist for line charts; a bar-chart band would need a small addition to site.js. On phones the short labels must match the sub-line ("In brackets" needs brackets; "ArFi" must be spelt out or defined).
- One financial table, not three: sub-header rows inside one table so year columns line up. Needs `colspan` or a styled row in build.py's table renderer (small change), or one table with group names as plain rows.
- "Five years of financials" should hold five years of financials; move "2026 so far" and guidance to their own section or cut to one paragraph. Target about 2,000 words before Sources (v2: about 2,500; 12,500px desktop, 22 phone screens).
- Delete the `### Orders swing; sales have not` heading (it repeats the chart title). Cut "The first version of this argument was...". Move the "refuses automated requests" limit to SOURCES.md. Split paragraphs over about 90 words.
- Cover chart: colour Taiwan AND South Korea as the fallers (needs `highlight` to accept a list in site.js, or order the bars so the two fallers are a separate two-series group); phone labels "+€0.6bn" and "+€0.9bn" touch; drop the unused -€6bn gridline (`ymin`).
- Quarterly chart: mark the year-earlier point the title compares with, or change the title to what is plotted.
- Home card: the blurb should state the position, not repeat the revenue figure.

### Round 3
`sh tools/snapshot.sh companies asml 3 <scratch>`, copy `_review/BRIEF.md` with paths (the source PDFs must be in analysis/asml/_cache/, which is not committed: run `python analysis/asml/fetch.py` first; it downloads the statements, press releases, presentations, annual report sections and the Canon and Nikon documents), five fresh reviewers, record in `_review/asml/scores.md`.

## Review
- Before the owner's gate, two-reviewer rule. Round 1 (17 Dec 2026): tutor 7, finance professional 7. About 40 figures redone between them against the source PDFs; one reader-facing mismatch (a share that needed Nikon's counts, which were not shown). Main criticisms: disproof tests too safe; "the only contested part" was false (Nikon sold 11 immersion machines in its year to March 2024); the objection in the strip was not the strongest; contract liabilities misdescribed; orders compared with total sales, not machine sales.
- Round 2: tutor 8, finance professional 8. All round-1 fixes confirmed, nine new figures redone, all matching. Refinements applied after scoring: test 3 uses the larger of two falls (the groups may overlap) and the text says an evenly spread fall counts against the claim; "untested, not confirmed" if tests 3 and 4 never trigger; one base date in the hypothesis paragraph; debt and "top two places" caveats.

## Hard-coded words that depend on the data (check against values.json at each revision)
"nine-tenths" (top_two_share_25 = 90), "Three-quarters / one quarter" (service_share_25 = 25.1), "Four-fifths" (three_25 = 79.6), "a seventh" (top1_fall_24_pct_sales = 14.8), "less than a fifth" (asserted in analyse.py), "nearly four to one" (iline_ratio_25 = 3.9), "Four of the 48" (exe_n_25 = 4), "barely more than half" (asml_unit_share_25 = 56), dates "27 September 2026" and "10 June 2027".

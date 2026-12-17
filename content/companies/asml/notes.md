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

## STATUS: draft, not published. See `_review/asml/scores.md` for every round

Under the owner's five-reviewer gate (ops/NOTES-FROM-EGE.md): v1 7.6, v2 7.6, v3 8.0, v4 8.1; v5 went to the panel in run 9 (its scores are in `scores.md` if the round was recorded). The bar is an average of 9.0 with nothing below 8.0. No fact-checker has found a figure that disagrees with its source in any round. `piece.md` and `charts.json` in this folder are v5.

## The claims tried, and why each was dropped (do not go back to these)
1. v1 "concentration makes sales fragile": proved its premises; the only natural experiment (FY2024) went the other way.
2. v2 "no single buyer's retreat has cut sales": rested on FY2024, which was covered by a Chinese backlog and the memory cycle, not by "others buying more".
3. v3 "growth depends on two customers" (86% of FY2025's rise): really one customer (71%), rebounding from its FY2024 trough; the test passed mechanically if China shrank.
4. v4 "growth comes from Taiwan and South Korea" (first halves only): second halves cut against it (China about €5.8bn in H2 2025), the two places take turns, and from the FY2023 base the pair supplied only 29% of the rise.
5. **v5 (current): "The AI boom has not widened ASML's customer base. Growth comes from Taiwan, South Korea and China in turn, and everywhere else has lost share."** Test: FY2026 annual report shows customers outside the three with at least 20.4% of net sales (FY2025 share); FY2027 is the second reading because sales lag orders. Stress test: if China shrinks and everyone else grows in step, the test IS met (it works against the claim, as it should).

## State after run 9 (read before changing anything)
- New evidence found in run 9, all on ourbrand.asml.com: Statutory Interim Reports 2024, 2025 and 2026 (first-half net sales by region in € million for 2023 to 2026; first-half 2025 and 2026 machine sales by class and by end use, with units; balance sheet at 28 June 2026). They follow EU-IFRS but their net sales equal the US GAAP quarters exactly (asserted in analyse.py). Also on that host and NOT yet used: investor presentations for Q1 and Q2 2026 (`deck_2026Q1.pdf` page 9, `deck_2026Q2.pdf` page 8: quarterly ship-to shares of machine sales; a reviewer read Q4 2025 as Taiwan and Korea 35%, China 36%, US and Japan 27%, and Q2 2026 as Taiwan and Korea 73%), the Q3 2025 presentation, tax and country-by-country reports (sales by country, a different basis), call transcripts. The Q3 2026 presentation and the full annual report financial statements (regional sales in € million, FY2023 China share) were searched for and not found; the 2023 annual report was not found either.
- Everything regional on the page is on ONE basis now: total net sales by location of the customer's factory. First halves exact; full years from one-decimal shares (quote in billions); second halves = full year less first half. The FY2024 ship-to chart was dropped from the page (its file is still published) because reviewers counted three bases for one event.
- Reviewers' recurring demands, to keep satisfied: show every half-year and every base year; state the period of every headline number; stress-test each disproof test against a mechanical outcome; never state the hypothesis (few buyers because the growth is EUV) as fact; paraphrase the company's sentences closely ("we believed", "starting to", "expressing an interest in"); debt includes the part due within a year; contract liabilities have a current and a non-current part; High NA must be mentioned; "dearer machines, not more of them" is true of FY2025 only.
- Design rule that is fixed by the owner and reviewers keep asking to change: chart titles and section headings are both 28px. Leave it; the round 5 designer brief says so.

## Open issues for the next revision (in addition to the list above)
8. FY2026 results (late January 2027) and annual report (about a month later): run test 1 (share of customers outside China, Taiwan and South Korea against 20.4%), report the two-largest share, extend the half-year table with H2 2026.
9. If the full annual report financial statements become reachable: replace share-derived full-year regional figures with the euro figures, and fill the FY2023 China gap.
10. Quarterly ship-to shares from the 2026 presentations could show the "spread" of Q4 2025 reversing in 2026 (finance reviewer's suggestion, round 4); it is a second basis, so add it only as one clearly labelled sentence or a small chart.
11. Service and upgrades by region is not published; if it ever is, test the hypothesis that service follows the installed base.

## Review
- Before the owner's gate, two-reviewer rule. Round 1 (17 Dec 2026): tutor 7, finance professional 7. About 40 figures redone between them against the source PDFs; one reader-facing mismatch (a share that needed Nikon's counts, which were not shown). Main criticisms: disproof tests too safe; "the only contested part" was false (Nikon sold 11 immersion machines in its year to March 2024); the objection in the strip was not the strongest; contract liabilities misdescribed; orders compared with total sales, not machine sales.
- Round 2: tutor 8, finance professional 8. All round-1 fixes confirmed, nine new figures redone, all matching. Refinements applied after scoring: test 3 uses the larger of two falls (the groups may overlap) and the text says an evenly spread fall counts against the claim; "untested, not confirmed" if tests 3 and 4 never trigger; one base date in the hypothesis paragraph; debt and "top two places" caveats.

## Hard-coded words that depend on the data (check against values.json at each revision)
"nine-tenths" (top_two_share_25 = 90), "four-fifths" (three_25 = 79.6), "Three-quarters" (systems 24,474 of 32,667 = 74.9%), "roughly halved" (asserted in analyse.py), "a third of each half's sales" (h_china_h2_share_24 = 32, h_china_h2_share_25 = 34), "just below its first half of 2023" (asserted), "only 56%" (asml_unit_share_25), "lower each time" (asserted: the rest-of-world share falls in every like-for-like half since 2024), "about the same" for a standard EUV machine (h_nxe_each_25 = 233, h_nxe_each_26 = 231), dates "28 June 2026", "14 October", "early 2027".

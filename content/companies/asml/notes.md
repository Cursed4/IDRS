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

Under the owner's five-reviewer gate (ops/NOTES-FROM-EGE.md): v1 7.6, v2 7.6, v3 8.0, v4 8.1, v5 7.9, v6 8.1 (8.1, 8.2, 7.6, 8.6, 7.8), v7 8.1 (8.3, 8.2, 7.4, 8.9, 7.7). **Seven of 20 rounds used.** The bar is an average of 9.0 with nothing below 8.0. No fact-checker has found a figure that disagrees with a source document in any round; round 6 found a miscounted chart title (the script ranked only three places), round 7 three house-rule slips. `piece.md` and `charts.json` in this folder are **v7 plus the corrections listed under "Done after round 7"**; they have not been through a panel in that state.

## The claims tried, and why each was dropped (do not go back to these)
1. v1 "concentration makes sales fragile": proved its premises; the only natural experiment (FY2024) went the other way.
2. v2 "no single buyer's retreat has cut sales": rested on FY2024, which was covered by a Chinese backlog and the memory cycle, not by "others buying more".
3. v3 "growth depends on two customers" (86% of FY2025's rise): really one customer (71%), rebounding from its FY2024 trough; the test passed mechanically if China shrank.
4. v4 "growth comes from Taiwan and South Korea" (first halves only): second halves cut against it (China about €5.8bn in H2 2025), the two places take turns, and from the FY2023 base the pair supplied only 29% of the rise.
5. v5 (the text now in this folder; scored 7.9, to be replaced): "The AI boom has not widened ASML's customer base. Growth comes from Taiwan, South Korea and China in turn, and everywhere else has lost share." Dropped because "lost share" starts from FY2024, a one-year peak for everywhere else (machine sales by ship-to: 17% in FY2023, 27% in FY2024, 20% in FY2025; first halves 19.6%, 19.7%, 19.1%, 16.6%), and because it says "customer base" while measuring places: ASML's finance chief says AI spread to more customers, naming all three DRAM makers, two of them in South Korea. The v5 Test: FY2026 annual report shows customers outside the three with at least 20.4% of net sales (FY2025 share); FY2027 is the second reading because sales lag orders. Stress test: if China shrinks and everyone else grows in step, the test IS met (it works against the claim, as it should).

6. v6 (8.1): "ASML's growth moves between Taiwan, South Korea and China without spreading beyond them; the AI boom has changed which of the three leads, not how much goes elsewhere", tested on the first half of 2027 against 19.7%. Dropped because the hurdle was the maximum of four first halves with a surging denominator (hard to fail), a first-half test cannot see year-end deliveries, "the AI boom has changed" was causal, and the chart title miscounted the leader.
7. v7 (8.1, the text now in this folder): "growth moves between the three and is not spreading beyond them; the rise in everywhere else's share in 2024 has been undone", lead chart of the twelve-month share (17%, 26%, 20%, 17%), test on the FY2026 reports (above 20% of machine sales or 20.4% of all sales). Weak points found: "everywhere else" hides the United States and Japan rising (12% to 15.6% of machine sales) while EMEA went from 4% to nil; from FY2023 to the year to June 2026 everywhere else grew exactly in step (17% of the rise); the EUV correlation is an artefact of China's share; the test passes under rationing whatever demand is.
8. v8 (run 12): "By mid-2026 ASML's sales outside Taiwan, South Korea and China were back at their 2023 share of the total, and the boom of 2026 is not spreading sales beyond the three", tested on the second half of 2026 against 21.6%. See "What v8 did" and the round 8 entry in `_review/asml/scores.md`.

## What v6 and v7 added (run 11), so it is not redone

- **Data.** `raw_asml_quarterly_regions.csv`: ten quarters (Q1 2024 to Q2 2026) of machine sales by ship-to place, by class and by end use, with unit counts, typed from the "Net system sales breakdown" slides of eight investor presentations (in `fetch.py`; render with `pdftoppm -f N -l N -r 110 -png`). Checked by two fact-checkers against the slides, row by row. `raw_asml_tax_report.csv`: full-year sales by country (United States, Taiwan, South Korea, China) for FY2024 and FY2025 from ASML's tax reports; they equal the share-derived full years to within rounding and are used as a check only.
- **Not found** (searched on ourbrand.asml.com, 17 December 2026): the Q3 2026 and Q1 2024 investor presentations, any 2023 quarterly presentation, the 2023 annual report, the financial-statements sections of the 2024 and 2025 annual reports (the "financial performance" section of 2024 has no regional table), a 2023 tax report. So there is no China share and no "everywhere else" share of all sales for FY2023, and nothing by place after June 2026.
- **Analysis in `analyse.py`** (sections "v6", "v7", "after round 7"): largest destination over all places; rolling four-quarter share outside the three; twelve-month shares of all sales; shares of growth from each base; service by place as all sales less machine sales (first halves); correlations of EUV's and memory's quarterly shares with place; FY2026 test arithmetic; assertions for every data-dependent word.
- **Shared code:** tables of up to three columns with numeric data columns keep to the text width (`.tbl.narrow`); year labels under a named-point axis no longer run together on narrow charts. `docs/` has NOT been rebuilt with these: check the published pages' tables when it is.

## Done after round 7 (in the draft now, not yet reviewed)

"46%" now sits beside the millions it comes from (€1,165m of €2,535m) with a warning about precision; the fourth-quarter bracket for 2025 adds up (17%, 10% and the rest of Asia 2%); the FY2026 scenario names the €44.5bn midpoint; "will not fully meet demand" in the strip; "says" for the chief executive's Q&A; "of machine sales the share rose in 2024" (not "on both measures"); the class chart says "rivals: none reported" for EUV and immersion; two wording points in SOURCES.md.

## What v8 did (run 12, 17 December 2026), against the nine-point plan written after round 7

1. **Claim** worded as the record: "By mid-2026 ASML's sales outside Taiwan, South Korea and China were back at their 2023 share of the total, and the boom of 2026 is not spreading sales beyond the three." Evidence in the strip: 17%, 27%, 20%, 17% of machine sales; 19.6% and 16.6% of first-half all sales.
2. **Residual split**: table `table_elsewhere_split` (United States 10, 17, 12, 11; Japan 2, 4, 5, 4; Europe, Middle East, Africa 4, 5, 1, nil; rest of Asia 1, 1, 2, 1). No combined United States-plus-Japan figure is quoted, because the displayed whole numbers (11 + 4) do not add to the unrounded sum (15.6). Euros only for elsewhere as a whole (about €3.7bn of €21.9bn, then about €4.4bn of €26.0bn: 17% of the rise). No growth rate is quoted beside those billions (26.0 over 21.9 gives 19%, the millions give 18%).
3. **One basis in the headline**: the lead chart is now four bars (`chart_elsewhere_years.csv`): FY2023, FY2024, FY2025 from ASML's yearly slides and the year to June 2026 from weighted quarters, with the United States' part named under each bar. Its title has no numbers; every number is on a bar. The quarterly line chart moved into "The view" with a title about year-end lumps (38% and 29%). The "turns" chart title now states two plotted changes (China 49% to 14%, South Korea 28% to 43%) and the text carries "five times".
4. **EUV hypothesis** reported as not supported: 0.72; 0.41 without 2026; 0.36 in changes; 0.14 holding China's share fixed (partial correlation). "EUV-led growth lands in Taiwan and South Korea" is gone.
5. **One test, nothing banked**: elsewhere's share of second-half 2026 sales (FY2026 annual report less the first half) against 21.6% (second half of 2025; second half of 2024 was 30.0%). The page says what it demands in euros (about €5.7bn against €3.7bn and €5.0bn), that the full-year version (20.4%) would need 23.0% and is therefore the weaker test, the early reading from the January slide (21% of machine sales in the second half of 2025), which document decides, the China-left-out reading (32.5%), and that under rationing the test cannot separate sales from demand. The Nikon threshold is "watched, not a test".
6. **Company economics**: margin drivers in ASML's words (2025 report; October 2026 release), fourth-quarter share of cash from operations (€9,545m of €11,166m; €11,410m of €12,659m), €1,000m of debt repaid and €4,071m of shares bought in Q3 2026, ASML's October 2025 expectation for China (borne out in first halves: 24.1% to 15.9%), China left out (23.2%, 33.8%, 25.1%, 19.8%), Canon's projection of 71 KrF machines, Applied Materials and KLA named. Three rows were added to `raw_asml_other.csv`.
7. **Length and design**: the ten-row quarterly table and the twelve-month table are cut; "The view" has four sub-headings and a Limits list; one noun ("elsewhere", defined in the first section); one-line lead title and a two-line standfirst (the lead chart ends at 768px at 1440 wide, 911px on a phone); the five-year table drops FY21 on screens of 360px or less and says so (new `years` table class in build.py and site.css). The page is about 3,200 words by the rough count used here (v7: about 3,400).
8. **Customers on both bases**: one sentence from each base (FY2023: all others supplied more than the whole rise; FY2024: the largest alone €3.1bn of €4.4bn).
9. **Longer base**: searched ourbrand.asml.com again for the Q4 2022 and Q4 2023 investor presentations and for the Q3 2026 one. Not found. The page says so under Limits.

Also added: chance figures for "no joint fall in nine comparisons" (30%) and three logic-memory turns (one in eight); "place is where a factory stands, not who owns it".

## What reviewers have accepted and should be kept
- The first-half table by place (exact), the twelve-month record on both measures, shares of growth shown from every base, the test run on its own past, "cannot be ruled out" for rationing, the hypothesis marked as one, the Limits list, every figure traceable to a page.
- Design rule fixed by the owner that reviewers keep asking to change: chart titles and section headings are both 28px.

## Open issues for the next revision (in addition to the list above)
8. FY2026 results (late January 2027) and annual report (about a month later): run test 1 (share of customers outside China, Taiwan and South Korea against 20.4%), report the two-largest share, extend the half-year table with H2 2026.
9. If the full annual report financial statements become reachable: replace share-derived full-year regional figures with the euro figures, and fill the FY2023 China gap.
10. Quarterly ship-to shares from the 2026 presentations could show the "spread" of Q4 2025 reversing in 2026 (finance reviewer's suggestion, round 4); it is a second basis, so add it only as one clearly labelled sentence or a small chart.
11. Service and upgrades by region is not published; if it ever is, test the hypothesis that service follows the installed base.

## Review
- Before the owner's gate, two-reviewer rule. Round 1 (17 Dec 2026): tutor 7, finance professional 7. About 40 figures redone between them against the source PDFs; one reader-facing mismatch (a share that needed Nikon's counts, which were not shown). Main criticisms: disproof tests too safe; "the only contested part" was false (Nikon sold 11 immersion machines in its year to March 2024); the objection in the strip was not the strongest; contract liabilities misdescribed; orders compared with total sales, not machine sales.
- Round 2: tutor 8, finance professional 8. All round-1 fixes confirmed, nine new figures redone, all matching. Refinements applied after scoring: test 3 uses the larger of two falls (the groups may overlap) and the text says an evenly spread fall counts against the claim; "untested, not confirmed" if tests 3 and 4 never trigger; one base date in the hypothesis paragraph; debt and "top two places" caveats.

## Hard-coded words that depend on the data (each has an assertion in analyse.py; check at each revision)
"nine-tenths" (top_two_share_25 = 90), "Three-quarters" (machine sales 24,474 of 32,667), "roughly halved" (KrF and i-line), "only 56%", "ten quarters", "eight quarters" (ten less the two fourth quarters), "five times" (q_lead_changes_all), "nine quarter-to-quarter changes", "eighteen months" (December 2024 to June 2026), "half of machine sales" (memory, first half of 2026: 49.8%), "about a quarter of all service" (24%, 22%, 26%), "about three times or more" (each place's quarterly range), "its most in the five years of data here" (Nikon, 11), "Taiwan led in the second quarter of 2025", dates "28 June 2026", "14 October", "late January 2027", "July 2027".

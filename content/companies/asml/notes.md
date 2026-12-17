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

## What v6 and v7 added (run 11), so it is not redone

- **Data.** `raw_asml_quarterly_regions.csv`: ten quarters (Q1 2024 to Q2 2026) of machine sales by ship-to place, by class and by end use, with unit counts, typed from the "Net system sales breakdown" slides of eight investor presentations (in `fetch.py`; render with `pdftoppm -f N -l N -r 110 -png`). Checked by two fact-checkers against the slides, row by row. `raw_asml_tax_report.csv`: full-year sales by country (United States, Taiwan, South Korea, China) for FY2024 and FY2025 from ASML's tax reports; they equal the share-derived full years to within rounding and are used as a check only.
- **Not found** (searched on ourbrand.asml.com, 17 December 2026): the Q3 2026 and Q1 2024 investor presentations, any 2023 quarterly presentation, the 2023 annual report, the financial-statements sections of the 2024 and 2025 annual reports (the "financial performance" section of 2024 has no regional table), a 2023 tax report. So there is no China share and no "everywhere else" share of all sales for FY2023, and nothing by place after June 2026.
- **Analysis in `analyse.py`** (sections "v6", "v7", "after round 7"): largest destination over all places; rolling four-quarter share outside the three; twelve-month shares of all sales; shares of growth from each base; service by place as all sales less machine sales (first halves); correlations of EUV's and memory's quarterly shares with place; FY2026 test arithmetic; assertions for every data-dependent word.
- **Shared code:** tables of up to three columns with numeric data columns keep to the text width (`.tbl.narrow`); year labels under a named-point axis no longer run together on narrow charts. `docs/` has NOT been rebuilt with these: check the published pages' tables when it is.

## Done after round 7 (in the draft now, not yet reviewed)

"46%" now sits beside the millions it comes from (€1,165m of €2,535m) with a warning about precision; the fourth-quarter bracket for 2025 adds up (17%, 10% and the rest of Asia 2%); the FY2026 scenario names the €44.5bn midpoint; "will not fully meet demand" in the strip; "says" for the chief executive's Q&A; "of machine sales the share rose in 2024" (not "on both measures"); the class chart says "rivals: none reported" for EUV and immersion; two wording points in SOURCES.md.

## Plan for v8 (do this before round 8)

The descriptive core has survived two economists: by mid-2026 the share of ASML's sales outside Taiwan, South Korea and China is back near its 2023 level, and in the exact first-half figures it is the lowest of four years. What has not survived is treating "everywhere else" as one thing, the EUV explanation, and a test that reads as riskier than it is. Do not look for a stronger claim; make the claim exactly as strong as the record.

1. **Claim.** About deliveries, and in step, not "not spreading": for example "Outside Taiwan, South Korea and China, ASML's deliveries have grown only in step with the total since 2023: the United States and Japan have gained and Europe has dropped out." Evidence in the strip: 17% of machine sales in FY2023 and in the year to June 2026; everywhere else took 17% of the rise between them.
2. **Split the residual** in one small table of machine-sales shares (FY2023, FY2024, FY2025, year to June 2026): United States 10, 17, 12, 11; Japan 2, 4, 5, 4; EMEA 4, 5, 1, nil; rest of Asia; compute from `raw_asml_breakdown.csv` and the quarterly file and give euros for the United States plus Japan (about €2.6bn to €4.0bn). Say that first-half all sales point the other way for the United States and Japan (15.9% to 13.2%). Fact-checker's question worth one sentence: shipments to the United States may be Taiwanese and Korean companies building abroad; place is not ownership.
3. **One basis in the headline.** Either the yearly slides (17, 27, 20) with the year to June 2026 marked as weighted quarters, or weighted quarters throughout with 2023 marked as a slide figure; say so under the chart, not only in Limits. Label the 2023 and 2024 points on the lead chart (needs a small addition to `site.js`: point labels from a column), and mark "United States 28%" on the quarterly chart.
4. **EUV hypothesis.** Report that the test does not support it: 0.72 falls to 0.41 without 2026, 0.36 in quarter-to-quarter changes, 0.14 holding China's share fixed, -0.11 on non-China machine sales (recompute; these are the reviewers' figures). Keep the hypothesis as untested and drop "EUV-led growth lands in Taiwan and South Korea". Give the same without-2026 figure for every correlation quoted.
5. **Tests.** State the break-even for test 1 (second half above 23.0% of all sales, about €6.1bn, against about €5.0bn and €3.7bn before; 41% of the year is banked at 16.6%). Add the unbanked reading: the second half of 2026 against the second half of 2025 (21.6%; 21.4% on the tax-report euros). Say which document decides (the annual report's shares of all sales; the January slide is an early reading only). Say plainly that under rationing the test passes whatever demand is, so it separates the claim from "sales are spreading", not from "demand is spreading". Drop test 2 as a test (Nikon forecasts 3 against a threshold of more than 11); keep it as a line to watch, and limit "no competitor taking customers" to Canon and Nikon.
6. **Company economics (finance reviewer, two rounds running).** Margin drivers from ASML's own words (2025 report: NXE mix, service sales and margins, EXE dilution; 14 October 2026 release: upgrades); free cash flow and fourth-quarter prepayments (Q4 gave €9,545m of FY2024's €11,166m cash from operations and €11,410m of FY2025's €12,659m: verify from `raw_asml_quarterly.csv`); €1,000.4m of debt repaid in Q3 2026 (verify in the statements); ASML's 15 October 2025 release on China's 2026 sales (in `_cache/asml_press_release_2025Q3.pdf`: read it); the China-neutral series (everywhere else as a share of non-China first-half sales: 23.2%, 33.8%, 25.1%, 19.8%); Canon's forecast of 71 KrF machines in 2026 (verify in `canon_conf2025e.pdf`).
7. **Length and design.** The page is about 3,400 words and 27 phone screens: cut the ten-row quarterly table (the file is linked), merge the two contract-liabilities paragraphs, open "The view" with two sentences that say the position, at most five figures a paragraph. One noun for the residual ("elsewhere"). One-line lead title so the strip starts by about 900px. The five-year table still hides FY25 at 320px (three rounds running): try FY22 to FY25 on phones or shorter row labels. Explain US GAAP, EU-IFRS and correlation in a clause each.
8. **Customers.** Give both bases as for places: from FY2023 all other customers rose €6.1bn while the largest fell; from FY2024 the largest took €3.1bn of the €4.4bn rise (71%).
9. **Longer base (new data, try once).** FY2021 and FY2022 yearly "Net system sales breakdown" slides would show whether 17% outside the three is the norm; search ourbrand.asml.com for the Q4 2022 and Q4 2023 investor presentations before writing.

Before round 8: `python build.py --drafts --out _preview --check` with no NOTE for ASML; `sh tools/snapshot.sh companies asml 8 <scratch>`; copy `_review/BRIEF.md`, add the paths as in round 7 (list the cache contents; tell reviewers not to open `ops/`, `_review/` or this file; say chart titles and headings are fixed at 28px); five fresh reviewers in the background; stop the old preview server first.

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

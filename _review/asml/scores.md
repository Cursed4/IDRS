# Review panel scores: ASML deep dive

Publishing gate (ops/NOTES-FROM-EGE.md, 17 December 2026): five fresh reviewers each round; publish when the average is 9.0 or higher and no score is below 8.0; a version in which the fact-checker finds a figure that does not match the data is never published; at most 20 rounds, counted across runs.

Each version is snapshotted in `_review/asml/v<N>/` (piece.md, charts.json, values.json, company.json, the built page and its text).

## Before the gate (two-reviewer rule in force when the draft was written)
The draft had two rounds with two reviewers under the earlier rule: tutor 7 then 8, finance professional 7 then 8. Their fixes are in v1. These rounds do not count towards the 20.

## Round 1 (17 December 2026, v1)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.7 |
| Finance professional | 7.7 |
| Sceptical academic economist | 6.9 |
| Fact-checker | 8.9 |
| Editorial and visual designer | 7.0 |
| **Average** | **7.6** |

Not published: average below 9.0 and two scores below 8.0. Fact-checker: about 95 figures checked, **0 mismatches** with the data or the source documents.

Main points:
- **All four non-design reviewers:** the reply in the strip ("no case of two pulling back together") is contradicted by the page's own data. In FY2024 Taiwan (about €8.1bn to €4.4bn) and South Korea (about €6.9bn to €6.4bn) both fell, with the largest customer, and sales still rose.
- **Economist:** the page proves its premises (monopoly at the top, concentrated buyers), not the claim that concentration creates exposure; the only natural experiments went against it. The strongest rival is missing: a capacity-constrained seller with a queue (EUV plus immersion units were 178, 173 and 179 in FY2023 to FY2025 while buyers changed places). The share-gain test used a flattering denominator (17% of the sales rise, 34% of the machine-sales rise). Flat gross margin cannot reject pricing power when EUV revenue per machine rose 28% in a year. Disproof tests: test 4 was already met once and excused; test 2 is confounded by mix; nothing unconditional.
- **Tutor:** the tests can barely fail before FY2028; add one that works in an upturn (FY2026 annual report). "Chiefly in China" overstated: about half the FY2024 cover came from China, about €1.5bn from the United States. Use the "2029 and even 2030" statement for the queue hypothesis.
- **Finance professional:** AI is never mentioned though ASML's documents name it as the driver; prepayments are consistent with queue-securing as well as commitment; regional shares are by ship-to location; lead the market value with the outstanding-share basis; free cash flow, bookings and backlog are not US GAAP measures; Nikon forecasts 3 immersion machines for its year to March 2027; "i-line, etc.".
- **Designer:** on phones the five-year table hides FY2025 and two-series bar charts lose every value label; the argument strip is about four times the reference's length; a 247-word paragraph in The view; three chart titles state things the chart does not plot; home card stats crowd one another; the customer-swap story is told four times.
- **Fact-checker:** loose number-words ("moved the total by a seventh", "barely more than half"); two unsourced general statements; SOURCES.md should note the €1m bookings gap for FY2025 as well.

## Round 2 (17 December 2026, v2)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.8 |
| Finance professional | 7.6 |
| Sceptical academic economist | 6.6 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 7.4 |
| **Average** | **7.6** |

Not published. Fact-checker: about 95 figures checked, **0 mismatches** with the data or the source documents; one wording error ("first given in 2024" for the 2030 range, which dates from the 2022 investor day; corrected in the draft straight after the round).

What changed from v1 to v2: new title and a narrower claim ("no single buyer's retreat has yet cut sales; a fall needs a joint retreat"), three new disproof tests, a chart of who bought less and more in FY2024, three shorter tables, phone fixes. The average did not move (7.6), because the new claim again rests on one year and that year reads differently on a closer cut.

Main points (all five reports):
- **FY2024 is misread (economist, finance professional, tutor).** Net system sales FELL 0.8% in FY2024 (21,939 to 21,769); the total rose only because service and field-option (upgrade) sales rose €0.9bn. By end use the year was logic machines −€2.8bn, memory machines +€2.6bn, service +€0.9bn. ASML's own 2024 annual report says lower demand from key customers was offset by increased shipments to China "supported by a high backlog built over previous years". So the year was covered by a backlog and by the memory cycle, not by "others buying more", and it was not one buyer retreating: Taiwan and South Korea were 54.5% of FY2023 sales.
- **The upswing is missing (tutor, economist).** The two largest customers supplied about 86% of FY2025's rise (the largest alone 71%); everyone else grew 3%. Showing only the downswing is one-sided.
- **"No rival sells" and "no competitor limits" overstate (all four non-design reviewers).** Scope to EUV and immersion and to "reported no sales in the latest year"; Nikon sold 11, 3 and 0 immersion machines and forecasts 3. Where rivals sell, ASML's KrF and i-line sales fell from about €2.4bn (11% of system sales) to about €1.2bn (5%) while Canon's and Nikon's count rose from 214 to 258.
- **Disproof tests (economist, tutor, finance professional).** Test 1 cannot separate the claim from its rival and breaks if the identity of the largest customer changes; use the printed largest (or two-largest) figure and a share of the fall. Test 2 (backlog under 15 months) measures the denominator: €38.8bn is about 14 months of guided FY2026 machine sales already, and the series has run 32 (implied), 21, 20, 19 months while sales rose every year. Test 3 needs about 20 rival machines against Nikon's maximum of 11.
- **"Service" is "service and field options" (finance professional).** Upgrades are capacity bought by the same few buyers; ASML's 2025 report says NXE:3800E field upgrades shifted a substantial part of EUV system revenue into installed-base revenue. Relabel and caveat the machine counts and per-machine averages.
- **Wording and labels.** "Cover" is undefined jargon; "since FY2025 the cover has been a queue" is an inference stated as fact; "just under half" needs its denominator (2.6 of 5.6 of increases, not of the 4.9 fall); the text (by customer, total sales: −€4.2bn) and the chart (by shipment, machines: −€4.9bn) use different bases without saying so at the point of use; "largest customer bought €4.1bn less" should be "at least"; "raised three times" (the third raised only the lower end); net bookings are not a US GAAP figure; the 69% rise in sales per machine mixes in inspection machines (€72.3m lithography-only against €74.8m).
- **Designer (7.4).** The lead chart's dominant mark is the rivals' i-line bar, the opposite of the title's point; annotate the two top classes instead. Strip still about four times the reference (columns of 43, 47, 75, 68 words). "Five years of financials" runs 3.6 desktop screens and holds things that are not five-year financials; the three stacked tables' year columns do not line up (make one table with sub-header rows and fixed columns). Phone: "+€0.6bn" and "+€0.9bn" labels touch on the cover chart; "ArFi" undefined; sub-line says "in brackets" where the phone labels have none. Delete the heading that duplicates a chart title; cut "the first version of this argument was…" (no reader saw it); move the "refuses automated requests" limit to the data page; the disproof tests appear twice nearly verbatim; split four paragraphs of 94 to 111 words.


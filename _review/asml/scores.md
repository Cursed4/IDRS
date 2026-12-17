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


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


## Round 3 (17 December 2026, v3)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.1 |
| Finance professional | 8.1 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 7.8 |
| **Average** | **8.0** |

Not published: average below 9.0 and two scores below 8.0. Fact-checker: about 280 figures recomputed and about 150 traced to the PDFs; **no figure disagrees with its source**, both quotations word-perfect. Three things were listed as mismatches and must be gone before any version is published: "+55%" printed beside "€7.5bn to €11.7bn" (the rounded figures give 56%; a breach of the house rule), source lines that gave PDF page numbers as if they were report page numbers (67 and 72; the printed pages are 68 and 73), and FY2025 cash from operations shown as 12,658 when the four quarters add to 12,658.5.

What changed from v2 to v3: claim rebuilt on FY2024 and FY2025 together ("growth depends on two customers; the spread ASML describes had not reached its figures"), a test due at the FY2026 annual report, one financial table, a shorter strip (141 words), a new lead chart (FY2025 growth by customer), about 2,250 words. The average rose from 7.6 to 8.0.

Main points (all five reports):
- **"Two buyers" is one (tutor, economist, finance professional).** The largest customer rose €3,114m (71% of the rise); the second-largest grew 17%, about in step with ASML (share 13.9% to 14.1%). And FY2024 was the largest customer's trough: over FY2023 to FY2025 its sales fell €1.0bn while everyone else rose €6.1bn. That base-year point is the strongest objection and belongs in the strip.
- **The disproof test does not discriminate (economist).** If China stays flat and everyone else grows in step, the two largest print about 42% and "supply" 54% of the rise: the claim would survive with no concentration at all. The baseline "in step = 30.5%" ignores China's fall; outside China the pair was 47.7% of sales in FY2024 and supplied 74% of the rise. A third leading-edge buyer displacing the second would also pass the test (tutor, finance professional).
- **The regional shares in the page's own data say more than the customer shares (economist, finance professional).** Taiwan and South Korea went from 38.1% to 50.5% of net sales, about +€5.7bn, 130% of the rise; other buyers in those two economies roughly doubled; everything outside China, Taiwan and South Korea fell €0.6bn. "A handful of buyers in Taiwan and South Korea" is the more defensible reading; the hypothesis box (the technology that removes rivals removes buyers) is the interesting argument and should be promoted (tutor, finance professional, economist).
- **The chief executive's sentence is about demand at the end of 2025**, which reaches sales later, so FY2025 sales cannot test it (tutor, economist, finance professional). The economist asked for the 2026 quarterly regional and end-use splits as out-of-sample evidence.
- **"Where rivals do sell, ASML has lost ground" is inference (tutor, economist, finance professional, fact-checker).** By class: KrF ASML 184 to 78 while rivals also fell (60 to 50); i-line ASML flat (55 to 54) while Canon rose 131 to 188, and Canon's own summary says its 2025 units were largely back-end (packaging) equipment, a market ASML entered only in 2025. ASML's KrF fall coincides with China normalising.
- **"Filled most of the gap" and "chiefly" overstate (tutor, economist):** China was €2.6bn of €5.6bn of increases (46%), 52% of the Taiwan and Korea shortfall. Say "about half".
- **Paraphrases to tighten (fact-checker, finance professional):** "many customers had ... upgraded" (the report says a significant number of field upgrades); "want to place orders" (expressing an interest in placing orders); the chief executive's "we believed" and "starting to"; "at least €4.1bn" (the bound is €4,090.5m); "national" self-sufficiency; "ASML printed no two-largest share for FY2023" (unverified: say the reports used here print none); earnings per share is basic; long-term debt excludes any current portion; contract liabilities (€3,570m to €9,301m in Q3 2026) are a partial stand-in for the missing orders figure.
- **Designer (7.8).** The lead figure with its caption ends at 929px and the strip starts at 1,064px (reference 821px): cut the lead sub-line to one line and drop the page's own entry from "Recently revised". Strip 141 words against 73 in the reference: aim for about 25 a column, and say what "a printed share" is a share of. The class chart's title is about rivals but its bars plot ASML's mix: retitle to what is plotted. The FY2024 chart's title names China but China is grey. At 320px the bar labels round to whole numbers and the five-year table hides FY2025. "What could break it" spends seven paragraphs on the first risk and three lines on each of the others. The home card says "Revised" for a first publication.

## Round 4 (17 December 2026, v4)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 8.2 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 8.2 |
| **Average** | **8.1** |

Not published: average below 9.0 and two scores below 8.0. Fact-checker: about 150 page figures recomputed and about 270 raw figures traced to the PDFs; **no figure on the page disagrees with a source document**; every quotation verbatim. Listed as mismatches, to be gone before publication: the Limits sentence "each is good to about €15m" (true of one printed share only; sums of two to four shares are good to €30m to €60m, so share-derived figures should be quoted in billions), and two page references in `raw_asml_other.csv` for the Q3 2026 statements. All five noticed that FY2025 free cash flow (11,027) is 1 less than the two rows above it give (12,659 less 1,631).

What changed from v3 to v4: new evidence (first-half net sales by region for 2023 to 2026 and first-half 2026 machine sales by class and end use, from ASML's statutory interim reports), a new claim ("growth now comes from chipmakers in Taiwan and South Korea; the AI boom has not spread its sales any wider"), a test on the share of customers outside China, Taiwan and South Korea in the FY2026 annual report, a new lead chart, the customer-level argument reduced to a paragraph, Canon's packaging caveat restored, site fixes. The average moved from 8.0 to 8.1: the new evidence was accepted, but the page used only first halves and lumped Taiwan with South Korea.

Main points (all five reports):
- **Second halves were left out and cut against the page (tutor, economist, fact-checker).** By the page's own method China took about €5.8bn (33.6% of sales) in the second half of 2025, more than a year earlier, so "They have [settled]" is wrong on the evidence; Taiwan and South Korea were about 44.8% of that half. "Two-thirds of its sales" is the first half of 2026 only (FY2025: 50.5%). Show every half-year.
- **Taiwan and South Korea are one place at a time (tutor, economist, finance professional).** First half of 2026: South Korea +€2,672m, Taiwan +€753m, and Taiwan still below its first half of 2023. FY2025 was the reverse (Taiwan about +€4.0bn, South Korea +€1.8bn). The latest growth is Korean memory.
- **The base year (tutor, economist).** FY2024 was the trough: from FY2023 to FY2025 the pair supplied about €1.5bn of a €5.1bn rise (29%). The claim survives on first halves 2023 to 2026 (75%) and in the narrower form "no broadening yet outside China, Taiwan and South Korea", which the tutor said holds.
- **The test (economist, tutor, fact-checker).** Fair and able to fail (the second half needs about 23% against 21.6% a year before and 30.0% in 2024), but half-observed, and because sales lag orders a lagged broadening predicts the same FY2026 number: name FY2027 as the deciding year, and report the two-largest customer share beside it.
- **Company knowledge (finance professional).** Debt half-stated (a further €1,735m due within a year at 28 June 2026); the contract-liabilities stand-in used only the non-current part (the larger current part fell from €16,006m to €13,858m in the first half); High NA never mentioned (4 machines in FY2025, 3 in the first half of 2026 at about €396m each, while standard EUV machines were about €233m then €231m, so price can be separated from mix); "dearer machines, not more of them" is true of FY2025 only (nine months of 2026: machines +29.3%, machine sales +25.6%); immersion fell €970m in the first half of 2026.
- **Other points.** "Places are not customers" cuts both ways: in FY2023 the largest customer (31.8%) was bigger than all of Taiwan (29.3%), so the big buyers also sit in "everywhere else" (economist). Service and upgrades supplied 43% of the first-half 2026 rise and follow the installed base (economist). The standfirst states the hypothesis as fact (economist). Three bases for the FY2024 event (designer, fact-checker, economist). Undefined terms: ArF, KrF, i-line, immersion, packaging (tutor).
- **Designer (8.2).** Lead chart ends at 884px; no sideways scroll at 390 or 320. Fixes: one basis for FY2024; phone labels on the class chart read as ASML counts; the last third of the page has no figure and The view carries too much (make the readings a small table, cut repeats); shorten the logic and memory chart title; five-year table still hides FY2025 at 320px; euros flip between millions and billions; "AI" expanded late; the home card has no disproof line.

## Round 5 (17 December 2026, v5)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.8 |
| Finance professional | 7.7 |
| Sceptical academic economist | 7.2 |
| Fact-checker | 8.9 |
| Editorial and visual designer | 8.1 |
| **Average** | **7.9** |

Not published: average below 9.0 and three scores below 8.0. Fact-checker: about 230 page figures recomputed and about 250 raw values traced; **no mismatch with data or source**; every page reference correct; six items of loose wording (listed below).

What changed from v4 to v5: every half-year shown (second halves worked out from full-year shares), Taiwan, South Korea and China shown separately, the claim narrowed to "the AI boom has not widened ASML's customer base: growth comes from Taiwan, South Korea and China in turn, and everywhere else has lost share", High NA, total debt and both parts of contract liabilities added, one measurement basis throughout, a readings table, a disproof line on the home card. The average fell from 8.1 to 7.9: the wider record was welcomed, but "has lost share" was found to start from a one-year peak.

Main points (all five reports):
- **The base year again (tutor, economist, finance professional, designer).** "Everywhere else fell from 25.8% of sales to 20.4%" starts from FY2024, a spike (about €5.0bn in its second half). The page's own file of machine sales by ship-to region gives everywhere else 17% in FY2023, 27% in FY2024 and 20% in FY2025: from FY2023 it gained share and supplied about €1.2bn of the €2.5bn rise in machine sales. First halves ran 19.6%, 19.7%, 19.1%, then 16.6%: flat for three years and one drop. "Lost share" and "lower each time" overstate it. What survives (economist): in the first half of 2026 everywhere else was flat in euros while South Korean memory surged.
- **Places against customers (finance professional, tutor, economist).** The claim says "customer base" and measures factory locations. The finance chief's letter in the same report says AI's impact "has now spread to more" customers and names all three major DRAM makers; two are in South Korea, so the broadening ASML describes sits largely inside the three economies. A practitioner reads Taiwan in 2025 then South Korea in 2026 as the base widening from the leading foundry to memory makers. Reword to where sales go. The customer evidence was selective: the largest customer went 31.8%, 16.6%, 23.9%, and from FY2023 to FY2025 all other customers rose €6.1bn, more than the whole rise.
- **The test (economist, tutor, finance professional).** A year-end lump could trip it with no widening: by the unused quarterly presentations, regions outside the three took 38% of machine sales in Q4 2024 and 29% in Q4 2025, against 10% to 23% in other quarters (13% in Q1 and Q2 2026). State the hurdle in euros (about €9.0bn to €9.2bn for the year, about €6.0bn in the second half), add a like-for-like test (first half of 2027 against 16.6%, or fourth quarter on fourth quarter), and lay the quarterly ship-to series out in full. Test 2 can hardly fail (the three hold about 80% of sales, so "less than half" of a fall is far from proportional); use "less than their prior share". Test 3 has no date.
- **Capacity (economist).** "Machines sold rose 29%" does not test rationing: stated 2026 capacity is about 65 standard EUV machines and 29 were sold in the first half. If slots are rationed, sales by place show who was allocated machines, not who wants them.
- **Company detail (finance professional).** In the first half of 2026 the extra machines were mostly KrF (38 to 65); the money was EUV (+€2,030m on seven more machines) and service (+€1,152m). Free cash flow is not a US GAAP measure. Contract liabilities are amounts received or invoiced before revenue is recognised. Use September's cash figure.
- **Designer (8.1).** The half-year line chart's axis shows only January ticks, so second-half points read a year late: label the seven points (the fact-checker's first fix too); draw China solid. The lead figure is 606px tall against 476 in the reference, so the strip starts at 980px: one-line sub-line and source. Strip 135 words against 79; "€5.0bn of a €4.4bn rise" reads as a mistake: use the chart's own numbers. Phone table columns 6px apart at 390; "rivals 0" reads oddly: use "0 sold" with a caption. Move the market value to the financials section; "A queue that hides the turn" is cryptic.
- **Fact-checker's loose wording.** €4,406.5m shown as 4,406 while other halves round up; "names new competitors" (the report names none); "everywhere else" omits Rest of Asia; Canon's table has no rows for EUV, immersion or dry, so "0" should be "not reported"; "the series that fell before FY2024"; the contract-liabilities sentence compares a third-quarter move with a first-half move; the two half-year charts' source lines give no pages; the screen-reader text includes a China point the drawn line omits.

## Round 6 (17 December 2026, v6, run 11)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.1 |
| Finance professional | 8.2 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.6 |
| Editorial and visual designer | 7.8 |
| **Average** | **8.1** |

Not published: average below 9.0, two scores below 8.0, and the fact-checker found two statements that do not match the data (hard rule). Fact-checker: over 250 figures recomputed and about 380 raw values traced, including all 127 rows of the new quarterly file against the slides; every page reference and quotation correct. The two mismatches, found by all five reviewers or by four: **the quarterly chart's title said the largest destination changed four times in ten quarters; it is five, because in Q4 2024 the United States (28%) was ahead of China (27%)** (the script ranked only the three); and "in none of the ten quarters" should be nine quarter-to-quarter changes.

What changed from v5 to v6: new evidence (machine sales by ship-to place for ten quarters, Q1 2024 to Q2 2026, typed from eight quarterly presentations), a first-half table by place, the whole record of the share outside the three economies on two measures, service by place as a difference between the two measures, the claim restated as "growth moves between the three without spreading beyond them" with the split record admitted, a like-for-like test on the first half of 2027, the strip cut to about 110 words, the lead figure shortened (ends at 821px). The economist's score (7.6) is the highest that reviewer has given in six rounds; the average equals the best so far (v4).

Main points (all five reports):
- **The test is too hard to fail (economist, tutor).** The 19.7% hurdle is the maximum of four first halves and the denominator is surging: if the three grow 20%, elsewhere can grow 47% and take about a third of the increase and the claim still stands. A first-half test cannot see buyers who take delivery at the year-end, and the full-year reading was excused in advance ("another large fourth quarter could do that without lasting"). Use a season-neutral measure and drop the excuse. Test the increment, not the level.
- **Trailing twelve months (economist, tutor).** Computable from the page's own files and stronger than "each year-end was followed by a lower first half". Machine sales outside the three, rolling four quarters: 26.0%, 23.8%, 25.0%, 22.1%, 19.6%, 18.5%, 17.0% (Q4 2024 to Q2 2026). All sales: 24.8% (year to mid-2025), 20.4% (FY2025), 19.0% (year to mid-2026). In euros, trailing-year machine sales elsewhere fell from about €6.1bn to €4.4bn while the total rose.
- **The lead title overstates (tutor, finance, economist).** "Three economies took ASML's growth" holds on first halves (elsewhere took 7.5%, 11.2% and 2.4% of the rise from the 2023, 2024 and 2025 bases); on full-year machine sales FY2023 to FY2025 elsewhere took 46% of the rise. Qualify it, and put the two proportions side by side.
- **The EUV hypothesis can be tested (economist, fact-checker).** The same slides give EUV's share of machine sales each quarter (46, 31, 35, 42, 56, 48, 38, 48, 66, 57). Its correlation with the share elsewhere is -0.16 and with China's -0.81; and the hypothesis cannot explain why China is one of "the three". Regroup as Taiwan plus South Korea against China.
- **"The AI boom has changed which of the three leads" is causal (economist).** China's fall is a backlog running off, by ASML's own account. The 0.84 correlation falls to 0.62 without the two 2026 quarters.
- **Customers (finance, economist, fact-checker).** "Its purchases fell" assumes the largest customer is the same company each year; ASML says the ranking may shift. "Cut both ways" double-counts: the second-largest customer was flat (13.9% then 14.1%).
- **"Full year 2023: not published"** should be "not in the reports used" (four reviewers). The 2023 annual report's segment note would fill it; not on the host used.
- **Company detail (finance).** June debt beside September cash; third-quarter cash from operations was €11,798m, of which about €7.0bn working capital, while non-current contract liabilities rose €5.7bn: the best available evidence on prepayments. Contract liabilities are "expected to be recognised as revenue within a year", not "due". Revenue per machine still mixes models. The strongest objection is rationing, which belongs in the strip.
- **Designer (7.8).** Phone lead chart rounds the title's €2.7bn and €3.0bn to "3" and "3"; the missing second half of 2023 is not shown as a gap and estimated bars look like exact ones; "The view" is the longest section; three-column tables stretch to 884px beside a 720px text column; "And sales lag orders" in the strip gets no reply; cryptic phrases ("No buyer steps forward", "Outside the three went 38%", "not the same ones").

## Round 7 (17 December 2026, v7, run 11)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.3 |
| Finance professional | 8.2 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 8.9 |
| Editorial and visual designer | 7.7 |
| **Average** | **8.1** |

Not published: average below 9.0 and two scores below 8.0. Fact-checker (8.9, the highest score any reviewer has given this piece): about 290 figures recomputed, about 500 raw values traced, all 180 rows of the quarterly file and all 8 of the tax-report file matched to the slides and tables; **no figure disagrees with a source document**. Three figures disagree with the page's own displayed numbers (house rule), found by three reviewers: "46%: about €1.2bn of €2.5bn" (a reader gets 48%); "24.6%" beside "about 59%" (a reader gets 24.5%); "29% (17% and 10%)" (adds to 27; the rest of Asia took 2%). These were corrected in the draft after the round (below).

What changed from v6 to v7: the lead chart became the share of machine sales outside the three economies (each quarter and over four quarters, with full-year 2023 as a point); the largest destination counted over every place (five changes, the United States once); twelve-month record table on both measures; shares of growth shown both ways (46% of the FY2023 to FY2025 rise in machine sales against 7%, 11% and 2% of first-half rises); EUV's quarterly share correlated with place; the test moved to the FY2026 reports with no allowance for a year-end lump and run on the past (FY2024 fails it); customer paragraph no longer treats the largest customer as one company; third-quarter cash flow and contract liabilities; tax-report cross-check; narrow tables; year labels on narrow charts.

Main points (all five reports):
- **"Everywhere else" hides opposite movements (economist, tutor).** Share of machine sales: United States plus Japan 12% (FY2023), 21%, 17%, 15.6% in the year to June 2026 (about €2.6bn to €4.0bn, +54% against +18% for the total); EMEA 4%, 4.5%, 0.5%, nil. Japan doubled and stayed. The return to 17% is Europe vanishing, not the United States and Japan reverting. On first-half all sales the United States and Japan point the other way (15.9% to 13.2%). From FY2023 to the year to June 2026 everywhere else took 17% of the rise in machine sales: exactly in step. "Is not spreading beyond them" and "has been undone" overstate; "has grown only in step" is what the record shows. Split the residual in a small table.
- **The EUV test is an artefact (economist), and robustness was reported unevenly (tutor).** China's share opposes EUV's by rule and Taiwan plus South Korea is mostly the remainder: holding China fixed the correlation is 0.14, on non-China machine sales -0.11; 0.72 falls to 0.41 without 2026 and to 0.36 in changes. Say the test does not support the hypothesis and drop "EUV-led growth lands in Taiwan and South Korea".
- **Test 1 (economist, tutor, fact-checker).** State the break-even: the second half must exceed 23.0% of all sales, about €6.1bn, against a record of about €5.0bn; 41% of the year is already banked at 16.6%. Add an unbanked test (second half of 2026 against 21.6%). Say which measure decides if "20% of machine sales" (four separately rounded slices) and "20.4% of all sales" disagree. The 20.4%, 21.6% and 30.0% are good to about 0.15 points; the tax-report euros give 20.3%, 21.4%, 29.9% and 25.7%.
- **The reply does not answer the objection (economist).** Under rationing the test passes whatever demand is, so it cannot separate the claim from the rival the page says cannot be ruled out. Word the claim as one about deliveries and say so. "2024 was the exception" rests on one earlier year; FY2021 and FY2022 yearly slides would show whether 17% is the norm (new data).
- **Test 2 cannot fire (economist, tutor).** Nikon forecasts 3 immersion machines against a threshold of more than 11, and the entrants ASML mentions publish nothing. "Do not point to a competitor taking ASML's customers" is absence of evidence: limit it to Canon and Nikon.
- **Bases in the headline (designer, economist, fact-checker).** The lead title sets 2023's 17% (yearly slide) beside 2024's 26% (weighted quarters; the slide says 27%). Like for like: 17, 27, 20.
- **"On both measures the share rose in 2024"** is shown for machine sales only (tutor, fact-checker).
- **Company economics (finance).** Margin drivers missing (the 2025 report: favourable NXE mix, higher service sales and margins, dilution from EXE; the October 2026 release: upgrades lifted the margin to 57.5%); free cash flow of 111% of net income is largely fourth-quarter prepayments (Q4 gave €9,545m of FY2024's €11,166m cash from operations and €11,410m of FY2025's €12,659m); €1,000.4m of debt repaid in Q3 2026; ASML's 15 October 2025 release expected China's 2026 sales to "decline significantly"; a China-neutral series (everywhere else as a share of non-China first-half sales: 23.2%, 33.8%, 25.1%, 19.8%); Canon forecasts 71 KrF machines in 2026 against 46; Applied Materials and KLA are named as competitors in measuring and inspection; the backlog roll-forward gap of €0.7bn.
- **Designer (7.7).** The lead chart labels only the last of the three numbers in its title: label "2023: 17%" and "2024: 26%" and join the 2023 point with a dotted segment. The strip starts at 997px on a 900px screen (reference about 820px): one-line chart title, source and download on one line. Chart 4's "five times" cannot be counted from three lines: mark "United States 28%" at Q4 2024. About 27 phone screens: cut the ten-row quarterly table, merge the two contract-liabilities paragraphs. One noun for "everywhere else / Elsewhere / outside the three". The five-year table still hides FY25 at 320px. Home card kicker differs from the page's.
- **Other.** Chance alone gives "no joint fall in nine quarters" 30% of the time and three "turns" of logic and memory 12.5% (economist). "Writes" should be "says" (a Q&A). US GAAP, EU-IFRS and "correlation" are not explained (tutor). Are United States shipments the same Taiwanese and Korean customers building abroad? That would change what "place" measures (fact-checker).

## Round 8 (17 December 2026, v8, run 12)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.4 |
| Finance professional | 8.3 |
| Sceptical academic economist | 7.3 |
| Fact-checker | 8.8 |
| Editorial and visual designer | 7.5 |
| **Average** | **8.1** |

Not published: average below 9.0 and two scores below 8.0. Fact-checker: about 400 figures checked, 21 attributed statements and 4 quotations; all ten quarterly slides and both yearly slides read as images; **no figure disagrees with a source document or a raw file**. One sum a reader redoes differently with no note beside it, found by four reviewers: the first-half table's 2026 column adds to 18,094 where the total shows 18,093 (rows rounded separately; v8 had dropped the sentence that says so). To be restored in v9.

What changed from v7 to v8: the claim worded as the record ("back at their 2023 share by mid-2026; the boom is not spreading sales beyond the three"); a four-bar lead chart on stated bases (17%, 27%, 20%, 17%); elsewhere split into the United States, Japan, Europe and the rest of Asia; the EUV test reported as not supporting the hypothesis (0.72, 0.41, 0.36, 0.14); a single test with nothing banked (second half of 2026 against 21.6%); margin and cash drivers, debt repaid, China's forecast fall, Canon's projection; the quarterly and twelve-month tables cut; four sub-headings in "The view"; the five-year table fits a 320px screen.

Main points (all five reports):
- **The test is confounded by China (economist; the page itself expects China to fall).** China was 33.6% of second-half 2025 sales. If it falls to its first-half 2026 level and nothing else changes, elsewhere reads 27.3% and the claim is "disproved" by arithmetic; if all places grow in step the result is exactly 21.6%. The page only promises to "also report" the share with China left out, so nothing decides. Make the deciding statistic China-invariant: elsewhere as a share of sales outside China above 32.5%, which is the same as elsewhere growing faster than Taiwan plus South Korea. Add a dead band: the threshold comes from one-decimal shares (worst case ±0.3 of a point, not 0.2) and one American year-end delivery can tip it (economist, finance, fact-checker).
- **The flat 17% is two offsetting moves (tutor).** Without Europe, the Middle East and Africa, elsewhere went 13%, 22%, 19%, 17% of machine sales: about €2.9bn to €4.4bn, up 55% against 18% for the total. Europe went from 4% to nil. From the claim's own base year sales did spread to the United States and Japan. FY2023 is the only base on which "kept pace" holds. Put this in the strip.
- **The real story of 2026 is South Korean memory (economist, finance).** Between the first halves of 2025 and 2026 South Korea rose €2,672m and the total €2,660m. Memory's share against South Korea's: 0.84 in levels, 0.87 in changes, 0.87 with China held fixed. The page tests the weak rival (EUV) and cut this one.
- **Precision (economist, fact-checker, finance).** "Its own share, no more" claims more than whole-percentage shares carry: FY2023 is 17% ± 1.5 and the year to June 2026 17% ± 1, so the share of the rise is anywhere from 2% to 32%. The lead chart mixes methods: weighted quarters give 26.0 against ASML's 27 for FY2024 and 19.6 against 20 for FY2025 (only the first is disclosed), so like for like the last bar could be 17 to 18. The exact measure (19.6% to 16.6% of first-half sales) would make a firmer lead. "Back at their 2023 share" holds only for machine sales: say so in the claim. The year to June 2025 (25%) is the like-for-like comparator for the last bar and is absent.
- **"Year-end lumps" rest on two year-ends (tutor, fact-checker).** The page's own figures imply no lump in 2023 (about 18% of first-half machine sales against 17% for the year). Fourth quarters carried 55% of American machine sales in 2024 and 42% in 2025; "most American deliveries" needs numbers or "second halves".
- **EUV (tutor, economist).** The −0.81 between EUV's and China's shares is not only arithmetic: China cannot be sold EUV machines, as the export-rules paragraph says. The direct test is EUV's share against elsewhere's (−0.16). With ten quarters the intervals are wide (0.72: about 0.2 to 0.9), so "cannot distinguish", and state n.
- **Headline (tutor, designer).** "No rivals at the top" and "nine-tenths" are stronger than the body ("among the makers that publish"); 90% is the FY2025 peak (83%, 82% and 87% in FY2023, FY2024 and the first half of 2026). The first screen and the strip are about geography, so the headline's first clause is unsupported until the third screen.
- **Company economics (finance, 8.3).** Contract liabilities shown selectively: the total fell from €19.4bn to €17.4bn in the first half while receivables rose from €3,023m to €7,253m and €9,253m, so part of the third-quarter rise is invoiced, not paid; third-quarter net income includes a €509.7m gain on equity investments. Missing: nine-month cash from operations against net income, the 2030 range and margin guidance, the €12bn buy-back, the fall in immersion machines in the first half of 2026 (56 to 40, €970m), which shows immersion was not rationed and sharpens the reply to the objection.
- **Designer (7.5).** Lead chart sub-labels overprint between about 765px and 814px wide (a rendering bug; 26 other widths clean). The lead title does not say kept pace with what, and its 40-word subtitle should be one line. "The view" is a third of the page and gives six "elsewhere" shares in prose: replace with one small table by measure and period. Label the two fourth-quarter peaks and the FY2023 point on the quarterly chart. One name for one thing ("Year to June 2026 / To June 2026 / To Jun 26 / mid-2026"; "place / ship-to location / destination / region"; "rivals: none reported / rivals 0 / n/r"; the strip's "What would disprove it" against the heading "What would show the claim to be wrong"). Sentences that cannot be read once (five listed). About 26 phone screens.
- **Smaller (fact-checker).** "Machines sold, units" are lithography machines only, while "Machine sales" include measuring and inspection machines: rename the row. The chart title "South Korea's rose from 28% to 43%" needs "since the second quarter of 2024" (the line starts at 19%). Print the three service shares (24%, 22%, 26%). ASML names Applied Materials and KLA-Tencor as competitors in applications that support patterning, which is broader than the 3% class. The Sources line cites Canon documents the page no longer uses. EUV at 48% of machine sales beside €11.6bn of €24,474m (47.4%): both are ASML's printed figures; say so.

## Round 9 (17 December 2026, v9, run 12)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.2 |
| Finance professional | 7.9 |
| Sceptical academic economist | 7.3 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.9** |

Not published: average below 9.0, three scores below 8.0, and the fact-checker listed statements that do not match the data (hard rule). Fact-checker: about 320 figures and statements checked; 750 cells of the quarterly file against all twelve statements with no difference; all ten quarterly slides and both yearly slides read as images; every quotation verbatim; **no number disagrees with a raw file or a source document**. What did not match were words and one description: the lead chart's screen-reader text still said the United States was named under each bar (the labels show EMEA; all five reviewers found it); "nearly all of it in the third quarter" (third-quarter cash from operations, €11,798m, is more than the nine-month €11,315m); "most of the extra money came from a few dear ones" (EUV's +€2,030m is more than the whole €1,508m rise in first-half machine sales); "the band is twice that" (2.5 times); the €44bn to €60bn range was repeated in January, not first given then; the reply said immersion machines were not rationed, while ASML's shortfall statement covers both EUV and immersion capacity. All were corrected in the draft after the round (below); the corrected text has not been through a panel.

What changed from v8 to v9: the test made independent of China (elsewhere's share of second-half sales outside China: wrong above 33.5%, stands below 31.5%), every cut of elsewhere's share in one table, parts of elsewhere to one decimal, the first-half 2026 growth by place (South Korea +€2,672m of +€2,660m) with the memory link as the hypothesis and EUV as the rival, both sides of contract liabilities, receivables, immersion against capacity, "no reported rival" in the headline, point labels on two charts, the bar-label overprint fixed.

Main points (all five reports):
- **Claim and test are different propositions (economist).** "Had gained no share by mid-2026" describes data already on the page and cannot be wrong; the test is a forecast about the second half of 2026 and never touches the South Korea half. Word the claim as the forecast: in the second half of 2026 sales elsewhere will not grow faster than sales to Taiwan and South Korea. Add a test for South Korea (tutor).
- **"The growth of 2026" was first-half only (tutor, finance, economist).** Nine-month sales rose €6,806m; the third quarter alone added €4,146m (61%) and has no figure by place. The match of €2,672m to €2,660m is netting: South Korea was 77% of gross increases, Taiwan 22%. Corrected to "the first half of 2026" after the round.
- **The test is comfortable (economist, tutor, finance).** With China at its first-half share, elsewhere needs about €7bn to €8bn in the second half, against €3.7bn and €5.0bn before; the statistic's past year-on-year changes were +10.6, -8.7, -5.3 and -11.8 points, so a one-point band is inside the noise and with no trend the claim passes about half the time. Say a pass is weak evidence (done after the round) and add a euro-growth reading. The early reading may not come in January: the January 2026 deck had only the yearly slide and the fourth quarter of 2025 appeared in April (corrected).
- **"On any measure" missed one (tutor).** Service and upgrades elsewhere, as all sales less machine sales in first halves: €673m, €906m, €1,340m, or 24%, 22%, 26% of all service, while machine sales elsewhere fell from about €2.0bn to €1.7bn. Elsewhere bought upgrades, not machines. Restored as a paragraph after the round; SOURCES.md still said the figure was quoted when v9 had cut it.
- **Memory and EUV are one reading, not rivals (tutor, economist).** In the first half of 2026 memory machines rose €2,223m, EUV €2,030m and South Korea's machine sales about €2,290m; memory units rose only 84 to 94. EUV against South Korea alone is 0.77 (0.42 with China held fixed, 0.83 with memory held fixed); the page compared memory with South Korea and EUV with Taiwan plus South Korea. The 0.62 without 2026 has an interval of -0.15 to 0.92. The "30% by chance" assumes a fall half the time; at observed rates it is about 46%.
- **"EMEA nil" and "Europe dropped out" (tutor, economist).** True of chart labels only; of all first-half sales EMEA took €407m (2.2%) in 2026 against €362m in 2023. Corrected to "no labelled share" with the all-sales figure.
- **Company economics (finance, 7.9).** The 2025 report splits cost of sales (machines €11,384.0m, service €4,025.3m): gross margin 53.5% on machines and 50.9% on service (52.2% and 48.2% in FY2024). Service supplied €1,152m (43%) of the first-half rise. Receivables sold: €1,469.5m in the first half of 2025, €370.2m in 2024, nil in 2026, which bears on the jump in receivables. Missing: inventories, a dividends-and-buy-backs row, High NA revenue per machine. "I would lead with memory and upgrades concentrated in Korea, paid for partly by a €5.7bn jump in long-dated prepayments just as ASML stopped publishing orders."
- **Designer (7.6).** The lead chart misses the phone's first screen (plot starts at 628px); drop the EMEA sub-labels, which also touch at 320px. The first screen makes four points (rivals in the headline, 17% in the chart, South Korea in the claim, EMEA under the bars) and the best evidence, South Korea's +€2,672m, is not charted: draw it as a four-bar change chart. In the quarterly chart the title names China and South Korea, both drawn in red-family lines; give navy to South Korea. "The view" is 5,600 of 15,300px with four tables; about 27 phone screens; "about a quarter fewer numbers in the prose". Mixed precision (17.0 beside whole numbers) reads as false precision. "Elsewhere" appears in the strip before it is defined.

## Round 10 (17 December 2026, v10, run 13)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.2 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.6 |
| Editorial and visual designer | 8.0 |
| **Average** | **8.0** |

Not published: average below 9.0, two scores below 8.0, and the fact-checker listed statements that do not match the data (hard rule). Fact-checker: about 70 figures recomputed with its own code, raw rows checked against the interim reports, decks (slides rendered) and statements; all four charts' titles, labels, alt texts and source lines match their files; every quotation found. **No number disagrees with a source.** Statements that did not match: "in FY2025 the reverse" (logic rose €2.9bn but memory fell only €0.15bn, 8,574 to 8,420); "the older classes ... By count ASML sold only 56%" (56% is all classes; the three older classes give 36%, 148 of 409); free cash flow in the five-year table is not the difference of the displayed rows in FY21 and FY25 (9,906 against 9,907; 11,027 against 11,028); "names AI-related DRAM as a driver of its growth" (the report says AI growth is enabled by advanced logic and AI-related DRAM); the test table's "€10.8bn if guidance is met" omits the assumption that China keeps its first-half share.

What changed from v9 to v10: the claim made a forecast with two tests (South Korea more than half of the second-half rise outside China, wrong below 48%; elsewhere's share outside China, wrong above 33.5%); lead chart of the first-half change by place; memory, EUV and South Korea as one reading with a new two-line chart; service row; margin by line; receivables sold; capital returned; cut to about 2,500 words of prose.

Main points (all five reports):
- **One half-year on one base (economist 7.6).** South Korea's part of the rise outside China is 77% against H1 2025, 49% against H1 2024 (Taiwan 43%), 92% against H1 2023 and 34% FY2025 on FY2024. The first half is 22% of the guided full-year rise; Q3 (+€4,146m) has no place figure. "ASML's 2026 boom is South Korea's" outruns that. Test 1 is equivalent to South Korea keeping about 41% of second-half sales outside China (46.6% in H1 2026); a flat South Korea fails it while still being the largest contributor. A Korean year-end lump of about €3.1bn (13 EUV machines) passes both tests; a €2bn US lump fails test 2. "As argued below" treats the hypothesis as argued; "not widening ASML's market" should be "across places". Searched again for the Q3 2026 presentation after this report: not found on ourbrand.asml.com.
- **No floor for test 1 (tutor 8.2).** A share of a rise needs a minimum rise; say what an undecided band means for the verdict; name the guidance and China assumptions in the strip; plain words for intervals and partial correlations (and say the 46% assumes independence); the "so what": a Korean boom means 2026 rests on a few memory buyers (two largest customers 38%), the most cyclical part of the industry; the elsewhere grid mixes too many bases.
- **Thesis is consensus; the cash model is not explained (finance 7.6).** Prepayments fund working capital (five-year FCF 111% of net income, Q4 cash, +€5.7bn long-dated contract liabilities in Q3 while receivables rose €2.0bn): say so in "How it makes money". Returns against FCF (€8,500m is 77% of €11,027m) and the €12bn buy-back programme to 2028. Tests use total sales including service, spread by installed base, which biases test 1. The novel point is that elsewhere is flat: US first-half sales €1,942.8m then €1,939.6m. Memory unit counts include metrology machines.
- **Designer (8.0).** The first screen says the same thing three times and not the forecast: give the chart title the 77% and the standfirst the bet. Lead chart labels "Taiwan" and "Elsewhere" touch at 320px. Taiwan and China are two reds in the quarterly chart: China in slate. The grid table breaks on phones ("no figure", "test 2" wrap). Rename the h3 "What would disprove it" (it repeats the strip label). "€1469.5m"; "-0.15" with a hyphen; "rivals: 0 sold" against "n/r" in the table; FY21 hidden at 320px while the text quotes its growth.

## Round 11 (17 December 2026, v11, run 13)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 8.0 |
| Sceptical academic economist | 7.9 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 7.5 |
| **Average** | **7.9** (7.94) |

Not published: average below 9.0, three scores below 8.0, and the fact-checker listed statements that do not match the data (hard rule). Fact-checker: over 90 figures recomputed with its own code, raw rows checked against the interim reports, rendered slides, five-year tables and Q3 2026 statements; every quotation found; all charts match their files. **No number disagrees with a source.** Did not match: "roughly its first-half share" (the 40–42% needed is 5–6 points below 46.6%); the downloadable five-year CSV still had free cash flow 9,906 and 11,027 where the table shows 9,907 and 11,028; "0.4 for test 2" is the precision of the 2025 base (the 2026 figure is about 0.3). Finance: the first-half 2026 cash outflow (€483m) is the US GAAP figure while the balance sheet cited is the EU-IFRS interim report (€481.5m there): label the basis.

What changed from v10 to v11: corrections from round 10; base dependence of the 77% shown (49%/43% from 2024, 92% from 2023, 34%/78% for FY2025); test 1 restated as a share (40–42% of second-half sales outside China) with a void rule and verdict rules; lumps both ways; service bias; prepayments as the business model; returns against free cash flow; the US flat; chart title with the 77%; China slate in the quarterly chart.

Main points:
- **Economist (7.9).** Test 1's undecided band sits on the main rival: Taiwan and South Korea in step with elsewhere flat gives 48.6%, inside 48–52. Test 2's sentence made failure sound unlikely (in step already gives elsewhere €7.2bn). The strip reply deferred to the test; the quarterly shares (45%, 43%) answer "one lump". The memory hypothesis is never tested: add memory's share of second-half machine sales from the annual report's end-use split as a third test. If the second half grows in step, the full year still shows South Korea with about 44% of the rise.
- **Finance (8.0).** Same third test. "That is why free cash flow ... 111%" is causal without a bridge: build net income + depreciation − capex + change in contract liabilities − changes in inventories and receivables for FY2022 to FY2025, or soften. Upgrades lift margin now: Q3 2026 Installed Base Management €3.3bn against €2.76bn. Nikon forecasts 3 immersion machines; say that Chinese domestic lithography is not measured. The thesis is close to consensus.
- **Tutor (7.6).** "Memory, the part of chipmaking that has swung most" is contradicted by the page's own logic and memory swings. The reply deferred. "Roughly its first-half share" wrong. Say why the denominator leaves China out, near the top. "Rivals: none reported" against "rivals: 0 reported" read as the same.
- **Designer (7.5).** At 320px the five-year table drops FY21 while the text quotes FY21 three times. Test rules read as broken conditions ("wrong if ... and stands above"). Table notes are set as 18px body prose; they should be notes (sans 13px slate). The page is about 37 phone screens at 320px: cut the cash detail to two sentences and give the tests their own H2. Lead chart "S. Korea" wraps at 320px.

## Round 12 (17 December 2026, v12, run 14)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.3 |
| Finance professional | 8.0 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.9 |
| **Average** | **8.0** (8.04) |

Not published: average below 9.0, two scores below 8.0, and the fact-checker listed statements that do not match the data (hard rule). Fact-checker: over 80 figures recomputed from the raw files with its own code, raw rows checked against the three interim reports, the 2025 annual report, five rendered slides, the Q3 2026 statements, Canon and Nikon; every quotation found; every chart's title, labels, description and source line match its file. **No number disagrees with a source.** Did not match: the €3.1bn lump "more to South Korea" passes test 1 only if it comes out of the guided total (on top of in-step growth it takes about €4.3bn; the €2bn US case gives 38.1% on top, 38.6% within, fails both ways); "the margin reached 57.5% against 51.6%" is the group's gross margin, not the service margin (all five reviewers found this); "under export rules" (ASML's release of 15 October 2025 puts the expected China fall down to lower demand from Chinese customers); "gives 37%" is a share of the rise, read as a share of sales; "memory's count, measuring machines included" (logic's count includes them too); "upgrades have grown faster" (the series is all service and field-option sales); "the second half will look the same" (the tests ask for less); the koreamemory chart title (opposite moves in two of nine changes); €3,490m against an exact €3,489m; two analytical tables with no download; SOURCES.md still calls chart_elsewhere_years.csv the lead chart.

What changed from v11 to v12: a third test on end use (memory's part of the rise in second-half machine sales, from FY2026 results in € million; record typed from the 2024 and 2025 interim reports: 70%, 20%, too small, 147%; in step 32%); "The three tests" as its own section with one table of thresholds and one of each statistic's own past; table notes in caption style (build.py "^ " paragraphs); the five-year table hides FY22, not FY21, at 320px; Q3 2026 upgrades; cash detail cut.

Main points:
- **Economist (7.6).** The verdict rule ("stands if no test fails and at least two pass") lets the claim stand without test 1: tests 1 and 3 share a denominator, Korea and Taiwan in step with elsewhere flat gives test 1 48.6% (undecided) and test 3 16.8% (pass). No test ties memory to Korea: memory share minus Korea share runs 18, 18, 21, 14, 2, 12, 17, 8, 6, 6, so the 0.84 correlation is close to compositional. The reply answers "one lump", not "kind base": a base-free measure is Korea's share of first-half sales outside China (32.0, 43.9, 37.7, 46.6%), only 2.7 points above 2024. State the tests as comparisons (memory's rise bigger than logic's; Korea's bigger than Taiwan's and elsewhere's together). New data suggested: Korean and Taiwanese customs imports of lithography machines (HS 848620) from the Netherlands; the Q3 2026 deck.
- **Tutor (8.3).** Group margin wording; the reply; "37% of the rise"; "What passing takes" too dense for a sixth-former (lead with one plain sentence); define gross margin, operating margin, net bookings, basic EPS; the band note reads as if the bands were the rounding error.
- **Finance (8.0).** Group margin wording; restore ASML's Q3 2026 statement that planned supply for 2027 and 2028 will not fully meet demand (bears on rationing); 9M 2026 against 9M 2025 (sales 22,949 to 29,755, gross margin 53.1 to 55.0, operating margin 34.3 to 39.6; Q3 includes a €509.7m gain); net cash at one date; thesis close to consensus, no "so what" for 2027.
- **Designer (7.9).** About 23 phone screens at 390 and 28 at 320. "What passing takes" should be a table (needed in H2 2026, H2 2025, H1 2026). Phone tables wrap badly ("31.5–", "Test / 1"); short headers and no-wrap numbers. FY22 hidden at 320 while the text cites FY2022. Lead chart "Korea" against "South Korea" elsewhere; China and Elsewhere 4px apart at 320. The quarterly chart gives Taiwan the accent though the title is about China and South Korea. Evidence cell repeats the bar labels.

## Round 13 (17 December 2026, v13, run 14)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.2 |
| Finance professional | 7.4 |
| Sceptical academic economist | 7.5 |
| Fact-checker | 8.7 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.9** (7.92) |

Not published: average below 9.0, three scores below 8.0, and the fact-checker listed statements that do not match the data (hard rule). Fact-checker: about 120 figures recomputed from the raw files with its own code; raw rows checked against the three interim reports, three rendered slides, the 2025 annual report, Canon, Nikon and the Q3 2026 statements and release; every quotation and paraphrase supported; charts and both new table files match. **No number disagrees with a source.** Did not match: "none is taking ASML's customers" (ASML's share of KrF units fell from 75% to 61% and of i-line from 26% to 21% between 2023 and 2025); the koreamemory title "has closed in on it" and the gap sentence leave out 2025 (gaps 2, 12, 17, 8; Q1 2025 was narrower than 2026; the designer and economist found it too); memory "about €7.1bn" is on the Q4 guidance midpoint, not the stated €44.5bn (€7.15bn, so €7.2bn); "Test 1 passes when South Korea's rise is bigger than..." describes the 50% line, not the 52% hold line; "about €4.3bn" lump is 51.99% at exactly €4,300m (threshold €4,302m); the claim's "other places gain no share" against a test that fails only above 33.5% (32.5% a year earlier); the rail's "All 34 files" against 36 CSVs on the data page, which files the two table downloads under raw series. Economist: "about €9bn" for South Korea is €9.35bn at the 42.1% pass share.

What changed from v12 to v13: the corrections of round 12; a stricter verdict rule (tests 1 and 2 must both pass; test 3 must not fail); the tests stated as comparisons; a table of the shares needed to pass; a base-free reply in the strip; the correlation recast around the overlap of the two splits; nine months of 2026; net cash at 28 June 2026; ASML's 2027–2028 supply statement; terms defined; phone tables reworked.

Main points:
- **Economist (7.5).** Test 2 is set on a trough (memory 32.3% of H2 2025 machine sales, ten-quarter average 39.6%): a return to its average share passes it (about 56% of the rise), so it cannot tell a boom from a return to normal; add a level condition. Test 3's base (32.5%) is swollen by a Q4 2025 lump and elsewhere's second-half share is already falling (44.3 to 32.5): "holds" is roughly the trend; elsewhere could rise from 19.8% in H1 to 31% in H2 and still "hold". China is inside test 2 and outside tests 1 and 3: if China's fall is in logic, it lifts memory's part. One lump can decide test 1: require South Korea's Q4 2026 share of machine sales from the Q4 presentation too. Upgrades were 36% of the nine-month rise (€2,479m of €6,806m): an upgrades rival none of the tests isolates. The tests check three separate facts, not the joint hypothesis.
- **Finance (7.4).** The balance sheet is a quarter old: at 27 September cash and short-term investments were €12,735m and long-term debt €1,963m. 2026 cash flow is missing (first-half operating cash about −€0.5bn as receivables rose and current contract liabilities fell; Q3 +€11.8bn; buy-backs €4.1bn); factoring flattered FY24 and FY25 operating cash. The claim's comparisons are with the same half a year earlier: say so. Test mechanics crowd out the margin bridge into 2026 (Q4 gross margin guide of about 57%) and the 2027 implications (orders for 2029–30, supply short in 2027–28, long-dated contract liabilities +€5.7bn). "The count rose too" when FY2025's fell.
- **Tutor (8.2).** The tests check a narrower claim than the hypothesis: say the forecast is descriptive and the hypothesis is the reason given, or drop EUV from it. Open the tests with a three-line plain summary and move band arithmetic and void rules to notes. Evidence: memory rose more than all machines "because logic fell €715m". The reply concedes without a conclusion. The quarterly chart title's "28% to 43%" is from Q2 2024, not the line's start. "1 means they always move together" is loose.
- **Designer (7.8).** About 24 phone screens at 390, 34 at 320. Title and dek both open with the 77%: let the chart title add the China fall. "(Other on narrow screens)" is a build note: "Elsewhere" fits at 320. The tests section runs five phone screens; mixing parts of a rise and a share in one table. The Fails/Holds table is 720px wide beside two 884px tables. "Each statistic on its own past:" reads as a stray line. No table captions. Class chart labels stack three or four lines on phones.

## Round 14 (17 December 2026, v14, run 15)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.1 |
| Finance professional | 7.4 |
| Sceptical academic economist | 7.6 |
| Fact-checker | 7.8 |
| Editorial and visual designer | 7.4 |
| **Average** | **7.5** (7.46) |

Not published: average below 9.0, every score below 8.0, and **the fact-checker found figures that do not match the data (hard rule)**: "Nikon ... sold none in its last three years" (Nikon's table gives 11, 3 and 0 for the years to March 2024, 2025 and 2026; the sentence was shortened from v13 in this version and lost its figures; the tutor found it too); "Bands for tests 1 and 3 are two points wide" (test 1's is four); "lift memory's share by about 6 points" (the gap between the lines is 6.5; the script's 6 is a different quantity, 5.6); buy-backs €6,148m where the rows sum to exactly €6,148.5m (half-up gives €6,149m); "€-483m" for −€483m. Statements that go further than the data: "That is why free cash flow ... 111%" (inventories doubled too); rationing "fits EUV" with 29 a half against about 65 a year; the 2027 paragraph's "led by a few memory makers in one country"; the claim's "gain no ground" against a test that holds up to 26.2%. About 60 figures recomputed; raw rows checked against interim report 2026, the factoring notes, Q3 2026 statements and releases, Euronext, Nikon, Canon and three rendered pie charts.

What changed from v13 to v14: test 2 a level (fails at 41.8% or less, holds above 48.3%, China's fall allowed for); test 3 against both halves (fails above 28.2, holds below 26.2); test 1 guard (South Korea at least 28% of machine sales in each of Q3 and Q4 2026); upgrades as a rival; forecast called descriptive; 2026 cash, the balance sheet at 27 September, Q4 guidance, a 2027 paragraph; competitors and risks cut; body about 2,450 words (v13 2,870); record table every half-year since 2023.

Main points:
- **Economist (7.6).** Test 3's fail line (28.2) sits inside the seasonal range (rises of 7.4 and 10.5 points): at the 2024 rise it fails while elsewhere is still below its year-earlier share; fail only above first half plus the larger rise (30.3). "At most 46.7%" is a conditional value (China all logic in both halves), not a bound; a changed China mix can pass test 2 with nothing outside China changing. The broad-base rival is about customers, not places: test it on the two largest customers' share in the FY2026 annual report (38.0% in FY2025). The claim ("no ground") and the rule (test 3 may be undecided) disagree. Record table's H1 2024 dash unexplained (a fall). Test 1 judged sound.
- **Finance (7.4).** The Q3 2026 split by place may exist (not found again: web search restricted to ourbrand.asml.com, 17 Dec). Order book missing (backlog €38.8bn at end-2025; bookings not given in 2026). The up to €12bn 2026–2028 buy-back programme is the context for €6.1bn. Receivables tripled in Q3 (€3.0bn to €9.3bn): Q3 cash is not repeatable. Test 1 passes at 42.1% though South Korea had 46.6% in H1: say so. "Elsewhere, %" in the first-half table is a share of all sales; the tests use sales outside China. Thesis close to consensus.
- **Tutor (7.1).** The Nikon error. 48.3% in the strip unexplained beside 41.8% in the disproof line. "Elsewhere" means two measures. Tests section too compressed (equivalent shares, the China adjustment, the seasonal line); "base", "undecided" undefined. The "46% by chance" sentence states no assumption or conclusion. "A referee's notebook": cut a table.
- **Designer (7.4).** About 21 phone screens at 390, 27 at 320. Two numbers for test 1 (52% and 42.1); drop row 1 from the pass table; the record table's South Korea column mostly dashes. Phone class chart "EUV 0" against "n/r". Strip decodes poorly (48.3 unexplained, reply's figures without years). "2026 so far" and "Cash in 2026" carry 11 and 13 figures in prose: a small table. Tests table 720px beside 884px tables.

## Round 15 (17 December 2026, v15, run 15)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.8 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.3 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.6 |
| **Average** | **7.7** (7.74) |

Not published: average below 9.0 and four scores below 8.0. Fact-checker: more than 60 figures recomputed with its own code; raw rows checked against interim report 2026 (all eight region rows, end use, factoring notes 2024–26), Q3 2026 balance sheet and release, three rendered pie charts, the FY2025 five-year table, Canon p22, Nikon section 6, Euronext. **No figure disagrees with the data or a source.** Statements that go further than the data: South Korea's "about 32% of first-half service" is an estimate (sales by place less machine sales by place), not a published figure; "before 2026, at most 41.8%" holds for half-years since 2023 only (46% in Q2 2024 by quarter); "a year or more" before delivery is not in a cached source, and "helps explain" free cash flow has no contract-liability series behind it; "agrees" in the reply (32.0, 43.9, 37.7, 46.6 is not a steady rise); receivables sold "to banks" (source: factoring arrangements); "in 2026, none" covers the first half only; ASML credits upgrades with the margin "above guidance", not the margin; "spreading across many customers" (ASML: extending to more customers); the 2028 capacity: ASML was investigating the 30%. Download table_tests_record.csv lacks the H1 2024 "fall".

What changed from v14 to v15: the round-14 corrections (Nikon 11, 3, 0 and a forecast of 3; band widths; 6.5-point China gap; €6,149m; −€483m; Q4 margin guidance from a data file); test 3 holds below 27.2 and fails above 30.3 (first half plus the smaller and larger second-half rise); all three tests must hold; test 2's in-step figure stated as conditional on China's mix; the broad-base rival read on the two largest customers' share (38.0%); rationing at 58 a year against about 65; receivables, the €12bn programme, the €38.8bn backlog, a nine-month table; "Where the lines come from" in place of the pass table.

Main points:
- **Economist (7.3).** Test 2's "record" is not a record outside China under the page's own all-logic assumption: memory's share of machine sales outside China was 82.0% in H1 2024 against 59.6% in H1 2026; it is a record only if about 30% or more of China's buying was memory. Restate test 2 outside China across a range of China's memory share (say 20–50%), or drop "record". Test 3 can hold while elsewhere's sales grow 94% (a Korean lump dilutes the share): add a condition in euros; the year-end rise as a ratio (×1.29, ×1.31) gives lines of 25.6 and 25.9, stricter than 27.2 and 30.3. Test 1 is set on a soft base (H2 2025 32.8%): 42.1% is below H1 2024's 43.9%; add a sequential condition and soften "goes the same way". The reply gives the objection away. Verdict rule silent on a void test 1; the quarterly condition is weak. Good: in step fails 1 and 3; reverting to the 2024–25 mix fails; repeating 2025's year-end shift is undecided on 1 and 3.
- **Finance (7.6).** The Q3 2026 split (half the forecast window) is missing: say plainly that half the period is reported but not seen. The real objection is a second-half shift back to Taiwan and logic (Taiwan 78% of FY2025's rise; logic's count rose 157 to 180 in H1 2026). Return on equity (equity in raw_asml_quarterly.csv; FY25 about 50%) and net cash at 27 September. Full-year gross-margin guidance moved to about 56%: the margin and operating-leverage story deserves more than a clause. State China's assumed share behind €9.3bn and 42.1%. "€2.0bn" lacks its sign; non-breaking minus.
- **Tutor (7.8).** Objection and reply: plain words ("77% depends on comparing with 2025; against 2024 it is 49%") and a reply that says what the numbers show (a level at a high, not a break). The Korea–memory chart shares a common cause (China's share fell 49% to 14%): draw them with China taken out, or give the chance of 7 of 9 same-direction moves (about 9%). Say that South Korea's €2,672m rise exceeds ASML's whole first-half rise (€2,660m). "Record" vs 48.3 < 49.8. The note under the tests table runs wider than the text column at 1440.
- **Designer (7.6).** About 22.5 phone screens at 390, 39 at 320. Standfirst, lead chart title and evidence box all open with "77%": the standfirst should carry the forecast and its date. The record table's South Korea column has two numbers in seven; "33%" for test 1 in step against "–" in the table. Tests section about six phone screens of derivation after the table: cut to the table, one paragraph and the rules. Phone class chart labels ("n/r", "rivals 3") lose "sold"; the quarterly chart title runs three lines (five at 320). Below 768px chart titles render 21px and section headings 26px.

## Round 16 (17 December 2026, v16, run 16)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.2 |
| Finance professional | 7.3 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 8.4 |
| Editorial and visual designer | 7.7 |
| **Average** | **7.8** (7.80) |

Not published: average below 9.0, three scores below 8.0, and **the fact-checker found figures that do not match what a reader can redo (hard rule)**: test 3's lower line 25.6 against 19.8 × 1.29 = 25.5 (the unrounded ratio is 1.295; the designer found it too); the Korean lump "about €4.4bn" where the crossing is €4.30bn (the script rounded up); "at least 29%" where the crossing is 29.3% (at 29% H1 2024 is still higher); the strip reply's "test 1 cannot hold" if Taiwan takes more than half is not certain if elsewhere falls. The economist found "would give memory 46.7%" stated as the value if China's mix is unchanged, where 46.7% is the all-logic maximum (33.4% at a 30% memory mix). About 45 figures recomputed by the fact-checker; raw rows checked against interim reports 2024–26, Q3 2026 statements, three rendered slides, Nikon, Canon, Euronext, the annual report and the guidance history; quotes found in their sources.

What changed from v15 to v16: test 2 read outside China across China's memory share (table); "record" dropped; test 3 on the stricter of points and ratios (holds below 25.6, fails above 30.3); the Taiwan-and-logic objection in the strip; return on equity; margin guidance through 2026; rules for a void test 1 and which document settles which test; a shorter tests section; standfirst with South Korea's €2,672m against ASML's €2,660m.

Main points:
- **Economist (7.4).** A usual year end lands undecided on all three tests, and test 3's hold line sat below the smaller usual gain while the claim said "no more than at a usual year end": incoherent. Test 3's lines picked from four rules to widen the band; 2024's year end carried one US quarter. Test 2 can pass if China (all logic) falls below about €1.5bn. Verdict gaps: the quarterly condition if the split is never published; its basis (ship-to machine sales) differs from test 1. Rivals discussed but not in the rules: say so. Credit: candour on the base, test 1 as a share, the mechanical outcomes all correct.
- **Finance (7.3).** Cash: the current contract liabilities fell €16.0bn to €13.9bn in H1, which with receivables explains the outflow; nine-month free cash flow includes long-dated prepayments. The investor's objection is lumpiness (seven extra EUV machines, about €2.0bn, against South Korea's €2.7bn rise). ASML's Q3 order-book statement and 2029–30 interest bear on the broad-base rival. Settlement is January to March 2027, not "from late January". Thesis close to consensus.
- **Tutor (8.2).** Test 2's upper line cannot be redone (the €19.0bn second-half machine sales is not stated). The standfirst's "goes the same way" claims more than test 1 checks. "Its best in 2023–25" vs quarterly 46%: say half-year. Define terms; "Three other accounts" followed by four.
- **Designer (7.7).** The first screen gives the main fact three ways (headline, €2,672m > €2,660m, 77%); use the chart's measure in the standfirst. About 22 phone screens at 390, 39.5 at 320; cut "What each test guards against", "What can mislead" and the cash passages. Disproof should say the band between lines is undecided.

## Round 17 (17 December 2026, v17, run 16)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.3 |
| Finance professional | 7.4 |
| Sceptical academic economist | 7.3 |
| Fact-checker | 7.6 |
| Editorial and visual designer | 7.3 |
| **Average** | **7.4** (7.38) |

Not published: average below 9.0, every score below 8.0, and **all five reviewers found the tests table giving test 3's holding line as 25.6% where the text, band and derived figures use 27.2% (hard rule)**: the table was built in the script before v17 reset the line. The fact-checker and finance reviewer also found the nine-month buy-backs at €6,149m where the cash flow statement's nine-month column gives €6,148.4m, and "€19.0bn" second-half machine sales described as the fourth quarter "at the middle of ASML's guidance" (the Q4 midpoint gives €18.9bn; €19.0bn is full-year midpoint less nine months). About 40 figures recomputed by the fact-checker against raw CSVs and the PDFs; quotes found.

What changed from v16 to v17: test 3 on one rule (points; holds below 27.2, fails above 30.3; claim "less than at either of the last two year ends"); exact lump crossing (€4.3bn); test 2's €19.0bn assumption, "at most 46.7%", the €1.5bn China case, "more than 29.3%"; rules for an unpublished quarterly split; current contract liabilities; lumps given scale (7 more EUV machines, €2,030m); standfirst on the 77%; dated China outlook.

Main points:
- **Economist (7.3).** The table contradiction. Test 2's upper line mixes bases (the record half had its own China content); put test 2 on one basis (memory outside China over a band of China's mix). Test 1 at its holding line lets South Korea take only 32% of the rise from the first half: the boom could widen from H1 to H2 and still pass. The forecast may never "hold" if the Q3 and Q4 splits are not published. Rivals untested; Micron and Korean US fabs count as elsewhere, so a wider memory boom fails test 3 while the hypothesis is right. Credit: test 1's threshold robust to China (39–43%), mechanical cases handled. "Collapsed into a nowcast"; "needs pruning, not more clauses".
- **Finance (7.4).** Says a Q3 2026 presentation exists (searched again on ourbrand.asml.com this run: not found, the fifth run). Read the order signal (long-dated contract liabilities +€5.7bn in Q3 with ASML's supply statement) and say what a memory-led boom means for cyclicality. Split the five-year cash gap into its parts from the cached statements. State net cash (about €10bn with the current-debt caveat). Thesis near consensus.
- **Tutor (7.3).** The table contradiction; define "in step", "holding line", "part of the rise", "year end"; 34% + 78% needs elsewhere's −12%; disproof box should carry the holding lines; "gain" reads as growth.
- **Designer (7.3).** The table contradiction; about 24 phone screens at 390 and 38 at 320: put the derivations behind a "How the lines were set" disclosure or on the data page; standfirst to two sentences so the lead chart fits the phone's first screen; oxblood means China in one chart and memory in the next; tables of short content at 884px.

Corrected in the draft after the round (not reviewed): the tests table rebuilt after the v17 lines (`table_tests17`, asserted); buy-backs and dividends from the nine-month column (€6,148m; €8,525m), typed into raw_asml_other.csv; the €19.0bn described as full-year midpoint less nine months; elsewhere's −12% beside 34% and 78%; "can then only fail or stay undecided"; receivables sentence softened; "rests on memory makers"; the joint-fall chance flagged for small moves; class chart title "in their latest year".

## Round 18 (17 December 2026, v18, run 17)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 8.0 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.8 |
| Fact-checker | 9.0 |
| Editorial and visual designer | 8.2 |
| **Average** | **8.1** (8.12) |

Not published: average below 9.0 and two scores below 8.0. **No figure mismatch** (the fact-checker recomputed about 60 figures with its own code, checked raw rows against the PDFs and found every quote; the other four found none either). Best average so far to two decimals (v7 8.10).

What changed from v17 to v18: a pruning rewrite. Two tests (South Korea's part of the second-half rise outside China; memory's share of machine sales); the elsewhere test and the quarterly condition dropped; the derivations, lumps, China caveats and the record table moved into a native fold-out ("How the lines were set, and what could mislead"); net cash estimated (€10,037m); memory's half-year range (22.5% to 49.8%) as a risk; memory drawn in a different line style from China; 17,458px at 390 (v17 about 24 phone screens, v18 about 21).

Main points:
- **Economist (7.8).** Test 2 can pass mechanically (China all logic and below about €1.5bn): give it a void rule. The strip's reply argues from the first half; say how big a swing test 1 catches (fails if South Korea's second-half sales grow under about 25% on the first half while sales outside China grow about 46%). Taiwan and South Korea in step with elsewhere flat gives 48.6%, inside the band: say so beside the broad-base account. Give the €3.1bn within-guidance lump as well as €4.3bn on top. Note the Korea–memory co-movement survives controlling for China (0.87). Claim mostly persistence.
- **Finance (7.6).** Narrow, near-consensus view; draw the cash and orders story into the view (long-dated prepayments €3.6bn to €9.3bn; receivables tripled with no factoring; upgrade-led margin; 2026 guidance already at the bottom of the 2030 range of €44–60bn; 30% more capacity planned for 2027). Net cash beside customer prepayments. Rivals' KrF and i-line units rose (214 to 258) while ASML's fell (239 to 132). "Logic's machine count" includes measuring and inspection systems. Label interim (EU-IFRS) balance-sheet figures. Market value an orphan.
- **Tutor (8.0).** Test a rival (the two largest customers' share against 38.0%); test 1's mildness (about 42% of sales outside China, below 46.6%) belongs in the main text; plainer wording for the disproof and table note; define factoring; "the FY2026 annual report gives" should be "will give".
- **Fact-checker (9.0).** "Highest share outside China" covers only the five half-years since 2024; the €4.3bn lump puts the total above guidance (say so); "roughly halved" is by whole-percent shares; "under a third" for 31%.
- **Designer (8.2).** Keep the key caveats visible and fold only the arithmetic; the first-half table's bold row (elsewhere's share) and the rail's "elsewhere" table are leftovers; the record table is mostly dashes; rival accounts as bullets; tense of "gives".

## Round 19 (17 December 2026, v19, run 17)

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.9 |
| Finance professional | 7.6 |
| Sceptical academic economist | 7.5 |
| Fact-checker | 8.9 |
| Editorial and visual designer | 8.0 |
| **Average** | **8.0** (7.98) |

Not published: average below 9.0, three scores below 8.0, and **the fact-checker and designer found a figure that does not match (hard rule)**: the strip's "fails if South Korea's second-half sales grow under 25% on the first half" where the fail line (about €8,917m to €8,919m by method) is about 26% above the first half's €7,086m (25.4% from the billions shown). About 60 other figures recomputed independently, all correct; raw rows, pie charts and quotes checked.

What changed from v18 to v19: a void rule for test 2 (China's second-half machine sales below €1.5bn); the strip reply as the size of swing test 1 catches; persistence and the China case beside the tests; the broad base with Taiwan and South Korea in step (48.6%) and a customer reading against 38.0%; lumps both ways; the co-movement with China held fixed (0.87); "What 2027 rests on" with a second hypothesis; rivals' rising count in older machines; prepayments beside net cash; EU-IFRS labels; first-half table row; record table memory only; shorter class labels.

Main points:
- **Economist (7.5).** The strongest objection is China's mix, not a swing to Taiwan: memory's 49.8% is a record outside China only if over 29.3% of China's buying was memory (all-logic: 59.6% against 82.0% in H1 2024); put it in the strip with the 48.3% line as reply. The void rule uses H2 2025's mix outside China; with H2 2024's mix and China at €2.1bn test 2 passes at 52.5% unvoided. Test 1's holding level (about 42.1%) is below South Korea's 43.9% in H1 2024; say "year on year" and "the first half's mix persists". The two-largest-customers share rises mechanically as China shrinks: read it on sales outside China (47.7%, 53.6%). "One boom, seen three ways" asserts the hypothesis; rename.
- **Finance (7.6).** The claim asks little; the stronger finding (long-dated contract liabilities +€5.7bn in a quarter, receivables with no factoring) deserves a test (non-current contract liabilities at end-2026 against €9.3bn). Valuation context as plain facts (trailing net income; period-end shares). Unit prices (NXE about €231m, EXE about €396m, immersion about €83m in H1 2026). "Two classes", not "one class". Balance-sheet rows beside return on equity.
- **Tutor (7.9).** Evidence box should say memory's record is partly China's fall; the reply does not answer the objection; test 2's line mixes periods; no rival is tested against data now; the €3.1bn lump nets to about €2.1bn for South Korea.
- **Designer (8.0).** About 4,750 words, 22,600px at 320: too long; the strip's reply and disproof are the hardest text on the page; balance-sheet numbers repeated (put them in a small table); chart 2 labels in two forms, add ASML's count; the fold-out's note should be body text and the two-column table capped near 360px; table notes at 884px run 138 characters.
- **Fact-checker (8.9).** The 25% wording; "31%" is from rounded figures (32.4% unrounded; show millions or say "about a third").

Corrected in the draft after the round (not reviewed): the strip and fold-out say "under about 26%" (€8.9bn against the first half's €7,086m).

## Round 20 (17 December 2026, v20, run 18): the last round

| Reviewer | Score |
|---|---:|
| Economics admissions tutor | 7.6 |
| Finance professional | 7.5 |
| Sceptical academic economist | 7.4 |
| Fact-checker | 8.6 |
| Editorial and visual designer | 7.8 |
| **Average** | **7.8** (7.78) |

Not published: average below 9.0, four scores below 8.0. **No figure disagrees with the data or a source**: the fact-checker recomputed about 90 figures with its own code and checked raw rows, quotes and paraphrases against the PDFs; the others recomputed 30 to 40 each. Every reviewer noted the same rounding difference, which the house rule allows: €3,490m (the sum of the rounded bars) where the first-half table gives €3,489m (exact €3,489.2m).

What changed from v18 to v20: corrections and cuts only. The strip's objection became China's mix (memory's record outside China needs over 29.3% of China's buying to be memory), with test 2's void rule as the reply; persistence stated beside test 1; lumps both ways; rivals' share in KrF and i-line; the record table for memory only; and the round 18 and 19 wordings. The page was 17,998px at 390 (v18: 17,458px).

Main points:
- **Economist (7.4).** The strongest objection is delivery timing: South Korea led in Q1 2025 at 40% and fell to 19% the next quarter, and about €3.1bn (13 EUV machines) can flip test 1, while its band is about €0.43bn wide. Widen the band to cover one lump. No rival is tested formally, so make the top-two customer share a numbered test. Test 2's line mixes two bases. Wants Q3 2026 by place (a reviewer's statement that it exists; not found on ourbrand.asml.com in five runs).
- **Finance (7.5).** Fetch the Q3 2026 breakdown slide. Test 2's base case (46.7%) is inside its own undecided band. "The two classes where rivals are taking share" ignores ASML's 2026 KrF rebound (38 to 65 in the first half) and Canon's 2026 forecast. The view is consensus; memory's lead over South Korea's share narrowed from 14–21 points in 2024 to 6 in 2026 (an inference worth stating). The rail said 36 files where the data page lists 38.
- **Tutor (7.6).** The strip's reply does not answer the objection in plain words. "Mostly moved with" needs a size and a base rate. Of the €3.1bn moved, only about €2.1bn leaves other places. Put test 1's meaning (persistence) in the claim. Said the 2027–28 supply statement is customers' view; the Q3 2026 release has ASML's "we now expect", so the page's attribution stands.
- **Fact-checker (8.6).** "The FY2025 rise" should say "rise in gross margin". The 29.3% assumes the same fraction in every half-year: say so. Name the base of the 46.7%. Give €3,489m. Explain why market value uses average shares.
- **Designer (7.8).** The strip's objection and reply use the page's shorthand. The "2026 so far" block is five paragraphs. The class chart has three slivers (plot ASML's share of units instead). Figure and table widths are inconsistent at 1440. Five-year table row labels wrap at 390.

**Outcome: the 20-round rule.** No version reached the bar in twenty rounds. The best average is v18 (8.12), so v18 is published, with figure and wording corrections only (applied in run 18; listed in notes.md, "Published under the 20-round rule").

# First improvement (run 54, 19 December 2026): rounds counted afresh under the eight-round rule

v21: Canon's and Nikon's quarterly documents put the three makers on the same months (January to June 2025 and 2026) in "Position against competitors"; Nikon's immersion sentence checked against its November 2026 report; a sentence on test 2's likely result; share price to 18 December.

## Revision round 1 (v21, run 54): average 8.12, blocked (a false statement of fact)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 8.2 |
| Finance professional | 8.4 |
| Sceptical economist | 7.6 |
| Fact-checker | 8.2 |
| Designer | 8.2 |

No number on the page disagrees with the data (all five redid the new table, Nikon's regrouping included). Blocking: "The documents used do not say which chips these machines make" is false: Canon's FY2025 speech ties its 71-KrF projection to memory device manufacturing, and its Q2 2026 deck says lithography revenue growth was driven by memory-related demand (fact-checker). SOURCES.md described a Canon paraphrase that is not on the page.
Main points: "test 2 likely undecided" rests on growth at the second half of 2025's mix, unstated; at the first half of 2026's mix test 2 passes (tutor, finance, economist, fact-checker). "Won back" over-reads small counts (Fisher p about 0.07 for KrF and i-line, 0.40 for KrF) and mixes a half-year with full years; about 4 of the 9 points come from Canon's i-line falling; "older classes" includes ArF dry, where ASML's share fell (economist). Nikon forecast 3 immersion machines for the year to March 2026 too, then cut it to 0 and sold none (finance, economist). Canon's 2026 KrF projection is 43% above its 2025 count and implies a record fourth quarter: "cut" frames it the wrong way (tutor, economist). Units are not value: KrF and i-line were 6.9% of ASML's first-half machine sales (tutor, finance). Table order, header, non-breaking hyphen, CSV link label, Canon's used-machine basis not disclosed (designer, finance).

v22: Canon's memory statements attributed; Nikon's forecast history; Fisher's exact test on the counts; value share of KrF and i-line; Canon's projection path; test 2's two mixes stated; table reordered (newest class first), subtotal in bold, CSV link.

## Revision round 2 (v22, run 54): average 8.24, blocked (a date, a stale count, a one-class generalisation)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 8.2 |
| Finance professional | 8.3 |
| Sceptical economist | 7.8 |
| Fact-checker | 8.5 |
| Designer | 8.4 |

No number disagrees with the data (the fact-checker redid 60). Blocking: "a year earlier it had forecast 3 … cut that to 0 in November 2025" (the 3 is dated 7 August 2025; by November 2025 it was 0; found by all five); SOURCES.md says fetch.py writes five raw files, three from PDFs (now seven, five); "Canon expects more, not less" holds for KrF only (221 machines in all projected for 2026 against 234 sold in 2025; i-line 155 against 188).
Main points: Canon's i-line fall has its own reasons (packaging steppers, power devices for cars as EV demand slowed): the combined KrF and i-line share mixes markets, so lead with KrF; "reaching ASML's rivals too" ties Canon's memory demand to South Korea without evidence (could be China); Fisher assumes independent machines, orders are lumpy, and give the direction (two-sided 0.074, one-sided 0.040); test 2 can pass through China's fall alone: add an open, dated condition; "nothing outside China changing" means at the mix of the second half of 2025 with machine sales of €18,960m; Canon's speech summary missing from the page's sources; header wraps on phones and the year order is only in the note; back-to-back brackets; "All" row adds EUV to i-line units.

v23: Nikon's forecast dated (August 2025); Canon read whole (more KrF, fewer in all: 221 against 234); KrF led, combined share qualified (Canon's own reasons for fewer i-line machines; 40% with its i-line held); Fisher two- and one-sided with the lumpy-orders caveat; a dated condition on a pass of test 2 through China's fall; "All" row and used-machine notes; SOURCES.md count of script-written files.

## Revision round 3 (v23, run 54): average 8.28, MET THE BAR (none below 7.0; no figure on the page wrong)
| Reviewer | Score |
|---|---:|
| Admissions tutor | 8.2 |
| Finance professional | 8.3 |
| Sceptical economist | 8.0 |
| Fact-checker | 8.7 |
| Designer | 8.2 |

The fact-checker redid about 60 figures (every table cell, both Fisher p-values, Canon's projections and statements, Nikon's forecasts, the test lines, the market value) and found none wrong on the page. Wording points: the new condition says the memory hypothesis is "below" (it is above; designer); SOURCES.md gives pages 11 and 25 for two Canon statements that sit on one page each, and "next fiscal year" for the April-to-June term; a Canon sentence repeated in the note and the text; the €1.5bn line is approximate (about €1.52bn; whole-percentage shares make the second-half China figure good to about €0.4bn).
Main points for the next improvement (not applied: new analysis): the pooled KrF and i-line share rises mostly through the mix of classes (KrF from 34% to 50% of pooled units; class shares fixed give 40.8%), so drop the pooled row or show the mix split (economist); a matching condition for a fail driven by China's recovery (economist); ASML's own i-line packaging tool (XT:260) in the i-line comparison and revenue per KrF machine, €13.0m to €11.9m (finance); the Q3 2026 breakdown slide when reachable; a subheading for the January-to-June comparison and shorter competitor section (designer, tutor); "test 1 is a change, test 2 a level" sentence (tutor).

Published: v23 with round-3 corrections only (wording; no new analysis): "above" for the hypothesis; the fold-out's long test-2 sentence split; the condition's line called approximate with how it will be measured; the one-sided p-value dropped (chosen after the direction was seen); ASML's own fall in i-line machines stated beside Canon's; the repeated Canon sentence cut from the table note; Nikon's August 2026 forecast also 3; SOURCES.md page references and the fiscal-year wording; the 17 December revision-history entry says the reviewers were AI reviewers.

## Revision of 24 December 2026 (run 71): "Where it is heading" (scenarios) and "Follow-ups"

Owner's gate (notes of 17 and 18 December): average 8.0 or more, none below 7.0, at most 8 rounds for this revision, no figure mismatch.

### Round 1 (v24): 7.58, not publishable (economist below 7.0; one label mismatch)
Tutor 7.6, finance 7.6, economist 6.6, fact-checker 8.3, designer 7.8.
- Fact-checker: every scenario figure, price, capacity, guidance and sensitivity figure recomputed exactly from the raw files and press-release texts. Mismatch: the cost row said 0%/10%/16.2% growth but the model grew costs from a €6.4bn run rate (FY2027 rises +3.3%/+13.7%/+20.1% on FY2026); "the low case stays near €44.0bn" against €41.6bn in FY2028; "FY2026 differs only by the guidance range" beside 58 against 65 machines.
- Economist: the FY2026 residual ran backwards (fewer machines in the low case gave it more "other sales"); the low case was a plateau (FY2025 gross margin, flat costs, no fall), so "above any year before 2026" was built in; "moves sales most" depended on the chosen ranges (flips with an 18.5% high); the signals did not watch the line the page called the largest unknown; "inside the 2030 range" was trivially true.
- Finance: gross margin should rise with volume along ASML's own 2030 pairing (56% at €44bn, 60% at €60bn); service and immersion should be modelled separately (immersion units × €83m against 130/169/220 capacity); central should take some 2028 capacity rise given ASML's October wording.
- Tutor: add a worked example; define low-NA, SG&A, operating margin; split the assumptions note into three paragraphs; the low case flattered by flat costs.
- Designer: "table below" should be "above"; the reasons set as a grey note should be body text; results table too long, use four-digit years; split the EUV row into FY2027 and FY2028 rows.

v25 (all applied): model rebuilt with four lines (low-NA EUV units × €231m, immersion units × €83m, service and upgrades growing at FY2024/FY2025 rates, the rest held at FY2026); one FY2026 split for every case, with the unexplained €5.3bn in "the rest" stated as the largest unknown; low case a 2023–24-style pause (51.3% gross margin, costs +7.4% as in FY2024, immersion at the 2026 rate, service flat); gross margin on ASML's 2030 line for central and high; costs grown from FY2026's €6.2bn (7.4%/8.9%/16.2%, each a reported year); sensitivity shown as a table with the ranking said to depend on the ranges; signals: FY2026 class split and 2027 guidance, quarterly service growth, Capital Markets Day and first-half units; worked example; reasons in body text; new chart titles.

### Round 2 (v25): 7.64, not publishable (wording mismatches)
Tutor 7.8, finance 7.4, economist 7.0, fact-checker 8.4, designer 7.6.
- Fact-checker: 40+ figures recomputed exactly; mismatches in wording: "well inside its capacity of about 130" for 131 (2026 capacity); "ASML's own pairing for 2030" (two separate ranges); "every planned and investigated machine" (ASML is looking beyond +30% for 2028); 16.2% called an average (compound FY2021–25); "131.0" formatting; "January ranges" plural from one range.
- Economist and finance: the rest (a plug with an unexplained €5.3bn) carried into every case drives the headline; gross margin on the 2030 line is the largest margin lever and missing from the sensitivity table; the low case is mild (plug, service level); signals mis-specified (service against same quarter of 2026 is distorted by the 2026 ramp; half-year counts ignore seasonality; January guidance was conservative in 2026); name the driver; immersion +64% in the central case without evidence.
- Tutor: "central" reads as most likely; title leads with the top of the 2030 range; pairing attributed to ASML; constant prices unexplained.
- Designer: assumptions table scrolls on phones (text cell); sensitivity headers misleading; no subheads in a 1,500-word section; FY2026 paragraph too long before any result.

v26 (applied): low case takes the rest back to twice its first half (sales fall 15% in 2027); central immersion halfway to FY2025's 131 in 2027, then 131; sensitivity table with the rest and gross margin rows, sorted, plain headers; assumptions table numeric only (gross margin by year); subheads (The model, FY2026, The three cases, Results, What moves the result, Signals to watch, Projection record); driver named (EUV count for sales, gross margin for the operating margin); signals as quarterly service levels, first-half immersion against 2025 and 2026, January 2026's €5.5bn under-call stated; every wording mismatch corrected; "no probability attached" sentence; chart titles describe the spread.

### Round 3 (v26): 7.80, not publishable (two figure mismatches)
Tutor 7.8, finance 7.6, economist 7.6, fact-checker 8.3, designer 7.7.
- Mismatches: worked example "85 machines (€19.7bn)" against 85 × €231m = €19.6bn (designer; the page used €231.33m); sensitivity row "the rest" used the central FY2026 rest as the high-case value (€60.1bn, should be €60.6bn; fact-checker, economist, finance). Not rebuildable: FY2026 costs (€6,194m), nine-month operating income, FY2026 EUV and immersion sales, second-half machine sales from rounded figures, central FY2028 "97" (from 84.5, not 85).
- Finance: the central gross margin on the 2030 line ran ahead of ASML's own Q4 guidance (about 57% at roughly a €59bn annual rate); high immersion to 169/220 contradicted "held back by demand"; signals need numeric cut-offs and a gross-margin signal.
- Economist: low case still a soft landing (service flat at a level 44% above FY2025, 48 EUV machines); service signal mis-set against the Q3 run rate; FY2026 costs grew 4.0%, below all three cases; no signal separates central from high.
- Tutor: central keeps the €5.3bn plug (double count if the gap is EUV); low-case gross margin should cite January 2026 guidance (51–53% on €34–39bn); define gross margin; "top of its range" not "range" for the €5.5bn.
- Designer: section long; subheads before tables render as captions; second-half step-up hidden in a note; sensitivity table needs a margin range; projection record as a table.

v27 (applied): central gross margin 57% (Q4 2026 guidance), high on the 2030 line; rest midway in the central case, high keeps FY2026 level, low twice first half; low service back to FY2025 by 2028; high immersion 131 then 169; FY2026 split and worked example in € million with prices to two decimals (every sum asserted); sensitivity table as ranges with the right high values; signal cut-offs midway between cases; FY2026 cost growth note; October statement covers immersion; follow-ups shortened to point at the signals; projection record as a table; lead sentences under subheads.

### Round 4 (v27): 7.76, not publishable (wording mismatches)
Tutor 7.8, finance 7.9, economist 7.2, fact-checker 8.6, designer 7.3.
- Fact-checker: about 60 figures reproduce; no figure contradicts the data. Not rebuildable from the page: growth rates shown rounded but used unrounded (service range top 60.4 against 60.5), central rest "about midway" (8,268 against 8,518 read from the table), "beyond the further 30%" goes past ASML's words, "implies €19,784m" leaves out the service assumption, margin alt text skips FY2027.
- Tutor: "about 23 more machines" follows from €5,321m, not from the sentence before (a reader gets 30); the 60% cap on the high case's line unstated (line gives 62.5% at €69.8bn); immersion capacity of about 130 never stated; cost pairings unexplained; the 4.0% FY2026 cost growth hidden in a note.
- Economist: 58% of the low case's FY2027 fall is the rest reverting, not orders; central–high gap half the rest; January guidance bias (€8.0bn) larger than the central–high gap, so the cut-off cannot separate them; service signal lagging; first-half immersion signal only for the low case; central's gross-margin step from about 56% to 57% does most of its margin rise.
- Finance: backlog not used; the rest does not scale with EUV; central and high use different margin rules; central FY2027 below the second half's yearly rate.
- Designer: projection record table broken (text column jammed against numbers); results buried after 1,100 words of method; costs note in caption type; phone table labels.

v28 (applied): every line rounded to whole € millions and rates used as shown (all sums asserted from displayed figures); central gross margin 56% (FY2026 guidance); section reordered (Results, The three cases, What moves the result, How the model works, Signals, Projection record); results table merged into the record table (sales, margins, EUV machines; no text column); the reading of the 2026 gap stated as what separates the cases, with the shares of the low fall and the central–high gap; low case trigger (memory, order book of €38.8bn) and its conflict with ASML's statement; immersion capacity stated; cost pairing explained and FY2026's 4.0% in the text; EUV price row in the sensitivity table; signals with cut-offs for every case, the January bias stated as limiting the first signal to low against the rest.

### Round 5 (v28): 7.80, not publishable (wording mismatches; no figure disagrees with the data)
Tutor 7.6, finance 7.8, economist 7.3, fact-checker 8.5, designer 7.8.
- Fact-checker: every table, the worked example and all shares reproduce to the million. Wording: "because its rest falls €2.7bn" measured against FY2026, not the second half; "a little under half" for 43%; "will not meet demand" (ASML: "will not fully meet"); "as low as in FY2020" (28.7% against 29.0%); "falls below it … in FY2028" (already in FY2027). Not rebuildable: cost growth rates (no SG&A on the page).
- Economist: "midway between the other two cases' readings" (8.3 against 8.5 from the table); signal 1 fails on the page's own January bias (a cautious central guide reads as low); immersion signal ignores 2025's 43% first-half share; part of the 2026 gap may come from the page's own split (Q4 service, immersion); the opening mechanism sentence fits the low case only.
- Finance: immersion recovery is the obvious reading of the gap and the high case may count it twice; central margin below exit rate; low-case service cut harsher than any year; no signal tracks EUV units.
- Tutor: explain the model before results (one-line formula); say thresholds are midpoints; the central and high margin rules differ without a reason.
- Designer: "Reported" end label collides with the scenario lines; one band for guidance and scenarios; method too long (fold-out); low paragraph one block.

v29 (applied): one-line model and the 25% unassigned share up front; two mechanisms stated (slow costs for the low case, assumed gross margin for the high); method in a fold-out; chart bands split (Guidance, Scenarios) and no end label on the reported line (new `noEnd` series option in the shared chart script); the 2026 gap shown under alternative splits (€2,863m to €3,867m) and the double-count risk stated; signals rebuilt (January reading called weak with the bias worked through; first-half low-NA EUV and immersion on 2026 and 2025 first-half shares; service as a year-to-date average); every wording mismatch corrected; cost totals in € million beside each rate.

### Round 6 (v29): 7.98, not publishable (wording mismatches; no figure disagrees with the data)
Tutor 8.3, finance 7.5, economist 7.8, fact-checker 8.7, designer 7.6.
- Fact-checker: every figure reproduces. Wording: "about a quarter (25%) … cannot yet be assigned to a machine class" (the rest includes first-half sales ASML does split; the part beyond the first-half rate is 12%); "which ASML put down to upgrades" applied to the Q4 guide (the release gives that reason for Q3 only); "falls below it from FY2027" (low FY2026 is €43,955m). Not rebuildable: the alternative-split range from rounded ratios (×1.39, ×1.09, 94 machines); the €42.4bn method.
- Economist: no signal tracks the rest; EUV first-half share taken from an assumed 65 (FY2025's observed 55% should be used); the January signal fails by the page's own numbers; the driver ranking holds for FY2028 only (FY2027: EUV €6.2bn, rest €5.8bn); "margin falls further than sales" mixes points and per cent.
- Finance: High NA should be its own line; cost growth against the 4.0% of FY2026; central immersion below ASML's statement; low case a stress case; add the end-2026 order book and the Q1 2027 presentation.
- Tutor (8.3): one gross-margin rule across cases; show sales with the rest held at the central reading; reasons for the cost rates.
- Designer: signals as a table; case paragraphs long; fold-out announced three times; units mixed.

v30 (applied): every wording point corrected; the 12% unassigned share and FY2028 sales with the rest held at the central reading up front; operating income against sales in the low case (−28% against −50%); the alternative splits computed from the ratios shown (×1.393, ×1.088, 93.6 machines); signals as a table (first-half 2027 low-NA EUV on FY2025's 55%, immersion on 2025's 43%, the rest, quarterly service) with cut-offs; the January range demoted to context with its method shown; FY2027 ranking stated; fold-out announced once; units "€bn" throughout.

### Round 7 (v30): 7.98, no figure mismatch (bar not met: average below 8.0)
Tutor 8.2, finance 7.7, economist 7.4, fact-checker 8.8, designer 7.8.
- Fact-checker: "no material mismatch"; every figure reproduces from the raw files; record-keeping and wording points only (Sources should name page 10 and the 24 December fetch; "put down to upgrades" should say "above guidance because of upgrade sales"; "rose with demand" should be "came in above guidance"; the alternative-split range on a rounding boundary).
- Economist and finance: the signals change verdict with the first-half pattern (2025 against 2026 shares); no gross-margin signal; the rest is a residual carried flat and holds High NA; the low case's cost behaviour is assumed.
- Tutor: lead with the four lines and the driver; the rest never grows.
- Designer: section long; two sets of FY2028 numbers before the chart; signal cut-off column; fold-out table total.
- **v30 is the best version so far whose round found no figure mismatch (7.98).**

v31 (applied): signals shown on both first-half patterns (undecided where they disagree) and a gross-margin signal in place of the rest; the driver named in the opening; the rest-held-central figures moved into the fold-out; "assumed, not observed" for cost behaviour in a fall; High NA not grown in any case, stated; round-7 wording and Sources corrections; margin chart title "about FY2020's level".

### Round 8 (v31): 7.98, not eligible (two mismatches)
Tutor 8.2, finance 7.8, economist 7.6, fact-checker 8.7, designer 7.6.
- Fact-checker: "the third quarter's 57.5% gross margin and the fourth quarter's guided 57% already sit at the upper cut-off" (both below 57.6%). Designer: the immersion row on 2026's share shows an upper cut-off of 59 where the displayed 53 and 66 give 59.5, so 60.
- Points for the next revision: one gross-margin rule across cases; High NA as its own line; the rest held at one reading with the residual shown as a band; the FY2026 class split as the first signal; an observed downturn (FY2009, older annual reports) for the low case; non-current contract liabilities as an order signal; shorter prose (the gap is explained several times).

## Outcome (run 71)
Eight rounds used: 7.58, 7.64, 7.80, 7.76, 7.80, 7.98, 7.98, 7.98. No version reached the bar (8.0, none below 7.0). Under the eight-round rule the version published is **v30** (round 7: 7.98, no figure mismatch; lowest score 7.4), with round 7's wording and Sources corrections only (the Q3 margin "above guidance because of upgrade sales"; service "came in above its guidance"; the alternative-split range as "about €2.9bn to €3.9bn"; immersion "the 80 a year assumed for 2026"; the margin chart title "about FY2020's level"; Sources name page 10 of the January 2026 presentation and the 24 December fetch). Every figure on the published page was checked against the v30 snapshot's values.json: all 331 keys used are identical. v31 (round 8 tied at 7.98) had two mismatches and is not eligible. Snapshot of what went live: `_review/asml/v30-published/`.

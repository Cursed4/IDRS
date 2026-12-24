# Site feedback from review panels

Reviewers' opinions on the site as a whole (owner's rule in ops/NOTES-FROM-EGE.md). Every site-wide check reads this file and makes the changes that more than one reviewer asked for, within the approved design. Mark an item "done" with the date when it is dealt with.

## 2026-12-17, ASML panel, round 1
- Tutor: the downloadable data, page references and stated limits are what a strong applicant should imitate; the prose is occasionally too dense.
- Finance professional: the sourcing discipline is the site's real asset; the analysis needs more industry knowledge to match it.
- Economist: the discipline of claim, objection and disproof is good; disproof tests need the same rigour as the figures.
- Fact-checker: from this page the site looks trustworthy on figures.
- Designer: looks serious and consistent, sourcing is visible; needs a phone pass before each publication and a firm word limit on the argument strip (the reference strip is about 75 words; the ASML draft's was 287).

Asked for by more than one reviewer:
- Shorter, less dense pages (tutor, designer). Applies to every piece: set a word budget for the strip (about 150 words) and break paragraphs over about 120 words.
- Phone rendering of tables and two-series bar charts (designer, tutor, finance professional): the last column of a five-year table was off-screen; bar value labels were dropped.

## 2026-12-17, ASML panel, round 2
- Tutor: the site's discipline on sourcing is unusual and credible; the prose is occasionally too compressed for a non-specialist.
- Finance professional: disciplined about sourcing and falsifiability, but needs more industry knowledge behind the numbers.
- Economist: the site's data discipline is better than its inference.
- Fact-checker: the method (raw file, script, stated limits) holds up to checking.
- Designer: the look is credible and restrained; the weakness is length, not style. Chart titles are the same 28px as section headings throughout; axis ticks differ between desktop and phone on the same chart ("€0.0bn/€2.5bn" against "€0bn/€5bn"); end-of-line markers can overlap when two series end close together.

Asked for by more than one reviewer (rounds 1 and 2 together):
- Inference as rigorous as the figures (economist twice, tutor, finance professional): claims built on what the data's natural experiments show, tests that can fail.
- Shorter pages and a shorter strip (designer twice, tutor).
- More industry knowledge in company pieces (finance professional twice): read the company's own explanation of each year in the annual report before interpreting the numbers.

## 2026-12-17, ASML panel, round 3
- Tutor: disciplined and unusually checkable; its weakness is headline claims slightly tidier than the data.
- Finance professional: the discipline is better than much sell-side work (sourcing, reproducibility, a falsifiable test, no advice); layout clean on desktop and phone.
- Economist: the method of strip, data files and stated limits is good; tests need stress-testing against mechanical rivals before publication.
- Fact-checker: sourcing discipline well above what is normally seen.
- Designer: serious and restrained; the page states its case four or five times instead of trusting the strip and charts. Site-level: a piece's own entry appears in its "Recently revised" rail; the home card says "Revised" for a first publication; at 320px bar value labels lose their decimals and a five-column table scrolls sideways inside its box without a cue.

Asked for by more than one reviewer (rounds 1 to 3 together):
- Stress-test every disproof test against a "mechanical" rival before round 1: work out what the test returns if nothing interesting happens (everyone grows in step, one region shrinks) (economist three times, tutor, finance professional).
- Headline and strip no tidier than the evidence (tutor, economist, finance professional).
- Shorter pages, a shorter strip, less repetition (designer three times, tutor).
- Site-level fixes from the designer (own entry in "Recently revised", "Revised" on a first publication, 320px labels and tables): being made in run 9 with ASML v4; re-check on all pages at the site-wide check.

## 2026-12-17, ASML panel, round 4
- Tutor: "the site's method is one I would show applicants; this page, not yet". Selection (first halves only, a trough base year) makes a lumpy record look tidier than it is.
- Finance professional: disciplined and checkable; sourcing unusually clean; balance-sheet lines are the weakest part of the company page.
- Economist: careful, reproducible and unusually honest about small samples; the headline needs cutting to match the page's own caveats.
- Fact-checker: careful work; sources traceable to the page; figures recompute.
- Designer: sober and checkable; pages lean on text density; the home page's company row looks stranded with one card; the company card has no "would be disproved by" line though analysis rows do; the footer's "Read the method" link opens an uneven line gap on phones; body chart titles are the same size as section headings (third time raised; the owner's design fixes both at 28px, so left as is).

Asked for by more than one reviewer (rounds 1 to 4 together), in addition to the list above:
- Show the whole record, not the flattering slice: every half-year, every base year, each place separately (tutor, economist, fact-checker, finance professional).
- State the period of every headline figure (fact-checker, economist, tutor).
- Quote figures derived from rounded shares in billions, not millions (all five in round 4).

## 2026-12-17, ASML panel, round 5
- Tutor: disciplined and checkable; "the argument strip rewards a tidy claim over the messier true one".
- Finance professional: sourcing discipline and downloadable data better than most sell-side notes; the framing needs the same rigour as the arithmetic.
- Economist: data files, scripts and dated tests are better than most sell-side work; the inference needs the same rigour as the sums.
- Fact-checker: sourcing discipline better than most sell-side notes.
- Designer: disciplined and restrained with plain British prose; the risk is caveats crowding the charts and the closing section. Site-level: a line chart of half-year points shows only January year ticks (needs labelled points or a category axis); a single company card leaves two-thirds of the home row blank; the card says "Revenue" where pages say "net sales", and its kicker ("Chip-making equipment") differs from the page's topic; phone tables put number columns 6px apart while space sits unused beside the row labels.

Asked for by more than one reviewer (rounds 1 to 5 together), in addition to the lists above:
- The strip should carry the messy truth, with the base year in it (tutor, economist, finance professional, designer).
- Charts of half-years or quarters need every point labelled (designer, fact-checker).

## 2026-12-17, site-wide check (run 10): what was done with the items above

Asked for by more than one reviewer, now done in the shared code (live for the published pages; ready for the ASML draft):
- **Phone rendering of tables and two-series bar charts**: done 2026-12-17. Checked on every page at 390 and 320px. Bar value labels are now measured as the browser sets them instead of estimated, so neighbours no longer touch (the dollar piece's yardstick chart printed "48%48%" at 390px with the run 8 code); the order is full label, no unit with the decimals kept, whole numbers, none. Number columns in phone tables are 12px apart (8px under 360px).
- **Charts of half-years or quarters need every point labelled**: done 2026-12-17. A line chart of twelve points or fewer marks every point, and with `"xl"` in charts.json names each on the axis.
- **A single company card leaves two-thirds of the home row blank** (designers in rounds 4 and 5): done 2026-12-17. One card fills the row (text left, figures right); two cards take half each; three or more keep the three-column grid of the design.
- **Own entry in "Recently revised", "Revised" on a first publication, 320px labels and tables, the "scroll sideways" cue**: re-checked on all pages 2026-12-17; working.
- **Shorter pages, a shorter strip**: enforced from now on. `python build.py --check` prints a note for any strip over 150 words and any paragraph over 120. The two published analyses are over (strips of 328 and 299 words, three long paragraphs each). Their text was NOT changed at this check: a change to a published argument is a revision and goes through the five-reviewer panel. It is listed as an open issue in each piece's notes.md and is the first thing to do at each piece's next improvement.
- **Inference as rigorous as the figures; stress-tested disproof tests; show the whole record; period of every headline figure; billions for share-derived figures**: these are rules for writing, recorded in ops/lessons.md (review panel, items 1 to 24). Nothing to change in the site code.

Raised by one reviewer only, fixed anyway because they were plain defects:
- The footer's "Read the method" link opened an uneven line gap on phones: fixed (the 40px tap target no longer stretches its line).
- Axis labels with a prefix and suffix ("€17.5bn") ran off the left edge of the ASML draft's charts: fixed (the margin is sized to the widest label).
- Found at this check, not by a reviewer: on the live dollar piece the labels under negative bars ("−0.9%") sat on top of the category labels at every width: fixed.

Raised by one reviewer only, left as they are:
- Chart titles the same 28px as section headings: fixed by the owner's design.
- Axis ticks differ between desktop and phone on the same chart: intended (fewer ticks on a narrow chart).
- The company card says "Revenue" where the page says "net sales": the owner's design names the card's fields; the page uses the company's own term.
- The card's kicker differs from the page's topic line: to settle when the ASML piece is published.
- End-of-line markers can overlap when two series end close together: not seen on any published chart; the labels are already kept apart.

## 2026-12-17, ASML panel round 6 (v6, run 11): opinions on the site as a whole

- **Tutor (8.1):** "unusually candid about limits and checkable to the last digit"; would show it to a colleague once the title error and the test are fixed. Wants tests as rigorous as the sums: a test on the level of a share is hard to fail when the denominator is surging.
- **Finance professional (8.2):** the discipline on sources, limits and stated disproof is "better than most junior sell-side work"; wants full-year euros by region from the financial statements and a view on prepayments.
- **Economist (7.6):** "reproducibility is exemplary; its tests need the same rigour as its sums." Season-neutral measures (trailing twelve months) should be standard wherever a series has year-end lumps.
- **Fact-checker (8.6):** "unusually checkable: every number led back to a file and every file to a page." A count in a chart title was wrong because the script ranked a subset: any "largest", "most" or "number of times" in a title must be computed over every category in the file.
- **Designer (7.8):** restrained and credible; "reads like a careful working paper; it needs a firmer edit for length" (about 26 phone screens). Three-column tables stretch to 884px beside a 720px text column; phone bar labels round away the decimals a title quotes; an estimated bar should not look like an exact one; a missing period should show as a gap.

Asked for by more than one reviewer in round 6:
- Season-neutral twelve-month figures beside any half-year or quarterly comparison (tutor, economist): done in v7 for ASML; a writing rule from now on (ops/lessons.md).
- "Not published" must not be written for something merely absent from the documents used (tutor, finance professional, economist, fact-checker): corrected in v7; a writing rule.
- Narrow tables should keep to the text width (designer; the same point was made about stretched tables in round 4): done in the shared code in run 11 (`.tbl.narrow`, tables of up to three columns whose data columns are numeric). It reaches the published pages at the next rebuild of `docs/`; check their tables then.
- Year labels under a named-point axis ran together on a 320px chart ("232024"): fixed in the shared chart code in run 11 (found while checking v7, not by a reviewer).

## 2026-12-17, ASML panel round 7 (v7, run 11): opinions on the site as a whole

- **Tutor (8.3):** "disciplined, with downloadable data and falsifiable cards on the home page; I would take it seriously." A residual category ("everywhere else") must be broken into its parts before a claim is built on it. Robustness figures (a correlation without its last two points) should be given for every correlation or for none.
- **Finance professional (8.2):** sourcing discipline "better than most junior notes"; a company page should explain margin and cash as carefully as it explains the thesis.
- **Economist (7.4):** "unusually candid and reproducible to the digit; its weakness is treating a half-marked test as severe." When part of a test period is already observed, state the break-even for the part still to come.
- **Fact-checker (8.9):** "the raw-file-to-PDF trail is the best I have checked." A percentage beside two rounded figures must be recomputable from them (again); quote a derived share to the precision its inputs allow.
- **Designer (7.7):** "a careful analyst's notebook that needs an editor to cut a quarter of it." A chart must label every number its title states; a count in a title must be countable from what is drawn; one noun for one thing.

Asked for by more than one reviewer in round 7:
- Label on the chart every number the chart's title states (designer; the economist and fact-checker made the same point about the mixed bases in the lead title): needs point labels in the shared chart code; planned for ASML v8 (`content/companies/asml/notes.md`), then available to every piece.
- Split a residual into its parts (tutor, economist): a writing rule (ops/lessons.md).
- State the precision of derived figures and the break-even of a part-observed test (economist, tutor, fact-checker): a writing rule.
- The five-year table hides its newest column at 320px (designers in rounds 3, 4, 6 and 7): still open; the table scrolls inside its box with a cue. To settle in ASML v8 (four years on the narrowest phones, or shorter labels).

## 2026-12-17, ASML panel round 8 (v8, run 12): opinions on the site as a whole

- **Tutor (8.4):** "better reasoning than I see from most applicants"; the site "looks serious: the data files, sources and limits are of a kind I could audit in an hour, which is rare". Weakness: ambition. Accepting the strongest objection reduced the claim to a description; the back half is dense with caveats.
- **Finance professional (8.3):** "unusually auditable: the data files, script and sources all reconcile, which is rarer than it should be". A company page's balance-sheet and cash treatment must be as complete as its thesis: show both parts of a balance-sheet line, not the one that fits.
- **Economist (7.3):** "standards (reproducible files, stated disproof) are better than most sell-side notes; the weakness is choosing tests that discriminate". A test must be invariant to the change the page itself expects.
- **Fact-checker (8.8):** "every raw number I sampled was where SOURCES.md said it would be". A chart that mixes two methods must say what each method gives where both exist.
- **Designer (7.5):** "disciplined and trustworthy-looking, with sources, downloadable data and a falsifiable test on every piece. Its risk is length" (about 26 phone screens). A headline's first clause should be supported on the first screen.

Asked for by more than one reviewer in round 8:
- A rounding note beside every table whose rows are rounded separately (tutor, finance, fact-checker, designer): the note was dropped from one table in v8; restore it, and consider a check in `build.py` (a table whose "Total" row differs from the sum of the rows above it must have the words "rounded separately" within the next paragraph).
- State the precision of a threshold and a band inside which a test is undecided (economist, finance, fact-checker): a writing rule (ops/lessons.md).
- Bar-chart second-line labels overprint at tablet widths (designer; found at 765px to 814px): a bug in the shared chart code (`drawBar` decides whether to wrap the second fact from a character estimate, not a measurement). To fix in ASML v9, then check the food piece's bar charts.
- One name for one period and one place-word throughout a page (designer; the tutor and finance reviewer both tripped on "sales" against "machine sales" in the claim): a writing rule.

## 2026-12-17, ASML panel round 9 (v9, run 12): opinions on the site as a whole

- **Tutor (8.2):** "the site's habit of publishing data, method and a disproof test is uncommon; the page would gain from being a third shorter." The weakness is "the gap between careful paragraphs and absolutist strip wording".
- **Finance professional (7.9):** "sourcing discipline and the willingness to state what would disprove the claim are better than most sell-side notes. The analysis is more cautious than it is incisive."
- **Economist (7.3):** "discipline over sources and rounding is well above the norm; its weakness is setting tests the claim is very likely to pass." A claim in the past tense cannot be disproved; the claim should be the forecast.
- **Fact-checker (8.7):** "holds up to a hostile check, and the published data files and script make that check quick." Words are claims: "nearly all", "most", "twice" must be computed like numbers.
- **Designer (7.6):** "credible and restrained; the argument strip with data links is a real strength. Its main risk is pages that read like audit trails."

Asked for by more than one reviewer in round 9:
- A chart's screen-reader text must be regenerated when the chart changes (all five found a stale description): consider building the "named under each bar" part of the description from the data in `build.py` instead of hand-written `alt` text, and add a check that an `alt` naming a series or label matches the chart's columns.
- Shorter pages: a quarter to a third fewer words and numbers in prose (tutor, designer, and the designers of rounds 6 to 8). The company-page format has no stated length; set one (about 2,500 words) and hold drafts to it before the first round.
- The first screen should make one point: headline, lead chart and claim about the same thing (designer; the tutor and finance reviewer both asked for the page to lead with its most interesting finding).
- Period words in a claim must match the period of the evidence ("the growth of 2026" for a first-half figure; tutor, finance, economist): a writing rule (ops/lessons.md).

## Round 10 (ASML v10, run 13, 17 December 2026)
- Designer: three different right edges at 1440px (prose and narrow tables at 848px, the lead chart at 956px, other charts and tables at 1012px). Two-red line charts (oxblood and the dashed third colour) are hard to tell apart where lines cross: a fourth, slate-blue dashed style was added to the shared chart script in run 13 (labels in slate text for contrast). True minus signs in prose figures, as the charts use.
- Fact-checker and tutor: free cash flow rows that are not the difference of the displayed rows (house rule): compute such rows from the displayed figures.
- Tutor, finance, fact-checker: the site's traceability (committed script, raw files with page references) holds up to independent checking; all three said so.

## Round 11 (ASML v11, run 13, 17 December 2026)
- Designer: notes under tables ("Rows are rounded separately", "n/r means", "Starred", "†") are set as 18px body prose; set them as notes (sans, 13px, slate), as the reference does for captions. Needs a markdown convention in build.py (for example a paragraph starting "Note:" or a class on the paragraph after a table). Also asked in round 10 in other words.
- Designer: the years table that drops its earliest year at 360px and below hides a year the prose quotes; prefer keeping all five years and wrapping row labels.
- Designer: the download link sits on its own line under the source; the reference sets it on the same line.
- Designer: prose lines run to about 90 characters at 1440px.
- Tutor, economist, fact-checker (three of five): a reply in the argument strip must answer the objection with evidence, not point to a test further down.

## Round 12 (ASML v12, run 14, 17 December 2026)
- Tutor: the site looks serious, well sourced and restrained; it should keep its promise to publish the verdict on the tests in March 2027; pages written for readers of accounts should define basic terms (gross margin, operating margin, bookings) once.
- Finance: data discipline and the published files and script are a real strength; pages would gain from fewer, sharper statistics and a clearer "so what".
- Economist: discipline (scripted values, assertions, page references) far above typical work; tests should separate a claim from its nearest rival, not only from growth in step.
- Fact-checker: every analytical table should have a download (two on the ASML page had none).
- Designer: consistent, calm and credible; the main risk is dense numerical prose where a small table would read faster; tables have no `<caption>` for screen readers (asked before: generated table names).

## Round 13 (ASML v13, run 14, 17 December 2026)
- Fact-checker: the rail's file count ("All 34 files") disagrees with the data page (36 CSVs), which files derived table downloads under "source series as downloaded".
- Designer: rigorous and trustworthy; would be better with about a quarter less text; tables need captions for screen readers (third time asked); narrow tables beside full-width ones look like a mistake.
- Finance: reads as a serious, auditable shop; "a colleague would admire the audit trail before the analysis".
- Economist: reproducible to a degree rarely seen, but risks drowning a thin causal story in precise bookkeeping.
- Tutor: the method is a real strength; the prose needs one more pass aimed at a 17-year-old reader.

## ASML round 14 (17 December 2026, run 15)
- Designer: test-threshold tables of three different widths (720px beside 884px) look careless; long figure-heavy prose paragraphs should become small tables; at 768px body text runs about 95 characters a line (the reference caps nearer 70); negatives written two ways ("€-483m" in text, "−€829m" in charts): the build should format negatives with a true minus before the currency sign.
- Tutor: the site "needs an editor who cuts"; rigorous and well sourced, every number checkable.
- Finance: sourcing well above typical research; claims should be as sharp as the numbers.
- Economist and fact-checker: honest, falsifiable, rules set in advance; risk of burying the argument under safeguards.

## ASML round 15 (17 December 2026, run 15)
- Designer: below 768px chart titles render at 21px and section headings at 26px, so the owner's equal-size rule does not hold on phones (check site.css media queries at the next site-wide check). Table notes can run wider than the text column at 1440px (the note under a narrow table). Negative figures should use a non-breaking minus (a "−€483m" broke after the sign at 390px).
- Tutor, finance, economist: "rigorous and checkable", "data trail excellent", "sourcing unusually good"; repeated concern that pages become dense with caveats.

## ASML round 16 (17 December 2026, run 16)
- Designer: consistent with the reference at every width (no sideways scroll at 320); the main risk is density, not accuracy ("the page keeps out-arguing itself"); non-breaking space between "€" and "million" in chart subtitles; at 768px a chart title breaks inside "first-half".
- Tutor: rigorous and auditable; needs more plain explanation for a first-year reader (define "in step", "void", "receivables", "buy-backs").
- Finance: disciplined sourcing and falsifiable tests; prose dense with conditions risks losing the reader before the tests.
- Economist and fact-checker: every number traced and reconciled; tests read "as a negotiated settlement"; derived thresholds should show their assumptions.

## ASML round 17 (17 December 2026, run 16)
- All five: a table built in the script before its inputs were final contradicted the text; ask for an automatic cross-section consistency check (the build could assert that every number in a test table also appears in the text that derives it).
- Designer: long derivations could sit behind a native `<details>` disclosure ("How the lines were set"); the oxblood accent means different things in consecutive charts (China, then memory); tables of short content at 884px leave numbers far from labels; 88-character lines at 1440.
- Tutor, finance, economist: rigorous sourcing "well above typical student or sell-side work"; verdict machinery "needs pruning, not more clauses".

## ASML round 18 (17 December 2026, run 17)
- Designer: the fold-out works (keyboard focus, 44px row) but the most important caveats should stay visible, with only the arithmetic folded; at 320 the five-year table hides FY23 although texts quote it (consider a scrolling table with a fixed first column for `.tbl.years`); the class chart's bold second labels run together at 320; the lead chart's right edge (956px) does not line up with body figures (1012px); a fold-out "+" sits on the second line when the summary wraps.
- Fact-checker: "numbers unusually clean"; strip, tests and fold-out consistent to the decimal.
- Finance: discipline impressive; risk of depth on narrow statistics at the expense of judgement on what matters for the company.
- Tutor and economist: rigorous and honest; dense for a newcomer; the fold-out needs a patient reader.

## ASML round 19 (17 December 2026, run 17)
- Designer: pages are getting long (about 4,750 words, 22,600px at 320); the strip's reply and disproof should be the plainest text on the page; repeated balance-sheet figures belong in one small table; table notes at 884px run about 138 characters at 13px (cap notes at 720px); a two-column table should not stretch to 720px; "Limits" covers the whole page, so it should not sit under "The view".
- All five: rigorous and transparent, "above typical sell-side quality on transparency"; the recurring complaint is density and emphasis: lead with the sharpest finding, not the most testable one.
- Second round in a row in which a version that added material scored lower than the pruned version before it (v18 8.12, v19 7.98).

## ASML round 20 (17 December 2026, run 18)
- Designer: figures and tables in three widths at 1440 (lead chart about 828px, later charts and wide tables 884px, narrow tables 720px), with the space below the rail empty for seven screens; five-year table row labels wrap at 390 (shorter phone labels); tables inside the fold-out have no inner padding; the house style "needs a firmer editor on length and plain English, not more checking".
- Finance: the rail's file count came from charts.json, not the data folder (fixed in build.py this run); stale files from earlier drafts are still downloadable from docs/data/asml/.
- All five: rigorous, every number traceable, "close to over-engineered"; the prose has "grown defensive through revision" and answers reviewers rather than teaching the reader.

## 2026-12-17, world-trade panel, round 1
- Tutor: the claim, evidence, objection and disproof discipline is rare and worth keeping, provided the disproof test always measures the same quantity as the claim.
- Finance professional: disciplined, well sourced and transparent; unusual and creditable.
- Economist: unusually disciplined about provenance; the rounding rule makes figures easy to check; the argument needs the same rigour as the data.
- Fact-checker: discipline on sourcing is unusually good.
- Designer: serious and restrained; what separates it from exemplary work is chart craft (colliding point labels, series names that do not match the text). Body lines run to about 82–88 characters at 1440 and 768, slightly long.

Asked for by more than one reviewer:
- Point labels on line charts collide with lines at narrow widths (designer, tutor, finance professional). A shared fix would place a label on whichever side of the point is clear of both neighbouring segments, or offer a leader line.
- Never write "I" or "What I infer": it implies a person wrote the page (designer, tutor, finance professional). Use "Inference (a hypothesis)". Check the two published analyses for the same wording at the next site-wide check.

## 2026-12-17, world-trade panel, rounds 2 to 4
- Tutors: rigorous and carefully sourced; risk is density (every sentence carries two numbers; a reader on a phone tires before the argument section).
- Finance professionals: reads like a disciplined research shop; transparent and reproducible; framing sometimes runs ahead of its own numbers.
- Economists: the site's data discipline is better than its inference; keep the same rigour for disproof tests (they must be able to fail, in both directions).
- Fact-checkers: numbers clean and reproducible against the API; remaining faults are captions and side notes that go further than the numbers.
- Designers: credible, calm, close to exemplary; needs label discipline and a tighter top of page.

Asked for by more than one reviewer (rounds 2 to 4):
- On every chart, at every width, the lowest y-axis label touches the first x-axis label (designers in rounds 2 and 3). A shared fix in site.js.
- A chart whose title quotes a start value should label that point (designers in rounds 2, 3 and 4; tutor). Point labels need a placement that clears the lines.
- Tables of different widths on one page; a five-column table stretched to 884px reads poorly at 1440 (designers in rounds 2 and 4). Consider `narrow` for tables of five or fewer short columns.
- At phone widths, h3 subheads (22px) outrank chart titles (21px) and sit tight on the chart's rule (designers in rounds 2, 3 and 4).

## 2026-12-17, world-trade panel, round 5 (run 20)
- Tutor: impressively disciplined about provenance; prose dense with figures, and three panel counts (126, 111, 110) are hard for a strong 17-year-old to keep apart.
- Finance professional: clearly reproducible, sources disciplined, the four-part strip honest.
- Economist: serious, transparent, reproducible, well above typical commentary; must resist making every result a tidy causal story.
- Fact-checker: sourcing discipline strong; numbers unusually clean.
- Designer: serious and coherent; the top third repeats the same numbers (standfirst, lead title, strip, short answer).

Asked for by more than one reviewer (round 5):
- Point labels at 2008 collide with lines at every width (designer, tutor, economist, finance). Same request as rounds 1 to 4: a shared placement rule in site.js that clears neighbouring segments. For the site-wide check.
- Screen-reader text must name only the series drawn (designer, economist, finance, fact-checker; a stale alt text). A build check that the alt text's series match the chart's could catch it.
- Table headers such as "2006–08" break at 320px (designer); `white-space: nowrap` on numeric column headers in site.css.

## 2026-12-18, world-trade panel, round 7 (run 21)
- Tutor: coherent and serious; the argument strip disciplines every piece and the data are downloadable. Recurring risk: precise figures resting on one well-chosen window.
- Finance professional: looks like a well-run small research shop (consistent strip, honest limits, reproducible figures); its tests are kinder to the author than a desk would be.
- Economist: reproducibility (raw files, a script for every number, assertions) is better than most professional notes; the weakness is a habit of turning identities into causes.
- Fact-checker: numbers careful and reproducible; loose words ("held level", "ended", "barely moved") and convenient start years stretch the argument.
- Designer: calm and credible; strips are a strength. The home-page sparkline for a piece can tell the opposite story to its claim (world-trade's ran from 2000, a low year); the home page said "first published" for a draft (preview only).

Asked for by more than one reviewer:
- Tests that can fail, not only persistence checks (finance, economist; earlier panels too).
- Causal words only where the data carry them; say "accounting split" or "identity" (economist, tutor, finance).
- Sparkline start years chosen to match the claim's comparison (designer; the tutor noted window choice generally). For world-trade the sparkline now runs from 2006 (spark_world_goods.csv).

## 2026-12-18, world-trade panel, rounds 9 and 10 (run 22)
- Tutor (rounds 9, 10): rigorous and reproducible to a standard rare outside official bodies; it now needs to explain as well as it measures (dense prose, jargon such as "orders of calculation", "weight", "customs basis" unexplained for a strong 17-year-old).
- Finance professional (9, 10): credible to an expert (reproducible files, primary sources, no advice); the sharpest result can be buried under a secondary hypothesis; literature and context feel dated for December 2026.
- Economist (9, 10): discipline (committed scripts, ranges, stated tests) above the usual standard; the recurring weakness is labels that run ahead of the decomposition.
- Fact-checker (9, 10): arithmetic unusually clean (no table cell could be broken in two rounds); wording that runs ahead of the evidence by the margin a sceptic finds.
- Designer (9, 10): the four-part strip is a genuinely good device; home page and pieces read as one sober publication; craft issues are label collisions and phone tables.

Asked for by more than one reviewer (rounds 9 and 10):
- Line-end labels pushed off their lines without leader lines (designer round 10; round 9 tutor, finance, economist and fact-checker on the start labels). A shared fix in site.js: one-line labels ("China 31.8%") when two-line labels would be displaced, or short leader lines.
- Tables whose period labels ("2005–07 to 2022–24") wrap to four lines on phones and push the last column out at 320px (designer rounds 9 and 10). In site.css: `white-space: nowrap` on period cells or a two-line period form; at most four numeric columns on phones.
- Reference lines (`ybase`) drawn in ink read as a series (designer round 10); draw them in the rule colour.
- Tables need titles that state the finding, like charts (designer round 9; tutor).
- Home-page sparkline units must match the sentence beside it (designer and fact-checker round 10: dollars beside a 2015-prices sentence).
- A draft page shows "Published 17 Dec" above data read on 18 Dec (finance round 9, economist round 10): set the date at publication.

## 2026-12-18, world-trade panel, round 11 (run 23)
- Tutor: unusually honest work for a public site; I would trust it; prose clean but dense, the strip needs two readings.
- Finance professional: disciplined, sourced, reproducible, no advice, well designed; it now needs to rank its own objections by how damaging they are, not by how easy they are to answer.
- Economist: standards well above average (scripts, rounding asserts, several price bases, dated tests); that makes the weak point (a measurement artefact footnoted in Limits) easier to see.
- Fact-checker: almost every number reproduces to the decimal; downloadable data and scripts are the site's strongest asset; claims reach further than the chosen bases.
- Designer: serious, consistent, properly sourced; main weakness is prose density, not rigour; date ranges break on phones.

Asked for by more than one reviewer (round 11):
- Put the most damaging objection in the strip, not the easiest to answer (finance, tutor).
- Year ranges such as "2006–08" must not break inside table headers or text on phones (designer, finance): a word joiner after the dash in every period label, or `white-space: nowrap` on numeric column headers (site.css). Done by hand for the bases table in run 23; a shared fix is due at the site-wide check.
- Long chart titles that repeat every end label (designer; earlier rounds too).

## 2026-12-18, world-trade panel, round 12 (run 23)
- Tutor: credible and restrained; downloads, SOURCES.md and rebuildable scripts beat most think-tank notes; the page reads as two essays under one headline.
- Finance professional: unusually disciplined (strip, scripts, data, honest limits); clean on desktop and phone; phone bar labels cryptic.
- Economist: good discipline; the pipeline should check for HS-edition breaks before grouping chapters.
- Fact-checker: data, scripts and source dates reconcile exactly, which is rare.
- Designer: consistent and serious; the approved design is used well on desktop and tablet, let down by bar charts on narrow phones.

Asked for by more than one reviewer (round 12):
- Bar charts with more than about six bars need readable phone labels (designer, finance, tutor): a horizontal-bar option in site.js for phones, or fewer bars. For the site-wide check.
- A clause wherever goods and services are given beside a total from another source (designer, fact-checker).
- Explain highlight colours in bar charts (designer).

## 2026-12-18, world-trade panel, round 13 (run 24)
- Tutor: careful, honest, every figure traces to a file; argue from the most demanding measure, not the most favourable one.
- Finance professional: transparent and rigorous, better than most sell-side notes on testing; the world title and China claim read as two notes stitched together.
- Economist: discipline on data and arithmetic unusually good; the economics needs the same scepticism the page applies to Europe.
- Fact-checker: arithmetic unusually clean; would show it to a colleague once three wording fixes are made.
- Designer: reads like a serious small research house; denser than the reference's model (three tables, two charts, many four-number sentences).

## 2026-12-18, world-trade panel, round 14 (run 24)
- Tutor: rigorous sourcing, downloads and a real disproof test; habit of stating more than the figures show in headline sentences.
- Finance professional: sourcing, revision trail and limits better than most sell-side notes; accuracy met, reasoning not yet.
- Economist: discipline on sources and arithmetic unusually good; weakness is framing, not figures.
- Fact-checker: unusually well built; remaining problems are wording precision.
- Designer: a disciplined publication with a distinct identity; weakness is finish at the edges (phones, empty space).

Asked for by more than one reviewer (rounds 13 and 14):
- **Empty column under the lead chart at 1440** when the rail is longer than the chart (designer r13 and r14, tutor r14, economist r14): about 175–220px of blank page before the strip. Shorten the piece-page rail (fewer "Recently revised" items, or drop "About", which repeats the footer) or let the strip start under the chart. For the site-wide check.
- **Bar values vanish on narrow phones** (designer r13, r14; also r12): the one-series label rule drops every value at 320px. A horizontal-bar layout on phones, or staggered value labels. Staggered category labels were added in run 24.
- **Table headers with year ranges wrap ("2006–/08")** and wide tables cut columns at 320 (designer r13, r14; r11).
- **Markers at labelled points** on line charts (designer r13, r14).
- **One question per page** (all reviewers, several rounds): the world title over a China claim reads as two pieces.

## Round 15 (run 25, world-trade v15)
- Designer: a page's test should be drawn, not only written; bar charts should be able to carry reference rules (a yardstick such as GDP growth); line-chart axes should label the base year; phone bar labels lose "%" and become cryptic when abbreviated (consider horizontal bars under about 600px); the reference bolds key numbers in the Evidence cell.
- Tutor, finance, fact-checker: the standard of sourcing and reproducibility is high; finance: analytical ambition "a notch below good central-bank work".

## Round 16 (run 25, world-trade v16)
- Designer: a context series should be drawn light so it does not outshine the series the claim is about; ratio charts should mark the year a comparison starts; line-end labels can run past the panel at 768–1440 when names exceed about 20 characters; phone bar values vanish at 320px and long category names need horizontal bars below about 480px; every table should carry its own CSV link.
- All five again praise sourcing and reproducibility; finance: "the weakness is analytical framing, not data handling".

## Round 17 (run 26, world-trade v17)
- Designer: a subsection heading directly above a chart title that says the same thing inverts the hierarchy (drop it, or give it a different job); phone bar charts lose values at 320 and "%" at 390 and fall back on cryptic short labels: horizontal bars below about 600px (asked again, now in four rounds); lead chart titles should be balanced (`text-wrap: balance`, added to chart titles in run 26).
- Tutor, finance, fact-checker: unusually disciplined sourcing and testing; finance: "needs to be as strict about deflators as it already is about rounding".

## Round 18 (run 26, world-trade v18)
- Designer: lead chart title too long (three lines at 1440, five at 390; the plot falls below the first phone screen; the reference's lead title is one line); at 1440 about 170px of empty space above the strip; chart widths differ (lead 806px, others 840px, text 720px); method bullets read "like a referee response"; horizontal phone bars again; end markers overlap when several series end close together.
- Economist: "over-engineered tests that claim more power than they have"; tutor: "the prose leans on numbers at the expense of explanation". All five again praise sourcing and reproducibility.
- **Asked for by more than one reviewer (for the site-wide check):** horizontal bar charts on phones (designer r15–r18); a shorter lead title or a size limit for it (designer r15, r18); end-label and marker collisions on phones (designer r17, r18).

## Round 19 (run 27, world-trade v19)
- Designer: the lead chart should show the measure the strip argues from (fixed in v20); bar chart loses values at 320 and "%" at 390 (horizontal bars on phones, asked for the sixth round running); at 1440 about 200px of empty space between the lead chart and the strip because the rail is taller than the chart column (the rail's About block repeats the footer); labels that float with no marker at the year they name.
- Tutor, finance, economist, fact-checker: reproducibility and sourcing unusually high; the prose "reads like a referee's report"; pages should be "shorter and more confident, not more qualified".

## Round 20 (run 27, world-trade v20, published under the 20-round rule)
- Designer: the four-part strip is much heavier than the reference (6 to 9 lines a box against one or two sentences); horizontal bars on phones with full names and values at the bar ends; trim bar-chart axes so the bars that matter are not squeezed; label the base year and last year on line-chart x-axes; findings charts (884px) and the lead chart (828px) differ in width; one name per group across chart, table and text.
- Tutor, finance, economist, fact-checker: "a standard of reproducibility above most professional commentary"; the weak point across pieces is forward tests that can hardly fail.
- **Asked for by more than one reviewer (for the site-wide check, now due):** horizontal bar charts on phones (designer r15–r20, finance r20 noted the lost labels); a lighter argument strip (designer r20, tutor r19–r20 on density); x-axis labels for base and end years (designer r15, r20); empty space above the strip at 1440 (designer r18, r19); chart widths (designer r18, r20).

## Site-wide check, 18 December 2026 (run 28): items asked for by more than one reviewer
- **Horizontal bar charts on phones: done.** Bar charts whose categories are words are now drawn as horizontal bars under 560px (`drawHBar` in site.js): the full category name on its own line, the bar under it from a zero line drawn beside each row only, the value with its unit at the bar's end, a second fact after "|" on the same line where it fits. A second series is thinner as well as lighter. Bar charts of years keep vertical bars. Checked on all eight bar charts at 390 and 320.
- **First and last year on line-chart x-axes: done.** Every line chart without an `xl` column now names its first and last whole year; regular ticks within about one step of either are left out. End-of-line values are kept clear of the year labels.
- **Empty space between the lead chart and the strip at 1440: done.** The rail now lists two datasets and the link to all files, as the reference does (it listed three). The gap is now 33 to 52px on the four pieces (it was 100 to 157px).
- **Lighter argument strip:** not changed on published pieces (the check does not rewrite published strips); the 150-word budget, which `build.py --check` reports, applies to new pieces and to each piece at its next revision. The dollar (328 words) and food (299) strips are the ones over it.
- **Chart widths (lead column narrower than findings charts):** left as is. The lead chart sits beside the rail and the findings charts in the full text column, as in the approved design.

## From lira-and-exports rounds 1 and 2 (run 29, 18 December 2026)
- Lead-chart band annotation on phones keeps only the first figure ("share −12.0%"), drops the second label and runs to the screen edge at 320 (designer both rounds; tutor, finance, economist in round 2). Shared chart code.
- Bar charts at desktop: category labels of adjacent bars can run together ("2009–2025Home demand") when there are ten bars; consider horizontal bars at all widths when more than six categories (designer, tutor, finance, fact-checker, economist, round 2).
- Bar charts cannot show uncertainty (whiskers) or a lighter tint for weak estimates; a negative bar is drawn darker than positive ones, which emphasises the wrong bar (designer, rounds 1 and 2).
- A point label placed on a line point collides with the line ("122.0"); `below` did not clear it at 320–390 (all five, round 2).
- Tables of four short columns stretch to 884px at 1440; cap at the text column (designer, rounds 1 and 2).
- Lead chart x-axis ticks irregular at 1440 (1995, 2000, 2004, 2008…) (designer, rounds 1 and 2).

## From lira-and-exports rounds 3 and 4 (run 30, 18 December 2026)
- Bar-chart category labels still collide when there are ten bars: "2009–2025Home demand" at 1440 and 1024, "1998–20082009–2025" overprinting at 768 (designer rounds 3 and 4, finance and economist round 4). Measure each label against its slot and wrap year ranges at the dash, or switch to horizontal bars above 560px when a chart has more than about seven categories. Shared chart code.
- Lead-chart band annotation: the first figure is set in the second series' colour (oxblood) though it belongs to the first (ink); on phones the second label ("real lira +24.5%") is dropped and the first runs to within 2px of the screen edge at 320; the band's edge line runs through point labels placed on the band's first year (designer rounds 3 and 4). Shared chart code.
- Bars show point estimates only; reviewers want 95% interval whiskers where the page's message is uncertainty (finance and economist, round 4).
- Footer: "author's" has a straight apostrophe (designer, rounds 3 and 4). Template text.
- Density: "reads like a regression log"; one number per sentence where possible; explain t, log points and forecast error once (tutor, finance, designer, fact-checker, round 4).

## From lira-and-exports round 5 (run 31, 18 December 2026)
- Lead-chart band figure in the wrong series' colour: done in run 31 as an opt-in (`"figInk": true` on a band sets its figure in ink); the dropped second label on phones and the 320px edge remain (designer, rounds 3 to 5). Shared chart code.
- Two-series bar charts fell back to whole-number labels at 1440 with eight categories, so titles stated figures the bars did not show: groups widened from 72% to 84% of the slot on desktop in run 31 (found by the run, not a reviewer). Check other two-series bar charts at the next site-wide check.
- Lead-chart x ticks uneven at 1440 (1995, 2000, 2004…): still open (designer, rounds 1, 2 and 5).
- Tables of four short columns stretch to 884px at 1440 and year ranges break at the dash on phones (designer, rounds 1, 2 and 5): cap simple tables near 600–720px and keep year ranges unbroken. Shared CSS.
- Interval whiskers on estimate bars (designer round 5; finance and economist round 4).
- The footer's "every figure links to its source" overstates a page whose sources are listed at the end (designer, round 5). Template text.
- Opinions on the site: "rigorous and well sourced, close to an example" (fact-checker); "serious and checkable; some sentences too dense for a bright 18-year-old" (tutor); "the deck promises more than the body defends" is the recurring risk (economist).

## From lira-and-exports round 7 (run 32, 18 December 2026)
- Lead-chart x ticks uneven at 1440 (1995, 2000, 2004, 2008…): now raised by the designer and the fact-checker (rounds 1, 2, 5 and 7). Shared chart code: use even five-year steps when the first year is a multiple of five.
- Lead-chart band: the band's edge line strikes through point labels on its first year (122.0, 55.0) at 1440 and 1024; on phones the second label ("lira +24.5%") is dropped and the first runs to the 320px edge (designer, rounds 3 to 7). Shared chart code.
- An h3 stacked directly above a chart whose 28px title says the same thing reads as a mistake: put a lead-in paragraph between them or drop the h3 (designer, rounds 6 and 7). Writing rule.
- Two-series bar charts are told apart by shade alone and print % only on phones (designer, round 7): add an outline or pattern to the second series and the unit on desktop labels. Shared chart code.
- Two-series line charts whose end values are close (70% and 68%) have colliding end labels at 1440 (finance, round 7). Shared chart code: nudge end labels apart.
- "Turkey" in text against "Türkiye" in source names (tutor, finance, designer, fact-checker): the site uses the official name only where a source does; say so on the method page at the next site-wide check.
- Opinions: "replicability exemplary" (economist); "the site's discipline stands out" (finance); "rigorous, but prose dense enough to lose the strong sixth-former" (tutor).

## From lira-and-exports round 8 (run 32, 18 December 2026)
- Lead-chart phone annotation still drops the second band label and runs to the 320px edge (designer, rounds 3 to 8): highest-priority shared chart fix for the next site-wide check.
- Uneven lead-chart x ticks (1995, 2000, 2004…): designer and fact-checker again (rounds 1, 2, 5, 7, 8).
- Two-series bar labels: % on phone but not on desktop (designer, rounds 6 to 8).
- A chart's source line and CSV link sit on one line on some charts and on two on others (tutor and designer, round 8): make it one pattern.
- A label for a point where two lines meet is not attached to either series (designer, round 8).
- Opinions: "close to something I would show a colleague" (economist); "above the usual standard; dense" (fact-checker); "weakness is density, not credibility" (designer); "consensus on the desks; the original part is the weakest-supported" (finance).

## From lira-and-exports round 9 (run 33, 18 December 2026)
- Lead-chart phone annotation: "share −12.0%" runs 12–16px past the SVG at 390 and 320 and drops "lira +24.5%"; at 768 and 1024 the two band labels overlap by 5px (designer, rounds 3 to 9). Still the top shared chart fix.
- Uneven x ticks on line charts (1995, 2000, 2004…; 2005, 2008, 2010…) (designer, tutor, round 9; earlier rounds too).
- Body text lines of 87–94 characters at 1440 and 768 (designer): the approved design fixes the column; noted, not acted on.
- Peers-style two-series bars print % on phones but not on desktop (designer, rounds 6 to 9).
- Footer: straight apostrophe in "author's" where the page uses curly ones (designer). Kept: the footer line is fixed word for word by the owner's brief.
- Opinions: "unusually honest work" (tutor); "better than most sell-side notes on the lira; the four-part strip is a real asset" (finance); "careful and transparent; the care goes into precision more than into testing how far the answer moves" (economist); "numbers unusually solid" (fact-checker); "serious, checkable work let down by finish on phones" (designer).

## From lira-and-exports rounds 11 and 12 (run 34, 18 December 2026)
- Phone band callouts drop the second number ("price +20.7%", "lira +24.5%") and run to the screen edge at 320 (designer, both rounds; every earlier round too). Still the top shared chart fix.
- Year labels at the band edge collide with the band line at 1440 and 768 ("122.0", "55.0") (designer).
- Desktop two-series bar labels drop "%" at 768 (designer, round 12); band labels on desktop break mid-phrase unless split with "|" (fixed in the lira charts by "|").
- Home card's sparkline note gives the series' first year (2005) where the card's text speaks of 2022: allow a sparkline start year in charts.json (designer, round 12).
- Body lines 80–90 characters at 1440 and 768 (designer, both rounds): fixed by the approved design; noted.
- Opinions: "unusually careful; the weakness is conceptual, not arithmetical" (tutor); "sourcing discipline better than most sell-side work" (finance, both rounds); "a Turkey-specific loss beyond price is a robust fact; the interpretation runs ahead of the data" (economist); "numbers unusually clean" (fact-checker, both rounds); "one consistent publication; the clutter is in prose density" (designer).

## From central-bank-gold rounds 1 to 4 (run 35, 18 December 2026)
- Chart titles that quote numbers the chart does not draw (ratios, totals, a share, a gap length) were marked down in every round by the designer; the fix used here was `|` sub-labels under bars and band labels with the number. A shared way to annotate a point or a bracket on line and bar charts would help (designer, rounds 1–4).
- Line-chart `labels` have no point marker and collide at 320px; band labels are dropped on phones (designer, rounds 3 and 4).
- Fold-out tables: the "Scroll sideways" hint sits below long tables, and the first column wraps at 320px; a literal `&nbsp;` escaped into a table (fixed with U+00A0) (designer, rounds 2 and 3).
- Two-series bars on phones: labels of the 2010–21 pair touch at 320 and 390; reported bars drawn thicker than estimate bars (designer, round 3).
- Narrow tables (three numeric columns) span 884px against a 720px prose column (designer, round 4).
- Opinions: "sourcing discipline and reproducibility well above most sell-side notes" (finance, every round); "every figure traced to the raw files reproduces" (fact-checker, every round); "honest framing; dense prose, one number per sentence would read faster" (designer, tutor).

## From central-bank-gold rounds 7 and 8 (run 36, 18 December 2026)
- A chart whose title quotes an average or a period ("since 2024", "2022–25") should mark it: a shaded span and a dashed average line on line charts, a bracket over grouped bars (designer, both rounds). Line-chart `labels` now work when `"s"` names an existing series (index 0 for one series).
- Fold-out tables on phones: long headers wrap to three lines and the last column hides behind a sideways scroll at 320px; the "Scroll sideways" hint sits below the table (designer, both rounds; earlier rounds too). Short headers with units in the note, or a hide-below-400px column option.
- The y-axis top differs between desktop and phone for the same series ($25bn and $30bn) (designer, round 8).
- Download links sit beside the source line on some charts and under it on others (designer, round 7).
- Opinions: "unusually honest; separates reported from estimated; vintages used against itself" (all five, both rounds); "density: a busy sceptical reader needs the page a third shorter" (designer, tutor); "the statistics are where the site is weakest: a pattern found in a residual and then given a test it will almost always pass" (economist, both rounds).

## Maersk round 1 (run 37, 18 December 2026)
- Designer: line-chart band labels are dropped below 560px, leaving unexplained grey bands (fixed in the preview script with an optional `labelShort`); tables at 360px or less hide middle-year columns even when the text quotes them (`.tbl.more` scroll instead); year columns of uneven width; negative numbers in tables use a hyphen, not U+2212; a minus can wrap away from its number on phones.
- Tutor, fact-checker, economist, finance: the site's sourcing and arithmetic are careful; "its arguments need the same scrutiny as its arithmetic" (tutor).

## Maersk round 2 (run 37)
- Designer (second time): tables at 320px hide middle years that the text quotes; a right-aligned numeric column next to a left-aligned text column has no gap (fixed on this page by right-aligning both); body measure about 83-93 characters at desktop widths is long for 18px Spectral; two 28px headings stack where a section opens with a chart (a framing sentence between them helps).

## Maersk round 3 (run 37)
- Designer: a lead chart whose scale is set by a second series can bury the series the forecast is about; pages are "written to be checked more than to be read" (density); tables still hide a middle year at 320px.

## Site-wide check, 18 December 2026 (run 38): items asked for by more than one reviewer
- **Band notes on phones: done.** Every band keeps its figure and its label at every width (lira, food, Maersk). A line too wide for the chart wraps at spaces (`figShort` and `labelShort` are used first on phones when given); a note is moved in so it never passes the chart's edge; notes that would touch sideways are stacked; on phones the chart grows so the plot keeps its height. Checked at 1440, 390 and 320 on food (published), lira, gold and Maersk (drafts).
- **Uneven year ticks (1995, 2000, 2004…): done.** Ticks are now counted from the first year in steps of 1, 2, 5, 10, 20, 25 or 50 (the step of 4 is gone); only the gap before the last year can differ.
- **Long end labels running off the chart at desktop width: done** (found on the Maersk draft, "The line, tested Q4 2027"). The right margin widens to the longest series name.
- **Bar labels colliding when a chart has many categories ("2009–2025Home demand"): done.** Named bar charts turn horizontal at any width when a single word or year range is wider than its slot.
- **Year ranges and minus signs breaking at line ends on phones: done.** `build.py` puts a word joiner (U+2060) after the dash of a number range and after a minus sign in all text, tables and strips.
- **Two company cards on phones: done** (found by this check: with Maersk published the home page would have scrolled sideways at 390px; `.cos.two` kept two columns under 980px). The card figures' notes now wrap.
- **"Turkey" against "Türkiye": done.** The method page says countries are named in everyday English except inside a source's or series' name.
- **Footer "every figure links to its source": changed** to "Every chart names its source, and every dataset can be downloaded." The fixed line on AI tools is unchanged.
- **Method page:** "Checks before publication" now describes the five-reviewer gate, the 8.0 bar, the round limit and the hard rule (it still described two reviewers).
- **Not changed, with reason:** source line and CSV link on one line or two (the approved design lets them share a line when the source is short); interval whiskers on estimate bars, a shared bracket or average-line annotation, point labels on line points or band edges, and "%" on desktop two-series bar labels (new chart features; take them up when a piece needs one); tables of four short columns at 884px and the 320px fold-out tables (asked for by the designer only); density and h3-above-chart (writing rules, already in `ops/lessons.md`).

## Maersk rounds 4 to 8 (run 37)
- Designers (rounds 5-8): long "view" sections after a single chart read as a methods appendix; tables written as prose (sensitivities, quarter-on-quarter changes) would read faster as small tables; record tables should mark the cells the text counts; the five-year table's year columns are unevenly spaced and the 9M table is narrower than the five-year table (equal-width numeric columns site-wide would fix both).
- Tutors (rounds 6-8): "rigorous and reproducible, but written for a referee rather than a reader"; define technical terms (impairment, pre-tax discount rate, root-mean-square) in a clause at first use.
- Finance (every round): peer comparisons on rates only are thin; profit per unit across carriers is what a sector reader expects.

## Variable-rate mortgages rounds 1 to 8 (run 39, 18 December 2026)
- **Group markers on long bar charts (designer every round from 2; finance and tutor once):** an 18-country bar chart ordered by a measure needs thin dividers and small group labels where the groups change, and a tick or label for each group's average when the title quotes it. New chart feature (`groups` with start index, label and optional average); not added during the panel.
- **Body figures wider than the lead figure (designer, rounds 2, 4, 6):** at 1440px the lead figure is 828px and body figures 884px (612 against 884 at 1024px), and body figures run past the text column to the rail. The reference has one figure width.
- **Phone x-axis ticks uneven on short monthly and quarterly series (designer, rounds 4–7; tutor once):** 2021, 2023, 2026 on a 2021–26 axis reads as a mistake; the run-38 tick rule fixes yearly series but not these.
- **End-label markers overlap at 390px when two series end close together (designer and tutor, several rounds):** 2.63% and 2.50% stack on one another.
- **Straight apostrophes in the footer ("author's") and in rail text built from front matter (designer, rounds 2, 3, 4):** the body uses curly ones.
- **Line-chart y-axis floor:** the axis goes to −2% when the lowest value is −0.5% (designer, rounds 4, 7, 8).
- **Tables have no source line and long headers wrap badly at 320px (designer, round 7).**
- **Dashed style for a third data series reads as "reference rate" when the lead chart uses dashes for the ECB rate (designer, round 7).**
- **Done in this run (shared code):** bar-chart screen-reader descriptions list up to 24 items (was 12, which cut off the last countries); line-chart descriptions give the number and span of periods when the lowest or highest shown value is tied at the displayed precision.
- Opinions: "unusually honest; every number reproduces from committed files" (all reviewers, all rounds); "dense: reads like a referee response; move robustness into lists" (designer, tutor, finance).

## Novo Nordisk rounds 1 to 6 (run 40, 18 December 2026)
- **Company-card stats overflowed** at 390px (sideways scroll) and at desktop widths when values carry a currency word ("DKK 1.25trn"). Done in this run: `.stats` turns into two columns under 460px (shared CSS); Novo's values drop the "DKK" prefix (currency in the note). At 1024px the ASML and Maersk cards still push 7 and 15px past their card edge (pre-existing; check at the next site-wide check).
- **320px tables drop the middle year** (`.tbl.years`), which on the Novo page is 2023, the base year of the argument (designer, rounds 3, 4, 5). Consider letting a piece choose which year to drop, or dropping the second year.
- **Lead line charts label only the last value**; reviewers ask for the first value when the title quotes it, and quarter ticks on short quarterly axes (designer, round 5).
- **Bar charts cannot show ranges** (whiskers) for estimates built on rounded inputs (designer, round 4).
- Opinions: "every figure traces to a page number"; "dense with caveats placed inline; the price section is the core" (designer, tutor, finance).

## Dollar piece revision rounds 1 and 2 (run 41, 18 December 2026)
- **The same series in different colours across charts (designer, round 2):** "dollar and AUD" is grey in one bar chart and oxblood in the line chart; navy means different series in two charts. A per-piece series colour map in charts.json would fix it.
- **Line-chart x-axis on monthly series at 1440px (designer and fact-checker, both rounds):** ticks 2011, 2013 … 2023, 2026; the last step is uneven (also raised for mortgages). Ticks every five years, or end on a multiple of the step.
- **Screen-reader text reports non-consecutive tied periods as a run (fact-checker, both rounds):** "lowest 5% in 3 periods from 2016-09 to 2016-12" for September, October and December. List the months when they are not consecutive (shared code in build.py).
- **Section subheads (22px) directly above 28px chart titles read upside down (designer, both rounds);** put a lead sentence between them or drop the subhead when the chart title makes the point.
- **Tables on phones:** six-column tables clip at 390px; keep to three or four numeric columns with short row labels.
- **Prose minus signs:** values printed from values.json use hyphen-minus ("-0.34"); charts use the true minus (designer, round 1). A filter in build.py could convert a leading hyphen before a digit.
- Opinions: "unusually honest; the month-end check changes the claim rather than decorating it" (fact-checker); "a rigorous, if dense, quant note" (finance); "reads like an analysis log that has been tidied" (designer, round 1).

## Remittances and currency falls rounds 1 to 6 (run 42, 18 December 2026)
- **Uneven x-axis ticks on quarterly line charts (designer every round; tutor, finance, economist several):** the rouble chart (2007 Q4 to 2025 Q4) shows 2008, 2010 … 2022, 2025 at 1440px and 2008, 2013, 2018, 2025 at 390px; the last step reads as a mistake. Same complaint as the mortgages rounds: the tick rule needs an end-point label distinct from regular ticks, or even steps to the last full year. Shared code (site.js); for the next site-wide check.
- **Body figures and tables wider than the lead figure (designer, rounds 5 and 6):** 884px against the lead's 828px; their right edges meet the rail column at 1440px. Already raised in the mortgages rounds; two pieces now.
- **Long chart subtitles (designer, rounds 3–6):** method definitions in the dek push bars below the first phone screen; the reference has a one-line dek. A figure note under the chart (supported by build.py) would let a dek stay to one line.
- **Footer and rail straight apostrophes; rail "Recently revised" capitalisation ("Month-end rates…" should be lower case as in the reference) (designer, rounds 1 and 4).**
- **Density (designer and tutor, most rounds):** "every sentence carries two or three statistics in brackets"; readers asked for plain answers first and the numbers in tables.

## Run 43 panel (who-paid-for-rate-rises, eight rounds, 18 December 2026)
Asked for by more than one reviewer (shared code, for the next site-wide check):
- **Line charts at 768–1024px are squashed** (plot about 110–140px tall beside the rail; band labels take about 90px). Give line charts a minimum plot height when they carry band labels (designers in rounds 1, 3, 4, 6, 8).
- **Band figures float above the plot**, stacked with the later phase on top and far from the line they describe; on phones they lose their subject (rounds 2, 3, 5, 6, 8). Tie each figure to its band and keep the series name in the phone form.
- **Bar charts need a group divider or group label** between blocks of categories (rounds 1, 3, 4, 5, 6, 7, 8): pages had to explain groups in subtitles.
- **Phone time axes show too few years** (only the first and last at 320px): force a tick at band edges (rounds 3, 5, 7, 8).
- **Phone legend order** does not follow the vertical order of the lines, and the first series gets a square swatch while others get lines (rounds 7, 8).
- Non-breaking space in "€ billion" in subtitles (rounds 5, 8).
Site opinions: every reviewer called the site unusually reproducible and transparent; the recurring complaint is density of numbers in prose for the admissions-tutor reader, and chart descriptions that say "from … to" for non-consecutive months (fact-checkers in rounds 5, 6, 7, 8).

## Run 44 panel (food-prices-after-energy revision, four rounds, 18–19 December 2026)
Asked for by more than one reviewer (shared code, for the next site-wide check):
- **Band annotation colour**: the lead chart's band figure is drawn in oxblood whatever series it describes; when the described series is the ink line, readers match it to the wrong line (designer and fact-checker, rounds 2, 3). Colour the band figure like the series named in `figLabel`.
- **One series, one colour across a page**: series take colours by position, so grocery prices were oxblood in one chart and ink in the next (round 4). Allow a `color` or `style` key per series.
- **Curly quotes and apostrophes** in body text (designers, rounds 3, 4): the build could convert straight quotes outside code.
- **Last x-axis tick** on long monthly charts (2005, 2010, 2015, 2020, 2026) leaves an uneven last gap (round 3).
Site opinions: every reviewer called the site unusually reproducible (raw files matched live sources row for row) and the revision history candid; the recurring complaint is density of statistics in prose for the admissions-tutor reader.


## Run 45 panel (food-prices-after-energy revision, rounds 5 and 6, 19 December 2026)
Asked for by more than one reviewer (shared code, for the next site-wide check, run 48):
- **Phone legends use a square swatch for line series** (designer rounds 5 and 6): use a short line glyph with the series' dash.
- **Last x-axis tick on long monthly charts** (2005, 2010, 2015, 2020, 2026) leaves an uneven last gap (designer and economist, rounds 5 and 6; also run 44): label the last regular tick, or mark the end month differently.
- **Section h3 directly above a chart that repeats its title** (designer rounds 5 and 6): the chart title is larger than the h3 above it and the h3 sits flush on the chart frame's rule on phones. Add space, or make the h3 a small sans kicker.
- **Wide tables wrap headers to 5–7 lines on phones** (designer, finance, tutor): shorter headers and a caption line above the table; keep table widths consistent (720 vs 884px).
- A `style` key per series already exists (`"style": 0–3`); pages should use it so one concept keeps one encoding.
Site opinions: all five reviewers in both rounds called the numbers unusually reproducible (one reproduced all 506 values byte for byte; the fact-checker ~120 figures); the recurring complaint is density (log points, model variants and t statistics before the argument) for the admissions-tutor reader.

## Turkish Airlines rounds 1–2 (run 46)
- Designers (both rounds): phone tables with five or more year columns hide the middle year (2023 here) while the text relies on it; consider a sticky first column with sideways scroll instead of hiding. Text, small tables and wide tables have three different widths down the page (720, 828, 884px), so the right edge jumps.
- Designers: the lead chart should carry the finding; when the claim is about changes, a chart of levels can look as if it contradicts it.
- Tutors and fact-checkers keep praising the visible data trail (CSV per chart, SOURCES.md, phrase-checked transcripts).

## Added by run 47 (Turkish Airlines rounds 3–8)
- Designers (rounds 7 and 8) and a tutor: the rail's "Recently revised" notes read like an internal changelog ("36 models of the commodity share; pass-through labelled in log points"); write them for readers.
- Designers (rounds 3, 5, 6, 7): bar-chart value labels fall back to whole numbers at 320px and drop category labels; tables whose numeric column is followed by a text column run together ("0.22)Pay held"): put numeric columns last or add left padding to text columns after numeric ones.
- Designers (rounds 5, 7, 8): a three-line headline at 46px is hard to parse; company cards whose stat notes end ", FY2025" wrap to three lines and fall out of line with the cards beside them.
- Several reviewers in every round: pages are getting dense with log points and regression notation for the stated readers; a one-line gloss of log points and real exchange rates near the strip would help (site-wide partial, not a redesign).

## Site-wide check, run 48 (19 December 2026): items asked for by more than one reviewer
- **Last x-axis tick uneven (designers and economists, runs 41–45): done.** Regular ticks are evenly spaced from the first year; the series' end is named at its last point in ink with its month or quarter, with a short tick, and regular ticks that would touch it are left out.
- **Phone time axes show too few years (run 43): partly done.** Band edges that fall on whole years are named when there is room; bands that start mid-year still get no label.
- **Line charts squashed at 768–1024px (run 43 designers): done.** Plots keep at least 200px (190 on phones); notes above make the chart taller.
- **Phone legends: done.** Each series is drawn as in the chart (colour, dash, end marker), and the list follows the order the lines end, top first. Bar-chart keys keep their squares.
- **Band figure colour (run 44): done.** `figS` names the series; otherwise a series whose name contains `figLabel`; `figInk` still works.
- **Straight quotes and hyphen minus signs (runs 39–44): done** in all page text except the footer (the fixed AI line must stay unchanged).
- **Tied periods read as a run (dollar and who-paid fact-checkers): done.** Non-consecutive ties now read "in 8 periods, the first … and the last …".
- **Three widths down a page (720, 828, 884; runs 39, 42, 46): done.** Body figures, tables, notes and the data list are now 828px, the lead figure's width; text stays 720.
- **Phone tables hide the middle year (Novo and Turkish Airlines designers): done.** At every width a table wider than its box scrolls inside the box with its first column fixed; no year is hidden.
- **h3 directly above a chart title (runs 41, 45): done.** Such a subhead is set as a small sans heading with space above the chart's rule.
- **Company-card figures past the card edge at 1024px (run 40): done** (two columns at 981–1240px with three cards).
- **Rail "Recently revised" notes capitalised: done** (lower case after the date, as in the reference).
- **Still open:** group dividers and group labels on long bar charts (mortgages and who-paid designers every round; a new chart feature: `groups` with start index, label and optional average); one encoding per concept across a page (use the existing `style` key per series when a piece is next revised); interval whiskers on estimate bars; long chart subtitles (a writing rule); density of statistics in prose (a writing rule).
- **Fact-checkers' site opinions (run 48):** all seven found the data trail complete (every linked CSV present and described); the recurring weak spots are present-tense sentences that age within weeks and figures typed into charts.json rather than computed.

## Run 49 (yen safe-haven panel, rounds 1–7, 19 December 2026)
Site-level opinions from the reviewers of the yen piece:
- Asked by several designers: the right rail is longer than the lead chart at 1440px, leaving 140–230px of empty space before the argument strip (all rounds). Fixed layout; noted again.
- Asked by two designers: numeric-only category labels on phone bar charts ("08–09", "10–11") are not staggered when they collide (site.js staggers only labels with letters). Worth a shared fix at the next site-wide check: stagger any colliding category labels.
- Asked by two designers: the footer's fixed line uses a straight apostrophe in "author's" while the body uses curly ones. Left as is on purpose (the prompt requires the line unchanged).
- Asked by one designer: screen-reader descriptions use ISO dates ("2009-01-02") and say "periods" for weeks or windows. Worth a shared fix: format dates as "2 Jan 2009" and say "weeks"/"windows" for x values that are weeks.
- Fact-checkers and analysts (all rounds): the data trail is complete and every figure reproduced; the weak spots are prose that runs ahead of the numbers and derived figures that cannot be rebuilt from what is printed.

## Run 50 (who-paid revision, rounds 1–5, 19 December 2026)
- **Reference lines and error bars on bar charts** (designer in all five rounds, economist and tutor in three): the yearly-slope chart's title counts years at 0.10 or more and at two standard errors, but the shared bar chart can draw neither a threshold line nor whiskers. A dashed reference line (`"refs": [{"y": 0.10, "label": "…"}]`) and optional whiskers from a standard-error column would let titles be checked on the chart. Also a three-tone highlight (negative / middle / above threshold).
- **Group dividers in long country bar charts** (designer rounds 2, 3; tutor): a thin rule and a small label between groups ("Variable-rate", "Between", "Fixed-rate").
- **A scatter chart type** (designer round 1, finance rounds 2 and 3, economist round 4): cross-country slope claims are shown as paired bars, which make the outliers look like contradictions of the title.
- **Paired bar value labels touch at 320–390px** (designers rounds 3–5): labels for two close bars overlap by a couple of pixels.
- **Tables placed in the body run to the figure width (828px) while the euro-account table is text width (720px)** (designers rounds 3 and 4).
- **Density**: every reviewer in every round said the page is now hard for the admissions-tutor reader: dek over 60 words, paragraphs carrying eight to twelve figures. The house budgets (strip 150 words, paragraphs 120) are being exceeded by revisions that answer panels by adding qualifications.
- Site opinions: all fact-checkers (9.1–9.3 in rounds 3–5) found no figure that disagrees with the data; reviewers called the sourcing and pre-registration unusually strong and the prose too dense.

## Run 51 (Nubank panel, rounds 1–5, 19 December 2026)
Asked for by more than one reviewer (for the next site-wide check, within the approved design):
- Wide tables on phones hide the right-hand columns, usually the ones the argument uses (latest year, change, share): designers in rounds 1–5. Consider showing the last columns first on narrow screens, or a sticky last column, in the shared table code.
- Quarterly line charts label only years and the last point; readers want every quarter named when an argument turns on one quarter (designers, rounds 2–4; tutor round 5). Consider quarter labels when a series has eight points or fewer.
- Footer "author's" uses a straight apostrophe while the page uses curly ones (designers, rounds 2–5).
- Grouped bars whose title states a share (growth split) should show the share on the bars (designers, rounds 1, 4, 5).
Opinions: reviewers called the site's provenance (saved files, scripts, rounding rule, dated disproof tests) unusually strong; its weak point is testing rival explanations with the same rigour as the arithmetic.

## Run 52 (profits-or-wages panel, rounds 1–5, 19 December 2026)
Asked for by more than one reviewer (for the next site-wide check, within the approved design):
- **Reference lines on bar charts** (designers rounds 3–5): a dashed rule at a stated threshold (a test line) with a label; `ybase` works only for line charts.
- **Markers on line series that share a solid style** (designers rounds 4–5): labour and profits drawn as solid lines are told apart only by colour (contrast about 1.5:1) where they cross; markers on annual points, or a lighter weight for one series.
- **Label the values a title quotes at the point they occur** (designers rounds 2–5), not only the end values; end labels of a different year next to a title's figures invite misreading ("Inputs +0.63" beside "profits' 0.63").
- **Wide tables on phones** (designers rounds 1–5, again): long headers wrap into tall cells and push the last column off-screen.
- Footer "author's" straight apostrophe (designers rounds 4–5); left unchanged on purpose (the line is fixed).
Opinions: all fact-checkers found every derived file reproducible from the raw downloads (1,000+ cells checked in rounds 3–5) and called the data trail unusually strong; analysts' recurring point is that pages should test claims against a hard mechanical null and state both error rates of the disproof test.

## Run 53 (profits-or-wages panel, rounds 6–8, 19 December 2026)
- **One style per concept across a page's charts** (designers rounds 7–8): profits and labour drew differently in the shares and deflator charts; shared code could let a piece fix a series' style by name. Two solid lines told apart only by colour again (rounds 6–8).
- **Bar value labels fall back to whole numbers** (seen by run 53 before round 6): a two-series bar chart of values below 1 labelled every bar "0" or "1"; site.js should drop labels rather than round values under 10 to whole numbers.
- **Label text placement**: chart labels have no leader line; a label that cannot sit next to its point is read as belonging to another (designer round 7). Shared code could offer a short leader.
- **A "which measure says what" table** near the top of measurement-heavy pieces (designer round 8); method below findings for non-specialists (designer round 7).
- Footer "author's" straight apostrophe (designer round 7): left unchanged on purpose (the line is fixed).
Opinions: fact-checkers in rounds 6–8 recomputed 120+ figures each from the raw files and found no figure that disagrees with the data; all called the data trail unusually strong. Analysts' recurring point: the site's numbers are cleaner than its inferences; replies in the strip should concede what the data concede. Most-wanted next pieces: a comparison with ECB/IMF unit-profit decompositions, and pay against prices by country.

## Run 54 (ASML improvement, revision rounds 1–3, 19 December 2026)
- **Tables of before → after pairs** (designers rounds 1–3): put the years in the header or the lead-in, not only in the note; order rows as in the page's other tables (newest class first); bold the subtotal; non-breaking hyphens in labels ("i‑line") so they do not break at 390px; drop % from cells when the header says %, or the arrow cells overflow by a pixel.
- **Table notes run 828px wide at 13px** (designer round 3): about 140 characters a line; cap notes at the 720px body width (shared CSS). Tables come in two widths (828 and 720) with no evident rule (designer round 1).
- **Every table needs a CSV link with the same label** ("Download the data (CSV)"); the 2025 units table had none (designer round 1, fixed on this page).
- **Revisions add qualifications and rarely remove any** (designers, tutors, all three rounds): density, not accuracy, is the main risk; a revision should replace text, and a section's length should match its weight (the competitor section now covers 6.9% of machine sales in seven paragraphs).
- **Revision-history lines that mention reviewers** must say they are AI reviewers (tutor round 3); fixed on the ASML page. Other pages may carry similar lines: check at the site-wide check (run 58).
Opinions: all fifteen reviewers called the data trail unusually strong (fact-checkers redid 60+ figures a round, none wrong); analysts' recurring point is that the site reads its own new evidence in its claim's favour unless pushed (Canon's projection called "more, not less"; a pooled share that rose through mix).

## Run 55 (payroll-revisions, round 1)
- **Tables on phones hide their key columns behind a sideways scroll** (designer): clipped cells read like real figures ("+11" for +110). Put the columns the text argues from first, and keep tables to four columns where possible.
- **Chart titles must state what the bars encode** (designer): counts in a title over a bar chart of means was marked down; recurring.
- **Strip jargon** ("s.e.", "rule", "lean") before it is defined (designer); disproof cells should state an outcome, not a probability.
Opinions: all five called the data trail unusually strong (2,214 of 2,214 estimates reproduced; 284,578 vintage cells matched); the economist and finance reviewer said the site's discipline is "well above the usual standard" but that the first draft read more into the data than it showed.

## Run 55 (payroll-revisions, rounds 2–6)
- **Density** (designers rounds 3–6, tutors): statistics in prose (t, p, simulated bars) lose an admissions reader; fold-outs help only if used consistently. Recurring site-wide.
- **Two fits with the same name** confuse (a years-to-March fit and a window fit both called "the 1985–2015 pattern"): name each fit by its sample.
- **Charts on phones**: uneven year ticks on long line charts and y-floors that differ from desktop (designers rounds 2, 4–6); band labels drift to different heights. Candidate shared fix for the site-wide check (run 58).
- **Part-year bars** drawn like full years mislead (designers rounds 5–6); mark or omit them.
Opinions: every reviewer in rounds 2–6 called the data trail exceptionally strong (fact-checkers matched 284,578–560,976 raw cells and every table; economists reproduced values.json byte for byte); the recurring criticism is that the prose claims slightly more than the tests support until pushed.

## Run 56 (BYD, round 1, 19 December 2026)
- Designer: the site looks serious and consistent; its weak point is the last few per cent of finish (phone chart states, screen-reader text, colour meaning across charts). Asked that a series keep one colour on every chart of a page.
- Tutor, economist, finance, fact-checker: screen-reader descriptions named half-years by the axis's quarter codes ("2024-Q2"). Fixed in build.py (descriptions now use the `xl` labels when a chart has them; affects ASML's descriptions at the next build too).
- Four of five: double negatives from signed values after "fell"/"rose" ("fell −36%"). Keep unsigned copies of changes for prose.
- Fact-checker and designer: "run 56" in a revision history is internal jargon.
- Round 2 (BYD): the designer asked for every number a title or claim rests on to be charted (the combined margin was prose only), for chart data to be computed exactly as the table beside it is (a share chart plotted unrounded shares against a table of shares from rounded figures: a blocking mismatch), and for marked comparison windows on monthly charts. Finance and fact-checker: a level change quoted without its levels on the page must be computed from unrounded figures (41.4 printed for 41.48).
- Round 3 (BYD): four of five said the argument strip sounded more certain than the body ("the summary strip sounds more certain than the analysis underneath it", tutor); the designer asked that the lead chart show the line the claim must clear, and that a dense balance-sheet paragraph become a small table. Fact-checker: once a table prints both levels, text must use the difference of the printed levels (one value per quantity).
- Rounds 4–8 (BYD): every designer asked for less density (eight figures to a sentence in finance paragraphs) and for reference lines drawn the same way on every chart (dashed and labelled; the 50% line on the share chart is a plain emphasised gridline); two asked that the "Combined" line not use a tint of the home colour, and that monthly charts mark changes in a series' definition. Fact-checkers in rounds 7–8 called the page the cleanest they had checked; the economists' recurring point was that tests calibrated to four observations predict little. Candidates for the site-wide check (run 58): one style for reference lines; a neutral colour for a third, blended series; break marks on series with a definition change.

## Run 58 (world-trade revision, rounds 4–8, 20 December 2026)
- Designers in rounds 5–8 (four of five): headings under Findings come in two styles (a small grey kicker above charts, a serif h3 above tables), so side tables outrank the main charts. Shared CSS (`.prose:has(+ .body-fig)>h3:last-child`); for the site-wide check.
- Designers rounds 7–8: wide tables scroll sideways on phones and hide their key column; drop or reorder columns below 620px instead of scrolling.
- Designers rounds 7–8: a twelve-bar chart in three families needs gaps or group labels; the 2019 shading edge has no tick on phones (ticks 2013/2018/2023/2025).
- Every reviewer in rounds 4–8: the page is accurate but dense ("reads like a referee report", "an audit trail more than an argument"); fold method support away and keep the main thread short. Fact-checkers in all five rounds called the data trail exceptionally strong (about 120–150 figures recomputed each round; live Comtrade and WDI matched).
- Designer round 6: revision-history lines that describe the owner's internal rules read as "published below its own standard"; the 18 December line was shortened.

## Site-wide check, run 59 (20 December 2026): items asked for by more than one reviewer
- **Reference lines on bar charts, one style for reference lines (runs 50, 52, 56 designers): done.** `"refs": [{"y": number or "{{v:key}}", "label": "…"}]` on bar and line charts: slate, dashed, labelled just above or below the line where the label touches no bar, line, marker or text; the value alone when the full label cannot sit clear (phones). On line charts the line runs under the series. BYD's 27% and 50% lines and who-paid's 0.10 test line use it. `ybase` stays for bases (0, 100).
- **Group dividers and labels on long bar charts (mortgages, who-paid, world-trade designers): done.** `"groups": [{"start": i, "label": "…"}]`: a thin rule and the group's name above its bars (vertical bars) or opening its rows (horizontal bars). On mortgages (2 charts), who-paid (country chart) and world-trade (twelve parts).
- **Numeric labels collide on phone bar charts (run 49): done** (two rows, alternately).
- **Bar values below 1 printed as 0 or 1 (run 53): done** (whole numbers only when no value is below 10 in size; otherwise the labels are left out).
- **Wide tables hide their key column on phones (runs 51, 52, 55, 58): partly done.** The last column stays in place when first and last together take no more than 60% of the box; middle columns still scroll. Reordering or dropping columns below 620px is still open (a per-table choice for each piece's next revision).
- **Two heading styles under Findings (run 58, four of five designers): done** (an h3 directly above a table is set like the small heading above a chart).
- **Table notes at 828px (run 54): done** (720px, the text width).
- **Revision-history lines must say AI reviewers (run 54): done** on every page.
- **Still open:** interval whiskers on estimate bars; a scatter chart type; one encoding per concept across a page (use `style` per series when a piece is revised); quarter labels on short quarterly line charts; ISO dates in screen-reader descriptions; density of statistics in prose (a writing rule, every reviewer, every round). The lead chart of world-trade starts below the first screen at 1440×900 because its standfirst and subtitle are long.

## Run 60 (euro-yields-and-deficits, eight rounds)
- Several reviewers across rounds: tables on phones were clipped when the last column is pinned and five or more columns are present (rounds 3–4); fixed on this page by narrower tables. A shared fix (pin only the first column when the table has five or more numeric columns) would help other pages.
- Two designers (rounds 7–8): year ticks skip the years a title is about (2019, 2011) at some widths and the axis jumps from 2023 to 2026; the bar chart cannot mark a period (a band or rule on bar charts would help). Not changed this run (shared site.js).
- Designers in rounds 5–8: body text runs 85–95 characters a line at 768 and 1440; a 66–70ch cap on prose was suggested more than once. Not changed (fixed design; for the next site-wide check to weigh).
- Footer "author's" uses a straight apostrophe (two designers); `typo()` excludes the footer on purpose.
- Opinions of the site: "unusually reproducible", "discipline well above typical market commentary", "prose piles up qualifications until the main point is hard to follow" (tutor, round 8).

## Run 62 (energy-spike-euro-prices, seven rounds)
- Designers in rounds 4–7: a chart title that states a fact (a 10-month gap between peaks) should mark it (dots and labels at both peaks); at 320px the x-axis of a 2019–2026 line chart shows only 2019, 2024 and the end, so the years a title names cannot be found. A shared option to force named ticks and to annotate points would help (site.js).
- Designers rounds 2–7: the same series drawn in different styles on two charts of one page (goods in shops dashed in one, solid in the next); and the third line style is dashed like reference lines. A per-series `style` override exists in build.py; consider a solid light third style.
- Two designers: a reference line for a test on an average should span only the test window, not the whole chart (refs with a from/to range).
- Several reviewers: producer-price series end a month before consumer prices, but chart end labels sit at the last axis tick ("Nov 2026"); label the end month per series.
- Opinions of the site: "unusually reproducible", "better than most sell-side notes on disclosure", "density, not spin"; tutors repeatedly ask for one plain-words sentence per technical term before the method.

## Run 61 (variable-rate-mortgages revision, eight rounds)
- Every designer and tutor: pages carrying robustness work become methods appendices; the strip must be plain (units, no "per point", no p-values) and every number in it must be findable on the page. Consider a shared "method note" block in smaller type for bootstrap and specification detail (more than one reviewer, every round).
- Designers (rounds 2, 3, 6, 7): tables directly under a chart should be set inside the figure with their own caption and source line, notes in the small sans caption style, capped at the text width; long tables on phones need short labels.
- Designers (rounds 5–8): the lead-chart band label sets the first group in small sans and the rest in large serif; set both alike. End markers of close series overlap at 320px (fixed-rate rate and deposit rate).
- Designers (rounds 7, 8): bars that measure different things on one axis (range ends against central estimates) need a distinct fill; the bar code has only highlight/grey.
- Finance and tutors (several rounds): readers value a one-screen version of the result before the detail.

## Run 63 (Maersk revision, eight rounds)
- **Length** (designers in all eight rounds; tutors and finance in rounds 6–8): company pages grow by about a paragraph per review point; Maersk is now about 6,000 words with "The view" about 3,000. Several reviewers asked for an editor who cuts: put robustness checks in one compact note or the data page, lead "The view" with the forecast. More than one reviewer: act at the next site-wide check (a length budget for company pages, or a fold for robustness notes).
- **An h3 directly above a chart renders as the small sans kicker** (designers, rounds 1 and 8): a section heading that happens to precede a chart reads as a stray caption. Fixed on Maersk by putting a sentence between them; the shared CSS rule could check for a following paragraph instead.
- **Tables of different widths on one page** (designers, rounds 2–8): five-year and record tables run to chart width (956px) while others stop at text width (848px), and the five-year table's year columns are unevenly spaced. More than one reviewer: fix in the shared table code at the next site-wide check.
- **Phone lead chart x-axis skips years unevenly** (2020, 2021, 2022, 2024, Q3 2026) (designers and tutor, rounds 4, 7, 8).
- **A scatter chart type** (designers, rounds 4 and 8; asked for a rate-against-profit scatter with a fitted line): the shared chart code has only line and bar.
- Reviewers' view of the site: rigorous, reproducible, honest about limits; "reads more like an audit than research"; stronger than most sell-side notes on checking, weaker on length and peer coverage.

## Run 64 (Xiaomi, eight rounds)
- **Lead chart height at 1366×768** (designers, rounds 2, 4–8): a two-line title plus a two-line subtitle pushes the plot's x-axis below the fold on common laptops; the reference fits. Keep lead titles to one line, or reduce the lead chart's height a little in the shared code.
- **Bar value labels vanish on phones** (designers, rounds 5–7): at 390px and 320px no bar is labelled, so a chart whose title quotes one bar cannot be read on a phone. Label at least the highlighted bar at every width.
- **Row labels break at dashes on phones** ("Q2– / Q3 25", "Jan– / Sep 2025") (designers, rounds 2–8): the table code could set the first column to nowrap.
- **Inline code (file and script names) renders in browser monospace, heavier than the body** (designers, rounds 6–7): give `code` the sans face at 0.9em, or avoid file names in prose.
- **Pinned last column covers the column before it at 320px** in five- to seven-column tables (designers, rounds 1–4, 8).
- Reviewers' view of the site: "unusually rigorous about where its figures come from"; "better than most sell-side work"; weakest on density and on test designs that can separate rival explanations.

## Remittances revision, round 1 (run 65, 21 December 2026)
- **Density** (designer, tutor, fact-checker, economist): "writes for referees rather than readers"; each round adds a qualifier; standard errors in running prose; suggests a firm shorter text with robustness checks moved to a section or the CSVs. Several reviewers have said this before (see above): a site-wide check should consider a "Robustness" section pattern within the approved design.
- **Process-log wording in revision histories** (designer): "average score 7.96 from five AI reviewers", "owner's rule" read as an internal log. It is there to say truthfully how the page was made; a site-wide check could shorten it to one standard phrase.
- **Uncertainty on country bar charts** (finance, tutor, economist): the shared chart code cannot draw error whiskers; standard errors went into the CSV.
- **Horizontal bars with a reference line** (designer): the dashed line crossed value labels at 390px. Shared code could stop the line short of labels or knock them out.
- Reviewers' view of the site: "reproducible to the byte"; "rigorous in a way most economics writing isn't"; "I would show a colleague its method, not yet its writing".

## Run 66 (inflation-first-prints, five rounds)
- **Density** (designers in rounds 2–5, tutors in 4–5): every sentence carries two or three numbers; regression statistics belong in notes, not body text; the same headline fact repeated in standfirst, chart title, strip and short answer.
- **Lead bar charts with many bars** (designers, rounds 1–5): 25+ year bars at 320px give touching two-row year labels; label every fifth year on phones. Value labels drop for narrow bars: `labelBars` now labels chosen bars; a median reference line was also asked for.
- **Bands on line charts leave a white strip between adjacent periods** (designers, rounds 2–5): bands end on month points; adjacent bands should meet halfway. Band labels lose their period names on phones (`labelShort`).
- **Same colour for the same idea across charts** (designer, round 3): old against new vintage swapped colours between two charts; fixed on this page.
- Reviewers' view of the site: rigorous, reproducible, "closer to a central-bank staff note than sell-side research"; should say "so what" more often.

## Site-wide check, run 69 (24 December 2026): items asked for by more than one reviewer
- **Bar value labels vanish on phones (run 64 designers, rounds 5–7): done.** When a one-series bar chart is too narrow for value labels, the single highlighted bar (or the last bar when none is set) keeps its label; charts that highlight a class of bars (who-paid's yearly chart) are left as they were. Labels are moved in so they never pass the chart's edges (inflation-first-prints' −0.10 was clipped at 390 and 320px).
- **Lead bar charts with many bars at 320px (run 66 designers, rounds 1–5): done.** Short phone labels ("xm") that would still touch on two rows are thinned to every k-th label on one row (inflation-first-prints: '01, '05, '09 … '26).
- **Bands on line charts leave a white strip between adjacent periods (run 66 designers, rounds 2–5): done.** A band that starts at the point after another ends meets it halfway.
- **Series that end before the axis (run 62, several reviewers): done.** On desktop the end label names the series' last period when it ends one to three points early ("Intermediate goods (Oct 2026)").
- **Row labels break at dashes on phones (run 64 designers, rounds 2–8): done.** First-column labels of 16 characters or fewer stay on one line.
- **Pinned last column covers the one before it at 320px (runs 60 and 64): done.** In tables of five or more columns the last column is pinned only when the box is 560px or wider; phones pin the first column only.
- **Inline code in browser monospace (run 64 designers, rounds 6–7): done** (the site's sans face at 0.9em; also keeps the page to the two approved fonts).
- **Data page scrolled sideways at 320px** (found by this check, long file names): fixed (long links and names may break anywhere).
- **Not done, and why.** (1) Lead chart on the first screen (runs 64, 66 and the check itself): at 1440×900 the key findings box (feature 1, "directly under the headline") and three-line chart titles put every piece's plot below the first screen; the home page is unaffected. No shared change brings it back without moving the box; the lever is content (one-line lead chart titles, shorter standfirsts), for each piece's next improvement. (2) Prose measure 66–70ch (run 60 designers): changes the approved reference's reading width; not changed. (3) Reference lines limited to a test window, interval whiskers and a scatter chart type: new chart features with no page yet asking for them; build when a revision needs one. (4) Density and length of company pages: a writing matter for each revision (a "Robustness" fold-out already exists as "+++").

## ASML scenarios revision, rounds 1–8 (run 71, 24 December 2026)
- **Density and repetition** (designers in every round, tutors in rounds 4–8): the scenario section explains its one big caveat (the unexplained part of FY2026 in "the rest") in several places; method should sit in fold-outs, results first, one short paragraph per case. Partly done (results first, method in a fold-out); the case paragraphs are still long.
- **Worked arithmetic as tables, not prose** (designers, rounds 5–8): the worked example and the alternative splits read better as two-column tables.
- **Scorecards should look like scorecards** (designers, rounds 6–8): the projection record could carry an empty "Reported" column until results arrive; applies to every company's projection record (a shared pattern for feature 3, the track record).
- **Reference lines for benchmarks named in the text** (designer, round 8): the sales chart could draw ASML's 2030 range (€44bn and €60bn) as two faint rules; the shared chart code supports `refs`.
- **Phone legend order** (designers, rounds 6–8): the legend lists series by where they end, so "Reported" lands between scenarios; a fixed order (reported first) would read better. Shared chart script.
- **Shared code added this run:** a line series can set `"noEnd": true` to drop its end label (used for the reported line where scenarios continue from its last point).
- Reviewers' view of the site: "the most auditable scenario section I have seen outside a broker model"; "rigorous, reproducible and transparent to a fault"; "its weakness is teaching rather than truth"; "needs an editor who cuts as hard as the analyst checks".

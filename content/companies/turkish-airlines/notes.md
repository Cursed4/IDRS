# Notes: Turkish Airlines (company deep dive, started run 46, 19 December 2026)

Question: why has Turkish Airlines' operating margin fallen since 2022, and what does the lira have to do with it?

Data: the company's own US$ IFRS statements 2014–2025 and 9M 2026 (investor.turkishairlines.com serves everything to the shell), its historical-financials and traffic workbooks, the 3Q 2026 presentation and call transcript; IMF ER and CPI; Borsa Istanbul daily bulletin; CBRT rate. Scripts: fetch.py → extract.py → analyse.py.

Findings that shaped the claim:
- Pay rose from 11.6% of revenue (2022) to 23.1% (2025), the highest in 2012–2025; fuel fell from 35.1% to 25.2%. In 9M 2026 pay was flat as a share and fuel took over (+7.5 pts).
- The margin in 2025 (6.4%) is inside its 2012–2019 range (−3.6% to 9.1%): the "squeeze" is from an exceptional 2021–23 peak. Said on the page.
- Dollar pay per employee vs the lira's real rate: fitted on 10 non-pandemic years, slope 1.09, constant 5.0, sd 4.2; all 13 years corr 0.22. 2020–22 excluded on the company's own statement (union pay agreements to end-2021). 9M 2026 out of sample: +12.9 predicted, +15.1 actual.
- Rival (more staff per seat-km): +22.0 of +65.1 log points of personnel cost per ASK 2022→25; includes the March 2023 insourcing of THY Destek staff.
- Peers (company's own slide): THY ex-fuel CASK +38% vs 2019, peers +25% to +53%.

Month names in prose: "March 2023" (THY Destek, from the 2023 statements: 06.03.2023), "September 2026" (fleet, AJet), "October 2025" (missing US CPI value).

Open issues / ideas for an improvement:
- Peers' own pay per employee in their reporting currencies against their own real exchange rates, as a cross-check of the rule (Lufthansa, IAG, Pegasus).
- Pegasus (pays in lira, earns partly in foreign currency) as a natural comparison.
- Quarterly version of the rule (quarterly personnel costs 2022–2026 from the workbook; headcount only half-yearly).
- Revenue side: does dollar revenue per seat-km also move with the real lira (inbound tourism pricing)?

## Panel status (run 47, 19 December 2026): all eight rounds used; publishing waits for Ege
Rounds 1–8 (owner's rule of 18 December: average 8.0, none below 7.0, at most 8 rounds, never publish a version whose fact-check finds a figure that disagrees with the data): 6.94, 7.60, 7.50, 8.06, 8.02, 8.00, 7.94, 8.04. Rounds 4, 5, 6 and 8 met the bar on scores, but every round found at least one figure mismatch, so no version qualifies. Details in `_review/turkish-airlines/scores.md`.

**v9** (in `content/` now, status draft; snapshot `_review/turkish-airlines/v9/` with data and scripts; not reviewed) is v8 with the round-8 corrections only: the low-end range 35% to 76% (the December-rates row had been left out), $0.36bn (7.2 log points = 7.5%), the 2025 cash figures printed to two decimals ($4.30bn, $1.83bn), one meaning of "pay held in dollars" (real dollar pay flat; the nominal −10.5 labelled), "support" for "establish", "Net debt … in 2025", one name for the reversed revenue series, "net operating margin" on the shares chart, the headline's "them". Ege's options are in `ops/log.md` (run 47, Needs Ege).

What the eight rounds established (keep for any improvement):
- Survives everything: in the ten ordinary years real lira pay per employee does not move with the lira's real rate within the year (0.05, se 0.14; robust 0.22; December timing 0.05; indexation control 0.01 (0.23); unrestricted dollar weight 0.20 (0.19)): pay held in dollars is ruled out, a partial link up to about half to two-thirds is not.
- Depends on excluding 2020–22 (with 2022: −0.65, se 0.54).
- The pre-2020 lagged catch-up (−0.39 on yearly averages) vanishes with December-to-December timing (−0.03): do not build on it.
- The 2022 base flatters the lira: 2019–25 the lira's part is −14.3, real lira pay +35.4, staffing +17.1.
- Reviewers' asks for an improvement: a one-year forecast test (economist, round 8: claim about +3.2, residual sd 3.8, against the dollar rule; fail below the midpoint) instead of the refit rule, which barely moves in one year; Turkish economy-wide wages (TurkStat labour cost index or the minimum wage) as the rival for 2022–25; cargo against passenger revenue per seat-km (cargo revenue per seat-km fell about 40 log points 2022–25, passenger rose); the euro long (34.5% of revenue against 9.4% of costs, slide 25) and its lease hedge; Pegasus as a control (KAP filings); 2026 capacity cut to about 3.5–4% with a hiring freeze (transcript).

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

## Panel status (run 46)
Rounds 1–2 used of 8 (owner's rule): 6.94 (blocked), 7.60 (blocked). Details in `_review/turkish-airlines/scores.md`. v2 is in `content/` (status draft) and `_review/turkish-airlines/v2/`.

## v3 plan (exact steps for the next run)
1. Claim, narrowed to what survives: within the year, real lira pay per employee does not move with the lira's real rate (slope 0.03, 95% CI about −0.29 to +0.36), so a dearer lira raises dollar staff cost at once; before 2020 about two-fifths of a real fall was made up the following year (lag slope −0.37, se 0.12, 2013–19 using 2012's change; compute in analyse.py; also the harmonic-mean conversion as a sensitivity). Say the 2020–22 step (+24.3 real against −36.7) is the largest catch-up and is not explained.
2. Test, conditional and for 2026 only (2027 is contaminated by the ~$300m pay programme; give 2027 with that adjustment or drop it): predicted real lira pay change = mean + lag slope × 2025's real-rate change (+8.6); the dollar rival predicts −(Δreal rate 2026 + ΔUS 2026). Fail if the outturn is nearer the rival, or outside the prediction interval of the lag model. Compute power honestly.
3. Strip reply: "partly fair" — the step has not reversed; the claim holds for the within-year response.
4. Chart showing the finding: two-series bars by year 2013–2025 (yearly change in the real rate, yearly change in real lira pay), pandemic years marked in the label (e.g. "2020*"). Lead chart title must state only what its lines show ("9 of 13" counts 2021–22; drop it).
5. Finance: lira treasury offset (note 34 sensitivity, +$548m per 10% lira appreciation — extract the line in extract.py with its page), gross capex 5,953 and a net-debt bridge, EBITDAR and margin and company EBIT rows from the workbook, label revenue/ASK as this page's measure and give the company's RASK2 if in the presentation text, flag the 2024 OCF restatement in the table note; peers sentence on capacity +50%.
6. Fix every round-2 mismatch listed in scores.md (nine-year lag; 43.1; 65.0 or a 0.1 note; "rose most in 2022 and 2024" or a ranking; alt texts naming years; card label; "$300m ... from 2027 onwards" and the CFO's $300–350m; standfirst "since 2023"; bridge title wording; "personnel cost per employee" (employer cost) wording; "a real exchange rate the airline does not set"; explain the −0.41 nominal correlation; use slope 1.0 for the sensitivity or explain 1.10).
7. Then `sh tools/snapshot.sh companies turkish-airlines 3 <scratch>`, brief from `_review/BRIEF.md` (copy the round-2 brief lines in this file's history: page, page.txt, slices, sources, data, scripts, _cache, design, do-not-open, scratch, fixed design, context), five fresh reviewers, round 3.

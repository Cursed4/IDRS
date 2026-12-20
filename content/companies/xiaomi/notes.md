# Xiaomi deep dive: working notes

Run 64 (20 December 2026). Slug `xiaomi`, HKEX 01810, filings from HKEXnews (stock id 190371).
**Published 20 December 2026 under the owner's eight-round rule**: v8, round 8 average 7.94 (tutor 8.2, finance 7.8, economist 7.4, fact-checker 8.7, designer 7.6; none below 7.0; no figure that disagrees with the data), with round-8 wording and caption corrections only. Rounds: 7.04, 7.60, 7.32, 7.70, 7.70, 7.62, 7.56, 7.94 (`_review/xiaomi/scores.md`).

## How to rebuild
`python3 analysis/xiaomi/fetch.py && python3 analysis/xiaomi/fetch_memory.py && python3 analysis/xiaomi/parse.py && python3 analysis/xiaomi/analyse.py`
fetch.py: about 2 minutes (HKEXnews filings, Samsung decks, monthly return, HKEX quotation page); fetch_memory.py: about 40 minutes (UN Comtrade preview API, one period per call, answers 429 when called fast); parse and analyse: seconds. All PDFs and text sit in `analysis/xiaomi/_cache/` (not committed).

## The claim as published
With memory still dear, gross profit per phone (phone gross profit over shipments) at least RMB 125.7 and phone gross profit at least RMB 7.78bn over Q2–Q3 2027 (the Q2–Q3 2026 levels). Fail: more than RMB 1 below 125.7, or gross profit below 7.78bn. Lapses if Japan's HS 854232 import unit value over the six months is below $3.30. Reported beside the result: raw materials over the quarter's group cost of sales, and the result with write-down charges added back. Watch (not a test): Q4 2026–Q1 2027 against RMB 113.9 (results about May 2027).

## How the claim changed (eight rounds)
v1 pass-through to buyers on per-phone profit (contradicted by the falling margin) → v2 the phone margin stays below 10.9% (passes by inertia) → v3 per-phone profit against the same quarters a year earlier (114 base a trough; cushion rival predicts a pass too) → v4–v5 two windows, decisive one after the stockpile, stock conditions → v6–v7 one-sided rules, segment stock gate, deadline (pass unreachable, lopsided) → v8 same conditions for pass and fail, external memory gate, gross-profit floor.

## Open issues for the first improvement (from round 8)
- Symmetric undecided band (pass ≥ 126.7, fail < 124.7); a year-on-year memory gate ($3.70, not $3.30); a Q3 leg (Q3 2027 ≥ RMB 135.2) since the rival is about Q3; make the stock ratio part of the verdict, not only reported (economist).
- Size the cushion: the Q3 gain (RMB 18.5 a phone × 30.7m = RMB 0.57bn) is 1.4% of Q3 phone cost of sales; use the 2021–22 stockpile (raw materials RMB 27.1bn in Sep 2021) as an out-of-sample check (tutor).
- Define the write-down add-back (group charges; allocate by the phones' share of group cost of sales, about 48% in Q3 2026) (economist).
- Segment operating margin (Xiaomi's stated 13.8% opex ratio for smartphone × AIoT in Q3 2026; segment gross margin 20.4%); finance costs and other income below the operating line (finance).
- China's own HS 854232 imports (Comtrade) as a memory proxy closer to Xiaomi's purchases; July 2025 Japan has an alternative quantity giving $2.12 for Q3 2025 (fact-checker).
- A low-end peer (Transsion, Shanghai filings) and Apple (10-Q from Apple's own investor site).
- Q4 2026 results (about March 2027): fill the watch row; check whether raw materials start to fall.

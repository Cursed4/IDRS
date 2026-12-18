# Notes: variable-rate-mortgages

**Question.** When the ECB raises rates, do euro countries whose mortgages carry variable rates feel it faster: in interest bills, debt service, house prices, spending and lending?

**Stage.** 4, published 18 December 2026 (run 39) under the owner's eight-round rule: v5 (average 7.98), the highest-scoring version whose fact-check found no figure that disagrees with the data, with round 5's wording corrections only (listed in the revision history and `_review/variable-rate-mortgages/scores.md`). Rounds: 7.86, 8.12, 8.12, 7.96, 7.98, 8.24, 8.10, 8.04; rounds 2, 3, 6, 7 and 8 met the score bar but each fact-check found one figure that could not be redone from the page.

## What changed my mind on the way
- First idea: variable-rate countries feel rate rises faster across the board, in payments and in house prices. The payments part holds strongly (existing-loan rates +3.59 points against +0.31 by December 2023; correlation 0.79 across 18 countries).
- The result that embarrassed it: real house prices fell *more* in the fixed-rate group (−8.1% against +2.3%, 2022 Q2 to 2024 Q4), and across 18 countries the correlation of variable share with the house-price change is positive (0.43). Spending and lending show no difference.
- What partly rescues the first idea: the variable-rate countries are mostly fast-growing catch-up economies. Among the five slower-growing ones the correlation is −0.60 (−0.32 with Germany and the Netherlands); controlling for 2015–19 spending growth the 85-point slope is +8.9 (95% range −4.9 to +22.7). So a small drag cannot be excluded; a large one can (Finland vs Germany).
- Malta: 80% variable in new lending but its rates barely moved; kept in the sample, noted in the text.

## Choices made without asking
- Exposure = average variable share of new lending 2003–21 (ECB RAI), not the stock (not published by country).
- Groups: ≥85% (six) and ≤25% (five); simple averages.
- Rates from December 2021 (euro-area new rate within 0.02 points of its low); house prices from 2022 Q2.
- Greece left out (no outstanding rate after April 2021); Croatia left out (euro from 2023).

## Review scores
See `_review/variable-rate-mortgages/scores.md`.

## Open issues (for the first improvement)
- **Start from `_review/variable-rate-mortgages/v8/`**, not the published v5: v8 has the corrected bounds (t(17), group-gap scale, displayed inputs), the floating-only and longer-horizon checks, nominal prices, lending growth, the quiet-years split for new-loan rates, and the claim stated as "no sign". Its one blocking item: the bound range must include every version the sentence lists (13 countries from 2021 Q3: 5.2), and "the direction is the same" for 2006–15 is true of new-loan rates only.
- **Round 8 economist findings to address:** a fixed-rate-only placebo gives +6.1 (s.e. 1.3), so the panel's growth bias is visible where the 1.4–1.5 bound comes from; the six variable-rate countries alone give +0.38 (1.11), bound about 8 points; the main estimate drifts down as 2025 quarters are added (+1.41 to 2024 Q3, +0.69 to 2025 Q2). The published strip's 1.4-point bound is therefore an optimistic case; the improvement should lead with the variable-rate-only bound. Price pre-trends 2015–22 show no catch-up gap (+1.8 points over 2015 Q1–2022 Q2), which supports the cross-country reading.
- Derive the test threshold (−1.2) in `analyse.py`, or replace the test with one on the new quarters alone; add household disposable income (Eurostat nasq_10_nf_tr) as the growth control; wild cluster bootstrap; stock-based fixation where national central banks publish it; new-business volumes (MIR) and arrears as outcomes.
- Chart work asked for in every round: group dividers and averages on the two 18-country bar charts.

- The 2026 rises give a forward test (strip): Eurostat's 2027 Q2 house prices, about October 2027.
- Arrears (ECB/EBA NPL data by country) would show distress directly; deposit rates for savers in variable-rate countries (MIR) are the other half of the cash-flow channel.

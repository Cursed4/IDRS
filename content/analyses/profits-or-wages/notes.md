# Notes: profits-or-wages

**Question.** Did profits or wages drive euro-area inflation in 2022–23, and did profits keep what they gained?

**Stage.** Published 19 December 2026 (run 53) **under the owner's eight-round rule**: no round reached the bar (average 8.0, none below 7.0). Published v8 (average **7.72**, the highest of the eight rounds; its fact-checker found no figure that disagrees with the data) with round-8 corrections only. Rounds 1–8: 7.38, 7.50, 7.62, 7.56, 7.70, 7.36, 7.66, 7.72 (runs 52–53). Details: `_review/profits-or-wages/scores.md`; snapshots v1–v8 and `v8-published` in `_review/profits-or-wages/`.

**Published claim.** Before production subsidies, profits' share of value added within industries gained +0.55 points of output in 2022 against +0.18 predicted from growth (yardstick fitted on the 22 years outside 2020–23), a miss 2.3 times the typical one; the share (value added less pay) went 46.13% (2019, the lowest of 1999–2019) → 47.38% (2022) → 47.59% (2023) → 46.07% (2025). Test: the 2026 accounts by industry (due 2027) showing a gain of 0.20 or more (prediction −0.09; about 4% if the claim holds).

## What changed my mind on the way
- v1–v5 (run 52): margins on sales did not widen in 2022 and moved against import prices. Round 5's economist showed a constant split of value added reproduces that pattern mechanically.
- v6: against the constant split, profits gained +1.15 points of output in 2021–22 (before subsidies); an in-sample regression on growth and import prices explained all but +0.31. Round 6: 2022 fitted itself (leverage 0.56); out of sample it is a 2.3σ miss.
- v7–v8: claim narrowed to an unusual 2022 rise, reversed by 2025 in level. Five countries: the growth link vanishes with year effects.

## Open issues for the first improvement (from round 8)
1. **Subsidies.** After production subsidies, 2022 is −0.24 against the yardstick and the 2020–22 excess (+0.75) is all 2020 (+0.83). Within industries net production taxes rose 0.61 points of output in 2022. Test the job-retention-unwinding reading directly (D39 by industry if served; nama_10_a64 has only D29X39).
2. **Mean reversion.** Add last year's level to the yardstick (round-8 economist: coefficient −0.09, se 0.05; 2022 miss +0.30; miss since 2019 by 2025 −0.03). Report both specifications.
3. **Industry detail.** Manufacturing (+0.18) and transport (+0.12) carry the part that survives either subsidy treatment; the economist found refining and basic metals (C19, C24) and air transport (H51) concentrate it. Each industry against its own yardstick.
4. **Mechanism test.** Compensation per employee (D1/SAL_DC) against the value-added deflator, 2021–25, by country; ECB negotiated wages.
5. **Measure.** Market industries without L, O, P, Q, T (finance); non-financial corporations (nasq_10_nf_tr).
6. **A test that can fail.** The 2026 test is close to decided by Q1–Q3 2026 quarterly data. Candidates: each country's 2026 gain against a mean-reverting yardstick; the 2027 quarterly profit share.
7. **Spain's** own yardstick slopes the wrong way (−0.04); prediction standard error (0.171) rather than residual standard error; four out-of-sample years (selection).
8. Design: profits and labour series styles differ between charts (shares chart: profits slate dashed; deflator chart: profits oxblood solid); "−0.63" label on phones; a "which measure says what" table (designer).
9. Comparison with the ECB's and IMF's published unit-profit decompositions (needs those documents read).

## Choices made without asking
- Profits = B1G − D1 − D29X39 (after production taxes and subsidies); before them = B1G − D1. Base 2019; within-industry weights of the previous year; yearly values rounded once and multi-year sums add the rounded values.
- The yardstick leaves import prices out (they are what the rival says matters) and is fitted outside 2020–23.
- Published v8 rather than v5 (7.70): v8 scored higher and its fact-checker found no figure that disagrees with the data; its flagged items were verbal summaries and one rounding sum of the kind round 5 also had (46.61 against 46.62), all corrected before publishing.

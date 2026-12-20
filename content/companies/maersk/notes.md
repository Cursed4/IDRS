# Notes: Maersk company deep dive

Started run 37 (18 December 2026). Status: draft. Panel rounds under the owner's rule (bar 8.0, none below 7.0, at most 8 rounds, hard rule on figure mismatches): see `_review/maersk/scores.md`.

## Question and data
- Question: what sets Maersk's profit now that it sells itself as an integrated logistics company, and will the 2026 surge last?
- Data (free, primary, fetched 18 December 2026): Maersk's six quarterly-figures workbooks (Q1 2020 to Q3 2026), Annual Report 2025, Interim Report Q3 2026 (investor.maersk.com serves all of them to the shell); ZIM's quarterly press releases Q1 2021 to Q3 2026 (investors.zim.com, through the Q4 report-list feed the site's pages use). Hapag-Lloyd's investor pages answer 403: not used.

## What the data showed
- Ocean EBIT correlates 0.97 with the loaded freight rate over 27 quarters (2020 Q1 to 2026 Q3) and −0.11 with loaded volume. Maersk's own sensitivity for 2026: $100/FFE on the rate is $1.3bn of EBIT; 100,000 FFE of volume $0.01bn.
- Since 2023 Ocean breaks even at a loaded rate near $2,159 (fit over 15 quarters; slope 0.78).
- Logistics & Services and Terminals together: $1.4bn to $2.5bn EBIT a year (2021–25); Terminals is the steady part (+49% 2021–25); logistics fell 45% in 2023 with the freight cycle and earned a 4.8% margin in 2025.
- Rate after fuel (loaded rate less bunker cost per loaded FFE) at or above $2,000 only in three spells: Q1 2021–Q1 2023, Q3–Q4 2024, Q2–Q3 2026. The first two fell below the line 4 and 2 quarters after their peaks. Since 2023 calm quarters max $1,948; disrupted min $2,119.
- The result that embarrassed the first idea: Ocean lost money in Q4 2025 and Q1 2026 with the Red Sea still closed and Gemini running; Maersk's own market review says the Red Sea detour no longer held back effective supply in 2025 (fleet +7.2%). So "disruption = profit" is too simple: only a disruption the fleet has not yet grown into lifts rates.

## Open issues
- From round 8's fact-check, also true of the published page: the mix chart's source line names only the latest workbook though its caption gives 2021–24 shares from older ones; the dashed line is drawn as a ramp between Q4 2025 and Q1 2026 where the caption describes a step. Fix at the first revision.
- The test's two earlier spells are a record of two.
- 2026 EBIT includes about $700m lower depreciation (ship lives 20 → 25 years).
- Terminals' 2025 EBIT includes a concession impairment reversal (amount not found in the Q3 2026 report).
- Dated follow-ups: Maersk FY2026 annual report (early February 2027: Q4 2026 rate and bunker, 2027 guidance); Q1 2027 (May 2027); the test reads the Q3 2027 interim report (early November 2027).

## Publication (run 37, 18 December 2026)
- Eight panel rounds (owner's rule: bar 8.0, none below 7.0, at most 8 rounds; hard rule on figure mismatches): 7.62, 7.80, 7.94, 8.04, 7.90, 7.90, 7.86 and round 8 (see `_review/maersk/scores.md`). Round 4 met the score bar but its fact-checker found a figure that mixed depreciation bases (blocked). No other round met the bar.
- **Published under the eight-round rule: v6** (round 6, average 7.90; its fact-checker found no figure that disagrees with the data). Corrections made before publishing, from round 6's own reports, wording and labels only: the lead chart's caption and the rail note no longer say the line runs to Q4 2027 (the chart ends at Q3 2026); "−216%" replaced by the amounts; the November fuel sensitivity is per tonne of fuel-oil equivalent; the $46m Terminals impairment named beside the $108m reversal; the date of Ocean's invested capital in the cost-of-capital sentence; "up to about $53" now "about $53 on average"; the mix chart's caption labels its 2021–25 series; SOURCES.md documents the $320 step. No new material.
- v7 and v8 (in `_review/maersk/`) are stronger on the argument (even odds stated in the strip, contract lag with the East–West rate, a pass scored on volumes and the rate) but each round found a mismatch; use v8 as the start of the first improvement (its analysis script is saved as `_review/maersk/v8/analyse.py`).

## Open issues
- From round 8's fact-check, also true of the published page: the mix chart's source line names only the latest workbook though its caption gives 2021–24 shares from older ones; the dashed line is drawn as a ramp between Q4 2025 and Q1 2026 where the caption describes a step. Fix at the first revision.
- Round 8's points: score the test on the mechanism (capacity per loaded FFE, idle fleet), exclude gains on sale from the test reading, ZIM EBIT per TEU beside Maersk's Ocean EBIT per FFE, Q3 2027 as a second reading, the 2027 contract round (Asia–Europe in January, Transpacific in May).
- Readers' most common complaint: "The view" is long and dense after one chart; designers asked for the test quarter on the lead chart and a rate-against-profit chart.

## First revision (run 63, 20 December 2026)
- Started from v8 (unpublished, stronger argument), with round 8's basis error fixed: the record table's five-quarter cell for Q1 2026 is now on the earlier depreciation basis (−$113, not −$60), computed in the script (EPF_OLD), and the five-quarter column is in chart_base_rate.csv.
- New material: Maersk's own fleet figures, Q1 2021 to Q3 2026 (chart_fleet_markers.csv, chart_fleet_fuel.csv): fuel per loaded container and per TEU of capacity, capacity per loaded container, fleet and volume growth; idle fleet and Q3 2026 cost changes typed from the interim report (pp. 10–11); dividend policy (AR2025 p. 41).
- What it showed: v9 claimed the 2026 surge "barely stretched Maersk's own fleet" from capacity per loaded container (+3.0% on the year in Q3 2026 against +10.5% to +16.8% in 2022). Round 1 broke it: that ratio is mostly inverted volume (correlation −0.93 with volume growth), 2021's first quarters looked like 2026's, and 2025 was a detour year (in levels Q3 2026 is 6.1% above Q3 2023). The volume-neutral measure, fuel per TEU of capacity, rose in 2024 (the detour: +4.1% to +16.8%) and fell in 2022 (congestion), 2025 (Gemini, falling rates) and 2026: so 2026 is not a second detour, and otherwise the measure does not identify the squeeze. This weakens the forecast's lean on the Red Sea case (2026 looks more like the Covid congestion, the longer spell).
- ZIM's investor feed answered 403 on 20 December 2026 (it served the shell on 18 December): ZIM's EBIT per TEU (asked for in round 8 and revision round 1) could not be added; not worked around.
- Still open: a market-wide measure of idle or tied-up capacity; the share of Maersk's cargo on contracts; the lead chart carried to Q4 2027 (dropped in v6 because end labels collided).
- **Published 20 December 2026 (run 63) under the owner's eight-round rule: v16 at 7.92** (rounds: 7.58, 7.48 blocked, 7.88, 7.84, 7.90, 7.82, 7.88, 7.92), with round-8 corrections only; details in `_review/maersk/scores.md`.
- What the revision changed in the argument: the claim is now the fade alone (H2 2027 average under $450), named as a bet on Hormuz and East Asian congestion easing; the evidence is the cost gap (at a rate just above its Red Sea peak, Q3 2026 earned $716 against $893 on one depreciation basis; per-container bridge table), which lowers the fall in rates needed (10–13%) but does not forecast rates; Maersk's own figures show no new detour and cannot separate congestion from price (handling cost per container at a 2020-on high, about 3% net of APM Terminals' revenue per move).
- Open issues for the next improvement (from round 8): a chart of profit per container against the loaded rate with the fit and 2026 marked; peers' profitability (ZIM EBIT per TEU once its feed answers; Hapag-Lloyd); the 2027 delivery schedule (needs a primary source); Maersk's liquidity reserve and gross borrowings (Q3 interim report, note 4); Ocean's other income and costs line (what it is); the page is long (about 6,000 words): cut "The view" by a third; table widths; the test's first data: Q4 2026 figures in February 2027 (record against the early warning).

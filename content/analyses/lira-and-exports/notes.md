# Notes: Does a weaker lira lift Turkish exports? (`lira-and-exports`)

## Question
Does a weaker lira lift Turkish exports? (From the owner's starting list.)

## Data (all free, read 18 December 2026; see docs/data/lira-and-exports/SOURCES.md)
- OECD Economic Outlook No 120 (SDMX API, sdmx.oecd.org): XPERF (export performance), XMKT, XGSV, TDDV, RPXGS, EXCHEB, EXCHUD. Outturn to 2025; 2026–28 are projections and are not used. CPIDR and ULCDR return nothing for Türkiye.
- BIS broad effective exchange rates via FRED: RBTRBIS (real, CPI), NBTRBIS (nominal), monthly to November 2026.
- Eurostat namq_10_gdp: Türkiye P6, P7, B1GQ and EU27 P7, chain-linked volumes, SCA, to 2026-Q2 (EU to Q3). Türkiye's P61/P62 (goods and services separately) return nothing.
- UN Comtrade preview API: Türkiye's exports by chapter and to Russia (643), 2019, 2021–2025. Chapter-level net weights are empty for Türkiye, so product volumes are not available from this route.
- CBRT EVDS needs a registered key (not used); TurkStat's data portal redirects (not tried further).

## Stage reached
Stage 4 (panel). Round 1 (v1) 7.56, round 2 (v2) 7.56, round 3 (v3) 7.96, round 4 (v4) 7.90, round 5 (v5) 8.04, round 6 (v6) 7.66. Not published; 14 rounds remain under the 20-round rule. v5 and v6 both carry labelling mismatches. The v7 plan, with the evidence computed in run 31 (start-year sweep, producer-price refits, quarterly EU-relative volumes, Comtrade products), is in `ops/current.md`. v4 states the effect (4.2% per 10% real fall, 95% range 0.6–8.0%; export volume with market growth held 4.7%, t 2.6) and the lira's part of the 2022–25 fall with its range (−4.6%, 95% range +1.4% to −10.2%). The plan for v5 is in `ops/current.md`.

Earlier: v2 changed the claim: the real lira has come with a modestly higher share (1.8–7.0% across nine methods, main 4.2%) and explains only part (4.6 points) of the 12.0% fall since 2022. The plan for v3 is in `ops/current.md`.

## Findings at v1
- Two-year effect of a 10% real fall: +4.2% share (t 2.4, 1998–2025); nominal −0.2% (t 0.3); with home demand +4.6%; leave-one-out 3.3–5.1%; excluding 2012, 2020–21: 3.5%; from 2003: 4.7%; 95% range 0.8–7.8%.
- All five real falls of 10%+ followed by share gains (+5.8% to +18.2%); rises: two of four followed by losses (2000 and 2010 not).
- Out of sample (fitted to 2022): rule predicted −0.2% for 2022–25 (lira −4.6%, trend +4.6%); actual −12.0%; miss 1.3 × the three-year error.
- H1 2026: Türkiye export volume −8.1% y/y; EU imports +3.1%.
- Russia: $10.9bn (2023) to $6.7bn (2025), 1.6% of 2022 exports.

## Open issues
- Run 31: the 2022–25 attribution is not identified (27% to 77% by start year; 11% to 99% on producer-price refits). Quarterly Eurostat data show no 2023 break against EU demand; the fall against the EU comes from late 2025. Lead v7 with the effect and this finding.
- Run 31: the producer-price approximation uses the EU's prices for all partners (with partners' ratio held flat it rises 4.6%, not 15.2%).
- Comparison exporters' XPERF and real rates are on the page since v5 and v6; their slopes split country by country (Korea and Italy carry the pooled 1.5%).
- The CBRT's PPI- and ULC-based real rates need an EVDS key (not usable by the scheduled runs).
- The disproof test's 2027 leg is partly anticipated by the H1 2026 fall (disclosed in Limits).
- No cost-based (ULC or PPI) real exchange rate on file; the OECD has none for Türkiye in EO 120. A free source would strengthen the 2023–25 argument.
- Goods and services are together (tourism inside the share).

## Review scores
See `_review/lira-and-exports/scores.md`.

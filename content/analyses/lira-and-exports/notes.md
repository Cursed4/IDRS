# Notes: Does a weaker lira lift Turkish exports? (`lira-and-exports`)

## Question
Does a weaker lira lift Turkish exports? (From the owner's starting list.)

## Data (all free, read 18 December 2026; see docs/data/lira-and-exports/SOURCES.md)
- OECD Economic Outlook No 120 (SDMX API, sdmx.oecd.org): XPERF (export performance), XMKT, XGSV, TDDV, RPXGS, EXCHEB, EXCHUD. Outturn to 2025; 2026–28 are projections and are not used. CPIDR and ULCDR return nothing for Türkiye.
- BIS broad effective exchange rates via FRED: RBTRBIS (real, CPI), NBTRBIS (nominal), monthly to November 2026.
- Eurostat namq_10_gdp: Türkiye P6, P7, B1GQ and EU27 P7, chain-linked volumes, SCA, to 2026-Q2 (EU to Q3). Türkiye's P61/P62 (goods and services separately) return nothing.
- Eurostat Comext DS-045409 (dissemination API): EU imports from TR, CN and EXT by HS chapter, euros and 100 kg, 2005–2025 yearly, monthly to 2026-10.
- UN Comtrade preview API: Türkiye's exports by chapter and to Russia (643), 2019, 2021–2025. Chapter-level net weights are empty for Türkiye, so product volumes are not available from this route.
- CBRT EVDS needs a registered key (not used); TurkStat's data portal redirects (not tried further).

## Stage reached
Run 33: rounds 9 and 10 (7.76, 7.82) on v9 and v10, built on Eurostat Comext (EU imports by chapter from Türkiye, China and outside the EU, euros and kg, 2005 to October 2026). The post-2022 half is now about EU shares by product: weight −8.6%, value +7.3% overall in 2022–25; clothing −37.3% by weight, −26.0% by value, premium per kilo 17.9% → 42.3%. The page's own share-on-premium slope explains only about a quarter of the clothing loss, so v11 should call it a volume loss larger than price explains (plan in ops/current.md).

Stage 4 (panel). Rounds 1–8: 7.56, 7.56, 7.96, 7.90, 8.04, 7.66, 7.48, 7.70. Not published; 12 rounds remain under the 20-round rule. v8 leads with the effect (about 4% per 10% real fall, 95% range 0.6–8.0%; 3.2–6.3% across start years 1996–2010; post-2009) and calls the lira's part of the 2022–25 loss unmeasured (27–77% by start year; 11–99% on producer-price refits). v7's claim that the 2023 loss lay outside the EU was dropped (round 7's economist: total exports over EU imports cannot locate a loss). v8's "lagged cost squeeze" (product split in dollars; exports over EU import volume −0.7%, −1.4%, −5.4%, −14.4% against 2022 in 2023, 2024, 2025, H1 2026) was marked "not contradicted at best" in round 8, partly against the page's own lag evidence. Plan for v9 in `ops/current.md` (Comext shares by chapter first).

Earlier: v2 changed the claim: the real lira has come with a modestly higher share (1.8–7.0% across nine methods, main 4.2%) and explains only part (4.6 points) of the 12.0% fall since 2022. The plan for v3 is in `ops/current.md`.

## Findings at v1
- Two-year effect of a 10% real fall: +4.2% share (t 2.4, 1998–2025); nominal −0.2% (t 0.3); with home demand +4.6%; leave-one-out 3.3–5.1%; excluding 2012, 2020–21: 3.5%; from 2003: 4.7%; 95% range 0.8–7.8%.
- All five real falls of 10%+ followed by share gains (+5.8% to +18.2%); rises: two of four followed by losses (2000 and 2010 not).
- Out of sample (fitted to 2022): rule predicted −0.2% for 2022–25 (lira −4.6%, trend +4.6%); actual −12.0%; miss 1.3 × the three-year error.
- H1 2026: Türkiye export volume −8.1% y/y; EU imports +3.1%.
- Russia: $10.9bn (2023) to $6.7bn (2025), 1.6% of 2022 exports.

## Open issues
- Run 33: v10 mismatches (clothing "high point" in 2022; alt text; value changes from undisplayed shares; 14% × 37.3%); the China-excluded clothing rule quoted in sample only (2007–22: 3.2%, t 1.0); the clothing rule by start year (1.4% from 2010 to 5.8% from 2006); partner-level and HS6 Comext data not yet fetched.
- Run 32: v8 mismatches to fix (vehicles 37.0%, machinery 20.0% from unrounded values; steel's fall all in 2023, partly regained). The sixteen-quarter quarterly fit (2.3% after eight quarters, 0.6% after sixteen, to 2022 Q4) argues against a long lira lag.
- Run 32: Comext (EU imports by chapter and partner, value and kg) is the next data to try: volume shares by product, and Chinese diversion into Europe.
- Run 31: the 2022–25 attribution is not identified (27% to 77% by start year; 11% to 99% on producer-price refits). Quarterly Eurostat data show no 2023 break against EU demand; the fall against the EU comes from late 2025. Lead v7 with the effect and this finding.
- Run 31: the producer-price approximation uses the EU's prices for all partners (with partners' ratio held flat it rises 4.6%, not 15.2%).
- Comparison exporters' XPERF and real rates are on the page since v5 and v6; their slopes split country by country (Korea and Italy carry the pooled 1.5%).
- The CBRT's PPI- and ULC-based real rates need an EVDS key (not usable by the scheduled runs).
- The disproof test's 2027 leg is partly anticipated by the H1 2026 fall (disclosed in Limits).
- No cost-based (ULC or PPI) real exchange rate on file; the OECD has none for Türkiye in EO 120. A free source would strengthen the 2023–25 argument.
- Goods and services are together (tourism inside the share).

## Review scores
See `_review/lira-and-exports/scores.md`.

# Xiaomi deep dive: working notes

Started run 64 (20 December 2026). Slug `xiaomi`, HKEX 01810, filings from HKEXnews (stock id 190371).

## How to rebuild
`python3 analysis/xiaomi/fetch.py && python3 analysis/xiaomi/fetch_memory.py && python3 analysis/xiaomi/parse.py && python3 analysis/xiaomi/analyse.py`
(fetch: about 2 minutes; fetch_memory: about 40 minutes, UN Comtrade's preview API answers 429 when called fast, one period per call; parse and analyse: seconds). Samsung decks, the November 2026 monthly return and the HKEX quotation page for 18 Dec 2026 were downloaded by hand into `_cache/` in run 64 with curl (URLs in docs/data/xiaomi/SOURCES.md); **next run: fold those downloads into fetch.py** so a fresh clone can rebuild.
`docs/data/xiaomi/` is not committed until publication; the data of each reviewed version are in `_review/xiaomi/v<N>/data/`.

## Claim (v1)
Xiaomi is passing 2026's dearer components on to buyers rather than defending volume; gross profit per phone (phone revenue less phone cost of sales, over shipments) stays at RMB 115 or more over Q4 2026 and Q1 2027 combined. Fail below RMB 100; undecided between. Rival: weighted-average costing delays the 2026 component prices (raw materials RMB 24.0bn to 58.9bn in nine months), so per-phone profit falls once the stock is used.

## Facts found (all in the data files)
- Per-phone gross profit by quarter, Q1 2021 to Q3 2026: low 92 (Q4 2022), high 179 (Q4 2023); 9M 2026 128 against 130.
- Xiaomi's stated reasons: 2022 trough = promotions, inventory write-downs, strong dollar (not memory); 2023 = cheaper memory and panels; 2024 Q2 onwards and all of 2026 = dearer components.
- Raw materials 58.9bn at Sep 2026 (previous high since 2021: 27.1bn, Sep 2021); finished goods down. Weighted-average costing (AR 2025 accounting policy).
- Japan's memory import unit value (Comtrade HS 854232) 2.1x in H1 2026 against H1 2025; US series has missing quantities (14 months).
- Samsung MX/NW operating profit KRW 11.0tn (9M 2025) to 1.5tn (9M 2026), losses in Q2 and Q3 2026; memory sales 5.3x in Q3 2026.
- Cars segment: operating result -3.1, -2.6, -3.4bn in 2026 quarters after +0.7 and +1.1 in H2 2025; 550,000 target for 2026 (March) needs 263,970 in Q4.
- Fair-value gains 48% of operating profit in 9M 2026.

## Open issues / next steps
- Fold the hand downloads into fetch.py (above).
- Possible additions: shipments by region (Xiaomi gives mainland China ASP comments only); Q4 2026 results due about March 2027 (test half 1).

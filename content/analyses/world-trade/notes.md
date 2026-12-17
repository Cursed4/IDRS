# Notes: world-trade

**Question.** Is the world really trading less relative to its output since 2008, or only trading fewer goods?

**Stage.** 4 (check and publish): panel rounds under the owner's five-reviewer gate (`ops/NOTES-FROM-EGE.md`). Scores in `_review/world-trade/scores.md`.

## Data
World Bank WDI through the API, read 17 December 2026 (series last updated 16 December 2026). `analysis/world-trade/fetch.py` (uses `_cache/` unless `--refresh`), `analysis/world-trade/analyse.py`. The API is slow: one to three minutes for an all-country request; run fetches in the background.

## What changed my mind on the way
- First idea: the fall in world trade/GDP since 2008 is prices (goods got cheaper). The WDI world aggregate at constant prices is flat (27.8% exports/GDP in 2008, 28.0% in 2024), which seemed to confirm it. But China has no constant-price trade in the WDI, so that aggregate imputes China; it cannot carry the claim.
- The country panel showed the fall is almost all China: outside China the value share is flat (57.5% to 57.1%), China's own share fell from 56.7% to 38.0% while its weight in the panel went from 7.8% to 17.8%. That became the claim.
- The WDI's headline series does not peak in 2008: 2022 (62.1%) is higher. 2008 is the pre-crisis peak. The text says so.
- Goods outside China do not fall steadily: they swing with commodity prices (41.5% in 2016, 49.7% in 2022, above 2008).
- UNCTAD goods-volume indices in the WDI (TX/TM.QTY.MRCH.XD.WD) give implausible paths for France and Germany (France's goods volume 52.7% to 32.4% of GDP while its goods value went 45.5% to 43.8%), so they are not used for a goods-volume measure. National-accounts volumes cover goods and services together.
- The WDI's 2025 world trade share (69.7%) is a coverage artefact: no 2025 trade data for the US, Japan and others on 17 Dec 2026.

## Open issues
1. Test the China hypothesis with OECD TiVA (domestic value added in China's exports; foreign value added in its final demand). Check access first.
2. Disproof test: check the volume panel's 2025 and 2026 values when the WDI has them for every panel economy (2025 was incomplete on 17 Dec 2026). Line 58.8% (2017 level).
3. Services measurement: balance-of-payments coverage improved over the period; a break check (BPM6 adoption around 2014) would show whether the services rise is partly statistical.

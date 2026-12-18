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

- Round 2 (economist) found that the API codes Venezuela's exports and imports as 0, not blank, for 1991 to 2011, so Venezuela sat in the panel trading nothing in 2008. The script now treats every zero as a gap; all panel figures moved (outside China 57.5 to 57.8 in 2008; China's part 90% to 84-86%).
- Round 2 (finance, economist): "outside China" includes trade with China. China's own trade rose from 4.8% to 8.2% of the others' GDP, so trade among the rest, net of China, fell about 4 points. The claim now says the rest trades about as much, but more of it with China.
- The weight/own-share split of China's part depends on the order of decomposition (round 1, all analytical reviewers); only China's total is quoted, as a range over the two orders.

- Run 20 (rounds 5 and 6): v5 split the world volume total into 126 measured economies and an estimated rest (mostly China); v6 answered the title for the world (goods 49.0→46.2, without China 48.4→48.9). Round 6 showed that "without China" still counts trade with China: goods trade among the non-China economies fell 44.4→42.0 on the windows (46.5 in 2008, 39.9 in 2024), and their goods trade with China rose 3.9→6.9% of their GDP. The goods claim must be restated. The size test with log GDP alone mixes income with size; with population, 2008 may be China's outlier year.

- Run 21 (rounds 7 and 8): v7 added population (SP.POP.TOTL) and China's 'normal level' from a yearly cross-country line (log trade/GDP on log population and log GDP per head, economies above $100bn): 2.39x in 2006, 1.24x in 2024. v8 measured goods alike on the lead chart, split the world's goods fall in both orders (China 115-118% between the windows, 67-70% against 2015-25), and showed the line's prediction range (10.9-86.3% in 2024): the line ranks, it cannot judge. Both rounds found one figure mismatch each (1.8 for 2.3; 4.2 for 4.1, from unprinted rounded averages). Round 8 showed the attribution depends on the base (2011-13 base: about half China), that the yearly refit moves the normal level (pooled line: flat at about 25-26), and that China's export volumes kept pace with GDP since 2015 while import volumes lagged (import replacement).

- Run 22 (v9, round 9): the v9 plan in ops/current.md (pooled normal level, goods throughout, volumes by direction) was carried out in scratch first, and the volume figures changed the piece. At 2015 prices (UNCTAD indices applied to 2015 dollar values) world goods trade fell 46.0 -> 41.1% of world real GDP between 2006-08 and 2022-24, more than in dollars (49.0 -> 46.2), and China's part of the fall is 34-55% on every base (in dollars 42-118%, and 434-482% of a 0.7-point fall from 2005-07). The other economies' goods trade with each other fell 42.3 -> 36.3% of their real GDP; their trade with China rose 4.2 -> 7.1, offsetting 48%. So 'mostly China' does not survive in volume: China is a third to just over a half. The pooled normal line (0.1%-of-world-GDP floor, year constants) was computed (China 2.60x its normal level in 2006, 5th of 63; 1.51x in 2024, 15th of 68; normal level 19.8-25.1%) and then dropped from the page, because the claim no longer rests on it. New data: China's gross capital formation at 2015 prices (NE.GDI.TOTL.KD). China's import volume grew with investment from 2015 to 2021 (35.6% and 36.9%) and fell 2.4% from 2021 to 2025 while investment rose 11.5% and real GDP 19.8%. The hypothesis became import replacement since 2021, with a test on 2025-27 import volume against the slower of real GDP and investment (two of nine past two-year spans would have failed, both before 2021). Rival not separated: a shift away from commodity-heavy building (needs imports by product, e.g. UN Comtrade, whose free preview API works).

## Open issues
0. Round 9 results and the v10 plan: see _review/world-trade/scores.md and ops/current.md.
5. China's imports by product (UN Comtrade, HS sections: ores and fuels against machinery and parts) would separate import replacement from the building slump. The free preview API answers without a key, one period per call.
1. Test the China hypothesis with OECD TiVA (domestic value added in China's exports; foreign value added in its final demand). Check access first.
2. Disproof test (v3 lines): trade outside China below 55.8% of GDP in both 2025 and 2026, or at constant prices without Ireland below 57.7% in both. Check when the WDI has 2025 and 2026 for every panel economy (2025 was incomplete on 17 Dec 2026).
3. Bilateral data (IMF DOTS or UN Comtrade) would replace the mirror approximation of trade with China. Check free access first.
4. Services measurement: balance-of-payments coverage improved over the period; a break check (BPM6 adoption around 2014) would show whether the services rise is partly statistical.

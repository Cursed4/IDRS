---
title: Is the world really trading less, or only trading fewer goods?
topic: Trade
standfirst: Neither, quite. Trade has kept pace with world output. Goods lost ground because China’s unusually high trade ratio fell back towards the norm for its size, and that fall ended around 2015.
summary: World trade has kept pace with output; goods fell from {{v:wg_a}}% to {{v:wg_b}}% of world GDP as China’s trade fell back towards normal, and have held level since 2015.
description: World Bank data show the world trades as much of its output as before 2008. Goods trade fell as a share of world output until 2015, as China’s trade returned towards the norm for its population and income, and has held level since.
claim: World goods trade fell because China’s trade fell back towards the norm for its population and income. That fall is over: through 2027 China’s trade will stay near its present level and world goods trade will hold its share of output.
evidence: China’s trade: {{v:cn_2006}}% of GDP in 2006 against a normal level of {{v:n100_2006}}%; {{v:cn_2024}}% in 2024 against {{v:n100_2024}}%. World goods trade: {{v:wg_2008}}% of world output in 2008, {{v:wg_2015}}% in 2015, an average of {{v:wg15_avg}}% since. World trade in total: {{v:w_val_a}}% in 2006–08, {{v:w_val_b}}% in 2022–24.
objection: The other economies trade fewer goods with each other: {{v:oe_a}}% of their GDP in 2006–08, {{v:oe_b}}% in 2022–24.
reply: Their goods trade with China rose from {{v:oc_a}}% to {{v:oc_b}}%, so their total held. The shift ended in 2014.
disproof: China’s trade outside {{v:cn_line_lo}}–{{v:cn_line_hi}}% of its GDP in both 2026 and 2027, or world goods trade below {{v:wg_line}}% of world output in both years.
disproof_short: China’s trade outside {{v:cn_line_lo}}–{{v:cn_line_hi}}% of its GDP, or world goods trade below {{v:wg_line}}% of world output, in 2026 and 2027.
questions: Is the world trading less than in 2008? | Why does China trade less of its output?
status: draft
published: 2026-12-17
---

## The short answer

The world is not trading less. On averages for 2006–08 and 2022–24, world trade was {{v:w_val_a}}% and {{v:w_val_b}}% of world output in value ({{v:w_val_2024}}% in 2024 alone), and {{v:w_vol_a}}% and {{v:w_vol_b}}% in volume ({{v:w_vol_2024}}%).

It does trade fewer goods: {{v:wg_a}}% of world output, then {{v:wg_b}}% ({{v:wg_2024}}% in 2024), while services rose from {{v:ws_a}}% to {{v:ws_b}}%. The goods share came down by 2015 and has not fallen since.

The cause is China. Its trade fell from {{v:cn_a}}% of its GDP to {{v:cn_b}}% while its share of world output grew {{v:cn_sh_x}} times. My hypothesis is that China’s trade in the 2000s was far above the norm for an economy of its population and income, and that the fall was a return towards that norm, which was largely over by 2015.

## Background

From 1990 to 2008 world trade volumes grew {{v:wtv_g_pre}}% a year against {{v:wgv_g_pre}}% for world output; from 2008 to 2024 both grew {{v:wtv_g_post}}% a year. The end of that run is often read as a retreat from globalisation.

Constantinescu, Mattoo and Ruta (2020) traced part of the slowdown to slower growth in the splitting of production across borders. Baldwin (2022) argued that ‘peak globalisation’ is a myth: goods trade fell largely through prices and China, while services kept growing. This piece measures the world, China and the other economies on one set of data and sets a test.

## Data and method

All data are annual, from the World Bank’s World Development Indicators (WDI), read on 17 and 18 December 2026. Trade is exports plus imports of goods and services as a share of GDP; goods are customs figures and services balance-of-payments figures, so they need not add up to trade.

- **Windows.** ‘Then’ and ‘now’ are the averages of 2006–08 and 2022–24, so that neither rests on one year’s prices; the latest year is given beside them.
- **World and China.** Ratios of the World Bank’s world totals and of China’s own figures, in current dollars. Volume uses the same totals at 2015 prices; China has no constant-price trade in the WDI, so the world volume total includes the World Bank’s estimates for China.
- **The other economies.** The world less China. Their goods trade *with China* is taken as China’s own goods exports plus imports; their trade *with each other* is world goods less twice China’s. Both are over world GDP less China’s.
- **China’s normal level.** For each year, a least-squares line across the other economies with GDP above $100bn ({{v:n100_lo}} to {{v:n100_hi}} of them) relates the log of trade/GDP to the log of population and the log of GDP per head. China’s normal level is the line’s value at China’s population and income. As checks, the line is refitted above $50bn and $250bn, and across all economies with a squared population term.

## Findings

{{v:table_windows}}

^ % of GDP, averages of three years and 2024; China’s share of world GDP is % of world GDP. Rows are rounded separately, so parts may not add to totals.

### China came down to near its normal level

{{chart:norm}}

In 2006 China traded {{v:cnx_2006}} times its normal level; in 2024, {{v:cnx_2024}} times. Ranked by how far each economy above $100bn sat above its own normal level, China was {{v:rank_2006}} of {{v:of_2006}} in 2006 and {{v:rank_2024}} of {{v:of_2024}} in 2024. The normal level itself barely moved, from {{v:n100_2008}}% in 2008 to {{v:n100_2024}}%; on the three floors it lies between {{v:nr_lo_2008}}% and {{v:nr_hi_2008}}% in 2008 and between {{v:nr_lo_2024}}% and {{v:nr_hi_2024}}% in 2024. China’s fall was its own gap closing, not its size or income catching up.

The fall is in both directions: China’s exports went from {{v:cnex_a}}% to {{v:cnex_b}}% of its GDP and its imports from {{v:cnim_a}}% to {{v:cnim_b}}%. Since 2015 its trade has stayed between {{v:cn15_lo}}% ({{v:cn15_lo_year}}) and {{v:cn15_hi}}% ({{v:cn15_hi_year}}); it was {{v:cn_2025}}% in 2025.

### Outside China, goods held their share but changed partners

The other economies’ goods trade with all partners was {{v:og_a}}% of their GDP in 2006–08 and {{v:og_b}}% in 2022–24. On other windows (2005–07, 2011–13, 2023–24) and in 2024 it stays within {{v:og_maxgap}} points of the 2006–08 level.

Within that total the partners changed. Goods trade with China rose from {{v:oc_2000}}% of the others’ GDP in 2000 to {{v:oc_2014}}% in 2014, and has stayed between {{v:oc14_lo}}% and {{v:oc14_hi}}% since. Goods trade with each other averaged {{v:oe_2011_13}}% in 2011–13, stepped down to {{v:oe_2015}}% in 2015, when the value of world trade fell relative to its volume, and has averaged {{v:oe15_avg}}% since. In volume, the {{v:n_vpanel}} economies that publish constant-price trade ({{v:m_kwt_b}}% of world output) went from {{v:mv_a}}% to {{v:mv_b}}% of their GDP.

## The argument

**What the data show.** The world trades as much of its output as before 2008, with services in place of some goods. The fall in goods is China’s: its trade fell from far above the norm for its size and income to a little above it, while its weight in the world grew. The other economies trade as many goods as before, more of them with China.

> **Hypothesis.** China’s trade in 2003–08 was inflated by a boom in processing trade, the assembly of imported parts for export, which counts the parts twice. As Chinese suppliers replaced imported parts (Kee and Tang, 2016, found this among processing exporters in 2000–07), trade fell back towards what an economy of China’s population and income normally does. That return was largely complete by 2015.

**The rivals.** A *turn inward* by China, through self-reliance policies, predicts a fall that continues through the normal level; since 2015 China’s trade has been flat and is still above it. *Size* predicts that China trades less as it grows, but its normal level has not fallen. A *retreat by the world* predicts falling ratios outside China, where goods held their share and measured volumes rose. *Prices* move the value of goods trade from year to year, and the windows are chosen to dampen them; they cannot explain why China fell and the others did not.

**The test.** The claim fails if, in both 2026 and 2027, China’s trade is below {{v:cn_line_lo}}% of its GDP (below every year since 2000; the lowest was {{v:cn_min}}% in {{v:cn_min_year}}) or above {{v:cn_line_hi}}% (about its level in 2014). The first would be a turn inward through the norm; the second a new boom in trade. From {{v:cn_2025}}% in 2025, the lower line needs a fall of {{v:cn_drop_needed}} points; China fell {{v:cn_fall_2015}} points in 2015 and {{v:cn_fall_2009}} in 2009.

It also fails if world goods trade is below {{v:wg_line}}% of world output in both years: below every year since 2004, including 2009 and 2020. From {{v:wg_2025}}% in 2025 that needs a fall of {{v:wg_drop_needed}} points. A repeat of 2015–16, when goods prices fell for two years, would give {{v:rep15}}% and then {{v:rep16}}%: close, but one year below the line does not fail it. Both lines need the WDI’s figures for 2027, which should appear in 2028.

## Objections and replies

**‘The other economies trade fewer goods with each other.’** They do, by {{v:oe_d}} points between the windows. Their trade with China rose by more, so their goods trade in total held. Both moves were over by 2015 and neither has continued since.

**‘The normal level depends on the line.’** Lines like this are loose: one standard deviation of the gaps is a factor of {{v:sdx_lo}} to {{v:sdx_hi}}. China’s gap was {{v:z_2006}} standard deviations in 2006 and {{v:z_2024}} in 2024. A straight line through every economy, small islands included, gives China a normal level of {{v:lin_all_2008}}% in 2008 and {{v:lin_all_2024}}% in 2024; it fits large economies badly, which is why the main line uses those above $100bn.

**‘Part of China’s fall is prices.’** Probably. On the UNCTAD goods volume index in the WDI, China’s goods trade fell from {{v:cngv_a}}% to {{v:cngv_b}}% of its GDP at 2015 prices, about a quarter, against {{v:cng_fallpct}}% in dollars. The normal level is measured in dollars for every economy, so the comparison is like for like.

## Limits

- Trade with China is inferred from China’s side of the books, not from bilateral records, and Taiwan is not in the WDI.
- The normal level is a cross-country association, not a model of what China should trade.
- World volume includes the World Bank’s estimates for China and others without constant-price data.
- Trade within the European Union counts as trade and trade within China does not.

## Sources

- World Bank, World Development Indicators, via the [World Bank API](https://data.worldbank.org/): series NE.EXP.GNFS.CD, NE.IMP.GNFS.CD, NY.GDP.MKTP.CD, NE.EXP.GNFS.KD, NE.IMP.GNFS.KD, NY.GDP.MKTP.KD, TX.VAL.MRCH.CD.WT, TM.VAL.MRCH.CD.WT, BX.GSR.NFSV.CD, BM.GSR.NFSV.CD, TX.QTY.MRCH.XD.WD, TM.QTY.MRCH.XD.WD, SP.POP.TOTL, NE.TRD.GNFS.ZS. Read 17 and 18 December 2026.
- Richard Baldwin (2022), ‘[The peak globalisation myth](https://cepr.org/voxeu/columns/peak-globalisation-myth-part-1)’, parts 1 to 4, VoxEU, CEPR.
- Cristina Constantinescu, Aaditya Mattoo and Michele Ruta (2020), ‘[The Global Trade Slowdown: Cyclical or Structural?](https://econpapers.repec.org/RePEc:oup:wbecrv:v:34:y:2020:i:1:p:121-142.)’, *World Bank Economic Review* 34(1), 121–142.
- Hiau Looi Kee and Heiwai Tang (2016), ‘[Domestic Value Added in Exports: Theory and Firm Evidence from China](https://doi.org/10.1257/aer.20131687)’, *American Economic Review* 106(6), 1402–1436.
- Every file, with its series codes and the date it was read, is listed in [SOURCES.md](../../data/world-trade/SOURCES.md).

## Revision history

- 17 December 2026: first draft.

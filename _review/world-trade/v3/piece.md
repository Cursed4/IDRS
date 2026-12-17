---
title: Is the world really trading less, or only trading fewer goods?
topic: Trade
standfirst: The world trades a smaller share of its output than in 2008 mainly because China does. The rest of the world trades about as much as it did, but more of it with China and more of it in services.
summary: China accounts for {{v:china_pct_lo}}% to {{v:china_pct_hi}}% of the fall in trade as a share of GDP since 2008; outside China, trade was {{v:excn_2008}}% of GDP in 2008 and {{v:excn_2024}}% in 2024.
description: World Bank data for 111 economies show that China accounts for most of the fall in trade relative to output since 2008, while the rest of the world trades about the same share, more of it with China and in services.
claim: The world trades less of its output than in 2008 mainly because China does. The rest trades about the same share, more of it with China and in services; in volume, its trade has only kept pace with output since 2018.
evidence: China accounts for **{{v:china_pct_lo}}% to {{v:china_pct_hi}}%** of the panel's {{v:d_total}}-point fall. Outside China trade was **{{v:excn_2008}}%** of GDP in 2008 and **{{v:excn_2024}}%** in 2024; goods fell {{v:goods_excn_fall}} points and services rose {{v:serv_excn_rise}}.
objection: Leaving China out flatters the rest. With 2024 GDP weights its share fell {{v:fixed24_fall}} points, the average economy's {{v:mean_fall}}, and trade among the rest, net of China, about {{v:among_fall}}.
reply: True. None is near China's own fall of {{v:china_fall}} points, and trade volumes outside China have not fallen.
disproof: Trade outside China below {{v:valline}}% of GDP, two points under 2008, in both 2025 and 2026; or, at constant prices and without Ireland, below {{v:vline}}% in both years.
disproof_short: Trade outside China below {{v:valline}}% of GDP in both 2025 and 2026, or below {{v:vline}}% at constant prices without Ireland.
questions: Is the world trading less than in 2008? | How much of the fall in world trade is China?
status: draft
published: 2026-12-17
---

## The short answer

The world as a whole is trading a little less of its output than in 2008, and most of that fall is China's. The rest of the world is trading about as much as before, but more of it with China and more of it in services.

In a panel of {{v:n_panel}} economies with complete data, trade (exports plus imports of goods and services) fell from {{v:world_2008}}% of GDP in 2008 to {{v:world_2024}}% in 2024, by {{v:d_total}} points before rounding. China's trade fell from {{v:china_2008}}% to {{v:china_2024}}% of its GDP while its economy grew from {{v:cn_share_2008}}% to {{v:cn_share_2024}}% of the panel's output. Those two changes account for {{v:china_part_lo}} to {{v:china_part_hi}} points of the fall ({{v:china_pct_lo}}% to {{v:china_pct_hi}}%, depending on the order of the calculation).

In the other {{v:n_excn}} economies, trade was {{v:excn_2008}}% of GDP in 2008 and {{v:excn_2024}}% in 2024. So ‘fewer goods’ is true there, but only in part: goods fell by {{v:goods_excn_fall}} points of GDP and services rose by {{v:serv_excn_rise}}. Measured at constant prices, their trade grew faster than output until 2018 and has kept pace with it since. That is a stall, not a retreat.

## Background

On the World Bank's headline measure, world trade rose from {{v:wdi_trd_1990}}% of world GDP in 1990 to {{v:wdi_trd_2008}}% in 2008. Since then it has moved up and down, to {{v:wdi_trd_2022}}% in 2022 when commodity prices spiked and {{v:wdi_trd_2024}}% in 2024.

Economists call the end of the long rise the ‘global trade slowdown’. Constantinescu, Mattoo and Ruta (2020) found that the long-run link between trade and income weakened in the 2000s, and traced it to slower growth in the splitting of production across borders. In a series of columns, Baldwin (2022) argued that ‘peak globalisation’ is a myth: the goods ratio fell largely through commodity prices and China, while services trade kept growing. This piece measures how much of the fall is China's and tests what is left.

## Data and method

All data are annual, from the World Bank's World Development Indicators (WDI), read on 17 December 2026.

- **Trade** is exports plus imports of goods and services from the national accounts, as a share of GDP. **Goods** are merchandise trade (customs basis, World Trade Organization) and **services** are service trade (balance of payments). Because they come from different sources, goods and services need not add up exactly to trade.
- **The panel** is every economy with all of these series in every year from 2000 to 2024: {{v:n_panel}} economies, {{v:cov_min}}% to {{v:cov_max}}% of world GDP. Membership is fixed. Each share is a total over a total, so large economies count for more. A zero in the source is treated as a gap: the WDI shows Venezuela's trade as zero from 1991 to 2011.
- **Volumes** use trade and GDP at constant 2015 prices for the {{v:n_vpanel}} economies that have them in every year ({{v:vcov_2024}}% of world GDP in 2024). The WDI has no constant-price trade for China.

The World Bank's world totals give a fall of {{v:wsum_2008}}% to {{v:wsum_2024}}%; its headline ratio, built another way, {{v:wdi_trd_2008}}% to {{v:wdi_trd_2024}}%. The shares of the fall above are of the panel's fall. 2025 is left out because the WDI had no 2025 trade figures for the United States, Japan and others when read. Sums in the text use the rounded figures shown.

## Findings

### China's share fell by a third

The lead chart shows the panel's trade share with and without China. Outside China it rose {{v:excn_rise_pre}} points from 2000 to 2008 and has moved around that level since: down in 2009 and to {{v:excn_2020}}% in 2020, down in 2015 and 2016 when commodity prices collapsed, up in 2022 when they spiked. China's share fell from {{v:china_2008}}% to {{v:china_2024}}%. The pattern does not depend on 2008 as the starting year:

{{v:table_bases}}

^ Trade, goods and services as % of GDP, current US dollars. ‘All {{v:n_panel}}’ is the whole panel; ‘excl. China’ is the other {{v:n_excn}}.

### Outside China, flat or slightly down, depending on the counting

| Trade outside China, % of GDP | 2008 | 2024 |
|---|---:|---:|
| The panel ({{v:n_excn}} economies), current GDP weights | {{v:excn_2008}} | {{v:excn_2024}} |
| Same, 2008 GDP weights | {{v:excn_2008}} | {{v:excn_fixed_2024}} |
| Same, 2024 GDP weights | {{v:excn_fixed24_2008}} | {{v:excn_2024}} |
| Same, GDP weights at constant prices | {{v:excn_kw_2008}} | {{v:excn_kw_2024}} |
| National accounts only ({{v:n_nap}} economies) | {{v:nap_2008}} | {{v:nap_2024}} |
| World Bank world totals, less China | {{v:wldx_2008}} | {{v:wldx_2024}} |
| Panel without four trading hubs | {{v:exh_2008}} | {{v:exh_2024}} |
| Panel without the United States | {{v:excnus_2008}} | {{v:excnus_2024}} |

^ The hubs are the Netherlands, Singapore, Luxembourg and Hong Kong. The national-accounts panel needs only trade and GDP, so it adds Ireland, Belgium and the UAE.

Across these {{v:n_alts}} countings the share outside China falls by at most {{v:alt_maxfall}} points and rises in {{v:alt_n_rise}}. Counting each economy equally, the average share fell {{v:mean_fall}} points and the median {{v:median_fall}}; {{v:n_fell}} of the {{v:n_excn}} economies trade a smaller share than in 2008.

The United States weighs on the total: its own trade fell from {{v:usa_2008}}% to {{v:usa_2024}}% of its GDP. Its weight outside China rose from {{v:us_wt_2008}}% to {{v:us_wt_2024}}% at current prices but only from {{v:us_kwt_2008}}% to {{v:us_kwt_2024}}% at constant prices, so most of that rise is prices and exchange rates.

### More of it with China

China's exports plus imports rose from {{v:cnrest_2008}}% of the other economies' GDP in 2008 to {{v:cnrest_2024}}% in 2024. Almost every flow of China's is another economy's flow with China, so trade among the other economies, net of China, fell from about {{v:among_2008}}% to {{v:among_2024}}% of their GDP. This is approximate: partner records differ, and Taiwan is not in the WDI. The rest of the world held its trade share by trading more with China.

### Goods gave way to services

{{chart:mix}}

Outside China, goods fell from {{v:goods_excn_2008}}% to {{v:goods_excn_2024}}% of GDP and services rose from {{v:serv_excn_2008}}% to {{v:serv_excn_2024}}%: services made up about {{v:serv_offset_pct}}% of the goods lost, or {{v:exh_offset_pct}}% without the four hubs. Services rose in {{v:serv_rise_years}} of the {{v:serv_years}} years. Goods swing with commodity prices, from {{v:goods_excn_2016}}% in 2016 to {{v:goods_excn_2022}}% in 2022.

### In volume, a stall after 2018

{{chart:volume}}

At constant prices, trade in the {{v:n_vpanel}} economies with volume data grew {{v:vtrade_g_post}}% a year after 2008 against GDP growth of {{v:vgdp_g_post}}% (before 2008, {{v:vtrade_g_pre}}% against {{v:vgdp_g_pre}}%). From 2018 to 2024 trade grew {{v:vtrade_g_18}}% a year and GDP {{v:vgdp_g_18}}%. Without Ireland, whose trade volumes are swollen by contract manufacturing, the share was {{v:vnoirl_2018}}% in 2018 and {{v:vnoirl_2024}}% in 2024. The rise since 2008 is in rich economies: from {{v:vhi_2008}}% to {{v:vhi_2024}}% in the {{v:n_vhi}} high-income ones, but from {{v:vlo_2008}}% to {{v:vlo_2024}}% in the other {{v:n_vlo}}, India and Indonesia among them.

The gap between the chart's lines is the price of trade relative to all output: with 2015 as 100, it was {{v:relprice_2008}} in 2008 and {{v:relprice_2024}} in 2024.

## The argument

**What the data show.** China's own trade ratio and its growing weight account for {{v:china_pct_lo}}% to {{v:china_pct_hi}}% of the fall. Outside China the share of trade in output falls by at most {{v:alt_maxfall}} points however it is weighted, but a growing part of it is trade with China, and less of it is goods.

**The rivals tested.** A general retreat from trade predicts falling trade volumes outside China after the tariff rises of 2018. They have not fallen: {{v:vreal_2018}}% of GDP in 2018, {{v:vreal_2024}}% in 2024. A stall, in which trade stops outgrowing output, fits those years and is compatible with the claim. So is the reading that trade among the rest was partly replaced by trade with China, which the mirror figures support.

**The test.** If the rest of the world begins to trade less, its value share will fall clearly below its 2008 level and its volume share below the range since 2018. The lines are {{v:valline}}% of GDP in value (two points under 2008) and {{v:vline}}% at constant prices without Ireland (the 2024 level less the largest one-year fall outside a recession since 2010, {{v:vnoirl_worst_fall}} points). Either line must be crossed in both 2025 and 2026, so that one year's commodity prices cannot decide it. The tariff rises of 2025 make this a live test, though complete WDI data for 2026 may not appear before 2028.

**Inference, a hypothesis.** China's fall reflects China making more of what it used to import and selling more of its output at home, as a very large economy would be expected to. Kee and Tang (2016) found that Chinese processing exporters replaced imported materials with domestic ones in the 2000s, and China's goods trade fell from {{v:goods_china_2008}}% to {{v:goods_china_2024}}% of its GDP. Whether that is volume or prices cannot be settled with the WDI; trade in value added (OECD TiVA) would test it.

## Objections and replies

**‘Leaving China out is cherry-picking.’** China is part of the world, and the page says first that the world trades less. The point is where the fall sits.

**‘The flat line outside China is just commodity prices.’** Values do move with oil and metal prices, as 2015 and 2022 show. But trade got cheaper relative to output after 2008, which works against the claim, and volumes did not fall.

**‘Services are measured better now than in 2008.’** Possibly. If so, the swap from goods to services is smaller than it looks. The totals for trade do not depend on how they split into goods and services.

## Limits

- Volumes exclude China and cover {{v:vcov_2024}}% of world GDP in 2024, goods and services together. The WDI's goods-volume indices are too rough to use: for France they show goods volume falling from {{v:gvol_fra_2008}}% to {{v:gvol_fra_2024}}% of GDP while goods value went from {{v:gval_fra_2008}}% to {{v:gval_fra_2024}}%.
- Trade with China is inferred from China's side of the books, not from bilateral records.
- The China hypothesis rests on aggregate data and the literature, not on a test.

## Sources

- World Bank, World Development Indicators, via the [World Bank API](https://data.worldbank.org/): series NE.EXP.GNFS.CD, NE.IMP.GNFS.CD, NY.GDP.MKTP.CD, NE.EXP.GNFS.KD, NE.IMP.GNFS.KD, NY.GDP.MKTP.KD, TX.VAL.MRCH.CD.WT, TM.VAL.MRCH.CD.WT, BX.GSR.NFSV.CD, BM.GSR.NFSV.CD, TX.QTY.MRCH.XD.WD, TM.QTY.MRCH.XD.WD, NE.TRD.GNFS.ZS. Read 17 December 2026.
- Richard Baldwin (2022), ‘[The peak globalisation myth](https://cepr.org/voxeu/columns/peak-globalisation-myth-part-1)’, parts 1 to 4, VoxEU, CEPR.
- Cristina Constantinescu, Aaditya Mattoo and Michele Ruta (2020), ‘[The Global Trade Slowdown: Cyclical or Structural?](https://econpapers.repec.org/RePEc:oup:wbecrv:v:34:y:2020:i:1:p:121-142.)’, *World Bank Economic Review* 34(1), 121–142.
- Hiau Looi Kee and Heiwai Tang (2016), ‘[Domestic Value Added in Exports: Theory and Firm Evidence from China](https://doi.org/10.1257/aer.20131687)’, *American Economic Review* 106(6), 1402–1436.
- Every file, with its series codes and the date it was read, is listed in [SOURCES.md](../../data/world-trade/SOURCES.md).

## Revision history

- 17 December 2026: first draft.

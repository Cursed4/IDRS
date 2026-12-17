---
title: Is the world really trading less, or only trading fewer goods?
topic: Trade
standfirst: Neither, on the whole. The world trades about the same share of its output as before the 2008 crash; what stopped in 2008 was the rise. Beneath the flat total, China trades less of its own output and goods have given way to services.
summary: World trade volume was {{v:wv_2008}}% of world GDP in 2008 and {{v:wv_2024}}% in 2024; since 2008 trade has grown only as fast as output, after growing twice as fast before.
description: World Bank data show world trade has held at about 56% of world output in volume since 2008: it stopped rising rather than fell. China trades less of its own output, the rest trades more with China, and goods have given way to services.
claim: The world is not trading less: it trades about the same share of its output as before the 2008 crash. What stopped in 2008 was the rise. Beneath the flat total, China trades less of its own output and goods gave way to services.
evidence: World trade volume was **{{v:wv_2008}}%** of world GDP in 2008 and **{{v:wv_2024}}%** in 2024; since 2008 volumes have grown as fast as GDP. In value, 2006–08 averaged **{{v:ws_avg0608}}%** and 2022–24 **{{v:ws_avg2224}}%**.
objection: In value, trade fell from {{v:ws_2008}}% of world GDP in 2008 to {{v:ws_2024}}%, and China's own trade from {{v:china_2008}}% to {{v:china_2024}}% of its GDP.
reply: 2008 was a price peak: traded goods were dearer relative to output ({{v:wrel_2008}} against {{v:wrel_2024}} in 2024, 2015 = 100). China's fall is real, but the rest traded more with China.
disproof: World trade volume below {{v:wv_line}}% of world GDP in both 2025 and 2026, below any year since 2011 bar the 2020 recession.
disproof_short: World trade volume below {{v:wv_line}}% of world GDP in both 2025 and 2026.
questions: Is the world trading less than in 2008? | How much of the fall in world trade is China?
status: draft
published: 2026-12-17
---

## The short answer

Neither, on the whole. The world trades about the same share of its output as it did before the financial crisis. What ended in 2008 was the long rise: from 1990 to 2008 world trade volumes grew {{v:wtv_g_pre}}% a year against {{v:wgv_g_pre}}% for world GDP, and since then both have grown {{v:wtv_g_post}}% a year.

Measured at constant prices, world trade was {{v:wv_1990}}% of world GDP in 1990, {{v:wv_2008}}% in 2008 and {{v:wv_2024}}% in 2024. Measured in current dollars it fell from {{v:ws_2008}}% to {{v:ws_2024}}%, but 2008 was a year of unusually dear traded goods; the averages for 2006–08 and 2022–24 are {{v:ws_avg0608}}% and {{v:ws_avg2224}}%.

Two things have changed beneath the flat total. China trades a much smaller share of its own output, {{v:china_2024}}% against {{v:china_2008}}%, and the rest of the world trades more with China. And outside China, goods have given way to services, so 'fewer goods' is partly true.

## Background

On the World Bank's headline measure, world trade rose from {{v:wdi_trd_1990}}% of world GDP in 1990 to {{v:wdi_trd_2008}}% in 2008, then moved up and down: {{v:wdi_trd_2022}}% in 2022, {{v:wdi_trd_2024}}% in 2024. The end of the long rise is often called the ‘global trade slowdown’, and sometimes read as a retreat from globalisation.

Constantinescu, Mattoo and Ruta (2020) found that the long-run link between trade and income weakened in the 2000s, and traced part of it to slower growth in the splitting of production across borders. Baldwin (2022) argued that ‘peak globalisation’ is a myth: the goods ratio fell largely through prices and China, while services trade kept growing. This piece measures those claims on one set of data and sets a test.

## Data and method

All data are annual, from the World Bank's World Development Indicators (WDI), read on 17 December 2026.

- **World totals.** Exports plus imports of goods and services, divided by world GDP, from the World Bank's world aggregates: in current dollars (value) and at constant 2015 prices (volume). The volume totals include the World Bank's estimates for economies that publish no constant-price trade, China among them.
- **The panel.** To look inside the total: every economy with trade, GDP, goods and services in every year from 2000 to 2024, {{v:n_panel}} economies and {{v:cov_min}}% to {{v:cov_max}}% of world GDP, with fixed membership. Each share is a total over a total. **Goods** are merchandise trade (customs basis) and **services** are service trade (balance of payments), so they need not add up exactly to trade. A zero in the source is treated as a gap; the WDI shows Venezuela's trade as zero from 1991 to 2011.

2025 is left out: the WDI had no 2025 trade figures for the United States, Japan and others when read. Its preliminary 2025 world volume share is {{v:wv_2025_prelim}}%. Sums in the text use the rounded figures shown.

## Findings

### The world: flat since 2008, in volume and on average in value

The lead chart shows the two measures. Volume rose steadily to 2008 and has stayed between {{v:wv_lo_11}}% and {{v:wv_hi_post}}% of world GDP since 2011. Value swings around it with the price of traded goods relative to all output: with 2015 as 100, that price was {{v:wrel_2008}} in 2008, {{v:wrel_2016}} in 2016, {{v:wrel_2022}} in 2022 and {{v:wrel_2024}} in 2024. The value share's fall since 2008 is a comparison with a price peak.

{{v:table_world}}

^ % of GDP. World value and volume from the World Bank's world totals; ‘Excl. China’ and ‘China’ are the panel, in current prices.

### Inside the total: China trades less of its own output

{{chart:share}}

In the panel, trade fell from {{v:world_2008}}% of GDP in 2008 to {{v:world_2024}}% in 2024. China's trade fell from {{v:china_2008}}% to {{v:china_2024}}% of its GDP while its economy grew from {{v:cn_share_2008}}% to {{v:cn_share_2024}}% of the panel's output. Those two changes account for {{v:china_part_lo}} to {{v:china_part_hi}} of the {{v:d_total}}-point fall, depending on the order of the calculation; the other {{v:n_excn}} economies account for about {{v:rest_part}}. China's trade did not shrink: it rose from {{v:cn_on_panel_2008}}% to {{v:cn_on_panel_2024}}% of the panel's GDP. China's own economy simply grew faster.

Outside China, trade is about where it was in 2008 on most ways of counting:

| Trade outside China, % of GDP | 2008 | 2024 |
|---|---:|---:|
| The panel ({{v:n_excn}} economies) | {{v:excn_2008}} | {{v:excn_2024}} |
| Same, 2008 GDP weights | {{v:excn_2008}} | {{v:excn_fixed_2024}} |
| Same, 2024 GDP weights | {{v:excn_fixed24_2008}} | {{v:excn_2024}} |
| Same, GDP weights at constant prices | {{v:excn_kw_2008}} | {{v:excn_kw_2024}} |
| National accounts only ({{v:n_nap}} economies) | {{v:nap_2008}} | {{v:nap_2024}} |
| World Bank world totals, less China | {{v:wldx_2008}} | {{v:wldx_2024}} |
| Panel without four trading hubs | {{v:exh_2008}} | {{v:exh_2024}} |

^ The hubs are the Netherlands, Singapore, Luxembourg and Hong Kong. The national-accounts panel needs only trade and GDP, so it adds {{v:nap_add}} economies, among them Ireland, Belgium and Austria.

The share falls by at most {{v:alt_maxfall}} points on any of these weighted measures. Counted economy by economy, it is more mixed: {{v:n_fell}} of the {{v:n_excn}} trade a smaller share than in 2008, and the median fell {{v:median_fall}} points.

### More of it with China

China's exports plus imports rose from {{v:cnrest_2008}}% of the other economies' GDP to {{v:cnrest_2024}}%. Since almost every flow of China's is another economy's flow with China, trade among the other economies, net of China, fell from about {{v:among_2008}}% to {{v:among_2024}}% of their GDP. The figure is approximate: partner records differ, and Taiwan is not in the WDI. The rest of the world kept its trade share by trading more with China.

### Goods gave way to services

{{chart:mix}}

Outside China, goods fell from {{v:goods_excn_2008}}% to {{v:goods_excn_2024}}% of GDP and services rose from {{v:serv_excn_2008}}% to {{v:serv_excn_2024}}%: services made up about {{v:serv_offset_pct}}% of the goods lost, or {{v:exh_offset_pct}}% without the four hubs. Services rose in {{v:serv_rise_years}} of the {{v:serv_years}} years. Goods swing with prices, between {{v:goods_excn_lo}}% ({{v:goods_excn_lo_year}}) and {{v:goods_excn_hi}}% ({{v:goods_excn_hi_year}}) outside recession years.

## The argument

**What the data show.** In volume, world trade has kept pace with world output since 2008 and no more. In value, the share is where it was on average before the crash. Within that flat total, China's own trade ratio fell by a third, the rest of the world turned more of its trade towards China, and goods gave way to services.

**The rivals tested.** A *retreat* from trade, through tariffs, sanctions and caution about supply chains, predicts a falling volume share. It has not fallen: {{v:wv_2019}}% in 2019, {{v:wv_2024}}% in 2024. A *continued rise* predicts a volume share climbing as before 2008; it has not climbed. A *stall* fits: trade growing as fast as output.

**The test.** The line is {{v:wv_line}}% of world GDP in volume, below every year since 2011 except the 2020 recession (the lowest was {{v:wv_lo_11}}% in {{v:wv_lo_11_year}}). The largest one-year fall outside a recession since then was {{v:wv_worst_fall}} points ({{v:wv_worst_fall_year}}), so one bad year from {{v:wv_2024}}% should not cross it. Two years below it, 2025 and 2026, would mean the world has started trading less, and the claim fails. A world recession in either year would void the test rather than decide it. The tariff rises of 2025 make it a live test; complete WDI data for 2026 may not appear before 2028.

**Inference, a hypothesis.** China's fall reflects a very large economy making more of what it used to import and selling more of its output at home. Kee and Tang (2016) found that Chinese processing exporters replaced imported materials with domestic ones in the 2000s. Whether China's fall is volume or price cannot be settled with the WDI, which has no constant-price trade for China; trade in value added (OECD TiVA) would test it.

## Objections and replies

**‘The world volume figure includes estimates.’** It does, for China among others. The {{v:n_vpanel}} economies that publish volumes themselves (not China) went from {{v:vreal_2008}}% to {{v:vreal_2024}}% of their GDP, so if the world total is flat, the estimated part, mostly China, fell.

**‘Leaving China out is cherry-picking.’** The world figure includes China and is flat. The panel is used only to show where the changes sit.

**‘Services are measured better now than in 2008.’** Possibly. If so, the swap from goods to services is smaller than it looks. The totals for trade do not depend on that split.

## Limits

- World volumes depend on the World Bank's estimates for economies without constant-price trade, China above all.
- Trade with China is inferred from China's side of the books, not from bilateral records.
- A few national series have breaks (Sudan and Aruba, for example). Without them and Slovenia, trade outside China is {{v:excn_odd_2008}}% and {{v:excn_odd_2024}}% in 2008 and 2024.

## Sources

- World Bank, World Development Indicators, via the [World Bank API](https://data.worldbank.org/): series NE.EXP.GNFS.CD, NE.IMP.GNFS.CD, NY.GDP.MKTP.CD, NE.EXP.GNFS.KD, NE.IMP.GNFS.KD, NY.GDP.MKTP.KD, TX.VAL.MRCH.CD.WT, TM.VAL.MRCH.CD.WT, BX.GSR.NFSV.CD, BM.GSR.NFSV.CD, NE.TRD.GNFS.ZS. Read 17 December 2026.
- Richard Baldwin (2022), ‘[The peak globalisation myth](https://cepr.org/voxeu/columns/peak-globalisation-myth-part-1)’, parts 1 to 4, VoxEU, CEPR.
- Cristina Constantinescu, Aaditya Mattoo and Michele Ruta (2020), ‘[The Global Trade Slowdown: Cyclical or Structural?](https://econpapers.repec.org/RePEc:oup:wbecrv:v:34:y:2020:i:1:p:121-142.)’, *World Bank Economic Review* 34(1), 121–142.
- Hiau Looi Kee and Heiwai Tang (2016), ‘[Domestic Value Added in Exports: Theory and Firm Evidence from China](https://doi.org/10.1257/aer.20131687)’, *American Economic Review* 106(6), 1402–1436.
- Every file, with its series codes and the date it was read, is listed in [SOURCES.md](../../data/world-trade/SOURCES.md).

## Revision history

- 17 December 2026: first draft.

---
title: Is the world really trading less, or only trading fewer goods?
topic: Trade
standfirst: The world as a whole trades a smaller share of its output than in 2008, and China accounts for about nine-tenths of that fall. Outside China, trade has kept its share of output; goods have given way to services.
summary: Outside China, trade was {{v:excn_2008}}% of GDP in 2008 and {{v:excn_2024}}% in 2024; China's own trade fell from {{v:china_2008}}% to {{v:china_2024}}% of its GDP, about nine-tenths of the fall in the world share.
description: World Bank data for 112 economies show that trade outside China is the same share of output as in 2008, with services replacing most of the fall in goods; China accounts for about nine-tenths of the fall in the world share.
claim: The fall in world trade relative to output since 2008 is China's. Elsewhere trade has kept its share of output in value and gained in volume, though barely since 2018; goods gave way to services.
evidence: China accounts for **{{v:d_china}}** of the **{{v:d_total}}**-point fall in the panel's trade share (about {{v:china_share_of_fall}}%). Outside China trade was **{{v:excn_2008}}%** of GDP in 2008 and **{{v:excn_2024}}%** in 2024; goods fell {{v:goods_excn_fall}} points and services rose {{v:serv_excn_rise}}.
objection: Leaving China out is a choice, and the rest is not uniform: {{v:n_fell}} of {{v:n_excn}} economies trade a smaller share than in 2008.
reply: True, and the United States trades less too. But outside China the falls and rises offset, and the total holds under every weighting and panel tried.
disproof: Trade outside China below {{v:vreal_lo_since2017}}% of GDP at constant prices in both 2025 and 2026, or below {{v:excn_lo11}}% in current prices in either year outside a recession.
disproof_short: Trade outside China below {{v:vreal_lo_since2017}}% of GDP at constant prices in 2025 and 2026, or below {{v:excn_lo11}}% in current prices.
questions: Is the world trading less than in 2008? | How much of the fall in world trade is China?
status: draft
published: 2026-12-17
---

## The short answer

The world as a whole is trading less of its output, and that fall is almost all China's. Outside China, trade has not fallen.

In a panel of {{v:n_panel}} economies with complete data, trade (exports plus imports of goods and services) fell from {{v:world_2008_2d}}% of GDP in 2008 to {{v:world_2024_2d}}% in 2024, or {{v:d_total}} points. China's trade fell from {{v:china_2008}}% to {{v:china_2024}}% of its GDP while its economy grew from {{v:cn_share_2008}}% to {{v:cn_share_2024}}% of the panel's output. Together those changes account for {{v:d_china}} points, about {{v:china_share_of_fall}}% of the fall.

In the other {{v:n_excn}} economies, trade was {{v:excn_2008}}% of GDP in 2008 and {{v:excn_2024}}% in 2024. Goods fell by {{v:goods_excn_fall}} points of GDP and services rose by {{v:serv_excn_rise}}, so 'fewer goods' is true, and part of it is lower prices. At constant prices, trade outside China grew faster than output after 2008, but since 2018 only a little faster. That is a stall, not a retreat.

## Background

On the World Bank's headline measure, world trade rose from {{v:wdi_trd_1990}}% of world GDP in 1990 to {{v:wdi_trd_2008}}% in 2008. It has moved up and down since, to {{v:wdi_trd_2022}}% in 2022 when commodity prices spiked and {{v:wdi_trd_2024}}% in 2024. Economists call the end of the long rise the 'global trade slowdown', or more loosely 'slowbalisation'. Constantinescu, Mattoo and Ruta (2020) found that the long-run link between trade and income weakened in the 2000s, before the financial crisis, and traced it to slower growth in the splitting of production across borders.

The same headline can hide two different stories. In one, tariffs, sanctions and caution about supply chains make most countries trade less. In the other, the world's output has shifted towards economies that trade less of it, with no change in policy at all.

## Data and method

All data are annual, from the World Bank's World Development Indicators (WDI), read on 17 December 2026.

- **Trade** is exports plus imports of goods and services from the national accounts, as a share of GDP. **Goods** are merchandise trade (World Trade Organization, customs basis) and **services** are service trade (balance of payments); being from different sources, they need not add up exactly to trade.
- **The panel** is every economy with all of these series in every year from 2000 to 2024: {{v:n_panel}} economies, {{v:cov_min}}% to {{v:cov_max}}% of world GDP. Membership is fixed. Each share is a total over a total, so large economies count for more. Ireland, Belgium and the United Arab Emirates are not in it; the checks below include them.
- **Volumes** use trade and GDP at constant 2015 prices for the {{v:n_vpanel}} economies that have them in every year ({{v:vcov_2024}}% of world GDP in 2024). The WDI has no constant-price national-accounts trade for China, so it is not in this panel.

The panel's fall ({{v:d_total}} points) is larger than the headline's because the panel leaves out some economies whose trade shares rose. 2025 is left out: on 17 December 2026 the WDI had no 2025 trade figures for the United States, Japan and others, which is why its 2025 world share reads {{v:wdi_trd_2025}}% against {{v:wld_sum_2025}}% from the world totals. Sums in the text use the rounded figures shown.

## Findings

### Outside China, trade is the same share of output as in 2008

Outside China, the trade share rose {{v:excn_rise_pre}} points from 2000 to 2008 and has moved around that level since. It fell in 2009 and to {{v:excn_2020}}% in 2020, dipped in 2015 and 2016 when commodity prices collapsed, and peaked in 2022 when they spiked. The result does not depend on 2008 as the starting year:

{{v:table_bases}}

^ Trade, goods and services as % of GDP, current US dollars. 'All 112' is the whole panel; 'excl. China' is the other {{v:n_excn}}.

It also survives other ways of counting:

| Trade outside China, % of GDP | 2008 | 2024 |
|---|---:|---:|
| The panel ({{v:n_excn}} economies) | {{v:excn_2008}} | {{v:excn_2024}} |
| Same, with 2008 GDP weights | {{v:excn_2008}} | {{v:excn_fixed_2024}} |
| National accounts only ({{v:n_nap}} economies) | {{v:nap_2008}} | {{v:nap_2024}} |
| World Bank world totals, less China | {{v:wldx_2008}} | {{v:wldx_2024}} |
| Panel without four trading hubs | {{v:exh_2008}} | {{v:exh_2024}} |
| Panel without the United States | {{v:excnus_2008}} | {{v:excnus_2024}} |

^ The four hubs are the Netherlands, Singapore, Luxembourg and Hong Kong. The national-accounts panel needs only trade and GDP, so it includes Ireland, Belgium and the UAE.

The United States holds the total down. Its trade fell from {{v:usa_2008}}% to {{v:usa_2024}}% of its GDP while its weight outside China rose from {{v:us_wt_2008}}% to {{v:us_wt_2024}}%. Without it, trade outside China rose. The total also hides variety: {{v:n_fell}} of the {{v:n_excn}} economies trade a smaller share than in 2008, and the median change is {{v:median_chg}} points.

### Services replaced most of the goods

{{chart:mix}}

Outside China, goods trade fell from {{v:goods_excn_2008}}% to {{v:goods_excn_2024}}% of GDP between 2008 and 2024, and services rose from {{v:serv_excn_2008}}% to {{v:serv_excn_2024}}%: services made up about {{v:serv_offset_pct}}% of the goods lost. Without the four hubs the swap is smaller, {{v:exh_serv_rise}} points of services for {{v:exh_goods_fall}} of goods, about {{v:exh_offset_pct}}%. Services rose in {{v:serv_rise_years}} of the {{v:serv_years}} years. Goods swing with commodity prices, from {{v:goods_excn_2016}}% in 2016 to {{v:goods_excn_2022}}%, above their 2008 level, in 2022.

### In volume, trade outside China grew, then stalled

{{chart:volume}}

At constant 2015 prices, trade in the volume panel rose from {{v:vreal_2008}}% of GDP in 2008 to {{v:vreal_2024}}% in 2024. Trade volumes grew {{v:vtrade_g_post}}% a year after 2008 and GDP {{v:vgdp_g_post}}%, against {{v:vtrade_g_pre}}% and {{v:vgdp_g_pre}}% before. From 2011 to 2019 trade still grew {{v:vtrade_g_1119}}% a year against {{v:vgdp_g_1119}}%; from 2018 to 2024 it grew {{v:vtrade_g_18}}% against {{v:vgdp_g_18}}%.

The rise is in rich economies: from {{v:vhi_2008}}% to {{v:vhi_2024}}% of GDP in the {{v:n_vhi}} high-income ones, but from {{v:vlo_2008}}% to {{v:vlo_2024}}% in the other {{v:n_vlo}}, with falls in India ({{v:vreal_ind_2008}}% to {{v:vreal_ind_2024}}%), Indonesia and Türkiye. The World Bank's own world volume, which includes an estimate for China, is flat: {{v:wldv_2008}}% in 2008 and {{v:wldv_2024}}% in 2024. The gap between the chart's two lines is the price of trade relative to all output; with 2015 as 100, it was {{v:relprice_2008}} in 2008 and {{v:relprice_2024}} in 2024.

## The argument

**What the data show.** China's lower trade share, together with its larger weight, accounts for {{v:d_china}} of the panel's {{v:d_total}}-point fall. How that splits between the two depends on the order of the calculation, so no split is given. Outside China the value share falls by at most {{v:alt_maxfall}} points under any of the six countings in the table, and rises under {{v:alt_n_rise}}; the volume share is higher.

**The rivals tested.** A general retreat from trade predicts falling volumes outside China, above all after the tariff rises of 2018. Volume outside China was {{v:vreal_2018}}% of GDP in 2018 and {{v:vreal_2024}}% in 2024, so the data reject a retreat so far. A stall, in which trade stops outgrowing output, fits the years since 2018: trade grew {{v:vtrade_g_18}}% a year against {{v:vgdp_g_18}}% for GDP. The claim and the stall are compatible; the claim and a retreat are not.

**The test.** If the rest of the world begins to trade less, it will show in volumes. The line is {{v:vreal_lo_since2017}}% of GDP at constant prices, the 2017 level, against {{v:vreal_2024}}% in 2024. The largest one-year fall outside a recession since 2010 was {{v:vreal_worst_fall}} points (in {{v:vreal_worst_fall_year}}), so one bad year should not cross it; two years below it would mean the claim is wrong. In value, a share below {{v:excn_lo11}}% (its 2016 low) in a year without a recession would also break it. The tariff rises of 2025 make this a live test, though complete WDI data for 2026 may not appear before 2028.

**Inference (a hypothesis).** China's fall reflects China making more of what it used to import, and selling more of its output at home. Kee and Tang (2016) found that Chinese processing exporters replaced imported materials with domestic ones in the 2000s. China's goods trade fell from {{v:goods_china_2008}}% to {{v:goods_china_2024}}% of its GDP; on the WDI's goods-volume indices, which are rough (see Limits), from {{v:gvol_chn_2008}}% to {{v:gvol_chn_2024}}% of real GDP, so the fall is not only prices. This piece does not test the hypothesis; trade in value added would.

## Objections and replies

**'Leaving China out is cherry-picking.'** China is part of the world, so the world as a whole does trade less of its output than in 2008, and the page says so first. The point is where the fall sits: about nine-tenths of it in one economy.

**'The flat line outside China is just commodity prices.'** Values do move with oil and metal prices; the 2015 dip and the 2022 peak show it. But prices work against the claim: trade got cheaper relative to output after 2008, and volumes rose faster than output.

**'Services are measured better now than in 2008.'** Possibly. If part of the rise in services is better counting, the swap from goods to services is smaller than it looks. The volume and value totals for trade do not depend on how it splits into goods and services.

## Limits

- Volumes exclude China and cover {{v:vcov_2024}}% of world GDP in 2024. They cover goods and services together. The WDI's goods-volume indices are rough: for France they give goods volume falling from {{v:gvol_fra_2008}}% to {{v:gvol_fra_2024}}% of GDP while goods value went from {{v:gval_fra_2008}}% to {{v:gval_fra_2024}}%. They are used only as a rough check on China.
- Shares in current dollars move with commodity prices and the dollar, so single years mislead; hence the four starting years.
- The China hypothesis rests on aggregate data and the literature. Testing it needs trade in value added (OECD TiVA), not used here.

## Sources

- World Bank, World Development Indicators, via the [World Bank API](https://data.worldbank.org/): series NE.EXP.GNFS.CD, NE.IMP.GNFS.CD, NY.GDP.MKTP.CD, NE.EXP.GNFS.KD, NE.IMP.GNFS.KD, NY.GDP.MKTP.KD, TX.VAL.MRCH.CD.WT, TM.VAL.MRCH.CD.WT, BX.GSR.NFSV.CD, BM.GSR.NFSV.CD, TX.QTY.MRCH.XD.WD, TM.QTY.MRCH.XD.WD, NE.TRD.GNFS.ZS. Read 17 December 2026.
- Cristina Constantinescu, Aaditya Mattoo and Michele Ruta (2020), '[The Global Trade Slowdown: Cyclical or Structural?](https://econpapers.repec.org/RePEc:oup:wbecrv:v:34:y:2020:i:1:p:121-142.)', *World Bank Economic Review* 34(1), 121–142.
- Hiau Looi Kee and Heiwai Tang (2016), '[Domestic Value Added in Exports: Theory and Firm Evidence from China](https://doi.org/10.1257/aer.20131687)', *American Economic Review* 106(6), 1402–1436.
- Every file, with its series codes and the date it was read, is listed in [SOURCES.md](../../data/world-trade/SOURCES.md).

## Revision history

- 17 December 2026: first draft.

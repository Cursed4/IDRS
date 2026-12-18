---
title: Does a weaker lira lift Turkish exports?
topic: Currencies
standfirst: Only when it is weaker in real terms, and then modestly. A 10% real fall has been worth about 4% more of Turkey’s export markets within two years. The nominal lira, which has lost nine-tenths of its value since 2015, predicts nothing.
summary: Each 10% fall in the real lira has come with about {{v:eff_real}}% more of Turkey’s export markets within two years; since the real lira turned up in 2022, Turkey’s share has fallen {{v:share_g2225_abs}}%.
description: Thirty years of OECD and BIS data show that Turkish exports gain market share after the lira falls in real terms, by about 4% within two years for a 10% fall, and not after nominal falls that inflation cancels. Since 2022 the real lira has risen and Turkey’s share has fallen.
claim: A lira that is cheaper in real terms lifts Turkey’s exports, modestly; a nominal fall that inflation cancels does not. The real rise since 2022 is now costing Turkey market share.
evidence: Each 10% real fall has come with **{{v:eff_real}}%** more of Turkey’s export markets within two years ({{v:n_years}} years, 1998–2025); nominal falls, **{{v:eff_nom}}%**. Since 2022 the real lira is up **{{v:real_g2225}}%** and the share down **{{v:share_g2225_abs}}%**.
objection: Real falls come in crises, when slumping home sales push firms to export. That, not price, may lift the share.
reply: Holding home demand constant leaves the effect at {{v:eff_dd}}%, and home demand itself adds nothing significant.
disproof: Turkey’s share of its export markets higher in 2027 than in 2025 while the real lira stays above its 2025 average; or the next real fall of 10% failing to lift the share within two years.
disproof_short: Turkey’s export-market share higher in 2027 than in 2025 with the real lira above its 2025 average, or a 10% real fall without a share gain.
questions: Does a weaker lira help Turkish exporters? | Why has Turkey lost export market share since 2022?
status: draft
published: 2026-12-18
---

## The short answer

Yes, but only a lira that is weaker in real terms, and by less than the argument is usually made to carry. Over the 28 years from 1998 to 2025, each 10% fall in the real value of the lira, measured against the currencies and prices of Turkey’s trading partners, came with about {{v:eff_real}}% more of Turkey’s export markets within two years. The nominal lira, which lost {{v:nom_g1525_abs}}% of its value against the same partners between 2015 and 2025, predicts nothing once that is counted: Turkish inflation gave the competitive edge back.

The real lira fell {{v:real_g1522_abs}}% from 2015 to 2022 and Turkey’s share of its export markets rose {{v:share_g1522}}%. Since then the real lira has risen {{v:real_g2225}}% and the share has fallen {{v:share_g2225_abs}}%, faster than the past relationship predicts.

## Background

The lira cost {{v:usd_2015}} to the dollar on average in 2015, {{v:usd_2022}} in 2022 and {{v:usd_2025}} in 2025. A fall that large is often defended as good for exporters. The textbook answer is that it helps only if domestic prices and wages do not rise to match it. In Turkey they largely did, and from 2023 the lira fell more slowly than Turkish prices rose, so it became dearer in real terms while still losing value in money terms.

That makes Turkey a useful test. Its nominal and real exchange rates have moved far apart, often in opposite directions, so the data can say which one exporters respond to.

## Data and method

- **Export share.** The OECD’s measure of export performance: Turkey’s export volume of goods and services divided by the import volume of the countries it sells to, each weighted by its share of Turkey’s exports (*Economic Outlook* No 120, series XPERF). A rise means Turkey sold more than its customers’ demand alone would explain. Annual, 1995 to 2025; the OECD’s projections for 2026 onwards are not used.
- **Real and nominal lira.** The Bank for International Settlements’ broad effective exchange rates of the lira, real (deflated by consumer prices) and nominal, monthly, averaged by year. Higher means a dearer lira. Both are rebased to 2015 = 100.
- **The rule.** A regression of each year’s change in the export share on the change in the real lira that year and the year before, with a constant for Turkey’s underlying trend gain. The sum of the two slopes, {{v:rule_sum}} (t = {{v:rule_t}}), is the two-year effect; converted, a 10% real fall adds {{v:eff_real}}% to the share. The same regression is run on the nominal lira and with Turkey’s domestic demand (OECD series TDDV) added.
- **Checks.** Eurostat’s quarterly national accounts give a first reading for 2026; UN Comtrade gives Turkey’s exports in dollars by product and to Russia.

## Findings

### The real lira and the export share have mirrored each other since 2008

The lead chart shows the two indices. Their correlation in logs is {{v:corr_0825}} from 2008 to 2025 and {{v:corr_9508}} from 1995 to 2008. From 2008, when the real lira was at {{v:real_2008}}, it fell to {{v:real_2022}} in 2022 while the export share rose from {{v:share_2008}} to {{v:share_2022}}. Before 2008 the pattern was different: from 1995 to 2008 the real lira rose {{v:real_g9508}}% and the share still grew {{v:share_g9508}}%, as Turkish industry won markets whatever the price. That trend is why the rule carries a constant.

### Only the real lira predicts the share

{{chart:effect}}

On the nominal lira the two-year effect of a 10% fall is {{v:eff_nom}}% (t = {{v:nom_t}}). With both in the same regression, the real lira keeps an effect of {{v:eff_both_real}}% and the nominal lira has {{v:eff_both_nom}}% (t = {{v:both_nom_t}}). The real effect does not hang on one year: dropping each year in turn gives {{v:loo_lo}}% (without {{v:loo_lo_year}}) to {{v:loo_hi}}% (without {{v:loo_hi_year}}). Dropping the pandemic years 2020 and 2021 and 2012, when the share jumped {{v:share_g2012}}% while the real lira rose {{v:real_g2012}}%, gives {{v:eff_excl}}%; starting in 2003 gives {{v:eff_2003}}%. The 95% range of the main estimate is wide, {{v:eff_real_lo}}% to {{v:eff_real_hi}}%: the direction is clearer than the size.

### Every large real fall was followed by a gain

Since 1997 the real lira moved 10% or more in a year {{v:n_moves_w}} times. After each of the {{v:n_falls_w}} falls, the share was higher a year later than the year before the fall, by {{v:fall_gain_lo}}% to {{v:fall_gain_hi}}%. The {{v:n_rises_w}} rises are a weaker record: {{v:n_rises_loss_w}} were followed by a loss and {{v:n_rises_noloss_w}} ({{v:rise_miss_years}}) were not.

{{v:table_moves}}

^ Real lira: change in the yearly average of the BIS real index. Export share: change in OECD export performance, from the year before the move to the year after it (2025 is the last year). The 2010–2012 gain includes the jump of 2012 noted above.

### Since 2022 the share has fallen more than the rule predicts

{{chart:since2022}}

Fitted to the years up to 2022 only, the rule says the real lira’s rise should have cost {{v:oos_pred_lira_abs}}% of the share by 2025, and that Turkey’s old trend gain of about {{v:trend_pa}}% a year should have offset it, leaving the share almost flat ({{v:oos_pred}}%). It fell {{v:share_g2225_abs}}%. The miss is {{v:oos_gap_sd}} times the rule’s usual three-year error of about {{v:oos_sd3}}%: large, but not outside what the rule has missed by before. The first reading for 2026 points the same way: Turkey’s export volume in the first half was {{v:tr_x_h1_abs}}% lower than a year earlier while the European Union’s imports rose {{v:eu_m_h1}}% (Eurostat, constant prices).

## The argument

The evidence supports a narrow version of the exporters’ case. A cheaper lira helps when it is cheaper after inflation, and the help is real but modest: a 10% real fall buys about 4% more market share, against Turkey’s trend gain of about {{v:trend_pa}}% a year before 2022. A nominal fall that domestic prices catch up with buys nothing, which is the important point for a country whose currency lost {{v:nom_g1525_abs}}% in a decade.

The reverse also holds. Since 2022 the lira has fallen {{v:nom_g2225_abs}}% in nominal terms and still risen {{v:real_g2225}}% in real terms, and the export share has fallen. My hypothesis is that the real rise explains about {{v:oos_pred_lira_abs}} points of that fall, and that the rest is the end, for now, of the trend gain Turkey used to make whatever the lira did; the data cannot yet say why the trend stopped.

Two rivals do not fit the sizes. Exports to Russia rose to ${{v:ru_2023}}bn in 2023 and fell to ${{v:ru_2025}}bn in 2025, a drop of {{v:ru_drop_share}}% of total exports. Weak demand abroad is already removed: the share measures exports against what Turkey’s customers bought, and their imports grew {{v:xmkt_g2225}}% from 2022 to 2025 while Turkey’s export volume fell {{v:xgsv_g2225_abs}}%.

In dollars Turkey’s goods exports still rose {{v:tot_g2225}}% from 2022 to 2025, with vehicles up {{v:vehicles_g}}% and clothing down {{v:clothing_g_abs}}%. Higher dollar prices and lower volumes are what a dearer real lira should produce, though product prices are not on file here to separate the two.

## Objections and replies

**Crises cause both the fall and the gain.** The real falls of 2001 and 2018 came with falls in domestic demand ({{v:dd_g2001}}% and {{v:dd_g2018}}%), and firms that cannot sell at home sell abroad. Reply: with domestic demand growth in the regression, the two-year real effect is {{v:eff_dd}}% (t = {{v:dd_t}}) and domestic demand has a two-year slope of {{v:dd_sum}} (t = {{v:dd_sum_t}}), not significant and of the wrong sign for this objection. In 2023–25 home demand grew {{v:dd_g2023}}%, {{v:dd_g2024}}% and {{v:dd_g2025}}%, so a home boom drawing goods away from export is possible; the rule cannot rule it out for those three years.

**The consumer-price measure is the wrong one.** Exporters care about wages and producer prices, not the price of a shopping basket. Reply: this is a fair limit. The OECD’s competitiveness indices based on relative consumer prices and unit labour costs returned no values for Turkey when requested from this release. A cost-based measure would probably show a larger real rise since 2022, which would strengthen the claim rather than weaken it, but that is untested here.

**A small sample.** Twenty-eight years and a t-statistic of {{v:rule_t}}. Reply: agreed, which is why the page gives the range and the record of large moves, and why the forward test below matters.

## Limits

- The share covers goods and services together, so tourism is inside it; the pandemic years are the clearest case, and dropping them changes little.
- The rule is a correlation with a one-year lag, not a model of exporters’ decisions. It says how the share has moved after real falls, not why.
- The first half of 2026 already shows a fall in export volume, so the 2027 test below depends on whether 2027 recovers it.
- Dollar values by product mix price and volume.

## What would disprove it

With the real lira as it stood in January to November 2026 ({{v:real_g2526}}% above the 2025 average) and flat in 2027, the rule predicts a share {{v:pred_2527}}% lower in 2027 than in 2025; Turkey’s old trend alone would give {{v:trend_2527}}% higher. If the OECD’s outturn shows the share higher in 2027 than in 2025 while the real lira averages above its 2025 level in both years, the claim is wrong. So is it if the next real fall of 10% or more is not followed by a higher share within two years.

## Sources

- OECD, *Economic Outlook* No 120, via the [OECD data API](https://sdmx.oecd.org/public/rest/data/OECD.ECO.MAD,DSD_EO@DF_EO,/TUR.XPERF.A): Türkiye, XPERF, XMKT, XGSV, XGSVD, MGSV, RPXGS, EXCHEB, EXCHUD, TDDV, GDPV. Read 18 December 2026.
- Bank for International Settlements, broad effective exchange rates of the lira, real (CPI-based) and nominal, via FRED ([RBTRBIS](https://fred.stlouisfed.org/series/RBTRBIS), [NBTRBIS](https://fred.stlouisfed.org/series/NBTRBIS)), monthly to {{v:bis_last_month}}. Read 18 December 2026.
- Eurostat, [quarterly national accounts](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table) (namq_10_gdp), chain-linked volumes, seasonally and calendar adjusted: Türkiye’s exports, imports and GDP; EU imports. Read 18 December 2026.
- United Nations, [UN Comtrade](https://comtradeplus.un.org/), Türkiye’s exports by HS chapter and to Russia, 2019 and 2021 to 2025, public preview API. Read 18 December 2026.
- Every file, with its series codes and the date it was read, is listed in [SOURCES.md](../../data/lira-and-exports/SOURCES.md).

## Revision history

- Draft, 18 December 2026.

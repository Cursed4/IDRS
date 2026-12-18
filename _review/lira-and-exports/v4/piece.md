---
title: Does a weaker lira lift Turkish exports?
topic: Currencies
standfirst: Modestly, and only when the lira is weaker after inflation: a 10% real fall has come with about 4% more export share within two years. Since 2022 the central estimate gives the lira about two-fifths of the share Turkey has lost.
summary: A 10% fall in the real lira has come with about {{v:sp_main}}% more export share within two years (95% range {{v:eff_real_lo}}% to {{v:eff_real_hi}}%); since 2022 the share has fallen {{v:share_g2225_abs}}%, and on the central estimate the lira accounts for {{v:oos_pred_lira_abs}} points of it.
description: Thirty years of OECD and BIS data show Turkey’s export share rising after the lira falls in real terms, by about 4% within two years for a 10% fall, while nominal falls have mostly been offset by inflation. On the central estimate the real lira explains about two-fifths of the share lost since 2022.
claim: A lira that is cheaper after inflation has come with a modestly higher export share: about {{v:sp_main}}% within two years for a 10% real fall. On the central estimate it accounts for about two-fifths of the share lost since 2022.
evidence: A 10% real fall: **+{{v:sp_main}}%** share in two years (95% range **{{v:eff_real_lo}}% to {{v:eff_real_hi}}%**). Since 2022: share **−{{v:share_g2225_abs}}%**; the lira’s part **−{{v:oos_pred_lira_abs}}%** (95% range +{{v:lirapart_hi}}% to −{{v:lirapart_lo}}%).
objection: Global shocks cheapen the lira and shrink Turkey’s markets at the same time, so the share can rise without any help from the lira.
reply: With market growth as a separate variable, Turkey’s export volume still rises **{{v:sp_xv}}%** (t {{v:sp_xv_t}}) after a 10% real fall.
disproof: The next two real falls of 8% or more both followed by two-year share gains no larger than the trend’s {{v:trend_2y}}%; or a producer-price or labour-cost real lira that rose {{v:need_half}}% or more over 2022–25.
disproof_short: The next two real falls of 8% or more both followed by share gains no larger than the trend’s {{v:trend_2y}}% within two years.
questions: Does a weaker lira help Turkish exporters? | Why has Turkey lost export market share since 2022?
status: draft
published: 2026-12-18
---

## The short answer

From 1998 to 2025 a 10% fall in the real lira, measured against Turkey’s trading partners’ currencies and prices, came with a {{v:sp_main}}% higher share of Turkey’s export markets within two years. The 95% range is {{v:eff_real_lo}}% to {{v:eff_real_hi}}%, and part of the gain fades after the second year.

A nominal fall helps only as far as inflation leaves it standing. The nominal lira lost {{v:nom_g1525_abs}}% of its value against the same partners from 2015 to 2025, and on its own it predicts nothing.

Since 2022 the real lira has risen {{v:real_g2225}}% and the share has fallen {{v:share_g2225_abs}}%. On the central estimate the lira accounts for {{v:oos_pred_lira_abs}} points of that fall, about two-fifths. The estimate is loose: its 95% range runs from a {{v:lirapart_hi}}% gain to a {{v:lirapart_lo}}% loss, so the data cannot rule out that the lira explains most of it.

## Background

The lira cost {{v:usd_2015}} to the dollar on average in 2015, {{v:usd_2022}} in 2022 and {{v:usd_2025}} in 2025. A fall that large is often defended as good for exporters. The textbook answer is that it helps only if domestic prices and wages do not rise to match it. Turkey is a useful test because its nominal and real exchange rates have moved far apart: from 2023 the lira kept falling in money terms but more slowly than Turkish prices rose, so it became dearer in real terms.

## Data and method

- **Export share.** The OECD’s measure of export performance (*Economic Outlook* No 120, series XPERF): Turkey’s export volume of goods and services divided by the import volume of the countries it sells to, each weighted by its share of Turkey’s exports. A rise means Turkey sold more than its customers’ demand alone would explain. Yearly, 1995 to 2025; the OECD’s projections for 2026 onwards are not used.
- **Real and nominal lira.** The Bank for International Settlements’ broad effective exchange rates of the lira, real (deflated by consumer prices) and nominal, monthly, averaged by year and rebased to 2015 = 100. Higher means a dearer lira.
- **The rule.** A regression of each year’s change in the export share on the change in the real lira that year and the year before, with a constant for the share’s underlying trend: {{v:rule_const2}}% a year over 1998–2025, or {{v:trend_2y}}% over two years. The two slopes add to {{v:rule_sum}}: after a 10% real fall the share is {{v:sp_main}}% higher two years on than the trend alone would make it.

## Findings

### Since 2008 the share and the real lira have moved in opposite directions

From 2009 to 2025 the correlation of their yearly changes is {{v:corr_chg_0925}}. In levels (logs) it is {{v:corr_0825}} for 2008–2025, but much of that is shared trend: about the trend lines it is {{v:corr_detr_0825}}. Before 2008 the link was absent: from 1995 to 2008 the real lira rose from {{v:real_1995}} to {{v:real_2008}} and the share still grew, from {{v:share_1995}} to {{v:share_2008}}, as Turkish industry won markets whatever the price. That earlier trend is why the rule carries a constant.

### The effect is positive on every method; its size is uncertain

The main estimate, {{v:sp_main}}%, has a t-statistic of {{v:sp_main_t}} ({{v:sp_main_hc_t}} allowing for unequal error variances). The {{v:n_specs_w}} methods in the chart ask the same question in different ways and give {{v:spec_lo}}% to {{v:spec_hi}}%; {{v:n_specs_sig_w}} have a t-statistic of 2 or more. They share most of their data, so their agreement is not independent evidence.

{{chart:effect}}

The gain is larger since 2009 ({{v:sp_p2}}%) than in 1998–2008 ({{v:sp_p1}}%, when the trend dominated). Part of it does not last: over three years the estimate is {{v:sp_y3}}%, and in levels with a trend {{v:sp_lev}}%, so the lasting effect of a 10% fall is nearer 2%. On the OECD’s index of Turkey’s export prices relative to competitors’ the effect per 10% is {{v:sp_rpx}}% (t {{v:sp_rpx_t}}), but that index moves less: for a typical year’s move ({{v:sd_rpx}}% against {{v:sd_real}}% for the real lira) it gives {{v:persd_rpx}}% against {{v:persd_real}}%.

### Inflation has offset most nominal falls

The real change is the nominal change plus the change in Turkish prices relative to partners’. Put both parts in the rule and they carry similar two-year weights, each imprecise ({{v:dec4_nom}}, t {{v:dec4_nom_t}}, and {{v:dec4_rel}}, t {{v:dec4_rel_t}}). But the parts have moved against each other (correlation {{v:corr_nom_rel}} in yearly changes). In {{v:n_nomfall_full}} of the {{v:n_nomfall}} years in which the nominal lira fell, Turkish inflation offset the fall fully; in {{v:n_nomfall_half_w}} it offset less than half. On its own the nominal lira predicts nothing ({{v:sp_nom}}%, t {{v:sp_nom_t}}).

### Large real moves, both ways

Since 1997 the real lira has moved 8% or more in a year {{v:n_moves}} times. After {{v:n_falls_ok_w}} of the {{v:n_falls_w}} falls the share beat the trend’s {{v:trend_2y}}% over that year and the next (the exception is {{v:fall_fail_years}}); after {{v:n_rises_ok_w}} of the {{v:n_rises_w}} rises it fell short of it (not in {{v:rise_fail_years}}). The record is weaker than it looks. Two-year spans beat the trend {{v:n_2y_beat}} times in {{v:n_2y}} anyway, so luck alone would give the falls’ record {{v:p_falls_luck}}% of the time and the rises’ {{v:p_rises_luck}}%; both together, about {{v:p_both_luck}}% if they were independent. They are not quite: the falls come in about {{v:n_fall_episodes_w}} episodes ({{v:fall_episodes}}).

**Real moves of 8% or more and Turkey’s export share, 1997–2025**

{{v:table_moves}}

^ Real lira: change in the yearly average of the BIS real index. Export share: change in OECD export performance from the year before the move to the year after it (2025 is the last year). Fits the rule: after a fall, the share beat the trend’s {{v:trend_2y}}%; after a rise, it fell short of it.

### Since 2022 the share has fallen more than the central estimate explains

Fitted to 1998–2022 only, the rule says the real lira’s rise should have cut the share by {{v:oos_pred_lira_abs}}% by 2025 and the trend, {{v:trend_pa}}% a year, should have added {{v:oos_trend}}%: the two roughly cancel. The share instead fell from {{v:share_2022}} to {{v:share_2025}}, {{v:gap_liraonly}}% below even the lira-only path ({{v:liraonly_2025}}); the two falls compound rather than add ({{v:share_2022}} × {{v:f_lira}} = {{v:liraonly_2025}}, and {{v:liraonly_2025}} × {{v:f_gap}} = {{v:share_2025}}).

{{chart:since2022}}

That miss is large but within the rule’s normal error: allowing for uncertainty in the rule itself it is {{v:miss_fse}} times the forecast error, and the largest three-year miss in 1998–2022 was {{v:max_miss3}}% ({{v:max_miss3_span}}). Other methods fitted to the years before 2023 give the lira {{v:lira_part_least}} to {{v:lira_part_most}} points; with their own trends they predict {{v:paths_lo}}% to +{{v:paths_hi}}% for 2022–25, each still at least {{v:gap_min}}% above the outcome.

Adding domestic demand, which grew {{v:dd_g2225}}% over 2022–25, makes the miss larger: that rule predicts +{{v:dd_oos_pred}}%. Most of the miss came in 2023 ({{v:oos_res_2023}} log points, against {{v:oos_res_2024}} and {{v:oos_res_2025}} in the next two years). And 2022 was both the share’s peak and the real lira’s trough: from 2019 the real lira fell from {{v:real_2019}} to {{v:real_2025}} ({{v:real_g1925_abs}}% cheaper) and the share from {{v:share_2019}} to {{v:share_2025}} ({{v:share_g1925_abs}}% lower).

Dollar figures measure something else. Turkey’s goods exports rose from ${{v:tot_2022}}bn in 2022 to ${{v:tot_2025}}bn in 2025 (UN Comtrade) while the volume of goods and services exports fell {{v:xgsv_g2225_abs}}%: dollar values include price changes and leave out services.

## The argument

The data support a narrow version of the exporters’ case. A cheaper lira has come with more market share when it is cheaper after inflation, by a few per cent for a 10% real fall, and part of that fades. A nominal fall buys nothing when prices catch up with it, which in Turkey they fully did in about half the years the lira fell. The link survives the obvious confounder: it holds for export volume with market growth taken out separately.

The hypothesis here is that most of Turkey’s loss of share since 2022 is not about the lira. On the central estimate the real rise accounts for {{v:oos_pred_lira_abs}} of the {{v:share_g2225_abs}} points; the share also lost the trend gain it used to make whatever the lira did, and fell a further {{v:gap_liraonly}}% below the lira-only path. This is a hypothesis, not a finding: the lira’s part has a wide range, and the miss is within the rule’s normal error.

Three rivals were checked. A domestic boom pulling goods away from export makes the miss larger. Weak demand abroad is already removed by the measure: Turkey’s markets’ imports grew {{v:xmkt_g2225}}% from 2022 to 2025 while its export volume fell {{v:xgsv_g2225_abs}}%. Exports to Russia fell from ${{v:ru_2023}}bn in 2023 to ${{v:ru_2025}}bn in 2025, a fall equal to {{v:ru_drop_share23}}% of 2023’s total exports: too small. Not tested here: a real lira measured by costs rather than consumer prices, the 2023 earthquakes in the south-east, monetary and credit policy, minimum-wage rises, the euro–dollar rate and the mix of products.

## Objections and replies

**Global shocks move both.** A world downturn can cheapen the lira and cut Turkey’s markets’ imports at once, which raises the share even if exporters do nothing. The share is a ratio: on Turkey’s export volume alone a 10% real fall comes with {{v:vol_only}}% (t {{v:vol_only_t}}), and on its markets’ volume with {{v:mkt_only}}% (t {{v:mkt_only_t}}). Reply: with market growth as a separate variable (its own elasticity {{v:mkt_elast}}), export volume rises {{v:sp_xv}}% (t {{v:sp_xv_t}}) after a 10% real fall.

**Home crises cause both the fall and the gain.** The real falls of 2001 and 2018 came with falls in domestic demand ({{v:dd_g2001}}% and {{v:dd_g2018}}%). Reply: with domestic demand in the rule the effect rises slightly, to {{v:sp_dd}}% (t {{v:sp_dd_t}}), and demand’s own two-year slope, {{v:dd_sum}} (t {{v:dd_sum_t}}), is not significant.

**One odd year drives it.** The share jumped {{v:share_g2012}}% in 2012 while the real lira rose {{v:real_g2012}}%. Reply: without 2012, 2020 and 2021 the estimate is {{v:eff_excl}}%; dropping any single year leaves {{v:loo_lo}}% to {{v:loo_hi}}%.

## Limits

- The share covers goods and services together, so tourism is inside it.
- The rule is a correlation with a one-year lag, not a model of exporters’ decisions. Interest rates and credit rules are not in it.
- Yearly data with an error of about {{v:resid_sd}}% a year cannot pin the effect down closely; hence the wide ranges.
- The first half of 2026 points to a further fall: Turkey’s export volume was {{v:tr_x_h1_abs}}% lower than a year earlier while the European Union’s imports rose {{v:eu_m_h1}}% (Eurostat, constant prices; EU imports include trade between members and cover only part of Turkey’s markets). The real lira was on average {{v:real_g2526}}% dearer in the first {{v:n_months_2026}} months of 2026 than its 2025 average.

## What would disprove it

For the effect: the next two real falls of 8% or more both followed by a share gain over that year and the next no larger than the trend’s {{v:trend_2y}}%. The rule expects {{v:exp_fall8}}% after an 8% fall, with a two-year error of about {{v:sd2}}%, so one such miss is weak evidence: it happens {{v:pfail_claim}}% of the time if the claim is right and 50% if the lira has no effect. Two in a row happen {{v:pfail2_claim}}% and 25% of the time.

For the loss since 2022: a real lira built on producer prices or unit labour costs that rose {{v:need_half}}% or more over 2022–25, against {{v:real_g2225}}% on consumer prices. Run through the rule, that would give the lira at least half the fall. The rule was estimated on the consumer-price measure, so this is a guide, not a precise line. Turkey’s central bank publishes a producer-price real rate; its history needs a registered key, so it was not used here.

## Sources

- OECD, *Economic Outlook* No 120, via the [OECD data API](https://sdmx.oecd.org/public/rest/data/OECD.ECO.MAD,DSD_EO@DF_EO,/TUR.XPERF.A): Türkiye, XPERF, XMKT, XGSV, RPXGS, EXCHUD, TDDV and others listed in SOURCES.md. Read 18 December 2026.
- Bank for International Settlements, broad effective exchange rates of the lira, real (CPI-based) and nominal, via FRED ([RBTRBIS](https://fred.stlouisfed.org/series/RBTRBIS), [NBTRBIS](https://fred.stlouisfed.org/series/NBTRBIS)), monthly to {{v:bis_last_month}}. Read 18 December 2026.
- Eurostat, [quarterly national accounts](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table) (namq_10_gdp), chain-linked volumes, seasonally and calendar adjusted: Türkiye’s exports, imports and GDP; EU imports. Read 18 December 2026.
- United Nations, [UN Comtrade](https://comtradeplus.un.org/), Türkiye’s exports in total and to Russia, 2019 and 2021 to 2025, public preview API. Read 18 December 2026.
- Every file, with its series codes and the date it was read, is listed in [SOURCES.md](../../data/lira-and-exports/SOURCES.md).

## Revision history

- Draft, 18 December 2026.

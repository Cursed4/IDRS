---
title: Does a weaker lira lift Turkish exports?
topic: Currencies
standfirst: Yes, modestly: a 10% fall in the real lira has come with 3% to 6% more export share within two years. Since 2022 the dearer lira has hit sales against EU demand late, from 2025.
summary: A 10% fall in the real lira has come with {{v:sw_eff_lo}}% to {{v:sw_eff_hi}}% more export share within two years, whichever year the fit starts. Yearly data cannot split the share lost since 2022; quarterly data show no loss against EU demand until late 2025.
description: Thirty years of OECD and BIS data show Turkey’s export share rising after the lira falls in real terms, by 3% to 6% within two years for a 10% fall, while nominal falls are often offset by inflation. Quarterly Eurostat data show that the share lost in 2023 was lost against markets outside the EU; against EU demand Turkey’s exports held until late 2025, then fell about as far as the lira predicts.
claim: A 10% real fall in the lira lifts Turkey’s export share by 3% to 6% within two years. Since 2022 the dearer lira has cost sales against EU demand only from late 2025; the 2023 loss came in other markets.
evidence: Fits starting 1996 to 2010: **+{{v:sw_eff_lo}}% to +{{v:sw_eff_hi}}%** per 10% real fall. Exports over EU imports (2022 Q4 = 100): **{{v:q_min_2324}} to {{v:q_max_2324}}** in 2023–24, **{{v:q_2026q2}}** by mid-2026.
objection: On yearly data the lira’s part of the 2022–25 loss runs from {{v:sw_lo}}% to {{v:sw_hi}}% with the start year: it is not measured.
reply: Agreed. Quarterly data place it: against EU demand the lira-only rule predicts **−{{v:ql_g_2026q2_abs}}%** by mid-2026; the outcome was −{{v:q_g_2026q2_abs}}%, two years late.
disproof: Exports over EU imports averaging 100 or more in 2027 with the real lira no cheaper than in {{v:q_lastq}}; or export volume not beating its rule after the next two real falls of 8% or more.
disproof_short: Turkey’s exports relative to EU imports back at their 2022 level in 2027 while the real lira stays as dear as in {{v:q_lastq}}.
questions: Does a weaker lira help Turkish exporters? | Why has Turkey lost export market share since 2022?
status: draft
published: 2026-12-18
---

## The short answer

From 1998 to 2025 a 10% fall in the real lira, measured against Turkey’s trading partners’ currencies and prices, came with a {{v:sp_main}}% higher share of Turkey’s export markets within two years (95% range {{v:eff_real_lo}}% to {{v:eff_real_hi}}%). Start the fit in any year from 1996 to 2010 and the estimate stays between {{v:sw_eff_lo}}% and {{v:sw_eff_hi}}%. A nominal fall helps only as far as inflation leaves it standing.

From 2022 to 2025 the real lira rose {{v:real_g2225}}% and Turkey’s share fell {{v:share_g2225_abs}}%. Yearly data cannot say how much of that loss the lira caused: the answer runs from {{v:sw_lo}}% to {{v:sw_hi}}% depending on the first year fitted. Quarterly data are more telling. Against the EU’s imports, Turkey’s exports held steady through 2023 and 2024 and fell only from late 2025, by about what the lira predicts. The loss in 2023 came in markets outside the EU.

## Background

The lira cost {{v:usd_2015}} to the dollar on average in 2015, {{v:usd_2022}} in 2022 and {{v:usd_2025}} in 2025. Such falls help exporters only if domestic prices and wages do not catch up. Turkey is a useful test because its nominal and real rates have moved far apart: from 2023 the lira kept falling, but more slowly than Turkish prices rose.

## Data and method

- **Export share.** The OECD’s export performance (*Economic Outlook* No 120, series XPERF): Turkey’s export volume of goods and services over the import volume of its markets, each weighted by its share of Turkey’s exports. A rise means Turkey sold more than its customers’ demand alone would explain. Yearly, 1995 to 2025 (projections not used). The same measure is used for seven other exporters.
- **EU demand, quarterly.** Turkey’s export volume over the EU’s import volume (Eurostat, seasonally adjusted, to mid-2026). The EU took {{v:eu_wt_2022}}% of Turkey’s goods exports by value in 2022; EU imports include trade between members.
- **Real and nominal lira.** The Bank for International Settlements’ broad effective rates, real (deflated by consumer prices) and nominal, 2015 = 100. Higher means a dearer lira.
- **The rule.** A regression of each year’s change in the export share on the change in the real lira that year and the year before, with a constant for the share’s underlying trend ({{v:rule_const2}}% a year over 1998–2025). The quarterly version uses eight quarters of the real lira.
- **Terms.** A t-statistic is an estimate over its standard error; 2 or more is the usual bar against chance. The lira’s part of a fall is the rule’s prediction from the lira alone, constant left out, over the actual change, both as logarithms.

## Findings

### The share and the real lira have moved in opposite directions since 2009

From 2009 to 2025 the correlation of their yearly changes is {{v:corr_chg_0925}}. Before that both rose: from 1995 to 2008 the real lira went from {{v:real_1995}} to {{v:real_2008}} and the share from {{v:share_1995}} to {{v:share_2008}}, with dips in between. That catch-up is why the rule carries a constant.

### A 10% real fall: 3% to 6% more share within two years

The main estimate, {{v:sp_main}}%, has a t-statistic of {{v:sp_main_t}}. The {{v:n_specs_w}} methods in the chart give {{v:spec_lo}}% to {{v:spec_hi}}%, {{v:n_specs_sig_w}} of them with a t-statistic of 2 or more; they share most of their data. Fits starting in each year from 1996 to 2010 (all to 2025) give {{v:sw_eff_lo}}% to {{v:sw_eff_hi}}%, with t-statistics from {{v:sw_t_lo}} (from 1996) to {{v:sw_t_hi}}.

{{chart:effect}}

Home crises, which cut demand as the lira fell in 2001 and 2018, do not drive it: with domestic demand in the rule it is {{v:sp_dd}}%. Nor does the share’s denominator: on export volume, with market growth as a separate variable, it is {{v:sp_xv}}% (t {{v:sp_xv_t}}). Part of the gain fades: over three years the estimate is {{v:sp_y3}}%.

The record of large moves points the same way, weakly. The real lira fell 8% or more in a year {{v:n_falls_w}} times since 1997, in {{v:n_fall_episodes_w}} episodes; after {{v:n_falls_ok_w}} of them the share beat its trend over that year and the next (not in {{v:fall_fail_years}}). After {{v:n_rises_ok_w}} of {{v:n_rises_w}} rises it fell short. Any two-year span beats the trend often enough that luck would give the falls’ record {{v:p_falls_luck}}% of the time. Every move is in the [CSV](../../data/lira-and-exports/table_large_real_moves.csv).

### Inflation has fully offset about half of the nominal falls

The real change is the nominal change plus the change in Turkish prices relative to partners’, and the two have moved against each other (correlation of yearly changes {{v:corr_nom_rel}}, 1997–2025). In {{v:n_nomfall_full}} of the {{v:n_nomfall}} years since 1996 in which the nominal lira fell, Turkish inflation offset the fall fully. In the rule both parts carry similar two-year weights ({{v:dec4_nom}}, t {{v:dec4_nom_t}}, and {{v:dec4_rel}}, t {{v:dec4_rel_t}}); on its own the nominal lira predicts nothing ({{v:sp_nom}}%, t {{v:sp_nom_t}}).

### Yearly data cannot split the share lost since 2022

The share fell from {{v:share_2022}} in 2022 to {{v:share_2025}} in 2025, Turkey’s largest three-year fall since 1995. Fitted to 1998–2022, the rule expected almost no change, {{v:oos_pred}}%: the lira’s rise taking {{v:oos_pred_lira_abs}}% off and the trend adding about as much.

How much of the fall the lira accounts for depends on the years the rule is fitted to. Starting in 1996 it is {{v:sw_a_first}}%; starting in 2006, {{v:sw_part_2006}}%. Refitted on an approximate producer-price lira, the range is wider still, {{v:pp_part_lo}}% to {{v:pp_part_hi}}%. Yearly data do not pin the number down.

{{chart:sweep}}

### Against EU demand, nothing was lost until late 2025

{{chart:quarterly}}

Through 2023 and 2024 Turkey’s export volume relative to the EU’s import volume stayed between {{v:q_min_2324}} and {{v:q_max_2324}} (2022 Q4 = 100), although the real lira rose. It fell to {{v:q_2025q4}} in the last quarter of 2025, {{v:q_2026q1}} in the first of 2026 and {{v:q_2026q2}} in the second, by when the real lira stood {{v:qr_g_2026q2}}% above its 2022 Q4 level.

The quarterly rule, fitted to 1997–2022 and run with the lira alone, predicted {{v:ql_2024q4}} by the end of 2024 and {{v:ql_2026q2}} by mid-2026. The size matches; the timing is two years late. With the rule’s trend of {{v:qtrend_pa}}% a year added, it predicted {{v:qc_2026q2}}, so on that reading more than half the fall ({{v:qc_unexpl}}%, in log terms) is still unexplained.

The 2023 loss in the yearly measure sits outside the EU. In 2023 Turkey’s export volume fell {{v:tr_x_g2023_abs}}%, close to the EU’s imports ({{v:eu_m_g2023}}%), while the OECD puts growth in all Turkey’s markets at {{v:xmkt_g2023}}%: its other markets must have grown about {{v:nonEU_mkt_g2023}}% (if the EU’s weight in them equals its {{v:eu_wt_2022}}% share of exports). In dollars, exports to the EU rose {{v:eux_g2023}}% and those to everywhere else changed by {{v:nex_g2023}}% (UN Comtrade). The largest falls were in sales to the United States (${{v:p842_a}}bn), Israel (${{v:p376_a}}bn) and Egypt (${{v:p818_a}}bn).

### Other exporters with dearer currencies did not lose share like Turkey

{{chart:peers}}

Over 2022–25 the real exchange rates of {{v:n_peers_real_up_w}} of the seven peers rose, {{v:n_peers_real_up10_w}} of them by more than 10%. Only {{v:n_peers_fell_w}} lost share, and Turkey’s fall was {{v:peer_ratio}} times Italy’s, the largest among them. Fitted to the seven together, the rule gives {{v:pool_eff}}% more share per 10% real fall (t {{v:pool_t}}), about a third of Turkey’s estimate.

## The argument

The data support a narrow version of the exporters’ case: a lira cheaper after inflation buys a few per cent of market share within two years, part of which fades; a nominal fall buys nothing once prices catch up.

On the loss since 2022, my hypothesis is that it has two parts with different causes. The 2023 part was a failure to keep up with fast-growing markets outside the EU; the real lira, an average over all partners, rose only {{v:real_g2023}}% that year, and sales against EU demand did not fall. The later part is the lira’s: against EU demand it arrived from late 2025, about as large as the lira-only rule predicts.

The first rival is that the lira explains most of the loss, as the late-start fits allow (up to {{v:sw_hi}}%). It fails on 2023: a dearer lira should have cost sales in the EU too, where exports grew in dollars and held steady in volume. A second rival is that the 2025–26 fall has nothing to do with the lira. The quarterly record argues against it, but weakly: in the past the quarterly effect did not build after two years (over sixteen quarters it is {{v:q16_16}}%, against {{v:q16_8}}% over eight), so a two-year delay has no precedent here.

Three other candidates were checked:

- **A home boom pulling goods away from export.** Domestic demand grew {{v:dd_g2225}}% over 2022–25; with it in the rule, the 1998–2022 fit predicts +{{v:dd_oos_pred}}%.
- **Pandemic gains unwinding.** The share rose {{v:share_g2021}}% from 2019 to 2021; with last year’s change in the rule, the 1998–2022 fit still predicts {{v:dyn_pred}}% for 2022–25.
- **Russia.** Exports to Russia rose ${{v:ru_d2223}}bn in 2023 and fell from ${{v:ru_2022}}bn in 2022 to ${{v:ru_2025}}bn in 2025, {{v:ru_d2225_sh}}% of 2022’s exports. Re-routing through third countries is not measured.

## Objections and replies

**The consumer-price real rate misstates exporters’ costs.** Turkish consumer prices relative to partners’ rose threefold (×{{v:relp_x}}) from 2022 to 2025. Reply: Turkey’s producer prices rose less than its consumer prices (×{{v:trppi_x}} against ×{{v:trcpi_x}}, Eurostat). An approximate producer-price lira rose {{v:ppi_g2225}}% if partners’ prices moved like the EU’s, {{v:ppf_g2225}}% if their producer-to-consumer ratio stayed flat. Either way it rose, and the quarterly finding uses the same consumer-price measure throughout.

**One odd year drives the effect.** The share jumped {{v:share_g2012}}% in 2012 while the real lira rose {{v:real_g2012}}%. Reply: without 2012, 2020 and 2021 the estimate is {{v:eff_excl}}%; dropping any single year leaves {{v:loo_lo}}% to {{v:loo_hi}}%.

## Limits

- The share covers goods and services together, so tourism is inside it. The quarterly EU series covers Turkey’s exports to everyone, not only to the EU.
- The rule is a correlation with a one-year lag, not a model of exporters’ decisions. Interest rates and credit are not in it.
- Exports by partner are in dollars, so they mix prices and volumes.
- For 2026 the yearly rule forecasts a {{v:pred_2026}}% change in the share, with the real lira {{v:real_g2526}}% dearer in the first {{v:n_months_2026}} months than its 2025 average; the quarterly data already point to a larger fall.

## What would disprove it

For the effect: after each of the next two real falls of 8% or more, Turkey’s export volume growing no faster over that year and the next than a volume rule predicts from market and home demand alone. The rule expects {{v:w_exp8}}% more after an 8% fall, with a two-year error of about {{v:w_sd2}}%. One miss happens {{v:w_pfail}}% of the time if the claim is right and 50% if the lira has no effect; two in a row, {{v:w_pfail2}}% and 25%. It is a slow test: such falls came in {{v:n_fall_episodes_w}} episodes in about 30 years, and the past ones are in the sample.

For the lira’s part since 2022: Turkey’s export volume over EU imports averaging 100 or more in 2027 (2022 Q4 = 100), with the real lira no cheaper than in {{v:q_lastq}}. With the lira held there, the quarterly rule expects {{v:f27_l}} from the lira alone and {{v:f27_c}} with its trend. Over {{v:n_sd27}} past years such a forecast missed by about {{v:sd27}}%, so a reading of 100 or more comes {{v:p27_l}}% and {{v:p27_c}}% of the time on those two readings, and {{v:p27_rev}}% of the time if exports simply return to their 2023–24 average ({{v:avg2324}}). It weighs the evidence; it does not settle it.

## Sources

- OECD, *Economic Outlook* No 120, via the [OECD data API](https://sdmx.oecd.org/public/rest/data/OECD.ECO.MAD,DSD_EO@DF_EO,/TUR.XPERF.A): Türkiye, XPERF, XMKT, XGSV, RPXGS, EXCHUD, TDDV and others; XPERF for Poland, Czechia, Hungary, Mexico, Korea, Italy and Spain. Read 18 December 2026.
- Bank for International Settlements, broad effective exchange rates via FRED: the lira, real and nominal ([RBTRBIS](https://fred.stlouisfed.org/series/RBTRBIS), [NBTRBIS](https://fred.stlouisfed.org/series/NBTRBIS)), and the seven peers’ real rates (RBPLBIS and others), monthly to {{v:bis_last_month}}. Read 18 December 2026.
- Eurostat, [quarterly national accounts](https://ec.europa.eu/eurostat/databrowser/view/namq_10_gdp/default/table) (namq_10_gdp): Türkiye’s exports and the EU’s imports, chain-linked volumes; [producer prices in industry](https://ec.europa.eu/eurostat/databrowser/view/sts_inppd_a/default/table) (sts_inppd_a) and [harmonised consumer prices](https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_aind/default/table) (prc_hicp_aind), Türkiye and the EU. Read 18 December 2026.
- United Nations, [UN Comtrade](https://comtradeplus.un.org/), Türkiye’s exports by product, to Russia (read 18 December 2026) and to every partner, 2021 to 2025 (read 18 December 2026, run 32), public preview API.
- Every file, with its series codes and the date it was read, is listed in [SOURCES.md](../../data/lira-and-exports/SOURCES.md).

## Revision history

- Draft, 18 December 2026.

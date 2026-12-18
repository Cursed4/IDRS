---
title: Do remittances cushion a country when its currency falls?
topic: Currencies
standfirst: Households, yes; the currency, no. When a currency falls, each dollar sent home buys more, but migrants do not send more dollars in the year of the fall; if anything, fewer arrive. In the former Soviet economies, remittance dollars have moved with the rouble.
summary: In the year a currency falls, remittance dollars do not rise: across {{v:pa_c}} economies a 10% fall came with {{v:pa_now}}% that year, and in the former Soviet economies remittances fell {{v:in_med_abs}} points behind other economies’ after a sharp fall, moving with the rouble.
description: IMF data for 2006–2025 show that remittances in dollars do not rise in the year a currency falls; if anything they fall, and over two years there is no reliable net gain. In the former Soviet economies they followed the rouble. What rises is their purchasing power at home.
claim: Migrants do not send more dollars in the year their home currency falls; if anything, remittance dollars fall with it.
evidence: Panel of {{v:pa_c}} economies, 2006–25: a 10% fall came with **{{v:pa_now}}%** remittance dollars that year (s.e. {{v:pa_now_se}}; {{v:cap_now_lo}} to {{v:cap_now_hi}} as extreme years are left out or kept). After {{v:out_n}} sharp falls outside the former Soviet economies, median gap with other economies **{{v:out_med}} points** ({{v:out_ci}}); after {{v:in_n}} inside them, **{{v:in_med}}**.
objection: In a crisis money moves to informal channels the statistics miss, so migrants may send more without the figures showing it.
reply: Possible. But recorded dollars are the ones banks and the central bank can use; informal ones feed the parallel market instead.
disproof: Five or more of the first six sharp falls from 2026 outside the former Soviet economies are followed by faster remittance growth than elsewhere in the year after ({{v:fwd_even}}% likely at even odds); or, the next time the rouble’s four-quarter average dollar value is 20% below a year earlier, former Soviet remittances grow faster than other economies’.
disproof_short: Five of the next six sharp currency falls followed by faster remittance growth than elsewhere, or former Soviet remittances outgrowing others’ when the rouble next falls 20%.
questions: Do migrants send more money home when their currency falls? | Why did remittances to Central Asia fall in 2015?
status: draft
published: 2026-12-18
run: 42
---

## The short answer

For households, yes; for the currency, no. When a currency loses value, each dollar a migrant sends buys more at home: in the {{v:n_real}} cases with price data among {{v:n}} sharp falls, the purchasing power of remittances rose a median {{v:real_med}}% in the following year. But migrants do not send more dollars. In a panel of {{v:pa_c}} economies from 2006 to 2025, a 10% fall in the home currency came with {{v:pa_now}}% remittance dollars in the same year (standard error {{v:pa_now_se}}). The next year they recovered ({{v:pa_lag}}%, s.e. {{v:pa_lag_se}}), leaving no reliable net change over two years ({{v:pa_sum}}%, s.e. {{v:pa_sum_se}}).

The deepest shortfalls came in the former Soviet economies, where remittance dollars have moved with the rouble. After their {{v:in_n}} sharp falls, remittances grew a median {{v:in_med_abs}} points more slowly than other economies’ in the following year; elsewhere the median gap was {{v:out_med}}.

## Background

Remittances, the money migrants send home, are a large source of foreign currency for many economies: in the year before the falls studied here they were {{v:sh_TJK}}% of GDP in Tajikistan (2014), {{v:sh_LBN}}% in Lebanon (2022) and {{v:sh_GEO}}% in Georgia (2014), and a median {{v:sh_med}}% across the cases. They are often described as stable, or even as rising when the home economy is in trouble, because migrants send more to help or because a weak currency makes the home country cheap. If so, they would cushion a currency crisis twice: by supporting households and by supplying the dollars a falling currency lacks. This piece tests the second and measures the first.

## Data and method

- **Remittances:** personal transfers plus compensation of employees received, in US dollars, quarterly, from the IMF’s balance-of-payments statistics (data to {{v:last_quarter}} for the latest reporters). Every comparison uses four-quarter sums, so seasons cancel.
- **Exchange rates:** the IMF’s monthly average rate against the dollar, averaged over each quarter.
- **The panel:** every year from 2006 to 2025 (the four quarters to each fourth quarter) in economies where remittances were at least 2% of GDP the year before, other than the former Soviet group: the change in remittance dollars on the change in the home currency’s dollar value in the same year and the year before, both as four-quarter averages, with country and year effects; standard errors allow for correlation within each country. Years in which the currency moved by more than 39% either way are left out ({{v:pa_dropped_n}} country-years: {{v:pa_dropped}}); the table below shows other cut-offs.
- **A sharp fall:** the first quarter in which a currency is worth at least 20% fewer dollars than four quarters earlier; a second fall in the same country counts only after eight quarters without one. {{v:n}} falls from {{v:first_event}} to {{v:last_event}} in {{v:n_countries}} economies where remittances were at least 2% of GDP (IMF World Economic Outlook) in the year before. The median fall is {{v:fall_med}}%.
- **The gap:** a country’s change in remittances from the four quarters before the fall to the fall’s quarter and the three after, less the median change of every other economy over the same quarters. That takes out what all remittances share at a time, such as a world recession.
- **The former Soviet group:** Armenia, Azerbaijan, Belarus, Georgia, Kyrgyzstan, Moldova, Tajikistan, Ukraine and Uzbekistan (the Baltic states, Kazakhstan and Russia are not in it). The grouping was chosen after a first look at the falls, so the forward test below is its only out-of-sample check.

## Findings

{{chart:rouble}}

The former Soviet economies’ remittances have tracked the rouble. In a panel of the nine, a 10% fall in the rouble’s dollar value came with {{v:fsu_rub}}% fewer remittance dollars in the same year (s.e. {{v:fsu_rub_se}}), with the home currency’s own move held fixed. In {{v:rrec_neg}} of the {{v:rrec_n}} quarters in which the rouble’s four-quarter average dollar value was 15% or more below a year earlier (three episodes: 2009, 2014–16, 2023–24), their remittances grew more slowly than other economies’ (median gap {{v:rrec_med}} points); the two exceptions were in 2009 and 2016. At the first quarter of each episode in which the rouble was 20% down, the gaps were {{v:rfirst}} points.

Elsewhere, the year after a sharp fall looked much like any other. Of the {{v:out_n}} falls outside the former Soviet group, {{v:out_pos}} were followed by faster remittance growth than in other economies; the median gap was {{v:out_med}} points (95% interval {{v:out_ci}}). Over two years it was {{v:out_med2}} points with {{v:out_pos2}} faster (sign test p = {{v:out_p2}}), but those economies had also grown more slowly than others in the year before the fall (median gap {{v:out_pre}}), so part of that is a return to normal.

| Window (after the fall) | All {{v:n}} | Faster | Outside, {{v:out_n}} | Faster |
|---|---:|---:|---:|---:|
| {{v:tm1_lab}} | {{v:tm1_a}} | {{v:tm1_b}} | {{v:tm1_c}} | {{v:tm1_d}} |
| {{v:tm2_lab}} | {{v:tm2_a}} | {{v:tm2_b}} | {{v:tm2_c}} | {{v:tm2_d}} |
| {{v:tm3_lab}} | {{v:tm3_a}} | {{v:tm3_b}} | {{v:tm3_c}} | {{v:tm3_d}} |
| {{v:tm4_lab}} | {{v:tm4_a}} | {{v:tm4_b}} | {{v:tm4_c}} | {{v:tm4_d}} |
| {{v:tm5_lab}} | {{v:tm5_a}} | {{v:tm5_b}} | {{v:tm5_c}} | {{v:tm5_d}} |

^ Median gap in percentage points, and the number of falls followed by faster growth than elsewhere. Year after: the fall’s quarter and the three after, against the four quarters before the fall. Moved 1 and 2 quarters: the after-window starts one or two quarters later; the base stays the same. Next 4 quarters: the four quarters after the fall’s quarter against the four ending with it. Two years: the four quarters a year after the fall against the four before it.

The panel uses every year, not only the falls. It finds remittance dollars lower in the year of a fall under every cut-off for extreme years, and higher the next year under every one:

| Years left out if the currency moved more than | Country-years | Same year | Next year | Two years |
|---|---:|---:|---:|---:|
| {{v:cp1_cap}} | {{v:cp1_n}} | {{v:cp1_now}} ({{v:cp1_now_se}}) | {{v:cp1_lag}} ({{v:cp1_lag_se}}) | {{v:cp1_sum}} ({{v:cp1_sum_se}}) |
| {{v:cp2_cap}} | {{v:cp2_n}} | {{v:cp2_now}} ({{v:cp2_now_se}}) | {{v:cp2_lag}} ({{v:cp2_lag_se}}) | {{v:cp2_sum}} ({{v:cp2_sum_se}}) |
| {{v:cp3_cap}} | {{v:cp3_n}} | {{v:cp3_now}} ({{v:cp3_now_se}}) | {{v:cp3_lag}} ({{v:cp3_lag_se}}) | {{v:cp3_sum}} ({{v:cp3_sum_se}}) |
| {{v:cp4_cap}} | {{v:cp4_n}} | {{v:cp4_now}} ({{v:cp4_now_se}}) | {{v:cp4_lag}} ({{v:cp4_lag_se}}) | {{v:cp4_sum}} ({{v:cp4_sum_se}}) |

^ Per cent change in remittance dollars for a 10% fall in the home currency’s dollar value (standard errors in brackets), {{v:pa_c}} economies at the 39% cut-off. With every year kept, a few extreme years (Lebanon, Zimbabwe) dominate and pull the estimates towards zero.

What did rise is what the money buys. In local currency, remittances rose a median {{v:loc_med}}% in the year after a sharp fall; after local inflation, {{v:real_med}}% ({{v:real_pos}} of {{v:n_real}} cases with price data), or {{v:real40_med}}% leaving out falls over 40%, where the official rate is least likely to be the one households received.

## The argument

The question has two answers. Remittances protect the families that receive them, because the currency’s fall raises their value at home. They do not protect the currency with extra dollars when it needs them: in the year of the fall the dollar flow is flat or lower, and any recovery comes a year later.

> The hypothesis here is that remittance dollars follow the economy and currency in which migrants earn more than the one they send to. When the rouble halves, a migrant paid in roubles sends fewer dollars, whatever happens at home.

The former Soviet record fits, but it rests on three episodes, and it cannot separate the rouble’s value from Russia’s economy, because the two fell together. With nine economies the home currency’s own effect ({{v:fsu_own}}% fewer dollars per 10% fall, s.e. {{v:fsu_own_se}}) cannot be told apart from the rouble’s. The rise of 2021–23 and the fall of 2023–24 also overlap, so part of the 2024 shortfall may be a surge unwinding. The hypothesis has not been tested on any other earning currency here.

Two rival explanations remain. First, reverse causation: remittances were already weak in the year before the falls (median gap {{v:out_pre}} points outside the former Soviet group, {{v:out_pre_pos}} of {{v:out_pre_n}} faster), and weak inflows can help cause a currency crisis. The data cannot rule that out.

Second, recording: where an official rate is held below a market rate, money moves to informal dealers. Egypt’s recorded remittances fell from ${{v:egy_2022q2}}bn a quarter in 2022 Q2 to ${{v:egy_2023q1}}bn in 2023 Q1 as the pound was devalued in steps (from {{v:egy_er_2022q2}} to {{v:egy_er_2023q1}} per dollar), fell further to ${{v:egy_held_vals}}bn in the next three quarters while the rate was held at {{v:egy_er_2023q2}} (April 2023 to February 2024), and reached ${{v:egy_2026q1}}bn in 2026 Q1, {{v:egy_x4}} times the 2023 Q4 figure, after the central bank let market forces set the rate on 6 March 2024.

Nigeria, the large recipient with the biggest parallel-rate premium in the IMF’s dataset (measured from local crypto-currency prices), does not show the same. Its remittances averaged ${{v:ng_hi_avg}}bn a quarter in the {{v:ng_hi_n}} quarters from 2021 Q1 to 2023 Q4 when the premium was 30% or more (2023 Q3, at 16.5%, is left out) and ${{v:ng_lo_avg}}bn in the {{v:ng_lo_n}} quarters from {{v:ng_lo_span}} when it was under 5%: {{v:ng_diff}}% more, against {{v:ng_oth_med}}% for the median economy. Recording can move the figures a great deal in one country; it does not explain the pattern across them.

## Objections and replies

- **Informal transfers are missed.** True, and it is the strongest objection: migrants may send more than the data show. But recorded dollars are the ones the banking system and the central bank can use, so for the currency they are the right measure.
- **The comparison is with every other economy.** Restricting it to economies where remittances are at least 2% of GDP, or measuring against each country’s own normal gap, gives {{v:exd_med}} and {{v:exo_med}} points for all {{v:n}} falls, against {{v:ex1_med}}.
- **The cushion comes later.** Partly: the panel finds a recovery in the next year, and the outside falls show a positive two-year gap. But the panel’s two-year total runs from {{v:cap_sum_lo}} to {{v:cap_sum_hi}} per 10% fall across cut-offs, so there is no reliable net gain, and none arrives while the currency is falling.
- **Size.** For a balance-of-payments reader, the median first-year gap is {{v:gdp_gap_med}}% of GDP (the gap times remittances’ share of GDP); for Tajikistan in 2015 it was {{v:gdp_gap_tjk}}%.

## Limits

- {{v:n}} falls, many clustered in 2008–09 and 2014–16; the cases are not independent and nothing here is an experiment.
- Remittances are not split by sending country in these data; the former Soviet group is a geographic one whose link to the rouble is shown by the data, not by flows from Russia.
- Personal transfers are measured differently across countries, and some series break when methods change.
- Purchasing power uses the official rate; where households convert at another rate, it misstates what they received.
- Since 2022 the former Soviet economies’ remittances have risen far more than the rouble; these data cannot show why.

## Sources

- International Monetary Fund, Balance of Payments (BOP: D752 personal transfers and D1 compensation of employees, credit, US$, quarterly), Exchange Rates (ER: domestic currency per US dollar, monthly average), Consumer Price Index (CPI: all items, quarterly), World Economic Outlook (NGDPD) and the working-paper dataset of crypto-based parallel exchange rates (WPCPER), read through the IMF’s public data API, [api.imf.org](https://api.imf.org/external/sdmx/2.1/dataflow).
- Central Bank of Egypt, [special Monetary Policy Committee press release, 6 March 2024](https://en.amwalalghad.com/wp-content/uploads/2024/03/Special-MPC-Press-Release-6-March-2024.pdf) (a copy of the bank’s release hosted by a news site; the bank’s own site did not serve it to this project’s tools).
- Every data file, with its address and the date it was read, is listed in [SOURCES.md](../../data/remittances-and-currency-falls/SOURCES.md); the threshold variants are in [table_robustness.csv](../../data/remittances-and-currency-falls/table_robustness.csv) and every fall in [table_events.csv](../../data/remittances-and-currency-falls/table_events.csv).

## Revision history

- 18 December 2026: first published.

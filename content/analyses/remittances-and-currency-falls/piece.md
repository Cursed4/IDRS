---
title: Do remittances cushion a country when its currency falls?
topic: Currencies
standfirst: Not with more dollars. After 46 sharp currency falls, remittances in dollars grew no faster than elsewhere. The cushion is the exchange rate itself: each dollar sent buys more at home. The largest swings in recorded remittances track something else, which may be the gap between official and market rates.
summary: In the year after {{v:n}} currency falls of 20% or more, remittances in dollars grew faster than in other economies in only {{v:ex1_pos}} cases (median {{v:ex1_med}} points), while their purchasing power at home rose a median {{v:real_med}}%.
description: IMF balance-of-payments data for 46 sharp currency falls since 2008 show remittances in dollars do not rise faster than elsewhere in the following year; what rises is their purchasing power at home. Egypt’s recorded remittances halved while its official rate was held and recovered after it was freed.
claim: A sharp fall in a currency does not bring in more remittance dollars in the year that follows; the cushion works through what each dollar buys at home, not through migrants sending more.
evidence: After {{v:n}} falls of 20% or more in a year ({{v:first_event}} to {{v:last_event}}), remittance dollars grew faster than other economies’ in **{{v:ex1_pos}} of {{v:n}}** cases; median gap **{{v:ex1_med}} points** (95% interval {{v:ex1_ci}}). Their purchasing power at home rose a median **{{v:real_med}}%**.
objection: In a currency crisis money moves to informal channels the statistics miss. Migrants may send more without the figures showing it.
reply: Possible. But only recorded dollars reach the banks and the central bank, so for the currency the recorded figure is the one that counts.
disproof: Of the first six falls of 20% or more in a year from 2026 Q1 in economies where remittances are 2% of GDP or more, **five or more** are followed by faster remittance growth than elsewhere in the next year (IMF data). Among the past cases that would happen by chance {{v:fwd_falsefail}}% of the time.
disproof_short: Five or more of the next six sharp currency falls (from 2026) followed by faster remittance growth than in other economies.
questions: Do migrants send more money home when their currency falls? | What happened to Egypt’s remittances after 2022?
status: draft
published: 2026-12-18
run: 42
---

## The short answer

Not with more dollars. Across {{v:n}} cases since 2008 in which a currency lost 20% or more of its dollar value within a year, in economies where remittances were at least 2% of GDP, remittances received in dollars grew faster than those of other economies in the following year in only {{v:ex1_pos}} cases. The median case grew {{v:ex1_med_abs}} points slower. Over two years the median turns positive ({{v:ex2_med}} points), but the spread is wide and the interval includes zero.

The cushion is real but works another way. The same dollars convert into more local currency, and in most cases that more than kept pace with local prices: the purchasing power of remittances at home rose a median {{v:real_med}}% in the year after the fall. Households that receive remittances are protected; the country does not get extra foreign currency to defend its exchange rate.

The biggest swings in recorded remittances seem to follow something else. Egypt’s fell by nearly half while its official rate was held and a parallel market existed, and nearly tripled after the rate was freed. The hypothesis here is that recorded remittances follow the gap between official and market rates, not the fall itself. Nigeria, the one large recipient where the IMF measures that gap, does not support it.

## Background

Remittances, the money migrants send home, are a large source of foreign currency for many economies: {{v:sh_TJK}}% of GDP in Tajikistan and {{v:sh_LBN}}% in Lebanon, {{v:sh_GEO}}% in Georgia and {{v:sh_UKR}}% in Ukraine in the year before the falls studied here. They are often described as stable, and even as rising when the home economy is in trouble, because migrants send more to help their families or because a weak currency makes the home country cheap.

If that is true, remittances should cushion a currency crisis twice: by supporting households and by supplying the dollars that a falling currency lacks. This piece tests the second claim directly with quarterly balance-of-payments data, and measures the first.

## Data and method

- **Remittances:** personal transfers plus compensation of employees received, in US dollars, quarterly, from the IMF’s balance-of-payments statistics for {{v:n_countries}} economies in the sample (data to {{v:last_quarter}} for the latest reporters). Every comparison uses four-quarter sums, so seasons cancel.
- **Exchange rates:** the IMF’s monthly average rate against the dollar, averaged over each quarter.
- **A sharp fall:** the first quarter in which a currency is worth at least 20% fewer dollars than four quarters earlier. A second fall in the same country counts only after eight quarters without one. The median fall in the sample is {{v:fall_med}}%.
- **Sample:** falls from 2006 onward in economies whose remittances were at least 2% of GDP (IMF World Economic Outlook) in the year before; {{v:n}} cases remain with full data, the first in {{v:first_event}} and the last in {{v:last_event}}.
- **The test:** each country’s change in remittances from the four quarters before the fall to the fall’s quarter and the three after, less the median change of every other economy in the data over the same quarters. That removes what all remittances share at a given time, such as a world recession.
- **Purchasing power:** remittances times the exchange rate, divided by the country’s consumer price index.

## Findings

Remittance dollars did not rise faster after a fall. In the year after, the median country grew {{v:ex1_med_abs}} points slower than other economies, and only {{v:ex1_pos}} of {{v:n}} grew faster. A sign test does not reject an even split (p = {{v:ex1_p}}), so the data show no rise, not a reliable fall. In ordinary quarters for the same economies, away from any fall, the same measure has a median of {{v:plc_med}} points and is positive {{v:plc_pos_pct}}% of the time.

{{chart:medians}}

Each gap is a country’s change less the other economies’ median for its own quarters, and the figures quoted are medians of those gaps, so they need not equal the difference between the two medians in the chart.

The weakness starts before the fall: in the year before it, remittances grew a median {{v:pre_g_med}}% against {{v:pre_m_med}}% elsewhere, and faster in only {{v:pre_pos}} of {{v:n_pre}} cases. Over two years the picture is less clear: the median country grew {{v:y2_g_med}}% against {{v:y2_m_med}}% elsewhere, a gap of {{v:ex2_med}} points, with {{v:ex2_pos}} of {{v:n2}} faster and a 95% interval of {{v:ex2_ci}}.

The answer does not depend on the thresholds. Across twelve combinations of the fall (15% to 30%) and remittances’ weight in the economy (1% to 5% of GDP), the median gap in the first year runs from {{v:grid_y1_lo}} to {{v:grid_y1_hi}} points and is negative in all of them. Over two years it runs from {{v:grid_y2_lo}} to {{v:grid_y2_hi}} and is negative in {{v:grid_y2_neg}}: where remittances are 5% of GDP or more, the gap stays negative.

| Fall of at least | Remittances at least (% of GDP) | Cases | Year after: median gap (points) | Year after: grew faster | Two years: median gap |
|---|---|---:|---:|---:|---:|
| 15% | 2% | 91 | −4.1 | 30 | +1.5 |
| 20% | 1% | 57 | −3.1 | 23 | +5.0 |
| 20% | 2% | 46 | −3.0 | 18 | +6.5 |
| 20% | 5% | 24 | −5.3 | 7 | −2.5 |
| 25% | 2% | 29 | −1.5 | 13 | +4.3 |
| 30% | 2% | 18 | −4.0 | 7 | +1.9 |

^ Six of the twelve combinations; all twelve are in table_robustness.csv. Gap: the country’s change less the median of other economies over the same quarters.

Two other yardsticks give the same answer. Against only other economies where remittances are at least 2% of GDP, the median gap in the first year is {{v:exd_med}} points ({{v:exd_pos}} of {{v:n}} faster). Against each country’s own normal gap in ordinary quarters, it is {{v:exo_med}} ({{v:exo_pos}} of {{v:exo_n}} faster).

What did rise is what the money buys. In local currency and after local inflation, remittances were worth a median {{v:real_med}}% more in the year after the fall ({{v:real_pos}} of {{v:n_real}} cases with price data). That is the exchange rate doing the work: the median fall was {{v:fall_med}}%, while the dollars themselves barely changed.

{{chart:egypt}}

Egypt shows how large the swings in recorded remittances can be. It appears twice in the sample, with opposite results. In November 2016 the central bank adopted a flexible rate (IMF); the official rate went from {{v:egy_er_2016q3}} pounds per dollar in 2016 Q3 to {{v:egy_er_2017q1}} in 2017 Q1, and remittances rose {{v:egy16_rise}}% from ${{v:egy_2016q3}}bn to ${{v:egy_2017q3}}bn a quarter between 2016 Q3 and 2017 Q3. After the falls of 2022 the rate was held at {{v:egy_er_2023q2}} through the last three quarters of 2023, and remittances fell from ${{v:egy_2022q2}}bn a quarter in 2022 Q2 to ${{v:egy_2023q3}}bn in 2023 Q3. On 6 March 2024 the central bank said it would let market forces set the rate, citing a parallel market; the rate averaged {{v:egy_er_2024q2}} in 2024 Q2, and remittances reached ${{v:egy_2026q1}}bn in 2026 Q1.

## The argument

The question has two parts, and they have different answers. Remittances do protect the families that receive them, because a falling currency raises their value at home. They do not protect the currency: recorded inflows of dollars are, if anything, weaker than elsewhere in the year after a fall, and already weaker in the year before.

> The hypothesis here is that recorded remittances respond to the gap between the official and the market exchange rate, not to the fall itself. While an official rate is held below the market, a migrant who sends money through a bank gets fewer pounds than one who uses an informal dealer, so the recorded share falls; once the rate is freed, the money comes back to the banks. Egypt fits: the same country saw remittances rise after a fall that ended a gap (2016) and collapse during a fall that left one open (2022–23).

This is a hypothesis, and the one place it can be checked with a measured gap does not support it. The IMF’s working-paper dataset of parallel exchange rates, built from local crypto-currency prices, covers Nigeria. In the {{v:ng_hi_n}} quarters between {{v:ng_hi_span}} when Nigeria’s parallel premium averaged 30% or more, its recorded remittances averaged ${{v:ng_hi_avg}}bn a quarter; in the {{v:ng_lo_n}} quarters from {{v:ng_lo_span}} when it was under 5%, ${{v:ng_lo_avg}}bn, {{v:ng_diff}}% more. Over the same quarters the median economy’s remittances rose {{v:ng_oth_med}}%, so Nigeria did no better than others once the gap closed. The dataset gives no parallel rate for Egypt, Pakistan, Sri Lanka or Bangladesh, so for them the hypothesis cannot be tested this way.

The rival explanation for the weak dollars is that the falls and the remittances share a cause in the economies where migrants work, so that a world shock weakens both. Several of the worst cases fall in the same quarters of 2015: Tajikistan, Moldova and Georgia, with gaps of {{v:ru_lo}} to {{v:ru_hi}} points. If that were the whole story, falls during world shocks would show weak remittances and the others would not. They do not differ in that way: in the {{v:n_cl}} falls during 2008 Q4–2009 Q4 and 2014 Q3–2016 Q1 the median gap is {{v:cl_med}} points; in the {{v:n_nc}} others, {{v:nc_med}}.

## Objections and replies

- **Recorded remittances miss informal transfers.** True, and it is the strongest objection: in a crisis money moves to channels the statistics do not see, so migrants may be sending more than the data show. But only recorded transfers reach the banking system and the central bank, so for the question of whether remittances supply dollars to a falling currency, the recorded figure is the right one. For households, unrecorded money still cushions.
- **The comparison is with economies that had no crisis.** It is with every other economy over the same quarters; restricting it to remittance-dependent economies, or to each country’s own normal growth, changes the median gap only from {{v:ex1_med}} to between {{v:exd_med}} and {{v:exo_med}} points.
- **One year is too short.** Over two years the median turns positive, but the interval runs from {{v:ex2_ci}} points, and the most remittance-dependent economies stay negative. A cushion that may arrive in the second year, and not where remittances matter most, is a weak one.
- **The falls have different causes.** They do, and the sample mixes wars (Ukraine 2014 and 2022), commodity shocks and policy crises. That is why the result is stated as a median with its spread; the per-case table is in the downloads.

## Limits

- {{v:n}} cases, many clustered in two world shocks; the cases are not independent and nothing here is an experiment.
- Personal transfers are measured differently across countries, and some series break when methods change. Annual capital transfers between households are not included.
- Purchasing power uses the official rate. Where households convert at another rate, it misstates what they received.
- The only measured parallel premium comes from crypto-currency prices, which may not match dealers’ rates, and covers Nigeria among large recipients.

## Sources

- International Monetary Fund, Balance of Payments (BOP: D752 personal transfers and D1 compensation of employees, credit, US$, quarterly), Exchange Rates (ER: domestic currency per US dollar, monthly average), Consumer Price Index (CPI: all items, quarterly), World Economic Outlook (NGDPD) and the working-paper dataset of crypto-based parallel exchange rates (WPCPER), all read through the IMF’s public data API, [api.imf.org](https://api.imf.org/external/sdmx/2.1/dataflow).
- IMF, [Press Release No. 16/501](https://www.imf.org/en/News/Articles/2016/11/11/PR16501-Egypt-Executive-Board-Approves-12-Billion-Extended-Arrangement), 11 November 2016 (Egypt’s move to a flexible exchange rate on 3 November 2016).
- Central Bank of Egypt, [special Monetary Policy Committee press release, 6 March 2024](https://en.amwalalghad.com/wp-content/uploads/2024/03/Special-MPC-Press-Release-6-March-2024.pdf) (copy of the bank’s release; the bank’s own site did not serve it to this project’s tools).
- Every file, with its address and the date it was read, is listed in [SOURCES.md](../../data/remittances-and-currency-falls/SOURCES.md).

## Revision history

- 18 December 2026: first published.

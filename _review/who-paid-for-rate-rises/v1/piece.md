---
title: Who paid for the euro area’s rate rises: borrowers, savers or banks?
topic: Banking
standfirst: Savers everywhere got about a quarter of the ECB’s rise. Where loans float, borrowers paid at once and banks’ margin widened in 2022–24; where loans are fixed, the margin widened only once the ECB was cutting, as cheap old loans were replaced.
summary: Banks’ margin on their customer business (loan rate less deposit rate) widened {{v:hi_spread_d01_abs}} points during the ECB’s rises in six variable-rate euro countries and {{v:lo_spread_d01_abs}} in five fixed-rate ones; during the cuts it narrowed {{v:hi_spread_d12_abs}} in the first group and widened {{v:lo_spread_d12_abs}} in the second.
description: ECB interest-rate and balance-sheet data for 18 euro countries show that banks’ margin over their customers widened when loans repriced, not when the ECB moved: at once where loans are variable, and only during the 2024–25 cuts where they are fixed.
claim: Banks’ margin over their customers widens when their loans reprice, not when the ECB moves. In the fixed-rate countries it widened during the cuts, and it will keep widening into 2027 while old loans still cost less than new ones.
evidence: Loan rate less deposit rate, June 2022 to May 2024 (the rises): **{{v:hi_spread_d01}} points** in six variable-rate countries, **{{v:lo_spread_d01}}** in five fixed-rate ones. May 2024 to May 2026 (the cuts): **{{v:hi_spread_d12}}** and **{{v:lo_spread_d12}}**.
objection: This is just the end of the negative-rate squeeze: margins were bound to recover once rates rose.
reply: Then the margin would follow the ECB’s rate. At the same 2.00%, the fixed-rate group’s was {{v:lo_same_diff_abs}} points wider in 2025–26 than in January 2023; the variable-rate group’s {{v:hi_same_diff_abs}} narrower.
disproof: The fixed-rate group’s margin in October 2027 (published December 2027) is **no higher than its {{v:lo_spread_p3}}%** of October 2026. A model of the past {{v:lo_model_n}} years forecasts **{{v:lo_forecast}}**.
disproof_short: The fixed-rate countries’ margin on customer business in October 2027 no higher than its {{v:lo_spread_p3}}% of October 2026.
questions: Did banks pass the ECB’s rate rises on to savers? | Why did bank margins widen while the ECB was cutting?
status: draft
published: 2026-12-18
run: 43
---

## The short answer

Mostly borrowers, and when they paid depended on their loans. The European Central Bank raised its deposit rate from {{v:p0_dfr}}% to {{v:p1_dfr}}% in {{v:n_rises}} steps between July 2022 and September 2023, then cut it to {{v:p2_dfr}}% in {{v:n_cuts}} steps by June 2025. From June 2022 to May 2024 the average rate banks paid on households’ and firms’ deposits rose {{v:ea_dep_d01_abs}} points in the euro area, about a quarter of the ECB’s {{v:dfr_rise}} points, and the rate they charged on all outstanding loans rose {{v:ea_loan_d01_abs}}.

The split between countries is the interesting part. Where most mortgages carry variable rates, loan rates rose {{v:hi_loan_d01_abs}} points against {{v:hi_dep_d01_abs}} for deposits, and banks’ margin over their customers widened {{v:hi_spread_d01_abs}} points. Where most are fixed, loan rates rose {{v:lo_loan_d01_abs}} and deposit rates {{v:lo_dep_d01_abs}}: the margin hardly moved ({{v:lo_spread_d01}}). Then, during the cuts, it went the other way. The variable-rate group’s margin narrowed {{v:hi_spread_d12_abs}} points; the fixed-rate group’s widened {{v:lo_spread_d12_abs}}, because its loan rates did not fall at all while its deposit rates fell {{v:lo_dep_d12_abs}}.

So savers received little of the rise anywhere. Borrowers with variable loans paid at once. Borrowers with fixed loans are paying now, as loans fixed when rates were near zero are replaced at today’s rates. The reading here is that banks’ customer margin follows the repricing of their loan book, not the ECB’s rate, and that the fixed-rate countries’ margin has further to widen.

## Background

When a central bank raises its rate, interest moves between three groups: borrowers pay more, savers receive more, and banks keep the difference between what they charge and what they pay. How the extra interest is split depends on how fast each side of a bank’s balance sheet reprices. Overnight deposits can be repriced by a bank at any time but rarely are; variable-rate loans reprice within months; fixed-rate loans only when they are paid off or their fixed period ends.

The euro area makes this visible: one policy rate, very different loan books. In Finland {{v:var_FI}}% of new mortgages from 2003 to 2021 were at variable rates; in France {{v:var_FR}}%. The site’s [mortgages piece](../variable-rate-mortgages/) looked at what this did to borrowers and house prices. This piece looks at the whole of banks’ business with households and firms, deposits as well as loans, and asks who carried the cost.

## Data and method

- **Rates.** The ECB’s average interest rates on banks’ euro business with residents, monthly to {{v:last_month}}. Loans: all outstanding loans to households for house purchase, to households for consumption and other purposes, and to non-financial firms. Deposits: overnight, at notice of up to three months, and with an agreed maturity (outstanding), for households and firms.
- **Weights.** Each category is weighted by its stock that month, from the ECB’s balance-sheet statistics. Where a deposit rate is not published and the category is under 2% of deposits (notice deposits in Spain and Portugal), it is left out.
- **Margin.** The weighted loan rate less the weighted deposit rate: what banks earn on their customer business per euro, before funding from bonds, reserves at the central bank, hedging and costs.
- **Groups.** As in the mortgages piece: countries where {{v:hi_cut}}% or more of new mortgages were variable, on average from each series’ start to 2021 ({{v:hi_names}}), and those at {{v:lo_cut}}% or less ({{v:lo_names}}). Group figures are simple averages of countries; seven countries lie between. Greece is left out (no rate on outstanding mortgages since April 2021), as is Croatia (euro from 2023).
- **Phases.** The rises run from June 2022, the last month before the first rise, to May 2024, the last month before the first cut; the cuts from May 2024 to May 2026, the last month before the ECB raised again in June 2026.

Two months with a missing deposit rate (Slovakia, January 2020; Luxembourg, January 2023) are filled with the average of the months either side. Every series was downloaded on 18 December 2026; files and script are on the [data page](../../data/).

## Findings

### Savers got about a quarter of the rise everywhere

{{chart:phases}}

Deposit rates rose {{v:hi_dep_d01_abs}} points in the variable-rate group and {{v:lo_dep_d01_abs}} in the fixed-rate group during the rises, {{v:hi_dep_pt}}% and {{v:lo_dep_pt}}% of the ECB’s {{v:dfr_rise}} points. The difference between the groups is on the loan side: {{v:hi_loan_d01_abs}} points against {{v:lo_loan_d01_abs}}. Across the {{v:n_countries}} countries, the rise in deposit rates was unrelated to mortgage type (correlation {{v:corr_var_dep}}) and lower where banks had more deposits for each euro of loans ({{v:corr_dl_dep}}), which fits banks flush with deposits having less need to compete for them.

### The margin moved when loans repriced

{{chart:countries}}

All {{v:hi_n}} variable-rate countries saw their margin widen during the rises and all {{v:hi_n}} saw it narrow during the cuts. In the fixed-rate group it narrowed during the rises in the Netherlands, Germany and France, and widened during the cuts in all {{v:lo_n}}. Slovakia is the exception: its margin widened {{v:sk_d01_abs}} points during the rises, and the data used here do not show why.

Across all {{v:n_countries}} countries, the share of variable-rate mortgages is correlated {{v:corr_var_rises}} with the change in the margin during the rises and {{v:corr_var_cuts}} during the cuts. The ratio of deposits to loans, the usual measure of how little banks need to compete for funds, is correlated {{v:corr_dl_rises}} and {{v:corr_dl_cuts}}. With both in one regression for the rises, each 10 points of variable share adds {{v:ols_var_coef}} points to the widening (standard error {{v:ols_var_se}}); the deposit ratio’s coefficient is {{v:ols_dl_coef}} (standard error {{v:ols_dl_se}}).

The fixed-rate group’s margin was at its lowest, {{v:lo_spread_min}}%, in {{v:lo_spread_min_month}}, and at its highest, {{v:lo_spread_max}}%, in {{v:lo_spread_max_month}}. The variable-rate group’s peaked at {{v:hi_spread_max}}% in {{v:hi_spread_max_month}}.

### Same policy rate, different margin

The ECB’s rate averaged exactly 2.00% in {{v:same_up_month}}, on the way up, and in every month from {{v:same_dn_from}} to {{v:same_dn_to}}, on the way down.

| Margin, per cent | Jan 2023 | Jul 2025–May 2026 | Change |
|---|---:|---:|---:|
| Variable-rate countries | {{v:hi_same_up}} | {{v:hi_same_dn}} | {{v:hi_same_diff}} |
| Fixed-rate countries | {{v:lo_same_up}} | {{v:lo_same_dn}} | {{v:lo_same_diff}} |
| Euro area | {{v:ea_same_up}} | {{v:ea_same_dn}} | {{v:ea_same_diff}} |

The second column is the average of {{v:same_dn_n}} months. At the same policy rate, the fixed-rate group’s margin was wider on the way down; the variable-rate group’s narrower.

### What it came to in euros

{{chart:flows}}

For the euro area as a whole, interest charged on customer loans rose from €{{v:ea_li_p0}}bn a year in June 2022 to €{{v:ea_li_p3}}bn in {{v:last_month}}, and interest paid on customer deposits from €{{v:ea_di_p0}}bn to €{{v:ea_di_p3}}bn. The difference, banks’ net interest from customers, went from €{{v:ea_net_p0}}bn to €{{v:ea_net_p1}}bn by May 2024 and €{{v:ea_net_p2}}bn by May 2026: €{{v:ea_net_d01}}bn of the rise came during the rises and €{{v:ea_net_d12}}bn during the cuts. 

Part of the rise is growth in lending and deposits; holding the stocks at their June 2022 size, the figures are €{{v:ea_netc_p0}}bn, €{{v:ea_netc_p1}}bn and €{{v:ea_netc_p2}}bn. During the cuts, interest charged on loans fell €{{v:ea_li_d12_abs}}bn a year and interest paid on deposits €{{v:ea_di_d12_abs}}bn: savers’ income fell while borrowers’ payments hardly did.

## The argument

The data show three things: deposit rates rose by about a quarter of the ECB’s rise in both groups; the margin widened where loan rates rose fast; and in the fixed-rate countries it widened during the cuts, when loan rates held and deposit rates fell.

> Hypothesis: banks’ margin over their customers follows the gap between the rate on new loans and the rate on the loans they hold. Where that gap is positive, old loans are replaced at higher rates and the margin widens, whatever the ECB is doing.

In the fixed-rate group the gap was {{v:lo_gap_p1}} points in May 2024 and is {{v:lo_gap_now}} in {{v:last_month}}; in the variable-rate group {{v:hi_gap_p1}} and {{v:hi_gap_now}}. For the fixed-rate group, a regression of the margin’s change over each year to October on the gap at the start of the year and the change in the ECB’s rate ({{v:lo_model_n}} years, {{v:lo_model_first}} to 2026) gives {{v:lo_m_c}} + {{v:lo_m_g}} × gap − {{v:lo_m_d}} × change in the ECB rate (gap’s standard error {{v:lo_model_gap_se}}; R² {{v:lo_model_r2}}). With the gap at {{v:lo_gap_now}} and the ECB on hold, that is {{v:lo_forecast}} points by October 2027.

The record is thin: in the {{v:lo_big_n}} years that began with a gap of 0.5 points or more, the margin widened in {{v:lo_big_up_n}} (the years to October {{v:lo_big_up_years}}) and narrowed in the year to October {{v:lo_big_down_years}}, when the ECB’s rate rose {{v:lo_big_down_dfr}} points.

**Rival 1: the end of the negative-rate squeeze.** From 2014 to 2021 deposit rates could not fall much below zero while loan rates kept falling, so margins shrank: the euro area’s averaged {{v:ea_lvl_1013}}% in 2010–13 and {{v:ea_lvl_1921}}% in 2019–21. On this reading the margin depends on the level of the ECB’s rate. That fits the variable-rate group but not the fixed-rate one: its margin widened as the rate was cut, and at the same 2.00% it was {{v:lo_same_diff}} points wider in 2025–26 than in January 2023. Both can be true at once; the timing says repricing.

**Rival 2: banks with deposits to spare.** Banks with more deposits than loans raised deposit rates less, as above. But in the regression the deposit ratio adds nothing to the margin’s change once mortgage type is included.

**Rival 3: mix.** When rates rose, savers moved money from overnight accounts into fixed-term deposits, which raised banks’ average deposit rate without any account’s rate changing. Holding each country’s mix at June 2022, the fixed-rate group’s margin widens {{v:lo_cw_d01_abs}} points in the rises and {{v:lo_cw_d12_abs}} in the cuts; the variable-rate group’s widens {{v:hi_cw_d01_abs}} and then narrows {{v:hi_cw_d12_abs}}. Mix hid part of the fixed-rate group’s widening during the rises, but half of it still came during the cuts, and the contrast between the groups stands.

## Objections and replies

**The margin is not banks’ profit.** True. Banks also earn the ECB’s rate on reserves (the Eurosystem’s deposit facility held €{{v:df_hold_p1}} trillion in May 2024, which at {{v:p1_dfr}}% is about €{{v:df_int_p1}}bn a year), fund themselves with bonds, and hedge fixed-rate loans with swaps. Those move the gain between banks, markets and the central bank; they do not change what customers paid and received, which is the question here.

**Simple averages give Latvia the weight of Germany.** They do, on purpose, because the test is about mortgage type, not size. The euro-area line in the lead chart is the ECB’s own weighted aggregate: its margin widened {{v:ea_spread_d01_abs}} points in the rises and {{v:ea_spread_d12_abs}} in the cuts.

**The forecast is small against its error.** It is: {{v:lo_forecast}} points against a typical miss of {{v:lo_model_sd}}. A margin that stops widening in 2027 would not prove the mechanism wrong on its own, but it would be the result the hypothesis least expects, and an October 2027 margin below {{v:lo_spread_p3}}% while the gap stays above half a point would count against it.

## Limits

- The margin uses average rates on stocks and leaves out fees, bonds, reserves and hedging; it is a measure of customer business, not of bank profit.
- Groups are small (six and five countries) and the cross-country regression has {{v:n_countries}} observations.
- The model of the fixed-rate group rests on {{v:lo_model_n}} yearly changes, most of them at low and falling rates.
- The data do not separate households from firms in the headline margin; both are included.
- Whether the ECB’s June and September 2026 rises reach deposits faster than in 2022 is not yet clear from five months of data.

## Sources

- European Central Bank, MFI interest rate statistics (MIR): A22, A25, A20 (outstanding loans); L21, L23, L22 (deposits); A2C, A2N, A2I (cost of borrowing on new loans). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/)
- European Central Bank, balance sheet items (BSI): stocks of loans and deposits by sector and instrument.
- European Central Bank, risk assessment indicators (RAI: SVLHPHH): variable-rate share of new mortgages.
- European Central Bank, key interest rates (FM: deposit facility rate) and the Eurosystem’s weekly financial statement (ILM: deposit facility).
- File list, series codes and fetch dates: [SOURCES.md](../../data/who-paid-for-rate-rises/SOURCES.md).

## Revision history

- 18 December 2026: first published.

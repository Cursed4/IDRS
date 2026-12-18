---
title: Who paid for the euro area’s rate rises: borrowers, savers or banks?
topic: Banking
standfirst: Borrowers paid €{{v:acct_li_01_abs}}bn a year more by 2024 and savers received €{{v:acct_di_01_abs}}bn of it; banks kept the rest, and the ECB paid them more again on their reserves. Banks’ margin moved when each loan book repriced, and on fixed-rate mortgages that is still happening.
summary: Banks’ margin on household business in the five fixed-rate euro countries narrowed {{v:rob_hh_lo01_abs}} points during the ECB’s rises and widened {{v:rob_hh_lo12_abs}} during the cuts, while their margin on firms, whose loans mostly float, widened {{v:rob_nfc_lo01_abs}} during the rises.
description: ECB data for 18 euro countries: of the extra interest borrowers paid after the 2022–23 rises, savers received about three-quarters and banks kept the rest; banks’ margin over customers moved when each loan book repriced, and on fixed-rate mortgages it is still widening.
claim: Banks’ margin over customers follows the repricing of each loan book. In the fixed-rate countries, mortgages fixed at low rates are still being replaced while deposit rates track the ECB, so the margin on household business will keep widening into 2027.
evidence: Fixed-rate countries, households: **{{v:rob_hh_lo01}} points** in the rises, **{{v:rob_hh_lo12}}** in the cuts. Firms (loans mostly floating): **{{v:rob_nfc_lo01}}** and **{{v:rob_nfc_lo12}}**. Variable-rate countries, all customers: **{{v:hi_spread_d01}}** and **{{v:hi_spread_d12}}**.
objection: In the cuts the fixed-rate group’s loan rate did not move; deposit rates fell. Savers paid, not borrowers.
reply: Its loan rate held only because mortgage rates kept rising ({{v:lo_house_rate_d12}}) while firms’ floating rates fell ({{v:lo_nfc_rate_d12}}). Without that repricing, borrowers would have paid less.
disproof: The fixed-rate group’s household margin in October 2027 (published December 2027) is **no higher than its {{v:lo_hh_p3}}%** of October 2026, with the ECB’s rate within half a point of 2.50%. Forecast: **{{v:hhm_fc}}**.
disproof_short: The fixed-rate countries’ margin on household business in October 2027 no higher than its {{v:lo_hh_p3}}% of October 2026, with the ECB’s rate within half a point of 2.50%.
questions: Did banks pass the ECB’s rate rises on to savers? | Why did bank margins widen while the ECB was cutting?
status: draft
published: 2026-12-18
run: 43
---

## The short answer

All four parties paid or gained, in that order of size: borrowers, savers, the central bank, banks. The European Central Bank raised its deposit rate from {{v:p0_dfr}}% to {{v:p1_dfr}}% in {{v:n_rises}} steps between July 2022 and September 2023, then cut it to {{v:p2_dfr}}% in {{v:n_cuts}} steps by June 2025. Between June 2022 and May 2024, interest charged on euro-area customer loans rose €{{v:acct_li_01_abs}}bn a year and interest paid on customer deposits €{{v:acct_di_01_abs}}bn ({{v:acct_save_share01}}% as much). Banks kept €{{v:acct_net_01_abs}}bn more a year from customers, and received €{{v:acct_dfi_01_abs}}bn a year more from the Eurosystem on reserves.

What banks kept depended on how fast their loans repriced. Where mortgages float, the margin over customers (loan rate less deposit rate) widened {{v:hi_spread_d01_abs}} points during the rises and narrowed {{v:hi_spread_d12_abs}} during the cuts. Where mortgages are fixed, banks’ margin on firms, whose loans mostly float, widened {{v:rob_nfc_lo01_abs}} during the rises; their margin on households narrowed {{v:rob_hh_lo01_abs}}, then widened {{v:rob_hh_lo12_abs}} during the cuts as cheap fixed mortgages were replaced and deposit rates fell. The {{v:hhm_gap}}-point gap between new and existing mortgage rates in those countries suggests that has further to run.

## Background

When a central bank raises its rate, interest moves between borrowers, savers and banks, and, through the interest it pays banks on their reserves, the central bank itself. How the extra interest is split depends on how fast each side of a bank’s balance sheet reprices. Banks can change the rate on overnight deposits at any time but seldom do; variable-rate loans reprice within months; fixed-rate loans only when they are repaid or their fixed period ends.

The euro area makes this visible: one policy rate, very different loan books. In Finland {{v:var_FI}}% of new mortgages from 2003 to 2021 were at variable rates; in France {{v:var_FR}}%. Loans to firms are different: across the euro area {{v:ea_float_nfc}}% of new loans to firms (other than overdrafts) were at floating rates or fixed for up to a year, against {{v:ea_float_house}}% of new mortgages. The site’s [mortgages piece](../variable-rate-mortgages/) looked at borrowers and house prices; this one looks at banks’ whole business with households and firms.

## Data and method

- **Rates and stocks.** The ECB’s average rates on banks’ euro business with residents, monthly to {{v:last_month}}: outstanding loans for house purchase, for consumption and other purposes, and to firms; overnight, notice and fixed-term deposits of households and firms. Each is weighted by its stock that month from the ECB’s balance-sheet statistics. A deposit category with no published rate is left out if it is under 2% of deposits (notice deposits in Spain and Portugal, and in Malta from August 2024).
- **Margin.** Weighted loan rate less weighted deposit rate, each rounded to two decimals, so changes add up from the figures shown. It measures customer business, before bonds, reserves, hedging and costs. Household and firm margins use each sector’s own loans and deposits.
- **Groups.** As in the mortgages piece: {{v:hi_cut}}% or more of new mortgages variable from each series’ start to 2021 ({{v:hi_names}}) and {{v:lo_cut}}% or less ({{v:lo_names}}); simple averages of countries. Greece (no rate on existing mortgages since April 2021) and Croatia (euro from 2023) are left out.
- **Phases.** Rises: June 2022, the month before the first rise, to May 2024, the month before the first cut. Cuts: May 2024 to May 2026, the month before the ECB raised again.
- **Euros.** Euro-area stocks times rates, € billion a year. The Eurosystem’s payment is its deposit facility holdings times the ECB’s rate.

Two single months with a missing deposit rate (Slovakia, January 2020; Luxembourg, January 2023) are filled with the average of the months either side. Every series was downloaded on 18 December 2026; files and script are on the [data page](../../data/).

## Findings

### The euro account

| € billion a year, euro area | Rises (Jun 2022–May 2024) | Cuts (May 2024–May 2026) |
|---|---:|---:|
| Charged to borrowers | {{v:acct_li_01}} | {{v:acct_li_12}} |
| Paid to savers | {{v:acct_di_01}} | {{v:acct_di_12}} |
| Kept by banks from customers | {{v:acct_net_01}} | {{v:acct_net_12}} |
| Paid to banks by the Eurosystem | {{v:acct_dfi_01}} | {{v:acct_dfi_12}} |

During the rises savers received {{v:acct_save_share01}}% of the extra interest borrowers paid; during the cuts their income fell €{{v:acct_di_12_abs}}bn while borrowers’ payments fell €{{v:acct_li_12_abs}}bn. Measured as rates, deposits rose {{v:ea_dep_d01_abs}} points for the ECB’s {{v:dfr_rise}} ({{v:ea_dep_pt}}%; {{v:ea_dep_pt0}}% of the rise from zero, since deposit rates never went below it), with a range by country from {{v:dpt_min}}% in {{v:dpt_min_c}} to {{v:dpt_max}}% in {{v:dpt_max_c}}. The two measures differ because banks hold more deposits than loans, and the extra funds reserves on which the ECB pays its own rate: the Eurosystem paid banks €{{v:acct_dfi_p1}}bn a year in May 2024, against €{{v:acct_dfi_p0}}bn in June 2022.

{{chart:flows}}

### The margin moved when each loan book repriced

{{chart:groups}}

In all {{v:hi_n}} variable-rate countries the margin widened during the rises and narrowed during the cuts. The fixed-rate group’s overall margin barely moved in the rises ({{v:lo_spread_d01}}) and widened {{v:lo_spread_d12_abs}} in the cuts, but that hides two opposite movements, shown in the lead chart. Its firm loans repriced like variable ones: their rate rose {{v:lo_nfc_rate_d01_abs}} points in the rises and fell {{v:lo_nfc_rate_d12_abs}} in the cuts. Its mortgages repriced slowly: {{v:lo_house_rate_d01}} and {{v:lo_house_rate_d12}}. So in the cuts the group’s loan rate held while deposit rates fell {{v:lo_dep_d12_abs}}.

{{chart:countries}}

Across all {{v:n_countries}} countries, the variable share is correlated {{v:corr_var_rises}} with the change in the margin during the rises and {{v:corr_var_cuts}} during the cuts. Belgium’s margin widened slightly in the rises and Slovakia’s by {{v:sk_d01_abs}}: Slovakia’s existing-mortgage rate rose {{v:mrt01_SK}} points, against {{v:mrt01_oth_min}} to {{v:mrt01_oth_max}} in the other four, which fits mortgages fixed for a few years rather than a decade. The ECB does not publish country volumes by fixation period to check this. Two countries between the groups do not fit a simple reading by mortgage type: Malta’s margin hardly moved in either phase, and Luxembourg’s widened {{v:lu_d12_abs}} in the cuts.

The result survives other choices (all in `table_robustness.csv`): weighting countries by their loans (fixed-rate group {{v:rob_w_lo01}} and {{v:rob_w_lo12}}), leaving out any one country (cuts {{v:rob_out_lo12_min}} to {{v:rob_out_lo12_max}}; France, with its regulated savings rates, is the largest), and ending the phases in December 2023 and June 2025.

## The argument

> Hypothesis: banks’ margin over customers follows the gap between the rate on new loans and the rate on the loans they hold. Where that gap is positive, old loans are replaced at higher rates while deposit rates follow the ECB, and the margin widens.

In the fixed-rate group the gap on mortgages is {{v:hhm_gap}} points in {{v:last_month}}; on firm loans {{v:lo_nfc_gap}}. A regression of the yearly change in the group’s household margin (years to October, {{v:hhm_n}} of them from 2009) on the gap at the start of the year and the change in the ECB’s rate gives {{v:hhm_c}} + {{v:hhm_g}} × gap − {{v:hhm_d}} × change in ECB rate (standard errors {{v:hhm_g_se}} and {{v:hhm_d_se}}; R² {{v:hhm_r2}}; typical miss {{v:hhm_sd}}).

With the ECB on hold that forecasts {{v:hhm_fc}} points by October 2027; with a half-point rise, {{v:hhm_fc_hike}}. The record is short: in the {{v:hhm_big_n}} years that began with a gap of 0.5 or more, the changes were {{v:hhm_big_list}} (years to October); the fall came while the ECB was raising fastest. If the model is right, the margin still has about a one-in-seven chance of not widening.

**Rival 1: the end of the negative-rate squeeze.** From 2014 to 2021 deposit rates could not fall much below zero while loan rates kept falling: the euro-area margin averaged {{v:ea_lvl_1013}}% in 2010–13 and {{v:ea_lvl_1921}}% in 2019–21. For fixed-rate books a recovery from the squeeze and slow repricing are largely the same process, and these data cannot separate them. What the squeeze alone does not explain is the split inside the fixed-rate countries: firms’ margin recovered in the rises, households’ only in the cuts. At the same 2.00% ECB rate, the fixed-rate group’s overall margin was {{v:lo_same_up}}% in {{v:same_up_month}} and {{v:lo_same_dn}}% on average from {{v:same_dn_from}} to {{v:same_dn_to}}; the variable-rate group’s {{v:hi_same_up}}% and {{v:hi_same_dn}}%.

**Rival 2: banks with deposits to spare.** Deposit rates rose less where banks had more deposits per euro of loans (correlation {{v:corr_dl_dep}}), but the ratio is a weak proxy for competition; with the variable share in the same regression its coefficient on the margin’s widening is {{v:ols_dl_coef}} (standard error {{v:ols_dl_se}}). The test cannot tell.

**Rival 3: deposit mix.** Savers moved money into fixed-term deposits as rates rose. With each country’s loan and deposit mix held at June 2022, the fixed-rate group’s margin widens {{v:lo_cw_d01_abs}} in the rises and {{v:lo_cw_d12_abs}} in the cuts, so mix hid part of its widening in the rises. The contrast with the variable-rate group ({{v:hi_cw_d01}} and {{v:hi_cw_d12}}) stands.

## Objections and replies

**The margin is not bank profit.** Banks hedge fixed-rate loans with swaps and model deposits as long-dated funding, which spreads gains and losses over years; reported net interest income therefore lags the customer margin. That moves money between banks and markets. It does not change what customers paid and received.

**The forecast may fail for the wrong reason.** If deposit rates catch up with the ECB’s 2026 rises faster than the model allows, the household margin could stall even while mortgages reprice. The firm margin, whose gap is only {{v:lo_nfc_gap}}, is the control: a household margin that stalls while the firm margin narrows by as much would point to deposits, not loans.

## Limits

- The margin uses average rates on stocks and leaves out fees, bonds, hedging and costs.
- Groups are small (six and five countries) and the cross-country correlation has {{v:n_countries}} observations.
- The model rests on {{v:hhm_n}} yearly changes, most at low and falling rates.
- The Eurosystem line is holdings times the rate; it ignores the Eurosystem’s own income and the minimum reserves it pays nothing on since September 2023.

## Sources

- European Central Bank, MFI interest rate statistics (MIR): A22, A25, A20 (outstanding loans); L21, L23, L22 (deposits); A2C, A2N, A2I (cost of borrowing on new loans); A2A and A2C volumes by fixation (euro area). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/)
- European Central Bank, balance sheet items (BSI): stocks of loans and deposits by sector and instrument.
- European Central Bank, risk assessment indicators (RAI: SVLHPHH): variable-rate share of new mortgages.
- European Central Bank, key interest rates (FM: deposit facility rate) and the Eurosystem’s weekly financial statement (ILM: deposit facility).
- File list, series codes and fetch dates: [SOURCES.md](../../data/who-paid-for-rate-rises/SOURCES.md).

## Revision history

- 18 December 2026: first published.

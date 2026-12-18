---
title: Who paid for the euro area’s rate rises: borrowers, savers or banks?
topic: Banking
standfirst: Borrowers’ interest bill rose €{{v:acct_li_01_abs}}bn a year by 2024, savers’ interest income €{{v:acct_di_01_abs}}bn, and banks kept €{{v:acct_net_01_abs}}bn more from customers, besides what they earned on reserves. Their margin on households moved when mortgages repriced, and where mortgages are fixed that is still going on.
summary: Banks’ margin on household business in five fixed-rate euro countries narrowed {{v:rob_hh_lo01_abs}} points during the ECB’s rises and widened {{v:rob_hh_lo12_abs}} during the cuts; in six variable-rate countries it widened {{v:rob_hh_hi01_abs}} and then narrowed {{v:rob_hh_hi12_abs}}.
description: ECB data for 18 euro countries: after the 2022–23 rate rises borrowers paid €191bn a year more, savers received €140bn more and banks kept €51bn more from customers; banks’ margin on households moved when mortgages repriced, and in fixed-rate countries it is still widening.
claim: Banks’ margin on household business follows mortgage repricing. Where mortgages are fixed, old loans are still being replaced at higher rates while deposit rates follow the ECB, so that margin will be wider in October 2027 than in October 2026.
evidence: Margin on households, rises then cuts: **{{v:rob_hh_lo01}}** and **{{v:rob_hh_lo12}} points** in five fixed-rate countries; **{{v:rob_hh_hi01}}** and **{{v:rob_hh_hi12}}** in six variable-rate ones. Fixed-rate cuts: loans {{v:lo_hh_loan_d12}}, deposits {{v:lo_hh_dep_d12}}.
objection: This is just the negative-rate squeeze unwinding with a lag.
reply: For fixed books the two overlap. But a squeeze ending would lift both groups at once; the variable-rate margin recovered in 2022–23, the fixed-rate one only after 2024.
disproof: October 2027 (published December 2027), ECB rate within half a point of 2.50%: the fixed-rate group’s household margin **no higher than {{v:lo_hh_p3}}**, or its household loan rate **below {{v:lo_hh_loan_p3_plus}}%** (now {{v:lo_hh_loan_p3}}%).
disproof_short: In October 2027, with the ECB within half a point of 2.50%, the fixed-rate countries’ household margin no higher than {{v:lo_hh_p3}} points, or their household loan rate below {{v:lo_hh_loan_p3_plus}}%.
questions: Did banks pass the ECB’s rate rises on to savers? | Why did bank margins widen while the ECB was cutting?
status: draft
published: 2026-12-18
run: 43
---

## The short answer

Borrowers paid most, savers got most of it back, and banks kept the rest. The European Central Bank raised its deposit rate from {{v:p0_dfr}}% to {{v:p1_dfr}}% in {{v:n_rises}} steps between July 2022 and September 2023, then cut it to {{v:p2_dfr}}% in {{v:n_cuts}} steps by June 2025. Between June 2022 and May 2024, interest charged on euro-area customer loans rose €{{v:acct_li_01_abs}}bn a year and interest paid on customer deposits €{{v:acct_di_01_abs}}bn ({{v:acct_save_share01}}% as much); banks kept €{{v:acct_net_01_abs}}bn a year more from customers. They also earned the ECB’s rate on their reserves, a large sum this page measures only in part.

When banks kept it depended on their mortgages. Where mortgages float, the margin on household business (household loan rate less household deposit rate) widened {{v:rob_hh_hi01_abs}} points during the rises and narrowed {{v:rob_hh_hi12_abs}} during the cuts. Where they are fixed, it narrowed {{v:rob_hh_lo01_abs}} during the rises and widened {{v:rob_hh_lo12_abs}} during the cuts: about half because mortgages fixed years ago were replaced at higher rates, half because deposit rates fell. So in the cuts savers in those countries paid as much as borrowers did. With new mortgages still {{v:hhm_gap}} points dearer than existing ones, the mortgage half has further to run.

## Background

When a central bank raises its rate, interest moves between borrowers, savers and banks, and the central bank pays banks on their reserves. How the extra interest is split depends on how fast each side of a bank’s balance sheet reprices. Banks can change the rate on overnight deposits at any time but seldom do; variable-rate loans reprice within months; fixed-rate loans only when they are repaid or their fixed period ends.

The euro area shows this clearly: one policy rate, very different mortgage books. In Finland {{v:var_FI}}% of new mortgages from 2003 to 2021 were at variable rates; in France {{v:var_FR}}%. The site’s [mortgages piece](../variable-rate-mortgages/) looked at borrowers and house prices; this one looks at what banks charged and paid on both sides.

## Data and method

- **Rates and stocks.** The ECB’s average rates on banks’ euro business with residents, monthly to {{v:last_month}}: outstanding loans for house purchase, for consumption and other purposes, and to firms; overnight, notice and fixed-term deposits of households and firms. Each rate is weighted by its stock that month from the ECB’s balance-sheet statistics (stocks in all currencies; euro business is nearly all of it). A deposit category with no published rate is left out if it is under 2% of deposits (notice deposits in Spain and Portugal, and in Malta from August 2024 to December 2025).
- **Margins.** A group’s margin is its average loan rate less its average deposit rate, each rounded to two decimals, so every change on the page adds up from the figures shown. Household margins use household loans and deposits only; the overall margin adds firms. Margins are in percentage points, before bonds, reserves, hedging and costs.
- **Groups.** As in the mortgages piece: {{v:hi_cut}}% or more of new mortgages variable from each series’ start to 2021 ({{v:hi_names}}) and {{v:lo_cut}}% or less ({{v:lo_names}}); simple averages of countries. Greece (no rate on existing mortgages since April 2021) and Croatia (euro from 2023) are left out.
- **Phases.** Rises: June 2022, the month before the first rise, to May 2024, the month before the first cut. Cuts: May 2024 to May 2026, the month before the ECB raised again.
- **Euros.** Euro-area stocks times rates, € billion a year (the ECB’s euro-area aggregate, which includes Croatia from 2023).

Single months with a missing rate are filled with the average of the months either side (Slovakia, January 2020; Luxembourg, January 2023; the full list is in the sources file). Every series was downloaded on 18 December 2026; files and script are on the [data page](../../data/).

## Findings

### The euro account

| € billion a year, euro area | Rises (Jun 2022–May 2024) | Cuts (May 2024–May 2026) |
|---|---:|---:|
| Interest charged to borrowers | {{v:acct_li_01}} | {{v:acct_li_12}} |
| Interest paid to savers | {{v:acct_di_01}} | {{v:acct_di_12}} |
| Kept by banks from customers | {{v:acct_net_01}} | {{v:acct_net_12}} |

During the rises savers received {{v:acct_save_share01}}% as much extra as borrowers paid. Measured as rates, deposit rates rose only {{v:ea_dep_d01_abs}} points, {{v:ea_dep_pt}}% of the ECB’s {{v:dfr_rise}} ({{v:ea_dep_pt0}}% of its rise from zero, since retail deposit rates never went below it), ranging by country from {{v:dpt_min}}% in {{v:dpt_min_c}} to {{v:dpt_max}}% in {{v:dpt_max_c}}. The two shares differ because loan rates also rose much less than the ECB’s, {{v:ea_loan_d01_abs}} points: most loans on banks’ books are fixed for a while. During the cuts savers’ income fell €{{v:acct_di_12_abs}}bn a year while borrowers’ payments fell €{{v:acct_li_12_abs}}bn. Part of banks’ gain is growth in lending and deposits: at June 2022 stocks, what banks kept from customers rose €{{v:acct_netc_01}}bn in the rises and €{{v:acct_netc_12}}bn in the cuts.

Banks also earned interest on reserves. The Eurosystem’s deposit facility alone paid them about €{{v:acct_dfi_p1}}bn a year in May 2024, against a charge of about €{{v:acct_dfi_p0_abs}}bn in June 2022. That is not a full account: it leaves out reserves held in current accounts, which were charged below an exempt tier before July 2022, and the Eurosystem’s long-term loans to banks. On deposit-facility interest alone, banks gained more in the rises than savers did.

{{chart:flows}}

### The margin on households moved when mortgages repriced

In all {{v:hi_n}} variable-rate countries the overall margin widened during the rises and narrowed during the cuts, and in all {{v:lo_n}} fixed-rate countries it widened during the cuts.

{{chart:countries}}

The household margin shows the mechanism most clearly (lead chart). In the fixed-rate group household loan rates rose in both phases ({{v:lo_hh_loan_d01}} and {{v:lo_hh_loan_d12}}), while household deposit rates rose {{v:lo_hh_dep_d01_abs}} points in the rises and fell {{v:lo_hh_dep_d12_abs}} in the cuts. The pattern holds under every other choice tried (`table_robustness.csv`): weighting countries by their loans, holding the loan and deposit mix at June 2022, ending the phases in December 2023 and June 2025, or leaving out any one country. The fixed-rate group’s household margin moves between {{v:hh_lo01_rng_min}} and {{v:hh_lo01_rng_max}} in the rises and between {{v:hh_lo12_rng_min}} and {{v:hh_lo12_rng_max}} in the cuts.

Firms are a weaker case. Across the euro area {{v:ea_float_nfc}}% of new loans to firms from 2003 to 2021 were at floating rates or fixed for up to a year, against {{v:ea_float_house}}% of new mortgages, and in the fixed-rate group firms’ loan rates rose {{v:lo_nfc_rate_d01_abs}} points in the rises. But firms’ deposit rates rose quickly too, and the group’s firm margin in the rises ranges from {{v:r_nfc_w_lo01}} (weighted by loans) to {{v:r_nfc_main_lo01}} (simple average) depending on how it is averaged.

Across the {{v:n_countries}} countries, the variable share is correlated {{v:corr_var_rises}} with the change in the overall margin during the rises and {{v:corr_var_cuts}} during the cuts. Slovakia’s margin widened {{v:sk_d01_abs}} points in the rises; its existing-mortgage rate rose {{v:mrt01_SK}}, against {{v:mrt01_oth_min}} to {{v:mrt01_oth_max}} in the other four, which fits mortgages fixed for a few years rather than a decade (the ECB does not publish country volumes by fixation period to check). Three countries between the groups do not fit a reading by mortgage type alone: Malta’s margin hardly moved in either phase, Austria’s barely in the cuts ({{v:at_d12}}), and Luxembourg’s widened {{v:lu_d12_abs}} in the cuts.

## The argument

> Hypothesis: banks’ margin on household business follows the gap between the rate on new mortgages and the rate on those they hold. While that gap is positive, old loans are replaced at higher rates, deposit rates follow the ECB, and the margin widens.

In the fixed-rate group the gap is {{v:hhm_gap}} points in {{v:last_month}}. A regression of the yearly change in the group’s household margin (years to October, {{v:hhm_n}} of them from 2009) on the gap at the start of the year and the change in the ECB’s rate gives {{v:hhm_c}} + {{v:hhm_g}} × gap − {{v:hhm_d}} × change in ECB rate (standard errors {{v:hhm_g_se}} and {{v:hhm_d_se}}; R² {{v:hhm_r2}}, of which the gap alone gives {{v:hhm_r2_gap_only}}; typical miss {{v:hhm_sd}}).

With the ECB on hold that forecasts {{v:hhm_fc}} points by October 2027 (a {{v:hhm_pfail}}% chance of no widening if the model is right); with a half-point rise, {{v:hhm_fc_hike}}. Leaving out one year at a time, the forecast ranges from {{v:hhm_fc_min}} (without {{v:hhm_fc_min_year}}) to {{v:hhm_fc_max}} (without {{v:hhm_fc_max_year}}). The record is short: in the {{v:hhm_big_n}} years that began with a gap of 0.5 or more, the changes were {{v:hhm_big_list}}. The margin has been flat at {{v:lo_hh_p3}} since May 2026, while the ECB raised its rate twice.

**Rival 1: the end of the negative-rate squeeze.** From 2014 to 2021 deposit rates could not fall much below zero while loan rates kept falling: the euro-area margin averaged {{v:ea_lvl_1013}}% in 2010–13 and {{v:ea_lvl_1921}}% in 2019–21. For fixed-rate books, recovering from the squeeze and slow repricing are largely the same process, and the regression cannot separate them: its gap term is fitted mostly on squeeze years. What the squeeze alone does not explain is the timing: the variable-rate group’s household margin recovered in 2022–23 and the fixed-rate group’s only from 2024, each as its own loan rates moved.

**Rival 2: banks with deposits to spare.** Deposit rates rose less where banks had more deposits per euro of loans (correlation {{v:corr_dl_dep}}). But that ratio is a weak measure of competition, and once mortgage type is allowed for it explains nothing measurable about the margin (coefficient {{v:ols_dl_coef}}, standard error {{v:ols_dl_se}}). The test cannot tell either way.

**Rival 3: one country’s savings rules.** France’s household deposit rate fell most in the cuts ({{v:fr_hh_dep_d12}} points), and part of French household savings sits in accounts whose rates are not set by the bank alone. Leaving France out, the fixed-rate group’s overall margin still widened {{v:r_all_out_lo12_min}} in the cuts, the smallest of the five leave-one-out results.

## Objections and replies

**The margin is not bank profit.** Banks hedge fixed-rate loans with swaps and treat deposits as long-dated funding, which spreads gains and losses over years, so reported net interest income lags this margin. That moves money between banks and markets; it does not change what customers paid and received.

**The test could fail for the wrong reason.** If the 2026 rises reach deposits faster than the model allows, the margin could stall while mortgages still reprice. That is why the test has a second leg on the household loan rate: if it rises {{v:lo_hh_loan_p3_plus_d}} points or more and the margin still does not widen, the mechanism is working but deposits outran it, and the claim that the margin widens is wrong.

## Limits

- The margin uses average rates on stocks and leaves out fees, bonds, hedging and costs.
- Groups are small (six and five countries); the cross-country correlation has {{v:n_countries}} observations.
- The model rests on {{v:hhm_n}} yearly changes, mostly at low and falling rates.
- Interest on reserves is measured for the deposit facility only.

## Sources

- European Central Bank, MFI interest rate statistics (MIR): A22, A25, A20 (outstanding loans); L21, L23, L22 (deposits); A2C, A2N, A2I (cost of borrowing on new loans); A2A and A2C volumes by fixation (euro area). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/)
- European Central Bank, balance sheet items (BSI): stocks of loans and deposits by sector and instrument.
- European Central Bank, risk assessment indicators (RAI: SVLHPHH): variable-rate share of new mortgages.
- European Central Bank, key interest rates (FM: deposit facility rate) and the Eurosystem’s weekly financial statement (ILM: deposit facility).
- File list, series codes and fetch dates: [SOURCES.md](../../data/who-paid-for-rate-rises/SOURCES.md).

## Revision history

- 18 December 2026: first published.

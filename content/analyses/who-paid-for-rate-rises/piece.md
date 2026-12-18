---
title: Who paid for the euro area’s rate rises: borrowers, savers or banks?
topic: Banking
standfirst: Customers’ interest bill rose €{{v:acct_li_01_abs}}bn a year by 2024, their interest income €{{v:acct_di_01_abs}}bn, and banks kept €{{v:acct_net_01_abs}}bn more, besides what they earned on reserves. Banks did not hand back the rise in mortgage rates through deposit rates, and in four fixed-rate countries new mortgages still cost more than a point above old ones.
summary: Banks’ margin on household business in five fixed-rate euro countries narrowed {{v:rob_hh_lo01_abs}} points during the ECB’s rises and widened {{v:rob_hh_lo12_abs}} during the cuts; in six variable-rate countries it widened {{v:rob_hh_hi01_abs}} and then narrowed {{v:rob_hh_hi12_abs}}. Across countries, deposit rates barely followed loan rates up as old mortgages were replaced.
description: ECB data for 18 euro countries: after the 2022–23 rate rises customers paid €191bn a year more in interest, received €140bn more and banks kept €51bn more; as old mortgages were replaced at higher rates, banks passed little of it back through deposit rates.
claim: Banks do not pass mortgage repricing back to savers. Where new mortgages cost more than those on the books, loan rates rise and deposit rates barely follow, so the household margin widens relative to other countries, as it will in the year to October 2027.
evidence: Household margin, rises then cuts: **{{v:rob_hh_lo01}}** and **{{v:rob_hh_lo12}} points** in five fixed-rate countries; **{{v:rob_hh_hi01}}** and **{{v:rob_hh_hi12}}** in six variable-rate ones. Per point of gap, across countries: loan rates **{{v:pc_dl_g}}** a year, deposit rates **{{v:pc_dd_g}}**.
objection: That is accounting: as cheap fixed loans roll off, the average loan rate must rise.
reply: The loan side is close to accounting. The choice is on the deposit side, and there banks gave back about a fifth of it ({{v:pc_dd_g}} of {{v:pc_dl_g}}).
disproof: Across the countries, the household margin’s change to October 2027 **does not rise with the October 2026 gap**. It did in {{v:pcy_pos}} of {{v:pcy_n}} past years.
disproof_short: Across euro countries, the household margin’s change to October 2027 not rising with the October 2026 gap between new and existing mortgage rates.
questions: Did banks pass the ECB’s rate rises on to savers? | Why did bank margins widen while the ECB was cutting?
status: draft
published: 2026-12-18
run: 43
---

## The short answer

Borrowers paid most, savers got most of it back, and banks kept the rest. The European Central Bank raised its deposit rate from {{v:p0_dfr}}% to {{v:p1_dfr}}% in {{v:n_rises}} steps between July 2022 and September 2023, cut it to {{v:p2_dfr}}% in {{v:n_cuts}} steps by June 2025, and raised it to {{v:p3_dfr}}% in June and September 2026. Between June 2022 and May 2024, interest charged on euro-area loans to households and firms rose €{{v:acct_li_01_abs}}bn a year and interest paid on their deposits €{{v:acct_di_01_abs}}bn ({{v:acct_save_share01}}% as much); banks kept €{{v:acct_net_01_abs}}bn a year more. Banks also earned the ECB’s rate on their reserves, a cost that falls on the central banks.

How much banks kept from households depended on their mortgages. Where mortgages float, the margin on household business (household loan rate less household deposit rate) widened {{v:rob_hh_hi01_abs}} points during the rises and narrowed {{v:rob_hh_hi12_abs}} during the cuts. Where they are fixed, it narrowed {{v:rob_hh_lo01_abs}} during the rises and widened {{v:rob_hh_lo12_abs}} during the cuts, as mortgages fixed years ago were replaced at higher rates and deposit rates fell. Across countries, deposit rates hardly rose with that repricing. In {{v:gap_top4}}, new mortgages still cost {{v:gap_top4_min}} points or more above the existing book, so on this reading their margins have more room to widen than others’.

## Background

When a central bank raises its rate, interest moves between borrowers, savers and banks, and the central bank pays banks on their reserves. How the extra interest is split depends on how fast each side of a bank’s balance sheet reprices. Banks can change the rate on overnight deposits at any time but seldom do; variable-rate loans reprice within months; fixed-rate loans only when they are repaid or their fixed period ends.

The euro area shows this clearly: one policy rate, very different mortgage books. In Finland {{v:var_FI}}% of new mortgages from 2003 to 2021 were at variable rates; in France {{v:var_FR}}% (simple averages of monthly shares). The site’s [mortgages piece](../variable-rate-mortgages/) looked at borrowers and house prices; this one looks at what banks charged and paid on both sides.

## Data and method

- **Rates and stocks.** The ECB’s average rates on banks’ euro business with residents, monthly to {{v:last_month}}, for outstanding loans (house purchase, consumption and other, firms) and deposits (overnight, notice and fixed-term, households and firms), each weighted by its stock that month (balance-sheet statistics, all currencies). Deposit categories with no published rate and under 2% of deposits are left out; single missing months are filled from the months either side (both listed in the sources file).
- **Margins.** Average loan rate less average deposit rate, each rounded to two decimals, so every change on the page adds up from the figures shown; group rates are simple averages of countries. Household margins use household loans and deposits only. Margins are in percentage points and measure what customers pay and receive, before banks’ bonds, reserves, hedging and costs.
- **Groups.** As in the mortgages piece: {{v:hi_cut}}% or more of new mortgages variable from each series’ start to 2021 ({{v:hi_names}}) and {{v:lo_cut}}% or less ({{v:lo_names}}). Greece (no rate on existing mortgages since April 2021) and Croatia (euro from 2023) are left out.
- **Phases.** Rises: June 2022, the month before the first rise, to May 2024, the month before the first cut. Cuts: May 2024 to May 2026, the month before the ECB raised again.
- **Euros.** Euro-area stocks times rates, € billion a year (the ECB’s aggregate, which includes Croatia from 2023). Every series was downloaded on 18 December 2026; files and script are on the [data page](../../data/).

## Findings

### The euro account

| € billion a year, euro area | Rises | Cuts |
|---|---:|---:|
| Interest charged on loans | {{v:acct_li_01}} | {{v:acct_li_12}} |
| Interest paid on deposits | {{v:acct_di_01}} | {{v:acct_di_12}} |
| Kept by banks (net) | {{v:acct_net_01}} | {{v:acct_net_12}} |

Households and firms together; rises June 2022 to May 2024, cuts May 2024 to May 2026.

{{chart:flows}}

During the rises depositors received {{v:acct_save_share01}}% as much extra as borrowers paid. In rates, deposit rates rose {{v:ea_dep_d01_abs}} points, {{v:ea_dep_pt}}% of the ECB’s {{v:dfr_rise}} points, ranging by country from {{v:dpt_min}}% in {{v:dpt_min_c}} to {{v:dpt_max}}% in {{v:dpt_max_c}}. Loan rates rose only {{v:ea_loan_d01_abs}} points, because most loans on banks’ books are fixed for a while; that is why the two shares differ.

Part of banks’ gain is growth in lending and deposits, and part was given up as savers moved into better-paid fixed-term deposits: holding June 2022 totals, what banks kept rose €{{v:acct_netc_01}}bn in the rises and €{{v:acct_netc_12}}bn in the cuts; holding each kind of loan and deposit at its June 2022 size too, €{{v:acct_netm_01}}bn and €{{v:acct_netm_12}}bn.

Banks also earned interest on reserves. The Eurosystem’s deposit facility alone paid them about €{{v:acct_dfi_p1}}bn a year in May 2024, against a charge of about €{{v:acct_dfi_p0_abs}}bn in June 2022. That is only part of the picture: it leaves out reserves held in current accounts (€{{v:ca_p0}} trillion in June 2022), the Eurosystem’s long-term loans to banks, and banks’ own bond funding, so it cannot say how much banks gained overall.

### Country by country, the household margin followed mortgage type

The lead chart shows the two groups; the chart below shows each country.

{{chart:countries}}

In the fixed-rate group, household loan rates rose in both phases ({{v:lo_hh_loan_d01}} and {{v:lo_hh_loan_d12}}), while household deposit rates rose {{v:lo_hh_dep_d01_abs}} points in the rises and fell {{v:lo_hh_dep_d12_abs}} in the cuts. The household margin narrowed in the rises in {{v:lo_hh_narrow01_n}} of the five; Slovakia’s widened {{v:hh_sk01}}, and its existing-mortgage rate rose {{v:mrt01_SK}} points against {{v:mrt01_oth_min}} to {{v:mrt01_oth_max}} in the other four, which fits mortgages fixed for a few years rather than a decade (country volumes by fixation period are not served for the countries checked).

Measured against the ECB’s rate, the fixed-rate group’s household deposit rate went from {{v:lo_hh_depleg_p0_abs}} points above it in June 2022 to {{v:lo_hh_depleg_p1}} below it in May 2024, and its household loan rate from {{v:lo_hh_loanleg_p0}} above to {{v:lo_hh_loanleg_p1_abs}} below. Banks that hedge fixed loans with swaps gained on deposits more than the customer margin shows.

The group pattern holds under every other choice tried ([robustness table](../../data/who-paid-for-rate-rises/table_robustness.csv)): weighting countries by their loans, holding the loan and deposit mix at June 2022, ending the phases in December 2023 and June 2025, or leaving out any one country. The fixed-rate group’s household margin moves between {{v:hh_lo01_rng_min}} and {{v:hh_lo01_rng_max}} in the rises and between {{v:hh_lo12_rng_min}} and {{v:hh_lo12_rng_max}} in the cuts. Firms are a weaker case: in the fixed-rate group their loan rates rose {{v:lo_nfc_rate_d01_abs}} points in the rises, but their deposit rates rose quickly too, and their margin in the rises runs from {{v:nfc_lo01_rng_min}} to {{v:nfc_lo01_rng_max}} depending on how it is averaged.

## The argument

> Hypothesis: when new mortgages cost more than those on the books, banks let the loan book reprice and do not raise deposit rates to match, so the household margin widens where the gap between new and existing mortgage rates is largest.

The loan half is close to accounting: as cheap loans are repaid, the average rate rises. The deposit half is a choice.

To separate them, every country and every year to October from 2004 ({{v:pc_n}} country-years, from {{v:pc_cmin}} countries a year at first to 18) was put into one regression: the year’s change in the household loan rate, deposit rate and margin, each on the mortgage gap at the start of the year. Each regression also holds the starting margin, and the variable-rate share times the ECB’s move during the year and in the six months before, because a rise lifts margins where mortgages float. A separate constant for each year takes out what all countries share; standard errors are clustered by country.

Per point of gap, loan rates rose {{v:pc_dl_g}} points in the following year (standard error {{v:pc_dl_g_se}}) and deposit rates {{v:pc_dd_g}} ({{v:pc_dd_g_se}}), so the margin widened {{v:pc_dm_g}} ({{v:pc_dm_g_se}}). Banks gave back about a fifth of the repricing.

**Rival 1: the end of the negative-rate squeeze.** Margins squeezed by negative rates may simply recover: the euro-area overall margin averaged {{v:ea_lvl_1013}} points in 2010–13 and {{v:ea_lvl_1921}} in 2019–21. That is partly true. In the same regression each point of starting margin is associated with {{v:pc_dm_m}} ({{v:pc_dm_m_se}}) on the next year’s change, so low margins do recover a little, but per point a third as much as the gap.

**Rival 2: banks with deposits to spare.** Deposit rates rose less where banks had more deposits per euro of loans (correlation {{v:corr_dl_dep}}), but that ratio is a weak measure of competition, and once mortgage type is allowed for it explains nothing measurable about the margin’s change in the rises (coefficient {{v:ols_dl_coef}}, standard error {{v:ols_dl_se}}).

**Rival 3: one country’s savings rules.** France’s household deposit rate fell most in the fixed-rate group during the cuts ({{v:fr_hh_dep_d12}} points), and part of French household savings sits in accounts whose rates are not set by the bank alone. Leaving France out, the group’s household margin still widened {{v:r_hh_out_lo12_fr}} in the cuts.

**The test.** Run year by year with the starting margin and the variable-rate share as controls, the slope of the margin’s change on the gap was positive in {{v:pcy_pos}} of the {{v:pcy_n}} years from {{v:pcy_first}} with at least ten countries, and at least {{v:pcy_recent_min}} in each year since 2022; it was negative in {{v:pcy_neg}}, and in {{v:pcy_near_n}} more years it was positive but under 0.05.

In October 2026 the gap was largest in {{v:gap_top4}} ({{v:gap_top4_min}} points or more) and negative in {{v:gap_neg_n}} countries ([gaps and margins by country](../../data/who-paid-for-rate-rises/table_test_2027.csv)). If the slope for the year to October 2027 is zero or below, the hypothesis is wrong; a slope under 0.05 would give it no support.

## Objections and replies

**The margin is not bank profit.** Banks hedge fixed-rate loans with swaps and treat deposits as long-dated funding, which spreads gains and losses over years, so reported net interest income need not move with this margin; this page does not test that. Hedging moves money between banks and markets; it does not change what customers paid and received.

## Limits

- Margins use average rates on stocks and leave out fees, bonds, hedging and costs.
- Groups are small (six and five countries), and the cross-country regression has at most 18 countries a year.
- Interest on reserves is measured for the deposit facility only.

## Sources

- European Central Bank, MFI interest rate statistics (MIR): A22, A25, A20 (outstanding loans); L21, L23, L22 (deposits); A2C, A2N, A2I (cost of borrowing on new loans); A2A and A2C volumes by fixation (euro area). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/)
- European Central Bank, balance sheet items (BSI): stocks of loans and deposits by sector and instrument.
- European Central Bank, risk assessment indicators (RAI: SVLHPHH): variable-rate share of new mortgages.
- European Central Bank, key interest rates (FM: deposit facility rate) and the Eurosystem’s weekly financial statement (ILM: deposit facility, current accounts).
- File list, series codes and fetch dates: [SOURCES.md](../../data/who-paid-for-rate-rises/SOURCES.md).

## Revision history

- 18 December 2026: first published.

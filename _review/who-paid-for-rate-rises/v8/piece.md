---
title: Who paid for the euro area’s rate rises: borrowers, savers or banks?
topic: Banking
standfirst: Customers’ interest bill rose €{{v:acct_li_01_abs}}bn a year by May 2024 and their interest income €{{v:acct_di_01_abs}}bn, so banks kept €{{v:acct_net_01_abs}}bn more, and the central banks paid them more on reserves. Banks’ margin on households widened when mortgage books repriced faster than deposits: at once where mortgages float, only during the cuts where they are fixed.
summary: Banks’ margin on household business widened {{v:rob_hh_hi01_abs}} points during the ECB’s rises in six variable-rate euro countries and {{v:rob_hh_lo12_abs}} during the cuts and pause in five fixed-rate ones, as each country’s mortgage book repriced faster than its deposits.
description: ECB data for 18 euro countries: after the 2022–23 rate rises customers paid €191bn a year more in interest and received €140bn more, and banks kept €51bn more; banks’ margin on households widened as mortgage books repriced faster than deposits, at once where mortgages float and later where they are fixed.
claim: Banks’ household margin widens where new mortgages cost more than those on the books, because deposit rates catch up with only part of the book’s repricing. It predicts the same for the year to October 2027.
evidence: Household margin, rises then cuts: **{{v:rob_hh_hi01}}** and **{{v:rob_hh_hi12}} points** in six variable-rate countries; **{{v:rob_hh_lo01}}** and **{{v:rob_hh_lo12}}** in five fixed-rate ones. Across countries, 2022–26, per point of that gap: loans **{{v:sp_p3_dl}}** a year, deposits **{{v:sp_p3_dd}}**.
objection: That is accounting: as cheap fixed loans roll off, loan rates must rise.
reply: The loan side is. The margin widens only if deposit rates lag, and in {{v:catch_years}} they did not.
disproof: Across countries, the household margin’s change to October 2027 does not rise with the October 2026 gap, allowing for the starting margin and mortgage type: **slope zero or below**. Positive in {{v:pcy_pos}} of {{v:pcy_n}} past years, and every year since {{v:pcy_pos_since}}.
disproof_short: Across euro countries, the household margin’s change to October 2027 not rising with the October 2026 gap between new and existing mortgage rates.
questions: Did banks pass the ECB’s rate rises on to savers? | Why did bank margins widen while the ECB was cutting?
status: draft
published: 2026-12-18
run: 43
---

## The short answer

Borrowers paid most and savers got most of it back; banks kept the rest, and the central banks of the Eurosystem paid banks more on their reserves, a cost that falls in the end on governments. The European Central Bank raised its deposit rate from {{v:p0_dfr}}% to {{v:p1_dfr}}% in {{v:n_rises}} steps between July 2022 and September 2023, cut it to {{v:p2_dfr}}% in {{v:n_cuts}} steps by June 2025, and raised it to {{v:p3_dfr}}% in June and September 2026. Between June 2022 and May 2024, interest charged on euro-area loans to households and firms rose €{{v:acct_li_01_abs}}bn a year and interest paid on their deposits €{{v:acct_di_01_abs}}bn ({{v:acct_save_share01}}% as much); banks’ net customer interest rose €{{v:acct_net_01_abs}}bn.

When banks gained depended on their mortgages. Where mortgages float, the margin on household business (household loan rate less household deposit rate) widened {{v:rob_hh_hi01_abs}} points during the rises and narrowed {{v:rob_hh_hi12_abs}} during the cuts. Where they are fixed, it narrowed {{v:rob_hh_lo01_abs}} during the rises and widened {{v:rob_hh_lo12_abs}} during the cuts and the pause that followed, as mortgages fixed years ago were replaced at higher rates while deposit rates fell. In {{v:gap_top4}}, new mortgages still cost {{v:gap_top4_min}} points or more above the existing book, so the repricing there is not over.

## Background

When a central bank raises its rate, interest moves between borrowers, savers and banks, and the central bank pays banks on their reserves. How the extra interest is split depends on how fast each side of a bank’s balance sheet reprices. Banks can change the rate on overnight deposits at any time and usually price them against the policy rate and rival banks’ offers; variable-rate loans reprice within months; fixed-rate loans only when they are repaid or their fixed period ends.

The euro area shows this clearly: one policy rate, very different mortgage books. In Finland {{v:var_FI}}% of new mortgages from 2003 to 2021 were at variable rates; in France {{v:var_FR}}% (simple averages of monthly shares). The site’s [mortgages piece](../variable-rate-mortgages/) looked at borrowers and house prices; this one looks at what banks charged and paid on both sides.

## Data and method

- **Rates and stocks.** The ECB’s average rates on banks’ euro business with residents, monthly to {{v:last_month}}, for outstanding loans (house purchase, consumption and other, firms) and deposits (overnight, notice and fixed-term, households and firms), each weighted by its stock that month (balance-sheet statistics, which cover all currencies). Deposit categories with no published rate and under 2% of deposits are left out; single missing months are filled from the months either side (both listed in the sources file).
- **Margins.** Average loan rate less average deposit rate, each rounded to two decimals, so every change on the page adds up from the figures shown. Group rates are simple averages of countries’ rates, so a group’s change can differ by 0.01 from the average of its countries’ changes. Margins are in percentage points and measure what customers pay and receive, before banks’ bonds, reserves, hedging and costs.
- **Groups.** As in the mortgages piece: {{v:hi_cut}}% or more of new mortgages variable from each series’ start to 2021 ({{v:hi_names}}) and {{v:lo_cut}}% or less ({{v:lo_names}}). Greece (no rate on existing mortgages after April 2021), Croatia (euro from 2023) and Bulgaria (from 2026) are left out.
- **Phases.** Rises: June 2022, the month before the first rise, to May 2024, the month before the first cut. Cuts and pause: May 2024 to May 2026, the month before the ECB raised again (the last cut was in June 2025).
- **Euros.** Euro-area stocks times rates, € billion a year, from the ECB’s aggregate, which adds Croatia from 2023 and Bulgaria from 2026. Every series was downloaded on 18 December 2026; files and script are on the [data page](../../data/).

## Findings

Three findings: who received the extra interest; how the household margin moved in each country; and how far deposit rates kept up with the repricing of mortgage books.

### The euro account

| € billion a year, euro area, households and firms | Rises | Cuts and pause |
|---|---:|---:|
| Interest charged on loans | {{v:acct_li_01}} | {{v:acct_li_12}} |
| Interest paid on deposits | {{v:acct_di_01}} | {{v:acct_di_12}} |
| Net customer interest | {{v:acct_net_01}} | {{v:acct_net_12}} |

Rises: June 2022 to May 2024; cuts and pause: May 2024 to May 2026.

{{chart:flows}}

During the rises depositors received {{v:acct_save_share01}}% as much extra as borrowers paid. In rates, deposit rates rose {{v:ea_dep_d01_abs}} points, {{v:ea_dep_pt}}% of the ECB’s {{v:dfr_rise}} points, ranging by country from {{v:dpt_min}}% in {{v:dpt_min_c}} to {{v:dpt_max}}% in {{v:dpt_max_c}}. The euro-area rate on households’ overnight deposits, the product banks price most freely, went from {{v:ea_hh_on_p0}}% to {{v:ea_hh_on_p1}}% ({{v:ea_hh_on_pt}}%); loan rates rose only {{v:ea_loan_d01_abs}} points because much of the loan book reprices slowly.

Had lending and deposits stayed at their June 2022 size, net customer interest would have risen €{{v:acct_netc_01}}bn in the rises and €{{v:acct_netc_12}}bn in the cuts and pause. Holding each kind of loan and deposit at its June 2022 size too gives €{{v:acct_netm_01}}bn and €{{v:acct_netm_12}}bn: savers and firms moving into better-paid fixed-term deposits took about €{{v:acct_mix01}}bn back from banks in the rises, and the reverse added about €{{v:acct_mix12}}bn in the cuts and pause.

Banks also earned interest on reserves. The Eurosystem’s deposit facility paid them about €{{v:acct_dfi_p1}}bn a year in May 2024, against a charge of about €{{v:acct_dfi_p0_abs}}bn in June 2022. That understates the swing on reserves, because €{{v:ca_p0}} trillion also sat in current accounts in June 2022 ({{v:ca_p1}} trillion in May 2024), part of it charged; and it leaves out the Eurosystem’s long-term loans to banks, whose terms moved the other way, and banks’ own bond funding. So the page does not total banks’ gain.

### Country by country, the household margin followed mortgage type

{{chart:countries}}

In the fixed-rate group, household loan rates rose in both phases ({{v:lo_hh_loan_d01}} and {{v:lo_hh_loan_d12}}), while household deposit rates rose {{v:lo_hh_dep_d01_abs}} points in the rises and fell {{v:lo_hh_dep_d12_abs}} in the cuts and pause. Ending that phase at the last cut, in June 2025, the widening is {{v:lo_hh_p1_jun25}} rather than {{v:rob_hh_lo12}}. The margin narrowed in the rises in {{v:lo_hh_narrow01_n}} of the five; Slovakia’s widened {{v:hh_sk01}}, and its existing-mortgage rate rose {{v:mrt01_SK}} points against {{v:mrt01_oth_min}} to {{v:mrt01_oth_max}} in the other four, which fits mortgages fixed for a few years rather than a decade (country volumes by fixation period are not served for the countries checked).

The group pattern holds under every other choice tried ([robustness table](../../data/who-paid-for-rate-rises/table_robustness.csv)): weighting countries by their loans, holding the loan and deposit mix at June 2022, other end dates, or leaving out any one country. The fixed-rate group’s household margin moves between {{v:hh_lo01_rng_min}} and {{v:hh_lo01_rng_max}} in the rises and between {{v:hh_lo12_rng_min}} and {{v:hh_lo12_rng_max}} in the cuts.

Two countries between the groups do not fit a reading by mortgage type alone: Malta (80% variable), whose household margin narrowed {{v:mt_hh01_abs}} in the rises, and Luxembourg, whose margin widened {{v:lu_hh12_abs}} in the cuts and pause. For firms the picture differs: in the fixed-rate group the margin on firms, whose loans mostly float, widened {{v:lo_nfc01}} in the rises, which is why the group’s margin on all customers barely moved then ({{v:lo_all01}}).

### How far deposit rates kept up

For every country and every year to October from 2004 ({{v:pc_n}} country-years, from {{v:pc_cmin}} countries a year at first to 18), the year’s change in the household loan rate, deposit rate and margin was set against the gap between new and existing mortgage rates at the start of the year. The regressions allow for the starting margin and for the ECB’s moves, which lift margins most where mortgages float, and compare countries within each year; standard errors are clustered by country.

Pooled over 2022–26, each point of gap went with a loan-rate rise of {{v:sp_p3_dl}} points and a deposit-rate rise of {{v:sp_p3_dd}}, so the margin widened {{v:sp_p3_dm}} ([panel table](../../data/who-paid-for-rate-rises/table_panel.csv), with standard errors).

With each country compared only with itself the figures are {{v:sp_p3fe_dl}} (standard error {{v:sp_p3fe_dl_se}}), {{v:sp_p3fe_dd}} ({{v:sp_p3fe_dd_se}}) and {{v:sp_p3fe_dm}} ({{v:sp_p3fe_dm_se}}): within countries, a full catch-up by deposit rates cannot be ruled out. So the result rests mainly on differences between countries, which may also differ in how their deposit markets work.

Year by year the deposit side is unstable ([yearly table](../../data/who-paid-for-rate-rises/table_yearly.csv)): the deposit-rate slope was {{v:yr2022_dd}} in 2022, {{v:yr2024_dd}} in 2024 and {{v:yr2025_dd}} in 2025, but {{v:yr2023_dd}} in 2023 and {{v:yr2026_dd}} in 2026, when the loan-rate slope was {{v:yr2026_dl}}. In 2025 the margin widened with the gap ({{v:yr2025_dm}}) because deposit rates fell further where the gap was large ({{v:yr2025_dd}}), while loan rates did not move with it ({{v:yr2025_dl}}). Before 2015 they followed more ({{v:sp_p1_dd}} of {{v:sp_p1_dl}} pooled), though the difference from 2022–26 is not statistically clear (z = {{v:z_dd_p1p3}}).

## The argument

> Hypothesis: deposit rates are priced against the ECB’s rate and rival banks, not the yield on the mortgage book, so they catch up with only part of the book’s repricing, and the household margin widens most where the gap between new and existing mortgage rates is largest.

The loan half is close to accounting; the deposit half is what could fail. Rivals:

**Rival 1: margins recovering from negative rates.** The euro-area overall margin averaged {{v:ea_lvl_1013}} points in 2010–13 and {{v:ea_lvl_1921}} in 2019–21, so low margins may simply recover. Partly true: in the panel, a margin one standard deviation lower at the start of the year went with {{v:sd_eff_m_abs}} points more widening, against {{v:sd_eff_g_abs}} for a gap one standard deviation larger.

**Rival 2: savings rules.** France’s household deposit rate fell most in the fixed-rate group during the cuts ({{v:fr_hh_dep_d12}} points), and part of French savings sits in accounts whose rates are not set by the bank alone. Leaving France out, the group’s household margin still widened {{v:r_hh_out_lo12_fr}} in the cuts and pause; leaving Belgium, another country with a large gap, out instead, {{v:r_hh_out_lo12_be}}.

**The test.** Year by year, with the starting margin and the variable-rate share as controls, the slope of the margin’s change on the gap was positive in {{v:pcy_pos}} of {{v:pcy_n}} years, including all {{v:pcy_run_n}} since {{v:pcy_pos_since}}, and negative in {{v:pcy_neg}}; it was 0.05 or more in {{v:pcy_05}}. Single years are noisy (standard errors {{v:yr_se_min}} to {{v:yr_se_max}}), so this is a weak test: it would fail if deposit rates clearly caught up with the repricing, as in {{v:catch_years}}. In October 2026 the gap was largest in {{v:gap_top4}} and negative in {{v:gap_neg_n_w}} countries ([gaps by country](../../data/who-paid-for-rate-rises/table_test_2027.csv)).

## Objections and replies

**The margin is not bank profit.** Banks hedge fixed-rate loans with swaps and treat deposits as long-dated funding, which spreads gains and losses over years, so reported net interest income need not move with this margin; this page does not test that. Hedging moves money between banks and markets; it does not change what customers paid and received.

## Limits

- Margins use average rates on stocks and leave out fees, bonds, hedging and costs.
- Groups are small (six and five countries); the panel has at most 18 countries a year, and with 18 clusters its standard errors may be too small.
- Interest on reserves is measured for the deposit facility only.
- The panel does not control for how competitive each country’s deposit market is.

## Sources

- European Central Bank, MFI interest rate statistics (MIR): A22, A25, A20 (outstanding loans); L21, L23, L22 (deposits); A2C, A2N, A2I (cost of borrowing on new loans). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/)
- European Central Bank, balance sheet items (BSI): stocks of loans and deposits by sector and instrument.
- European Central Bank, risk assessment indicators (RAI: SVLHPHH): variable-rate share of new mortgages.
- European Central Bank, key interest rates (FM: deposit facility rate) and the Eurosystem’s weekly financial statement (ILM: deposit facility, current accounts).
- File list, series codes and fetch dates: [SOURCES.md](../../data/who-paid-for-rate-rises/SOURCES.md).

## Revision history

- 18 December 2026: first published.

---
title: Who paid for the euro area’s rate rises: borrowers, savers or banks?
topic: Banking
standfirst: Borrowers’ interest bill rose €{{v:acct_li_01_abs}}bn a year by May 2024, savers’ interest income €{{v:acct_di_01_abs}}bn, and banks kept €{{v:acct_net_01_abs}}bn more from customers, besides what they earned on reserves. What banks kept from households moved when mortgages repriced, and where mortgages are fixed, new loans still cost more than those on the books.
summary: Banks’ margin on household business in five fixed-rate euro countries narrowed {{v:rob_hh_lo01_abs}} points during the ECB’s rises and widened {{v:rob_hh_lo12_abs}} during the cuts; in six variable-rate countries it widened {{v:rob_hh_hi01_abs}} and then narrowed {{v:rob_hh_hi12_abs}}. Across up to 18 countries, the gap between new and existing mortgage rates goes with larger changes in the margin than a low starting margin does.
description: ECB data for 18 euro countries: after the 2022–23 rate rises borrowers paid €191bn a year more, savers received €140bn more and banks kept €51bn more from customers; banks’ margin on households widens where new mortgages cost more than existing ones.
claim: Banks’ margin on household business widens where new mortgages cost more than those already on their books, not simply where margins are low. The hypothesis predicts that in the year to October 2027 it widens more where that gap is larger, now {{v:gap_top4}}.
evidence: Household margin, rises then cuts: **{{v:rob_hh_lo01}}** and **{{v:rob_hh_lo12}} points** in five fixed-rate countries; **{{v:rob_hh_hi01}}** and **{{v:rob_hh_hi12}}** in six variable-rate ones. Across countries since 2004: **+{{v:pan_gap}}** a year per point of gap.
objection: This is the negative-rate squeeze unwinding: the lowest margins are recovering.
reply: Then a low margin would predict widening. Across up to 18 countries and {{v:pan_years}} years it predicts little ({{v:pan_lvl}} a point, standard error {{v:pan_lvl_se}}); the gap predicts more.
disproof: Across the countries, the change in the household margin to October 2027 **does not rise with the October 2026 gap**, holding the starting margin. It rose in {{v:pan_yr_pos}} of {{v:pan_yr_n}} past years.
disproof_short: Across euro countries, the household margin’s change to October 2027 not rising with the October 2026 gap between new and existing mortgage rates.
questions: Did banks pass the ECB’s rate rises on to savers? | Why did bank margins widen while the ECB was cutting?
status: published
published: 2026-12-18
run: 43
---

## The short answer

Borrowers paid most, savers got most of it back, and banks kept the rest. The European Central Bank raised its deposit rate from {{v:p0_dfr}}% to {{v:p1_dfr}}% in {{v:n_rises}} steps between July 2022 and September 2023, cut it to {{v:p2_dfr}}% in {{v:n_cuts}} steps by June 2025, and raised it to {{v:p3_dfr}}% in June and September 2026; it has since announced a further rise, to {{v:dfr_announced}}% from {{v:dfr_announced_date}}. Between June 2022 and May 2024, interest charged on euro-area customer loans rose €{{v:acct_li_01_abs}}bn a year and interest paid on customer deposits €{{v:acct_di_01_abs}}bn ({{v:acct_save_share01}}% as much); banks kept €{{v:acct_net_01_abs}}bn a year more from customers. They also earned the ECB’s rate on their reserves, a cost that falls on the central banks and so, through smaller profits paid to governments, on taxpayers.

How much banks kept depended on their mortgages. Where mortgages float, the margin on household business (household loan rate less household deposit rate) widened {{v:rob_hh_hi01_abs}} points during the rises and narrowed {{v:rob_hh_hi12_abs}} during the cuts. Where they are fixed, it narrowed {{v:rob_hh_lo01_abs}} during the rises and widened {{v:rob_hh_lo12_abs}} during the cuts, about half because mortgages fixed years ago were replaced at higher rates and half because deposit rates fell. Across up to 18 countries and two decades, the margin’s change has gone with the gap between new and existing mortgage rates far more than with how low the margin was. That gap is now largest in {{v:gap_top4}}.

## Background

When a central bank raises its rate, interest moves between borrowers, savers and banks, and the central bank pays banks on their reserves. How the extra interest is split depends on how fast each side of a bank’s balance sheet reprices. Banks can change the rate on overnight deposits at any time but seldom do; variable-rate loans reprice within months; fixed-rate loans only when they are repaid or their fixed period ends.

The euro area shows this clearly: one policy rate, very different mortgage books. In Finland {{v:var_FI}}% of new mortgages from 2003 to 2021 were at variable rates; in France {{v:var_FR}}%. The site’s [mortgages piece](../variable-rate-mortgages/) looked at borrowers and house prices; this one looks at what banks charged and paid on both sides.

## Data and method

- **Rates and stocks.** The ECB’s average rates on banks’ euro business with residents, monthly to {{v:last_month}}: outstanding loans for house purchase, for consumption and other purposes, and to firms; overnight, notice and fixed-term deposits of households and firms. Each rate is weighted by its stock that month from the ECB’s balance-sheet statistics, which give stocks in all currencies. A deposit category with no published rate is left out if it is under 2% of deposits (notice deposits in Spain and Portugal, and in Malta from August 2024 to December 2025).
- **Margins.** A margin is the average loan rate less the average deposit rate, each rounded to two decimals, so every change on the page adds up from the figures shown. For a group, the rates are simple averages of its countries’ rates. Household margins use household loans and deposits only; the overall margin adds firms. All margins are in percentage points. They measure what customers pay and receive, before banks’ bonds, reserves, hedging and costs.
- **Groups.** As in the mortgages piece: {{v:hi_cut}}% or more of new mortgages variable from each series’ start to 2021 ({{v:hi_names}}) and {{v:lo_cut}}% or less ({{v:lo_names}}). Greece (no rate on existing mortgages since April 2021) and Croatia (euro from 2023) are left out.
- **Phases.** Rises: June 2022, the month before the first rise, to May 2024, the month before the first cut. Cuts: May 2024 to May 2026, the month before the ECB raised again.
- **Euros.** Euro-area stocks times rates, € billion a year (the ECB’s euro-area aggregate, which includes Croatia from 2023).

Single months with a missing rate are filled with the average of the months either side (Slovakia, January 2020; Luxembourg, January 2023; the full list is in the sources file). Every series was downloaded on 18 December 2026; files and script are on the [data page](../../data/).

## Findings

### The euro account

| € billion a year, euro area | Rises | Cuts |
|---|---:|---:|
| Interest charged to borrowers | {{v:acct_li_01}} | {{v:acct_li_12}} |
| Interest paid to savers | {{v:acct_di_01}} | {{v:acct_di_12}} |
| Kept by banks from customers | {{v:acct_net_01}} | {{v:acct_net_12}} |

Rises: June 2022 to May 2024; cuts: May 2024 to May 2026. During the rises savers received {{v:acct_save_share01}}% as much extra as borrowers paid. As rates, deposit rates rose {{v:ea_dep_d01_abs}} points, {{v:ea_dep_pt}}% of the ECB’s {{v:dfr_rise}} points. Measured from zero, since deposit rates went at most slightly below it, that is {{v:ea_dep_pt0}}%. By country the share ranged from {{v:dpt_min}}% in {{v:dpt_min_c}} to {{v:dpt_max}}% in {{v:dpt_max_c}}. The euro and rate shares differ because loan rates also rose much less than the ECB’s, {{v:ea_loan_d01_abs}} points, since much of the loan book reprices slowly.

Part of banks’ gain is growth in lending and deposits, and in the rises part was given up as savers and firms moved into better-paid fixed-term deposits. Holding June 2022 totals of loans and deposits, what banks kept rose €{{v:acct_netc_01}}bn in the rises and €{{v:acct_netc_12}}bn in the cuts; holding each kind of loan and deposit at its June 2022 size as well, €{{v:acct_netm_01}}bn and €{{v:acct_netm_12}}bn.

Banks also earned interest on reserves. The Eurosystem’s deposit facility alone paid them about €{{v:acct_dfi_p1}}bn a year in May 2024, against a charge of about €{{v:acct_dfi_p0_abs}}bn in June 2022, a swing of €{{v:acct_dfi_01_abs}}bn. That is not a full account: it leaves out reserves held in current accounts (€{{v:ca_p0}} trillion in June 2022, part of it charged at the time, which makes the swing larger), the Eurosystem’s long-term loans to banks (which make it smaller) and banks’ own bond funding, so the page does not total banks’ gain.

{{chart:flows}}

### Country by country, the margin followed mortgage type

{{chart:countries}}

The household margin shows the mechanism most clearly (lead chart). In the fixed-rate group household loan rates rose in both phases ({{v:lo_hh_loan_d01}} and {{v:lo_hh_loan_d12}}), while household deposit rates rose {{v:lo_hh_dep_d01_abs}} points in the rises and fell {{v:lo_hh_dep_d12_abs}} in the cuts. In rate terms, savers in those countries gave up almost as much in the cuts as borrowers paid extra. Against the ECB’s own rate, the group’s household deposit rate went from {{v:lo_hh_depleg_p0_abs}} points above it in June 2022 to {{v:lo_hh_depleg_p1}} below it in May 2024, and its household loan rate from {{v:lo_hh_loanleg_p0}} above to {{v:lo_hh_loanleg_p1_abs}} below. Banks that hedge fixed loans with swaps may have gained on deposits more than this customer margin shows.

The pattern holds under every other choice tried ([robustness table](../../data/who-paid-for-rate-rises/table_robustness.csv)): weighting countries by their loans, holding the loan and deposit mix at June 2022, ending the phases in December 2023 and June 2025, or leaving out any one country. The fixed-rate group’s household margin moves between {{v:hh_lo01_rng_min}} and {{v:hh_lo01_rng_max}} in the rises and between {{v:hh_lo12_rng_min}} and {{v:hh_lo12_rng_max}} in the cuts.

Firms are a weaker case. Across the euro area {{v:ea_float_nfc}}% of new loans to firms from 2003 to 2021 were at floating rates or fixed for up to a year, against {{v:ea_float_house}}% of new mortgages, and in the fixed-rate group firms’ loan rates rose {{v:lo_nfc_rate_d01_abs}} points in the rises. But firms’ deposit rates rose quickly too, and the group’s firm margin in the rises runs from {{v:nfc_lo01_rng_min}} to {{v:nfc_lo01_rng_max}} depending on how it is averaged.

Slovakia’s margin widened {{v:sk_d01_abs}} points in the rises; its existing-mortgage rate rose {{v:mrt01_SK}}, against {{v:mrt01_oth_min}} to {{v:mrt01_oth_max}} in the other four fixed-rate countries, which fits mortgages fixed for a few years rather than a decade (the ECB does not publish country volumes by fixation period to check). Three countries between the groups do not fit a reading by mortgage type alone: Malta’s margin hardly moved in either phase, Austria’s barely in the cuts ({{v:at_d12}}), and Luxembourg’s widened {{v:lu_d12_abs}} in the cuts.

## The argument

> Hypothesis: banks’ margin on household business follows the gap between the rate on new mortgages and the rate on those they hold. While the gap is positive, old loans are replaced at higher rates while deposit rates follow the ECB, and the margin widens.

The strongest rival is that margins squeezed by negative rates simply recover: the euro-area overall margin averaged {{v:ea_lvl_1013}} points in 2010–13 and {{v:ea_lvl_1921}} in 2019–21. For a fixed-rate group the two stories predict the same thing. Across countries they do not: repricing says the margin widens where the gap is large, recovery says where the margin is low.

The data take the first side. For every country and every year to October from 2004 ({{v:pan_n}} country-years, up to 18 countries a year), the change in the household margin was regressed on the gap at the start of the year and the margin at the start of the year, with a separate constant for each year to take out what all countries share. Each point of gap was associated with {{v:pan_gap}} points to the next year’s change (standard error {{v:pan_gap_se}}, clustered by country); each point of starting margin {{v:pan_lvl}} ({{v:pan_lvl_se}}). Run year by year, the slope on the gap was positive in {{v:pan_yr_pos}} of the {{v:pan_yr_n}} years from {{v:pan_yr_first}} with at least ten countries; it was negative in {{v:pan_yr_neg}}. (The downloadable [panel](../../data/who-paid-for-rate-rises/table_panel.csv) and [year-by-year](../../data/who-paid-for-rate-rises/table_yearly.csv) tables use a wider specification, with the variable share and the ECB’s move as further controls, so their slopes differ from those quoted here.)

That is the test in the strip. In October 2026 the gap was {{v:gap_top4_min}} points or more in {{v:gap_top4}}, and negative in {{v:gap_neg_n}} countries ([gaps and margins by country](../../data/who-paid-for-rate-rises/table_test_2027.csv)). If the margin’s change to October 2027 does not rise with the gap, the hypothesis is wrong. In the past that happened in three years of 21; a single year is noisy, so this is a weak test.

**Rival 2: banks with deposits to spare.** Deposit rates rose less where banks had more deposits per euro of loans (correlation {{v:corr_dl_dep}}). But that ratio is a weak measure of competition, and once mortgage type is allowed for it explains nothing measurable about the margin (coefficient {{v:ols_dl_coef}}, standard error {{v:ols_dl_se}}). The test cannot tell either way.

**Rival 3: one country’s savings rules.** France’s household deposit rate fell most in the fixed-rate group during the cuts ({{v:fr_hh_dep_d12}} points), and part of French household savings sits in accounts whose rates are not set by the bank alone. Leaving France out, the fixed-rate group’s household margin still widened {{v:r_hh_out_lo12_fr}} in the cuts.

## Objections and replies

**The margin is not bank profit.** Banks hedge fixed-rate loans with swaps and treat deposits as long-dated funding, which spreads gains and losses over years, so reported net interest income does not move with this margin. That moves money between banks and markets; it does not change what customers paid and received.

**The ECB is raising again.** Rate rises widen margins most where mortgages float, and the year constants do not remove that difference between countries; the 2026 rises therefore work against this prediction, and could make the test fail for reasons unrelated to repricing.

## Limits

- Margins use average rates on stocks and leave out fees, bonds, hedging and costs.
- Groups are small (six and five countries); the cross-country test has at most 18 countries a year, and its result depends on the specification (the starting margin matters more in some).
- Interest on reserves is measured for the deposit facility only.

## Sources

- European Central Bank, MFI interest rate statistics (MIR): A22, A25, A20 (outstanding loans); L21, L23, L22 (deposits); A2C, A2N, A2I (cost of borrowing on new loans); A2A and A2C volumes by fixation (euro area). [data-api.ecb.europa.eu](https://data-api.ecb.europa.eu/)
- European Central Bank, balance sheet items (BSI): stocks of loans and deposits by sector and instrument.
- European Central Bank, risk assessment indicators (RAI: SVLHPHH): variable-rate share of new mortgages.
- European Central Bank, key interest rates (FM: deposit facility rate) and the Eurosystem’s weekly financial statement (ILM: deposit facility, current accounts).
- File list, series codes and fetch dates: [SOURCES.md](../../data/who-paid-for-rate-rises/SOURCES.md).

## Revision history

- 19 December 2026: corrections after an AI recomputation of the page’s figures found none that disagrees with the data: the ECB’s newly announced rise (to {{v:dfr_announced}}% from {{v:dfr_announced_date}}) added; “as much” corrected to “almost as much” (savers {{v:lo_hh_dep_d12}} against borrowers {{v:lo_hh_loan_d12}}); a note that the downloadable panel tables add controls that the quoted regressions do not.
- 18 December 2026: first published.

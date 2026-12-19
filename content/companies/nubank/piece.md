---
title: Nubank: lending more to its own customers, and a fall in Brazilian arrears that came from the books, not the borrowers
short_title: Nubank
topic: Banking
standfirst: Nubank now grows mainly by earning more from each customer, which in practice means lending them more. The Brazilian central bank's bank-by-bank figures seem to show its arrears falling while the market's rose. Almost all of that fall came in one quarter, the same quarter in which about R$11.6bn of Nubank's own book stopped showing in those figures.
summary: A digital bank in Brazil, Mexico and Colombia, with {{v:cust_all}} million customers. Revenue per customer supplies most of its growth. Its Brazilian arrears fell in mid-2026 in one quarter, as balances left the central bank's figures for it; in the other quarters they moved much as the market's did.
description: Nubank (Nu Holdings) from its own reports and Brazilian central-bank data: what it sells, how revenue per customer drives growth, five years of IFRS figures, its share of card credit, quarterly arrears against other Brazilian banks, a test of why they fell in 2026, provisions, and a dated test for 2027.
claim: The mid-2026 fall in Nubank's Brazilian arrears is a change in what the central bank's figures cover, not better lending. In the other quarters its overdue shares moved much as other banks' did.
evidence: In the quarter to June 2026 its overdue card and personal-loan balances fell **R${{v:step_brl}}bn**, while the gap between its group book and the central bank's Brazilian figures jumped **R${{v:gap_jump_total}}bn** (before: at most R${{v:gap_card_prior_max}}bn a quarter in cards).
objection: The gap could be growth in Mexico and Colombia, and tighter lending or renegotiation can cut arrears fast.
reply: A one-quarter jump {{v:gap_jump_ratio}} times the largest earlier quarterly change does not look like steady foreign growth, and renegotiated loans stay on the books. This is inference: the group figures have no country split.
disproof: Nubank's Brazilian-GAAP statements for the half-year to June 2026 showing no sale or transfer of receivables out of its conglomerate in that quarter; or IF.data for September 2027 showing its overdue shares up at least 1 point less than other banks' since September 2026 in both cards and personal loans.
disproof_short: Nubank's Brazilian accounts for June 2026 showing no transfer of receivables; or September 2027 central-bank figures with its arrears rising at least 1 point less than other banks'.
questions: Where does Nubank's growth come from? | Why did Nubank's Brazilian arrears fall in 2026?
status: draft
published: 2026-12-19
run: 51
---

## What it sells and to whom

Nu Holdings, listed in New York and run from São Paulo, owns Nubank, a bank without branches that sells through a phone app. It offers a current account, a credit card, personal loans (unsecured, and secured loans repaid straight from the borrower's pay or pension), insurance and investments. At September 2026 it had {{v:cust_br}} million customers in Brazil, {{v:cust_mx}} million in Mexico and {{v:cust_co}} million in Colombia; the company says the Brazilian figure is {{v:rel_brazil_adults_served_pct}}% of the country's adults. Of all customers, {{v:act_q3_26}} million were active in the month.

Its customers are mostly individuals; small businesses are a minor part. In the third quarter of 2026 it began offering accounts in the United States and a dollar account abroad, which it says will add at most {{v:rel_new_markets_efficiency_bps}} basis points to its efficiency ratio in each of 2026 and 2027.

## How it makes money

Nubank is a lender first. In 2025, under IFRS, interest on credit cards made {{v:mix_creditcard}}% of its revenue and interest on loans {{v:mix_loan}}%; fees (interchange on card spending, late fees and commissions) made {{v:mix_fees}}%, against {{v:fee_share_21}}% in 2021. The remaining {{v:mix_other}}% is mostly interest on the deposits it does not lend, held in government securities and at the central bank. That float roughly pays for the deposits: in Q3 2026 float income was US${{v:float_q3_26}} million against a funding cost of US${{v:funding_q3_26}} million in the management accounts, and, the company says, deposits cost {{v:rel_deposit_cost_pct_of_interbank}}% of the interbank rate, with the Selic (the effective rate, averaged over the month) at {{v:selic_sep26}}% in September.

Its operating costs are low for a bank. In Q3 2026 the company put monthly cost to serve an active customer at US${{v:cts_q3_26}}, against monthly revenue per active customer of US${{v:arpac_q3_26}}, and its efficiency ratio (operating expenses over revenue net of funding, transaction costs and revenue taxes) at {{v:eff_q3_26}}%. Its large cost is credit losses: in the first nine months of 2026 the cost of credit in its management accounts was US${{v:coc_9m26}} million, more than its pre-tax profit on the same basis (US${{v:mebt_9m26}} million).

## Where the growth comes from

{{chart:growth}}

Revenue can grow because there are more customers or because each brings in more. Splitting the change in quarterly revenue, converted to reais so that the exchange rate drops out, shows a shift. In the year to Q3 2023, active customers grew {{v:g_cust_23}} log points and revenue per customer {{v:g_pc_23}}, so revenue per customer supplied {{v:g_share_23}}% of growth. In the year to Q3 2026 the figures were {{v:g_cust_26}} and {{v:g_pc_26}}: {{v:g_share_26}}%, the same as a year earlier ({{v:g_share_25}}%), so the shift has levelled off. Growth per customer has itself slowed, from {{v:g_pc_24}} log points in the year to Q3 2024; its share rose because customer growth slowed faster. Part of it is not lending at all: a higher Selic raises the return on the float for every customer.

With {{v:rel_brazil_adults_served_pct}}% of Brazilian adults signed up, that shift is what one would expect. The rest comes from lending: the gross credit portfolio grew from US${{v:port_q3_25}}bn to US${{v:port_q3_26}}bn in the year to September 2026 ({{v:port_g}}% in dollars, {{v:port_g_brl}}% in reais at the period-end rates), well ahead of active customers ({{v:act_q3_25}} million to {{v:act_q3_26}} million). The question for any lender growing like this is whether the new loans are worse.

## Five years of financials

| US$m, IFRS; balances at period end | FY2021 | FY2022 | FY2023 | FY2024 | FY2025 | 9M2025 | 9M2026 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Revenue | {{v:rev_2021}} | {{v:rev_2022}} | {{v:rev_2023}} | {{v:rev_2024}} | {{v:rev_2025}} | {{v:rev_9m25}} | {{v:rev_9m26}} |
| Pre-tax profit | {{v:pbt_2021}} | {{v:pbt_2022}} | {{v:pbt_2023}} | {{v:pbt_2024}} | {{v:pbt_2025}} | {{v:pbt_9m25}} | {{v:pbt_9m26}} |
| Pre-tax margin, % | {{v:pm_2021}} | {{v:pm_2022}} | {{v:pm_2023}} | {{v:pm_2024}} | {{v:pm_2025}} | {{v:pm_9m25}} | {{v:pm_9m26}} |
| Net income | {{v:ni_2021}} | {{v:ni_2022}} | {{v:ni_2023}} | {{v:ni_2024}} | {{v:ni_2025}} | {{v:ni_9m25}} | {{v:ni_9m26}} |
| Credit book, US$bn | {{v:portb_2021}} | {{v:portb_2022}} | {{v:portb_2023}} | {{v:portb_2024}} | {{v:portb_2025}} | {{v:portb_9m25}} | {{v:portb_9m26}} |
| Deposits, US$bn | {{v:depb_2021}} | {{v:depb_2022}} | {{v:depb_2023}} | {{v:depb_2024}} | {{v:depb_2025}} | {{v:depb_9m25}} | {{v:depb_9m26}} |
| Active customers, m | {{v:actm_2021}} | {{v:actm_2022}} | {{v:actm_2023}} | {{v:actm_2024}} | {{v:actm_2025}} | {{v:actm_9m25}} | {{v:actm_9m26}} |

Revenue rose {{v:rev_x_21_25}} times from 2021 to 2025, by {{v:rev_g25}}% in 2025 alone, and net income by {{v:ni_g25}}%. The pre-tax margin held at about a quarter in 2024 and 2025 but fell to {{v:pm_9m26}}% in the first nine months of 2026 from {{v:pm_9m25}}% a year earlier. All figures are in dollars; most revenue is earned in reais, so a stronger real (an average of {{v:fx_q3_26}} per dollar in Q3 2026 against {{v:fx_q3_25}} a year earlier) flatters growth in dollars. Write-offs and the cost of credit are in the data files.

## Position against competitors

In Brazilian household card credit, Nubank is second only to Itaú: {{v:share_nubank}}% of balances in September 2026, up from {{v:share_nubank_sep25}}% a year earlier, on the central bank's figures for prudential conglomerates. Its card book grew {{v:card_book_g_nubank}}% in the year, against {{v:card_book_g_itaú}}% at Itaú, {{v:card_book_g_bradesco}}% at Bradesco and {{v:card_book_g_others}}% for all other banks. Its closest digital rival in cards, Mercado Pago, grew faster ({{v:card_book_g_mpago}}%) from a book less than a third the size.

The same central-bank report counts, for every bank, the part of each type of household loan overdue 15 days or more, on one definition. Over the year to September 2026 the comparison looks flattering to Nubank.

| September 2025 to 2026 | Card book, R$bn, 2025 | Card book, 2026 | Overdue card, R$bn, 2025 | Overdue card, 2026 | Overdue change | Overdue share, 2026 |
|---|---:|---:|---:|---:|---:|---:|
| Nubank | {{v:card_book_sep25_nubank}} | {{v:card_book_sep26_nubank}} | {{v:card_odbal_sep25_nubank}} | {{v:card_odbal_sep26_nubank}} | {{v:card_od_g_nubank}}% | {{v:card_od_sep26_nubank}}% |
| Itaú | {{v:card_book_sep25_itaú}} | {{v:card_book_sep26_itaú}} | {{v:card_odbal_sep25_itaú}} | {{v:card_odbal_sep26_itaú}} | {{v:card_od_g_itaú}}% | {{v:card_od_sep26_itaú}}% |
| Bradesco | {{v:card_book_sep25_bradesco}} | {{v:card_book_sep26_bradesco}} | {{v:card_odbal_sep25_bradesco}} | {{v:card_odbal_sep26_bradesco}} | {{v:card_od_g_bradesco}}% | {{v:card_od_sep26_bradesco}}% |
| Banco do Brasil | {{v:card_book_sep25_bdobrasil}} | {{v:card_book_sep26_bdobrasil}} | {{v:card_odbal_sep25_bdobrasil}} | {{v:card_odbal_sep26_bdobrasil}} | {{v:card_od_g_bdobrasil}}% | {{v:card_od_sep26_bdobrasil}}% |
| Santander | {{v:card_book_sep25_santander}} | {{v:card_book_sep26_santander}} | {{v:card_odbal_sep25_santander}} | {{v:card_odbal_sep26_santander}} | {{v:card_od_g_santander}}% | {{v:card_od_sep26_santander}}% |
| Mercado Pago | {{v:card_book_sep25_mpago}} | {{v:card_book_sep26_mpago}} | {{v:card_odbal_sep25_mpago}} | {{v:card_odbal_sep26_mpago}} | {{v:card_od_g_mpago}}% | {{v:card_od_sep26_mpago}}% |
| Other banks (all but Nubank) | {{v:card_book_sep25_others}} | {{v:card_book_sep26_others}} | {{v:card_odbal_sep25_others}} | {{v:card_odbal_sep26_others}} | {{v:card_od_g_others}}% | {{v:card_od_sep26_others}}% |

Nubank's overdue card balances fell while its book grew by a fifth; other banks' rose by a third. Of the {{v:n_big}} conglomerates with household card books of R$10bn or more, only Nubank and BMG (whose card book shrank {{v:bmg_book_g}}%) saw overdue card balances fall. Changes are computed from the balances as shown.

## Quarter by quarter

The yearly comparison hides how the fall happened. The central bank's report is quarterly on this basis from March 2025, and the lead chart shows every quarter. Nubank's overdue shares moved in two single-quarter steps. Between March and June 2025 they rose: card {{v:nc_step25}} points (other banks {{v:oc_step25}}), personal loans {{v:np_step25}} (others {{v:op_step25}}). Between March and June 2026 they fell: card {{v:nc_step_pts}} points and personal loans {{v:np_step_pts}}, as overdue card balances fell from R${{v:nc_od_26q1}}bn to R${{v:nc_od_26q2}}bn ({{v:nc_step_od}}%) while the card book went from R${{v:nc_book_26q1}}bn to R${{v:nc_book_26q2}}bn, and overdue personal-loan balances from R${{v:np_od_26q1}}bn to R${{v:np_od_26q2}}bn ({{v:np_step_od}}%).

Outside those two quarters Nubank's shares moved much as other banks' did. From June 2025 to March 2026: card {{v:nc_between}} points (others {{v:oc_between}}), personal loans {{v:np_between}} (others {{v:op_between}}). From June to September 2026: card {{v:nc_after}} (others {{v:oc_after}}), personal loans {{v:np_after}} (others {{v:op_after}}). In personal loans Nubank's overdue share was above other banks' in all {{v:n_q}} quarters, {{v:np_pct_26q3}}% against {{v:op_pct_26q3}}% in September 2026; in cards it was above in {{v:n_above_card}} of {{v:n_q}}, and below only after the June 2026 step.

{{chart:loans}}

## Why the 2026 step looks like accounting

{{chart:gap}}

If Nubank had simply lent better, its overdue balances would have fallen gradually, and its books in the central bank's figures would have kept growing with its own. They did not. Nubank's own group card receivables, converted to reais at the quarter-end rate, exceeded the central bank's figure for its Brazilian card book by R${{v:gap_card_25q1}}bn to R${{v:gap_card_26q1}}bn from March 2025 to March 2026; the gap grew by at most R${{v:gap_card_prior_max}}bn in any quarter, as it would with steady growth in Mexico and Colombia. In the quarter to June 2026 it jumped by R${{v:gap_card_jump}}bn, to R${{v:gap_card_26q2}}bn: the group card book grew {{v:ifrs_card_g_26q2}}% in reais while the central bank's Brazilian figure changed {{v:cb_card_g_26q2}}%. In loans the gap went from R${{v:gap_loan_26q1}}bn to R${{v:gap_loan_26q2}}bn. In the 2025 step, by contrast, the two card books grew together ({{v:ifrs_card_g_25q2}}% and {{v:cb_card_g_25q2}}%).

> **Hypothesis.** In the second quarter of 2026 about R${{v:gap_jump_total}}bn of Nubank's Brazilian card and loan balances, including most of the R${{v:step_brl}}bn that fell out of the overdue figures, left the prudential conglomerate the central bank reports (sold, written off under Brazilian rules, or moved to a vehicle such as a receivables fund that the group still consolidates under IFRS). On that reading the 2026 fall says nothing about the quality of Nubank's lending.

The rival readings fare worse on these figures. Renegotiated loans and loans to better borrowers stay on the books, so neither would open a gap between the two books. Growth in Mexico and Colombia would, but it would have had to run at {{v:gap_jump_ratio}} times its largest earlier quarterly pace for one quarter and then slow again (the card gap grew R${{v:gap_card_26q3_rise}}bn in the next quarter). One figure in the group accounts did move: recoveries on written-off loans roughly doubled, from US${{v:rec_26q1}} million in the first quarter of 2026 to US${{v:rec_26q2}} million in the second, which fits a sale of bad debt, while gross write-offs rose more modestly (US${{v:wo_26q1}} million to US${{v:wo_26q2}} million). The group figures have no country split, so this remains inference.

## What could break it

{{chart:arrears}}

**Credit losses.** The cost of credit in Nubank's management accounts was US${{v:coc_9m26}} million in the first nine months of 2026, {{v:coc_g}}% more than a year earlier (US${{v:coc_9m25}} million), on a portfolio {{v:port_g}}% larger. Its allowance for expected losses rose from US${{v:ecl_25}}bn ({{v:ecl_pct_25}}% of the book) in September 2025 to US${{v:ecl_26}}bn ({{v:ecl_pct_26}}%), about {{v:cov_26}} times its balances 90 days or more overdue in both years. Part of that is the accounting for fast growth, which books expected losses when a loan is made. But management is setting aside more for each dollar lent, which is its own view of where losses are going.

**Its own arrears figure.** The group's ratio of loans 90 days or more overdue rose from {{v:npl90_q3_25}}% in Q3 2025 to {{v:npl90_q3_26}}% in Q3 2026, above its earlier peak of {{v:npl90_max_before}}% in a series that starts in 2020; the 15–90 day ratio rose from {{v:npl15_q3_25}}% to {{v:npl15_q3_26}}%. These figures cover the whole group (Mexico, Colombia and small-business loans too) under IFRS, and they rose in the quarter in which the central bank's Brazilian figures fell. The two cannot be reconciled from published data. In reais at the period-end rate, the group's balances overdue 15 days or more were R${{v:grp_od_brl_25}}bn in September 2025 (US${{v:grp_book_25}}bn × {{v:grp_od_pct_25}}% × {{v:fxe_25}}) and R${{v:grp_od_brl_26}}bn in September 2026 (US${{v:grp_book_26}}bn × {{v:grp_od_pct_26}}% × {{v:fxe_26}}); the central bank's figure for the Brazilian household book alone was R${{v:br_od_25}}bn and R${{v:br_od_26}}bn. A part larger than the whole, as in 2025, means the two count differently.

**Write-offs.** Net write-offs (write-offs less recoveries) were US${{v:nwo_9m26_m}} million in the first nine months of 2026, {{v:nwo_g}}% more than a year earlier, and {{v:nwo_9m26}}% a year of the average book in both periods (against {{v:nwo_fy23}}% in 2023), counting the opening balance in the average.

**Brazil's credit cycle.** Across all Brazilian institutions (central-bank series 21129 and 21114), 90-day card arrears rose from {{v:mkt_card_sep24}}% in September 2024 to {{v:mkt_card_sep25}}% in September 2025 and {{v:mkt_card_sep26}}% in September 2026, with the effective Selic (series 4189) at {{v:selic_sep24}}%, {{v:selic_sep25}}% and {{v:selic_sep26}}% in those months. Arrears on personal loans not linked to payroll rose from {{v:mkt_pers_sep25}}% to {{v:mkt_pers_sep26}}% in the last year alone. A lender whose largest cost is credit losses feels that first.

**Rules and rates.** Card and personal-loan pricing in Brazil is a political subject, and changes in the rules on card interest or payroll lending would fall hardest on the largest unsecured lenders. A lower Selic would cut the return on its float, though also the cost of its deposits.

**New markets.** Mexico and Colombia are growing faster than Brazil and the United States has only just started. The company has limited what the US and global accounts may add to its cost ratio; it gives no such limit for credit losses in new markets.

## The view

Nubank has become one of Brazil's largest consumer lenders, and its growth now depends on lending more to the people it already serves. The central bank's bank-by-bank figures, the one source that puts every Brazilian bank on the same definition, do not show that this lending is safer than the market's. Outside two single-quarter steps its arrears moved much as other banks' did, and the step that makes its 2026 record look good coincides with balances leaving the figures. Its own accounts point the other way from the headline: the cost of credit and the allowance have grown faster than the book, and the group's 90-day ratio is the highest in its series. The test is in its Brazilian accounts for June 2026 and in the central bank's figures for September 2027.

## Sources

- Nu Holdings, Historical Data workbook 3Q26 (IFRS statements, managerial P&L and indicators, operating figures, NPLs, exchange rates), investor-relations Results Center, [investidores.nu](https://www.investidores.nu/financials/results-center/).
- Nu Holdings, Third Quarter 2026 Financial Results, press release of 12 November 2026 (share of Brazilian adults, cost of deposits, efficiency ratio, new markets), same site.
- Nu Holdings, share price history (NYSE: NU), investor-relations "Stock chart and quote" page; market value on the companies index card is the closing price times the weighted average basic share count for the third quarter.
- Banco Central do Brasil, IF.data, report 11 (household credit by type and days overdue), prudential conglomerates, each quarter end from March 2025 to September 2026, [olinda.bcb.gov.br](https://olinda.bcb.gov.br/olinda/servico/IFDATA/versao/v1/odata/).
- Banco Central do Brasil, SGS series 4189 (Selic), 21129 (card arrears) and 21114 (personal-credit arrears), [api.bcb.gov.br](https://api.bcb.gov.br/).
- All files, with addresses and dates: [data/nubank](../../data/nubank/SOURCES.md).

## Revision history

- 19 December 2026: first draft.

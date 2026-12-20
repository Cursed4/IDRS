# Nubank (`nubank`): working notes

Started and published in run 51 (19 December 2026). Company deep dive from the owner's starting list. Published v5 with round-5 corrections (panel 8.10; see `_review/nubank/scores.md`).

## Sources and access (19 December 2026)
- Nu Holdings investor-relations site (www.investidores.nu, MZ platform) serves its documents through `api.mziq.com/mzfilemanager` (list: POST `company/<id>/filter/categories/year/meta`) and `filemanager-cdn.mziq.com`. The "Historical Data" workbook carries every quarter from 2020 Q1; the share price history comes from the site's own quote page (`api.mziq.com/mzstockinfo`).
- sec.gov (20-F) refuses the shell; not tried again. itau.com.br investor pages answered 403; not worked around.
- Banco Central do Brasil: SGS (api.bcb.gov.br) and IF.data OData (olinda.bcb.gov.br) both answer. IF.data report 11 (household credit by type and days overdue) is published for prudential conglomerates (type 1) only from 2025; earlier years are for financial conglomerates (type 2), a different basis, so the page uses September 2025 and 2026 only. The September 2025 file repeats every record three times.
- planalto.gov.br (law texts) did not connect: no statement about the 2023 card-interest law is on the page.

## Data quirks
- The workbook labels the weighted share count "in thousands of shares"; the values are millions (checked against EPS in analyse.py).
- Write-offs and recoveries in the credit-operations sheet are cumulative within each year. The FY2021 "Total write-offs" cell (107.6) is less than the sum of its card and lending rows (131.7); 2021 write-offs are not used.
- Some 2026 cells are printed rounded to whole millions.
- The group's IFRS overdue balances and the central bank's figures for Nubank's Brazilian household book cannot be reconciled: in September 2025 the Brazilian part (R$19.6bn overdue 15+ days) exceeded the group total (R$17.8bn), so the two count differently. The page says so.

## How the claim changed
- v3–v5: the gap between the group's IFRS card book in reais and the central bank's Brazilian figure jumped R$8.3bn in the June 2026 quarter; Nubank's Pillar 3 CR2 (found after round 4) showed problem loans fell R$27.34bn to R$24.05bn in H1 2026 mainly through larger write-offs (R$14.62bn against R$9.61bn), with fewer new problem loans (R$12.92bn against R$15.21bn). SEC1 shows no securitisation of its own loans.
- v1 claimed Nubank's Brazilian card arrears fell while the market's rose (September 2025 to September 2026, IF.data). Round 1 (7.58) showed the "lagged" check was circular and the write-off reply used the wrong basis.
- Run 51 then fetched every quarter from March 2025: the fall came in one quarter (March to June 2026: overdue card balances −24.3%, personal −33.4%, books flat), with no matching rise in IFRS write-offs. v2 claims the opposite of v1: Nubank's Brazilian lending is not getting safer than the market's.

## Open issues for the first improvement
- Unexplained part of the book gap: R$11.6bn (cards and loans) against R$6.4bn of overdue balances that left; candidates: performing loans moved to a consolidated fund (June 2026 IFRS shows US$26.4m of outside fund quotas for the first time), reclassification from households to small businesses (IF.data report 13 would test it), or a sale of overdue loans (recoveries doubled in Q2 2026).
- A fairer benchmark: other banks' Pillar 3 CR2 tables for the same half-years (write-off rates and new problem loans), and the June 2025 CR2 if its units can be repaired (seasonality).
- Other banks without Caixa as the default benchmark (its card coverage moved during 2025).
- What IF.data's 15-day overdue column counts for instalment loans (instalments or whole loans): find the method note.

## Open questions for later rounds or improvements
- Nubank's Q3 2026 presentation (slide "Credit as a superpower") shows Brazil-only card NPL 90+ by income band against S1–S2 banks, from BCB data, as a chart; values are only printed as labels (not used).
- The presentation says headline NPLs are raised by the rising share of interest-earning balances in the portfolio (44% to 58% since Q3 2023). 90+ NPL over IEP computed from the workbook: 11.5% in Q3 2025, 12.1% in Q3 2026.
- IF.data for December 2026 (about March 2027) gives a first interim reading of the test.

## Review scores
See `_review/nubank/scores.md`.

## Site-wide check (run 59, 20 December 2026)
- Newer central-bank months exist for the "credit cycle" paragraph (SGS 21129 card arrears, 21114 personal-loan arrears, 4189 effective Selic): a checker read October 2026 card arrears 10.08%, personal loans 11.48%, Selic 13.65% (not verified here, not on the page). The page works on September quarter-ends, so it stands; refresh these at the next improvement. Investor Day 6-K (8 Dec 2026) has no new results; a US$2.0bn buy-back was announced the same day.

# Nubank (`nubank`): panel scores

Owner's rule (`ops/NOTES-FROM-EGE.md`, 18 December 2026): publish when the five-reviewer average is 8.0 or more, none below 7.0, and the fact-checker finds no figure that disagrees with the data; at most 8 rounds.

## Round 1 (v1, run 51, 19 December 2026)
Tutor 7.4, finance 7.5, economist 7.0, fact-checker 7.8, designer 8.2: **average 7.58**. Blocked: "with the Selic at 14.90% and 13.78% in those Septembers" named September 2024, when the Selic was 10.50% (all four content reviewers).

Main points:
- The "lagged denominator" paragraph compared a lagged 2026 ratio with an unlagged 2025 one (13.3% against 13.6%): it only restates the −2.8% change (all five).
- The reply to the objection used group IFRS write-offs against the current book to answer an objection about Brazilian regulatory write-offs; against the year-earlier book the rate rose 13.4% to 14.4% (economist); with the opening balance in the average, 10.4% in both years (finance).
- Missing provisioning: managerial cost of credit +69% in 9M26 on a book +37%; allowance 15.4% to 17.0% of the book (finance, economist).
- Compare with the market excluding Nubank (overdue +34.6% on books +12.5%); Caixa's book changes who is counted; BMG's book shrank.
- The cushion mixed bases (87% managerial, 67% IFRS).
- Five-year table too thin; growth chart should show the shares; mix chart highlights the wrong bar; phone tables overflow; "highest since 2020" should be "highest in a series that starts in 2020"; SOURCES.md missing two files; "Op. margin" is pre-tax; market value uses the weighted share count.
- Untested rival: a fall from a bad year (needs earlier data on the same basis; report 11 for prudential conglomerates starts in 2025).

After the round, run 51 fetched IF.data for every quarter from March 2025: Nubank's overdue card balances fell from R$15.77bn (March 2026) to R$11.94bn (June 2026) in one quarter with the book flat, which supports the economist's write-off reading. v2 rewrites the claim around it.

## Round 2 (v2, run 51)
Tutor 7.6, finance 7.6, economist 7.2, fact-checker 8.0, designer 8.2: **average 7.72**. Blocked: "15 conglomerates with card books of R$10bn or more" for 14 (the script counted the "Other banks" aggregate; all five found it); also "−0.2%" for a card-book change of −0.10% whose balances the page did not show, and a stale source line under the personal-loan chart.

Main points:
- The rise before March 2026 was also mostly one quarter (March to June 2025: card +1.6 points, personal +2.2); between and after the steps Nubank's shares rose no faster than other banks' (economist: excluding both step quarters, card +0.65 v +1.49, personal +1.16 v +1.66). The claim treated the two steps differently.
- Finance and economist: the IFRS group card book in reais and the central bank's Brazilian card book grew together for four quarters, then split in Q2 2026 (IFRS +6.4%, central bank −0.1%); the gap is larger than the fall in overdue balances and favours balances leaving the prudential conglomerate over better lending. Recoveries doubled in Q2 2026 (US$156m to US$309m).
- The write-off reply compared a flow with a stock and could not rule out a write-off under Brazilian rules.
- Growth share flat in the last two years (56.6, 56.5); portfolio growth should be quoted in reais (33%); Selic series is the effective rate.
- Design: label quarters, shorter personal-loan title, phone tables.

## Round 3 (v3, run 51)
Tutor 8.1, finance 7.6, economist 7.4, fact-checker 8.2, designer 7.8: **average 7.82**. Blocked (fact-checker): the strip's "5.2 times the largest earlier quarterly change" sat beside the R$11.6bn total (11.6/1.6 = 7.3; 5.2 is the card gap only); "R$7.6bn to R$9.9bn" for a gap whose range was R$6.8bn to R$9.9bn; "a higher Selic raises the return on the float" in a year when the Selic fell.

Main points:
- Headline and claim stated the hypothesis as fact; hedge them.
- Outside the two steps Nubank's shares rose less than other banks' (card 0.7 v 1.4, personal 1.1 v 1.7): say so.
- The decisive documents may already be public (Brazilian-GAAP and IFRS statements for June 2026); the second disproof leg tested future lending, not the 2026 step.
- Spell out the mechanism (loans written off under IFRS but still carried under Brazilian rules, then sold or written off); cost of credit fell in Q2 2026; report 1 credit rose 3.3%; Mexico and Colombia customer adds were normal.
- The IFRS pre-tax margin fall reflects a lower tax charge (net margin rose; management pre-tax margin flat).
- Design: shorter headline, dek and strip; phone tables; gap-chart annotation; "Q3" in the growth labels.

v4: Run 51 read Nubank's IFRS statements for June 2026: the group consolidates investment funds, shows for the first time obligations for outside holders' fund quotas (US$26.4m; nil at end-2025), and holds the senior quota of a credit-rights fund (FIDC). Recorded in `raw_nu_documents.csv`. The Brazilian-GAAP statements of Nu Pagamentos and Nu Financeira were not found this run; the disproof test now names them.

## Round 4 (v4, run 51)
Tutor 8.1, finance 7.6, economist 7.4, fact-checker 8.6, designer 8.1: **average 7.96**. Blocked (fact-checker, designer, tutor, finance): three point changes computed from quarterly shares the page did not print (card step 1.5 against 1.58 in the file; others 1.4 against 1.49; personal 1.1 against 1.16); "6.7%" for a 6.6% growth rate; SOURCES.md called `raw_ifdata_summary.csv` unused while the page quoted it.

Main points:
- The standfirst stated the R$11.6bn gap as book that "dropped out"; only R$6.4bn of overdue balances left.
- Dropping both step quarters to find "better-than-market lending" is selection; dropping only the 2026 step, Nubank is level in cards and worse in personal loans; denominator growth also flatters Nubank.
- Report 1's credit figure is not gross total credit (smaller than the household book); the sentence proved nothing.
- Caixa's card book changed coverage; exclude or footnote.
- Allowance stayed at 2.3 times 90-day balances: the rise reflects more bad loans, not a gloomier view per loan.
- Read the Brazilian disclosures now. Run 51 found Nubank's Pillar 3 annexes: problem loans R$27.3bn → R$24.0bn in H1 2026 with write-offs R$14.6bn (H2 2025: R$9.6bn) and new problem loans R$12.9bn (H2 2025: R$15.2bn); no securitisation of its own loans. v5 is built on this.

## Round 5 (v5, run 51): met the bar, published
Tutor 8.3, finance 8.0, economist 7.3, fact-checker 8.7, designer 8.2: **average 8.10**, none below 7.0. The fact-checker recomputed about 70 figures and found **no figure that disagrees with the data** and no sentence a reader cannot redo from the page. Other reviewers noted rounding-level points: a CR2 row whose one-decimal components summed to 27.4 against the published 27.3 (designer), a 6.6% growth rate that the CSV's rounded books give as 6.7% (tutor), both from figures that match the source.

Published v5 with round-5 corrections only (in `_review/nubank/v6-published/`): CR2 table shown in the published R$ thousand, transposed, with "ceased to be problem loans" and the other-adjustments row; "larger write-offs" for "faster", with the rate and stock split every content reviewer computed (43.2% to 53.5% of the opening stock; R$2.81bn rate, R$2.20bn stock); the group's IFRS write-offs in reais beside the Brazilian ones (9.4 against 9.6; 12.0 against 14.6), replacing "leaving the IFRS books untouched"; the disproof test restated on the write-off rate; the Selic sentence put on the right years; what IF.data's 15-day column measures; seasonality and a loan sale named as limits and rivals; the Caixa effect on the quarterly benchmark quoted (0.4 and 2.0 without Caixa); the management accounts' tax rate; chart titles that stand alone; the Nu Global date added to the documents file; SOURCES.md corrections.

# Notes: dollar-and-em-currencies

**Question.** When the dollar strengthens, why do emerging-market currencies fall together? Is it the dollar (the shared denominator) or something the currencies share besides?

**Stage.** 4, published 2026-12-16, substantially revised 2026-12-17 (run 7).

## What changed my mind in the revision
- First version: the dollar (against euro, yen, pound) is the smaller part; the rest is "an emerging-market factor of their own".
- The broader yardstick I had listed as an open issue (the Fed's advanced-economy index) gives 56%, not 32%. Most of that gain is the Canadian and Australian dollars. The Australian dollar ALONE removes 73% of the shared movement.
- So the leftover factor is not emerging-market-specific. Hypothesis rewritten ("second line": currencies bought when investors are confident). The literature already has this as dollar + carry/slope factors (Lustig, Roussanov, Verdelhan 2011; Verdelhan 2018), now cited.
- My first reading of "since 2020" (second factor "all but gone", from a simple correlation of 0.13) was wrong. Both reviewers showed the Australian dollar's rate has become negatively correlated with the dollar's move (yen), which hides the link: partial correlation 0.69, and it still adds 20 points of shared movement. Now reported as increments (51 before 2020, 21 since).
- My interest-rate-gap explanation for Asia failed its own test and is reported as "not settled" (the sign depends on whether the yen is in the control).
- The first version's disproof test is already met by the latest five years (62%, 0.19). The claim is now dated to 2006 to 2026 and the forward test is on the second factor (Australian dollar adding fewer than 15 points in 2027 to 2031).

## Review scores
- First version (16 Dec): round 1 tutor 7, FX professional 7; round 2 tutor 8, FX 8.
- Revision (17 Dec): round 1 tutor 6, FX professional 6. Every figure reproduced; both found the simple-versus-partial error; the FX reviewer showed the rate-gap hypothesis failed on the piece's own data; the tutor supplied the one-factor ratio test.
- Round 2: tutor 7, FX professional 8. Remaining fixes applied after scoring: claim and standfirst dated; disproof test split and threshold raised from 10 to 15; yield test restated as not settled (no control +1.71, euro control +0.04, three-majors control -0.92); the second factor shrank for the real and rand too (46 to 23 points); yen-free ratio test (0.45, range 0.12 to 0.96); literature cited. Published after two rounds, as the rule allows. No third review was run on the final text: the next improvement run should start with one.
- Reviewers' independent recomputations matched every quoted figure in both rounds (about 25 figures each round), including the bootstrap ranges to within a point or two.

## Open issues (for a future improvement run)
1. Start with a fresh review of the final text (none was run after the round-2 fixes).
2. The disproof test needs data to 2031; meanwhile re-run each year. Watch the rolling increment (chart_rolling.csv: gap between the two columns); it was 12 in the window to March 2025 and 20 in the latest.
3. Why do the Asian currencies now move with the yen (correlation 0.07 before 2020, 0.69 since)? Needs policy-rate or short-rate series by country (BIS policy rates, or OECD/IMF short rates) to build actual rate gaps. Possible separate piece.
4. What is the second factor? Candidates not separated: risk appetite, commodity prices, China's cycle. A China proxy (renminbi EXCHUS is in G.5; Chinese activity data) could be tried. Reviewer: a principal-components run on 16 dollar rates gives a first factor of 53% and a second of 10% (yen and franc against real, rand, Australian dollar).
5. Monthly averages overstate t statistics (lag-1 autocorrelation of the basket 0.37). Month-end or daily rates (FRED DEX... daily series) would be cleaner; daily files are long but direct download now works.
6. Extend the sample when the IMF commodity index (PALLFNFINDEXM) has November 2026 onwards: run fetch.py, change END in analyse.py, check the month names in the text.
7. Still no lira, rupiah or renminbi. ECB reference rates (data-api.ecb.europa.eu, reachable) give euro crosses from which dollar rates can be derived.
8. Word count is at the limit (about 2,490 before Sources). Any addition needs a cut.
9. From the site-wide check of 17 December 2026 (run 10). An independent fact-checker recomputed about 90 figures from the raw files with its own code (numpy least squares and a covariance-matrix method) and found **no mismatch**; all five charts' plotted data equal the chart files. Its wording points, for the next revision (which goes through the five-reviewer panel):
   - The argument strip is 328 words; the panels' budget is 150 and the approved design shows about 75. Three paragraphs are over 120 words (122, 137, 139). `python build.py --check` now prints both as notes. Cut the strip to the claim, two or three numbers, the objection with a one-line reply, and the forward test; the history of the first version's test belongs in the body.
   - The groups chart title says the real and rand are "still 15%"; the chart shows 13% then 15%. Say "only 15%".
   - "The euro's 32%" (the euro alone explains 32.35% of the basket's variance) sits near the headline 32% (shared movement removed), a different quantity. Reword so the two cannot be confused.
   - The rolling chart's screen-reader description names September 2016 and August 2026 as the low and high; at one more decimal they are October 2016 and September 2026 (the chart file is rounded to whole per cent, so the months tie). Either store one decimal in `chart_rolling.csv` or leave as is.
   - The rail says "All 11 files": that counts the datasets listed for the piece, not the 37 CSV files in the folder (26 are raw series, listed in SOURCES.md).

## Hard-coded in the text (check if data are refreshed)
- "from 2011" for the emerging-market volatility index; "21 pairs"; "14 series"; thresholds 0.20 and 15; the crisis windows September 2008 to June 2009 and February to June 2020; "five of its seven members are Asian".

## Site-wide check, 18 December 2026 (run 28)
- A fresh fact-checker recomputed about 90 figures with its own code (score 9.5) and found no mismatch; four raw series were identical to live FRED downloads.
- For the next revision: "the Canadian dollar has 26% of the weight" rests on the 2024 trade weights, which the Federal Reserve carries forward into its 2025 and 2026 columns of `raw_H10_weights.csv`; say "on 2024 trade weights". "A third to just under half" starts from 32%: say "about a third". The second factor "still present" and "since 2020 more than half" are dated claims to re-check when the series are refreshed.

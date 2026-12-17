# Current state

**The site is live** at https://cursed4.github.io/IDRS/ with two published analyses. The dollar piece was substantially revised on 2026-12-17 (run 7) and leads the home page.

## In progress
Nothing. No piece is part-way through.

## Exact next step
1. Check direct data access still works: `curl -sS -m 30 -o /dev/null -w "%{http_code}\n" "https://fred.stlouisfed.org/graph/fredgraph.csv?id=GS2"`. It returned 200 on 2026-12-17 (run 7) for FRED, World Bank, ECB, Eurostat, FAO and Google Fonts. If it is refused again, fall back to the search-then-read route in ops/lessons.md.
2. Job choice (section 2 rule 4): two new pieces for every improvement. Run 7 was the improvement. **Run 8: a new piece, and it should be a company deep dive** (two analyses published, no company). ASML is first in the queue: fetch its annual reports from asml.com (the host answered on 2026-12-17; sec.gov refused with 403, do not work around it). Every figure from the company's own reports, labelled with fiscal year and currency. Market value needs a dated primary source; if none can be had for free, say so on the card rather than guess. **Run 9: a new analysis**, "Is the world really trading less, or only trading fewer goods?" (World Bank API now reachable: NE.TRD.GNFS.ZS and the goods and services splits). **Run 10: site-wide check** (section 8).
3. Next improvement run (run 11 or later): the food piece. Its notes.md, issue 1, lists the steps: write a fetch.py, re-download every series at the current vintage, re-run, replace the method paragraph about transcription, add a revision line. Also start the dollar piece's next visit with a fresh review (its notes.md, issue 1).
4. In 2027, run the disproof tests: food piece (its notes.md, issue 4) and the dollar piece's rolling increment (its notes.md, issue 2).

## Run counter
Runs so far: 7 (setup; two blocked; first analysis; one network test; second analysis; dollar piece revised). Published pieces: 2 (2 analyses, 0 companies). Site-wide check is due on run 10.

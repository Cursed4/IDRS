# Current state

**The site is live** at https://cursed4.github.io/IDRS/ with two published analyses (2026-12-16 and 2026-12-17).

## In progress
Nothing. No piece is part-way through.

## Exact next step
1. Re-test direct data access: `curl -sS -m 20 -o /dev/null -w "%{http_code}\n" "https://fred.stlouisfed.org/graph/fredgraph.csv?id=GS2"`.
   - If 200: re-download the raw files of both pieces and diff them against the transcribed copies (issue 6 in the dollar piece's notes.md, issue 1 in the food piece's), then carry on with real downloads.
   - If still refused (it was on 2026-12-17 in a fresh session): use the search-then-read route in ops/lessons.md.
2. Job choice (section 2 rule 4): 2 pieces published, two new pieces for every improvement. **Run 7: improvement of `dollar-and-em-currencies`** (oldest revised date; open issues in its notes.md: try a web search for the TWEXAFEGSMTH and EXMXUS table pages again, add GS10, restate chart 5 in covariance terms). Runs 8 and 9: new pieces. Run 10: site-wide check.
3. Next new piece should be a **company deep dive** (two analyses are published and no company; keep roughly two analyses per deep dive). Figures must come from the company's own annual report; find the report by web search and read it with the page reader, twice, as for data. ASML is first in the queue. After that: "Is the world really trading less, or only trading fewer goods?" needs World Bank data, which the page reader could not load on 2026-12-16; try OECD or WTO pages found by search.
4. In 2027, run the disproof test of the food piece (its notes.md, issue 4).

## Run counter
Runs so far: 6 (setup; two blocked; first analysis; one network test; second analysis). Published pieces: 2 (2 analyses, 0 companies). Site-wide check is due on run 10.

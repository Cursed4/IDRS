# Current state

**Setup is finished. The site is live** at https://cursed4.github.io/IDRS/ with one published analysis (2026-12-16). The holding page has been replaced.

## In progress
Nothing. No piece is part-way through.

## Exact next step
1. Re-test direct data access: `curl -sS -m 20 -o /dev/null -w "%{http_code}\n" "https://fred.stlouisfed.org/graph/fredgraph.csv?id=GS2"`.
   - If 200: (a) re-download the 14 raw files of `dollar-and-em-currencies` and diff them against the transcribed copies (notes.md issue 6); (b) then start the next new piece with real downloads.
   - If still refused: use the search-then-read route in ops/lessons.md ("Getting data when the shell is blocked").
2. Job choice (section 2 rule 4): 1 piece published, so two new pieces for every improvement. Runs 5 and 6: new pieces. Run 7: improvement of `dollar-and-em-currencies` (open issues in its notes.md).
3. Suggested next new piece: "Why did food prices stay high after energy prices fell?" (IMF food and energy price indices are monthly series on FRED; find their Table Data pages by web search). After that a company deep dive (keep roughly two analyses per deep dive).

## Run counter
Runs so far: 5 (setup; two blocked; first analysis published; one network test, still refused in the old session). Published pieces: 1 (1 analysis, 0 companies). Site-wide check is due on run 10.

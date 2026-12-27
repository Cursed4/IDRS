# How a piece is stored

```
content/analyses/<slug>/piece.md      front matter + text
content/analyses/<slug>/charts.json   charts, sparkline, dataset list
content/analyses/<slug>/values.json   numbers for the text, WRITTEN BY analysis/<slug>/ script
content/analyses/<slug>/notes.md      working notes, open issues, review scores
content/companies/<slug>/company.json card figures (companies only), written by the analysis script
docs/data/<slug>/*.csv, SOURCES.md    raw and derived data, downloadable
analysis/<slug>/*.py                  script: raw CSV -> chart CSV, values.json (and company.json)
```

## piece.md front matter (one `key: value` per line, between `---` lines)

Required: `title`, `topic` (one or two words, e.g. Trade), `standfirst`, `summary` (one sentence for list rows and cards),
`claim`, `evidence`, `objection`, `reply`, `disproof`, `status` (`draft` or `published`), `published` (YYYY-MM-DD).
Optional: `run` (the run number; breaks ties between pieces published or revised on the same day), `revised` (YYYY-MM-DD), `revised_note` (few words, shown in "Recently revised"), `short_title` (companies: the name),
`disproof_short` (for the home row), `description` (meta description), `questions` (two example questions separated by ` | `).
Required before publishing (key findings box, run 68): `headline_number` (e.g. `+{{v:sp_main}}%`), `headline_label` (one line saying what the number is, with period and unit), `findings` (exactly three one-sentence findings separated by ` | `), `confidence` (`high`, `medium` or `low`), `confidence_reason` (one line). `build.py --check` fails for a published piece without them.

Any value and the body may contain `{{v:key}}`, replaced from values.json. `**bold**` works in the argument fields.

## Body

Markdown subset: `## Heading`, `### Heading`, paragraphs, `- ` and `1. ` lists, pipe tables (use `---:` to right-align numbers),
links, `**bold**`, `*italic*`, `` `code` ``, `> ` for a marked hypothesis paragraph, and `{{chart:id}}` alone on a line.
The lead chart is shown above the argument strip automatically; do not repeat it in the body.
Analyses use these `##` sections: The short answer, Background, Data and method, Findings, The argument, Objections and replies, Limits, Sources, Revision history.
Companies: What it sells and to whom, How it makes money, Five years of financials, Position against competitors, What could break it, The view, Sources, Revision history.

## charts.json

```json
{
  "lead": "main",
  "charts": [{
    "id": "main", "type": "line",            // or "bar"
    "title": "States the finding, may use {{v:key}}",
    "sub": "Units, base and period.",
    "source": "World Bank, World Development Indicators (series codes). Fetched 16 Dec 2026.",
    "alt": "One sentence for screen readers; key numbers are appended automatically.",
    "xm": "short",                             // optional: column with shorter bar labels for phones
    "file": "chart_main.csv", "x": "year",   // x: YYYY, YYYY-MM, YYYY-MM-DD or YYYY-Qn for lines; any labels for bars
    "series": [{"col": "goods", "name": "Goods"}, {"col": "services", "name": "Services"}],
    "yfmt": {"dec": 1, "suffix": "%", "prefix": "", "plus": false},
    "ybase": 100,                              // optional emphasised gridline
    "bands": [{"from": "2008", "to": "2009", "figLabel": "goods", "fig": "{{v:fall}}", "label": "services +1.0%"}]
  }],
  "spark": {"file": "chart_main.csv", "x": "year", "col": "services", "name": "Services trade, % of world GDP", "fmt": {"dec": 1, "suffix": "%"}},
  "datasets": [{"file": "chart_main.csv", "label": "Trade shares, annual", "note": "1970 to 2024, CSV"}]
}
```
(JSON does not allow comments; they are here for explanation only.)
Up to three line series: 1 dark brown solid with square marker, 2 deep blue solid with circle, 3 dashed with diamond. Bars: one or two series.

## company.json

```json
{
  "sector": "Chip equipment, Netherlands",
  "stats": [{"label": "Revenue", "value": "€31bn", "note": "+14% y/y"}, {"label": "Net income", "...": ""},
            {"label": "Op. margin", "...": ""}, {"label": "Market value", "value": "€290bn", "note": "at 11 Dec 2026"}],
  "revenue": {"labels": ["FY21", "FY25"], "values": [five numbers], "range": "€14bn to €31bn"},
  "mix": [{"name": "systems", "pct": 62}, {"name": "service", "pct": 24}, {"name": "other", "pct": 14}]
}
```
The example figures above are from the design reference and are invented. Never publish them.

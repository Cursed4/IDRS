# Analysis scripts

One folder per piece (`analysis/<slug>/`). Each script reads the raw CSV files in `docs/data/<slug>/` and writes the chart CSVs there, plus `values.json` (and `company.json` for companies) in the piece folder under `content/`. Every figure on the site comes from these scripts. See `ops/piece-format.md`.

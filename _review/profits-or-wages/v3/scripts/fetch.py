#!/usr/bin/env python3
"""Download the raw series for "Did profits or wages drive euro-area inflation?"

Writes, in docs/data/profits-or-wages/ (Eurostat SDMX-CSV, trimmed to: unit, s_adj, nace_r2, na_item, geo, period, value):
  raw_eurostat_namq_10_gdp.csv    GDP and main components, quarterly, seasonally and calendar adjusted (SCA),
                                  current prices (CP_MEUR) and chain-linked volumes, reference year 2020 (CLV20_MEUR):
                                  B1GQ GDP; D1 compensation of employees; B2A3G gross operating surplus and mixed income;
                                  D2X3 taxes less subsidies on production and imports; P3 final consumption expenditure;
                                  P31_S14_S15 household and NPISH final consumption; P6 exports; P7 imports.
                                  Euro area (EA20) and Germany, France, Italy, Spain, the Netherlands. 1999 Q1 onwards.
  raw_eurostat_namq_10_a10.csv    Gross value added (B1G) and compensation of employees (D1) by industry (NACE A10 and C),
                                  CP_MEUR and CLV20_MEUR, SCA, euro area (EA20).
  raw_eurostat_namq_10_a10_e.csv  Employment, domestic concept (EMP_DC all employed, SAL_DC employees), thousands of
                                  persons (THS_PER) and thousands of hours worked (THS_HW), SCA, by industry, euro area.
  raw_eurostat_nama_10_a64.csv    Annual national accounts by industry (NACE A64 and its aggregates), current prices
                                  (CP_MEUR): P1 output, P2 intermediate consumption, B1G gross value added, D1 compensation
                                  of employees, D29X39 other taxes less other subsidies on production. EA20, DE, FR, IT,
                                  ES, NL, 1999 onwards.
  raw_eurostat_nama_10_a64_net.csv  The same table: B2A3N, net operating surplus and mixed income (after consumption of
                                  fixed capital), current prices, same countries.
  raw_eurostat_nama_10_a64_e.csv  Annual employment by industry, thousands of persons: EMP_DC all employed and SAL_DC
                                  employees, domestic concept, same countries.

Python standard library and curl. Run from the repository root:  python analysis/profits-or-wages/fetch.py
"""
import csv, io, os, subprocess, time

SLUG = "profits-or-wages"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
BASE = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
NACE = "TOTAL+A+B-E+C+F+G-I+J+K+L+M_N+O-Q+R-U"
CALLS = [
    ("raw_eurostat_namq_10_gdp.csv",
     "namq_10_gdp/Q.CP_MEUR+CLV20_MEUR.SCA.B1GQ+D1+B2A3G+D2X3+P3+P31_S14_S15+P6+P7.EA20+DE+FR+IT+ES+NL"),
    ("raw_eurostat_namq_10_a10.csv", "namq_10_a10/Q.CP_MEUR+CLV20_MEUR.SCA." + NACE + ".B1G+D1.EA20"),
    ("raw_eurostat_namq_10_a10_e.csv", "namq_10_a10_e/Q.THS_PER+THS_HW." + NACE + ".SCA.EMP_DC+SAL_DC.EA20"),
    ("raw_eurostat_nama_10_a64.csv", "nama_10_a64/A.CP_MEUR..P1+P2+B1G+D1+D29X39.EA20+DE+FR+IT+ES+NL"),
    ("raw_eurostat_nama_10_a64_net.csv", "nama_10_a64/A.CP_MEUR..B2A3N.EA20+DE+FR+IT+ES+NL"),
    ("raw_eurostat_nama_10_a64_e.csv", "nama_10_a64_e/A.THS_PER..EMP_DC+SAL_DC.EA20+DE+FR+IT+ES+NL"),
]
KEEP = ["unit", "s_adj", "nace_r2", "na_item", "geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG"]


def get(url):
    for i in range(4):
        r = subprocess.run(["curl", "-s", "-f", "-m", "120", url], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.startswith("DATAFLOW"):
            return r.stdout
        time.sleep(5 * (i + 1))
    raise SystemExit("failed: " + url)


def main():
    os.makedirs(DATA, exist_ok=True)
    for name, path in CALLS:
        start = "1999-Q1" if path.startswith("namq") else "1999"
        url = BASE + path + "?format=SDMX-CSV&startPeriod=" + start
        rows = list(csv.DictReader(io.StringIO(get(url))))
        with open(os.path.join(DATA, name), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["unit", "s_adj", "nace_r2", "na_item", "geo", "period", "value", "flag"])
            for r in rows:
                if r["OBS_VALUE"] == "":
                    continue
                w.writerow([r.get(k, "") for k in KEEP])
        print(name, len(rows), "rows; last update", rows[0]["LAST UPDATE"] if rows else "-")


if __name__ == "__main__":
    main()

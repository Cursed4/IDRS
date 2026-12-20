#!/usr/bin/env python3
"""Download the raw series for "Do countries with variable-rate mortgages feel rate rises faster?"

Writes, in docs/data/variable-rate-mortgages/ (long format: series, country, period, value):
  raw_ecb_mir_rates.csv     ECB MFI interest rate statistics (MIR), monthly, from January 2003:
                            rate on outstanding loans to households for house purchase (A22, outstanding)
                            and on new loans for house purchase (A2C, new business), per cent a year
  raw_ecb_variable_share.csv  ECB risk assessment indicators (RAI, SVLHPHH): share of variable-rate loans
                            (floating or fixed for up to one year) in new loans for house purchase, per cent, monthly
  raw_ecb_housing_loans.csv ECB balance sheet items (BSI): loans for house purchase to households, stock in
                            EUR millions and annual growth rate (adjusted for reclassifications), monthly
  raw_ecb_dfr.csv           ECB deposit facility rate, the dates on which it changed (dataset FM, daily)
  raw_bis_dsr.csv           BIS debt service ratios, households and NPISHs, quarterly, per cent of income
  raw_eurostat_hpi.csv      Eurostat prc_hpi_q: house price index, all dwellings, 2015 = 100, quarterly
  raw_eurostat_consumption.csv  Eurostat namq_10_fcs: household final consumption expenditure (P31_S14), chain-linked
                            volumes (2010 EUR millions), seasonally and calendar adjusted, quarterly, from 2015
  raw_eurostat_hicp.csv     Eurostat prc_hicp_minr: harmonised consumer prices, all items (ECOICOP 2), 2025 = 100, monthly
  raw_eurostat_gdp.csv      Eurostat namq_10_gdp: GDP (B1GQ), chain-linked volumes (2010 EUR millions), seasonally and
                            calendar adjusted, quarterly, from 2005 (added in the first revision; `--gdp` fetches it alone)
  raw_ecb_euribor.csv       ECB FM: Euribor 6-month and 12-month, monthly averages, % (first revision; `--euribor`)

Python standard library and curl. Run from the repository root:

    python analysis/variable-rate-mortgages/fetch.py

Then record the fetch date in docs/data/variable-rate-mortgages/SOURCES.md and run analyse.py.
"""
import csv
import io
import json
import os
import subprocess
import time

SLUG = "variable-rate-mortgages"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)

# The 19 countries that used the euro throughout the 2022-23 rate rises, plus Croatia (euro from 2023,
# kept in the files, left out of the comparison) and the euro area aggregate.
EA19 = ["AT", "BE", "CY", "DE", "EE", "ES", "FI", "FR", "GR", "IE", "IT", "LT", "LU", "LV", "MT",
        "NL", "PT", "SI", "SK"]
ECB_CC = "+".join(EA19 + ["HR", "U2"])
ECB = "https://data-api.ecb.europa.eu/service/data/{flow}/{key}?format=csvdata&startPeriod={start}"
ECB_SERIES = [
    # (file, label, flow, key)
    ("raw_ecb_mir_rates.csv", "rate_outstanding", "MIR", "M.{cc}.B.A22.A.R.A.2250.EUR.O"),
    ("raw_ecb_mir_rates.csv", "rate_new", "MIR", "M.{cc}.B.A2C.A.R.A.2250.EUR.N"),
    ("raw_ecb_variable_share.csv", "variable_share_new", "RAI", "M.{cc}.SVLHPHH.EUR.MIR.Z"),
    ("raw_ecb_housing_loans.csv", "stock_eur_m", "BSI", "M.{cc}.N.A.A22.A.1.U2.2250.Z01.E"),
    ("raw_ecb_housing_loans.csv", "growth_yoy_pct", "BSI", "M.{cc}.N.A.A22.A.I.U2.2250.Z01.A"),
]
DFR = "https://data-api.ecb.europa.eu/service/data/FM/D.U2.EUR.4F.KR.DFR.LEV?format=csvdata&startPeriod=1999-01-01"
BIS = "https://stats.bis.org/api/v2/data/dataflow/BIS/WS_DSR/1.0/Q.{cc}.H?format=csv&startPeriod=1999"
BIS_CC = ["BE", "DE", "ES", "FI", "FR", "IT", "NL", "PT"]
ESTAT = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/{ds}?format=JSON&lang=EN{q}"
ESTAT_GEO = "".join("&geo=" + c for c in EA19 + ["HR", "EA20"])


def get(url, tries=4):
    for i in range(tries):
        out = subprocess.run(["curl", "-s", "-m", "180", "-f", url], capture_output=True)
        if out.returncode == 0 and out.stdout:
            return out.stdout.decode("utf-8")
        time.sleep(3 * (i + 1))
    raise SystemExit("could not fetch " + url)


def write(name, rows):
    rows.sort(key=lambda r: (r[0], r[1], r[2]))
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["series", "country", "period", "value"])
        w.writerows(rows)
    print(name, len(rows), "rows")


def ecb():
    files = {}
    for fname, label, flow, key in ECB_SERIES:
        body = get(ECB.format(flow=flow, key=key.format(cc=ECB_CC), start="2003-01"))
        n = 0
        for r in csv.DictReader(io.StringIO(body)):
            if r["OBS_VALUE"] in ("", "NaN"):
                continue
            files.setdefault(fname, []).append([label, r["REF_AREA"], r["TIME_PERIOD"], r["OBS_VALUE"]])
            n += 1
        print(label, n)
    for fname, rows in files.items():
        write(fname, rows)
    rows, last = [], None
    for r in sorted(csv.DictReader(io.StringIO(get(DFR))), key=lambda r: r["TIME_PERIOD"]):
        if r["OBS_VALUE"] != last:          # keep the dates on which the rate changed
            rows.append(["deposit_facility_rate", "U2", r["TIME_PERIOD"], r["OBS_VALUE"]])
            last = r["OBS_VALUE"]
    write("raw_ecb_dfr.csv", rows)


def bis():
    rows = []
    for cc in BIS_CC:
        for r in csv.DictReader(io.StringIO(get(BIS.format(cc=cc)))):
            if r["OBS_VALUE"] not in ("", "NaN"):
                rows.append(["dsr_households", r["BORROWERS_CTY"], r["TIME_PERIOD"], r["OBS_VALUE"]])
    write("raw_bis_dsr.csv", rows)


def jsonstat_rows(d):
    ids, size = d["id"], d["size"]
    codes = []
    for dim in ids:
        idx = d["dimension"][dim]["category"]["index"]
        codes.append(sorted(idx, key=idx.get))
    out = []
    for k, v in d["value"].items():
        k = int(k)
        pos = []
        for n in reversed(size):
            pos.append(k % n)
            k //= n
        pos.reverse()
        out.append({dim: codes[i][pos[i]] for i, dim in enumerate(ids)} | {"value": v})
    return out


def eurostat():
    d = json.loads(get(ESTAT.format(ds="prc_hpi_q", q="&purchase=TOTAL&unit=I15_Q&sinceTimePeriod=2005-Q1" + ESTAT_GEO)))
    rows = [["hpi_2015_100", r["geo"], r["time"], r["value"]] for r in jsonstat_rows(d)]
    write("raw_eurostat_hpi.csv", rows)
    d = json.loads(get(ESTAT.format(ds="prc_hicp_minr", q="&coicop18=TOTAL&unit=I25&sinceTimePeriod=2005-01" + ESTAT_GEO)))
    rows = [["hicp_2025_100", r["geo"], r["time"], r["value"]] for r in jsonstat_rows(d)]
    write("raw_eurostat_hicp.csv", rows)
    d = json.loads(get(ESTAT.format(ds="namq_10_fcs", q="&na_item=P31_S14&unit=CLV10_MEUR&s_adj=SCA&sinceTimePeriod=2015-Q1" + ESTAT_GEO)))
    rows = [["hh_consumption_clv10_meur", r["geo"], r["time"], r["value"]] for r in jsonstat_rows(d)]
    write("raw_eurostat_consumption.csv", rows)


def gdp():
    d = json.loads(get(ESTAT.format(ds="namq_10_gdp", q="&na_item=B1GQ&unit=CLV10_MEUR&s_adj=SCA&sinceTimePeriod=2005-Q1" + ESTAT_GEO)))
    rows = [["gdp_clv10_meur", r["geo"], r["time"], r["value"]] for r in jsonstat_rows(d)]
    d = json.loads(get(ESTAT.format(ds="namq_10_gdp", q="&na_item=B1GQ&unit=CP_MEUR&s_adj=SCA&sinceTimePeriod=2019-Q1" + ESTAT_GEO)))
    rows += [["gdp_cp_meur", r["geo"], r["time"], r["value"]] for r in jsonstat_rows(d)]
    write("raw_eurostat_gdp.csv", rows)


def euribor():
    """Euribor, 6-month and 12-month, monthly averages (ECB FM), from 2003: the market rates variable loans reset on."""
    url = ("https://data-api.ecb.europa.eu/service/data/FM/M.U2.EUR.RT.MM.EURIBOR1YD_+EURIBOR6MD_.HSTA"
           "?format=csvdata&startPeriod=2003-01")
    rows = []
    for r in csv.DictReader(io.StringIO(get(url))):
        if r["OBS_VALUE"] not in ("", "NaN"):
            rows.append(["euribor_12m" if "1YD" in r["KEY"] else "euribor_6m", "U2", r["TIME_PERIOD"], r["OBS_VALUE"]])
    write("raw_ecb_euribor.csv", rows)


if __name__ == "__main__":
    import sys
    os.makedirs(DATA, exist_ok=True)
    only = sys.argv[1:]          # e.g. --eurostat to fetch one source again
    for name, fn in (("--ecb", ecb), ("--bis", bis), ("--eurostat", eurostat), ("--gdp", gdp), ("--euribor", euribor)):
        if not only or name in only:
            fn()

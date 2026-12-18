#!/usr/bin/env python3
"""Download the raw series for "Does a weaker lira lift Turkish exports?"

Writes, in docs/data/lira-and-exports/:
  raw_oecd_eo_tur.csv       OECD Economic Outlook No 120, Türkiye, annual, 1995 to 2028, as served
                            (values after 2025 are the OECD's projections; the page uses none of them)
  raw_bis_lira_monthly.csv  BIS effective exchange rates of the lira (broad, real CPI-based and nominal),
                            monthly, 1994 onwards, as served by FRED (RBTRBIS, NBTRBIS)
  raw_eurostat_quarterly.csv  Eurostat quarterly national accounts at chain-linked 2010 euro volumes,
                            seasonally and calendar adjusted: Türkiye's exports, imports and GDP, and the
                            EU's imports, 1995-Q1 onwards
  raw_oecd_eo_peers_xperf.csv  OECD Economic Outlook No 120, export performance (XPERF) of comparison countries
                            (Poland, Czechia, Hungary, Mexico, Korea, Italy, Spain), annual, as served (reshaped)
  raw_comtrade_tur_exports.csv  UN Comtrade: Türkiye's goods exports by HS chapter (all partners) and its
                            total exports to Russia, US dollars, 2019 and 2021 to 2025

Python standard library and curl. Run from the repository root:

    python analysis/lira-and-exports/fetch.py

Then record the fetch date in docs/data/lira-and-exports/SOURCES.md and run analyse.py.
"""
import csv
import io
import json
import os
import subprocess
import time

SLUG = "lira-and-exports"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)

EO_MEASURES = ["XPERF", "XMKT", "XGSV", "XGSVD", "MGSV", "RPXGS", "EXCHEB", "EXCHUD", "TDDV", "GDPV"]
EO_URL = ("https://sdmx.oecd.org/public/rest/data/OECD.ECO.MAD,DSD_EO@DF_EO,/TUR.{m}.A"
          "?startPeriod=1995&format=csvfilewithlabels")
FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={code}"
ESTAT_URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/namq_10_gdp"
             "?geo={geo}&na_item={item}&unit=CLV10_MEUR&s_adj=SCA&format=JSON&lang=EN")
ESTAT_SERIES = [("TR", "P6"), ("TR", "P7"), ("TR", "B1GQ"), ("EU27_2020", "P7")]
CT_URL = ("https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=792&period={y}"
          "&partnerCode={p}&cmdCode={c}&flowCode=X")
CT_YEARS = [2019, 2021, 2022, 2023, 2024, 2025]


def get(url, tries=4):
    """Fetch with curl (some hosts refuse Python's urllib; curl is what they serve)."""
    for i in range(tries):
        out = subprocess.run(["curl", "-s", "-m", "120", "-f", url], capture_output=True)
        if out.returncode == 0 and out.stdout:
            body = out.stdout.decode("utf-8")
            if '"statusCode": 429' not in body:
                return body
        time.sleep(3 * (i + 1))
    raise SystemExit("could not fetch " + url)


def oecd():
    rows = {}
    for m in EO_MEASURES:
        for r in csv.DictReader(io.StringIO(get(EO_URL.format(m=m)))):
            rows.setdefault(int(r["TIME_PERIOD"]), {})[m] = r["OBS_VALUE"]
        time.sleep(1)
    with open(os.path.join(DATA, "raw_oecd_eo_tur.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year"] + EO_MEASURES)
        for y in sorted(rows):
            w.writerow([y] + [rows[y].get(m, "") for m in EO_MEASURES])


PEERS = ["POL", "CZE", "HUN", "MEX", "KOR", "ITA", "ESP"]


def peers():
    url = ("https://sdmx.oecd.org/public/rest/data/OECD.ECO.MAD,DSD_EO@DF_EO,/" + "+".join(PEERS) +
           ".XPERF.A?startPeriod=1995&format=csvfilewithlabels")
    rows = {}
    for r in csv.DictReader(io.StringIO(get(url))):
        rows.setdefault(int(r["TIME_PERIOD"]), {})[r["REF_AREA"]] = r["OBS_VALUE"]
    with open(os.path.join(DATA, "raw_oecd_eo_peers_xperf.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year"] + PEERS)
        for y in sorted(rows):
            w.writerow([y] + [rows[y].get(c, "") for c in PEERS])


def bis():
    cols = {}
    for code in ("RBTRBIS", "NBTRBIS"):
        for r in csv.DictReader(io.StringIO(get(FRED_URL.format(code=code)))):
            cols.setdefault(r["observation_date"][:7], {})[code] = r[code]
    with open(os.path.join(DATA, "raw_bis_lira_monthly.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["month", "RBTRBIS", "NBTRBIS"])
        for k in sorted(cols):
            w.writerow([k, cols[k].get("RBTRBIS", ""), cols[k].get("NBTRBIS", "")])


def eurostat():
    cols = {}
    names = []
    for geo, item in ESTAT_SERIES:
        d = json.loads(get(ESTAT_URL.format(geo=geo, item=item)))
        inv = {v: k for k, v in d["dimension"]["time"]["category"]["index"].items()}
        name = f"{geo}_{item}"
        names.append(name)
        for k, v in d["value"].items():
            cols.setdefault(inv[int(k)], {})[name] = v
        time.sleep(1)
    with open(os.path.join(DATA, "raw_eurostat_quarterly.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["quarter"] + names)
        for q in sorted(cols):
            w.writerow([q] + [cols[q].get(n, "") for n in names])


def comtrade():
    out = []
    for y in CT_YEARS:
        for p, c in (("0", "AG2"), ("643", "TOTAL"), ("0", "TOTAL")):
            d = json.loads(get(CT_URL.format(y=y, p=p, c=c)))
            for r in d["data"]:
                out.append([y, r["partnerCode"], r["cmdCode"], r["primaryValue"]])
            time.sleep(2)
    out.sort()
    with open(os.path.join(DATA, "raw_comtrade_tur_exports.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "partnerCode", "cmdCode", "primaryValue_usd"])
        w.writerows(out)


if __name__ == "__main__":
    import sys
    os.makedirs(DATA, exist_ok=True)
    if "--peers" in sys.argv:          # the comparison countries only (added in run 30)
        peers()
        raise SystemExit("done")
    oecd()
    peers()
    bis()
    eurostat()
    comtrade()
    print("done")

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
  raw_eurostat_prices_annual.csv  Eurostat, annual: domestic producer prices in manufacturing (sts_inppd_a, NACE C,
                            2021 = 100) and the harmonised consumer price index (prc_hicp_aind, all items, 2015 = 100),
                            Türkiye and the EU, 2005 to 2025
  raw_bis_peers_real_monthly.csv  BIS broad real effective exchange rates (CPI-based) of the seven comparison
                            countries, monthly, 1994 onwards, as served by FRED (RB<cc>BIS)
  raw_comtrade_tur_exports.csv  UN Comtrade: Türkiye's goods exports by HS chapter (all partners) and its
                            total exports to Russia, US dollars, 2019 and 2021 to 2025
  raw_comtrade_tur_partners.csv  UN Comtrade: Türkiye's total goods exports to every partner, US dollars,
                            2021 to 2025 (`--partners`)
  raw_comext_eu_imports.csv  Eurostat Comext (DS-045409): imports of the 27 EU members from Türkiye, China and all
                            countries outside the EU (partner EXT), by HS chapter and in total, value in euros and
                            quantity in 100 kg; yearly 2005 to 2025 and monthly from January 2025 (`--comext`)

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


PRICE_URLS = {
    "PPI_C": ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sts_inppd_a"
              "?geo=TR&geo=EU27_2020&nace_r2=C&indic_bt=PRC_PRR_DOM&unit=I21&s_adj=NSA&sinceTimePeriod=2005"),
    "HICP": ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_aind"
             "?geo=TR&geo=EU27_2020&coicop=CP00&unit=INX_A_AVG&sinceTimePeriod=2005"),
}


PEER_BIS = {"POL": "RBPLBIS", "CZE": "RBCZBIS", "HUN": "RBHUBIS", "MEX": "RBMXBIS", "KOR": "RBKRBIS",
            "ITA": "RBITBIS", "ESP": "RBESBIS"}


def peers_bis():
    """Real effective exchange rates of the comparison countries (added in run 31)."""
    cols = {}
    for c, code in PEER_BIS.items():
        for r in csv.DictReader(io.StringIO(get(FRED_URL.format(code=code)))):
            cols.setdefault(r["observation_date"][:7], {})[c] = r[code]
    with open(os.path.join(DATA, "raw_bis_peers_real_monthly.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["month"] + list(PEER_BIS))
        for k in sorted(cols):
            w.writerow([k] + [cols[k].get(c, "") for c in PEER_BIS])


def prices():
    """Annual producer and consumer prices, Türkiye and the EU (added in run 31). One value per geo and year."""
    cols = {}
    for name, url in PRICE_URLS.items():
        d = json.loads(get(url))
        assert all(s_ == 1 for k, s_ in zip(d["id"], d["size"]) if k not in ("geo", "time"))
        geos = d["dimension"]["geo"]["category"]["index"]
        times = d["dimension"]["time"]["category"]["index"]
        nt = len(times)
        for g, gi in geos.items():
            for t, ti in times.items():
                v = d["value"].get(str(gi * nt + ti))
                if v is not None:
                    cols.setdefault(int(t), {})[f"{g}_{name}"] = v
        time.sleep(1)
    names = ["TR_PPI_C", "EU27_2020_PPI_C", "TR_HICP", "EU27_2020_HICP"]
    with open(os.path.join(DATA, "raw_eurostat_prices_annual.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year"] + names)
        for y in sorted(cols):
            w.writerow([y] + [cols[y].get(n, "") for n in names])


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

COMEXT_URL = ("https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-045409"
              "?format=JSON&lang=en&freq={freq}&reporter={rep}&flow=1&partner=TR&partner=CN&partner={ext}"
              "&indicators=VALUE_IN_EUROS&indicators=QUANTITY_IN_100KG{prods}&time={t}")
COMEXT_PRODUCTS = ["TOTAL"] + ["%02d" % c for c in range(1, 98) if c != 77]
# Reporter "EU" follows the Union's membership at the time (in 2019 it includes the United Kingdom), so the
# years to 2020 are read for the fixed 27-member aggregate (EU27_2020, partner EXT_EU27_2020), and the years
# from 2020 for "EU" (partner EXT_EU), which the API serves for those years only. 2020 is read both ways.
COMEXT_CALLS = ([("A", "EU27_2020", "EXT_EU27_2020", str(y)) for y in range(2005, 2021)]
                + [("A", "EU", "EXT_EU", str(y)) for y in range(2020, 2026)]
                + [("M", "EU", "EXT_EU", "%d-%02d" % (y, m)) for y in (2025, 2026) for m in range(1, 13)])


def jsonstat_rows(d):
    """Flatten a JSON-stat 2.0 dataset into dicts keyed by dimension id (codes, not labels)."""
    ids, size = d["id"], d["size"]
    codes = []
    for dim in ids:
        idx = d["dimension"][dim]["category"]["index"]
        codes.append(sorted(idx, key=idx.get))
    rows = []
    for k, v in d["value"].items():
        k = int(k)
        pos = []
        for n in reversed(size):
            pos.append(k % n)
            k //= n
        pos.reverse()
        rows.append({dim: codes[i][pos[i]] for i, dim in enumerate(ids)} | {"value": v})
    return rows


def comext():
    out = []
    prods = "".join("&product=" + c for c in COMEXT_PRODUCTS)
    for freq, rep, ext, t in COMEXT_CALLS:
        try:
            body = get(COMEXT_URL.format(freq=freq, rep=rep, ext=ext, prods=prods, t=t), tries=2)
        except SystemExit:              # months not yet published answer 400 or 500: stop there
            if freq == "M" and t.startswith("2026"):
                break
            raise
        for r in jsonstat_rows(json.loads(body)):
            part = "EXT" if r["partner"] == ext else r["partner"]
            out.append([freq, rep, r["time"], part, r["product"], r["indicators"], r["value"]])
        time.sleep(1)
    out.sort()
    with open(os.path.join(DATA, "raw_comext_eu_imports.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["freq", "reporter", "period", "partner", "product", "indicator", "value"])
        w.writerows(out)


def partners():
    out = []
    for y in (2021, 2022, 2023, 2024, 2025):
        d = json.loads(get(CT_URL.replace("&partnerCode={p}", "").format(y=y, c="TOTAL")))
        for r in d["data"]:
            if r.get("partner2Code") == 0 and r.get("customsCode") == "C00" and r.get("motCode") == 0:
                out.append([y, r["partnerCode"], r["primaryValue"]])
        time.sleep(2)
    out.sort()
    with open(os.path.join(DATA, "raw_comtrade_tur_partners.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "partnerCode", "primaryValue_usd"])
        w.writerows(out)


if __name__ == "__main__":
    import sys
    os.makedirs(DATA, exist_ok=True)
    if "--prices" in sys.argv:         # producer and consumer prices, peers' real rates (added in run 31)
        prices()
        peers_bis()
        raise SystemExit("done")
    if "--partners" in sys.argv:       # exports by partner (added in run 32)
        partners()
        raise SystemExit("done")
    if "--comext" in sys.argv:         # EU imports by chapter and partner (Eurostat Comext)
        comext()
        raise SystemExit("done")
    if "--peers" in sys.argv:          # the comparison countries only (added in run 30)
        peers()
        raise SystemExit("done")
    oecd()
    peers()
    bis()
    eurostat()
    prices()
    peers_bis()
    comtrade()
    partners()
    comext()
    print("done")

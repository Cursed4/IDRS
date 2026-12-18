#!/usr/bin/env python3
"""Fetch the data for "Why have central banks been buying so much gold since 2022?" (slug central-bank-gold).

All from the IMF's public SDMX 2.1 API (https://api.imf.org/external/sdmx/2.1), no key needed:
  IL    International Liquidity (IMF.STA): gold reserves by volume (RGV_REVS, fine troy ounces), gold at market
        value (RGOLDMV_REVS, SDR) and total reserves with gold at market value (TRGMV_REVS, SDR and US$), monthly.
  PCPS  Primary Commodity Price System (IMF.RES): gold price, US$ per troy ounce (G001.PGOLD, USD), monthly.
  COFER Currency Composition of Official Foreign Exchange Reserves (IMF.STA): shares of allocated reserves, quarterly.
Writes raw_*.csv into docs/data/central-bank-gold/. Standard library only. Run from the repository root:

    python analysis/central-bank-gold/fetch.py
"""
import csv
import io
import os
import re
import urllib.request

SLUG = "central-bank-gold"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
API = "https://api.imf.org/external/sdmx/2.1"
START = "2005-01"


def get(url, csvfmt=True):
    req = urllib.request.Request(url)
    if csvfmt:
        req.add_header("Accept", "application/vnd.sdmx.data+csv;version=1.0.0")
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read().decode("utf-8")


def rows(text):
    return list(csv.DictReader(io.StringIO(text)))


def write(name, header, data):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(data)
    print(name, len(data), "rows")


def main():
    os.makedirs(DATA, exist_ok=True)
    # Gold volume: every country and group, monthly
    t = get(f"{API}/data/IMF.STA,IL/.RGV_REVS.FTO.M?startPeriod={START}&detail=dataonly")
    out = [(r["COUNTRY"], r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows(t) if r["OBS_VALUE"]]
    write("raw_imf_il_gold_ounces.csv", ["country", "period", "fine_troy_ounces"], sorted(out))
    # Values: gold at market value and total reserves (gold at market value), monthly; world and the two
    # IMF country groups only (the full country file is 6.5 MB and the piece uses the world totals)
    vals = []
    for ind, unit in [("RGOLDMV_REVS", "XDR"), ("TRGMV_REVS", "XDR"), ("TRGMV_REVS", "USD")]:
        t = get(f"{API}/data/IMF.STA,IL/.{ind}.{unit}.M?startPeriod={START}&detail=dataonly")
        vals += [(r["COUNTRY"], ind, unit, r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows(t) if r["OBS_VALUE"]
                 and r["COUNTRY"] in ("G001", "G110", "G200")]
    write("raw_imf_il_reserve_values.csv", ["country", "indicator", "unit", "period", "value"], sorted(vals))
    # Gold price, US$ per troy ounce
    t = get(f"{API}/data/IMF.RES,PCPS/G001.PGOLD.USD.M?startPeriod={START}&detail=dataonly")
    out = [(r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows(t) if r["OBS_VALUE"]]
    write("raw_imf_pcps_gold_price.csv", ["period", "usd_per_troy_ounce"], sorted(out))
    # COFER: currency shares of allocated reserves, world, quarterly
    t = get(f"{API}/data/IMF.STA,COFER/all?startPeriod=2010&detail=dataonly")
    out = [(r["INDICATOR"], r["FXR_CURRENCY"], r["TYPE_OF_TRANSFORMATION"], r["TIME_PERIOD"], r["OBS_VALUE"])
           for r in rows(t) if r["COUNTRY"] == "G001" and r["FREQUENCY"] == "Q" and r["OBS_VALUE"]
           and r["INDICATOR"] in ("AFXRA", "TFXRA")]
    write("raw_imf_cofer.csv", ["indicator", "currency", "measure", "period", "value"], sorted(out))
    # Country names from the IL code list
    t = get(f"{API}/dataflow/IMF.STA/IL/latest?references=descendants", csvfmt=False)
    m = re.search(r'<str:Codelist [^>]*id="CL_IL_COUNTRY"(.*?)</str:Codelist>', t, re.S)
    names = re.findall(r'<str:Code id="([^"]+)"[^>]*>.*?<com:Name xml:lang="en">([^<]+)<', m.group(1), re.S)
    write("raw_imf_country_names.csv", ["code", "name"], sorted(names))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Download every raw series used by the food prices piece into docs/data/food-prices-after-energy/.

Run from the repository root:  python analysis/food-prices-after-energy/fetch.py

Sources (each written as raw_<name>.csv with columns date,value unless noted):
  raw_FAO_food_price_index.csv  FAO Food Price Index and its five sub-indices, from FAO's data file
                                (columns date,food,meat,dairy,cereals,oils,sugar)
  raw_POILBREUSDM.csv           Brent crude, US$ a barrel   - IMF Primary Commodity Prices (PCPS), IMF SDMX API
  raw_PNGASEUUSDM.csv           EU natural gas, US$ / MMBtu - IMF Primary Commodity Prices (PCPS), IMF SDMX API
  raw_CUSR0000SAF11.csv         US CPI food at home, s.a.   - BLS, via FRED's archive (ALFRED), latest vintage
  raw_PCU311311.csv             US PPI food manufacturing   - BLS, via ALFRED, latest vintage
  raw_AHETPI.csv                US average hourly earnings, production and non-supervisory, s.a. - BLS, via ALFRED
  raw_WPU01.csv                 US producer price index, farm products, 1982 = 100, not seasonally adjusted - BLS, via ALFRED
  raw_PCU445110445110.csv       US producer price index, margins of supermarkets and other grocery stores, December 1999 = 100, not seasonally adjusted - BLS, via ALFRED (added 19 December 2026)
  raw_CPILFESL.csv              US consumer price index less food and energy ("core"), s.a. - BLS, via ALFRED
  raw_CES0500000003.csv         US average hourly earnings, all employees, total private, s.a. (from March 2006) - BLS, via ALFRED
  raw_CP0110EUCCM086NEST.csv    EU HICP food (ECOICOP 2 code CP011), 2025 = 100 - Eurostat prc_hicp_minr, geo EU
  raw_ENRGY0EUCCM086NEST.csv    EU HICP energy (NRG), 2025 = 100 - Eurostat prc_hicp_minr, geo EU
The EU files keep their earlier names (the FRED codes of the same Eurostat series) so that links stay valid.

On 18 December 2026 fred.stlouisfed.org answered "Access Denied" after a few requests from the build
environment and the BLS public API had reached its daily limit; ALFRED (the same publisher's archive, which
serves the latest vintage when no vintage date is given) answered. Requests are spaced by a few seconds.
"""
import csv
import io
import json
import os
import subprocess
import time

SLUG = "food-prices-after-energy"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
START = "2005-01"

FAO_URL = "https://www.fao.org/media/docs/worldfoodsituationlibraries/wfs-library/food_price_indices_data.csv?download=true"
IMF_URL = ("https://api.imf.org/external/sdmx/2.1/data/IMF.RES,PCPS/G001.{code}.USD.M"
           "?startPeriod=2005-01&detail=dataonly")
ALFRED_URL = "https://alfred.stlouisfed.org/graph/alfredgraph.csv?id={code}"
ESTAT_URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/prc_hicp_minr"
             "?format=JSON&lang=en&geo=EU&coicop18={code}&unit=I25&sinceTimePeriod=2005-01")


def get(url, accept=None):
    """Download with curl: www.fao.org refuses Python's urllib (403) but serves curl, as
    www.federalreserve.gov does (ops/lessons.md). The client's name is not changed."""
    cmd = ["curl", "-sS", "-f", "-m", "120", url]
    if accept:
        cmd[1:1] = ["-H", f"Accept: {accept}"]
    return subprocess.run(cmd, check=True, capture_output=True).stdout.decode("utf-8-sig")


def write(name, header, rows):
    with open(os.path.join(DATA, f"raw_{name}.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"raw_{name}.csv: {len(rows)} rows, {rows[0][0]} to {rows[-1][0]}")


def fao():
    text = get(FAO_URL)
    rows = []
    for r in csv.reader(io.StringIO(text)):
        if len(r) >= 7 and len(r[0]) == 7 and r[0][4] == "-" and r[1].strip():
            if r[0] >= START:
                rows.append([r[0]] + [x.strip() for x in r[1:7]])
    write("FAO_food_price_index", ["date", "food", "meat", "dairy", "cereals", "oils", "sugar"], rows)


def imf(code):
    text = get(IMF_URL.format(code=code), accept="application/vnd.sdmx.data+csv;version=1.0.0")
    rows = []
    for r in csv.DictReader(io.StringIO(text)):
        y, m = r["TIME_PERIOD"].split("-M")
        rows.append([f"{y}-{m}-01", r["OBS_VALUE"]])
    rows.sort()
    write(code, ["date", "value"], rows)


def alfred(code):
    text = get(ALFRED_URL.format(code=code))
    rd = csv.reader(io.StringIO(text))
    head = next(rd)
    rows = [[r[0], r[1] if r[1] != "" else "."] for r in rd if r and r[0][:7] >= START]
    write(code, ["date", "value"], rows)
    print(f"  vintage column: {head[1]}")


def eurostat(code, name):
    d = json.loads(get(ESTAT_URL.format(code=code)))
    t = d["dimension"]["time"]["category"]["index"]
    inv = {i: k for k, i in t.items()}
    rows = sorted([f"{inv[int(i)]}-01", f"{x}"] for i, x in d["value"].items())
    write(name, ["date", "value"], rows)
    print(f"  Eurostat updated {d['updated']}")


def main():
    fao()
    for code in ("POILBRE", "PNGASEU"):
        imf(code)
    # keep the earlier file names for the IMF series (the FRED codes of the same series)
    os.replace(os.path.join(DATA, "raw_POILBRE.csv"), os.path.join(DATA, "raw_POILBREUSDM.csv"))
    os.replace(os.path.join(DATA, "raw_PNGASEU.csv"), os.path.join(DATA, "raw_PNGASEUUSDM.csv"))
    for code in ("CUSR0000SAF11", "PCU311311", "AHETPI", "CES0500000003", "WPU01", "CPILFESL", "PCU445110445110"):
        time.sleep(8)
        alfred(code)
    eurostat("CP011", "CP0110EUCCM086NEST")
    eurostat("NRG", "ENRGY0EUCCM086NEST")


if __name__ == "__main__":
    main()

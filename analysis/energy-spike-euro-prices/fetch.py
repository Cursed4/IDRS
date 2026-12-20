#!/usr/bin/env python3
"""Download the raw series for "Has the 2026 energy spike spread to other euro-area prices?"

Writes, in docs/data/energy-spike-euro-prices/ (long format, one row per series and month):
  raw_hicp_ea.csv     Eurostat prc_hicp_minr: harmonised index of consumer prices, euro area (geo EA, the
                      changing composition, EA21 from 2026), monthly index 2025 = 100 (unit I25), January 1996
                      onwards. Columns: code, month, index. Codes are Eurostat's coicop18 special aggregates
                      and ECOICOP 2 items (labels in SOURCES.md).
  raw_hicp_ct_ea.csv  Eurostat prc_hicp_cind: HICP at constant tax rates, euro area, monthly index 2015 = 100
                      (unit I15), 2002-2025 (the dataset stops in December 2025). Used to check 2021 comparisons
                      for tax changes (Germany's temporary VAT cut of 2020). Columns: code, month, index.
  raw_ppi_ea20.csv    Eurostat sts_inppd_m: domestic producer prices in industry (PRC_PRR_DOM), euro area 20,
                      unadjusted, index 2021 = 100 (unit I21). Columns: code, month, index.
  raw_imf_pcps.csv    IMF Primary Commodity Prices (PCPS): Brent crude (POILBRE, US$ a barrel), EU natural gas
                      (PNGASEU, US$ per million BTU), food price index (PFOOD) and metals price index (PMETA), indices 2016 = 100 in US dollars. Monthly averages.
                      Columns: code, month, value.
  raw_ecb_usd.csv     ECB reference rate, US dollars per euro, monthly average (EXR.M.USD.EUR.SP00.A).
                      Columns: month, usd_per_eur.

Python standard library and curl. Run from the repository root:

    python3 analysis/energy-spike-euro-prices/fetch.py
"""
import csv
import io
import json
import os
import subprocess

SLUG = "energy-spike-euro-prices"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
HERE = os.path.dirname(os.path.abspath(__file__))   # Eurostat's code labels are kept beside the scripts

HICP = ["TOTAL", "NRG", "ELC_GAS", "FUEL", "FOOD", "FOOD_P", "FOOD_NP", "IGD_NNRG", "SERV", "SERV_TRA",
        "TOT_X_NRG_FOOD", "CP0451", "CP0452", "CP0722", "CP0733", "CP074"]
PPI = ["B-E36", "MIG_NRG", "MIG_ING", "MIG_CAG", "MIG_COG_X_FOOD", "MIG_NDCOG", "MIG_DCOG", "C10", "C19", "D35"]
CT = ["CP00", "NRG", "IGD_NNRG", "SERV", "FOOD_P", "TOT_X_NRG_FOOD"]
PCPS = ["POILBRE", "PNGASEU", "PFOOD", "PMETA"]


def get(url, accept=None):
    cmd = ["curl", "-sS", "-f", "-L", "-m", "180", url]
    if accept:
        cmd[1:1] = ["-H", "Accept: " + accept]
    return subprocess.run(cmd, capture_output=True, check=True).stdout


def write(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows))


def jsonstat(raw, keydim):
    """Decode a Eurostat JSON-stat 2.0 answer with one free dimension (keydim) besides time."""
    d = json.loads(raw)
    order = {k: sorted(d["dimension"][k]["category"]["index"], key=d["dimension"][k]["category"]["index"].get)
             for k in d["id"]}
    labels = d["dimension"][keydim]["category"]["label"]
    sizes = d["size"]
    out = []
    for pos, v in d["value"].items():
        pos = int(pos)
        coords = {}
        for k, n in zip(reversed(d["id"]), reversed(sizes)):
            coords[k] = order[k][pos % n]
            pos //= n
        out.append((coords[keydim], coords["time"], v))
    return sorted(out), labels


def main():
    os.makedirs(DATA, exist_ok=True)
    base = "https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/"
    url = base + "prc_hicp_minr?format=JSON&lang=en&geo=EA&unit=I25&" + "&".join("coicop18=" + c for c in HICP)
    rows, lab = jsonstat(get(url), "coicop18")
    write("raw_hicp_ea.csv", ["code", "month", "index"], rows)
    with open(os.path.join(HERE, "labels_hicp.json"), "w") as f:
        json.dump(lab, f, indent=1)
    url = (base + "prc_hicp_cind?format=JSON&lang=en&geo=EA&unit=I15&"
           + "&".join("coicop=" + c for c in CT))
    rows, lab = jsonstat(get(url), "coicop")
    write("raw_hicp_ct_ea.csv", ["code", "month", "index"], rows)
    url = (base + "sts_inppd_m?format=JSON&lang=en&geo=EA20&unit=I21&s_adj=NSA&indic_bt=PRC_PRR_DOM&"
           + "&".join("nace_r2=" + c for c in PPI))
    rows, lab = jsonstat(get(url), "nace_r2")
    write("raw_ppi_ea20.csv", ["code", "month", "index"], rows)
    with open(os.path.join(HERE, "labels_ppi.json"), "w") as f:
        json.dump(lab, f, indent=1)
    url = ("https://api.imf.org/external/sdmx/2.1/data/IMF.RES,PCPS/G001." + "+".join(PCPS)
           + ".USD+INDEX.M?startPeriod=1996-01&detail=dataonly")
    txt = get(url, "application/vnd.sdmx.data+csv;version=1.0.0").decode("utf-8")
    unit = {"POILBRE": "USD", "PNGASEU": "USD", "PFOOD": "INDEX", "PMETA": "INDEX"}
    rows = sorted((r["INDICATOR"], r["TIME_PERIOD"].replace("-M", "-"), r["OBS_VALUE"])
                  for r in csv.DictReader(io.StringIO(txt))
                  if r["OBS_VALUE"] and r["DATA_TRANSFORMATION"] == unit[r["INDICATOR"]])
    write("raw_imf_pcps.csv", ["code", "month", "value"], rows)
    url = "https://data-api.ecb.europa.eu/service/data/EXR/M.USD.EUR.SP00.A?format=csvdata&startPeriod=1999-01"
    rows = sorted((r["TIME_PERIOD"], r["OBS_VALUE"]) for r in csv.DictReader(io.StringIO(get(url).decode())))
    write("raw_ecb_usd.csv", ["month", "usd_per_eur"], rows)


if __name__ == "__main__":
    main()

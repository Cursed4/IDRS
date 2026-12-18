#!/usr/bin/env python3
"""Fetch the data for "Why have central banks been buying so much gold since 2022?" (slug central-bank-gold).

All from the IMF's public SDMX 2.1 API (https://api.imf.org/external/sdmx/2.1), no key needed:
  IL    International Liquidity (IMF.STA): gold reserves by volume (RGV_REVS, fine troy ounces), gold at market
        value (RGOLDMV_REVS, SDR) and total reserves with gold at market value (TRGMV_REVS, SDR and US$), monthly.
  PCPS  Primary Commodity Price System (IMF.RES): gold price, US$ per troy ounce (G001.PGOLD, USD), monthly.
Writes raw_*.csv into docs/data/central-bank-gold/. Standard library only. Run from the repository root:

    python analysis/central-bank-gold/fetch.py
    python analysis/central-bank-gold/fetch.py --wgc   # World Gold Council quarterly estimates (see wgc())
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
    # Country names from the IL code list
    t = get(f"{API}/dataflow/IMF.STA/IL/latest?references=descendants", csvfmt=False)
    m = re.search(r'<str:Codelist [^>]*id="CL_IL_COUNTRY"(.*?)</str:Codelist>', t, re.S)
    names = re.findall(r'<str:Code id="([^"]+)"[^>]*>.*?<com:Name xml:lang="en">([^<]+)<', m.group(1), re.S)
    write("raw_imf_country_names.csv", ["code", "name"], sorted(names))


# World Gold Council, Gold Demand Trends: each release's public web page carries a table of the last five quarters
# (or, in full-year releases, the two years and two fourth quarters) with "Central banks & other inst." in tonnes.
# Releases from Q1 2023 on are read (the 2022 pages carry no such table). An industry estimate, not primary data:
# used only to compare with what central banks report. Pages are cached in analysis/central-bank-gold/_cache/.
GDT = "https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-"
RELEASES = [f"{q}-{y}" for y in (2023, 2024, 2025) for q in ("q1", "q2", "q3", "full-year")] + ["q1-2026", "q2-2026", "q3-2026"]


def wgc():
    import html
    import time
    cache = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cache")
    os.makedirs(cache, exist_ok=True)
    out = []
    for order, rel in enumerate(RELEASES, 1):
        path = os.path.join(cache, f"gdt-{rel}.html")
        if not os.path.exists(path):
            with urllib.request.urlopen(GDT + rel, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(1)
        page = open(path, encoding="utf-8").read()
        cell = lambda c: " ".join(html.unescape(re.sub(r"<[^>]+>", " ", c)).split())
        hdr, vals = None, None
        for tab in re.findall(r"<table.*?</table>", page, re.S):
            for tr in re.findall(r"<tr.*?</tr>", tab, re.S):
                cells = []
                for attrs, c in re.findall(r"<t[hd]([^>]*)>(.*?)</t[hd]>", tr, re.S):   # repeat a cell over its colspan
                    span = re.search(r'colspan="?(\d+)', attrs)
                    cells += [cell(c)] * (int(span.group(1)) if span else 1)
                if hdr is None and len(cells) > 2 and re.fullmatch(r"(Q\d'\d\d|20\d\d)", cells[1]):
                    hdr = cells
                if vals is None and cells and "entral" in cells[0]:
                    vals = cells
            if vals:
                break
        for h, v in zip(hdr[1:], vals[1:]):
            m = re.fullmatch(r"Q(\d)'(\d\d)", h)
            if m and v:
                out.append((f"20{m.group(2)}-Q{m.group(1)}", order, rel, float(v.replace(",", "")), GDT + rel))
            elif re.fullmatch(r"20\d\d", h) and v:
                out.append((h, order, rel, float(v.replace(",", "")), GDT + rel))
    write("ext_wgc_quarterly.csv", ["period", "release_order", "release", "central_banks_and_other_institutions_t", "url"],
          sorted(out, key=lambda r: (r[0], r[1])))


if __name__ == "__main__":
    import sys
    if "--wgc" in sys.argv:
        wgc()
    else:
        main()

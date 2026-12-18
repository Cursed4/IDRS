#!/usr/bin/env python3
"""Download the raw series for the dollar and emerging-market currencies piece.

Writes docs/data/dollar-and-em-currencies/raw_<CODE>.csv (columns: date,value), one file per
FRED series, from January 2006 to the latest month, exactly as FRED serves them.
Python standard library only. Run from the repository root:

    python analysis/dollar-and-em-currencies/fetch.py

The Federal Reserve Board's H.10 trade-weights page refuses this script's downloader (HTTP 403 on
17 December 2026) but serves a plain `curl` request. Do not disguise the script to get round that.
Save the page first and pass the saved copy, which is then turned into raw_H10_weights.csv:

    curl -sS -o /tmp/h10_weights.html https://www.federalreserve.gov/releases/h10/weights/default.htm
    python analysis/dollar-and-em-currencies/fetch.py --weights-page /tmp/h10_weights.html

Add --weights-only to convert the saved page without downloading the FRED series again.

Then record the fetch date in docs/data/dollar-and-em-currencies/SOURCES.md and re-run analyse.py.
"""
import csv
import html
import io
import os
import re
import sys
import time
import urllib.request

SLUG = "dollar-and-em-currencies"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={code}&cosd=2006-01-01{extra}"
WEIGHTS = "https://www.federalreserve.gov/releases/h10/weights/default.htm"

# Monthly series, taken as published.
MONTHLY = ["EXBZUS", "EXSFUS", "EXKOUS", "EXINUS", "EXMAUS", "EXTHUS", "EXTAUS", "EXMXUS",      # emerging markets
           "EXUSEU", "EXJPUS", "EXUSUK", "EXSZUS", "EXSDUS", "EXCAUS", "EXUSAL", "EXUSNZ", "EXNOUS",  # advanced economies
           "TWEXAFEGSMTH", "TWEXEMEGSMTH", "GS2", "GS10", "KCFSI", "PALLFNFINDEXM"]
# Daily series, converted by FRED to monthly averages of the daily closes (fq=Monthly, fam=avg).
DAILY_AS_MONTHLY_AVG = ["VIXCLS", "VXEEMCLS"]
# Added 18 December 2026 (run 41): the renminbi, monthly average (G.5).
MONTHLY += ["EXCHUS"]
# Added 18 December 2026 (run 41): daily G.5 noon rates converted by FRED to the last business day of each
# month (fq=Monthly, fam=eop), for the month-end check. Saved as raw_<CODE>_eom.csv.
DAILY_AS_MONTH_END = ["DEXBZUS", "DEXSFUS", "DEXKOUS", "DEXINUS", "DEXMAUS", "DEXTHUS", "DEXTAUS",
                      "DEXUSEU", "DEXJPUS", "DEXUSUK", "DEXUSAL"]
# Added 18 December 2026 (run 41): ECB reference rates, monthly averages, for currencies not in G.5
# (the Turkish lira and Indonesian rupiah) and the dollar, all per euro. Saved as raw_ECB_<CCY>.csv.
ECB = "https://data-api.ecb.europa.eu/service/data/EXR/M.{ccy}.EUR.SP00.A?format=csvdata&startPeriod=2006-01"
ECB_CCY = ["TRY", "IDR", "USD"]


def get(url):
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=90) as r:
                return r.read().decode("utf-8", errors="replace")
        except Exception as e:  # network errors: wait and retry
            if attempt == 3:
                raise
            print("  retry after error:", e)
            time.sleep(5 * (attempt + 1))


def ecb(ccy):
    rows = list(csv.DictReader(io.StringIO(get(ECB.format(ccy=ccy)))))
    out = [(r["TIME_PERIOD"] + "-01", r["OBS_VALUE"]) for r in rows if r["OBS_VALUE"] not in ("", "NaN")]
    assert out and out[0][0] == "2006-01-01" and rows[0]["KEY"] == f"EXR.M.{ccy}.EUR.SP00.A", (out[:1], rows[0]["KEY"])
    with open(os.path.join(DATA, f"raw_ECB_{ccy}.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "value"])
        w.writerows(out)
    print(f"ECB {ccy}          {len(out):4d} rows  {out[0][0]} to {out[-1][0]}")


def fred(code, extra="", suffix=""):
    rows = list(csv.reader(io.StringIO(get(FRED.format(code=code, extra=extra)))))
    assert rows[0][0] == "observation_date" and rows[0][1] == code, rows[0]
    out = [(d, v) for d, v in rows[1:] if v not in ("", ".")]
    assert out and out[0][0] >= "2006-01-01", out[:1]
    with open(os.path.join(DATA, f"raw_{code}{suffix}.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "value"])
        w.writerows(out)
    print(f"{code + suffix:16s} {len(out):4d} rows  {out[0][0]} to {out[-1][0]}")


def weights(saved_page):
    """saved_page: a copy of the page at WEIGHTS, saved to disk."""
    with open(saved_page, encoding="utf-8", errors="replace") as f:
        page = re.sub(r"<script.*?</script>|<style.*?</style>", "", f.read(), flags=re.S)
    table = []
    for tr in re.findall(r"<tr.*?</tr>", page, flags=re.S):
        cells = [html.unescape(re.sub(r"<.*?>", "", c)).strip() for c in re.findall(r"<t[hd].*?</t[hd]>", tr, flags=re.S)]
        if len(cells) > 5:
            table.append(cells)
    assert table[0][0].startswith("Country") and table[-1][0] == "TOTAL", (table[0][:2], table[-1][:2])
    years = table[0][1:]
    with open(os.path.join(DATA, "raw_H10_weights.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["economy", "advanced_foreign_economy"] + years)
        for cells in table[1:-1]:
            # the page marks the advanced foreign economies with an asterisk
            w.writerow([cells[0].lstrip("*"), "yes" if cells[0].startswith("*") else "no"] + cells[1:])
    print(f"H10 weights      {len(table) - 2:4d} economies, {years[-1]} to {years[0]}")


if __name__ == "__main__":
    args = sys.argv[1:]
    page = args[args.index("--weights-page") + 1] if "--weights-page" in args else None
    if "--weights-only" not in args:
        for c in MONTHLY:
            fred(c)
            time.sleep(0.5)
        for c in DAILY_AS_MONTHLY_AVG:
            fred(c, "&fq=Monthly&fam=avg")
            time.sleep(0.5)
        for c in DAILY_AS_MONTH_END:
            fred(c, "&fq=Monthly&fam=eop", "_eom")
            time.sleep(0.5)
        for c in ECB_CCY:
            ecb(c)
    if page:
        weights(page)
    else:
        print("H10 weights      not refreshed (no --weights-page given); raw_H10_weights.csv left as it is")

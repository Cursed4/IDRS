#!/usr/bin/env python3
"""Download every published vintage of the US PCE price indexes for "How far can the first print of US inflation be trusted?"

Writes, in docs/data/inflation-first-prints/:
  raw_vintage_dates_<CODE>.csv   every vintage date ALFRED lists for the series (one per release or revision).
  raw_alfred_<CODE>.csv          wide file: observation month, then one column per vintage (<CODE>_YYYYMMDD),
                                 the whole history as it stood at that vintage date. Index levels, seasonally
                                 adjusted; the base year changes between vintages (1996, 2000, 2005, 2009, 2012,
                                 2017 = 100), so only changes within one vintage are comparable.
Series: PCEPILFE (PCE price index excluding food and energy, "core PCE") and PCEPI (all items); with
--parts, DGDSRG3M086SBEA (PCE goods) and DSERRG3M086SBEA (PCE services), whose vintages start in March 2013.
Underlying data: US Bureau of Economic Analysis, National Income and Product Accounts, table 2.8.4 / 2.8.7.
Source: Federal Reserve Bank of St Louis, ALFRED (archival FRED), no key needed.

Python standard library and curl. Run from the repository root:

    python3 analysis/inflation-first-prints/fetch.py
"""
import csv
import io
import os
import re
import subprocess
import time

SLUG = "inflation-first-prints"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
SERIES = ["PCEPILFE", "PCEPI"]
BATCH = 12
START = "1990-01-01"


def get(url, tries=4):
    for i in range(tries):
        r = subprocess.run(["curl", "-s", "-f", "--max-time", "120", url], capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode("utf-8")
        time.sleep(3 * (i + 1))
    raise SystemExit("failed: " + url)


def vintages(code):
    html = get("https://alfred.stlouisfed.org/series/downloaddata?seid=" + code)
    # the page's vintage selector lists every vintage date; 1959-01-01 is the observation start, not a vintage
    ds = sorted(set(re.findall(r'<option[^>]*value="(\d{4}-\d{2}-\d{2})"', html)))
    if not ds:
        ds = sorted(set(re.findall(r"\d{4}-\d{2}-\d{2}", html)))
    return [d for d in ds if d >= "1990-01-01"]


def main():
    import sys
    os.makedirs(DATA, exist_ok=True)
    codes = ["DGDSRG3M086SBEA", "DSERRG3M086SBEA"] if "--parts" in sys.argv else SERIES
    for code in codes:
        vs = vintages(code)
        with open(os.path.join(DATA, "raw_vintage_dates_%s.csv" % code), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["vintage_date"])
            for v in vs:
                w.writerow([v])
        print(code, len(vs), "vintages", vs[0], "to", vs[-1])
        cols = {}
        months = set()
        for i in range(0, len(vs), BATCH):
            b = vs[i:i + BATCH]
            url = ("https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=" + ",".join([code] * len(b)) +
                   "&vintage_date=" + ",".join(b) + "&cosd=" + ",".join([START] * len(b)))
            txt = get(url)
            rows = list(csv.reader(io.StringIO(txt)))
            head = rows[0]
            for j, h in enumerate(head[1:], 1):
                d = {}
                for r in rows[1:]:
                    if j < len(r) and r[j] not in ("", "."):
                        d[r[0]] = r[j]
                        months.add(r[0])
                cols[h] = d
            print(" ", code, i + len(b), "of", len(vs))
            time.sleep(1)
        names = sorted(cols)
        exp = ["%s_%s" % (code, v.replace("-", "")) for v in vs]
        missing = [e for e in exp if e not in cols]
        if missing:
            print("  missing columns:", missing[:5], len(missing))
        with open(os.path.join(DATA, "raw_alfred_%s.csv" % code), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["month"] + names)
            for m in sorted(months):
                w.writerow([m[:7]] + [cols[n].get(m, "") for n in names])


if __name__ == "__main__":
    main()

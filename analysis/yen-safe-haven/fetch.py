#!/usr/bin/env python3
"""Download the raw series for "Is the yen still a safe haven?" (slug yen-safe-haven).

Writes docs/data/yen-safe-haven/raw_*.csv with the values each source serves (dates rewritten as YYYY-MM-DD, days with no value left out from single-series files, thousands separators removed and only the needed columns kept from the Ministry of Finance tables):
  raw_DEXJPUS.csv, raw_DEXSZUS.csv, raw_DEXUSEU.csv  Federal Reserve Board H.10 noon buying rates (via ALFRED)
  raw_NASDAQCOM.csv                                   Nasdaq Composite index, daily close (via ALFRED)
  raw_DTWEXBGS.csv, raw_DTWEXAFEGS.csv                Federal Reserve Board H.10 nominal broad and advanced-foreign-economies
                                                      dollar indices, daily, from 2006 (via ALFRED)
  raw_DGS2.csv                                        US Treasury 2-year constant-maturity yield (Board H.15, via ALFRED)
  raw_VIX.csv                                         Cboe VIX index, daily close (Cboe's own history file)
  raw_JGB.csv                                         Japan's Ministry of Finance JGB yield curve, 1Y-10Y
  raw_MOF_weekly_securities.csv                       Japan's Ministry of Finance, International Transactions in
                                                      Securities (weekly, designated major investors), residents'
                                                      net acquisition of foreign securities, 100 million yen
  raw_MOF_IIP.csv                                     Japan's Ministry of Finance, International Investment Position
                                                      of Japan (End of 2025 page): totals, billion yen
Python standard library only; downloads with curl through subprocess (no client-name change).
Run from the repository root:  python3 analysis/yen-safe-haven/fetch.py
Then record the fetch date in docs/data/yen-safe-haven/SOURCES.md and run analyse.py.
"""
import csv
import datetime
import io
import os
import subprocess
import time

SLUG = "yen-safe-haven"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
ALFRED = "https://alfred.stlouisfed.org/graph/alfredgraph.csv?id={code}"
VIX = "https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv"
JGB_HIST = "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv"
MOF_WEEK = "https://www.mof.go.jp/policy/international_policy/reference/itn_transactions_in_securities/week.csv"
IIP = "https://www.mof.go.jp/english/policy/international_policy/reference/iip/e2025.htm"
JGB_CUR = "https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/jgbcme.csv"


def get(url, encoding="utf-8"):
    for attempt in range(4):
        r = subprocess.run(["curl", "-sSL", "--max-time", "120", "-f", url], capture_output=True)
        if r.returncode == 0 and r.stdout:
            return r.stdout.decode(encoding, errors="replace")
        if attempt == 3:
            raise RuntimeError(f"{url}: {r.stderr.decode()[:200]}")
        time.sleep(5 * (attempt + 1))


def write(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"{name:20s} {len(rows):6d} rows  {rows[0][0]} to {rows[-1][0]}")


def alfred(code):
    rows = list(csv.reader(io.StringIO(get(ALFRED.format(code=code)))))
    assert rows[0][0] == "observation_date" and rows[0][1].startswith(code + "_"), rows[0]
    vintage = rows[0][1].split("_")[-1]
    out = [(d, v) for d, v in rows[1:] if v not in ("", ".")]
    write(f"raw_{code}.csv", ["date", "value", "alfred_vintage"], [(d, v, vintage) for d, v in out])


def vix():
    rows = list(csv.reader(io.StringIO(get(VIX))))
    assert rows[0][:5] == ["DATE", "OPEN", "HIGH", "LOW", "CLOSE"], rows[0]
    out = []
    for r in rows[1:]:
        if len(r) >= 5 and r[4]:
            m, d, y = r[0].split("/")
            out.append((f"{y}-{m}-{d}", r[4]))
    write("raw_VIX.csv", ["date", "close"], out)


def jgb():
    out = {}
    for url in (JGB_HIST, JGB_CUR):
        rows = list(csv.reader(io.StringIO(get(url))))
        assert rows[1][:3] == ["Date", "1Y", "2Y"], rows[1]
        for r in rows[2:]:
            if r and r[0][:1].isdigit() and "/" in r[0]:
                y, m, d = r[0].split("/")
                out[f"{int(y):04d}-{int(m):02d}-{int(d):02d}"] = r[1:11]
    keys = sorted(out)
    write("raw_JGB.csv", ["date"] + [f"{k}Y" for k in range(1, 11)], [[k] + out[k] for k in keys])


def mof_weekly():
    """Weekly table: period label like '2026．12．6〜12．12' (Sunday to Saturday). Columns kept: residents' net
    acquisition of foreign equity and fund shares, long-term debt, their subtotal, short-term debt and total."""
    import re
    rows = list(csv.reader(io.StringIO(get(MOF_WEEK, "shift_jis"))))
    assert any("International Transactions in Securities (Weekly" in c for r in rows[:3] for c in r)
    head = ["Acquisition", "Disposition", "Net"] * 2 + ["Net", "Acquisition", "Disposition", "Net", "Net"]
    assert any(r[1:12] == head for r in rows[:20]), "column layout changed"
    out = []
    for r in rows:
        m = re.match(r"\s*(\d{4})．\s*(\d+)．\s*(\d+)〜\s*(?:\d{4}．)?\s*(\d+)．\s*(\d+)", r[0]) if r else None
        if not m:
            continue
        y, m1, d1, m2, d2 = map(int, m.groups())
        start = datetime.date(y, m1, d1)
        end = start + datetime.timedelta(days=6)
        assert (end.month, end.day) == (m2, d2) and start.weekday() == 6, r[0]
        num = lambda c: c.replace(",", "").strip()
        out.append((start.isoformat(), end.isoformat(),
                    num(r[3]), num(r[6]), num(r[7]), num(r[10]), num(r[11])))
    write("raw_MOF_weekly_securities.csv", ["week_start", "week_end", "assets_equity_net", "assets_longterm_debt_net",
          "assets_subtotal_net", "assets_shortterm_debt_net", "assets_total_net"], out)


def iip():
    """The End-of-2025 page prints end-2025 totals first, then end-2024's."""
    import html
    import re
    page = get(IIP)
    page = re.sub(r"(?s)<style.*?</style>|<script.*?</script>", "", page)
    text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", page)))
    assert "International Investment Position of Japan (End of 2025)" in text
    found = {}
    for label in ["Total assets", "Total liabilities", "Net international investment position"]:
        vals = re.findall(re.escape(label) + r" ([0-9,]+)", text)
        assert len(vals) == 2, (label, vals)
        found[label] = [v.replace(",", "") for v in vals]
    rows = [(year, *(found[k][i] for k in found)) for i, year in enumerate(["2025", "2024"])]
    rows.sort()
    for r in rows:
        assert abs(int(r[1]) - int(r[2]) - int(r[3])) <= 1, r   # the page rounds each total
    write("raw_MOF_IIP.csv", ["end_of_year", "total_assets_bn_yen", "total_liabilities_bn_yen",
                              "net_position_bn_yen"], rows)


if __name__ == "__main__":
    os.makedirs(DATA, exist_ok=True)
    for code in ["DEXJPUS", "DEXSZUS", "DEXUSEU", "NASDAQCOM", "DGS2", "DTWEXBGS", "DTWEXAFEGS"]:
        alfred(code)
        time.sleep(4)
    vix()
    jgb()
    mof_weekly()
    iip()

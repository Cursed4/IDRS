"""Fetch BYD Company Limited's (HKEX: 01211) filings from HKEXnews, the Hong Kong exchange's regulatory
filings site, and turn the parts this piece uses into raw CSV files.

Sources (all fetched by this script; nothing typed by hand):
  1. HKEXnews title search (www1.hkexnews.hk/search/titleSearchServlet.do), stock id 2696 (01211 BYD COMPANY):
     the list of every document filed from 1 January 2021.
  2. The PDFs it lists: annual reports FY2021 to FY2025, the 2026 interim report, the third-quarter reports, and the
     monthly "production and sales volume" announcements (January 2021 to the latest month).
Usage:  python3 analysis/byd/fetch.py [--offline]   # writes docs/data/byd/raw_*.csv; PDFs cached in _cache/
"""
import csv, json, os, re, subprocess, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.join(ROOT, "docs", "data", "byd")
BASE = "https://www1.hkexnews.hk"
UA = {"User-Agent": "Mozilla/5.0 (research; IDRS)"}
OFFLINE = "--offline" in sys.argv
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)


def get(url, name):
    path = os.path.join(CACHE, name)
    if not os.path.exists(path):
        if OFFLINE:
            raise SystemExit("not cached: " + name)
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(0.5)
    return path


def doc_list():
    rows = []
    for a, b in [("20210101", "20221231"), ("20230101", "20241231"), ("20250101", "20261219")]:
        url = (BASE + "/search/titleSearchServlet.do?sortDir=0&sortByOptions=DateTime&category=0&market=SEHK"
               "&stockId=2696&documentType=-1&fromDate=%s&toDate=%s&title=&searchType=0&t1code=-2&t2Gcode=-2"
               "&t2code=-2&rowRange=1000&lang=E" % (a, b))
        d = json.load(open(get(url, "list_%s_%s.json" % (a, b))))
        res = json.loads(d["result"])
        assert len(res) == int(d["recordCnt"]) or len(res) == 1000, (a, b, len(res), d["recordCnt"])
        assert len(res) < 1000, "window too wide"
        for x in res:
            rows.append({"date": "%s-%s-%s" % (x["DATE_TIME"][6:10], x["DATE_TIME"][3:5], x["DATE_TIME"][:2]),
                         "title": " ".join(x["TITLE"].split()), "link": BASE + x["FILE_LINK"]})
    return rows


def pick(rows):
    """Choose the documents used: one per report and one per month (the latest filing wins: a revised title replaces)."""
    want = {}
    for r in sorted(rows, key=lambda r: r["date"]):
        t = r["title"].upper()
        if not r["link"].lower().endswith(".pdf"):
            continue
        m = re.search(r"PRODUCTION AND SALES VOLUME FOR ([A-Z]+) (\d{4})$", t)
        if m and "VOLUNTARY ANNOUNCEMENT" in t:
            mon = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER",
                   "NOVEMBER", "DECEMBER"].index(m.group(1)) + 1
            key = "vol_%s-%02d" % (m.group(2), mon)
            if key in want:  # two filings under one title (September 2025): keep both, the parser takes the one with the table
                key = key + "b"
            want[key] = r
            continue
        m = re.match(r"^(?:ANNUAL REPORT (\d{4})|(\d{4}) ANNUAL REPORT)$", t)
        if m:
            want["ar_%s" % (m.group(1) or m.group(2))] = r
            continue
        m = re.match(r"^(\d{4}) (INTERIM REPORT|THIRD QUARTERLY REPORT|FIRST QUARTERLY REPORT)$", t)
        if m:
            kind = {"INTERIM REPORT": "h1", "THIRD QUARTERLY REPORT": "q3", "FIRST QUARTERLY REPORT": "q1"}[m.group(2)]
            want["%s_%s" % (kind, m.group(1))] = r
    return want


EXTRA = {  # documents outside the title patterns above
    "mr_2026-11": BASE + "/listedco/listconews/sehk/2026/1201/2026120102412.pdf",  # monthly return, November 2026 (share counts)
    # two rivals' first-half 2026 filings on HKEXnews: Geely Automobile (00175) interim results announcement,
    # Great Wall Motor (02333) 2026 interim report
    "geely_h1_2026": BASE + "/listedco/listconews/sehk/2026/0817/2026081700257.pdf",
    "gwm_h1_2026": BASE + "/listedco/listconews/sehk/2026/0825/2026082500606.pdf",
    "quote_2026-12-18": "https://www.hkex.com.hk/eng/stat/smstat/dayquot/d261218e.htm",  # HKEX daily quotations, 18 Dec 2026
}


def main():
    rows = doc_list()
    with open(os.path.join(OUT, "raw_hkex_documents_all.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, ["date", "title", "link"]); w.writeheader(); w.writerows(rows)
    want = pick(rows)
    with open(os.path.join(OUT, "raw_documents_used.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["key", "filed", "title", "link"])
        for k in sorted(want):
            w.writerow([k, want[k]["date"], want[k]["title"], want[k]["link"]])
    for k in sorted(want):
        p = get(want[k]["link"], k + ".pdf")
        txt = p[:-4] + ".txt"
        if not os.path.exists(txt):
            subprocess.run(["pdftotext", "-layout", p, txt], check=True)
    for k, u in EXTRA.items():
        p = get(u, k + (".pdf" if u.endswith(".pdf") else ".htm"))
        if p.endswith(".pdf") and not os.path.exists(p[:-4] + ".txt"):
            subprocess.run(["pdftotext", "-layout", p, p[:-4] + ".txt"], check=True)
    print(len(rows), "documents listed;", len(want), "used:", ", ".join(sorted(want)))


if __name__ == "__main__":
    main()

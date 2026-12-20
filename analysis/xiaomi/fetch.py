"""Fetch Xiaomi Corporation's (HKEX: 01810) filings from HKEXnews, the Hong Kong exchange's regulatory filings site.

Sources (all fetched by this script; nothing typed by hand):
  1. HKEXnews title search (www1.hkexnews.hk/search/titleSearchServlet.do), stock id 190371 (01810 XIAOMI-W):
     the list of every document filed from 1 January 2021.
  2. The PDFs it lists: every quarterly and annual results announcement (Q1 2021 to Q3 2026), annual reports
     FY2020 to FY2025 and interim reports 2021 to 2026.
  3. Xiaomi's monthly return for November 2026 (shares in issue), HKEX daily quotations for 18 December 2026, and
     Samsung Electronics' quarterly earnings presentations 2024 Q1 to 2026 Q3 (samsung.com investor relations).
Usage:  python3 analysis/xiaomi/fetch.py [--offline]   # PDFs and text cached in analysis/xiaomi/_cache/ (not committed)
Writes docs/data/xiaomi/raw_hkex_documents_all.csv and raw_documents_used.csv. analyse.py parses the cached text.
"""
import csv, json, os, re, subprocess, sys, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.join(ROOT, "docs", "data", "xiaomi")
BASE = "https://www1.hkexnews.hk"
UA = {"User-Agent": "Mozilla/5.0 (research; IDRS)"}
OFFLINE = "--offline" in sys.argv
STOCK_ID = 190371
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)


def get(url, name):
    path = os.path.join(CACHE, name)
    if not os.path.exists(path):
        if OFFLINE:
            raise SystemExit("not cached: " + name)
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=90) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(0.5)
    return path


def doc_list():
    rows = []
    for a, b in [("20210101", "20221231"), ("20230101", "20241231"), ("20250101", "20261220")]:
        url = (BASE + "/search/titleSearchServlet.do?sortDir=0&sortByOptions=DateTime&category=0&market=SEHK"
               "&stockId=%d&documentType=-1&fromDate=%s&toDate=%s&title=&searchType=0&t1code=-2&t2Gcode=-2"
               "&t2code=-2&rowRange=1000&lang=E" % (STOCK_ID, a, b))
        d = json.load(open(get(url, "list_%s_%s.json" % (a, b))))
        res = json.loads(d["result"])
        assert len(res) == int(d["recordCnt"]) and len(res) < 1000, (a, b, len(res), d["recordCnt"])
        for x in res:
            rows.append({"date": "%s-%s-%s" % (x["DATE_TIME"][6:10], x["DATE_TIME"][3:5], x["DATE_TIME"][:2]),
                         "title": " ".join(x["TITLE"].split()), "link": BASE + x["FILE_LINK"]})
    return rows


def pick(rows):
    """One document per report: results announcements by quarter, annual reports, interim reports."""
    want = {}
    for r in sorted(rows, key=lambda r: r["date"]):
        t = r["title"].upper()
        if not r["link"].lower().endswith(".pdf"):
            continue
        m = re.match(r"^ANNUAL RESULTS ANNOUNCEMENT FOR THE YEAR ENDED DECEMBER 31, (\d{4})$", t)
        if m:
            want["ra_%s-Q4" % m.group(1)] = r; continue
        m = re.match(r"^RESULTS ANNOUNCEMENT FOR THE THREE (?:AND (?:SIX|NINE) )?MONTHS ENDED "
                     r"(MARCH 31|JUNE 30|SEPTEMBER 30), (\d{4})$", t)
        if m:
            q = {"MARCH 31": "Q1", "JUNE 30": "Q2", "SEPTEMBER 30": "Q3"}[m.group(1)]
            want["ra_%s-%s" % (m.group(2), q)] = r; continue
        m = re.match(r"^(\d{4}) ANNUAL REPORT$", t)
        if m:
            want["ar_%s" % m.group(1)] = r; continue
        m = re.match(r"^(\d{4}) INTERIM REPORT$", t)
        if m:
            want["ir_%s" % m.group(1)] = r
    return want


EXTRA = {  # documents outside Xiaomi's quarterly and annual reports
    "mr_2026-11.pdf": BASE + "/listedco/listconews/sehk/2026/1204/2026120401850.pdf",  # monthly return, November 2026
    "quote_2026-12-18.htm": "https://www.hkex.com.hk/eng/stat/smstat/dayquot/d261218e.htm",  # HKEX daily quotations
}
for _y in (2024, 2025, 2026):  # Samsung Electronics quarterly earnings presentations
    for _q in (1, 2, 3, 4):
        if (_y, _q) <= (2026, 3):
            EXTRA["samsung_%d_%dQ.pdf" % (_y, _q)] = ("https://images.samsung.com/is/content/samsung/assets/global/ir/docs/"
                                                    "%d_%dQ_conference_eng.pdf" % (_y, _q))


def main():
    for name, url in EXTRA.items():
        p = get(url, name)
        if p.endswith(".pdf") and not os.path.exists(p[:-4] + ".txt"):
            subprocess.run(["pdftotext", "-layout", p, p[:-4] + ".txt"], check=True)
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
    print(len(rows), "documents listed;", len(want), "used:", ", ".join(sorted(want)))


if __name__ == "__main__":
    main()

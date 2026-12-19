"""Fetch the raw data for "Are the first US jobs figures too high when hiring slows?" (payroll-revisions).

Downloads, with no key:
  - Federal Reserve Bank of Philadelphia, Real-Time Data Set for Macroeconomists, nonfarm payroll
    employment (EMPLOY): every monthly vintage from 1964:M12 (employMvMd.xlsx), and the bank's own
    table of first-, second- and third-release monthly changes (employ_level_first_second_third.xlsx);
  - NBER-based US recession indicator (USREC) from ALFRED (St Louis Fed), vintage 1 December 2026.
Writes docs/data/payroll-revisions/raw_*.csv. The downloaded files are kept in analysis/payroll-revisions/_cache/.
Usage: python3 analysis/payroll-revisions/fetch.py [--offline]
"""
import csv, os, re, subprocess, sys, zipfile
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.join(ROOT, "docs", "data", "payroll-revisions")
PHIL = "https://www.philadelphiafed.org/-/media/FRBP/Assets/Surveys-And-Data/real-time-data/data-files/xlsx/"
FILES = {
    "employMvMd.xlsx": PHIL + "employMvMd.xlsx",
    "employ_level_first_second_third.xlsx": PHIL + "employ_level_first_second_third.xlsx",
    "usrec_alfred_20261201.csv": "https://alfred.stlouisfed.org/graph/alfredgraph.csv?id=USREC&vintage_date=2026-12-01",
}
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def get(name, url):
    path = os.path.join(CACHE, name)
    if "--offline" in sys.argv and os.path.exists(path):
        return path
    r = subprocess.run(["curl", "-s", "-f", "-L", "-o", path, url], timeout=300)
    if r.returncode != 0:
        sys.exit("download failed: " + url)
    return path


def xlsx_rows(path, sheet):
    """Rows of one worksheet as lists of strings (stdlib only; openpyxl rejects this workbook's properties)."""
    z = zipfile.ZipFile(path)
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(NS + "si"):
            ss.append("".join(t.text or "" for t in si.iter(NS + "t")))
    rows = []
    for r in ET.fromstring(z.read("xl/worksheets/" + sheet)).iter(NS + "row"):
        row = {}
        for c in r.findall(NS + "c"):
            col = re.match(r"[A-Z]+", c.get("r")).group()
            v = c.find(NS + "v")
            if v is None:
                isn = c.find(NS + "is")
                val = "".join(x.text or "" for x in isn.iter(NS + "t")) if isn is not None else ""
            else:
                val = ss[int(v.text)] if c.get("t") == "s" else v.text
            row[col] = val
        rows.append(row)
    return rows


def colnum(s):
    n = 0
    for ch in s:
        n = n * 26 + ord(ch) - 64
    return n


def main():
    os.makedirs(CACHE, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    p = {k: get(k, u) for k, u in FILES.items()}

    # 1. Every vintage, levels (thousands, seasonally adjusted). Observation months from 1964:01.
    rows = xlsx_rows(p["employMvMd.xlsx"], "sheet1.xml")
    hdr = rows[0]
    cols = sorted([c for c in hdr if c != "A"], key=colnum)
    with open(os.path.join(OUT, "raw_philfed_employ_vintages.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["month"] + [hdr[c] for c in cols])
        n = 0
        for r in rows[1:]:
            m = r.get("A", "")
            if not re.match(r"\d{4}:\d{2}$", m) or m < "1964:01":
                continue
            vals = []
            for c in cols:
                v = r.get(c, "")
                vals.append("" if v in ("", "#N/A") else ("%.0f" % float(v) if float(v) == int(float(v)) else v))
            w.writerow([m.replace(":", "-")] + vals)
            n += 1
    print("vintages:", len(cols), hdr[cols[0]], "to", hdr[cols[-1]], "; months:", n)

    # 2. The Philadelphia Fed's own first/second/third/most recent monthly changes (cross-check).
    rows = xlsx_rows(p["employ_level_first_second_third.xlsx"], "sheet2.xml")
    with open(os.path.join(OUT, "raw_philfed_employ_first_second_third.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["month", "first", "second", "third", "most_recent"])
        n = 0
        for r in rows:
            m = r.get("A", "")
            if not re.match(r"\d{4}:\d{2}$", m):
                continue
            vals = ["" if r.get(c, "") in ("", "#N/A") else "%g" % float(r[c]) for c in "BCDE"]
            w.writerow([m.replace(":", "-")] + vals)
            n += 1
    print("first/second/third rows:", n)

    # 3. Recession indicator (NBER dates via FRED/ALFRED), monthly.
    with open(p["usrec_alfred_20261201.csv"]) as f, open(os.path.join(OUT, "raw_usrec.csv"), "w", newline="") as g:
        rd = csv.reader(f)
        next(rd)
        w = csv.writer(g)
        w.writerow(["month", "usrec"])
        for d, v in rd:
            if d >= "1960-01-01":
                w.writerow([d[:7], v])


if __name__ == "__main__":
    main()

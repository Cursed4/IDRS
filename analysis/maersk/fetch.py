"""Fetch A.P. Moller - Maersk's own quarterly-figures workbooks and reports, and write raw CSVs.

Source: investor.maersk.com, Financials > Financial reports (company publications).
Usage:  python analysis/maersk/fetch.py            # download (cached) and write docs/data/maersk/*.csv

The workbooks ("Maersk Quarterly Figures Q1 YYYY to Qn YYYY") each cover two years of quarters.
Each quarter is taken from the NEWEST workbook that contains it (later workbooks carry restatements).
"""
import csv
import os
import re
import sys
import urllib.request

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.join(ROOT, "docs", "data", "maersk")
BASE = "https://investor.maersk.com/static-files/"

# (file id, saved name, label) - oldest first; newer workbooks override older ones quarter by quarter.
WORKBOOKS = [
    ("d2de5c17-8530-4e80-b4c0-4258bcf098dd", "qf_2020_2021.xlsx", "Quarterly Figures Q1 2020 to Q4 2021"),
    ("f1f1eb0c-e36a-4750-b684-077418b4a59f", "qf_2021_2022.xlsx", "Quarterly Figures Q1 2021 to Q4 2022"),
    ("843d6500-bf7f-4ccc-88e6-c6a01e4a4e39", "qf_2022_2023.xlsx", "Quarterly Figures Q1 2022 to Q4 2023"),
    ("14a19ec3-7d78-480b-b01b-dfcf3ab07a92", "qf_2023_2024.xlsx", "Quarterly Figures Q1 2023 to Q4 2024"),
    ("d3d55c55-dbbe-4f21-9fdc-e0095858da32", "qf_2024_2025.xlsx", "Quarterly Figures Q1 2024 to Q4 2025"),
    ("e5f6111d-4e7c-4f90-bc2f-b8789571bf1a", "qf_2025_q3_2026.xlsx", "Quarterly Figures Q1 2025 to Q3 2026"),
]
REPORTS = [
    ("75fac9de-c2cc-421c-8eaf-17d5c5d86135", "ar2025.pdf", "Annual Report 2025"),
    ("31bf05a1-6f0c-4fbd-a3c7-3f58e044f668", "ar2024.pdf", "Annual Report 2024"),
    ("3676346f-38c4-430d-8c28-054919aec478", "ar2023.pdf", "Annual Report 2023"),
    ("8e9851f1-bcd2-425b-a588-7a39f0c6e302", "ar2022.pdf", "Annual Report 2022"),
    ("d2b58e5f-0772-4ec3-8a62-49533c45d4d1", "q3_2026.pdf", "Interim Report Q3 2026"),
]
# the Q3 2026 financial presentation sits under a different path
PRESENTATION = ("https://investor.maersk.com/system/files-encrypted/nasdaq_kms/assets/2026/11/04/21-10-45/"
                "maersk_q3_2026_financial_presentation.pdf", "q3_2026_pres.pdf")


def get(fid, name):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name)
    if not os.path.exists(path) or os.path.getsize(path) < 1000:
        with urllib.request.urlopen(BASE + fid, timeout=180) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def norm(s):
    s = str(s or "").replace("\u2019", "'").replace("\xa0", " ")
    s = re.sub(r"\s+", " ", s).strip()
    if not re.fullmatch(r"Q[1-4]", s):
        s = re.sub(r"(?<=[A-Za-z)\s])\d$", "", s).strip()  # footnote digits after labels
    return s


SEGMENTS = (("OCEAN", "Ocean"), ("LOGISTICS", "Logistics & Services"), ("TERMINALS", "Terminals"),
            ("TOWAGE", "Towage & Maritime Services"), ("MANUFACTURING", "Manufacturing & Others"))


def canon(title):
    t = str(title).upper()
    for word, name in SEGMENTS:
        if word in t:
            return name
    return None


def parse_quarterly(path):
    """Return {(block, label): {quarter: value}} from 'Quarterly figures USD'."""
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    ws = wb["Quarterly figures USD"]
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    out = {}
    block = section = None
    years = cols = None
    year_row = None
    for r in rows:
        cells = [c for c in r]
        texts = [norm(c) for c in cells]
        nonempty = [c for c in cells if c is not None and norm(c) != ""]
        if len(nonempty) == 1 and isinstance(nonempty[0], str) and nonempty[0].strip().isupper():
            section = canon(nonempty[0])
            continue
        if nonempty and all(isinstance(c, (int, float)) and 2000 < c < 2100 for c in nonempty):
            year_row = cells
            continue
        if "Q1" in texts and ("Q4" in texts or "Q2" in texts):
            first = texts[[i for i, t in enumerate(texts) if t][0]]
            block = "Group" if first.lower() == "income statement" else (canon(first) or section or first)
            # map column -> quarter label, carrying the year forward
            cols = {}
            yr = None
            for i, t in enumerate(texts):
                if year_row is not None and i < len(year_row) and isinstance(year_row[i], (int, float)):
                    yr = int(year_row[i])
                if re.fullmatch(r"Q[1-4]", t):
                    cols[i] = t
            # years: a year label sits above the Q4/full-year column of its year (or the last column)
            yrs = sorted((i, int(c)) for i, c in enumerate(year_row or []) if isinstance(c, (int, float)) and 2000 < c < 2100)
            qcols = sorted(cols)
            mapping = {}
            for i in qcols:
                # the year of a quarter column = first year label at or to the right of it,
                # but within the same year group (groups are separated by a 'Full year' column)
                cand = [y for (j, y) in yrs if j >= i]
                mapping[i] = None if not cand else cand[0]
            # fix: quarters after the last full-year column belong to the last year label
            cols = {i: f"{mapping[i]}-{cols[i]}" for i in qcols if mapping[i]}
            continue
        if block and cols:
            label = next((t for t in texts if t), "").replace("Profit/loss before financial items", "Profit before financial items")
            if not label:
                continue
            vals = {}
            for i, q in cols.items():
                v = cells[i] if i < len(cells) else None
                if isinstance(v, (int, float)):
                    vals[q] = float(v)
            if vals:
                key = (block, label)
                if key not in out:
                    out[key] = vals
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    merged = {}
    for fid, name, label in WORKBOOKS:
        p = get(fid, name)
        data = parse_quarterly(p)
        for key, vals in data.items():
            merged.setdefault(key, {}).update(vals)  # newer workbook overrides
        print(name, len(data), "rows", file=sys.stderr)
    for fid, name, label in REPORTS:
        get(fid, name)
    pres = os.path.join(CACHE, PRESENTATION[1])
    if not os.path.exists(pres):
        with urllib.request.urlopen(PRESENTATION[0], timeout=180) as r, open(pres, "wb") as f:
            f.write(r.read())
    quarters = sorted({q for v in merged.values() for q in v})
    with open(os.path.join(OUT, "quarterly_figures.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["block", "item"] + quarters)
        for (block, label), vals in merged.items():
            w.writerow([block, label] + [("%g" % vals[q]) if q in vals else "" for q in quarters])
    print("quarters", quarters[0], "to", quarters[-1], file=sys.stderr)


if __name__ == "__main__" and "--zim" not in sys.argv:
    main()


# ---- ZIM (comparison carrier): quarterly press releases from investors.zim.com (Q4 feed) ----
ZIM_FEED = ("https://investors.zim.com/feed/FinancialReport.svc/GetFinancialReportList?apiKey=BF185719B0464B3CB809D23926182246"
            "&LanguageId=1&reportTypeList=&reportSubTypeList=&year=-1&pageSize=-1&pageNumber=0&includeTags=true&excludeSelection=1")


def zim():
    """Write docs/data/maersk/zim_quarterly.csv: carried volume (K TEU) and average freight rate ($/TEU) per quarter,
    the first (current-quarter) figure of each release's highlights table."""
    import json
    import subprocess
    d = os.path.join(CACHE, "zim")
    os.makedirs(d, exist_ok=True)
    feed = os.path.join(d, "zimf.json")
    if not os.path.exists(feed):
        with urllib.request.urlopen(ZIM_FEED, timeout=60) as r, open(feed, "wb") as f:
            f.write(r.read())
    reports = json.load(open(feed))["GetFinancialReportListResult"]
    qn = {"First": 1, "Second": 2, "Third": 3, "Fourth": 4}
    rows = []
    prior = {}   # each release also prints the same quarter a year earlier: used as a check
    for rep in reports:
        m = re.match(r"(First|Second|Third|Fourth) Quarter (\d{4})", rep["ReportTitle"])
        if not m or int(m.group(2)) < 2021:
            continue
        doc = next((x for x in rep["Documents"] if x["DocumentTitle"] == "Press Release"), None)
        if not doc:
            continue
        name = "zim_%s_q%d" % (m.group(2), qn[m.group(1)])
        pdf = os.path.join(d, name + ".pdf")
        if not os.path.exists(pdf):
            with urllib.request.urlopen(doc["DocumentPath"], timeout=60) as r, open(pdf, "wb") as f:
                f.write(r.read())
        txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout

        def first(label_re):
            for line in txt.splitlines():
                if re.match(r"\s*" + label_re, line):
                    nums = re.findall(r"\(?\d[\d,]*\)?", line.split("..")[-1] if ".." in line else line[40:])
                    return float(nums[0].replace(",", "").replace("(", "-").replace(")", ""))
            raise ValueError(name + ": " + label_re)

        def second(label_re):
            for line in txt.splitlines():
                if re.match(r"\s*" + label_re, line):
                    nums = re.findall(r"\d[\d,]*", line.split("..")[-1] if ".." in line else line[40:])
                    return float(nums[1].replace(",", ""))

        q = f"{m.group(2)}-Q{qn[m.group(1)]}"
        rows.append((q, first(r"Carried volume"), first(r"Average freight rate \("), doc["DocumentPath"]))
        prior[f"{int(m.group(2)) - 1}-Q{qn[m.group(1)]}"] = (second(r"Carried volume"), second(r"Average freight rate \("))
    rows.sort()
    for q, vol_, rate_, _ in rows:
        if q in prior:
            assert prior[q] == (vol_, rate_), (q, prior[q], vol_, rate_)
    with open(os.path.join(OUT, "zim_quarterly.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["quarter", "carried_volume_k_teu", "avg_freight_rate_usd_per_teu", "source_pdf"])
        for r in rows:
            w.writerow([r[0], "%g" % r[1], "%g" % r[2], r[3]])
    print("zim", rows[0][0], "to", rows[-1][0], len(rows), file=sys.stderr)


if __name__ == "__main__" and "--zim" in sys.argv:
    zim()

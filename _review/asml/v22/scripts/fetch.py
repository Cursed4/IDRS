#!/usr/bin/env python3
"""Download the source documents for the ASML deep dive and extract the figures that can be read as text.

    python analysis/asml/fetch.py            download (if not cached) and write the raw CSV files
    python analysis/asml/fetch.py --offline  use the cached documents only

Needs `curl` and `pdftotext` (poppler) on the path. Documents are cached in analysis/asml/_cache/ (not committed:
the PDFs are large and are the publishers' own files; their addresses are in SOURCES below and in
docs/data/asml/SOURCES.md).

Written by this script (docs/data/asml/):
  raw_asml_quarterly.csv        quarterly figures parsed from ASML's "Financial statements US GAAP" releases
  raw_asml_annual.csv           five-year table parsed from ASML's results presentations
  raw_asml_share_price.csv      daily closing prices from Euronext Amsterdam
  raw_asml_shares_admitted.csv  shares admitted to trading, from Euronext
  raw_nikon_units.csv           Nikon's semiconductor lithography unit sales, parsed from its business data sheets
  raw_canon_quarterly_units.csv Canon's quarterly KrF and i-line units and full-year projections (run 54)
  raw_nikon_quarterly_units.csv Nikon's units by technology at each quarterly report (run 54)

Typed by hand from the same documents, because the figures sit in chart images or in sentences
(checked by sums in analyse.py, see docs/data/asml/SOURCES.md):
  raw_asml_breakdown.csv, raw_asml_enduse.csv, raw_asml_concentration.csv, raw_asml_other.csv, raw_canon_units.csv,
  raw_asml_halfyear_regions.csv, raw_asml_halfyear_mix.csv, raw_asml_quarterly_regions.csv, raw_asml_tax_report.csv

investor.asml.com and sec.gov refuse automated requests (HTTP 403), so nothing is fetched from them. The same
documents are taken from Euronext's regulated-news archive (the exchange ASML is listed on) and from ASML's own
document host, ourbrand.asml.com.
"""
import csv
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.join(ROOT, "docs", "data", "asml")
OFFLINE = "--offline" in sys.argv

EURONEXT = "https://live.euronext.com"
# Euronext company press release ids for ASML (ISIN NL0010273215), each with the statements PDF attached.
RELEASES = {
    "2023Q4": "12348666", "2024Q1": "12409630", "2024Q2": "12475270", "2024Q3": "12535324", "2024Q4": "12609198",
    "2025Q1": "12678997", "2025Q2": "12762587", "2025Q3": "12840568", "2025Q4": "12859217",
    "2026Q1": "12877183", "2026Q2": "12898999", "2026Q3": "12916206",
}
SOURCES = {
    "deck_fy2025.pdf": "https://ourbrand.asml.com/m/e333f07a490e187a/original/2026_01_28-Presentation-ASML-Press-Conference-Q4FY2025.pdf",
    "deck_fy2024.pdf": "https://ourbrand.asml.com/m/62a213cac2117ee6/original/2025_01_29-Presentation-Investor-Relations-Q4-FY-2024.pdf",
    "ar2025_strategic.pdf": "https://ourbrand.asml.com/m/8ab959d4926657b/original/asml-2025-annual-report-strategic-report-section.pdf",
    "ar2025_financial.pdf": "https://ourbrand.asml.com/m/419103cb23dfeaa4/original/asml-2025-annual-report-financial-performance-section.pdf",
    "ar2024_strategic.pdf": "https://ourbrand.asml.com/m/5f0bf644f7e26c9a/original/2024-Strategic-report-section.pdf",
    # statutory interim reports (EU-IFRS): first-half sales by region, by class of machine and by end use
    "interim_2026.pdf": "https://ourbrand.asml.com/asset/468514ab-2a25-42be-a284-1560ebebcb6a/Statutory-Interim-Report-2026.pdf",
    "interim_2025.pdf": "https://ourbrand.asml.com/m/784b926ec79db1d4/original/asml-2025-statutory-interim-report.pdf",
    "interim_2024.pdf": "https://ourbrand.asml.com/m/6da40511fe722a23/original/Statutory-Interim-Report-2024.pdf",
    # quarterly investor presentations: machine sales by ship-to region, by class and by end use, each quarter
    # (chart images: typed into raw_asml_quarterly_regions.csv; Q4 of 2024 and 2025 are in the two full-year decks above)
    "deck_2024Q2.pdf": "https://ourbrand.asml.com/m/47f7fb0b4fabfc6d/original/Presentation-Investor-Relations-Q2-2024.pdf",
    "deck_2024Q3.pdf": "https://ourbrand.asml.com/m/53b8b4761032208c/original/Presentation-Investor-Relations-Q3-2024.pdf",
    "deck_2025Q1.pdf": "https://ourbrand.asml.com/m/4911d1a455422b3f/original/Presentation-Investor-Relations-Q1-2025.pdf",
    "deck_2025Q2.pdf": "https://ourbrand.asml.com/m/39670b708ea03976/original/2025_07_16_Presentation-Investor-Relations-Q2-2025.pdf",
    "deck_2025Q3.pdf": "https://ourbrand.asml.com/m/4beae8fbfeefabee/original/2025_10_15_Presentation-Investor-Relations-Q3-2025.pdf",
    "deck_2026Q1.pdf": "https://ourbrand.asml.com/asset/d7b914e6-fdd1-4262-b805-d80f3efcb39a/2026_04_15_Presentation-Investor-Relations-Q1-2026.pdf",
    "deck_2026Q2.pdf": "https://ourbrand.asml.com/asset/9078cf4d-91fd-4dd9-a5d5-d1caab6dc046/2026_07_15_Presentation-Investor-Relations-Q2-2026.pdf",
    # tax reports: net external sales by country of the selling entity, full years (a cross-check on the share-derived full years)
    "tax_2024.pdf": "https://ourbrand.asml.com/m/44f4524a27c502a9/original/2024-Tax-Report.pdf",
    "tax_2025.pdf": "https://ourbrand.asml.com/m/642da1f825f36c01/original/asml-2025-tax-report.pdf",
    "canon_conf2025e.pdf": "https://global.canon/en/ir/conference/pdf/conf2025e.pdf",
    "canon_conf2025e-note.pdf": "https://global.canon/en/ir/conference/pdf/conf2025e-note.pdf",
    "canon_conf2024e.pdf": "https://global.canon/en/ir/conference/pdf/conf2024e.pdf",
    "canon_conf2023e.pdf": "https://global.canon/en/ir/conference/pdf/conf2023e.pdf",
    "canon_conf2022e.pdf": "https://global.canon/en/ir/conference/pdf/conf2022e.pdf",
    "canon_supp_2025.pdf": "https://global.canon/en/ir/results/2025/rslt2025-s.pdf",
}
NIKON = "https://www.nikon.com/content/dam/web-assets/nikoncom/company/local/global/en/ir/ir_library/result/pdf/{y}/{yy}_4qf_d_e.pdf"
for _y in (2022, 2023, 2024, 2025, 2026):
    SOURCES[f"nikon_data_{_y}.pdf"] = NIKON.format(y=_y, yy=str(_y)[2:])
for _q, _y in (("q1", 2025), ("q2", 2025), ("q3", 2025), ("q1", 2026), ("q2", 2026), ("q3", 2026)):
    SOURCES[f"canon_conf{_y}{_q}e.pdf"] = f"https://global.canon/en/ir/conference/pdf/conf{_y}{_q}e.pdf"
NIKON_Q = "https://www.nikon.com/content/dam/web-assets/nikoncom/company/local/global/en/ir/ir_library/result/pdf/{y}/{f}.pdf"
NIKON_QFILES = (("2025", "25_3qf_d_e"), ("2026", "26_2qf_d_e"), ("2026", "26_3qf_d_e"), ("2027", "27_2qf_d_e"))
for _y, _f in NIKON_QFILES:
    SOURCES[f"nikon_{_f}.pdf"] = NIKON_Q.format(y=_y, f=_f)
PRICE_URL = (EURONEXT + "/en/ajax/AwlHistoricalPrice/getFullDownloadAjax/NL0010273215-XAMS"
             "?format=csv&decimal_separator=.&date_form=d/m/Y&startdate={a}&enddate={b}")


def curl(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        return
    if OFFLINE:
        raise SystemExit(f"not cached: {dest}")
    r = subprocess.run(["curl", "-sSL", "-m", "180", "-o", dest, "-w", "%{http_code}", url], capture_output=True, text=True)
    if r.stdout.strip() != "200":
        raise SystemExit(f"download failed ({r.stdout}): {url}")
    time.sleep(1)


def pages(pdf):
    """Text of each page, layout preserved."""
    txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
    return txt.split("\f")


NUM = r"\(?[\d,]+(?:\.\d+)?\)?|—|–"


def nums(s):
    out = []
    for tok in re.findall(NUM, s):
        if tok in ("—", "–"):
            out.append(0.0)
            continue
        neg = tok.startswith("(")
        v = float(tok.strip("()").replace(",", ""))
        out.append(-v if neg else v)
    return out


MONTH_Q = {"Mar": 1, "Apr": 1, "Jun": 2, "Jul": 2, "Sep": 3, "Oct": 3, "Dec": 4, "Jan": 4}


def quarter_labels(page):
    """Column headers of a quarterly page (five different quarter ends): month/day line, then a line of years.
    Returns None for any other page."""
    lines = page.splitlines()
    for i, l in enumerate(lines):
        ms = re.findall(r"\b(Mar|Apr|Jun|Jul|Sep|Oct|Dec|Jan)[a-z]*\.?\s+\d{1,2},", l)
        if len(ms) >= 5 and len(set(ms[:5])) >= 3:
            for nxt in lines[i + 1:i + 4]:
                ys = re.findall(r"\b(20\d\d)\b", nxt)
                if len(ys) >= 5:
                    return [f"{int(y) - (1 if m == 'Jan' else 0)}Q{MONTH_Q[m]}" for m, y in zip(ms[:5], ys[:5])]
    return None


def row(page, label, n=5):
    """The first n numbers that follow `label` on its line. The label must be followed by a gap (two spaces) or a
    footnote digit and a gap, so that 'Net income' does not match 'Net income as a percentage'. A label starting
    with '^' must begin the line (used for labels that wrap on to a second line)."""
    start = label.startswith("^")
    lab = label.lstrip("^")
    pat = re.compile((r"^\s*" if start else "") + re.escape(lab) + r"(?:\s?\d)?(?:\s?€)?\s{2,}(.*)")
    for l in page.splitlines():
        m = pat.search(l)
        if m:
            v = nums(m.group(1))
            if len(v) >= n:
                return v[:n]
    return None


# key -> labels tried in order (ASML changed the wording and the line breaks of some rows over time)
ROWS = {
    "net_system_sales": ["Net system sales"], "net_service_sales": ["Net service and field option sales"],
    "total_net_sales": ["Total net sales"], "total_cost_of_sales": ["Total cost of sales"], "gross_profit": ["Gross profit"],
    "rd_costs": ["Research and development costs"], "sga_costs": ["Selling, general and administrative costs"],
    "income_from_operations": ["Income from operations"], "net_income": ["^Net income"],
    "eps_basic": ["Basic net income per ordinary share"],
    "gross_margin_pct": ["Gross margin", "Gross profit as a percentage of net sales"],
    "litho_units": ["Sales of lithography systems (in units)"], "net_bookings": ["Net bookings", "Value of booked systems"],
    "payroll_fte": ["Number of payroll employees (in FTEs)", "Number of payroll employees in FTEs"],
    "cash_from_operations": ["Net cash provided by (used in) operating activities", "^operating activities"],
    "purchase_ppe": ["Purchase of property, plant and equipment", "^equipment"],
    "purchase_intangibles": ["Purchase of intangible assets"],
    "dividend_paid": ["Dividend paid"], "purchase_treasury_shares": ["Purchase of treasury shares"],
    "cash_and_equivalents": ["^Cash and cash equivalents"], "short_term_investments": ["^Short-term investments"],
    "accounts_receivable": ["^Accounts receivable, net"],
    "inventories": ["Inventories, net"], "long_term_debt": ["Long-term debt"],
    "contract_liabilities_noncurrent": ["Contract liabilities"],
    "total_equity": ["Total shareholders’ equity", "Total shareholders' equity"],
}
COLS = list(ROWS)
PAGE_KEYS = {  # which rows to read from which kind of quarterly page
    "Net system sales": COLS[:COLS.index("gross_margin_pct")],
    "Sales of lithography systems": COLS[COLS.index("gross_margin_pct"):COLS.index("cash_from_operations")],
    "Purchase of intangible assets": COLS[COLS.index("cash_from_operations"):COLS.index("cash_and_equivalents")],
    "Inventories, net": COLS[COLS.index("cash_and_equivalents"):],
}


def parse_statements(pdf):
    out = {}
    for p in pages(pdf):
        qs = quarter_labels(p)
        if not qs:
            continue
        for marker, keys in PAGE_KEYS.items():  # one PDF page can hold two of the tables
            if marker not in p:
                continue
            for k in keys:
                v = None
                for lab in ROWS[k]:
                    v = row(p, lab)
                    if v is not None:
                        break
                if v is None:
                    continue
                for q, x in zip(qs, v):
                    out.setdefault(q, {})[k] = x
    return out


def fetch_statements():
    data, seen = {}, {}
    for tag, nid in sorted(RELEASES.items()):
        page = os.path.join(CACHE, f"euronext_{tag}.html")
        curl(f"{EURONEXT}/ajax/node/company-press-release/{nid}", page)
        html = open(page, encoding="utf-8").read()
        links = [l for l in re.findall(r'href="([^"]+\.pdf)"', html) if "statements" in l.lower()]
        if not links:
            raise SystemExit(f"no statements PDF in Euronext release {tag}")
        pdf = os.path.join(CACHE, f"asml_statements_{tag}.pdf")
        curl(EURONEXT + links[0], pdf)
        press = [l for l in re.findall(r'href="([^"]+\.pdf)"', html) if "statements" not in l.lower()]
        if press:  # the results press release itself (guidance, backlog, statements by management); read by hand
            curl(EURONEXT + press[0], os.path.join(CACHE, f"asml_press_release_{tag}.pdf"))
        parsed = parse_statements(pdf)
        if not parsed:
            raise SystemExit(f"nothing parsed from {pdf}")
        for q, vals in parsed.items():
            for k, v in vals.items():
                if (q, k) in seen and abs(seen[(q, k)][0] - v) > 0.05 and k != "net_bookings":
                    print(f"  note: {q} {k} restated: {seen[(q, k)][0]} ({seen[(q, k)][1]}) -> {v} ({tag})")
                seen[(q, k)] = (v, tag)
                data.setdefault(q, {})[k] = v
                data[q]["_doc_" + k] = tag
    cols = COLS
    with open(os.path.join(OUT, "raw_asml_quarterly.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["quarter"] + cols + ["latest_release_used"])
        for q in sorted(data):
            d = data[q]
            w.writerow([q] + [("" if k not in d else (f"{d[k]:.0f}" if k in ("litho_units", "payroll_fte") else f"{d[k]:.2f}" if k == "eps_basic" else f"{d[k]:.1f}")) for k in cols]
                       + [d.get("_doc_total_net_sales", "")])
    print(f"raw_asml_quarterly.csv: {len(data)} quarters, {min(data)} to {max(data)}")


ANNUAL = [("total_net_sales", "Total net sales"), ("gross_profit", "Gross profit"), ("gross_margin_pct", "Gross margin %"),
          ("rd_costs", "R&D costs"), ("sga_costs", "SG&A costs"), ("income_from_operations", "Income from operations"),
          ("net_income", "Net income"), ("eps_basic", "Earnings per share (basic)"),
          ("litho_units", "Lithography systems sold (units)"), ("net_bookings", "Net bookings"),
          ("cash_from_operations", "Net cash provided by (used in) operating activities"),
          ("capex_ppe_and_intangibles", "Purchases of property, plant and equipment and intangible assets"),
          ("free_cash_flow", "Free cash flow"), ("cash_and_short_term_investments", "Cash and cash equivalents and short-term investments"),
          ("inventories", "Inventories, net"), ("shareholders_equity", "Shareholders' equity")]


def fetch_annual():
    """Five-year 'Year on Year' tables in ASML's results presentations (January 2025 and January 2026)."""
    data = {}
    for name in ("deck_fy2024.pdf", "deck_fy2025.pdf"):  # later deck overwrites
        pdf = os.path.join(CACHE, name)
        curl(SOURCES[name], pdf)
        for p in pages(pdf):
            if "Year on Year" not in p and "Year End" not in p:
                continue
            years = None
            for l in p.splitlines():
                ys = re.findall(r"\b(20\d\d)\b", l)
                if len(ys) == 5 and len(set(ys)) == 5:
                    years = ys
                    break
            if not years:
                continue
            for k, lab in ANNUAL:
                v = row(p, lab)
                if v is None and "’" not in lab:
                    v = row(p, lab.replace("'", "’"))
                if v is None:
                    continue
                for y, x in zip(years, v):
                    data.setdefault(y, {})[k] = x
                    data[y]["_src_" + k] = name
    cols = [k for k, _ in ANNUAL]
    with open(os.path.join(OUT, "raw_asml_annual.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fiscal_year"] + cols)
        for y in sorted(data):
            d = data[y]
            fmt = lambda k: "" if k not in d else (f"{d[k]:.2f}" if k == "eps_basic" else f"{d[k]:.1f}" if k == "gross_margin_pct" else f"{d[k]:.0f}")
            w.writerow([y] + [fmt(k) for k in cols])
    print(f"raw_asml_annual.csv: fiscal years {min(data)} to {max(data)}")


def fetch_price():
    import datetime as dt
    today = dt.date.today()
    dest = os.path.join(CACHE, f"euronext_price_{today.isoformat()}.csv")
    curl(PRICE_URL.format(a=(today - dt.timedelta(days=400)).isoformat(), b=today.isoformat()), dest)
    rows = []
    for l in open(dest, encoding="utf-8-sig"):
        m = re.match(r"(\d\d)/(\d\d)/(\d{4});([\d.]+);([\d.]+);([\d.]+);([\d.]+);([\d.]+);", l)
        if m:
            rows.append((f"{m.group(3)}-{m.group(2)}-{m.group(1)}", m.group(8)))
    rows.sort()
    with open(os.path.join(OUT, "raw_asml_share_price.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "close_eur"])
        w.writerows(rows)
    print(f"raw_asml_share_price.csv: {len(rows)} days, {rows[0][0]} to {rows[-1][0]}, last close {rows[-1][1]}")


def fetch_shares():
    """Shares admitted to trading, from the 'Trading information' block of the Euronext instrument page."""
    import datetime as dt
    today = dt.date.today().isoformat()
    cached = sorted(f for f in os.listdir(CACHE) if f.startswith("euronext_trading_info_"))
    dest = os.path.join(CACHE, cached[-1] if (OFFLINE and cached) else f"euronext_trading_info_{today}.html")
    curl(EURONEXT + "/en/ajax/getFactsheetInfoBlock/STOCK/NL0010273215-XAMS/fs_tradinginfo_block", dest)
    txt = re.sub(r"<[^>]+>", " ", open(dest, encoding="utf-8").read())
    m = re.search(r"Admitted\s+shares\s+([\d,]+)", txt)
    if not m:
        raise SystemExit("Euronext trading information: admitted shares not found")
    day = re.search(r"(\d{4}-\d\d-\d\d)", os.path.basename(dest)).group(1)
    with open(os.path.join(OUT, "raw_asml_shares_admitted.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date_read", "shares_admitted_to_trading"])
        w.writerow([day, m.group(1).replace(",", "")])
    print("raw_asml_shares_admitted.csv:", day, m.group(1))


def fetch_nikon():
    out = []
    for y in (2022, 2023, 2024, 2025, 2026):
        pdf = os.path.join(CACHE, f"nikon_data_{y}.pdf")
        curl(SOURCES[f"nikon_data_{y}.pdf"], pdf)
        txt = "\n".join(pages(pdf))
        sec = txt.split("Unit Sales of Nikon Semiconductor Lithography Systems by Technology", 1)[1].splitlines()[1:6]
        vals = {}
        for key, pat in (("i_line", r"i-line,? etc\.?"), ("krf", r"KrF"), ("arf_dry", r"ArF(?! imm)"), ("arf_immersion", r"ArF imm\.")):
            for l in sec:
                m = re.search(pat + r"\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)", l)
                if m:
                    vals[key] = int(m.group(4))  # columns: prior 1st half, prior total, 1st half, TOTAL, next-year forecast
                    break
        if len(vals) != 4:
            raise SystemExit(f"Nikon table not parsed for {y}: {vals}")
        out.append([f"year to March {y}", y, vals["i_line"], vals["krf"], vals["arf_dry"], vals["arf_immersion"], sum(vals.values())])
    with open(os.path.join(OUT, "raw_nikon_units.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fiscal_year", "year_ending_march", "i_line", "krf", "arf_dry", "arf_immersion", "total"])
        w.writerows(out)
    print("raw_nikon_units.csv:", [(r[1], r[-1]) for r in out])


def fetch_rivals_quarterly():
    """Canon's quarterly lithography units (semiconductor KrF and i-line, the quarter and the full-year projection)
    from its quarterly results presentations, and Nikon's semiconductor units by technology from its quarterly
    Consolidated Financial and Business Data (run 54). Every cell is parsed from the text, nothing typed."""
    out = []
    for y in (2025, 2026):
        for q in ("q1", "q2", "q3"):
            name = f"canon_conf{y}{q}e.pdf"
            pdf = os.path.join(CACHE, name)
            curl(SOURCES[name], pdf)
            txt = "\n".join(pages(pdf))
            sec = txt.split("Lithography Equipment (Units)", 1)[1].splitlines()[:16]
            got = {}
            for key, pat in (("krf", r"KrF\s+(\d+)\s+(\d+)(?:\s+(\d+))?\s*$"), ("i_line", r"i-line\s+(\d+)\s+(\d+)(?:\s+(\d+))?\s*$")):
                for l in sec:
                    m = re.search(pat, l)
                    if m:
                        got[key] = (int(m.group(1)), int(m.group(2)), int(m.group(3)) if m.group(3) else "")
                        break
            if len(got) != 2:
                raise SystemExit(f"Canon units not parsed: {name} {got}")
            for key in ("krf", "i_line"):
                qn, proj, prev = got[key]
                out.append(["Canon", f"{y}{q.upper()}", key, qn, proj, prev, f"Canon {y} {q.upper()} results presentation material ({name[6:]})"])
    # Canon's fourth quarter and full year 2025 come from the FY2025 presentation (already in SOURCES)
    txt = "\n".join(pages(os.path.join(CACHE, "canon_conf2025e.pdf")))
    sec = txt.split("Lithography Equipment (Units)", 1)[1].splitlines()[:16]
    for key, pat in (("krf", r"KrF\s+(\d+)\s+(\d+)\s+(\d+)\s*$"), ("i_line", r"i-line\s+(\d+)\s+(\d+)\s+(\d+)\s*$")):
        m = next(re.search(pat, l) for l in sec if re.search(pat, l))
        out.append(["Canon", "2025Q4", key, int(m.group(1)), int(m.group(3)), "", "Canon FY2025 results presentation material (conf2025e.pdf); projection is for FY2026; full year 2025: " + m.group(2)])
    with open(os.path.join(OUT, "raw_canon_quarterly_units.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["maker", "quarter", "class", "units_in_quarter", "full_year_projection_this_document", "full_year_projection_previous_document", "document"])
        w.writerows(out)
    print("raw_canon_quarterly_units.csv:", len(out), "rows")
    # Nikon: cumulative units in its fiscal year (April to March) at each report date
    nk = []
    for _y, fname in NIKON_QFILES:
        pdf = os.path.join(CACHE, f"nikon_{fname}.pdf")
        curl(SOURCES[f"nikon_{fname}.pdf"], pdf)
        txt = "\n".join(pages(pdf))
        sec = txt.split("Unit Sales of Nikon Semiconductor Lithography Systems by Technology", 1)[1].splitlines()[1:6]
        fy_end = int(_y)                                       # fiscal year ending March of this year
        for key, pat in (("i_line", r"i-line,? etc\.?"), ("krf", r"KrF"), ("arf_dry", r"ArF(?! imm)"), ("arf_immersion", r"ArF imm\.")):
            l = next(l for l in sec if re.search(pat, l))
            n = [int(x) for x in re.findall(r"\b\d+\b", l[l.index(re.search(pat, l).group(0)) + len(re.search(pat, l).group(0)):])]
            if fname.endswith("3qf_d_e"):
                # columns: prior year 1st half, 3rd quarter, 3 quarters, total | this year 1st half, 3rd quarter, 3 quarters, forecast, forecast
                assert len(n) == 9, (fname, key, n)
                nk.append(["Nikon", f"year to March {fy_end}", "April to December", key, n[6], fname])
                nk.append(["Nikon", f"year to March {fy_end - 1}", "April to March", key, n[3], fname])
            else:
                # columns: prior year 2nd quarter, 1st half, total | this year 2nd quarter, 1st half, forecast(s)
                assert len(n) >= 6, (fname, key, n)
                nk.append(["Nikon", f"year to March {fy_end}", "April to September", key, n[4], fname])
                nk.append(["Nikon", f"year to March {fy_end}", "July to September", key, n[3], fname])
                nk.append(["Nikon", f"year to March {fy_end - 1}", "April to March", key, n[2], fname])
                dates = {"26_2qf_d_e": ("7 August 2025", "6 November 2025"), "27_2qf_d_e": ("6 August 2026", "5 November 2026")}[fname]
                assert len(n) == 7, (fname, key, n)
                nk.append(["Nikon", f"year to March {fy_end}", f"forecast of {dates[0]}", key, n[5], fname])
                nk.append(["Nikon", f"year to March {fy_end}", f"forecast of {dates[1]}", key, n[6], fname])
    with open(os.path.join(OUT, "raw_nikon_quarterly_units.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["maker", "fiscal_year", "months", "class", "units", "document"])
        w.writerows(nk)
    print("raw_nikon_quarterly_units.csv:", len(nk), "rows")


if __name__ == "__main__":
    os.makedirs(CACHE, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    for name, url in SOURCES.items():
        curl(url, os.path.join(CACHE, name))
    fetch_statements()
    fetch_annual()
    fetch_price()
    fetch_shares()
    fetch_nikon()
    fetch_rivals_quarterly()

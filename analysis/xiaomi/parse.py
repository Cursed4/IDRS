"""Parse Xiaomi's quarterly results announcements (cached by fetch.py) into raw quarterly CSVs.

Each announcement's management discussion has a section "<Quarter> of YYYY Compared to/with <same quarter> of YYYY-1".
Within it, the revenue table and the cost-of-sales table list each business line with the current quarter first.
Gross profit is revenue less cost of sales. Shipments, average selling prices (ASP) and vehicle deliveries are read
from the same section's text. Writes docs/data/xiaomi/raw_quarterly_lines.csv and raw_quarterly_units.csv.
Usage: python3 analysis/xiaomi/parse.py
"""
import csv, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.join(ROOT, "docs", "data", "xiaomi")
QN = {"First": "Q1", "Second": "Q2", "Third": "Q3", "Fourth": "Q4"}
QW = {"first": 1, "second": 2, "third": 3, "fourth": 4}
NUM = r"\(?[0-9][0-9,]*\.[0-9]\)?"
LINES = [  # (key, regex for the row label)
    ("smartphones", r"Smartphones?"),
    ("iot", r"IoT and lifestyle products"),
    ("internet", r"Internet services"),
    ("other", r"(?:Others|Other related business(?:es)?)"),
    ("ev_segment", r"(?:Smart EV and other new initiatives|Smart EV, AI and other new initiatives|NEV, AI and other new initiatives)"),
    ("total", r"Total (?:revenue|cost of sales)"),
]


def num(s):
    s = s.replace(",", "")
    return -float(s[1:-1]) if s.startswith("(") else float(s)


def section(txt, q, y):
    """Text of the year-over-year section for quarter q (Q1..Q4) of year y."""
    name = [k for k, v in QN.items() if v == q][0]
    pat = r"\n\s*%s Quarter of %d Compared (?:to|with) %s Quarter of %d\s*\n" % (name, y, name, y - 1)
    m = re.search(pat, txt)
    assert m, (q, y)
    rest = txt[m.end():]
    n = re.search(r"\n\s*(?:First|Second|Third|Fourth) Quarter of \d{4} Compared (?:to|with)", rest)
    return rest[: n.start()] if n else rest


def table_rows(sec):
    """For each line key: list of (current, year-ago) values in order of appearance (revenue table first, then cost)."""
    out = {}
    for key, lab in LINES:
        rows = re.findall(r"\n\s*%s\s{2,}(%s)\s+\(?[0-9.]+%%\)?\s+(%s|—)\s+(?:\(?[0-9.]+%%\)?|—)" % (lab, NUM, NUM), sec)
        out[key] = [(num(a), 0.0 if b == "—" else num(b)) for a, b in rows]  # "—": no such line a year earlier
    return out


def unit_mentions():
    """Every statement of a quarter's smartphone shipments, phone ASP, vehicle deliveries and vehicle ASP, in any
    announcement (later announcements restate the year-ago quarter). Returns {(year, quarter): {field: set(values)}}."""
    import glob, collections
    got = collections.defaultdict(lambda: collections.defaultdict(set))
    Q = r"(first|second|third|fourth) quarter of (20\d\d)"
    for f in sorted(glob.glob(os.path.join(CACHE, "ra_*.txt"))):
        flat = " ".join(open(f, encoding="utf-8", errors="replace").read().split())
        own = os.path.basename(f)[3:10]  # e.g. 2026-Q3
        oy, oq = int(own[:4]), own[5:]
        for sent in re.split(r"(?<=[a-z0-9%])\. ", flat):  # sentences about smartphone shipments only
            if "smartphone shipments" not in sent and "smartphone units" not in sent:
                continue
            for m in re.finditer(r"([0-9]+\.[0-9]) million (?:smartphone )?(?:units )?in the " + Q, sent):
                got[(int(m.group(3)), "Q%d" % QW[m.group(2)])]["shipments_m"].add(float(m.group(1)))
        for m in re.finditer(r"RMB ?((?:[0-9],)?[0-9]{3}\.[0-9]) per unit in the " + Q, flat):
            got[(int(m.group(3)), "Q%d" % QW[m.group(2)])]["asp_rmb"].add(num(m.group(1)))
        for m in re.finditer(r"([0-9]{1,3},[0-9]{3}) units in the " + Q, flat):
            got[(int(m.group(3)), "Q%d" % QW[m.group(2)])]["deliveries"].add(int(m.group(1).replace(",", "")))
        for m in re.finditer(r"In the " + Q + r", (?:deliveries of the Xiaomi SU7 Series reached|we have delivered|"
                             r"we achieved total deliveries of|our deliveries reached) ([0-9]{1,3},[0-9]{3})", flat):
            got[(int(m.group(2)), "Q%d" % QW[m.group(1)])]["deliveries"].add(int(m.group(3).replace(",", "")))
        for m in re.finditer(r"RMB ?([0-9]{3},[0-9]{3}) per unit in the " + Q, flat):
            got[(int(m.group(3)), "Q%d" % QW[m.group(2)])]["ev_asp_rmb"].add(int(m.group(1).replace(",", "")))
        # the quarter's own document, statements without a date in the same clause (first mention = this quarter
        # in Q1-Q3 documents; in Q4 documents the first mention is the full year, so only quarterly-size values)
        m = re.search(r"smartphone shipments (?:in the quarter )?(?:still )?(?:reached|amounted to|were) ([0-9]+\.[0-9]) million", flat)
        if m and float(m.group(1)) < 100:
            got[(oy, oq)]["shipments_m"].add(float(m.group(1)))
        if oq != "Q4":
            m = re.search(r"we achieved total deliveries of ([0-9]{1,3},[0-9]{3}) vehicles", flat)
            if m:
                got[(oy, oq)]["deliveries"].add(int(m.group(1).replace(",", "")))
    return got


def main():
    lines, unit_rows = [], []
    mentions = unit_mentions()
    for y in range(2021, 2027):
        for q in ["Q1", "Q2", "Q3", "Q4"]:
            f = os.path.join(CACHE, "ra_%d-%s.txt" % (y, q))
            if not os.path.exists(f):
                continue
            txt = open(f, encoding="utf-8", errors="replace").read()
            sec = section(txt, q, y)
            rows = table_rows(sec)
            for key, _ in LINES:
                r = rows[key]
                if not r:
                    continue
                assert len(r) >= 2, (y, q, key, r)
                (rev, rev_ya), (cost, cost_ya) = r[0], r[1]
                lines.append({"quarter": "%d-%s" % (y, q), "line": key, "revenue_rmb_m": rev, "cost_of_sales_rmb_m": cost,
                              "revenue_year_ago_as_reported_then_rmb_m": rev_ya,
                              "cost_year_ago_as_reported_then_rmb_m": cost_ya,
                              "source": "ra_%d-%s" % (y, q)})
            u = {"quarter": "%d-%s" % (y, q), "source": "ra_%d-%s and later announcements" % (y, q)}
            for fld, vals in mentions.get((y, q), {}).items():
                assert len(vals) == 1, (y, q, fld, vals)  # every statement of the figure agrees
                u[fld] = list(vals)[0]
            unit_rows.append(u)
    with open(os.path.join(OUT, "raw_quarterly_lines.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, list(lines[0].keys())); w.writeheader(); w.writerows(lines)
    with open(os.path.join(OUT, "raw_quarterly_units.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, ["quarter", "shipments_m", "asp_rmb", "deliveries", "ev_asp_rmb", "source"])
        w.writeheader(); w.writerows(unit_rows)
    print(len(lines), "line rows;", len(unit_rows), "quarters")


# ---------------------------------------------------------------------------------------------------------------
# Second part: stated reasons, inventories, annual results, Samsung's quarterly segment figures, market value.

def first_num(pat, txt):
    m = re.search(pat, txt)
    return num(m.group(1)) if m else None


def reasons():
    rows = []
    for y in range(2021, 2027):
        for q in ["Q1", "Q2", "Q3", "Q4"]:
            f = os.path.join(CACHE, "ra_%d-%s.txt" % (y, q))
            if not os.path.exists(f):
                continue
            flat = " ".join(section(open(f, encoding="utf-8", errors="replace").read(), q, y).split())
            m = re.search(r"The gross profit margin (?:from|of) our smartphones (?:segment )?(increased|decreased|remained)"
                          r"(.{0,900}?)(?:\.(?= [A-Z(])|\.$)", flat)
            rows.append({"quarter": "%d-%s" % (y, q), "direction": m.group(1) if m else "",
                         "company_statement": (m.group(1) + m.group(2)) if m else "(no sentence on the smartphone margin in this section)",
                         "source": "ra_%d-%s, year-over-year section" % (y, q)})
    for y in range(2021, 2026):
        t = open(os.path.join(CACHE, "ra_%d-Q4.txt" % y), encoding="utf-8", errors="replace").read()
        m0 = re.search(r"\n\s*Year Ended December 31, %d Compared to Year Ended December 31, %d\s*\n" % (y, y - 1), t)
        sec = t[m0.end():]
        sec = sec[: re.search(r"\n\s*Fourth Quarter of %d Compared" % y, sec).start()]
        flat = " ".join(sec.split())
        m = re.search(r"The gross profit margin (?:from|of) our smartphones (?:segment )?(increased|decreased|remained)"
                      r"(.{0,900}?)(?:\.(?= [A-Z(])|\.$)", flat)
        rows.append({"quarter": "FY%d" % y, "direction": m.group(1) if m else "",
                     "company_statement": (m.group(1) + m.group(2)) if m else "",
                     "source": "ra_%d-Q4, full-year section" % y})
    return rows


def inventories():
    rows = []
    for y in range(2021, 2027):
        for q, md in [("Q1", "03-31"), ("Q2", "06-30"), ("Q3", "09-30"), ("Q4", "12-31")]:
            f = os.path.join(CACHE, "ra_%d-%s.txt" % (y, q))
            if not os.path.exists(f):
                continue
            t = open(f, encoding="utf-8", errors="replace").read()
            n = r"([0-9]{1,3}(?:,[0-9]{3})+)"
            r = {"date": "%d-%s" % (y, md),
                 "inventories_rmb_k": first_num(r"\n\s*Inventories\s+[0-9]+\s+" + n, t),
                 "raw_materials_rmb_k": first_num(r"\n\s*Raw materials\s+" + n, t),
                 "finished_goods_rmb_k": first_num(r"\n\s*Finished goods\s+" + n, t),
                 "work_in_progress_rmb_k": first_num(r"\n\s*Work in progress\s+" + n, t),
                 "smartphone_aiot_segment_rmb_k": first_num(r"\n\s*Smartphone × AIoT\s+" + n + r"\s+[0-9,]+\s*\n", t),
                 "inventory_writedown_rmb_k": first_num(r"Provision for impairment of inventories\s+" + n, t),
                 "inventory_writedown_period": {"Q1": "three months", "Q2": "three months", "Q3": "three months",
                                                "Q4": "full year"}[q],
                 "inventory_writedown_9m_rmb_k": (first_num(r"Provision for impairment of inventories\s+[0-9,]+\s+[0-9,]+\s+" + n, t)
                                                  if q == "Q3" else ""),
                 "source": "ra_%d-%s, balance sheet and inventory note" % (y, q)}
            rows.append(r)
    return rows


ANNUAL_ITEMS = [("revenue", r"Revenue"), ("cost_of_sales", r"Cost of sales"), ("gross_profit", r"Gross profit"),
                ("rnd", r"Research and development expenses"), ("selling", r"Selling and marketing expenses"),
                ("admin", r"Administrative expenses"), ("fair_value_gains", r"(?:at )?fair value through profit or loss"),
                ("operating_profit", r"Operating profit"),
                ("profit_before_tax", r"Profit before income tax"), ("profit", r"Profit for the (?:year|period)"),
                ("adjusted_net_profit", r"Non-IFRS Measure: Adjusted [Nn]et [Pp]rofit")]


def pnl_block(sec):
    out = {}
    for k, lab in ANNUAL_ITEMS:
        m = re.search(r"\n\s*%s\s{2,}(%s)\s+(%s)" % (lab, NUM, NUM), sec)
        out[k] = num(m.group(1)) if m else None
    return out


def annual():
    rows = []
    for y in range(2021, 2026):
        t = open(os.path.join(CACHE, "ra_%d-Q4.txt" % y), encoding="utf-8", errors="replace").read()
        m = re.search(r"\n\s*Year Ended December 31, %d Compared to Year Ended December 31, %d\s*\n" % (y, y - 1), t)
        sec = t[m.end(): m.end() + 6000]
        r = {"period": "FY%d" % y}
        r.update(pnl_block(sec))
        r["operating_cash_flow"] = first_num(r"\n\s*Net cash (?:\(used in\)/)?generated from(?:/\(used in\))? operating activities\s+(\(?[0-9][0-9,]*\)?)",
                                             t[t.find("CONSOLIDATED STATEMENT OF CASH FLOWS"):])
        if r["operating_cash_flow"] is not None:
            r["operating_cash_flow"] = round(r["operating_cash_flow"] / 1000.0, 1)  # RMB thousands to millions
        r["source"] = "ra_%d-Q4 (annual results announcement)" % y
        rows.append(r)
    # nine months of 2025 and 2026 from the third-quarter announcement's key highlights
    t = open(os.path.join(CACHE, "ra_2026-Q3.txt"), encoding="utf-8", errors="replace").read()
    i = t.find("Nine months ended")
    blk = t[i: i + 2500]
    for col, lab in [(1, "9M2026"), (2, "9M2025")]:
        r = {"period": lab}
        for k, labl in ANNUAL_ITEMS:
            m = re.search(r"\n\s*%s\s{2,}(%s)\s+(%s)" % (labl, NUM, NUM), blk)
            r[k] = num(m.group(col)) if m else None
        r["source"] = "ra_2026-Q3 (key highlights, nine months)"
        rows.append(r)
    return rows


def quarterly_pnl():
    rows = []
    for y in range(2021, 2027):
        for q in ["Q1", "Q2", "Q3", "Q4"]:
            f = os.path.join(CACHE, "ra_%d-%s.txt" % (y, q))
            if not os.path.exists(f):
                continue
            sec = section(open(f, encoding="utf-8", errors="replace").read(), q, y)
            r = {"quarter": "%d-%s" % (y, q)}
            r.update(pnl_block(sec))
            r["source"] = "ra_%d-%s, year-over-year section" % (y, q)
            rows.append(r)
    return rows


def samsung():
    """Samsung Electronics' quarterly earnings decks (samsung.com IR): each gives the year-ago, previous and current
    quarter for Mobile eXperience/Networks (MX/NW) sales and operating profit, and Memory sales, in KRW trillion."""
    got = {}
    order = ["2024_1Q", "2024_2Q", "2024_3Q", "2024_4Q", "2025_1Q", "2025_2Q", "2025_3Q", "2025_4Q", "2026_1Q", "2026_2Q", "2026_3Q"]
    def qlab(tag, back):
        y, q = int(tag[:4]), int(tag[5])
        k = (y * 4 + q - 1) - back
        return "%d-Q%d" % (k // 4, k % 4 + 1)
    V = r"(\(?[0-9]+\.[0-9]\)?)"
    for tag in order:
        f = os.path.join(CACHE, "samsung_%s.txt" % tag)
        if not os.path.exists(f):
            continue
        t = open(f, encoding="utf-8", errors="replace").read()
        i = t.find("Sales and Operating Profit")
        blk = t[i:] if i >= 0 else t
        s = re.search(r"\n\s*MX / NW\s+" + V + r"\s+" + V + r"\s+" + V + r"\s+[0-9]+%", blk)
        mem = re.search(r"\n\s*Memory\s+" + V + r"\s+" + V + r"\s+" + V + r"\s+[0-9]+%", blk)
        op = re.search(r"MX / NW\s+" + V + r"\s+" + V + r"\s+" + V + r"\s+[0-9.]+\s*[↑↓-]", blk)
        for back, col in [(4, 1), (1, 2), (0, 3)]:
            lab = qlab(tag, back)
            d = got.setdefault(lab, {"quarter": lab})
            for k, m in [("mx_nw_sales_krw_tn", s), ("memory_sales_krw_tn", mem), ("mx_nw_operating_profit_krw_tn", op)]:
                if m:
                    d.setdefault(k + "_statements", []).append((tag, num(m.group(col))))
    rows = []
    for lab in sorted(got):
        d = got[lab]; r = {"quarter": lab}
        if not any(d.get(k + "_statements") for k in ["mx_nw_sales_krw_tn", "memory_sales_krw_tn"]):
            continue
        for k in ["mx_nw_sales_krw_tn", "memory_sales_krw_tn", "mx_nw_operating_profit_krw_tn"]:
            st = d.get(k + "_statements", [])
            latest = sorted(st)[-1] if st else None  # the latest deck's figure (decks may restate)
            r[k] = latest[1] if latest else None
            r[k.replace("_krw_tn", "_deck")] = latest[0] if latest else ""
        rows.append(r)
    return rows


def market():
    t = open(os.path.join(CACHE, "mr_2026-11.txt"), encoding="utf-8", errors="replace").read()
    closes = re.findall(r"Balance at close of the month\s+([0-9,]{9,})\s+0\s+([0-9,]{9,})", t)
    b, a = int(closes[0][1].replace(",", "")), int(closes[1][1].replace(",", ""))  # class B (listed, 01810), class A
    q = open(os.path.join(CACHE, "quote_2026-12-18.htm"), encoding="utf-8", errors="replace").read()
    m = re.search(r"\n\*?\s*1810 XIAOMI-W\s+HKD\s+([0-9.]+)\s+[0-9.]+\s+[0-9.]+\s+[0-9,]+\s*\n\s+([0-9.]+)", q)
    return [{"date": "2026-12-18", "close_hkd": float(m.group(2)), "class_b_shares": b, "class_a_shares": a,
             "shares_total": a + b, "market_value_hkd_m": round((a + b) * float(m.group(2)) / 1e6, 1),
             "source": "HKEX daily quotations 18 Dec 2026 (closing price); monthly return for November 2026 (shares at 30 Nov 2026)"}]


def ev_operating():
    """The new-initiatives segment's income or loss from operations (gross profit less operating expenses), as the
    company states it in words, rounded to RMB 0.1bn; quarters from 2025 (not stated earlier)."""
    rows = []
    for y, q in [(2025, "Q1"), (2025, "Q2"), (2025, "Q3"), (2025, "Q4"), (2026, "Q1"), (2026, "Q2"), (2026, "Q3")]:
        flat = " ".join(open(os.path.join(CACHE, "ra_%d-%s.txt" % (y, q)), encoding="utf-8", errors="replace").read().split())
        m = re.search(r"(loss|income) from operations[0-9]* (?:related to our [a-zA-Z, ]*segment )?(?:was|reached|of) "
                      r"RMB([0-9.]+) billion", flat)
        if q == "Q3" and y == 2025:
            m = re.search(r"positive (income) from operations[0-9]* in a single quarter for the first time, of RMB([0-9.]+) billion", flat)
        v = float(m.group(2)) * (-1 if m.group(1) == "loss" else 1)
        rows.append({"quarter": "%d-%s" % (y, q), "operating_income_rmb_bn_as_stated": v,
                     "source": "ra_%d-%s, text (rounded to RMB 0.1bn by the company)" % (y, q)})
    flat = " ".join(open(os.path.join(CACHE, "ra_2025-Q4.txt"), encoding="utf-8", errors="replace").read().split())
    m = re.search(r"In 2025, our smart EV, AI and other new initiatives segment achieved positive income from "
                  r"operations[0-9]* for the first time, of RMB([0-9.]+) billion", flat)
    rows.append({"quarter": "FY2025", "operating_income_rmb_bn_as_stated": float(m.group(1)),
                 "source": "ra_2025-Q4, text, full year as stated"})
    return rows


def market_statements():
    """What each announcement says, citing the research firm Omdia, about Xiaomi's global smartphone share and the
    market's change from a year earlier (third-party figures as the company reports them)."""
    rows = []
    for y in (2025, 2026):
        for q in ["Q1", "Q2", "Q3", "Q4"]:
            fp = os.path.join(CACHE, "ra_%d-%s.txt" % (y, q))
            if not os.path.exists(fp):
                continue
            flat = " ".join(open(fp, encoding="utf-8", errors="replace").read().split())
            m = re.search(r"global smartphone shipment ranking for the [0-9a-z]+ consecutive quarter, with a market share of ([0-9.]+)%", flat)
            n = re.search(r"global smartphone shipments (?:declined|were down|decreased) ([0-9.]+)% year-over-year", flat)
            sc = re.search(r"Our smartphone shipments (increased|decreased) by ([0-9.]+)%% from [0-9.]+ million units in the "
                           r"[a-z]+ quarter of %d to" % (y - 1), flat)
            rows.append({"quarter": "%d-%s" % (y, q), "xiaomi_share_pct_as_stated": m.group(1) if m else "",
                         "xiaomi_shipments_change_yoy_pct_as_stated": (("-" if sc.group(1) == "decreased" else "") + sc.group(2)) if sc else "",
                         "market_change_yoy_pct_as_stated": ("-" + n.group(1)) if n else "",
                         "source": "ra_%d-%s, business review (company citing Omdia)" % (y, q)})
    return rows


def cash_and_debt():
    """Operating cash flow (the quarter, from the management discussion's cash-flow table; year to date, from the
    condensed statement of cash flows, RMB thousand), and cash resources and total borrowings at the quarter-end as
    the company states them in words (rounded to RMB 0.1bn). Q1 2025 to Q3 2026."""
    rows = []
    for y in (2025, 2026):
        for q in ["Q1", "Q2", "Q3", "Q4"]:
            fp = os.path.join(CACHE, "ra_%d-%s.txt" % (y, q))
            if not os.path.exists(fp):
                continue
            t = open(fp, encoding="utf-8", errors="replace").read()
            flat = " ".join(t.split())
            lab = r"\n\s*Net cash (?:\(used in\)/generated from|generated from/\(used in\)|generated from|used in) operating activities"
            qm = re.search(lab + r"\(1\)\s+(%s)" % NUM, t)
            ytd = re.findall(lab + r"\s+(\(?[0-9]{1,3}(?:,[0-9]{3}){2,}\)?)\s", t)
            cr = re.search(r"cash resources[0-9]* of RMB([0-9.]+) billion as of", flat)
            qw = {"Q1": "first", "Q2": "second", "Q3": "third", "Q4": "fourth"}[q]
            ex = re.search(r"the net cash (used in|generated from) operating activities was RMB([0-9.]+) billion in the %s quarter of %d" % (qw, y), flat)
            bo = re.search(r"total borrowings of RMB([0-9.]+) billion", flat)
            rows.append({"quarter": "%d-%s" % (y, q),
                         "operating_cash_flow_quarter_rmb_m": num(qm.group(1)) if qm else "",
                         "operating_cash_flow_year_to_date_rmb_k": num(ytd[0]) if ytd else "",
                         "cash_resources_rmb_bn_as_stated": cr.group(1) if cr else "",
                         "operating_cash_flow_quarter_ex_fintech_rmb_bn_as_stated": ((("-" if ex.group(1) == "used in" else "") + ex.group(2)) if ex else ""),
                         "total_borrowings_rmb_bn_as_stated": bo.group(1) if bo else "",
                         "prepayments_and_other_receivables_rmb_k": first_num(r"\n\s*Prepayments and other receivables\s+([0-9,]{9,})", t),
                         "cash_and_equivalents_rmb_k": first_num(r"\n\s*Cash and cash equivalents at the end of the period\s+([0-9,]{9,})", t),
                         "trade_payables_rmb_k": first_num(r"\n\s*Trade payables\s+[0-9]+\s+([0-9,]{9,})", t),
                         "source": "ra_%d-%s: cash-flow table and statement; text on cash resources and borrowings" % (y, q)})
    return rows


def capex_and_buybacks():
    """Capital expenditures for the quarter (management discussion table, RMB million, first column), the increase in
    inventories in the quarter as stated in the cash-flow commentary (rounded to RMB 0.1bn), and the share repurchases
    since 1 January as stated (HK$ billion, rounded by the company). 2026 announcements."""
    rows = []
    for q in ["Q1", "Q2", "Q3"]:
        t = open(os.path.join(CACHE, "ra_2026-%s.txt" % q), encoding="utf-8", errors="replace").read()
        flat = " ".join(t.split())
        i = t.find("\nCapital Expenditures")
        if i < 0:
            i = t.find("\nCapital expenditures\n")
        blk = t[i: i + 2500]
        m = re.search(r"\n\s*Total\s+(%s)\s+(%s)" % (NUM, NUM), blk)
        inc = re.search(r"increase in inventories of RMB([0-9.]+) billion", flat)
        bb = re.search(r"repurchased approximately ([0-9.]+) million shares in the amount of approximately HK\$([0-9.]+) billion", flat)
        rows.append({"quarter": "2026-%s" % q, "capex_quarter_rmb_m": num(m.group(1)) if m else "",
                     "inventory_increase_cash_flow_rmb_bn_as_stated": inc.group(1) if inc else "",
                     "repurchases_year_to_date_hkd_bn_as_stated": bb.group(2) if bb else "",
                     "repurchased_shares_m_as_stated": bb.group(1) if bb else "",
                     "source": "ra_2026-%s: capital expenditures table; cash-flow commentary; business review on repurchases" % q})
    return rows


def write(name, rows):
    with open(os.path.join(OUT, name), "w", newline="") as fh:
        keys = []
        for r in rows:
            for k in r:
                if k not in keys:
                    keys.append(k)
        w = csv.DictWriter(fh, keys); w.writeheader(); w.writerows(rows)


def main2():
    write("raw_margin_statements.csv", reasons())
    write("raw_inventories.csv", inventories())
    write("raw_annual_results.csv", annual())
    write("raw_quarterly_results.csv", quarterly_pnl())
    write("raw_samsung_quarterly.csv", samsung())
    write("raw_market_value.csv", market())
    write("raw_new_initiatives_operating.csv", ev_operating())
    write("raw_market_share_statements.csv", market_statements())
    write("raw_cash_and_debt.csv", cash_and_debt())
    write("raw_capex_buybacks_2026.csv", capex_and_buybacks())


if __name__ == "__main__":
    main()
    main2()

"""BYD deep dive: turn the cached HKEXnews filings into raw CSVs, chart CSVs, values.json and company.json.

Every number is parsed from the filings' text (pdftotext output of the cached PDFs); nothing is typed by hand.
Each parsed table is checked: segment rows must add to the printed totals, and volumes must agree with the
year-to-date columns of the next month.
Run after fetch.py:  python3 analysis/byd/analyse.py
"""
import csv, json, os, re, subprocess
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.join(ROOT, "docs", "data", "byd")
CONTENT = os.path.join(ROOT, "content", "companies", "byd")
os.makedirs(OUT, exist_ok=True); os.makedirs(CONTENT, exist_ok=True)
V = {}


def r(x, d=1):
    """Round half up (not Python's half to even)."""
    q = Decimal(1).scaleb(-d)
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))


def f(x, d=1, plus=False):
    s = f"{r(x, d):,.{d}f}"
    if plus and r(x, d) > 0:
        s = "+" + s
    return s.replace("-", "−")


def put(k, v):
    V[k] = v
    return v


def wcsv(name, header, rows):
    with open(os.path.join(OUT, name), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)


def text(name):
    return open(os.path.join(CACHE, name + ".txt"), encoding="utf-8", errors="replace").read().split("\n")


def nums(s):
    out = []
    for t in re.findall(r"\(?[\d,]{4,}(?:\.\d+)?\)?|(?<=\s)–(?=\s|$)", s):
        if t == "–":
            out.append(0.0); continue
        neg = t.startswith("(")
        v = float(t.strip("()").replace(",", ""))
        out.append(-v if neg else v)
    return out


# ---------------------------------------------------------------- 1. segment x place tables (RMB thousand)
SEG = []  # (doc, line, kind, period, place, electronics, cars, others, total)
for doc in ["ar_2023", "ar_2024", "ar_2025", "h1_2024", "h1_2025", "h1_2026"]:
    L = text(doc)
    for i, l in enumerate(L):
        if not re.search(r"^\s*(Principal )?[Pp]lace of operation", l):
            continue
        ctx = "\n".join(L[max(0, i - 45):i]).lower()
        kind = "cost" if ctx.rfind("disaggregation of") == max(ctx.rfind("disaggregation of operating cost"), ctx.rfind("disaggregation of cost")) and "cost" in ctx[ctx.rfind("disaggregation of"):ctx.rfind("disaggregation of") + 40] else "revenue"
        per = re.findall(r"january to (?:june|december) (20\d\d)|^\s{0,40}(20\d\d)\s*(?:二零.*)?$", ctx, re.M)
        per = [a or b for a, b in per]
        rows = []
        for j in range(i + 1, i + 8):
            n = nums(L[j])
            if len(n) == 4:
                rows.append(n)
            if len(rows) == 2:
                break
        assert len(rows) == 2, (doc, i)
        year = per[-1] if per else doc[-4:]
        if kind == "cost" and not per:
            year = doc[-4:]
        period = ("H1 " if doc.startswith("h1") else "FY ") + year
        for place, n in zip(["home", "overseas"], rows):
            assert abs(sum(n[:3]) - n[3]) <= 2, (doc, i, n)
            SEG.append([doc, i + 1, kind, period, place] + n)
# keep the latest document's figure for each (kind, period, place); check that the documents agree
best = {}
for row in SEG:
    k = (row[2], row[3], row[4])
    if k in best:
        assert best[k][5:] == row[5:], ("restated", k, best[k], row)
    if k not in best or row[0] > best[k][0]:
        best[k] = row
wcsv("raw_segment_by_place.csv", ["document", "text_line", "measure", "period", "place", "electronics_rmb_k",
                                  "cars_and_related_rmb_k", "others_rmb_k", "total_rmb_k"], SEG)


def seg(kind, period, place, col):  # RMB bn
    return best[(kind, period, place)][{"electronics": 5, "cars": 6, "total": 8}[col]] / 1e6


PER = ["FY 2023", "H1 2024", "FY 2024", "H1 2025", "FY 2025", "H1 2026"]
CAR = {}  # period -> place -> (revenue, cost) in RMB bn, with derived H2
for p in PER:
    for pl in ["home", "overseas"]:
        if ("cost", p, pl) in best:
            CAR.setdefault(p, {})[pl] = (seg("revenue", p, pl, "cars"), seg("cost", p, pl, "cars"))
for y in ["2024", "2025"]:
    CAR["H2 " + y] = {pl: (CAR["FY " + y][pl][0] - CAR["H1 " + y][pl][0], CAR["FY " + y][pl][1] - CAR["H1 " + y][pl][1])
                      for pl in ["home", "overseas"]}
HALVES = ["H1 2024", "H2 2024", "H1 2025", "H2 2025", "H1 2026"]


def gm(p, pl):
    rv, c = CAR[p][pl]
    return 100 * (rv - c) / rv


def gp(p, pl):
    rv, c = CAR[p][pl]
    return rv - c


rows = []
for p in ["FY 2023"] + HALVES + ["FY 2024", "FY 2025"]:
    rv_h, c_h = CAR[p]["home"]; rv_o, c_o = CAR[p]["overseas"]
    rows.append([p, f"{rv_h:.3f}", f"{c_h:.3f}", f"{rv_h - c_h:.3f}", f"{gm(p, 'home'):.2f}",
                 f"{rv_o:.3f}", f"{c_o:.3f}", f"{rv_o - c_o:.3f}", f"{gm(p, 'overseas'):.2f}",
                 f"{100 * gp(p, 'overseas') / (gp(p, 'home') + gp(p, 'overseas')):.2f}"])
wcsv("table_car_margins.csv", ["period", "home_revenue_rmb_bn", "home_cost_rmb_bn", "home_gross_profit_rmb_bn",
                               "home_gross_margin_pct", "overseas_revenue_rmb_bn", "overseas_cost_rmb_bn",
                               "overseas_gross_profit_rmb_bn", "overseas_gross_margin_pct",
                               "overseas_share_of_car_gross_profit_pct"], rows)
# lead chart: margins by half-year (stored with two decimals, labelled with one)
QEND = {"H1": "Q2", "H2": "Q4"}
wcsv("chart_car_margins.csv", ["quarter", "label", "home_margin_pct", "overseas_margin_pct"],
     [[p[3:] + "-" + QEND[p[:2]], p, f"{gm(p, 'home'):.3f}", f"{gm(p, 'overseas'):.3f}"] for p in HALVES])
wcsv("chart_car_gross_profit.csv", ["half", "home_gross_profit_rmb_bn", "overseas_gross_profit_rmb_bn"],
     [[p, f"{gp(p, 'home'):.3f}", f"{gp(p, 'overseas'):.3f}"] for p in HALVES])

def gmd(p, pl):  # margin as a reader gets it from the displayed revenue and gross profit
    return 100 * r(gp(p, pl)) / r(CAR[p][pl][0])


for p in ["FY 2023"] + HALVES + ["FY 2024", "FY 2025"]:
    k = p.replace(" ", "").lower()
    for pl, s in [("home", "h"), ("overseas", "o")]:
        put(f"gm_{s}_{k}", f(gmd(p, pl)))
        put(f"gp_{s}_{k}", f(gp(p, pl)))
        put(f"rev_{s}_{k}", f(CAR[p][pl][0]))
    # gap and share from the displayed (rounded) figures
    put(f"gap_{k}", f(r(gmd(p, "overseas")) - r(gmd(p, "home"))))
    put(f"share_o_{k}", f(100 * r(gp(p, "overseas")) / (r(gp(p, "home")) + r(gp(p, "overseas")))))
    put(f"revshare_o_{k}", f(100 * r(CAR[p]["overseas"][0]) / (r(CAR[p]["home"][0]) + r(CAR[p]["overseas"][0]))))
gaps = [r(gmd(p, "overseas")) - r(gmd(p, "home")) for p in HALVES]
put("gap_min", f(min(gaps))); put("gap_max", f(max(gaps)))
assert min(gaps) > 5
o_m = [r(gmd(p, "overseas")) for p in HALVES]; h_m = [r(gmd(p, "home")) for p in HALVES]
put("gm_o_min_h2", f(min(o_m[1:]))); put("gm_o_max_h2", f(max(o_m[1:])))
put("gm_o_min", f(min(o_m))); put("gm_o_max", f(max(o_m)))
# home gross profit and overseas gross profit, H1 2025 to H1 2026 (displayed values)
put("gp_h_chg_h1", f(100 * (r(gp("H1 2026", "home")) / r(gp("H1 2025", "home")) - 1), 0))
put("gp_o_chg_h1", f(100 * (r(gp("H1 2026", "overseas")) / r(gp("H1 2025", "overseas")) - 1), 0, plus=True))
# break-even for the 2026 test: home must out-earn overseas by this much in H2 2026
be = r(gp("H1 2026", "overseas")) - r(gp("H1 2026", "home"))
put("be_h2_2026", f(be))
put("gp_car_h1_2026", f(r(gp("H1 2026", "overseas")) + r(gp("H1 2026", "home"))))

# electronics segment (whole, both places) for the mix
for p in ["FY 2025", "H1 2026"]:
    k = p.replace(" ", "").lower()
    el = seg("revenue", p, "home", "electronics") + seg("revenue", p, "overseas", "electronics")
    tot = seg("revenue", p, "home", "total") + seg("revenue", p, "overseas", "total")
    put(f"elec_rev_{k}", f(el)); put(f"elec_share_{k}", f(100 * el / tot))
    put(f"car_share_{k}", f(100 * (tot - el) / tot))  # cars and related plus others (others < 0.1%)
    put(f"tot_rev_seg_{k}", f(tot))

# ---------------------------------------------------------------- 2. monthly volumes (units)
MON = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"]
VOL = {}
for fn in sorted(os.listdir(CACHE)):
    m = re.match(r"vol_(\d{4}-\d\d)b?\.pdf$", fn)
    if not m:
        continue
    t = subprocess.run(["pdftotext", "-raw", os.path.join(CACHE, fn), "-"], capture_output=True, text=True).stdout
    t = re.sub(r"[^\x20-\x7e\n’“”–]", "", t)
    nev = re.search(r"^New energy vehicle ([\d, .%-]+)$", t, re.M)
    if not nev:
        continue  # the second September 2025 filing is a monthly return under the volume title
    n = [int(x.replace(",", "")) for x in nev.group(1).split() if "%" not in x]
    ex = re.search(r"(oversea sales volume of New Energy (?:Passenger )?Vehicle|export volume of New Energy Vehicle) achieved ([\d,]+) units of the Company\s+for the month of (\w+) (\d{4})", t)
    exp, basis = (None, "")
    if ex:
        assert "%s-%02d" % (ex.group(4), MON.index(ex.group(3).upper()) + 1) == m.group(1), fn
        exp = int(ex.group(2).replace(",", "")); basis = ("overseas sales, passenger NEVs" if "Passenger" in ex.group(1) else "overseas sales, all NEVs") if ex.group(1).startswith("oversea") else "exports, all NEVs"
    VOL[m.group(1)] = {"sales": n[4], "sales_ytd": n[6], "sales_prev_year": n[5], "export": exp, "basis": basis}
# check: this month's year-to-date = last month's year-to-date + this month
for k in sorted(VOL):
    y, mo = k.split("-")
    if mo != "01":
        prev = "%s-%02d" % (y, int(mo) - 1)
        if prev in VOL:
            assert VOL[prev]["sales_ytd"] + VOL[k]["sales"] == VOL[k]["sales_ytd"], k
wcsv("raw_monthly_volumes.csv", ["month", "nev_sales_units", "nev_sales_ytd_units", "nev_sales_same_month_prev_year",
                                 "overseas_or_export_units", "basis_of_overseas_figure"],
     [[k, v["sales"], v["sales_ytd"], v["sales_prev_year"], v["export"] if v["export"] is not None else "", v["basis"]] for k, v in sorted(VOL.items())])


def months(y, a, b):
    return ["%d-%02d" % (y, m) for m in range(a, b + 1)]


def tot(ms, key):
    assert all(m in VOL and VOL[m][key] is not None for m in ms), ms
    return sum(VOL[m][key] for m in ms)


UNITS = {}
for y in [2024, 2025, 2026]:
    UNITS["H1 %d" % y] = (tot(months(y, 1, 6), "sales"), tot(months(y, 1, 6), "export"))
    UNITS["Jul–Nov %d" % y] = (tot(months(y, 7, 11), "sales"), tot(months(y, 7, 11), "export"))
    if y < 2026:
        UNITS["H2 %d" % y] = (tot(months(y, 7, 12), "sales"), tot(months(y, 7, 12), "export"))
        UNITS["FY %d" % y] = (tot(months(y, 1, 12), "sales"), tot(months(y, 1, 12), "export"))
        assert UNITS["FY %d" % y][0] == VOL["%d-12" % y]["sales_ytd"]
UNITS["Jan–Nov 2025"] = (tot(months(2025, 1, 11), "sales"), tot(months(2025, 1, 11), "export"))
UNITS["Jan–Nov 2026"] = (tot(months(2026, 1, 11), "sales"), tot(months(2026, 1, 11), "export"))
assert UNITS["Jan–Nov 2026"][0] == VOL["2026-11"]["sales_ytd"]
urows = []
for k, (s_, e_) in UNITS.items():
    urows.append([k, s_, e_, s_ - e_, f"{100 * e_ / s_:.2f}"])
wcsv("table_units.csv", ["period", "nev_sales_units", "overseas_or_export_units", "home_units_sales_less_overseas",
                         "overseas_share_pct"], urows)
for k, (s_, e_) in UNITS.items():
    kk = k.replace(" ", "").replace("–", "").lower()
    put(f"u_sales_{kk}", f"{s_ / 1e3:,.0f}"); put(f"u_exp_{kk}", f"{e_ / 1e3:,.0f}"); put(f"u_home_{kk}", f"{(s_ - e_) / 1e3:,.0f}")
    put(f"u_expshare_{kk}", f(100 * e_ / s_, 0))


def chg(a, b):  # change of displayed thousands
    return 100 * (round(b / 1e3) / round(a / 1e3) - 1)


put("u_home_chg_h1", f(chg(UNITS["H1 2025"][0] - UNITS["H1 2025"][1], UNITS["H1 2026"][0] - UNITS["H1 2026"][1]), 0))
put("u_exp_chg_h1", f(chg(UNITS["H1 2025"][1], UNITS["H1 2026"][1]), 0, plus=True))
put("u_home_chg_julnov", f(chg(UNITS["Jul–Nov 2025"][0] - UNITS["Jul–Nov 2025"][1], UNITS["Jul–Nov 2026"][0] - UNITS["Jul–Nov 2026"][1]), 0))
put("u_exp_chg_julnov", f(chg(UNITS["Jul–Nov 2025"][1], UNITS["Jul–Nov 2026"][1]), 0, plus=True))
put("u_sales_chg_jannov", f(chg(UNITS["Jan–Nov 2025"][0], UNITS["Jan–Nov 2026"][0]), 1))
# definition change of the overseas figure
first_export = min(k for k, v in VOL.items() if v["basis"].startswith("exports"))
put("export_basis_from", {"2025-07": "July 2025"}.get(first_export, first_export))
# monthly chart from January 2024
mrows = [[k, VOL[k]["sales"] - VOL[k]["export"], VOL[k]["export"]] for k in sorted(VOL) if k >= "2024-01"]
wcsv("chart_monthly_units.csv", ["month", "home_units", "overseas_or_export_units"], mrows)
put("m_last", "November 2026")
put("m_exp_nov26", f"{VOL['2026-11']['export']:,}"); put("m_sales_nov26", f"{VOL['2026-11']['sales']:,}")
# car revenue per car (segment revenue includes batteries and other products: an upper bound per car)
for p in ["H1 2025", "H1 2026", "FY 2025"]:
    k = p.replace(" ", "").lower()
    s_, e_ = UNITS[p]
    put(f"rpc_h_{k}", f"{CAR[p]['home'][0] * 1e9 / (s_ - e_) / 1e3:,.0f}")
    put(f"rpc_o_{k}", f"{CAR[p]['overseas'][0] * 1e9 / e_ / 1e3:,.0f}")

# ---------------------------------------------------------------- 3. five years of financials (RMB thousand)
A25 = text("ar_2025")
five = {}
for i, l in enumerate(A25):
    for lab, key in [("Revenue  ", "revenue"), ("Gross profit  ", "gross_profit"), ("Profit attributable to", "profit_attr"),
                     ("Total assets  ", "total_assets")]:
        if l.startswith(lab) and key not in five:
            n = nums(l)
            if len(n) == 5:
                five[key] = dict(zip([2025, 2024, 2023, 2022, 2021], n))
assert set(five) == {"revenue", "gross_profit", "profit_attr", "total_assets"}, five.keys()


def line(doc, pattern, col=0, look=2):
    """First line matching pattern (consolidated statements come first) and its numbers, or the next lines' if wrapped."""
    L = text(doc)
    for i, l in enumerate(L):
        if re.search(pattern, l):
            for j in range(i, i + look + 1):
                n = nums(L[j])
                n = [x for x in n if abs(x) >= 1000]
                if len(n) >= 2:
                    return n[-2 + col] if len(n) >= 2 else None
    raise KeyError((doc, pattern))


BS = {}  # year -> item -> RMB thousand ; year-end values from the next year's report where it restates
SRC = {2025: ("ar_2025", 0), 2024: ("ar_2025", 1), 2023: ("ar_2024", 1), 2022: ("ar_2023", 1), 2021: ("ar_2022", 1)}
PAT = {"inventories": r"^\s*Inventories\s", "bills_payable": r"^\s*Bills payables?\s", "trade_payables": r"^\s*Trade payables\s",
       "contract_liabilities": r"^\s*Contract liabilities\s{2,}", "op_cash_flow": r"^\s*Net cash flows? from operating activities",
       "capex": r"^\s*Cash paid for purchase and(\s|$)",
       "rnd": r"^\s*Research and development(\s+expenses\s|\s*$)"}
for y, (doc, col) in SRC.items():
    BS[y] = {}
    for k, p in PAT.items():
        try:
            BS[y][k] = line(doc, p, col, look=3 if k == "capex" else 2)
        except KeyError:
            BS[y][k] = None
# operating profit (income statement)
for y, (doc, col) in SRC.items():
    try:
        BS[y]["op_profit"] = line(doc, r"^\s*II\.\s+Operating profit|^\s*Operating profit\s{3,}", col)
    except KeyError:
        BS[y]["op_profit"] = None
# 30 June 2026 and 30 September 2026
H126 = {k: line("h1_2026", p, 0) for k, p in PAT.items() if k in ("inventories", "bills_payable", "trade_payables", "contract_liabilities")}
Q3 = text("q3_2026")


def q3(pattern):
    for l in Q3:
        if re.search(pattern, l):
            n = [float(x.replace(",", "")) for x in re.findall(r"[\d,]+\.\d\d", l)]
            n = [x for x in n if x >= 1e6]
            if len(n) >= 2:
                return n[0] / 1000, n[1] / 1000
    raise KeyError(pattern)


Q3V = {k: q3(p)[0] for k, p in {"inventories": r"^\s+Inventories\s", "bills_payable": r"^\s+Bills payables\s",
                                   "trade_payables": r"^\s+Trade payables\s", "contract_liabilities": r"^\s+Contract liabilities\s"}.items()}
assert abs(q3(r"^\s+Inventories\s")[1] - BS[2025]["inventories"]) < 1
q3_rev9, = [q3(r"^\s+Operating revenue \(RMB\)")[1]]
q3_ocf9 = q3(r"^\s+Net cash flows from operating activities")
q3_np9 = q3(r"^\s+Net profit attributable to shareholders\s")[1]
q3_rnd = q3(r"^\s+Research and development expenses")
V["_check_rev9"] = f(q3_rev9 / 1e6)
fin_rows = []
for y in [2021, 2022, 2023, 2024, 2025]:
    b = BS[y]
    fin_rows.append([y, five["revenue"][y], five["gross_profit"][y], five["profit_attr"][y], b["op_profit"], b["rnd"],
                     b["op_cash_flow"], b["capex"], b["inventories"], b["trade_payables"], b["bills_payable"], b["contract_liabilities"]])
wcsv("table_financials.csv", ["fiscal_year", "revenue_rmb_k", "gross_profit_rmb_k", "profit_attributable_rmb_k", "operating_profit_rmb_k",
                              "rnd_expense_rmb_k", "operating_cash_flow_rmb_k", "capex_cash_rmb_k", "inventories_rmb_k",
                              "trade_payables_rmb_k", "bills_payable_rmb_k", "contract_liabilities_rmb_k"], fin_rows)
wcsv("table_balance_2026.csv", ["date", "inventories_rmb_k", "trade_payables_rmb_k", "bills_payable_rmb_k", "contract_liabilities_rmb_k"],
     [["2025-12-31", BS[2025]["inventories"], BS[2025]["trade_payables"], BS[2025]["bills_payable"], BS[2025]["contract_liabilities"]],
      ["2026-06-30", H126["inventories"], H126["trade_payables"], H126["bills_payable"], H126["contract_liabilities"]],
      ["2026-09-30", Q3V["inventories"], Q3V["trade_payables"], Q3V["bills_payable"], Q3V["contract_liabilities"]]])


def bn(x, d=1):
    return f(x / 1e6, d)


# markdown table: five years (RMB bn)
hdr = "| RMB bn | FY21 | FY22 | FY23 | FY24 | FY25 |\n|---|---:|---:|---:|---:|---:|\n"
def trow(label, vals): return "| " + label + " | " + " | ".join(vals) + " |\n"
yrs = [2021, 2022, 2023, 2024, 2025]
tb = hdr
tb += trow("Revenue", [bn(five["revenue"][y]) for y in yrs])
tb += trow("Gross profit", [bn(five["gross_profit"][y]) for y in yrs])
tb += trow("Gross margin %", [f(100 * r(five["gross_profit"][y] / 1e6) / r(five["revenue"][y] / 1e6)) for y in yrs])
tb += trow("Operating profit", [bn(BS[y]["op_profit"]) for y in yrs])
tb += trow("Owners' profit", [bn(five["profit_attr"][y]) for y in yrs])
tb += trow("R&D expensed", [bn(BS[y]["rnd"]) for y in yrs])
tb += trow("Op. cash flow", [bn(BS[y]["op_cash_flow"]) for y in yrs])
tb += trow("Capex (cash)", [bn(BS[y]["capex"]) for y in yrs])
tb += trow("Free cash flow", [f(r(BS[y]["op_cash_flow"] / 1e6) - r(BS[y]["capex"] / 1e6)) for y in yrs])
tb += trow("Inventories", [bn(BS[y]["inventories"]) for y in yrs])
tb += trow("Trade payables", [bn(BS[y]["trade_payables"]) for y in yrs])
tb += trow("Bills payable", [bn(BS[y]["bills_payable"]) for y in yrs])
V["table_financials"] = tb.rstrip("\n")
for y in yrs:
    put(f"rev_{y}", bn(five["revenue"][y])); put(f"np_{y}", bn(five["profit_attr"][y], 2) if y == 2025 else bn(five["profit_attr"][y]))
    put(f"ocf_{y}", bn(BS[y]["op_cash_flow"])); put(f"tp_{y}", bn(BS[y]["trade_payables"])); put(f"bp_{y}", bn(BS[y]["bills_payable"]))
    put(f"inv_{y}", bn(BS[y]["inventories"])); put(f"capex_{y}", bn(BS[y]["capex"]))
    put(f"opm_{y}", f(100 * r(BS[y]["op_profit"] / 1e6) / r(five["revenue"][y] / 1e6)))
put("np_2025", bn(five["profit_attr"][2025]))
put("np_chg_2025", f(100 * (r(five["profit_attr"][2025] / 1e6) / r(five["profit_attr"][2024] / 1e6) - 1), 1))
put("rev_chg_2025", f(100 * (r(five["revenue"][2025] / 1e6) / r(five["revenue"][2024] / 1e6) - 1), 1, plus=True))
put("tp_fall_2025", f(r(BS[2024]["trade_payables"] / 1e6) - r(BS[2025]["trade_payables"] / 1e6)))
put("np_fall_2025", f(-(100 * (r(five["profit_attr"][2025] / 1e6) / r(five["profit_attr"][2024] / 1e6) - 1)), 1))
put("rev_rise_2025", f(100 * (r(five["revenue"][2025] / 1e6) / r(five["revenue"][2024] / 1e6) - 1), 1))
for k, d in [("inv", "inventories"), ("tp", "trade_payables"), ("bp", "bills_payable"), ("cl", "contract_liabilities")]:
    put(f"{k}_sep26", bn(Q3V[d])); put(f"{k}_jun26", bn(H126[d])); put(f"{k}_dec25", bn(BS[2025][d]))
put("inv_chg_9m26", f(r(Q3V["inventories"] / 1e6) - r(BS[2025]["inventories"] / 1e6)))
put("inv_pct_9m26", f(100 * (r(Q3V["inventories"] / 1e6) / r(BS[2025]["inventories"] / 1e6) - 1), 0))
put("bp_chg_9m26", f(r(Q3V["bills_payable"] / 1e6) - r(BS[2025]["bills_payable"] / 1e6)))
put("tbp_dec24", f(r(BS[2024]["trade_payables"] / 1e6) + r(BS[2024]["bills_payable"] / 1e6)))
put("tbp_dec25", f(r(BS[2025]["trade_payables"] / 1e6) + r(BS[2025]["bills_payable"] / 1e6)))
put("tbp_sep26", f(r(Q3V["trade_payables"] / 1e6) + r(Q3V["bills_payable"] / 1e6)))
put("ocf_9m26", f(q3_ocf9[0] / 1e6)); put("ocf_9m25", f(q3_ocf9[1] / 1e6))
put("np_9m26", f(q3_np9 / 1e6))
put("rnd_9m26", f(q3_rnd[0] / 1e6)); put("rnd_9m25", f(q3_rnd[1] / 1e6))
q3np = q3(r"^\s+Net profit attributable to shareholders\s")
put("np_q3_26", f(q3np[0] / 1e6, 2))
put("rev_9m26", f(q3_rev9 / 1e6))
# Q3 2026 change rates as printed by the company
for l in Q3:
    if re.search(r"^\s+Operating revenue \(RMB\)", l):
        pc = re.findall(r"-?[\d.]+%", l); put("rev_q3_chg", pc[0].replace("-", "−")); put("rev_9m_chg", pc[1].replace("-", "−"))
    if re.search(r"^\s+Net profit attributable to shareholders\s", l) and "np_q3_chg" not in V:
        pc = re.findall(r"-?[\d.]+%", l); put("np_q3_chg", pc[0].replace("-", "−")); put("np_9m_chg", pc[1].replace("-", "−"))

# chart: working capital at each date (RMB bn)
wc_dates = [("Dec 2023", BS[2023]), ("Dec 2024", BS[2024]), ("Dec 2025", BS[2025]), ("Jun 2026", H126), ("Sep 2026", Q3V)]
wcsv("chart_working_capital.csv", ["date", "inventories_rmb_bn", "trade_and_bills_payable_rmb_bn"],
     [[d, f"{b['inventories'] / 1e6:.2f}", f"{(b['trade_payables'] + b['bills_payable']) / 1e6:.2f}"] for d, b in wc_dates])
put("tbp_jun26", f(r(H126["trade_payables"] / 1e6) + r(H126["bills_payable"] / 1e6)))
put("tbp_dec23", f(r(BS[2023]["trade_payables"] / 1e6) + r(BS[2023]["bills_payable"] / 1e6)))

# ---------------------------------------------------------------- 4. market value (HKEX daily quotations, monthly return)
q = open(os.path.join(CACHE, "quote_2026-12-18.htm"), encoding="utf-8", errors="replace").read().split("\n")
for i, l in enumerate(q):
    if re.match(r"^\s+1211 BYD COMPANY\s+HKD", l):
        close_h = float(q[i + 1].split()[0]); break
mr = "\n".join(text("mr_2026-11"))
h_sh = int(re.search(r"Type of shares\s+H.*?Balance at close of the month\s+([\d,]+)", mr, re.S).group(1).replace(",", ""))
a_sh = int(re.search(r"Type of shares\s+A.*?Balance at close of the month\s+([\d,]+)", mr, re.S).group(1).replace(",", ""))
wcsv("raw_market_value.csv", ["date", "h_share_close_hkd", "h_shares", "a_shares", "source"],
     [["2026-12-18", close_h, h_sh, a_sh, "HKEX daily quotations d261218e (closing price); monthly return for November 2026 (share counts)"]])
put("close_h", f"{close_h:.2f}"); put("h_shares_bn", f(h_sh / 1e9, 2)); put("a_shares_bn", f(a_sh / 1e9, 2))
put("mv_all_hkd", f(close_h * (h_sh + a_sh) / 1e9, 0)); put("mv_h_hkd", f(close_h * h_sh / 1e9, 0))

# ---------------------------------------------------------------- 6. market context cited in BYD's 2025 annual report (CAAM figures)
t25 = " ".join(re.split(r"\s{3,}", l.strip())[0] for l in A25[880:1000] if l.strip() and l.strip()[0].isascii())
t25 = re.sub(r"\s+", " ", t25)
m = re.search(r"NEVs continued to lead the global landscape\. Production and sales hit ([\d.]+) million and ([\d.]+) million units", t25)
caam_nev = float(m.group(2))
m = re.search(r"China.s automobile exports ranked first globally for the third consecutive year, and reached ([\d.]+) million units in 2025", t25)
caam_exp = float(m.group(1))
put("caam_nev_2025", f"{caam_nev:.2f}"); put("caam_exp_2025", f"{caam_exp:.3f}")
put("byd_share_cn_nev_2025", f(100 * (UNITS["FY 2025"][0] / 1e6) / caam_nev))
wcsv("raw_caam_cited.csv", ["item", "value_million_units", "source"],
     [["China NEV sales 2025", caam_nev, "BYD Annual Report 2025, Management Discussion and Analysis, citing CAAM"],
      ["China automobile exports 2025", caam_exp, "BYD Annual Report 2025, Management Discussion and Analysis, citing CAAM"]])
# selling expenses (whole group), FY2025
sell25 = line("ar_2025", r"^\s*Selling expenses\s", 0)
put("sell_2025", bn(sell25)); put("sell_pct_2025", f(100 * r(sell25 / 1e6) / r(five["revenue"][2025] / 1e6)))
other25 = line("ar_2025", r"^\s*Add: Other income\s", 0)
put("other_income_2025", bn(other25))
# a 2026 second half like 2025's: overseas share of 2026 car gross profit (displayed values)
o = r(gp("H1 2026", "overseas")) + r(gp("H2 2025", "overseas")); h = r(gp("H1 2026", "home")) + r(gp("H2 2025", "home"))
put("fy26_if_h2_repeat", f(100 * o / (o + h)))
put("h2_25_home_lead", f(r(gp("H2 2025", "home")) - r(gp("H2 2025", "overseas"))))


# electronics margin and place, FY2025; passenger share of 2025 sales; funding of the 2026 inventory build-up
el_rev = seg("revenue", "FY 2025", "home", "electronics") + seg("revenue", "FY 2025", "overseas", "electronics")
el_cost = seg("cost", "FY 2025", "home", "electronics") + seg("cost", "FY 2025", "overseas", "electronics")
put("elec_gm_2025", f(100 * (el_rev - el_cost) / el_rev)); put("elec_abroad_2025", f(100 * seg("revenue", "FY 2025", "overseas", "electronics") / el_rev, 0))
t = subprocess.run(["pdftotext", "-raw", os.path.join(CACHE, "vol_2025-12.pdf"), "-"], capture_output=True, text=True).stdout
pv = [int(x.replace(",", "")) for x in re.search(r"Passenger vehicle ([\d, .%-]+)", t).group(1).split() if "%" not in x]
put("pass_share_2025", f(100 * pv[6] / VOL["2025-12"]["sales_ytd"]))
d_tbp = r(float(V["tbp_sep26"].replace(",", ""))) - r(float(V["tbp_dec25"].replace(",", "")))
d_cl = r(Q3V["contract_liabilities"] / 1e6) - r(BS[2025]["contract_liabilities"] / 1e6)  # both levels are shown in the funding table
put("tbp_chg_9m26", f(d_tbp)); put("cl_chg_9m26", f(d_cl)); put("fund_chg_9m26", f(d_tbp + d_cl))
rec = q3(r"^\s+Trade receivables\s")
put("rec_chg_9m26", f(r(rec[0] / 1e6) - r(rec[1] / 1e6))); put("rec_sep26", f(rec[0] / 1e6)); put("rec_dec25", f(rec[1] / 1e6))
# the three wordings of the monthly overseas figure: first and last month of each
bas = {}
for k, v in sorted(VOL.items()):
    if v["basis"]:
        bas.setdefault(v["basis"], []).append(k)
MN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
def mname(k): return MN[int(k[5:]) - 1] + " " + k[:4]
for b, ks in bas.items():
    tag = {"overseas sales, passenger NEVs": "pass", "overseas sales, all NEVs": "allnev", "exports, all NEVs": "exp"}[b]
    put(f"basis_{tag}_from", mname(ks[0])); put(f"basis_{tag}_to", mname(ks[-1]))

# ---------------------------------------------------------------- 8. round-1 additions: mix test, forecast, costs below gross profit, debt, rivals
def eng(doc):
    """English column of a bilingual text, joined into one string."""
    out = []
    for l in text(doc):
        t = l.strip()
        if t and t[0].isascii():
            out.append(re.split(r"\s{3,}", t)[0])
    return re.sub(r"\s+", " ", " ".join(out))


def cmd(p):  # combined margin from the displayed figures
    return 100 * (r(gp(p, "home")) + r(gp(p, "overseas"))) / (r(CAR[p]["home"][0]) + r(CAR[p]["overseas"][0]))


def comb(p):  # combined car gross margin and abroad share of car revenue
    rv = CAR[p]["home"][0] + CAR[p]["overseas"][0]
    return 100 * (gp(p, "home") + gp(p, "overseas")) / rv, 100 * CAR[p]["overseas"][0] / rv


for p in ["FY 2023", "FY 2024", "FY 2025"] + HALVES:
    k = p.replace(" ", "").lower()
    cm, sh = comb(p)
    put(f"cm_{k}", f(cmd(p))); put(f"revshare_o_{k}", f(100 * r(CAR[p]["overseas"][0]) / (r(CAR[p]["home"][0]) + r(CAR[p]["overseas"][0]))))
# H1 2026 revenue at H1 2025 margins: what mix alone gives
mh = CAR["H1 2026"]["home"][0] * gm("H1 2025", "home") / 100
mo = CAR["H1 2026"]["overseas"][0] * gm("H1 2025", "overseas") / 100
put("mixonly_share_h12026", f(100 * mo / (mo + mh)))
put("mixonly_cm_h12026", f(100 * (mo + mh) / (CAR["H1 2026"]["home"][0] + CAR["H1 2026"]["overseas"][0])))
# forecast for 2026: second half of 2025 scaled by July-November unit changes (both years on the export basis)
assert all(VOL[m]["basis"] == "exports, all NEVs" for m in months(2025, 7, 11) + months(2026, 7, 11))
kh = (UNITS["Jul–Nov 2026"][0] - UNITS["Jul–Nov 2026"][1]) / (UNITS["Jul–Nov 2025"][0] - UNITS["Jul–Nov 2025"][1])
ko = UNITS["Jul–Nov 2026"][1] / UNITS["Jul–Nov 2025"][1]
h2h, h2o = gp("H2 2025", "home") * kh, gp("H2 2025", "overseas") * ko
h2hr, h2or = CAR["H2 2025"]["home"][0] * kh, CAR["H2 2025"]["overseas"][0] * ko
fc_share = 100 * (gp("H1 2026", "overseas") + h2o) / (gp("H1 2026", "overseas") + h2o + gp("H1 2026", "home") + h2h)
fc_cm = 100 * (gp("H1 2026", "overseas") + h2o + gp("H1 2026", "home") + h2h) / (CAR["H1 2026"]["home"][0] + CAR["H1 2026"]["overseas"][0] + h2hr + h2or)
put("fc_share_2026", f(fc_share)); put("fc_cm_2026", f(fc_cm)); put("fc_h2_share", f(100 * h2o / (h2o + h2h)))
put("fc_gp_h_h2", f(h2h)); put("fc_gp_o_h2", f(h2o))
# the margin line sits midway between the rival (the 2025 combined margin) and the forecast
put("cm_line", f((r(float(V["cm_fy2025"])) + r(fc_cm)) / 2 - 0.05, 1))
put("share_line", "55")
# a lower bound for abroad's 2025 share if every yuan of group selling expense fell on the business abroad
put("sellbound_share_2025", f(100 * (gp("FY 2025", "overseas") - sell25 / 1e6) / (gp("FY 2025", "overseas") - sell25 / 1e6 + gp("FY 2025", "home"))))
# finance expenses (exchange losses) and inventory impairment, nine months
def q3signed(pattern):
    for l in Q3:
        if re.search(pattern, l):
            n = [float(x.replace(",", "")) for x in re.findall(r"-?[\d,]+\.\d\d", l)]
            n = [x for x in n if abs(x) >= 1e6]
            if len(n) >= 2:
                return n[0] / 1e9, n[1] / 1e9
    raise KeyError(pattern)
fe = q3signed(r"^Finance expenses\s")
imp_lines = [l for l in Q3 if re.match(r"^Impairment loss on\s+-", l)]
assert len(imp_lines) == 2  # credit first, then asset (inventory)
imp = [float(x.replace(",", "")) / 1e9 for x in re.findall(r"-?[\d,]+\.\d\d", imp_lines[1])][:2]
put("fe_9m26", f(fe[0])); put("fe_9m25", f(fe[1])); put("fe_swing_9m", f(r(fe[0]) - r(fe[1])))
put("invimp_9m26", f(-imp[0])); put("invimp_9m25", f(-imp[1]))
# borrowings as the company states them, and gearing (net debt over equity)
E25, E26 = eng("ar_2025"), eng("h1_2026")
m = re.search(r"Total borrowings as at 31 December 2025, including all bank loans and bonds, were approximately RMB([\d,]+) million, compared with approximately RMB([\d,]+) million", E25)
b25, b24 = (float(x.replace(",", "")) / 1e3 for x in m.groups())
m = re.search(r"Total borrowings as at 30 June 2026, including all bank loans and bonds, were approximately RMB([\d,]+) million", E26)
b26 = float(m.group(1).replace(",", "")) / 1e3
put("borr_2024", f(b24)); put("borr_2025", f(b25)); put("borr_jun26", f(b26))
for l in A25:
    if l.startswith("Gearing ratio (%)"):
        g5 = [x for x in re.findall(r"-?\d+", l.split(")")[-1])]
        put("gear_2025", g5[0]); put("gear_2024", g5[1].replace("-", "−")); break
mf = {2024: line("ar_2025", r"^Monetary funds\s", 1), 2025: line("ar_2025", r"^Monetary funds\s", 0)}
put("mf_2024", bn(mf[2024])); put("mf_2025", bn(mf[2025])); put("mf_jun26", bn(line("h1_2026", r"^\s*Monetary funds\s", 0)))
mfq = q3(r"^\s+Monetary fund\s"); put("mf_sep26", f(mfq[0] / 1e6))
tfa = q3(r"^\s+Financial assets held for trading\s"); put("tfa_sep26", f(tfa[0] / 1e6)); put("tfa_dec25", f(tfa[1] / 1e6))
for y in yrs:
    put(f"fcf_{y}", f(r(BS[y]["op_cash_flow"] / 1e6) - r(BS[y]["capex"] / 1e6)))
put("tbp_chg_2025", f(r(BS[2024]["trade_payables"] / 1e6) + r(BS[2024]["bills_payable"] / 1e6) - r(BS[2025]["trade_payables"] / 1e6) - r(BS[2025]["bills_payable"] / 1e6)))
put("bp_rise_2025", f(r(BS[2025]["bills_payable"] / 1e6) - r(BS[2024]["bills_payable"] / 1e6)))
# government grants in other income (note 51)
for i, l in enumerate(A25):
    if "Government subsidy related to daily activities" in l:
        gr = nums(l); put("grants_2025", f(gr[0] / 1e6)); put("grants_pct_op", f(100 * r(gr[0] / 1e6) / r(BS[2025]["op_profit"] / 1e6), 0)); break
# BYD's own growth rates (printed), for the card and the text
m = re.search(r"revenue increased by ([\d.]+)% as compared to that of 2024", E25); put("rev_chg_2025_printed", m.group(1))
m = re.search(r"profit attributable to equity holders of the parent company decreased by ([\d.]+)% as compared to the previous year", E25); put("np_chg_2025_printed", m.group(1))
m = re.search(r"the Group.s exports reached ([\d,]+) units during the Period, representing a year-on- ?year increase of ([\d.]+)%", E26)
put("exp_h1_2026_byd", m.group(1)); put("exp_h1_chg_byd", m.group(2))
# month by month in the second half of 2026
pk = max(months(2026, 1, 11), key=lambda k: VOL[k]["export"]); put("exp_peak_month", mname(pk)); put("exp_peak", f"{VOL[pk]['export']:,}")
hn26 = VOL["2026-11"]["sales"] - VOL["2026-11"]["export"]; hn25 = VOL["2025-11"]["sales"] - VOL["2025-11"]["export"]
hm = [VOL[k]["sales"] - VOL[k]["export"] for k in months(2026, 2, 11)]
assert all(b > a for a, b in zip(hm, hm[1:]))  # home sales rose every month after February 2026
put("home_nov26", f"{hn26:,}")
for k in ["u_home_chg_h1", "gp_h_chg_h1", "u_home_chg_julnov", "gp_o_chg_h1", "u_exp_chg_julnov"]:
    put(k + "_abs", V[k].replace("−", "").replace("+", ""))
put("home_nov_fall", f(-100 * (hn26 / hn25 - 1), 1)); put("home_nov_chg", f(100 * (hn26 / hn25 - 1), 1))
# rivals, first half of 2026 (Geely: IFRS; Great Wall: PRC standards, revenue by location of revenue source)
G = text("geely_h1_2026"); gv = {}
for l in G:
    t = l.strip()
    for lab, key in [("Revenue ", "rev"), ("Gross profit ", "gp")]:
        if t.startswith(lab) and key not in gv:
            n = [x for x in nums(l) if abs(x) > 1e7]
            if len(n) == 2:
                gv[key] = n
put("geely_gm_h126", f(100 * gv["gp"][0] / gv["rev"][0])); put("geely_gm_h125", f(100 * gv["gp"][1] / gv["rev"][1]))
put("geely_rev_h126", f(gv["rev"][0] / 1e6))
m = re.search(r"Export sales volume was ([\d,]+) units, representing a significant YoY increase of (\d+)%", re.sub(r"\s+", " ", " ".join(text("geely_h1_2026"))))
put("geely_exp_h126", m.group(1)); put("geely_exp_chg", m.group(2))
W = text("gwm_h1_2026"); wv = {}
for l in W:
    m = re.match(r"^\s*Revenue from external customers in (China|other countries)\s+([\d,]+\.\d\d)\s+([\d,]+\.\d\d)", l)
    if m:
        wv[m.group(1)] = (float(m.group(2).replace(",", "")), float(m.group(3).replace(",", "")))
    m = re.match(r"^\s*Gross profit margin \(%\)\s+([\d.]+)\s+([\d.]+)", l)
    if m and "gm" not in wv:
        wv["gm"] = (m.group(1), m.group(2))
put("gwm_gm_h126", wv["gm"][0]); put("gwm_gm_h125", wv["gm"][1])
put("gwm_abroad_h126", f(100 * wv["other countries"][0] / (wv["other countries"][0] + wv["China"][0])))
put("gwm_abroad_h125", f(100 * wv["other countries"][1] / (wv["other countries"][1] + wv["China"][1])))
put("gwm_rev_h126", f((wv["other countries"][0] + wv["China"][0]) / 1e9))
grp = line("h1_2026", r"^\s*Operating revenue\s", 0) if False else None
wcsv("table_rivals_h1.csv", ["company", "period", "revenue_rmb_bn", "gross_margin_pct", "abroad_share_of_revenue_pct", "source"],
     [["BYD (cars and related products)", "H1 2026", f"{CAR['H1 2026']['home'][0] + CAR['H1 2026']['overseas'][0]:.3f}", f"{comb('H1 2026')[0]:.2f}", f"{comb('H1 2026')[1]:.2f}", "BYD 2026 interim report, disaggregation of revenue and cost"],
      ["BYD (cars and related products)", "H1 2025", f"{CAR['H1 2025']['home'][0] + CAR['H1 2025']['overseas'][0]:.3f}", f"{comb('H1 2025')[0]:.2f}", f"{comb('H1 2025')[1]:.2f}", "same"],
      ["Geely Automobile (group)", "H1 2026", f"{gv['rev'][0] / 1e6:.3f}", f"{100 * gv['gp'][0] / gv['rev'][0]:.2f}", "", "Geely Automobile, interim results announcement, 17 Aug 2026"],
      ["Geely Automobile (group)", "H1 2025", f"{gv['rev'][1] / 1e6:.3f}", f"{100 * gv['gp'][1] / gv['rev'][1]:.2f}", "", "same"],
      ["Great Wall Motor (group)", "H1 2026", f"{(wv['other countries'][0] + wv['China'][0]) / 1e9:.3f}", wv["gm"][0], f"{100 * wv['other countries'][0] / (wv['other countries'][0] + wv['China'][0]):.2f}", "Great Wall Motor, 2026 interim report"],
      ["Great Wall Motor (group)", "H1 2025", f"{(wv['other countries'][1] + wv['China'][1]) / 1e9:.3f}", wv["gm"][1], f"{100 * wv['other countries'][1] / (wv['other countries'][1] + wv['China'][1]):.2f}", "same"]])
# chart: abroad share of car gross profit by half-year, with the 50% line
wcsv("chart_abroad_share.csv", ["quarter", "label", "abroad_share_of_car_gross_profit_pct", "combined_car_margin_pct"],
     [[p[3:] + "-" + QEND[p[:2]], p, f"{100 * r(gp(p, 'overseas')) / (r(gp(p, 'home')) + r(gp(p, 'overseas'))):.3f}", f"{cmd(p):.3f}"] for p in HALVES])
wcsv("chart_car_margins.csv", ["quarter", "label", "home_margin_pct", "overseas_margin_pct", "combined_margin_pct"],
     [[p[3:] + "-" + QEND[p[:2]], p, f"{gmd(p, 'home'):.3f}", f"{gmd(p, 'overseas'):.3f}", f"{cmd(p):.3f}"] for p in HALVES])

# ---------------------------------------------------------------- 9. round-2 additions
m = re.search(r"gearing ratio as at 30 June 2026 and 31 December 2025 was (\d+)% and (\d+)%", E26)
put("gear_jun26", m.group(1)); assert m.group(2) == V["gear_2025"]
H1T = text("h1_2026")
def h1line(pattern):
    for l in H1T:
        if re.search(pattern, l):
            n = [x for x in nums(l) if abs(x) >= 1e5]
            return n[0] / 1e6, n[1] / 1e6
sell_h1, fin_h1 = h1line(r"^\s+Selling expenses\s"), h1line(r"^\s+Finance expenses\s")
rev_h1, cost_h1 = h1line(r"^\s+I\.\s+Operating revenue\s"), h1line(r"^\s+Less: Operating costs\s")
put("sell_h126", f(sell_h1[0])); put("fin_h126", f(fin_h1[0])); put("fin_h125", f(fin_h1[1]))
go, gh = gp("H1 2026", "overseas"), gp("H1 2026", "home")
put("bound_sell_h126", f(100 * (go - sell_h1[0]) / (go - sell_h1[0] + gh)))
put("bound_sellfin_h126", f(100 * (go - sell_h1[0] - fin_h1[0]) / (go - sell_h1[0] - fin_h1[0] + gh)))
# group gross margin (PRC standards): first half and third quarter (nine months less first half)
def q3pair(pattern):
    for l in Q3:
        if re.search(pattern, l):
            n = [float(x.replace(",", "")) / 1e9 for x in re.findall(r"[\d,]+\.\d\d", l)]
            return n[0], n[1]
r9, c9 = q3pair(r"^\s+Including: Operating revenue\s"), q3pair(r"^\s+Including:\s+Operating costs\s")
put("ggm_h126", f(100 * (rev_h1[0] - cost_h1[0]) / rev_h1[0])); put("ggm_h125", f(100 * (rev_h1[1] - cost_h1[1]) / rev_h1[1]))
put("ggm_q326", f(100 * ((r9[0] - rev_h1[0]) - (c9[0] - cost_h1[0])) / (r9[0] - rev_h1[0])))
put("ggm_q325", f(100 * ((r9[1] - rev_h1[1]) - (c9[1] - cost_h1[1])) / (r9[1] - rev_h1[1])))
# the mix against an earlier base (H1 2024 margins)
x24 = (CAR["H1 2026"]["home"][0] * gm("H1 2024", "home") + CAR["H1 2026"]["overseas"][0] * gm("H1 2024", "overseas")) / 100
cm26 = comb("H1 2026")[0]; x24 = 100 * x24 / (CAR["H1 2026"]["home"][0] + CAR["H1 2026"]["overseas"][0])
put("mix24_cm", f(x24)); put("mix24_mix", f(r(x24) - r(cmd("H1 2024")))); put("mix24_within", f(r(x24) - r(cmd("H1 2026"))))
# revenue per car sold, RMB thousand (segment revenue includes batteries, solar and rail; the abroad count changed wording)
H = {"H1 2024": UNITS["H1 2024"], "H2 2024": UNITS["H2 2024"], "H1 2025": UNITS["H1 2025"], "H2 2025": UNITS["H2 2025"], "H1 2026": UNITS["H1 2026"]}
rpc = []
for p in HALVES:
    s_, e_ = H[p]
    ro, rh = CAR[p]["overseas"][0] * 1e6 / e_, CAR[p]["home"][0] * 1e6 / (s_ - e_)
    put("rpc_o_" + p.replace(" ", "").lower(), f"{ro:,.0f}"); put("rpc_h_" + p.replace(" ", "").lower(), f"{rh:,.0f}")
    rpc.append([p, f"{ro:.1f}", f"{rh:.1f}"])
wcsv("table_revenue_per_car.csv", ["half", "abroad_segment_revenue_per_car_sold_abroad_rmb_k", "home_segment_revenue_per_car_sold_at_home_rmb_k"], rpc)
# 2023: segment revenue abroad per car sold abroad (monthly figures for 2023 are incomplete: say so if any month is missing)
m23 = [k for k in months(2023, 1, 12) if k not in VOL or VOL[k]["export"] is None]
put("missing_2023", ", ".join(mname(k) for k in m23))
# liquidity and the rest of the working-capital bridge, December 2025 to September 2026
tf25 = r(BS[2025]["inventories"] * 0)  # placeholder to keep names apart
liq25 = r(mf[2025] / 1e6) + r(tfa[1] / 1e6); liq26 = r(mfq[0] / 1e6) + r(tfa[0] / 1e6)
put("liq_dec25", f(liq25)); put("liq_sep26", f(liq26)); put("liq_pct", f(100 * (liq26 / liq25 - 1), 0))
op = q3(r"^\s+Other payables\s"); put("op_sep26", f(op[0] / 1e6)); put("op_dec25", f(op[1] / 1e6))
stb = q3(r"^\s+Short-term borrowings\s"); bnd = q3(r"^\s+Bonds payables?\s")
put("stb_sep26", f(stb[0] / 1e6)); put("stb_dec25", f(stb[1] / 1e6)); put("bond_sep26", f(bnd[0] / 1e6)); put("bond_dec25", f(bnd[1] / 1e6))
tax25 = line("ar_2025", r"^\s*Tax and surcharge\s", 0); put("tax_2025", bn(tax25))
# second-half test lines
put("h2_line_abroad", "25")
put("h2_cm_h22025", V["cm_h22025"])
put("fc_h2_cm", f(100 * (h2o + h2h) / (h2or + h2hr)))
put("fc_h2_gm_o", f(100 * h2o / h2or))

# ---------------------------------------------------------------- 10. round-3 additions
# cost bounds from the figures as displayed
go_d, gh_d = r(gp("H1 2026", "overseas")), r(gp("H1 2026", "home")); se_d, fi_d = r(sell_h1[0]), r(fin_h1[0])
put("bound_sell_h126", f(100 * (go_d - se_d) / (go_d - se_d + gh_d)))
put("bound_sellfin_h126", f(100 * (go_d - se_d - fi_d) / (go_d - se_d - fi_d + gh_d)))
# liquid funds from the unrounded figures (the two parts are not both shown)
put("liq_dec25", f(r(mf[2025] / 1e6) + r(tfa[1] / 1e6))); put("liq_sep26", f(r(mfq[0] / 1e6) + r(tfa[0] / 1e6)))  # parts shown in the funding table
put("liq_pct", f(100 * (float(V["liq_sep26"]) / float(V["liq_dec25"]) - 1), 0))
# nine-month capital spending and free cash flow
cx9 = q3(r"^\s+Cash paid for purchase and construction of\s")
put("capex_9m26", f(cx9[0] / 1e6)); put("capex_9m25", f(cx9[1] / 1e6))
put("fcf_9m26", f(r(q3_ocf9[0] / 1e6) - r(cx9[0] / 1e6))); put("fcf_9m25", f(r(q3_ocf9[1] / 1e6) - r(cx9[1] / 1e6)))
# trade receivables at the end of 2024 and 2025
rc = (line("ar_2025", r"^Trade receivables\s", 1), line("ar_2025", r"^Trade receivables\s", 0))
put("rec_2024", bn(rc[0])); put("rec_2025", bn(rc[1])); put("rec_fall_2025", f(r(rc[0] / 1e6) - r(rc[1] / 1e6)))
# the third quarter at last year's second-half margins and revenue per car: what the volume mix alone predicts
s25, e25 = UNITS["H2 2025"]; rpo, rph = CAR["H2 2025"]["overseas"][0] / e25, CAR["H2 2025"]["home"][0] / (s25 - e25)
mo_, mh_ = gm("H2 2025", "overseas"), gm("H2 2025", "home")
def mixm(y):
    ss, ee = tot(months(y, 7, 9), "sales"), tot(months(y, 7, 9), "export")
    ro, rh = ee * rpo, (ss - ee) * rph
    return (ro * mo_ + rh * mh_) / (ro + rh)
q3m25, q3m26 = mixm(2025), mixm(2026)
put("q3mix_25", f(q3m25)); put("q3mix_26", f(q3m26)); put("q3mix_chg", f(r(q3m26) - r(q3m25)))
put("ggm_q3_chg", f(r(float(V["ggm_q326"])) - r(float(V["ggm_q325"]))))
put("q3_exp_chg", f(chg(tot(months(2025, 7, 9), "export"), tot(months(2026, 7, 9), "export")), 0))
# Geely's margin as Geely prints it
m = re.search(r"rising by ([\d.]+) percentage points YoY to ([\d.]+)%", re.sub(r"\s+", " ", " ".join(text("geely_h1_2026"))))
put("geely_gm_pts", m.group(1)); put("geely_gm_printed", m.group(2))
# BYD's printed first-half group margin
m = re.search(r"gross profit margin increased from approximately ([\d.]+)% for the first half of 2025 to approximately ([\d.]+)% for the Period", E26)
put("ggm_h125_printed", m.group(1)); put("ggm_h126_printed", m.group(2))
put("h2_line_abroad", "27")
# funding table, December 2025 and September 2026 (RMB bn)
rows_f = [("Inventories", BS[2025]["inventories"], Q3V["inventories"]), ("Trade receivables", rc[1], rec[0]),
          ("Trade payables", BS[2025]["trade_payables"], Q3V["trade_payables"]), ("Bills payable", BS[2025]["bills_payable"], Q3V["bills_payable"]),
          ("Contract liabilities", BS[2025]["contract_liabilities"], Q3V["contract_liabilities"]), ("Other payables", op[1], op[0]),
          ("Monetary funds", mf[2025], mfq[0]), ("Trading financial assets", tfa[1], tfa[0]),
          ("Short-term borrowings", stb[1], stb[0]),
          ("Non-current liabilities due within a year", line("ar_2025", r"^\s*Non-current liabilities due within one year\s", 0), q3(r"^\s+Non-current liabilities due within one year\s")[0]),
          ("Long-term borrowings", line("ar_2025", r"^\s*Long-term borrowings\s", 0), q3(r"^\s+Long-term borrowings\s")[0]), ("Bonds", bnd[1], bnd[0])]
tb2 = "| RMB bn | Dec 2025 | Sep 2026 | Change |\n|---|---:|---:|---:|\n"
for lab, a_, b_ in rows_f:
    tb2 += f"| {lab} | {bn(a_)} | {bn(b_)} | {f(r(b_ / 1e6) - r(a_ / 1e6), 1, plus=True)} |\n"
V["table_funding"] = tb2.rstrip("\n")
wcsv("table_funding_2026.csv", ["item", "dec_2025_rmb_k", "sep_2026_rmb_k"], [[l, f"{a_:.0f}", f"{b_:.0f}"] for l, a_, b_ in rows_f])

# ---------------------------------------------------------------- 11. round-4 additions
# the geographical note attributes revenue to the location of customers; it matches the place-of-operation split
geo = {}
for doc, per in [("ar_2025", 0), ("h1_2026", 0)]:
    L = text(doc)
    for i, l in enumerate(L):
        if re.search(r"Revenue from external (trading|transactions) is attributed to the", l):
            for j in range(i - 20, i):
                if re.match(r"^\s*Overseas\s", L[j]):
                    n = [x for x in nums(L[j]) if x > 1e6]
                    if n:
                        geo[doc] = n[0] / 1e6
assert "ar_2025" in geo and "h1_2026" in geo, geo
put("geo_o_fy2025", f(geo["ar_2025"])); put("geo_o_h12026", f(geo["h1_2026"]))
put("seg_o_fy2025", f(seg("revenue", "FY 2025", "overseas", "total"))); put("seg_o_h12026", f(seg("revenue", "H1 2026", "overseas", "total")))
# receivables sold without recourse (factoring) and bills endorsed or discounted, 2025
for i, l in enumerate(A25):
    if "保理" in l and re.search(r"[\d,]{8,}", l) and i > 17000:
        put("factoring_2025", f(nums(l)[0] / 1e6)); break
for i, l in enumerate(A25):
    if "票據背書" in l and re.search(r"[\d,]{8,}", l) and i > 17000:
        put("bills_derecog_2025", f(nums(l)[0] / 1e6)); break
# borrowings on the balance sheet (short-term, current portion of non-current liabilities, long-term, bonds) against
# monetary funds and trading financial assets, December 2025 and September 2026
ncl = (line("ar_2025", r"^\s*Non-current liabilities due within one year\s", 0), q3(r"^\s+Non-current liabilities due within one year\s")[0])
ltb = (line("ar_2025", r"^\s*Long-term borrowings\s", 0), q3(r"^\s+Long-term borrowings\s")[0])
debt25 = r(stb[1] / 1e6) + r(ncl[0] / 1e6) + r(ltb[0] / 1e6) + r(bnd[1] / 1e6)
debt26 = r(stb[0] / 1e6) + r(ncl[1] / 1e6) + r(ltb[1] / 1e6) + r(bnd[0] / 1e6)
put("debt_dec25", f(debt25)); put("debt_sep26", f(debt26))
put("netcash_dec25", f(float(V["liq_dec25"]) - debt25)); put("netdebt_sep26", f(debt26 - float(V["liq_sep26"])))
put("ncl_dec25", bn(ncl[0])); put("ncl_sep26", f(ncl[1] / 1e6)); put("ltb_dec25", bn(ltb[0])); put("ltb_sep26", f(ltb[1] / 1e6))
# nine-month operating cash flow if the rise in bills payable is treated as borrowing
put("ocf_less_bills_9m26", f(r(q3_ocf9[0] / 1e6) - float(V["bp_chg_9m26"])))
put("bp_chg_9m26_disp", f(r(Q3V["bills_payable"] / 1e6) - r(BS[2025]["bills_payable"] / 1e6)))

# ---------------------------------------------------------------- 12. round-5 additions
# car segment profit before tax (segment note; not split by place)
def segprofit(doc):
    L = text(doc); out = []
    for i, l in enumerate(L):
        if re.match(r"^\s*Total profit\s+利潤總額", l):
            n = [x for x in nums(l)]
            if len(n) == 4 and abs(n[0] + n[1] + n[2] - n[3]) < 3:
                out.append(n)
    return out
sp26 = segprofit("h1_2026"); sp25 = segprofit("ar_2025")
assert len(sp26) >= 2 and len(sp25) >= 2, (sp26, sp25)
put("segpbt_h126", f(sp26[0][1] / 1e6)); put("segpbt_h125", f(sp26[1][1] / 1e6))
put("segpbt_fy25", f(sp25[0][1] / 1e6)); put("segpbt_fy24", f(sp25[1][1] / 1e6))
H1S = text("h1_2026")
ext = []
for l in H1S:
    if re.match(r"^\s*Revenue from external trading\s+對外交易收入", l):
        n = nums(l)
        if len(n) == 4: ext.append(n[1] / 1e6)
put("segrev_h126", f(ext[0])); put("segrev_h125", f(ext[1]))
put("segpbt_m_h126", f(100 * r(sp26[0][1] / 1e6) / r(ext[0]))); put("segpbt_m_h125", f(100 * r(sp26[1][1] / 1e6) / r(ext[1])))
# 2025 financing (cash flow statement)
def cfl(pattern, look=2):
    return line("ar_2025", pattern, 0, look)
put("cf_equity_2025", bn(cfl(r"^\s*Cash received from capital injection\s")))
put("cf_borrow_2025", bn(cfl(r"^\s*Cash received from borrowings\s")))
put("cf_bonds_2025", bn(cfl(r"^\s*Cash received from bonds issuance\s")))
put("cf_perp_2025", bn(cfl(r"^\s*Cash contribution by other equity\s")))
put("cf_repay_2025", bn(cfl(r"^\s*Cash paid for repayment of debts\s")))
# factoring 2024 (Chinese text of the 2024 report)
j24 = re.sub(r"\s+", "", "".join(text("ar_2024")[16340:16360]))
m = re.search(r"保理協議人民幣([\d,]+)千元", j24); put("factoring_2024", f(float(m.group(1).replace(",", "")) / 1e6, 2))
# super short-term commercial paper sits in other current liabilities
ocl = q3(r"^\s+Other current liabilities\s"); put("ocl_sep26", f(ocl[0] / 1e6)); put("ocl_dec25", f(ocl[1] / 1e6))
# impairment losses on assets, full year 2025 and the 2026 line
imp25 = line("ar_2025", r"^\s*Impairment losses on asset\s", 0)
put("imp_2025", bn(abs(imp25))); put("imp_line_2026", f(1.5 * r(-imp[0], 1), 1))
# the three points of the two-year mix comparison
put("mix24_cm", f(x24))
# exports per half since H2 2024 (revenue abroad base) and the doubling
put("rev_o_ratio_h2", f(r(CAR["H1 2026"]["overseas"][0]) / r(CAR["H2 2024"]["overseas"][0]), 1))
# owners' profit change from the displayed five-year figures (for the card)
put("np_chg_disp", f(100 * (r(five["profit_attr"][2025] / 1e6) / r(five["profit_attr"][2024] / 1e6) - 1), 1))

# ---------------------------------------------------------------- 13. round-6 additions
# impairment losses on assets: full year over nine months, 2023-2025 (third quarterly reports and annual reports)
ratios = []
for y, ar in [(2023, "ar_2024"), (2024, "ar_2025"), (2025, "ar_2025")]:
    fy = abs(line(ar, r"^\s*Impairment losses on asset\s", 1 if (y, ar) != (2025, "ar_2025") else 0))
    if (y, ar) == (2023, "ar_2024"): fy = abs(line("ar_2024", r"^\s*Impairment losses on asset\s", 1))
    T = text("q3_%d" % y)
    nm = None
    for l in T:
        if re.match(r"^\s*Impairment loss(es)? on assets?\s+-", l):
            nm = abs(float(re.findall(r"-?[\d,]+\.\d\d", l)[0].replace(",", ""))) / 1e3; break
    assert nm, y
    ratios.append(fy / nm); put(f"imp_ratio_{y}", f(fy / nm, 2))
put("imp_mult", "1.75"); put("imp_line_2026", f(1.75 * (-imp[0]), 1))
# first-half finance expenses swing (group), mainly exchange losses
put("fin_swing_h1", f(r(fin_h1[0]) - r(fin_h1[1])))

# ---------------------------------------------------------------- 14. round-7 additions
# fourth-quarter impairment losses on assets, 2023-2025 (full year less nine months), and the 2026 line as a fourth quarter
q4 = {}
for y, ar, col in [(2023, "ar_2024", 1), (2024, "ar_2025", 1), (2025, "ar_2025", 0)]:
    fy = abs(line(ar, r"^\s*Impairment losses on asset\s", col)) / 1e6
    for l in text("q3_%d" % y):
        if re.match(r"^\s*Impairment loss(es)? on assets?\s+-", l):
            nm = abs(float(re.findall(r"-?[\d,]+\.\d\d", l)[0].replace(",", ""))) / 1e9; break
    q4[y] = fy - nm; put(f"imp_q4_{y}", f(fy - nm, 2))
put("imp_q4_line", f(float(V["imp_line_2026"]) - r(-imp[0], 1), 1))
# R&D expensed (first halves) and development expenditure capitalised on the balance sheet
rnd_h1 = h1line(r"^\s+Research and development expenses\s")
put("rnd_h126", f(rnd_h1[0])); put("rnd_h125", f(rnd_h1[1]))
dev = (line("ar_2025", r"^Development expenditures\s", 1), line("ar_2025", r"^Development expenditures\s", 0))
put("mix_expl", f(r(float(V["mixonly_cm_h12026"])) - r(float(V["cm_h12025"])))); put("mix_rise", f(r(float(V["cm_h12026"])) - r(float(V["cm_h12025"]))))
put("segrev_tab_h126", f(r(CAR["H1 2026"]["home"][0]) + r(CAR["H1 2026"]["overseas"][0])))
put("dev_jun26", f(line("h1_2026", r"^\s*Development expenditures\s", 0) / 1e6)); put("dev_dec24", bn(dev[0])); put("dev_dec25", bn(dev[1])); put("dev_sep26", f(q3(r"^\s+Development expenditure\s")[0] / 1e6))
# group gross margin by quarter in 2026 (first quarterly report; second quarter = first half less first quarter)
Q1T = text("q1_2026"); q1r = q1c = None
for l in Q1T:
    if re.match(r"^\s+Including: Operating revenue\s", l): q1r = float(re.findall(r"[\d,]+\.\d\d", l)[0].replace(",", "")) / 1e9
    if re.match(r"^\s+Including: Operating costs\s", l): q1c = float(re.findall(r"[\d,]+\.\d\d", l)[0].replace(",", "")) / 1e9
put("ggm_q126", f(100 * (q1r - q1c) / q1r)); put("ggm_q226", f(100 * ((rev_h1[0] - q1r) - (cost_h1[0] - q1c)) / (rev_h1[0] - q1r)))
# other equity instruments redeemed in 2025
for i, l in enumerate(A25):
    if re.match(r"^\s*Cash paid for redemption of other equity\s", l):
        n = [x for x in nums(A25[i + 1]) if x > 1e5]
        put("cf_perp_redeemed_2025", bn(n[0])); break

# ---------------------------------------------------------------- 5. company card
V["_note"] = "Written by analysis/byd/analyse.py; do not edit by hand."
company = {
    "sector": "Electric cars, batteries and electronics, China",
    "stats": [
        {"label": "Revenue", "value": "RMB " + f(five["revenue"][2025] / 1e6, 0) + "bn", "note": "FY25, +" + f(float(V["rev_chg_2025_printed"]), 1) + "% y/y"},
        {"label": "Net income", "value": "RMB " + f(five["profit_attr"][2025] / 1e6, 1) + "bn", "note": "FY25, to shareholders, −" + f(float(V["np_chg_2025_printed"]), 1) + "% y/y as reported"},
        {"label": "Op. margin", "value": V["opm_2025"] + "%", "note": "FY25, " + f(r(float(V["opm_2025"])) - r(float(V["opm_2024"])), 1, plus=True) + " pts y/y"},
        {"label": "Market value", "value": "HK$" + V["mv_all_hkd"] + "bn", "note": "18 Dec 2026, all shares at the Hong Kong price"},
    ],
    "revenue": {"labels": ["FY21", "FY25"], "values": [r(five["revenue"][y] / 1e6, 0) for y in yrs],
                "range": "RMB " + f(five["revenue"][2021] / 1e6, 0) + "bn to RMB " + f(five["revenue"][2025] / 1e6, 0) + "bn"},
    "mix": [],
}
# revenue mix FY25: cars at home, cars abroad, electronics (others are under 0.1%)
tot25 = seg("revenue", "FY 2025", "home", "total") + seg("revenue", "FY 2025", "overseas", "total")
parts = [("cars etc., China", CAR["FY 2025"]["home"][0]), ("cars etc., abroad", CAR["FY 2025"]["overseas"][0]),
         ("electronics", seg("revenue", "FY 2025", "home", "electronics") + seg("revenue", "FY 2025", "overseas", "electronics"))]
pcts = [int(r(100 * v / tot25, 0)) for _, v in parts]
company["mix"] = [{"name": n, "pct": p} for (n, _), p in zip(parts, pcts)]
for (n, _), p in zip(parts, pcts):
    put("mix_" + n.split()[0].replace(",", "") + ("_abroad" if "abroad" in n else ""), str(p))
assert 99 <= sum(pcts) <= 101



json.dump(V, open(os.path.join(CONTENT, "values.json"), "w"), indent=1, ensure_ascii=False, sort_keys=True)
json.dump(company, open(os.path.join(CONTENT, "company.json"), "w"), indent=1, ensure_ascii=False)
print(len(V), "values")

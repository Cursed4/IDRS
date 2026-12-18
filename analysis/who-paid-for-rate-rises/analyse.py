#!/usr/bin/env python3
"""Analysis for "Who paid for the euro area's rate rises: borrowers, savers or banks?"

Reads the raw files written by fetch.py in docs/data/who-paid-for-rate-rises/ and writes the chart and
table CSVs next to them, plus content/analyses/who-paid-for-rate-rises/values.json.

Definitions (all per cent a year, monthly):
  loan rate     average rate on banks' outstanding euro loans to households and firms: house purchase (A22),
                consumption and other (A25), non-financial corporations (A20), weighted by each category's
                stock that month (BSI; households' "other" stock = all household loans less house purchase).
  deposit rate  average rate on households' and firms' euro deposits: overnight, at notice up to three months
                (households), with agreed maturity (outstanding), weighted by each category's stock (BSI).
                A category whose rate is not published is left out if its stock is under 2% of the deposits
                counted (notice deposits in Spain, Portugal and Greece; Malta in some months).
  new-loan rate the ECB's cost-of-borrowing rates on new loans for the same three categories, weighted by the
                outstanding stocks: what the existing book would cost at that month's new-loan rates.
  spread        loan rate less deposit rate: banks' margin on their customer business.
Groups (as in the site's mortgages piece): variable-rate countries have 85% or more of new mortgages at
variable rates on average from each series' start to December 2021; fixed-rate countries 25% or less.
Group figures are simple averages of countries.

Python standard library only. Run from the repository root after fetch.py:

    python analysis/who-paid-for-rate-rises/analyse.py
"""
import csv
import datetime
import json
import os
from collections import defaultdict

SLUG = "who-paid-for-rate-rises"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")

NAMES = {"AT": "Austria", "BE": "Belgium", "CY": "Cyprus", "DE": "Germany", "EE": "Estonia", "ES": "Spain",
         "FI": "Finland", "FR": "France", "GR": "Greece", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania",
         "LU": "Luxembourg", "LV": "Latvia", "MT": "Malta", "NL": "Netherlands", "PT": "Portugal",
         "SI": "Slovenia", "SK": "Slovakia", "U2": "Euro area"}
# Greece: no rate on outstanding mortgages since April 2021. Croatia: joined the euro in 2023.
COUNTRIES = ["AT", "BE", "CY", "DE", "EE", "ES", "FI", "FR", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PT",
             "SI", "SK"]
HI_CUT, LO_CUT = 85.0, 25.0
LOANS = [("loan_hh_house", "new_hh_house"), ("loan_hh_other", "new_hh_other"), ("loan_nfc", "new_nfc")]
DEPS = ["dep_hh_overnight", "dep_hh_notice", "dep_hh_agreed", "dep_nfc_overnight", "dep_nfc_agreed"]

V = {}


def put(k, v):
    V[k] = v


def load(name):
    d = defaultdict(dict)
    with open(os.path.join(DATA, name)) as f:
        for r in csv.DictReader(f):
            d[(r["series"], r["country"])][r["period"]] = float(r["value"])
    return d


def write_csv(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def fmt(x, d=2, plus=False):
    s = f"{x:+.{d}f}" if plus else f"{x:.{d}f}"
    if s.startswith("-0") and float(s) == 0:
        s = s[1:]
    return s.replace("-", "−")


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def corr(a, b):
    ma, mb = mean(a), mean(b)
    sab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    saa = sum((x - ma) ** 2 for x in a)
    sbb = sum((y - mb) ** 2 for y in b)
    return sab / (saa * sbb) ** 0.5


def solve(A, b):
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i] / M[i][i]
                M[r] = [x - f * y for x, y in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def ols(y, xs):
    """OLS with a constant; returns coefficients, classical s.e., r2 and residuals."""
    X = [[1.0] + list(r) for r in zip(*xs)]
    k = len(X[0])
    XtX = [[sum(X[t][i] * X[t][j] for t in range(len(X))) for j in range(k)] for i in range(k)]
    Xty = [sum(X[t][i] * y[t] for t in range(len(X))) for i in range(k)]
    b = solve(XtX, Xty)
    res = [y[t] - sum(b[i] * X[t][i] for i in range(k)) for t in range(len(X))]
    n = len(y)
    s2 = sum(e * e for e in res) / (n - k)
    inv = [solve(XtX, [1.0 if i == j else 0.0 for i in range(k)]) for j in range(k)]
    se = [(s2 * inv[i][i]) ** 0.5 for i in range(k)]
    my = mean(y)
    r2 = 1 - sum(e * e for e in res) / sum((v - my) ** 2 for v in y)
    return b, se, r2, res


def month_name(m):
    y, mo = m.split("-")
    return datetime.date(int(y), int(mo), 1).strftime("%B %Y")


def mshift(m, k):
    y, mo = map(int, m.split("-"))
    t = y * 12 + mo - 1 + k
    return f"{t // 12:04d}-{t % 12 + 1:02d}"


R = load("raw_ecb_mir_rates.csv")
# A rate missing for a single month between two published months is filled with the average of the two
# (Slovakia's overnight deposits of firms, January 2020; Luxembourg, January 2023). Listed in SOURCES.md.
FILLED = []
for key, ser in R.items():
    ps = sorted(ser)
    for a, b in zip(ps, ps[1:]):
        if mshift(a, 2) == b:
            mid = mshift(a, 1)
            ser[mid] = (ser[a] + ser[b]) / 2
            FILLED.append((key[0], key[1], mid))
S = load("raw_ecb_bsi_stocks.csv")
VS = load("raw_ecb_variable_share.csv")

# ECB deposit facility rate: monthly average of daily values and month-end value.
with open(os.path.join(DATA, "raw_ecb_dfr.csv")) as f:
    CHG = [(r["period"], float(r["value"])) for r in csv.DictReader(f)]


def dfr_on(day):
    v = None
    for p, x in CHG:
        if p <= day:
            v = x
    return v


def dfr_avg(m):
    y, mo = map(int, m.split("-"))
    d = datetime.date(y, mo, 1)
    end = datetime.date(y + (mo == 12), mo % 12 + 1, 1)
    vals = []
    while d < end:
        vals.append(dfr_on(d.isoformat()))
        d += datetime.timedelta(1)
    return sum(vals) / len(vals)


def dfr_end(m):
    y, mo = map(int, m.split("-"))
    end = datetime.date(y + (mo == 12), mo % 12 + 1, 1) - datetime.timedelta(1)
    return dfr_on(end.isoformat())


MONTHS = sorted(R[("loan_nfc", "U2")])
LAST = MONTHS[-1]
DFR = {m: dfr_avg(m) for m in MONTHS}


def dspread(x):
    return round(x["loan"], 2) - round(x["dep"], 2)


def calc(c, m):
    """Loan, deposit and new-loan rates, loan and deposit stocks (EUR m) for country c in month m."""
    try:
        hh, hs, nf = S[("loan_hh_total", c)][m], S[("loan_hh_house", c)][m], S[("loan_nfc", c)][m]
    except KeyError:
        return None
    stocks = {"loan_hh_house": hs, "loan_hh_other": hh - hs, "loan_nfc": nf}
    try:
        lr = sum(stocks[k] * R[(k, c)][m] for k, _ in LOANS) / sum(stocks.values())
    except KeyError:
        return None
    try:
        nr = sum(stocks[k] * R[(n, c)][m] for k, n in LOANS) / sum(stocks.values())
    except KeyError:
        nr = None
    dstock = {k: S[(k, c)].get(m) for k in DEPS}
    if any(v is None for v in dstock.values()):
        return None
    tot = sum(dstock.values())
    num = den = 0.0
    for k in DEPS:
        r = R[(k, c)].get(m)
        if r is None:
            if dstock[k] > 0.02 * tot:
                return None
            continue
        num += dstock[k] * r
        den += dstock[k]
    return {"loan": lr, "dep": num / den, "new": nr, "L": sum(stocks.values()), "D": den,
            "spread": lr - num / den}


print("filled single-month gaps:", [f for f in FILLED if f[1] in COUNTRIES + ["U2"] and f[2] >= "2019-01"])
C = {c: {m: calc(c, m) for m in MONTHS} for c in COUNTRIES + ["U2"]}

# Mortgage type: share of variable-rate loans in new mortgages, series start to December 2021.
VAR = {}
for c in COUNTRIES:
    xs = [v for p, v in VS[("variable_share_new", c)].items() if p <= "2021-12"]
    VAR[c] = sum(xs) / len(xs)
HI = sorted([c for c in COUNTRIES if VAR[c] >= HI_CUT], key=lambda c: -VAR[c])
LO = sorted([c for c in COUNTRIES if VAR[c] <= LO_CUT], key=lambda c: -VAR[c])
MID = [c for c in COUNTRIES if c not in HI and c not in LO]
assert len(HI) == 6 and len(LO) == 5, (HI, LO)


def gavg(group, m, key):
    if key == "spread":
        # The displayed margin is the displayed loan rate less the displayed deposit rate, so that every
        # change on the page adds up from the figures shown.
        return round(gavg(group, m, "loan"), 2) - round(gavg(group, m, "dep"), 2)
    if key == "spread_raw":
        return gavg(group, m, "loan") - gavg(group, m, "dep")
    xs = [C[c][m][key] for c in group if C[c][m] and C[c][m][key] is not None]
    assert len(xs) == len(group), (group, m, key)
    return sum(xs) / len(xs)


def lst(cs):
    n = [("the " if c == "NL" else "") + NAMES[c] for c in cs]
    return ", ".join(n[:-1]) + " and " + n[-1]


put("hi_names", lst(HI))
put("lo_names", lst(LO))
put("hi_cut", "85")
put("lo_cut", "25")
put("last_month", month_name(LAST))
for c in COUNTRIES:
    put(f"var_{c}", f"{VAR[c]:.0f}")

# ---------------------------------------------------------------- phases
P0 = "2022-06"   # last month before the first rise (27 July 2022)
P1 = "2024-05"   # last month before the first cut (12 June 2024)
P2 = "2026-05"   # last month before the 2026 rises (17 June 2026)
P3 = LAST
for k, m in (("p0", P0), ("p1", P1), ("p2", P2), ("p3", P3)):
    put(k + "_month", month_name(m))
    put(k + "_dfr", fmt(DFR[m], 2))

NUM = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}
moves = [(p, x - CHG[i - 1][1]) for i, (p, x) in enumerate(CHG) if i > 0]
ups = [p for p, d in moves if "2022-07" <= p <= "2023-12" and d > 0]
downs = [p for p, d in moves if "2024-06" <= p <= "2025-12" and d < 0]
ups26 = [p for p, d in moves if "2026-01" <= p and d > 0]
put("n_rises", NUM[len(ups)])
put("n_cuts", NUM[len(downs)])
put("n_rises26", NUM[len(ups26)])
put("first_rise", ups[0])
put("last_rise", ups[-1])
put("first_cut", downs[0])
put("last_cut", downs[-1])
put("rises26", " and ".join(ups26))
print("moves", ups, downs, ups26)
print("DFR", {m: round(DFR[m], 2) for m in (P0, P1, P2, P3)})

# Displayed group values (two decimals); changes computed from the displayed values.
G = {}
for gname, grp in (("hi", HI), ("lo", LO)):
    for m in (P0, P1, P2, P3):
        for key in ("spread", "loan", "dep", "new"):
            G[(gname, m, key)] = round(gavg(grp, m, key), 2)
for m in (P0, P1, P2, P3):
    for key in ("spread", "loan", "dep", "new"):
        G[("ea", m, key)] = round(dspread(C["U2"][m]) if key == "spread" else C["U2"][m][key], 2)

for g in ("hi", "lo", "ea"):
    for key in ("spread", "loan", "dep", "new"):
        for i, m in enumerate((P0, P1, P2, P3)):
            put(f"{g}_{key}_p{i}", fmt(G[(g, m, key)]))
        put(f"{g}_{key}_d01", fmt(G[(g, P1, key)] - G[(g, P0, key)], 2, True))
        put(f"{g}_{key}_d01_abs", fmt(abs(G[(g, P1, key)] - G[(g, P0, key)]), 2))
        put(f"{g}_{key}_d12_abs", fmt(abs(G[(g, P2, key)] - G[(g, P1, key)]), 2))
        put(f"{g}_{key}_d12", fmt(G[(g, P2, key)] - G[(g, P1, key)], 2, True))
        put(f"{g}_{key}_d23", fmt(G[(g, P3, key)] - G[(g, P2, key)], 2, True))
        put(f"{g}_{key}_d03", fmt(G[(g, P3, key)] - G[(g, P0, key)], 2, True))
        put(f"{g}_{key}_d13", fmt(G[(g, P3, key)] - G[(g, P1, key)], 2, True))

for g in ("hi", "lo", "ea"):
    print(g, " ".join(f"{key}: " + " ".join(f"{G[(g, m, key)]:.2f}" for m in (P0, P1, P2, P3))
                      for key in ("spread", "loan", "dep", "new")))

# ---------------------------------------------------------------- lead chart: spread by group
rows = []
for m in MONTHS:
    if m < "2019-01":
        continue
    hi = gavg(HI, m, "spread")
    lo = gavg(LO, m, "spread")
    ea = dspread(C["U2"][m])
    rows.append([m, f"{hi:.2f}", f"{lo:.2f}", f"{ea:.2f}"])
write_csv("chart_lead_spread.csv", ["month", "variable_rate_countries", "fixed_rate_countries", "euro_area"], rows)

# Peak and trough months of each group's spread, 2022-06 onwards
for gname, grp in (("hi", HI), ("lo", LO)):
    ser = {m: gavg(grp, m, "spread") for m in MONTHS if m >= P0}
    mx = max(ser, key=ser.get)
    mn = min(ser, key=ser.get)
    put(f"{gname}_spread_max", fmt(round(ser[mx], 2)))
    put(f"{gname}_spread_max_month", month_name(mx))
    put(f"{gname}_spread_min", fmt(round(ser[mn], 2)))
    put(f"{gname}_spread_min_month", month_name(mn))
    print(gname, "max", mx, round(ser[mx], 2), "min", mn, round(ser[mn], 2))

# ---------------------------------------------------------------- chart 2: loan and deposit rate changes by group and phase
rows = []
for g, label in (("hi", "Variable-rate countries"), ("lo", "Fixed-rate countries")):
    for (a, b, ph) in ((P0, P1, "rises"), (P1, P2, "cuts")):
        rows.append([f"{label}, {ph}", f"{'Variable' if g == 'hi' else 'Fixed'}, {ph}",
                     f"{G[(g, b, 'loan')] - G[(g, a, 'loan')]:.2f}", f"{G[(g, b, 'dep')] - G[(g, a, 'dep')]:.2f}"])
# phases chart dropped in v2: write_csv("chart_phases.csv", ["group_phase", "short", "loan_rate_pp", "deposit_rate_pp"], rows)

# ---------------------------------------------------------------- country table: spread changes in each phase
rows = []
crow = {}
for c in sorted(COUNTRIES, key=lambda c: -VAR[c]):
    a, b, d, e = C[c][P0], C[c][P1], C[c][P2], C[c][P3]
    vals = [round(dspread(x), 2) for x in (a, b, d, e)]
    dl = round(b["loan"], 2) - round(a["loan"], 2)
    dd = round(b["dep"], 2) - round(a["dep"], 2)
    crow[c] = {"sp": vals, "dl01": dl, "dd01": dd,
               "ds01": vals[1] - vals[0], "ds12": vals[2] - vals[1], "ds23": vals[3] - vals[2],
               "dl12": round(d["loan"], 2) - round(b["loan"], 2), "dd12": round(d["dep"], 2) - round(b["dep"], 2),
               "dlr": a["D"] / a["L"]}
    grp = "variable" if c in HI else "fixed" if c in LO else "between"
    rows.append([f"{NAMES[c]} ({VAR[c]:.0f}%)", c, grp] + [f"{x:.2f}" for x in vals] +
                [f"{vals[1] - vals[0]:.2f}", f"{vals[2] - vals[1]:.2f}", f"{a['D'] / a['L']:.2f}"])
write_csv("table_countries.csv", ["country", "code", "group", "spread_2022_06", "spread_2024_05", "spread_2026_05",
                                  "spread_" + LAST.replace("-", "_"), "change_rises", "change_cuts",
                                  "deposits_over_loans_2022_06"], rows)
rows = [[f"{NAMES[c]} ({VAR[c]:.0f}%)", c, f"{crow[c]['ds01']:.2f}", f"{crow[c]['ds12']:.2f}"]
        for c in sorted(COUNTRIES, key=lambda c: -VAR[c])]
write_csv("chart_countries.csv", ["country", "short", "change_rises_pp", "change_cuts_pp"], rows)

for c in sorted(COUNTRIES, key=lambda c: -VAR[c]):
    r = crow[c]
    print(f"{c} var {VAR[c]:5.1f} spread {r['sp']} d01 {r['ds01']:+.2f} (L {r['dl01']:+.2f} D {r['dd01']:+.2f}) "
          f"d12 {r['ds12']:+.2f} (L {r['dl12']:+.2f} D {r['dd12']:+.2f}) d23 {r['ds23']:+.2f} D/L {r['dlr']:.2f}")

# Counts: in how many countries of each group did the spread widen in each phase?
for g, grp in (("hi", HI), ("lo", LO), ("mid", MID)):
    put(f"{g}_n", str(len(grp)))
    put(f"{g}_wider01_n", str(sum(crow[c]["ds01"] > 0 for c in grp)))
    put(f"{g}_wider12_n", str(sum(crow[c]["ds12"] > 0 for c in grp)))
    put(f"{g}_narrower12_n", str(sum(crow[c]["ds12"] < 0 for c in grp)))

# Cross-country: what explains the widening during the rises? Variable share against deposits over loans.
xs_var = [VAR[c] for c in COUNTRIES]
xs_dl = [crow[c]["dlr"] for c in COUNTRIES]
y01 = [crow[c]["ds01"] for c in COUNTRIES]
y12 = [crow[c]["ds12"] for c in COUNTRIES]
ydd = [crow[c]["dd01"] for c in COUNTRIES]
ydl = [crow[c]["dl01"] for c in COUNTRIES]
print("corr d01 var", round(corr(y01, xs_var), 2), "dl", round(corr(y01, xs_dl), 2))
print("corr d12 var", round(corr(y12, xs_var), 2), "dl", round(corr(y12, xs_dl), 2))
print("corr dLoan var", round(corr(ydl, xs_var), 2), "dDep var", round(corr(ydd, xs_var), 2), "dDep dl", round(corr(ydd, xs_dl), 2))
bx, sex, r2x, _ = ols(y01, [[x / 10 for x in xs_var], xs_dl])
print("ols d01 on var/10 and D/L", [round(x, 3) for x in bx], [round(x, 3) for x in sex], round(r2x, 2))
b2, se2, r22, _ = ols(y12, [[x / 10 for x in xs_var], xs_dl])
print("ols d12 on var/10 and D/L", [round(x, 3) for x in b2], [round(x, 3) for x in se2], round(r22, 2))

# ---------------------------------------------------------------- same policy rate, different spread
# Months with the deposit rate averaging 2.00%: January to May 2023 had 2.00 only in January;
# the deposit rate averaged 2.00 from July 2025 to May 2026.
same_up = [m for m in MONTHS if "2022-07" <= m <= "2023-12" and abs(DFR[m] - 2.0) < 1e-9]
same_dn = [m for m in MONTHS if "2025-01" <= m <= "2026-05" and abs(DFR[m] - 2.0) < 1e-9]
print("same DFR months", same_up, same_dn)

# ---------------------------------------------------------------- the euro area's money: interest flows
def flows(m):
    x = C["U2"][m]
    return x["L"] * x["loan"] / 1e5, x["D"] * x["dep"] / 1e5   # EUR bn a year (EUR m x % / 100 / 1000)


rows = []
for m in MONTHS:
    if m < "2019-01":
        continue
    li, di = flows(m)
    rows.append([m, f"{li:.0f}", f"{di:.0f}", f"{round(li) - round(di):.0f}"])
write_csv("chart_flows.csv", ["month", "loan_interest_eur_bn", "deposit_interest_eur_bn", "net_eur_bn"], rows)
for i, m in enumerate((P0, P1, P2, P3)):
    li, di = flows(m)
    put(f"ea_li_p{i}", f"{li:.0f}")
    put(f"ea_di_p{i}", f"{di:.0f}")
    put(f"ea_net_p{i}", f"{round(li) - round(di):.0f}")
    print("flows", m, round(li), round(di), round(li) - round(di), "L", round(C['U2'][m]['L'] / 1e6, 2), "D", round(C['U2'][m]['D'] / 1e6, 2))

# ---------------------------------------------------------------- repricing gap and a forecast for the fixed-rate group
# Gap = new-loan rate less existing-loan rate. Model: 12-month change in the group's spread on the gap at the
# start of the window and the 12-month change in the ECB deposit rate, non-overlapping windows ending each October.
for g, grp in (("hi", HI), ("lo", LO)):
    ys, gaps, ddfr, ends = [], [], [], []
    for y in range(2004, 2026 + 1):
        a, e = f"{y - 1}-10", f"{y}-10"
        try:
            sa, se_ = gavg(grp, a, "spread_raw"), gavg(grp, e, "spread_raw")
            ga = gavg(grp, a, "new") - gavg(grp, a, "loan")
        except (AssertionError, KeyError, TypeError):
            continue
        ys.append(se_ - sa)
        gaps.append(ga)
        ddfr.append(DFR[e] - DFR[a])
        ends.append(e)
    b, se, r2, res = ols(ys, [gaps, ddfr])
    print(g, "windows", ends[0], "to", ends[-1], len(ys), "coef", [round(x, 3) for x in b],
          "se", [round(x, 3) for x in se], "r2", round(r2, 2))
    gap_now = gavg(grp, LAST, "new") - gavg(grp, LAST, "loan")
    print(g, "gap now", round(gap_now, 2), "forecast with DFR unchanged", round(b[0] + b[1] * gap_now, 2))
    sd = (sum(e * e for e in res) / (len(res) - 3)) ** 0.5
    big = [(e, yv) for e, yv, gv in zip(ends, ys, gaps) if gv >= 0.5]
    print(g, "residual sd", round(sd, 3), "windows with gap>=0.5:", [(e, round(yv, 2)) for e, yv in big])
    put(f"{g}_model_n", str(len(ys)))
    put(f"{g}_model_first", ends[0][:4])
    put(f"{g}_m_c", fmt(b[0], 3))
    put(f"{g}_m_g", fmt(b[1], 3))
    put(f"{g}_m_d", fmt(abs(b[2]), 3))
    assert round(round(b[0], 3) + round(b[1], 3) * round(gap_now, 2), 2) == round(b[0] + b[1] * gap_now, 2)
    downs_ = [e for e, yv in big if yv <= 0]
    put(f"{g}_big_down_dfr", fmt(DFR[downs_[0]] - DFR[mshift(downs_[0], -12)], 2) if downs_ else "")
    put(f"{g}_model_gap_coef", fmt(b[1], 2))
    put(f"{g}_model_gap_se", fmt(se[1], 2))
    put(f"{g}_model_dfr_coef", fmt(b[2], 2, True))
    put(f"{g}_model_dfr_se", fmt(se[2], 2))
    put(f"{g}_model_r2", fmt(r2, 2))
    put(f"{g}_model_sd", fmt(sd, 2))
    put(f"{g}_gap_now", fmt(round(gap_now, 2)))
    put(f"{g}_forecast", fmt(round(b[0] + b[1] * gap_now, 2), 2, True))
    put(f"{g}_big_n", str(len(big)))
    put(f"{g}_big_up_n", str(sum(yv > 0 for _, yv in big)))
    put(f"{g}_big_up_years", ", ".join(e[:4] for e, yv in big if yv > 0))
    put(f"{g}_big_down_years", ", ".join(e[:4] for e, yv in big if yv <= 0) or "none")
    # Gap at the start of each phase
    for i, m in enumerate((P0, P1, P2, P3)):
        put(f"{g}_gap_p{i}", fmt(round(gavg(grp, m, "new") - gavg(grp, m, "loan"), 2)))

# ---------------------------------------------------------------- same policy rate (2.00%), different spread
for g, grp in (("hi", HI), ("lo", LO), ("ea", None)):
    f = (lambda m: dspread(C["U2"][m])) if grp is None else (lambda m, grp=grp: gavg(grp, m, "spread"))
    up = mean([f(m) for m in same_up])
    dn = mean([f(m) for m in same_dn])
    put(f"{g}_same_up", fmt(round(up, 2)))
    put(f"{g}_same_dn", fmt(round(dn, 2)))
    put(f"{g}_same_diff", fmt(round(dn, 2) - round(up, 2), 2, True))
    put(f"{g}_same_diff_abs", fmt(abs(round(dn, 2) - round(up, 2)), 2))
    print("same DFR", g, round(up, 2), round(dn, 2))
put("same_up_month", month_name(same_up[0]))
put("same_dn_from", month_name(same_dn[0]))
put("same_dn_to", month_name(same_dn[-1]))

# ---------------------------------------------------------------- long-run levels (normalisation rival)
for g, grp in (("hi", HI), ("lo", LO), ("ea", None)):
    for a, b_, tag in (("2003-01", "2008-12", "0308"), ("2010-01", "2013-12", "1013"), ("2019-01", "2021-12", "1921")):
        xs = []
        for m in MONTHS:
            if a <= m <= b_:
                try:
                    xs.append(C["U2"][m]["spread"] if grp is None else gavg(grp, m, "spread"))
                except (AssertionError, TypeError):
                    pass
        n_m = len([m for m in MONTHS if a <= m <= b_])
        val = mean(xs) if len(xs) == n_m else None
        put(f"{g}_lvl_{tag}", fmt(round(val, 2)) if val is not None else "n/a")
        print("level", g, tag, round(val, 2) if val is not None else None, len(xs), n_m)

# ---------------------------------------------------------------- constant weights (mix rival)
def calc_w(c, m, base):
    """Spread with each country's loan and deposit weights held at their June 2022 shares."""
    b0 = C[c][base]
    hh, hs, nf = (S[(k, c)][base] for k in ("loan_hh_total", "loan_hh_house", "loan_nfc"))
    lw = {"loan_hh_house": hs, "loan_hh_other": hh - hs, "loan_nfc": nf}
    lr = sum(lw[k] * R[(k, c)][m] for k, _ in LOANS) / sum(lw.values())
    num = den = 0.0
    for k in DEPS:
        r = R[(k, c)].get(m)
        if r is None or R[(k, c)].get(base) is None:
            continue
        num += S[(k, c)][base] * r
        den += S[(k, c)][base]
    return lr - num / den


for g, grp in (("hi", HI), ("lo", LO)):
    vals = [round(mean([calc_w(c, m, P0) for c in grp]), 2) for m in (P0, P1, P2, P3)]
    put(f"{g}_cw_d01", fmt(vals[1] - vals[0], 2, True))
    put(f"{g}_cw_d12", fmt(vals[2] - vals[1], 2, True))
    put(f"{g}_cw_d01_abs", fmt(abs(vals[1] - vals[0]), 2))
    put(f"{g}_cw_d12_abs", fmt(abs(vals[2] - vals[1]), 2))
    print("constant weights", g, vals)

# ---------------------------------------------------------------- Eurosystem interest on banks' deposit facility
ILMW = defaultdict(dict)
with open(os.path.join(DATA, "raw_ecb_ilm.csv")) as f:
    for r in csv.DictReader(f):
        ILMW[r["series"]][r["period"]] = float(r["value"])


def week_month(w):
    y, wk = w.split("-W")
    d = datetime.date.fromisocalendar(int(y), int(wk), 5)   # the statement's Friday
    return f"{d.year:04d}-{d.month:02d}"


DFM = defaultdict(list)
for w, v in ILMW["deposit_facility"].items():
    DFM[week_month(w)].append(v)
for i, m in enumerate((P0, P1, P2, P3)):
    hold = mean(DFM[m])
    put(f"df_hold_p{i}", fmt(hold / 1e6, 2))
    put(f"df_int_p{i}", f"{hold * DFR[m] / 1e5:.0f}")
    print("deposit facility", m, round(hold / 1e6, 2), "tn; interest EUR bn a year", round(hold * DFR[m] / 1e5))

put("sk_d01", fmt(crow["SK"]["ds01"], 2, True))
put("lu_d12_abs", fmt(abs(crow["LU"]["ds12"]), 2))
assert abs(crow["MT"]["ds01"]) < 0.1 and abs(crow["MT"]["ds12"]) < 0.1
put("sk_d01_abs", fmt(abs(crow["SK"]["ds01"]), 2))
narrow = [c for c in LO if crow[c]["ds01"] < 0]
assert narrow == ["NL", "DE", "FR"], narrow
assert all(crow[c]["ds12"] > 0 for c in LO) and all(crow[c]["ds01"] > 0 > crow[c]["ds12"] for c in HI)
put("same_dn_n", NUM[len(same_dn)])
cw01, cw12 = float(V["lo_cw_d01"].replace("+", "")), float(V["lo_cw_d12"].replace("+", ""))
assert 0.45 <= cw12 / (cw01 + cw12) <= 0.55     # "half of it still came during the cuts"
# Rate effect alone: net customer interest at June 2022 stocks.
x0 = C["U2"][P0]
for i, m in enumerate((P0, P1, P2, P3)):
    x = C["U2"][m]
    put(f"ea_netc_p{i}", f"{round(x0['L'] * x['loan'] / 1e5) - round(x0['D'] * x['dep'] / 1e5):.0f}")
put("ea_L_p0", fmt(x0["L"] / 1e6, 1))
put("ea_D_p0", fmt(x0["D"] / 1e6, 1))
put("ea_L_p3", fmt(C["U2"][P3]["L"] / 1e6, 1))
put("ea_D_p3", fmt(C["U2"][P3]["D"] / 1e6, 1))
net = [int(V[f"ea_net_p{i}"]) for i in range(4)]
put("ea_net_d01", str(net[1] - net[0]))
put("ea_net_d12", str(net[2] - net[1]))
put("ea_net_d23", str(net[3] - net[2]))
put("ea_net_d03", str(net[3] - net[0]))
li = [int(V[f"ea_li_p{i}"]) for i in range(4)]
di = [int(V[f"ea_di_p{i}"]) for i in range(4)]
put("ea_li_d12", fmt(li[2] - li[1], 0, True))
put("ea_di_d12", fmt(di[2] - di[1], 0, True))
put("ea_li_d12_abs", str(abs(li[2] - li[1])))
put("ea_di_d12_abs", str(abs(di[2] - di[1])))
assert li[2] < li[1] and di[2] < di[1]
put("ea_li_d03", fmt(li[3] - li[0], 0, True))
put("ea_di_d03", fmt(di[3] - di[0], 0, True))
# Pass-through in the rises, as a share of the deposit facility rate's rise (from the displayed figures)
rise = round(DFR[P1], 2) - round(DFR[P0], 2)
put("dfr_rise", fmt(rise, 1))
for g in ("hi", "lo", "ea"):
    put(f"{g}_dep_pt", f"{100 * (G[(g, P1, 'dep')] - G[(g, P0, 'dep')]) / rise:.0f}")
    put(f"{g}_loan_pt", f"{100 * (G[(g, P1, 'loan')] - G[(g, P0, 'loan')]) / rise:.0f}")
cut = round(DFR[P2], 2) - round(DFR[P1], 2)
put("dfr_cut", fmt(-cut, 1))
put("corr_var_rises", fmt(corr(y01, xs_var), 2))
put("corr_dl_rises", fmt(corr(y01, xs_dl), 2))
put("corr_var_cuts", fmt(corr(y12, xs_var), 2))
put("corr_dl_cuts", fmt(corr(y12, xs_dl), 2))
put("corr_dl_dep", fmt(corr(ydd, xs_dl), 2))
put("corr_var_dep", fmt(corr(ydd, xs_var), 2))
put("ols_var_coef", fmt(bx[1], 2))
put("ols_var_se", fmt(sex[1], 2))
put("ols_dl_coef", fmt(bx[2], 2))
put("ols_dl_se", fmt(sex[2], 2))
put("ols_r2", fmt(r2x, 2))
put("n_countries", str(len(COUNTRIES)))

# ---------------------------------------------------------------- robustness: sectors, weights, dates, one country out
def sector(c, m, which):
    """Margin on household business or on firms' business alone."""
    if which == "hh":
        hh, hs = S[("loan_hh_total", c)][m], S[("loan_hh_house", c)][m]
        L = [(hs, R[("loan_hh_house", c)][m]), (hh - hs, R[("loan_hh_other", c)][m])]
        ks = ["dep_hh_overnight", "dep_hh_notice", "dep_hh_agreed"]
    else:
        L = [(S[("loan_nfc", c)][m], R[("loan_nfc", c)][m])]
        ks = ["dep_nfc_overnight", "dep_nfc_agreed"]
    D = [(S[(k, c)][m], R[(k, c)][m]) for k in ks if R[(k, c)].get(m) is not None]
    return sum(a * b for a, b in L) / sum(a for a, _ in L) - sum(a * b for a, b in D) / sum(a for a, _ in D)


def grp_change(grp, a, b, f):
    return round(mean([f(c, b) for c in grp]), 2) - round(mean([f(c, a) for c in grp]), 2)


def wgrp(grp, m):
    w = {c: C[c][P0]["L"] for c in grp}
    return sum(w[c] * C[c][m]["spread"] for c in grp) / sum(w.values())


rob = []
def rob_row(label, key, f, a0=P0, a1=P1, a2=P2, grp_hi=HI, grp_lo=LO):
    hi01 = grp_change(grp_hi, a0, a1, f)
    hi12 = grp_change(grp_hi, a1, a2, f)
    lo01 = grp_change(grp_lo, a0, a1, f)
    lo12 = grp_change(grp_lo, a1, a2, f)
    rob.append([label, f"{hi01:.2f}", f"{hi12:.2f}", f"{lo01:.2f}", f"{lo12:.2f}"])
    for k, v in (("hi01", hi01), ("hi12", hi12), ("lo01", lo01), ("lo12", lo12)):
        put(f"rob_{key}_{k}", fmt(v, 2, True))
        put(f"rob_{key}_{k}_abs", fmt(abs(v), 2))
    return hi01, hi12, lo01, lo12


sp = lambda c, m: dspread(C[c][m])
rob_row("Main measure (June 2022, May 2024, May 2026)", "main", sp)
rob_row("Households only", "hh", lambda c, m: sector(c, m, "hh"))
rob_row("Firms only", "nfc", lambda c, m: sector(c, m, "nfc"))
rob_row("Rises end December 2023; cuts end June 2025", "dates1", sp, P0, "2023-12", "2025-06")
rob_row("Cuts run to October 2026", "dates2", sp, P0, P1, LAST)
# Weighted by loans in June 2022
whi = [round(wgrp(HI, m), 2) for m in (P0, P1, P2)]
wlo = [round(wgrp(LO, m), 2) for m in (P0, P1, P2)]
rob.append(["Weighted by each country's loans, June 2022", f"{whi[1] - whi[0]:.2f}", f"{whi[2] - whi[1]:.2f}",
            f"{wlo[1] - wlo[0]:.2f}", f"{wlo[2] - wlo[1]:.2f}"])
put("rob_w_hi01", fmt(whi[1] - whi[0], 2, True)); put("rob_w_hi12", fmt(whi[2] - whi[1], 2, True))
put("rob_w_lo01", fmt(wlo[1] - wlo[0], 2, True)); put("rob_w_lo12", fmt(wlo[2] - wlo[1], 2, True))
# One country out: the range of each group change
ranges = {}
for g, grp in (("hi", HI), ("lo", LO)):
    for ph, (a, b_) in (("01", (P0, P1)), ("12", (P1, P2))):
        vals = [grp_change([c for c in grp if c != out], a, b_, sp) for out in grp]
        ranges[g + ph] = (min(vals), max(vals))
rob.append(["Leaving out one country (range)",
            f"{ranges['hi01'][0]:.2f} to {ranges['hi01'][1]:.2f}", f"{ranges['hi12'][0]:.2f} to {ranges['hi12'][1]:.2f}",
            f"{ranges['lo01'][0]:.2f} to {ranges['lo01'][1]:.2f}", f"{ranges['lo12'][0]:.2f} to {ranges['lo12'][1]:.2f}"])
for k, (lo_, hi_) in ranges.items():
    put(f"rob_out_{k}_min", fmt(lo_, 2, True)); put(f"rob_out_{k}_max", fmt(hi_, 2, True))
write_csv("table_robustness.csv", ["measure", "variable_rises", "variable_cuts", "fixed_rises", "fixed_cuts"], rob)
for r in rob:
    print("ROB", r)

# Euro-area share of new loans at floating rates or fixed for up to a year, 2003-2021 (volumes)
VOLS = load("raw_ecb_mir_volumes.csv")
def vshare(f, t):
    a = sum(v for p, v in VOLS[(f, "U2")].items() if p <= "2021-12")
    b = sum(v for p, v in VOLS[(t, "U2")].items() if p <= "2021-12")
    return 100 * a / b
put("ea_float_nfc", f"{vshare('vol_nfc_float', 'vol_nfc_total'):.0f}")
put("ea_float_house", f"{vshare('vol_house_float', 'vol_house_total'):.0f}")
print("float shares", V["ea_float_nfc"], V["ea_float_house"])
# Loan rates by sector in the fixed-rate group
for key, ser in (("house", "loan_hh_house"), ("nfc", "loan_nfc")):
    for g, grp in (("hi", HI), ("lo", LO)):
        vals = [round(mean([R[(ser, c)][m] for c in grp]), 2) for m in (P0, P1, P2)]
        put(f"{g}_{key}_rate_d01", fmt(vals[1] - vals[0], 2, True))
        put(f"{g}_{key}_rate_d12", fmt(vals[2] - vals[1], 2, True))
        put(f"{g}_{key}_rate_d01_abs", fmt(abs(vals[1] - vals[0]), 2))
        put(f"{g}_{key}_rate_d12_abs", fmt(abs(vals[2] - vals[1]), 2))
        print("sector loan rate", g, key, vals)

# ---------------------------------------------------------------- four-party account, euro area, EUR bn a year
# Borrowers: interest charged on customer loans; savers: interest paid on customer deposits; banks' customer
# net; Eurosystem: interest paid to banks on the deposit facility (holdings x rate). Changes over each phase.
acct = []
for i, m in enumerate((P0, P1, P2, P3)):
    li, di = flows(m)
    dfi = mean(DFM[m]) * DFR[m] / 1e5
    acct.append((round(li), round(di), round(li) - round(di), round(dfi)))
for (a, b_), tag in (((0, 1), "01"), ((1, 2), "12"), ((0, 3), "03")):
    for j, nm in enumerate(("li", "di", "net", "dfi")):
        put(f"acct_{nm}_{tag}", fmt(acct[b_][j] - acct[a][j], 0, True))
        put(f"acct_{nm}_{tag}_abs", str(abs(acct[b_][j] - acct[a][j])))
put("acct_dfi_p0", fmt(acct[0][3], 0)); put("acct_dfi_p1", str(acct[1][3])); put("acct_dfi_p2", str(acct[2][3]))
put("acct_save_share01", f"{100 * (acct[1][1] - acct[0][1]) / (acct[1][0] - acct[0][0]):.0f}")
write_csv("table_account.csv", ["month", "loan_interest_eur_bn", "deposit_interest_eur_bn", "customer_net_eur_bn",
                                "eurosystem_deposit_facility_interest_eur_bn"],
          [[m] + list(x) for m, x in zip((P0, P1, P2, P3), acct)])
print("ACCT", acct)

# Deposit pass-through by country during the rises, as a share of the ECB's 4.5 points
dpt = {c: 100 * crow[c]["dd01"] / rise for c in COUNTRIES}
lo_c = min(dpt, key=dpt.get); hi_c = max(dpt, key=dpt.get)
put("dpt_min", f"{dpt[lo_c]:.0f}"); put("dpt_min_c", NAMES[lo_c])
put("dpt_max", f"{dpt[hi_c]:.0f}"); put("dpt_max_c", NAMES[hi_c])
put("ea_dep_pt0", f"{100 * (G[('ea', P1, 'dep')] - G[('ea', P0, 'dep')]) / round(DFR[P1], 2):.0f}")
print("dpt", {c: round(v) for c, v in sorted(dpt.items(), key=lambda x: x[1])})

# Mortgage stock rate change in the fixed-rate countries during the rises (Slovakia against the rest)
mrt = {c: round(R[("loan_hh_house", c)][P1], 2) - round(R[("loan_hh_house", c)][P0], 2) for c in LO}
for c in LO:
    put(f"mrt01_{c}", fmt(mrt[c], 2, True))
others = [mrt[c] for c in LO if c != "SK"]
put("mrt01_oth_min", fmt(min(others), 2, True)); put("mrt01_oth_max", fmt(max(others), 2, True))
print("mortgage stock rate change, rises", mrt)

# Model for the fixed-rate group's household margin
ys, gaps, ddfr, ends_h = [], [], [], []
def hh_gap(grp, m):
    return mean([R[("new_hh_house", c)][m] for c in grp]) - mean([R[("loan_hh_house", c)][m] for c in grp])
for y in range(2004, 2027):
    a, e = f"{y - 1}-10", f"{y}-10"
    try:
        sa = mean([sector(c, a, "hh") for c in LO]); se_ = mean([sector(c, e, "hh") for c in LO])
        ga = hh_gap(LO, a)
    except KeyError:
        continue
    ys.append(se_ - sa); gaps.append(ga); ddfr.append(DFR[e] - DFR[a]); ends_h.append(e)
bh, seh, r2h, resh = ols(ys, [gaps, ddfr])
sdh = (sum(e * e for e in resh) / (len(resh) - 3)) ** 0.5
gnow = hh_gap(LO, LAST)
rows = []
for m in MONTHS:
    if m < "2019-01":
        continue
    rows.append([m, f"{gavg(HI, m, 'spread'):.2f}", f"{mean([sector(c, m, 'hh') for c in LO]):.2f}",
                 f"{mean([sector(c, m, 'nfc') for c in LO]):.2f}"])
write_csv("chart_lead_sectors.csv", ["month", "variable_rate_countries_all", "fixed_rate_countries_households",
                                     "fixed_rate_countries_firms"], rows)
put("hhm_n", str(len(ys))); put("hhm_c", fmt(bh[0], 3)); put("hhm_g", fmt(bh[1], 3)); put("hhm_d", fmt(abs(bh[2]), 3))
put("hhm_g_se", fmt(seh[1], 2)); put("hhm_d_se", fmt(seh[2], 2)); put("hhm_r2", fmt(r2h, 2)); put("hhm_sd", fmt(sdh, 2))
put("hhm_gap", fmt(round(gnow, 2))); put("hhm_fc", fmt(round(bh[0] + bh[1] * gnow, 2), 2, True))
assert round(round(bh[0], 3) + round(bh[1], 3) * round(gnow, 2), 2) == round(bh[0] + bh[1] * gnow, 2)
put("hhm_fc_hike", fmt(round(bh[0] + bh[1] * gnow + bh[2] * 0.5, 2), 2, True))
hh_now = round(mean([sector(c, LAST, "hh") for c in LO]), 2)
put("lo_hh_p3", fmt(hh_now))
# How often did the model's sign come out right in years starting with a household gap of 0.5 or more?
big = [(y, g) for y, g in zip(ys, gaps) if g >= 0.5]
put("hhm_big_list", ", ".join(f"{e[:4]} {fmt(y, 2, True)}" for y, g, e in zip(ys, gaps, ends_h) if g >= 0.5))
put("hhm_big_n", str(len(big))); put("hhm_big_up", str(sum(y > 0 for y, _ in big)))
print("HH big", [(round(y, 2), round(g, 2)) for y, g in big])
# Firms' repricing gap in the fixed-rate group now
nfc_gap = mean([R[("new_nfc", c)][LAST] for c in LO]) - mean([R[("loan_nfc", c)][LAST] for c in LO])
put("lo_nfc_gap", fmt(round(nfc_gap, 2)))
for g, grp in (("hi", HI), ("lo", LO)):
    for sec in ("hh", "nfc"):
        put(f"{g}_{sec}_p3", fmt(round(mean([sector(c, LAST, sec) for c in grp]), 2)))
print("nfc gap lo", round(nfc_gap, 2), "hh now", hh_now)
print("HH model", len(ys), [round(x, 3) for x in bh], [round(x, 3) for x in seh], round(r2h, 2), "sd", round(sdh, 3),
      "gap now", round(gnow, 2), "forecast", round(bh[0] + bh[1] * gnow, 2))

with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
print(len(V), "values")

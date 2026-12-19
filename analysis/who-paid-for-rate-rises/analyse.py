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
put("at_d12", fmt(crow["AT"]["ds12"], 2, True))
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

# ---------------------------------------------------------------- sectors and robustness, one method throughout
# Every group margin on the page is the group's average loan rate, rounded to two decimals, less its average
# deposit rate, rounded to two decimals ("group-average rates"). Changes are computed from those rounded figures.
SECT = {
    "all": (["loan_hh_house", "loan_hh_other", "loan_nfc"], DEPS),
    "hh": (["loan_hh_house", "loan_hh_other"], ["dep_hh_overnight", "dep_hh_notice", "dep_hh_agreed"]),
    "nfc": (["loan_nfc"], ["dep_nfc_overnight", "dep_nfc_agreed"]),
}


def lstock(c, m, k):
    if k == "loan_hh_other":
        return S[("loan_hh_total", c)][m] - S[("loan_hh_house", c)][m]
    return S[(k, c)][m]


def rates(c, m, which="all", base=None):
    """Stock-weighted loan and deposit rates of one country for one sector; weights from month base if given."""
    wm = base or m
    lk, dk = SECT[which]
    lw = {k: lstock(c, wm, k) for k in lk}
    lr = sum(lw[k] * R[(k, c)][m] for k in lk) / sum(lw.values())
    num = den = 0.0
    tot = sum(S[(k, c)][wm] for k in dk)
    for k in dk:
        r = R[(k, c)].get(m)
        if r is None or (base and R[(k, c)].get(base) is None):
            assert S[(k, c)][wm] <= 0.02 * tot, (c, m, k)
            continue
        num += S[(k, c)][wm] * r
        den += S[(k, c)][wm]
    return lr, num / den


def gm(grp, m, which="all", base=None, weights=None):
    """Group-average loan and deposit rates (rounded) and the margin between them."""
    w = weights or {c: 1.0 for c in grp}
    rs = {c: rates(c, m, which, base) for c in grp}
    lr = round(sum(w[c] * rs[c][0] for c in grp) / sum(w[c] for c in grp), 2)
    dr = round(sum(w[c] * rs[c][1] for c in grp) / sum(w[c] for c in grp), 2)
    return lr, dr, lr - dr


def sector(c, m, which):
    lr, dr = rates(c, m, which)
    return lr - dr


# The main measure must agree with the figures already computed above.
assert abs(gm(LO, P1)[2] - G[("lo", P1, "spread")]) < 1e-9 and abs(gm(HI, P2)[2] - G[("hi", P2, "spread")]) < 1e-9

rob = []
WL = {c: C[c][P0]["L"] for c in COUNTRIES}


def ph_changes(grp, which, dates=(P0, P1, P2), base=None, weights=None):
    v = [gm(grp, m, which, base, weights) for m in dates]
    return v, round(v[1][2] - v[0][2], 2), round(v[2][2] - v[1][2], 2)


VARIANTS = [
    ("main", "Main measure (June 2022, May 2024, May 2026)", {}),
    ("dates1", "Rises end December 2023; cuts end June 2025", {"dates": (P0, "2023-12", "2025-06")}),
    ("dates2", "Cuts run to October 2026", {"dates": (P0, P1, LAST)}),
    ("w", "Countries weighted by their loans in June 2022", {"weights": WL}),
    ("mix", "Loan and deposit mix held at June 2022", {"base": P0}),
]
for which, wname in (("all", "All customers"), ("hh", "Households"), ("nfc", "Firms")):
    for key, label, kw in VARIANTS:
        row = [wname, label]
        for g, grp in (("hi", HI), ("lo", LO)):
            _, d01, d12 = ph_changes(grp, which, **kw)
            row += [f"{d01:.2f}", f"{d12:.2f}"]
            put(f"r_{which}_{key}_{g}01", fmt(d01, 2, True)); put(f"r_{which}_{key}_{g}12", fmt(d12, 2, True))
            put(f"r_{which}_{key}_{g}01_abs", fmt(abs(d01), 2)); put(f"r_{which}_{key}_{g}12_abs", fmt(abs(d12), 2))
        rob.append(row)
    # leaving out one country
    row = [wname, "Leaving out one country (range)"]
    for g, grp in (("hi", HI), ("lo", LO)):
        for ph in (0, 1):
            vals = []
            for out in grp:
                _, d01, d12 = ph_changes([c for c in grp if c != out], which)
                vals.append((d01, d12)[ph])
            row.append(f"{min(vals):.2f} to {max(vals):.2f}")
            put(f"r_{which}_out_{g}{('01', '12')[ph]}_min", fmt(min(vals), 2, True))
            put(f"r_{which}_out_{g}{('01', '12')[ph]}_max", fmt(max(vals), 2, True))
            if g == "lo" and ph == 1:
                put(f"r_{which}_out_lo12_minc", NAMES[grp[min(range(len(vals)), key=lambda i: vals[i])]])
    rob.append(row)
write_csv("table_robustness.csv", ["sector", "measure", "variable_rises", "variable_cuts", "fixed_rises", "fixed_cuts"], rob)
for r in rob:
    print("ROB", r)

# Old names used by the text
for which, nm in (("hh", "hh"), ("nfc", "nfc")):
    for k in ("hi01", "hi12", "lo01", "lo12"):
        put(f"rob_{nm}_{k}", V[f"r_{which}_main_{k}"]); put(f"rob_{nm}_{k}_abs", V[f"r_{which}_main_{k}_abs"])
put("rob_w_lo01", V["r_all_w_lo01"]); put("rob_w_lo12", V["r_all_w_lo12"])

# Household margin in the cuts, fixed-rate group: loan side and deposit side
v, _, _ = ph_changes(LO, "hh")
put("lo_hh_loan_d12", fmt(v[2][0] - v[1][0], 2, True)); put("lo_hh_dep_d12", fmt(v[2][1] - v[1][1], 2, True))
put("lo_hh_dep_d12_abs", fmt(abs(v[2][1] - v[1][1]), 2))
put("lo_hh_loan_p3", fmt(gm(LO, LAST, "hh")[0]))
put("lo_hh_loan_d01", fmt(v[1][0] - v[0][0], 2, True))
put("lo_hh_dep_d01_abs", fmt(abs(v[1][1] - v[0][1]), 2))
put("lo_hh_loan_p3_plus_d", "0.10")
fr = {c: rates(c, P2, "hh")[1] - rates(c, P1, "hh")[1] for c in LO}
assert min(fr, key=fr.get) == "FR"
put("fr_hh_dep_d12", fmt(round(rates("FR", P2, "hh")[1], 2) - round(rates("FR", P1, "hh")[1], 2), 2, True))
put("lo_hh_p2", fmt(gm(LO, P2, "hh")[2])); put("lo_hh_p3", fmt(gm(LO, LAST, "hh")[2]))
put("lo_hh_loan_p3_plus", fmt(gm(LO, LAST, "hh")[0] + 0.10))
print("hh lo decomposition", v)
# Household margin, fixed-rate group, across every variant (including leaving out one country)
def num(x):
    return float(x.replace("−", "-"))
for ph in ("01", "12"):
    xs = [num(V[f"r_hh_{k}_lo{ph}"]) for k in ("main", "dates1", "dates2", "w", "mix")]
    xs += [num(V[f"r_hh_out_lo{ph}_min"]), num(V[f"r_hh_out_lo{ph}_max"])]
    put(f"hh_lo{ph}_rng_min", fmt(min(xs), 2, True)); put(f"hh_lo{ph}_rng_max", fmt(max(xs), 2, True))
    assert (max(xs) < 0) if ph == "01" else (min(xs) > 0)
xs = [num(V[f"r_nfc_{k}_lo01"]) for k in ("main", "dates1", "dates2", "w", "mix")]
xs += [num(V["r_nfc_out_lo01_min"]), num(V["r_nfc_out_lo01_max"])]
put("nfc_lo01_rng_min", fmt(min(xs), 2, True)); put("nfc_lo01_rng_max", fmt(max(xs), 2, True))
_, _, d12fr = ph_changes([c for c in LO if c != "FR"], "hh")
put("r_hh_out_lo12_fr", fmt(d12fr, 2, True))
# Firms' margin in the cuts across date choices
fc = [float(V[f"r_nfc_{k}_lo12"].replace("−", "-")) for k in ("main", "dates1", "dates2", "w", "mix")]
put("nfc_lo12_min", fmt(min(fc), 2, True)); put("nfc_lo12_max", fmt(max(fc), 2, True))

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
put("acct_dfi_p0_abs", str(abs(acct[0][3])))
assert acct[0][3] < 0 and (acct[1][2] - acct[0][2]) + (acct[1][3] - acct[0][3]) > acct[1][1] - acct[0][1]
netc = [int(V[f"ea_netc_p{i}"]) for i in range(3)]
put("acct_netc_01", str(netc[1] - netc[0])); put("acct_netc_12", str(netc[2] - netc[1]))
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
    except (KeyError, AssertionError, ZeroDivisionError):
        continue
    ys.append(se_ - sa); gaps.append(ga); ddfr.append(DFR[e] - DFR[a]); ends_h.append(e)
bh, seh, r2h, resh = ols(ys, [gaps, ddfr])
sdh = (sum(e * e for e in resh) / (len(resh) - 3)) ** 0.5
gnow = hh_gap(LO, LAST)
rows = []
for m in MONTHS:
    if m < "2019-01":
        continue
    rows.append([m, f"{gm(LO, m, 'hh')[2]:.2f}", f"{gm(HI, m, 'hh')[2]:.2f}", f"{gm(LO, m, 'nfc')[2]:.2f}"])
write_csv("chart_lead_households.csv", ["month", "fixed_rate_countries_households", "variable_rate_countries_households",
                                        "fixed_rate_countries_firms"], rows)
# Forecast when each year in turn is left out of the regression
fcs = []
for i in range(len(ys)):
    yy = ys[:i] + ys[i + 1:]; gg = gaps[:i] + gaps[i + 1:]; dd = ddfr[:i] + ddfr[i + 1:]
    bb, _, _, _ = ols(yy, [gg, dd])
    fcs.append((bb[0] + bb[1] * gnow, ends_h[i]))
put("hhm_fc_min", fmt(min(fcs)[0], 2, True)); put("hhm_fc_min_year", min(fcs)[1][:4])
put("hhm_fc_max", fmt(max(fcs)[0], 2, True)); put("hhm_fc_max_year", max(fcs)[1][:4])
bg, _, r2g, _ = ols(ys, [gaps])
put("hhm_r2_gap_only", fmt(r2g, 2))
import math
put("hhm_pfail", f"{100 * 0.5 * (1 + math.erf((0 - (bh[0] + bh[1] * gnow)) / sdh / math.sqrt(2))):.0f}")
put("hhm_n", str(len(ys))); put("hhm_c", fmt(bh[0], 3)); put("hhm_g", fmt(bh[1], 3)); put("hhm_d", fmt(abs(bh[2]), 3))
put("hhm_g_se", fmt(seh[1], 2)); put("hhm_d_se", fmt(seh[2], 2)); put("hhm_r2", fmt(r2h, 2)); put("hhm_sd", fmt(sdh, 2))
put("hhm_gap", fmt(round(gnow, 2))); put("hhm_fc", fmt(round(bh[0] + bh[1] * gnow, 2), 2, True))
assert round(round(bh[0], 3) + round(bh[1], 3) * round(gnow, 2), 2) == round(bh[0] + bh[1] * gnow, 2)
put("hhm_fc_hike", fmt(round(bh[0] + bh[1] * gnow + bh[2] * 0.5, 2), 2, True))
hh_now = gm(LO, LAST, "hh")[2]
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
        put(f"{g}_{sec}_p3", fmt(gm(grp, LAST, sec)[2]))
print("nfc gap lo", round(nfc_gap, 2), "hh now", hh_now)
print("HH model", len(ys), [round(x, 3) for x in bh], [round(x, 3) for x in seh], round(r2h, 2), "sd", round(sdh, 3),
      "gap now", round(gnow, 2), "forecast", round(bh[0] + bh[1] * gnow, 2))

# ---------------------------------------------------------------- cross-country test: repricing gap against margin level
# For every country and every year to October: change in the household margin (rounded loan rate less rounded
# deposit rate) on the mortgage gap at the start of the year (new less existing house-purchase rate) and the
# starting margin, with year effects (every variable demeaned within the year). Standard errors clustered by country.
def hhm(c, mo):
    lr, dr = rates(c, mo, "hh")
    return round(lr, 2) - round(dr, 2)


def mgap(c, mo):
    return R[("new_hh_house", c)][mo] - R[("loan_hh_house", c)][mo]


panel = []
for y in range(2004, 2027):
    a, e = f"{y - 1}-10", f"{y}-10"
    for c in COUNTRIES:
        try:
            panel.append((y, c, hhm(c, e) - hhm(c, a), mgap(c, a), hhm(c, a)))
        except (KeyError, AssertionError, ZeroDivisionError):
            pass
byy = defaultdict(list)
for r in panel:
    byy[r[0]].append(r)
Yd, Gd, Ld, Cd = [], [], [], []
for y, rs in byy.items():
    my, mg, ml = mean([r[2] for r in rs]), mean([r[3] for r in rs]), mean([r[4] for r in rs])
    for r in rs:
        Yd.append(r[2] - my); Gd.append(r[3] - mg); Ld.append(r[4] - ml); Cd.append(r[1])


def ols_cluster(y, xs, cl):
    """OLS without a constant (data already demeaned) with country-clustered standard errors."""
    X = [list(r) for r in zip(*xs)]
    k = len(X[0])
    XtX = [[sum(X[t][i] * X[t][j] for t in range(len(X))) for j in range(k)] for i in range(k)]
    b = solve(XtX, [sum(X[t][i] * y[t] for t in range(len(X))) for i in range(k)])
    e = [y[t] - sum(b[i] * X[t][i] for i in range(k)) for t in range(len(X))]
    inv = [solve(XtX, [1.0 if i == j else 0.0 for i in range(k)]) for j in range(k)]
    meat = [[0.0] * k for _ in range(k)]
    for g in set(cl):
        sg = [sum(X[t][i] * e[t] for t in range(len(X)) if cl[t] == g) for i in range(k)]
        for i in range(k):
            for j in range(k):
                meat[i][j] += sg[i] * sg[j]
    G_ = len(set(cl)); n = len(y)
    adj = G_ / (G_ - 1) * (n - 1) / (n - k)
    V_ = [[adj * sum(inv[i][a] * meat[a][bq] * inv[bq][j] for a in range(k) for bq in range(k)) for j in range(k)]
          for i in range(k)]
    return b, [V_[i][i] ** 0.5 for i in range(k)]


bp, sp_ = ols_cluster(Yd, [Gd, Ld], Cd)
put("pan_n", str(len(Yd))); put("pan_years", str(len(byy)))
put("pan_gap", fmt(bp[0], 2)); put("pan_gap_se", fmt(sp_[0], 2))
put("pan_lvl", fmt(bp[1], 2)); put("pan_lvl_se", fmt(sp_[1], 2))
print("PANEL", len(Yd), [round(x, 3) for x in bp], [round(x, 3) for x in sp_])
# Year by year: the cross-country slope on the gap, with the starting margin in the regression
pos, yrs, neg_years = 0, 0, []
for y, rs in sorted(byy.items()):
    if len(rs) < 10:
        continue
    b_, _, _, _ = ols([r[2] for r in rs], [[r[3] for r in rs], [r[4] for r in rs]])
    yrs += 1
    if b_[1] > 0:
        pos += 1
    else:
        neg_years.append(str(y))
put("pan_yr_n", str(yrs)); put("pan_yr_pos", str(pos)); put("pan_yr_neg", ", ".join(neg_years))
put("pan_yr_first", str(min(y for y, rs in byy.items() if len(rs) >= 10)))
print("yearly slopes positive", pos, "of", yrs, "negative in", neg_years)
# The gaps now, by country, and the order the test expects
gnow_c = {c: mgap(c, LAST) for c in COUNTRIES}
order = sorted(COUNTRIES, key=lambda c: -gnow_c[c])
put("gap_top4", lst(order[:4]))
put("gap_top4_min", fmt(round(min(gnow_c[c] for c in order[:4]), 2)))
put("gap_neg_n", str(sum(gnow_c[c] < 0 for c in COUNTRIES)))
for c in COUNTRIES:
    put(f"gap_{c}", fmt(round(gnow_c[c], 2)))
    put(f"hhm_{c}", fmt(hhm(c, LAST)))
write_csv("table_test_2027.csv", ["country", "code", "mortgage_gap_" + LAST.replace("-", "_"),
                                  "household_margin_" + LAST.replace("-", "_")],
          [[NAMES[c], c, f"{gnow_c[c]:.2f}", f"{hhm(c, LAST):.2f}"] for c in order])

# Household margin by country, both phases (chart)
hrows = []
hch = {}
for c in sorted(COUNTRIES, key=lambda c: -VAR[c]):
    v3 = [hhm(c, mo) for mo in (P0, P1, P2)]
    hch[c] = (round(v3[1] - v3[0], 2), round(v3[2] - v3[1], 2))
    hrows.append([f"{NAMES[c]} ({VAR[c]:.0f}%)", c, f"{hch[c][0]:.2f}", f"{hch[c][1]:.2f}"])
write_csv("chart_countries_households.csv", ["country", "short", "change_rises_pp", "change_cuts_pp"], hrows)
assert all(hch[c][0] > 0 > hch[c][1] for c in HI) and all(hch[c][1] > 0 for c in LO)
put("lo_hh_narrow01_n", NUM[sum(hch[c][0] < 0 for c in LO)])
put("hh_sk01", fmt(hch["SK"][0], 2, True))
assert [c for c in LO if hch[c][0] >= 0] == ["SK"]

# Panel with a control for mortgage type x the ECB's move (during the year and in the six months before),
# for the margin and for its two legs
prow = []
for y in range(2004, 2027):
    a, e = f"{y - 1}-10", f"{y}-10"
    dd_ = DFR[e] - DFR[a]
    dp_ = DFR[a] - DFR[mshift(a, -6)]
    for c in COUNTRIES:
        try:
            la, da = rates(c, a, "hh"); le, de = rates(c, e, "hh")
        except (KeyError, AssertionError, ZeroDivisionError):
            continue
        try:
            g = mgap(c, a)
        except KeyError:
            continue
        mg0 = round(la, 2) - round(da, 2)
        prow.append(dict(y=y, c=c, dm=(round(le, 2) - round(de, 2)) - mg0, dl=round(le, 2) - round(la, 2),
                         dd=round(de, 2) - round(da, 2), g=g, mg=mg0, v=VAR[c] / 100, x=VAR[c] / 100 * dd_,
                         xp=VAR[c] / 100 * dp_))


def dm_(key):
    by = defaultdict(list)
    for r in prow:
        by[r["y"]].append(r[key])
    mu = {y: mean(v) for y, v in by.items()}
    return [r[key] - mu[r["y"]] for r in prow]


clp = [r["c"] for r in prow]
put("pc_n", str(len(prow)))
put("pc_cmin", str(min(len([r for r in prow if r["y"] == y]) for y in set(r["y"] for r in prow))))
for dep in ("dm", "dl", "dd"):
    b_, s_ = ols_cluster(dm_(dep), [dm_("g"), dm_("mg"), dm_("x"), dm_("xp")], clp)
    put(f"pc_{dep}_g", fmt(b_[0], 2, True)); put(f"pc_{dep}_g_se", fmt(s_[0], 2))
    put(f"pc_{dep}_m", fmt(b_[1], 2, True)); put(f"pc_{dep}_m_se", fmt(s_[1], 2))
    print("PC", dep, [round(x, 3) for x in b_], [round(x, 3) for x in s_])
# Year by year: slope of the margin's change on the gap, with the starting margin and the variable share
pos, n_, near, neg, big, recent = 0, 0, [], [], 0, []
byp = defaultdict(list)
for r in prow:
    byp[r["y"]].append(r)
for y, rs in sorted(byp.items()):
    if len(rs) < 10:
        continue
    b_, _, _, _ = ols([r["dm"] for r in rs], [[r["g"] for r in rs], [r["mg"] for r in rs], [r["v"] for r in rs]])
    n_ += 1
    if b_[1] > 0:
        pos += 1
    else:
        neg.append(str(y))
    if 0 < b_[1] < 0.05:
        near.append(str(y))
    if y >= 2022:
        recent.append(b_[1])
put("pcy_n", str(n_)); put("pcy_pos", str(pos)); put("pcy_neg", ", ".join(neg)); put("pcy_near_n", str(len(near)))
put("pcy_recent_min", fmt(min(recent), 2, True))
put("pcy_first", str(min(y for y, rs in byp.items() if len(rs) >= 10)))
print("PCY", pos, n_, neg, near, [round(x, 2) for x in recent])

# Panel by period and with country effects (loan leg, deposit leg, margin)
def fit(rows, country_fe=False):
    def dmn(key):
        out = [r[key] for r in rows]
        for _ in range(30 if country_fe else 1):
            byy_ = defaultdict(list)
            for r, o in zip(rows, out):
                byy_[r["y"]].append(o)
            my_ = {y: mean(v) for y, v in byy_.items()}
            out = [o - my_[r["y"]] for r, o in zip(rows, out)]
            if country_fe:
                byc_ = defaultdict(list)
                for r, o in zip(rows, out):
                    byc_[r["c"]].append(o)
                mc_ = {c: mean(v) for c, v in byc_.items()}
                out = [o - mc_[r["c"]] for r, o in zip(rows, out)]
        return out
    X = [dmn("g"), dmn("mg"), dmn("x"), dmn("xp")]
    cl = [r["c"] for r in rows]
    return {dep: ols_cluster(dmn(dep), X, cl) for dep in ("dl", "dd", "dm")}


SPLITS = [("all", "All years, 2004–2026", lambda r: True, False),
          ("fe", "All years, with country effects", lambda r: True, True),
          ("p1", "2004–2014", lambda r: r["y"] <= 2014, False),
          ("p2", "2015–2021", lambda r: 2015 <= r["y"] <= 2021, False),
          ("p3", "2022–2026", lambda r: r["y"] >= 2022, False),
          ("p3fe", "2022–2026, with country effects", lambda r: r["y"] >= 2022, True)]
trows = []
RAWFIT = {}
for key, label, f, fe in SPLITS:
    rows_ = [r for r in prow if f(r)]
    res = fit(rows_, fe)
    RAWFIT[key] = res
    line = [label, str(len(rows_))]
    # The margin is the loan rate less the deposit rate, so its slope is the loan slope less the deposit slope
    # (exactly, in OLS on the same regressors); it is shown as the difference of the two rounded slopes.
    shown = {d_: round(res[d_][0][0], 2) for d_ in ("dl", "dd")}
    shown["dm"] = round(shown["dl"] - shown["dd"], 2)
    assert abs(shown["dm"] - res["dm"][0][0]) < 0.0101
    for dep in ("dl", "dd", "dm"):
        b_, s_ = res[dep]
        put(f"sp_{key}_{dep}", fmt(shown[dep], 2, True)); put(f"sp_{key}_{dep}_se", fmt(s_[0], 2))
        line += [f"{shown[dep]:.2f}", f"{s_[0]:.2f}"]
    put(f"sp_{key}_n", str(len(rows_)))
    trows.append(line)
    print("SPLIT", line)
for key, label, f in (("no23", "2022–2026 without 2023", lambda r: r["y"] >= 2022 and r["y"] != 2023),):
    rows_ = [r for r in prow if f(r)]
    res = fit(rows_, False)
    l2, d2 = round(res["dl"][0][0], 2) + 0.0, round(res["dd"][0][0], 2) + 0.0
    put(f"sp_{key}_dl", fmt(l2, 2, True)); put(f"sp_{key}_dd", fmt(d2, 2, True))
    put(f"sp_{key}_dm", fmt(round(l2 - d2, 2), 2, True)); put(f"sp_{key}_dm_se", fmt(res["dm"][1][0], 2))
    trows.append([label, str(len(rows_)), f"{l2:.2f}", f"{res['dl'][1][0]:.2f}", f"{d2:.2f}", f"{res['dd'][1][0]:.2f}",
                  f"{round(l2 - d2, 2):.2f}", f"{res['dm'][1][0]:.2f}"])
write_csv("table_panel.csv", ["sample", "country_years", "loan_rate_per_point_of_gap", "se", "deposit_rate_per_point_of_gap",
                              "se", "margin_per_point_of_gap", "se"], trows)
for key in ("p2", "p3", "all"):
    put(f"sp_{key}_share", f"{100 * num(V[f'sp_{key}_dd']) / num(V[f'sp_{key}_dl']):.0f}")
# Year-by-year: count of slopes at least 0.05
cnt05 = 0
for y, rs in sorted(byp.items()):
    if len(rs) < 10:
        continue
    b_, _, _, _ = ols([r["dm"] for r in rs], [[r["g"] for r in rs], [r["mg"] for r in rs], [r["v"] for r in rs]])
    cnt05 += b_[1] >= 0.05
    if y >= 2022:
        assert b_[1] >= 0.05
put("pcy_05", str(cnt05))
# Per standard deviation (within years): gap against starting margin
def sd_within(key):
    xs = dm_(key)
    return (sum(x * x for x in xs) / (len(xs) - 1)) ** 0.5
sg_, sm_ = sd_within("g"), sd_within("mg")
bm_, _ = ols_cluster(dm_("dm"), [dm_("g"), dm_("mg"), dm_("x"), dm_("xp")], clp)
put("sd_g", fmt(sg_, 2)); put("sd_m", fmt(sm_, 2))
put("sd_eff_g", fmt(bm_[0] * sg_, 2, True)); put("sd_eff_m", fmt(bm_[1] * sm_, 2, True))
put("sd_eff_m_abs", fmt(abs(bm_[1] * sm_), 2))
put("hi_n_w", NUM[len(HI)]); put("lo_n_w", NUM[len(LO)]); put("gap_neg_n_w", NUM[sum(gnow_c[c] < 0 for c in COUNTRIES)])
put("pcy_near_n_w", NUM[int(V["pcy_near_n"])])


# Year-by-year slopes (with the starting margin and variable share as controls), loan, deposit and margin
yrows = []
for y, rs in sorted(byp.items()):
    if len(rs) < 10:
        continue
    X_ = [[r["g"] for r in rs], [r["mg"] for r in rs], [r["v"] for r in rs]]
    bl_, sl_, _, _ = ols([r["dl"] for r in rs], X_)
    bd_, sd_, _, _ = ols([r["dd"] for r in rs], X_)
    bm2, sm2, _, _ = ols([r["dm"] for r in rs], X_)
    l2, d2 = round(bl_[1], 2), round(bd_[1], 2)
    m2 = round(l2 - d2, 2)  # margin slope shown as loan slope less deposit slope (both rounded)
    assert abs(m2 - bm2[1]) < 0.0101 and (m2 > 0) == (bm2[1] > 0)
    yrows.append([str(y), str(len(rs)), f"{l2:.2f}", f"{d2:.2f}", f"{m2:.2f}", f"{sm2[1]:.2f}"])
    if y >= 2022:
        put(f"yr{y}_dl", fmt(l2, 2, True)); put(f"yr{y}_dd", fmt(d2, 2, True)); put(f"yr{y}_dm", fmt(m2, 2, True))
write_csv("table_yearly.csv", ["year_to_october", "countries", "loan_rate_slope", "deposit_rate_slope", "margin_slope",
                               "margin_slope_se"], yrows)

pos_since = [y for y, rs in sorted(byp.items()) if len(rs) >= 10]
first_run = None
for row in reversed(yrows):
    if float(row[4]) > 0:
        first_run = row[0]
    else:
        break
put("pcy_pos_since", first_run)
put("pcy_run_n", str(sum(1 for r in yrows if int(r[0]) >= int(first_run))))
# Country effects within 2022-2026
res_ = fit([r for r in prow if r["y"] >= 2022], True)
for dep in ("dl", "dd", "dm"):
    put(f"sp_p3fe_{dep}_se", fmt(res_[dep][1][0], 2))
put("sp_p3fe_dl", fmt(round(res_["dl"][0][0], 2), 2, True)); put("sp_p3fe_dd", fmt(round(res_["dd"][0][0], 2), 2, True))
put("sp_p3fe_dm", fmt(round(round(res_["dl"][0][0], 2) - round(res_["dd"][0][0], 2), 2), 2, True))
mx = max(yrows[-10:], key=lambda r: float(r[3]) / float(r[2]) if float(r[2]) > 0.1 else -9)
put("dep_share_max", f"{100 * float(mx[3]) / float(mx[2]):.0f}"); put("dep_share_max_year", mx[0])
ses = [float(r[5]) for r in yrows]
put("yr_se_min", fmt(min(ses), 2)); put("yr_se_max", fmt(max(ses), 2))
put("sd_eff_g_abs", fmt(abs(bm_[0] * sg_), 2))
# Difference between periods in the deposit slope (independent samples)
# From the unrounded estimates (1.4); the rounded figures shown give 1.6. Both are below 2, which is all the text says.
_a, _b = RAWFIT["p1"]["dd"], RAWFIT["p3"]["dd"]
z_ = (_a[0][0] - _b[0][0]) / (_a[1][0] ** 2 + _b[1][0] ** 2) ** 0.5
z_shown = (num(V["sp_p1_dd"]) - num(V["sp_p3_dd"])) / (num(V["sp_p1_dd_se"]) ** 2 + num(V["sp_p3_dd_se"]) ** 2) ** 0.5
assert z_ < 2 and z_shown < 2
put("z_dd_p1p3", fmt(z_, 1))
z2 = (num(V["sp_p1_dd"]) - num(V["sp_p2_dd"])) / (num(V["sp_p1_dd_se"]) ** 2 + num(V["sp_p2_dd_se"]) ** 2) ** 0.5
put("z_dd_p1p2", fmt(z2, 1))
# Years in which deposit rates rose more with the gap than loan rates did
catch = [r[0] for r in yrows if float(r[3]) > float(r[2]) and float(r[3]) > 0.2]
put("catch_years", ", ".join(catch[:-1]) + " and " + catch[-1] if len(catch) > 1 else catch[0])
# Cuts ending at the last cut (May 2024 to June 2025), fixed-rate group, households
v_ = [gm(LO, m_, "hh") for m_ in (P1, "2025-06")]
put("lo_hh_p1_jun25", fmt(round(v_[1][2] - v_[0][2], 2), 2, True))
# Malta household changes
put("mt_hh01", fmt(hch["MT"][0], 2, True)); put("mt_hh12", fmt(hch["MT"][1], 2, True))
put("mt_hh01_abs", fmt(abs(hch["MT"][0]), 2)); put("lu_hh12_abs", fmt(abs(hch["LU"][1]), 2))
assert hch["MT"][0] < 0 and hch["LU"][1] > 0
put("lu_hh12", fmt(hch["LU"][1], 2, True))
# Belgium left out
_, _, d12be = ph_changes([c for c in LO if c != "BE"], "hh")
put("r_hh_out_lo12_be", fmt(d12be, 2, True))
# Household overnight deposit rate, euro area, rises
put("ea_hh_on_p0", fmt(R[("dep_hh_overnight", "U2")][P0], 2)); put("ea_hh_on_p1", fmt(R[("dep_hh_overnight", "U2")][P1], 2))
put("ea_hh_on_pt", f"{100 * (round(R[('dep_hh_overnight', 'U2')][P1], 2) - round(R[('dep_hh_overnight', 'U2')][P0], 2)) / rise:.0f}")
# Firms and all customers, fixed-rate group, rises
put("lo_all01", V["r_all_main_lo01"]); put("lo_nfc01", V["r_nfc_main_lo01"])

# Deposit leg and loan leg against the ECB's rate, fixed-rate group, households
for i, mo in enumerate((P0, P1, P2)):
    lr, dr, _ = gm(LO, mo, "hh")
    d = round(DFR[mo], 2)
    put(f"lo_hh_depleg_p{i}", fmt(d - dr, 2)); put(f"lo_hh_loanleg_p{i}", fmt(lr - d, 2))
    put(f"lo_hh_depleg_p{i}_abs", fmt(abs(d - dr), 2)); put(f"lo_hh_loanleg_p{i}_abs", fmt(abs(lr - d), 2))
assert num(V["lo_hh_depleg_p0"]) < 0 < num(V["lo_hh_depleg_p1"]) and num(V["lo_hh_loanleg_p1"]) < 0 < num(V["lo_hh_loanleg_p0"])

# Euro area at June 2022 stocks of each category (mix held too)
def ea_cat(mo, base):
    c = "U2"
    li = sum(lstock(c, base, k) * R[(k, c)][mo] for k in SECT["all"][0]) / 1e5
    di = sum(S[(k, c)][base] * R[(k, c)][mo] for k in DEPS) / 1e5
    return round(li) - round(di)
cm = [ea_cat(mo, P0) for mo in (P0, P1, P2)]
put("acct_netm_01", str(cm[1] - cm[0])); put("acct_netm_12", str(cm[2] - cm[1]))
put("acct_mix01", str((cm[1] - cm[0]) - int(V["acct_netc_01"])))
put("acct_mix12", str(int(V["acct_netc_12"]) - (cm[2] - cm[1])))
put("ca_p1", fmt(mean([v for w, v in ILMW["current_accounts"].items() if week_month(w) == P1]) / 1e6, 2))
assert (cm[2] - cm[1]) < int(V["acct_netc_12"])
put("acct_bank_total01", str((acct[1][2] - acct[0][2]) + (acct[1][3] - acct[0][3])))
put("ca_p0", fmt(mean([v for w, v in ILMW["current_accounts"].items() if week_month(w) == P0]) / 1e6, 2))
print("constant mix", cm)

# ---------------------------------------------------------------- v9: does the customer margin reach reported income?
# ECB supervisory banking statistics (SUP, I2120): net interest margin of all supervised institutions by country,
# year to date and annualised by the ECB; the second-quarter figure covers January to June. Compared with the
# customer margin (all customer business, and households) averaged over the same six months, from MIR and BSI.
NIM = load("raw_ecb_sup_nim.csv")
NIMY = (2022, 2024, 2026)


def h1_margin(c, y, which):
    # Monthly margins from rates rounded to two decimals, summed in hundredths and averaged with half-up
    # rounding (decimal arithmetic), so a reader averaging the shown monthly figures gets the same answer.
    from decimal import Decimal, ROUND_HALF_UP
    cents = 0
    for mo in range(1, 7):
        lr, dr = rates(c, f"{y}-{mo:02d}", which)
        cents += int(round(round(lr, 2) * 100)) - int(round(round(dr, 2) * 100))
    return float((Decimal(cents) / Decimal(600)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


nrows, NM = [], {}
for c in sorted(COUNTRIES, key=lambda c: -VAR[c]):
    n3 = [NIM[("nim_all_supervised", c)].get(f"{y}-Q2") for y in NIMY]
    if n3[0] is None or n3[1] is None:
        continue
    a3 = [h1_margin(c, y, "all") for y in NIMY]
    h3 = [h1_margin(c, y, "hh") for y in NIMY]
    d = dict(n01=round(n3[1] - n3[0], 2), n12=None if n3[2] is None else round(n3[2] - n3[1], 2), a01=round(a3[1] - a3[0], 2),
             a12=round(a3[2] - a3[1], 2), h01=round(h3[1] - h3[0], 2), h12=round(h3[2] - h3[1], 2))
    NM[c] = d
    nrows.append([NAMES[c], c, f"{VAR[c]:.0f}", "variable" if c in HI else "fixed" if c in LO else "between"]
                 + ["" if x is None else f"{x:.2f}" for x in n3] + [f"{x:.2f}" for x in a3] + [f"{x:.2f}" for x in h3]
                 + ["" if d[k] is None else f"{d[k]:.2f}" for k in ("n01", "n12", "a01", "a12")])
write_csv("table_nim.csv", ["country", "code", "variable_share_pct", "group",
                            "nim_h1_2022", "nim_h1_2024", "nim_h1_2026",
                            "customer_margin_h1_2022", "customer_margin_h1_2024", "customer_margin_h1_2026",
                            "household_margin_h1_2022", "household_margin_h1_2024", "household_margin_h1_2026",
                            "nim_change_rises", "nim_change_cuts", "customer_margin_change_rises",
                            "customer_margin_change_cuts"], nrows)
NCP = {"01": list(NM), "12": [c for c in NM if NM[c]["n12"] is not None]}
for ph in ("01", "12"):
    put(f"nim_n{ph}", str(len(NCP[ph])))
put("nim_missing12", ", ".join(NAMES[c] for c in NM if NM[c]["n12"] is None))
put("nim_missing", lst([c for c in COUNTRIES if c not in NM]) if any(c not in NM for c in COUNTRIES) else "none")


def slope_corr(x, y):
    mx, my = mean(x), mean(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    sxx = sum((a - mx) ** 2 for a in x); syy = sum((b - my) ** 2 for b in y)
    return sxy / sxx, sxy / (sxx * syy) ** 0.5, my - sxy / sxx * mx


def ranks(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r_ = [0.0] * len(v)
    i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
            j += 1
        for k in range(i, j + 1):
            r_[o[k]] = (i + j) / 2
        i = j + 1
    return r_


for ph in ("01", "12"):
    NC = NCP[ph]
    x = [NM[c]["a" + ph] for c in NC]; y = [NM[c]["n" + ph] for c in NC]
    b_, r_, a_ = slope_corr(x, y)
    put(f"nim_b{ph}", fmt(b_, 2)); put(f"nim_r{ph}", fmt(r_, 2)); put(f"nim_a{ph}", fmt(a_, 2, True))
    put(f"nim_a{ph}_abs", fmt(abs(a_), 2))
    put(f"nim_rho{ph}", fmt(slope_corr(ranks(x), ranks(y))[1], 2))
    loo = [slope_corr([NM[c]["a" + ph] for c in NC if c != o], [NM[c]["n" + ph] for c in NC if c != o])[0] for o in NC]
    put(f"nim_b{ph}_min", fmt(min(loo), 2)); put(f"nim_b{ph}_max", fmt(max(loo), 2))
    nb = [c for c in NC if c not in ("EE", "LV", "LT")]
    put(f"nim_b{ph}_nobaltic", fmt(slope_corr([NM[c]["a" + ph] for c in nb], [NM[c]["n" + ph] for c in nb])[0], 2))
    hx = [NM[c]["h" + ph] for c in NC]
    put(f"nim_rh{ph}", fmt(slope_corr(hx, y)[1], 2))
    print("NIM", ph, round(b_, 3), round(r_, 3), round(a_, 3), min(loo), max(loo))
# Country chart for the rises: customer margin change against reported margin change, ordered by the former
rc = sorted(NCP["01"], key=lambda c: -NM[c]["a01"])
write_csv("chart_nim_countries.csv", ["country", "short", "customer_margin_change_rises_pp", "reported_nim_change_rises_pp"],
          [[NAMES[c], c, f"{NM[c]['a01']:.2f}", f"{NM[c]['n01']:.2f}"] for c in rc])
top_a = rc[0]; top_n = max(NCP["01"], key=lambda c: NM[c]["n01"])
put("nim_top_c", NAMES[top_a]); assert top_a == top_n
bot_a = rc[-1]; put("nim_bot_c", NAMES[bot_a])
put("nim_bot_n", fmt(NM[bot_a]["n01"], 2, True)); put("nim_bot_a", fmt(NM[bot_a]["a01"], 2, True))
put("nim_top_n", fmt(NM[top_a]["n01"], 2, True)); put("nim_top_a", fmt(NM[top_a]["a01"], 2, True))
# How many of the countries with customer change below the median had reported change below the median?
# Euro area as a whole: customer margin (U2 aggregate rates) against the SSM total reported margin (B01)
ua = [h1_margin("U2", y, "all") for y in NIMY]
nb = [NIM[("nim_all_supervised", "B01")][f"{y}-Q2"] for y in NIMY]
put("ea_cm_h1_22", fmt(ua[0], 2)); put("ea_cm_h1_24", fmt(ua[1], 2)); put("ea_cm_h1_26", fmt(ua[2], 2))
put("ea_cm_d01", fmt(round(ua[1] - ua[0], 2), 2, True)); put("ea_cm_d12", fmt(round(ua[2] - ua[1], 2), 2, True))
put("ssm_nim_d01", fmt(round(nb[1] - nb[0], 2), 2, True)); put("ssm_nim_d12", fmt(round(nb[2] - nb[1], 2), 2, True))
put("ssm_nim_d12_abs", fmt(abs(round(nb[2] - nb[1], 2)), 2))
assert ua[2] > ua[1] and nb[2] < nb[1]
# Without Finland (its banks' figures are dominated by a group whose lending is mostly outside the euro area)
for ph in ("01", "12"):
    nf = [c for c in NCP[ph] if c != "FI"]
    put(f"nim_b{ph}_nofi", fmt(slope_corr([NM[c]["a" + ph] for c in nf], [NM[c]["n" + ph] for c in nf])[0], 2))
# With controls: the variable-rate share, and household deposits over household loans at the start of the phase
for ph, m0 in (("01", P0), ("12", P1)):
    NC = NCP[ph]
    y_ = [NM[c]["n" + ph] for c in NC]
    b1, se1, _, _ = ols(y_, [[NM[c]["a" + ph] for c in NC], [VAR[c] / 100 for c in NC]])
    b2, se2, _, _ = ols(y_, [[NM[c]["a" + ph] for c in NC], [VAR[c] / 100 for c in NC], [(sum(S[(k, c)][m0] for k in ('dep_hh_overnight', 'dep_hh_agreed', 'dep_hh_notice')) / S[('loan_hh_total', c)][m0]) for c in NC]])
    put(f"nimc_b{ph}", fmt(b1[1], 2)); put(f"nimc_b{ph}_se", fmt(se1[1], 2))
    put(f"nimc2_b{ph}", fmt(b2[1], 2)); put(f"nimc2_b{ph}_se", fmt(se2[1], 2))
    put(f"nimc2_dlr{ph}", fmt(b2[3], 2, True)); put(f"nimc2_dlr{ph}_se", fmt(se2[3], 2))
    nf = [c for c in NC if c not in ("FI", "LU")]
    put(f"nim_b{ph}_nofilu", fmt(slope_corr([NM[c]["a" + ph] for c in nf], [NM[c]["n" + ph] for c in nf])[0], 2))
    print("NIMC", ph, [round(x, 3) for x in b1], [round(x, 3) for x in se1], [round(x, 3) for x in b2], [round(x, 3) for x in se2])
# Group averages (shown figures), both measures, both phases
crow = []
for g, lab in ((HI, "Variable-rate"), (LO, "Fixed-rate")):
    for ph, phl in (("01", "rises"), ("12", "cuts and pause")):
        gc = [c for c in g if c in NCP[ph]]
        put(f"nim_gn_{'hi' if g is HI else 'lo'}{ph}", str(len(gc)))
        a_ = round(mean([NM[c]["a" + ph] for c in gc]), 2); n_ = round(mean([NM[c]["n" + ph] for c in gc]), 2)
        tag = ("hi" if g is HI else "lo") + ph
        put(f"nim_g_{tag}", fmt(n_, 2, True)); put(f"cm_g_{tag}", fmt(a_, 2, True))
        put(f"nim_g_{tag}_abs", fmt(abs(n_), 2)); put(f"cm_g_{tag}_abs", fmt(abs(a_), 2))
        crow.append([f"{lab}, {phl}", f"{lab.split('-')[0]}, {'rises' if ph == '01' else 'cuts'}", f"{a_:.2f}", f"{n_:.2f}"])
write_csv("chart_nim.csv", ["group_phase", "short", "customer_margin_change_pp", "reported_nim_change_pp"], crow)
put("nim_ssm_22", fmt(NIM[("nim_all_supervised", "B01")]["2022-Q2"], 2))
put("nim_ssm_24", fmt(NIM[("nim_all_supervised", "B01")]["2024-Q2"], 2))
put("nim_ssm_26", fmt(NIM[("nim_all_supervised", "B01")]["2026-Q2"], 2))
put("nim_last_q", max(p for p in NIM[("nim_all_supervised", "B01")]))
for c in ("FR", "DE", "NL", "BE", "SK"):
    put(f"nim12_{c}", fmt(NM[c]["n12"], 2, True)); put(f"cm12_{c}", fmt(NM[c]["a12"], 2, True))

# ---------------------------------------------------------------- v9: deposit-market control
# Household deposits relative to household loans at the start of each year (BSI stocks): a bank system with
# deposits to spare need not bid for them. Added to the 2022-2026 and all-years panels.
def dep_ratio(c, mo):
    return sum(S[(k, c)][mo] for k in ("dep_hh_overnight", "dep_hh_agreed", "dep_hh_notice")) / S[("loan_hh_total", c)][mo]


for r in prow:
    r["dlr"] = dep_ratio(r["c"], f"{r['y'] - 1}-10")


def fit_dlr(rows):
    def dmn(key):
        by = defaultdict(list)
        for r in rows:
            by[r["y"]].append(r[key])
        mu = {y: mean(v) for y, v in by.items()}
        return [r[key] - mu[r["y"]] for r in rows]
    X = [dmn("g"), dmn("mg"), dmn("x"), dmn("xp"), dmn("dlr")]
    return {dep: ols_cluster(dmn(dep), X, [r["c"] for r in rows]) for dep in ("dl", "dd", "dm")}


for key, f in (("p3", lambda r: r["y"] >= 2022), ("all", lambda r: True)):
    res = fit_dlr([r for r in prow if f(r)])
    l2, d2 = round(res["dl"][0][0], 2), round(res["dd"][0][0], 2)
    put(f"dlr_{key}_dl", fmt(l2, 2, True)); put(f"dlr_{key}_dd", fmt(d2, 2, True))
    put(f"dlr_{key}_dm", fmt(round(l2 - d2, 2), 2, True)); put(f"dlr_{key}_dm_se", fmt(res["dm"][1][0], 2))
    put(f"dlr_{key}_coef_dd", fmt(res["dd"][0][4], 2, True)); put(f"dlr_{key}_coef_dd_se", fmt(res["dd"][1][4], 2))
    put(f"dlr_{key}_coef_dl", fmt(res["dl"][0][4], 2, True)); put(f"dlr_{key}_coef_dl_se", fmt(res["dl"][1][4], 2))
    print("DLR", key, [round(b, 3) for b in res["dm"][0]], [round(b, 3) for b in res["dm"][1]],
          "dd", [round(b, 3) for b in res["dd"][0]])

# ---------------------------------------------------------------- v9: yearly margin slopes (chart) and the test's error rates
write_csv("chart_yearly.csv", ["year_to_october", "margin_slope"], [[r[0], r[4]] for r in yrows])
# The chart darkens the years at 0.10 or more (charts.json "highlight"); check the list there still matches.
_hl = [i for i, r in enumerate(yrows) if float(r[4]) >= 0.10]
_cj = json.load(open(os.path.join(ROOT, "content", "analyses", SLUG, "charts.json")))
assert [c for c in _cj["charts"] if c["id"] == "yearly"][0]["highlight"] == _hl, _hl
put("yr_first", yrows[0][0])
# A single year's slope has a standard error of about the median of 2022-2026's; under a normal approximation:
import statistics as _st
# The 2027 slope's standard error depends on the October 2026 design: the gap is closely tied to the variable
# share, so only the part of the gap the controls do not explain identifies the slope. Expected standard error =
# median residual standard deviation of the yearly regressions 2022-2026 x sqrt(the gap's diagonal element of
# (X'X)^-1) for the October 2026 cross-section (constant, gap, starting margin, variable share).
sig = []
for y, rs in sorted(byp.items()):
    if y >= 2022:
        _, _, _, e_ = ols([r["dm"] for r in rs], [[r["g"] for r in rs], [r["mg"] for r in rs], [r["v"] for r in rs]])
        sig.append((sum(x * x for x in e_) / (len(rs) - 4)) ** 0.5)
Xd = [[1.0, mgap(c, LAST), hhm(c, LAST), VAR[c] / 100] for c in COUNTRIES]
XtXd = [[sum(r[i] * r[j] for r in Xd) for j in range(4)] for i in range(4)]
inv_gg = solve(XtXd, [0.0, 1.0, 0.0, 0.0])[1]
se_rec = _st.median(sig) * inv_gg ** 0.5
# Share of the October 2026 gap's variance explained by the two controls
_bg, _, r2_g, _ = ols([mgap(c, LAST) for c in COUNTRIES], [[hhm(c, LAST) for c in COUNTRIES], [VAR[c] / 100 for c in COUNTRIES]])
put("test_r2_gap", f"{100 * r2_g:.0f}")
put("test_se_hist", fmt(_st.median([float(r[5]) for r in yrows if int(r[0]) >= 2022]), 2))
print("TEST se", round(se_rec, 3), "sigma", [round(x, 3) for x in sig], "r2 gap", round(r2_g, 3))
from math import erf as _erf


def _phi(z):
    return 0.5 * (1 + _erf(z / 2 ** 0.5))


b_true = num(V["sp_p3_dm"])
put("test_se", fmt(se_rec, 2))
put("test_p_fail_true", f"{100 * _phi(-b_true / se_rec):.0f}")  # chance the test fails although the claim holds
put("test_p_fail_null", "50")  # chance it fails if the true slope is zero
assert abs(_phi(0) - 0.5) < 1e-12
put("test_p_pass_null", f"{100 * (1 - _phi(0.10 / se_rec)):.0f}")  # chance a zero slope still reaches 0.10
put("test_p_pass_true", f"{100 * (1 - _phi((0.10 - b_true) / se_rec)):.0f}")
b_low = num(V["sp_p2_dm"])  # 2015-2021 pooled margin slope
put("test_b_low", fmt(b_low, 2, True))
put("test_p_fail_low", f"{100 * _phi(-b_low / se_rec):.0f}"); put("test_p_pass_low", f"{100 * (1 - _phi((0.10 - b_low) / se_rec)):.0f}")
# Record of the three outcomes in past years (shown slopes)
ms = [(int(r[0]), float(r[4])) for r in yrows]
put("rec_below0", str(sum(m <= 0 for _, m in ms))); put("rec_mid", str(sum(0 < m < 0.10 for _, m in ms)))
put("rec_above", str(sum(m >= 0.10 for _, m in ms)))
put("rec_above_since", str(sum(m >= 0.10 for y, m in ms if y >= 2014))); put("rec_n_since", str(sum(y >= 2014 for y, _ in ms)))

# Downloadable record of the reported-margin fits and of the deposit-ratio control
frows = []
for ph, lab in (("01", "rises (H1 2022 to H1 2024)"), ("12", "cuts and pause (H1 2024 to H1 2026)")):
    frows += [[lab, "customer margin only", V[f"nim_n{ph}"], V[f"nim_b{ph}"], "", V[f"nim_r{ph}"]],
              [lab, "customer margin only: intercept", V[f"nim_n{ph}"], V[f"nim_a{ph}"].replace("−", "-").lstrip("+"), "", ""],
              [lab, "with variable-rate share", V[f"nim_n{ph}"], V[f"nimc_b{ph}"], V[f"nimc_b{ph}_se"], ""],
              [lab, "with variable-rate share and household deposits over loans", V[f"nim_n{ph}"], V[f"nimc2_b{ph}"],
               V[f"nimc2_b{ph}_se"], ""],
              [lab, "coefficient on deposits over loans (same model)", V[f"nim_n{ph}"], V[f"nimc2_dlr{ph}"].replace("−", "-").lstrip("+"),
               V[f"nimc2_dlr{ph}_se"], ""],
              [lab, "customer margin only, leaving out one country: lowest", "", V[f"nim_b{ph}_min"], "", ""],
              [lab, "customer margin only, leaving out one country: highest", "", V[f"nim_b{ph}_max"], "", ""],
              [lab, "customer margin only, without Finland and Luxembourg", "", V[f"nim_b{ph}_nofilu"], "", ""],
              [lab, "customer margin only, without Estonia, Latvia and Lithuania", "", V[f"nim_b{ph}_nobaltic"], "", ""]]
write_csv("table_nim_fits.csv", ["phase", "specification", "countries", "slope_or_coefficient", "se", "correlation"], frows)
write_csv("table_deposit_control.csv", ["sample", "loan_rate_per_point_of_gap", "deposit_rate_per_point_of_gap",
                                        "margin_per_point_of_gap", "margin_se", "deposit_ratio_coef_loan_rate", "se",
                                        "deposit_ratio_coef_deposit_rate", "se"],
          [["2022–2026", V["dlr_p3_dl"].replace("−", "-").lstrip("+"), V["dlr_p3_dd"].replace("−", "-").lstrip("+"),
            V["dlr_p3_dm"].replace("−", "-").lstrip("+"), V["dlr_p3_dm_se"], V["dlr_p3_coef_dl"].replace("−", "-").lstrip("+"),
            V["dlr_p3_coef_dl_se"], V["dlr_p3_coef_dd"].replace("−", "-").lstrip("+"), V["dlr_p3_coef_dd_se"]]])
# ---------------------------------------------------------------- v11 additions
# Countries whose household margin moved in opposite directions in the two phases
put("hh_flip_n", str(sum((hch[c][0] > 0) != (hch[c][1] > 0) for c in COUNTRIES)))
put("hh_flip_match_n", str(sum(((hch[c][0] > 0 > hch[c][1]) and VAR[c] >= 50) or ((hch[c][0] < 0 < hch[c][1]) and VAR[c] < 50)
                               for c in COUNTRIES)))
put("hh_both_up", lst([c for c in COUNTRIES if hch[c][0] > 0 and hch[c][1] > 0]))
# Fixed-rate group, households, cuts and pause: loan rate over the ECB rate, and the ECB rate over the deposit rate
put("lo_loanleg_d12", fmt(round(num(V["lo_hh_loanleg_p2"]) - num(V["lo_hh_loanleg_p1"]), 2), 2, True))
put("lo_depleg_d12", fmt(round(num(V["lo_hh_depleg_p2"]) - num(V["lo_hh_depleg_p1"]), 2), 2, True))
put("lo_depleg_d12_abs", fmt(abs(round(num(V["lo_hh_depleg_p2"]) - num(V["lo_hh_depleg_p1"]), 2)), 2))
# Error rates under the test's own specification: average of the yearly margin slopes in each period
# Computed from the figures shown: the slopes rounded to two decimals and the standard error as displayed (0.17).
ys = {int(r[0]): float(r[4]) for r in yrows}
se_disp = round(se_rec, 2)
# Each cell is rounded on its own (rows need not sum to 100).
for key, lo_, hi_ in (("a", 2022, 2026), ("p", None, None), ("b", 2015, 2021), ("z", None, None)):
    if key == "p":
        bb = num(V["sp_p3_dm"])  # pooled panel slope, 2022-2026, as shown
    elif key == "z":
        bb = 0.0
    else:
        bb = round(mean([ys[y] for y in range(lo_, hi_ + 1)]), 2)
    f_, p_ = 100 * _phi(-bb / se_disp), 100 * (1 - _phi((0.10 - bb) / se_disp))
    u_ = 100 * (_phi((0.10 - bb) / se_disp) - _phi(-bb / se_disp))
    put(f"test_m{key}", fmt(bb, 2, True) if key != "z" else "0")
    put(f"test_m{key}_fail", f"{f_:.0f}"); put(f"test_m{key}_pass", f"{p_:.0f}"); put(f"test_m{key}_und", f"{u_:.0f}")
# Support readings in which loan rates did not rise with the gap (no repricing for deposits to lag)
yl = {int(r[0]): float(r[2]) for r in yrows}
put("rec_above_rep", str(sum(1 for y in ys if ys[y] >= 0.10 and yl[y] > 0)))
put("rec_above_norep", ", ".join(str(y) for y in sorted(ys) if ys[y] >= 0.10 and yl[y] <= 0))
# Which countries identify the 2027 slope: residuals of the October 2026 gap on the two controls
gres = {c: e for c, e in zip(COUNTRIES, ols([mgap(c, LAST) for c in COUNTRIES],
                                            [[hhm(c, LAST) for c in COUNTRIES], [VAR[c] / 100 for c in COUNTRIES]])[3])}
top = sorted(COUNTRIES, key=lambda c: -abs(gres[c]))[:4]
put("test_id4", lst(top))
put("test_id4_share", f"{100 * sum(gres[c] ** 2 for c in top) / sum(e ** 2 for e in gres.values()):.0f}")
print("ID", [(c, round(gres[c], 2)) for c in top])
# Years since 2014 at least two standard errors above zero (shown figures)
put("yr_t2_since", str(sum(1 for r in yrows if int(r[0]) >= 2014 and float(r[4]) >= 2 * float(r[5]))))
put("yr_t2_list", ", ".join(r[0] for r in yrows if int(r[0]) >= 2014 and float(r[4]) >= 2 * float(r[5])))
for y in (2006, 2009, 2011):
    put(f"yr{y}_dd", [fmt(float(r[3]), 2) for r in yrows if r[0] == str(y)][0])

# The ECB's latest change from its key-rates page (raw_ecb_key_rates_page.csv, written by
# analysis/variable-rate-mortgages/fetch_key_rates.py): a change announced but not yet in force is not in the FM file.
import csv as _csv, datetime as _dt
_kr = list(_csv.DictReader(open(os.path.join(ROOT, "docs", "data", SLUG, "raw_ecb_key_rates_page.csv"), encoding="utf-8")))
_last = _kr[-1]
_d = _dt.date.fromisoformat(_last["effective_date"])
V["dfr_announced"] = "%.2f" % float(_last["deposit_facility_rate"])
V["dfr_announced_date"] = f"{_d.day} {_d.strftime('%B')} {_d.year}"
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
print(len(V), "values")

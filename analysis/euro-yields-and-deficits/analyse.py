#!/usr/bin/env python3
"""Analysis for "Are bond markets judging euro-area governments by their deficits?"

Reads the raw files written by fetch.py in docs/data/euro-yields-and-deficits/ and writes the chart and table
files there, plus content/analyses/euro-yields-and-deficits/values.json (every number the page quotes).

Definitions
  yield       a member's 10-year government bond yield (ECB convergence yield, monthly average), per cent.
  spread      yield less Germany's in the same month, percentage points.
  forecast    the European Commission's Autumn 2026 forecast of each government's deficit, average of 2026-2028
              (AMECO UBLGE with the sign flipped, so a deficit is positive), per cent of GDP, rounded to one decimal.
  the seven   members whose forecast is 4.0% of GDP or more (Belgium, Estonia, Finland, France, Latvia,
              Lithuania, Slovakia); the twelve: the other members.
  gap         median yield of the seven less median yield of the twelve, percentage points. Because Germany's yield
              cancels, it is the same as the gap between median spreads; a common move of all yields, or a move of
              Germany's, leaves it unchanged.
  rank corr.  Spearman correlation across members between yields and forecasts (+1: the larger the forecast
              deficit, the higher the yield, in every pair).
  windows     2019 = the twelve months of 2019; spring 2024 = March-May 2024; autumn 2026 = October-November 2026.
              A window's figure for a member is the average of its monthly yields (or spreads).
  members     the 19 members other than Germany that used the euro throughout 2023-2026 (Bulgaria, a member from
              2026, is left out). Years before a member adopted the euro are left out of the yearly record.

All rounding is half-up on decimal arithmetic from the raw strings. Python standard library only.
Run from the repository root after fetch.py.
"""
import csv
import json
import math
import os
import statistics as st
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP

SLUG = "euro-yields-and-deficits"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG)

NAMES = {"AT": "Austria", "BE": "Belgium", "CY": "Cyprus", "DE": "Germany", "EE": "Estonia", "ES": "Spain",
         "FI": "Finland", "FR": "France", "GR": "Greece", "HR": "Croatia", "IE": "Ireland", "IT": "Italy",
         "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "MT": "Malta", "NL": "Netherlands",
         "PT": "Portugal", "SI": "Slovenia", "SK": "Slovakia"}
# Year each member adopted the euro (ECB, "Which countries use the euro", read 20 December 2026)
EURO_SINCE = {"AT": 1999, "BE": 1999, "CY": 2008, "DE": 1999, "EE": 2011, "ES": 1999, "FI": 1999, "FR": 1999,
              "GR": 2001, "HR": 2023, "IE": 1999, "IT": 1999, "LT": 2015, "LU": 1999, "LV": 2014, "MT": 2008,
              "NL": 1999, "PT": 1999, "SI": 2007, "SK": 2009}
BORDER_RUSSIA = ["EE", "FI", "LT", "LV"]
W2019 = [f"2019-{m:02d}" for m in range(1, 13)]
SPRING24 = ["2024-03", "2024-04", "2024-05"]
AUTUMN26 = ["2026-10", "2026-11"]

V = {}


def q(x, nd=2):
    """Round half up (x a Decimal or float) and return the string."""
    d = x if isinstance(x, Decimal) else Decimal(repr(x))
    return str(d.quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))


def sgn(s):
    return s if s.startswith("-") or float(s) == 0 else "+" + s


def put(key, value):
    V[key] = value


def read(name):
    with open(os.path.join(DATA, name)) as f:
        return list(csv.DictReader(f))


def write(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def ranks(v):
    s = sorted(v)
    return [(s.index(x) + len(s) - 1 - s[::-1].index(x)) / 2 + 1 for x in v]


def spearman(xs, ys):
    return st.correlation(ranks(xs), ranks(ys))


def ols(X, y):
    """OLS with a constant; X is a list of regressors (each a list). Returns coefficients and standard errors."""
    n, k = len(y), len(X) + 1
    M = [[1.0] + [float(x[i]) for x in X] for i in range(n)]
    y = [float(v) for v in y]
    A = [[sum(M[r][i] * M[r][j] for r in range(n)) for j in range(k)] + [1.0 if i == j else 0.0 for j in range(k)]
         for i in range(k)]
    for i in range(k):
        p = A[i][i]
        A[i] = [v / p for v in A[i]]
        for j in range(k):
            if j != i:
                f = A[j][i]
                A[j] = [a - f * b for a, b in zip(A[j], A[i])]
    inv = [row[k:] for row in A]
    xty = [sum(M[r][i] * y[r] for r in range(n)) for i in range(k)]
    b = [sum(inv[i][j] * xty[j] for j in range(k)) for i in range(k)]
    res = [y[r] - sum(b[i] * M[r][i] for i in range(k)) for r in range(n)]
    s2 = sum(e * e for e in res) / (n - k)
    se = [math.sqrt(s2 * inv[i][i]) for i in range(k)]
    return b, se


# ---------------------------------------------------------------- data
Y = defaultdict(dict)
for x in read("raw_ecb_irs.csv"):
    Y[x["country"]][x["month"]] = Decimal(x["yield"])
EDP = defaultdict(dict)
for x in read("raw_eurostat_edp.csv"):
    cc = "GR" if x["country"] == "EL" else x["country"]
    EDP[(cc, x["item"])][int(x["year"])] = Decimal(x["value"])
AM = defaultdict(dict)
for x in read("raw_ameco_forecasts.csv"):
    AM[(x["country"], x["item"])][int(x["year"])] = Decimal(x["value"])
DFR = [(x["date_from"], Decimal(x["rate"])) for x in read("raw_ecb_dfr.csv")]

MEMBERS = sorted(c for c in Y if c != "DE")
assert len(MEMBERS) == 19, MEMBERS
LAST = max(Y["DE"])
assert LAST == "2026-11" and all(LAST in Y[c] for c in MEMBERS)


def wavg(c, ms):
    return sum(Y[c][m] for m in ms) / len(ms)


def wspread(c, ms):
    return sum(Y[c][m] - Y["DE"][m] for m in ms) / len(ms)


FC = {c: Decimal(q(-sum(AM[(c, "UBLGE")][t] for t in (2026, 2027, 2028)) / 3, 1)) for c in MEMBERS + ["DE"]}
SEVEN = [c for c in MEMBERS if FC[c] >= Decimal("4.0")]
TWELVE = [c for c in MEMBERS if c not in SEVEN]
assert SEVEN == ["BE", "EE", "FI", "FR", "LT", "LV", "SK"], SEVEN
put("seven_names", "Belgium, Estonia, Finland, France, Latvia, Lithuania and Slovakia")
put("n_seven", "seven")
put("n_twelve", "twelve")
put("seven_fc_min", q(min(FC[c] for c in SEVEN), 1))
put("seven_fc_max", q(max(FC[c] for c in SEVEN), 1))
put("twelve_fc_max", q(max(FC[c] for c in TWELVE), 1))
put("twelve_fc_max_name", NAMES[max(TWELVE, key=lambda c: FC[c])])
put("DE_fc", q(FC["DE"], 1))


def gap(ms, excl=(), members=None):
    """Median window yield of the seven less that of the twelve (members available in every month of ms)."""
    s = [c for c in SEVEN if c not in excl and (members is None or c in members)]
    t = [c for c in TWELVE if c not in excl and (members is None or c in members)]
    return st.median([wavg(c, ms) for c in s]) - st.median([wavg(c, ms) for c in t])


# ---------------------------------------------------------------- lead chart: median spread of each group, monthly
months = [m for m in sorted(Y["DE"]) if "2023-01" <= m <= LAST]
lead = []
for m in months:
    a = st.median([Y[c][m] - Y["DE"][m] for c in SEVEN])
    b = st.median([Y[c][m] - Y["DE"][m] for c in TWELVE])
    lead.append((m, q(a, 2), q(b, 2), q(a - b, 2)))  # medians of averages can be exact halves: rounded once, half up, here
write("chart_lead.csv", ["month", "median_spread_seven", "median_spread_twelve", "gap"], lead)
gm = {m: Decimal(g) for m, _, _, g in lead}
pos = [m for m in months if gm[m] > 0]
first_pos = pos[0]
assert all(gm[m] > 0 for m in months if m >= first_pos), "gap not positive every month since it turned"
assert all(gm[m] < 0 for m in months if m < first_pos)
put("first_pos", "October 2024" if first_pos == "2024-10" else first_pos)
assert first_pos == "2024-10"
put("n_pos_months", str(len(pos)))
put("gap_min_since", q(min(gm[m] for m in pos)))
put("gap_min_since_month", {"2026-05": "May 2026"}.get(min(pos, key=lambda m: gm[m]), min(pos, key=lambda m: gm[m])))
put("lead_seven_nov", q(Decimal(lead[-1][1])))
put("lead_twelve_nov", q(Decimal(lead[-1][2])))

# ---------------------------------------------------------------- robust (HC3) least squares
def ols_hc3(X, y):
    """OLS with a constant; returns coefficients and HC3 standard errors."""
    n, k = len(y), len(X) + 1
    M = [[1.0] + [float(x[i]) for x in X] for i in range(n)]
    y = [float(v) for v in y]
    A = [[sum(M[r][i] * M[r][j] for r in range(n)) for j in range(k)] + [1.0 if i == j else 0.0 for j in range(k)]
         for i in range(k)]
    for i in range(k):
        p = A[i][i]
        A[i] = [v / p for v in A[i]]
        for j in range(k):
            if j != i:
                f = A[j][i]
                A[j] = [a - f * b for a, b in zip(A[j], A[i])]
    inv = [row[k:] for row in A]
    xty = [sum(M[r][i] * y[r] for r in range(n)) for i in range(k)]
    b = [sum(inv[i][j] * xty[j] for j in range(k)) for i in range(k)]
    res = [y[r] - sum(b[i] * M[r][i] for i in range(k)) for r in range(n)]
    h = [sum(M[r][i] * inv[i][j] * M[r][j] for i in range(k) for j in range(k)) for r in range(n)]
    w = [(res[r] / (1 - h[r])) ** 2 for r in range(n)]
    meat = [[sum(M[r][i] * M[r][j] * w[r] for r in range(n)) for j in range(k)] for i in range(k)]
    cov = [[sum(inv[i][a] * meat[a][c] * inv[c][j] for a in range(k) for c in range(k)) for j in range(k)] for i in range(k)]
    return b, [math.sqrt(cov[i][i]) for i in range(k)]


# ---------------------------------------------------------------- yearly record: October-November spreads on the previous year's actual deficit
HIST = []
for yr in range(2009, 2027):
    ms = [f"{yr}-10", f"{yr}-11"]
    mem = [c for c in MEMBERS if EURO_SINCE[c] <= yr and all(m in Y[c] for m in ms) and (yr - 1) in EDP[(c, "B9")]]
    sp = [wspread(c, ms) for c in mem]
    d = [-EDP[(c, "B9")][yr - 1] for c in mem]
    rc = spearman([float(v) for v in d], [float(v) for v in sp])
    b, se = ols_hc3([d], sp)
    g = gap(ms, members=mem)
    HIST.append({"yr": yr, "n": len(mem), "rc": rc, "b": b[1], "t": b[1] / se[1], "gap": g,
                 "n7": len([c for c in SEVEN if c in mem]), "n12": len([c for c in TWELVE if c in mem])})
write("chart_yearly.csv", ["year", "members", "rank_correlation_with_previous_year_deficit", "slope_points_per_point_of_deficit",
                           "t_robust", "seven_with_yields", "twelve_with_yields", "gap_seven_less_twelve"],
      [(h["yr"], h["n"], q(h["rc"], 6), q(h["b"], 4), q(h["t"], 2), h["n7"], h["n12"], q(h["gap"], 4)) for h in HIST])
LINE = 0.30
era = {"crisis": [h for h in HIST if h["yr"] <= 2016], "calm": [h for h in HIST if 2017 <= h["yr"] <= 2020],
       "now": [h for h in HIST if h["yr"] >= 2021]}
assert all(h["rc"] >= LINE for h in era["now"]) and all(h["rc"] < LINE for h in era["calm"])
assert all(h["rc"] > 0 for h in HIST)
for k, hs in era.items():
    put(f"rc_{k}_min", q(min(h["rc"] for h in hs)))
    put(f"rc_{k}_max", q(max(h["rc"] for h in hs)))
    put(f"b_{k}_min", q(min(h["b"] for h in hs)))
    put(f"b_{k}_max", q(max(h["b"] for h in hs)))
put("rc_2026", q(HIST[-1]["rc"]))
put("b_2026", q(HIST[-1]["b"]))
put("t_2026", q(HIST[-1]["t"], 1))
put("n_crisis_above", str(sum(1 for h in era["crisis"] if h["rc"] >= LINE)))
put("n_crisis", str(len(era["crisis"])))
put("line", q(LINE))
put("n_2009", str(HIST[0]["n"]))
# the seven against the twelve (groups fixed by today's forecast), October-November each year
neg = [h for h in HIST if h["yr"] <= 2023]
assert all(h["gap"] < 0 for h in neg) and all(h["gap"] > 0 for h in HIST if h["yr"] >= 2024)
put("hist_gap_min_abs", q(-min(h["gap"] for h in neg)))
put("hist_gap_max_abs", q(-max(h["gap"] for h in neg)))
put("hist_gap_min_year", str(min(neg, key=lambda h: h["gap"])["yr"]))
# who paid most in the decade after the crisis (euro members, 2013-2022 average spread)
dec = [f"{yy}-{mm:02d}" for yy in range(2013, 2023) for mm in range(1, 13)]
inn = [c for c in MEMBERS if EURO_SINCE[c] <= 2013 and sum(m in Y[c] for m in dec) >= len(dec) - 1]  # Estonia: no yield before 2020


def avail_spread(c):  # Greece has no yield for July 2015: average over the months available
    return wspread(c, [m for m in dec if m in Y[c]])


top5 = sorted(inn, key=lambda c: -avail_spread(c))[:5]
assert top5 == ["GR", "CY", "PT", "IT", "ES"], [NAMES[c] for c in top5]
put("top5", "Greece, Cyprus, Portugal, Italy and Spain")

# ---------------------------------------------------------------- the flip: robustness, November 2026, and months at or below zero since October 2024
DEBT_EUR = {c: AM[(c, "UDGG_EUR_BN")][2025] for c in MEMBERS}
LARGE = [c for c in MEMBERS if DEBT_EUR[c] >= 200]
assert sorted(LARGE) == ["AT", "BE", "ES", "FI", "FR", "GR", "IE", "IT", "NL", "PT"], LARGE
since = [m for m in months if m >= "2024-10"]


def variant(cut=Decimal("4.0"), excl=(), within=None, stat="median"):
    pool = [c for c in MEMBERS if c not in excl and (within is None or c in within)]
    hi = [c for c in pool if FC[c] >= cut]
    lo = [c for c in pool if FC[c] < cut]
    f = st.median if stat == "median" else st.mean

    def at(m):
        a = Decimal(q(f([Y[c][m] - Y["DE"][m] for c in hi]), 3))
        b = Decimal(q(f([Y[c][m] - Y["DE"][m] for c in lo]), 3))
        return a, b
    a, b = at("2026-11")
    below = [m for m in since if at(m)[0] - at(m)[1] <= 0]
    return {"hi": len(hi), "lo": len(lo), "a": a, "b": b, "gap": a - b, "below": below}


VAR = [("The seven against the twelve (medians)", variant()),
       ("Group averages instead of medians", variant(stat="mean")),
       ("Without France", variant(excl=("FR",))),
       ("Without France and Belgium", variant(excl=("FR", "BE"))),
       ("Without the four bordering Russia", variant(excl=tuple(BORDER_RUSSIA))),
       ("Ten members with debt above €200bn", variant(within=LARGE)),
       ("Line at 3.5% of GDP", variant(cut=Decimal("3.5"))),
       ("Line at 4.5% of GDP", variant(cut=Decimal("4.5"))),
       ("Line at 5.0% of GDP", variant(cut=Decimal("5.0")))]
assert all(v["gap"] > 0 for _, v in VAR)
MONTHNAME = {"01": "January", "02": "February", "03": "March", "04": "April", "05": "May", "06": "June", "07": "July",
             "08": "August", "09": "September", "10": "October", "11": "November", "12": "December"}


def mname(m):
    return f"{MONTHNAME[m[5:]]} {m[:4]}"


tv = ["| Version | Groups | Larger borrowers | Others | Gap | Months at or below zero |", "|---|---:|---:|---:|---:|---:|"]
for lab, v in VAR:
    tv.append(f"| {lab} | {v['hi']} and {v['lo']} | {q(v['a'], 3)} | {q(v['b'], 3)} | {sgn(q(v['gap'], 3))} | {len(v['below'])} |")
put("table_variants", "\n".join(tv))
write("table_variants.csv", ["version", "larger_borrowers", "others", "median_or_mean_larger_nov_2026", "median_or_mean_others_nov_2026",
                             "gap_nov_2026", "months_at_or_below_zero_oct_2024_to_nov_2026", "which_months"],
      [(lab, v["hi"], v["lo"], q(v["a"], 3), q(v["b"], 3), q(v["gap"], 3), len(v["below"]), " ".join(v["below"])) for lab, v in VAR])
V0 = VAR[0][1]
assert not V0["below"]
put("nov_seven", q(V0["a"], 2))
put("nov_twelve", q(V0["b"], 2))
put("nov_gap", q(V0["gap"], 2))
assert q(V0["a"], 2) == lead[-1][1] and q(V0["b"], 2) == lead[-1][2]
put("n_since", str(len(since)))
gmin = [m for m in since if gm[m] == min(gm[x] for x in since)]
put("gap_min_months", " and ".join(mname(m) for m in gmin))
put("gap_min_since", q(min(gm[m] for m in since)))
nbad = sum(1 for _, v in VAR if v["below"])
put("n_var_bad", str(nbad))
put("n_var", str(len(VAR)))
put("large_gap", sgn(q(VAR[5][1]["gap"], 2)))
put("mean_below", " and ".join(mname(m) for m in VAR[1][1]["below"]))
put("large_names", "France, Italy, Spain, Belgium, the Netherlands, Austria, Greece, Portugal, Finland and Ireland")

# ---------------------------------------------------------------- fits: autumn 2026 spread on the starting spread and the deficit (robust errors)
FITS = []
DEF25 = {c: -EDP[(c, "B9")][2025] for c in MEMBERS + ["DE"]}


def fit(key, label, base, x, excl=(), with_de=False):
    k = [c for c in MEMBERS if c not in excl and all(m in Y[c] for m in base) and (base is not W2019 or EURO_SINCE[c] <= 2019)]
    if with_de:
        k = k + ["DE"]
    s0 = [wspread(c, base) for c in k]
    s2 = [wspread(c, AUTUMN26) for c in k]
    b, se = ols_hc3([s0, [x[c] for c in k]], s2)
    FITS.append((key, label, len(k), b, se))


fit("19", "From 2019, Commission forecast", W2019, FC)
fit("19_act", "From 2019, actual 2025 deficit", W2019, DEF25)
fit("19_nofr", "From 2019, forecast, without France", W2019, FC, excl=("FR",))
fit("19_de", "From 2019, forecast, Germany added", W2019, FC, with_de=True)
fit("19_large", "From 2019, forecast, ten largest debtors", W2019, FC, excl=tuple(c for c in MEMBERS if c not in LARGE))
fit("sp24", "From spring 2024, forecast", SPRING24, FC)
fit("sp24_act", "From spring 2024, actual 2025 deficit", SPRING24, DEF25)
tf = ["| Starting point and deficit measure | Members | Per point of deficit | t (robust) |", "|---|---:|---:|---:|"]
for key, lab, n, b, se in FITS:
    put(f"fit_{key}_b", q(b[2]))
    put(f"fit_{key}_t", q(b[2] / se[2], 1))
    tf.append(f"| {lab} | {n} | {sgn(q(b[2]))} | {q(b[2] / se[2], 1)} |")
put("table_fits", "\n".join(tf))
write("table_fits.csv", ["sample", "members", "constant", "per_point_of_starting_spread", "per_point_of_deficit",
                         "robust_se_deficit", "t_robust"],
      [(lab, n, q(b[0], 4), q(b[1], 4), q(b[2], 4), q(se[2], 4), q(b[2] / se[2], 2)) for key, lab, n, b, se in FITS])

# ---------------------------------------------------------------- per-member table
rows = []
for c in MEMBERS:
    s19 = q(wspread(c, W2019)) if all(m in Y[c] for m in W2019) and EURO_SINCE[c] <= 2019 else ""
    s24, s26 = q(wspread(c, SPRING24)), q(wspread(c, AUTUMN26))
    rows.append((c, s19, s24, s26, q(Decimal(s26) - Decimal(s24)), q(FC[c], 1), q(DEF25[c], 1), q(EDP[(c, "GD")][2025], 1)))
rows.sort(key=lambda r: (-Decimal(r[5]), r[0]))
write("table_members.csv", ["country", "spread_2019", "spread_spring_2024", "spread_autumn_2026", "change_spring_2024_to_autumn_2026",
                            "forecast_deficit_2026_28", "deficit_2025", "debt_2025"], [(NAMES[r[0]],) + r[1:] for r in rows])
tbl = ["| Member | Forecast deficit | Deficit 2025 | 2019 | Spring 2024 | Autumn 2026 |", "|---|---:|---:|---:|---:|---:|"]
tbl.append("| **The seven** | | | | | |")
for i, r in enumerate(rows):
    if i == len(SEVEN):
        tbl.append("| **The twelve** | | | | | |")
    tbl.append(f"| {NAMES[r[0]]} | {r[5].replace('-', '−')} | {r[6].replace('-', '−')} | {r[1] or '–'} | {r[2]} | {r[3]} |")
assert [r[0] for r in rows[:7]] == sorted(SEVEN, key=lambda c: (-FC[c], c))
put("table_members", "\n".join(tbl))
chg = {r[0]: Decimal(r[4]) for r in rows}
assert all(chg[c] < 0 for c in TWELVE)
assert [c for c in SEVEN if chg[c] > 0] == ["BE", "FR", "LT"]
for c in MEMBERS:
    r = [x for x in rows if x[0] == c][0]
    put(f"{c}_s19", r[1])
    put(f"{c}_s24", r[2])
    put(f"{c}_s26", r[3])
    put(f"{c}_chg", sgn(r[4]))
    put(f"{c}_fc", r[5])
    put(f"{c}_debt", r[6])
GRrow = max(MEMBERS, key=lambda c: EDP[(c, "GD")][2025])
assert GRrow == "GR"

# France and Italy
fr_it = [m for m in sorted(Y["FR"]) if Y["FR"][m] > Y["IT"][m]]
assert fr_it[0] == "2025-12" and all(m >= "2025-12" for m in fr_it)
put("fr_above_it_n", str(len(fr_it)))
for c in ("FR", "BE", "GR", "PT", "CY"):
    put(f"{c}_def25", q(-EDP[(c, "B9")][2025], 1))
    put(f"{c}_def25_abs", q(abs(EDP[(c, "B9")][2025]), 1))
assert all(EDP[(c, "B9")][2025] > 0 for c in ("GR", "PT", "CY"))
put("FR_nov", q(Y["FR"]["2026-11"] - Y["DE"]["2026-11"]))
put("IT_nov", q(Y["IT"]["2026-11"] - Y["DE"]["2026-11"]))

# ---------------------------------------------------------------- ECB deposit rate (context)
prev = None
cuts, hikes = [], []
for d, v in DFR:
    if prev is not None and d >= "2024-01-01":
        (cuts if v < prev else hikes).append(d)
    prev = v
assert cuts[0] == "2024-06-12" and hikes == ["2026-06-17", "2026-09-16"]
put("n_cuts", str(len(cuts)))
def dfr_at(day):
    r = None
    for d, v in DFR:
        if d <= day:
            r = v
    return r
assert all(dfr_at(f"{yy}-{mm:02d}-28") < 0 for yy in range(2017, 2021) for mm in range(1, 13))
assert all(dfr_at(f"{yy}-{mm:02d}-28") < 0 for yy in (2021,) for mm in range(1, 13))
first2 = min(d for d, v in DFR if v >= 2)
assert first2 == "2022-12-21", first2
assert all(v >= 2 for d, v in DFR if d >= first2)
put("dfr_neg_years", "2017–21")
put("dfr_2pct_since", "December 2022")
put("dfr_from", "4.00")
put("dfr_low", q(min(v for d, v in DFR if d >= "2024-06-01")))
put("dfr_now", q(DFR[-1][1]))
assert DFR[-1][0] == "2026-09-16"

# ---------------------------------------------------------------- the test line and its record
put("test_line", "0")
with open(os.path.join(OUT, "values.json"), "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for h in HIST:
    print(h["yr"], h["n"], "rc %.2f b %.3f t %.1f gap %.2f" % (h["rc"], h["b"], h["t"], h["gap"]))
print(json.dumps({k: v for k, v in V.items() if not k.startswith("table")}, indent=0, sort_keys=True))

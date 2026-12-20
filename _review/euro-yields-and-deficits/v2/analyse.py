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

# ---------------------------------------------------------------- yearly record, October-November, euro members of the time
HIST = []
for yr in range(2009, 2027):
    ms = [f"{yr}-10", f"{yr}-11"]
    mem = [c for c in MEMBERS if EURO_SINCE[c] <= yr and all(m in Y[c] for m in ms)]
    g = gap(ms, members=mem)
    rc = spearman([float(FC[c]) for c in mem], [float(wavg(c, ms)) for c in mem])
    HIST.append((yr, len([c for c in SEVEN if c in mem]), len([c for c in TWELVE if c in mem]), g, rc))
write("chart_yearly.csv", ["year", "seven_in_euro", "twelve_in_euro", "gap_oct_nov", "rank_correlation"],
      [(yr, a, b, q(g, 2), q(rc, 3)) for yr, a, b, g, rc in HIST])
neg = [h for h in HIST if 2009 <= h[0] <= 2023]
assert all(h[3] < 0 for h in neg) and all(h[4] < 0 for h in neg)
assert all(h[3] > 0 for h in HIST if h[0] >= 2024)
put("hist_gap_min", q(min(h[3] for h in neg)))      # most negative
put("hist_gap_max", q(max(h[3] for h in neg)))      # least negative
put("hist_gap_min_year", str(min(neg, key=lambda h: h[3])[0]))
put("hist_rc_min", q(min(h[4] for h in neg)))
put("hist_rc_max", q(max(h[4] for h in neg)))
h09 = HIST[0]
put("gap_2009", q(h09[3]))
put("hist_gap_min_abs", q(-min(h[3] for h in neg)))
put("hist_gap_max_abs", q(-max(h[3] for h in neg)))
# who paid most in the decade after the crisis (euro members, 2013-2022 average spread)
dec = [f"{yy}-{mm:02d}" for yy in range(2013, 2023) for mm in range(1, 13)]
inn = [c for c in MEMBERS if EURO_SINCE[c] <= 2013 and sum(m in Y[c] for m in dec) >= len(dec) - 1]  # Estonia: no yield before 2020


def avail_spread(c):  # Greece has no yield for July 2015: average over the months available
    ms = [m for m in dec if m in Y[c]]
    assert len(ms) >= len(dec) - 1, c
    return wspread(c, ms)


top5 = sorted(inn, key=lambda c: -avail_spread(c))[:5]
assert sorted(top5) == ["CY", "ES", "GR", "IT", "PT"], [NAMES[c] for c in top5]
for yr, a, b, g, rc in HIST:
    if yr >= 2023:
        put(f"gap_{yr}", sgn(q(g)))
        put(f"rc_{yr}", sgn(q(rc)))
put("n_seven_2009", str(h09[1]))

# ---------------------------------------------------------------- windows
def rc_window(ms, excl=()):
    k = [c for c in MEMBERS if c not in excl and all(m in Y[c] for m in ms)]
    return spearman([float(FC[c]) for c in k], [float(wavg(c, ms)) for c in k]), len(k)


for key, ms in (("19", W2019), ("sp24", SPRING24), ("au26", AUTUMN26)):
    mem = [c for c in MEMBERS if all(m in Y[c] for m in ms) and (key != "19" or EURO_SINCE[c] <= 2019)]
    put(f"gap_w{key}", sgn(q(gap(ms, members=mem))))
    put(f"gap_w{key}_abs", q(abs(gap(ms, members=mem))))
    rc, n = rc_window(ms, excl=[c for c in MEMBERS if c not in mem])
    put(f"rc_w{key}", sgn(q(rc)))
    put(f"n_w{key}", str(n))
put("gap_au26_nofr", sgn(q(gap(AUTUMN26, excl=["FR"]))))
put("gap_au26_nofront", sgn(q(gap(AUTUMN26, excl=BORDER_RUSSIA))))
put("gap_au26_nofrbe", sgn(q(gap(AUTUMN26, excl=["FR", "BE"]))))
put("rc_au26_nofr", sgn(q(rc_window(AUTUMN26, excl=["FR"])[0])))
put("rc_au26_nofront", sgn(q(rc_window(AUTUMN26, excl=BORDER_RUSSIA)[0])))
rc_debt = spearman([float(EDP[(c, "GD")][2025]) for c in MEMBERS], [float(wavg(c, AUTUMN26)) for c in MEMBERS])
put("rc_debt_au26", sgn(q(rc_debt)))
rc_debt24 = spearman([float(EDP[(c, "GD")][2025]) for c in MEMBERS], [float(wavg(c, SPRING24)) for c in MEMBERS])
put("rc_debt_sp24", sgn(q(rc_debt24)))

# ---------------------------------------------------------------- fits: autumn 2026 spread on the starting spread and the forecast
FITS = []


def fit(base, label, excl=(), debt=False):
    k = [c for c in MEMBERS if c not in excl and all(m in Y[c] for m in base) and
         (base is not W2019 or EURO_SINCE[c] <= 2019)]
    s0 = [wspread(c, base) for c in k]
    s2 = [wspread(c, AUTUMN26) for c in k]
    X = [s0, [FC[c] for c in k]] + ([[EDP[(c, "GD")][2025] for c in k]] if debt else [])
    b, se = ols(X, s2)
    FITS.append((label, len(k), b, se, debt))
    return {"n": len(k), "b": b[2], "t": b[2] / se[2], "s0": b[1], "debt": b[3] if debt else None,
            "debt_t": b[3] / se[3] if debt else None}


F = {}
F["19"] = fit(W2019, "Starting from 2019, all members then in the euro")
F["19_nofr"] = fit(W2019, "Starting from 2019, without France", excl=("FR",))
F["19_nofront"] = fit(W2019, "Starting from 2019, without the four bordering Russia", excl=tuple(BORDER_RUSSIA))
F["19_debt"] = fit(W2019, "Starting from 2019, with 2025 debt added", debt=True)
F["sp24"] = fit(SPRING24, "Starting from spring 2024, all 19")
F["sp24_nofr"] = fit(SPRING24, "Starting from spring 2024, without France", excl=("FR",))
for key, f in F.items():
    put(f"fit_{key}_b", q(f["b"]))
    put(f"fit_{key}_t", q(f["t"], 1))
    put(f"fit_{key}_n", str(f["n"]))
put("fit_19_debt_debt", q(F["19_debt"]["debt"] * 10, 2))      # per 10 points of GDP
put("fit_19_debt_debt_t", q(F["19_debt"]["debt_t"], 1))
write("table_fits.csv", ["sample", "members", "constant", "per_point_of_starting_spread", "per_point_of_forecast_deficit",
                         "se_forecast", "t_forecast", "per_point_of_debt", "se_debt"],
      [(lab, n, q(b[0], 4), q(b[1], 4), q(b[2], 4), q(se[2], 4), q(b[2] / se[2], 2),
        q(b[3], 5) if d else "", q(se[3], 5) if d else "") for lab, n, b, se, d in FITS])
tf = ["| Sample | Members | Per point of forecast deficit | t |", "|---|---:|---:|---:|"]
for key, lab in (("19", "From 2019"), ("19_nofr", "From 2019, without France"),
                 ("19_nofront", "From 2019, without the four bordering Russia"), ("19_debt", "From 2019, debt added"),
                 ("sp24", "From spring 2024"), ("sp24_nofr", "From spring 2024, without France")):
    f = F[key]
    tf.append(f"| {lab} | {f['n']} | {sgn(q(f['b']))} | {q(f['t'], 1)} |")
put("table_fits", "\n".join(tf))

# ---------------------------------------------------------------- per-member table and bar chart
rows = []
for c in MEMBERS:
    s19 = q(wspread(c, W2019)) if all(m in Y[c] for m in W2019) and EURO_SINCE[c] <= 2019 else ""
    s24, s26 = q(wspread(c, SPRING24)), q(wspread(c, AUTUMN26))
    rows.append((c, s19, s24, s26, q(Decimal(s26) - Decimal(s24)), q(FC[c], 1), q(EDP[(c, "GD")][2025], 1)))
rows.sort(key=lambda r: (-Decimal(r[5]), r[0]))
write("table_members.csv", ["country", "spread_2019", "spread_spring_2024", "spread_autumn_2026", "change_points",
                            "forecast_deficit_2026_28", "debt_2025"], [(NAMES[r[0]],) + r[1:] for r in rows])
tbl = ["| Member | Forecast deficit | 2019 | Spring 2024 | Autumn 2026 | Debt 2025 |", "|---|---:|---:|---:|---:|---:|"]
for r in rows:
    tbl.append(f"| {NAMES[r[0]]} | {r[5]} | {r[1] or '–'} | {r[2]} | {r[3]} | {r[6]} |")
put("table_members", "\n".join(tbl))
write("chart_members.csv", ["country", "short", "forecast_deficit", "change_spring24_autumn26"],
      [(f"{NAMES[r[0]]} ({r[5]})", r[0], r[5], r[4]) for r in rows])
chg = {r[0]: Decimal(r[4]) for r in rows}
put("med_chg_seven", sgn(q(st.median([chg[c] for c in SEVEN]))))
put("med_chg_twelve", sgn(q(st.median([chg[c] for c in TWELVE]))))
put("n_seven_rose", str(sum(1 for c in SEVEN if chg[c] > 0)))
put("n_twelve_rose", str(sum(1 for c in TWELVE if chg[c] > 0)))
assert all(chg[c] < 0 for c in TWELVE)
put("twelve_rose_names", " and ".join(NAMES[c] for c in TWELVE if chg[c] > 0))
fell = [NAMES[c] for c in SEVEN if chg[c] <= 0]
put("seven_fell_names", ", ".join(fell[:-1]) + " and " + fell[-1])
put("seven_rose_names", "Belgium, France and Lithuania")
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
put("dfr_from", "4.00")
put("dfr_low", q(min(v for d, v in DFR if d >= "2024-06-01")))
put("dfr_now", q(DFR[-1][1]))
assert DFR[-1][0] == "2026-09-16"

# ---------------------------------------------------------------- the test line and its record
put("test_line", "0")
with open(os.path.join(OUT, "values.json"), "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for h in HIST:
    print(h[0], h[1], h[2], "gap %.2f rc %.2f" % (h[3], h[4]))
print(json.dumps({k: v for k, v in V.items() if not k.startswith("table")}, indent=0, sort_keys=True))

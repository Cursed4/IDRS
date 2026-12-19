#!/usr/bin/env python3
"""Is the yen still a safe haven?

Reads the raw files in docs/data/yen-safe-haven/ (written by fetch.py) and writes the chart and table CSVs
next to them, plus content/analyses/yen-safe-haven/values.json. Python standard library only.
Run from the repository root:

    python3 analysis/yen-safe-haven/analyse.py

Design.
- Weeks end on Friday. Each series' weekly value is its last observation in the week (Saturday to Friday).
  A week is used when every series needed has a value in it and in the week before.
- Changes are simple per cent changes over the week:
    yen against the dollar  = dollar price of one yen, (JPY per USD a week ago / JPY per USD now - 1) x 100,
                              so a positive number is a yen gain;
    Swiss franc against the dollar, likewise from CHF per USD; the euro against the dollar from USD per EUR;
    the yen against the euro from JPY per EUR (= JPY per USD x USD per EUR);
    US stocks: the Nasdaq Composite's per cent change (the only broad US index FRED carries back to 1990).
- "Response to a 10% fall": -10 times the OLS slope of the currency's weekly change on the stock change,
  i.e. the currency's average gain in a week in which US stocks fall 10%. Standard errors are
  heteroskedasticity-robust (HC1).
- Rate gap: US 2-year Treasury yield (H.15) less Japan's 2-year JGB yield (Ministry of Finance), last value in
  the week; its change in basis points.
- Rate channel: with the gap's change added to the regression, the response splits exactly (OLS algebra) into
    response = direct part + (yen's slope on the gap) x (gap's slope on stocks);
  the second term is the part that comes through the rate gap.
- Flows: Japan's Ministry of Finance weekly report of residents' net acquisition of foreign equity and
  long-term debt ("subtotal"), 100 million yen, for the week Sunday to Saturday; matched to the Friday in it.
- Periods: 1990-99, 2000-07, 2008-19, 2020-26 (to the latest common week), with 2020-21, 2022-24 and
  2025-26 inside the last. The Swiss National Bank held a floor of CHF 1.20 per euro from 6 September 2011 to
  15 January 2015, so franc comparisons also use 2015-19 (from February 2015), which excludes it.
- Rolling: 156-week (three-year) windows, dated by their last week.
"""
import csv
import datetime as dt
import json
import math
import os

SLUG = "yen-safe-haven"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")
V = {}
FLOOR = (dt.date(2011, 9, 6), dt.date(2015, 1, 15))


def put(k, v):
    V[k] = v


def f(x, d=2, plus=False):
    s = f"{x:+.{d}f}" if plus else f"{x:.{d}f}"
    if float(s) == 0:
        s = f"{0:.{d}f}"
    return s


# ---------------------------------------------------------------- load
def load(name, col=1):
    out = {}
    with open(os.path.join(DATA, name)) as fh:
        r = csv.reader(fh)
        next(r)
        for row in r:
            v = row[col].strip()
            if v in ("", "-", "."):
                continue
            out[dt.date.fromisoformat(row[0])] = float(v)
    return out


def weekly(s):
    w = {}
    for d in sorted(s):
        fri = d + dt.timedelta(days=(4 - d.weekday()) % 7)
        w[fri] = s[d]
    return w


RAW = dict(jpy=load("raw_DEXJPUS.csv"), chf=load("raw_DEXSZUS.csv"), eur=load("raw_DEXUSEU.csv"),
           nas=load("raw_NASDAQCOM.csv"), us2=load("raw_DGS2.csv"), vix=load("raw_VIX.csv"),
           jgb2=load("raw_JGB.csv", 2), broad=load("raw_DTWEXBGS.csv"), afe=load("raw_DTWEXAFEGS.csv"))
W = {k: weekly(v) for k, v in RAW.items()}
FLOWS = {}
with open(os.path.join(DATA, "raw_MOF_weekly_securities.csv")) as fh:
    for row in csv.DictReader(fh):
        start = dt.date.fromisoformat(row["week_start"])
        FLOWS[start + dt.timedelta(days=5)] = float(row["assets_subtotal_net"]) / 10.0   # yen billion

need = ["jpy", "chf", "nas", "us2", "jgb2", "vix"]
weeks = sorted(set.intersection(*[set(W[k]) for k in need]))
weeks = [w for w in weeks if w >= dt.date(1990, 1, 5)]
END = weeks[-1]
rows = []
for b in weeks:
    a = b - dt.timedelta(days=7)
    if not all(a in W[k] for k in need):
        continue
    J, C, E, N = W["jpy"], W["chf"], W["eur"], W["nas"]
    gap_a, gap_b = W["us2"][a] - W["jgb2"][a], W["us2"][b] - W["jgb2"][b]
    r = dict(week=b, yen=100 * (J[a] / J[b] - 1), chf=100 * (C[a] / C[b] - 1), stk=100 * (N[b] / N[a] - 1),
             dvix=W["vix"][b] - W["vix"][a], gap=gap_b, gaplag=gap_a, dgap=100 * (gap_b - gap_a),
             us2=W["us2"][b], jgb2=W["jgb2"][b], jpy_level=J[b])
    if a in E and b in E:
        r["eur"] = 100 * (E[b] / E[a] - 1)
        r["yeneur"] = 100 * ((J[a] * E[a]) / (J[b] * E[b]) - 1)
    for k in ("broad", "afe"):
        if a in W[k] and b in W[k]:
            # other currencies' gain against the dollar = minus the dollar index's change
            r[k] = 100 * (W[k][a] / W[k][b] - 1)
    if "broad" in r:
        r["yenbroad"] = 100 * ((1 + r["yen"] / 100) / (1 + r["broad"] / 100) - 1)   # yen against the broad basket
    r["flow"] = FLOWS.get(b)
    rows.append(r)


# ---------------------------------------------------------------- regression
def ols(y, X):
    n, k = len(y), len(X[0])
    xtx = [[sum(X[i][a] * X[i][c] for i in range(n)) for c in range(k)] for a in range(k)]
    xty = [sum(X[i][a] * y[i] for i in range(n)) for a in range(k)]
    A = [row[:] + [1.0 if i == j else 0.0 for j in range(k)] for i, row in enumerate(xtx)]
    for c in range(k):
        p = max(range(c, k), key=lambda q: abs(A[q][c]))
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for q in range(k):
            if q != c:
                fq = A[q][c]
                A[q] = [x - fq * z for x, z in zip(A[q], A[c])]
    inv = [row[k:] for row in A]
    b = [sum(inv[a][j] * xty[j] for j in range(k)) for a in range(k)]
    e = [y[i] - sum(b[a] * X[i][a] for a in range(k)) for i in range(n)]
    meat = [[sum(e[i] ** 2 * X[i][a] * X[i][c] for i in range(n)) for c in range(k)] for a in range(k)]
    cov = [[sum(inv[a][p] * meat[p][q] * inv[q][c] for p in range(k) for q in range(k)) * n / (n - k)
            for c in range(k)] for a in range(k)]
    return b, [math.sqrt(cov[a][a]) for a in range(k)]


FALL = 5.0   # the size of the weekly Nasdaq fall the responses are scaled to, per cent


def resp(R, col):
    """Sell-off response: the currency's change, relative to a week in which the Nasdaq is flat, in a week in which
    it falls FALL per cent; from the slope on the Nasdaq's falls in a regression that lets rises and falls have
    different slopes. Returns (response, s.e., weeks)."""
    R = [r for r in R if r.get(col) is not None]
    b, s = ols([r[col] for r in R], [[1, min(r["stk"], 0.0), max(r["stk"], 0.0)] for r in R])
    return -FALL * b[1], FALL * s[1], len(R)


def resp_sym(R, col, x="stk"):
    """the same with one slope for rises and falls (x = 'dvix': a rise of 10 VIX points)"""
    R = [r for r in R if r.get(col) is not None]
    b, s = ols([r[col] for r in R], [[1, r[x]] for r in R])
    if x == "dvix":
        return 10 * b[1], 10 * s[1], len(R)
    return -FALL * b[1], FALL * s[1], len(R)


def flat(R, col):
    R = [r for r in R if r.get(col) is not None]
    b, s = ols([r[col] for r in R], [[1, min(r["stk"], 0.0), max(r["stk"], 0.0)] for r in R])
    return b[0], s[0]


def split(R, col="yen"):
    """direct part and rate-gap part of the sell-off response (exact by OLS algebra)"""
    b, s = ols([r[col] for r in R], [[1, min(r["stk"], 0.0), max(r["stk"], 0.0), r["dgap"]] for r in R])
    g, gs = ols([r["dgap"] for r in R], [[1, min(r["stk"], 0.0), max(r["stk"], 0.0)] for r in R])
    total = resp(R, col)[0]
    direct = -FALL * b[1]
    rate = -FALL * b[3] * g[1]
    assert abs(direct + rate - total) < 1e-9
    return dict(direct=direct, direct_se=FALL * s[1], rate=rate, gap_per_fall=-FALL * g[1],
                gap_per_fall_se=FALL * gs[1], yen_per_point=100 * b[3], yen_per_point_se=100 * s[3])


def per(lo, hi):
    return lambda w: lo <= w <= hi


D0 = dt.date
PERIODS = [("1990-99", per(D0(1990, 1, 1), D0(1999, 12, 31))), ("2000-07", per(D0(2000, 1, 1), D0(2007, 12, 31))),
           ("2008-19", per(D0(2008, 1, 1), D0(2019, 12, 31))), ("2008-12", per(D0(2008, 1, 1), D0(2012, 12, 31))),
           ("2013-19", per(D0(2013, 1, 1), D0(2019, 12, 31))), ("2015-19", per(D0(2015, 2, 1), D0(2019, 12, 31))),
           ("2020-26", per(D0(2020, 1, 1), END)), ("2020-21", per(D0(2020, 1, 1), D0(2021, 12, 31))),
           ("2022-24", per(D0(2022, 1, 1), D0(2024, 12, 31))), ("2025-26", per(D0(2025, 1, 1), END))]
SEL = {k: [r for r in rows if fn(r["week"])] for k, fn in PERIODS}
SEL["2020-21x"] = [r for r in SEL["2020-21"] if not (r["week"].year == 2020 and 2 <= r["week"].month <= 4)]

put("start_week", rows[0]["week"].strftime("%-d %B %Y"))
put("end_week", END.strftime("%-d %B %Y"))
put("end_week_short", END.strftime("%-d %b %Y"))
put("n_weeks", str(len(rows)))
put("fall", f"{FALL:.0f}")

COLS = ["yen", "chf", "eur", "yeneur", "broad", "afe", "yenbroad"]
MIN_WEEKS = 150     # a currency column is reported for a period only with this many weeks of data
table = []
for k in [p[0] for p in PERIODS] + ["2020-21x"]:
    R = SEL[k]
    key = k.replace("-", "_")
    row = dict(period=k, weeks=len(R), first=R[0]["week"], last=R[-1]["week"])
    for col in COLS:
        if sum(col in r for r in R) < min(MIN_WEEKS, len(R)):
            continue
        v, se, n = resp(R, col)
        row[col], row[col + "_se"], row[col + "_n"] = v, se, n
        put(f"{key}_{col}", f(v, 2, True))
        put(f"{key}_{col}_se", f(se, 2))
        put(f"{key}_{col}_n", str(n))
        sv, sse, _ = resp_sym(R, col)
        row[col + "_sym"] = sv
        put(f"{key}_{col}_sym", f(sv, 2, True))
    vx, vxs, _ = resp_sym(R, "yen", "dvix")
    put(f"{key}_yen_vix", f(vx, 2, True))
    put(f"{key}_yen_vix_se", f(vxs, 2))
    row["yen_vix"] = vx
    sp = split(R)
    for name in ("direct", "rate", "gap_per_fall"):
        row[name] = sp[name]
    put(f"{key}_direct", f(sp["direct"], 2, True))
    put(f"{key}_rate", f(sp["rate"], 2, True))
    put(f"{key}_gap_fall", f(sp["gap_per_fall"], 1, True))
    put(f"{key}_gap_fall_se", f(sp["gap_per_fall_se"], 1))
    put(f"{key}_yen_per_point", f(sp["yen_per_point"], 1, True))
    put(f"{key}_yen_per_point_se", f(sp["yen_per_point_se"], 1))
    gap = sum(r["gap"] for r in R) / len(R)
    row["gap_avg"] = gap
    put(f"{key}_gap_avg", f(gap, 2))
    put(f"{key}_n", str(len(R)))
    put(f"{key}_first", R[0]["week"].strftime("%-d %b %Y"))
    put(f"{key}_last", R[-1]["week"].strftime("%-d %b %Y"))
    put(f"{key}_n_falls3", str(sum(r["stk"] <= -3 for r in R)))
    table.append(row)


def w4(x):
    return "" if x is None else f"{x:.4f}"


with open(os.path.join(DATA, "table_periods.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "first_week", "last_week", "weeks"]
               + [f"{c}_{t}" for c in COLS for t in ("selloff", "se", "symmetric")]
               + ["yen_per_10pt_vix_rise", "yen_direct_part", "yen_rate_gap_part", "gap_change_bp_in_selloff",
                  "average_gap_pct_points"])
    for r in table:
        w.writerow([r["period"], r["first"].isoformat(), r["last"].isoformat(), r["weeks"]]
                   + [w4(r.get(f"{c}{t}")) for c in COLS for t in ("", "_se", "_sym")]
                   + [w4(r["yen_vix"]), w4(r["direct"]), w4(r["rate"]), w4(r["gap_per_fall"]), w4(r["gap_avg"])])
T = {r["period"]: r for r in table}

# ---------------------------------------------------------------- chart: the split by base period
BASES = [("2008-19", "2008–19"), ("2013-19", "2013–19"), ("2015-19", "2015–19"), ("2020-26", "2020–26")]
with open(os.path.join(DATA, "chart_split.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "yen_vs_broad_basket_pct", "dollar_vs_broad_basket_pct"])
    for k, lab in BASES:
        # the dollar's own gain against the basket in a sell-off = minus the basket's gain against the dollar
        w.writerow([lab, w4(T[k]["yenbroad"]), w4(-T[k]["broad"])])
for k, _ in BASES:
    put(f"{k.replace('-', '_')}_dollar", f(-T[k]["broad"], 2, True))
d = lambda k: float(V[k])
for base in ("2008_19", "2013_19", "2015_19"):
    for col in ("yen", "yenbroad", "yeneur", "chf", "eur"):
        put(f"chg_{col}_{base}", f(d(f"2020_26_{col}") - d(f"{base}_{col}"), 2, True))
    put(f"chg_dollar_{base}", f(d("2020_26_dollar") - d(f"{base}_dollar"), 2, True))
    # share of the yen's loss against the dollar that is its own (loss against the basket), from displayed figures
    put(f"own_share_{base}", f(100 * d(f"chg_yenbroad_{base}") / d(f"chg_yen_{base}"), 0))
    put(f"kept_share_{base}", f(100 * d("2020_26_yenbroad") / d(f"{base}_yenbroad"), 0))
    a, sa = d(f"{base}_yenbroad"), d(f"{base}_yenbroad_se")
    b2, sb = d("2020_26_yenbroad"), d("2020_26_yenbroad_se")
    put(f"z_yenbroad_{base}", f((b2 - a) / math.sqrt(sa ** 2 + sb ** 2), 1))
    a, sa = d(f"{base}_yen"), d(f"{base}_yen_se")
    b2, sb = d("2020_26_yen"), d("2020_26_yen_se")
    put(f"z_yen_{base}", f((b2 - a) / math.sqrt(sa ** 2 + sb ** 2), 1))

# ---------------------------------------------------------------- chart: rate gap in sell-offs
RATE_P = [("2008-12", "2008–12"), ("2013-19", "2013–19"), ("2015-19", "2015–19"), ("2020-21", "2020–21"),
          ("2022-24", "2022–24"), ("2025-26", "2025–26")]
with open(os.path.join(DATA, "chart_rates.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "short", "gap_change_bp", "yen_via_gap_pct"])
    for k, lab in RATE_P:
        w.writerow([lab, lab[2:4] + "–" + lab[-2:], f"{T[k]['gap_per_fall']:.3f}", w4(T[k]["rate"])])

# ---------------------------------------------------------------- rolling chart
roll = []
WIN = 156
for i in range(WIN - 1, len(rows)):
    R = rows[i - WIN + 1:i + 1]
    y = resp(R, "yen")[0]
    ye = resp(R, "yeneur")[0] if sum("yeneur" in r for r in R) == WIN else None
    yb = resp(R, "yenbroad")[0] if sum("yenbroad" in r for r in R) == WIN else None
    roll.append((R[-1]["week"], y, ye, yb))
with open(os.path.join(DATA, "chart_rolling.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["week", "yen_vs_usd_pct", "yen_vs_euro_pct", "yen_vs_broad_basket_pct"])
    for wk, y, ye, yb in roll:
        w.writerow([wk.isoformat(), f"{y:.4f}", w4(ye), w4(yb)])
put("roll_first", roll[0][0].strftime("%B %Y"))
put("roll_first_euro", next(r for r in roll if r[2] is not None)[0].strftime("%B %Y"))
put("roll_first_broad", next(r for r in roll if r[3] is not None)[0].strftime("%B %Y"))
pre = [r for r in roll if D0(2008, 1, 1) <= r[0] <= D0(2019, 12, 31)]
post = [r for r in roll if r[0] >= D0(2023, 1, 1)]   # windows wholly after 2019
for nm, idx in (("yen", 1), ("yeneur", 2), ("yenbroad", 3)):
    pv = [r[idx] for r in pre if r[idx] is not None]
    qv = [r[idx] for r in post]
    put(f"roll_pre_min_{nm}", f(min(pv), 1, True))
    put(f"roll_pre_max_{nm}", f(max(pv), 1, True))
    put(f"roll_post_min_{nm}", f(min(qv), 1, True))
    put(f"roll_post_max_{nm}", f(max(qv), 1, True))
    put(f"roll_last_{nm}", f(roll[-1][idx], 1, True))
put("roll_post_n", str(len(post)))
put("test_se_104", f(float(V["2020_26_yenbroad_se"]) * math.sqrt(int(V["2020_26_yenbroad_n"]) / 104), 1))
put("disproof_line", f(float(V["roll_post_max_yenbroad"]) + 0.1, 1))
pk = max((r for r in roll if r[2] is not None), key=lambda r: r[2])
put("roll_peak_yeneur", f(pk[2], 1, True))
put("roll_peak_yeneur_week", pk[0].strftime("%B %Y"))
put("roll_post_first", post[0][0].strftime("%-d %b %Y"))

# ---------------------------------------------------------------- the rate-gap level (carry rival)
def carry(R, with_dgap):
    X = [[1, min(r["stk"], 0.0), max(r["stk"], 0.0), min(r["stk"], 0.0) * r["gaplag"]]
         + ([r["dgap"]] if with_dgap else []) for r in R]
    b, s = ols([r["yen"] for r in R], X)
    return -FALL * b[3], FALL * s[3]


for k, fn, wd in [("all", lambda w: True, True), ("since2008", lambda w: w.year >= 2008, False),
                  ("since2008g", lambda w: w.year >= 2008, True)]:
    R = [r for r in rows if fn(r["week"])]
    v, se = carry(R, wd)
    put(f"carry_{k}_per_point", f(v, 2, True))
    put(f"carry_{k}_per_point_se", f(se, 2))
for base in ("2008_19", "2015_19"):
    put(f"carry_gap_rise_{base}", f(d("2020_26_gap_avg") - d(f"{base}_gap_avg"), 2))
    for k in ("all", "since2008"):
        imp = d(f"carry_{k}_per_point") * d(f"carry_gap_rise_{base}")
        put(f"carry_{k}_implied_{base}", f(imp, 2, True))
        put(f"carry_{k}_share_{base}", f(100 * float(f(imp, 2)) / d(f"chg_yen_{base}"), 0))

# ---------------------------------------------------------------- flows (repatriation rival)
flow_rows = []
for k in ("2008-12", "2008-19", "2015-19", "2020-26"):
    R = [dict(r, fl=r["flow"]) for r in SEL[k] if r["flow"] is not None]
    v, se, n = resp(R, "fl")
    c, cs = flat(R, "fl")
    key = k.replace("-", "_")
    put(f"flow_{key}_selloff", f(v, 0, True))
    put(f"flow_{key}_selloff_se", f(se, 0))
    put(f"flow_{key}_flat", f(c, 0, True))
    put(f"flow_{key}_in_fall", f(float(f(c, 0)) + float(f(v, 0)), 0, True))
    put(f"flow_{key}_n", str(n))
    flow_rows.append((k, c, c + v))
put("flow_diff", f(d("flow_2020_26_selloff") - d("flow_2015_19_selloff"), 0, True))
put("flow_diff_se", f(math.sqrt(d("flow_2020_26_selloff_se") ** 2 + d("flow_2015_19_selloff_se") ** 2), 0))
with open(os.path.join(DATA, "chart_flows.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "flat_week_bn", "week_with_fall_bn"])
    for k, c, x in flow_rows:
        if k in ("2015-19", "2020-26"):
            w.writerow([k.replace("-", "–"), f"{c:.2f}", f"{x:.2f}"])
put("flow_first_week", (min(FLOWS) - dt.timedelta(days=5)).strftime("%-d %B %Y"))

# ---------------------------------------------------------------- episodes
eps = sorted([r for r in rows if r["week"].year >= 2008], key=lambda r: r["stk"])[:10]
aug = next(r for r in rows if r["week"] == D0(2024, 8, 2))
eps_all = sorted(eps + [aug], key=lambda r: r["week"])
with open(os.path.join(DATA, "table_episodes.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["week_ending", "nasdaq_pct", "yen_vs_usd_pct", "yen_vs_broad_basket_pct", "yen_vs_euro_pct",
                "us2y_change_bp", "jgb2y_change_bp", "gap_change_bp", "in_ten_largest_falls_since_2008"])
    for r in eps_all:
        a = r["week"] - dt.timedelta(days=7)
        w.writerow([r["week"].isoformat(), f"{r['stk']:.3f}", f"{r['yen']:.3f}", f"{r['yenbroad']:.3f}",
                    f"{r['yeneur']:.3f}", f"{100 * (W['us2'][r['week']] - W['us2'][a]):.1f}",
                    f"{100 * (W['jgb2'][r['week']] - W['jgb2'][a]):.1f}", f"{r['dgap']:.2f}", r in eps])
for i, r in enumerate(eps_all, 1):
    a = r["week"] - dt.timedelta(days=7)
    put(f"ep{i}_week", r["week"].strftime("%-d %b %Y"))
    for nm, val, dd in (("stk", r["stk"], 1), ("yen", r["yen"], 1), ("yenbroad", r["yenbroad"], 1),
                        ("yeneur", r["yeneur"], 1), ("dgap", r["dgap"], 0),
                        ("dus2", 100 * (W["us2"][r["week"]] - W["us2"][a]), 0),
                        ("djgb2", 100 * (W["jgb2"][r["week"]] - W["jgb2"][a]), 0)):
        put(f"ep{i}_{nm}", f(val, dd, True))
put("eps_pre_n", str(sum(r["week"].year <= 2019 for r in eps)))
put("eps_pre_up", str(sum(r["yen"] > 0 for r in eps if r["week"].year <= 2019)))
put("eps_pre_up_broad", str(sum(r["yenbroad"] > 0 for r in eps if r["week"].year <= 2019)))
put("eps_post_n", str(sum(r["week"].year >= 2020 for r in eps)))
put("eps_post_up", str(sum(r["yen"] > 0 for r in eps if r["week"].year >= 2020)))
put("eps_post_up_broad", str(sum(r["yenbroad"] > 0 for r in eps if r["week"].year >= 2020)))
put("eps_smallest", f(max(r["stk"] for r in eps), 1, True))

# ---------------------------------------------------------------- weekly file for readers
with open(os.path.join(DATA, "weekly_changes.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["week_ending", "yen_vs_usd_pct", "franc_vs_usd_pct", "euro_vs_usd_pct", "yen_vs_euro_pct",
                "broad_basket_vs_usd_pct", "afe_basket_vs_usd_pct", "yen_vs_broad_basket_pct",
                "nasdaq_pct", "vix_change_pts", "us2y_pct", "jgb2y_pct", "gap_change_bp",
                "japan_net_foreign_securities_bn_yen"])
    for r in rows:
        g = lambda k: "" if r.get(k) is None else f"{r[k]:.4f}"
        w.writerow([r["week"].isoformat(), g("yen"), g("chf"), g("eur"), g("yeneur"), g("broad"), g("afe"),
                    g("yenbroad"), g("stk"), f"{r['dvix']:.2f}", f"{r['us2']:.3f}", f"{r['jgb2']:.3f}",
                    f"{r['dgap']:.1f}", "" if r["flow"] is None else f"{r['flow']:.1f}"])

# ---------------------------------------------------------------- levels and context
last_row = rows[-1]
put("jpy_last", f(last_row["jpy_level"], 2))
put("gap_last", f(last_row["gap"], 2))
y21 = [r for r in rows if r["week"].year == 2021][-1]
put("jpy_end2021", f(y21["jpy_level"], 2))
put("jpy_fall_since_2021", f(100 * (y21["jpy_level"] / last_row["jpy_level"] - 1), 1, True))
ycc = [r["jgb2"] for r in rows if D0(2016, 10, 1) <= r["week"] <= D0(2022, 12, 31)]
m = sum(ycc) / len(ycc)
put("ycc_jgb2_sd", f(math.sqrt(sum((x - m) ** 2 for x in ycc) / (len(ycc) - 1)), 2))
with open(os.path.join(DATA, "raw_MOF_IIP.csv")) as fh:
    iip = {r["end_of_year"]: r for r in csv.DictReader(fh)}
put("iip_net_2025_trn", f(float(iip["2025"]["net_position_bn_yen"]) / 1000, 1))

for k in list(V):
    if V[k][:1] in "+-" and not k.endswith("_abs"):
        V.setdefault(k + "_abs", V[k][1:])

with open(OUT, "w") as fh:
    json.dump(V, fh, indent=1, ensure_ascii=False, sort_keys=True)
for k in sorted(V):
    print(k, V[k])

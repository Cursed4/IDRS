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
           jgb2=load("raw_JGB.csv", 2))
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


def resp(R, col, x="stk"):
    """average gain in a week when x falls 10 (per cent, or VIX points rising 10 if x is dvix), and its s.e."""
    R = [r for r in R if r.get(col) is not None]
    b, s = ols([r[col] for r in R], [[1, r[x]] for r in R])
    sign = 1 if x == "dvix" else -1
    return sign * 10 * b[1], 10 * s[1], len(R)


def split(R, col="yen"):
    """direct part and rate-gap part of the response to a 10% fall"""
    b, s = ols([r[col] for r in R], [[1, r["stk"], r["dgap"]] for r in R])
    g, gs = ols([r["dgap"] for r in R], [[1, r["stk"]] for r in R])
    total = resp(R, col)[0]
    direct = -10 * b[1]
    rate = -10 * b[2] * g[1]
    assert abs(direct + rate - total) < 1e-9
    return dict(direct=direct, direct_se=10 * s[1], rate=rate, gap_per_fall=-10 * g[1], gap_per_fall_se=10 * gs[1],
                yen_per_point=100 * b[2], yen_per_point_se=100 * s[2])


PERIODS = [("1990-99", "1990–99", lambda w: w.year <= 1999),
           ("2000-07", "2000–07", lambda w: 2000 <= w.year <= 2007),
           ("2008-19", "2008–19", lambda w: 2008 <= w.year <= 2019),
           ("2020-26", "2020–26", lambda w: w.year >= 2020)]
SUB = [("2008-12", lambda w: 2008 <= w.year <= 2012), ("2013-19", lambda w: 2013 <= w.year <= 2019),
       ("2015-19", lambda w: w > dt.date(2015, 1, 31) and w.year <= 2019),
       ("2020-21", lambda w: 2020 <= w.year <= 2021),
       ("2020-21x", lambda w: 2020 <= w.year <= 2021 and not (w.year == 2020 and 2 <= w.month <= 4)),
       ("2022-24", lambda w: 2022 <= w.year <= 2024), ("2025-26", lambda w: w.year >= 2025)]
SEL = {k: [r for r in rows if fn(r["week"])] for k, _, fn in PERIODS}
SEL.update({k: [r for r in rows if fn(r["week"])] for k, fn in SUB})

put("start_week", rows[0]["week"].strftime("%-d %B %Y"))
put("end_week", END.strftime("%-d %B %Y"))
put("end_week_short", END.strftime("%-d %b %Y"))
put("n_weeks", str(len(rows)))

# ---------------------------------------------------------------- periods table and chart
period_rows = []
for k, label, _ in PERIODS + [(k, k.replace("-", "–").replace("x", ""), None) for k, _ in SUB]:
    R = SEL[k]
    y, ys, n = resp(R, "yen")
    c, cs, _ = resp(R, "chf")
    e = resp(R, "eur") if any("eur" in r for r in R) else (None, None, 0)
    ye = resp(R, "yeneur") if any("yeneur" in r for r in R) else (None, None, 0)
    vx, vxs, _ = resp(R, "yen", "dvix")
    sp = split(R)
    gap = sum(r["gap"] for r in R) / len(R)
    key = k.replace("-", "_")
    for name, val in [("yen", y), ("yen_se", ys), ("chf", c), ("chf_se", cs), ("yen_vix", vx), ("yen_vix_se", vxs),
                      ("direct", sp["direct"]), ("direct_se", sp["direct_se"]), ("rate", sp["rate"]),
                      ("gap_fall", sp["gap_per_fall"]), ("gap_fall_se", sp["gap_per_fall_se"]),
                      ("yen_per_point", sp["yen_per_point"]), ("gap_avg", gap)]:
        put(f"{key}_{name}", f(val, 1 if name in ("gap_fall", "gap_fall_se", "yen_per_point") else 2,
                               plus=name in ("yen", "chf", "yen_vix", "direct", "rate", "gap_fall")))
    put(f"{key}_n", str(n))
    put(f"{key}_first", R[0]["week"].strftime("%-d %b %Y"))
    put(f"{key}_last", R[-1]["week"].strftime("%-d %b %Y"))
    if e[0] is not None:
        put(f"{key}_eur", f(e[0], 2, True))
        put(f"{key}_eur_se", f(e[1], 2))
        put(f"{key}_yeneur", f(ye[0], 2, True))
        put(f"{key}_yeneur_se", f(ye[1], 2))
    period_rows.append(dict(period=label, key=k, n=n, yen=y, yen_se=ys, chf=c, chf_se=cs,
                            eur=e[0], yeneur=ye[0], yen_vix=vx, direct=sp["direct"], rate=sp["rate"],
                            gap_fall=sp["gap_per_fall"], yen_per_point=sp["yen_per_point"], gap_avg=gap))


def w4(x):
    return "" if x is None else f"{x:.4f}"


with open(os.path.join(DATA, "table_periods.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "weeks", "yen_vs_usd_per_10pct_fall", "se", "franc_vs_usd", "se", "euro_vs_usd",
                "yen_vs_euro", "yen_vs_usd_per_10pt_vix_rise", "direct_part", "rate_gap_part",
                "gap_change_bp_per_10pct_fall", "yen_pct_per_1pt_gap_rise", "average_gap_pct_points"])
    for p in period_rows:
        w.writerow([p["key"], p["n"], w4(p["yen"]), w4(p["yen_se"]), w4(p["chf"]), w4(p["chf_se"]), w4(p["eur"]),
                    w4(p["yeneur"]), w4(p["yen_vix"]), w4(p["direct"]), w4(p["rate"]), w4(p["gap_fall"]),
                    w4(p["yen_per_point"]), w4(p["gap_avg"])])

# four measures, 2015-19 against 2020-26
MEAS = [("yen", "Yen against the dollar", "Yen/$"), ("chf", "Franc against the dollar", "Franc/$"),
        ("eur", "Euro against the dollar", "Euro/$"), ("yeneur", "Yen against the euro", "Yen/€")]
P1 = next(q for q in period_rows if q["key"] == "2015-19")
P2 = next(q for q in period_rows if q["key"] == "2020-26")
with open(os.path.join(DATA, "chart_measures.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["measure", "short", "feb2015_dec2019_pct", "jan2020_dec2026_pct"])
    for col, name, short in MEAS:
        w.writerow([name, short, w4(P1[col]), w4(P2[col])])

# rate-channel chart: gap change per 10% fall, by sub-period
RATE_P = [("2008-12", "2008–12"), ("2013-19", "2013–19"), ("2020-21", "2020–21"), ("2022-24", "2022–24"),
          ("2025-26", "2025–26")]
with open(os.path.join(DATA, "chart_rates.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "gap_change_bp", "yen_via_gap_pct"])
    for k, lab in RATE_P:
        p = next(q for q in period_rows if q["key"] == k)
        w.writerow([lab, f"{p['gap_fall']:.3f}", w4(p["rate"])])

# ---------------------------------------------------------------- headline differences (from displayed values)
d = lambda k: float(V[k])
put("yen_change_0819_2026", f(d("2020_26_yen") - d("2008_19_yen"), 2, True))
put("chf_change_1519_2026", f(d("2020_26_chf") - d("2015_19_chf"), 2, True))
put("yen_change_1519_2026", f(d("2020_26_yen") - d("2015_19_yen"), 2, True))
put("rate_share_0819", f(100 * d("2008_19_rate") / d("2008_19_yen"), 0))
put("eur_change_1519_2026", f(d("2020_26_eur") - d("2015_19_eur"), 2, True))
put("yeneur_change_1519_2026", f(d("2020_26_yeneur") - d("2015_19_yeneur"), 2, True))
for k in ["yen_change_1519_2026", "eur_change_1519_2026", "yeneur_change_1519_2026", "chf_change_1519_2026",
          "yen_change_0819_2026"]:
    put(k + "_abs", V[k].lstrip("+-"))
# difference test, 2008-19 against 2020-26, yen; 2015-19 against 2020-26, franc
for col, base in [("yen", "2008_19"), ("chf", "2015_19"), ("yen", "2015_19")]:
    a, sa = d(f"{base}_{col}"), d(f"{base}_{col}_se")
    b, sb = d(f"2020_26_{col}"), d(f"2020_26_{col}_se")
    put(f"z_{col}_{base}", f((b - a) / math.sqrt(sa ** 2 + sb ** 2), 1))

# ---------------------------------------------------------------- rolling chart
roll = []
WIN = 156
for i in range(WIN - 1, len(rows)):
    R = rows[i - WIN + 1:i + 1]
    if (R[-1]["week"] - R[0]["week"]).days > (WIN + 8) * 7:
        continue
    y = resp(R, "yen")[0]
    c = resp(R, "chf")[0]
    roll.append((R[-1]["week"], y, c))
with open(os.path.join(DATA, "chart_rolling.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["week", "yen_vs_usd_pct", "franc_vs_usd_pct"])
    for wk, y, c in roll:
        w.writerow([wk.isoformat(), f"{y:.4f}", f"{c:.4f}"])
last = roll[-1]
put("roll_first", roll[0][0].strftime("%B %Y"))
put("roll_last_yen", f(last[1], 1, True))
put("roll_last_chf", f(last[2], 1, True))
pre = [r for r in roll if dt.date(2008, 1, 1) <= r[0] <= dt.date(2019, 12, 31)]
put("roll_0819_min_yen", f(min(r[1] for r in pre), 1, True))
put("roll_0819_max_yen", f(max(r[1] for r in pre), 1, True))
post = [r for r in roll if r[0] >= dt.date(2023, 1, 1)]   # windows wholly after 2019
put("roll_post_max_yen", f(max(r[1] for r in post), 1, True))
put("roll_post_max_yen_week", max(post, key=lambda r: r[1])[0].strftime("%B %Y"))
put("roll_post_min_yen", f(min(r[1] for r in post), 1, True))
put("roll_0819_min_yen_week", min(pre, key=lambda r: r[1])[0].strftime("%B %Y"))
# share of windows ending 2011-2019 above +1.0
put("roll_0819_share_above1", f(100 * sum(r[1] > 1.0 for r in pre) / len(pre), 0))
put("roll_post_share_above1", f(100 * sum(r[1] > 1.0 for r in post) / len(post), 0))
put("roll_post_n", str(len(post)))
put("roll_post_max_chf", f(max(r[2] for r in post), 1, True))
put("roll_1519_min_chf", f(min(r[2] for r in roll if dt.date(2018, 2, 1) <= r[0] <= dt.date(2019, 12, 31)), 1, True))

# ---------------------------------------------------------------- gap level (carry rival)
for k, fn in [("all", lambda w: True), ("since2008", lambda w: w.year >= 2008)]:
    R = [r for r in rows if fn(r["week"])]
    b, s = ols([r["yen"] for r in R], [[1, r["stk"], r["stk"] * r["gaplag"], r["dgap"]] for r in R])
    put(f"carry_{k}_base", f(-10 * b[1], 2, True))
    put(f"carry_{k}_base_se", f(10 * s[1], 2))
    put(f"carry_{k}_per_point", f(-10 * b[2], 2, True))
    put(f"carry_{k}_per_point_se", f(10 * s[2], 2))
    put(f"carry_{k}_n", str(len(R)))

# gap rise between the periods times the slope per point, from displayed values
put("carry_gap_rise", f(d("2020_26_gap_avg") - d("2015_19_gap_avg"), 2))
put("carry_implied", f(d("carry_all_per_point") * (d("2020_26_gap_avg") - d("2015_19_gap_avg")), 2, True))
put("carry_implied_share", f(100 * d("carry_all_per_point") * (d("2020_26_gap_avg") - d("2015_19_gap_avg"))
                             / d("yen_change_1519_2026"), 0))

# ---------------------------------------------------------------- flows (repatriation rival)
flow_rows = []
for k, lab in [("2015-19", "2015–19"), ("2020-26", "2020–26"), ("2008-19", "2008–19"), ("2022-24", "2022–24"),
               ("2025-26", "2025–26")]:
    R = [r for r in SEL[k] if r["flow"] is not None]
    b, s = ols([r["flow"] for r in R], [[1, r["stk"]] for r in R])
    mean = sum(r["flow"] for r in R) / len(R)
    key = k.replace("-", "_")
    put(f"flow_{key}_per_fall", f(-10 * b[1], 0, True))
    put(f"flow_{key}_per_fall_se", f(10 * s[1], 0))
    put(f"flow_{key}_mean", f(mean, 0))
    put(f"flow_{key}_n", str(len(R)))
    # does the yen follow the flows? yen change per 1 trillion yen of net purchases
    by, bs = ols([r["yen"] for r in R], [[1, r["flow"] / 1000.0] for r in R])
    put(f"flow_{key}_yen_per_trn", f(by[1], 2, True))
    put(f"flow_{key}_yen_per_trn_se", f(bs[1], 2))
    put(f"flow_{key}_per_fall_abs", f(10 * b[1], 0) if b[1] > 0 else f(-10 * b[1], 0))
    flow_rows.append((lab, -10 * b[1], mean))
with open(os.path.join(DATA, "chart_flows.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "net_purchases_in_10pct_fall_week_bn", "average_week_bn"])
    for lab, x, m in flow_rows[:2]:
        w.writerow([lab, f"{x:.2f}", f"{m:.2f}"])
put("flow_first_week", (min(FLOWS) - dt.timedelta(days=5)).strftime("%-d %B %Y"))

# ---------------------------------------------------------------- episodes since 2008
eps = sorted([r for r in rows if r["week"].year >= 2008], key=lambda r: r["stk"])[:10]
eps.sort(key=lambda r: r["week"])
with open(os.path.join(DATA, "table_episodes.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["week_ending", "nasdaq_pct", "yen_vs_usd_pct", "franc_vs_usd_pct", "yen_vs_euro_pct",
                "gap_change_bp"])
    for r in eps:
        w.writerow([r["week"].isoformat(), f"{r['stk']:.3f}", f"{r['yen']:.3f}", f"{r['chf']:.3f}",
                    f"{r['yeneur']:.3f}", f"{r['dgap']:.2f}"])
for i, r in enumerate(eps, 1):
    put(f"ep{i}_week", r["week"].strftime("%-d %b %Y"))
    put(f"ep{i}_stk", f(r["stk"], 1, True))
    put(f"ep{i}_yen", f(r["yen"], 1, True))
    put(f"ep{i}_chf", f(r["chf"], 1, True))
    put(f"ep{i}_yeneur", f(r["yeneur"], 1, True))
    put(f"ep{i}_dgap", f(r["dgap"], 0, True))
n_up_pre = sum(r["yen"] > 0 for r in eps if r["week"].year <= 2019)
n_pre = sum(r["week"].year <= 2019 for r in eps)
n_up_post = sum(r["yen"] > 0 for r in eps if r["week"].year >= 2020)
n_post = sum(r["week"].year >= 2020 for r in eps)
put("eps_n", str(len(eps)))
put("eps_pre_n", str(n_pre))
put("eps_pre_up", str(n_up_pre))
put("eps_post_n", str(n_post))
put("eps_post_up", str(n_up_post))
put("eps_threshold", f(max(r["stk"] for r in eps), 1))

# ---------------------------------------------------------------- weekly file for readers
with open(os.path.join(DATA, "weekly_changes.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["week_ending", "yen_vs_usd_pct", "franc_vs_usd_pct", "euro_vs_usd_pct", "yen_vs_euro_pct",
                "nasdaq_pct", "vix_change_pts", "us2y_pct", "jgb2y_pct", "gap_change_bp",
                "japan_net_foreign_securities_bn_yen"])
    for r in rows:
        w.writerow([r["week"].isoformat(), f"{r['yen']:.4f}", f"{r['chf']:.4f}",
                    "" if "eur" not in r else f"{r['eur']:.4f}", "" if "yeneur" not in r else f"{r['yeneur']:.4f}",
                    f"{r['stk']:.4f}", f"{r['dvix']:.2f}", f"{r['us2']:.3f}", f"{r['jgb2']:.3f}",
                    f"{r['dgap']:.1f}", "" if r["flow"] is None else f"{r['flow']:.1f}"])

# levels for context
last_row = rows[-1]
put("jpy_last", f(last_row["jpy_level"], 2))
put("gap_last", f(last_row["gap"], 2))
put("us2_last", f(last_row["us2"], 2))
put("jgb2_last", f(last_row["jgb2"], 3))
y21 = [r for r in rows if r["week"].year == 2021][-1]
put("jpy_end2021", f(y21["jpy_level"], 2))
put("jpy_fall_since_2021", f(100 * (y21["jpy_level"] / last_row["jpy_level"] - 1), 1))

with open(os.path.join(DATA, "raw_MOF_IIP.csv")) as fh:
    iip = {r["end_of_year"]: r for r in csv.DictReader(fh)}
put("iip_net_2025_trn", f(float(iip["2025"]["net_position_bn_yen"]) / 1000, 1))
put("iip_assets_2025_trn", f(float(iip["2025"]["total_assets_bn_yen"]) / 1000, 1))

# unsigned copies of every signed figure, for sentences that carry the sign in words
for k in list(V):
    if V[k][:1] in "+-" and k[-4:] != "_abs":
        V.setdefault(k + "_abs", V[k][1:])

with open(OUT, "w") as fh:
    json.dump(V, fh, indent=1, ensure_ascii=False, sort_keys=True)
for k in sorted(V):
    print(k, V[k])

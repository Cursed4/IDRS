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
    US stocks: the Nasdaq Composite's per cent change (daily history in ALFRED's file back to 1971).
- "Sell-off gain": minus 5 times the OLS slope on the Nasdaq's falls (min(change, 0)) in a regression of the
  currency's weekly change on the Nasdaq's falls and rises (max(change, 0)) as separate regressors, i.e. the
  currency's change in a week in which US stocks fall 5%, relative to a flat week. Standard errors are
  heteroskedasticity-robust (HC1). The yen against a basket: (1 + yen/USD) / (1 + basket/USD) - 1.
- Rate gap: US 2-year Treasury yield (H.15) less Japan's 2-year JGB yield (Ministry of Finance), last value in
  the week; its change in basis points.
- Rate channel: with the gap's change added to the regression, the response splits exactly (OLS algebra) into
    response = direct part + (yen's slope on the gap) x (gap's slope on stocks);
  the second term is the part that comes through the rate gap (all with the falls-only slopes).
- Flows: Japan's Ministry of Finance weekly report of residents' net acquisition of foreign equity and
  long-term debt ("subtotal"), 100 million yen, for the week Sunday to Saturday; matched to the Friday in it.
- Own part (the page's main measure): the same split with the week's change in the US 2-year yield in place of
  the gap: the slope on falls with the yield change held constant is the yen's own gain; the rest comes through
  US yields. Also two kinds of sell-off (yield up / yield down), in table_kinds.csv and quoted on the page.
- Periods: 1990-99, 2000-07, 2008-19 (with 2008-12, 2013-19, 2015-19), 2020-26 to the latest common week
  (with 2020-22, 2023-26, 2020-21, 2022-24, 2025-26). The Swiss National Bank held a floor of CHF 1.20 per euro from 6 September 2011 to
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
    """format with d decimals, halves rounded away from zero (so -26.5 shows as -27)"""
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)
    if q == 0:
        q = abs(q)
    s = f"{q:.{d}f}"
    return ("+" + s if plus and q > 0 else s)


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
             us2=W["us2"][b], jgb2=W["jgb2"][b], jpy_level=J[b], dus2=100 * (W["us2"][b] - W["us2"][a]))
    if a in E and b in E:
        r["eur"] = 100 * (E[b] / E[a] - 1)
        r["yeneur"] = 100 * ((J[a] * E[a]) / (J[b] * E[b]) - 1)
    for k in ("broad", "afe"):
        if a in W[k] and b in W[k]:
            # other currencies' gain against the dollar = minus the dollar index's change
            r[k] = 100 * (W[k][a] / W[k][b] - 1)
    if "broad" in r:
        r["usd"] = 100 * (W["broad"][b] / W["broad"][a] - 1)   # the dollar index's own change (dollar up = +)
        r["yenbroad"] = 100 * ((1 + r["yen"] / 100) / (1 + r["broad"] / 100) - 1)   # yen against the broad basket
    if "afe" in r:
        r["yenafe"] = 100 * ((1 + r["yen"] / 100) / (1 + r["afe"] / 100) - 1)       # yen against the AFE basket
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
           ("2022-24", per(D0(2022, 1, 1), D0(2024, 12, 31))), ("2025-26", per(D0(2025, 1, 1), END)),
           ("2020-22", per(D0(2020, 1, 1), D0(2022, 12, 31))), ("2023-26", per(D0(2023, 1, 1), END))]
SEL = {k: [r for r in rows if fn(r["week"])] for k, fn in PERIODS}
SEL["2020-21x"] = [r for r in SEL["2020-21"] if not (r["week"].year == 2020 and 2 <= r["week"].month <= 4)]

dropped = [w for w in weeks if w >= D0(2008, 1, 1) and w not in {r["week"] for r in rows}]
put("dropped_since2008", str(len(dropped)))
put("dropped_list", " and ".join(x.strftime("%-d %B %Y") for x in dropped))
put("start_week", rows[0]["week"].strftime("%-d %B %Y"))
put("end_week", END.strftime("%-d %B %Y"))
put("end_week_short", END.strftime("%-d %b %Y"))
put("n_weeks", str(len(rows)))
put("fall", f"{FALL:.0f}")

COLS = ["yen", "chf", "eur", "yeneur", "broad", "afe", "yenbroad", "yenafe", "usd"]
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
BASES = [("2008-19", "2008–19"), ("2015-19", "2015–19"), ("2020-22", "2020–22"), ("2023-26", "2023–26")]
with open(os.path.join(DATA, "chart_split.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "yen_vs_broad_basket_pct", "dollar_vs_broad_basket_pct"])
    for k, lab in BASES:
        # the dollar's own gain against the basket in a sell-off = minus the basket's gain against the dollar
        w.writerow([lab, w4(T[k]["yenbroad"]), w4(-T[k]["broad"])])
for k in ("2008-19", "2008-12", "2013-19", "2015-19", "2020-26", "2020-22", "2023-26", "2025-26"):
    put(f"{k.replace('-', '_')}_dollar", f(T[k]["usd"], 2, True))
    put(f"{k.replace('-', '_')}_dollar_afe", f(-T[k]["afe"], 2, True))
d = lambda k: float(V[k])
for base in ("2008_19", "2013_19", "2015_19"):
    for col in ("yen", "yenbroad", "yeneur", "chf", "eur"):
        put(f"chg_{col}_{base}", f(d(f"2020_26_{col}") - d(f"{base}_{col}"), 2, True))
    put(f"chg_dollar_{base}", f(d("2020_26_dollar") - d(f"{base}_dollar"), 2, True))
    # share of the yen's loss against the dollar that is its own (loss against the basket), from displayed figures
    put(f"own_share_{base}", f(100 * d(f"chg_yenbroad_{base}") / d(f"chg_yen_{base}"), 0))
    put(f"chg_yenafe_{base}", f(d("2020_26_yenafe") - d(f"{base}_yenafe"), 2, True))
    put(f"own_share_afe_{base}", f(100 * d(f"chg_yenafe_{base}") / d(f"chg_yen_{base}"), 0))
    put(f"dollar_share_{base}", f(100 - d(f"own_share_{base}"), 0))
    put(f"dollar_share_afe_{base}", f(100 - d(f"own_share_afe_{base}"), 0))
    put(f"kept_share_{base}", f(100 * d("2020_26_yenbroad") / d(f"{base}_yenbroad"), 0))
    a, sa = d(f"{base}_yenbroad"), d(f"{base}_yenbroad_se")
    b2, sb = d("2020_26_yenbroad"), d("2020_26_yenbroad_se")
    put(f"z_yenbroad_{base}", f((b2 - a) / math.sqrt(sa ** 2 + sb ** 2), 1))
    a, sa = d(f"{base}_yen"), d(f"{base}_yen_se")
    b2, sb = d("2020_26_yen"), d("2020_26_yen_se")
    put(f"z_yen_{base}", f((b2 - a) / math.sqrt(sa ** 2 + sb ** 2), 1))

for base in ("2008_19", "2015_19"):
    a, sa = d(f"{base}_yenbroad"), d(f"{base}_yenbroad_se")
    b2, sb = d("2023_26_yenbroad"), d("2023_26_yenbroad_se")
    put(f"z_yenbroad_2023_26_vs_{base}", f((b2 - a) / math.sqrt(sa ** 2 + sb ** 2), 1))
put("share_2023_26_of_2015_19", f(100 * d("2023_26_yenbroad") / d("2015_19_yenbroad"), 0))
put("share_2023_26_of_2008_19", f(100 * d("2023_26_yenbroad") / d("2008_19_yenbroad"), 0))

# ---------------------------------------------------------------- two kinds of sell-off
# A falling-Nasdaq week is a "rate-rise" week if the US 2-year yield rose in it, otherwise a "rate-fall" week.
def resp_kind(R, col):
    R = [r for r in R if r.get(col) is not None]
    X = [[1, min(r["stk"], 0.0) * (r["dus2"] > 0), min(r["stk"], 0.0) * (r["dus2"] <= 0), max(r["stk"], 0.0)]
         for r in R]
    b, s_ = ols([r[col] for r in R], X)
    return -FALL * b[2], FALL * s_[2], -FALL * b[1], FALL * s_[1]   # rate-fall gain, se, rate-rise gain, se


KIND_P = ["2008-19", "2015-19", "2020-22", "2023-26", "2020-26", "2013-19", "2008-12"]
kind_rows = []
for k in KIND_P:
    R = SEL[k]
    key = k.replace("-", "_")
    out = {}
    for col in ("yen", "yenbroad", "usd"):
        fa, fas, ri, ris = resp_kind(R, col)
        if col == "usd":        # the dollar index's own change
            col = "dollar"
        out[col] = (fa, fas, ri, ris)
        put(f"{key}_{col}_ratefall", f(fa, 2, True))
        put(f"{key}_{col}_ratefall_se", f(fas, 2))
        put(f"{key}_{col}_raterise", f(ri, 2, True))
        put(f"{key}_{col}_raterise_se", f(ris, 2))
    falls = [r for r in R if r["stk"] < 0]
    big = [r for r in R if r["stk"] <= -3]
    put(f"{key}_share_raterise", f(100 * sum(r["dus2"] > 0 for r in falls) / len(falls), 0))
    put(f"{key}_falls", str(len(falls)))
    put(f"{key}_big_raterise", str(sum(r["dus2"] > 0 for r in big)))
    put(f"{key}_big", str(len(big)))
    put(f"{key}_n_falls5", str(sum(r["stk"] <= -5 for r in R)))
    put(f"{key}_big_ratefall", str(sum(r["dus2"] <= 0 for r in big)))
    kind_rows.append((k, out, 100 * sum(r["dus2"] > 0 for r in falls) / len(falls)))
with open(os.path.join(DATA, "chart_kinds.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "yen_vs_basket_when_us2y_falls_pct", "yen_vs_basket_when_us2y_rises_pct"])
    order = {k: (out, sh) for k, out, sh in kind_rows}
    for k, lab in (("2015-19", "2015–19"), ("2020-22", "2020–22"), ("2023-26", "2023–26"), ("2008-19", "2008–19, all")):
        out = order[k][0]
        w.writerow([lab, w4(out["yenbroad"][0]), w4(out["yenbroad"][2])])
with open(os.path.join(DATA, "chart_mix.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "share_of_nasdaq_down_weeks_with_us2y_up_pct"])
    for k, lab in (("2008-19", "2008–19"), ("2015-19", "2015–19"), ("2020-22", "2020–22"), ("2023-26", "2023–26")):
        w.writerow([lab, f"{order[k][1]:.2f}"])
with open(os.path.join(DATA, "table_kinds.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "measure", "gain_when_us2y_falls", "se", "gain_when_us2y_rises", "se",
                "share_of_down_weeks_with_us2y_up_pct"])
    for k, out, sh in kind_rows:
        for col in ("yen", "yenbroad", "dollar"):
            w.writerow([k, {"yen": "yen vs dollar", "yenbroad": "yen vs broad basket",
                            "dollar": "dollar vs broad basket"}[col]] + [w4(x) for x in out[col]] + [f"{sh:.2f}"])
# how much of the fall in the pooled gain does the mix account for? Apply 2015-19's behaviour in each kind
# (its intercept and three slopes) to the later weeks and re-estimate the pooled sell-off gain on that.
def with_base_behaviour(base, target, col):
    B = [r for r in SEL[base] if r.get(col) is not None]
    b, _ = ols([r[col] for r in B], [[1, min(r["stk"], 0.0) * (r["dus2"] > 0), min(r["stk"], 0.0) * (r["dus2"] <= 0),
                                      max(r["stk"], 0.0)] for r in B])
    T_ = [dict(r, pred=b[0] + b[1] * min(r["stk"], 0.0) * (r["dus2"] > 0) + b[2] * min(r["stk"], 0.0) * (r["dus2"] <= 0)
               + b[3] * max(r["stk"], 0.0)) for r in SEL[target] if r.get(col) is not None]
    return resp(T_, "pred")[0]


for tgt in ("2020-26", "2023-26"):
    tk = tgt.replace("-", "_")
    for col in ("yenbroad", "yen"):
        cf = with_base_behaviour("2015-19", tgt, col)
        put(f"mix_cf_{tk}_{col}", f(cf, 2, True))
        tot = d(f"2015_19_{col}") - d(f"{tk}_{col}")
        mix = d(f"2015_19_{col}") - float(f(cf, 2))
        put(f"mix_part_{tk}_{col}", f(mix, 2))
        put(f"mix_total_{tk}_{col}", f(tot, 2))
        put(f"mix_share_{tk}_{col}", f(100 * float(f(mix, 2)) / float(f(tot, 2)), 0))

put("kind_line", f(d("2015_19_yenbroad_ratefall") / 2, 2))
put("kind_change", f(d("2023_26_yenbroad_ratefall") - d("2015_19_yenbroad_ratefall"), 2, True))
put("kind_change_se", f(math.sqrt(d("2023_26_yenbroad_ratefall_se") ** 2 + d("2015_19_yenbroad_ratefall_se") ** 2), 2))
put("kind_keep", f(100 * d("2023_26_yenbroad_ratefall") / d("2015_19_yenbroad_ratefall"), 0))
# how often would the test have fired under the old behaviour? 104-week windows ending 2010-2019
WIN2 = 104
hits, tot, recent = 0, 0, []
for i in range(WIN2 - 1, len(rows)):
    R = rows[i - WIN2 + 1:i + 1]
    if R[0]["week"] < D0(2008, 1, 1) or "yenbroad" not in R[0]:
        continue
    v = resp_kind(R, "yenbroad")[0]
    if R[-1]["week"].year <= 2019:
        tot += 1
        hits += v < float(V["kind_line"])
    if R[0]["week"] >= D0(2023, 1, 1):
        recent.append(v)
put("kind_false_fire", f(100 * hits / tot, 0))
put("kind_windows", str(tot))
put("kind_recent_min", f(min(recent), 2, True))
put("kind_recent_max", f(max(recent), 2, True))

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
R104 = rows[-104:]
v104, se104, _ = resp(R104, "yenbroad")
put("last104_yenbroad", f(v104, 2, True))
put("last104_yenbroad_se", f(se104, 2))
put("last104_first", R104[0]["week"].strftime("%-d %b %Y"))
put("test_se_104", f(float(V["2020_26_yenbroad_se"]) * math.sqrt(int(V["2020_26_yenbroad_n"]) / 104), 1))
put("disproof_line", V["2015_19_yenbroad"].lstrip("+"))
pk = max((r for r in roll if r[2] is not None), key=lambda r: r[2])
put("roll_peak_yeneur", f(pk[2], 1, True))
put("roll_peak_yeneur_week", pk[0].strftime("%B %Y"))
put("roll_post_first", post[0][0].strftime("%-d %b %Y"))

# ---------------------------------------------------------------- the yen's own gain, net of US yields (v4)
# Add the week's change in the US 2-year yield to the sell-off regression. The yen's sell-off gain then splits
# exactly (OLS algebra) into its own part (the slope on falls with the yield change held constant) and the part
# that comes through US yields (the yen's slope on the yield change times the yield change's slope on falls).
def own_split(R, col):
    R = [r for r in R if r.get(col) is not None]
    b, s_ = ols([r[col] for r in R], [[1, min(r["stk"], 0.0), max(r["stk"], 0.0), r["dus2"]] for r in R])
    g, gs = ols([r["dus2"] for r in R], [[1, min(r["stk"], 0.0), max(r["stk"], 0.0)] for r in R])
    total = resp(R, col)[0]
    own, via = -FALL * b[1], -FALL * b[3] * g[1]
    assert abs(own + via - total) < 1e-9
    return dict(total=total, own=own, own_se=FALL * s_[1], via=via, per100=100 * b[3], per100_se=100 * s_[3],
                yfall=-FALL * g[1], yfall_se=FALL * gs[1], n=len(R))


P4 = [("2008-12", "2008–12"), ("2013-19", "2013–19"), ("2020-22", "2020–22"), ("2023-26", "2023–26")]
OWN = {}
for k in ["2008-12", "2013-19", "2015-19", "2020-22", "2023-26", "2008-19", "2020-26", "2022-24"]:
    key = k.replace("-", "_")
    for col in ("yenbroad", "yenafe", "yen"):
        o = own_split(SEL[k], col)
        OWN[(k, col)] = o
        put(f"{key}_{col}_own", f(o["own"], 2, True))
        put(f"{key}_{col}_own_se", f(o["own_se"], 2))
        put(f"{key}_{col}_own1", f(o["own"], 1, True))
        put(f"{key}_{col}_via", f(o["via"], 2, True))
        put(f"{key}_{col}_per100", f(o["per100"], 1, True))
    put(f"{key}_yfall", f(OWN[(k, "yenbroad")]["yfall"], 1, True))
    put(f"{key}_yfall_se", f(OWN[(k, "yenbroad")]["yfall_se"], 1))
with open(os.path.join(DATA, "chart_parts.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "own_gain_net_of_us_yields_pct", "gain_through_us_yields_pct"])
    for k, lab in P4:
        w.writerow([lab, w4(OWN[(k, "yenbroad")]["own"]), w4(OWN[(k, "yenbroad")]["via"])])
with open(os.path.join(DATA, "chart_yields.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "us2y_change_bp_in_selloff_week"])
    for k, lab in P4:
        w.writerow([lab, f"{OWN[(k, 'yenbroad')]['yfall']:.3f}"])
with open(os.path.join(DATA, "table_parts.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "measure", "total", "own_net_of_us_yields", "se", "through_us_yields",
                "change_pct_per_100bp_us2y", "se", "us2y_change_bp_in_selloff_week", "se", "weeks"])
    for k in ["2008-12", "2013-19", "2015-19", "2020-22", "2023-26", "2008-19", "2020-26", "2022-24"]:
        for col in ("yenbroad", "yenafe", "yen"):
            o = OWN[(k, col)]
            w.writerow([k, {"yenbroad": "yen vs broad basket", "yenafe": "yen vs advanced-economy basket",
                            "yen": "yen vs dollar"}[col]] + [w4(o[x]) for x in
                       ("total", "own", "own_se", "via", "per100", "per100_se", "yfall", "yfall_se")] + [o["n"]])
# robustness: the US-Japan gap's change as the control instead of the US yield; and leaving out the crisis weeks
# (September 2008 to March 2009, February to April 2020)
CRISIS = lambda w: D0(2008, 9, 1) <= w <= D0(2009, 3, 31) or D0(2020, 2, 1) <= w <= D0(2020, 4, 30)


def own_ctl(R, col, ctl):
    R = [r for r in R if r.get(col) is not None]
    b, s_ = ols([r[col] for r in R], [[1, min(r["stk"], 0.0), max(r["stk"], 0.0), r[ctl]] for r in R])
    return -FALL * b[1], FALL * s_[1]


with open(os.path.join(DATA, "table_robustness.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "own_us2y_control", "se", "own_gap_control", "se", "own_without_crisis_weeks", "se",
                "own_advanced_basket", "se", "own_without_sep_dec_2008", "se", "own_without_feb_apr_2020", "se"])
    for k, _ in P4:
        key = k.replace("-", "_")
        g, gs = own_ctl(SEL[k], "yenbroad", "dgap")
        x, xs = own_ctl([r for r in SEL[k] if not CRISIS(r["week"])], "yenbroad", "dus2")
        put(f"{key}_own_gapctl", f(g, 2, True))
        put(f"{key}_own_nocrisis", f(x, 2, True))
        o, oa = OWN[(k, "yenbroad")], OWN[(k, "yenafe")]
        x8 = own_split([r for r in SEL[k] if "yenbroad" in r and not (D0(2008, 9, 1) <= r["week"] <= D0(2008, 12, 31))],
                       "yenbroad") if k == "2008-12" else None
        x20 = own_split([r for r in SEL[k] if "yenbroad" in r and not (D0(2020, 2, 1) <= r["week"] <= D0(2020, 4, 30))],
                        "yenbroad") if k == "2020-22" else None
        w.writerow([k, w4(o["own"]), w4(o["own_se"]), w4(g), w4(gs), w4(x), w4(xs), w4(oa["own"]), w4(oa["own_se"]),
                    w4(x8 and x8["own"]), w4(x8 and x8["own_se"]), w4(x20 and x20["own"]), w4(x20 and x20["own_se"])])

put("own_keep_2023_26", f(100 * d("2023_26_yenbroad_own") / d("2013_19_yenbroad_own"), 0))
put("own_keep_2008_12", f(100 * d("2023_26_yenbroad_own") / d("2008_12_yenbroad_own"), 0))
a, sa = d("2013_19_yenbroad_own"), d("2013_19_yenbroad_own_se")
b2, sb = d("2023_26_yenbroad_own"), d("2023_26_yenbroad_own_se")
put("own_change", f(b2 - a, 2, True))
put("own_change_se", f(math.sqrt(sa ** 2 + sb ** 2), 2))
put("own_ci_low", f(d("own_change") - 1.96 * d("own_change_se"), 1, True))
put("own_ci_high", f(d("own_change") + 1.96 * d("own_change_se"), 1, True))
put("own_change_z", f(d("own_change") / d("own_change_se"), 1))
for k, _ in P4:
    put(f"{k.replace('-', '_')}_gap_avg", f(sum(r["gap"] for r in SEL[k]) / len(SEL[k]), 2))

# trend against the rate gap, weeks since 2008, yen against the broad basket, US yield change held constant
R08 = [r for r in rows if r["week"] >= D0(2008, 1, 1) and "yenbroad" in r]
yrs = lambda r: (r["week"] - D0(2008, 1, 1)).days / 365.25
b, s_ = ols([r["yenbroad"] for r in R08], [[1, min(r["stk"], 0.0), max(r["stk"], 0.0), r["dus2"],
                                             min(r["stk"], 0.0) * r["gaplag"]] for r in R08])
put("own_gap_only", f(-FALL * b[4], 2, True))
put("own_gap_only_se", f(FALL * s_[4], 2))
b, s_ = ols([r["yenbroad"] for r in R08], [[1, min(r["stk"], 0.0), max(r["stk"], 0.0), r["dus2"],
                                             min(r["stk"], 0.0) * r["gaplag"], min(r["stk"], 0.0) * yrs(r)] for r in R08])
put("own_gap_with_trend", f(-FALL * b[4], 2, True))
put("own_gap_with_trend_se", f(FALL * s_[4], 2))
put("own_trend", f(-FALL * b[5], 2, True))
put("own_trend_se", f(FALL * s_[5], 2))

# a step after 2019 against the rate gap, in one regression on weeks since 2008
POST = lambda r: 1.0 if r["week"] >= D0(2020, 1, 1) else 0.0
FL = lambda r: min(r["stk"], 0.0)
b, s_ = ols([r["yenbroad"] for r in R08], [[1, FL(r), max(r["stk"], 0.0), r["dus2"], FL(r) * r["gaplag"],
                                             FL(r) * POST(r)] for r in R08])
put("step_gap", f(-FALL * b[4], 2, True))
put("step_gap_se", f(FALL * s_[4], 2))
put("step", f(-FALL * b[5], 2, True))
put("step_se", f(FALL * s_[5], 2))
put("step_gap_low", f(d("step_gap") - 1.96 * d("step_gap_se"), 2, True))
# the same from 2010, after the crash
R10 = [r for r in R08 if r["week"] >= D0(2010, 1, 1)]
b, s_ = ols([r["yenbroad"] for r in R10], [[1, FL(r), max(r["stk"], 0.0), r["dus2"], FL(r) * r["gaplag"],
                                             FL(r) * POST(r)] for r in R10])
put("step10_gap", f(-FALL * b[4], 2, True))
put("step10_gap_se", f(FALL * s_[4], 2))
put("step10", f(-FALL * b[5], 2, True))
put("step10_se", f(FALL * s_[5], 2))
put("step10_z", f(d("step10") / d("step10_se"), 1, True))
put("step10_gap_low", f(d("step10_gap") - 1.96 * d("step10_gap_se"), 2, True))
for k in ("2013-19", "2020-22", "2023-26", "2020-26"):
    R = [r for r in SEL[k] if "yenbroad" in r]
    b, s_ = ols([r["yenbroad"] for r in R], [[1, FL(r), max(r["stk"], 0.0), r["dus2"], FL(r) * r["gaplag"]] for r in R])
    put(f"{k.replace('-', '_')}_within_gap", f(-FALL * b[4], 2, True))
    put(f"{k.replace('-', '_')}_within_gap_se", f(FALL * s_[4], 2))
    wts = [FL(r) ** 2 for r in R]
    put(f"{k.replace('-', '_')}_gap_fallweighted", f(sum(w_ * r["gaplag"] for w_, r in zip(wts, R)) / sum(wts), 2))
    v, vs, _ = resp_sym(R, "yenbroad", "dvix")
    put(f"{k.replace('-', '_')}_yenbroad_vix", f(v, 2, True))
    put(f"{k.replace('-', '_')}_yenbroad_vix_se", f(vs, 2))
x = [r for r in SEL["2008-12"] if "yenbroad" in r and not (D0(2008, 9, 1) <= r["week"] <= D0(2008, 12, 31))]
o = own_split(x, "yenbroad")
put("2008_12_x08_own", f(o["own"], 2, True))
put("2008_12_x08_own_se", f(o["own_se"], 2))
a, sa = d("2013_19_yenbroad_own"), d("2013_19_yenbroad_own_se")
b2, sb = d("2020_26_yenbroad_own"), d("2020_26_yenbroad_own_se")
put("own_change_2026", f(b2 - a, 2, True))
put("own_change_2026_se", f(math.sqrt(sa ** 2 + sb ** 2), 2))
put("own_change_2026_z", f(d("own_change_2026") / d("own_change_2026_se"), 1))
put("own_keep_2020_26", f(100 * b2 / a, 0))
# the gap's rise from 2013-19 to 2023-26 at the low end of its interval (from 2010), against the fall in the own gain
put("gap_rise_1319_2326", f(d("2023_26_gap_avg") - d("2013_19_gap_avg"), 2))
put("own_fall_1319_2326", f(d("2013_19_yenbroad_own") - d("2023_26_yenbroad_own"), 2))
# break-date search: weeks from 2010, monthly break dates from January 2014 to December 2022; the residual sum of
# squares of the own-gain regression (yield change held constant) with a step in the slope on falls after the date
def rss_at(R, br):
    X = [[1, FL(r), max(r["stk"], 0.0), r["dus2"], FL(r) * (r["week"] >= br)] for r in R]
    y = [r["yenbroad"] for r in R]
    b, _ = ols(y, X)
    return sum((yy - sum(bi * xi for bi, xi in zip(b, xx))) ** 2 for yy, xx in zip(y, X)), -FALL * b[4]


best = None
for yy in range(2014, 2023):
    for mm in range(1, 13):
        br = D0(yy, mm, 1)
        rss, stp = rss_at(R10, br)
        if best is None or rss < best[0]:
            best = (rss, br, stp)
rss20, stp20 = rss_at(R10, D0(2020, 1, 1))
put("break_best", best[1].strftime("%B %Y"))
put("break_best_step", f(best[2], 2, True))
put("break_best_rss", f(best[0], 0))
put("break_2020_rss", f(rss20, 0))
# VIX version net of US yields, against the basket
for k in ("2013-19", "2020-26"):
    R = [r for r in SEL[k] if "yenbroad" in r]
    b, s_ = ols([r["yenbroad"] for r in R], [[1, r["dvix"], r["dus2"]] for r in R])
    put(f"{k.replace('-', '_')}_yenbroad_vix_own", f(10 * b[1], 2, True))

# two steps (October 2016 and January 2020) and the gap, weeks from 2010
B16 = D0(2016, 10, 1)
b, s_ = ols([r["yenbroad"] for r in R10], [[1, FL(r), max(r["stk"], 0.0), r["dus2"], FL(r) * r["gaplag"],
                                             FL(r) * (r["week"] >= B16), FL(r) * POST(r)] for r in R10])
put("two_step16", f(-FALL * b[5], 2, True))
put("two_step16_se", f(FALL * s_[5], 2))
put("two_step20", f(-FALL * b[6], 2, True))
put("two_step20_se", f(FALL * s_[6], 2))
put("two_step_gap", f(-FALL * b[4], 2, True))
put("two_step_gap_se", f(FALL * s_[4], 2))
o1 = own_split([r for r in R10 if D0(2013, 1, 1) <= r["week"] < B16], "yenbroad")
o2 = own_split([r for r in R10 if B16 <= r["week"] <= D0(2019, 12, 31)], "yenbroad")
put("own_13_16", f(o1["own"], 2, True))
put("own_13_16_se", f(o1["own_se"], 2))
put("own_16_19", f(o2["own"], 2, True))
put("own_16_19_se", f(o2["own_se"], 2))
# the gap alone from 2010 (like for like with the step regression)
b, s_ = ols([r["yenbroad"] for r in R10], [[1, FL(r), max(r["stk"], 0.0), r["dus2"], FL(r) * r["gaplag"]] for r in R10])
put("gap10_only", f(-FALL * b[4], 2, True))
put("gap10_only_se", f(FALL * s_[4], 2))
# 2020-21 without February to April 2020
o = own_split([r for r in rows if D0(2020, 1, 1) <= r["week"] <= D0(2021, 12, 31) and "yenbroad" in r
               and not (D0(2020, 2, 1) <= r["week"] <= D0(2020, 4, 30))], "yenbroad")
put("y2020x_own", f(o["own"], 2, True))
put("y2020x_own_se", f(o["own_se"], 2))
# kinds against 2013-19
put("kind13_change", f(d("2023_26_yenbroad_ratefall") - d("2013_19_yenbroad_ratefall"), 2, True))
put("kind13_change_se", f(math.sqrt(d("2023_26_yenbroad_ratefall_se") ** 2 + d("2013_19_yenbroad_ratefall_se") ** 2), 2))
put("objection_part", f(-d("2013_19_within_gap") * d("gap_rise_1319_2326"), 2))
put("kind13_keep", f(100 * d("2023_26_yenbroad_ratefall") / d("2013_19_yenbroad_ratefall"), 0))

# --- v8: the rate gap's share of the fall since 2023 under several specifications, each from printed inputs
b, s_ = ols([r["yenbroad"] for r in R10], [[1, FL(r), max(r["stk"], 0.0), r["dus2"], FL(r) * r["gaplag"],
                                             FL(r) * POST(r)] for r in R10])
put("g3_step10", f(-FALL * b[4], 3, True))
put("g3_step10_se", f(FALL * s_[4], 3))
put("g3_step10_low", f(d("g3_step10") - 1.96 * d("g3_step10_se"), 2, True))
put("g3_step10_low_part", f(-d("g3_step10_low") * d("gap_rise_1319_2326"), 2))
put("g3_step10_low_share", f(100 * d("g3_step10_low_part") / d("own_fall_1319_2326"), 0))
put("g3_alone_part", f(-d("gap10_only") * d("gap_rise_1319_2326"), 2))
put("g3_alone_share", f(100 * d("g3_alone_part") / d("own_fall_1319_2326"), 0))
# two steps without 2020-21
Rx = [r for r in R10 if not (2020 <= r["week"].year <= 2021)]
b, s_ = ols([r["yenbroad"] for r in Rx], [[1, FL(r), max(r["stk"], 0.0), r["dus2"], FL(r) * r["gaplag"],
                                           FL(r) * (r["week"] >= B16), FL(r) * POST(r)] for r in Rx])
put("two_step_gap_x2021", f(-FALL * b[4], 2, True))
put("two_step_gap_x2021_se", f(FALL * s_[4], 2))
# break dates whose fit is within 2 units of the best
near = []
for yy in range(2014, 2023):
    for mm in range(1, 13):
        rss_, _ = rss_at(R10, D0(yy, mm, 1))
        if rss_ <= best[0] + 2:
            near.append(D0(yy, mm, 1))
# a likelihood-ratio band: months whose LR against the best, (RSS - RSS_best) / sigma^2, is at most 3.84
n_par = 5
sig2 = best[0] / (len(R10) - n_par)
lr_band = []
for yy in range(2014, 2023):
    for mm in range(1, 13):
        rss_, _ = rss_at(R10, D0(yy, mm, 1))
        if (rss_ - best[0]) / sig2 <= 3.84:
            lr_band.append(D0(yy, mm, 1))
put("break_lr_first", min(lr_band).strftime("%B %Y"))
put("break_lr_last", max(lr_band).strftime("%B %Y"))
put("break_lr_2020", f((rss20 - best[0]) / sig2, 1))
# the gap model without a step, for comparison
b_, _ = ols([r["yenbroad"] for r in R10], [[1, FL(r), max(r["stk"], 0.0), r["dus2"], FL(r) * r["gaplag"]] for r in R10])
Xg = [[1, FL(r), max(r["stk"], 0.0), r["dus2"], FL(r) * r["gaplag"]] for r in R10]
put("rss_gap_only", f(sum((r["yenbroad"] - sum(bi * xi for bi, xi in zip(b_, x))) ** 2 for r, x in zip(R10, Xg)), 0))
put("gap_avg_13_16", f(sum(r["gap"] for r in R10 if D0(2013, 1, 1) <= r["week"] < B16) /
                       len([r for r in R10 if D0(2013, 1, 1) <= r["week"] < B16]), 2))
put("gap_avg_16_19", f(sum(r["gap"] for r in R10 if B16 <= r["week"] <= D0(2019, 12, 31)) /
                       len([r for r in R10 if B16 <= r["week"] <= D0(2019, 12, 31)]), 2))
put("break_near_first", min(near).strftime("%B %Y"))
put("break_near_last", max(near).strftime("%B %Y"))
put("break_near_n", str(len(near)))
# the 2013-19 base without August 2015 to February 2016 (renminbi devaluation and oil sell-off)
o = own_split([r for r in SEL["2013-19"] if "yenbroad" in r and not (D0(2015, 8, 1) <= r["week"] <= D0(2016, 2, 29))],
              "yenbroad")
put("own1319x", f(o["own"], 2, True))
put("own1319x_se", f(o["own_se"], 2))
put("own1319x_change", f(d("2020_26_yenbroad_own") - d("own1319x"), 2, True))
put("own1319x_change_se", f(math.sqrt(d("own1319x_se") ** 2 + d("2020_26_yenbroad_own_se") ** 2), 2))
put("own1319x_z", f(d("own1319x_change") / d("own1319x_change_se"), 1))
# Oct 2016 onwards as one period
o = own_split([r for r in R10 if r["week"] >= B16], "yenbroad")
put("own_16_26", f(o["own"], 2, True))
put("own_16_26_se", f(o["own_se"], 2))
put("keep_16", f(100 * d("own_16_26") / d("own_13_16"), 0))
put("keep_2020_vs_1316", f(100 * d("2020_26_yenbroad_own") / d("own_13_16"), 0))

put("gap_low_part", f(-d("step10_gap_low") * d("gap_rise_1319_2326"), 2))
put("gap_low_share", f(100 * d("gap_low_part") / d("own_fall_1319_2326"), 0))
# AFE basket: change and z from displayed figures
a2, sa2 = d("2013_19_yenafe_own"), d("2013_19_yenafe_own_se")
b3, sb3 = d("2020_26_yenafe_own"), d("2020_26_yenafe_own_se")
put("afe_change", f(b3 - a2, 2, True))
put("afe_change_se", f(math.sqrt(sa2 ** 2 + sb3 ** 2), 2))
put("afe_change_z", f(d("afe_change") / d("afe_change_se"), 1))
# three-decimal parts for the table note
for k in ("2008-12", "2013-19", "2020-22", "2023-26", "2020-26"):
    o = OWN[(k, "yenbroad")]
    key = k.replace("-", "_")
    put(f"{key}_own4", f(o["own"], 4, True))
    put(f"{key}_via4", f(o["via"], 4, True))
    put(f"{key}_tot4", f(o["total"], 4, True))

# two-year blocks of the own gain with their average gap (for the carry comparison)
with open(os.path.join(DATA, "table_two_year.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["years", "own_gain_net_of_us_yields_pct", "se", "average_gap_pct_points", "weeks"])
    two = []
    for y0 in range(2008, 2025, 2):
        y1 = 2026 if y0 == 2024 else y0 + 1      # the last block runs to the latest week
        R = [r for r in rows if y0 <= r["week"].year <= y1 and "yenbroad" in r]
        o = own_split(R, "yenbroad")
        g = sum(r["gap"] for r in R) / len(R)
        lab = f"{y0}–{str(y1)[2:]}"
        two.append((lab, o["own"]))
        put(f"y{y0}_own1", f(o["own"], 1, True))
        w.writerow([lab, w4(o["own"]), w4(o["own_se"]), w4(g), len(R)])
        put(f"y{y0}_own", f(o["own"], 2, True))
        put(f"y{y0}_own_se", f(o["own_se"], 2))
        put(f"y{y0}_gap", f(g, 2))
with open(os.path.join(DATA, "chart_two_year.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["years", "short", "own_gain_net_of_us_yields_pct"])
    for lab, v in two:
        w.writerow([lab, lab[2:4], w4(v)])
# the gap within periods: separate fall slopes for each of the four periods plus one gap interaction
PER = lambda r: next(i for i, (k, _) in enumerate(P4) if dict(PERIODS)[k](r["week"])) if any(
    dict(PERIODS)[k](r["week"]) for k, _ in P4) else None
R4 = [r for r in R08 if PER(r) is not None]
X = [[1, max(r["stk"], 0.0), r["dus2"], FL(r) * r["gaplag"]] + [FL(r) * (PER(r) == i) for i in range(4)] for r in R4]
b, s_ = ols([r["yenbroad"] for r in R4], X)
put("within_gap", f(-FALL * b[3], 2, True))
put("within_gap_se", f(FALL * s_[3], 2))
put("g3_within_low", f(d("within_gap") - 1.96 * d("within_gap_se"), 2, True))
put("g3_within_low_part", f(-d("g3_within_low") * d("gap_rise_1319_2326"), 2))
put("g3_within_low_share", f(100 * d("g3_within_low_part") / d("own_fall_1319_2326"), 0))
# the US-Japan gap's change as the yield control: change from 2013-19 to 2023-26
put("own_gapctl_change", f(d("2023_26_own_gapctl") - d("2013_19_own_gapctl"), 2, True))
put("own_gapctl_keep", f(100 * d("2023_26_own_gapctl") / d("2013_19_own_gapctl"), 0))

# rolling three-year windows of the yen against the broad basket: total and own part
rown = []
for i in range(155, len(rows)):
    R = rows[i - 155:i + 1]
    if not all("yenbroad" in r for r in R):
        continue
    o = own_split(R, "yenbroad")
    rown.append((R[-1]["week"], o["total"], o["own"]))
with open(os.path.join(DATA, "chart_rolling_own.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["week", "yen_vs_basket_all_pct", "yen_vs_basket_net_of_us_yields_pct"])
    for wk, t, o in rown:
        w.writerow([wk.isoformat(), f"{t:.4f}", f"{o:.4f}"])
put("rown_first", rown[0][0].strftime("%B %Y"))
put("rown_last_own", f(rown[-1][2], 1, True))
put("rown_last_total", f(rown[-1][1], 1, True))
put("rown_max_own", f(max(x[2] for x in rown), 1, True))
put("rown_max_own_week", max(rown, key=lambda x: x[2])[0].strftime("%B %Y"))
post = [x for x in rown if x[0] >= D0(2023, 1, 1)]
put("rown_post_max_own", f(max(x[2] for x in post), 1, True))
put("rown_post_min_own", f(min(x[2] for x in post), 1, True))
pre9 = [x for x in rown if x[0] <= D0(2019, 12, 31)]
put("rown_pre_min_own", f(min(x[2] for x in pre9), 1, True))
put("rown_pre_max_own", f(max(x[2] for x in pre9), 1, True))
put("rown_pre_share_above_post_max", f(100 * sum(x[2] > max(y[2] for y in post) for x in pre9) / len(pre9), 0))

# the test: the own part over 2027-29 (156 weeks), line half way between 2020-26 and 2013-19. Its error rates are
# found by block bootstrap (8- and 26-week blocks, 2,000 draws, fixed seed): 156-week samples drawn from 2020-26 or
# 2023-26 weeks (the own gain stays at its recent level) and from 2013-19 weeks (it returns to its 2013-19 level).
import random
line = (d("2020_26_yenbroad_own") + d("2013_19_yenbroad_own")) / 2
put("own_line", f(line, 2))
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))


def boot(k, draws=2000, block=8, seed=49, length=156):
    R = [r for r in SEL[k] if "yenbroad" in r]
    rng = random.Random(seed)
    out = []
    for _ in range(draws):
        sample = []
        while len(sample) < length:
            i = rng.randrange(0, len(R) - block + 1)
            sample.extend(R[i:i + block])
        sample = sample[:length]
        try:
            out.append(own_split(sample, "yenbroad")["own"])
        except ZeroDivisionError:
            pass
    return out


bs_now, bs_old = boot("2020-26"), boot("2013-19")
put("own_false_alarm", f(100 * sum(x >= line for x in bs_now) / len(bs_now), 0))
put("own_power", f(100 * sum(x >= line for x in bs_old) / len(bs_old), 0))
bs_now23 = boot("2023-26")
fa26 = [100 * sum(x >= line for x in boot(k, block=26)) / 2000 for k in ("2020-26", "2023-26")]
pw26 = 100 * sum(x >= line for x in boot("2013-19", block=26)) / 2000
SEL["2013-19x"] = [r for r in SEL["2013-19"] if not (D0(2015, 8, 1) <= r["week"] <= D0(2016, 2, 29))]
put("own_power_x", f(100 * sum(x >= line for x in boot("2013-19x")) / 2000, 0))
put("own_false_alarm26_low", f(min(fa26), 0))
put("own_false_alarm26_high", f(max(fa26), 0))
put("own_power26", f(pw26, 0))
# how often have actual 156-week windows since 2020 been at or above the line?
win = [own_split(rows[i - 155:i + 1], "yenbroad")["own"] for i in range(len(rows))
       if i >= 155 and rows[i - 155]["week"] >= D0(2020, 1, 1)]
put("own_windows_since2020", str(len(win)))
put("own_windows_above", f(100 * sum(x >= line for x in win) / len(win), 0))
put("own_windows_max", f(max(win), 2, True))
put("own_false_alarm23", f(100 * sum(x >= line for x in bs_now23) / len(bs_now23), 0))
m = sum(bs_now) / len(bs_now)
put("own_test_se", f(math.sqrt(sum((x - m) ** 2 for x in bs_now) / (len(bs_now) - 1)), 2))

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
for k in ("2008-12", "2008-19", "2013-19", "2015-19", "2020-26"):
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
put("flow_diff", f(d("flow_2020_26_selloff") - d("flow_2013_19_selloff"), 0, True))
put("flow_diff_se", f(math.sqrt(d("flow_2020_26_selloff_se") ** 2 + d("flow_2013_19_selloff_se") ** 2), 0))
with open(os.path.join(DATA, "chart_flows.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "flat_week_bn", "week_with_fall_bn"])
    for k, c, x in flow_rows:
        if k in ("2013-19", "2020-26"):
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
    put(f"ep{i}_week", r["week"].strftime("%-d %b %y").replace(" ", "\u00a0"))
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

# files computed along the way but not used on the page are not published
for name in ("chart_split.csv", "chart_kinds.csv", "chart_mix.csv", "chart_rates.csv", "chart_rolling.csv",
             "chart_rolling_own.csv"):
    if os.path.exists(os.path.join(DATA, name)):
        os.remove(os.path.join(DATA, name))
# the page's test results in one file
with open(os.path.join(DATA, "table_tests.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["test", "estimate", "standard_error", "note"])
    rowsT = [
        ("own gain, Jan 2013 to Sep 2016", "own_13_16", "own_13_16_se", "broad basket, net of US 2-year yield"),
        ("own gain, Oct 2016 to Dec 2019", "own_16_19", "own_16_19_se", ""),
        ("own gain, Oct 2016 to Dec 2026", "own_16_26", "own_16_26_se", ""),
        ("own gain, 2013-19 without Aug 2015 to Feb 2016", "own1319x", "own1319x_se", ""),
        ("own gain, 2020-21 without Feb to Apr 2020", "y2020x_own", "y2020x_own_se", ""),
        ("own gain, 2008-12 without Sep to Dec 2008", "2008_12_x08_own", "2008_12_x08_own_se", ""),
        ("step at Oct 2016 (two-step regression from 2010)", "two_step16", "two_step16_se", "with gap and Jan 2020 step"),
        ("step at Jan 2020 (two-step regression from 2010)", "two_step20", "two_step20_se", ""),
        ("rate gap, per point (two-step regression from 2010)", "two_step_gap", "two_step_gap_se", ""),
        ("rate gap, per point (two-step, without 2020-21)", "two_step_gap_x2021", "two_step_gap_x2021_se", ""),
        ("step at Jan 2020 (one-step regression from 2010)", "step10", "step10_se", "with gap"),
        ("rate gap, per point (one-step regression from 2010)", "g3_step10", "g3_step10_se", ""),
        ("rate gap alone, per point (from 2010)", "gap10_only", "gap10_only_se", ""),
        ("rate gap, per point, within 2013-19", "2013_19_within_gap", "2013_19_within_gap_se", ""),
        ("rate gap, per point, separate slopes by period", "within_gap", "within_gap_se", "2008-12, 2013-19, 2020-22, 2023-26"),
        ("VIX version, 2013-19, net of US yields", "2013_19_yenbroad_vix_own", None, "per 10-point VIX rise"),
        ("VIX version, 2020-26, net of US yields", "2020_26_yenbroad_vix_own", None, ""),
    ]
    for name, k, se, note in rowsT:
        w.writerow([name, V[k], "" if se is None else V[se], note])
    w.writerow(["break search: best month", V["break_best"], "", f"RSS {V['break_best_rss']}; Jan 2020 {V['break_2020_rss']}"])
    w.writerow(["break search: months within 2 RSS units of the best", f"{V['break_near_first']} to {V['break_near_last']}",
                "", f"{V['break_near_n']} months"])
    w.writerow(["test line (2027-29 own gain)", V["own_line"], "", "halfway between 2020-26 and 2013-19"])
    w.writerow(["false alarm, 8-week blocks", f"{V['own_false_alarm']}% to {V['own_false_alarm23']}%", "",
                "resampling 2020-26 and 2023-26"])
    w.writerow(["false alarm, 26-week blocks", f"{V['own_false_alarm26_low']}% to {V['own_false_alarm26_high']}%", "", ""])
    w.writerow(["power, 8-week and 26-week blocks", f"{V['own_power']}% and {V['own_power26']}%", "", "resampling 2013-19"])
    w.writerow(["actual 156-week windows since 2020 at or above the line", f"{V['own_windows_above']}%", "",
                f"{V['own_windows_since2020']} windows; highest {V['own_windows_max']}"])

for k in list(V):
    if V[k][:1] in "+-" and not k.endswith("_abs"):
        V.setdefault(k + "_abs", V[k][1:])

with open(OUT, "w") as fh:
    json.dump(V, fh, indent=1, ensure_ascii=False, sort_keys=True)
for k in sorted(V):
    print(k, V[k])

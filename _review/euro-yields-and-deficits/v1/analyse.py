#!/usr/bin/env python3
"""Analysis for "Are bond markets judging euro-area governments by their deficits?"

Reads the raw files written by fetch.py in docs/data/euro-yields-and-deficits/ and writes the chart and table
files there, plus content/analyses/euro-yields-and-deficits/values.json (every number the page quotes).

Definitions
  spread      a member's 10-year yield (ECB convergence yield, monthly average) less Germany's, percentage points.
  windows     spring 2024 = March-May 2024 (the three months before the ECB's first cut, 12 June 2024);
              summer 2026 = June-August 2026 (before the autumn sell-off); autumn 2026 = October-November 2026
              (the latest two months). A window's spread is the average of its monthly spreads.
  change      per cent change in a member's spread between two windows, computed from the spreads as printed
              (two decimals), so a reader can redo it from the table.
  fiscal      the European Commission's Autumn 2026 forecast of the general government deficit, average of
              2026-2028 (AMECO UBLGE, sign flipped so a deficit is positive), per cent of GDP; debt is Eurostat's
              2025 gross debt (October 2026 notification).
  members     the 19 members other than Germany that used the euro throughout 2024-2026.

Python standard library only. Run from the repository root after fetch.py.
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
SPRING24 = ["2024-03", "2024-04", "2024-05"]
SUMMER26 = ["2026-06", "2026-07", "2026-08"]
AUTUMN26 = ["2026-10", "2026-11"]

V = {}


def r(x, nd=2):
    """Round half up, return Decimal-backed float string."""
    q = Decimal(1).scaleb(-nd)
    return str(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))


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


def ols(xs, ys):
    n = len(xs)
    mx, my = st.mean(xs), st.mean(ys)
    sxx = sum((a - mx) ** 2 for a in xs)
    b = sum((a - mx) * (c - my) for a, c in zip(xs, ys)) / sxx
    res = [c - my - b * (a - mx) for a, c in zip(xs, ys)]
    s2 = sum(e * e for e in res) / (n - 2)
    se = math.sqrt(s2 / sxx)
    tss = sum((c - my) ** 2 for c in ys)
    r2 = 1 - sum(e * e for e in res) / tss
    return {"b": b, "se": se, "t": b / se, "r2": r2, "n": n, "a": my - b * mx}


# ---------------------------------------------------------------- data
Y = defaultdict(dict)
for x in read("raw_ecb_irs.csv"):
    Y[x["country"]][x["month"]] = float(x["yield"])
EDP = defaultdict(dict)
for x in read("raw_eurostat_edp.csv"):
    cc = "GR" if x["country"] == "EL" else x["country"]
    EDP[(cc, x["item"])][int(x["year"])] = float(x["value"])
AM = defaultdict(dict)
for x in read("raw_ameco_forecasts.csv"):
    AM[(x["country"], x["item"])][int(x["year"])] = float(x["value"])
DFR = [(x["date_from"], float(x["rate"])) for x in read("raw_ecb_dfr.csv")]
YC = defaultdict(dict)
for x in read("raw_ecb_yc.csv"):
    YC[x["maturity"]][x["date"]] = float(x["rate"])

MEMBERS = sorted(c for c in Y if c != "DE")
assert len(MEMBERS) == 19, MEMBERS
LAST = max(Y["DE"])
assert LAST == "2026-11" and all(LAST in Y[c] for c in MEMBERS)


def spread(c, m):
    return Y[c][m] - Y["DE"][m]


def wspread(c, ms):
    return st.mean(spread(c, m) for m in ms)


def dfr_on(day):
    rate = None
    for d, v in DFR:
        if d <= day:
            rate = v
    return rate


# ---------------------------------------------------------------- per-member table
rows = {}
for c in MEMBERS:
    s0, s1, s2 = (float(r(wspread(c, w))) for w in (SPRING24, SUMMER26, AUTUMN26))
    fdef = -st.mean(AM[(c, "UBLGE")][t] for t in (2026, 2027, 2028))
    rows[c] = {
        "s0": s0, "s1": s1, "s2": s2,
        "p1": 100 * (s1 / s0 - 1), "p2": 100 * (s2 / s1 - 1), "p12": 100 * (s2 / s0 - 1),
        "fdef": float(r(fdef, 1)), "debt": EDP[(c, "GD")][2025], "def25": -EDP[(c, "B9")][2025],
    }
for c in MEMBERS:  # printed percentages, rounded once from the printed spreads
    for k in ("p1", "p2", "p12"):
        rows[c][k] = float(r(rows[c][k], 0))

# ---------------------------------------------------------------- common move and the outliers
p1 = [rows[c]["p1"] for c in MEMBERS]
p2 = [rows[c]["p2"] for c in MEMBERS]
put("n_members", str(len(MEMBERS)))
put("med_p1", r(st.median(p1), 0))
put("med_p2", r(st.median(p2), 0))
put("med_p1_abs", r(-st.median(p1), 0))
rose1 = [c for c in MEMBERS if rows[c]["p1"] > 0]
flat1 = [c for c in MEMBERS if rows[c]["p1"] == 0]
assert sorted(rose1) == ["FR", "LT"], rose1
assert flat1 == ["BE"], flat1
fell1 = [c for c in MEMBERS if rows[c]["p1"] < 0]
put("n_fell1", str(len(fell1)))
put("fell1_min", r(-max(rows[c]["p1"] for c in fell1), 0))  # smallest fall
put("fell1_max", r(-min(rows[c]["p1"] for c in fell1), 0))
rose2 = [c for c in MEMBERS if rows[c]["p2"] > 0]
put("n_rose2", str(len(rose2)))
put("not_rose2", ", ".join(NAMES[c] for c in MEMBERS if rows[c]["p2"] <= 0))
for c in ("FR", "IT", "BE", "LT", "GR", "ES", "PT", "SK", "NL", "AT"):
    for k in ("s0", "s1", "s2"):
        put(f"{c}_{k}", r(rows[c][k]))
    for k in ("p1", "p2", "p12"):
        put(f"{c}_{k}", ("+" if rows[c][k] > 0 else "") + r(rows[c][k], 0))
        put(f"{c}_{k}_abs", r(abs(rows[c][k]), 0))
    put(f"{c}_fdef", r(rows[c]["fdef"], 1))
    put(f"{c}_debt", r(rows[c]["debt"], 1))
# France crossing Italy
cross = [m for m in sorted(Y["FR"]) if m >= "2007-01" and spread("FR", m) > spread("IT", m)]
assert all("2025-12" <= m <= "2026-11" for m in cross), cross
put("fr_above_it_first", cross[0])
put("fr_above_it_months", str(len(cross)))
# members with forecast deficits of 4% or more: where did their spreads go?
big = [c for c in MEMBERS if rows[c]["fdef"] >= 4.0]
put("n_big", str(len(big)))
put("big_names", ", ".join(NAMES[c] for c in big))
big_fell = [c for c in big if rows[c]["p1"] < 0]
put("n_big_fell", str(len(big_fell)))
put("big_fell_names", ", ".join(NAMES[c] for c in big_fell))
put("fell1_min_big", r(-max(rows[c]["p1"] for c in big_fell), 0))
put("fell1_max_big", r(-min(rows[c]["p1"] for c in big_fell), 0))
assert max(EDP[(c, "GD")][2025] for c in MEMBERS) == EDP[("GR", "GD")][2025]
put("DE_fdef", r(-st.mean(AM[("DE", "UBLGE")][t] for t in (2026, 2027, 2028)), 1))

# ---------------------------------------------------------------- fiscal fits (cross-section of 19)
FITS = []
specs = [("p1", "spring 2024 to summer 2026"), ("p2", "summer 2026 to autumn 2026"), ("p12", "spring 2024 to autumn 2026")]
regs = [("fdef", "Commission forecast deficit, 2026-28 average (% of GDP)"), ("debt", "Gross debt, 2025 (% of GDP)")]
for yk, ylab in specs:
    for xk, xlab in regs:
        for sample, excl in (("all 19", ()), ("without France", ("FR",)), ("without the Baltic states", ("EE", "LT", "LV"))):
            k = [c for c in MEMBERS if c not in excl]
            f = ols([rows[c][xk] for c in k], [rows[c][yk] for c in k])
            FITS.append((ylab, xlab, sample, f))
fit = {(y, x, s): f for y, x, s, f in FITS}
P1, P2 = specs[0][1], specs[1][1]
FD, DB = regs[0][1], regs[1][1]
for key, yl in (("p1", P1), ("p2", P2)):
    for xk, xl in (("fdef", FD), ("debt", DB)):
        for sk, sl in (("all", "all 19"), ("nofr", "without France")):
            f = fit[(yl, xl, sl)]
            dec = 1 if xk == "fdef" else 2
            put(f"fit_{key}_{xk}_{sk}_b", ("+" if f["b"] > 0 else "") + r(f["b"], dec))
            put(f"fit_{key}_{xk}_{sk}_r2", r(100 * f["r2"], 0))
            put(f"fit_{key}_{xk}_{sk}_t", r(f["t"], 1))
write("table_fits.csv", ["change_in_spread", "measure", "sample", "members", "slope_pct_per_unit", "std_error", "t", "r_squared"],
      [(y, x, s, f["n"], r(f["b"], 3), r(f["se"], 3), r(f["t"], 2), r(f["r2"], 3)) for y, x, s, f in FITS])
for key, yl in (("p1", P1), ("p2", P2)):
    for xk, xl in (("fdef", FD), ("debt", DB)):
        f = fit[(yl, xl, "without the Baltic states")]
        put(f"fit_{key}_{xk}_nobal_r2", r(100 * f["r2"], 0))
# France against the line fitted on the other 18 (forecast deficits, first phase)
f = fit[(P1, FD, "without France")]
put("fr_pred_p1", r(f["a"] + f["b"] * rows["FR"]["fdef"], 0))
f = fit[(P2, FD, "without France")]
put("fr_pred_p2", r(f["a"] + f["b"] * rows["FR"]["fdef"], 0))
tf = ["| Measure | Change in spread | Slope | R², all 19 | Without France | Without Baltic states |",
      "|---|---|---:|---:|---:|---:|"]
r2s = []
for xk, xl, xs in (("fdef", FD, "Deficit forecast 2026–28"), ("debt", DB, "Debt 2025")):
    for key, yl, ys in (("p1", P1, "Spring 2024 to summer 2026"), ("p2", P2, "Summer to autumn 2026")):
        fs = [fit[(yl, xl, smp)] for smp in ("all 19", "without France", "without the Baltic states")]
        dec = 1 if xk == "fdef" else 2
        tf.append(f"| {xs} | {ys} | {('+' if fs[0]['b'] > 0 else '') + r(fs[0]['b'], dec)} | " + " | ".join(r(100 * f['r2'], 0) + "%" for f in fs) + " |")
        r2s += [f["r2"] for f in fs]
put("table_fits", "\n".join(tf))
assert max(r2s) < 1 / 3, max(r2s)  # "two-thirds or more left unexplained in every fit"
put("max_r2_fdef", r(100 * max(r2s[:6]), 0))
put("max_r2_table", r(100 * max(r2s), 0))
# Benchmark-free check: change in yield (points) less the median member's change, on the forecast deficit
dy = {c: Y[c] for c in MEMBERS + ["DE"]}
allc = MEMBERS + ["DE"]
chg = {c: st.mean(Y[c][m] for m in AUTUMN26) - st.mean(Y[c][m] for m in SPRING24) for c in allc}
med = st.median(chg.values())
fdef_all = {c: -st.mean(AM[(c, "UBLGE")][t] for t in (2026, 2027, 2028)) for c in allc}
fpts = ols([fdef_all[c] for c in allc], [100 * (chg[c] - med) for c in allc])
k = [c for c in allc if c != "FR"]
fpts_nofr = ols([fdef_all[c] for c in k], [100 * (chg[c] - med) for c in k])
put("pts_b", r(fpts["b"], 1))
put("pts_t", r(fpts["t"], 1))
put("pts_r2", r(100 * fpts["r2"], 0))
put("pts_nofr_b", r(fpts_nofr["b"], 1))
put("pts_nofr_t", r(fpts_nofr["t"], 1))
put("pts_nofr_r2", r(100 * fpts_nofr["r2"], 0))
put("med_yield_chg", r(med))
put("DE_yield_chg", r(chg["DE"]))
put("min_yield_chg", r(min(chg.values())))
put("max_yield_chg", r(max(chg.values())))
put("n_yield_rose", str(sum(1 for c in allc if chg[c] > 0)))
put("n_all", str(len(allc)))
put("min_yield_name", NAMES[min(allc, key=lambda c: chg[c])])
write("table_yield_changes.csv", ["country", "yield_spring_2024", "yield_autumn_2026", "change_points", "change_less_median_bp", "forecast_deficit_2026_28"],
      [(NAMES[c], r(st.mean(Y[c][m] for m in SPRING24)), r(st.mean(Y[c][m] for m in AUTUMN26)), r(chg[c]), r(100 * (chg[c] - med), 0), r(fdef_all[c], 2)) for c in sorted(allc, key=lambda c: -chg[c])])

# ---------------------------------------------------------------- history: twelve-month windows, October-November to October-November
HIST = []
for t in range(2008, 2026):
    b = [f"{t}-10", f"{t}-11"]
    e = [f"{t + 1}-10", f"{t + 1}-11"]
    k = [c for c in MEMBERS if all(m in Y[c] for m in b + e) and t in EDP.get((c, "B9"), {})]
    k = [c for c in k if wspread(c, b) > 0.05]  # a percentage change needs a spread to change from
    pc = {c: 100 * (wspread(c, e) / wspread(c, b) - 1) for c in k}
    f = ols([-EDP[(c, "B9")][t] for c in k], [pc[c] for c in k])
    HIST.append((f"Oct-Nov {t} to Oct-Nov {t + 1}", len(k), st.median(pc.values()), f))
LINE_R2, LINE_B = 0.33, 10.0  # the disproof test's lines (R-squared above a third and a slope above 10% a point)
hits = [h for h in HIST if h[3]["r2"] > LINE_R2 and h[3]["b"] > LINE_B]
write("table_history.csv", ["window", "members", "median_change_pct", "slope_pct_per_point_of_deficit", "t", "r_squared", "would_fail_the_test"],
      [(w, n, r(m, 0), r(f["b"], 1), r(f["t"], 1), r(f["r2"], 2), "yes" if (f["r2"] > LINE_R2 and f["b"] > LINE_B) else "no") for w, n, m, f in HIST])
put("hist_n", str(len(HIST)))
h0910 = [h for h in HIST if h[0].startswith("Oct-Nov 2009")][0][3]
put("hist_0910_r2", r(100 * h0910["r2"], 0))
put("hist_0910_b", r(h0910["b"], 0))
put("hist_hits", str(len(hits)))
put("hist_hit_windows", "; ".join(h[0] for h in hits))
last = HIST[-1]
put("hist_last_r2", r(100 * last[3]["r2"], 0))
put("hist_last_b", r(last[3]["b"], 1))
put("line_r2", "a third")
put("line_b", r(LINE_B, 0))

# ---------------------------------------------------------------- the policy rate and the AAA curve
def mavg(series, month):
    vals = [v for d, v in series.items() if d.startswith(month)]
    return st.mean(vals) if vals else None


months = [m for m in sorted(Y["DE"]) if "2023-01" <= m <= LAST]
curve = []
for m in months:
    last_day = max(d for d in YC["SR_10Y"] if d.startswith(m))
    curve.append((m, r(dfr_on(last_day), 2), r(mavg(YC["SR_2Y"], m), 4), r(mavg(YC["SR_10Y"], m), 4)))
write("chart_curve.csv", ["month", "deposit_rate", "aaa_2y", "aaa_10y"], curve)
cv = {row[0]: row for row in curve}
put("dfr_spring24", r(dfr_on("2024-05-31"), 2))
put("dfr_low", r(min(v for d, v in DFR if d >= "2024-06-01"), 2))
put("dfr_now", r(dfr_on("2026-11-30"), 2))
cuts = [d for (d, v), (d0, v0) in zip(DFR[1:], DFR[:-1]) if v < v0 and d >= "2024-01-01"]
hikes = [d for (d, v), (d0, v0) in zip(DFR[1:], DFR[:-1]) if v > v0 and d >= "2024-01-01"]
assert cuts[0] == "2024-06-12" and cuts[-1] == "2025-06-11" and hikes == ["2026-06-17", "2026-09-16"], (cuts, hikes)
put("n_cuts", str(len(cuts)))
put("dfr_cut_now", r(float(V["dfr_spring24"]) - float(V["dfr_now"]), 2))
put("n_above_DE_chg", str(sum(1 for c in MEMBERS if chg[c] > chg["DE"])))
aaa10_0 = st.mean(mavg(YC["SR_10Y"], m) for m in SPRING24)
aaa10_2 = st.mean(mavg(YC["SR_10Y"], m) for m in AUTUMN26)
aaa2_0 = st.mean(mavg(YC["SR_2Y"], m) for m in SPRING24)
aaa2_2 = st.mean(mavg(YC["SR_2Y"], m) for m in AUTUMN26)
put("aaa10_0", r(aaa10_0))
put("aaa10_2", r(aaa10_2))
put("aaa2_0", r(aaa2_0))
put("aaa2_2", r(aaa2_2))
put("aaa10_chg", r(float(r(aaa10_2)) - float(r(aaa10_0))))
put("aaa2_chg", r(float(r(aaa2_2)) - float(r(aaa2_0))))

# ---------------------------------------------------------------- lead chart: France, Italy, median of the other 17
others = [c for c in MEMBERS if c not in ("FR", "IT")]
lead = []
for m in months:
    lead.append((m, r(spread("FR", m), 4), r(spread("IT", m), 4), r(st.median(spread(c, m) for c in others), 4)))
write("chart_lead.csv", ["month", "france", "italy", "median_other_17"], lead)
put("med17_s0", r(st.median(wspread(c, SPRING24) for c in others)))
put("med17_s1", r(st.median(wspread(c, SUMMER26) for c in others)))
put("med17_s2", r(st.median(wspread(c, AUTUMN26) for c in others)))
put("FR_nov", r(spread("FR", "2026-11")))
put("IT_nov", r(spread("IT", "2026-11")))

# ---------------------------------------------------------------- bar chart and table by member
order = sorted(MEMBERS, key=lambda c: rows[c]["p1"])
write("chart_phases.csv", ["country", "short", "spring24_to_summer26", "summer26_to_autumn26"],
      [(NAMES[c], c, r(rows[c]["p1"], 0), r(rows[c]["p2"], 0)) for c in order])
write("table_members.csv", ["country", "spread_spring_2024", "spread_summer_2026", "spread_autumn_2026", "change_1_pct", "change_2_pct", "forecast_deficit_2026_28", "debt_2025"],
      [(NAMES[c], r(rows[c]["s0"]), r(rows[c]["s1"]), r(rows[c]["s2"]), r(rows[c]["p1"], 0), r(rows[c]["p2"], 0), r(rows[c]["fdef"], 1), r(rows[c]["debt"], 1)) for c in sorted(MEMBERS, key=lambda c: -rows[c]["fdef"])])
tbl = ["| Member | Spring 2024 | Summer 2026 | Autumn 2026 | Deficit forecast | Debt 2025 |",
       "|---|---:|---:|---:|---:|---:|"]
for c in sorted(MEMBERS, key=lambda c: -rows[c]["fdef"]):
    tbl.append(f"| {NAMES[c]} | {r(rows[c]['s0'])} | {r(rows[c]['s1'])} | {r(rows[c]['s2'])} | {r(rows[c]['fdef'], 1)} | {r(rows[c]['debt'], 1)} |")
put("table_members", "\n".join(tbl))

# checks on the printed percentages
for c in MEMBERS:
    assert r(100 * (float(r(rows[c]["s1"])) / float(r(rows[c]["s0"])) - 1), 0) == r(rows[c]["p1"], 0)

with open(os.path.join(OUT, "values.json"), "w") as f:
    json.dump(V, f, indent=1, sort_keys=True)
print(json.dumps(V, indent=1, sort_keys=True))
for row in HIST:
    print(row[0], row[1], "med %.0f" % row[2], "b %.1f t %.1f r2 %.2f" % (row[3]["b"], row[3]["t"], row[3]["r2"]))

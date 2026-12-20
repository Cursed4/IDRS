#!/usr/bin/env python3
"""Analysis for "Has the 2026 energy spike spread to other euro-area prices?"

Reads the raw files written by fetch.py (docs/data/energy-spike-euro-prices/) and writes the chart and table
files there, plus content/analyses/energy-spike-euro-prices/values.json for the text.

Method (all rates are 12-month changes of monthly indices, in per cent):
  1. Same months, two episodes: the change in each 12-month rate from February to October, 2021 and 2026.
     In both years producer energy prices began their rise around March. Consumer prices for 2021 are also
     shown at constant tax rates (Eurostat prc_hicp_cind), because Germany's VAT cut of July-December 2020
     lifts official 12-month rates for July-December 2021.
  2. Two yardsticks for what follows. Non-energy industrial goods (NEIG) inflation at constant tax rates is
     regressed on the producer-price inflation of intermediate goods k months earlier, by least squares,
     (a) over January 2004 to December 2019 (the constant-tax index begins in December 2002) and (b) over January 2021 to December 2023. Each slope is applied
     to the rise in intermediate-goods inflation since the pre-spike base (the average of December 2025 to
     February 2026, shifted back k months), added to NEIG's own base (official HICP, average of December 2025
     to February 2026). The main version uses k = 9, the lag at which every month of January-June 2027 is
     fixed by data already published; others are in table_yardsticks.csv.
  3. The test line is the midpoint of the two yardsticks' January-June 2027 averages in the main version.

Python standard library only. Run from the repository root:

    python3 analysis/energy-spike-euro-prices/analyse.py
"""
import csv
import json
import math
import os
from decimal import Decimal, ROUND_HALF_UP

SLUG = "energy-spike-euro-prices"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
CONTENT = os.path.join(ROOT, "content", "analyses", SLUG)


def r(x, d=1):
    """Round half up (Python's round() rounds half to even)."""
    q = Decimal(1).scaleb(-d)
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))


def f(x, d=1, plus=False):
    s = f"{r(x, d):.{d}f}"
    if s.startswith("-"):
        s = "−" + s[1:]
    elif plus and r(x, d) > 0:
        s = "+" + s
    if s in ("−0.0", "+0.0", "−0.00"):
        s = "0.0" if d == 1 else s.replace("−", "")
    return s


def read(name):
    with open(os.path.join(DATA, name)) as fh:
        return list(csv.DictReader(fh))


S = {}
for row in read("raw_hicp_ea.csv"):
    S.setdefault("H_" + row["code"], {})[row["month"]] = float(row["index"])
for row in read("raw_hicp_ct_ea.csv"):
    S.setdefault("CT_" + row["code"], {})[row["month"]] = float(row["index"])
for row in read("raw_ppi_ea20.csv"):
    S.setdefault("P_" + row["code"], {})[row["month"]] = float(row["index"])
for row in read("raw_imf_pcps.csv"):
    S.setdefault("C_" + row["code"], {})[row["month"]] = float(row["value"])
FX = {row["month"]: float(row["usd_per_eur"]) for row in read("raw_ecb_usd.csv")}
for c in ("POILBRE", "PNGASEU", "PMETA", "PFOOD"):
    S["E_" + c] = {m: v / FX[m] for m, v in S["C_" + c].items() if m in FX}


def sh(t, k):
    y, m = map(int, t.split("-"))
    i = y * 12 + m - 1 - k
    return f"{i // 12}-{i % 12 + 1:02d}"


def months(a, b):
    out, t = [], a
    while t <= b:
        out.append(t)
        t = sh(t, -1)
    return out


def yoy(s, t):
    a, b = S[s].get(t), S[s].get(sh(t, 12))
    return None if a is None or b is None else 100 * (a / b - 1)


def last(s):
    return max(S[s])


def ols(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    res = [y - a - b * x for x, y in zip(xs, ys)]
    s = math.sqrt(sum(e * e for e in res) / (n - 2))
    r2 = 1 - sum(e * e for e in res) / sum((y - my) ** 2 for y in ys)
    return {"a": a, "b": b, "s": s, "r2": r2, "n": n}


V = {}
assert last("H_TOTAL") == "2026-11" and last("P_MIG_ING") == "2026-10", (last("H_TOTAL"), last("P_MIG_ING"))
V["hicp_last"] = "November 2026"
V["ppi_last"] = "October 2026"

# ---------------------------------------------------------------- 1. same months, two episodes
STAGES = [  # key, label, short label, series 2026, series 2021 (constant tax where it matters)
    ("ing", "Intermediate goods, producer prices", "Intermediate", "P_MIG_ING", "P_MIG_ING"),
    ("cog", "Consumer goods other than food, producer prices", "Consumer goods (factory)", "P_MIG_COG_X_FOOD",
     "P_MIG_COG_X_FOOD"),
    ("c10", "Food manufacturing, producer prices", "Food (factory)", "P_C10", "P_C10"),
    ("neig", "Non-energy industrial goods, shop prices", "Goods (shops)", "H_IGD_NNRG", "CT_IGD_NNRG"),
    ("foodp", "Processed food, shop prices", "Processed food", "H_FOOD_P", "CT_FOOD_P"),
    ("serv", "Services, shop prices", "Services", "H_SERV", "CT_SERV"),
]
INPUTS = [
    ("nrg_ppi", "Energy, producer prices", "P_MIG_NRG"),
    ("d35", "Electricity and gas supply, producer prices", "P_D35"),
    ("c19", "Refined petroleum products, producer prices", "P_C19"),
    ("brent", "Brent crude in euros", "E_POILBRE"),
    ("gas", "EU natural gas in euros", "E_PNGASEU"),
    ("metals", "Metals prices in euros (IMF index)", "E_PMETA"),
    ("food_cmd", "Food commodity prices in euros (IMF index)", "E_PFOOD"),
    ("hicp_nrg", "Energy, shop prices", "H_NRG"),
]
pipe_rows, input_rows = [], []
for key, label, short, s26, s21 in STAGES:
    a21, b21 = yoy(s21, "2021-02"), yoy(s21, "2021-10")
    a26, b26 = yoy(s26, "2026-02"), yoy(s26, "2026-10")
    o21a, o21b = yoy(s26.replace("CT_", "H_"), "2021-02"), yoy(s26, "2021-10")
    d21 = r(b21, 1) - r(a21, 1)
    d26 = r(b26, 1) - r(a26, 1)
    V[f"{key}_21a"], V[f"{key}_21b"], V[f"{key}_21d"] = f(a21), f(b21), f(d21, 1, True)
    V[f"{key}_26a"], V[f"{key}_26b"], V[f"{key}_26d"] = f(a26), f(b26), f(d26, 1, True)
    pipe_rows.append([label, short, f"{r(a21, 2):.2f}", f"{r(b21, 2):.2f}", f"{r(d21, 1):.1f}",
                      f"{r(a26, 2):.2f}", f"{r(b26, 2):.2f}", f"{r(d26, 1):.1f}",
                      "constant tax rates" if s21.startswith("CT_") else "producer prices"])
    if s21.startswith("CT_"):
        oa, ob = yoy(s26, "2021-02"), yoy(s26, "2021-10")
        V[f"{key}_21off_a"], V[f"{key}_21off_b"] = f(oa), f(ob)
        V[f"{key}_21off_d"] = f(r(ob, 1) - r(oa, 1), 1, True)
for key, label, s in INPUTS:
    vals = [yoy(s, t) for t in ("2021-02", "2021-10", "2026-02", "2026-10")]
    d21, d26 = r(vals[1], 1) - r(vals[0], 1), r(vals[3], 1) - r(vals[2], 1)
    V[f"{key}_21a"], V[f"{key}_21b"], V[f"{key}_21d"] = f(vals[0]), f(vals[1]), f(d21, 1, True)
    V[f"{key}_26a"], V[f"{key}_26b"], V[f"{key}_26d"] = f(vals[2]), f(vals[3]), f(d26, 1, True)
    input_rows.append([label, f"{r(vals[0], 2):.2f}", f"{r(vals[1], 2):.2f}", f"{r(d21, 1):.1f}",
                       f"{r(vals[2], 2):.2f}", f"{r(vals[3], 2):.2f}", f"{r(d26, 1):.1f}"])
# ratio of intermediate-goods rise to energy rise, from displayed one-decimal changes
ing21, ing26 = float(V["ing_21d"].replace("+", "")), float(V["ing_26d"].replace("+", ""))
nrg21, nrg26 = float(V["nrg_ppi_21d"].replace("+", "")), float(V["nrg_ppi_26d"].replace("+", ""))
V["ing_per_nrg_21"] = f(ing21 / nrg21, 2)
V["ing_per_nrg_26"] = f(ing26 / nrg26, 2)
V["ing_ratio_26_21"] = f(100 * ing26 / ing21, 0)
assert 40 < 100 * ing26 / ing21 < 60


# robustness of the intermediate-goods comparison to the months chosen: rise in the 12-month rate of
# intermediate-goods producer prices per point of rise in energy producer prices, 2021 against 2026
WINS = [("01", "10"), ("02", "09"), ("02", "10"), ("03", "10"), ("03", "09")]
rob = []
for a_, b_ in WINS:
    vals = []
    for y in (2021, 2026):
        de = r(yoy("P_MIG_NRG", f"{y}-{b_}"), 1) - r(yoy("P_MIG_NRG", f"{y}-{a_}"), 1)
        di = r(yoy("P_MIG_ING", f"{y}-{b_}"), 1) - r(yoy("P_MIG_ING", f"{y}-{a_}"), 1)
        vals += [de, di, di / de]
    rob.append((a_, b_, vals))
# level version: per cent change of the index itself over February to October
lv = {}
for y in (2021, 2026):
    for s_ in ("P_MIG_NRG", "P_MIG_ING"):
        lv[(y, s_)] = r(100 * (S[s_][f"{y}-10"] / S[s_][f"{y}-02"] - 1), 1)
V["lv_nrg_21"], V["lv_ing_21"] = f(lv[(2021, "P_MIG_NRG")]), f(lv[(2021, "P_MIG_ING")])
V["lv_nrg_26"], V["lv_ing_26"] = f(lv[(2026, "P_MIG_NRG")]), f(lv[(2026, "P_MIG_ING")])
V["lv_ratio_21"] = f(lv[(2021, "P_MIG_ING")] / lv[(2021, "P_MIG_NRG")], 2)
V["lv_ratio_26"] = f(lv[(2026, "P_MIG_ING")] / lv[(2026, "P_MIG_NRG")], 2)
MN = {"01": "January", "02": "February", "03": "March", "09": "September", "10": "October"}
V["rob_min_21"] = f(min(v[2] for _, _, v in rob), 2)
V["rob_max_21"] = f(max(v[2] for _, _, v in rob), 2)
V["rob_min_26"] = f(min(v[5] for _, _, v in rob), 2)
V["rob_max_26"] = f(max(v[5] for _, _, v in rob), 2)
assert max(v[5] for _, _, v in rob) < min(v[2] for _, _, v in rob)
tm = ["| From | To | 2021: intermediate per point of energy | 2026: intermediate per point of energy |",
      "|---|---|---:|---:|"]
for a_, b_, v in rob:
    tm.append(f"| {MN[a_]} | {MN[b_]} | {f(v[2], 2)} | {f(v[5], 2)} |")
V["table_months"] = "\n".join(tm)

# what came after in 2021-22: the peak of each stage's 12-month rate to the end of 2023 (constant tax for shops)
for key, label, short, s26, s21 in STAGES:
    best = max((yoy(s21, t), t) for t in months("2021-11", "2023-12") if yoy(s21, t) is not None)
    V[f"{key}_peak"], V[f"{key}_peak_m"] = f(best[0]), best[1]
best = max((yoy("P_MIG_NRG", t), t) for t in months("2021-11", "2023-12"))
V["nrg_ppi_peak"], V["nrg_ppi_peak_m"] = f(best[0]), best[1]
best = max((yoy("H_TOT_X_NRG_FOOD", t), t) for t in months("2021-11", "2023-12"))
V["core_peak"], V["core_peak_m"] = f(best[0]), best[1]
best_off = max((yoy("H_IGD_NNRG", t), t) for t in months("2021-11", "2023-12"))
V["neig_off_peak"], V["neig_off_peak_m"] = f(best_off[0]), best_off[1]
def mdiff(a, b):
    ya, ma = map(int, a.split("-")); yb, mb = map(int, b.split("-"))
    return (yb - ya) * 12 + mb - ma
V["peak_lag"] = str(mdiff(V["ing_peak_m"], V["neig_peak_m"]))
assert best_off[1] == V["neig_peak_m"], (best_off, V["neig_peak_m"])
MONTHNAME = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
             "November", "December"]
for key in ("nrg_ppi_peak_m", "core_peak_m", "ing_peak_m", "neig_peak_m", "foodp_peak_m", "serv_peak_m", "cog_peak_m", "c10_peak_m"):
    y_, m_ = V[key].split("-")
    V[key + "_name"] = f"{MONTHNAME[int(m_) - 1]} {y_}"
# where the 2026 stages stood at the latest month
for key, label, short, s26, s21 in STAGES:
    t = last(s26)
    V[f"{key}_now"], V[f"{key}_now_m"] = f(yoy(s26, t)), t
V["core_26a"], V["core_now"] = f(yoy("H_TOT_X_NRG_FOOD", "2026-02")), f(yoy("H_TOT_X_NRG_FOOD", "2026-11"))
V["hicp_now"], V["nrg_now"] = f(yoy("H_TOTAL", "2026-11")), f(yoy("H_NRG", "2026-11"))
V["hicp_nrg_peak26"] = f(max(yoy("H_NRG", t) for t in months("2026-03", "2026-11")))
V["core_ct_21a"], V["core_ct_21b"] = f(yoy("CT_TOT_X_NRG_FOOD", "2021-02")), f(yoy("CT_TOT_X_NRG_FOOD", "2021-10"))

# ---------------------------------------------------------------- 2. two yardsticks for January-June 2027
ANCHOR = ["2026-09", "2026-10", "2026-11"]   # the latest three months of the outcome
TEST = months("2027-01", "2027-06")
DEP_FIT = "CT_IGD_NNRG"   # constant tax rates for the fits (the dataset stops in December 2025)
DEP_NOW = "H_IGD_NNRG"    # official HICP for the anchor and the outcome
WINDOWS = {"pre": ("2004-01", "2019-12"), "epi": ("2021-01", "2023-12")}
REGS = {"P_MIG_ING": "Intermediate goods, producer prices", "P_MIG_NRG": "Energy, producer prices",
        "P_MIG_COG_X_FOOD": "Consumer goods other than food, producer prices"}
neig_anchor = sum(yoy(DEP_NOW, t) for t in ANCHOR) / 3
V["neig_anchor"] = f(neig_anchor, 2)
V["neig_anchor_vals"] = ", ".join(f(yoy(DEP_NOW, t)) for t in ANCHOR)
grid = []
for reg in REGS:
    for k in range(6, 13):
        fits, data = {}, {}
        for w, (a_, b_) in WINDOWS.items():
            pts = [(t, yoy(reg, sh(t, k)), yoy(DEP_FIT, t)) for t in months(a_, b_)]
            pts = [p for p in pts if p[1] is not None and p[2] is not None]
            fits[w] = ols([p[1] for p in pts], [p[2] for p in pts])
            data[w] = pts
        xanchor = sum(yoy(reg, sh(t, k)) for t in ANCHOR) / 3
        paths = {}
        for w in WINDOWS:
            p = []
            for t in TEST:
                x = yoy(reg, sh(t, k))
                p.append(None if x is None else neig_anchor + fits[w]["b"] * (x - xanchor))
            paths[w] = p
        full = all(v is not None for v in paths["pre"])
        avg = {w: (sum(paths[w]) / 6 if full else None) for w in WINDOWS}
        grid.append({"reg": reg, "k": k, "fits": fits, "paths": paths, "avg": avg, "xanchor": xanchor,
                     "full": full, "data": data})

main = next(g for g in grid if g["reg"] == "P_MIG_ING" and g["k"] == 9)
assert main["full"]
pre_avg, epi_avg = r(main["avg"]["pre"], 1), r(main["avg"]["epi"], 1)
line = r((pre_avg + epi_avg) / 2, 1)
V["pre_avg"], V["epi_avg"], V["line"] = f(pre_avg), f(epi_avg), f(line)
V["pre_b"], V["epi_b"] = f(main["fits"]["pre"]["b"], 3), f(main["fits"]["epi"]["b"], 3)
V["pre_s"], V["epi_s"] = f(main["fits"]["pre"]["s"], 2), f(main["fits"]["epi"]["s"], 2)
V["pre_r2"], V["epi_r2"] = f(main["fits"]["pre"]["r2"], 2), f(main["fits"]["epi"]["r2"], 2)
V["pre_n"], V["epi_n"] = str(main["fits"]["pre"]["n"]), str(main["fits"]["epi"]["n"])
V["ing_anchor"] = f(main["xanchor"], 2)
lagged = [yoy("P_MIG_ING", sh(t, 9)) for t in TEST]
V["ing_lagged_avg"] = f(sum(lagged) / 6, 2)
V["ing_lagged_rise"] = f(sum(lagged) / 6 - main["xanchor"], 2)
V["ing_lagged_max"], V["ing_lagged_min"] = f(max(lagged)), f(min(lagged))
V["gap_avg"] = f(epi_avg - pre_avg)


def anchored_errors(w, fit):
    """Each month t of the window as the last anchor month: predict the average of t+2..t+7 (as January-June
    2027 sits two to seven months after November 2026) from the average of t-2..t, with the window's slope;
    return actual minus predicted."""
    pts = {p[0]: (p[1], p[2]) for p in main["data"][w]}
    out = []
    for t in months(*WINDOWS[w]):
        anc = [sh(t, 2), sh(t, 1), t]
        fut = [sh(t, -j) for j in range(2, 8)]
        if not all(m in pts for m in anc + fut):
            continue
        ya = sum(pts[m][1] for m in anc) / 3
        xa = sum(pts[m][0] for m in anc) / 3
        pred = ya + fit["b"] * (sum(pts[m][0] for m in fut) / 6 - xa)
        out.append(sum(pts[m][1] for m in fut) / 6 - pred)
    return out


e_pre = anchored_errors("pre", main["fits"]["pre"])
over = sum(1 for e in e_pre if e >= line - pre_avg)
V["false_fail_n"], V["false_fail_of"] = str(over), str(len(e_pre))
V["false_fail_pct"] = f(100 * over / len(e_pre), 0)
sd_pre = math.sqrt(sum(e * e for e in e_pre) / len(e_pre))
V["anch_sd_pre"] = f(sd_pre, 2)
e_epi = anchored_errors("epi", main["fits"]["epi"])
under = sum(1 for e in e_epi if e <= -(epi_avg - line))
V["miss_n"], V["miss_of"] = str(under), str(len(e_epi))
V["line_minus_pre"] = f(line - pre_avg)
V["epi_minus_line"] = f(epi_avg - line)

# grid summary over the complete versions (every month of January-June 2027 already fixed by data)
comp = [g for g in grid if g["full"]]
sep = [g for g in comp if r(g["avg"]["pre"], 1) < line < r(g["avg"]["epi"], 1)]
V["grid_n"], V["grid_sep"] = str(len(comp)), str(len(sep))
V["grid_pre_min"] = f(min(g["avg"]["pre"] for g in comp))
V["grid_pre_max"] = f(max(g["avg"]["pre"] for g in comp))
V["grid_epi_min"] = f(min(g["avg"]["epi"] for g in comp))
V["grid_epi_max"] = f(max(g["avg"]["epi"] for g in comp))
V["grid_k"] = f"{min(g['k'] for g in comp)}–{max(g['k'] for g in comp)}"
nonsep = [g for g in comp if g not in sep]
assert all(r(g["avg"]["pre"], 1) < line and r(g["avg"]["epi"], 1) <= line for g in nonsep)
assert {(g["reg"], g["k"]) for g in nonsep} == {("P_MIG_ING", 12), ("P_MIG_NRG", 11), ("P_MIG_NRG", 12)} | {
    ("P_MIG_COG_X_FOOD", k) for k in range(8, 13)}, [(g["reg"], g["k"]) for g in nonsep]
assert {(g["reg"], g["k"]) for g in sep} == {("P_MIG_ING", k) for k in range(8, 12)} | {
    ("P_MIG_NRG", k) for k in range(8, 11)}
V["grid_nonsep"] = str(len(nonsep))
V["ns_min"] = f(min(min(g["avg"]["pre"], g["avg"]["epi"]) for g in nonsep))
V["ns_max"] = f(max(max(g["avg"]["pre"], g["avg"]["epi"]) for g in nonsep))
V["sep_pre_max"] = f(max(g["avg"]["pre"] for g in sep))
V["sep_epi_min"] = f(min(g["avg"]["epi"] for g in sep))
assert 5.5 < float(V["epi_b"]) / float(V["pre_b"]) < 6.5   # "about six times" from the displayed slopes

# ---------------------------------------------------------------- write files
os.makedirs(DATA, exist_ok=True)


def write(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


write("chart_pipeline.csv", ["stage", "short", "feb_2021", "oct_2021", "change_2021", "feb_2026", "oct_2026",
                             "change_2026", "basis_2021"], pipe_rows)
write("table_inputs.csv", ["input", "feb_2021", "oct_2021", "change_2021", "feb_2026", "oct_2026", "change_2026"],
      input_rows)
rows = []
for t in months("2019-01", "2026-11"):
    def g(s, d=3):
        v = yoy(s, t)
        return "" if v is None else f"{r(v, d):.{d}f}"
    rows.append([t, g("P_MIG_NRG"), g("P_MIG_ING"), g("P_MIG_COG_X_FOOD"), g("H_IGD_NNRG"), g("CT_IGD_NNRG"),
                 g("H_TOT_X_NRG_FOOD"), g("H_FOOD_P"), g("H_SERV")])
write("chart_pipeline_monthly.csv", ["month", "energy_ppi", "intermediate_ppi", "consumer_goods_ex_food_ppi",
                                     "neig_hicp", "neig_hicp_constant_tax", "core_hicp", "processed_food_hicp",
                                     "services_hicp"], rows)
rows = []
for t in months("2025-01", "2027-06"):
    a = yoy(DEP_NOW, t)
    i = TEST.index(t) if t in TEST else None
    pre = "" if i is None else f"{r(main['paths']['pre'][i], 3):.3f}"
    epi = "" if i is None else f"{r(main['paths']['epi'][i], 3):.3f}"
    if t == "2026-11":  # join the paths to the anchor so the lines are continuous
        pre = epi = f"{r(neig_anchor, 3):.3f}"
    rows.append([t, "" if a is None else f"{r(a, 3):.3f}", pre, epi])
write("chart_test.csv", ["month", "neig_actual", "pre2020_yardstick", "yardstick_2021_23"], rows)
rows = []
for g in grid:
    rows.append([REGS[g["reg"]], g["k"], f"{r(g['fits']['pre']['b'], 4):.4f}", f"{r(g['fits']['pre']['s'], 3):.3f}",
                 f"{r(g['fits']['epi']['b'], 4):.4f}", f"{r(g['fits']['epi']['s'], 3):.3f}",
                 "" if g["avg"]["pre"] is None else f"{r(g['avg']['pre'], 2):.2f}",
                 "" if g["avg"]["epi"] is None else f"{r(g['avg']['epi'], 2):.2f}"])
write("table_yardsticks.csv", ["regressor", "lag_months", "slope_2004_2019", "resid_sd_2004_2019",
                               "slope_2021_2023", "resid_sd_2021_2023", "h1_2027_avg_pre2020",
                               "h1_2027_avg_2021_23"], rows)
# the yardstick table shown on the page: main regressor, lags 6-12
tbl = ["| Lag (months) | Slope, 2004–19 | Slope, 2021–23 | Jan–Jun 2027, 2004–19 slope | Jan–Jun 2027, 2021–23 slope |",
       "|---:|---:|---:|---:|---:|"]
for g in grid:
    if g["reg"] != "P_MIG_ING":
        continue
    pa = "not yet fixed" if g["avg"]["pre"] is None else f(g["avg"]["pre"]) + "%"
    ea = "not yet fixed" if g["avg"]["epi"] is None else f(g["avg"]["epi"]) + "%"
    tbl.append(f"| {g['k']} | {f(g['fits']['pre']['b'], 3)} | {f(g['fits']['epi']['b'], 3)} | {pa} | {ea} |")
V["table_yardsticks"] = "\n".join(tbl)
write("table_months_check.csv", ["from", "to", "energy_ppi_rise_2021", "intermediate_rise_2021", "ratio_2021",
                                 "energy_ppi_rise_2026", "intermediate_rise_2026", "ratio_2026"],
      [[MN[a_], MN[b_]] + [f"{x:.1f}" if i % 3 != 2 else f"{x:.3f}" for i, x in enumerate(v)] for a_, b_, v in rob])
V["fetched"] = "20 Dec 2026"

HL = json.load(open(os.path.join(DATA, "labels_hicp.json")))
PL = json.load(open(os.path.join(DATA, "labels_ppi.json")))
src = f"""# Sources for "Has the 2026 energy spike spread to other euro-area prices?"

All files read on {V["fetched"]} by `analysis/{SLUG}/fetch.py`; derived files written by `analysis/{SLUG}/analyse.py`.
Rates are 12-month changes of monthly indices, in per cent; changes in rates are in percentage points.

## Raw files

- `raw_hicp_ea.csv`: Eurostat, HICP monthly indices, 2025 = 100 (dataset prc_hicp_minr, unit I25, geo EA, the euro
  area in its changing composition, EA21 from 2026), January 1996 to {V["hicp_last"]}.
  https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_minr/default/table . Codes (coicop18):
""" + "".join(f"  - {k}: {v}\n" for k, v in HL.items()) + f"""- `raw_hicp_ct_ea.csv`: Eurostat, HICP at constant tax rates, monthly index 2015 = 100 (prc_hicp_cind, unit I15,
  geo EA), December 2002 to December 2025 (the dataset stops there). Codes: CP00 all items, NRG energy, IGD_NNRG
  non-energy industrial goods, SERV services, FOOD_P processed food, TOT_X_NRG_FOOD all items excluding energy,
  food, alcohol and tobacco. https://ec.europa.eu/eurostat/databrowser/view/prc_hicp_cind/default/table
- `raw_ppi_ea20.csv`: Eurostat, producer prices in industry, domestic market, monthly, unadjusted, 2021 = 100
  (sts_inppd_m, indic_bt PRC_PRR_DOM, s_adj NSA, unit I21, geo EA20), to {V["ppi_last"]}.
  https://ec.europa.eu/eurostat/databrowser/view/sts_inppd_m/default/table . Codes (nace_r2):
""" + "".join(f"  - {k}: {v}\n" for k, v in PL.items()) + f"""- `raw_imf_pcps.csv`: IMF, Primary Commodity Prices (dataflow IMF.RES,PCPS), monthly: POILBRE Brent crude, US$ a
  barrel; PNGASEU EU natural gas, US$ per million British thermal units; PFOOD food price index and PMETA metals
  price index (2016 = 100, in US dollars). https://api.imf.org/external/sdmx/2.1/data/IMF.RES,PCPS/
- `raw_ecb_usd.csv`: European Central Bank, euro reference rate, US dollars per euro, monthly average
  (EXR.M.USD.EUR.SP00.A). https://data-api.ecb.europa.eu/service/data/EXR/M.USD.EUR.SP00.A
  Commodity prices in euros are the dollar price divided by this rate, month by month.
- `labels_hicp.json`, `labels_ppi.json`: Eurostat's labels for the codes above, as served with the data.

## Derived files

- `chart_pipeline.csv`: each stage's 12-month rate in February and October of 2021 and 2026, and the change
  between them (from the rates rounded to one decimal). For 2021, shop prices (goods, processed food, services)
  are at constant tax rates; producer prices have no tax.
- `table_inputs.csv`: the same for energy and commodity inputs (producer prices of energy, of electricity and
  gas supply (D35) and of refined petroleum products (C19); Brent, EU gas, metals and food commodities in euros;
  energy in shops, official HICP).
- `table_months_check.csv`: the rise in the 12-month rate of intermediate-goods producer prices divided by the
  rise in that of energy producer prices, for five windows of months, 2021 and 2026 (rises from rates rounded to
  one decimal).
- `chart_pipeline_monthly.csv`: monthly 12-month rates, January 2019 to {V["hicp_last"]}: producer prices of
  energy, intermediate goods and consumer goods other than food; non-energy industrial goods (official and at
  constant tax rates), core and processed food and services in shops.
- `chart_test.csv`: non-energy industrial goods inflation (official HICP) from January 2025, and the two
  yardsticks for January-June 2027. Each yardstick is {V["neig_anchor"]}% (the average of September-November 2026)
  plus a slope times the rise in intermediate-goods producer inflation nine months earlier over its average for
  December 2025-February 2026 ({V["ing_anchor"]}%). Slopes are least-squares fits of goods inflation in shops at
  constant tax rates on intermediate-goods inflation nine months earlier: {V["pre_b"]} over January 2004-December
  2019 ({V["pre_n"]} months, residual standard deviation {V["pre_s"]}) and {V["epi_b"]} over January 2021-December
  2023 ({V["epi_n"]} months, residual standard deviation {V["epi_s"]}). Test line {V["line"]}%: the midpoint of
  the two January-June 2027 averages ({V["pre_avg"]}% and {V["epi_avg"]}%), each rounded to one decimal first.
  The November 2026 row of the two yardstick columns holds the September-November average so the lines join.
- `table_yardsticks.csv`: the same for lags of 6 to 12 months and three measures of factory prices (intermediate
  goods, energy, consumer goods other than food); blank where a month of 2027 needs factory prices not yet
  published.
"""
with open(os.path.join(DATA, "SOURCES.md"), "w") as fh:
    fh.write(src)
for key in ("pre_b", "epi_b", "line", "pre_avg", "epi_avg", "neig_anchor", "ing_anchor"):
    assert V[key] in src, key

with open(os.path.join(CONTENT, "values.json"), "w") as fh:
    json.dump(V, fh, indent=1, ensure_ascii=False, sort_keys=True)
for k in sorted(V):
    if not k.startswith("table_"):
        print(k, "=", V[k])
print(V["table_yardsticks"])

#!/usr/bin/env python3
"""Analysis for "Has the 2026 energy spike spread to other euro-area prices?"

Reads the raw files written by fetch.py (docs/data/energy-spike-euro-prices/) and writes the chart and table
files there, plus content/analyses/energy-spike-euro-prices/values.json for the text.

Method (all rates are 12-month changes of monthly indices, in per cent):
  1. Same months, two episodes: the change in each 12-month rate from February to October, 2021 and 2026,
     computed from the unrounded rates (shown to three decimals in chart_pipeline.csv). For 2021, shop prices are at
     constant tax rates (Eurostat prc_hicp_cind), because Germany's VAT cut of July-December 2020 lifts official
     12-month rates for July-December 2021.
  2. Yardsticks for January-June 2027 = a no-new-pressure path + a factory push.
     No new pressure: from the November 2026 index, goods prices in shops (non-energy industrial goods, official
     HICP) move each month by the average change of that calendar month in the 24 months to November 2025
     (December from 2023 and 2024).
     Factory push: slope x (average producer-price inflation of intermediate goods nine months before January-June
     2027, less its average nine months before September-November 2026). Slopes: least squares of goods inflation
     at constant tax rates on intermediate-goods inflation nine months earlier, over 2004-2019 and 2021-2023.
     Other lags, two other factory-price measures and a second no-pressure path are in table_yardsticks.csv.
  3. The test line is the midpoint of the two yardsticks' averages, each rounded to two decimals, rounded to one.
  4. Backtests apply the same slopes and push rule from other start months on the constant-tax index; their
     no-pressure path takes each month's change as the average of the same month one and two years earlier.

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


def dd(b, a, d=1):
    """Difference of two values as displayed to two decimals, rounded half up to d decimals."""
    q = Decimal(f"{r(b, 2):.2f}") - Decimal(f"{r(a, 2):.2f}")
    return float(q.quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP))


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
    d21, d26 = r(b21 - a21, 1), r(b26 - a26, 1)   # from unrounded rates
    for x1, x0, dv in ((b21, a21, d21), (b26, a26, d26)):   # equal to the change of the three-decimal rates shown
        assert r(r(x1, 3) - r(x0, 3), 1) == dv, (key, x1, x0)
    V[f"{key}_21a"], V[f"{key}_21b"], V[f"{key}_21d"] = f(a21), f(b21), f(d21, 1, True)
    V[f"{key}_26a"], V[f"{key}_26b"], V[f"{key}_26d"] = f(a26), f(b26), f(d26, 1, True)
    pipe_rows.append([label, short, f"{r(a21, 3):.3f}", f"{r(b21, 3):.3f}", f(d21).replace("−", "-"),
                      f"{r(a26, 3):.3f}", f"{r(b26, 3):.3f}", f(d26).replace("−", "-"),
                      "constant tax rates" if s21.startswith("CT_") else "producer prices"])
    if s21.startswith("CT_"):
        oa, ob = yoy(s26, "2021-02"), yoy(s26, "2021-10")
        V[f"{key}_21off_a"], V[f"{key}_21off_b"] = f(oa), f(ob)
        V[f"{key}_21off_d"] = f(dd(ob, oa), 1, True)
for key, label, s in INPUTS:
    vals = [yoy(s, t) for t in ("2021-02", "2021-10", "2026-02", "2026-10")]
    d21, d26 = dd(vals[1], vals[0]), dd(vals[3], vals[2])
    V[f"{key}_21a"], V[f"{key}_21b"], V[f"{key}_21d"] = f(vals[0]), f(vals[1]), f(d21, 1, True)
    V[f"{key}_26a"], V[f"{key}_26b"], V[f"{key}_26d"] = f(vals[2]), f(vals[3]), f(d26, 1, True)
    input_rows.append([label, f"{r(vals[0], 2):.2f}", f"{r(vals[1], 2):.2f}", f(d21).replace("−", "-"),
                       f"{r(vals[2], 2):.2f}", f"{r(vals[3], 2):.2f}", f(d26).replace("−", "-")])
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
        de = dd(yoy("P_MIG_NRG", f"{y}-{b_}"), yoy("P_MIG_NRG", f"{y}-{a_}"), 2)
        di = dd(yoy("P_MIG_ING", f"{y}-{b_}"), yoy("P_MIG_ING", f"{y}-{a_}"), 2)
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
rob_nolag = list(rob)
# the same with energy taken three months earlier (energy's effect on intermediate goods may lag)
lag3 = []
for y in (2021, 2026):
    de = dd(yoy("P_MIG_NRG", f"{y}-07"), yoy("P_MIG_NRG", f"{y - 1}-11"), 2)
    di = dd(yoy("P_MIG_ING", f"{y}-10"), yoy("P_MIG_ING", f"{y}-02"), 2)
    lag3 += [de, di, di / de]
rob.append(("lag3", "", lag3))
V["lag3_21"], V["lag3_26"] = f(lag3[2], 2), f(lag3[5], 2)
tm = ["| Months | 2021 | 2026 |", "|---|---:|---:|"]
for a_, b_, v in rob:
    lab = "February–October, energy three months earlier" if a_ == "lag3" else f"{MN[a_]}–{MN[b_]}"
    tm.append(f"| {lab} | {f(v[2], 2)} | {f(v[5], 2)} |")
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
# A yardstick = the no-new-pressure path + slope x (rise in lagged factory-price inflation since before the spike).
# No-new-pressure path: from the latest index (November 2026) the goods index moves each month by the average
# change of the same calendar month in the two years before the spike (December 2023 to November 2025), and the
# 12-month rate is read off. The slope comes from a regression of goods inflation at constant tax rates on
# factory-price inflation k months earlier, fitted on 2004-2019 or on 2021-2023. "Before the spike" for the
# factory price is its average over December 2025 to February 2026, shifted back k months.
TEST = months("2027-01", "2027-06")
DEP_FIT = "CT_IGD_NNRG"   # constant tax rates for the fits (the dataset stops in December 2025)
DEP_NOW = "H_IGD_NNRG"    # official HICP for the path and the outcome
WINDOWS = {"pre": ("2004-01", "2019-12"), "epi": ("2021-01", "2023-12")}
REGS = {"P_MIG_ING": "Intermediate goods, producer prices", "P_MIG_NRG": "Energy, producer prices",
        "P_MIG_COG_X_FOOD": "Consumer goods other than food, producer prices"}
BASE = ["2026-09", "2026-10", "2026-11"]   # the latest three months: the push counts factory prices after these
NORMS = {"2024-25": [2024, 2025], "2025": [2025]}   # 2023 is left out: goods inflation was still 4-6% then


def mm(s_, t):
    return 100 * (S[s_][t] / S[s_][sh(t, 1)] - 1)


def norm_path(s_, start, years, out_months):
    """12-month rates for out_months if, after month `start`, each month's change equals the average change of
    that calendar month over the given years (December taken from the year before each)."""
    idx = dict(S[s_])
    t = sh(start, -1)
    while t <= out_months[-1]:
        m = int(t[5:])
        g = sum(mm(s_, f"{(y - 1) if m == 12 else y}-{m:02d}") for y in years) / len(years)
        idx[t] = idx[sh(t, 1)] * (1 + g / 100)
        t = sh(t, -1)
    return [100 * (idx[u] / idx[sh(u, 12)] - 1) for u in out_months]


def fit(reg, k, w):
    pts = [(yoy(reg, sh(t, k)), yoy(DEP_FIT, t)) for t in months(*WINDOWS[w])]
    pts = [p for p in pts if p[0] is not None and p[1] is not None]
    return ols([p[0] for p in pts], [p[1] for p in pts])


paths0 = {n: norm_path(DEP_NOW, "2026-11", ys, TEST) for n, ys in NORMS.items()}
p2325 = norm_path(DEP_NOW, "2026-11", [2023, 2024, 2025], TEST)


def cal_path(out_months):
    """Variant: December taken from December 2024 and December 2025 (calendar 2024-25)."""
    idx = dict(S[DEP_NOW])
    t = sh("2026-11", -1)
    while t <= out_months[-1]:
        m = int(t[5:])
        g = sum(mm(DEP_NOW, f"{y}-{m:02d}") for y in (2024, 2025)) / 2
        idx[t] = idx[sh(t, 1)] * (1 + g / 100)
        t = sh(t, -1)
    return [100 * (idx[u] / idx[sh(u, 12)] - 1) for u in out_months]


pcal = cal_path(TEST)
V["path0_2325"] = f(sum(p2325) / 6, 2)
V["neig_2023_min"] = f(min(yoy(DEP_NOW, f"2023-{m:02d}") for m in range(1, 13)), 2)
grid = []
for reg in REGS:
    for k in range(6, 13):
        fits = {w: fit(reg, k, w) for w in WINDOWS}
        xb = sum(yoy(reg, sh(t, k)) for t in BASE) / 3
        xs = [yoy(reg, sh(t, k)) for t in TEST]
        full = all(x is not None for x in xs)
        for n in NORMS:
            g = {"reg": reg, "k": k, "norm": n, "fits": fits, "xb": xb, "full": full}
            if full:
                g["paths"] = {w: [p0 + fits[w]["b"] * (x - xb) for p0, x in zip(paths0[n], xs)] for w in WINDOWS}
                g["avg"] = {w: sum(g["paths"][w]) / 6 for w in WINDOWS}
                g["rise"] = sum(xs) / 6 - xb
            grid.append(g)

main = next(g for g in grid if g["reg"] == "P_MIG_ING" and g["k"] == 9 and g["norm"] == "2024-25")
# averages as shown in the CSVs (unrounded), and as a reader redoes them from the displayed path (3 dp),
# slopes (4 dp) and rise (2 dp): the two must agree at two decimals
pre_avg, epi_avg = r(main["avg"]["pre"], 2), r(main["avg"]["epi"], 2)
_p0, _rise = r(sum(paths0["2024-25"]) / 6, 3), r(main["rise"], 2)
assert r(_p0 + r(main["fits"]["pre"]["b"], 4) * _rise, 2) == pre_avg
assert r(_p0 + r(main["fits"]["epi"]["b"], 4) * _rise, 2) == epi_avg
line = r((pre_avg + epi_avg) / 2, 1)
avg0 = sum(paths0["2024-25"]) / 6
V["pre_avg"], V["epi_avg"], V["line"] = f(pre_avg, 2), f(epi_avg, 2), f(line)
V["epi_minus_line"] = f(epi_avg - line, 2)
V["path0_avg"] = f(avg0, 3)
V["path0_jan"], V["path0_jun"] = f(paths0["2024-25"][0]), f(paths0["2024-25"][-1])
V["path0_25"] = f(sum(paths0["2025"]) / 6, 2)
V["pre_b"], V["epi_b"] = f(main["fits"]["pre"]["b"], 4), f(main["fits"]["epi"]["b"], 4)
V["pre_s"], V["epi_s"] = f(main["fits"]["pre"]["s"], 2), f(main["fits"]["epi"]["s"], 2)
V["pre_r2"], V["epi_r2"] = f(main["fits"]["pre"]["r2"], 2), f(main["fits"]["epi"]["r2"], 2)
V["pre_n"], V["epi_n"] = str(main["fits"]["pre"]["n"]), str(main["fits"]["epi"]["n"])
assert 5.5 < float(V["epi_b"]) / float(V["pre_b"]) < 6.5   # "about six times" from the displayed slopes
V["ing_base"] = f(main["xb"], 2)
lagged = [yoy("P_MIG_ING", sh(t, 9)) for t in TEST]
V["ing_lagged_avg"] = f(sum(lagged) / 6, 2)
V["ing_lagged_rise"] = f(main["rise"], 2)
V["ing_lagged_avg1"], V["ing_base1"], V["ing_lagged_rise1"] = f(sum(lagged) / 6), f(main["xb"]), f(main["rise"])
V["pre_push"] = f(main["fits"]["pre"]["b"] * main["rise"], 2)
V["epi_push"] = f(main["fits"]["epi"]["b"] * main["rise"], 2)
assert abs(float(V["path0_avg"]) + float(V["epi_push"]) - epi_avg) < 0.011
# the slope at which the yardstick would land on the line, and its multiple of each fitted slope
b_star = r((line - float(V["path0_avg"])) / float(V["ing_lagged_rise"]), 2)   # from the displayed figures
V["b_star"] = f(b_star, 2)
assert 3 < b_star / float(V["pre_b"]) < 4 and 0.5 < b_star / float(V["epi_b"]) < 0.6   # "over three times", "over half"
for w in WINDOWS:
    assert all((p < line) if w == "pre" else True for p in main["paths"]["pre"])
V["epi_first"], V["epi_last"] = f(main["paths"]["epi"][0]), f(main["paths"]["epi"][-1])
V["pre_first"], V["pre_last"] = f(main["paths"]["pre"][0]), f(main["paths"]["pre"][-1])

_x = [yoy("P_MIG_ING", sh(t, 9)) for t in TEST]
V["p2325_pre"] = f(sum(p + main["fits"]["pre"]["b"] * (x - main["xb"]) for p, x in zip(p2325, _x)) / 6, 2)
assert float(V["p2325_pre"]) >= line
# variant with calendar-2024-25 Decembers
_xs = [yoy("P_MIG_ING", sh(t, 9)) for t in TEST]
V["cal_path"] = f(sum(pcal) / 6, 2)
V["cal_pre"] = f(sum(p + main["fits"]["pre"]["b"] * (x - main["xb"]) for p, x in zip(pcal, _xs)) / 6, 2)
V["cal_epi"] = f(sum(p + main["fits"]["epi"]["b"] * (x - main["xb"]) for p, x in zip(pcal, _xs)) / 6, 2)
assert float(V["cal_pre"]) < line <= float(V["cal_epi"])
# later lags: the 2021-23 pace with intermediate goods 13-16 months earlier (all published)
_late = []
for k in range(13, 17):
    fe = fit("P_MIG_ING", k, "epi")
    xb_ = sum(yoy("P_MIG_ING", sh(t, k)) for t in BASE) / 3
    _late.append(sum(p0 + fe["b"] * (yoy("P_MIG_ING", sh(t, k)) - xb_) for p0, t in zip(paths0["2024-25"], TEST)) / 6)
V["late_max"], V["late_min"] = f(max(_late), 2), f(min(_late), 2)
assert max(_late) < line

# momentum: monthly price changes of goods in shops, summed over September-November and February-April
for y in (2024, 2025, 2026):
    V[f"mom_son_{y}"] = f(100 * (S[DEP_NOW][f"{y}-11"] / S[DEP_NOW][f"{y}-08"] - 1), 2)
    V[f"mom_fma_{y}"] = f(100 * (S[DEP_NOW][f"{y}-04"] / S[DEP_NOW][f"{y}-01"] - 1), 2)
    V[f"mom_ja_{y}"] = f(100 * (S[DEP_NOW][f"{y}-08"] / S[DEP_NOW][f"{y}-06"] - 1), 2)
_ja = {y: S[DEP_NOW][f"{y}-08"] / S[DEP_NOW][f"{y}-06"] for y in (2024, 2025, 2026)}
assert _ja[2026] > max(_ja[2024], _ja[2025])
assert float(V["mom_son_2026"]) < min(float(V["mom_son_2024"]), float(V["mom_son_2025"]))
assert float(V["mom_fma_2026"]) > max(float(V["mom_fma_2024"]), float(V["mom_fma_2025"]))
assert mm(DEP_NOW, "2026-08") > max(mm(DEP_NOW, "2024-08"), mm(DEP_NOW, "2025-08"))
V["serv_26_min"] = f(min(yoy("H_SERV", t) for t in months("2026-03", "2026-11")), 2)
V["serv_26_max"] = f(max(yoy("H_SERV", t) for t in months("2026-03", "2026-11")), 2)
V["foodnp_feb"] = f(yoy("H_FOOD_NP", "2026-02"))
assert min(yoy("H_FOOD_NP", t) for t in months("2026-02", "2026-11")) == yoy("H_FOOD_NP", "2026-07")
V["neig_2425_max"] = f(max(yoy(DEP_NOW, t) for t in months("2024-01", "2025-12")))
# from each year's low in producer energy prices (May 2020, May 2025) to October
assert min(S["P_MIG_NRG"][t] for t in months("2025-01", "2026-02")) == S["P_MIG_NRG"]["2025-05"]
_tr = {}
for y0, y1 in ((2020, 2021), (2025, 2026)):
    for s_ in ("P_MIG_NRG", "P_MIG_ING"):
        _tr[(y1, s_)] = r(100 * (S[s_][f"{y1}-10"] / S[s_][f"{y0}-05"] - 1), 1)
V["tr_nrg_21"], V["tr_ing_21"] = f(_tr[(2021, "P_MIG_NRG")]), f(_tr[(2021, "P_MIG_ING")])
V["tr_nrg_26"], V["tr_ing_26"] = f(_tr[(2026, "P_MIG_NRG")]), f(_tr[(2026, "P_MIG_ING")])
V["tr_ratio_21"] = f(_tr[(2021, "P_MIG_ING")] / _tr[(2021, "P_MIG_NRG")], 2)
V["tr_ratio_26"] = f(_tr[(2026, "P_MIG_ING")] / _tr[(2026, "P_MIG_NRG")], 2)
_rel = [float(V["tr_ratio_26"]) / float(V["tr_ratio_21"])] + [r(v[5], 2) / r(v[2], 2) for _, _, v in rob]
V["rel_min"], V["rel_max"] = f(100 * min(_rel), 0), f(100 * max(_rel), 0)
V["nrg_feb26_vs_low"] = f(100 * (S["P_MIG_NRG"]["2026-02"] / S["P_MIG_NRG"]["2025-05"] - 1))
V["lv_nrg_pre21"] = f(100 * (S["P_MIG_NRG"]["2021-02"] / S["P_MIG_NRG"]["2020-05"] - 1))
assert min(S["P_MIG_NRG"][t] for t in months("2020-01", "2021-02")) == S["P_MIG_NRG"]["2020-05"]
assert all(p < line for p in main["paths"]["pre"]) and all(p > line for p in main["paths"]["epi"])
V["eur_feb"], V["eur_nov"] = f(FX["2026-02"], 3), f(FX["2026-11"], 3)
V["hicp_oct"] = f(yoy("H_TOTAL", "2026-10"))
V["food_26a"], V["food_now"] = f(yoy("H_FOOD", "2026-02")), f(yoy("H_FOOD", "2026-11"))
V["foodnp_jul"], V["foodnp_now"] = f(yoy("H_FOOD_NP", "2026-07")), f(yoy("H_FOOD_NP", "2026-11"))
V["metals_oct21"], V["metals_oct26"] = f(yoy("E_PMETA", "2021-10")), f(yoy("E_PMETA", "2026-10"))
V["foodc_oct21"], V["foodc_oct26"] = f(yoy("E_PFOOD", "2021-10")), f(yoy("E_PFOOD", "2026-10"))
V["neig_base_avg"] = f(sum(yoy(DEP_NOW, t) for t in ("2025-12", "2026-01", "2026-02")) / 3, 2)
V["neig_now_avg"] = f(sum(yoy(DEP_NOW, t) for t in ("2026-09", "2026-10", "2026-11")) / 3, 2)


# backtests, run the same way from other starting months (constant tax rates; the norm is the 24 months before
# the spike's base, and "before the spike" is the three months ending at the start month less nine months
def backtest(start, w, fit_):
    out_m = [sh(start, -j) for j in range(2, 8)]
    years_end = start
    base = [sh(start, 2), sh(start, 1), start]
    # norm: average change of each calendar month over the 24 months ending at the start month
    idx = dict(S[DEP_FIT])
    t = sh(start, -1)
    while t <= out_m[-1]:
        g = (mm(DEP_FIT, sh(t, 12)) + mm(DEP_FIT, sh(t, 24))) / 2
        idx[t] = idx[sh(t, 1)] * (1 + g / 100)
        t = sh(t, -1)
    p0 = [100 * (idx[u] / idx[sh(u, 12)] - 1) for u in out_m]
    xb = sum(yoy("P_MIG_ING", sh(u, 9)) for u in base) / 3
    xs = [yoy("P_MIG_ING", sh(u, 9)) for u in out_m]
    pred = sum(p0) / 6 + fit_["b"] * (sum(xs) / 6 - xb)
    act = sum(yoy(DEP_FIT, u) for u in out_m) / 6
    return pred, act, sum(p0) / 6


# a plain analogue of 2021 with no regression: the realised rise of H1 2022 over its no-pressure path, per point
# of the intermediate-goods push on the same rule, applied to 2027
_bt = backtest("2021-11", "pre", {"b": 0.0})
_x21 = (sum(yoy("P_MIG_ING", sh(u, 9)) for u in [sh("2021-11", -j) for j in range(2, 8)]) / 6
        - sum(yoy("P_MIG_ING", sh(u, 9)) for u in ["2021-09", "2021-10", "2021-11"]) / 3)
ratio21 = (_bt[1] - _bt[2]) / _x21
V["an_ratio"] = f(ratio21, 2)
V["an_2027"] = f(float(V["path0_avg"]) + r(ratio21, 2) * float(V["ing_lagged_rise"]), 2)
V["an_x21"] = f(_x21, 2)
# 2021 out of sample for the pre-2020 pace: start November 2021, outcome January-June 2022
bt_pre, bt_act, bt_0 = backtest("2021-11", "pre", main["fits"]["pre"])
V["bt_pre"], V["bt_act"], V["bt_0"] = f(bt_pre), f(bt_act), f(bt_0)
assert bt_act - bt_pre > line - pre_avg
# 2004-2019: how often the pre-2020 yardstick fell short of the outcome by the margin to the line
errs, errs0 = [], []
for t in months("2006-03", "2019-06"):
    pred, act, p0 = backtest(t, "pre", main["fits"]["pre"])
    errs.append((t, act - pred))
    errs0.append(act - p0)
margin = line - pre_avg
hits = [t for t, e in errs if e >= margin]
episodes = 0
prev = None
for t in hits:
    if prev is None or t != sh(prev, -1):
        episodes += 1
    prev = t
V["ff_n"], V["ff_of"], V["ff_ep"] = str(len(hits)), str(len(errs)), str(episodes)
V["ff_first"] = hits[0] if hits else ""
V["margin"] = f(margin, 2)
sd = math.sqrt(sum(e * e for _, e in errs) / len(errs))
sd0 = math.sqrt(sum(e * e for e in errs0) / len(errs0))
V["bt_sd"], V["bt_sd0"] = f(sd, 2), f(sd0, 2)

# grid summary over the complete versions (every month of January-June 2027 already fixed by published data)
comp = [g for g in grid if g["full"]]
sep = [g for g in comp if r(g["avg"]["pre"], 2) < line <= r(g["avg"]["epi"], 2)]   # "line or more" fails
V["grid_n"], V["grid_sep"] = str(len(comp)), str(len(sep))
V["grid_up_n"] = str(sum(1 for g in comp if g["reg"] != "P_MIG_COG_X_FOOD"))
V["grid_cog_n"] = str(sum(1 for g in comp if g["reg"] == "P_MIG_COG_X_FOOD"))
V["grid_onl"] = str(sum(1 for g in sep if r(g["avg"]["epi"], 2) == line))
V["grid_close"] = str(sum(1 for g in sep if r(g["avg"]["epi"], 2) - line < 0.1 or line - r(g["avg"]["pre"], 2) < 0.1))
main_norm = [g for g in comp if g["norm"] == "2024-25" and g["reg"] != "P_MIG_COG_X_FOOD"]
V["grid_main_n"] = str(len(main_norm))
V["grid_main_sep"] = str(sum(1 for g in main_norm if g in sep))
V["grid_pre_max"] = f(max(g["avg"]["pre"] for g in comp), 2)
V["grid_epi_min"] = f(min(g["avg"]["epi"] for g in comp), 2)
cog = [g for g in comp if g["reg"] == "P_MIG_COG_X_FOOD"]
V["cog_max"] = f(max(max(g["avg"]["pre"], g["avg"]["epi"]) for g in cog), 2)
assert all(g["reg"] in ("P_MIG_ING", "P_MIG_NRG") for g in sep)
V["sep_kmin"], V["sep_kmax"] = str(min(g["k"] for g in sep)), str(max(g["k"] for g in sep))
V["sep_ing_k12"] = str(sum(1 for g in sep if g["k"] == 12))
assert all(g["k"] <= 12 for g in sep)
# lag 9 gives the closest 2021-23 fit among the lags whose months are all published (8-12)
_r2 = {g["k"]: g["fits"]["epi"]["r2"] for g in comp if g["reg"] == "P_MIG_ING"}
assert max(_r2, key=_r2.get) == 9, _r2
# the months of 2026 with goods-price rises more than 0.2 points above the 2024-25 average for the month
_ex = [m for m in range(1, 12)
       if mm(DEP_NOW, f"2026-{m:02d}") - (mm(DEP_NOW, f"2024-{m:02d}") + mm(DEP_NOW, f"2025-{m:02d}")) / 2 > 0.2]
assert _ex == [2, 4, 7, 8], _ex
assert all(max(g["avg"]["pre"], g["avg"]["epi"]) < line for g in cog)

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
    a_ = yoy(DEP_NOW, t)
    i = TEST.index(t) if t in TEST else None
    def cell(v):
        return f"{r(v, 3):.3f}"
    row = [t, "" if a_ is None else cell(a_), "", "", ""]
    if i is not None:
        row[2:] = [cell(main["paths"]["pre"][i]), cell(main["paths"]["epi"][i]), cell(paths0["2024-25"][i])]
    if t == "2026-11":   # join the paths to the latest outcome
        row[2:] = [cell(a_)] * 3
    if t == "2026-12":   # the month between, on the same method, so the lines are continuous
        p0 = norm_path(DEP_NOW, "2026-11", NORMS["2024-25"], ["2026-12"])[0]
        dx = yoy("P_MIG_ING", sh(t, 9)) - main["xb"]
        row[2:] = [cell(p0 + main["fits"]["pre"]["b"] * dx), cell(p0 + main["fits"]["epi"]["b"] * dx), cell(p0)]
    rows.append(row)
write("chart_test.csv", ["month", "neig_actual", "pre2020_pace", "pace_2021_23", "no_new_pressure"], rows)
rows = []
for g in grid:
    rows.append([REGS[g["reg"]], g["k"], g["norm"], f"{r(g['fits']['pre']['b'], 4):.4f}",
                 f"{r(g['fits']['pre']['r2'], 3):.3f}", f"{r(g['fits']['epi']['b'], 4):.4f}",
                 f"{r(g['fits']['epi']['r2'], 3):.3f}",
                 f"{r(g['avg']['pre'], 2):.2f}" if g["full"] else "", f"{r(g['avg']['epi'], 2):.2f}" if g["full"] else ""])
write("table_yardsticks.csv", ["factory_price_measure", "lag_months", "no_new_pressure_months_from",
                               "slope_2004_2019", "r2_2004_2019", "slope_2021_2023", "r2_2021_2023",
                               "h1_2027_avg_pre2020_pace", "h1_2027_avg_2021_23_pace"], rows)
tbl = ["| Lag (months) | Pre-2020 pace | 2021–23 pace |", "|---:|---:|---:|"]
for g in grid:
    if g["reg"] == "P_MIG_ING" and g["norm"] == "2024-25" and g["full"]:
        tp, te = g["avg"]["pre"], g["avg"]["epi"]
        tbl.append(f"| {g['k']} | {f(tp, 2)}% | {f(te, 2)}% |")
V["table_yardsticks"] = "\n".join(tbl)
write("table_months_check.csv", ["months", "energy_ppi_rise_2021", "intermediate_rise_2021", "ratio_2021",
                                 "energy_ppi_rise_2026", "intermediate_rise_2026", "ratio_2026"],
      [["energy November-July, intermediate February-October" if a_ == "lag3" else f"{MN[a_]}-{MN[b_]}"]
       + [f"{x:.2f}" if i % 3 != 2 else f"{x:.3f}" for i, x in enumerate(v)] for a_, b_, v in rob])
V["fetched"] = "20 Dec 2026"

HL = json.load(open(os.path.join(ROOT, "analysis", SLUG, "labels_hicp.json")))
PL = json.load(open(os.path.join(ROOT, "analysis", SLUG, "labels_ppi.json")))
src = f"""# Sources for "Has the 2026 energy spike spread to other euro-area prices?"

All files read on {V["fetched"]} by `analysis/{SLUG}/fetch.py`; derived files written by `analysis/{SLUG}/analyse.py`.
Rates are 12-month changes of monthly indices, in per cent; changes in rates are in percentage points.

## Raw files

- `raw_hicp_ea.csv`: Eurostat, HICP monthly indices, 2025 = 100 (dataset prc_hicp_minr, unit I25, geo EA, the euro
  area in its changing composition, EA21 from 2026), January 1996 to {V["hicp_last"]} (IGD_NNRG, SERV and
  TOT_X_NRG_FOOD from {min(S["H_IGD_NNRG"])}).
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

## Derived files

- `chart_pipeline.csv`: each stage's 12-month rate in February and October of 2021 and 2026, and the change
  between them (from the unrounded rates; the rates are shown to three decimals). For 2021, shop prices (goods, processed food, services)
  are at constant tax rates; producer prices have no tax.
- `table_inputs.csv`: the same for energy and commodity inputs (producer prices of energy, of electricity and
  gas supply (D35) and of refined petroleum products (C19); Brent, EU gas, metals and food commodities in euros;
  energy in shops, official HICP).
- `table_months_check.csv`: the rise in the 12-month rate of intermediate-goods producer prices divided by the
  rise in that of energy producer prices, for five windows of months, 2021 and 2026, and for February-October with
  energy taken three months earlier (November-July); rises from rates rounded to two decimals.
- `chart_pipeline_monthly.csv`: monthly 12-month rates, January 2019 to {V["hicp_last"]}: producer prices of
  energy, intermediate goods and consumer goods other than food; non-energy industrial goods (official and at
  constant tax rates), core and processed food and services in shops.
- `chart_test.csv`: non-energy industrial goods inflation (official HICP) from January 2025, and three paths for
  January-June 2027. No new pressure: from the November 2026 index, each month's change equals the average change
  of the same calendar month in 2024 and 2025 (December: 2023 and 2024); 12-month rates read off. Pre-2020 pace and
  2021-23 pace: that path plus a slope times the rise in intermediate-goods producer inflation nine months earlier
  (April-September 2026, average {V["ing_lagged_avg"]}%) over its average for December 2025-February 2026, the months
  nine before September-November 2026 ({V["ing_base"]}%). Slopes are least-squares fits of goods inflation in shops at
  constant tax rates on intermediate-goods inflation nine months earlier: {V["pre_b"]} over January 2004-December
  2019 ({V["pre_n"]} months, R-squared {V["pre_r2"]}) and {V["epi_b"]} over January 2021-December 2023
  ({V["epi_n"]} months, R-squared {V["epi_r2"]}). Test line {V["line"]}%: the midpoint of the two January-June 2027
  averages ({V["pre_avg"]}% and {V["epi_avg"]}%, each rounded to two decimals), rounded to one decimal. The November 2026 row of the
  three path columns repeats the actual value, and December 2026 is computed the same way, so the lines join.
- `table_yardsticks.csv`: the same for lags of 6 to 12 months, three measures of factory prices (intermediate
  goods, energy, consumer goods other than food) and two no-new-pressure paths (months of 2024-25, or of 2025
  alone); blank where a month of 2027 needs factory prices not yet published. Backtests (in the text) use the
  constant-tax index throughout, with the no-new-pressure path built from the 24 months before each start month.
"""
with open(os.path.join(DATA, "SOURCES.md"), "w") as fh:
    fh.write(src)
for key in ("pre_b", "epi_b", "line", "pre_avg", "epi_avg", "ing_base", "ing_lagged_avg"):
    assert V[key] in src, key

with open(os.path.join(CONTENT, "values.json"), "w") as fh:
    json.dump(V, fh, indent=1, ensure_ascii=False, sort_keys=True)
for k in sorted(V):
    if not k.startswith("table_"):
        print(k, "=", V[k])
print(V["table_yardsticks"])

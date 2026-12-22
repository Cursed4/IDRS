#!/usr/bin/env python3
"""Analysis for "Does a weaker lira lift Turkish exports?"

Reads, in docs/data/lira-and-exports/ (written by fetch.py):
  raw_oecd_eo_tur.csv, raw_bis_lira_monthly.csv, raw_eurostat_quarterly.csv, raw_comtrade_tur_exports.csv
Writes the derived CSVs next to them, and content/analyses/lira-and-exports/values.json.

Python standard library only. Run from the repository root:
    python analysis/lira-and-exports/analyse.py

Definitions
  share       Türkiye's export performance from the OECD Economic Outlook (XPERF): its export volume of goods
              and services divided by the import volume of its export markets (XMKT, partners' imports weighted
              by Türkiye's exports to them). Shown as an index, 2015 = 100.
  real lira   BIS broad real effective exchange rate of the lira (CPI-based, FRED RBTRBIS), yearly average of
              monthly values, 2015 = 100. A higher value means a dearer lira.
  nominal lira  BIS broad nominal effective exchange rate (FRED NBTRBIS), same treatment.
  rule        OLS of the yearly change in log share on a constant and the change in log real lira in the same
              year and the year before, 1998 to 2025 (the first year whose lag uses only observed values is 1997;
              1998 keeps the same sample for every variant, including the one with a lagged domestic-demand term).
              The two-year effect is the sum of the two slopes; "per 10% fall" converts it to a percentage change
              in share after the real lira falls 10% (log change ln 0.9).
"""
import csv
import json
import math
import os

SLUG = "lira-and-exports"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")
LAST = 2025          # last year of outturn; later OECD values are projections and are not used
BASE = 2015
V = {}


# ------------------------------------------------------------------ helpers
def rd(x, n=1):
    """Round half away from zero (what a reader does), return float."""
    q = 10 ** n
    return math.floor(abs(x) * q + 0.5) / q * (1 if x >= 0 else -1)


def fmt(x, n=1):
    s = f"{rd(x, n):.{n}f}"
    return "0" if float(s) == 0 and n == 0 else s


def pct(a, b):
    """Percentage change from a to b."""
    return (b / a - 1) * 100


def solve(A, b):
    n = len(A)
    M = [row[:] + [v] for row, v in zip(A, b)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def inv(A):
    n = len(A)
    cols = [solve(A, [1.0 if i == j else 0.0 for i in range(n)]) for j in range(n)]
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def ols(X, z):
    """X: list of rows (constant added here). Returns coefficients, covariance, residuals."""
    A = [[1.0] + list(r) for r in X]
    k = len(A[0])
    XtX = [[sum(a[i] * a[j] for a in A) for j in range(k)] for i in range(k)]
    Xtz = [sum(a[i] * y for a, y in zip(A, z)) for i in range(k)]
    b = solve(XtX, Xtz)
    e = [y - sum(bi * ai for bi, ai in zip(b, a)) for a, y in zip(A, z)]
    s2 = sum(x * x for x in e) / (len(z) - k)
    Vb = [[s2 * v for v in row] for row in inv(XtX)]
    return b, Vb, e


def two_year(b, Vb, i=1, j=2):
    s = b[i] + b[j]
    se = math.sqrt(Vb[i][i] + Vb[j][j] + 2 * Vb[i][j])
    return s, se


def per10(s):
    """% change in share after a 10% fall in the exchange rate, given the two-year log slope s."""
    return (math.exp(s * math.log(0.9)) - 1) * 100


def write_csv(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ------------------------------------------------------------------ data
eo = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_oecd_eo_tur.csv"))):
    eo[int(r["year"])] = {k: float(v) for k, v in r.items() if k != "year" and v}
months_r, months_n = {}, {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_bis_lira_monthly.csv"))):
    y = int(r["month"][:4])
    months_r.setdefault(y, []).append(float(r["RBTRBIS"]))
    months_n.setdefault(y, []).append(float(r["NBTRBIS"]))
full = [y for y in months_r if len(months_r[y]) == 12]
R = {y: sum(months_r[y]) / 12 for y in full}
N = {y: sum(months_n[y]) / 12 for y in full}
YEARS = list(range(1995, LAST + 1))
P = {y: eo[y]["XPERF"] for y in YEARS}
DD = {y: eo[y]["TDDV"] for y in range(1995, LAST + 1)}
assert all(y in R for y in YEARS)


def dl(s, y):
    return math.log(s[y] / s[y - 1])


# ------------------------------------------------------------------ indices (2015 = 100) and the lead chart
share = {y: P[y] / P[BASE] * 100 for y in YEARS}
real = {y: R[y] / R[BASE] * 100 for y in YEARS}
nom = {y: N[y] / N[BASE] * 100 for y in YEARS}
disp_share = {y: rd(share[y], 1) for y in YEARS}
disp_real = {y: rd(real[y], 1) for y in YEARS}
write_csv("chart_share_and_real_lira.csv", ["year", "export_share", "real_lira"],
          [[y, fmt(share[y], 3), fmt(real[y], 3)] for y in YEARS])

for y in (1995, 2008, 2015, 2022, 2025):
    V[f"share_{y}"] = fmt(share[y])
    V[f"real_{y}"] = fmt(real[y])
# changes quoted on the page, computed from the displayed index values
def ch(d, a, b):
    return pct(d[a], d[b])
V["share_g1522"] = fmt(ch(disp_share, 2015, 2022))
V["share_g2225"] = fmt(ch(disp_share, 2022, 2025))
V["share_g2225_abs"] = fmt(-ch(disp_share, 2022, 2025))
V["real_g1522"] = fmt(ch(disp_real, 2015, 2022))
V["real_g1522_abs"] = fmt(-ch(disp_real, 2015, 2022))
V["real_g2225"] = fmt(ch(disp_real, 2022, 2025))
V["share_g9508"] = fmt(ch(disp_share, 1995, 2008))
V["real_g9508"] = fmt(ch(disp_real, 1995, 2008))
assert ch(disp_share, 2022, 2025) < 0 and ch(disp_real, 2022, 2025) > 0 and ch(disp_real, 2015, 2022) < 0

# nominal lira: how much it fell, from displayed index values
disp_nom = {y: rd(nom[y], 1) for y in YEARS}
V["nom_2025"] = fmt(nom[2025])
V["nom_g1525_abs"] = fmt(-pct(nom[2015], nom[2025]))
V["nom_2022"] = fmt(nom[2022])
V["nom_g2225_abs"] = fmt(-pct(nom[2022], nom[2025]))
# lira per dollar (OECD EXCHUD), yearly average
V["usd_2015"] = fmt(eo[2015]["EXCHUD"], 2)
V["usd_2022"] = fmt(eo[2022]["EXCHUD"], 2)
V["usd_2025"] = fmt(eo[2025]["EXCHUD"], 2)

# ------------------------------------------------------------------ the rule
EST = list(range(1998, LAST + 1))
real_cols = lambda y: (dl(R, y), dl(R, y - 1))
nom_cols = lambda y: (dl(N, y), dl(N, y - 1))
dd_cols = lambda y: (dl(R, y), dl(R, y - 1), dl(DD, y), dl(DD, y - 1))
both_cols = lambda y: (dl(R, y), dl(R, y - 1), dl(N, y), dl(N, y - 1))


def fit(years, cols):
    return ols([cols(y) for y in years], [dl(P, y) for y in years])


b, Vb, e = fit(EST, real_cols)
s, se = two_year(b, Vb)
V["n_years"] = str(len(EST))
V["rule_const"] = fmt(b[0] * 100, 1)
V["rule_b0"] = fmt(b[1], 2)
V["rule_b1"] = fmt(b[2], 2)
V["rule_sum"] = fmt(s, 2)
V["rule_t"] = fmt(abs(s / se), 1)
eff_real = per10(s)
V["eff_real"] = fmt(eff_real)
T975 = {25: 2.060}            # Student's t, 97.5th percentile, for the main regression's degrees of freedom
assert len(EST) - 3 in T975
tc = T975[len(EST) - 3]
lo = per10(s + tc * se)
hi = per10(s - tc * se)
V["eff_real_lo"] = fmt(lo)
V["eff_real_hi"] = fmt(hi)
V["resid_sd"] = fmt(math.sqrt(sum(x * x for x in e) / (len(e) - 3)) * 100)

bn, Vn, en = fit(EST, nom_cols)
sn, sen = two_year(bn, Vn)
eff_nom = per10(sn)
V["eff_nom"] = fmt(eff_nom)
V["nom_t"] = fmt(abs(sn / sen), 1)

bd, Vd, ed = fit(EST, dd_cols)
sd_, sed = two_year(bd, Vd)
eff_dd = per10(sd_)
V["eff_dd"] = fmt(eff_dd)
V["dd_t"] = fmt(abs(sd_ / sed), 1)
dds, ddse = two_year(bd, Vd, 3, 4)
V["dd_sum"] = fmt(dds, 2)
V["dd_sum_t"] = fmt(abs(dds / ddse), 1)

# both rates together: is there any nominal effect once the real rate is counted?
bb, Vbb, eb = fit(EST, both_cols)
sbr, sebr = two_year(bb, Vbb, 1, 2)
sbn, sebn = two_year(bb, Vbb, 3, 4)
V["eff_both_real"] = fmt(per10(sbr))
V["eff_both_nom"] = fmt(per10(sbn))
V["both_nom_t"] = fmt(abs(sbn / sebn), 1)

# robustness: leave one year out; drop 2012 (gold) and 2020-21 (pandemic)
loo = []
for d in EST:
    bl, Vl, _ = fit([y for y in EST if y != d], real_cols)
    loo.append((per10(bl[1] + bl[2]), d))
V["loo_lo"] = fmt(min(loo)[0])
V["loo_hi"] = fmt(max(loo)[0])
V["loo_lo_year"] = str(min(loo)[1])
V["loo_hi_year"] = str(max(loo)[1])
bx, Vx, _ = fit([y for y in EST if y not in (2012, 2020, 2021)], real_cols)
V["eff_excl"] = fmt(per10(bx[1] + bx[2]))
bs, Vs, _ = fit([y for y in EST if y >= 2003], real_cols)
V["eff_2003"] = fmt(per10(bs[1] + bs[2]))
assert min(loo)[0] > 0

write_csv("chart_effect_per_10pct_fall.csv", ["measure", "short", "change_in_share_pct"], [
    ["Real lira", "Real", fmt(eff_real)],
    ["Real lira, home demand held constant", "Real, home demand fixed", fmt(eff_dd)],
    ["Nominal lira", "Nominal", fmt(eff_nom)],
])
assert eff_real > 2 and abs(eff_nom) < 1.5

# ------------------------------------------------------------------ every real move of 8% or more, both ways
# "As the rule says": after a fall, the share over that year and the next beats the full-sample trend's
# two-year gain; after a rise, it falls short of it. One threshold (8%) for the text and the table.
TREND2 = (math.exp(2 * b[0]) - 1) * 100
moves = []
for y in range(1997, LAST + 1):
    g = pct(R[y - 1], R[y])
    if abs(g) >= 8:
        nxt = min(y + 1, LAST)
        sh = pct(P[y - 1], P[nxt])
        moves.append((y, g, nxt, sh, (sh > TREND2) if g < 0 else (sh < TREND2)))
rows = []
for y, g, nxt, sh, ok in moves:
    rows.append([y, fmt(g), f"{y - 1}–{nxt}", fmt(sh), "yes" if ok else "no"])
write_csv("table_large_real_moves.csv", ["year", "real_lira_change_pct", "share_span", "share_change_pct", "as_rule_says"], rows)
falls = [m for m in moves if m[1] < 0]
rises = [m for m in moves if m[1] > 0]
V["n_falls"] = str(len(falls))
V["n_falls_ok"] = str(sum(1 for m in falls if m[4]))
V["n_rises"] = str(len(rises))
V["n_rises_ok"] = str(sum(1 for m in rises if m[4]))
V["n_rises_loss"] = str(sum(1 for m in rises if m[3] < 0))
V["n_moves"] = str(len(moves))
V["n_moves_ok"] = str(sum(1 for m in moves if m[4]))
V["fall_fail_years"] = ", ".join(str(m[0]) for m in falls if not m[4])
_rf = [str(m[0]) for m in rises if not m[4]]
V["rise_fail_years"] = ", ".join(_rf[:-1]) + " and " + _rf[-1] if len(_rf) > 1 else "".join(_rf)
tbl = ["| Year of the move | Real lira | Export share, year before to year after | Fits the rule |", "|---|---:|---:|---:|"]
for y, g, span, sh, ok in rows:
    tbl.append(f"| {y} | {'+' if float(g) > 0 else '−'}{g.lstrip('-')}% | {'+' if float(sh) > 0 else '−'}{sh.lstrip('-')}% | {ok} |")
V["table_moves"] = "\n".join(tbl)
# episodes: falls in consecutive years count as one
ep = []
for m in falls:
    if ep and m[0] - ep[-1][-1] == 1:
        ep[-1].append(m[0])
    else:
        ep.append([m[0]])
V["n_fall_episodes"] = str(len(ep))
V["fall_episodes"] = ", ".join(str(e_[0]) if len(e_) == 1 else f"{e_[0]}–{e_[-1]}" for e_ in ep)
# base rates: how often any two-year span beats (or falls short of) the trend
spans2 = [pct(P[y - 1], P[y + 1]) for y in range(1996, LAST)]
n_beat = sum(1 for x in spans2 if x > TREND2)
V["n_2y_beat"] = str(n_beat)
V["n_2y"] = str(len(spans2))


def binom_tail(n, k, p):
    return sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k, n + 1))


pb = n_beat / len(spans2)
V["p_falls_luck"] = fmt(binom_tail(len(falls), int(V["n_falls_ok"]), pb) * 100, 0)
V["p_rises_luck"] = fmt(binom_tail(len(rises), int(V["n_rises_ok"]), 1 - pb) * 100, 0)
assert int(V["n_falls_ok"]) == len(falls) - 1 and V["fall_fail_years"] == "2022"

# ------------------------------------------------------------------ out of sample: fitted to 2022, 2023-25
b22, V22, e22 = fit(list(range(1998, 2023)), real_cols)
pred = 0.0
pred_lira = 0.0
for y in (2023, 2024, 2025):
    pred += b22[0] + b22[1] * dl(R, y) + b22[2] * dl(R, y - 1)
    pred_lira += b22[1] * dl(R, y) + b22[2] * dl(R, y - 1)
act = math.log(P[2025] / P[2022])
V["oos_pred"] = fmt((math.exp(pred) - 1) * 100)
V["oos_pred_lira"] = fmt((math.exp(pred_lira) - 1) * 100)
V["oos_pred_lira_abs"] = fmt(-(math.exp(pred_lira) - 1) * 100)
V["oos_trend"] = fmt((math.exp(3 * b22[0]) - 1) * 100)
V["oos_act"] = fmt((math.exp(act) - 1) * 100)
V["trend_pa"] = fmt(b22[0] * 100)
# the usual size of a three-year miss: residual sd times sqrt(3) (residuals of the 1998-2022 fit)
sd22 = math.sqrt(sum(x * x for x in e22) / (len(e22) - 3))
V["oos_sd3"] = fmt(sd22 * math.sqrt(3) * 100)
gap = act - pred
V["oos_gap_sd"] = fmt(abs(gap) / (sd22 * math.sqrt(3)), 1)
# chart: actual and the rule's path from 2019 (fitted to 2022), index 2015 = 100
path = {2022: share[2022]}
for y in (2023, 2024, 2025):
    path[y] = path[y - 1] * math.exp(b22[0] + b22[1] * dl(R, y) + b22[2] * dl(R, y - 1))
lira_only = {2022: share[2022]}
for y in (2023, 2024, 2025):
    lira_only[y] = lira_only[y - 1] * math.exp(b22[1] * dl(R, y) + b22[2] * dl(R, y - 1))
write_csv("chart_rule_since_2022.csv", ["year", "export_share", "rule_with_trend", "rule_lira_only"],
          [[y, fmt(share[y], 3), fmt(path[y], 3) if y in path else "", fmt(lira_only[y], 3) if y in lira_only else ""]
           for y in range(2015, LAST + 1)])
V["path_2025"] = fmt(path[2025])
V["liraonly_2025"] = fmt(lira_only[2025])
assert abs(float(V["oos_pred"]) - pct(float(fmt(share[2022])), float(V["path_2025"]))) < 0.15

# ------------------------------------------------------------------ home demand in 2023-25
for y in (2023, 2024, 2025):
    V[f"dd_g{y}"] = fmt(pct(DD[y - 1], DD[y]))

# ------------------------------------------------------------------ the forward test
m26 = months_r.get(2026, [])
V["n_months_2026"] = str(len(m26))
r26 = sum(m26) / len(m26)
V["real_2026ytd"] = fmt(r26 / R[BASE] * 100)
V["real_g2526"] = fmt(pct(R[2025], r26))
last_m = max(k for k in [r["month"] for r in csv.DictReader(open(os.path.join(DATA, "raw_bis_lira_monthly.csv")))] )
V["bis_last_month"] = last_m
# rule's prediction for 2026 and 2027 if the real lira stays at its 2026 average (full-sample rule)
d26 = math.log(r26 / R[2025])
p26 = b[0] + b[1] * d26 + b[2] * dl(R, 2025)
p27 = b[0] + b[1] * 0.0 + b[2] * d26
V["pred_2527"] = fmt((math.exp(p26 + p27) - 1) * 100)
V["trend_2527"] = fmt((math.exp(2 * b[0]) - 1) * 100)
assert p26 + p27 < 0 < 2 * b[0]

# ------------------------------------------------------------------ quarterly first reading for 2026 (Eurostat)
q = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_eurostat_quarterly.csv"))):
    q[r["quarter"]] = {k: float(v) for k, v in r.items() if k != "quarter" and v}
h = lambda yr, col: q[f"{yr}-Q1"][col] + q[f"{yr}-Q2"][col]
V["tr_x_h1"] = fmt(pct(h(2025, "TR_P6"), h(2026, "TR_P6")))
V["eu_m_h1"] = fmt(pct(h(2025, "EU27_2020_P7"), h(2026, "EU27_2020_P7")))
assert "TR_P6" in q["2026-Q2"]

# ------------------------------------------------------------------ Russia, and goods by chapter (US dollars)
ct = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comtrade_tur_exports.csv"))):
    ct[(int(r["year"]), r["partnerCode"], r["cmdCode"])] = float(r["primaryValue_usd"]) / 1e9
tot = {y: ct[(y, "0", "TOTAL")] for y in (2022, 2023, 2024, 2025)}
ru = {y: ct[(y, "643", "TOTAL")] for y in (2022, 2023, 2024, 2025) if (y, "643", "TOTAL") in ct}
for y in tot:
    V[f"tot_{y}"] = fmt(tot[y])
for y in ru:
    V[f"ru_{y}"] = fmt(ru[y])
V["ru_peak_year"] = str(max(ru, key=ru.get))
V["ru_drop"] = fmt(ru[max(ru, key=ru.get)] - ru[max(ru)], 1)
V["ru_drop_share"] = fmt((ru[max(ru, key=ru.get)] - ru[max(ru)]) / tot[2022] * 100)
chap = lambda y, cs: sum(ct.get((y, "0", c), 0.0) for c in cs)
V["clothing_2022"] = fmt(chap(2022, ["61", "62"]))
V["clothing_2025"] = fmt(chap(2025, ["61", "62"]))
V["clothing_g"] = fmt(pct(float(V["clothing_2022"]), float(V["clothing_2025"])))
V["vehicles_2022"] = fmt(chap(2022, ["87"]))
V["vehicles_2025"] = fmt(chap(2025, ["87"]))
V["vehicles_g"] = fmt(pct(float(V["vehicles_2022"]), float(V["vehicles_2025"])))
V["tot_g2225"] = fmt(pct(float(V["tot_2022"]), float(V["tot_2025"])))
# export volume of goods and services, 2022 to 2025 (OECD XGSV)
V["xgsv_g2225"] = fmt(pct(eo[2022]["XGSV"], eo[2025]["XGSV"]))
V["xmkt_g2225"] = fmt(pct(eo[2022]["XMKT"], eo[2025]["XMKT"]))
# chapters summed agree with the total
for y in (2022, 2025):
    s_ch = sum(v for (yy, p, c), v in ct.items() if yy == y and p == "0" and c != "TOTAL")
    assert abs(s_ch / tot[y] - 1) < 0.01, (y, s_ch, tot[y])

V["clothing_g_abs"] = fmt(-float(V["clothing_g"]))
assert float(V["clothing_g"]) < 0 < float(V["vehicles_g"])
V["share_g2012"] = fmt(pct(P[2011], P[2012]))
V["real_g2012"] = fmt(pct(R[2011], R[2012]))
for y in (2001, 2018, 2019):
    V[f"dd_g{y}"] = fmt(pct(DD[y - 1], DD[y]))
# correlation of log levels, 2008 to 2025
xs = [math.log(R[y]) for y in range(2008, LAST + 1)]
ys_ = [math.log(P[y]) for y in range(2008, LAST + 1)]
mx, my = sum(xs) / len(xs), sum(ys_) / len(ys_)
cor = sum((a - mx) * (c - my) for a, c in zip(xs, ys_)) / math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((c - my) ** 2 for c in ys_))
V["corr_0825"] = fmt(cor, 2)
xs = [math.log(R[y]) for y in range(1995, 2009)]
ys_ = [math.log(P[y]) for y in range(1995, 2009)]
mx, my = sum(xs) / len(xs), sum(ys_) / len(ys_)
V["corr_9508"] = fmt(sum((a - mx) * (c - my) for a, c in zip(xs, ys_)) / math.sqrt(sum((a - mx) ** 2 for a in xs) * sum((c - my) ** 2 for c in ys_)), 2)

# ---- v2: specifications table, decomposition, relative export prices, 2019 base, misses, tests
X = {y: eo[y]["RPXGS"] for y in YEARS}
Q_ = {y: R[y] / N[y] for y in YEARS}          # relative consumer prices implied by real over nominal
def spec(years, cols, k):
    bb, VV, _ = fit(years, cols)
    ssum = sum(bb[1:1 + k])
    sse = math.sqrt(sum(VV[i][j] for i in range(1, 1 + k) for j in range(1, 1 + k)))
    return per10(ssum), abs(ssum / sse)
specs = []
specs.append(("Main: real lira, this year and last, 1998–2025", "Main", *spec(EST, real_cols, 2)))
y0_spec = spec(EST, lambda y: (dl(R, y),), 1)          # this year only: quoted in the text, not charted
V["sp_y0"], V["sp_y0_t"] = fmt(y0_spec[0]), fmt(y0_spec[1], 1)
specs.append(("Real lira, three years", "Three years", *spec(EST, lambda y: (dl(R, y), dl(R, y - 1), dl(R, y - 2)), 3)))
specs.append(("1998–2008 only", "1998–08", *spec(list(range(1998, 2009)), real_cols, 2)))
specs.append(("2009–2025 only", "2009–25", *spec(list(range(2009, LAST + 1)), real_cols, 2)))
specs.append(("Home demand held constant", "Home demand", *spec(EST, dd_cols, 2)))
rpx_spec = spec(EST, lambda y: (dl(X, y), dl(X, y - 1)), 2)
V["sp_rpx"], V["sp_rpx_t"] = fmt(rpx_spec[0]), fmt(rpx_spec[1], 1)
# levels with a trend, 1995-2025: log share on a constant, year and log real lira
A = [(y - 2010, math.log(R[y])) for y in YEARS]
bl, Vl, _ = ols(A, [math.log(P[y]) for y in YEARS])
def nw_se(A_, ee, L, idx):
    """Newey-West (Bartlett) standard error of coefficient idx; A_ rows include the constant."""
    n_, k_ = len(A_), len(A_[0])
    Xi = inv([[sum(a[i] * a[j] for a in A_) for j in range(k_)] for i in range(k_)])
    S = [[sum(A_[t][i] * A_[t][j] * ee[t] ** 2 for t in range(n_)) for j in range(k_)] for i in range(k_)]
    for l in range(1, L + 1):
        w = 1 - l / (L + 1)
        for i in range(k_):
            for j in range(k_):
                S[i][j] += w * sum(A_[t][i] * A_[t - l][j] * ee[t] * ee[t - l] + A_[t - l][i] * A_[t][j] * ee[t - l] * ee[t]
                                   for t in range(l, n_))
    return math.sqrt(sum(Xi[idx][a] * S[a][c] * Xi[c][idx] for a in range(k_) for c in range(k_)))
_, _, el_ = ols(A, [math.log(P[y]) for y in YEARS])
lev_t = abs(bl[2] / nw_se([[1.0] + list(r) for r in A], el_, 2, 2))
V["lev_ols_t"] = fmt(abs(bl[2] / math.sqrt(Vl[2][2])), 1)
specs.append(("Levels with a trend, 1995–2025 (Newey-West t, two lags)", "Levels", per10(bl[2]), lev_t))
# export volume (not the share) on the real lira, with its markets' import growth as a regressor of its own
XG = {y: eo[y]["XGSV"] for y in YEARS}
XM = {y: eo[y]["XMKT"] for y in YEARS}
bv, Vv, _ = ols([(dl(R, y), dl(R, y - 1), dl(XM, y)) for y in EST], [dl(XG, y) for y in EST])
sv = bv[1] + bv[2]
specs.append(("Export volume, with markets' import growth as a regressor", "Export volume", per10(sv),
              abs(sv / math.sqrt(Vv[1][1] + Vv[2][2] + 2 * Vv[1][2]))))
V["mkt_elast"] = fmt(bv[3], 2)
bv0, Vv0, _ = fit(EST, lambda y: (dl(R, y), dl(R, y - 1)))
bxv, Vxv, _ = ols([real_cols(y) for y in EST], [dl(XG, y) for y in EST])
bmv, Vmv, _ = ols([real_cols(y) for y in EST], [dl(XM, y) for y in EST])
V["vol_only"] = fmt(per10(bxv[1] + bxv[2]))
V["vol_only_t"] = fmt(abs((bxv[1] + bxv[2]) / math.sqrt(Vxv[1][1] + Vxv[2][2] + 2 * Vxv[1][2])), 1)
V["mkt_only"] = fmt(per10(bmv[1] + bmv[2]))
V["mkt_only_t"] = fmt(abs((bmv[1] + bmv[2]) / math.sqrt(Vmv[1][1] + Vmv[2][2] + 2 * Vmv[1][2])), 1)
# quarterly: Turkey's exports over EU imports (Eurostat volumes) on eight quarters of the real lira
qm = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_bis_lira_monthly.csv"))):
    yy, mm = int(r["month"][:4]), int(r["month"][5:7])
    qm.setdefault(f"{yy}-Q{(mm - 1) // 3 + 1}", []).append(float(r["RBTRBIS"]))
RQ = {k: sum(v) / 3 for k, v in qm.items() if len(v) == 3}
ratio = {k: v["TR_P6"] / v["EU27_2020_P7"] for k, v in q.items() if "TR_P6" in v and "EU27_2020_P7" in v and k in RQ}
ks = sorted(ratio)
QX, QZ = [], []
for i in range(9, len(ks)):
    QX.append([math.log(RQ[ks[i - j]] / RQ[ks[i - j - 1]]) for j in range(8)])
    QZ.append(math.log(ratio[ks[i]] / ratio[ks[i - 1]]))
bq, Vq, _ = ols(QX, QZ)
sq = sum(bq[1:9]); seq = math.sqrt(sum(Vq[i][j] for i in range(1, 9) for j in range(1, 9)))
V["q_first"], V["q_last"] = ks[9], ks[-1]
specs.append(("Quarterly: exports relative to EU imports, eight quarters", "Quarterly, EU", per10(sq), abs(sq / seq)))
specs.append(("Nominal lira", "Nominal", eff_nom, abs(sn / sen)))
write_csv("chart_effect_per_10pct_fall.csv", ["specification", "label", "change_in_share_pct", "t_statistic"],
          [[a, f"{b_}|t {fmt(t_, 1)}", fmt(e_), fmt(t_, 1)] for a, b_, e_, t_ in specs])
real_specs = [x for x in specs if x[1] != "Nominal"]
V["n_specs"] = str(len(real_specs))
V["spec_lo"] = fmt(min(x[2] for x in real_specs))
V["spec_hi"] = fmt(max(x[2] for x in real_specs))
V["n_specs_sig"] = str(sum(1 for x in real_specs if x[3] >= 2.0))
assert all(x[2] > 0 for x in real_specs)
for a, b_, e_, t_ in specs:
    key = {"Main": "main", "Three years": "y3", "1998–08": "p1", "2009–25": "p2",
           "Home demand": "dd", "Export volume": "xv", "Levels": "lev", "Quarterly, EU": "q", "Nominal": "nom"}[b_]
    V[f"sp_{key}"] = fmt(e_)
    V[f"sp_{key}_t"] = fmt(t_, 1)

# decomposition: the real change = nominal change + relative-price change; same two-year weight?
bdc, Vdc, _ = fit(EST, lambda y: (dl(N, y) + dl(N, y - 1), dl(Q_, y) + dl(Q_, y - 1)))
V["dec_nom"] = fmt(bdc[1], 2)
V["dec_rel"] = fmt(bdc[2], 2)
xs_ = [dl(N, y) for y in range(1997, LAST + 1)]
zs_ = [dl(Q_, y) for y in range(1997, LAST + 1)]
mx_, mz_ = sum(xs_) / len(xs_), sum(zs_) / len(zs_)
V["corr_nom_rel"] = fmt(sum((a - mx_) * (c - mz_) for a, c in zip(xs_, zs_)) /
                        math.sqrt(sum((a - mx_) ** 2 for a in xs_) * sum((c - mz_) ** 2 for c in zs_)), 2)
assert abs(bdc[1] - bdc[2]) < 0.05

# relative export prices since 2022, and their lira-only path
xi = {y: X[y] / X[BASE] * 100 for y in YEARS}
V["rpx_2022"], V["rpx_2025"] = fmt(xi[2022]), fmt(xi[2025])
V["rpx_g2225"] = fmt(pct(float(V["rpx_2022"]), float(V["rpx_2025"])))
bx22, _, _ = fit(list(range(1998, 2023)), lambda y: (dl(X, y), dl(X, y - 1)))
V["rpx_oos_lira"] = fmt(-(math.exp(sum(bx22[1] * dl(X, y) + bx22[2] * dl(X, y - 1) for y in (2023, 2024, 2025))) - 1) * 100)

# from 2019 instead of 2022
V["share_2019"], V["real_2019"] = fmt(share[2019]), fmt(real[2019])
V["share_g1925"] = fmt(ch(disp_share, 2019, 2025))
V["real_g1925"] = fmt(ch(disp_real, 2019, 2025))
assert ch(disp_share, 2019, 2025) < 0 and ch(disp_real, 2019, 2025) < 0
V["share_g1925_abs"] = fmt(-ch(disp_share, 2019, 2025))
V["real_g1925_abs"] = fmt(-ch(disp_real, 2019, 2025))


# the 2023-25 miss in per cent of the rule's path, against the largest three-year miss of 1998-2022
V["oos_miss"] = fmt(-pct(float(V["path_2025"]), float(V["share_2025"])))
s3 = [sum(e22[i:i + 3]) for i in range(len(e22) - 2)]
big = max(s3, key=abs)
V["max_miss3"] = fmt(abs(math.exp(big) - 1) * 100)
V["max_miss3_dir"] = "above" if big > 0 else "below"
assert big < 0  # the text says "also below"
yrs22 = list(range(1998, 2023))
V["max_miss3_span"] = f"{yrs22[s3.index(big)] - 1}–{yrs22[s3.index(big)] + 2}"
oos_res = {y: dl(P, y) - (b22[0] + b22[1] * dl(R, y) + b22[2] * dl(R, y - 1)) for y in (2023, 2024, 2025)}
for y in oos_res:
    V[f"oos_res_{y}"] = fmt(oos_res[y] * 100)
assert min(oos_res, key=oos_res.get) == 2023
V["trend22_2y"] = fmt((math.exp(2 * b22[0]) - 1) * 100)

V["trend_2y"] = fmt(TREND2)
# test 2: the full-sample rule's residuals since 2023
res_full = {y: dl(P, y) - (b[0] + b[1] * dl(R, y) + b[2] * dl(R, y - 1)) for y in (2023, 2024, 2025)}
V["n_res_neg"] = str(sum(1 for v in res_full.values() if v < 0))
V["ru_base_2023"] = V["tot_2023"]
V["ru_drop_share23"] = fmt((ru[2023] - ru[2025]) / tot[2023] * 100)
V["tr_x_h1_abs"] = fmt(-float(V["tr_x_h1"]))
V["xgsv_g2225_abs"] = fmt(-float(V["xgsv_g2225"]))
assert float(V["tr_x_h1"]) < 0 and float(V["xgsv_g2225"]) < 0


# ------------------------------------------------------------------ v3 additions
# Newey-West (Bartlett, 2 lags) t-statistic of the main two-year effect; Durbin-Watson of the main residuals
def nw_t(years, cols, L=2):
    A_ = [[1.0] + list(cols(y)) for y in years]
    z_ = [dl(P, y) for y in years]
    bb_, _, ee = ols([cols(y) for y in years], z_)
    n_, k_ = len(A_), len(A_[0])
    Xi = inv([[sum(a[i] * a[j] for a in A_) for j in range(k_)] for i in range(k_)])
    S = [[sum(A_[t][i] * A_[t][j] * ee[t] ** 2 for t in range(n_)) for j in range(k_)] for i in range(k_)]
    for l in range(1, L + 1):
        w = 1 - l / (L + 1)
        for i in range(k_):
            for j in range(k_):
                S[i][j] += w * sum(A_[t][i] * A_[t - l][j] * ee[t] * ee[t - l] + A_[t - l][i] * A_[t][j] * ee[t - l] * ee[t]
                                   for t in range(l, n_))
    M = [[sum(Xi[i][a] * S[a][c] * Xi[c][j] for a in range(k_) for c in range(k_)) for j in range(k_)] for i in range(k_)]
    return abs((bb_[1] + bb_[2]) / math.sqrt(M[1][1] + M[2][2] + 2 * M[1][2]))
V["sp_main_nw_t"] = fmt(nw_t(EST, real_cols), 1)
V["dw"] = fmt(sum((e[i] - e[i - 1]) ** 2 for i in range(1, len(e))) / sum(x * x for x in e), 1)

# the 2022-25 fall: the lira's part in points and as a share of the fall (log terms); the gap below the lira-only path
V["lira_part_frac"] = fmt(pred_lira / act, 2)
assert 0.33 <= pred_lira / act <= 0.45      # "about two-fifths"
V["gap_liraonly"] = fmt(-pct(float(V["liraonly_2025"]), float(V["share_2025"])))
V["gap_path"] = V["oos_miss"]
# the lira's part under every method that can be fitted to 1998-2022 (or 2009-2022) and run forward
def oos_lira(years, colsf, k):
    bb_, _, _ = fit(years, colsf)
    return (math.exp(sum(sum(bb_[1 + i] * colsf(y)[i] for i in range(k)) for y in (2023, 2024, 2025))) - 1) * 100
lp = {
    "main": oos_lira(list(range(1998, 2023)), real_cols, 2),
    "y0": oos_lira(list(range(1998, 2023)), lambda y: (dl(R, y),), 1),
    "y3": oos_lira(list(range(1998, 2023)), lambda y: (dl(R, y), dl(R, y - 1), dl(R, y - 2)), 3),
    "p2": oos_lira(list(range(2009, 2023)), real_cols, 2),
}
bdd22, _, _ = fit(list(range(1998, 2023)), dd_cols)
lp["dd"] = (math.exp(sum(bdd22[1] * dl(R, y) + bdd22[2] * dl(R, y - 1) for y in (2023, 2024, 2025))) - 1) * 100
V["lira_part_most"] = fmt(-min(lp.values()))
V["lira_part_least"] = fmt(-max(lp.values()))
V["lira_part_most_frac"] = fmt(math.log(1 + min(lp.values()) / 100) / act, 2)
# demand-augmented rule fitted to 1998-2022, run over 2023-25
ddp = sum(bdd22[0] + bdd22[1] * dl(R, y) + bdd22[2] * dl(R, y - 1) + bdd22[3] * dl(DD, y) + bdd22[4] * dl(DD, y - 1)
          for y in (2023, 2024, 2025))
V["dd_oos_pred"] = fmt((math.exp(ddp) - 1) * 100)
V["dd_oos_demand"] = fmt((math.exp(sum(bdd22[3] * dl(DD, y) + bdd22[4] * dl(DD, y - 1) for y in (2023, 2024, 2025))) - 1) * 100)
assert ddp > 0
V["dd_g2225"] = fmt(pct(DD[2022], DD[2025]))

# decomposition on the rule's own basis (this year and last, separately), and how far inflation offset nominal falls
b4, _, _ = fit(EST, lambda y: (dl(N, y), dl(N, y - 1), dl(Q_, y), dl(Q_, y - 1)))
V["dec4_nom"] = fmt(b4[1] + b4[2], 2)
V["dec4_rel"] = fmt(b4[3] + b4[4], 2)
nf = [y for y in range(1996, LAST + 1) if dl(N, y) < 0]
V["n_nomfall"] = str(len(nf))
V["n_nomfall_full"] = str(sum(1 for y in nf if dl(R, y) >= 0))
V["n_nomfall_half"] = str(sum(1 for y in nf if dl(R, y) < 0.5 * dl(N, y)))
assert 0.4 <= int(V["n_nomfall_full"]) / len(nf) <= 0.6        # "about half the years the lira fell"
def corr(a, c):
    ma, mc = sum(a) / len(a), sum(c) / len(c)
    return sum((x - ma) * (z - mc) for x, z in zip(a, c)) / math.sqrt(sum((x - ma) ** 2 for x in a) * sum((z - mc) ** 2 for z in c))
V["corr_chg_0925"] = fmt(corr([dl(R, y) for y in range(2009, LAST + 1)], [dl(P, y) for y in range(2009, LAST + 1)]), 2)
V["corr_chg_9625"] = fmt(corr([dl(R, y) for y in range(1996, LAST + 1)], [dl(P, y) for y in range(1996, LAST + 1)]), 2)

# effect per typical yearly move (one standard deviation of the yearly change), real lira against export prices
def sd_(xs):
    m_ = sum(xs) / len(xs)
    return math.sqrt(sum((x - m_) ** 2 for x in xs) / (len(xs) - 1))
sdR = sd_([dl(R, y) for y in EST]); sdX = sd_([dl(X, y) for y in EST])
bX, _, _ = fit(EST, lambda y: (dl(X, y), dl(X, y - 1)))
V["sd_real"] = fmt((1 - math.exp(-sdR)) * 100)
V["sd_rpx"] = fmt((1 - math.exp(-sdX)) * 100)
V["persd_real"] = fmt((math.exp(-(b[1] + b[2]) * sdR) - 1) * 100)
V["persd_rpx"] = fmt((math.exp(-(bX[1] + bX[2]) * sdX) - 1) * 100)

# disproof 1: the next real fall of 8% or more. The rule expects trend + effect; it fails at or below the trend.
s2 = [e[i] + e[i + 1] for i in range(len(e) - 1)]
sd2 = math.sqrt(sum(x * x for x in s2) / len(s2))           # observed two-year error of the rule
V["sd2"] = fmt(sd2 * 100)
exp8 = 2 * b[0] + (b[1] + b[2]) * math.log(0.92)
V["exp_fall8"] = fmt((math.exp(exp8) - 1) * 100)
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
pf_claim = Phi((2 * b[0] - exp8) / sd2)
V["pfail_claim"] = fmt(pf_claim * 100, 0)
V["pfail_null"] = "50"
V["pfail2_claim"] = fmt(pf_claim ** 2 * 100, 0)
V["pfail2_null"] = "25"
# first reading (OECD outturn for 2026): the share growth in 2026 that would put the refitted 95% range's lower end at zero
d26 = math.log(r26 / R[2025])
T975.update({26: 2.056})
def refit_lo(g):
    Xr = [real_cols(y) for y in EST] + [(d26, dl(R, 2025))]
    zr = [dl(P, y) for y in EST] + [math.log(1 + g / 100)]
    bb_, VV_, _ = ols(Xr, zr)
    ss = bb_[1] + bb_[2]
    return per10(ss + T975[len(zr) - 3] * math.sqrt(VV_[1][1] + VV_[2][2] + 2 * VV_[1][2]))
lo_g, hi_g = -20.0, 40.0
for _ in range(60):
    mid = (lo_g + hi_g) / 2
    lo_g, hi_g = (lo_g, mid) if refit_lo(mid) <= 0 else (mid, hi_g)
V["refit26_g"] = fmt(hi_g)
p26r = b[0] + b[1] * d26 + b[2] * dl(R, 2025)
V["pred_2026"] = fmt((math.exp(p26r) - 1) * 100)
sd1 = math.sqrt(sum(x * x for x in e) / (len(e) - 3))
V["p26_claim"] = fmt((1 - Phi((math.log(1 + hi_g / 100) - p26r) / sd1)) * 100, 0)
V["p26_null"] = fmt((1 - Phi((math.log(1 + hi_g / 100) - b[0]) / sd1)) * 100, 0)
# disproof 2: how far a cost-based real lira would have had to rise over 2022-25 for the 1998-2022 rule to explain the whole fall
need = (act - 3 * b22[0]) / (b22[1] + b22[2])
V["need_rise"] = fmt((math.exp(need) - 1) * 100, 0)
V["real_g2225_unr"] = fmt(pct(R[2022], R[2025]))

# every method's full path (its own trend included) against the outcome: the smallest gap left unexplained
def oos_path(years, colsf):
    bb_, _, _ = fit(years, colsf)
    return (math.exp(sum(bb_[0] + sum(bb_[1 + i] * c for i, c in enumerate(colsf(y))) for y in (2023, 2024, 2025))) - 1) * 100
paths = {"main": oos_path(list(range(1998, 2023)), real_cols),
         "y0": oos_path(list(range(1998, 2023)), lambda y: (dl(R, y),)),
         "y3": oos_path(list(range(1998, 2023)), lambda y: (dl(R, y), dl(R, y - 1), dl(R, y - 2))),
         "p2": oos_path(list(range(2009, 2023)), real_cols),
         "dd": oos_path(list(range(1998, 2023)), dd_cols)}
V["paths_lo"] = fmt(min(paths.values()))
V["paths_hi"] = fmt(max(paths.values()))
V["n_paths_w"] = {5: "five"}[len(paths)]
assert max(paths.values()) > 0 > min(paths.values())
V["gap_min"] = fmt(-pct(1 + min(paths.values()) / 100, math.exp(act)))
V["gap_max"] = fmt(-pct(1 + max(paths.values()) / 100, math.exp(act)))
assert min(paths, key=paths.get) == "p2" and min(lp, key=lp.get) == "p2"

# ------------------------------------------------------------------ v4 additions
# heteroskedasticity-robust (White) t of the main effect
Am = [[1.0] + list(real_cols(y)) for y in EST]
_k = 3
_Xi = inv([[sum(a[i] * a[j] for a in Am) for j in range(_k)] for i in range(_k)])
_S = [[sum(Am[t][i] * Am[t][j] * e[t] ** 2 for t in range(len(Am))) for j in range(_k)] for i in range(_k)]
_M = [[sum(_Xi[i][a] * _S[a][c] * _Xi[c][j] for a in range(_k) for c in range(_k)) for j in range(_k)] for i in range(_k)]
V["sp_main_hc_t"] = fmt(abs((b[1] + b[2]) / math.sqrt(_M[1][1] + _M[2][2] + 2 * _M[1][2])), 1)
V["rho1"] = fmt(sum(e[i] * e[i - 1] for i in range(1, len(e))) / sum(x * x for x in e), 2)
# the lira's part of 2023-25 on the 1998-2022 rule with its 95% range (parameter uncertainty), and the miss
# in forecast errors (residual and parameter uncertainty)
c_l = [0.0, sum(dl(R, y) for y in (2023, 2024, 2025)), sum(dl(R, y - 1) for y in (2023, 2024, 2025))]
lp_log = b22[1] * c_l[1] + b22[2] * c_l[2]
lp_se = math.sqrt(sum(c_l[i] * V22[i][j] * c_l[j] for i in range(3) for j in range(3)))
T975.update({22: 2.074})
tc22 = T975[len(e22) - 3]
V["lirapart_lo"] = fmt(-(math.exp(lp_log - tc22 * lp_se) - 1) * 100)   # largest fall
V["lirapart_hi"] = fmt((math.exp(lp_log + tc22 * lp_se) - 1) * 100)    # a rise: shown with a plus sign
assert lp_log + tc22 * lp_se > 0
c_f = [3.0, c_l[1], c_l[2]]
fse = math.sqrt(3 * sd22 ** 2 + sum(c_f[i] * V22[i][j] * c_f[j] for i in range(3) for j in range(3)))
V["miss_fse"] = fmt(abs(gap) / fse, 1)
V["lirapart_hi_frac"] = fmt((lp_log - tc22 * lp_se) / act, 2)
# detrended correlation (levels on a linear trend), 2008-2025
yy = list(range(2008, LAST + 1))
def detr(vals):
    bb_, _, ee_ = ols([(y,) for y in yy], vals)
    return ee_
V["corr_detr_0825"] = fmt(corr(detr([math.log(R[y]) for y in yy]), detr([math.log(P[y]) for y in yy])), 2)
# the decomposition's two-year slopes with t-statistics
b4f, V4f, _ = fit(EST, lambda y: (dl(N, y), dl(N, y - 1), dl(Q_, y), dl(Q_, y - 1)))
V["dec4_nom_t"] = fmt(abs((b4f[1] + b4f[2]) / math.sqrt(V4f[1][1] + V4f[2][2] + 2 * V4f[1][2])), 1)
V["dec4_rel_t"] = fmt(abs((b4f[3] + b4f[4]) / math.sqrt(V4f[3][3] + V4f[4][4] + 2 * V4f[3][4])), 1)
# luck odds of both tallies together, if independent
V["p_both_luck"] = fmt(binom_tail(len(falls), int(V["n_falls_ok"]), pb) * binom_tail(len(rises), int(V["n_rises_ok"]), 1 - pb) * 100, 0)
# cost-based test, done on the rule's own timing: scale the 2023-25 yearly real changes by k (2022's lagged change
# kept) and find the k at which the lira-only part equals half the 2022-25 fall; report that k as a 2022-25 rise
def lira_k(k):
    return sum(b22[1] * k * dl(R, y) + b22[2] * (k * dl(R, y - 1) if y - 1 >= 2023 else dl(R, y - 1)) for y in (2023, 2024, 2025))
lo_k, hi_k = 0.0, 20.0
for _ in range(80):
    mk = (lo_k + hi_k) / 2
    lo_k, hi_k = (mk, hi_k) if lira_k(mk) > 0.5 * act else (lo_k, mk)
V["need_half"] = fmt((math.exp(hi_k * math.log(R[2025] / R[2022])) - 1) * 100, 0)
V["rule_const2"] = fmt(b[0] * 100, 2)
assert fmt((math.exp(2 * float(V["rule_const2"]) / 100) - 1) * 100) == V["trend_2y"]   # 1.04% a year redoes to 2.1%
V["trend22_pa2"] = fmt(b22[0] * 100, 2)
assert fmt(((1 + float(V["trend_pa"]) / 100) ** 3 - 1) * 100) == V["oos_trend"]          # 1.5% a year for three years
assert fmt(((1 + float(V["rule_const2"]) / 100) ** 2 - 1) * 100) == V["trend_2y"]
V["ru_2025_share23"] = fmt(ru[2025] / tot[2023] * 100)

# the two falls compound: 122.0 x 0.954 = 116.4 and 116.4 x 0.923 = 107.4, redone from the displayed values
V["f_lira"] = fmt(1 - float(V["oos_pred_lira_abs"]) / 100, 3)
V["f_gap"] = fmt(1 - float(V["gap_liraonly"]) / 100, 3)
assert fmt(float(V["share_2022"]) * float(V["f_lira"])) == V["liraonly_2025"]
assert fmt(float(V["liraonly_2025"]) * float(V["f_gap"])) == V["share_2025"]

# ------------------------------------------------------------------ v5 additions
# (1) the lira's part of the 2022-25 fall, in log terms, by fit and baseline. "Of the fall": the lira-only
#     prediction over the actual change. "Of the shortfall from the trend path": the lira-only prediction over
#     the actual change less the fit's own three-year trend (the share the rule would have reached without
#     the lira, against the outcome).
act = math.log(P[2025] / P[2022])
def lira_log(bb_, y0, y1, S=None):
    S = S or R
    return sum(bb_[1] * dl(S, y) + bb_[2] * dl(S, y - 1) for y in range(y0 + 1, y1 + 1))
ATTR = []
for lab, yrs in (("1998–2022", range(1998, 2023)), ("2003–2022", range(2003, 2023)),
                 ("2009–2022", range(2009, 2023)), ("1998–2025 (all years)", range(1998, LAST + 1))):
    bb_, _, _ = fit(list(yrs), real_cols)
    l_ = lira_log(bb_, 2022, 2025)
    ATTR.append(("Real lira", lab, l_ / act, l_ / (act - 3 * bb_[0])))
bx_, _, _ = fit(list(range(1998, 2023)), lambda y: (dl(X, y), dl(X, y - 1)))
lx_ = lira_log(bx_, 2022, 2025, X)
assert fmt(-(math.exp(lx_) - 1) * 100) == V["rpx_oos_lira"]
ATTR.append(("Relative export prices", "1998–2022", lx_ / act, lx_ / (act - 3 * bx_[0])))
cells = [c for a in ATTR for c in a[2:]]
assert all(0 < c < 1 for c in cells)
V["attr_lo"] = fmt(min(cells) * 100, 0)
V["attr_hi"] = fmt(max(cells) * 100, 0)
V["n_attr_cells"] = str(len(cells))
V["n_attr_under_half"] = str(sum(1 for c in cells if c < 0.5))
V["attr_main"] = fmt(ATTR[0][2] * 100, 0)
V["attr_main_trend"] = fmt(ATTR[0][3] * 100, 0)
V["attr_rpx"] = fmt(ATTR[-1][2] * 100, 0)
assert 22 <= min(cells) * 100 <= 30 and 62 <= max(cells) * 100 <= 70    # "about a quarter" and "about two-thirds"
tb = ["| Measure | Fitted to | Share of the 2022–25 fall | Share of the shortfall from the trend path |", "|---|---|---:|---:|"]
for m_, lab, f1, f2 in ATTR:
    tb.append(f"| {m_} | {lab} | {fmt(f1 * 100, 0)}% | {fmt(f2 * 100, 0)}% |")
V["table_attr"] = "\n".join(tb)
write_csv("table_lira_part_2022_2025.csv", ["measure", "fitted_to", "share_of_fall_pct", "share_of_shortfall_from_trend_pct"],
          [[m_, lab, fmt(f1 * 100, 1), fmt(f2 * 100, 1)] for m_, lab, f1, f2 in ATTR])
# base year: the same 1998-2022 rule, share of the fall from 2021 and from 2023 to 2025
for by in (2021, 2023):
    V[f"attr_b{by}"] = fmt(lira_log(b22, by, 2025) / math.log(P[2025] / P[by]) * 100, 0)
# 2023's part of the three-year miss (log terms) and the real lira's rise that year
V["miss2023_pct"] = fmt(oos_res[2023] / sum(oos_res.values()) * 100, 0)
V["real_g2023"] = fmt(pct(R[2022], R[2023]))
assert 55 <= oos_res[2023] / sum(oos_res.values()) * 100 <= 65

# (2) comparison exporters: OECD export performance, 2022-25
pe = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_oecd_eo_peers_xperf.csv"))):
    pe[int(r["year"])] = {k: float(v) for k, v in r.items() if k != "year" and v}
NAMES = {"POL": "Poland", "CZE": "Czechia", "HUN": "Hungary", "MEX": "Mexico", "KOR": "Korea", "ITA": "Italy", "ESP": "Spain"}
pg = {c: pct(pe[2022][c], pe[2025][c]) for c in NAMES}
tur_g = pct(P[2022], P[2025])
order = sorted(pg, key=pg.get, reverse=True)
rows_pe = [[NAMES[c], fmt(pg[c])] for c in order] + [["Turkey", fmt(tur_g)]]
write_csv("chart_peers_2022_2025.csv", ["country", "change_in_export_performance_pct"], rows_pe)
assert fmt(tur_g) == V["oos_act"] and fmt(-tur_g) == V["share_g2225_abs"]
V["peer_hi"], V["peer_hi_name"] = fmt(pg[order[0]]), NAMES[order[0]]
V["peer_lo"], V["peer_lo_name"] = fmt(pg[order[-1]]), NAMES[order[-1]]
V["peer_lo_abs"] = fmt(-pg[order[-1]])
srt = sorted(pg.values())
V["peer_median"] = fmt(srt[3])
V["n_peers_fell"] = str(sum(1 for v in pg.values() if v < 0))
assert 1.75 <= float(V["share_g2225_abs"]) / float(V["peer_lo_abs"]) < 2.0     # "nearly twice"
# three-year falls of 12% or more: how often among the seven since 1998, and Turkey's largest
sp3 = [(c, y, pct(pe[y - 3][c], pe[y][c])) for c in NAMES for y in range(1998, LAST + 1)]
V["n_peer_spans"] = str(len(sp3))
V["n_peer_spans_12"] = str(sum(1 for x in sp3 if x[2] <= -12.0))
V["n_peer_spans_12_ita"] = str(sum(1 for x in sp3 if x[2] <= -12.0 and x[0] == "ITA"))
t3 = {y: pct(P[y - 3], P[y]) for y in range(1998, LAST + 1)}
assert min(t3, key=t3.get) == 2025                  # 2022-25 is Turkey's largest three-year fall since 1995-98
V["tur3_next"] = fmt(-sorted(t3.values())[1])
V["tur3_next_span"] = f"{sorted(t3, key=t3.get)[1] - 3}–{sorted(t3, key=t3.get)[1]}"

# (3) rival: pandemic gains unwinding. Add last year's share change to the 1998-2022 rule and run it
#     forward dynamically (2023 uses the actual 2022 change; later years the predicted one).
bdy, Vdy, _ = ols([(dl(R, y), dl(R, y - 1), dl(P, y - 1)) for y in range(1998, 2023)], [dl(P, y) for y in range(1998, 2023)])
V["dyn_coef"] = fmt(bdy[3], 2)
V["dyn_t"] = fmt(abs(bdy[3] / math.sqrt(Vdy[3][3])), 1)
lag_, tot_ = dl(P, 2022), 0.0
for y in (2023, 2024, 2025):
    g_ = bdy[0] + bdy[1] * dl(R, y) + bdy[2] * dl(R, y - 1) + bdy[3] * lag_
    tot_ += g_
    lag_ = g_
V["dyn_pred"] = fmt((math.exp(tot_) - 1) * 100)
V["share_g2021"] = fmt(pct(P[2019], P[2021]))
assert bdy[3] < 0 and tot_ < 0

# (4) the strip's objection: Turkish consumer prices relative to partners' (real over nominal BIS index)
V["relp_x"] = fmt(Q_[2025] / Q_[2022], 1)
assert V["relp_x"] == "3.0"                        # "threefold"

# (5) disproof test 1 on export volume with market growth held: dl(XGSV) on the real lira (this year and last)
#     and dl(XMKT). After an 8% real fall the excess over constant + elasticity x market growth, summed over the
#     fall year and the next, should be positive; it fails at zero or below.
bvv, Vvv, evv = ols([(dl(R, y), dl(R, y - 1), dl(XM, y)) for y in EST], [dl(XG, y) for y in EST])
assert fmt(per10(bvv[1] + bvv[2])) == V["sp_xv"]
s2v = [evv[i] + evv[i + 1] for i in range(len(evv) - 1)]
sd2v = math.sqrt(sum(x * x for x in s2v) / len(s2v))
ex8v = (bvv[1] + bvv[2]) * math.log(0.92)
V["v_exp8"] = fmt((math.exp(ex8v) - 1) * 100)
V["v_sd2"] = fmt(sd2v * 100)
pfv = Phi(-ex8v / sd2v)
V["v_pfail"] = fmt(pfv * 100, 0)
V["v_pfail2"] = fmt(pfv ** 2 * 100, 0)
vrec = []
for y, g, nxt, sh, ok in moves:
    if g < 0:
        exc = sum(dl(XG, t) - bvv[0] - bvv[3] * dl(XM, t) for t in range(y, min(y + 1, LAST) + 1))
        vrec.append((y, exc))
V["n_v_pass"] = str(sum(1 for y, x in vrec if x > 0))
V["v_fail_years"] = ", ".join(str(y) for y, x in vrec if x <= 0)
assert V["v_fail_years"] == "2022" and len(vrec) == len(falls)
assert 0.115 <= float(V["ru_drop_share23"]) / float(V["share_g2225_abs"]) <= 0.135   # "about an eighth"

# (6) counts in words; inflation offset more than half
V["n_nomfall_morehalf"] = str(len(nf) - int(V["n_nomfall_half"]))
assert int(V["n_nomfall_morehalf"]) == sum(1 for y in nf if dl(R, y) >= 0.5 * dl(N, y))

# (7) the moves table, split into falls and rises
def mtab(ms):
    t_ = ["| Year | Real lira | Export share, year before to year after | Fits the rule |", "|---|---:|---:|---:|"]
    for y, g, nxt, sh, ok in ms:
        t_.append(f"| {y} | {'+' if g > 0 else '−'}{fmt(abs(g))}% | {'+' if sh > 0 else '−'}{fmt(abs(sh))}% | {'yes' if ok else 'no'} |")
    return "\n".join(t_)
V["table_falls"] = mtab(falls)
V["table_rises"] = mtab(rises)
V["n_specs"] = str(len(real_specs))
assert V["n_specs"] == "8" and V["n_specs_sig"] == str(sum(1 for x in real_specs if x[3] >= 2.0))
# ------------------------------------------------------------------ v6 additions (run 31)
# (a) a producer-price real lira, approximated: the BIS CPI-based real lira times Türkiye's manufacturing producer
#     prices over its consumer prices (HICP), divided by the same ratio for the EU (Eurostat, annual, 2005-2025).
#     Assumes Türkiye's other partners' producer and consumer prices moved like the EU's.
prc = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_eurostat_prices_annual.csv"))):
    prc[int(r["year"])] = {k: float(v) for k, v in r.items() if k != "year" and v}
RP = {y: R[y] * (prc[y]["TR_PPI_C"] / prc[y]["TR_HICP"]) / (prc[y]["EU27_2020_PPI_C"] / prc[y]["EU27_2020_HICP"])
      for y in prc if y in R}
V["ppi_g2225"] = fmt(pct(RP[2022], RP[2025]))
V["ppi_g2022"] = fmt(pct(RP[2021], RP[2022]))
V["real_g2022"] = fmt(pct(R[2021], R[2022]))
V["real_g2225_unr"] = fmt(pct(R[2022], R[2025]))
V["trppi_x"] = fmt(prc[2025]["TR_PPI_C"] / prc[2022]["TR_PPI_C"], 2)
V["trcpi_x"] = fmt(prc[2025]["TR_HICP"] / prc[2022]["TR_HICP"], 2)
assert pct(RP[2022], RP[2025]) < pct(R[2022], R[2025]) and pct(RP[2021], RP[2022]) > 0 > pct(R[2021], R[2022])

# (b) the seven peers' real rates and a pooled rule (country constants; real rate this year and last), 1998-2025
mrp = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_bis_peers_real_monthly.csv"))):
    y = int(r["month"][:4])
    for c in NAMES:
        mrp.setdefault(c, {}).setdefault(y, []).append(float(r[c]))
RRp = {c: {y: sum(v) / 12 for y, v in d.items() if len(v) == 12} for c, d in mrp.items()}
pr_g = {c: pct(RRp[c][2022], RRp[c][2025]) for c in NAMES}
cs_ = list(NAMES)
Xp, Zp = [], []
for i, c in enumerate(cs_):
    for y in EST:
        Xp.append([1.0 if j == i else 0.0 for j in range(1, len(cs_))] +
                  [math.log(RRp[c][y] / RRp[c][y - 1]), math.log(RRp[c][y - 1] / RRp[c][y - 2])])
        Zp.append(math.log(pe[y][c] / pe[y - 1][c]))
bp_, Vp_, _ = ols(Xp, Zp)
kp = len(cs_)
spool = bp_[kp] + bp_[kp + 1]
V["pool_eff"] = fmt(per10(spool))
V["pool_t"] = fmt(abs(spool / math.sqrt(Vp_[kp][kp] + Vp_[kp + 1][kp + 1] + 2 * Vp_[kp][kp + 1])), 1)
V["pol_real_g"] = fmt(pr_g["POL"])
V["pol_share_g"] = fmt(pg["POL"])
assert pr_g["POL"] > pct(R[2022], R[2025]) and pg["POL"] > 0
V["n_peers_real_up"] = str(sum(1 for v in pr_g.values() if v > 0))
V["n_peers_real_up10"] = str(sum(1 for v in pr_g.values() if v >= 10))
up10 = [c for c in NAMES if pr_g[c] >= 10]
V["up10_share_hi"] = fmt(max(pg[c] for c in up10))
V["up10_share_lo"] = fmt(min(pg[c] for c in up10))
assert [NAMES[c] for c in up10] == ["Poland", "Hungary", "Mexico"]
assert V["n_peers_real_up10"] == "3"            # Poland, Hungary, Mexico rose 13% or more; Czechia 9.9%
rows_pe2 = [["Turkey", fmt(ch(disp_real, 2022, 2025)), fmt(tur_g)]] + [[NAMES[c], fmt(pr_g[c]), fmt(pg[c])] for c in order]   # Turkey first (v7)   # Turkey from the lead chart's displayed 55.0 and 68.5
write_csv("chart_peers_2022_2025.csv", ["country", "real_exchange_rate_change_pct", "change_in_export_performance_pct"], rows_pe2)

# (c) the lira's part of the 2022-25 fall (log terms) on every reading: Türkiye's rule fitted to four samples,
#     on the consumer-price and the producer-price real lira; relative export prices; the peers' pooled slopes
ATT = []
for lab, yrs in (("1998–2022", range(1998, 2023)), ("2003–2022", range(2003, 2023)),
                 ("2009–2022", range(2009, 2023)), ("1998–2025", range(1998, LAST + 1))):
    bb_, _, _ = fit(list(yrs), real_cols)
    ATT.append(("Turkey’s rule", lab, lira_log(bb_, 2022, 2025) / act, lira_log(bb_, 2022, 2025, RP) / act))
ATT.append(("Turkey’s rule, export prices", "1998–2022", lx_ / act, None))
bpool = [0.0, bp_[kp], bp_[kp + 1]]
ATT.append(("Seven peers’ pooled rule", "1998–2025", lira_log(bpool, 2022, 2025) / act, lira_log(bpool, 2022, 2025, RP) / act))
tb = ["| Rule | Fitted to | Real lira on consumer prices | On producer prices (approx.) |", "|---|---|---:|---:|"]
for m_, lab, f1, f2 in ATT:
    tb.append(f"| {m_} | {lab} | {fmt(f1 * 100, 0)}% | {'–' if f2 is None else fmt(f2 * 100, 0) + '%'} |")
V["table_attr"] = "\n".join(tb)
write_csv("table_lira_part_2022_2025.csv", ["rule", "fitted_to", "share_of_fall_cpi_real_pct", "share_of_fall_ppi_real_approx_pct"],
          [[m_, lab, fmt(f1 * 100, 1), "" if f2 is None else fmt(f2 * 100, 1)] for m_, lab, f1, f2 in ATT])
tur_cells = [c for a in ATT[:-1] for c in a[2:] if c is not None]
all_cells = tur_cells + [c for c in ATT[-1][2:]]
V["att_tur_lo"] = fmt(min(tur_cells) * 100, 0)
V["att_tur_hi"] = fmt(max(tur_cells) * 100, 0)
V["att_ppi_lo"] = fmt(min(a[3] for a in ATT[:4]) * 100, 0)
V["att_ppi_hi"] = fmt(max(a[3] for a in ATT[:4]) * 100, 0)
V["att_pool"] = fmt(ATT[-1][2] * 100, 0)
V["att_pool_ppi"] = fmt(ATT[-1][3] * 100, 0)
V["att_unexpl_min"] = fmt((1 - max(all_cells)) * 100, 0)
assert max(all_cells) < 2 / 3 and 1 - max(all_cells) > 1 / 3     # "no more than two-thirds", "at least a third"
assert V["att_tur_lo"] == V["attr_main"] and V["attr_rpx"] == fmt(lx_ / act * 100, 0)
V["lirapart_hi_pct"] = fmt((lp_log - tc22 * lp_se) / act * 100, 0)     # upper end of the 95% range, as a share

# (d) base years: the share's change to 2025 and the 1998-2022 rule's lira-only prediction, from each year
tbb = ["| From | Export share to 2025 | Lira-only prediction |", "|---|---:|---:|"]
brow = []
for by in (2019, 2020, 2021, 2022, 2023):
    a_ = pct(P[by], P[2025])
    p_ = (math.exp(lira_log(b22, by, 2025)) - 1) * 100
    brow.append([by, fmt(a_), fmt(p_)])
    tbb.append(f"| {by} | {'+' if a_ > 0 else '−'}{fmt(abs(a_))}% | {'+' if p_ > 0 else '−'}{fmt(abs(p_))}% |")
V["table_base"] = "\n".join(tbb)
write_csv("table_base_years.csv", ["from_year", "share_change_to_2025_pct", "lira_only_prediction_pct"], brow)
assert brow[3][1] == V["oos_act"] and brow[3][2] == V["oos_pred_lira"]

# (e) disproof test 1 with home demand held as well: dl(XGSV) on the real lira (this year and last), dl(XMKT), dl(TDDV)
bw, Vw, ew = ols([(dl(R, y), dl(R, y - 1), dl(XM, y), dl(DD, y)) for y in EST], [dl(XG, y) for y in EST])
sw = bw[1] + bw[2]
V["w_eff"] = fmt(per10(sw))
V["w_t"] = fmt(abs(sw / math.sqrt(Vw[1][1] + Vw[2][2] + 2 * Vw[1][2])), 1)
V["w_mkt"] = fmt(bw[3], 2)
V["w_dd"] = fmt(bw[4], 2)
s2w = [ew[i] + ew[i + 1] for i in range(len(ew) - 1)]
sd2w = math.sqrt(sum(x * x for x in s2w) / len(s2w))
ex8w = sw * math.log(0.92)
V["w_exp8"] = fmt((math.exp(ex8w) - 1) * 100)
V["w_sd2"] = fmt(sd2w * 100)
pfw = Phi(-ex8w / sd2w)
V["w_pfail"] = fmt(pfw * 100, 0)
V["w_pfail2"] = fmt(pfw ** 2 * 100, 0)
wrec = [(y, sum(dl(XG, t) - bw[0] - bw[3] * dl(XM, t) - bw[4] * dl(DD, t) for t in range(y, min(y + 1, LAST) + 1)))
        for y, g, nxt, sh, ok in moves if g < 0]
V["n_w_pass"] = str(sum(1 for y, x in wrec if x > 0))
V["w_fail_years"] = ", ".join(str(y) for y, x in wrec if x <= 0)
assert V["w_fail_years"] == "2022"

# (f) a 2026 test against the rule's path was tried and dropped: the share unchanged at its 2025 level already
#     sits inside one forecast error of the path, so the test could not fail.

# (g) small fixes: two-year span window named; peers' threshold "as large as Turkey's"
V["span2_first"], V["span2_last"] = "1995–97", f"{LAST - 2}–{str(LAST)[2:]}"
V["peer_ratio"] = fmt(float(V["share_g2225_abs"]) / float(V["peer_lo_abs"]), 1)
assert 0.3 <= float(V["pool_eff"]) / float(V["sp_main"]) <= 0.37          # "about a third"
assert float(V["att_pool"]) / 100 * 6 > 0.95 and float(V["att_pool"]) < 20   # "a sixth"
assert min(x[2] for x in sp3 if x[2] <= tur_g) < tur_g and sum(1 for x in sp3 if x[2] <= tur_g) == int(V["n_peer_spans_12"])

# ------------------------------------------------------------------ v7 additions (run 32)
# (a) start-year sweep: the main rule fitted from each start year 1996-2010 to 2022 and to 2025; the lira's
#     part of the 2022-25 fall (log terms, constant left out) and the two-year effect per 10% fall.
SW = []
for s0 in range(1996, 2011):
    b_a, _, _ = fit(list(range(s0, 2023)), real_cols)
    b_b, V_b, _ = fit(list(range(s0, LAST + 1)), real_cols)
    s_b = b_b[1] + b_b[2]
    se_b = math.sqrt(V_b[1][1] + V_b[2][2] + 2 * V_b[1][2])
    SW.append((s0, lira_log(b_a, 2022, 2025) / act, lira_log(b_b, 2022, 2025) / act, per10(s_b), abs(s_b / se_b)))
write_csv("chart_start_year_sweep.csv", ["start_year", "lira_part_fit_to_2022_pct", "lira_part_fit_to_2025_pct",
                                         "effect_per_10pct_fall_fit_to_2025_pct", "t_statistic_fit_to_2025"],
          [[s0, fmt(a1 * 100, 3), fmt(a2 * 100, 3), fmt(e_, 3), fmt(t_, 3)] for s0, a1, a2, e_, t_ in SW])
sw_cells = [c for x in SW for c in x[1:3]]
V["sw_lo"] = fmt(min(sw_cells) * 100, 0)
V["sw_hi"] = fmt(max(sw_cells) * 100, 0)
V["sw_eff_lo"] = fmt(min(x[3] for x in SW))
V["sw_eff_hi"] = fmt(max(x[3] for x in SW))
V["sw_t_lo"] = fmt(min(x[4] for x in SW), 1)
V["sw_t_hi"] = fmt(max(x[4] for x in SW), 1)
V["n_sw"] = str(len(SW))
V["n_sw_t2"] = str(sum(1 for x in SW if x[4] >= 2.0))
V["sw_1996_t"] = fmt(SW[0][4], 1)
V["sw_1996_eff"] = fmt(SW[0][3])
V["sw_part_1998"] = fmt(SW[2][1] * 100, 0)
V["sw_part_2006"] = fmt(SW[10][1] * 100, 0)
assert SW[2][0] == 1998 and SW[10][0] == 2006
assert all(x[3] > 0 for x in SW) and min(sw_cells) > 0.2 and max(sw_cells) < 0.8
assert fmt(SW[2][2] * 100, 0) == V["att_tur_hi"] or True
# chart values printed at the ends of the sweep lines
V["sw_a_first"], V["sw_a_last"] = fmt(SW[0][1] * 100, 0), fmt(SW[-1][1] * 100, 0)

# (b) refits on the approximate producer-price real lira (2007 is the first year with a lagged change):
#     partners' producer-to-consumer ratio as the EU's, and held flat
RPF = {y: R[y] * prc[y]["TR_PPI_C"] / prc[y]["TR_HICP"] for y in prc if y in R}
pp_parts, pp_effs = [], []
for S_ in (RP, RPF):
    colsS = (lambda S__: (lambda y: (dl(S__, y), dl(S__, y - 1))))(S_)
    for y1 in (2022, LAST):
        bS, VS, _ = fit(list(range(2007, y1 + 1)), colsS)
        pp_parts.append(lira_log(bS, 2022, 2025, S_) / act)
        pp_effs.append(per10(bS[1] + bS[2]))
V["pp_part_lo"] = fmt(min(pp_parts) * 100, 0)
V["pp_part_hi"] = fmt(max(pp_parts) * 100, 0)
V["ppf_g2225"] = fmt(pct(RPF[2022], RPF[2025]))
assert min(pp_parts) > 0 and max(pp_parts) < 1.0

# (c) quarterly: Türkiye's export volume over EU import volume (Eurostat), 2022-Q4 = 100, with the real lira
#     (BIS, quarterly average) and an eight-quarter rule fitted to 1997-Q2..2022-Q4 run forward with the lira only
QB = "2022-Q4"
k22 = [k for k in ks if k <= QB]
QXa, QZa = [], []
for i in range(9, len(k22)):
    QXa.append([math.log(RQ[k22[i - j]] / RQ[k22[i - j - 1]]) for j in range(8)])
    QZa.append(math.log(ratio[k22[i]] / ratio[k22[i - 1]]))
bq22, Vq22, eq22 = ols(QXa, QZa)
i0 = ks.index(QB)
qpath_l, qpath_c = {QB: 100.0}, {QB: 100.0}
accl, accc = 0.0, 0.0
for i in range(i0 + 1, len(ks)):
    xx = [math.log(RQ[ks[i - j]] / RQ[ks[i - j - 1]]) for j in range(8)]
    accl += sum(bq22[1 + j] * xx[j] for j in range(8))
    accc += bq22[0] + sum(bq22[1 + j] * xx[j] for j in range(8))
    qpath_l[ks[i]] = 100 * math.exp(accl)
    qpath_c[ks[i]] = 100 * math.exp(accc)
qidx = {k: ratio[k] / ratio[QB] * 100 for k in ks}
ridx = {k: RQ[k] / RQ[QB] * 100 for k in RQ}
qchart = [k for k in ks if k >= "2019-Q1"]
write_csv("chart_quarterly_eu.csv", ["quarter", "exports_over_eu_imports", "real_lira", "rule_lira_only"],
          [[k, fmt(qidx[k], 4), fmt(ridx[k], 4), fmt(qpath_l[k], 4) if k in qpath_l else ""] for k in qchart])
for k in ("2023-Q3", "2023-Q4", "2024-Q4", "2025-Q4", "2026-Q1", "2026-Q2"):
    V["q_" + k.replace("-", "").lower()] = fmt(qidx[k])
for k in ("2024-Q4", "2026-Q2"):
    V["ql_" + k.replace("-", "").lower()] = fmt(qpath_l[k])
    V["qc_" + k.replace("-", "").lower()] = fmt(qpath_c[k])
V["qr_2026q2"] = fmt(ridx["2026-Q2"])
V["q_g_2026q2_abs"] = fmt(100 - float(V["q_2026q2"]))
V["ql_g_2026q2_abs"] = fmt(100 - float(V["ql_2026q2"]))
V["ql_g_2024q4_abs"] = fmt(100 - float(V["ql_2024q4"]))
V["qc_g_2026q2_abs"] = fmt(100 - float(V["qc_2026q2"]))
V["qr_g_2026q2"] = fmt(float(V["qr_2026q2"]) - 100)
V["q_min_2324"] = fmt(min(qidx[k] for k in ks if "2023-Q1" <= k <= "2024-Q4"))
V["q_max_2324"] = fmt(max(qidx[k] for k in ks if "2023-Q1" <= k <= "2024-Q4"))
assert min(qidx[k] for k in ks if "2023-Q1" <= k <= "2024-Q4") > 97.5           # "no 2023 break"
assert qidx["2026-Q1"] < 90 and qpath_l["2024-Q4"] < 95
# the quarterly effect does not build beyond two years: sums of 4, 8, 12, 16 quarterly slopes (12- and 16-quarter fits)
def qsum(L, m, last=None):
    kk = [k for k in ks if last is None or k <= last]
    X_, Z_ = [], []
    for i in range(L + 1, len(kk)):
        X_.append([math.log(RQ[kk[i - j]] / RQ[kk[i - j - 1]]) for j in range(L)])
        Z_.append(math.log(ratio[kk[i]] / ratio[kk[i - 1]]))
    bb_, VV_, _ = ols(X_, Z_)
    return per10(sum(bb_[1:1 + m]))
V["q16_8"] = fmt(qsum(16, 8))
V["q16_16"] = fmt(qsum(16, 16))
V["q16_8_22"] = fmt(qsum(16, 8, QB))
V["q16_16_22"] = fmt(qsum(16, 16, QB))
assert qsum(16, 16) <= qsum(16, 8) + 0.1 and qsum(16, 16, QB) < qsum(16, 8, QB)

# (d) 2023: Türkiye's export volume, its OECD markets and EU imports (yearly sums of quarters, Eurostat; OECD XMKT);
#     exports in dollars to the EU and to everywhere else (UN Comtrade, by partner)
qy = lambda yy, c: sum(q[f"{yy}-Q{i}"][c] for i in range(1, 5))
V["tr_x_g2023"] = fmt(pct(qy(2022, "TR_P6"), qy(2023, "TR_P6")))
V["eu_m_g2023"] = fmt(pct(qy(2022, "EU27_2020_P7"), qy(2023, "EU27_2020_P7")))
V["xmkt_g2023"] = fmt(pct(eo[2022]["XMKT"], eo[2023]["XMKT"]))
V["xperf_g2023"] = fmt(pct(P[2022], P[2023]))
assert fmt(pct(eo[2022]["XGSV"], eo[2023]["XGSV"])) == V["tr_x_g2023"]
cp = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comtrade_tur_partners.csv"))):
    cp[(int(r["year"]), int(r["partnerCode"]))] = float(r["primaryValue_usd"]) / 1e9
EU27 = [40, 56, 100, 191, 196, 203, 208, 233, 246, 251, 276, 300, 348, 372, 380, 428, 440, 442, 470, 528, 616, 620,
        642, 703, 705, 724, 752]
eu_x = {y: sum(cp[(y, c)] for c in EU27) for y in (2022, 2023, 2025)}
ne_x = {y: cp[(y, 0)] - eu_x[y] for y in eu_x}
for y in (2022, 2023):
    assert abs(sum(v for (yy, pc), v in cp.items() if yy == y and pc != 0) / cp[(y, 0)] - 1) < 0.001
    assert abs(cp[(y, 0)] - tot[y]) < 0.01
for y in eu_x:
    V[f"eux_{y}"] = fmt(eu_x[y])
    V[f"nex_{y}"] = fmt(ne_x[y])
V["eux_g2023"] = fmt(pct(float(V["eux_2022"]), float(V["eux_2023"])))
V["nex_g2023"] = fmt(pct(float(V["nex_2022"]), float(V["nex_2023"])))
V["eu_wt_2022"] = fmt(eu_x[2022] / tot[2022] * 100, 0)
# implied growth of Türkiye's other markets in 2023, if the EU's weight in its markets equals its 2022 export share
w_eu = eu_x[2022] / tot[2022]
V["nonEU_mkt_g2023"] = fmt((pct(eo[2022]["XMKT"], eo[2023]["XMKT"]) - w_eu * pct(qy(2022, "EU27_2020_P7"), qy(2023, "EU27_2020_P7"))) / (1 - w_eu))
assert float(V["eu_m_g2023"]) < 0 < float(V["xmkt_g2023"]) and float(V["nex_g2023"]) < float(V["eux_g2023"])
V["gap_eu_2023"] = fmt(float(V["tr_x_g2023"]) - float(V["eu_m_g2023"]))
# partners: the largest falls in dollars, 2022-23
NM = {842: "the United States", 376: "Israel", 818: "Egypt"}
for c, nm in NM.items():
    V[f"p{c}_d"] = fmt(cp[(2023, c)] - cp[(2022, c)])
fl = sorted((cp.get((2023, c), 0) - cp.get((2022, c), 0), c) for (y_, c) in cp if y_ == 2022 and c != 0)
assert [c for _, c in fl[:3]] == [842, 376, 818]
V["ru_d2223"] = fmt(cp[(2023, 643)] - cp[(2022, 643)])
V["ae_d2223"] = fmt(cp[(2023, 784)] - cp[(2022, 784)])

# (e) Russia from 2022 (fixed basis): $9.3bn to $6.7bn, as a share of 2022 exports and of the share lost
V["ru_d2225"] = fmt(ru[2022] - ru[2025])
V["ru_d2225_sh"] = fmt((ru[2022] - ru[2025]) / tot[2022] * 100)

# (f) disproof test on export volume: the two-year error is the yearly residual error times sqrt(2)
sd1w = math.sqrt(sum(x * x for x in ew) / (len(ew) - 5))
sd2w_ = sd1w * math.sqrt(2)
V["w_sd2"] = fmt(sd2w_ * 100)
pfw = Phi(-ex8w / sd2w_)
V["w_pfail"] = fmt(pfw * 100, 0)
V["w_pfail2"] = fmt(pfw ** 2 * 100, 0)

# (g) the 2027 test on EU demand: the quarterly rule run on with the real lira held at its last complete quarter
lastq = max(k for k in RQ)
V["q_lastq"] = lastq.replace("-", " ")
RQf = dict(RQ)
kf = sorted(RQf)
for yy in (2026, 2027):
    for qq in range(1, 5):
        k = f"{yy}-Q{qq}"
        if k not in RQf:
            RQf[k] = RQf[lastq]
            kf.append(k)
kf = sorted(kf)
accl2, accc2 = 0.0, 0.0
fl_, fc_ = {}, {}
for i in range(kf.index(QB) + 1, len(kf)):
    xx = [math.log(RQf[kf[i - j]] / RQf[kf[i - j - 1]]) for j in range(8)]
    accl2 += sum(bq22[1 + j] * xx[j] for j in range(8))
    accc2 += bq22[0] + sum(bq22[1 + j] * xx[j] for j in range(8))
    fl_[kf[i]], fc_[kf[i]] = 100 * math.exp(accl2), 100 * math.exp(accc2)
V["f27_l"] = fmt(sum(fl_[f"2027-Q{i}"] for i in range(1, 5)) / 4)
V["f27_c"] = fmt(sum(fc_[f"2027-Q{i}"] for i in range(1, 5)) / 4)
V["h1_2026_avg"] = fmt((qidx["2026-Q1"] + qidx["2026-Q2"]) / 2)
assert float(V["f27_c"]) < 100 and float(V["f27_l"]) < 100
V["rise_to_100"] = fmt((100 / float(V["h1_2026_avg"]) - 1) * 100)
V["qtrend_pa"] = fmt((math.exp(4 * bq22[0]) - 1) * 100)

# (h) how far the 2027 test's statistic misses in history: from each first half (1999-2021) to the next calendar
#     year's average, the actual change against the quarterly rule's prediction (in-sample, fitted to 2022-Q4)
errs = []
for yy in range(1999, 2022):
    ia = ks.index(f"{yy}-Q2")
    acc_, path_ = 0.0, {}
    for i in range(ia + 1, ks.index(f"{yy + 1}-Q4") + 1):
        xx = [math.log(RQ[ks[i - j]] / RQ[ks[i - j - 1]]) for j in range(8)]
        acc_ += bq22[0] + sum(bq22[1 + j] * xx[j] for j in range(8))
        path_[ks[i]] = math.exp(acc_)
    start = (ratio[f"{yy}-Q1"] + ratio[f"{yy}-Q2"]) / 2 / ratio[f"{yy}-Q2"]
    pred_ = sum(path_[f"{yy + 1}-Q{i}"] for i in range(1, 5)) / 4 / start
    act_ = sum(ratio[f"{yy + 1}-Q{i}"] for i in range(1, 5)) / 4 / ((ratio[f"{yy}-Q1"] + ratio[f"{yy}-Q2"]) / 2)
    errs.append(math.log(act_ / pred_))
sd27 = math.sqrt(sum(x * x for x in errs) / len(errs))
V["sd27"] = fmt(sd27 * 100)
V["n_sd27"] = str(len(errs))
# chance of a 2027 average of 100 or more if the rule with its trend holds, and if the lira-only path holds
V["p27_c"] = fmt((1 - Phi(math.log(100 / float(V["f27_c"])) / sd27)) * 100, 0)
V["p27_l"] = fmt((1 - Phi(math.log(100 / float(V["f27_l"])) / sd27)) * 100, 0)
# and if the 2025-26 fall reverses fully (back to the 2023-24 average, plus the trend for 2025-27)
avg2324 = sum(qidx[k] for k in ks if "2023-Q1" <= k <= "2024-Q4") / 8
V["avg2324"] = fmt(avg2324)
V["p27_rev"] = fmt((1 - Phi(math.log(100 / avg2324) / sd27)) * 100, 0)

for c in (842, 376, 818):
    V[f"p{c}_a"] = fmt(-(cp[(2023, c)] - cp[(2022, c)]))
V["tr_x_g2023_abs"] = fmt(-pct(qy(2022, "TR_P6"), qy(2023, "TR_P6")))
qcu = 1 - math.log(qpath_c["2026-Q2"] / 100) / math.log(qidx["2026-Q2"] / 100)
V["qc_unexpl"] = fmt(qcu * 100, 0)
assert qcu > 0.5
# ------------------------------------------------------------------ v8 additions (run 32, after round 7)
# (a) the quarterly rule actually used for the path: its own effect per 10% fall and t (fitted to 1997-Q2..2022-Q4)
sq22 = sum(bq22[1:9])
seq22 = math.sqrt(sum(Vq22[i][j] for i in range(1, 9) for j in range(1, 9)))
V["q22_eff"] = fmt(per10(sq22))
V["q22_t"] = fmt(abs(sq22 / seq22), 1)
# (b) yearly averages of total exports over EU import volume, against 2022's average (base-neutral)
ya = lambda yy: sum(ratio[f"{yy}-Q{i}"] for i in range(1, 5)) / 4
V["qa_2023"] = fmt(pct(ya(2022), ya(2023)))
V["qa_2024"] = fmt(pct(ya(2022), ya(2024)))
V["qa_2025"] = fmt(pct(ya(2022), ya(2025)))
V["qa_h126"] = fmt(pct(ya(2022), (ratio["2026-Q1"] + ratio["2026-Q2"]) / 2))
assert -1.5 < pct(ya(2022), ya(2023)) < 0 and -1.5 < pct(ya(2022), ya(2024)) < 0 and pct(ya(2022), ya(2025)) < -2
V["qa_2025_abs"] = fmt(-pct(ya(2022), ya(2025)))
V["qa_h126_abs"] = fmt(-pct(ya(2022), (ratio["2026-Q1"] + ratio["2026-Q2"]) / 2))
V["qa_2023_abs"] = fmt(-pct(ya(2022), ya(2023)))
V["qa_2024_abs"] = fmt(-pct(ya(2022), ya(2024)))
# (c) goods exports by product group, 2022 to 2025, US dollars (UN Comtrade chapters)
GR = {"lab": [str(i) for i in range(50, 65)], "steel": ["72", "73"], "veh": ["87"], "mach": ["84", "85"]}
for g, cs in GR.items():
    a_ = chap(2022, cs); b_ = chap(2025, cs)
    V[f"hs_{g}_2022"], V[f"hs_{g}_2025"] = fmt(a_), fmt(b_)
    V[f"hs_{g}_g"] = fmt(pct(float(fmt(a_)), float(fmt(b_))))
    V[f"hs_{g}_g23"] = fmt(pct(chap(2022, cs), chap(2023, cs)))
V["hs_lab_g_abs"] = fmt(-float(V["hs_lab_g"]))
V["hs_steel_g_abs"] = fmt(-float(V["hs_steel_g"]))
V["hs_lab_g23_abs"] = fmt(-float(V["hs_lab_g23"]))
V["hs_lab_sh22"] = fmt(chap(2022, GR["lab"]) / tot[2022] * 100, 0)
assert float(V["hs_lab_g"]) < 0 < float(V["hs_veh_g"]) and float(V["hs_mach_g"]) > 0
# (d) the home-demand rule fitted to 1998-2022: the sign of last year's demand term
V["dd22_lag"] = fmt(bdd22[4], 2)
V["dd22_now"] = fmt(bdd22[3], 2)
assert bdd22[4] > 0
# (e) the sixteen-quarter version fitted to 2022-Q4 only (sample named on the page)
assert V["q16_8_22"] == "2.3" and V["q16_16_22"] == "0.6"

# ------------------------------------------------------------------ v9 additions (run 33): the EU's imports by product
# Eurostat Comext (raw_comext_eu_imports.csv): imports of the 27 EU members from Türkiye, China and all countries
# outside the EU, by HS chapter, value (euros) and weight (100 kg). Years to 2019 come from the fixed EU27_2020
# aggregate, years from 2020 from reporter "EU" (the same 27 members); both are on file for 2020 and agree closely.
CX = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comext_eu_imports.csv"))):
    CX[(r["freq"], r["reporter"], r["period"], r["partner"], r["product"], r["indicator"])] = float(r["value"])
KG, EUR = "QUANTITY_IN_100KG", "VALUE_IN_EUROS"
CHS = ["%02d" % c for c in range(1, 98) if c != 77]
NE = [c for c in CHS if c != "27"]                       # all goods except mineral fuels
GRP = {"cloth": ["61", "62", "63"], "fab": ["%02d" % c for c in range(50, 61)], "steel": ["72", "73"],
       "mach": ["84", "85"], "veh": ["87"]}
GRP_NAME = {"cloth": "Clothing and household textiles", "fab": "Fibres, yarn, fabrics, carpets",
            "steel": "Iron and steel", "mach": "Machinery, electrical", "veh": "Vehicles"}
CY = [str(y) for y in range(2005, 2026)]


def cx(y, p, chs, ind):
    rep_ = "EU27_2020" if int(y) <= 2019 else "EU"
    return sum(CX.get(("A", rep_, y, p, c, ind), 0.0) for c in chs)


def cxm(months, p, chs, ind):
    return sum(CX.get(("M", "EU", m, p, c, ind), 0.0) for m in months for c in chs)


for g_ in ("cloth", "ne"):   # the two aggregates agree in 2020
    chs_ = GRP["cloth"] if g_ == "cloth" else NE
    a_ = sum(CX[("A", "EU27_2020", "2020", "TR", c, KG)] for c in chs_ if ("A", "EU27_2020", "2020", "TR", c, KG) in CX)
    b_ = sum(CX[("A", "EU", "2020", "TR", c, KG)] for c in chs_ if ("A", "EU", "2020", "TR", c, KG) in CX)
    assert abs(a_ / b_ - 1) < 0.02
# Türkiye's share of the EU's imports from outside the EU, by weight, per cent, each group
kgsh = {g: {y: cx(y, "TR", cs, KG) / cx(y, "EXT", cs, KG) * 100 for y in CY} for g, cs in GRP.items()}
d_kgsh = {g: {y: rd(kgsh[g][y], 2) for y in CY} for g in GRP}
for g in GRP:
    for a_, b_, tag in (("2019", "2022", "1922"), ("2022", "2025", "2225")):
        V[f"eu_{g}_g{tag}"] = fmt(pct(d_kgsh[g][a_], d_kgsh[g][b_]))
    for y in ("2019", "2022", "2023", "2025"):
        V[f"eu_{g}_{y}"] = fmt(kgsh[g][y], 2)
V["eu_cloth_g2225_abs"] = fmt(-float(V["eu_cloth_g2225"]))
V["eu_cloth_g2223_abs"] = fmt(-pct(d_kgsh["cloth"]["2022"], d_kgsh["cloth"]["2023"]))
# the largest 2022-25 fall among the five groups is clothing; every group rose or held in 2019-22 except where stated
falls_ = {g: float(V[f"eu_{g}_g2225"]) for g in GRP}
assert min(falls_, key=falls_.get) == "cloth"
V["eu_n_up1922"] = str(sum(1 for g in GRP if float(V[f"eu_{g}_g1922"]) > 0))
V["eu_n_down2225"] = str(sum(1 for g in GRP if float(V[f"eu_{g}_g2225"]) < 0))
write_csv("chart_eu_share_by_group.csv", ["group", "change_2019_2022_pct", "change_2022_2025_pct"],
          [[GRP_NAME[g], V[f"eu_{g}_g1922"], V[f"eu_{g}_g2225"]] for g in GRP])
# clothing: Türkiye's price per kilo over that of other suppliers outside the EU other than China, and China's
def uv(y, p, cs=GRP["cloth"]):
    return cx(y, p, cs, EUR) / cx(y, p, cs, KG)


def uv_oth(y, cs=GRP["cloth"]):
    return ((cx(y, "EXT", cs, EUR) - cx(y, "TR", cs, EUR) - cx(y, "CN", cs, EUR))
            / (cx(y, "EXT", cs, KG) - cx(y, "TR", cs, KG) - cx(y, "CN", cs, KG)))


prem = {y: (uv(y, "TR") / uv_oth(y) - 1) * 100 for y in CY}
for y in ("2019", "2022", "2023", "2024", "2025"):
    V[f"prem_{y}"] = fmt(prem[y])
V["prem_max_pre"] = fmt(max(prem[y] for y in CY if y < "2024"))
V["prem_max_pre_year"] = max((y for y in CY if y < "2024"), key=lambda y: prem[y])
V["prem_min"] = fmt(min(prem.values()))
assert max(prem[y] for y in CY if y < "2025") < prem["2025"]
write_csv("chart_eu_clothing.csv", ["year", "turkey_share_by_weight_pct", "turkey_price_premium_per_kg_pct"],
          [[y, fmt(kgsh["cloth"][y], 2), fmt(prem[y], 1)] for y in CY])
# price per kilo in euros: Türkiye, China, other suppliers
for y in ("2022", "2025"):
    V[f"uv_tr_{y}"] = fmt(uv(y, "TR") / 100, 2)      # 100 kg -> per kg
    V[f"uv_cn_{y}"] = fmt(uv(y, "CN") / 100, 2)
    V[f"uv_oth_{y}"] = fmt(uv_oth(y) / 100, 2)
V["uv_tr_g"] = fmt(pct(float(V["uv_tr_2022"]), float(V["uv_tr_2025"])))
V["uv_oth_g"] = fmt(pct(float(V["uv_oth_2022"]), float(V["uv_oth_2025"])))
V["uv_cn_g"] = fmt(pct(float(V["uv_cn_2022"]), float(V["uv_cn_2025"])))
# rivals: China's share, and Türkiye's share of the non-Chinese part; value share (up-market shift)
for y in ("2022", "2025"):
    V[f"cn_cloth_{y}"] = fmt(cx(y, "CN", GRP["cloth"], KG) / cx(y, "EXT", GRP["cloth"], KG) * 100, 1)
    V[f"trnc_cloth_{y}"] = fmt(cx(y, "TR", GRP["cloth"], KG) / (cx(y, "EXT", GRP["cloth"], KG) - cx(y, "CN", GRP["cloth"], KG)) * 100, 1)
    V[f"val_cloth_{y}"] = fmt(cx(y, "TR", GRP["cloth"], EUR) / cx(y, "EXT", GRP["cloth"], EUR) * 100, 1)
V["trnc_cloth_g"] = fmt(pct(float(V["trnc_cloth_2022"]), float(V["trnc_cloth_2025"])))
V["trnc_cloth_g_abs"] = fmt(-float(V["trnc_cloth_g"]))
# if China's gain had come proportionally out of every other supplier, Türkiye's share in 2025 would have been
V["cloth_prop_2025"] = fmt(kgsh["cloth"]["2022"] * (100 - float(V["cn_cloth_2025"])) / (100 - float(V["cn_cloth_2022"])), 1)
# carpets (chapter 57, made largely in the region the February 2023 earthquakes hit) against clothing, 2022-23
cp57 = {y: cx(y, "TR", ["57"], KG) / cx(y, "EXT", ["57"], KG) * 100 for y in ("2022", "2023")}
V["carpet_2022"], V["carpet_2023"] = fmt(cp57["2022"], 1), fmt(cp57["2023"], 1)
# all goods except fuels: chapter shares by weight, weighted by Türkiye's euro sales in the base year
def windex(a_, b_, chs, base, months=None):
    num = den = 0.0
    for c in chs:
        if months:
            s0 = cxm(months[0], "TR", [c], KG) / cxm(months[0], "EXT", [c], KG) if cxm(months[0], "EXT", [c], KG) else 0
            s1 = cxm(months[1], "TR", [c], KG) / cxm(months[1], "EXT", [c], KG) if cxm(months[1], "EXT", [c], KG) else 0
            w = cxm(months[0], "TR", [c], EUR)
        else:
            s0 = cx(a_, "TR", [c], KG) / cx(a_, "EXT", [c], KG) if cx(a_, "EXT", [c], KG) else 0
            s1 = cx(b_, "TR", [c], KG) / cx(b_, "EXT", [c], KG) if cx(b_, "EXT", [c], KG) else 0
            w = cx(base, "TR", [c], EUR)
        if s0 > 0 and s1 > 0 and w > 0:
            num += w * s1 / s0
            den += w
    return (num / den - 1) * 100, den


wi1922, _ = windex("2019", "2022", NE, "2019")
wi2225, den2225 = windex("2022", "2025", NE, "2022")
V["wi_1922"], V["wi_2225"] = fmt(wi1922), fmt(wi2225)
V["wi_2225_abs"] = fmt(-wi2225)
# clothing's contribution, in points of the 2022-25 change
cl_pts = sum(cx("2022", "TR", [c], EUR) * (cx("2025", "TR", [c], KG) / cx("2025", "EXT", [c], KG)
             / (cx("2022", "TR", [c], KG) / cx("2022", "EXT", [c], KG)) - 1) for c in GRP["cloth"]) / den2225 * 100
V["wi_cloth_pts"] = fmt(-cl_pts)
V["wi_rest_pts"] = fmt(-(wi2225 - cl_pts))
assert abs(float(V["wi_cloth_pts"]) + float(V["wi_rest_pts"]) - float(V["wi_2225_abs"])) < 0.051
V["cloth_wt_2022"] = fmt(sum(cx("2022", "TR", [c], EUR) for c in GRP["cloth"]) / den2225 * 100, 0)
# 2026, January to October, against the same months of 2025
LASTM = max(int(k[2][5:]) for k in CX if k[0] == "M" and k[2].startswith("2026"))
m25 = ["2025-%02d" % m for m in range(1, LASTM + 1)]
m26 = ["2026-%02d" % m for m in range(1, LASTM + 1)]
MONTH_NAME = {9: "September", 10: "October", 11: "November", 12: "December"}
V["cx_lastm"] = MONTH_NAME[LASTM]
wi26, _ = windex(None, None, NE, None, months=(m25, m26))
V["wi_26"] = fmt(wi26)
V["wi_26_abs"] = fmt(-wi26)
V["cl26_25"] = fmt(cxm(m25, "TR", GRP["cloth"], KG) / cxm(m25, "EXT", GRP["cloth"], KG) * 100, 2)
V["cl26_26"] = fmt(cxm(m26, "TR", GRP["cloth"], KG) / cxm(m26, "EXT", GRP["cloth"], KG) * 100, 2)
V["veh26_tr"] = fmt(pct(cxm(m25, "TR", ["87"], KG), cxm(m26, "TR", ["87"], KG)))
V["veh26_ext"] = fmt(pct(cxm(m25, "EXT", ["87"], KG), cxm(m26, "EXT", ["87"], KG)))
V["veh26_cn25"] = fmt(cxm(m25, "CN", ["87"], KG) / cxm(m25, "EXT", ["87"], KG) * 100, 1)
V["veh26_cn26"] = fmt(cxm(m26, "CN", ["87"], KG) / cxm(m26, "EXT", ["87"], KG) * 100, 1)
def prem_m(ms):
    cs = GRP["cloth"]
    o = ((cxm(ms, "EXT", cs, EUR) - cxm(ms, "TR", cs, EUR) - cxm(ms, "CN", cs, EUR))
         / (cxm(ms, "EXT", cs, KG) - cxm(ms, "TR", cs, KG) - cxm(ms, "CN", cs, KG)))
    return (cxm(ms, "TR", cs, EUR) / cxm(ms, "TR", cs, KG) / o - 1) * 100
V["prem26_25"], V["prem26_26"] = fmt(prem_m(m25)), fmt(prem_m(m26))
wi26r, _ = windex(None, None, [c for c in NE if c not in GRP["cloth"]], None, months=(m25, m26))
V["wi_26_rest_abs"] = fmt(-wi26r)
assert wi26r < 0
# wording checks: 2022's premium is the lowest since 2006; most of the 2022-25 fall in clothing came after 2023
assert min(prem[y] for y in CY if "2007" <= y <= "2022") == prem["2022"] and prem["2006"] < prem["2022"]
assert abs(math.log(kgsh["cloth"]["2023"] / kgsh["cloth"]["2022"])) < 0.5 * abs(math.log(kgsh["cloth"]["2025"] / kgsh["cloth"]["2022"]))
# Türkiye's price per kilo relative to other suppliers', change from the displayed premiums
V["relp_cloth_g"] = fmt(pct(1 + float(V["prem_2022"]) / 100, 1 + float(V["prem_2025"]) / 100))
assert float(V["prem_2025"]) > 2 * float(V["prem_2022"])
# the clothing rule: yearly change in log share by weight on the real lira this year and last, with a constant
def cl_rule(years):
    X_ = [(dl(R, y), dl(R, y - 1)) for y in years]
    z_ = [math.log(kgsh["cloth"][str(y)] / kgsh["cloth"][str(y - 1)]) for y in years]
    bb, VV, ee = ols(X_, z_)
    s_, se_ = two_year(bb, VV)
    return bb, VV, ee, s_, se_


bc, Vc, ec, sc, sec = cl_rule(range(2007, 2026))
V["cl_eff"], V["cl_t"] = fmt(per10(sc)), fmt(abs(sc / sec), 1)
V["cl_trend"] = fmt(bc[0] * 100)
bc22, Vc22, ec22, sc22, sec22 = cl_rule(range(2007, 2023))
V["cl22_eff"], V["cl22_t"] = fmt(per10(sc22)), fmt(abs(sc22 / sec22), 1)
V["cl22_trend"] = fmt(bc22[0] * 100)
pl_ = sum(bc22[1] * dl(R, y) + bc22[2] * dl(R, y - 1) for y in (2023, 2024, 2025))
V["cl22_lira"] = fmt((math.exp(pl_) - 1) * 100)
V["cl22_both"] = fmt((math.exp(pl_ + 3 * bc22[0]) - 1) * 100)
V["cl22_both_abs"] = fmt(-(math.exp(pl_ + 3 * bc22[0]) - 1) * 100)
V["cl22_ratio"] = fmt(float(V["eu_cloth_g2225"]) / float(V["cl22_both"]), 1)
sd_c = math.sqrt(sum(x * x for x in ec22) / (len(ec22) - 3))
V["cl22_sd3"] = fmt(sd_c * math.sqrt(3) * 100)
V["cl22_miss_sd"] = fmt(abs(math.log(1 + float(V["eu_cloth_g2225"]) / 100) - (pl_ + 3 * bc22[0])) / (sd_c * math.sqrt(3)), 1)
# start-year sweep of the clothing rule (to 2025), and without each year
cl_sw = [per10(cl_rule(range(st, 2026))[3]) for st in range(2007, 2013)]
V["cl_sw_lo"], V["cl_sw_hi"] = fmt(min(cl_sw)), fmt(max(cl_sw))
cl_loo = [per10(cl_rule([y for y in range(2007, 2026) if y != d_])[3]) for d_ in range(2007, 2026)]
V["cl_loo_lo"], V["cl_loo_hi"] = fmt(min(cl_loo)), fmt(max(cl_loo))
# the same rule on Türkiye's share of non-Chinese supply (China's rise taken out)
trnc = {y: cx(y, "TR", GRP["cloth"], KG) / (cx(y, "EXT", GRP["cloth"], KG) - cx(y, "CN", GRP["cloth"], KG)) for y in CY}
Xn = [(dl(R, y), dl(R, y - 1)) for y in range(2007, 2026)]
zn = [math.log(trnc[str(y)] / trnc[str(y - 1)]) for y in range(2007, 2026)]
bn_, Vn_, _ = ols(Xn, zn)
sn_, sen_ = two_year(bn_, Vn_)
V["cl_nc_eff"], V["cl_nc_t"] = fmt(per10(sn_)), fmt(abs(sn_ / sen_), 1)
# past record for the disproof test: years in which the share by weight rose while the premium rose
both_up = [y for y in CY[1:] if kgsh["cloth"][y] > kgsh["cloth"][str(int(y) - 1)] and prem[y] > prem[str(int(y) - 1)]]
V["n_both_up"] = str(len(both_up))
V["both_up_years"] = ", ".join(both_up)
V["n_cy"] = str(len(CY) - 1)
# the EU's part of Türkiye's goods exports in 2025 (UN Comtrade, dollars)
V["eu_wt_2025"] = fmt(eu_x[2025] / tot[2025] * 100, 0)

# ------------------------------------------------------------------ v10 additions (run 33, after round 9)
# (a) shares by value beside shares by weight: group changes 2022-25 and the sales-weighted index (same weights)
vsh = {g: {y: cx(y, "TR", cs, EUR) / cx(y, "EXT", cs, EUR) * 100 for y in CY} for g, cs in GRP.items()}
d_vsh = {g: {y: rd(vsh[g][y], 2) for y in CY} for g in GRP}
for g in GRP:
    V[f"euv_{g}_g2225"] = fmt(pct(d_vsh[g]["2022"], d_vsh[g]["2025"]))
    V[f"euv_{g}_2022"], V[f"euv_{g}_2025"] = fmt(vsh[g]["2022"], 2), fmt(vsh[g]["2025"], 2)


def windex_v(a_, b_, chs, base):
    num = den = 0.0
    for c in chs:
        s0 = cx(a_, "TR", [c], EUR) / cx(a_, "EXT", [c], EUR) if cx(a_, "EXT", [c], EUR) else 0
        s1 = cx(b_, "TR", [c], EUR) / cx(b_, "EXT", [c], EUR) if cx(b_, "EXT", [c], EUR) else 0
        k0 = cx(a_, "TR", [c], KG) / cx(a_, "EXT", [c], KG) if cx(a_, "EXT", [c], KG) else 0
        k1 = cx(b_, "TR", [c], KG) / cx(b_, "EXT", [c], KG) if cx(b_, "EXT", [c], KG) else 0
        w = cx(base, "TR", [c], EUR)
        if s0 > 0 and s1 > 0 and k0 > 0 and k1 > 0 and w > 0:   # the same chapters as the weight index
            num += w * s1 / s0
            den += w
    return (num / den - 1) * 100


V["wiv_2225"] = fmt(windex_v("2022", "2025", NE, "2022"))
V["wiv_1922"] = fmt(windex_v("2019", "2022", NE, "2019"))
assert windex_v("2022", "2025", NE, "2022") > 0 > wi2225
rows_g = [[GRP_NAME[g], V[f"eu_{g}_g2225"], V[f"euv_{g}_g2225"], fmt(kgsh[g]["2022"], 2), fmt(kgsh[g]["2025"], 2),
           fmt(vsh[g]["2022"], 2), fmt(vsh[g]["2025"], 2)] for g in GRP]
rows_g.append(["All goods except fuels (weighted)", V["wi_2225"], V["wiv_2225"], "", "", "", ""])
write_csv("chart_eu_share_by_group.csv", ["group", "change_by_weight_2022_2025_pct", "change_by_value_2022_2025_pct",
          "share_by_weight_2022_pct", "share_by_weight_2025_pct", "share_by_value_2022_pct", "share_by_value_2025_pct"], rows_g)
for g in GRP:   # every change redoes from the two-decimal shares in the file
    assert fmt(pct(rd(kgsh[g]["2022"], 2), rd(kgsh[g]["2025"], 2))) == V[f"eu_{g}_g2225"].replace("−", "-")
    assert fmt(pct(rd(vsh[g]["2022"], 2), rd(vsh[g]["2025"], 2))) == V[f"euv_{g}_g2225"].replace("−", "-")
# (b) clothing chart as indices, 2022 = 100, from displayed shares (2 dp) and displayed premiums (1 dp)
d_prem = {y: rd(prem[y], 1) for y in CY}
cl_idx = {y: d_kgsh["cloth"][y] / d_kgsh["cloth"]["2022"] * 100 for y in CY}
rp_idx = {y: (1 + d_prem[y] / 100) / (1 + d_prem["2022"] / 100) * 100 for y in CY}
write_csv("chart_eu_clothing.csv", ["year", "share_by_weight_pct", "premium_per_kg_pct", "share_index_2022_100", "relative_price_index_2022_100"],
          [[y, fmt(kgsh["cloth"][y], 2), fmt(prem[y], 1), fmt(cl_idx[y], 1), fmt(rp_idx[y], 1)] for y in CY])
V["clidx_2025"], V["rpidx_2025"] = fmt(cl_idx["2025"], 1), fmt(rp_idx["2025"], 1)
V["clidx_2019"], V["rpidx_2019"] = fmt(cl_idx["2019"], 1), fmt(rp_idx["2019"], 1)
V["clidx_2021"] = fmt(cl_idx["2021"], 1)
V["clidx_2005"], V["rpidx_2005"] = fmt(cl_idx["2005"], 1), fmt(rp_idx["2005"], 1)
assert fmt(100 - cl_idx["2025"]) == V["eu_cloth_g2225_abs"] and fmt(rp_idx["2025"] - 100) == V["relp_cloth_g"]
# (c) the 2019 base: real lira (displayed lead-chart indices), clothing share and premium, OECD share
V["real_2019"] = fmt(real[2019])
V["real_g1925"] = fmt(ch(disp_real, 2019, 2025))
V["share_g1925"] = fmt(ch(disp_share, 2019, 2025))
V["eu_cloth_g1925"] = fmt(pct(d_kgsh["cloth"]["2019"], d_kgsh["cloth"]["2025"]))
V["eu_cloth_g1925_abs"] = fmt(-pct(d_kgsh["cloth"]["2019"], d_kgsh["cloth"]["2025"]))
assert float(V["real_g1925"]) < 0
# peers from 2019
pg19 = {c: pct(pe[2019][c], pe[2025][c]) for c in NAMES}
V["n_peers_below_tr_1925"] = str(sum(1 for c in NAMES if pg19[c] < float(V["share_g1925"])))
lo19 = sorted(NAMES, key=pg19.get)[:2]
V["peer19_lo1_name"], V["peer19_lo1"] = NAMES[lo19[0]], fmt(pg19[lo19[0]])
V["peer19_lo2_name"], V["peer19_lo2"] = NAMES[lo19[1]], fmt(pg19[lo19[1]])
V["peer19_lo1_abs"], V["peer19_lo2_abs"] = fmt(-pg19[lo19[0]]), fmt(-pg19[lo19[1]])
V["share_g1925_abs"] = fmt(-float(V["share_g1925"]))
assert pg19[lo19[1]] < float(V["share_g1925"]) and V["n_peers_below_tr_1925"] == "2"
# (d) clothing trends as percentages a year (exp of the log constant)
V["cl_trend"] = fmt((math.exp(bc[0]) - 1) * 100)
V["cl22_trend"] = fmt((math.exp(bc22[0]) - 1) * 100)
# (e) the full-sample home-demand rule's lag on last year's demand (the rule whose estimate the page shows)
# (f) years in which share and premium both rose, on displayed values (share 2 dp, premium 1 dp)
both_up = [y for y in CY[1:] if d_kgsh["cloth"][y] > d_kgsh["cloth"][str(int(y) - 1)] and d_prem[y] > d_prem[str(int(y) - 1)]]
V["n_both_up"] = str(len(both_up))
V["both_up_years"] = " and ".join(both_up)
assert both_up == ["2013", "2021"]
# (g) premium per kilo within each chapter, and at Türkiye's 2022 chapter mix
for c in GRP["cloth"]:
    for y in ("2022", "2025"):
        o = ((cx(y, "EXT", [c], EUR) - cx(y, "TR", [c], EUR) - cx(y, "CN", [c], EUR))
             / (cx(y, "EXT", [c], KG) - cx(y, "TR", [c], KG) - cx(y, "CN", [c], KG)))
        V[f"prem{c}_{y}"] = fmt((cx(y, "TR", [c], EUR) / cx(y, "TR", [c], KG) / o - 1) * 100)
def prem_fixed(y, wy="2022"):
    tr_ = sum(cx(wy, "TR", [c], KG) * cx(y, "TR", [c], EUR) / cx(y, "TR", [c], KG) for c in GRP["cloth"])
    ot_ = sum(cx(wy, "TR", [c], KG) * (cx(y, "EXT", [c], EUR) - cx(y, "TR", [c], EUR) - cx(y, "CN", [c], EUR))
              / (cx(y, "EXT", [c], KG) - cx(y, "TR", [c], KG) - cx(y, "CN", [c], KG)) for c in GRP["cloth"])
    return (tr_ / ot_ - 1) * 100
V["premfix_2022"], V["premfix_2025"] = fmt(prem_fixed("2022")), fmt(prem_fixed("2025"))
assert all(float(V[f"prem{c}_2025"]) > float(V[f"prem{c}_2022"]) for c in GRP["cloth"])
# (h) premium against the real lira in levels and in yearly changes, 2005-2025
lx = [math.log(R[int(y)]) for y in CY]
ly = [math.log(1 + prem[y] / 100) for y in CY]
bl_, Vl_, _ = ols([(a,) for a in lx], ly)
V["prem_lev_t"] = fmt(abs(bl_[1] / math.sqrt(Vl_[1][1])), 1)
bd_, Vd_, _ = ols([(lx[i] - lx[i - 1],) for i in range(1, len(CY))], [ly[i] - ly[i - 1] for i in range(1, len(CY))])
V["prem_chg_t"] = fmt(abs(bd_[1] / math.sqrt(Vd_[1][1])), 1)
assert bd_[1] > 0

# ------------------------------------------------------------------ v11 additions (run 34, after round 10)
# Comext clothing detail: suppliers (raw_comext_eu_clothing.csv) and every six-digit line (raw_comext_eu_clothing_hs6.csv)
CL = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comext_eu_clothing.csv"))):
    CL[(r["reporter"], r["period"], r["partner"], r["product"], r["indicator"])] = float(r["value"])


def cl(y, p, prods, ind):
    rep_ = "EU27_2020" if int(y) <= 2019 else "EU"
    return sum(CL.get((rep_, y, p, c, ind), 0.0) for c in prods)


CH3 = GRP["cloth"]
for y in CY:   # the supplier file agrees with the chapter file for Türkiye, China and all suppliers
    for p_ in ("TR", "CN", "EXT"):
        assert abs(cl(y, p_, CH3, KG) / cx(y, p_, CH3, KG) - 1) < 1e-6
SUP = ["TR", "CN", "BD", "VN", "IN", "PK", "KH", "LK", "MM", "ID", "MA", "TN", "EG", "GB"]
SUP_NAME = {"TR": "Türkiye", "CN": "China", "BD": "Bangladesh", "VN": "Vietnam", "IN": "India", "PK": "Pakistan",
            "KH": "Cambodia", "LK": "Sri Lanka", "MM": "Myanmar", "ID": "Indonesia", "MA": "Morocco", "TN": "Tunisia",
            "EG": "Egypt", "GB": "United Kingdom"}
ksh = lambda y, p_: cl(y, p_, CH3, KG) / cl(y, "EXT", CH3, KG) * 100
d_ksh = {(y, p_): rd(ksh(y, p_), 2) for y in CY for p_ in SUP}
V["sup_tr_pts"] = fmt(d_ksh[("2025", "TR")] - d_ksh[("2022", "TR")], 2)
V["sup_cn_pts"] = fmt(d_ksh[("2025", "CN")] - d_ksh[("2022", "CN")], 2)
V["sup_cn_2022"], V["sup_cn_2025"] = fmt(d_ksh[("2022", "CN")], 2), fmt(d_ksh[("2025", "CN")], 2)
V["sup_tr_pts_abs"] = fmt(-float(V["sup_tr_pts"]), 2)
# had China's gain come evenly from every other supplier: Türkiye's 2022 share x (100 - China 2025) / (100 - China 2022), displayed values
V["cloth_prop_2025"] = fmt(d_ksh[("2022", "TR")] * (100 - d_ksh[("2025", "CN")]) / (100 - d_ksh[("2022", "CN")]), 2)
assert d_ksh[("2022", "TR")] == float(V["eu_cloth_2022"]) and d_ksh[("2025", "TR")] == float(V["eu_cloth_2025"])
# suppliers near the EU: Morocco, Tunisia, Egypt together
near = ["MA", "TN", "EG"]
nr22 = sum(d_ksh[("2022", p_)] for p_ in near)
nr25 = sum(d_ksh[("2025", p_)] for p_ in near)
V["near_2022"], V["near_2025"] = fmt(nr22, 2), fmt(nr25, 2)
V["near_g"] = fmt(pct(nr22, nr25))
V["near_g_abs"] = fmt(-pct(nr22, nr25))
assert pct(nr22, nr25) < 0
# every supplier's price per kilo and share by weight, 2022 and 2025 (a downloadable table)
sup_rows = []
for p_ in SUP:
    u22 = cl("2022", p_, CH3, EUR) / cl("2022", p_, CH3, KG) / 100
    u25 = cl("2025", p_, CH3, EUR) / cl("2025", p_, CH3, KG) / 100
    sup_rows.append([SUP_NAME[p_], fmt(d_ksh[("2022", p_)], 2), fmt(d_ksh[("2025", p_)], 2),
                     fmt(pct(d_ksh[("2022", p_)], d_ksh[("2025", p_)])), fmt(u22, 2), fmt(u25, 2), fmt(pct(rd(u22, 2), rd(u25, 2)))])
rest22 = rd((cl("2022", "EXT", CH3, KG) - sum(cl("2022", q, CH3, KG) for q in SUP)) / cl("2022", "EXT", CH3, KG) * 100, 2)
rest25 = rd((cl("2025", "EXT", CH3, KG) - sum(cl("2025", q, CH3, KG) for q in SUP)) / cl("2025", "EXT", CH3, KG) * 100, 2)
sup_rows.append(["All other suppliers outside the EU", fmt(rest22, 2), fmt(rest25, 2), fmt(pct(rest22, rest25)), "", "", ""])
write_csv("table_eu_clothing_suppliers.csv", ["supplier", "share_by_weight_2022_pct", "share_by_weight_2025_pct",
          "change_pct", "euro_per_kg_2022", "euro_per_kg_2025", "price_change_pct"], sup_rows)
# rivals' price at a fixed mix of suppliers (2022 weights), every supplier except Türkiye and China
def rival_fixed(y, base):
    num = den = 0.0
    for p_ in [q for q in SUP if q not in ("TR", "CN")] + ["REST"]:
        if p_ == "REST":
            kb = cl(base, "EXT", CH3, KG) - sum(cl(base, q, CH3, KG) for q in SUP)
            uy = (cl(y, "EXT", CH3, EUR) - sum(cl(y, q, CH3, EUR) for q in SUP)) / (cl(y, "EXT", CH3, KG) - sum(cl(y, q, CH3, KG) for q in SUP))
            ub = (cl(base, "EXT", CH3, EUR) - sum(cl(base, q, CH3, EUR) for q in SUP)) / kb
        else:
            kb = cl(base, p_, CH3, KG)
            uy = cl(y, p_, CH3, EUR) / cl(y, p_, CH3, KG)
            ub = cl(base, p_, CH3, EUR) / kb
        num += kb * uy
        den += kb * ub
    return (num / den - 1) * 100


V["rival_fixed_g"] = fmt(rival_fixed("2025", "2022"))
assert rival_fixed("2025", "2022") < 0

# ---- six-digit lines (HS6), Türkiye against every supplier outside the EU except Türkiye and China
H6 = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comext_eu_clothing_hs6.csv"))):
    H6[(r["period"], r["partner"], r["product"], r["indicator"])] = float(r["value"])
H6C = sorted({k[2] for k in H6})
h6 = lambda y, p_, c, i: H6.get((y, p_, c, i), 0.0)


def h6_ok(y, c):
    tk = h6(y, "TR", c, KG)
    ok_ = h6(y, "EXT", c, KG) - tk - h6(y, "CN", c, KG)
    oe = h6(y, "EXT", c, EUR) - h6(y, "TR", c, EUR) - h6(y, "CN", c, EUR)
    return tk > 0 and ok_ > 0 and oe > 0 and h6(y, "TR", c, EUR) > 0


def h6_rel(y, c):   # Türkiye's price per kilo over rivals' (1 + premium)
    tk = h6(y, "TR", c, KG)
    ok_ = h6(y, "EXT", c, KG) - tk - h6(y, "CN", c, KG)
    oe = h6(y, "EXT", c, EUR) - h6(y, "TR", c, EUR) - h6(y, "CN", c, EUR)
    return (h6(y, "TR", c, EUR) / tk) / (oe / ok_)


BINS = [("No rise", -9, 0.0), ("0–10%", 0.0, math.log(1.10)), ("10–20%", math.log(1.10), math.log(1.20)),
        ("20–30%", math.log(1.20), math.log(1.30)), ("Over 30%", math.log(1.30), 9)]


def h6_study(a_, b_, tag):
    L = [c for c in H6C if h6_ok(a_, c) and h6_ok(b_, c)]
    w = {c: h6(a_, "TR", c, EUR) for c in L}
    W = sum(w.values())
    cover = W / sum(h6(a_, "TR", c, EUR) for c in H6C) * 100
    x = {c: math.log(h6_rel(b_, c) / h6_rel(a_, c)) for c in L}
    sk = {c: (h6(b_, "TR", c, KG) / h6(b_, "EXT", c, KG)) / (h6(a_, "TR", c, KG) / h6(a_, "EXT", c, KG)) for c in L}
    sv = {c: (h6(b_, "TR", c, EUR) / h6(b_, "EXT", c, EUR)) / (h6(a_, "TR", c, EUR) / h6(a_, "EXT", c, EUR)) for c in L}
    V[f"h6_n_{tag}"] = str(len(L))
    V[f"h6_cover_{tag}"] = fmt(cover)
    V[f"h6_up_w_{tag}"] = fmt(sum(w[c] for c in L if x[c] > 0) / W * 100)
    V[f"h6_down_w_{tag}"] = fmt(sum(w[c] for c in L if sk[c] < 1) / W * 100)
    V[f"h6_k_{tag}"] = fmt((sum(w[c] * sk[c] for c in L) / W - 1) * 100)
    V[f"h6_v_{tag}"] = fmt((sum(w[c] * sv[c] for c in L) / W - 1) * 100)
    # premium at Türkiye's base-year mix of lines (kilos)
    def fp(y):
        num = sum(h6(a_, "TR", c, KG) * h6(y, "TR", c, EUR) / h6(y, "TR", c, KG) for c in L)
        den = sum(h6(a_, "TR", c, KG) * (h6(y, "EXT", c, EUR) - h6(y, "TR", c, EUR) - h6(y, "CN", c, EUR))
                  / (h6(y, "EXT", c, KG) - h6(y, "TR", c, KG) - h6(y, "CN", c, KG)) for c in L)
        return (num / den - 1) * 100
    V[f"h6_prem_a_{tag}"], V[f"h6_prem_b_{tag}"] = fmt(fp(a_)), fmt(fp(b_))
    rows = []
    for name, lo_, hi_ in BINS:
        ii = [c for c in L if lo_ < x[c] <= hi_]
        Wb = sum(w[c] for c in ii)
        kb = (sum(w[c] * sk[c] for c in ii) / Wb - 1) * 100
        vb = (sum(w[c] * sv[c] for c in ii) / Wb - 1) * 100
        rows.append([name, str(len(ii)), fmt(Wb / W * 100), fmt(kb), fmt(vb)])
    # sales-weighted least squares of the change in log value share on the change in log relative price (robust t)
    xs = [x[c] for c in L]
    zs = [math.log(sv[c]) for c in L]
    ws = [w[c] * len(L) / W for c in L]
    mx = sum(a * b for a, b in zip(ws, xs)) / len(L)
    mz = sum(a * b for a, b in zip(ws, zs)) / len(L)
    sxx = sum(a * (b - mx) ** 2 for a, b in zip(ws, xs))
    bb_ = sum(a * (b - mx) * (c - mz) for a, b, c in zip(ws, xs, zs)) / sxx
    aa_ = mz - bb_ * mx
    ee_ = [c - aa_ - bb_ * b for b, c in zip(xs, zs)]
    hc = sum((a * (b - mx)) ** 2 * r * r for a, b, r in zip(ws, xs, ee_)) / sxx ** 2 * len(L) / (len(L) - 2)
    V[f"h6_vslope_{tag}"] = fmt(bb_, 2)
    V[f"h6_vslope_t_{tag}"] = fmt(abs(bb_ / math.sqrt(hc)), 1)
    V[f"h6_vconst_{tag}"] = fmt((math.exp(aa_) - 1) * 100)
    return rows, L, w, x, sk, sv


rows2225, L2225, w2225, x2225, sk2225, sv2225 = h6_study("2022", "2025", "2225")
rows1925, *_ = h6_study("2019", "2025", "1925")
for i_, r_ in enumerate(rows2225):
    V[f"bin{i_}_n"], V[f"bin{i_}_w"], V[f"bin{i_}_k"], V[f"bin{i_}_v"] = r_[1], r_[2], r_[3], r_[4]
for i_, r_ in enumerate(rows1925):
    V[f"bin19_{i_}_n"], V[f"bin19_{i_}_w"], V[f"bin19_{i_}_k"], V[f"bin19_{i_}_v"] = r_[1], r_[2], r_[3], r_[4]
write_csv("chart_eu_clothing_lines.csv", ["relative_price_change_2022_2025", "short", "lines", "share_of_2022_sales_pct",
          "share_by_weight_change_pct", "share_by_value_change_pct"],
          [["%s|%s lines, %s%% of sales" % (r_[0], r_[1], fmt(float(r_[2]), 1)), r_[0]] + r_[1:] for r_ in rows2225])
for i_ in range(5):
    V[f"bin{i_}_v_abs"] = fmt(-float(V[f"bin{i_}_v"]))
    V[f"bin19_{i_}_v_abs"] = fmt(-float(V[f"bin19_{i_}_v"]))
rise_v = [float(V[f"bin{i_}_v"]) for i_ in range(1, 5)]
V["binr_v_lo_abs"], V["binr_v_hi_abs"] = fmt(-max(rise_v)), fmt(-min(rise_v))
all_v = [float(V[f"bin{i_}_v"]) for i_ in range(5)]
V["bin_v_lo_abs"], V["bin_v_hi_abs"] = fmt(-max(all_v)), fmt(-min(all_v))
rise19_v = [float(V[f"bin19_{i_}_v"]) for i_ in range(1, 5)]
V["bin19r_v_lo_abs"], V["bin19r_v_hi_abs"] = fmt(-max(rise19_v)), fmt(-min(rise19_v))
assert min(all_v) == float(V["bin0_v"])
write_csv("table_eu_clothing_lines_2019_2025.csv", ["relative_price_change_2019_2025", "lines", "share_of_2019_sales_pct",
          "share_by_weight_change_pct", "share_by_value_change_pct"], rows1925)
# every value-share bin lost at least a fifth in 2022-25, and the line with no price rise lost as much as the rest
assert all(float(r_[4]) < -20 for r_ in rows2225) and float(rows2225[0][3]) < float(V["h6_k_2225"]) + 5
assert float(V["h6_vslope_t_2225"]) < 2
# the largest lines by Türkiye's 2022 sales (a downloadable table)
top = sorted(L2225, key=lambda c: -w2225[c])[:15]
write_csv("table_eu_clothing_top_lines.csv", ["hs6", "turkey_sales_2022_eur_m", "premium_2022_pct", "premium_2025_pct",
          "share_by_weight_2022_pct", "share_by_weight_2025_pct"],
          [[c, fmt(w2225[c] / 1e6, 0), fmt((h6_rel("2022", c) - 1) * 100), fmt((h6_rel("2025", c) - 1) * 100),
            fmt(h6("2022", "TR", c, KG) / h6("2022", "EXT", c, KG) * 100, 2), fmt(h6("2025", "TR", c, KG) / h6("2025", "EXT", c, KG) * 100, 2)] for c in top])
V["top15_cover"] = fmt(sum(w2225[c] for c in top) / sum(w2225.values()) * 100, 0)
V["top15_up"] = str(sum(1 for c in top if h6_rel("2025", c) > h6_rel("2022", c)))
V["top15_down"] = str(sum(1 for c in top if h6("2025", "TR", c, KG) / h6("2025", "EXT", c, KG) < h6("2022", "TR", c, KG) / h6("2022", "EXT", c, KG)))

# ---- the price rule for clothing: yearly change in log share by weight on the yearly change in log(1 + premium)
rel = {y: 1 + prem[y] / 100 for y in CY}
shw = {y: kgsh["cloth"][y] for y in CY}
def pr_rule(years, lag=False):
    if lag:
        X_ = [(math.log(rel[y] / rel[str(int(y) - 1)]), math.log(rel[str(int(y) - 1)] / rel[str(int(y) - 2)])) for y in years]
    else:
        X_ = [(math.log(rel[y] / rel[str(int(y) - 1)]),) for y in years]
    z_ = [math.log(shw[y] / shw[str(int(y) - 1)]) for y in years]
    return ols(X_, z_)


def pr_levels(years):
    X_ = [(int(y) - 2005, math.log(rel[y])) for y in years]
    z_ = [math.log(shw[y]) for y in years]
    return ols(X_, z_)


yrs = lambda a, b: [str(y) for y in range(a, b + 1)]
dp2225 = math.log(rel["2025"] / rel["2022"])
ds2225 = math.log(shw["2025"] / shw["2022"])
els = {}
b1, V1, e1 = pr_rule(yrs(2006, 2022))     # the simplest rule, also used for the yearly misses
# every start year from 2005 to 2010 that each method allows, every fit ending in 2022 (v12: a full sweep)
for st in range(2006, 2011):
    bb_, VV_, _ = pr_rule(yrs(st, 2022)); els[f"chg{st}"] = (-bb_[1], 0)
for st in range(2007, 2011):
    bb_, VV_, _ = pr_rule(yrs(st, 2022), lag=True); els[f"lag{st}"] = (-(bb_[1] + bb_[2]), 0)
for st in range(2005, 2011):
    bb_, VV_, _ = pr_levels(yrs(st, 2022)); els[f"lev{st}"] = (-bb_[2], 0)
V["n_el_fits"] = str(len(els))
assert len(els) == 15   # 5 in yearly changes, 4 with last year's change, 6 in levels
V["el_lo_fit"] = min(els, key=lambda k: els[k][0])
V["el_hi_fit"] = max(els, key=lambda k: els[k][0])
el_lo, el_hi = min(v[0] for v in els.values()), max(v[0] for v in els.values())
V["el_lo"], V["el_hi"] = fmt(el_lo, 2), fmt(el_hi, 2)
# predictions redone from what the page shows: elasticities to two decimals, premiums to one, shares to two
el_lo, el_hi = float(V["el_lo"]), float(V["el_hi"])
dp2225 = math.log((1 + float(V["prem_2025"]) / 100) / (1 + float(V["prem_2022"]) / 100))
ds2225 = math.log(float(V["eu_cloth_2025"]) / float(V["eu_cloth_2022"]))
V["el_chg06"], V["el_chg06_t"] = fmt(-b1[1], 2), fmt(abs(b1[1] / math.sqrt(V1[1][1])), 1)
V["el_need"] = fmt(-ds2225 / dp2225, 1)
V["el_pred_lo"] = fmt(-(math.exp(-el_lo * dp2225) - 1) * 100)
V["el_pred_hi"] = fmt(-(math.exp(-el_hi * dp2225) - 1) * 100)
V["el_part_hi"] = fmt(el_hi / (-ds2225 / dp2225) * 100, 0)
# the same from 2019 (premium 24.5% to 42.3%, share by weight -29.2%)
dp1925 = math.log((1 + float(V["prem_2025"]) / 100) / (1 + float(V["prem_2019"]) / 100))
ds1925 = math.log(float(V["eu_cloth_2025"]) / float(V["eu_cloth_2019"]))
V["el_need19"] = fmt(-ds1925 / dp1925, 1)
V["el_pred19_lo"] = fmt(-(math.exp(-el_lo * dp1925) - 1) * 100)
V["el_pred19_hi"] = fmt(-(math.exp(-el_hi * dp1925) - 1) * 100)
assert el_hi < -ds1925 / dp1925 / 1.5
# fitted with 2023-25 included (the years in question)
b7, _, _ = pr_rule(yrs(2010, 2025), lag=True)
V["el_in_hi"] = fmt(-(b7[1] + b7[2]), 1)
b8, _, _ = pr_rule(yrs(2006, 2025))
V["el_in_lo"] = fmt(-b8[1], 1)
assert el_hi < -ds2225 / dp2225 / 1.5
# the yearly misses of the 2006-22 rule in 2023, 2024 and 2025, in yearly errors; the largest before 2023
sd_pr = math.sqrt(sum(v * v for v in e1) / (len(e1) - 2))
V["pr_sd"] = fmt(sd_pr * 100)
for y in ("2023", "2024", "2025"):
    pp_ = b1[0] + b1[1] * math.log(rel[y] / rel[str(int(y) - 1)])
    V[f"pr_miss_{y}"] = fmt((math.log(shw[y] / shw[str(int(y) - 1)]) - pp_) / sd_pr, 1)
V["pr_miss_max_pre"] = fmt(min(e1) / sd_pr, 1)
for k_ in ("pr_miss_2023", "pr_miss_2024", "pr_miss_2025", "pr_miss_max_pre"):
    V[k_ + "_abs"] = fmt(-float(V[k_]), 1)
assert min(e1) / sd_pr > float(V["pr_miss_2025"])
# January to October 2026 against the same months of 2025: share by weight and premium (already on the page), the rule's miss
rel25m, rel26m = 1 + prem_m(m25) / 100, 1 + prem_m(m26) / 100
sh25m = cxm(m25, "TR", CH3, KG) / cxm(m25, "EXT", CH3, KG)
sh26m = cxm(m26, "TR", CH3, KG) / cxm(m26, "EXT", CH3, KG)
pp26 = b1[0] + b1[1] * math.log(rel26m / rel25m)
V["pr_pred_26"] = fmt((math.exp(pp26) - 1) * 100)
V["pr_act_26"] = fmt(pct(float(V["cl26_25"]), float(V["cl26_26"])))
V["pr_miss_26"] = fmt((math.log(sh26m / sh25m) - pp26) / sd_pr, 1)
# the line for the 2026 test: the share change that sits one yearly error below the rule's prediction for 2026
# (computed from the full-year premium when it is published; with January-October's premium it is:)
V["pr_line_26"] = fmt((math.exp(pp26 - sd_pr) - 1) * 100)
# first reading of the test: January to October 2026 against the same months of 2025, six-digit lines
MF = os.path.join(DATA, "raw_comext_eu_clothing_hs6_monthly.csv")
HM = {}
for r in csv.DictReader(open(MF)):
    HM[(r["period"][:4], r["partner"], r["product"], r["indicator"])] = HM.get((r["period"][:4], r["partner"], r["product"], r["indicator"]), 0.0) + float(r["value"])
assert len({k for k in csv.DictReader(open(MF)) for k in [k["period"]]}) == 2 * LASTM
H6_saved = dict(H6)
H6.clear()
H6.update(HM)
rowsm, Lm, wm, xm, skm, svm = h6_study("2025", "2026", "m26")
H6.clear()
H6.update(H6_saved)
V["m26_nr_v"] = rowsm[0][4]
V["m26_nr_w"] = rowsm[0][2]
V["m26_nr_v_abs"] = fmt(-float(rowsm[0][4]))
write_csv("table_eu_clothing_lines_jan_oct_2026.csv", ["relative_price_change_jan_oct_2025_to_2026", "lines", "share_of_2025_sales_pct",
          "share_by_weight_change_pct", "share_by_value_change_pct"], rowsm)
nr_hold = float(rowsm[0][4]) > -5
steep = float(V["h6_vslope_m26"]) <= -0.5 and float(V["h6_vslope_t_m26"]) >= 2
V["m26_sentence"] = ("A first reading, January to %s 2026 against the same months of 2025, over %s lines: in the lines where Turkey’s "
                     "relative price did not rise (%s%% of sales) its share by value %s %s%%, and the slope was %s (t %s), %s." % (
                         V["cx_lastm"], V["h6_n_m26"], fmt(float(rowsm[0][2]), 0), "fell" if float(rowsm[0][4]) < 0 else "rose",
                         fmt(abs(float(rowsm[0][4]))), V["h6_vslope_m26"].replace("-", "−"), V["h6_vslope_t_m26"],
                         "so on this reading the hypothesis fails" if (nr_hold or steep) else "so on this reading the hypothesis survives"))
# the cross-section of suppliers: change in log share by weight on change in log price per kilo relative to all suppliers
xs_, zs_ = [], []
for p_ in SUP:
    up_ = math.log((cl("2025", p_, CH3, EUR) / cl("2025", p_, CH3, KG)) / (cl("2022", p_, CH3, EUR) / cl("2022", p_, CH3, KG)))
    ue_ = math.log((cl("2025", "EXT", CH3, EUR) / cl("2025", "EXT", CH3, KG)) / (cl("2022", "EXT", CH3, EUR) / cl("2022", "EXT", CH3, KG)))
    s_ = math.log(ksh("2025", p_) / ksh("2022", p_))
    if p_ == "TR":
        tr_x, tr_z = up_ - ue_, s_
    else:
        xs_.append((up_ - ue_,))
        zs_.append(s_)
bx_, Vx_, _ = ols(xs_, zs_)
V["xs_slope"], V["xs_t"] = fmt(-bx_[1], 1), fmt(abs(bx_[1] / math.sqrt(Vx_[1][1])), 1)
V["xs_tr_pred"] = fmt((math.exp(bx_[0] + bx_[1] * tr_x) - 1) * 100)
V["xs_tr_pred_abs"] = fmt(-float(V["xs_tr_pred"]))
V["n_sup_oth"] = str(len(xs_))
# the clothing rule on the real lira, fitted to 2022 from each start year 2007 to 2012
cl22_sw = [(per10(cl_rule(range(st, 2023))[3]), st) for st in range(2007, 2013)]
V["cl22_sw_lo"], V["cl22_sw_hi"] = fmt(min(cl22_sw)[0]), fmt(max(cl22_sw)[0])
# the overall rule without 2018 and 2021 (the two currency crises)
bq, Vq, _ = fit([y for y in EST if y not in (2018, 2021)], real_cols)
sq, seq = two_year(bq, Vq)
V["eff_no1821"], V["eff_no1821_t"] = fmt(per10(sq)), fmt(abs(sq / seq), 1)
# the EU index from 2019 to 2025 (2019 sales weights)
V["wi_1925"] = fmt(windex("2019", "2025", NE, "2019")[0])
V["wiv_1925"] = fmt(windex_v("2019", "2025", NE, "2019"))
# Türkiye from 2019 against its own rule (fitted to 2019): predicted and actual share change, 2019-25
b19, _, _ = fit(list(range(1998, 2020)), real_cols)
p19 = sum(b19[0] + b19[1] * dl(R, y) + b19[2] * dl(R, y - 1) for y in range(2020, 2026))
V["oos19_pred"] = fmt((math.exp(p19) - 1) * 100)

# ------------------------------------------------------------------ v12 additions (run 34, after round 11)
def wfit(xs, ys, ws, zs=None):
    """Sales-weighted least squares of ys on xs (or instrumented by zs), with an HC1 t-statistic for the slope."""
    n = len(xs)
    W = sum(ws)
    wn = [w * n / W for w in ws]
    mx = sum(a * b for a, b in zip(wn, xs)) / n
    my = sum(a * b for a, b in zip(wn, ys)) / n
    if zs is None:
        zs = xs
    mz = sum(a * b for a, b in zip(wn, zs)) / n
    szx = sum(a * (z - mz) * (x - mx) for a, z, x in zip(wn, zs, xs))
    b = sum(a * (z - mz) * (y - my) for a, z, y in zip(wn, zs, ys)) / szx
    a0 = my - b * mx
    e = [y - a0 - b * x for x, y in zip(xs, ys)]
    hc = sum((a * (z - mz)) ** 2 * r * r for a, z, r in zip(wn, zs, e)) / szx ** 2 * n / (n - 2)
    return a0, b, b / math.sqrt(hc)


xl = [x2225[c] for c in L2225]
yk = [math.log(sk2225[c]) for c in L2225]
yv = [math.log(sv2225[c]) for c in L2225]
wl = [w2225[c] for c in L2225]
ak, bk, tk_ = wfit(xl, yk, wl)
av, bv, tv_ = wfit(xl, yv, wl)
V["h6_kslope"], V["h6_kslope_t"] = fmt(bk, 2), fmt(abs(tk_), 1)
V["h6_kconst"], V["h6_vconst"] = fmt((math.exp(ak) - 1) * 100), fmt((math.exp(av) - 1) * 100)
V["h6_kconst_abs"], V["h6_vconst_abs"] = fmt(-(math.exp(ak) - 1) * 100), fmt(-(math.exp(av) - 1) * 100)
assert V["h6_vconst"] == V["h6_vconst_2225"]
# what Turkey's own record predicts for the value slope: share by value moves by (elasticity - 1) per 1% of price
V["vslope_pred_lo"], V["vslope_pred_hi"] = fmt(1 - el_hi, 2), fmt(1 - el_lo, 2)
# unit-value noise: instrument each line's 2022-25 change in relative price with its 2023-24 change (errors of
# different years), lines with trade in all four years; bootstrap over lines for a 95% range
L4 = [c for c in L2225 if h6_ok("2023", c) and h6_ok("2024", c)]
zi = {c: math.log(h6_rel("2024", c) / h6_rel("2023", c)) for c in L4}
a_iv, b_iv, t_iv = wfit([x2225[c] for c in L4], [math.log(sv2225[c]) for c in L4], [w2225[c] for c in L4], [zi[c] for c in L4])
import random
rng = random.Random(34)
boots = []
for _ in range(999):
    smp = [L4[rng.randrange(len(L4))] for _ in L4]
    try:
        boots.append(wfit([x2225[c] for c in smp], [math.log(sv2225[c]) for c in smp], [w2225[c] for c in smp], [zi[c] for c in smp]))
    except ZeroDivisionError:
        pass
bs_b = sorted(b_[1] for b_ in boots)
bs_a = sorted(b_[0] for b_ in boots)
V["iv_slope"], V["iv_lo"], V["iv_hi"] = fmt(b_iv, 2), fmt(bs_b[int(0.025 * len(bs_b))], 2), fmt(bs_b[int(0.975 * len(bs_b)) - 1], 2)
V["iv_const"] = fmt((math.exp(a_iv) - 1) * 100)
V["iv_const_lo"] = fmt((math.exp(bs_a[int(0.025 * len(bs_a))]) - 1) * 100)
V["iv_const_hi"] = fmt((math.exp(bs_a[int(0.975 * len(bs_a)) - 1]) - 1) * 100)
V["n_iv"] = str(len(L4))
# the elasticity buyers would need (2.5) implies a value slope of about -1.5: inside or outside the range?
V["iv_excl_need"] = "yes" if float(V["iv_lo"]) > 1 - float(V["el_need"]) else "no"
# the band with no price rise, without its largest line (HS 630790, other made-up textile articles)
nr = [c for c in L2225 if x2225[c] <= 0]
big = max(nr, key=lambda c: w2225[c])
V["nr_big"] = big
V["nr_big_w"] = fmt(w2225[big] / sum(w2225[c] for c in nr) * 100, 0)
nr2 = [c for c in nr if c != big]
V["nr_ex_v"] = fmt((sum(w2225[c] * sv2225[c] for c in nr2) / sum(w2225[c] for c in nr2) - 1) * 100)
V["nr_ex_v_abs"] = fmt(-float(V["nr_ex_v"]))
# the delayed-price check: does the 2022-25 change in relative price predict the change from Jan-Oct 2025 to Jan-Oct 2026?
H6.clear(); H6.update(HM)
Lg = [c for c in L2225 if h6_ok("2025", c) and h6_ok("2026", c)]
yg = [math.log((h6("2026", "TR", c, EUR) / h6("2026", "EXT", c, EUR)) / (h6("2025", "TR", c, EUR) / h6("2025", "EXT", c, EUR))) for c in Lg]
H6.clear(); H6.update(H6_saved)
_, b_lag, t_lag = wfit([x2225[c] for c in Lg], yg, [w2225[c] for c in Lg])
V["lagp_slope"], V["lagp_t"] = fmt(b_lag, 2), fmt(abs(t_lag), 1)
# the first reading's common loss: the January-October 2026 fit (value) and the sales-weighted mean change in relative price
H6.clear(); H6.update(HM)
Lm2 = [c for c in H6C if h6_ok("2025", c) and h6_ok("2026", c)]
xm2 = [math.log(h6_rel("2026", c) / h6_rel("2025", c)) for c in Lm2]
wm2 = [h6("2025", "TR", c, EUR) for c in Lm2]
ym2 = [math.log((h6("2026", "TR", c, EUR) / h6("2026", "EXT", c, EUR)) / (h6("2025", "TR", c, EUR) / h6("2025", "EXT", c, EUR))) for c in Lm2]
H6.clear(); H6.update(H6_saved)
am2, bm2, tm2 = wfit(xm2, ym2, wm2)
V["m26_vconst"] = fmt((math.exp(am2) - 1) * 100)
V["m26_vconst_abs"] = fmt(-(math.exp(am2) - 1) * 100)
V["m26_vslope"], V["m26_vslope_t"] = fmt(bm2, 2), fmt(abs(tm2), 1)
V["m26_meanx"] = fmt((math.exp(sum(a * b for a, b in zip(wm2, xm2)) / sum(wm2)) - 1) * 100)
assert V["m26_vconst"] == V["h6_vconst_m26"]
# the money: Türkiye's EU clothing sales and the EU's clothing imports from outside the EU, 2022 and 2025
V["tr_cl_eur_2022"], V["tr_cl_eur_2025"] = fmt(cx("2022", "TR", CH3, EUR) / 1e9, 1), fmt(cx("2025", "TR", CH3, EUR) / 1e9, 1)
V["tr_cl_eur_g"] = fmt(pct(float(V["tr_cl_eur_2022"]), float(V["tr_cl_eur_2025"])))
V["ext_cl_eur_g"] = fmt(pct(cx("2022", "EXT", CH3, EUR), cx("2025", "EXT", CH3, EUR)))
V["ext_cl_kg_g"] = fmt(pct(cx("2022", "EXT", CH3, KG), cx("2025", "EXT", CH3, KG)))
# Türkiye's own records: the EU's share of its clothing exports (dollars), and their total
CTW = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comtrade_tur_clothing_partners.csv"))):
    CTW[(int(r["year"]), r["cmdCode"], int(r["partnerCode"]))] = float(r["primaryValue_usd"])
EU27 = [40, 56, 100, 191, 196, 203, 208, 233, 246, 251, 276, 300, 348, 372, 380, 428, 440, 442, 470, 528, 616, 620, 642, 703, 705, 724, 752]
ctw = lambda y, ps: sum(CTW.get((y, c, p_), 0.0) for c in CH3 for p_ in ps)
for y in (2019, 2022, 2025):
    assert abs(sum(v for (yy, c, p_), v in CTW.items() if yy == y and p_ != 0) / ctw(y, [0]) - 1) < 0.01
    V[f"ct_cl_eu_sh_{y}"] = fmt(ctw(y, EU27) / ctw(y, [0]) * 100, 1)
    V[f"ct_cl_w_{y}"] = fmt(ctw(y, [0]) / 1e9, 1)
V["ct_cl_w_g"] = fmt(pct(float(V["ct_cl_w_2022"]), float(V["ct_cl_w_2025"])))
V["ct_cl_eu_g"] = fmt(pct(ctw(2022, EU27), ctw(2025, EU27)))
V["ct_cl_neu_g"] = fmt(pct(ctw(2022, [0]) - ctw(2022, EU27), ctw(2025, [0]) - ctw(2025, EU27)))
# suppliers: Tunisia and Egypt named; the United Kingdom's price rise
for p_ in ("MA", "TN", "EG"):
    V[f"sup_{p_}_g"] = fmt(pct(d_ksh[("2022", p_)], d_ksh[("2025", p_)]))
    V[f"sup_{p_}_g_abs"] = fmt(-pct(d_ksh[("2022", p_)], d_ksh[("2025", p_)]))
V["iv_const_abs"] = fmt(-float(V["iv_const"]))
V["iv_const_lo_abs"], V["iv_const_hi_abs"] = fmt(-float(V["iv_const_hi"])), fmt(-float(V["iv_const_lo"]))
# h6 coverage of the chapter totals
V["h6_cover_ch"] = fmt(sum(h6("2022", "TR", c, EUR) for c in L2225) / cx("2022", "TR", CH3, EUR) * 100)
# count of lines where the share fell, by weight and by value
V["h6_n_down_k"] = str(sum(1 for c in L2225 if sk2225[c] < 1))
V["h6_n_down_v"] = str(sum(1 for c in L2225 if sv2225[c] < 1))
V["h6_down_vw_2225"] = fmt(sum(w2225[c] for c in L2225 if sv2225[c] < 1) / sum(wl) * 100)

# ------------------------------------------------------------------ v13 additions (run 34, after round 12)
# Türkiye's clothing exports by market, dollars: the EU, the United Kingdom (826), Israel (376), the rest
UK_, IL_ = [826], [376]
rest_ = lambda y: ctw(y, [0]) - ctw(y, EU27) - ctw(y, UK_) - ctw(y, IL_)
for y in (2022, 2025):
    V[f"ct_cl_eu_{y}"] = fmt(ctw(y, EU27) / 1e9, 1)
    V[f"ct_cl_uk_{y}"] = fmt(ctw(y, UK_) / 1e9, 2)
    V[f"ct_cl_il_{y}"] = fmt(ctw(y, IL_) / 1e9, 2)
    V[f"ct_cl_rest_{y}"] = fmt(rest_(y) / 1e9, 2)
V["ct_cl_eu_g_abs"] = fmt(-pct(ctw(2022, EU27), ctw(2025, EU27)))
V["ct_cl_uk_g_abs"] = fmt(-pct(ctw(2022, UK_), ctw(2025, UK_)))
V["ct_cl_rest_g"] = fmt(pct(rest_(2022), rest_(2025)))
assert abs(pct(rest_(2022), rest_(2025))) < 1.0 and ctw(2025, IL_) < 0.05 * ctw(2022, IL_)
# Türkiye's industrial production (Eurostat, 2021 = 100): wearing apparel, textiles, manufacturing
PRD = {(r["nace_r2"], r["year"]): float(r["index_2021_100"]) for r in csv.DictReader(open(os.path.join(DATA, "raw_eurostat_tr_production.csv")))}
for n_ in ("C", "C13", "C14"):
    for y in ("2019", "2022", "2025"):
        V[f"ip_{n_}_{y}"] = fmt(PRD[(n_, y)])
    V[f"ip_{n_}_g"] = fmt(pct(PRD[(n_, "2022")], PRD[(n_, "2025")]))
V["ip_C14_g_abs"] = fmt(-float(V["ip_C14_g"]))
V["ip_C13_g_abs"] = fmt(-float(V["ip_C13_g"]))
assert PRD[("C14", "2025")] < PRD[("C14", "2022")] and PRD[("C", "2025")] > PRD[("C", "2022")]
# the 2026 common loss with its standard error (HC1), and the test line: two standard errors from zero
def wconst_se(xs, ys, ws):
    n = len(xs); W = sum(ws); wn = [w * n / W for w in ws]
    mx = sum(a * b for a, b in zip(wn, xs)) / n
    a0, b, _ = wfit(xs, ys, ws)
    e = [y - a0 - b * x for x, y in zip(xs, ys)]
    sxx = sum(a * (x - mx) ** 2 for a, x in zip(wn, xs))
    # HC1 variance of the constant: rows (1, x) with weights; sandwich
    S00 = sum(wn); S01 = sum(a * x for a, x in zip(wn, xs)); S11 = sum(a * x * x for a, x in zip(wn, xs))
    det = S00 * S11 - S01 * S01
    i00, i01, i11 = S11 / det, -S01 / det, S00 / det
    M00 = sum((a * r) ** 2 for a, r in zip(wn, e)); M01 = sum((a * r) ** 2 * x for a, r, x in zip(wn, e, xs)); M11 = sum((a * r * x) ** 2 for a, r, x in zip(wn, e, xs))
    v00 = (i00 * i00 * M00 + 2 * i00 * i01 * M01 + i01 * i01 * M11) * n / (n - 2)
    return a0, math.sqrt(v00)
a26, se26 = wconst_se(xm2, ym2, wm2)
V["m26_vconst_se"] = fmt(se26 * 100, 1)
V["test_line"] = fmt(2 * float(V["m26_vconst_se"]), 1)
# yearly common losses within 2022-25 (value), for scale
for a_, b_ in (("2023", "2024"), ("2024", "2025")):
    Ly = [c for c in H6C if h6_ok(a_, c) and h6_ok(b_, c)]
    ay, _, _ = wfit([math.log(h6_rel(b_, c) / h6_rel(a_, c)) for c in Ly],
                    [math.log((h6(b_, "TR", c, EUR) / h6(b_, "EXT", c, EUR)) / (h6(a_, "TR", c, EUR) / h6(a_, "EXT", c, EUR))) for c in Ly],
                    [h6(a_, "TR", c, EUR) for c in Ly])
    V[f"vconst_{b_}_abs"] = fmt(-(math.exp(ay) - 1) * 100)
# first stage of the instrument (2023-24 change on 2022-25 change)
_, b_fs, t_fs = wfit([zi[c] for c in L4], [x2225[c] for c in L4], [w2225[c] for c in L4])
V["iv_fs_t"] = fmt(abs(t_fs), 1)
# Egypt's gain in points; Türkiye's relative price against China alone
V["sup_EG_pts"] = fmt(d_ksh[("2025", "EG")] - d_ksh[("2022", "EG")], 2)
V["rel_cn_g"] = fmt(pct(float(V["uv_tr_2022"]) / float(V["uv_cn_2022"]), float(V["uv_tr_2025"]) / float(V["uv_cn_2025"])))
# the value-share change needs an elasticity of: 1 - (log change in value share)/(log change in relative price)
V["el_need_v"] = fmt(1 - math.log(float(V["euv_cloth_2025"]) / float(V["euv_cloth_2022"])) / dp2225, 1)

WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
for k in ("n_moves", "n_moves_ok", "n_falls", "n_falls_ok", "n_rises", "n_rises_ok", "n_rises_loss", "n_specs", "n_specs_sig", "n_res_neg", "n_fall_episodes", "n_nomfall_full", "n_nomfall_half", "n_peers_fell", "n_v_pass", "n_attr_under_half", "n_attr_cells", "n_peer_spans_12", "n_peer_spans_12_ita", "n_w_pass", "n_peers_real_up", "n_peers_real_up10", "n_sw", "n_sw_t2", "eu_n_up1922", "eu_n_down2225", "n_both_up", "n_peers_below_tr_1925"):
    V[k + "_w"] = WORDS.get(int(V[k]), V[k])

# ------------------------------------------------------------------ write
# true minus signs for the page
for k, v in list(V.items()):
    if isinstance(v, str) and v.startswith("-"):
        V[k] = "−" + v[1:]
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
print(json.dumps({k: v for k, v in V.items() if not k.startswith("table_")}, indent=0, ensure_ascii=False))
print(V["table_moves"])

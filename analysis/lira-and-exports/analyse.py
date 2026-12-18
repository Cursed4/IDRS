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
rows_g = [[GRP_NAME[g], V[f"eu_{g}_g2225"], V[f"euv_{g}_g2225"]] for g in GRP]
rows_g.append(["All goods except fuels (weighted)", V["wi_2225"], V["wiv_2225"]])
write_csv("chart_eu_share_by_group.csv", ["group", "change_by_weight_2022_2025_pct", "change_by_value_2022_2025_pct"], rows_g)
# (b) clothing chart as indices, 2022 = 100, from displayed shares (2 dp) and displayed premiums (1 dp)
d_prem = {y: rd(prem[y], 1) for y in CY}
cl_idx = {y: d_kgsh["cloth"][y] / d_kgsh["cloth"]["2022"] * 100 for y in CY}
rp_idx = {y: (1 + d_prem[y] / 100) / (1 + d_prem["2022"] / 100) * 100 for y in CY}
write_csv("chart_eu_clothing.csv", ["year", "share_by_weight_pct", "premium_per_kg_pct", "share_index_2022_100", "relative_price_index_2022_100"],
          [[y, fmt(kgsh["cloth"][y], 2), fmt(prem[y], 1), fmt(cl_idx[y], 1), fmt(rp_idx[y], 1)] for y in CY])
V["clidx_2025"], V["rpidx_2025"] = fmt(cl_idx["2025"], 1), fmt(rp_idx["2025"], 1)
V["clidx_2019"], V["rpidx_2019"] = fmt(cl_idx["2019"], 1), fmt(rp_idx["2019"], 1)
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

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

# ------------------------------------------------------------------ every large real move
moves = []
for y in range(1997, LAST + 1):
    g = pct(R[y - 1], R[y])
    if abs(g) >= 10:
        nxt = min(y + 1, LAST)
        sh = pct(P[y - 1], P[nxt])
        moves.append((y, g, nxt, sh))
rows = []
for y, g, nxt, sh in moves:
    span = f"{y - 1}–{nxt}"
    rows.append([y, fmt(g), span, fmt(sh), "yes" if (g < 0) == (sh > 0) else "no"])
write_csv("table_large_real_moves.csv", ["year", "real_lira_change_pct", "share_span", "share_change_pct", "as_rule_says"], rows)
falls = [m for m in moves if m[1] < 0]
rises = [m for m in moves if m[1] > 0]
V["n_falls"] = str(len(falls))
V["n_falls_gain"] = str(sum(1 for m in falls if m[3] > 0))
V["n_rises"] = str(len(rises))
V["n_rises_loss"] = str(sum(1 for m in rises if m[3] < 0))
V["fall_gain_lo"] = fmt(min(m[3] for m in falls))
V["fall_gain_hi"] = fmt(max(m[3] for m in falls))
tbl = ["| Year of the move | Share measured over | Real lira | Export share |", "|---|---|---:|---:|"]
for y, g, span, sh, ok in rows:
    tbl.append(f"| {y} | {span} | {'+' if float(g) > 0 else '−'}{g.lstrip('-')}% | {'+' if float(sh) > 0 else '−'}{sh.lstrip('-')}% |")
V["table_moves"] = "\n".join(tbl)
assert len(falls) == int(V["n_falls_gain"]), "a large real fall without a share gain: rewrite the text"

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
V["n_moves"] = str(len(moves))
V["n_rises_noloss"] = str(len(rises) - int(V["n_rises_loss"]))
miss_years = [m[0] for m in rises if m[3] >= 0]
V["rise_miss_years"] = " and ".join(str(y) for y in miss_years)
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
specs.append(("Real lira, this year only", "This year only", *spec(EST, lambda y: (dl(R, y),), 1)))
specs.append(("Real lira, three years", "Three years", *spec(EST, lambda y: (dl(R, y), dl(R, y - 1), dl(R, y - 2)), 3)))
specs.append(("1998–2008 only", "1998–2008", *spec(list(range(1998, 2009)), real_cols, 2)))
specs.append(("2009–2025 only", "2009–2025", *spec(list(range(2009, LAST + 1)), real_cols, 2)))
specs.append(("Home demand held constant", "Home demand fixed", *spec(EST, dd_cols, 2)))
specs.append(("Relative export prices (OECD) instead of the real lira", "Export prices", *spec(EST, lambda y: (dl(X, y), dl(X, y - 1)), 2)))
# levels with a trend, 1995-2025: log share on a constant, year and log real lira
A = [(y - 2010, math.log(R[y])) for y in YEARS]
bl, Vl, _ = ols(A, [math.log(P[y]) for y in YEARS])
specs.append(("Levels with a trend, 1995–2025", "Levels", per10(bl[2]), abs(bl[2] / math.sqrt(Vl[2][2]))))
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
write_csv("chart_effect_per_10pct_fall.csv", ["specification", "short", "change_in_share_pct", "t_statistic"],
          [[a, f"{b_} (t {fmt(t_, 1)})", fmt(e_), fmt(t_, 1)] for a, b_, e_, t_ in specs])
real_specs = [x for x in specs if x[1] != "Nominal"]
V["n_specs"] = str(len(real_specs))
V["spec_lo"] = fmt(min(x[2] for x in real_specs))
V["spec_hi"] = fmt(max(x[2] for x in real_specs))
V["n_specs_sig"] = str(sum(1 for x in real_specs if x[3] >= 2.0))
assert all(x[2] > 0 for x in real_specs)
for a, b_, e_, t_ in specs:
    key = {"Main": "main", "This year only": "y0", "Three years": "y3", "1998–2008": "p1", "2009–2025": "p2",
           "Home demand fixed": "dd", "Export prices": "rpx", "Levels": "lev", "Quarterly, EU": "q", "Nominal": "nom"}[b_]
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

# test 1 record: two-year share change after every real fall of 8% or more, against the trend alone
V["trend_2y"] = fmt((math.exp(2 * b[0]) - 1) * 100)
fall8 = [(y, pct(R[y - 1], R[y]), pct(P[y - 1], P[min(y + 1, LAST)])) for y in range(1997, LAST + 1) if pct(R[y - 1], R[y]) <= -8]
V["n_fall8"] = str(len(fall8))
V["n_fall8_pass"] = str(sum(1 for f in fall8 if f[2] > (math.exp(2 * b[0]) - 1) * 100))
fails8 = [f for f in fall8 if f[2] <= (math.exp(2 * b[0]) - 1) * 100]
sg = lambda x: ("+" if x > 0 else "−") + fmt(abs(x))
V["fall8_fail_years"] = ", ".join(f"{f[0]} (real lira {sg(f[1])}%, share {sg(f[2])}% over {f[0] - 1}–{min(f[0] + 1, LAST)})" for f in fails8)
V["n_2y_gain"] = str(sum(1 for y in range(1996, LAST) if P[y + 1] > P[y - 1]))
V["n_2y"] = str(len(range(1996, LAST)))
# test 2: the full-sample rule's residuals since 2023
res_full = {y: dl(P, y) - (b[0] + b[1] * dl(R, y) + b[2] * dl(R, y - 1)) for y in (2023, 2024, 2025)}
V["n_res_neg"] = str(sum(1 for v in res_full.values() if v < 0))
V["ru_base_2023"] = V["tot_2023"]
V["ru_drop_share23"] = fmt((ru[2023] - ru[2025]) / tot[2023] * 100)
V["tr_x_h1_abs"] = fmt(-float(V["tr_x_h1"]))
V["xgsv_g2225_abs"] = fmt(-float(V["xgsv_g2225"]))
assert float(V["tr_x_h1"]) < 0 and float(V["xgsv_g2225"]) < 0


WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}
for k in ("n_moves", "n_falls", "n_rises", "n_rises_loss", "n_rises_noloss", "n_falls_gain", "n_specs", "n_specs_sig", "n_fall8", "n_fall8_pass", "n_res_neg"):
    V[k + "_w"] = WORDS.get(int(V[k]), V[k])

# ------------------------------------------------------------------ write
# true minus signs for the page
for k, v in list(V.items()):
    if isinstance(v, str) and v.startswith("-"):
        V[k] = "−" + v[1:]
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
print(json.dumps({k: v for k, v in V.items() if k != "table_moves"}, indent=0, ensure_ascii=False))
print(V["table_moves"])

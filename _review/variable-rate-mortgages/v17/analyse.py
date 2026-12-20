#!/usr/bin/env python3
"""Do countries with variable-rate mortgages feel rate rises faster?

Reads the raw files in docs/data/variable-rate-mortgages/ (written by fetch.py) and writes the chart
and table CSVs next to them, plus content/analyses/variable-rate-mortgages/values.json.
Python standard library only. Run from the repository root:

    python analysis/variable-rate-mortgages/analyse.py

Design. The 19 countries that used the euro throughout the ECB's 2022-23 rises faced one policy rate.
They differ in how their mortgages are priced. Greece is left out because the ECB has not published its
rate on outstanding mortgages since April 2021; Croatia because it joined the euro in January 2023.
That leaves 18. A country's exposure is the average share of variable-rate loans (floating or fixed for
up to a year) in its new mortgage lending from 2003 (or the series' start) to December 2021, because the
loans outstanding in 2022 were made over those years.
"""
import csv
import json
import math
import os
import random

SLUG = "variable-rate-mortgages"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")

EA18 = ["AT", "BE", "CY", "DE", "EE", "ES", "FI", "FR", "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PT", "SI", "SK"]
NAMES = {"AT": "Austria", "BE": "Belgium", "CY": "Cyprus", "DE": "Germany", "EE": "Estonia", "ES": "Spain",
         "FI": "Finland", "FR": "France", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
         "LV": "Latvia", "MT": "Malta", "NL": "Netherlands", "PT": "Portugal", "SI": "Slovenia", "SK": "Slovakia"}
HI_CUT, LO_CUT = 85.0, 25.0          # group thresholds on the 2003-21 variable share, per cent
EXPO_END = "2021-12"
R0 = "2021-12"                        # base month for mortgage rates: before rates on new loans rose
R1 = "2023-12"                        # end of the window: three months after the ECB's last rise
RN = "2026-10"                        # latest month on file
P0, P1 = "2022-Q2", "2024-Q4"         # house prices and spending: the quarter before the first rise, and later
T_HIKE26_0 = "2025-12"                # before the 2026 rises (June and September 2026)
V = {}


def load(name):
    out = {}
    with open(os.path.join(DATA, name), newline="") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["series"], {}).setdefault(r["country"], {})[r["period"]] = float(r["value"])
    return out


def write_csv(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def r1(x):
    return round(x + 1e-12, 1) if x >= 0 else -round(-x + 1e-12, 1)


def r2(x):
    return round(x + 1e-12, 2) if x >= 0 else -round(-x + 1e-12, 2)


def fmt(x, d=1):
    """Text form of a number: a true minus sign for negatives, no "-0.0"."""
    s = f"{x:.{d}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    return s.replace("-", "\u2212")


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


def month_name(m):
    return f"{MONTHS[int(m[5:7]) - 1]} {m[:4]}"


WORDS = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine"}


def mean(xs):
    return sum(xs) / len(xs)


def corr(a, b):
    ma, mb = mean(a), mean(b)
    sa = math.sqrt(sum((x - ma) ** 2 for x in a))
    sb = math.sqrt(sum((y - mb) ** 2 for y in b))
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sa * sb)


def ranks(a):
    order = sorted(range(len(a)), key=lambda i: a[i])
    rk = [0.0] * len(a)
    i = 0
    while i < len(a):
        j = i
        while j + 1 < len(a) and a[order[j + 1]] == a[order[i]]:
            j += 1
        for k in range(i, j + 1):
            rk[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return rk


def solve(A, b):
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]


def inverse(A):
    n = len(A)
    cols = [solve(A, [1.0 if i == j else 0.0 for i in range(n)]) for j in range(n)]
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def ols(y, xs, hc3=False):
    """OLS with a constant; returns coefficients and classical (or HC3) standard errors."""
    n = len(y)
    X = [[1.0] + [x[i] for x in xs] for i in range(n)]
    k = len(X[0])
    XtX = [[sum(X[r][i] * X[r][j] for r in range(n)) for j in range(k)] for i in range(k)]
    Xty = [sum(X[r][i] * y[r] for r in range(n)) for i in range(k)]
    b = solve(XtX, Xty)
    res = [y[r] - sum(b[i] * X[r][i] for i in range(k)) for r in range(n)]
    s2 = sum(e * e for e in res) / (n - k)
    inv = inverse(XtX)
    se = [math.sqrt(s2 * inv[i][i]) for i in range(k)]
    if hc3:
        # HC3: residuals scaled by (1 - leverage), sandwich estimator
        lev = [sum(X[r][i] * inv[i][j] * X[r][j] for i in range(k) for j in range(k)) for r in range(n)]
        meat = [[sum(X[r][i] * X[r][j] * (res[r] / (1 - lev[r])) ** 2 for r in range(n)) for j in range(k)]
                for i in range(k)]
        cov = [[sum(inv[i][a] * meat[a][bb] * inv[bb][j] for a in range(k) for bb in range(k)) for j in range(k)]
               for i in range(k)]
        se = [math.sqrt(cov[i][i]) for i in range(k)]
    return b, se


def months(a, b):
    ya, ma = int(a[:4]), int(a[5:7])
    yb, mb = int(b[:4]), int(b[5:7])
    return (yb - ya) * 12 + (mb - ma)


def month_range(a, b):
    out, y, m = [], int(a[:4]), int(a[5:7])
    while f"{y}-{m:02d}" <= b:
        out.append(f"{y}-{m:02d}")
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


def quarter_months(q):
    y, n = q.split("-Q")
    return [f"{y}-{3 * (int(n) - 1) + i:02d}" for i in (1, 2, 3)]


T_STAT_975_16 = 2.120    # Student t, 97.5th percentile, 16 degrees of freedom (18 countries, slope and constant)
T_STAT_975_15 = 2.131    # 15 degrees of freedom (one control added)


# ---------------------------------------------------------------- load
mir = load("raw_ecb_mir_rates.csv")
ro, rn = mir["rate_outstanding"], mir["rate_new"]
vshare = load("raw_ecb_variable_share.csv")["variable_share_new"]
loans = load("raw_ecb_housing_loans.csv")
hpi = load("raw_eurostat_hpi.csv")["hpi_2015_100"]
hicp = load("raw_eurostat_hicp.csv")["hicp_2025_100"]
cons = load("raw_eurostat_consumption.csv")["hh_consumption_clv10_meur"]
dsr = load("raw_bis_dsr.csv")["dsr_households"]
gdp = load("raw_eurostat_gdp.csv")["gdp_clv10_meur"]          # added in the first revision (growth control)
dfr_changes = sorted(load("raw_ecb_dfr.csv")["deposit_facility_rate"]["U2"].items())


def dfr_month_end(m):
    """Deposit facility rate in force on the last day of month m."""
    rate = None
    for d, v in dfr_changes:
        if d[:7] <= m:
            rate = v
    return rate


def qcpi(c, q):
    return mean([hicp[c][m] for m in quarter_months(q)])


def real_hp(c, q):
    return hpi[c][q] / qcpi(c, q)


# ---------------------------------------------------------------- exposure and groups
expo = {}
expo_n = {}
expo_start = {}
for c in EA18:
    ks = sorted(k for k in vshare[c] if k <= EXPO_END)
    expo[c] = mean([vshare[c][k] for k in ks])
    expo_n[c] = len(ks)
    expo_start[c] = ks[0]
gaps_ = []
for c in EA18 + ["GR"]:
    ks = sorted(k for k in vshare.get(c, {}) if k <= EXPO_END)
    if ks:
        full = len(month_range(ks[0], EXPO_END))
        if len(ks) < full:
            gaps_.append(f"{NAMES.get(c, 'Greece')} {len(ks)} of {full}")
V["share_gaps"] = "; ".join(gaps_)
expo1521 = {c: mean([v for k, v in vshare[c].items() if "2015-01" <= k <= EXPO_END]) for c in EA18}
HI = sorted([c for c in EA18 if expo[c] >= HI_CUT], key=lambda c: -expo[c])
LO = sorted([c for c in EA18 if expo[c] <= LO_CUT], key=lambda c: -expo[c])
MID = sorted([c for c in EA18 if c not in HI and c not in LO], key=lambda c: -expo[c])
ORDER = sorted(EA18, key=lambda c: -expo[c])
V["hi_n"], V["lo_n"], V["n_countries"] = str(len(HI)), str(len(LO)), str(len(EA18))
V["hi_names"] = ", ".join(NAMES[c] for c in HI[:-1]) + " and " + NAMES[HI[-1]]
V["lo_names"] = ", ".join(NAMES[c] for c in LO[:-1]) + " and " + NAMES[LO[-1]]
V["hi_expo_min"] = fmt(min(expo[c] for c in HI), 1)
V["hi_cut"], V["lo_cut"] = fmt(HI_CUT, 0), fmt(LO_CUT, 0)
V["lo_expo_max"] = fmt(max(expo[c] for c in LO), 1)
for c in EA18:
    V[f"expo_{c}"] = fmt(expo[c], 0)
    V[f"expo1521_{c}"] = fmt(expo1521[c], 0)
assert len(HI) == 6 and len(LO) == 5, (HI, LO)

# ---------------------------------------------------------------- the lead chart: group rates
lead_months = month_range("2021-01", RN)
rows = []
grp = {}
for m in lead_months:
    h3, lo3 = mean([ro[c][m] for c in HI]), mean([ro[c][m] for c in LO])
    h, lo = r2(h3), r2(lo3)
    d = dfr_month_end(m)
    grp[m] = (h, lo)
    rows.append([m, f"{h:.2f}", f"{lo:.2f}", f"{d:.2f}"])
write_csv("chart_lead_rates.csv", ["month", "variable_rate_countries", "fixed_rate_countries", "ecb_deposit_rate"], rows)

hi0, lo0 = grp[R0]
hi1, lo1 = grp[R1]
hin, lon = grp[RN]
V["hi_r0"], V["lo_r0"] = fmt(hi0, 2), fmt(lo0, 2)
V["hi_r1"], V["lo_r1"] = fmt(hi1, 2), fmt(lo1, 2)
V["hi_rn"], V["lo_rn"] = fmt(hin, 2), fmt(lon, 2)
V["hi_rise"] = fmt(hi1 - hi0, 2)
V["lo_rise"] = fmt(lo1 - lo0, 2)
V["rise_ratio"] = fmt((hi1 - hi0) / (lo1 - lo0), 0)
hi_pk = max((m for m in lead_months if m >= R0), key=lambda m: (grp[m][0], m))
V["hi_peak"], V["hi_peak_month"] = fmt(grp[hi_pk][0], 2), month_name(hi_pk)
V["hi_fall_since_peak"] = fmt(grp[hi_pk][0] - grp["2025-12"][0], 2)
V["lo_rise_now"] = fmt(lon - lo0, 2)
V["hi_rise_now"] = fmt(hin - hi0, 2)
V["lo_rise_since_r1"] = fmt(lon - lo1, 2)
V["gap_r1"] = fmt(hi1 - lo1, 2)
V["gap_rn"] = fmt(hin - lon, 2)
# the ECB's rises
d_before, d_top = dfr_month_end("2022-06"), dfr_month_end("2023-09")
V["dfr_before"], V["dfr_top"], V["dfr_rise"] = fmt(d_before, 1), fmt(d_top, 1), fmt(d_top - d_before, 1)
V["dfr_low25"] = fmt(dfr_month_end("2025-12"), 1)
V["dfr_now"] = fmt(dfr_month_end(RN), 1)
V["hi_pass_r1"] = fmt(100 * (hi1 - hi0) / (d_top - d_before), 0)
V["lo_pass_r1"] = fmt(100 * (lo1 - lo0) / (d_top - d_before), 0)


# speed: months from the first rise (July 2022) until the group rate had covered half its rise to December 2023
def half_month(series_idx):
    target = grp[R0][series_idx] + (grp[R1][series_idx] - grp[R0][series_idx]) / 2
    return next(m for m in lead_months if m >= R0 and grp[m][series_idx] >= target)


V["hi_half_month"] = month_name(half_month(0))
V["hi_half_after"] = WORDS.get(months("2022-07", half_month(0)), str(months("2022-07", half_month(0))))
# months after the first rise until the fixed-rate group's rate had risen by as much as the variable group's did by 2022-12
V["hi_rise_2022"] = fmt(grp["2022-12"][0] - hi0, 2)
V["lo_rise_2022"] = fmt(grp["2022-12"][1] - lo0, 2)
V["lo_r_dec22"], V["hi_r_dec22"] = fmt(grp["2022-12"][1], 2), fmt(grp["2022-12"][0], 2)

# rates on new loans, by group (in the text)
nhi0, nlo0 = mean([rn[c][R0] for c in HI]), mean([rn[c][R0] for c in LO])
nhi1, nlo1 = mean([rn[c][R1] for c in HI]), mean([rn[c][R1] for c in LO])
nhin, nlon = mean([rn[c][RN] for c in HI]), mean([rn[c][RN] for c in LO])
V["hi_new_r0"], V["lo_new_r0"] = fmt(nhi0, 2), fmt(nlo0, 2)
V["hi_new_r1"], V["lo_new_r1"] = fmt(nhi1, 2), fmt(nlo1, 2)
V["hi_new_rise"] = fmt(r2(nhi1) - r2(nhi0), 2)
V["lo_new_rise"] = fmt(r2(nlo1) - r2(nlo0), 2)
V["lo_new_rn"] = fmt(nlon, 2)
V["lo_gap_new_stock_rn"] = fmt(r2(nlon) - lon, 2)
# the base month: the euro-area rate on new mortgages was at its low in the months before
u2_low = min((m for m in rn["U2"] if "2020-01" <= m <= "2022-06"), key=lambda m: (rn["U2"][m], m))
lows = [m for m in sorted(rn["U2"]) if "2020-01" <= m <= "2022-06" and rn["U2"][m] == rn["U2"][u2_low]]
names_ = [MONTHS[int(m[5:7]) - 1] for m in lows[:-1]] + [month_name(lows[-1])]
V["u2_new_low_months"] = names_[0] if len(names_) == 1 else ", ".join(names_[:-1]) + " and " + names_[-1]
V["u2_new_low_month"], V["u2_new_low"] = month_name(u2_low), fmt(rn["U2"][u2_low], 2)
V["u2_new_r0"] = fmt(rn["U2"][R0], 2)

# extra interest on a loan of EUR 100,000, January 2022 to the latest month, at each group's average rate
extra = {}
for i, g in ((0, "hi"), (1, "lo")):
    base = grp[R0][i]
    extra[g] = sum((grp[m][i] - base) / 100 / 12 * 100000 for m in month_range("2022-01", RN))
V["extra_hi"] = f"{round(extra['hi'], -2):,.0f}"
V["extra_lo"] = f"{round(extra['lo'], -2):,.0f}"
V["extra_ratio"] = fmt(round(extra["hi"], -2) / round(extra["lo"], -2), 1)
V["extra_months"] = str(len(month_range("2022-01", RN)))

# the 2026 rises
V["hi_r_dec25"], V["lo_r_dec25"] = fmt(grp[T_HIKE26_0][0], 2), fmt(grp[T_HIKE26_0][1], 2)
V["hi_rise_26"] = fmt(hin - grp[T_HIKE26_0][0], 2)
V["lo_rise_26"] = fmt(lon - grp[T_HIKE26_0][1], 2)
V["hi_r_may26"], V["lo_r_may26"] = fmt(grp["2026-05"][0], 2), fmt(grp["2026-05"][1], 2)
V["hi_rise_may26"] = fmt(hin - grp["2026-05"][0], 2)
V["lo_rise_may26"] = fmt(lon - grp["2026-05"][1], 2)
V["dfr_rise_26"] = fmt(dfr_month_end(RN) - dfr_month_end(T_HIKE26_0), 2)

# ---------------------------------------------------------------- per country: rates
crow = []
cdat = {}
for c in EA18:
    d = {}
    d["stock_rise"] = r2(ro[c][R1] - ro[c][R0])
    d["new_rise"] = r2(rn[c][R1] - rn[c][R0])
    d["stock_rise_now"] = r2(ro[c][RN] - ro[c][R0])
    cdat[c] = d
for c in ORDER:
    lab = f"{NAMES[c]} ({fmt(expo[c], 0)}%)"
    crow.append([lab, c, f"{cdat[c]['stock_rise']:.2f}", f"{cdat[c]['new_rise']:.2f}"])
write_csv("chart_rates_by_country.csv", ["country", "short", "existing_loans_pp", "new_loans_pp"], crow)
V["stock_rise_hi_min"] = fmt(min(cdat[c]["stock_rise"] for c in HI), 2)
V["stock_rise_hi_max"] = fmt(max(cdat[c]["stock_rise"] for c in HI), 2)
V["stock_rise_lo_min"] = fmt(min(cdat[c]["stock_rise"] for c in LO), 2)
V["stock_rise_lo_max"] = fmt(max(cdat[c]["stock_rise"] for c in LO), 2)
V["new_rise_min"] = fmt(min(cdat[c]["new_rise"] for c in EA18 if c != "MT"), 2)
V["new_rise_max"] = fmt(max(cdat[c]["new_rise"] for c in EA18 if c != "MT"), 2)
V["new_rise_hi_mean"] = fmt(mean([cdat[c]["new_rise"] for c in HI]), 2)
V["new_rise_lo_mean"] = fmt(mean([cdat[c]["new_rise"] for c in LO]), 2)
V["mt_stock_rise"] = fmt(cdat["MT"]["stock_rise"], 2)
V["mt_new_rise"] = fmt(cdat["MT"]["new_rise"], 2)
X = [expo[c] for c in EA18]
V["corr_expo_stock"] = fmt(corr(X, [cdat[c]["stock_rise"] for c in EA18]), 2)
V["corr_expo_new"] = fmt(corr(X, [cdat[c]["new_rise"] for c in EA18]), 2)
xs_nm = [c for c in EA18 if c != "MT"]
V["corr_expo_stock_xmt"] = fmt(corr([expo[c] for c in xs_nm], [cdat[c]["stock_rise"] for c in xs_nm]), 2)
for c in EA18:
    V[f"stock_rise_{c}"] = fmt(cdat[c]["stock_rise"], 2)
    V[f"new_rise_{c}"] = fmt(cdat[c]["new_rise"], 2)

# ---------------------------------------------------------------- house prices, spending, lending
for c in EA18:
    d = cdat[c]
    base = real_hp(c, P0)
    d["hp_raw"] = 100 * (real_hp(c, P1) / base - 1)
    d["hp"] = r1(d["hp_raw"])
    qs = [q for q in sorted(hpi[c]) if P0 <= q <= P1]
    tq = min(qs, key=lambda q: real_hp(c, q))
    d["hp_trough"] = r1(100 * (real_hp(c, tq) / base - 1))
    d["hp_trough_q"] = tq
    d["hp_nom"] = r1(100 * (hpi[c][P1] / hpi[c][P0] - 1))
    d["hp_from21"] = r1(100 * (real_hp(c, P1) / real_hp(c, "2021-Q4") - 1))
    d["hp_latest"] = r1(100 * (real_hp(c, "2026-Q2") / base - 1))
    d["cons_raw"] = 100 * (cons[c][P1] / cons[c][P0] - 1)
    d["cons"] = r1(d["cons_raw"])
    d["pre"] = 100 * ((cons[c]["2019-Q4"] / cons[c]["2015-Q1"]) ** (4 / 19) - 1)   # 19 quarters, a yearly rate
    d["run"] = r1(100 * (real_hp(c, P0) / real_hp(c, "2015-Q1") - 1))
    g = loans["growth_yoy_pct"][c]
    d["loan_g0"], d["loan_g1"] = r1(g["2022-06"]), r1(g["2023-12"])
    d["loan_dg"] = r1(g["2023-12"] - g["2022-06"])

rows = []
for c in ORDER:
    d = cdat[c]
    rows.append([f"{NAMES[c]} ({fmt(expo[c], 0)}%)", c, f"{d['hp']:.1f}"])
write_csv("chart_house_prices_by_country.csv", ["country", "short", "real_house_prices_pct"], rows)

hp = [cdat[c]["hp_raw"] for c in EA18]     # correlations and fits use unrounded changes
RNG = max(X) - min(X)                       # the sample's range of variable shares (about 85 points)
V["expo_range"] = fmt(RNG, 0)
b, se = ols(hp, [X])
V["hp_slope85"] = fmt(b[1] * RNG, 1)          # difference implied by 85 points of variable share
V["hp_slope85_lo"] = fmt((b[1] - T_STAT_975_16 * se[1]) * RNG, 1)
V["hp_slope85_hi"] = fmt((b[1] + T_STAT_975_16 * se[1]) * RNG, 1)
V["hp_corr"] = fmt(corr(X, hp), 2)
V["hp_spearman"] = fmt(corr(ranks(X), ranks(hp)), 2)
pre = [cdat[c]["pre"] for c in EA18]
b2, se2 = ols(hp, [X, pre])
V["hp_slope85_ctrl"] = fmt(b2[1] * RNG, 1)
V["hp_slope85_ctrl_lo"] = fmt((b2[1] - T_STAT_975_15 * se2[1]) * RNG, 1)
V["hp_slope85_ctrl_hi"] = fmt((b2[1] + T_STAT_975_15 * se2[1]) * RNG, 1)
V["hp_slope85_ctrl_lo_abs"] = fmt(-((b2[1] - T_STAT_975_15 * se2[1]) * RNG), 0)
V["hp_pre_coef"] = fmt(b2[2], 1)
b3, se3 = ols(hp, [X, pre], hc3=True)
V["hp_slope85_ctrl_hc3_lo"] = fmt((b3[1] - T_STAT_975_15 * se3[1]) * RNG, 1)
V["hp_slope85_ctrl_hc3_hi"] = fmt((b3[1] + T_STAT_975_15 * se3[1]) * RNG, 1)
# adding the rise in rates on new loans as a second control
bn, sen = ols(hp, [X, pre, [cdat[c]["new_rise"] for c in EA18]])
V["hp_slope85_ctrl_new"] = fmt(bn[1] * RNG, 1)
V["hp_slope85_ctrl_new_lo"] = fmt((bn[1] - 2.145 * sen[1]) * RNG, 1)      # t(14), 97.5%
V["hp_slope85_ctrl_new_hi"] = fmt((bn[1] + 2.145 * sen[1]) * RNG, 1)
# exposure measured over later windows of new lending
for tag, a in (("1521", "2015-01"), ("1821", "2018-01")):
    ex = [mean([v for k, v in vshare[c].items() if a <= k <= EXPO_END]) for c in EA18]
    be, see = ols(hp, [ex, pre])
    rg = max(ex) - min(ex)                  # each measure scaled by its own range
    V[f"hp_slope85_ctrl_{tag}"] = fmt(be[1] * rg, 1)
    V[f"hp_slope85_ctrl_{tag}_lo"] = fmt((be[1] - T_STAT_975_15 * see[1]) * rg, 1)
    V[f"hp_slope85_ctrl_{tag}_hi"] = fmt((be[1] + T_STAT_975_15 * see[1]) * rg, 1)
    V[f"expo_range_{tag}"] = fmt(rg, 0)
# without the fast-converging economies (the Baltic states, Cyprus and Malta): 13 countries
CONV = ["EE", "LV", "LT", "CY", "MT"]
rest = [c for c in EA18 if c not in CONV]
V["rest_n"] = str(len(rest))
br, ser = ols([cdat[c]["hp_raw"] for c in rest], [[expo[c] for c in rest], [cdat[c]["pre"] for c in rest]])
V["hp_slope85_rest"] = fmt(br[1] * RNG, 1)
V["hp_slope85_rest_lo"] = fmt((br[1] - 2.228 * ser[1]) * RNG, 1)          # t(10), 97.5%
V["hp_slope85_rest_hi"] = fmt((br[1] + 2.228 * ser[1]) * RNG, 1)
# leave one country out: the smallest controlled slope
loo = []
for c0 in EA18:
    cs0 = [c for c in EA18 if c != c0]
    bl, _ = ols([cdat[c]["hp_raw"] for c in cs0], [[expo[c] for c in cs0], [cdat[c]["pre"] for c in cs0]])
    loo.append((bl[1] * RNG, c0))
V["hp_loo_min"], V["hp_loo_min_c"] = fmt(min(loo)[0], 1), NAMES[min(loo)[1]]
# leave two out: the pair whose removal moves the estimate most
import itertools
lt = []
for pair in itertools.combinations(EA18, 2):
    cs0 = [c for c in EA18 if c not in pair]
    bl, _ = ols([cdat[c]["hp_raw"] for c in cs0], [[expo[c] for c in cs0], [cdat[c]["pre"] for c in cs0]])
    lt.append((bl[1] * RNG, pair))
lt.sort()
V["hp_lto_min"] = fmt(lt[0][0], 1)
V["hp_lto_min_c"] = " and ".join(NAMES[c] for c in lt[0][1])
V["hp_lto_neg_n"] = str(sum(1 for v, _ in lt if v < 0))
V["hp_lto_n"] = str(len(lt))
lth = []
for tri in itertools.combinations(EA18, 3):
    cs0 = [c for c in EA18 if c not in tri]
    bl, _ = ols([cdat[c]["hp_raw"] for c in cs0], [[expo[c] for c in cs0], [cdat[c]["pre"] for c in cs0]])
    lth.append((bl[1] * RNG, tri))
lth.sort()
V["hp_l3o_min"] = fmt(lth[0][0], 1)
V["hp_l3o_min_c"] = ", ".join(NAMES[c] for c in lth[0][1][:-1]) + " and " + NAMES[lth[0][1][-1]]
# the realised rise in rates on existing loans as the measure of exposure
sr = [cdat[c]["stock_rise"] for c in EA18]
bs, ses = ols(hp, [sr, pre])
V["hp_per_pt_stock"] = fmt(bs[1], 1)
V["hp_per_pt_stock_lo"] = fmt(bs[1] - T_STAT_975_15 * ses[1], 1)
V["hp_per_pt_stock_hi"] = fmt(bs[1] + T_STAT_975_15 * ses[1], 1)
V["hp_corr_new_xmt"] = fmt(corr([cdat[c]["new_rise"] for c in EA18 if c != "MT"], [cdat[c]["hp_raw"] for c in EA18 if c != "MT"]), 2)
V["hp_corr_pre"] = fmt(corr(pre, hp), 2)
V["hp_corr_new"] = fmt(corr([cdat[c]["new_rise"] for c in EA18], hp), 2)
V["hp_corr_stock"] = fmt(corr([cdat[c]["stock_rise"] for c in EA18], hp), 2)
V["hp_corr_run"] = fmt(corr([cdat[c]["run"] for c in EA18], hp), 2)
V["hp_corr_trough"] = fmt(corr(X, [cdat[c]["hp_trough"] for c in EA18]), 2)
V["hp_corr_nom"] = fmt(corr(X, [cdat[c]["hp_nom"] for c in EA18]), 2)
V["hp_corr_from21"] = fmt(corr(X, [cdat[c]["hp_from21"] for c in EA18]), 2)
V["hp_corr_1521"] = fmt(corr([expo1521[c] for c in EA18], hp), 2)
V["hp_corr_latest"] = fmt(corr(X, [cdat[c]["hp_latest"] for c in EA18]), 2)
# group means (displayed to one decimal; differences from the displayed figures)
hp_hi = r1(mean([cdat[c]["hp"] for c in HI]))
hp_lo = r1(mean([cdat[c]["hp"] for c in LO]))
V["hp_hi"], V["hp_lo"], V["hp_gap"] = fmt(hp_hi), fmt(hp_lo), fmt(hp_hi - hp_lo)
V["hp_lo_abs"] = fmt(-hp_lo)
# weighted by each country's stock of mortgages in December 2021 (BSI)
wst = {c: loans["stock_eur_m"][c]["2021-12"] for c in EA18}
def wmean(cs, f):
    return sum(wst[c] * f(c) for c in cs) / sum(wst[c] for c in cs)
w_hp_hi, w_hp_lo = wmean(HI, lambda c: cdat[c]["hp_raw"]), wmean(LO, lambda c: cdat[c]["hp_raw"])
w_r_hi = wmean(HI, lambda c: ro[c][R1] - ro[c][R0])
w_r_lo = wmean(LO, lambda c: ro[c][R1] - ro[c][R0])
V["w_hp_hi"], V["w_hp_lo"] = fmt(w_hp_hi), fmt(w_hp_lo)
V["w_r_hi"], V["w_r_lo"] = fmt(w_r_hi, 2), fmt(w_r_lo, 2)
assert (w_r_hi - w_r_lo) > (hi1 - hi0) - (lo1 - lo0) and (w_hp_hi - w_hp_lo) > (hp_hi - hp_lo)
V["hp_gap_abs"] = fmt(hp_hi - hp_lo)
assert hp_lo < 0 < hp_hi
V["hp_tr_hi"] = fmt(-r1(mean([cdat[c]["hp_trough"] for c in HI])))      # shown as a fall
V["hp_tr_lo"] = fmt(-r1(mean([cdat[c]["hp_trough"] for c in LO])))
n_hi_fell = sum(1 for c in HI if cdat[c]["hp"] < 0)
n_lo_fell = sum(1 for c in LO if cdat[c]["hp"] < 0)
V["hp_hi_fell_n"], V["hp_lo_fell_n"] = WORDS[n_hi_fell], WORDS[n_lo_fell]
for c in EA18:
    V[f"hp_{c}"] = fmt(cdat[c]["hp"])
    V[f"hp_abs_{c}"] = fmt(abs(cdat[c]["hp"]))
    V[f"hp_latest_{c}"] = fmt(cdat[c]["hp_latest"])
    V[f"hp_trough_{c}"] = fmt(cdat[c]["hp_trough"])
    V[f"hp_trough_q_{c}"] = cdat[c]["hp_trough_q"].replace("-", " ")
    V[f"cons_{c}"] = fmt(cdat[c]["cons"])
    V[f"pre_{c}"] = fmt(cdat[c]["pre"], 1)
    V[f"loan_g1_{c}"] = fmt(cdat[c]["loan_g1"])
    V[f"run_{c}"] = fmt(cdat[c]["run"])
# slower-growing economies only: pre-2020 spending growth below the euro area's own
ea_pre = 100 * ((cons["EA20"]["2019-Q4"] / cons["EA20"]["2015-Q1"]) ** (4 / 19) - 1)
V["ea_pre"] = fmt(ea_pre, 1)
mature = [c for c in EA18 if cdat[c]["pre"] < ea_pre]
V["mature_names"] = ", ".join(NAMES[c] for c in sorted(mature, key=lambda c: -expo[c]))
V["mature_n"] = WORDS[len(mature)]
V["mature_n_lo"] = fmt(min(expo[c] for c in mature), 0)
V["mature_corr"] = fmt(corr([expo[c] for c in mature], [cdat[c]["hp"] for c in mature]), 2)
# the same with the two countries just above that line (Germany and the Netherlands, 2.0% a year) added
mature2 = [c for c in EA18 if cdat[c]["pre"] < 2.05]
assert sorted(set(mature2) - set(mature)) == ["DE", "NL"], mature2
V["mature2_corr"] = fmt(corr([expo[c] for c in mature2], [cdat[c]["hp"] for c in mature2]), 2)

# group paths of real house prices (for the text and a table)
rows = []
for q in sorted(hpi["FI"]):
    if q < "2021-Q1" or q > "2026-Q2":
        continue
    h = mean([real_hp(c, q) / real_hp(c, P0) for c in HI]) * 100
    lo = mean([real_hp(c, q) / real_hp(c, P0) for c in LO]) * 100
    rows.append([q, f"{h:.1f}", f"{lo:.1f}"])
gq = {r[0]: (float(r[1]), float(r[2])) for r in rows}
after = [q for q in gq if q > P0]
V["hi_above_lo_quarters"] = str(sum(1 for q in after if gq[q][0] > gq[q][1]))
V["quarters_after_p0"] = str(len(after))
for q in ("2022-Q4", "2023-Q4", "2026-Q2"):
    V[f"ghp_hi_{q}"], V[f"ghp_lo_{q}"] = fmt(gq[q][0]), fmt(gq[q][1])
write_csv("table_house_prices_groups.csv", ["quarter", "variable_rate_countries", "fixed_rate_countries"], rows)

# spending
cs = [cdat[c]["cons"] for c in EA18]
V["cons_corr"] = fmt(corr(X, cs), 2)
V["cons_corr_stock"] = fmt(corr([cdat[c]["stock_rise"] for c in EA18], cs), 2)
bc, sec = ols(cs, [[cdat[c]["stock_rise"] for c in EA18], pre])
V["cons_stock_coef"] = fmt(bc[1], 1)
V["cons_stock_lo"] = fmt(bc[1] - T_STAT_975_15 * sec[1], 1)
V["cons_stock_hi"] = fmt(bc[1] + T_STAT_975_15 * sec[1], 1)
V["cons_hi"] = fmt(r1(mean([cdat[c]["cons"] for c in HI])))
def median(xs):
    xs = sorted(xs)
    n = len(xs)
    return xs[n // 2] if n % 2 else (xs[n // 2 - 1] + xs[n // 2]) / 2
V["cons_hi_med"] = fmt(median([cdat[c]["cons_raw"] for c in HI]))
V["cons_lo_med"] = fmt(median([cdat[c]["cons_raw"] for c in LO]))
V["cons_hi_fell_n"] = WORDS.get(sum(1 for c in HI if cdat[c]["cons"] < 0), "none")
V["cons_lo_fell_n"] = WORDS.get(sum(1 for c in LO if cdat[c]["cons"] < 0), "none")
gap_stock = r2(mean([cdat[c]["stock_rise"] for c in HI])) - r2(mean([cdat[c]["stock_rise"] for c in LO]))
V["stock_gap_grp"] = fmt(gap_stock, 2)
V["cons_implied"] = fmt(float(fmt(bc[1], 1).replace("\u2212", "-")) * float(fmt(gap_stock, 2)), 1)
V["cons_lo"] = fmt(r1(mean([cdat[c]["cons"] for c in LO])))
# lending
V["loan_corr"] = fmt(corr(X, [cdat[c]["loan_dg"] for c in EA18]), 2)
V["loan_dg_hi"] = fmt(-r1(mean([cdat[c]["loan_dg"] for c in HI])))      # shown as a slowdown
V["loan_dg_lo"] = fmt(-r1(mean([cdat[c]["loan_dg"] for c in LO])))
assert all(cdat[c]["loan_dg"] < 0 for c in HI + LO)

rows = []
for c in ORDER:
    d = cdat[c]
    grp_name = "variable" if c in HI else ("fixed" if c in LO else "middle")
    rows.append([NAMES[c], c, grp_name, fmt(expo[c], 1), expo_start[c], str(expo_n[c]), fmt(expo1521[c], 1),
                 f"{ro[c][R0]:.2f}", f"{ro[c][R1]:.2f}", f"{ro[c][RN]:.2f}", f"{rn[c][R0]:.2f}", f"{rn[c][R1]:.2f}",
                 f"{d['stock_rise']:.2f}", f"{d['new_rise']:.2f}", f"{d['hp']:.1f}", f"{d['hp_trough']:.1f}",
                 d["hp_trough_q"], f"{d['hp_nom']:.1f}", f"{d['hp_latest']:.1f}", f"{d['cons']:.1f}",
                 f"{d['pre']:.2f}", f"{d['run']:.1f}", f"{d['loan_g0']:.1f}", f"{d['loan_g1']:.1f}"])
write_csv("table_countries.csv",
          ["country", "code", "group", "variable_share_2003_21_pct", "share_series_start", "share_months",
           "variable_share_2015_21_pct", "rate_existing_2021_12", "rate_existing_2023_12", "rate_existing_2026_10",
           "rate_new_2021_12", "rate_new_2023_12", "rise_existing_pp", "rise_new_pp",
           "real_house_prices_2022q2_2024q4_pct", "real_house_prices_trough_pct", "trough_quarter",
           "nominal_house_prices_2022q2_2024q4_pct", "real_house_prices_2022q2_2026q2_pct",
           "real_household_spending_2022q2_2024q4_pct", "spending_growth_2015_19_pct_a_year",
           "real_house_prices_2015q1_2022q2_pct", "housing_loan_growth_2022_06_pct", "housing_loan_growth_2023_12_pct"],
          rows)

# ---------------------------------------------------------------- debt service (BIS, eight countries)
DSR_C = ["FI", "PT", "ES", "IT", "NL", "BE", "DE", "FR"]
rows = []
qs = sorted(q for q in dsr["FI"] if "2019-Q1" <= q)
for q in qs:
    rows.append([q] + [f"{dsr[c][q]:.1f}" for c in ("FI", "PT", "DE")])
write_csv("chart_debt_service.csv", ["quarter", "finland", "portugal", "germany"], rows)
for c in DSR_C:
    base = dsr[c]["2021-Q4"]
    pk_q = max((q for q in dsr[c] if "2022-Q1" <= q <= "2024-Q4"), key=lambda q: (dsr[c][q], [-ord(ch) for ch in q]))
    V[f"dsr0_{c}"] = fmt(base, 1)
    V[f"dsrpk_{c}"] = fmt(dsr[c][pk_q], 1)
    V[f"dsrpk_q_{c}"] = pk_q.replace("-", " ")
    V[f"dsr_rise_{c}"] = fmt(dsr[c][pk_q] - base, 1)
    V[f"dsr_last_{c}"] = fmt(dsr[c][max(dsr[c])], 1)
V["dsr_last_q"] = max(dsr["FI"]).replace("-", " ")
V["dsr_fi_pk_quarters"] = " and ".join(q.replace("-", " ") for q in sorted(dsr["FI"]) if "2022-Q1" <= q <= "2024-Q4" and dsr["FI"][q] == max(v for k, v in dsr["FI"].items() if "2022-Q1" <= k <= "2024-Q4"))
V["dsr_pt_pk_quarters"] = " and ".join(q.replace("-", " ") for q in sorted(dsr["PT"]) if "2022-Q1" <= q <= "2024-Q4" and dsr["PT"][q] == max(v for k, v in dsr["PT"].items() if "2022-Q1" <= k <= "2024-Q4"))
V["dsr_de_max_after21"] = fmt(max(v for k, v in dsr["DE"].items() if k >= "2022-Q1"), 1)
assert max(v for k, v in dsr["DE"].items() if k >= "2022-Q1") <= dsr["DE"]["2021-Q4"]
V["dsr_corr"] = fmt(corr([expo[c] for c in DSR_C], [dsr[c][max((q for q in dsr[c] if "2022-Q1" <= q <= "2024-Q4"), key=lambda q: (dsr[c][q], q))] - dsr[c]["2021-Q4"] for c in DSR_C]), 2)

# ---------------------------------------------------------------- the test: how often have the two groups' real house prices
# parted by 3 points or more over four quarters? (2006 to 2026, every four-quarter window on file)
diffs = []
allq = sorted(q for q in hpi["FI"] if q >= "2006-Q1")
for i in range(len(allq) - 4):
    q0, q1 = allq[i], allq[i + 4]
    try:
        h = mean([real_hp(c, q1) / real_hp(c, q0) for c in HI]) * 100 - 100
        lo = mean([real_hp(c, q1) / real_hp(c, q0) for c in LO]) * 100 - 100
    except KeyError:
        continue
    diffs.append((q0, q1, h - lo))
V["test_windows"] = str(len(diffs))
V["test_first_window"] = diffs[0][0].replace("-", " ")
V["test_le3"] = str(sum(1 for d in diffs if d[2] <= -3))
V["test_le3_since2012"] = str(sum(1 for d in diffs if d[2] <= -3 and d[0] >= "2012-Q1"))
V["test_windows_since2012"] = str(sum(1 for d in diffs if d[0] >= "2012-Q1"))
since22 = [d for d in diffs if d[0] >= "2022-Q2"]
V["test_min_since22"] = fmt(min(d[2] for d in since22), 1)
V["test_min_since22_q"] = min(since22, key=lambda d: d[2])[0].replace("-", " ")
bad = [d for d in diffs if d[2] <= -3]
V["test_le3_from_first"], V["test_le3_from_last"] = bad[0][0].replace("-", " "), bad[-1][0].replace("-", " ")
# the Baltic states' own real house prices over the worst of those spans
for c in ("EE", "LV", "LT"):
    V[f"baltic_0809_{c}"] = fmt(-(100 * (real_hp(c, "2009-Q3") / real_hp(c, "2008-Q3") - 1)), 0)
def gap_without(q0, q1, drop):
    h = mean([real_hp(c, q1) / real_hp(c, q0) for c in HI if c != drop]) * 100 - 100
    lo = mean([real_hp(c, q1) / real_hp(c, q0) for c in LO if c != drop]) * 100 - 100
    return h - lo
rows = []
robust = []
for a, b_, d in diffs:
    worst = max(gap_without(a, b_, c) for c in HI + LO)    # the least adverse gap with any one country left out
    rows.append([a, b_, f"{d:.2f}", f"{worst:.2f}"])
    if worst <= -3:
        robust.append(a)
write_csv("table_test_windows.csv", ["from", "to", "variable_minus_fixed_pts", "least_adverse_leaving_one_out_pts"], rows)
V["test_robust_n"] = str(len(robust))
V["test_robust_since2012"] = str(sum(1 for a in robust if a >= "2012-Q1"))
V["test_robust_first"], V["test_robust_last"] = robust[0].replace("-", " "), robust[-1].replace("-", " ")
sd = [d for a, b_, d in diffs if a >= "2012-Q1"]
m_ = mean(sd)
V["test_sd_all"] = fmt(math.sqrt(sum((d - mean([x[2] for x in diffs])) ** 2 for _, _, d in diffs) / (len(diffs) - 1)), 1)
yr = [(a, d) for a, b_, d in diffs if a.endswith("Q2")]
V["test_years_n"] = str(len(yr))
V["test_years_fail"] = WORDS.get(sum(1 for a, d in yr if d <= -3), "no")
V["test_years_fail_list"] = " and ".join(a[:4] for a, d in yr if d <= -3)
rob_years = [a for a in robust if a.endswith("Q2")]
V["test_years_robust_fail"] = WORDS.get(len(rob_years), str(len(rob_years))) if rob_years else "none"
V["test_years_robust_list"] = " and ".join(a[:4] for a in rob_years)
V["test_robust_after2008"] = str(sum(1 for a in robust if a >= "2009-Q1"))
V["test_sd_since2012"] = fmt(math.sqrt(sum((x - m_) ** 2 for x in sd) / (len(sd) - 1)), 1)
first_hp_q = {c: min(hpi[c]) for c in HI + LO}
V["test_hp_start_latest"] = max(first_hp_q.values()).replace("-", " ")

# ---------------------------------------------------------------- the previous rise: December 2005 to July 2008
# Real house prices from 2006 Q1 (the first quarter after the first rise, December 2005) to 2008 Q4 and to 2009 Q4, for the countries with data.
prev = {}
for end in ("2008-Q4", "2009-Q4"):
    cs_ = [c for c in EA18 if "2006-Q1" in hpi[c] and end in hpi[c]]
    ch_ = {c: 100 * (real_hp(c, end) / real_hp(c, "2006-Q1") - 1) for c in cs_}
    h_ = [c for c in HI if c in ch_]
    l_ = [c for c in LO if c in ch_]
    tag = end[:4]
    V[f"prev_{tag}_n"] = str(len(cs_))
    V[f"prev_{tag}_hi"] = fmt(mean([ch_[c] for c in h_]))
    V[f"prev_{tag}_hi_abs"] = fmt(abs(mean([ch_[c] for c in h_])))
    V[f"prev_{tag}_lo"] = fmt(mean([ch_[c] for c in l_]))
    V[f"prev_{tag}_hi_n"], V[f"prev_{tag}_lo_n"] = WORDS.get(len(h_), str(len(h_))), WORDS.get(len(l_), str(len(l_)))
    V[f"prev_{tag}_corr"] = fmt(corr([expo[c] for c in cs_], [ch_[c] for c in cs_]), 2)
    nb = [c for c in h_ if c not in ("EE", "LV", "LT")]
    V[f"prev_{tag}_hi_xbaltic"] = fmt(mean([ch_[c] for c in nb]))
    V[f"prev_{tag}_hi_xbaltic_names"] = " and ".join(NAMES[c] for c in nb)
    V[f"prev_{tag}_hi_names"] = ", ".join(NAMES[c] for c in h_)
    prev[tag] = cs_
V["prev_missing"] = ", ".join(NAMES[c] for c in EA18 if c not in prev["2009"])
V["dfr_2005"] = fmt(dfr_month_end("2005-11"), 2)
V["dfr_2008"] = fmt(dfr_month_end("2008-07"), 2)

# ---------------------------------------------------------------- the easing since December 2024
EZ0, EZ1, EQ0, EQ1 = "2024-12", "2026-06", "2024-Q4", "2026-Q2"
ez_dr = [ro[c][EZ1] - ro[c][EZ0] for c in EA18]
ez_hp = [100 * (real_hp(c, EQ1) / real_hp(c, EQ0) - 1) for c in EA18]
V["ease_corr"] = fmt(corr(ez_dr, ez_hp), 2)
V["ease_dr_hi"] = fmt(mean([ro[c][EZ1] - ro[c][EZ0] for c in HI]), 2)
V["ease_dr_hi_abs"] = fmt(-mean([ro[c][EZ1] - ro[c][EZ0] for c in HI]), 2)
assert mean([ro[c][EZ1] - ro[c][EZ0] for c in HI]) < 0
V["ease_dr_lo"] = fmt(mean([ro[c][EZ1] - ro[c][EZ0] for c in LO]), 2)
V["ease_hp_hi"] = fmt(mean([100 * (real_hp(c, EQ1) / real_hp(c, EQ0) - 1) for c in HI]))
V["ease_hp_lo"] = fmt(mean([100 * (real_hp(c, EQ1) / real_hp(c, EQ0) - 1) for c in LO]))

# ---------------------------------------------------------------- same-season windows (the price indices are not seasonally adjusted)
for tag, a, b_ in (("q2q2", "2022-Q2", "2024-Q2"), ("q4q4", "2022-Q4", "2024-Q4")):
    ch_ = {c: 100 * (real_hp(c, b_) / real_hp(c, a) - 1) for c in EA18}
    V[f"ss_{tag}_hi"] = fmt(mean([ch_[c] for c in HI]))
    V[f"ss_{tag}_lo"] = fmt(mean([ch_[c] for c in LO]))
    V[f"ss_{tag}_corr"] = fmt(corr(X, [ch_[c] for c in EA18]), 2)
# 2022-24 without the Baltic states
nb = [c for c in HI if c not in ("EE", "LV", "LT")]
V["hp_hi_xbaltic"] = fmt(mean([cdat[c]["hp_raw"] for c in nb]))
V["hp_hi_xbaltic_names"] = ", ".join(NAMES[c] for c in nb[:-1]) + " and " + NAMES[nb[-1]]
# lowest points over the longer window too
V["hp_tr26_hi"] = fmt(-mean([min(100 * (real_hp(c, q) / real_hp(c, P0) - 1) for q in hpi[c] if P0 <= q <= "2026-Q2") for c in HI]))
V["hp_tr26_lo"] = fmt(-mean([min(100 * (real_hp(c, q) / real_hp(c, P0) - 1) for q in hpi[c] if P0 <= q <= "2026-Q2") for c in LO]))

# ---------------------------------------------------------------- 2005-08 among the countries then in the euro
EURO_2006 = ["AT", "BE", "DE", "ES", "FI", "FR", "IE", "IT", "LU", "NL", "PT"]     # Slovenia joined in 2007
pre_expo = {c: mean([v for k, v in vshare[c].items() if k <= "2005-12"]) for c in EURO_2006 if any(k <= "2005-12" for k in vshare[c])}
mem = [c for c in EURO_2006 if c in pre_expo and "2006-Q1" in hpi[c] and "2009-Q4" in hpi[c]]
mch = {c: 100 * (real_hp(c, "2009-Q4") / real_hp(c, "2006-Q1") - 1) for c in mem}
mch8 = {c: 100 * (real_hp(c, "2008-Q4") / real_hp(c, "2006-Q1") - 1) for c in mem}
mh = [c for c in mem if pre_expo[c] >= HI_CUT]
ml = [c for c in mem if pre_expo[c] <= LO_CUT]
V["mem_n"] = WORDS.get(len(mem), str(len(mem)))
V["mem_names"] = ", ".join(NAMES[c] for c in sorted(mem, key=lambda c: -pre_expo[c]))
V["mem_hi_names"] = " and ".join(NAMES[c] for c in mh)
V["mem_lo_names"] = ", ".join(NAMES[c] for c in ml[:-1]) + " and " + NAMES[ml[-1]]
V["mem_hi"], V["mem_lo"] = fmt(mean([mch[c] for c in mh])), fmt(mean([mch[c] for c in ml]))
V["mem_hi8"], V["mem_lo8"] = fmt(mean([mch8[c] for c in mh])), fmt(mean([mch8[c] for c in ml]))
V["mem_corr"] = fmt(corr([pre_expo[c] for c in mem], [mch[c] for c in mem]), 2)
for c in mem:
    V[f"pre_expo_{c}"] = fmt(pre_expo[c], 0)
    V[f"mem_hp_{c}"] = fmt(mch[c])
V["sk_boom"] = fmt(100 * (real_hp("SK", "2008-Q4") / real_hp("SK", "2006-Q1") - 1))

# ---------------------------------------------------------------- within countries: a panel
# Real house price growth over the next four quarters, on the change over the past four quarters in the rate on
# new mortgages and in the rate on existing mortgages (quarterly averages of the monthly rates), with a dummy for
# every country and every quarter (so the common ECB shock and each country's own trend are taken out). Standard
# errors are clustered by country. Quarters 2016 Q1 to 2025 Q2 (the last with a year of prices after it).
def qavg(series, c, q):
    v = [series[c].get(m) for m in quarter_months(q)]
    return None if None in v else sum(v) / 3


def qshift(q, k):
    t = int(q[:4]) * 4 + int(q[-1]) - 1 + k
    return f"{t // 4}-Q{t % 4 + 1}"


def qrange(a, b):
    out, q = [], a
    while q <= b:
        out.append(q)
        q = qshift(q, 1)
    return out


PANEL_Q0, PANEL_Q1 = "2016-Q1", "2025-Q2"
prow = []
for c in EA18:
    for q in qrange(PANEL_Q0, PANEL_Q1):
        try:
            y = 100 * (real_hp(c, qshift(q, 4)) / real_hp(c, q) - 1)
            xn = qavg(rn, c, q) - qavg(rn, c, qshift(q, -4))
            xo = qavg(ro, c, q) - qavg(ro, c, qshift(q, -4))
        except (KeyError, TypeError):
            continue
        prow.append((c, q, y, xn, xo))
write_csv("table_panel.csv", ["country", "quarter", "real_house_price_growth_next_4q_pct", "change_new_loan_rate_pp",
                              "change_existing_loan_rate_pp"],
          [[c, q, f"{y:.3f}", f"{xn:.4f}", f"{xo:.4f}"] for c, q, y, xn, xo in prow])


def panel(cols):
    cs_ = sorted(set(r[0] for r in prow))
    qs_ = sorted(set(r[1] for r in prow))
    Xp = [[r[3 + j] for j in cols] + [1.0 if r[0] == k else 0.0 for k in cs_] + [1.0 if r[1] == k else 0.0 for k in qs_[1:]]
          for r in prow]
    Yp = [r[2] for r in prow]
    n, k = len(Xp), len(Xp[0])
    XtX = [[sum(Xp[r][i] * Xp[r][j] for r in range(n)) for j in range(k)] for i in range(k)]
    bp = solve(XtX, [sum(Xp[r][i] * Yp[r] for r in range(n)) for i in range(k)])
    inv = inverse(XtX)
    res = [Yp[r] - sum(bp[i] * Xp[r][i] for i in range(k)) for r in range(n)]
    scores = []
    for c in cs_:
        scores.append([sum(Xp[r][i] * res[r] for r in range(n) if prow[r][0] == c) for i in range(k)])
    G = len(cs_)
    adj = G / (G - 1) * (n - 1) / (n - k)
    se_ = []
    for i in range(len(cols)):
        w = [sum(inv[i][a] * g[a] for a in range(k)) for g in scores]
        se_.append(math.sqrt(adj * sum(x * x for x in w)))
    return bp[:len(cols)], se_, n, G


(bn_, bo_), (sn_, so_), pn, pg = panel([0, 1])
V["panel_n"], V["panel_g"] = str(pn), str(pg)
qn = {}
for r in prow:
    qn[r[0]] = qn.get(r[0], 0) + 1
V["panel_full_q"] = str(max(qn.values()))
V["panel_short"] = "; ".join(f"{NAMES[c]} {n}" for c, n in sorted(qn.items()) if n < max(qn.values()))
V["panel_new"], V["panel_new_se"], V["panel_new_t"] = fmt(bn_, 1), fmt(sn_, 1), fmt(bn_ / sn_, 1)
V["panel_old"], V["panel_old_se"], V["panel_old_t"] = fmt(bo_, 1), fmt(so_, 1), fmt(bo_ / so_, 1)
(b1_,), (s1_,), _, _ = panel([0])
(b2_,), (s2_,), _, _ = panel([1])
V["panel_new_only"], V["panel_new_only_se"] = fmt(b1_, 1), fmt(s1_, 1)
V["t_new_only"], V["t_new_only_se"] = fmt(b1_, 2), fmt(s1_, 2)
V["t_old_only"], V["t_old_only_se"] = fmt(b2_, 2), fmt(s2_, 2)
V["t_new"], V["t_new_se"], V["t_old"], V["t_old_se"] = fmt(bn_, 2), fmt(sn_, 2), fmt(bo_, 2), fmt(so_, 2)
V["panel_old_only"], V["panel_old_only_se"], V["panel_old_only_t"] = fmt(b2_, 1), fmt(s2_, 1), fmt(b2_ / s2_, 1)
V["panel_q0"], V["panel_q1"] = PANEL_Q0.replace("-", " "), PANEL_Q1.replace("-", " ")
assert bo_ / so_ > -2
V["panel_old_only_lo"] = fmt(b2_ - 1.96 * s2_, 1)                     # lower end of the 95% range
V["panel_old_only_drag"] = fmt(-(b2_ - 1.96 * s2_) * (hi1 - hi0), 1)   # that bound over the variable group's rise
V["panel_both_sum"] = fmt(bn_ + bo_, 1)                              # a rise of one point in both rates
# how closely the two rates move within the variable-rate group once country and quarter means are removed
def demean2(vals):
    cs_ = sorted(set(r[0] for r in vals)); qs_ = sorted(set(r[1] for r in vals))
    m = {}
    for it in range(50):                                  # alternating projections for an unbalanced panel
        for key in (0, 1):
            grp_ = {}
            for r in vals:
                grp_.setdefault(r[key], []).append(m.get((r[0], r[1]), r[2]))
            avg = {k: sum(v) / len(v) for k, v in grp_.items()}
            vals = [(r[0], r[1], m.get((r[0], r[1]), r[2]) - avg[r[key]]) for r in vals]
            m = {(r[0], r[1]): r[2] for r in vals}
    return m
dn = demean2([(r[0], r[1], r[3]) for r in prow])
do = demean2([(r[0], r[1], r[4]) for r in prow])
keys = [(r[0], r[1]) for r in prow if r[0] in HI]
V["panel_within_corr_hi"] = fmt(corr([dn[k] for k in keys], [do[k] for k in keys]), 2)
# with a separate linear trend for every country (existing-loan rate alone)
qindex = {q: i for i, q in enumerate(sorted(set(r[1] for r in prow)))}
prow_save = prow
def panel_trend(col):
    cs_ = sorted(set(r[0] for r in prow)); qs_ = sorted(set(r[1] for r in prow))
    Xp = [[r[3 + col]] + [1.0 if r[0] == k else 0.0 for k in cs_] + [qindex[r[1]] if r[0] == k else 0.0 for k in cs_]
          + [1.0 if r[1] == k else 0.0 for k in qs_[1:-1]] for r in prow]
    Yp = [r[2] for r in prow]
    n, k = len(Xp), len(Xp[0])
    XtX = [[sum(Xp[r][i] * Xp[r][j] for r in range(n)) for j in range(k)] for i in range(k)]
    bp = solve(XtX, [sum(Xp[r][i] * Yp[r] for r in range(n)) for i in range(k)])
    inv = inverse(XtX)
    res = [Yp[r] - sum(bp[i] * Xp[r][i] for i in range(k)) for r in range(n)]
    G = len(cs_)
    w = [sum(inv[0][a] * sum(Xp[r][a] * res[r] for r in range(n) if prow[r][0] == c) for a in range(k)) for c in cs_]
    return bp[0], math.sqrt(G / (G - 1) * (n - 1) / (n - k) * sum(x * x for x in w))
bt, st_ = panel_trend(1)
V["panel_old_trend"], V["panel_old_trend_se"] = fmt(bt, 1), fmt(st_, 1)
# how much of the variation in existing-loan rate changes falls after mid-2021
def sd(xs):
    m_ = mean(xs); return math.sqrt(sum((x - m_) ** 2 for x in xs) / (len(xs) - 1))
V["panel_sd_old_pre"] = fmt(sd([r[4] for r in prow if r[1] < "2021-Q3"]), 2)
V["panel_sd_old_post"] = fmt(sd([r[4] for r in prow if r[1] >= "2021-Q3"]), 2)
# the cross-country correlations of price changes with each rate's rise
V["hp_corr_new_rise"] = V["hp_corr_new"]
V["hp_corr_stock_rise"] = fmt(corr([cdat[c]["stock_rise"] for c in EA18], hp), 2)

# ---------------------------------------------------------------- the panel's bound on a drag, across specifications
T17 = 2.110          # Student t, 97.5th percentile, 17 degrees of freedom (18 country clusters)
TCRIT = {18: 2.110, 17: 2.120, 16: 2.131, 15: 2.145, 14: 2.160, 13: 2.179, 6: 2.571, 5: 2.776}  # t(G - 1), by clusters G
GAP = r2(mean([cdat[c]["stock_rise"] for c in HI])) - r2(mean([cdat[c]["stock_rise"] for c in LO]))


def build_rows(q0, q1, countries, lead=True):
    out = []
    for c in countries:
        for q in qrange(q0, q1):
            try:
                y = (100 * (real_hp(c, qshift(q, 4)) / real_hp(c, q) - 1)) if lead else \
                    (100 * (real_hp(c, q) / real_hp(c, qshift(q, -4)) - 1))
                xn = qavg(rn, c, q) - qavg(rn, c, qshift(q, -4))
                xo = qavg(ro, c, q) - qavg(ro, c, qshift(q, -4))
            except (KeyError, TypeError):
                continue
            out.append((c, q, y, xn, xo))
    return out


def spec(q0, q1, countries=EA18, lead=True, col=1):
    global prow
    keep = prow
    prow = build_rows(q0, q1, countries, lead)
    (b_,), (s_,), n_, g_ = panel([col])
    prow = keep
    t_ = TCRIT[g_]                                                                  # t(G - 1), 97.5%
    return b_, s_, n_, g_, max(0.0, -(round(b_, 2) - t_ * round(s_, 2)) * GAP)


specs = [("main", PANEL_Q0, PANEL_Q1, EA18, True),
         ("from2011", "2011-Q1", PANEL_Q1, EA18, True),
         ("nobaltic", PANEL_Q0, PANEL_Q1, [c for c in EA18 if c not in ("EE", "LV", "LT")], True),
         ("sameyear", PANEL_Q0, PANEL_Q1, EA18, False),
         ("from2021", "2021-Q3", PANEL_Q1, EA18, True)]
bounds = {}
for tag, q0, q1, cs_, lead in specs:
    b_, s_, n_, g_, bd = spec(q0, q1, cs_, lead)
    V[f"ps_{tag}"], V[f"ps_{tag}_se"], V[f"ps_{tag}_n"], V[f"ps_{tag}_drag"] = fmt(b_, 1), fmt(s_, 1), str(n_), fmt(bd, 1)
    V[f"ps_{tag}_2"], V[f"ps_{tag}_se2"] = fmt(b_, 2), fmt(s_, 2)
    bounds[tag] = bd
# country trends: its bound too
bounds["trend"] = max(0.0, -(round(bt, 2) - T17 * round(st_, 2)) * GAP)
V["ps_trend_drag"] = fmt(bounds["trend"], 1)
# split periods and longer horizons (existing-loan rate alone unless stated)
for tag, q0, q1, col in (("quiet_old", "2016-Q1", "2021-Q2", 1), ("quiet_new", "2016-Q1", "2021-Q2", 0),
                         ("ep_old", "2021-Q3", PANEL_Q1, 1), ("ep_new", "2021-Q3", PANEL_Q1, 0)):
    b_, s_, n_, g_, _ = spec(q0, q1, EA18, True, col)
    V[f"pp_{tag}"], V[f"pp_{tag}_se"] = fmt(b_, 1), fmt(s_, 1)
def spec_h(h):
    global prow
    keep = prow
    out = []
    for c in EA18:
        for q in qrange(PANEL_Q0, PANEL_Q1):
            try:
                y = 100 * (real_hp(c, qshift(q, 4 * h)) / real_hp(c, q) - 1)
                xn = qavg(rn, c, q) - qavg(rn, c, qshift(q, -4))
                xo = qavg(ro, c, q) - qavg(ro, c, qshift(q, -4))
            except (KeyError, TypeError):
                continue
            out.append((c, q, y, xn, xo))
    prow = out
    (b_,), (s_,), n_, _ = panel([1])
    prow = keep
    return b_, s_, n_
for h in (2, 3):
    b_, s_, n_ = spec_h(h)
    V[f"ph{h}_old"], V[f"ph{h}_old_se"], V[f"ph{h}_n"] = fmt(b_, 1), fmt(s_, 1), str(n_)
# a predetermined exposure: each country's variable share times the yearly change in the deposit rate
keep = prow
def dfr_q(q):
    return mean([dfr_month_end(m) for m in quarter_months(q)])
prow = [(c, q, y, expo[c] / 100 * (dfr_q(q) - dfr_q(qshift(q, -4))), xo) for c, q, y, xn, xo in keep]
(bx,), (sx,), _, _ = panel([0])
prow = keep
V["px_share"], V["px_share_se"] = fmt(bx, 1), fmt(sx, 1)
V["hp_nom_hi"] = fmt(mean([cdat[c]["hp_nom"] for c in HI]))
V["hp_nom_lo"] = fmt(mean([cdat[c]["hp_nom"] for c in LO]))
V["extra_year_100k"] = f"{round(float(V['hi_rise']) / 100 * 100000, -1):,.0f}"
# the 13 countries where at least half of new mortgages floated (the fixed-rate group left out)
b_, s_, n_, g_, bd = spec(PANEL_Q0, PANEL_Q1, [c for c in EA18 if expo[c] >= 50], True)
V["ps_float"], V["ps_float_drag"], V["ps_float_g"] = fmt(b_, 1), fmt(bd, 1), str(g_)
bounds["float"] = bd
b_, s_, n_, g_, bd = spec("2021-Q3", PANEL_Q1, [c for c in EA18 if expo[c] >= 50], True)
V["ps_float21"] = fmt(b_, 1)
# mortgage lending growth (ECB BSI, annual growth rate), group averages
for m in ("2024-12", "2025-12"):
    V[f"loan_g_hi_{m[:4]}"] = fmt(mean([loans["growth_yoy_pct"][c][m] for c in HI]))
    V[f"loan_g_lo_{m[:4]}"] = fmt(mean([loans["growth_yoy_pct"][c][m] for c in LO]))
V["ps_drag_min"], V["ps_drag_max"] = fmt(min(bounds.values()), 1), fmt(max(bounds.values()), 1)
V["gap_grp"] = fmt(GAP, 2)
# an earlier, separate stretch: 2006 Q1 to 2015 Q4 (rates moved then too)
b_, s_, n_, g_, bd = spec("2006-Q1", "2015-Q4", EA18, True, 1)
V["pe_drag"] = fmt(bd, 1)
V["pe_old"], V["pe_old_se"], V["pe_n"], V["pe_g"] = fmt(b_, 2), fmt(s_, 2), str(n_), str(g_)
assert abs(bd - (-(round(b_, 2) - 2.131 * round(s_, 2)) * GAP)) < 1e-9     # the bound as redone from the shown figures
b_, s_, _, _, _ = spec("2006-Q1", "2015-Q4", EA18, True, 0)
V["pe_new"], V["pe_new_se"] = fmt(b_, 1), fmt(s_, 1)
prow_e = build_rows("2006-Q1", "2015-Q4", EA18)
V["pe_sd_old"] = fmt(sd([r[4] for r in prow_e]), 2)
# the weighted variable-rate group: Finland's and Portugal's shares of its mortgage stock
V["w_fi_pt_share"] = fmt(100 * (wst["FI"] + wst["PT"]) / sum(wst[c] for c in HI), 0)
V["infl_hi"] = fmt(mean([100 * (qcpi(c, P1) / qcpi(c, P0) - 1) for c in HI]))
V["infl_lo"] = fmt(mean([100 * (qcpi(c, P1) / qcpi(c, P0) - 1) for c in LO]))
V["cy_stock_rise"], V["cy_new_rise"] = V["stock_rise_CY"], V["new_rise_CY"]

# ---------------------------------------------------------------- first revision (run 61): a growth control, the
# two groups on their own, and how the estimate moved as quarters were added.
# Growth control: real GDP growth over the four quarters before each quarter (Eurostat namq_10_gdp, chain-linked
# volumes, seasonally adjusted). It is known at the time of the rate change, so it cannot absorb the price response.
def gdp_g(c, q, a, b):
    return 100 * (gdp[c][qshift(q, b)] / gdp[c][qshift(q, a)] - 1)


def spec_x(q0, q1, countries, cols, extra=("past",)):
    """Panel on rows with GDP growth appended: col 0 new-loan rate, 1 existing-loan rate, 2 past GDP growth,
    3 GDP growth over the same year as the price change."""
    global prow
    keep = prow
    out = []
    for (c, q, y, xn, xo) in build_rows(q0, q1, countries):
        out.append((c, q, y, xn, xo, gdp_g(c, q, -4, 0), gdp_g(c, q, 0, 4)))
    prow = out
    b_, s_, n_, g_ = panel(cols)
    prow = keep
    return b_, s_, n_, g_


def bound(b_, s_, g_):
    """The largest drag over the gap between the groups that the 95% range leaves open, from the shown figures."""
    return max(0.0, -(round(b_, 2) - TCRIT[g_] * round(s_, 2)) * GAP)


rev = {}
for tag, q0, q1, cs_, cols in (
        ("g_main", PANEL_Q0, PANEL_Q1, EA18, [1, 2]),
        ("g_both", PANEL_Q0, PANEL_Q1, EA18, [1, 2, 3]),
        ("g_early", "2006-Q1", "2015-Q4", EA18, [1, 2]),
        ("g_all", "2006-Q1", PANEL_Q1, EA18, [1, 2]),
        ("n_all", "2006-Q1", PANEL_Q1, EA18, [1]),
        ("hi", PANEL_Q0, PANEL_Q1, HI, [1]),
        ("hix", PANEL_Q0, PANEL_Q1, HI, [1, 2]),
        ("lo", PANEL_Q0, PANEL_Q1, LO, [1]),
        ("lox", PANEL_Q0, PANEL_Q1, LO, [1, 2])):
    b_, s_, n_, g_ = spec_x(q0, q1, cs_, cols)
    rev[tag] = (b_[0], s_[0], n_, g_)
    V[f"r_{tag}"], V[f"r_{tag}_se"], V[f"r_{tag}_n"], V[f"r_{tag}_g"] = fmt(b_[0], 2), fmt(s_[0], 2), str(n_), str(g_)
    V[f"r_{tag}_drag"] = fmt(bound(b_[0], s_[0], g_), 1)
    if len(cols) > 1:
        V[f"r_{tag}_gdp"], V[f"r_{tag}_gdp_se"] = fmt(b_[1], 2), fmt(s_[1], 2)
# the growth control leaves the main sample unchanged
assert rev["g_main"][2] == pn
# the bound across every version listed in the text (2016-25 versions, with and without growth control)
b_, s_, n_, g_, bd = spec("2021-Q3", PANEL_Q1, [c for c in EA18 if expo[c] >= 50], True)
bounds["float21"] = bd
V["ps_float21_2"], V["ps_float21_se2"], V["ps_float21_drag"] = fmt(b_, 2), fmt(s_, 2), fmt(bd, 1)
bounds["gdp"] = bound(*rev["g_main"][:2], rev["g_main"][3])
V["ps_drag_min"], V["ps_drag_max"] = fmt(min(bounds.values()), 1), fmt(max(bounds.values()), 1)
V["ps_drag_n"] = str(len(bounds))
# how the estimate moved as the quarters of the 2024-25 cuts were added
for q1 in ("2024-Q3", "2024-Q4", "2025-Q1"):
    b_, s_, n_, g_, _ = spec(PANEL_Q0, q1, EA18, True)
    V[f"drift_{q1[:4]}{q1[-1]}"], V[f"drift_{q1[:4]}{q1[-1]}_se"] = fmt(b_, 2), fmt(s_, 2)
# the test line: about two standard errors (t(17)) below zero, from the shown standard error
V["test_line"] = fmt(-T17 * float(V["t_old_only_se"]), 1)
V["t17"] = "2.11"

# the chart of bounds: for each version, the estimate, its standard error and the drag it leaves open
def num(k):
    return float(V[k].replace("−", "-"))
brows = [
    ("2016–25, 18 countries", "Main: prices over the next year", "Main", num("t_old_only"), num("t_old_only_se"), 18),
    ("2016–25, 18 countries", "With GDP growth over the year before", "GDP control", num("r_g_main"), num("r_g_main_se"), 18),
    ("2016–25, 18 countries", "With a trend for each country", "Trends", round(bt, 2), round(st_, 2), 18),
    ("2016–25, 18 countries", "Prices over the same year", "Same year", num("ps_sameyear_2"), num("ps_sameyear_se2"), 18),
    ("2016–25, 18 countries", "From 2021 Q3 only", "From 2021", num("ps_from2021_2"), num("ps_from2021_se2"), 18),
    ("Other samples", "Starting in 2011", "From 2011", num("ps_from2011_2"), num("ps_from2011_se2"), 18),
    ("Other samples", "Without the Baltic states", "No Baltics", num("ps_nobaltic_2"), num("ps_nobaltic_se2"), 15),
    ("Other samples", "13 countries at least half variable", "13 countries", None, None, int(V["ps_float_g"])),
    ("Other samples", "The same 13, from 2021 Q3", "13, from 2021", num("ps_float21_2"), num("ps_float21_se2"), int(V["ps_float_g"])),
    ("Other samples", "The six variable-rate countries alone", "Variable six", num("r_hi"), num("r_hi_se"), 6),
    ("2006–15", "2006 Q1 to 2015 Q4", "2006–15", num("pe_old"), num("pe_old_se"), int(V["pe_g"])),
    ("2006–15", "2006–15 with GDP growth", "2006–15, GDP", num("r_g_early"), num("r_g_early_se"), int(V["r_g_early_g"])),
]
b_, s_, n_, g_, bd = spec(PANEL_Q0, PANEL_Q1, [c for c in EA18 if expo[c] >= 50], True)
V["ps_float_2"], V["ps_float_se2"] = fmt(b_, 2), fmt(s_, 2)
V["bt_2"], V["bt_se2"] = fmt(bt, 2), fmt(st_, 2)
out = []
for grp_, lab, short, b0, s0, g0 in brows:
    if b0 is None:
        b0, s0 = round(b_, 2), round(s_, 2)
    bd = max(0.0, -(b0 - TCRIT[g0] * s0) * GAP)
    out.append([grp_, lab, short, f"{b0:.2f}", f"{s0:.2f}", g0, f"{bd:.1f}"])
write_csv("chart_panel_bounds.csv", ["group", "version", "short", "estimate_pp_per_pp", "se", "countries",
                                     "largest_drag_left_open_pp"], out)
bvals = {r[2]: float(r[6]) for r in out}
assert abs(bvals["Main"] - float(V["ps_main_drag"])) < 1e-9 and abs(bvals["Variable six"] - float(V["r_hi_drag"])) < 1e-9
assert abs(bvals["2006–15"] - float(V["pe_drag"])) < 1e-9 and abs(bvals["2006–15, GDP"] - float(V["r_g_early_drag"])) < 1e-9
V["bounds_under2"] = str(sum(1 for r in out if float(r[6]) < 2))
V["bounds_n"] = str(len(out))
V["bound_max_all"] = fmt(max(float(r[6]) for r in out), 1)

# ---------------------------------------------------------------- first revision, round 2: wild cluster bootstrap
# With 5 to 18 country clusters, clustered standard errors with t(G - 1) are too narrow. Each version is
# re-run as a wild cluster restricted bootstrap (Webb's six-point weights; every combination when there are six
# clusters or fewer, else 99,999 draws with a fixed seed), and its 95% range found by inverting the test. The
# country and quarter dummies and any controls are partialled out first (Frisch-Waugh), so each draw is one
# regression on one variable. numpy is used here only.
import itertools
import numpy as np

WEBB = np.array([-math.sqrt(1.5), -1.0, -math.sqrt(0.5), math.sqrt(0.5), 1.0, math.sqrt(1.5)])


def wcb_setup(rows_, col, ctrl_cols, trends=False):
    cs_ = sorted(set(r[0] for r in rows_)); qs_ = sorted(set(r[1] for r in rows_))
    Z = np.array([[r[3 + j] for j in ctrl_cols] + [1.0 if r[0] == k else 0.0 for k in cs_]
                  + [1.0 if r[1] == k else 0.0 for k in qs_[1:]]
                  + ([qs_.index(r[1]) if r[0] == k else 0.0 for k in cs_] if trends else []) for r in rows_])
    x = np.array([r[3 + col] for r in rows_]); y = np.array([r[2] for r in rows_])
    def resid(v):
        return v - Z @ np.linalg.lstsq(Z, v, rcond=None)[0]
    mx, my = resid(x), resid(y)
    cl = np.array([cs_.index(r[0]) for r in rows_]); G = len(cs_)
    n, k = len(rows_), Z.shape[1] + 1
    ind = np.zeros((n, G)); ind[np.arange(n), cl] = 1.0
    # columns g of M(v * 1_g), for v = My and v = Mx (the restricted residual is My - b0 Mx)
    P = np.column_stack([resid(my * ind[:, g]) for g in range(G)])
    Q = np.column_stack([resid(mx * ind[:, g]) for g in range(G)])
    if G <= 6:
        W = np.array(list(itertools.product(WEBB, repeat=G))).T
    else:
        W = np.random.default_rng(20261220).choice(WEBB, size=(G, 99999))
    adj = G / (G - 1) * (n - 1) / (n - k)
    sxx = mx @ mx
    # Each draw's dependent variable is b0 Mx + (P - b0 Q) w, so its slope and cluster scores are linear in w:
    # precompute the G x G pieces once (cost per draw G^2, not n x G).
    u, v = mx @ P, mx @ Q
    CP, CQ = ind.T @ (mx[:, None] * P), ind.T @ (mx[:, None] * Q)
    m2 = ind.T @ (mx * mx)
    def draws(b0):
        b = (b0 * sxx + (u - b0 * v) @ W) / sxx
        Sc = (CP - b0 * CQ) @ W + np.outer(m2, b0 - b)
        se = np.sqrt(adj * (Sc ** 2).sum(axis=0)) / sxx
        return b, se
    b_hat = (mx @ my) / sxx
    e_hat = my - b_hat * mx
    se_hat = math.sqrt(adj * float(((ind.T @ (mx * e_hat)) ** 2).sum())) / sxx
    return dict(mx=mx, my=my, draws=draws, b=float(b_hat), se=float(se_hat), G=G)


def wcb_p(S, b0):
    t_obs = (S["b"] - b0) / S["se"]
    b, se = S["draws"](b0)
    return float(np.mean(np.abs((b - b0) / se) >= abs(t_obs) - 1e-12))


def wcb_range(S):
    def edge(sign):
        lo_, hi_ = S["b"], S["b"] + sign * 2.0 * S["se"]
        k_ = 0
        while wcb_p(S, hi_) >= 0.05:
            hi_ = S["b"] + 2 * (hi_ - S["b"])
            k_ += 1
            if k_ > 6:                                 # no end within 128 standard errors: unbounded
                return sign * float("inf")
        for _ in range(40):
            mid = (lo_ + hi_) / 2
            if wcb_p(S, mid) >= 0.05:
                lo_ = mid
            else:
                hi_ = mid
        return (lo_ + hi_) / 2
    return edge(-1), edge(1)


def rows_gdp(q0, q1, countries, h=1, same=False):
    out = []
    for c in countries:
        for q in qrange(q0, q1):
            try:
                if same:
                    y = 100 * (real_hp(c, q) / real_hp(c, qshift(q, -4)) - 1)
                else:
                    y = 100 * (real_hp(c, qshift(q, 4 * h)) / real_hp(c, q) - 1)
                xn = qavg(rn, c, q) - qavg(rn, c, qshift(q, -4))
                xo = qavg(ro, c, q) - qavg(ro, c, qshift(q, -4))
            except (KeyError, TypeError):
                continue
            out.append((c, q, y, xn, xo, gdp_g(c, q, -4, 0)))
    return out


SIX, FIVE = HI, LO
FL13 = [c for c in EA18 if expo[c] >= 50]
NB15 = [c for c in EA18 if c not in ("EE", "LV", "LT")]
lgq = loans["growth_yoy_pct"]


def add_lending(rows_):
    """Append past-year growth of mortgage lending (quarterly average of the monthly yearly rates)."""
    out = []
    for r in rows_:
        try:
            out.append(r + (mean([lgq[r[0]][m] for m in quarter_months(r[1])]),))
        except KeyError:
            continue
    return out


def exposure_rows(rows_):
    """Exposure measured in advance: variable share (2003-21) x yearly change in the deposit rate, in column 0."""
    return [(c, q, y, expo[c] / 100 * (dfr_q(q) - dfr_q(qshift(q, -4))), xo) + tuple(r[5:])
            for r in rows_ for (c, q, y, xn, xo) in [r[:5]]]


# scales: the largest yearly gap between the groups, in the existing-loan rate and in exposure
GAP4, GAP4_Q = max((mean([qavg(ro, c, q) - qavg(ro, c, qshift(q, -4)) for c in HI])
                    - mean([qavg(ro, c, q) - qavg(ro, c, qshift(q, -4)) for c in LO]), q)
                   for q in qrange("2022-Q1", "2024-Q4"))
GAP4 = r2(GAP4)
DDFR, DDFR_Q = max((dfr_q(q) - dfr_q(qshift(q, -4)), q) for q in qrange("2022-Q1", "2024-Q4"))
SH_HI, SH_LO = r2(mean([expo[c] for c in HI])), r2(mean([expo[c] for c in LO]))
SHGAP = r1(SH_HI - SH_LO)                     # from the two-decimal group means shown on the page
V["sh_hi"], V["sh_lo"] = fmt(SH_HI, 2), fmt(SH_LO, 2)
EXGAP = r2(SHGAP / 100 * DDFR)
V["gap4"], V["gap4_q"] = fmt(GAP4, 2), GAP4_Q.replace("-", " ")
V["ddfr"], V["ddfr_q"], V["shgap"], V["exgap"] = fmt(DDFR, 2), DDFR_Q.replace("-", " "), fmt(SHGAP, 1), fmt(EXGAP, 2)

R18 = rows_gdp(PANEL_Q0, PANEL_Q1, EA18)
wversions = [
    # tag, rows, column tested, controls, scale
    ("ex", exposure_rows(R18), 0, [], EXGAP),
    ("exgdp", exposure_rows(R18), 0, [2], EXGAP),
    ("ex11", exposure_rows(rows_gdp(PANEL_Q0, PANEL_Q1, SIX + FIVE)), 0, [], EXGAP),
    ("ex21", exposure_rows(rows_gdp("2021-Q3", PANEL_Q1, EA18)), 0, [], EXGAP),
    ("ex11s", exposure_rows(rows_gdp("2011-Q1", PANEL_Q1, EA18)), 0, [], EXGAP),
    ("exrise", exposure_rows(rows_gdp(PANEL_Q0, "2023-Q4", EA18)), 0, [], EXGAP),
    ("exearly", exposure_rows(rows_gdp("2006-Q1", "2015-Q4", EA18)), 0, [], EXGAP),
    ("exh0", exposure_rows(rows_gdp(PANEL_Q0, PANEL_Q1, EA18, 1, True)), 0, [], EXGAP),
    ("ex21h0", exposure_rows(rows_gdp("2021-Q3", PANEL_Q1, EA18, 1, True)), 0, [], EXGAP),
    ("main", R18, 1, [], GAP4),
    ("gdp", R18, 1, [2], GAP4),
    ("lend", add_lending(R18), 1, [3], GAP4),
    ("eleven", rows_gdp(PANEL_Q0, PANEL_Q1, SIX + FIVE), 1, [], GAP4),
    ("from2021", rows_gdp("2021-Q3", PANEL_Q1, EA18), 1, [], GAP4),
    ("from2011", rows_gdp("2011-Q1", PANEL_Q1, EA18), 1, [], GAP4),
    ("nobaltic", rows_gdp(PANEL_Q0, PANEL_Q1, NB15), 1, [], GAP4),
    ("early", rows_gdp("2006-Q1", "2015-Q4", EA18), 1, [], GAP4),
    ("earlygdp", rows_gdp("2006-Q1", "2015-Q4", EA18), 1, [2], GAP4),
    ("six", rows_gdp(PANEL_Q0, PANEL_Q1, SIX), 1, [], GAP4),
    ("five", rows_gdp(PANEL_Q0, PANEL_Q1, FIVE), 1, [], GAP4),
    ("fivelend", add_lending(rows_gdp(PANEL_Q0, PANEL_Q1, FIVE)), 1, [3], GAP4),
    ("tog_old", R18, 1, [0], GAP4),
    ("tog_new", R18, 0, [1], GAP4),
    ("new_only", R18, 0, [], GAP4),
]
wcb = {}
for tag, rows_, col, ctrl, scale in wversions:
    S = wcb_setup(rows_, col, ctrl)
    lo_, hi_ = wcb_range(S)
    p0 = wcb_p(S, 0.0)
    wcb[tag] = (S["b"], S["se"], p0, lo_, hi_, S["G"], scale)
    V[f"w_{tag}_b"], V[f"w_{tag}_se"], V[f"w_{tag}_p"] = fmt(S["b"], 2), fmt(S["se"], 2), fmt(p0, 2)
    V[f"w_{tag}_lo"], V[f"w_{tag}_hi"] = fmt(lo_, 2), fmt(hi_, 2)
    V[f"w_{tag}_drag"] = fmt(max(0.0, -round(lo_, 2) * scale), 1) if math.isfinite(lo_) else "no limit"
    V[f"w_{tag}_g"] = str(S["G"])
# the residual spread of the existing-loan rate change among the six, after country and quarter dummies, and overall
S6 = wcb_setup(rows_gdp(PANEL_Q0, PANEL_Q1, SIX), 1, [])
V["six_resid_sd"] = fmt(float(np.std(S6["mx"], ddof=1)), 2)
V["six_raw_sd"] = fmt(float(np.std([r[4] for r in rows_gdp(PANEL_Q0, PANEL_Q1, SIX)], ddof=1)), 2)
V["six_spread"] = fmt(max(float(V[f"stock_rise_{c}"]) for c in SIX) - min(float(V[f"stock_rise_{c}"]) for c in SIX), 2)
# the six variable-rate countries by horizon
for tag, h, same in (("h0", 1, True), ("h1", 1, False), ("h2", 2, False), ("h3", 3, False)):
    S = wcb_setup(rows_gdp(PANEL_Q0, PANEL_Q1, SIX, h, same), 1, [])
    V[f"six_{tag}_b"], V[f"six_{tag}_p"] = fmt(S["b"], 2), fmt(wcb_p(S, 0.0), 2)
# drift: the six and the five as quarters are added
for tag, cs_ in (("six", SIX), ("five", FIVE)):
    for q1 in ("2023-Q4", "2024-Q3", "2024-Q4", "2025-Q2"):
        S = wcb_setup(rows_gdp(PANEL_Q0, q1, cs_), 1, [])
        V[f"drift_{tag}_{q1[:4]}{q1[-1]}"] = fmt(S["b"], 2)
assert float(V["drift_six_20244"]) < float(V["drift_six_20243"]) > float(V["drift_six_20234"])
# the fixed-rate group's house prices: lowest point and latest
fixed_path = {q: mean([real_hp(c, q) / real_hp(c, P0) * 100 for c in LO]) for q in qrange(P0, "2026-Q2")}
fq = min(fixed_path, key=fixed_path.get)
V["fixed_low_q"], V["fixed_low"], V["fixed_last"] = fq.replace("-", " "), fmt(fixed_path[fq], 1), fmt(fixed_path["2026-Q2"], 1)
assert V["fixed_low"] == V["ghp_lo_" + fq] if ("ghp_lo_" + fq) in V else True

# the chart and table of versions (overwrites the t-based file written above): bootstrap range and drag left open
wlab = [("Exposure set in advance", "Exposure, 2016–25", "Exposure", "ex"),
        ("Exposure set in advance", "Exposure + GDP", "Exp. + GDP", "exgdp"),
        ("Exposure set in advance", "Exposure, 11 grouped only", "Exp., 11", "ex11"),
        ("Exposure set in advance", "Exposure from 2011", "Exp. 2011", "ex11s"),
        ("Exposure set in advance", "Exposure from 2021 Q3", "Exp. 2021", "ex21"),
        ("Exposure set in advance", "Exposure, prices same year", "Exp. same yr", "exh0"),
        ("Exposure set in advance", "Exposure from 2021 Q3, same year", "Exp. 2021, same yr", "ex21h0"),
        ("Rate on existing loans", "Existing rate, 2016–25", "Existing", "main"),
        ("Rate on existing loans", "Existing + GDP", "+ GDP", "gdp"),
        ("Rate on existing loans", "Existing + lending", "+ lending", "lend"),
        ("Rate on existing loans", "Existing, 11 grouped only", "11 grouped", "eleven"),
        ("Rate on existing loans", "Existing from 2011", "From 2011", "from2011"),
        ("Rate on existing loans", "Existing from 2021 Q3", "From 2021", "from2021"),
        ("Rate on existing loans", "Existing, no Baltic states", "No Baltics", "nobaltic")]
out = []
for grp_, lab, short, tag in wlab:
    b0, se0, p0, lo_, hi_, g0, scale = wcb[tag]
    out.append([grp_, lab, short, f"{b0:.2f}", f"{lo_:.2f}", f"{hi_:.2f}", f"{p0:.2f}", g0, f"{scale:.2f}",
                f"{max(0.0, -round(lo_, 2) * scale):.1f}"])
write_csv("chart_panel_bounds.csv", ["group", "version", "short", "estimate_pp_per_pp", "wild_bootstrap_95_low",
                                     "wild_bootstrap_95_high", "wild_bootstrap_p", "countries", "scale_pp",
                                     "largest_drag_left_open_pp"], out)
V["wb_n"] = str(len(out))
V["wb_sig_n"] = str(sum(1 for r in out if float(r[6]) < 0.05))
assert V["wb_sig_n"] == "0"
V["wb_drag_max"] = fmt(max(float(r[9]) for r in out), 1)
V["wb_drag_max_2016"] = fmt(max(float(r[9]) for r in out if r[0] == "Rate on existing loans"), 1)
V["wb_drag_min_old"] = fmt(min(float(r[9]) for r in out if r[0] == "Rate on existing loans"), 1)
V["ex_drag_max"] = fmt(max(float(r[9]) for r in out if r[0] == "Exposure set in advance"), 1)
# a benchmark: the drag implied if existing-loan interest weighed on prices as new-loan rates appear to
V["bench"] = fmt(-float(V["w_new_only_b"].replace("−", "-")) * GAP4, 1)
for tag in wcb:
    V[f"w_{tag}_ptxt"] = "< 0.01" if wcb[tag][2] < 0.01 else fmt(wcb[tag][2], 2)

# exposure set in advance: leave one country out, other horizons, the 2022-23 rises alone, and a forward placebo
loo_ex = []
for c in EA18:
    S = wcb_setup(exposure_rows(rows_gdp(PANEL_Q0, PANEL_Q1, [d for d in EA18 if d != c])), 0, [])
    lo_, _ = wcb_range(S)
    loo_ex.append((max(0.0, -round(lo_, 2) * EXGAP), c))
V["ex_loo_max"], V["ex_loo_max_c"] = fmt(max(loo_ex)[0], 1), NAMES[max(loo_ex)[1]]
V["ex_loo_min"], V["ex_loo_min_c"] = fmt(min(loo_ex)[0], 1), NAMES[min(loo_ex)[1]]
for tag, h, same in (("h0", 1, True), ("h2", 2, False), ("h3", 3, False)):
    S = wcb_setup(exposure_rows(rows_gdp(PANEL_Q0, PANEL_Q1, EA18, h, same)), 0, [])
    lo_, hi_ = wcb_range(S)
    V[f"ex_{tag}_b"], V[f"ex_{tag}_lo"], V[f"ex_{tag}_hi"] = fmt(S["b"], 2), fmt(lo_, 2), fmt(hi_, 2)
    V[f"ex_{tag}_drag"] = fmt(max(0.0, -round(lo_, 2) * EXGAP), 1)
hz = [float(V["w_ex_drag"])] + [float(V[f"ex_{t}_drag"]) for t in ("h0", "h2", "h3")] + \
     [float(V[f"w_{t}_drag"]) for t in ("exgdp", "ex11", "ex11s", "ex21")] + [float(V["ex_loo_max"])]
V["ex_drag_all_max"] = fmt(max(hz), 1)
# forward placebo: exposure dated eight quarters later (it cannot cause earlier price growth)
fwd = []
for (c, q, y, xn, xo, g_) in R18:
    if qshift(q, 8) > "2026-Q3":                # the deposit rate on file ends in 2026
        continue
    try:
        fwd.append((c, q, y, expo[c] / 100 * (dfr_q(qshift(q, 8)) - dfr_q(qshift(q, 4))), xo, g_))
    except (KeyError, TypeError):
        continue
S = wcb_setup(fwd, 0, [])
V["ex_fwd_b"], V["ex_fwd_p"], V["ex_fwd_n"] = fmt(S["b"], 2), fmt(wcb_p(S, 0.0), 2), str(len(fwd))
# the same on quarters whose price windows end before the first rise (to 2021 Q1): a clean placebo
S = wcb_setup([r for r in fwd if r[1] <= "2021-Q2"], 0, [])     # price windows end by June 2022
V["ex_fwd_pre_b"], V["ex_fwd_pre_p"] = fmt(S["b"], 2), fmt(wcb_p(S, 0.0), 2)
# the benchmark over the episode: the new-loan rate's link from 2021 Q3 only
S = wcb_setup(rows_gdp("2021-Q3", PANEL_Q1, EA18), 0, [])
V["w_new21_b"] = fmt(S["b"], 2)
V["bench21"] = fmt(-float(V["w_new21_b"].replace("−", "-")) * GAP4, 1)
# the test line: the exposure estimate that would mean a slowdown of the benchmark's size at the exposure gap
V["ex_test_line"] = fmt(-float(V["bench21"]) / EXGAP, 1)



S = wcb_setup(exposure_rows(R18), 0, [], trends=True)
lo_, hi_ = wcb_range(S)
V["w_extr_b"], V["w_extr_lo"], V["w_extr_hi"], V["w_extr_p"] = fmt(S["b"], 2), fmt(lo_, 2), fmt(hi_, 2), fmt(wcb_p(S, 0.0), 2)
V["w_extr_drag"] = fmt(max(0.0, -round(lo_, 2) * EXGAP), 1)
wcb["extr"] = (S["b"], S["se"], float(V["w_extr_p"]), lo_, hi_, S["G"], EXGAP)

# the full grid for exposure fixed in advance: start date x horizon (same year, next year) x control (none, GDP)
grid = []
for q0 in ("2008-Q1", "2011-Q1", PANEL_Q0, "2021-Q3"):
    for same in (True, False):
        for ctrl in ([], [2]):
            S = wcb_setup(exposure_rows(rows_gdp(q0, PANEL_Q1, EA18, 1, same)), 0, ctrl)
            lo_, hi_ = wcb_range(S)
            grid.append((max(0.0, -round(lo_, 2) * EXGAP), q0, same, bool(ctrl), S["b"], lo_, hi_))
write_csv("table_exposure_grid.csv", ["start", "prices", "gdp_control", "estimate", "wild_bootstrap_95_low",
                                      "wild_bootstrap_95_high", "largest_slowdown_left_open_pp"],
          [[q0, "same year" if same else "next year", "yes" if g_ else "no", f"{b_:.2f}", f"{lo_:.2f}", f"{hi_:.2f}",
            f"{d_:.1f}"] for d_, q0, same, g_, b_, lo_, hi_ in grid])
gmax = max(grid)
V["grid_n"], V["grid_max"] = str(len(grid)), fmt(gmax[0], 1)
V["grid_max_start"] = gmax[1].replace("-", " ")
V["grid_max_prices"] = "the same year" if gmax[2] else "the next year"
V["grid_max_lo"] = fmt(gmax[5], 2)
V["grid_min"] = fmt(min(grid)[0], 1)
V["grid_sig_neg"] = str(sum(1 for g in grid if g[6] < 0))
assert V["grid_sig_neg"] == "0"
# the benchmark's own range (new-loan rate, 2016-25), at the existing-loan gap
V["bench_lo"] = fmt(-float(V["w_new_only_hi"].replace("−", "-")) * GAP4, 1)
V["bench_hi"] = fmt(-float(V["w_new_only_lo"].replace("−", "-")) * GAP4, 1)
# for the test: exposure on the last eight quarters now on file (2023 Q3 to 2025 Q2), to show how noisy eight quarters are
S = wcb_setup(exposure_rows(rows_gdp("2023-Q3", PANEL_Q1, EA18)), 0, [])
lo_, hi_ = wcb_range(S)
V["ex_last8_b"], V["ex_last8_lo"], V["ex_last8_hi"] = fmt(S["b"], 2), fmt(lo_, 2), fmt(hi_, 2)


# ranges the text relies on: the new-loan link from 2021 Q3, leave-one-out
S = wcb_setup(rows_gdp("2021-Q3", PANEL_Q1, EA18), 0, [])
lo_, hi_ = wcb_range(S)
V["w_new21_lo"], V["w_new21_hi"], V["w_new21_p"] = fmt(lo_, 2), fmt(hi_, 2), fmt(wcb_p(S, 0.0), 2)
cmax = max(loo_ex)[1]
S = wcb_setup(exposure_rows(rows_gdp(PANEL_Q0, PANEL_Q1, [d for d in EA18 if d != cmax])), 0, [])
lo_, hi_ = wcb_range(S)
V["ex_loo_max_b"], V["ex_loo_max_lo"] = fmt(S["b"], 2), fmt(lo_, 2)
# the test window's leverage: yearly change in the quarterly-average deposit rate, 2025 Q3 to 2027 Q2, with the rate
# announced for 23 December 2026 (2.75%) held unchanged after it (an assumption), against the last eight quarters on file
_kr_rows = sorted((r["effective_date"], float(r["deposit_facility_rate"]))
                  for r in csv.DictReader(open(os.path.join(DATA, "raw_ecb_key_rates_page.csv"), encoding="utf-8")))
_ext = dfr_changes + [(d, v) for d, v in _kr_rows if d > dfr_changes[-1][0]]


def dfr_q_ext(q):
    vals = []
    for m in quarter_months(q):
        rate = None
        for d, v in _ext:
            if d[:7] <= m:
                rate = v
        vals.append(rate)
    return mean(vals)


def sd_pop(xs):
    m_ = mean(xs); return math.sqrt(mean([(x - m_) ** 2 for x in xs]))
test_q = qrange("2025-Q3", "2027-Q2")
last_q = qrange("2023-Q3", "2025-Q2")
sd_test = sd_pop([dfr_q_ext(q) - dfr_q_ext(qshift(q, -4)) for q in test_q])
sd_last = sd_pop([dfr_q(q) - dfr_q(qshift(q, -4)) for q in last_q])
S8 = wcb_setup(exposure_rows(rows_gdp("2023-Q3", PANEL_Q1, EA18)), 0, [])
se_test = S8["se"] * sd_last / sd_test
V["test_sd_dfr"], V["last_sd_dfr"], V["test_se"] = fmt(sd_test, 2), fmt(sd_last, 2), fmt(se_test, 1)
V["test_false_fail"] = fmt(100 * 0.5 * math.erfc(-float(V["ex_test_line"].replace("−", "-")) / se_test / math.sqrt(2)), 0)
cuts = sum(1 for q in test_q if dfr_q_ext(q) - dfr_q_ext(qshift(q, -4)) < 0)
V["test_cut_q"] = str(cuts)


# ---------------------------------------------------------------- round 6 additions
# Euribor (ECB FM), the market rate most variable loans reset on: pass-through, and an exposure built on it
eur = load("raw_ecb_euribor.csv")
e12 = eur["euribor_12m"]["U2"]
V["eur12_r0"], V["eur12_r1"] = fmt(e12[R0], 2), fmt(e12[R1], 2)
V["eur12_rise"] = fmt(r2(e12[R1]) - r2(e12[R0]), 2)
V["pass_eur"] = fmt(100 * float(V["hi_rise"]) / float(V["eur12_rise"]), 0)


def eur_q(q):
    return mean([e12[m] for m in quarter_months(q)])


def exposure_rows_eur(rows_):
    return [(c, q, y, expo[c] / 100 * (eur_q(q) - eur_q(qshift(q, -4))), xo) + tuple(r[5:])
            for r in rows_ for (c, q, y, xn, xo) in [r[:5]]]


DEUR, DEUR_Q = max((eur_q(q) - eur_q(qshift(q, -4)), q) for q in qrange("2022-Q1", "2024-Q4"))
EXGAP_E = r2(SHGAP / 100 * DEUR)
V["deur"], V["deur_q"], V["exgap_e"] = fmt(DEUR, 2), DEUR_Q.replace("-", " "), fmt(EXGAP_E, 2)


def lagged_rows(rows_):
    """Exposure one year earlier: variable share x the deposit rate's change from q-8 to q-4."""
    return [(c, q, y, expo[c] / 100 * (dfr_q(qshift(q, -4)) - dfr_q(qshift(q, -8))), xo) + tuple(r[5:])
            for r in rows_ for (c, q, y, xn, xo) in [r[:5]]]


def momentum_rows(rows_):
    out = []
    for r in rows_:
        try:
            out.append(r[:6] + (100 * (real_hp(r[0], r[1]) / real_hp(r[0], qshift(r[1], -4)) - 1),))
        except (KeyError, TypeError):
            continue
    return out


extra = [("exeur", exposure_rows_eur(R18), 0, [], EXGAP_E),
         ("exeur21", exposure_rows_eur(rows_gdp("2021-Q3", PANEL_Q1, EA18)), 0, [], EXGAP_E),
         ("exlag", lagged_rows(R18), 0, [], EXGAP),
         ("exlag21", lagged_rows(rows_gdp("2021-Q3", PANEL_Q1, EA18)), 0, [], EXGAP),
         ("exmom", exposure_rows(momentum_rows(R18)), 0, [3], EXGAP)]
for tag, rows_, col, ctrl, scale in extra:
    S = wcb_setup(rows_, col, ctrl)
    lo_, hi_ = wcb_range(S)
    p0 = wcb_p(S, 0.0)
    wcb[tag] = (S["b"], S["se"], p0, lo_, hi_, S["G"], scale)
    V[f"w_{tag}_b"], V[f"w_{tag}_p"] = fmt(S["b"], 2), fmt(p0, 2)
    V[f"w_{tag}_lo"], V[f"w_{tag}_hi"] = fmt(lo_, 2), fmt(hi_, 2)
    V[f"w_{tag}_drag"] = fmt(max(0.0, -round(lo_, 2) * scale), 1)
    V[f"w_{tag}_n"] = str(len(rows_))
V["exmom_n_lost"] = str(len(R18) - len(momentum_rows(R18)))
# the widest slowdown left open by any version on the page that compares the two groups (the six and the five
# alone are left out: they compare countries only within one group)
pool = {t: float(V[f"w_{t}_drag"]) for t in ("ex", "exgdp", "ex11", "ex11s", "ex21", "exh0", "ex21h0", "extr",
                                             "exeur", "exeur21", "exlag", "exlag21", "exmom", "exearly",
                                             "main", "gdp", "lend", "eleven", "from2011", "from2021", "nobaltic",
                                             "early", "earlygdp")}
tmax = max(pool, key=pool.get)
V["all_max"], V["all_max_tag"] = fmt(pool[tmax], 1), tmax
V["grid_or_chart_max"] = fmt(max(float(V["grid_max"]), float(V["ex_drag_max"])), 1)
# the test's standard error from the bootstrap range of the last eight quarters on file (range width / 3.92)
se_b8 = (float(V["ex_last8_hi"].replace("−", "-")) - float(V["ex_last8_lo"].replace("−", "-"))) / 3.92
V["last8_se_b"] = fmt(se_b8, 2)
se_tb = round(se_b8, 2) * round(sd_last, 2) / round(sd_test, 2)
V["test_se_b"] = fmt(se_tb, 1)
V["test_false_fail_b"] = fmt(100 * 0.5 * math.erfc(-float(V["ex_test_line"].replace("−", "-")) / se_tb / math.sqrt(2)), 0)
# payment on a 25-year repayment loan of EUR 100,000 at the variable-rate group's rate in December 2021 and 2023
def annuity(rate, years=25):
    i = rate / 100 / 12
    return 12 * 100000 * i / (1 - (1 + i) ** (-12 * years))
V["pay_r0"], V["pay_r1"] = fmt(hi0, 2), fmt(hi1, 2)
V["pay_rise"] = f"{round(annuity(r2(hi1)) - annuity(r2(hi0)), -1):,.0f}"



# ---------------------------------------------------------------- round 7 additions
# leverage-weighted exposure: variable share x mortgage stock / nominal GDP (2021) x yearly change in the deposit rate
gdpn = load("raw_eurostat_gdp.csv")["gdp_cp_meur"]
lev = {c: loans["stock_eur_m"][c]["2021-12"] / sum(gdpn[c][f"2021-Q{i}"] for i in range(1, 5)) for c in EA18}
V["lev_FI"], V["lev_LT"] = fmt(100 * lev["FI"], 0), fmt(100 * lev["LT"], 0)
LEVSH = {c: expo[c] / 100 * lev[c] for c in EA18}
LEV_HI, LEV_LO = r2(100 * mean([LEVSH[c] for c in HI])), r2(100 * mean([LEVSH[c] for c in LO]))
V["levsh_hi"], V["levsh_lo"] = fmt(LEV_HI, 2), fmt(LEV_LO, 2)
EXGAP_L = r2((LEV_HI - LEV_LO) / 100 * DDFR)
V["exgap_l"] = fmt(EXGAP_L, 2)


def lev_rows(rows_):
    return [(c, q, y, LEVSH[c] * (dfr_q(q) - dfr_q(qshift(q, -4))), xo) + tuple(r[5:])
            for r in rows_ for (c, q, y, xn, xo) in [r[:5]]]


more = [("exlev", lev_rows(R18), 0, [], EXGAP_L),
        ("exlev21", lev_rows(rows_gdp("2021-Q3", PANEL_Q1, EA18)), 0, [], EXGAP_L),
        ("exlag21g", lagged_rows(rows_gdp("2021-Q3", PANEL_Q1, EA18)), 0, [2], EXGAP),
        ("exrise_t", exposure_rows(rows_gdp(PANEL_Q0, "2023-Q4", EA18)), 0, [], EXGAP)]
for tag, rows_, col, ctrl, scale in more:
    S = wcb_setup(rows_, col, ctrl)
    lo_, hi_ = wcb_range(S)
    p0 = wcb_p(S, 0.0)
    wcb[tag] = (S["b"], S["se"], p0, lo_, hi_, S["G"], scale)
    V[f"w_{tag}_b"], V[f"w_{tag}_p"] = fmt(S["b"], 2), fmt(p0, 2)
    V[f"w_{tag}_lo"], V[f"w_{tag}_hi"] = fmt(lo_, 2), fmt(hi_, 2)
    V[f"w_{tag}_drag"] = fmt(max(0.0, -round(lo_, 2) * scale), 1)
for t in ("exlev", "exlev21", "exlag21g"):
    pool[t] = float(V[f"w_{t}_drag"])
tmax = max(pool, key=pool.get)
V["all_max"], V["all_max_tag"] = fmt(pool[tmax], 1), tmax
# the year-earlier family's central estimate at the exposure gap
V["exlag21_central"] = fmt(-float(V["w_exlag21_b"].replace("−", "-")) * EXGAP, 1)
# the grid's median slowdown left open
gd = sorted(g[0] for g in grid)
V["grid_median"] = fmt((gd[7] + gd[8]) / 2, 1)
# the test window's squared variation from the quarters of cuts (deposit rate below a year earlier), demeaned
chg = [dfr_q_ext(q) - dfr_q_ext(qshift(q, -4)) for q in test_q]
mc = mean(chg)
V["test_cut_share"] = fmt(100 * sum((x - mc) ** 2 for x in chg if x < 0) / sum((x - mc) ** 2 for x in chg), 0)
# every quoted bootstrap result in one file
rows_out = []
for tag in sorted(wcb):
    b0, se0, p0, lo_, hi_, g0, scale = wcb[tag]
    rows_out.append([tag, f"{b0:.2f}", f"{lo_:.2f}" if math.isfinite(lo_) else "", f"{hi_:.2f}" if math.isfinite(hi_) else "",
                     f"{p0:.3f}", g0, f"{scale:.2f}"])
write_csv("table_versions.csv", ["version", "estimate", "wild_bootstrap_95_low", "wild_bootstrap_95_high",
                                 "wild_bootstrap_p", "countries", "scale_pp"], rows_out)

# the chart and table of versions, final: the grid's and the extra versions, plus the yardstick
wlab2 = [("Exposure fixed in advance", "Exposure, 2016–25 (main)", "Main", "ex"),
         ("Exposure fixed in advance", "Exposure + GDP", "+ GDP", "exgdp"),
         ("Exposure fixed in advance", "Exposure + momentum", "+ momentum", "exmom"),
         ("Exposure fixed in advance", "Exposure + country trends", "+ trends", "extr"),
         ("Exposure fixed in advance", "Exposure, 11 grouped only", "11 grouped", "ex11"),
         ("Exposure fixed in advance", "Exposure on Euribor", "Euribor", "exeur"),
         ("Exposure fixed in advance", "Exposure weighted by mortgage debt", "Debt-weighted", "exlev"),
         ("Exposure fixed in advance", "Exposure from 2011", "From 2011", "ex11s"),
         ("Exposure fixed in advance", "Exposure from 2021 Q3", "From 2021", "ex21"),
         ("Exposure fixed in advance", "Exposure on Euribor from 2021 Q3", "Euribor 2021", "exeur21"),
         ("Exposure fixed in advance", "Debt-weighted from 2021 Q3", "Debt-wtd 2021", "exlev21"),
         ("Exposure fixed in advance", "Exposure, prices same year", "Same year", "exh0"),
         ("Exposure fixed in advance", "From 2021 Q3, prices same year", "2021 same yr", "ex21h0"),
         ("Exposure a year earlier", "A year earlier, 2016–25", "Earlier", "exlag"),
         ("Exposure a year earlier", "A year earlier, from 2021 Q3", "Earlier 2021", "exlag21"),
         ("Exposure a year earlier", "A year earlier, from 2021 Q3, + GDP", "Earlier 2021 + GDP", "exlag21g"),
         ("Rate on existing loans", "Existing rate, 2016–25", "Existing", "main"),
         ("Rate on existing loans", "Existing rate, 11 grouped only", "Existing 11", "eleven"),
         ("Rate on existing loans", "Existing rate from 2021 Q3", "Existing 2021", "from2021")]
out = []
for grp_, lab, short, tag in wlab2:
    b0, se0, p0, lo_, hi_, g0, scale = wcb[tag]
    out.append([grp_, lab, short, f"{b0:.2f}", f"{lo_:.2f}", f"{hi_:.2f}", f"{p0:.2f}", g0, f"{scale:.2f}",
                f"{max(0.0, -round(lo_, 2) * scale):.1f}"])
out.append(["For scale (central estimates)", "New-loan link × gap, 2016–25", "New-loan 2016–25", V["w_new_only_b"].replace("−", "-"),
            V["w_new_only_lo"].replace("−", "-"), V["w_new_only_hi"].replace("−", "-"), V["w_new_only_p"], 18, f"{GAP4:.2f}", V["bench"]])
out.append(["For scale (central estimates)", "New-loan link × gap, from 2021 Q3", "New-loan 2021", V["w_new21_b"].replace("−", "-"),
            V["w_new21_lo"].replace("−", "-"), V["w_new21_hi"].replace("−", "-"), V["w_new21_p"], 18, f"{GAP4:.2f}", V["bench21"]])
write_csv("chart_panel_bounds.csv", ["group", "version", "short", "estimate_pp_per_pp", "wild_bootstrap_95_low",
                                     "wild_bootstrap_95_high", "wild_bootstrap_p", "countries", "scale_pp",
                                     "largest_drag_left_open_pp"], out)
V["chart_n"] = str(len(wlab2))
V["chart_neg_n"] = str(sum(1 for r in out[:len(wlab2)] if float(r[3]) < 0))
assert V["chart_neg_n"] == "4"
V["chart_pos_n"] = str(sum(1 for r in out[:len(wlab2)] if float(r[3]) > 0))
V["ex_pos_n"] = str(sum(1 for r in out[:len(wlab2)] if r[0] != "Rate on existing loans" and float(r[3]) > 0))
V["ex_n"] = str(sum(1 for r in out[:len(wlab2)] if r[0] != "Rate on existing loans"))

# pass-through: the variable-rate group's rise against the deposit rate's
V["pass_dfr"] = fmt(100 * float(V["hi_rise"]) / float(V["dfr_rise"].replace("−", "-")), 0)


# ---------------------------------------------------------------- spark and checks
assert abs(float(V["hi_rise"]) - (hi1 - hi0)) < 0.006
for k, v in V.items():
    assert isinstance(v, str), k
# The ECB's latest change from its key-rates page (raw_ecb_key_rates_page.csv, written by
# analysis/variable-rate-mortgages/fetch_key_rates.py): a change announced but not yet in force is not in the FM file.
import csv as _csv, datetime as _dt
_kr = list(_csv.DictReader(open(os.path.join(ROOT, "docs", "data", SLUG, "raw_ecb_key_rates_page.csv"), encoding="utf-8")))
_last = _kr[-1]
_d = _dt.date.fromisoformat(_last["effective_date"])
V["dfr_announced"] = "%.2f" % float(_last["deposit_facility_rate"])
V["dfr_announced_date"] = f"{_d.day} {_d.strftime('%B')} {_d.year}"
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
    f.write("\n")
print(len(V), "values written")

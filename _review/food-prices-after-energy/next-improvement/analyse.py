#!/usr/bin/env python3
"""Why did food prices stay high after energy prices fell?

Reads the raw monthly series in docs/data/food-prices-after-energy/ (raw_*.csv) and writes
the chart CSVs next to them, plus content/analyses/food-prices-after-energy/values.json.
Python standard library only. Run from the repository root:

    python analysis/food-prices-after-energy/analyse.py
"""
import csv
import json
import math
import os

SLUG = "food-prices-after-energy"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")

# Every series has November 2026 on the copies read on 18 December 2026 (fetch.py), so every
# calculation stops there (October 2026 until the revision of 18 December 2026).
START, END = "2005-01", "2026-11"
FIT_END = "2019-12"      # the lag model is estimated on data up to here
TEST_START = "2020-01"   # and asked to predict from here
PEAK, TROUGH = "2022-03", "2025-12"   # the window in which commodities and energy fell
BLOCKS = [(0, 2), (3, 5), (6, 8), (9, 11), (12, 17)]   # lags, in months, of commodity price changes
HAC_LAGS = 12


def load(name, col="value"):
    out = {}
    with open(os.path.join(DATA, f"raw_{name}.csv"), newline="") as f:
        for r in csv.DictReader(f):
            m = r["date"][:7]
            if START <= m <= END and r[col] != ".":
                out[m] = float(r[col])
    return out


def write_csv(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


# ---------- small linear algebra (lists of lists) ----------
def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a):
    return [list(r) for r in zip(*a)]


def inverse(a):
    n = len(a)
    m = [list(r) + [1.0 if i == j else 0.0 for j in range(n)] for i, r in enumerate(a)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(m[r][c]))
        m[c], m[p] = m[p], m[c]
        d = m[c][c]
        m[c] = [x / d for x in m[c]]
        for r in range(n):
            if r != c and m[r][c] != 0.0:
                f = m[r][c]
                m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return [r[n:] for r in m]


def ols(y, X):
    """Least squares with Newey-West (Bartlett, HAC_LAGS lags) covariance.
    Returns coefficients, covariance matrix, R squared, residuals."""
    n, k = len(y), len(X[0])
    Xt = transpose(X)
    XtXi = inverse(matmul(Xt, X))
    b = [r[0] for r in matmul(XtXi, matmul(Xt, [[v] for v in y]))]
    e = [yi - sum(bi * xi for bi, xi in zip(b, row)) for yi, row in zip(y, X)]
    u = [[xi * ei for xi in row] for row, ei in zip(X, e)]
    S = matmul(transpose(u), u)
    for lag in range(1, HAC_LAGS + 1):
        w = 1 - lag / (HAC_LAGS + 1)
        G = matmul(transpose(u[lag:]), u[:-lag])
        for i in range(k):
            for j in range(k):
                S[i][j] += w * (G[i][j] + G[j][i])
    V = matmul(matmul(XtXi, S), XtXi)
    my = sum(y) / n
    r2 = 1 - sum(x * x for x in e) / sum((v - my) ** 2 for v in y)
    return b, V, r2, e


def lincomb(b, V, c):
    """Value and standard error of the linear combination c'b."""
    val = sum(ci * bi for ci, bi in zip(c, b))
    var = sum(c[i] * V[i][j] * c[j] for i in range(len(c)) for j in range(len(c)))
    return val, math.sqrt(var)


def pct(a, b):
    return 100 * (b / a - 1)


def main():
    v = {}
    MN0 = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    fao = load("FAO_food_price_index", "food")
    cereals = load("FAO_food_price_index", "cereals")
    brent = load("POILBREUSDM")
    gas = load("PNGASEUUSDM")
    usf = load("CUSR0000SAF11")
    ppi = load("PCU311311")
    wage = load("AHETPI")
    euf = load("CP0110EUCCM086NEST")
    eue = load("ENRGY0EUCCM086NEST")

    # October 2025 was not published for the US consumer price index (no survey that month).
    # It is filled with the geometric mean of September and November 2025 so that monthly
    # changes can be computed; the two months' combined change is unaffected.
    full_usf = {}
    with open(os.path.join(DATA, "raw_CUSR0000SAF11.csv"), newline="") as f:
        for r in csv.DictReader(f):
            if r["value"] != ".":
                full_usf[r["date"][:7]] = float(r["value"])
    assert "2025-10" not in usf
    usf["2025-10"] = math.sqrt(full_usf["2025-09"] * full_usf["2025-11"])
    v["usf_filled_oct25"] = f"{usf['2025-10']:.1f}"

    months = sorted(m for m in fao if m <= END)
    T = len(months)
    idx = {m: i for i, m in enumerate(months)}
    for name, d in (("fao", fao), ("brent", brent), ("gas", gas), ("usf", usf), ("ppi", ppi), ("wage", wage)):
        assert all(m in d for m in months), name

    def dlog(d):
        return [None] + [100 * math.log(d[months[t]] / d[months[t - 1]]) for t in range(1, T)]

    d_fao, d_brent, d_usf, d_ppi, d_wage = dlog(fao), dlog(brent), dlog(usf), dlog(ppi), dlog(wage)

    def block(x, a, b, t):
        """Sum of the monthly changes of x at lags a..b before month t (None if not available)."""
        if t - b < 1:
            return None
        return sum(x[t - k] for k in range(a, b + 1))

    def design(t, parts):
        row = [1.0]
        for x, blocks in parts:
            for a, b in blocks:
                val = block(x, a, b, t)
                if val is None:
                    return None
                row.append(val)
        return row

    def fit(dep, parts, first, last):
        ts = [t for t in range(1, T) if first <= months[t] <= last and design(t, parts) is not None]
        X = [design(t, parts) for t in ts]
        y = [dep[t] for t in ts]
        return ols(y, X) + (ts,)

    nb = len(BLOCKS)
    # Each regressor is a SUM of monthly changes over a block of lags, so a lasting 1% rise shows up in a
    # block for as many months as the block is long. The long-run effect is therefore the sum of the
    # coefficients weighted by block length (3, 3, 3, 3, 6), not their plain sum.
    wl = [float(bb - a + 1) for a, bb in BLOCKS]
    ones = [0.0] + wl

    # ---------- 1. What fell and what did not ----------
    for key, d, dec in (("brent", brent, 0), ("gas", gas, 0), ("fao", fao, 0), ("cereals", cereals, 0), ("usf", usf, 0)):
        v[f"{key}_peak_trough"] = f"{pct(d[PEAK], d[TROUGH]):.0f}".replace("-", "")
        v[f"{key}_since2019"] = f"{pct(d['2019-12'], d[END]):.0f}"
    v["ppi_since2019"] = f"{pct(ppi['2019-12'], ppi[END]):.1f}"
    v["brent_peak"], v["brent_trough"], v["brent_end"] = f"{brent[PEAK]:.0f}", f"{brent[TROUGH]:.0f}", f"{brent[END]:.0f}"
    v["brent_2026_rise"] = f"{pct(brent[TROUGH], brent[END]):.0f}"
    v["gas_2026_rise"] = f"{pct(gas[TROUGH], gas[END]):.0f}"
    v["fao_2026_rise"] = f"{pct(fao[TROUGH], fao[END]):.0f}"
    v["usf_2026_rise"] = f"{pct(usf[TROUGH], usf[END]):.1f}"
    v["fao_peak"], v["fao_trough"], v["fao_end"] = f"{fao[PEAK]:.1f}", f"{fao[TROUGH]:.1f}", f"{fao[END]:.1f}"
    v["fao_dec2019"] = f"{fao['2019-12']:.1f}"
    v["fao_2019avg"] = f"{sum(fao[m] for m in months if m[:4] == '2019') / 12:.1f}"
    v["fao_end_vs_2019"] = f"{pct(float(v['fao_2019avg']), fao[END]):.0f}"
    v["usf_12m_end"] = f"{pct(usf[months[T - 13]], usf[END]):.1f}"   # base November 2025, a published value
    v["usf_12m_peak"] = f"{max(pct(usf[months[t - 12]], usf[months[t]]) for t in range(12, T)):.1f}"
    tpk = max(range(12, T), key=lambda t: usf[months[t]] / usf[months[t - 12]])
    v["usf_12m_peak_month"] = months[tpk]
    # falls in the grocery index: how common, how large
    y12 = [(months[t], pct(usf[months[t - 12]], usf[months[t]])) for t in range(12, T)]
    lo = min(y12, key=lambda p: p[1])
    v["usf_12m_min"], v["usf_12m_min_month"] = f"{lo[1]:.1f}".replace("-", ""), lo[0]
    v["usf_12m_neg_share"] = f"{100 * sum(1 for _, x in y12 if x < 0) / len(y12):.0f}"
    v["fao_12m_to_min_month"] = f"{pct(fao[months[idx[lo[0]] - 12]], fao[lo[0]]):.0f}".replace("-", "")
    post = [x for m, x in y12 if m >= "2023-01"]
    v["usf_12m_min_since2023"] = f"{min(post):.1f}"

    base = "2019-12"
    # two decimals in the file: the chart labels whole numbers, and a stored value ending in .5 would be rounded twice
    lev = [(m, f"{100 * brent[m] / brent[base]:.2f}", f"{100 * fao[m] / fao[base]:.2f}", f"{100 * usf[m] / usf[base]:.2f}",
            f"{100 * wage[m] / wage[base]:.2f}")
           for m in months if m >= base]
    write_csv("chart_levels.csv", ["month", "brent_crude", "world_food_commodities", "us_grocery_prices", "us_hourly_pay"], lev)
    v["lev_brent_end"], v["lev_fao_end"], v["lev_usf_end"] = (f"{100 * x[END] / x[base]:.1f}" for x in (brent, fao, usf))
    # headline figures are recomputed from the rounded index values shown in the lead chart
    L = {r[0]: [float(x) for x in r[1:]] for r in lev}
    v["wage_peak_trough"] = f"{pct(L[PEAK][3], L[TROUGH][3]):.0f}"
    for j, key in enumerate(("brent", "fao", "usf")):
        v[f"{key}_peak_trough"] = f"{pct(L[PEAK][j], L[TROUGH][j]):.0f}".replace("-", "")
        # from the unrounded series: the chart labels whole numbers, so a one-decimal figure cannot be redone from it
        # (round 1 of 18 December 2026: 130.95 in the file gave 30.9 for an unrounded 30.952)
        v[f"{key}_since2019"] = f"{pct((brent, fao, usf)[j]['2019-12'], (brent, fao, usf)[j][END]):.1f}"
        v[f"lev_{key}_peak"], v[f"lev_{key}_trough"] = f"{L[PEAK][j]:.1f}", f"{L[TROUGH][j]:.1f}"

    # the 2008-09 episode, when grocery prices did fall
    f08 = max((m for m in months if m[:4] == "2008"), key=lambda m: fao[m])
    f09 = min((m for m in months if f08 < m <= "2009-12"), key=lambda m: fao[m])
    u08 = max((m for m in months if "2008-01" <= m <= "2009-06"), key=lambda m: usf[m])
    u09 = min((m for m in months if u08 < m <= "2010-12"), key=lambda m: usf[m])
    v["fao08_peak_month"], v["fao09_trough_month"] = f08, f09
    v["fao08_fall"] = f"{pct(fao[f08], fao[f09]):.0f}".replace("-", "")
    v["usf08_peak_month"], v["usf09_trough_month"] = u08, u09
    v["usf08_fall"] = f"{pct(usf[u08], usf[u09]):.1f}".replace("-", "")
    # 2011 to 2016: commodities fell for five years
    f11 = max((m for m in months if "2010-01" <= m <= "2012-12"), key=lambda m: fao[m])
    f16 = min((m for m in months if "2015-01" <= m <= "2016-12"), key=lambda m: fao[m])
    v["fao11_month"], v["fao16_month"] = f11, f16
    v["fao11_16_fall"] = f"{pct(fao[f11], fao[f16]):.0f}".replace("-", "")
    v["usf11_16_rise"] = f"{pct(usf[f11], usf[f16]):.0f}"
    v["wage11_16_rise"] = f"{pct(wage[f11], wage[f16]):.0f}"
    v["fao05_19"] = f"{pct(fao['2005-01'], fao['2019-12']):.0f}"
    v["usf05_19"] = f"{pct(usf['2005-01'], usf['2019-12']):.0f}"
    v["wage05_19"] = f"{pct(wage['2005-01'], wage['2019-12']):.0f}"
    v["wage_12m_end"] = f"{pct(wage[months[T - 13]], wage[END]):.1f}"
    v["wage_12m_2009"] = f"{pct(wage['2008-11'], wage['2009-11']):.1f}"
    v["fao_plus10"] = f"{1.1 * fao[END]:.0f}"

    # ---------- 2. Pass-through estimated before 2020 ----------
    parts = [(d_fao, BLOCKS)]
    b, V, r2, e, ts = fit(d_usf, parts, START, FIT_END)
    lr, lr_se = lincomb(b, V, ones)
    # check the long-run figure by feeding a lasting 1% step through the fitted model
    step = [0.0] * 40
    step[20] = 1.0
    sim = sum(sum(c * sum(step[t - k] for k in range(a, bb + 1)) for c, (a, bb) in zip(b[1:], BLOCKS)) for t in range(20, 40))
    assert abs(sim - lr) < 1e-9, (sim, lr)
    v["n_fit"] = str(len(ts))
    v["fit_first"], v["fit_last"] = months[ts[0]], months[ts[-1]]
    v["lr"], v["lr_se"] = f"{lr:.3f}", f"{lr_se:.3f}"
    v["lr_10"] = f"{10 * lr:.2f}"            # effect of a 10% commodity rise, in per cent
    v["lr_10_lo"], v["lr_10_hi"] = f"{10 * (lr - 1.96 * lr_se):.2f}", f"{10 * (lr + 1.96 * lr_se):.2f}"
    v["const"] = f"{b[0]:.3f}"
    v["const_annual"] = f"{12 * b[0]:.2f}"   # two decimals so that 1.39 x 83 / 12 = 9.6 can be redone
    v["fit_r2"] = f"{100 * r2:.0f}"
    rows, cum = [], 0.0
    for (a, bb), coef in zip(BLOCKS, b[1:]):
        cum += coef * (bb - a + 1)
        rows.append((f"After {bb + 1} months", f"{bb + 1}m", f"{10 * cum:.2f}"))
    write_csv("chart_passthrough.csv", ["horizon", "short", "grocery_price_rise_logpts"], rows)
    v["pt_3m"], v["pt_6m"], v["pt_12m"], v["pt_18m"] = rows[0][2], rows[1][2], rows[3][2], rows[4][2]
    v["pt_12m_share"] = f"{100 * float(rows[3][2]) / float(rows[4][2]):.0f}"

    # does oil add anything once food commodities are in?
    b2, V2, r22, _, ts2 = fit(d_usf, [(d_fao, BLOCKS), (d_brent, [(0, 5), (6, 11)])], START, FIT_END)
    oil, oil_se = lincomb(b2, V2, [0.0] * (1 + nb) + [6.0, 6.0])
    v["oil_lr"], v["oil_se"] = f"{oil:.3f}", f"{oil_se:.3f}"
    v["oil_t"] = f"{oil / oil_se:.1f}"
    v["oil_10"] = f"{10 * oil:.2f}"
    v["oil_10_se"] = f"{10 * oil_se:.2f}"
    # oil alone, without food commodities
    b3, V3, _, _, _ = fit(d_usf, [(d_brent, BLOCKS)], START, FIT_END)
    oa, oa_se = lincomb(b3, V3, ones)
    v["oil_alone_10"], v["oil_alone_t"] = f"{10 * oa:.2f}", f"{oa / oa_se:.1f}"

    # rises against falls
    d_pos = [None] + [max(x, 0.0) for x in d_fao[1:]]
    d_neg = [None] + [min(x, 0.0) for x in d_fao[1:]]
    for tag, last in (("pre", FIT_END), ("full", END)):
        ba, Va, _, _, tsa = fit(d_usf, [(d_pos, BLOCKS), (d_neg, BLOCKS)], START, last)
        up, up_se = lincomb(ba, Va, [0.0] + wl + [0.0] * nb)
        dn, dn_se = lincomb(ba, Va, [0.0] + [0.0] * nb + wl)
        df, df_se = lincomb(ba, Va, [0.0] + wl + [-x for x in wl])
        v[f"asym_up_{tag}"], v[f"asym_dn_{tag}"] = f"{10 * up:.2f}", f"{10 * dn:.2f}"
        v[f"asym_up_se_{tag}"], v[f"asym_dn_se_{tag}"] = f"{10 * up_se:.2f}", f"{10 * dn_se:.2f}"
        v[f"asym_t_{tag}"] = f"{df / df_se:.1f}"
        v[f"asym_n_{tag}"] = str(len(tsa))

    # full-sample estimate, and a longer lag, as checks
    bf, Vf, _, _, tsf = fit(d_usf, parts, START, END)
    lrf, lrf_se = lincomb(bf, Vf, ones)
    v["lr_10_full"], v["lr_10_full_se"] = f"{10 * lrf:.2f}", f"{10 * lrf_se:.2f}"
    long_blocks = BLOCKS + [(18, 23)]
    bl, Vl, _, _, _ = fit(d_usf, [(d_fao, long_blocks)], START, FIT_END)
    lrl, _ = lincomb(bl, Vl, [0.0] + wl + [6.0])
    v["lr_10_24m"] = f"{10 * lrl:.2f}"

    # factory-gate food prices respond more
    bp, Vp, _, _, _ = fit(d_ppi, parts, START, FIT_END)
    lrp, lrp_se = lincomb(bp, Vp, ones)
    v["ppi_lr_10"], v["ppi_lr_10_se"] = f"{10 * lrp:.2f}", f"{10 * lrp_se:.2f}"

    # ---------- 3. Asking the pre-2020 model to predict 2020 to 2026 ----------
    t0 = idx[TEST_START]
    test = list(range(t0, T))
    v["n_test"] = str(len(test))
    comm = [sum(c * x for c, x in zip(b[1:], design(t, parts)[1:])) for t in test]
    actual = sum(d_usf[t] for t in test)
    trend = b[0] * len(test)
    commodity = sum(comm)
    v["dec_actual"] = f"{actual:.1f}"
    v["dec_trend"] = f"{trend:.1f}"
    v["dec_comm"] = f"{commodity:.1f}"
    v["dec_gap"] = f"{float(v['dec_actual']) - float(v['dec_trend']) - float(v['dec_comm']):.1f}"
    v["dec_pred"] = f"{float(v['dec_trend']) + float(v['dec_comm']):.1f}"
    for k in ("trend", "comm", "gap"):
        v[f"dec_{k}_share"] = f"{100 * float(v['dec_' + k]) / float(v['dec_actual']):.0f}"
    write_csv("chart_decomposition.csv", ["part", "short", "log_points"],
              [("Drift at the 2006 to 2019 average rate", "Drift", v["dec_trend"]),
               ("World food commodity prices", "Commodities", v["dec_comm"]),
               ("Not explained by either", "Unexplained", v["dec_gap"])])
    wage_trend = sum(d_wage[t] for t in ts) / len(ts)
    wage_actual = sum(d_wage[t] for t in test)
    # printed to two decimals so that the excess can be redone from the figures on the page (site-wide check, run 28)
    v["wage_trend_annual"] = f"{12 * wage_trend:.2f}"
    v["wage_actual"] = f"{wage_actual:.1f}"
    v["wage_excess"] = f"{float(v['wage_actual']) - float(v['wage_trend_annual']) * len(test) / 12:.1f}"
    assert abs(float(v["wage_excess"]) - (wage_actual - wage_trend * len(test))) < 0.051, "wage excess does not survive rounding"
    v["wage_months"] = str(len(test))

    la = lp = lw = 0.0
    rows, gap_at, wex_at = [("2019-12", "100.00", "100.00", "100.00")], {}, {}
    for i, t in enumerate(test):
        la += d_usf[t]
        lp += b[0] + comm[i]
        lw += d_wage[t]
        gap_at[months[t]] = la - lp
        wex_at[months[t]] = lw - wage_trend * (i + 1)
        # two decimals: the chart labels whole numbers, and a one-decimal value would be rounded twice (round 2, 18 December 2026)
        rows.append((months[t], f"{100 * math.exp(la / 100):.2f}", f"{100 * math.exp(lp / 100):.2f}", f"{100 * math.exp(lw / 100):.2f}"))
    oos_rows = rows   # written in section 4b, with the cost-index path added
    v["oos_actual_end"], v["oos_pred_end"], v["oos_wage_end"] = (f"{float(x):.1f}" for x in rows[-1][1:])
    v["oos_actual_rise"] = f"{float(rows[-1][1]) - 100:.1f}"
    v["oos_pred_rise"] = f"{float(rows[-1][2]) - 100:.1f}"
    v["oos_wage_rise"] = f"{float(rows[-1][3]) - 100:.1f}"
    for m in ("2021-06", "2022-12", END):
        v[f"gap_{m.replace('-', '_')}"] = f"{gap_at[m]:.1f}"
        v[f"wex_{m.replace('-', '_')}"] = f"{wex_at[m]:.1f}"
    v["gap_2026_11"] = v["dec_gap"]
    v["gap_opened"] = f"{float(v['gap_2022_12']) - float(v['gap_2021_06']):.1f}"
    v["wex_opened"] = f"{float(v['wex_2022_12']) - float(v['wex_2021_06']):.1f}"
    v["gap_after"] = f"{float(v['gap_2026_11']) - float(v['gap_2022_12']):.1f}"
    v["wex_after"] = f"{float(v['wex_2026_11']) - float(v['wex_2022_12']):.1f}"
    # what the commodity fall was worth: model contribution over the fall window plus the lag length
    i_pk, i_tr = idx[PEAK] - t0, idx[TROUGH] - t0
    v["comm_at_peak_cum"] = f"{sum(comm[:i_pk + 1]):.1f}"
    cmax_i = max(range(len(comm)), key=lambda i: sum(comm[:i + 1]))
    v["comm_cum_max"], v["comm_cum_max_month"] = f"{sum(comm[:cmax_i + 1]):.1f}", months[test[cmax_i]]
    v["comm_giveback"] = f"{float(v['comm_cum_max']) - float(v['dec_comm']):.1f}"
    v["fall_effect"] = f"{lr * 100 * math.log(fao[TROUGH] / fao[PEAK]):.1f}".replace("-", "")
    # the same sums with the pass-through estimated on the whole sample
    comm_f = sum(sum(c * x for c, x in zip(bf[1:], design(t, parts)[1:])) for t in test)
    v["dec_comm_full"] = f"{comm_f:.1f}"
    v["dec_comm_full_share"] = f"{100 * float(v['dec_comm_full']) / float(v['dec_actual']):.0f}"
    # model's prediction for the twelve months in which grocery prices fell most
    tm = idx[v["usf_12m_min_month"]]
    v["pred_12m_min"] = f"{sum(b[0] + sum(c * x for c, x in zip(b[1:], design(t, parts)[1:])) for t in range(tm - 11, tm + 1)):.1f}"
    v["actual_12m_min_log"] = f"{sum(d_usf[t] for t in range(tm - 11, tm + 1)):.1f}"
    # the same exercise one period earlier: fit to 2012, predict 2013 to 2019
    bq, _, _, _, tsq = fit(d_usf, parts, START, "2012-12")
    tq = [t for t in range(T) if "2013-01" <= months[t] <= "2019-12"]
    pq = sum(bq[0] + sum(c * x for c, x in zip(bq[1:], design(t, parts)[1:])) for t in tq)
    aq = sum(d_usf[t] for t in tq)
    v["placebo_actual"], v["placebo_pred"] = f"{aq:.1f}", f"{pq:.1f}"
    v["placebo_const_annual"] = f"{12 * bq[0]:.2f}"
    # the part of 2013-2019 not explained once the trend is allowed to be what it was in that period
    bq2, _, _, _, _ = fit(d_usf, parts, "2013-01", "2019-12")
    v["late_const_annual"] = f"{12 * bq2[0]:.2f}"
    v["dec_trend_late"] = f"{bq2[0] * len(test):.1f}"
    v["dec_gap_late"] = f"{float(v['dec_actual']) - float(v['dec_trend_late']) - float(v['dec_comm']):.1f}"

    # ---------- 3b. Checks suggested in review ----------
    # the same model fitted only to 2020 onwards
    bz, Vz, _, _, tsz = fit(d_usf, parts, TEST_START, END)
    lz, lz_se = lincomb(bz, Vz, ones)
    v["lr_10_post"], v["lr_10_post_se"] = f"{10 * lz:.2f}", f"{10 * lz_se:.2f}"
    v["const_annual_post"] = f"{12 * bz[0]:.1f}"
    comm_z = sum(sum(c * x for c, x in zip(bz[1:], design(t, parts)[1:])) for t in test)
    v["dec_comm_post"] = f"{comm_z:.1f}"
    v["dec_comm_post_share"] = f"{100 * float(v['dec_comm_post']) / float(v['dec_actual']):.0f}"
    v["fao_fall_log"] = f"{-100 * math.log(fao[TROUGH] / fao[PEAK]):.1f}"
    # standard error of the post-2020 commodity contribution, and its 95% range as a share of the rise
    cw = [0.0] + [sum(design(t, parts)[j] for t in test) for j in range(1, nb + 1)]
    _, cz_se = lincomb(bz, Vz, cw)
    v["dec_comm_post_se"] = f"{cz_se:.1f}"
    v["dec_comm_post_lo_share"] = f"{100 * (comm_z - 1.96 * cz_se) / actual:.0f}"
    v["dec_comm_post_hi_share"] = f"{100 * (comm_z + 1.96 * cz_se) / actual:.0f}"
    # oil alongside food commodities, since 2020 and over the whole sample
    for tag, first in (("post", TEST_START), ("full", START)):
        bo, Vo, _, _, _ = fit(d_usf, [(d_fao, BLOCKS), (d_brent, [(0, 5), (6, 11)])], first, END)
        o, o_se = lincomb(bo, Vo, [0.0] * (1 + nb) + [6.0, 6.0])
        v[f"oil_10_{tag}"], v[f"oil_t_{tag}"] = f"{10 * o:.2f}", f"{o / o_se:.1f}"
        v[f"oil_10_se_{tag}"] = f"{10 * o_se:.2f}"
    v["fall_effect_post"] = f"{lz * 100 * math.log(fao[TROUGH] / fao[PEAK]):.1f}".replace("-", "")
    # both effects are redone from the figures the page prints (10% effect and log fall), and must agree with the exact ones
    for k, coef, exact in (("fall_effect", "lr_10", lr), ("fall_effect_post", "lr_10_post", lz)):
        shown = float(v[coef]) / 10 * float(v["fao_fall_log"])
        assert abs(shown - float(v[k])) < 0.051, (k, shown, v[k])
        v[k] = f"{shown:.1f}"
    ba, Va, _, _, _ = fit(d_usf, [(d_pos, BLOCKS), (d_neg, BLOCKS)], TEST_START, END)
    up, _ = lincomb(ba, Va, [0.0] + wl + [0.0] * nb)
    dn, _ = lincomb(ba, Va, [0.0] + [0.0] * nb + wl)
    df, df_se = lincomb(ba, Va, [0.0] + wl + [-x for x in wl])
    v["asym_up_post"], v["asym_dn_post"], v["asym_t_post"] = f"{10 * up:.2f}", f"{10 * dn:.2f}", f"{df / df_se:.1f}"

    # the factory gate: the same out-of-sample sums for producer prices of food manufacturing
    p_act = sum(d_ppi[t] for t in test)
    p_comm = sum(sum(c * x for c, x in zip(bp[1:], design(t, parts)[1:])) for t in test)
    v["ppi_actual"], v["ppi_trend"], v["ppi_comm"] = f"{p_act:.1f}", f"{bp[0] * len(test):.1f}", f"{p_comm:.1f}"
    v["ppi_gap"] = f"{float(v['ppi_actual']) - float(v['ppi_trend']) - float(v['ppi_comm']):.1f}"
    v["ppi_comm_share"] = f"{100 * float(v['ppi_comm']) / float(v['ppi_actual']):.0f}"
    for m in ("2021-06", "2022-06"):
        k = m.replace("-", "_")
        v[f"ppi_rise_{k}"] = f"{pct(ppi['2019-12'], ppi[m]):.1f}"
        v[f"usf_rise_{k}"] = f"{pct(usf['2019-12'], usf[m]):.1f}"
    # the path between the two: factory-gate prices paused while shop prices caught up
    for m in ("2022-06", "2023-12"):
        k = m.replace("-", "_")
        v[f"ppi_idx_{k}"] = f"{100 * ppi[m] / ppi['2019-12']:.1f}"
        v[f"usf_idx_{k}"] = f"{100 * usf[m] / usf['2019-12']:.1f}"
    # changes between the two months come from the unrounded series: the December 2023 indices are not printed
    # on the page, so a reader can only redo these from the raw files (corrected 17 December 2026: the grocery
    # figure had been taken from the rounded indices, 125.4 / 118.8, giving 5.6 instead of 5.5)
    v["ppi_pause"] = f"{pct(ppi['2022-06'], ppi['2023-12']):.1f}"
    v["ppi_pause_abs"] = v["ppi_pause"].replace("-", "")
    v["usf_pause"] = f"{pct(usf['2022-06'], usf['2023-12']):.1f}"
    v["ppi_usf_gap_2022_06"] = f"{float(v['ppi_idx_2022_06']) - float(v['usf_idx_2022_06']):.1f}"
    v["ppi_usf_gap_2023_12"] = f"{float(v['ppi_idx_2023_12']) - float(v['usf_idx_2023_12']):.1f}"
    v["ppi_usf_pts"] = f"{float(v['ppi_since2019']) - float(v['usf_since2019']):.1f}"
    # the parts of the FAO index over the fall window
    for col in ("meat", "dairy", "cereals", "oils", "sugar"):
        d = load("FAO_food_price_index", col)
        v[f"fao_{col}_window"] = f"{abs(pct(d[PEAK], d[TROUGH])):.0f}"   # sign: see fao_{col}_window_dir
        v[f"fao_{col}_window_dir"] = "rose" if d[TROUGH] > d[PEAK] else "fell"
        v[f"fao_{col}_since2019"] = f"{pct(d['2019-12'], d[END]):.0f}"
    # grocery prices predicted from factory-gate prices (same lag blocks, fitted before 2020)
    pparts = [(d_ppi, BLOCKS)]
    bg, Vg, _, _, _ = fit(d_usf, pparts, START, FIT_END)
    g_lr, g_se = lincomb(bg, Vg, ones)
    v["ppi_to_cpi"] = f"{g_lr:.2f}"
    g_pred = sum(sum(c * x for c, x in zip(bg, design(t, pparts))) for t in test)
    v["ppi_to_cpi_pred"] = f"{g_pred:.1f}"
    v["ppi_to_cpi_gap"] = f"{float(v['dec_actual']) - float(v['ppi_to_cpi_pred']):.1f}"
    v["ppi_to_cpi_const_annual"] = f"{12 * bg[0]:.1f}"

    # the model's forecast for the twelve months after the sample, with the FAO index held at its last value
    d_ext = d_fao + [0.0] * 12
    def fc_row(t):
        return [1.0] + [sum(d_ext[t - k] for k in range(a, bb + 1)) for a, bb in BLOCKS]
    fc = sum(sum(c * x for c, x in zip(b, fc_row(t))) for t in range(T, T + 12))
    v["forecast_12m"] = f"{fc:.1f}"
    # spread of twelve-month forecast errors inside the fitting sample
    e12 = [sum(e[i - 11:i + 1]) for i in range(11, len(e))]
    me = sum(e12) / len(e12)
    sd12 = math.sqrt(sum((x - me) ** 2 for x in e12) / (len(e12) - 1))
    v["resid_12m_sd"] = f"{sd12:.1f}"
    v["resid_12m_max"] = f"{max(abs(x) for x in e12):.1f}"
    v["disproof_threshold"] = f"{float(v['forecast_12m']) + 2 * float(v['resid_12m_sd']):.1f}"
    # how often have grocery prices outrun hourly wages by more than 2 points in a year, and when?
    ex = [(months[t], pct(usf[months[t - 12]], usf[months[t]]) - pct(wage[months[t - 12]], wage[months[t]]),
           pct(fao[months[t - 24]], fao[months[t]])) for t in range(24, T)]
    over = [x for x in ex if x[1] > 2.0]
    v["fao_oct25"] = f"{fao['2025-10']:.1f}"
    v["fao_cap"] = f"{1.1 * fao['2025-10']:.0f}"
    v["fao_vs_oct25"] = f"{pct(fao['2025-10'], fao[END]):.1f}"
    v["eu_food_since2020_1"] = f"{round(100 * euf[END] / euf['2020-01'], 1) - 100:.1f}"
    v["excess_n"] = str(len(ex))
    v["excess_over2_n"] = str(len(over))
    v["excess_over2_fao_min"] = f"{min(x[2] for x in over):.0f}"
    v["excess_over2_calm_n"] = str(sum(1 for x in over if x[2] < 10.0))
    v["excess_end"] = f"{float(v['usf_12m_end']) - float(v['wage_12m_end']):.1f}"
    v["excess_max"], v["excess_max_month"] = f"{max(ex, key=lambda x: x[1])[1]:.1f}", max(ex, key=lambda x: x[1])[0]
    v["wex_2021_12"] = f"{wex_at['2021-12']:.1f}"
    v["gap_2021_12"] = f"{gap_at['2021-12']:.1f}"

    # wage growth (average monthly change over the previous twelve months) added to the pre-2020 model
    w12 = [None] * T
    for t in range(12, T):
        w12[t] = sum(d_wage[t - k] for k in range(12)) / 12
    tsw = [t for t in ts if w12[t] is not None]
    bw, Vw, _, _ = ols([d_usf[t] for t in tsw], [design(t, parts) + [w12[t]] for t in tsw])
    v["wage_coef_pre"], v["wage_coef_pre_se"] = f"{bw[-1]:.2f}", f"{math.sqrt(Vw[-1][-1]):.2f}"

    # ---------- 3c. The five parts of the FAO index, each with its own pass-through ----------
    # The strongest objection is that the FAO index weights foods by world trade, not by what American
    # food makers buy. Letting each sub-index carry its own weight answers it with the data on hand:
    # each part enters with three six-month blocks (lags 0-5, 6-11, 12-17), fitted before 2020.
    SUBS = ("meat", "dairy", "cereals", "oils", "sugar")
    SB = [(0, 5), (6, 11), (12, 17)]
    sub_lvl = {c: load("FAO_food_price_index", c) for c in SUBS}
    sub_d = {c: dlog(sub_lvl[c]) for c in SUBS}
    sparts = [(sub_d[c], SB) for c in SUBS]
    for tag, first, last in (("pre", START, FIT_END), ("full", START, END)):
        bs, Vs, r2s, _, tss = fit(d_usf, sparts, first, last)
        tot_c = [0.0] + [6.0] * (3 * len(SUBS))
        lt, lt_se = lincomb(bs, Vs, tot_c)
        v[f"sub_n_{tag}"] = str(len(tss))
        v[f"sub_r2_{tag}"] = f"{100 * r2s:.0f}"
        contrib = {}
        for j, c in enumerate(SUBS):
            cc = [0.0] * (1 + 3 * len(SUBS))
            for k in range(3):
                cc[1 + 3 * j + k] = 6.0
            l1, l1_se = lincomb(bs, Vs, cc)
            v[f"sub_{c}_lr10_{tag}"], v[f"sub_{c}_t_{tag}"] = f"{10 * l1:.2f}", f"{l1 / l1_se:.1f}"
            contrib[c] = sum(sum(bs[1 + 3 * j + k] * design(t, sparts)[1 + 3 * j + k] for k in range(3)) for t in test)
            v[f"sub_{c}_contrib_{tag}"] = f"{contrib[c]:.1f}"
        allc = sum(contrib.values())
        # Wald test that the five long-run effects are equal (four restrictions: each part against meat), HAC covariance
        R = []
        for j in range(1, len(SUBS)):
            r = [0.0] * (1 + 3 * len(SUBS))
            for k in range(3):
                r[1 + k] = 6.0
                r[1 + 3 * j + k] = -6.0
            R.append(r)
        Rb = [[sum(ri * bi for ri, bi in zip(r, bs))] for r in R]
        RVR = matmul(matmul(R, Vs), transpose(R))
        W = matmul(matmul(transpose(Rb), inverse(RVR)), Rb)[0][0]
        # chi-squared with 4 degrees of freedom: survival function exp(-x/2) (1 + x/2)
        v[f"sub_equal_wald_{tag}"] = f"{W:.1f}"
        v[f"sub_equal_p_{tag}"] = f"{math.exp(-W / 2) * (1 + W / 2):.3f}"
        v[f"sub_comm_{tag}"] = f"{allc:.1f}"
        v[f"sub_comm_share_{tag}"] = f"{100 * float(v[f'sub_comm_{tag}']) / float(v['dec_actual']):.0f}"
        # 95% range of the total commodity contribution (a linear combination of the coefficients)
        cw_s = [0.0] + [sum(design(t, sparts)[i] for t in test) for i in range(1, 1 + 3 * len(SUBS))]
        _, cs_se = lincomb(bs, Vs, cw_s)
        v[f"sub_comm_se_{tag}"] = f"{cs_se:.1f}"
        v[f"sub_comm_hi_share_{tag}"] = f"{100 * (allc + 1.96 * cs_se) / actual:.0f}"
        v[f"sub_comm_lo_share_{tag}"] = f"{100 * (allc - 1.96 * cs_se) / actual:.0f}"
        # joint test that the five weights are proportional to nothing in particular: compare fit with the one-index model
        if tag == "pre":
            # out-of-sample: the sub-index model's prediction of 2020 onwards, with its own drift
            v["sub_pred_pre"] = f"{bs[0] * len(test) + allc:.1f}"
            v["sub_trend_pre"] = f"{bs[0] * len(test):.1f}"
            v["sub_gap_pre"] = f"{float(v['dec_actual']) - float(v['sub_trend_pre']) - float(v['sub_comm_pre']):.1f}"
    for c in SUBS:
        v[f"fao_{c}_dec2019_end"] = f"{pct(sub_lvl[c]['2019-12'], sub_lvl[c][END]):.0f}"
    NAMES = {"meat": "Meat", "dairy": "Dairy", "cereals": "Cereals", "oils": "Vegetable oils", "sugar": "Sugar"}
    write_csv("subindex_contributions.csv", ["part", "short", "contribution_logpts_fitted_2006_2019", "contribution_logpts_fitted_2006_2026"],
              [(NAMES[c], NAMES[c].replace("Vegetable oils", "Oils"), v[f"sub_{c}_contrib_pre"], v[f"sub_{c}_contrib_full"])
               for c in sorted(SUBS, key=lambda c: -float(v[f"sub_{c}_contrib_pre"]))])
    for tag in ("pre", "full"):
        shown = sum(float(v[f"sub_{c}_contrib_{tag}"]) for c in SUBS)
        assert abs(shown - float(v[f"sub_comm_{tag}"])) < 0.051, (tag, shown)
        v[f"sub_comm_{tag}"] = f"{shown:.1f}"      # the total is the sum of the parts as displayed
        v[f"sub_comm_share_{tag}"] = f"{100 * shown / float(v['dec_actual']):.0f}"
        v[f"sub_meat_share_of_comm_{tag}"] = f"{100 * float(v[f'sub_meat_contrib_{tag}']) / shown:.0f}"
    # what the fall of March 2022 to December 2025 was worth with each part weighted by its own pass-through,
    # redone from the figures the table prints (pass-through of a 10% rise to two decimals, log change to one)
    for c in SUBS:
        v[f"fao_{c}_fall_log"] = f"{100 * math.log(sub_lvl[c][TROUGH] / sub_lvl[c][PEAK]):.1f}"
    for tag in ("pre", "full"):
        tot = 0.0
        for c in SUBS:
            eff = float(v[f"sub_{c}_lr10_{tag}"]) / 10 * float(v[f"fao_{c}_fall_log"])
            v[f"sub_{c}_falleff_{tag}"] = f"{eff:.2f}"
            tot += float(v[f"sub_{c}_falleff_{tag}"])
        v[f"sub_fall_effect_{tag}"] = f"{tot:.1f}"
    v["fall_effect_full"] = f"{float(v['lr_10_full']) / 10 * float(v['fao_fall_log']):.1f}"
    assert float(v["sub_equal_p_pre"]) < 0.001      # the text says "p below 0.001" for the pre-2020 fit
    for tag in ("pre", "full"):
        v[f"sub_fall_effect_{tag}_abs"] = v[f"sub_fall_effect_{tag}"].replace("-", "")
    v["fao_fall_log_signed"] = "-" + v["fao_fall_log"]
    # the five-part effect as a share of the headline effect, from the figures as displayed
    v["sub_fall_ratio_pre"] = f"{100 * float(v['sub_fall_effect_pre_abs']) / float(v['fall_effect']):.0f}"
    v["sub_fall_ratio_full"] = f"{100 * float(v['sub_fall_effect_full_abs']) / float(v['fall_effect_full']):.0f}"
    assert v["ppi_since2019"] == v["usf_since2019"]   # the text says both rose by the same displayed figure
    v["fall_effect_signed"] = "-" + v["fall_effect"]
    v["fall_effect_full_signed"] = "-" + v["fall_effect_full"]

    # ---------- 4. Groceries against wages ----------
    ratio = {m: usf[m] / wage[m] for m in months}
    rb = ratio["2019-12"]
    rr = {m: round(100 * ratio[m] / rb, 1) for m in months}
    v["ratio_2005"], v["ratio_end"] = f"{rr['2005-01']:.1f}", f"{rr[END]:.1f}"
    v["ratio_end_fall"] = f"{100 - rr[END]:.1f}"
    post20 = [m for m in months if m >= "2020-06"]      # skip the spring-2020 distortion in the wage series
    pk = max(post20, key=lambda m: ratio[m])
    v["ratio_peak"], v["ratio_peak_month"] = f"{rr[pk]:.1f}", pk
    v["ratio_peak_rise"] = f"{rr[pk] - 100:.1f}"
    yrs = (idx["2019-12"] - idx["2005-01"]) / 12
    tr = 100 * (math.log(ratio["2019-12"] / ratio["2005-01"])) / yrs
    v["ratio_trend_annual"] = f"{tr:.1f}".replace("-", "")
    yrs2 = (idx[END] - idx["2019-12"]) / 12
    v["ratio_since_annual"] = f"{100 * math.log(ratio[END] / ratio['2019-12']) / yrs2:.1f}".replace("-", "")
    v["ratio_trend_end"] = f"{rr['2019-12'] * math.exp(tr / 100 * yrs2):.1f}"
    # from the unrounded ratio and trend: the trend's end value is not printed on the page (corrected
    # 17 December 2026: 96.6 / 93.4 had given 3.4; the unrounded figure is 3.48)
    v["ratio_above_trend_endpoint"] = f"{pct(ratio['2019-12'] * math.exp(tr / 100 * yrs2), ratio[END]):.1f}"
    # fitted trend (least squares of the log ratio on time, January 2005 to December 2019), as a reviewer of the
    # 17 December check asked: the endpoint-to-endpoint rate depends on two months only. Since 18 December 2026
    # the page uses the fitted rate, projected from December 2019.
    pre_m = [m for m in months if m <= "2019-12"]
    xs = [idx[m] / 12 for m in pre_m]
    ys = [100 * math.log(ratio[m]) for m in pre_m]
    mx, my_ = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my_) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    v["ratio_trend_fit_annual"] = f"{slope:.2f}".replace("-", "")
    v["ratio_above_trend"] = f"{pct(ratio['2019-12'] * math.exp(slope / 100 * yrs2), ratio[END]):.1f}"
    v["usf_2022"] = f"{pct(usf['2021-12'], usf['2022-12']):.1f}"
    v["wage_2022"] = f"{pct(wage['2021-12'], wage['2022-12']):.1f}"
    v["usf_2023on"] = f"{pct(usf['2022-12'], usf[END]):.1f}"
    v["wage_2023on"] = f"{pct(wage['2022-12'], wage[END]):.1f}"
    # retail against factory gate
    v["usf_vs_ppi"] = f"{pct(ppi[END] / ppi['2019-12'], usf[END] / usf['2019-12']):.1f}".replace("-", "")

    # ---------- 3d. Checks asked for by the round-1 panel of the 18 December 2026 revision ----------
    # (a) longer lags: 24 months (block 18-23 added); share of the 24-month effect in place after 12 months
    bl24, Vl24, _, _, _ = fit(d_usf, [(d_fao, long_blocks)], START, FIT_END)
    wl24 = wl + [6.0]
    v["lr_10_24m"] = f"{10 * lincomb(bl24, Vl24, [0.0] + wl24)[0]:.2f}"
    v["pt_12m_share_24m"] = f"{100 * float(v['pt_12m']) / float(v['lr_10_24m']):.0f}"   # uses the 12-month figure of the 18-month model
    pt12_24 = 3 * sum(bl24[1:5])
    v["pt_12m_share_24m"] = f"{100 * pt12_24 / lincomb(bl24, Vl24, [0.0] + wl24)[0]:.0f}"
    lparts = [(d_fao, long_blocks)]
    c24 = sum(sum(c * x for c, x in zip(bl24[1:], design(t, lparts)[1:])) for t in test)
    v["dec_comm_24m"] = f"{c24:.1f}"
    v["dec_comm_24m_share"] = f"{100 * float(v['dec_comm_24m']) / float(v['dec_actual']):.0f}"
    # (b) the commodity share of the rise to earlier end dates (one-index model fitted before 2020)
    for m in ("2021-12", "2022-12"):
        tm_ = [t for t in test if months[t] <= m]
        ca = sum(comm[i] for i, t in enumerate(test) if months[t] <= m)
        aa = sum(d_usf[t] for t in tm_)
        v[f"comm_share_to_{m[:4]}"] = f"{100 * ca / aa:.0f}"
    # (c) does the five-part model predict 2020 onwards better than the one-index model? Root mean square error of
    # twelve-month prediction errors (each model with its own pre-2020 drift)
    bs_pre, _, _, _, _ = fit(d_usf, sparts, START, FIT_END)
    def err12(bb, pp):
        e_ = [d_usf[t] - sum(c * x for c, x in zip(bb, design(t, pp))) for t in test]
        r = [sum(e_[i - 11:i + 1]) for i in range(11, len(e_))]
        return math.sqrt(sum(x * x for x in r) / len(r))
    v["oos_rmse12_one"], v["oos_rmse12_five"] = f"{err12(b, parts):.2f}", f"{err12(bs_pre, sparts):.2f}"
    # (d) meat's pass-through in each half of the fitting sample
    for tag, a_, z_ in (("a", START, "2012-12"), ("b", "2013-01", FIT_END)):
        bh, Vh, _, _, _ = fit(d_usf, sparts, a_, z_)
        lh, lh_se = lincomb(bh, Vh, [0.0, 6.0, 6.0, 6.0] + [0.0] * 12)
        v[f"sub_meat_lr10_{tag}"], v[f"sub_meat_t_{tag}"] = f"{10 * lh:.2f}", f"{lh / lh_se:.1f}"
    # (e) standard error of the five-part fall effect, and the effect with the two wrong-signed parts set to zero
    bs_, Vs_, _, _, _ = fit(d_usf, sparts, START, FIT_END)
    cf = [0.0]
    for c in SUBS:
        lg = 100 * math.log(sub_lvl[c][TROUGH] / sub_lvl[c][PEAK])
        cf += [6.0 * lg / 100 * 1.0] * 3
    # lincomb of the long-run effects (per 1%) times each part's log change in log points
    cf = [0.0] + [6.0 * 100 * math.log(sub_lvl[c][TROUGH] / sub_lvl[c][PEAK]) for c in SUBS for _ in range(3)]
    fe, fe_se = lincomb(bs_, Vs_, cf)
    assert abs(fe - float(v["sub_fall_effect_pre"])) < 0.06, (fe, v["sub_fall_effect_pre"])
    v["sub_fall_effect_pre_se"] = f"{fe_se:.1f}"
    v["sub_fall_effect_pre_nonoise"] = f"{sum(float(v[f'sub_{c}_falleff_pre']) for c in ('meat', 'oils', 'cereals')):.1f}"
    # (f) where the ratio of grocery prices to wages stands against other trend lines
    fitted_end = math.exp((my_ + slope * (idx[END] / 12 - mx)) / 100)
    v["ratio_vs_fitted_line"] = f"{pct(fitted_end, ratio[END]):.1f}"
    m10 = [m for m in months if "2010-01" <= m <= "2019-12"]
    x10 = [idx[m] / 12 for m in m10]
    y10 = [100 * math.log(ratio[m]) for m in m10]
    mx10, my10 = sum(x10) / len(x10), sum(y10) / len(y10)
    sl10 = sum((x - mx10) * (y - my10) for x, y in zip(x10, y10)) / sum((x - mx10) ** 2 for x in x10)
    v["ratio_above_trend_2010"] = f"{pct(ratio['2019-12'] * math.exp(sl10 / 100 * yrs2), ratio[END]):.1f}"
    # (g) the same ratio with average hourly earnings of all private employees (series starts March 2006)
    allw = {}
    with open(os.path.join(DATA, "raw_CES0500000003.csv"), newline="") as f:
        for r in csv.DictReader(f):
            if r["value"] != ".":
                allw[r["date"][:7]] = float(r["value"])
    v["ratio_all_end_fall"] = f"{100 - 100 * (usf[END] / allw[END]) / (usf['2019-12'] / allw['2019-12']):.1f}"
    v["allwage_rise"] = f"{pct(allw['2019-12'], allw[END]):.1f}"
    # (h0) US farm prices (producer price index for farm products) in place of, and beside, the FAO index:
    # the round-1 tutor and round-2 finance reviewer asked whether domestic farm prices explain the remainder
    farm = load("WPU01")
    assert all(m in farm for m in months)
    d_farm = dlog(farm)
    v["farm_since2019"] = f"{pct(farm['2019-12'], farm[END]):.1f}"
    for tag, last in (("pre", FIT_END), ("full", END)):
        for name, pp in (("farm", [(d_farm, BLOCKS)]), ("both", [(d_fao, BLOCKS), (d_farm, BLOCKS)])):
            bb_, VV_, _, _, _ = fit(d_usf, pp, START, last)
            cc_ = sum(sum(c * x for c, x in zip(bb_[1:], design(t, pp)[1:])) for t in test)
            cw_ = [0.0] + [sum(design(t, pp)[j] for t in test) for j in range(1, 1 + nb * len(pp))]
            _, cse_ = lincomb(bb_, VV_, cw_)
            v[f"{name}_comm_{tag}"] = f"{cc_:.1f}"
            v[f"{name}_share_{tag}"] = f"{100 * float(v[f'{name}_comm_{tag}']) / float(v['dec_actual']):.0f}"
            v[f"{name}_share_hi_{tag}"] = f"{100 * (cc_ + 1.96 * cse_) / actual:.0f}"
            v[f"{name}_share_lo_{tag}"] = f"{100 * (cc_ - 1.96 * cse_) / actual:.0f}"
            if name == "farm":
                lf, lf_se = lincomb(bb_, VV_, ones)
                v[f"farm_lr10_{tag}"], v[f"farm_t_{tag}"] = f"{10 * lf:.2f}", f"{lf / lf_se:.1f}"
    # how much of the commodity line comes from FAO moves made before December 2019 (still passing through in 2020)
    pre_part = 0.0
    for t in test:
        row_ = design(t, parts)
        for j, (a_, b2_) in enumerate(BLOCKS):
            pre_part += b[1 + j] * sum(d_fao[t - k] for k in range(a_, b2_ + 1) if t - k < t0)
    v["dec_comm_from_pre2020_moves"] = f"{pre_part:.1f}"
    # the ratio's 2022-23 high: when was it last as high before?
    v["ratio_last_as_high"] = max(m for m in months if m < "2020-01" and round(100 * ratio[m] / rb, 1) >= rr[pk])
    # (i) longer lags still: 36 and 48 months (six-month blocks added), before 2020 and over the whole sample
    for L_ in (36, 48):
        lb_ = BLOCKS + [(a_, a_ + 5) for a_ in range(18, L_, 6)]
        pp_ = [(d_fao, lb_)]
        for tag, first in (("pre", FIT_END), ("full", END)):
            bb_, VV_, _, _, _ = fit(d_usf, pp_, START, first)
            cc_ = sum(sum(c * x for c, x in zip(bb_[1:], design(t, pp_)[1:])) for t in test)
            cw_ = [0.0] + [sum(design(t, pp_)[j] for t in test) for j in range(1, 1 + len(lb_))]
            _, cse_ = lincomb(bb_, VV_, cw_)
            v[f"lag{L_}_share_{tag}"] = f"{100 * cc_ / actual:.0f}"
            v[f"lag{L_}_share_hi_{tag}"] = f"{100 * (cc_ + 1.96 * cse_) / actual:.0f}"
    # (j) a direct test of the wage-anchor hypothesis: if grocery prices are anchored to pay, last month's gap between
    # the grocery-to-wage ratio and its pre-2020 fitted trend should pull grocery inflation back (negative coefficient)
    dev = [None] * T
    for t in range(T):
        dev[t] = 100 * math.log(ratio[months[t]]) - (my_ + slope * (t / 12 - mx))
    for tag, last in (("pre", FIT_END), ("full", END)):
        tse = [t for t in range(2, T) if START <= months[t] <= last and design(t, parts) is not None]
        be_, Ve_, _, _ = ols([d_usf[t] for t in tse], [design(t, parts) + [dev[t - 1]] for t in tse])
        v[f"ecm_coef_{tag}"], v[f"ecm_t_{tag}"] = f"{be_[-1]:.3f}", f"{be_[-1] / math.sqrt(Ve_[-1][-1]):.1f}"
    # (k) the window in the title itself: April 2022 to December 2025, on the pre-2020 model
    win = [t for t in test if "2022-04" <= months[t] <= TROUGH]
    v["win_actual"] = f"{sum(d_usf[t] for t in win):.1f}"
    v["win_comm"] = f"{sum(comm[test.index(t)] for t in win):.1f}"
    v["win_drift"] = f"{b[0] * len(win):.1f}"
    v["win_gap"] = f"{float(v['win_actual']) - float(v['win_drift']) - float(v['win_comm']):.1f}"
    # (l) the full grid asked for in round 3: three commodity measures x four lag lengths x three fitting periods
    def lagblocks(L_):
        return BLOCKS + [(a_, a_ + 5) for a_ in range(18, L_, 6)]
    grid = []
    for mname, mlabel, ms_ in (("fao", "FAO index", [d_fao]), ("farm", "US farm prices", [d_farm]),
                               ("both", "FAO index and US farm prices", [d_fao, d_farm])):
        for L_ in (18, 24, 36, 48):
            pp_ = [(x_, lagblocks(L_)) for x_ in ms_]
            for per, plabel, a_, z_ in (("pre", "fitted 2006-2019", START, FIT_END), ("whole", "fitted 2006-2026", START, END),
                                        ("post", "fitted 2020-2026", TEST_START, END)):
                bb_, VV_, _, _, tsg = fit(d_usf, pp_, a_, z_)
                cc_ = sum(sum(c * x for c, x in zip(bb_[1:], design(t, pp_)[1:])) for t in test)
                cw_ = [0.0] + [sum(design(t, pp_)[j] for t in test) for j in range(1, len(bb_))]
                _, cse_ = lincomb(bb_, VV_, cw_)
                grid.append((mlabel, L_, plabel, per, len(tsg), f"{100 * cc_ / actual:.0f}", f"{100 * (cc_ + 1.96 * cse_) / actual:.0f}"))
    write_csv("chart_shares_grid.csv", ["commodity_measure", "lag_months", "fitted_on", "period_code", "months_fitted",
                                        "share_of_rise_pct", "upper_95_pct"], grid)
    for per in ("pre", "whole", "post"):
        sh_ = [int(g[5]) for g in grid if g[3] == per]
        hi_ = [int(g[6]) for g in grid if g[3] == per]
        v[f"grid_{per}_min"], v[f"grid_{per}_max"], v[f"grid_{per}_hi"] = str(min(sh_)), str(max(sh_)), str(max(hi_))
    assert v["grid_pre_min"] == v["dec_comm_share"]
    v["grid_n"] = str(len(grid))
    v["grid_per_n"] = str(sum(1 for g in grid if g[3] == "pre"))
    assert v["grid_per_n"] == "12"   # the chart's labels say "12 models" in each period
    write_csv("chart_shares.csv", ["fitted_on", "short", "lowest_of_12_models_pct", "highest_of_12_models_pct"],
              [("Fitted to 2006 to 2019, predicting 2020 to 2026", "Before 2020", v["grid_pre_min"], v["grid_pre_max"]),
               ("Fitted to 2006 to 2026", "Whole period", v["grid_whole_min"], v["grid_whole_max"]),
               ("Fitted to 2020 to 2026 only", "Since 2020", v["grid_post_min"], v["grid_post_max"])])
    # (m) groceries against other consumer prices (core CPI, less food and energy): the "general inflation" rival
    core = {}
    with open(os.path.join(DATA, "raw_CPILFESL.csv"), newline="") as f:
        for r in csv.DictReader(f):
            if r["value"] != ".":
                core[r["date"][:7]] = float(r["value"])
    if "2025-10" not in core:      # not published, as for the grocery index; filled the same way
        core["2025-10"] = math.sqrt(core["2025-09"] * core["2025-11"])
    v["core_since2019"] = f"{pct(core['2019-12'], core[END]):.1f}"
    v["core_2022"] = f"{pct(core['2019-12'], core['2022-12']):.1f}"
    v["usf_to2022"] = f"{pct(usf['2019-12'], usf['2022-12']):.1f}"
    v["core_2023on"] = f"{pct(core['2022-12'], core[END]):.1f}"
    cr = {m: usf[m] / core[m] for m in months}
    crr = {m: 100 * cr[m] / cr["2019-12"] for m in months}
    cpk = max((m for m in months if m >= "2020-01"), key=lambda m: crr[m])
    v["core_ratio_peak"], v["core_ratio_peak_month"] = f"{crr[cpk] - 100:.1f}", cpk
    v["core_ratio_end"] = f"{crr[END] - 100:.1f}"
    xs_c = [idx[m] / 12 for m in pre_m]
    ys_c = [100 * math.log(cr[m]) for m in pre_m]
    mxc, myc = sum(xs_c) / len(xs_c), sum(ys_c) / len(ys_c)
    slc = sum((x - mxc) * (y - myc) for x, y in zip(xs_c, ys_c)) / sum((x - mxc) ** 2 for x in xs_c)
    devc = [100 * math.log(cr[months[t]]) - (myc + slc * (t / 12 - mxc)) for t in range(T)]
    for tag, last in (("pre", FIT_END), ("full", END)):
        tse = [t for t in range(2, T) if START <= months[t] <= last and design(t, parts) is not None]
        be_, Ve_, _, _ = ols([d_usf[t] for t in tse], [design(t, parts) + [devc[t - 1]] for t in tse])
        v[f"ecm_core_coef_{tag}"], v[f"ecm_core_t_{tag}"] = f"{be_[-1]:.3f}", f"{be_[-1] / math.sqrt(Ve_[-1][-1]):.1f}"
    # (n) the wage side of the anchor: does wage growth rise when groceries are dear relative to pay?
    for tag, last in (("pre", FIT_END), ("full", END)):
        tse = [t for t in range(13, T) if months[t] <= last]
        Xw = [[1.0, sum(d_wage[t - k] for k in range(1, 13)) / 12, dev[t - 1]] for t in tse]
        bw_, Vw_, _, _ = ols([d_wage[t] for t in tse], Xw)
        v[f"ecm_wage_coef_{tag}"], v[f"ecm_wage_t_{tag}"] = f"{bw_[-1]:.3f}", f"{bw_[-1] / math.sqrt(Vw_[-1][-1]):.1f}"
    # (o) the factory gate and US farm prices since December 2025: a leading reading to watch
    v["ppi_2026_rise"] = f"{pct(ppi[TROUGH], ppi[END]):.1f}"
    v["farm_2026_rise"] = f"{pct(farm[TROUGH], farm[END]):.1f}"

    # ---------- 4b. v5 of the 18-19 December 2026 revision (round-4 panel) ----------
    # (p) a mechanical cost index: grocery prices on US farm prices (same lag blocks) and on the previous twelve
    # months' growth in pay (or in core prices), fitted before 2020 and asked to predict December 2019 to November 2026.
    d_core = dlog(core)
    WB = [(0, 11)]
    cost_paths = {}
    for cname, pp_ in (("farmwage", [(d_farm, BLOCKS), (d_wage, WB)]), ("farmcore", [(d_farm, BLOCKS), (d_core, WB)])):
        for per, a_ in (("pre", START), ("late", "2010-01")):
            bb_, VV_, _, _, tsc = fit(d_usf, pp_, a_, FIT_END)
            cw_ = [float(len(test))] + [sum(design(t, pp_)[j] for t in test) for j in range(1, len(bb_))]
            pr_, pse_ = lincomb(bb_, VV_, cw_)
            k_ = len(bb_) - 1
            lw_, lwse_ = lincomb(bb_, VV_, [0.0] * k_ + [12.0])
            key = f"cost_{cname}_{per}"
            v[f"{key}_first"] = months[tsc[0]]
            v[f"{key}_pred"] = f"{pr_:.1f}"
            v[f"{key}_share"] = f"{100 * float(v[f'{key}_pred']) / float(v['dec_actual']):.0f}"
            v[f"{key}_lo"], v[f"{key}_hi"] = f"{pr_ - 1.96 * pse_:.1f}", f"{pr_ + 1.96 * pse_:.1f}"
            v[f"{key}_pay_lr"], v[f"{key}_pay_lr_se"] = f"{lw_:.2f}", f"{lwse_:.2f}"
            v[f"{key}_gap"] = f"{float(v['dec_actual']) - float(v[f'{key}_pred']):.1f}"
            if per == "pre":
                acc, path = 0.0, {"2019-12": 100.0}
                for t in test:
                    acc += sum(c * x for c, x in zip(bb_, design(t, pp_)))
                    path[months[t]] = 100 * math.exp(acc / 100)
                cost_paths[cname] = path
    assert abs(float(v["cost_farmwage_pre_pred"]) - 100 * math.log(cost_paths["farmwage"][END] / 100)) < 0.051
    v["cost_farmwage_pre_rise"] = f"{cost_paths['farmwage'][END] - 100:.1f}"
    # (q) the relative price of groceries against pre-2020 fitted trends (least squares of the log ratio on time),
    # for production-worker pay, all-employee pay (from March 2006) and core prices; gaps in per cent of the trend
    def trend_gap(r, first):
        pm_ = [m for m in months if first <= m <= "2019-12"]
        xs_ = [idx[m] / 12 for m in pm_]
        ys_ = [100 * math.log(r[m]) for m in pm_]
        mx_, my2 = sum(xs_) / len(xs_), sum(ys_) / len(ys_)
        sl_ = sum((x - mx_) * (y - my2) for x, y in zip(xs_, ys_)) / sum((x - mx_) ** 2 for x in xs_)
        return {m: 100 * (math.exp((100 * math.log(r[m]) - (my2 + sl_ * (idx[m] / 12 - mx_))) / 100) - 1) for m in months if m in r}, sl_
    rat_all = {m: usf[m] / allw[m] for m in months if m in allw}
    gaps = {}
    for gname, r_, first in (("pay", ratio, START), ("allpay", rat_all, "2006-03"), ("core", cr, START)):
        gp, sl_ = trend_gap(r_, first)
        gaps[gname] = gp
        v[f"tg_{gname}_slope"] = f"{sl_:.2f}"
        v[f"tg_{gname}_2019"] = f"{gp['2019-12']:.1f}"
        v[f"tg_{gname}_end"] = f"{gp[END]:.1f}"
        pkm = max((m for m in months if m >= "2020-06"), key=lambda m: gp[m])
        v[f"tg_{gname}_peak"], v[f"tg_{gname}_peak_month"] = f"{gp[pkm]:.1f}", pkm
    write_csv("chart_trend_gaps.csv", ["month", "groceries_vs_hourly_pay_gap_to_2005_2019_trend_pct",
                                       "groceries_vs_core_prices_gap_to_2005_2019_trend_pct"],
              [(m, f"{gaps['pay'][m]:.3f}", f"{gaps['core'][m]:.3f}") for m in months])   # three decimals: labels at one
    # the chart on the page: both ratios, December 2019 = 100 (no trend line needed to read it)
    write_csv("chart_ratio.csv", ["month", "grocery_prices_relative_to_hourly_pay", "grocery_prices_relative_to_core_prices"],
              [(m, f"{100 * ratio[m] / rb:.2f}", f"{100 * cr[m] / cr['2019-12']:.2f}") for m in months])
    v["cr_end_label"] = f"{100 * cr[END] / cr['2019-12']:.0f}"
    v["r_end_label"] = f"{100 * ratio[END] / rb:.0f}"
    # the same comparisons from December 2019, redone from the rises the page prints (one decimal), so that a reader
    # gets the same figure from the numbers shown (round 4: 4.3 printed, 4.4 from 133.7 / 128.1)
    v["core_ratio_end_exact"] = v["core_ratio_end"]
    for k_, num, den in (("core_ratio_end", "usf_since2019", "core_since2019"), ("core_ratio_peak", "usf_to2022", "core_2022"),
                         ("ratio_end_fall", "usf_since2019", "oos_wage_rise"), ("ratio_all_end_fall", "usf_since2019", "allwage_rise")):
        shown = 100 * ((100 + float(v[num])) / (100 + float(v[den])) - 1)
        if k_ in ("core_ratio_end", "core_ratio_peak"):
            v[k_] = f"{shown:.1f}"
        else:
            assert abs(-shown - float(v[k_])) < 0.051, (k_, shown, v[k_])
            v[k_] = f"{-shown:.1f}"
    assert v["core_ratio_peak_month"] == "2022-12"   # the text redoes the peak from the December 2022 rises
    # (r) does the relative price pull back? The change in the gap over the next twelve months regressed on the gap now
    # (overlapping twelve-month changes, Newey-West with twelve lags); half-life from the printed coefficient
    for gname in ("pay", "core"):
        lg = {m: 100 * math.log(1 + gaps[gname][m] / 100) for m in months}
        for tag, last in (("pre", FIT_END), ("full", END)):
            tt = [t for t in range(T - 12) if months[t + 12] <= last]
            bb_, VV_, _, _ = ols([lg[months[t + 12]] - lg[months[t]] for t in tt], [[1.0, lg[months[t]]] for t in tt])
            v[f"pb_{gname}_{tag}"], v[f"pb_{gname}_{tag}_t"] = f"{bb_[1]:.2f}", f"{bb_[1] / math.sqrt(VV_[1][1]):.1f}"
            v[f"pb_{gname}_{tag}_n"] = str(len(tt))
            v[f"pb_{gname}_{tag}_half"] = f"{math.log(0.5) / math.log(1 + float(v[f'pb_{gname}_{tag}'])):.1f}"
    # (s) the grid on one common fitting sample, January 2010 to December 2019, for every measure and lag length
    common = []
    for ms_ in ([d_fao], [d_farm], [d_fao, d_farm]):
        for L_ in (18, 24, 36, 48):
            pp_ = [(x_, lagblocks(L_)) for x_ in ms_]
            bb_, _, _, _, tsg = fit(d_usf, pp_, "2010-01", FIT_END)
            assert months[tsg[0]] == "2010-01" and len(tsg) == 120
            common.append(round(100 * sum(sum(c * x for c, x in zip(bb_[1:], design(t, pp_)[1:])) for t in test) / actual))
    v["grid_common_min"], v["grid_common_max"] = str(min(common)), str(max(common))
    # first fitted month of each lag length in the grid (the 36- and 48-month fits start later)
    for L_ in (18, 24, 36, 48):
        _, _, _, _, tsg = fit(d_usf, [(d_fao, lagblocks(L_))], START, FIT_END)
        v[f"grid_first_{L_}"] = months[tsg[0]]
    pre_fao = [int(g[5]) for g in grid if g[3] == "pre" and g[0] == "FAO index"]
    pre_farm = [int(g[5]) for g in grid if g[3] == "pre" and g[0] != "FAO index"]
    v["grid_pre_fao_min"], v["grid_pre_fao_max"] = str(min(pre_fao)), str(max(pre_fao))
    v["grid_pre_farm_min"], v["grid_pre_farm_max"] = str(min(pre_farm)), str(max(pre_farm))
    # (u) round 5: how much the trend gaps depend on the first year of the fitted line (all lines end December 2019)
    def gap_from(r, first):
        gp_, _ = trend_gap(r, first)
        pkm_ = max((m for m in months if m >= "2020-06"), key=lambda m: gp_[m])
        return gp_[END], gp_[pkm_], gp_["2019-12"]
    sens = []
    for fy in [str(y) for y in range(2005, 2016)]:
        row_ = [fy]
        for gname, r_, first in (("pay", ratio, START), ("allpay", rat_all, "2006-03"), ("core", cr, START)):
            e_, pk_, d19 = gap_from(r_, max(first, fy + "-01"))
            v[f"ts_{gname}_{fy}_end"], v[f"ts_{gname}_{fy}_peak"], v[f"ts_{gname}_{fy}_2019"] = f"{e_:.1f}", f"{pk_:.1f}", f"{d19:.1f}"
            row_ += [f"{e_:.2f}", f"{pk_:.2f}"]
        sens.append(row_)
    write_csv("trend_start_sensitivity.csv", ["trend_first_year", "vs_pay_gap_nov2026_pct", "vs_pay_peak_gap_since_mid2020_pct",
                                              "vs_allpay_gap_nov2026_pct", "vs_allpay_peak_gap_since_mid2020_pct",
                                              "vs_core_gap_nov2026_pct", "vs_core_peak_gap_since_mid2020_pct"], sens)
    for gname in ("pay", "allpay", "core"):
        ends_ = [float(v[f"ts_{gname}_{y}_end"]) for y in range(2005, 2016)]
        v[f"ts_{gname}_min"], v[f"ts_{gname}_max"] = f"{min(ends_):.1f}", f"{max(ends_):.1f}"
    # the first start year from which every later line puts groceries above trend against production-worker pay
    above = [y for y in range(2005, 2016) if all(float(v[f"ts_pay_{z}_end"]) > 0 for z in range(y, 2016))]
    v["ts_pay_first_above_all"] = str(min(above))
    v["ts_pay_maxabs_pre"] = f"{max(abs(float(v[f'ts_pay_{y}_end'])) for y in range(2005, int(v['ts_pay_first_above_all']))):.1f}"
    v["lr_per"], v["lr_full_per"] = f"{lr:.3f}", f"{lrf:.3f}"
    v["cost_farmwage_late_rise"] = f"{100 * (math.exp(float(v['cost_farmwage_late_pred']) / 100) - 1):.1f}"
    # (v) round 5: what the twelve-month pull-back regression gives on random walks of the same length and monthly
    # volatility, detrended in the same way (fitted line January 2005 to December 2019). Fixed seed, 400 draws.
    import random
    rng = random.Random(20261219)
    npre = sum(1 for m in months if m <= "2019-12")
    for gname, r_ in (("pay", ratio), ("core", cr)):
        lr_ = [100 * math.log(r_[m]) for m in months if m <= "2019-12"]
        dd = [lr_[i] - lr_[i - 1] for i in range(1, len(lr_))]
        md = sum(dd) / len(dd)
        sdv = math.sqrt(sum((x - md) ** 2 for x in dd) / (len(dd) - 1))
        coefs = []
        for _ in range(400):
            w_ = [0.0]
            for _i in range(npre - 1):
                w_.append(w_[-1] + rng.gauss(0.0, sdv))
            xs_ = list(range(npre))
            mx_, my2 = sum(xs_) / npre, sum(w_) / npre
            sl_ = sum((x - mx_) * (y - my2) for x, y in zip(xs_, w_)) / sum((x - mx_) ** 2 for x in xs_)
            dv = [y - (my2 + sl_ * (x - mx_)) for x, y in zip(xs_, w_)]
            yy = [dv[t + 12] - dv[t] for t in range(npre - 12)]
            xx = dv[:npre - 12]
            mxx, myy = sum(xx) / len(xx), sum(yy) / len(yy)
            coefs.append(sum((a - mxx) * (b2 - myy) for a, b2 in zip(xx, yy)) / sum((a - mxx) ** 2 for a in xx))
        coefs.sort()
        v[f"rw_{gname}_median"] = f"{coefs[200]:.2f}"
        obs = float(v[f"pb_{gname}_pre"])
        v[f"rw_{gname}_share_stronger"] = f"{100 * sum(1 for c_ in coefs if c_ <= obs) / len(coefs):.0f}"
    # (w) round 5: the disproof test's calm condition uses the FAO index against two years earlier; against one year earlier
    ex1 = [x for x in ex if x[1] > 2.0]
    calm12 = sum(1 for t in range(24, T) if pct(usf[months[t - 12]], usf[months[t]]) - pct(wage[months[t - 12]], wage[months[t]]) > 2.0
                 and pct(fao[months[t - 12]], fao[months[t]]) < 10.0)
    v["excess_over2_calm12_n"] = str(calm12)
    # (x) round 6: the supermarket margin index (BLS producer price index for the margins of supermarkets and other
    # grocery stores: selling price less acquisition cost, per unit, on everything they sell; not seasonally adjusted)
    marg = load("PCU445110445110")
    assert all(m in marg for m in months)
    v["marg_since2019"] = f"{pct(marg['2019-12'], marg[END]):.1f}"
    v["marg_to2022"] = f"{pct(marg['2019-12'], marg['2022-12']):.1f}"
    # margin relative to grocery prices since December 2019, redone from the two printed rises
    v["marg_vs_usf"] = f"{100 * ((100 + float(v['marg_since2019'])) / (100 + float(v['usf_since2019'])) - 1):.1f}"
    mr = {m: marg[m] / usf[m] for m in months}
    for fy in ("2005", "2010"):
        gp_, sl_ = trend_gap(mr, fy + "-01")
        pkm_ = max((m for m in months if m >= "2020-01"), key=lambda m: gp_[m])
        v[f"marg_tr_{fy}_slope"] = f"{sl_:.1f}"
        v[f"marg_tr_{fy}_end"], v[f"marg_tr_{fy}_2019"] = f"{gp_[END]:.1f}", f"{gp_['2019-12']:.1f}"
        v[f"marg_tr_{fy}_peak"], v[f"marg_tr_{fy}_peak_month"] = f"{gp_[pkm_]:.1f}", pkm_
    v["marg_tr_2005_peak_label"] = f"{MN0[int(v['marg_tr_2005_peak_month'][5:]) - 1]} {v['marg_tr_2005_peak_month'][:4]}"
    # labels and signed forms used by the text and tables
    MN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    for L_ in (18, 24, 36, 48):
        mm_ = v[f"grid_first_{L_}"]
        v[f"grid_first_{L_}_label"] = f"{MN[int(mm_[5:]) - 1]} {mm_[:4]}"
    for g_ in ("pay", "core", "allpay"):
        assert v[f"tg_{g_}_end"].startswith("-"), g_      # the text says "below" the trend for all three
        v[f"tg_{g_}_end_abs"] = v[f"tg_{g_}_end"][1:]
        assert v[f"tg_{g_}_2019"].startswith("-") and abs(float(v[f"tg_{g_}_2019"]) + 5) < 0.6, g_   # "about 5% below"
    v["ratio_end_fall_signed"] = "-" + v["ratio_end_fall"]
    v["ratio_all_end_fall_signed"] = "-" + v["ratio_all_end_fall"]
    assert v["farm_2026_rise"] == v["ppi_2026_rise"]     # the text says "1.5% each"
    # how far the grocery-to-core ratio moved over 83 months (the length of the test period) before 2020
    lcr = [100 * math.log(cr[m]) for m in months]
    ch83 = [lcr[t + 83] - lcr[t] for t in range(T - 83) if months[t + 83] <= "2019-12"]
    m83 = sum(ch83) / len(ch83)
    v["core_83m_sd"] = f"{math.sqrt(sum((x - m83) ** 2 for x in ch83) / (len(ch83) - 1)):.1f}"
    # the grocery-to-core ratio against plain averages (no trend line needed: its fitted trend is nearly flat)
    for a_, z_ in (("2015", "2019"), ("2005", "2019")):
        avg = sum(cr[m] for m in months if a_ <= m[:4] <= z_) / sum(1 for m in months if a_ <= m[:4] <= z_)
        v[f"core_vs_avg_{a_}_{z_}"] = f"{pct(avg, cr[END]):.1f}"
    assert v["core_vs_avg_2005_2019"].startswith("-") and not v["core_vs_avg_2015_2019"].startswith("-")
    v["core_vs_avg_2005_2019_abs"] = v["core_vs_avg_2005_2019"][1:]
    # (t) the forecast as a band
    v["forecast_lo"] = f"{float(v['forecast_12m']) - float(v['resid_12m_sd']):.1f}"
    v["forecast_hi"] = f"{float(v['forecast_12m']) + float(v['resid_12m_sd']):.1f}"

    write_csv("chart_outofsample.csv", ["month", "actual_grocery_prices", "predicted_from_commodities_and_trend", "hourly_wages",
                                         "predicted_from_us_farm_prices_and_pay"],
              [r_ + (f"{cost_paths['farmwage'][r_[0]]:.2f}",) for r_ in oos_rows])
    # ---------- 5. European Union: consumer food and energy prices ----------
    em = sorted(m for m in euf if m in eue and m <= END)
    eb = "2020-01"
    write_csv("chart_eu.csv", ["month", "eu_food_prices", "eu_energy_prices"],
              # two decimals: the chart labels whole numbers, and a file value ending in .5 would be rounded twice
              # (137.495 was stored as 137.5 and labelled 138 until 17 December 2026)
              [(m, f"{100 * euf[m] / euf[eb]:.2f}", f"{100 * eue[m] / eue[eb]:.2f}") for m in em])
    epk = max((m for m in em if m <= "2023-12"), key=lambda m: eue[m])
    etr = min((m for m in em if m > epk), key=lambda m: eue[m])
    v["eu_energy_peak_month"], v["eu_energy_trough_month"] = epk, etr
    v["eu_energy_fall"] = f"{pct(eue[epk], eue[etr]):.0f}".replace("-", "")
    v["eu_food_same"] = f"{pct(euf[epk], euf[etr]):.0f}"
    v["eu_food_since2020"] = f"{pct(euf[eb], euf[END]):.0f}"
    v["eu_energy_since2020"] = f"{pct(eue[eb], eue[END]):.0f}"
    v["eu_food_peak_trough"] = f"{pct(euf[PEAK], euf[TROUGH]):.0f}"
    v["eu_food_12m_end"] = f"{pct(euf[months[T - 13]], euf[END]):.1f}"
    v["eu_food_12m_max"] = f"{max(pct(euf[em[i - 12]], euf[em[i]]) for i in range(12, len(em))):.1f}"
    v["eu_energy_2026_rise"] = f"{pct(eue[TROUGH], eue[END]):.0f}"
    v["eu_food_2026_rise"] = f"{pct(euf[TROUGH], euf[END]):.1f}"
    v["eu_energy_end_above_2022_high"] = "yes" if eue[END] > eue[epk] else "no"
    assert v["eu_energy_end_above_2022_high"] == "yes"   # the text says energy is back above its 2022 high
    # the text calls November 2022 to January 2023 the ratio's high; check that the three months tie at the rounded peak
    assert [rr[m] for m in ("2022-11", "2022-12", "2023-01")] == [rr[pk]] * 3 and rr["2022-10"] < rr[pk] and rr["2023-02"] < rr[pk]

    # ---------- merged monthly file ----------
    write_csv("monthly_data.csv",
              ["month", "fao_food_price_index", "brent_usd_per_barrel", "eu_gas_usd_per_mmbtu", "us_cpi_food_at_home",
               "us_ppi_food_manufacturing", "us_hourly_earnings_usd", "eu_hicp_food", "eu_hicp_energy",
               "us_grocery_monthly_change_logpct", "predicted_change_logpct"],
              [(m, fao[m], f"{brent[m]:.2f}", f"{gas[m]:.2f}", f"{usf[m]:.3f}", ppi[m], wage[m], euf.get(m, ""), eue.get(m, ""),
                "" if d_usf[t] is None else f"{d_usf[t]:.3f}",
                "" if design(t, parts) is None else f"{sum(c * x for c, x in zip(b, design(t, parts))):.3f}")
               for t, m in enumerate(months)])
    v["end_label"] = "November 2026"

    # sums a reader can redo from the drift rates as printed
    for rate, total in (("const_annual", "dec_trend"), ("late_const_annual", "dec_trend_late")):
        assert abs(float(v[rate]) * len(test) / 12 - float(v[total])) < 0.051, (rate, total)
    # displayed negatives take a true minus sign (U+2212), as the charts do
    for k in list(v):
        if isinstance(v[k], str) and len(v[k]) > 1 and v[k][0] == "-" and v[k][1].isdigit():
            v[k] = "\u2212" + v[k][1:]
    with open(OUT, "w") as f:
        json.dump(v, f, indent=1, sort_keys=True, ensure_ascii=False)
        f.write("\n")
    for k in sorted(v):
        print(f"{k:24s} {v[k]}")


if __name__ == "__main__":
    main()

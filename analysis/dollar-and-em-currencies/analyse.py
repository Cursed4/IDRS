#!/usr/bin/env python3
"""When the dollar strengthens, why do emerging-market currencies fall together?

Reads the raw monthly series in docs/data/dollar-and-em-currencies/ (raw_*.csv) and writes
the chart CSVs next to them, plus content/analyses/dollar-and-em-currencies/values.json.
Python standard library only. Run from the repository root:

    python analysis/dollar-and-em-currencies/analyse.py
"""
import csv
import json
import math
import os

SLUG = "dollar-and-em-currencies"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")

# The IMF commodity index (PALLFNFINDEXM) ends in 2026-11 on the download of 18 December 2026
# (2026-10 on 17 December), so the sample stops there for every series. Extend END when that series has a newer month.
START, END = "2006-01", "2026-11"

EM = [("EXBZUS", "Brazilian real", "Brazil"), ("EXSFUS", "South African rand", "South Africa"),
      ("EXKOUS", "South Korean won", "South Korea"), ("EXINUS", "Indian rupee", "India"),
      ("EXMAUS", "Malaysian ringgit", "Malaysia"), ("EXTHUS", "Thai baht", "Thailand"),
      ("EXTAUS", "Taiwan dollar", "Taiwan")]
ISO = {"Brazilian real": "BRL", "South African rand": "ZAR", "South Korean won": "KRW", "Indian rupee": "INR",
       "Malaysian ringgit": "MYR", "Thai baht": "THB", "Taiwan dollar": "TWD"}


def load(code):
    with open(os.path.join(DATA, f"raw_{code}.csv"), newline="") as f:
        return {r["date"][:7]: float(r["value"]) for r in csv.DictReader(f) if START <= r["date"][:7] <= END}


def load_weights():
    """Federal Reserve H.10 trade weights, latest year: weight of each advanced foreign economy within the AFE group, in per cent."""
    with open(os.path.join(DATA, "raw_H10_weights.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    year = max(k for k in rows[0] if k.isdigit())
    afe = {r["economy"]: float(r[year]) for r in rows if r["advanced_foreign_economy"] == "yes"}
    assert len(afe) == 7, afe
    tot = sum(afe.values())
    return year, {k: 100 * x / tot for k, x in afe.items()}


def write_csv(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def mean(x):
    return sum(x) / len(x)


def cov(x, y):
    mx, my = mean(x), mean(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (len(x) - 1)


def corr(x, y):
    return cov(x, y) / math.sqrt(cov(x, x) * cov(y, y))


def ols1(y, x):
    """y = a + b x. Returns a, b, R squared, residuals."""
    b = cov(x, y) / cov(x, x)
    a = mean(y) - b * mean(x)
    res = [yi - a - b * xi for xi, yi in zip(x, y)]
    r2 = 1 - sum(e * e for e in res) / sum((yi - mean(y)) ** 2 for yi in y)
    return a, b, r2, res


def ols2(y, x1, x2):
    """y = a + b1 x1 + b2 x2, by partialling x1 out of x2 and y. Returns b1, b2, R squared."""
    _, _, _, e2 = ols1(x2, x1)
    _, _, _, ey = ols1(y, x1)
    b2 = cov(e2, ey) / cov(e2, e2)
    _, _, _, e1 = ols1(x1, x2)
    _, _, _, ey2 = ols1(y, x2)
    b1 = cov(e1, ey2) / cov(e1, e1)
    a = mean(y) - b1 * mean(x1) - b2 * mean(x2)
    res = [yi - a - b1 * u - b2 * v for yi, u, v in zip(y, x1, x2)]
    r2 = 1 - sum(e * e for e in res) / sum((yi - mean(y)) ** 2 for yi in y)
    return b1, b2, r2


def ols(y, xs):
    """y on a constant and the columns in xs (normal equations, Gaussian elimination). Returns coefficients, R squared, residuals."""
    cols = [[1.0] * len(y)] + xs
    k = len(cols)
    A = [[sum(a * b for a, b in zip(cols[i], cols[j])) for j in range(k)] + [sum(a * b for a, b in zip(cols[i], y))] for i in range(k)]
    for i in range(k):
        piv = max(range(i, k), key=lambda r: abs(A[r][i]))
        A[i], A[piv] = A[piv], A[i]
        for r in range(k):
            if r != i:
                f = A[r][i] / A[i][i]
                A[r] = [u - f * w for u, w in zip(A[r], A[i])]
    coef = [A[i][k] / A[i][i] for i in range(k)]
    res = [yi - sum(c * col[t] for c, col in zip(coef, cols)) for t, yi in enumerate(y)]
    r2 = 1 - sum(e * e for e in res) / sum((yi - mean(y)) ** 2 for yi in y)
    return coef[1:], r2, res


def tstat(y, xs, k):
    """Conventional OLS t statistic of the k-th regressor in xs (0-based)."""
    cols = [[1.0] * len(y)] + xs
    n = len(cols)
    A = [[sum(a * b for a, b in zip(cols[i], cols[j])) for j in range(n)] + [1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for i in range(n):
        piv = max(range(i, n), key=lambda r: abs(A[r][i]))
        A[i], A[piv] = A[piv], A[i]
        d = A[i][i]
        A[i] = [u / d for u in A[i]]
        for r in range(n):
            if r != i:
                f = A[r][i]
                A[r] = [u - f * w for u, w in zip(A[r], A[i])]
    inv = [row[n:] for row in A]
    coef, _, res = ols(y, xs)
    s2 = sum(e * e for e in res) / (len(y) - n)
    return coef[k] / math.sqrt(s2 * inv[k + 1][k + 1])


def avg_pairwise_cov(series):
    return mean([cov(series[i], series[j]) for i in range(len(series)) for j in range(i + 1, len(series))])


def avg_pairwise(series):
    cs = [corr(series[i], series[j]) for i in range(len(series)) for j in range(i + 1, len(series))]
    return mean(cs), min(cs), max(cs)


def first_pc_share(series):
    """Share of total variance on the first principal component of the correlation matrix (power iteration)."""
    n = len(series)
    m = [[corr(series[i], series[j]) for j in range(n)] for i in range(n)]
    v = [1.0] * n
    lam = 0.0
    for _ in range(500):
        w = [sum(m[i][j] * v[j] for j in range(n)) for i in range(n)]
        lam = math.sqrt(sum(x * x for x in w))
        v = [x / lam for x in w]
    return lam / n


def dlog(level, months):
    return [100 * math.log(level[months[i]] / level[months[i - 1]]) for i in range(1, len(months))]


def main():
    months = sorted(load("EXBZUS"))
    assert months[0] == START and months[-1] == END and len(months) == 251, (months[0], months[-1], len(months))
    m1 = months[1:]
    T = len(m1)

    # Monthly log changes, in per cent. Positive = the dollar rises against that currency.
    em = {code: dlog(load(code), months) for code, _, _ in EM}                      # local currency per dollar
    eur = [-x for x in dlog(load("EXUSEU"), months)]                               # quoted dollars per euro
    gbp = [-x for x in dlog(load("EXUSUK"), months)]                               # quoted dollars per pound
    jpy = dlog(load("EXJPUS"), months)                                             # yen per dollar
    major = [(a + b + c) / 3 for a, b, c in zip(eur, gbp, jpy)]                    # dollar v euro, yen, pound
    basket = [mean([em[code][t] for code, _, _ in EM]) for t in range(T)]          # dollar v seven EM currencies
    gs2 = load("GS2")
    d2y = [gs2[months[i]] - gs2[months[i - 1]] for i in range(1, len(months))]     # percentage points
    fed_em = dlog(load("TWEXEMEGSMTH"), months)

    v = {}
    v["n_months"] = str(T)
    v["n_ccy"] = str(len(EM))
    v["first_month"], v["last_month"] = "February 2006", "November 2026"

    # 1. Do they move together?
    series = [em[code] for code, _, _ in EM]
    ap, apmin, apmax = avg_pairwise(series)
    v["pair_corr"] = f"{ap:.2f}"
    v["pair_corr_min"], v["pair_corr_max"] = f"{apmin:.2f}", f"{apmax:.2f}"
    v["pc1_share"] = f"{100 * first_pc_share(series):.0f}"
    same = sum(1 for t in range(T) if max(sum(1 for s in series if s[t] > 0), sum(1 for s in series if s[t] < 0)) >= 6)
    v["same_dir_months"] = str(same)
    v["same_dir_share"] = f"{100 * same / T:.0f}"
    # chance benchmark: 7 independent fair coins, P(6 or 7 agree) = 2*(7+1)/128
    v["same_dir_chance"] = f"{100 * 2 * (7 + 1) / 128:.1f}"

    # 2. The dollar factor
    a, b, r2, res_b = ols1(basket, major)
    v["basket_beta"] = f"{b:.2f}"
    v["basket_r2"] = f"{100 * r2:.0f}"
    v["basket_unexplained"] = f"{100 - float(v['basket_r2']):.0f}"
    v["basket_corr"] = f"{corr(basket, major):.2f}"
    rows, resid = [], {}
    for code, name, country in EM:
        _, bi, r2i, ei = ols1(em[code], major)
        resid[code] = ei
        rows.append((name, round(bi, 2), round(100 * r2i, 0)))
        key = country.lower().replace(" ", "_")
        v[f"beta_{key}"] = f"{bi:.2f}"
        v[f"r2_{key}"] = f"{100 * r2i:.0f}"
    rows.sort(key=lambda r: -r[1])
    v["beta_max_name"], v["beta_max"] = rows[0][0], f"{rows[0][1]:.2f}"
    v["beta_min_name"], v["beta_min"] = rows[-1][0], f"{rows[-1][1]:.2f}"
    r2s = sorted(rows, key=lambda r: r[2])
    v["r2_low_name"], v["r2_low"] = r2s[0][0], f"{r2s[0][2]:.0f}"
    v["r2_high_name"], v["r2_high"] = r2s[-1][0], f"{r2s[-1][2]:.0f}"

    # 3. Buckets of the dollar's monthly move against the majors (lead chart)
    edges = [(-99, -2, "Falls over 2%"), (-2, -0.5, "Falls 0.5% to 2%"), (-0.5, 0.5, "Within 0.5%"),
             (0.5, 2, "Rises 0.5% to 2%"), (2, 99, "Rises over 2%")]
    brow = []
    for lo, hi, label in edges:
        idx = [t for t in range(T) if lo <= major[t] < hi]
        mv = mean([basket[t] for t in idx])
        cm = [em[code][t] for code, _, _ in EM for t in idx]
        fell = 100 * sum(1 for x in cm if x > 0) / len(cm)
        brow.append((label, len(idx), f"{mv:.1f}", f"{fell:.0f}", f"{mean([major[t] for t in idx]):.1f}"))
    write_csv("chart_buckets.csv", ["dollar_move_vs_majors", "months", "em_basket_change_pct", "share_em_currencies_falling_pct", "avg_dollar_move_pct"], brow)
    v["up2_months"], v["up2_em"], v["up2_fell"], v["up2_major"] = brow[4][1].__str__(), brow[4][2], brow[4][3], brow[4][4]
    v["dn2_months"], v["dn2_em"], v["dn2_fell"], v["dn2_major"] = str(brow[0][1]), brow[0][2].replace("-", ""), brow[0][3], brow[0][4].replace("-", "")
    v["dn2_rose"] = f"{100 - float(brow[0][3]):.0f}"
    v["flat_months"], v["flat_em"], v["flat_fell"] = str(brow[2][1]), brow[2][2], brow[2][3]

    # 4. What is left once the dollar factor is removed (the test of the 'only the denominator' idea)
    rp, _, _ = avg_pairwise([resid[code] for code, _, _ in EM])
    v["resid_pair_corr"] = f"{rp:.2f}"
    v["resid_pc1_share"] = f"{100 * first_pc_share([resid[code] for code, _, _ in EM]):.0f}"
    v["chance_pc1"] = f"{100 / 7:.0f}"
    # the residual of the basket: how big are its swings?
    sd = lambda x: math.sqrt(cov(x, x))
    v["basket_sd"], v["basket_resid_sd"], v["major_sd"] = f"{sd(basket):.1f}", f"{sd(res_b):.1f}", f"{sd(major):.1f}"
    worst = sorted(range(T), key=lambda t: -res_b[t])[:5]
    v["worst_resid_months"] = ", ".join(m1[t] for t in sorted(worst))
    t08 = m1.index("2008-10")
    v["oct08_basket"], v["oct08_major"] = f"{basket[t08]:.1f}", f"{major[t08]:.1f}"
    v["oct08_pred"] = f"{a + b * major[t08]:.1f}"
    v["oct08_resid"] = f"{float(v['oct08_basket']) - float(v['oct08_pred']):.1f}"
    v["oct08_yen"] = f"{-jpy[t08]:.1f}"   # yen's rise against the dollar
    t20 = m1.index("2020-03")
    v["mar20_basket"], v["mar20_major"] = f"{basket[t20]:.1f}", f"{major[t20]:.1f}"

    # 5. Rival: US interest rates (change in the two-year Treasury yield)
    _, bg, r2g, _ = ols1(basket, d2y)
    v["rate_r2"] = f"{100 * r2g:.0f}"
    v["rate_beta"] = f"{bg:.2f}"
    v["rate_corr"] = f"{corr(basket, d2y):.2f}"
    b1, b2, r2both = ols2(basket, major, d2y)
    v["both_r2"] = f"{100 * r2both:.0f}"
    v["both_beta_dollar"], v["both_beta_rate"] = f"{b1:.2f}", f"{b2:.2f}"
    v["rate_added"] = f"{float(v['both_r2']) - float(v['basket_r2']):.0f}"
    v["major_rate_corr"] = f"{corr(major, d2y):.2f}"
    v["resid_rate_corr"] = f"{corr(res_b, d2y):.2f}"

    # 5b. Rivals: financial stress (Kansas City Fed index, monthly change) and commodity prices (IMF index, log change)
    kc = load("KCFSI")
    stress = [kc[months[i]] - kc[months[i - 1]] for i in range(1, len(months))]
    comm = dlog(load("PALLFNFINDEXM"), months)
    models = [("Dollar v majors", "USD", [major]), ("Financial stress", "Stress", [stress]), ("Commodity prices", "Comm", [comm]),
              ("US two-year yield", "Yield", [d2y]), ("Stress + commodities", "S+C", [stress, comm]), ("All four", "All", [major, stress, comm, d2y])]
    mrow = []
    for name, short, xs in models:
        _, r2m, _ = ols(basket, xs)
        mrow.append((name, f"{100 * r2m:.0f}", short))
    v["stress_r2"], v["comm_r2"], v["sc_r2"], v["all_r2"] = mrow[1][1], mrow[2][1], mrow[4][1], mrow[5][1]
    v["all_unexplained"] = f"{100 - float(v['all_r2']):.0f}"
    v["stress_corr"], v["comm_corr"] = f"{corr(basket, stress):.2f}", f"{corr(basket, comm):.2f}"
    v["major_stress_corr"], v["major_comm_corr"] = f"{corr(major, stress):.2f}", f"{corr(major, comm):.2f}"
    call, _, _ = ols(basket, [major, stress, comm, d2y])
    v["all_beta_dollar"], v["all_beta_stress"], v["all_beta_comm"], v["all_beta_rate"] = (f"{c:.2f}" for c in call)
    # the dollar's extra contribution once stress and commodities are in, and theirs once the dollar is in
    v["dollar_added"] = f"{float(ols(basket, [major, stress, comm])[1] * 100):.0f}"
    v["dsc_r2"] = v["dollar_added"]
    v["dollar_added"] = f"{float(v['dsc_r2']) - float(v['sc_r2']):.0f}"
    v["sc_added"] = f"{float(v['dsc_r2']) - float(v['basket_r2']):.0f}"
    # pairwise correlation of the seven currencies after removing all four factors from each
    res4 = [ols(em[code], [major, stress, comm, d2y])[2] for code, _, _ in EM]
    v["resid4_pair_corr"] = f"{avg_pairwise(res4)[0]:.2f}"
    res_sc = [ols(em[code], [stress, comm])[2] for code, _, _ in EM]
    v["resid_sc_pair_corr"] = f"{avg_pairwise(res_sc)[0]:.2f}"
    # shared variation measured as average pairwise covariance (correlation alone flatters what is left,
    # because the leftovers also have smaller variances)
    c0 = avg_pairwise_cov(series)
    share = lambda rs: f"{100 * avg_pairwise_cov(rs) / c0:.0f}"
    res_d = [resid[code] for code, _, _ in EM]
    v["cov_left_dollar"], v["cov_left_sc"], v["cov_left_all"] = share(res_d), share(res_sc), share(res4)
    v["cov_removed_dollar"] = f"{100 - float(v['cov_left_dollar']):.0f}"
    v["cov_removed_all"] = f"{100 - float(v['cov_left_all']):.0f}"
    v["cov_removed_others"] = f"{float(v['cov_removed_all']) - float(v['cov_removed_dollar']):.0f}"
    # largest months of basket weakness that all four explanations leave unexplained
    _, _, res_b4 = ols(basket, [major, stress, comm, d2y])
    MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    w4 = sorted(sorted(range(T), key=lambda t: -res_b4[t])[:5])
    names = [f"{MON[int(m1[t][5:7]) - 1]} {m1[t][:4]}" for t in w4]
    v["worst4_months"] = ", ".join(names[:-1]) + " and " + names[-1]
    v["sep_cov_removed"] = f"{100 - float(share([ols(em[code], [eur, gbp, jpy])[2] for code, _, _ in EM])):.0f}"
    # leave one currency out of the basket at a time
    loo = []
    for drop, _, _ in EM:
        bk = [mean([em[code][t] for code, _, _ in EM if code != drop]) for t in range(T)]
        loo.append(100 * ols1(bk, major)[2])
    v["loo_r2_min"], v["loo_r2_max"] = f"{min(loo):.0f}", f"{max(loo):.0f}"
    # the three majors entered separately instead of averaged
    v["sep_r2"] = f"{100 * ols(basket, [eur, gbp, jpy])[1]:.0f}"
    v["sep_resid_pair"] = f"{avg_pairwise([ols(em[code], [eur, gbp, jpy])[2] for code, _, _ in EM])[0]:.2f}"
    # is what is left regional (Asia) or emerging-market-wide? 4-factor residuals, pairs by region
    asia = {"EXKOUS", "EXINUS", "EXMAUS", "EXTHUS", "EXTAUS"}
    codes = [c for c, _, _ in EM]
    within, cross, other = [], [], []
    for i in range(len(codes)):
        for j in range(i + 1, len(codes)):
            c = corr(res4[i], res4[j])
            na = (codes[i] in asia) + (codes[j] in asia)
            (within if na == 2 else cross if na == 1 else other).append(c)
    v["res4_asia_pairs"], v["res4_asia_corr"] = str(len(within)), f"{mean(within):.2f}"
    v["res4_cross_pairs"], v["res4_cross_corr"] = str(len(cross)), f"{mean(cross):.2f}"
    v["res4_brza_corr"] = f"{other[0]:.2f}"
    v["corr_drop_dollar"] = f"{float(v['pair_corr']) - float(v['resid_pair_corr']):.2f}"
    v["corr_drop_all"] = f"{float(v['pair_corr']) - float(v['resid4_pair_corr']):.2f}"
    v["corr_kept_pct"] = f"{100 * float(v['resid_pair_corr']) / float(v['pair_corr']):.0f}"
    v["corr_kept_all_pct"] = f"{100 * float(v['resid4_pair_corr']) / float(v['pair_corr']):.0f}"
    # robustness: majors without the yen (a safe-haven currency)
    major2 = [(a_ + b_) / 2 for a_, b_ in zip(eur, gbp)]
    v["noyen_r2"] = f"{100 * ols1(basket, major2)[2]:.0f}"
    v["noyen_beta"] = f"{ols1(basket, major2)[1]:.2f}"
    v["noyen_cov_removed"] = f"{100 - float(share([ols1(em[code], major2)[3] for code, _, _ in EM])):.0f}"
    v["noyen_resid_pair"] = f"{avg_pairwise([ols1(em[code], major2)[3] for code, _, _ in EM])[0]:.2f}"
    v["yen_corr"] = f"{corr(basket, jpy):.2f}"
    v["eur_corr"] = f"{corr(basket, eur):.2f}"
    v["oct08_stress"] = f"{stress[t08]:.1f}"
    v["mar20_stress"] = f"{stress[t20]:.1f}"
    v["stress_sd"] = f"{sd(stress):.2f}"

    # 6. Stability over time (three sub-periods) and by direction
    periods = [("2006-02", "2012-12", "2006 to 2012"), ("2013-01", "2019-12", "2013 to 2019"), ("2020-01", END, "2020 to 2026")]
    prow = []
    for lo, hi, label in periods:
        idx = [t for t in range(T) if lo <= m1[t] <= hi]
        sub = lambda x: [x[t] for t in idx]
        _, bp, r2p, _ = ols1(sub(basket), sub(major))
        raw_c, _, _ = avg_pairwise([sub(em[code]) for code, _, _ in EM])
        res_p = []
        for code, _, _ in EM:
            res_p.append(ols1(sub(em[code]), sub(major))[3])
        res_c, _, _ = avg_pairwise(res_p)
        prow.append([label, len(idx), f"{bp:.2f}", f"{100 * r2p:.0f}", f"{raw_c:.2f}", f"{res_c:.2f}"])
        k = label[:4]
        v[f"p{k}_beta"], v[f"p{k}_r2"], v[f"p{k}_pair"], v[f"p{k}_resid_pair"], v[f"p{k}_n"] = prow[-1][2], prow[-1][3], prow[-1][4], prow[-1][5], str(len(idx))
        # the same in covariance terms: share of the period's average pairwise covariance removed by the dollar's move
        left = 100 * avg_pairwise_cov(res_p) / avg_pairwise_cov([sub(em[code]) for code, _, _ in EM])
        v[f"p{k}_cov_left"] = f"{left:.0f}"
        v[f"p{k}_cov_removed"] = f"{100 - float(v[f'p{k}_cov_left']):.0f}"
    up = [t for t in range(T) if major[t] > 0]
    dn = [t for t in range(T) if major[t] <= 0]
    v["beta_up"] = f"{ols1([basket[t] for t in up], [major[t] for t in up])[1]:.2f}"
    v["beta_dn"] = f"{ols1([basket[t] for t in dn], [major[t] for t in dn])[1]:.2f}"
    v["n_up"], v["n_dn"] = str(len(up)), str(len(dn))
    # is the up/down difference in slope distinguishable from chance? t statistic on the interaction term
    dpos = [1.0 if x > 0 else 0.0 for x in major]
    inter = [x * d for x, d in zip(major, dpos)]
    v["asym_t"] = f"{tstat(basket, [major, dpos, inter], 2):.1f}"
    # without the two crisis episodes
    calm = [t for t in range(T) if not ("2008-09" <= m1[t] <= "2009-06" or "2020-02" <= m1[t] <= "2020-06")]
    _, bc, r2c, _ = ols1([basket[t] for t in calm], [major[t] for t in calm])
    v["calm_beta"], v["calm_r2"], v["calm_n"] = f"{bc:.2f}", f"{100 * r2c:.0f}", str(len(calm))
    v["calm_dropped"] = str(T - len(calm))

    # 7. Cross-check of the equal-weight basket against the Federal Reserve's own EM dollar index
    v["fed_em_corr"] = f"{corr(basket, fed_em):.2f}"
    _, bf, r2f, _ = ols1(fed_em, major)
    v["fed_em_beta"], v["fed_em_r2"] = f"{bf:.2f}", f"{100 * r2f:.0f}"

    # ------------------------------------------------------------------------------------------------
    # Sections 8 to 11 were added in the revision of 17 December 2026.
    # ------------------------------------------------------------------------------------------------
    # 8. Other yardsticks for "the dollar". Positive = the dollar rises against that currency.
    adv = {"EUR": eur, "JPY": jpy, "GBP": gbp, "CHF": dlog(load("EXSZUS"), months), "SEK": dlog(load("EXSDUS"), months),
           "CAD": dlog(load("EXCAUS"), months), "AUD": [-x for x in dlog(load("EXUSAL"), months)],
           "NZD": [-x for x in dlog(load("EXUSNZ"), months)], "NOK": dlog(load("EXNOUS"), months)}
    ADVNAME = {"EUR": "Euro", "JPY": "Japanese yen", "GBP": "Pound sterling", "CHF": "Swiss franc", "SEK": "Swedish krona",
               "CAD": "Canadian dollar", "AUD": "Australian dollar", "NZD": "New Zealand dollar", "NOK": "Norwegian krone"}
    afe = dlog(load("TWEXAFEGSMTH"), months)          # Federal Reserve index against seven advanced economies
    mxn = dlog(load("EXMXUS"), months)
    gs10 = load("GS10")
    d10y = [gs10[months[i]] - gs10[months[i - 1]] for i in range(1, len(months))]
    vix = load("VIXCLS")                              # monthly average of daily closes
    dvix = [vix[months[i]] - vix[months[i - 1]] for i in range(1, len(months))]

    def removed(xs, idx=None, group=None):
        """Basket R squared (per cent) on xs; share of the average pairwise covariance left after removing xs
        from each currency (per cent of the raw figure for the same months); average pairwise correlation left."""
        idx = range(T) if idx is None else idx
        group = [em[code] for code, _, _ in EM] if group is None else group
        cut = lambda x: [x[t] for t in idx]
        g = [cut(s) for s in group]
        bk = [mean([s[t] for s in g]) for t in range(len(g[0]))]
        X = [cut(x) for x in xs]
        rs = [ols(s, X)[2] for s in g]
        return 100 * ols(bk, X)[1], 100 * avg_pairwise_cov(rs) / avg_pairwise_cov(g), avg_pairwise(rs)[0]

    def put(prefix, xs, idx=None, group=None):
        r2, left, pc = removed(xs, idx, group)
        v[f"{prefix}_r2"], v[f"{prefix}_cov_left"], v[f"{prefix}_resid_pair"] = f"{r2:.0f}", f"{left:.0f}", f"{pc:.2f}"
        v[f"{prefix}_cov_removed"] = f"{100 - float(v[f'{prefix}_cov_left']):.0f}"
        return v[f"{prefix}_r2"], v[f"{prefix}_cov_removed"]

    low5 = [eur, gbp, jpy, adv["CHF"], adv["SEK"]]
    seven = low5 + [adv["CAD"], adv["AUD"]]
    put("afe", [afe]); put("low5", low5); put("seven", seven); put("aud", [adv["AUD"]])
    # the ladder repeats the two figures already published for the first two rungs
    assert put("chk1", [major]) == (v["basket_r2"], v["cov_removed_dollar"]) and put("chk2", [eur, gbp, jpy]) == (v["sep_r2"], v["sep_cov_removed"])
    for k in [k for k in v if k.startswith("chk")]:
        del v[k]
    write_csv("chart_yardsticks.csv", ["yardstick", "short", "variance_explained_pct", "shared_movement_removed_pct"],
              [("Euro, yen, pound: average", "3 avg", v["basket_r2"], v["cov_removed_dollar"]),
               ("Euro, yen, pound: separately", "3 sep", v["sep_r2"], v["sep_cov_removed"]),
               ("Plus franc and krona", "5 sep", v["low5_r2"], v["low5_cov_removed"]),
               ("Federal Reserve index of seven", "Fed 7", v["afe_r2"], v["afe_cov_removed"]),
               ("All seven separately", "7 sep", v["seven_r2"], v["seven_cov_removed"]),
               ("Dollar v Australian dollar only", "v AUD", v["aud_r2"], v["aud_cov_removed"])])
    v["afe_major_corr"] = f"{corr(afe, major):.2f}"
    v["afe_beta"] = f"{ols1(basket, afe)[1]:.2f}"
    v["aud_beta"] = f"{ols1(basket, adv['AUD'])[1]:.2f}"
    v["aud_corr"] = f"{corr(basket, adv['AUD']):.2f}"
    wyear, w = load_weights()
    v["afe_w_year"], v["afe_w_euro"], v["afe_w_canada"], v["afe_w_australia"] = wyear, f"{w['Euro Area']:.0f}", f"{w['Canada']:.0f}", f"{w['Australia']:.0f}"
    # each advanced-economy currency as a yardstick by itself, with the size of its own swings against the dollar
    srow = []
    for k in ["AUD", "NZD", "NOK", "CAD", "SEK", "EUR", "GBP", "CHF", "JPY"]:
        r2k, cr = put(f"one_{k.lower()}", [adv[k]])
        v[f"sd_{k.lower()}"] = f"{sd(adv[k]):.1f}"
        srow.append((ADVNAME[k], k, v[f"sd_{k.lower()}"], r2k, cr))
    write_csv("single_currency_yardsticks.csv", ["currency", "code", "sd_of_monthly_change_vs_dollar_pct", "variance_of_em_basket_explained_pct", "shared_movement_removed_pct"], srow)

    # 9. A test with no US dollar in it: the Australian dollar against the euro, yen and pound.
    # audx = (dollar v AUD) - (dollar v majors) = the majors' average rise against the Australian dollar; the US dollar cancels.
    audx = [a_ - m_ for a_, m_ in zip(adv["AUD"], major)]
    v["audx_corr"] = f"{corr(basket, audx):.2f}"
    v["audx_major_corr"] = f"{corr(audx, major):.2f}"
    put("audx", [audx])
    put("usdaud", [major, audx])
    v["audx_added"] = f"{float(v['cov_left_dollar']) - float(v['usdaud_cov_left']):.0f}"
    v["usdaud_r2_added"] = f"{float(v['usdaud_r2']) - float(v['basket_r2']):.0f}"
    cua, _, _ = ols(basket, [major, audx])
    v["usdaud_beta_dollar"], v["usdaud_beta_aud"] = f"{cua[0]:.2f}", f"{cua[1]:.2f}"
    v["audx_t"] = f"{tstat(basket, [major, audx], 1):.1f}"
    for k in ("CAD", "NZD", "NOK"):
        v[f"{k.lower()}x_corr"] = f"{corr(basket, [a_ - m_ for a_, m_ in zip(adv[k], major)]):.2f}"
    v["audx_vix_corr"], v["audx_stress_corr"], v["audx_comm_corr"] = f"{corr(audx, dvix):.2f}", f"{corr(audx, stress):.2f}", f"{corr(audx, comm):.2f}"
    v["audx_measures_r2"] = f"{100 * ols(audx, [stress, dvix, comm])[1]:.0f}"   # the three gauges named in the text
    # more market measures: the VIX, the ten-year yield
    v["vix_r2"] = f"{100 * ols1(basket, dvix)[2]:.0f}"
    v["gs10_r2"] = f"{100 * ols1(basket, d10y)[2]:.1f}"
    v["all10_r2"] = f"{100 * ols(basket, [major, stress, comm, d10y])[1]:.0f}"
    put("five", [major, stress, comm, d2y, dvix])
    put("fiveaud", [major, stress, comm, d2y, dvix, audx])
    # an emerging-market measure of risk appetite: CBOE Emerging Markets ETF Volatility Index, monthly average, from 2011
    vxe = load("VXEEMCLS")
    ix = [t for t in range(T) if months[t] in vxe and months[t + 1] in vxe]       # m1[t] = months[t + 1]
    assert ix == list(range(ix[0], T)), "gap in VXEEMCLS"
    dvxe = [0.0] * T
    for t in ix:
        dvxe[t] = vxe[months[t + 1]] - vxe[months[t]]
    v["vxe_first_month"] = f"{MON[int(m1[ix[0]][5:7]) - 1]} {m1[ix[0]][:4]}"
    v["vxe_n"] = str(len(ix))
    put("vxe_base", [major, stress, comm, d2y], ix)
    put("vxe_with", [major, stress, comm, d2y, dvxe], ix)
    put("vxe_aud", [major, stress, comm, d2y, audx], ix)
    v["vxe_basket_corr"] = f"{corr([basket[t] for t in ix], [dvxe[t] for t in ix]):.2f}"
    # robustness of the dollar-free correlation
    v["audx_corr_calm"] = f"{corr([basket[t] for t in calm], [audx[t] for t in calm]):.2f}"
    put("usdaud_calm", [major, audx], calm)
    loo_a = []
    for drop, _, _ in EM:
        bk = [mean([em[code][t] for code, _, _ in EM if code != drop]) for t in range(T)]
        loo_a.append(corr(bk, audx))
    v["audx_corr_loo_min"], v["audx_corr_loo_max"] = f"{min(loo_a):.2f}", f"{max(loo_a):.2f}"
    # by currency: what the Australian dollar adds, and whether commodity prices account for it
    brow = []
    for code, name, country in EM:
        key = country.lower().replace(" ", "_")
        cz, r2z, _ = ols(em[code], [major, audx])
        v[f"r2aud_{key}"], v[f"baud_{key}"] = f"{100 * r2z:.0f}", f"{cz[1]:.2f}"
        v[f"baud_comm_{key}"] = f"{ols(em[code], [major, comm, audx])[0][2]:.2f}"
        v[f"audx_corr_{key}"] = f"{corr(em[code], audx):.2f}"
        brow.append((name, ISO[name], v[f"beta_{key}"], v[f"r2_{key}"], v[f"r2aud_{key}"], v[f"baud_{key}"]))
    brow.sort(key=lambda r: -float(r[2]))
    write_csv("chart_betas.csv", ["currency", "code", "beta", "r2_pct", "r2_with_aud_pct", "aud_coefficient"], brow)
    # is what is left after the dollar and the Australian dollar regional?
    res_ua = [ols(em[code], [major, audx])[2] for code, _, _ in EM]
    within, cross, other = [], [], []
    for i in range(len(codes)):
        for j in range(i + 1, len(codes)):
            c = corr(res_ua[i], res_ua[j])
            na = (codes[i] in asia) + (codes[j] in asia)
            (within if na == 2 else cross if na == 1 else other).append(c)
    v["resua_asia_corr"], v["resua_cross_corr"], v["resua_brza_corr"] = f"{mean(within):.2f}", f"{mean(cross):.2f}", f"{other[0]:.2f}"

    # 10. Over time: three periods and rolling five-year windows
    for i, (lo, hi, label) in enumerate(periods):
        idx = [t for t in range(T) if lo <= m1[t] <= hi]
        k = label[:4]
        put(f"p{k}_usdaud", [major, audx], idx)
        put(f"p{k}_afe", [afe], idx)
        chk = put(f"p{k}_chk", [major], idx)
        assert chk == (v[f"p{k}_r2"], v[f"p{k}_cov_removed"]), (chk, v[f"p{k}_r2"], v[f"p{k}_cov_removed"])
        v[f"p{k}_audx_corr"] = f"{corr([basket[t] for t in idx], [audx[t] for t in idx]):.2f}"
        v[f"p{k}_audx_cov_removed"] = put(f"p{k}_audxonly", [audx], idx)[1]
        prow[i] += [v[f"p{k}_cov_removed"], v[f"p{k}_usdaud_cov_removed"], v[f"p{k}_audx_corr"]]
    for k in [k for k in v if "_chk_" in k]:
        del v[k]
    write_csv("chart_periods.csv", ["period", "months", "beta", "r2_pct", "pairwise_corr", "pairwise_corr_after_dollar",
                                    "shared_removed_by_dollar_pct", "shared_removed_by_dollar_and_aud_pct", "corr_basket_with_aud_v_majors"], prow)
    WIN = 60
    rrow = []
    for t in range(WIN - 1, T):
        idx = range(t - WIN + 1, t + 1)
        rrow.append((m1[t], f"{corr([basket[i] for i in idx], [major[i] for i in idx]):.2f}", f"{corr([basket[i] for i in idx], [audx[i] for i in idx]):.2f}"))
    mname = lambda m: f"{MON[int(m[5:7]) - 1]} {m[:4]}"
    v["roll_n"] = str(len(rrow))
    v["roll_first_end"], v["roll_first_start"] = mname(rrow[0][0]), mname(m1[0])
    v["roll_last_end"], v["roll_last_start"] = mname(rrow[-1][0]), mname(m1[T - WIN])
    v["roll_first_dollar"], v["roll_first_aud"] = rrow[0][1], rrow[0][2]
    v["roll_last_dollar"], v["roll_last_aud"] = rrow[-1][1], rrow[-1][2]
    amax = max(rrow, key=lambda r: float(r[2]))
    amin = min(rrow, key=lambda r: float(r[2]))
    v["roll_aud_max"], v["roll_aud_max_end"] = amax[2], mname(amax[0])
    v["roll_aud_min"], v["roll_aud_min_end"] = amin[2], mname(amin[0])
    last = range(T - WIN, T)
    v["roll_last_r2"] = f"{100 * ols1([basket[i] for i in last], [major[i] for i in last])[2]:.0f}"
    rs_last = [ols1([em[code][i] for i in last], [major[i] for i in last])[3] for code, _, _ in EM]
    v["roll_last_resid_pair"] = f"{avg_pairwise(rs_last)[0]:.2f}"
    # is a correlation of that size distinguishable from zero? t = r sqrt(n - 2) / sqrt(1 - r^2)
    tr = lambda r, n: r * math.sqrt(n - 2) / math.sqrt(1 - r * r)
    i20 = [t for t in range(T) if m1[t] >= "2020-01"]
    v["p2020_audx_t"] = f"{tr(corr([basket[t] for t in i20], [audx[t] for t in i20]), len(i20)):.1f}"
    v["roll_last_aud_t"] = f"{tr(corr([basket[i] for i in last], [audx[i] for i in last]), WIN):.1f}"

    # 10b. Who changed? The five Asian currencies against the real and the rand, before and since 2020
    asia5 = [mean([em[c][t] for c in codes if c in asia]) for t in range(T)]
    hy2 = [mean([em[c][t] for c in codes if c not in asia]) for t in range(T)]
    grow = []
    for gname, gshort, g in (("Real and rand", "BRL, ZAR", hy2), ("Five Asian currencies", "Asia", asia5)):
        for lo, hi, plabel, pshort in (("2006-02", "2019-12", "2006 to 2019", "to 2019"), ("2020-01", END, "2020 to 2026", "since 2020")):
            idx = [t for t in range(T) if lo <= m1[t] <= hi]
            cd = corr([g[t] for t in idx], [major[t] for t in idx])
            ca = corr([g[t] for t in idx], [audx[t] for t in idx])
            key = ("asia" if g is asia5 else "hy") + "_" + ("pre" if hi < "2020" else "post")
            v[f"{key}_corr_dollar"], v[f"{key}_corr_aud"] = f"{cd:.2f}", f"{ca:.2f}"
            v[f"{key}_r2_dollar"] = f"{100 * ols1([g[t] for t in idx], [major[t] for t in idx])[2]:.0f}"
            v[f"{key}_rate_corr"] = f"{corr([g[t] for t in idx], [d2y[t] for t in idx]):.2f}"
            v[f"{key}_n"] = str(len(idx))
            grow.append((f"{gname}, {plabel}", f"{gshort} {pshort}", v[f"{key}_corr_dollar"], v[f"{key}_corr_aud"]))
    for key, lo, hi in (("pre", "2006-02", "2019-12"), ("post", "2020-01", END)):
        idx = [t for t in range(T) if lo <= m1[t] <= hi]
        v[f"major_rate_corr_{key}"] = f"{corr([major[t] for t in idx], [d2y[t] for t in idx]):.2f}"
        v[f"audx_vix_corr_{key}"] = f"{corr([audx[t] for t in idx], [dvix[t] for t in idx]):.2f}"
        v[f"audx_corr_{key}"] = f"{corr([basket[t] for t in idx], [audx[t] for t in idx]):.2f}"
        v[f"sd_audx_{key}"] = f"{sd([audx[t] for t in idx]):.1f}"
    v["asia_last_corr_aud"] = f"{corr([asia5[i] for i in last], [audx[i] for i in last]):.2f}"
    v["hy_last_corr_aud"] = f"{corr([hy2[i] for i in last], [audx[i] for i in last]):.2f}"
    v["asia_last_r2_dollar"] = f"{100 * ols1([asia5[i] for i in last], [major[i] for i in last])[2]:.0f}"
    v["hy_last_r2_dollar"] = f"{100 * ols1([hy2[i] for i in last], [major[i] for i in last])[2]:.0f}"

    for key, lo, hi in (("pre", "2006-02", "2019-12"), ("post", "2020-01", END)):
        v[f"sd_d2y_{key}"] = f"{sd([d2y[t] for t in range(T) if lo <= m1[t] <= hi]):.2f}"
    # If every currency took the dollar's move one for one and added noise of its own, a yardstick's R squared would
    # fall in proportion to the variance of its own swings against the dollar. What the Australian dollar "should"
    # explain on that account, from the euro's figure (computed from the rounded figures shown in the text):
    v["aud_r2_if_gauge"] = f"{float(v['one_eur_r2']) * (float(v['sd_eur']) / float(v['sd_aud'])) ** 2:.0f}"

    # 12. Added after the first review round of the revision (17 December 2026).
    # 12a. The simple correlation with the Australian dollar's rate understates the second factor in recent years,
    # because that rate has become negatively related to the dollar's move. What counts is what it adds once the
    # dollar's move is in: shared movement removed by the dollar alone and by both, before and since 2020, and in
    # the first and latest five-year windows.
    pre = [t for t in range(T) if m1[t] <= "2019-12"]
    post = [t for t in range(T) if m1[t] >= "2020-01"]
    first = list(range(WIN))
    lastl = list(last)
    for key, idx in (("pre", pre), ("post", post), ("first", first), ("lastw", lastl)):
        put(f"{key}_usd", [major], idx)
        put(f"{key}_usdaud", [major, audx], idx)
        v[f"{key}_aud_added"] = f"{float(v[f'{key}_usdaud_cov_removed']) - float(v[f'{key}_usd_cov_removed']):.0f}"
        cut = lambda x: [x[t] for t in idx]
        eb, em_ = ols1(cut(basket), cut(major))[3], ols1(cut(audx), cut(major))[3]
        v[f"{key}_aud_partial"] = f"{corr(eb, em_):.2f}"
        v[f"{key}_aud_partial_t"] = f"{tstat(cut(basket), [cut(major), cut(audx)], 1):.1f}"
        v[f"{key}_aud_coef"] = f"{ols(cut(basket), [cut(major), cut(audx)])[0][1]:.2f}"
        v[f"{key}_audx_major_corr"] = f"{corr(cut(audx), cut(major)):.2f}"
        v[f"{key}_n"] = str(len(idx))
    assert v["post_usd_cov_removed"] == v["p2020_cov_removed"] and v["lastw_usd_r2"] == v["roll_last_r2"]
    # the same split on other yardsticks, and the Asian currencies' link to the yen and the euro
    for key, idx in (("pre", pre), ("post", post)):
        put(f"{key}_eur", [eur], idx)
        put(f"{key}_afe", [afe], idx)
        cut = lambda x: [x[t] for t in idx]
        v[f"asia_{key}_yen_corr"] = f"{corr(cut(asia5), cut(jpy)):.2f}"
        v[f"asia_{key}_eur_corr"] = f"{corr(cut(asia5), cut(eur)):.2f}"
        v[f"hy_{key}_yen_corr"] = f"{corr(cut(hy2), cut(jpy)):.2f}"
        # does a US-yield link of their own show up once the dollar's move is allowed for?
        v[f"asia_{key}_rate_coef"] = f"{ols(cut(asia5), [cut(major), cut(d2y)])[0][1]:.2f}"
        v[f"asia_{key}_rate_t"] = f"{tstat(cut(asia5), [cut(major), cut(d2y)], 1):.1f}"
        for gk, g in (("asia", asia5), ("hy", hy2)):
            v[f"{gk}_{key}_r2_usdaud"] = f"{100 * ols(cut(g), [cut(major), cut(audx)])[1]:.0f}"
    write_csv("chart_groups.csv", ["group_and_period", "short", "variance_explained_by_dollar_pct", "variance_explained_by_dollar_and_aud_pct", "corr_with_dollar_v_majors", "corr_with_aud_v_majors"],
              [("Real and rand, 2006 to 2019", "BRL, ZAR to 2019", v["hy_pre_r2_dollar"], v["hy_pre_r2_usdaud"], v["hy_pre_corr_dollar"], v["hy_pre_corr_aud"]),
               ("Real and rand, 2020 to 2026", "BRL, ZAR since 2020", v["hy_post_r2_dollar"], v["hy_post_r2_usdaud"], v["hy_post_corr_dollar"], v["hy_post_corr_aud"]),
               ("Five Asian currencies, 2006 to 2019", "Asia to 2019", v["asia_pre_r2_dollar"], v["asia_pre_r2_usdaud"], v["asia_pre_corr_dollar"], v["asia_pre_corr_aud"]),
               ("Five Asian currencies, 2020 to 2026", "Asia since 2020", v["asia_post_r2_dollar"], v["asia_post_r2_usdaud"], v["asia_post_corr_dollar"], v["asia_post_corr_aud"])])
    # rolling five-year windows: shared movement removed by the dollar alone and by the dollar with the Australian dollar
    rrow = []
    for t in range(WIN - 1, T):
        idx = list(range(t - WIN + 1, t + 1))
        l1, l2 = removed([major], idx)[1], removed([major, audx], idx)[1]
        rrow.append((m1[t], f"{100 - l1:.0f}", f"{100 - l2:.0f}", f"{corr([basket[i] for i in idx], [major[i] for i in idx]):.2f}", f"{corr([basket[i] for i in idx], [audx[i] for i in idx]):.2f}"))
    write_csv("chart_rolling.csv", ["window_end", "removed_by_dollar_pct", "removed_by_dollar_and_aud_pct", "corr_with_dollar_v_majors", "corr_with_aud_v_majors"], rrow)
    assert (rrow[-1][1], rrow[-1][2]) == (v["lastw_usd_cov_removed"], v["lastw_usdaud_cov_removed"]), rrow[-1]
    assert (rrow[0][1], rrow[0][2]) == (v["first_usd_cov_removed"], v["first_usdaud_cov_removed"]), rrow[0]
    gaps = [(float(r[2]) - float(r[1]), r[0]) for r in rrow]
    v["roll_gap_min"], v["roll_gap_min_end"] = f"{min(gaps)[0]:.0f}", mname(min(gaps)[1])
    v["roll_gap_max"], v["roll_gap_max_end"] = f"{max(gaps)[0]:.0f}", mname(max(gaps)[1])

    # 12b. A cross with no yen in it: the Australian dollar against the euro and pound only
    audx_ep = [a_ - (e_ + g_) / 2 for a_, e_, g_ in zip(adv["AUD"], eur, gbp)]
    v["audx_ep_corr"] = f"{corr(basket, audx_ep):.2f}"
    v["audx_ep_corr_pre"] = f"{corr([basket[t] for t in pre], [audx_ep[t] for t in pre]):.2f}"
    v["audx_ep_corr_post"] = f"{corr([basket[t] for t in post], [audx_ep[t] for t in post]):.2f}"
    # what the Australian dollar adds to the five-currency yardstick
    put("low5aud", low5 + [adv["AUD"]])
    v["low5_aud_added"] = f"{float(v['low5aud_cov_removed']) - float(v['low5_cov_removed']):.0f}"
    put("eurgbp", [[(e_ + g_) / 2 for e_, g_ in zip(eur, gbp)]])
    assert v["eurgbp_cov_removed"] == v["noyen_cov_removed"]

    # 12c. One dollar factor with uneven reach? If a single common factor drove everything, the ratio
    # cov(currency, Australian dollar's rate) / cov(currency, dollar's move) would be the same for every currency.
    ratio = lambda s, idx=None: (cov([s[t] for t in idx], [audx[t] for t in idx]) / cov([s[t] for t in idx], [major[t] for t in idx])) if idx is not None else cov(s, audx) / cov(s, major)
    rr = sorted((ratio(em[code]), name) for code, name, _ in EM)
    v["ratio_min"], v["ratio_min_name"] = f"{rr[0][0]:.2f}", rr[0][1]
    v["ratio_max"], v["ratio_max_name"] = f"{rr[-1][0]:.2f}", rr[-1][1]
    v["ratio_hy"], v["ratio_asia"] = f"{ratio(hy2):.2f}", f"{ratio(asia5):.2f}"
    v["ratio_diff"] = f"{float(v['ratio_hy']) - float(v['ratio_asia']):.2f}"

    # 12d. Sampling uncertainty: moving-block bootstrap over months (blocks of six, 1,000 draws, fixed seed).
    import random
    rng = random.Random(20261217)
    BLOCK, DRAWS = 6, 1000
    d_ratio, d_usd, d_both = [], [], []
    for _ in range(DRAWS):
        idx = []
        while len(idx) < T:
            s0 = rng.randrange(T - BLOCK + 1)
            idx.extend(range(s0, s0 + BLOCK))
        idx = idx[:T]
        d_ratio.append(ratio(hy2, idx) - ratio(asia5, idx))
        d_usd.append(100 - removed([major], idx)[1])
        d_both.append(100 - removed([major, audx], idx)[1])
    pct = lambda xs, q: sorted(xs)[int(round(q * (len(xs) - 1)))]
    v["ratio_diff_lo"], v["ratio_diff_hi"] = f"{pct(d_ratio, 0.025):.2f}", f"{pct(d_ratio, 0.975):.2f}"
    v["cov_removed_dollar_lo"], v["cov_removed_dollar_hi"] = f"{pct(d_usd, 0.025):.0f}", f"{pct(d_usd, 0.975):.0f}"
    v["usdaud_cov_removed_lo"], v["usdaud_cov_removed_hi"] = f"{pct(d_both, 0.025):.0f}", f"{pct(d_both, 0.975):.0f}"
    v["boot_draws"], v["boot_block"] = f"{DRAWS:,}", str(BLOCK)

    # 12d-2. Added after the second review round. (i) The yield test depends on the yardstick: the yen is a third of
    # "the majors" and itself moves with US yields, so it can absorb the channel being tested. Asian average since 2020
    # on the two-year yield change with no control, with the euro alone, and with the three majors.
    cutp = lambda x: [x[t] for t in post]
    v["asia_post_rate_coef_none"] = f"{ols1(cutp(asia5), cutp(d2y))[1]:.2f}"
    v["asia_post_rate_t_none"] = f"{tstat(cutp(asia5), [cutp(d2y)], 0):.1f}"
    v["asia_post_rate_coef_eur"] = f"{ols(cutp(asia5), [cutp(eur), cutp(d2y)])[0][1]:.2f}"
    v["asia_post_rate_t_eur"] = f"{tstat(cutp(asia5), [cutp(eur), cutp(d2y)], 1):.1f}"
    v["yen_rate_corr_pre"] = f"{corr([jpy[t] for t in pre], [d2y[t] for t in pre]):.2f}"
    v["yen_rate_corr_post"] = f"{corr(cutp(jpy), cutp(d2y)):.2f}"
    # (ii) the ratio test with no yen in either measure: dollar v euro and pound, Australian dollar v euro and pound
    major_ep = [(e_ + g_) / 2 for e_, g_ in zip(eur, gbp)]
    ratio_ep = lambda s_, idx: cov([s_[t] for t in idx], [audx_ep[t] for t in idx]) / cov([s_[t] for t in idx], [major_ep[t] for t in idx])
    allm = list(range(T))
    v["ratio_ep_hy"], v["ratio_ep_asia"] = f"{ratio_ep(hy2, allm):.2f}", f"{ratio_ep(asia5, allm):.2f}"
    v["ratio_ep_diff"] = f"{float(v['ratio_ep_hy']) - float(v['ratio_ep_asia']):.2f}"
    rng2 = random.Random(20261217)
    d_ep = []
    for _ in range(DRAWS):
        idx = []
        while len(idx) < T:
            s0 = rng2.randrange(T - BLOCK + 1)
            idx.extend(range(s0, s0 + BLOCK))
        idx = idx[:T]
        d_ep.append(ratio_ep(hy2, idx) - ratio_ep(asia5, idx))
    v["ratio_ep_diff_lo"], v["ratio_ep_diff_hi"] = f"{pct(d_ep, 0.025):.2f}", f"{pct(d_ep, 0.975):.2f}"
    # (iii) the five-currency yardstick before and since 2020
    put("pre_low5", low5, pre)
    put("post_low5", low5, post)
    put("lastw_low5", low5, lastl)

    # (iv) what the Australian dollar's rate adds to the variance explained, by group, from the rounded figures in the chart
    for gk in ("asia", "hy"):
        for key in ("pre", "post"):
            v[f"{gk}_{key}_aud_r2_added"] = f"{float(v[f'{gk}_{key}_r2_usdaud']) - float(v[f'{gk}_{key}_r2_dollar']):.0f}"
            v[f"{gk}_{key}_unexplained"] = f"{100 - float(v[f'{gk}_{key}_r2_usdaud']):.0f}"

    # 12e. Monthly averages of daily rates are smoother than month-end rates: first-order autocorrelation
    ac1 = lambda x: corr(x[1:], x[:-1])
    v["ac1_basket"], v["ac1_major"] = f"{ac1(basket):.2f}", f"{ac1(major):.2f}"

    # 11. Eight currencies: the seven plus the Mexican peso
    group8 = [em[code] for code, _, _ in EM] + [mxn]
    basket8 = [mean([s[t] for s in group8]) for t in range(T)]
    put("em8", [major], None, group8)
    put("em8_usdaud", [major, audx], None, group8)
    v["em8_audx_corr"] = f"{corr(basket8, audx):.2f}"
    v["em8_pair_corr"] = f"{avg_pairwise(group8)[0]:.2f}"
    _, bm, r2m, _ = ols1(mxn, major)
    v["beta_mexico"], v["r2_mexico"] = f"{bm:.2f}", f"{100 * r2m:.0f}"
    v["r2aud_mexico"] = f"{100 * ols(mxn, [major, audx])[1]:.0f}"

    # 13. Added 18 December 2026 (run 41): the headline figures on month-end rates and on a wider basket.
    # (a) Month-end rates (last business day, G.5 noon rates via FRED) instead of monthly averages.
    def load_eom(code):
        with open(os.path.join(DATA, f"raw_{code}_eom.csv"), newline="") as f:
            return {r["date"][:7]: float(r["value"]) for r in csv.DictReader(f) if START <= r["date"][:7] <= END}
    em_e = {code: dlog(load_eom("D" + code), months) for code, _, _ in EM}
    eur_e, gbp_e = [-x for x in dlog(load_eom("DEXUSEU"), months)], [-x for x in dlog(load_eom("DEXUSUK"), months)]
    jpy_e = dlog(load_eom("DEXJPUS"), months)
    major_e = [(a_ + b_ + c_) / 3 for a_, b_, c_ in zip(eur_e, gbp_e, jpy_e)]
    audx_e = [-a_ - m_ for a_, m_ in zip(dlog(load_eom("DEXUSAL"), months), major_e)]
    basket_e = [mean([em_e[c][t] for c, _, _ in EM]) for t in range(T)]

    def left(group, xs, idx=None):
        idx = range(T) if idx is None else idx
        g = [[s[t] for t in idx] for s in group]
        X = [[x[t] for t in idx] for x in xs]
        return 100 * avg_pairwise_cov([ols(s, X)[2] for s in g]) / avg_pairwise_cov(g)

    def robust(key, group, mj, ax, hy=None, asia_=None):
        a1, a2 = f"{100 - left(group, [mj]):.0f}", f"{100 - left(group, [mj, ax]):.0f}"
        v[f"rob_{key}_usd"], v[f"rob_{key}_usdaud"] = a1, a2
        v[f"rob_{key}_aud_added"] = f"{float(a2) - float(a1):.0f}"
        p1, p2 = f"{100 - left(group, [mj], post):.0f}", f"{100 - left(group, [mj, ax], post):.0f}"
        v[f"rob_{key}_post_usd"], v[f"rob_{key}_post_aud_added"] = p1, f"{float(p2) - float(p1):.0f}"
        q1, q2 = f"{100 - left(group, [mj], pre):.0f}", f"{100 - left(group, [mj, ax], pre):.0f}"
        v[f"rob_{key}_pre_usd"], v[f"rob_{key}_pre_aud_added"] = q1, f"{float(q2) - float(q1):.0f}"
        if hy is not None:
            r = lambda s_: cov(s_, ax) / cov(s_, mj)
            v[f"rob_{key}_ratio_diff"] = f"{r(hy) - r(asia_):.2f}"
        return (v[f"rob_{key}_usd"], v[f"rob_{key}_usdaud"], v[f"rob_{key}_aud_added"], v[f"rob_{key}_post_usd"], v[f"rob_{key}_post_aud_added"])

    seven_e = [em_e[c] for c, _, _ in EM]
    # "most of the rest": the Australian dollar's points as a share of what the dollar leaves, from the displayed figures
    share_rest = lambda added, usd: 100 * float(added) / (100 - float(usd))
    hy_e = [mean([em_e[c][t] for c in codes if c not in asia]) for t in range(T)]
    asia_e = [mean([em_e[c][t] for c in codes if c in asia]) for t in range(T)]
    base_row = robust("base", [em[c] for c, _, _ in EM], major, audx, hy2, asia5)
    assert (base_row[0], base_row[1]) == (v["cov_removed_dollar"], v["usdaud_cov_removed"]), base_row
    assert base_row[3] == v["post_usd_cov_removed"] and base_row[4] == v["post_aud_added"], base_row
    eom_row = robust("eom", seven_e, major_e, audx_e, hy_e, asia_e)
    v["rest_share_avg"] = f"{share_rest(v['rob_base_aud_added'], v['rob_base_usd']):.0f}"
    v["rest_share_eom"] = f"{share_rest(v['rob_eom_aud_added'], v['rob_eom_usd']):.0f}"
    assert float(v["rest_share_avg"]) > 50 and float(v["rest_share_eom"]) > 50
    v["ac1_basket_eom"] = f"{corr(basket_e[1:], basket_e[:-1]):.2f}"
    v["eom_basket_corr_avg"] = f"{corr(basket_e, basket):.2f}"
    v["sd_basket_eom"], v["sd_basket_avg"] = f"{sd(basket_e):.1f}", f"{sd(basket):.1f}"
    v["eom_audx_t"] = f"{tstat(basket_e, [major_e, audx_e], 1):.1f}"
    v["audx_t_avg"] = f"{tstat(basket, [major, audx], 1):.1f}"
    # month-end: latest five-year window, all five-year windows, and block-bootstrap ranges (same seed and blocks as 12d)
    v["rob_eom_lastw_usd"] = f"{100 - left(seven_e, [major_e], lastl):.0f}"
    v["rob_eom_lastw_usdaud"] = f"{100 - left(seven_e, [major_e, audx_e], lastl):.0f}"
    v["rob_eom_lastw_aud_added"] = f"{float(v['rob_eom_lastw_usdaud']) - float(v['rob_eom_lastw_usd']):.0f}"
    egaps = []
    for t in range(WIN - 1, T):
        idx = list(range(t - WIN + 1, t + 1))
        egaps.append((round(100 - left(seven_e, [major_e, audx_e], idx)) - round(100 - left(seven_e, [major_e], idx)), m1[t]))
    v["rob_eom_roll_gap_min"], v["rob_eom_roll_gap_min_end"] = str(min(egaps)[0]), mname(min(egaps)[1])
    v["rob_eom_roll_gap_max"] = str(max(egaps)[0])
    v["rob_eom_roll_under15"], v["rob_eom_roll_under5"], v["rob_eom_roll_n"] = str(sum(g < 15 for g, _ in egaps)), str(sum(g < 5 for g, _ in egaps)), str(len(egaps))
    rng3 = random.Random(20261217)
    b_u, b_a, b_r = [], [], []
    rat_e = lambda s_, idx: cov([s_[t] for t in idx], [audx_e[t] for t in idx]) / cov([s_[t] for t in idx], [major_e[t] for t in idx])
    for _ in range(DRAWS):
        idx = []
        while len(idx) < T:
            s0 = rng3.randrange(T - BLOCK + 1)
            idx.extend(range(s0, s0 + BLOCK))
        idx = idx[:T]
        u_ = 100 - left(seven_e, [major_e], idx)
        b_u.append(u_)
        b_a.append(100 - left(seven_e, [major_e, audx_e], idx) - u_)
        b_r.append(rat_e(hy_e, idx) - rat_e(asia_e, idx))
    v["rob_eom_usd_lo"], v["rob_eom_usd_hi"] = f"{pct(b_u, 0.025):.0f}", f"{pct(b_u, 0.975):.0f}"
    v["rob_eom_aud_added_lo"], v["rob_eom_aud_added_hi"] = f"{pct(b_a, 0.025):.0f}", f"{pct(b_a, 0.975):.0f}"
    v["rob_eom_ratio_diff_lo"], v["rob_eom_ratio_diff_hi"] = f"{pct(b_r, 0.025):.2f}", f"{pct(b_r, 0.975):.2f}"
    v["rob_eom_ratio_hy"], v["rob_eom_ratio_asia"] = f"{rat_e(hy_e, list(range(T))):.2f}", f"{rat_e(asia_e, list(range(T))):.2f}"
    # (b) Ten currencies: the seven plus the renminbi (G.5) and the Turkish lira and Indonesian rupiah
    # (ECB monthly averages of reference rates per euro, divided by the ECB's dollar per euro: an approximation
    # of the monthly average of the daily cross rate).
    def load_ecb(ccy):
        with open(os.path.join(DATA, f"raw_ECB_{ccy}.csv"), newline="") as f:
            return {r["date"][:7]: float(r["value"]) for r in csv.DictReader(f) if START <= r["date"][:7] <= END}
    usd_e = load_ecb("USD")
    cross = lambda ccy: dlog({m: x / usd_e[m] for m, x in load_ecb(ccy).items()}, months)
    cny, tryl, idr = dlog(load("EXCHUS"), months), cross("TRY"), cross("IDR")
    ten = [em[c] for c, _, _ in EM] + [cny, tryl, idr]
    ten_row = robust("ten", ten, major, audx)
    nine_row = robust("nolira", [em[c] for c, _, _ in EM] + [cny, idr], major, audx)
    for nm, s_ in (("cny", cny), ("try", tryl), ("idr", idr)):
        v[f"r2_{nm}"] = f"{100 * ols1(s_, major)[2]:.0f}"
        v[f"r2aud_{nm}"] = f"{100 * ols(s_, [major, audx])[1]:.0f}"
        v[f"sd_{nm}"] = f"{sd(s_):.1f}"
    v["pair_corr_ten"] = f"{avg_pairwise(ten)[0]:.2f}"
    # (c) Added after review round 1 (run 41). Order of entry: each factor alone, and the average of both orders.
    def shap(mj, ax, group):
        u_, a_, b_ = 100 - left(group, [mj]), 100 - left(group, [ax]), 100 - left(group, [mj, ax])
        return u_, a_, b_, (u_ + b_ - a_) / 2, (a_ + b_ - u_) / 2
    for key, mj, ax, grp in (("avg", major, audx, [em[c] for c, _, _ in EM]), ("eom", major_e, audx_e, seven_e)):
        u_, a_, b_, su, sa = shap(mj, ax, grp)
        v[f"order_{key}_aud_alone"] = f"{a_:.0f}"
        v[f"order_{key}_shap_usd"], v[f"order_{key}_shap_aud"] = f"{su:.0f}", f"{sa:.0f}"
    # the dollar's own correlation with the basket when measured against the euro and pound only
    v["noyen_dollar_corr"] = f"{corr(basket, major2):.2f}"
    # a commodity bloc instead of the Australian dollar alone: Australian, New Zealand, Canadian dollars and krone v majors
    blocx = [mean([adv[k][t] for k in ("AUD", "NZD", "CAD", "NOK")]) - major[t] for t in range(T)]
    v["bloc_added"] = f"{100 - left([em[c] for c, _, _ in EM], [major, blocx]) - float(v['cov_removed_dollar']):.0f}"
    v["bloc_usdbloc"] = f"{100 - left([em[c] for c, _, _ in EM], [major, blocx]):.0f}"
    v["bloc_added"] = f"{float(v['bloc_usdbloc']) - float(v['cov_removed_dollar']):.0f}"
    # the Asia-yen rival: add the yen's move against the euro and pound as a third factor
    jpyx = [j_ - m_ for j_, m_ in zip(jpy, major2)]
    v["jpyx_usdaudjpy"] = f"{100 - left([em[c] for c, _, _ in EM], [major, audx, jpyx]):.0f}"
    v["jpyx_added"] = f"{float(v['jpyx_usdaudjpy']) - float(v['usdaud_cov_removed']):.0f}"
    v["jpyx_post_usdaudjpy"] = f"{100 - left([em[c] for c, _, _ in EM], [major, audx, jpyx], post):.0f}"
    v["jpyx_post_added"] = f"{float(v['jpyx_post_usdaudjpy']) - float(v['post_usdaud_cov_removed']):.0f}"
    # every currency standardised to unit variance first (covariance then weights each pair equally)
    zs = [[x / sd(em[c]) for x in em[c]] for c, _, _ in EM]
    v["std_usd"], v["std_usdaud"] = f"{100 - left(zs, [major]):.0f}", f"{100 - left(zs, [major, audx]):.0f}"
    # the ratio test: rank of the real-and-rand v Asian-five split among all 21 two-against-five splits
    import itertools
    rat = lambda s_, idx: cov([s_[t] for t in idx], [audx[t] for t in idx]) / cov([s_[t] for t in idx], [major[t] for t in idx])
    allm_ = list(range(T))
    diffs = []
    for pair in itertools.combinations(codes, 2):
        g2 = [mean([em[c][t] for c in pair]) for t in range(T)]
        g5 = [mean([em[c][t] for c in codes if c not in pair]) for t in range(T)]
        diffs.append((rat(g2, allm_) - rat(g5, allm_), pair))
    diffs.sort(reverse=True)
    v["ratio_rank"] = str(1 + [p_ for _, p_ in diffs].index(("EXBZUS", "EXSFUS")))
    v["ratio_n_splits"] = str(len(diffs))
    v["ratio_n_positive"] = str(sum(1 for d_, _ in diffs if d_ > 0))
    # the ratio gap since 2020, in the latest five years, and in every five-year window
    v["ratio_diff_post"] = f"{rat(hy2, post) - rat(asia5, post):.2f}"
    v["ratio_diff_lastw"] = f"{rat(hy2, lastl) - rat(asia5, lastl):.2f}"
    rgaps = [(rat(hy2, list(range(t - WIN + 1, t + 1))) - rat(asia5, list(range(t - WIN + 1, t + 1))), m1[t]) for t in range(WIN - 1, T)]
    v["ratio_roll_min"], v["ratio_roll_min_end"] = f"{min(rgaps)[0]:.2f}", mname(min(rgaps)[1])
    v["ratio_roll_n_le0"] = str(sum(1 for g_, _ in rgaps if g_ <= 0))
    # five-year windows on monthly averages with the Australian dollar adding fewer than 15 points (differences of rounded shares)
    v["roll_under15"] = str(sum(1 for g_, _ in gaps if g_ < 15))
    # month-end: first window of the latest unbroken run under 15
    run_start = None
    for g_, m_ in egaps:
        run_start = (m_ if run_start is None else run_start) if g_ < 15 else None
    v["rob_eom_run_start"] = mname(run_start) if run_start else "none"

    # (d) Added after review round 2 (run 41).
    # Order-averaged split computed from the displayed (rounded) shares, so a reader can redo it.
    for key, u_, a_, b_ in (("avg", v["rob_base_usd"], v["order_avg_aud_alone"], v["rob_base_usdaud"]),
                            ("eom", v["rob_eom_usd"], v["order_eom_aud_alone"], v["rob_eom_usdaud"])):
        u_, a_, b_ = float(u_), float(a_), float(b_)
        f1 = lambda x: f"{x:.1f}".replace(".0", "") if abs(x - round(x)) < 1e-9 else f"{x:.1f}"
        v[f"order_{key}_shap_usd"], v[f"order_{key}_shap_aud"] = f1((u_ + b_ - a_) / 2), f1((a_ + b_ - u_) / 2)
    # since-2020 totals for the merged table
    for key in ("base", "eom", "ten"):
        v[f"rob_{key}_post_usdaud"] = f"{float(v[f'rob_{key}_post_usd']) + float(v[f'rob_{key}_post_aud_added']):.0f}"
    # an equal-weighted dollar against all nine advanced-economy currencies (closer to the literature's dollar factor)
    dol9 = [mean([adv[k][t] for k in ("EUR", "JPY", "GBP", "CHF", "SEK", "CAD", "AUD", "NZD", "NOK")]) for t in range(T)]
    v["dol9_cov_removed"] = f"{100 - left([em[c] for c, _, _ in EM], [dol9]):.0f}"
    # each currency's covariance ratio, for the rupee and the rand
    for code, name, country in EM:
        v[f"ratio_{country.lower().replace(' ', '_')}"] = f"{ratio(em[code]):.2f}"
    # Joint test that all seven ratios are equal (what one factor with uneven reach implies): Wald statistic on the
    # six differences from the seventh, with the covariance of the ratios from the six-month block bootstrap.
    def chi2_sf6(x):  # survival function of chi-squared with 6 degrees of freedom (closed form for even df)
        h = x / 2
        return math.exp(-h) * (1 + h + h * h / 2)

    def solve(Amat, bvec):
        n_ = len(bvec)
        M = [row[:] + [bvec[i]] for i, row in enumerate(Amat)]
        for i in range(n_):
            piv = max(range(i, n_), key=lambda r_: abs(M[r_][i]))
            M[i], M[piv] = M[piv], M[i]
            for r_ in range(n_):
                if r_ != i:
                    f_ = M[r_][i] / M[i][i]
                    M[r_] = [a1 - f_ * a2 for a1, a2 in zip(M[r_], M[i])]
        return [M[i][n_] / M[i][i] for i in range(n_)]

    def wald(series, mj, ax, seed=20261218):
        rt = lambda s_, idx: cov([s_[t] for t in idx], [ax[t] for t in idx]) / cov([s_[t] for t in idx], [mj[t] for t in idx])
        full = list(range(T))
        r0 = [rt(s_, full) for s_ in series]
        d0 = [r0[i] - r0[-1] for i in range(len(r0) - 1)]
        rng_ = random.Random(seed)
        draws = []
        for _ in range(DRAWS):
            idx = []
            while len(idx) < T:
                st = rng_.randrange(T - BLOCK + 1)
                idx.extend(range(st, st + BLOCK))
            idx = idx[:T]
            rb = [rt(s_, idx) for s_ in series]
            draws.append([rb[i] - rb[-1] for i in range(len(rb) - 1)])
        k_ = len(d0)
        mu = [mean([d_[i] for d_ in draws]) for i in range(k_)]
        S = [[sum((d_[i] - mu[i]) * (d_[j] - mu[j]) for d_ in draws) / (len(draws) - 1) for j in range(k_)] for i in range(k_)]
        W = sum(a1 * a2 for a1, a2 in zip(d0, solve(S, d0)))
        return W, chi2_sf6(W)
    major_ep_ = [(e_ + g_) / 2 for e_, g_ in zip(eur, gbp)]
    for key, ser, mj, ax in (("avg", [em[c] for c, _, _ in EM], major, audx), ("eom", seven_e, major_e, audx_e),
                             ("noyen", [em[c] for c, _, _ in EM], major_ep_, audx_ep)):
        W, pv = wald(ser, mj, ax)
        v[f"wald_{key}"], v[f"wald_{key}_p"] = f"{W:.1f}", f"{pv:.2f}"
    # the forward test on both bases: five-year windows with the gap at or below zero, and how often a random
    # five-year stretch of six-month blocks drawn from 2006-2026 gives a gap at or below zero on either basis
    rat_e2 = lambda s_, idx: cov([s_[t] for t in idx], [audx_e[t] for t in idx]) / cov([s_[t] for t in idx], [major_e[t] for t in idx])
    egap_r = [(rat_e2(hy_e, list(range(t - WIN + 1, t + 1))) - rat_e2(asia_e, list(range(t - WIN + 1, t + 1))), m1[t]) for t in range(WIN - 1, T)]
    v["ratio_eom_roll_n_le0"] = str(sum(1 for g_, _ in egap_r if g_ <= 0))
    v["ratio_eom_roll_min"], v["ratio_eom_roll_min_end"] = f"{min(egap_r)[0]:.2f}", mname(min(egap_r)[1])
    v["ratio_eom_diff_lastw"] = f"{rat_e2(hy_e, lastl) - rat_e2(asia_e, lastl):.2f}"
    rng4 = random.Random(20261218)
    hits = 0
    for _ in range(DRAWS):
        idx = []
        while len(idx) < WIN:
            st = rng4.randrange(T - BLOCK + 1)
            idx.extend(range(st, st + BLOCK))
        idx = idx[:WIN]
        if rat(hy2, idx) - rat(asia5, idx) <= 0 or rat_e2(hy_e, idx) - rat_e2(asia_e, idx) <= 0:
            hits += 1
    v["fwd_fail_share"] = f"{100 * hits / DRAWS:.0f}"

    write_csv("chart_robustness.csv", ["version", "short", "dollar_removes_pct", "dollar_and_aud_remove_pct", "aud_adds_points",
                                        "since_2020_dollar_removes_pct", "since_2020_aud_adds_points"],
              [("Seven currencies, monthly averages (as above)", "Seven, averages") + base_row,
               ("Seven currencies, month-end rates", "Seven, month-end") + eom_row,
               ("Ten: plus renminbi, lira, rupiah", "Ten") + ten_row,
               ("Nine: the ten without the lira", "Nine, no lira") + nine_row])

    # Lead chart and the chart of explanations, written here because they include the Australian-dollar rows
    write_csv("chart_comovement.csv", ["after_removing", "short", "shared_variation_left_pct", "avg_pairwise_corr"],
              [("Nothing", "Nothing", "100", v["pair_corr"]),
               ("Dollar v euro, yen, pound", "USD", v["cov_left_dollar"], v["resid_pair_corr"]),
               ("Dollar, stress, commodities, yields", "4 factors", v["cov_left_all"], v["resid4_pair_corr"]),
               ("Dollar and Australian dollar", "USD + AUD", v["usdaud_cov_left"], v["usdaud_resid_pair"])])
    keep = {"Dollar v majors": "USD", "Financial stress": "Stress", "Commodity prices": "Comm", "US two-year yield": "Yield", "All four": "All 4"}
    write_csv("chart_models.csv", ["explanation", "r2_pct", "short"],
              [(n, r, keep[n]) for n, r, _ in mrow if n in keep]
              + [("Australian dollar v majors", v["audx_r2"], "AUD"), ("Dollar + Australian dollar", v["usdaud_r2"], "USD + AUD")])

    # Index file: both dollar baskets, January 2006 = 100
    li, lj = [100.0], [100.0]
    for t in range(T):
        li.append(li[-1] * math.exp(major[t] / 100))
        lj.append(lj[-1] * math.exp(basket[t] / 100))
    write_csv("chart_index.csv", ["month", "dollar_vs_majors", "dollar_vs_em7"],
              [(months[i], f"{li[i]:.1f}", f"{lj[i]:.1f}") for i in range(len(months))])
    v["idx_major_end"], v["idx_em_end"] = f"{li[-1]:.1f}", f"{lj[-1]:.1f}"
    v["idx_em_rise"] = f"{float(v['idx_em_end']) - 100:.1f}"
    v["idx_major_rise"] = f"{float(v['idx_major_end']) - 100:.1f}"

    write_csv("monthly_changes.csv",
              ["month", "dollar_vs_majors_pct", "dollar_vs_em7_pct", "aud_vs_majors_pct", "dollar_vs_aud_pct", "fed_afe_dollar_index_pct", "fed_em_dollar_index_pct",
               "us_2y_yield_change_pp", "us_10y_yield_change_pp", "kc_stress_change", "vix_change", "commodity_prices_pct"]
              + [f"{c}_pct" for c, _, _ in EM] + ["EXMXUS_pct"] + [f"{c}_pct" for c in ("EXUSEU", "EXJPUS", "EXUSUK", "EXSZUS", "EXSDUS", "EXCAUS", "EXUSNZ", "EXNOUS")],
              [[m1[t], f"{major[t]:.3f}", f"{basket[t]:.3f}", f"{audx[t]:.3f}", f"{adv['AUD'][t]:.3f}", f"{afe[t]:.3f}", f"{fed_em[t]:.3f}",
                f"{d2y[t]:.2f}", f"{d10y[t]:.2f}", f"{stress[t]:.4f}", f"{dvix[t]:.2f}", f"{comm[t]:.3f}"]
               + [f"{em[c][t]:.3f}" for c, _, _ in EM] + [f"{mxn[t]:.3f}"] + [f"{adv[k][t]:.3f}" for k in ("EUR", "JPY", "GBP", "CHF", "SEK", "CAD", "NZD", "NOK")] for t in range(T)])

    with open(OUT, "w") as f:
        json.dump(v, f, indent=1, sort_keys=True)
        f.write("\n")
    for k in sorted(v):
        print(f"{k:22s} {v[k]}")


if __name__ == "__main__":
    main()

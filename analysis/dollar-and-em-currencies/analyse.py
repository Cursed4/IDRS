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

# The source marks the newest month (2026-11) as preliminary, and the Federal Reserve's
# emerging-market index copy ends in 2026-10, so the sample stops at 2026-10.
START, END = "2006-01", "2026-10"

EM = [("EXBZUS", "Brazilian real", "Brazil"), ("EXSFUS", "South African rand", "South Africa"),
      ("EXKOUS", "South Korean won", "South Korea"), ("EXINUS", "Indian rupee", "India"),
      ("EXMAUS", "Malaysian ringgit", "Malaysia"), ("EXTHUS", "Thai baht", "Thailand"),
      ("EXTAUS", "Taiwan dollar", "Taiwan")]
ISO = {"Brazilian real": "BRL", "South African rand": "ZAR", "South Korean won": "KRW", "Indian rupee": "INR",
       "Malaysian ringgit": "MYR", "Thai baht": "THB", "Taiwan dollar": "TWD"}


def load(code):
    with open(os.path.join(DATA, f"raw_{code}.csv"), newline="") as f:
        return {r["date"][:7]: float(r["value"]) for r in csv.DictReader(f) if START <= r["date"][:7] <= END}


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
    assert months[0] == START and months[-1] == END and len(months) == 250, (months[0], months[-1], len(months))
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
    v["first_month"], v["last_month"] = "February 2006", "October 2026"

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
    write_csv("chart_betas.csv", ["currency", "code", "beta", "r2_pct"], [(n, ISO[n], f"{bb:.2f}", f"{rr:.0f}") for n, bb, rr in rows])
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
    write_csv("chart_models.csv", ["explanation", "r2_pct", "short"], mrow)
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
    write_csv("chart_comovement.csv", ["after_removing", "short", "shared_variation_left_pct", "avg_pairwise_corr"],
              [("Nothing", "Nothing", "100", v["pair_corr"]), ("Dollar v majors", "USD", v["cov_left_dollar"], v["resid_pair_corr"]),
               ("Stress + commodities", "S+C", v["cov_left_sc"], v["resid_sc_pair_corr"]), ("All four", "All", v["cov_left_all"], v["resid4_pair_corr"])])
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
    periods = [("2006-02", "2012-12", "2006 to 2012"), ("2013-01", "2019-12", "2013 to 2019"), ("2020-01", "2026-10", "2020 to 2026")]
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
        prow.append((label, len(idx), f"{bp:.2f}", f"{100 * r2p:.0f}", f"{raw_c:.2f}", f"{res_c:.2f}"))
        k = label[:4]
        v[f"p{k}_beta"], v[f"p{k}_r2"], v[f"p{k}_pair"], v[f"p{k}_resid_pair"], v[f"p{k}_n"] = prow[-1][2], prow[-1][3], prow[-1][4], prow[-1][5], str(len(idx))
    write_csv("chart_periods.csv", ["period", "months", "beta", "r2_pct", "pairwise_corr", "pairwise_corr_after_dollar"], prow)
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
              ["month", "dollar_vs_majors_pct", "dollar_vs_em7_pct", "us_2y_yield_change_pp", "fed_em_dollar_index_pct", "kc_stress_change", "commodity_prices_pct"] + [f"{c}_pct" for c, _, _ in EM],
              [[m1[t], f"{major[t]:.3f}", f"{basket[t]:.3f}", f"{d2y[t]:.2f}", f"{fed_em[t]:.3f}", f"{stress[t]:.4f}", f"{comm[t]:.3f}"] + [f"{em[c][t]:.3f}" for c, _, _ in EM] for t in range(T)])

    with open(OUT, "w") as f:
        json.dump(v, f, indent=1, sort_keys=True)
        f.write("\n")
    for k in sorted(v):
        print(f"{k:22s} {v[k]}")


if __name__ == "__main__":
    main()

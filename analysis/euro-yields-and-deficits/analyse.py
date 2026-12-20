#!/usr/bin/env python3
"""Analysis for "Are bond markets judging euro-area governments by their deficits?" (levels and one-year changes)

Reads the raw files written by fetch.py in docs/data/euro-yields-and-deficits/ and writes the chart and table
files there, plus content/analyses/euro-yields-and-deficits/values.json (every number the page quotes).

Definitions
  spread      a member's 10-year government bond yield (ECB convergence yield, monthly average) less Germany's,
              percentage points; a year's spread is the average of October and November (or of all months, as a check).
  debt        general government gross debt at the end of the previous year, per cent of GDP (Eurostat).
  deficit     general government net borrowing in the previous year, per cent of GDP (Eurostat B9, sign flipped);
              primary deficit = deficit less interest payable (D41PAY).
  the ten     the members whose government debt was above EUR 200bn at the end of 2025 (AMECO, Autumn 2026): France,
              Italy, Spain, Belgium, the Netherlands, Austria, Greece, Portugal, Finland, Ireland. All used the euro
              throughout 2009-2026.
  rank corr.  Spearman correlation across members (ties averaged). Partial: deficit with spread, debt held fixed.

All rounding is half-up on decimal arithmetic. Python standard library only. Run from the repository root after fetch.py.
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
# Year each member adopted the euro (ECB, "Which countries use the euro", read 20 December 2026)
EURO_SINCE = {"AT": 1999, "BE": 1999, "CY": 2008, "DE": 1999, "EE": 2011, "ES": 1999, "FI": 1999, "FR": 1999,
              "GR": 2001, "HR": 2023, "IE": 1999, "IT": 1999, "LT": 2015, "LU": 1999, "LV": 2014, "MT": 2008,
              "NL": 1999, "PT": 1999, "SI": 2007, "SK": 2009}
V = {}


def q(x, nd=2):
    d = x if isinstance(x, Decimal) else Decimal(repr(x))
    return str(d.quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))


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


def ranks(v):
    s = sorted(v)
    return [(s.index(x) + len(s) - 1 - s[::-1].index(x)) / 2 + 1 for x in v]


def spearman(xs, ys):
    return st.correlation(ranks([float(v) for v in xs]), ranks([float(v) for v in ys]))


def partial(x, y, z):
    """Spearman partial correlation of x and y holding z fixed."""
    a, b, c = spearman(x, y), spearman(x, z), spearman(y, z)
    den = (1 - b * b) * (1 - c * c)
    return (a - b * c) / math.sqrt(den) if den > 1e-12 else float("nan")


# ---------------------------------------------------------------- data
Y = defaultdict(dict)
for x in read("raw_ecb_irs.csv"):
    Y[x["country"]][x["month"]] = Decimal(x["yield"])
EDP = defaultdict(dict)
for x in read("raw_eurostat_edp.csv"):
    cc = "GR" if x["country"] == "EL" else x["country"]
    EDP[(cc, x["item"])][int(x["year"])] = Decimal(x["value"])
AM = defaultdict(dict)
for x in read("raw_ameco_forecasts.csv"):
    AM[(x["country"], x["item"])][int(x["year"])] = Decimal(x["value"])

MEMBERS = sorted(c for c in Y if c != "DE")
assert len(MEMBERS) == 19
assert max(Y["DE"]) == "2026-11"
TEN = [c for c in MEMBERS if AM[(c, "UDGG_EUR_BN")][2025] >= 200]
assert sorted(TEN) == ["AT", "BE", "ES", "FI", "FR", "GR", "IE", "IT", "NL", "PT"], TEN
assert all(EURO_SINCE[c] <= 2009 for c in TEN)
put("ten_names", "France, Italy, Spain, Belgium, the Netherlands, Austria, Greece, Portugal, Finland and Ireland")
assert AM[("DE", "UDGG_EUR_BN")][2025] >= 200      # Germany is above the line too; it is the benchmark and left out


def spread(c, ms):
    ms = [m for m in ms if m in Y[c]]          # Greece has no yield for July 2015
    return sum(Y[c][m] - Y["DE"][m] for m in ms) / len(ms)


def debt(c, yr):
    return EDP[(c, "GD")][yr]


def deficit(c, yr):
    return -EDP[(c, "B9")][yr]


def primary(c, yr):
    return -EDP[(c, "B9")][yr] - EDP[(c, "D41PAY")][yr]


def months(yr, window):
    if window == "octnov":
        return [f"{yr}-10", f"{yr}-11"]
    return [f"{yr}-{m:02d}" for m in range(1, 13) if f"{yr}-{m:02d}" <= "2026-11"]


def members_in(group, yr, window):
    return [c for c in group if EURO_SINCE[c] <= yr and all(m in Y[c] for m in months(yr, window) if m != "2015-07")
            and (yr - 1) in EDP[(c, "B9")] and (yr - 1) in EDP[(c, "D41PAY")]]


def year_stats(group, yr, window="octnov", drop=None):
    k = [c for c in members_in(group, yr, window) if c != drop]
    sp = [spread(c, months(yr, window)) for c in k]
    dt = [debt(c, yr - 1) for c in k]
    df = [deficit(c, yr - 1) for c in k]
    pr = [primary(c, yr - 1) for c in k]
    return {"n": len(k), "debt": spearman(dt, sp), "def": spearman(df, sp), "prim": spearman(pr, sp),
            "pdef": partial(df, sp, dt), "pprim": partial(pr, sp, dt)}


YEARS = list(range(2009, 2027))
H = {(g, w, yr): year_stats(grp, yr, w) for g, grp in (("ten", TEN), ("all", MEMBERS)) for w in ("octnov", "year")
     for yr in YEARS}
LOO = {yr: min(year_stats(TEN, yr, drop=c)["debt"] for c in TEN) for yr in YEARS}

# ---------------------------------------------------------------- levels: the ten, debt against deficit, each year
write("chart_yearly.csv", ["year", "members", "rank_corr_spread_debt", "rank_corr_spread_deficit",
                           "rank_corr_spread_deficit_before_interest", "lowest_debt_corr_leaving_one_member_out"],
      [(yr, H[("ten", "octnov", yr)]["n"], q(H[("ten", "octnov", yr)]["debt"], 6), q(H[("ten", "octnov", yr)]["def"], 6),
        q(H[("ten", "octnov", yr)]["prim"], 6), q(LOO[yr], 4)) for yr in YEARS])
ten = {yr: H[("ten", "octnov", yr)] for yr in YEARS}
since = [yr for yr in YEARS if yr >= 2011]
assert all(ten[yr]["debt"] > ten[yr]["def"] for yr in since)
assert all(ten[yr]["debt"] < ten[yr]["def"] for yr in (2009, 2010))
put("ten_debt_min", q(min(ten[yr]["debt"] for yr in since)))
put("ten_debt_max", q(max(ten[yr]["debt"] for yr in since)))
for yr in (2009, 2010, 2026):
    for k in ("debt", "def", "prim"):
        put(f"ten_{k}_{yr}", q(ten[yr][k]))
put("ten_def_2017_2023", (q(min(ten[yr]["def"] for yr in range(2017, 2024))) + " to " + q(max(ten[yr]["def"] for yr in range(2017, 2024)))))


# ---------------------------------------------------------------- changes: one-year change in spread against last year's deficit before interest
def pearson(xs, ys):
    return st.correlation([float(v) for v in xs], [float(v) for v in ys])


def flow(c, t, measure):
    if measure == "prim":
        return primary(c, t - 1)
    if measure == "def":
        return deficit(c, t - 1)
    return sum(primary(c, t - j) for j in (1, 2, 3)) / 3          # "prim3": three-year average before interest


def change_stats(group, t, drop=(), window="octnov", measure="prim", corr=None):
    k = [c for c in group if c not in drop and EURO_SINCE[c] <= t - 1 and all(m in Y[c] for m in months(t, window) + months(t - 1, window) if m != "2015-07")
         and (t - 1) in EDP[(c, "D41PAY")]]
    ch = [spread(c, months(t, window)) - spread(c, months(t - 1, window)) for c in k]
    s0 = [spread(c, months(t - 1, window)) for c in k]
    pr = [flow(c, t, measure) for c in k]
    dt = [debt(c, t - 1) for c in k]
    f = corr or spearman
    if corr is None:
        pp = partial(pr, ch, s0)
    else:
        a_, b_, c_ = pearson(pr, ch), pearson(pr, s0), pearson(ch, s0)
        pp = (a_ - b_ * c_) / math.sqrt((1 - b_ * b_) * (1 - c_ * c_))
    return {"n": len(k), "prim": f(pr, ch), "debt": f(dt, ch), "pprim": pp}


CY = list(range(2011, 2027))
C = {t: change_stats(TEN, t) for t in CY}
write("chart_changes.csv", ["year", "members", "rank_corr_change_with_deficit_before_interest", "rank_corr_change_with_debt",
                            "partial_with_deficit_before_interest_given_starting_spread"],
      [(t, C[t]["n"], q(C[t]["prim"], 6), q(C[t]["debt"], 4), q(C[t]["pprim"], 4)) for t in CY])
recent = [t for t in CY if t >= 2019]
early = [t for t in CY if t <= 2018]
assert all(C[t]["prim"] > 0 for t in recent)
put("chg_recent_min", q(min(C[t]["prim"] for t in recent)))
put("chg_recent_max", q(max(C[t]["prim"] for t in recent)))
put("chg_early_pos", str(sum(1 for t in early if C[t]["prim"] > 0)))
put("chg_early_nonpos", str(sum(1 for t in early if C[t]["prim"] <= 0)))
put("chg_2026", q(C[2026]["prim"]))
put("chg_recent_n", str(len(recent)))
put("chg_early_n", str(len(early)))
put("chg_recent_partial_min", q(min(C[t]["pprim"] for t in recent)))
put("chg_recent_partial_max", q(max(C[t]["pprim"] for t in recent)))
assert all(C[t]["pprim"] > 0 for t in recent)
# the long change: October-November 2019 to October-November 2026
AUT = ["2026-10", "2026-11"]
W19 = ["2019-10", "2019-11"]
lch = [spread(c, AUT) - spread(c, W19) for c in TEN]
put("long_prim", q(spearman([primary(c, 2025) for c in TEN], lch)))
put("long_debt", q(spearman([debt(c, 2025) for c in TEN], lch)))
put("long_def", q(spearman([deficit(c, 2025) for c in TEN], lch)))
nofr = [c for c in TEN if c != "FR"]
put("long_prim_nofr", q(spearman([primary(c, 2025) for c in nofr], [spread(c, AUT) - spread(c, W19) for c in nofr])))
put("long_partial", q(partial([primary(c, 2025) for c in TEN], lch, [spread(c, W19) for c in TEN])))
NF = {t: change_stats(TEN, t, drop=("FR",)) for t in CY}
put("nofr_2023_2026", ", ".join(q(NF[t]["prim"]).replace("-", "−") for t in (2023, 2024, 2025, 2026)))
put("chg_debt_2026", q(C[2026]["debt"]))
put("partial_early_pos", str(sum(1 for t in early if C[t]["pprim"] > 0)))
put("partial_early_nonpos", str(sum(1 for t in early if C[t]["pprim"] <= 0)))
put("partial_2026", q(C[2026]["pprim"]))
# relabelling: which member carries which deficit record, the same assignment in every year (all 10! assignments)
import itertools
import random


def rank_vec(v):
    return ranks([float(x) for x in v])


YRS_ALL = CY
RK = {t: (rank_vec([spread(c, months(t, "octnov")) - spread(c, months(t - 1, "octnov")) for c in TEN]),
          rank_vec([primary(c, t - 1) for c in TEN])) for t in YRS_ALL}
MEANR = 5.5


def pos(t, perm):
    a_, b_ = RK[t]
    return sum((a_[i] - MEANR) * (b_[perm[i]] - MEANR) for i in range(10)) > 1e-9


hits = total = 0
for perm in itertools.permutations(range(10)):
    total += 1
    if all(pos(t, perm) for t in recent):
        hits += 1
put("perm_p", q(Decimal(hits) / total * 100, 1))
put("perm_n", f"{total:,}")
rng = random.Random(20261220)
anyrun = 0
D = 20000
for _ in range(D):
    perm = list(range(10))
    rng.shuffle(perm)
    run = best = 0
    for t in YRS_ALL:
        run = run + 1 if pos(t, perm) else 0
        best = max(best, run)
    anyrun += best >= 8
put("perm_any", q(Decimal(anyrun) / D * 100, 1))


# pooled fits: change in spread on the starting spread and last year's deficit before interest, year constants
def pooled(years, members, extra=None, country_fe=False):
    rows_ = []
    for t in years:
        for c in members:
            x = [float(spread(c, months(t - 1, "octnov"))), float(primary(c, t - 1))]
            if extra == "debt":
                x.append(float(debt(c, t - 1)))
            rows_.append((t, c, float(spread(c, months(t, "octnov")) - spread(c, months(t - 1, "octnov"))), x))
    groups = [lambda r_: r_[0]] + ([lambda r_: r_[1]] if country_fe else [])
    Yv = [r_[2] for r_ in rows_]
    Xv = [list(r_[3]) for r_ in rows_]
    for _ in range(50 if country_fe else 1):           # alternating projections removes both sets of constants
        for g in groups:
            by = defaultdict(list)
            for i, r_ in enumerate(rows_):
                by[g(r_)].append(i)
            for idx in by.values():
                my = sum(Yv[i] for i in idx) / len(idx)
                for i in idx:
                    Yv[i] -= my
                for j in range(len(Xv[0])):
                    mx = sum(Xv[i][j] for i in idx) / len(idx)
                    for i in idx:
                        Xv[i][j] -= mx
    k = len(Xv[0])
    XtX = [[sum(Xv[i][a_] * Xv[i][b_] for i in range(len(Yv))) for b_ in range(k)] for a_ in range(k)]
    XtY = [sum(Xv[i][a_] * Yv[i] for i in range(len(Yv))) for a_ in range(k)]
    A = [row[:] + [XtY[i]] for i, row in enumerate(XtX)]
    for i in range(k):
        pv = A[i][i]
        A[i] = [v / pv for v in A[i]]
        for j in range(k):
            if j != i:
                f = A[j][i]
                A[j] = [x - f * y for x, y in zip(A[j], A[i])]
    return A[1][-1] * 100            # basis points of spread per point of GDP of deficit before interest


put("pool_recent", q(pooled(recent, TEN), 1))
put("pool_early", q(pooled(early, TEN), 1))
put("pool_recent_nofr", q(pooled(recent, nofr), 1))
put("pool_recent_debt", q(pooled(recent, TEN, extra="debt"), 1))
put("pool_recent_fe", q(pooled(recent, TEN, country_fe=True), 1))
for a_, b_ in ((2011, 2014), (2015, 2018), (2019, 2022), (2023, 2026)):
    put(f"pool_{a_}_{b_}", q(pooled(list(range(a_, b_ + 1)), TEN), 1))
rngb = random.Random(7)
br, be, bd = [], [], []
for _ in range(2000):
    smp = [TEN[rngb.randrange(10)] for _ in range(10)]
    try:
        r1, r0 = pooled(recent, smp), pooled(early, smp)
    except ZeroDivisionError:
        continue
    br.append(r1); be.append(r0); bd.append(r1 - r0)
br.sort(); be.sort()
lo, hi = int(0.025 * len(br)), int(0.975 * len(br)) - 1
put("pool_lo", q(br[lo], 1)); put("pool_hi", q(br[hi], 1))
put("pool_early_lo", q(be[lo], 0)); put("pool_early_hi", q(be[hi], 0))
put("pool_diff_nonpos", q(Decimal(sum(1 for d in bd if d <= 0)) / len(bd) * 100, 0))
# market terms: France against Italy
gapfi = primary("FR", 2025) - primary("IT", 2025)
put("fr_it_prim_gap", q(gapfi, 1))
put("fr_it_bp", q(Decimal(q(gapfi, 1)) * Decimal(V["pool_recent"]), 0))
chg26 = {c: spread(c, months(2026, "octnov")) - spread(c, months(2025, "octnov")) for c in ("FR", "IT")}
put("fr_it_2026", q((chg26["FR"] - chg26["IT"]) * 100, 0))
# the long change against the 2018 deficit before interest (known at the start)
put("long_prim_2018", q(spearman([primary(c, 2018) for c in TEN], lch)))


# each member's sensitivity to market-wide moves (beta), 2011-2026, and the partial holding it fixed as well
avgchg = {t: sum(spread(c, months(t, "octnov")) - spread(c, months(t - 1, "octnov")) for c in TEN) / 10 for t in CY}
BETA = {}
for c in TEN:
    xs = [float(avgchg[t]) for t in CY]
    ys = [float(spread(c, months(t, "octnov")) - spread(c, months(t - 1, "octnov"))) for t in CY]
    mx, my = st.mean(xs), st.mean(ys)
    BETA[c] = sum((a_ - mx) * (b_ - my) for a_, b_ in zip(xs, ys)) / sum((a_ - mx) ** 2 for a_ in xs)


def partial2(x, y, z1, z2):
    """Rank partial correlation of x and y holding z1 and z2 fixed (residuals of ranks on the two controls)."""
    rx, ry, r1, r2 = ranks([float(v) for v in x]), ranks([float(v) for v in y]), ranks([float(v) for v in z1]), ranks([float(v) for v in z2])

    def resid(v):
        n = len(v)
        M = [[1.0, r1[i], r2[i]] for i in range(n)]
        XtX = [[sum(M[i][a_] * M[i][b_] for i in range(n)) for b_ in range(3)] for a_ in range(3)]
        XtY = [sum(M[i][a_] * v[i] for i in range(n)) for a_ in range(3)]
        A = [row[:] + [XtY[i]] for i, row in enumerate(XtX)]
        for i in range(3):
            pv = A[i][i]
            A[i] = [w / pv for w in A[i]]
            for j in range(3):
                if j != i:
                    f = A[j][i]
                    A[j] = [p_ - f * q_ for p_, q_ in zip(A[j], A[i])]
        b = [A[i][-1] for i in range(3)]
        return [v[i] - sum(b[j] * M[i][j] for j in range(3)) for i in range(n)]
    return st.correlation(resid(rx), resid(ry))


P2 = {}   # not used on the page since v8: in ranks, beta x the year's mean change is a fixed ordering by beta
# proper adjustment: subtract each member's beta x the ten's mean change from its change, then rank against deficits
ADJ, ADJP = {}, {}
for t in CY:
    adj = [float(spread(c, months(t, "octnov")) - spread(c, months(t - 1, "octnov"))) - BETA[c] * float(avgchg[t]) for c in TEN]
    pr = [primary(c, t - 1) for c in TEN]
    ADJ[t] = spearman(pr, adj)
    ADJP[t] = partial(pr, adj, [spread(c, months(t - 1, "octnov")) for c in TEN])
put("adj_recent_pos", str(sum(1 for t in recent if ADJ[t] > 0)))
put("adjp_recent_pos", str(sum(1 for t in recent if ADJP[t] > 0)))
put("adj_early_pos", str(sum(1 for t in early if ADJ[t] > 0)))
# the test: both the plain and the starting-spread partial above zero
both = {t: C[t]["prim"] > 0 and C[t]["pprim"] > 0 for t in CY}
assert all(both[t] for t in recent)
put("both_early_pos", str(sum(1 for t in early if both[t])))
put("both_early_fail", str(sum(1 for t in early if not both[t])))
# within-bloc relabelling: deficit records reassigned only within the south (ES, GR, IE, IT, PT) and the rest
SOUTH = ["ES", "GR", "IE", "IT", "PT"]
si = [TEN.index(c) for c in SOUTH]
ni = [i for i in range(10) if i not in si]
wb = wt = 0
for p1 in itertools.permutations(si):
    for p2 in itertools.permutations(ni):
        perm = list(range(10))
        for a_, b_ in zip(si, p1):
            perm[a_] = b_
        for a_, b_ in zip(ni, p2):
            perm[a_] = b_
        wt += 1
        wb += all(pos(t, perm) for t in recent)
put("perm_bloc", q(Decimal(wb) / wt * 100, 1))
put("perm_bloc_n", f"{wt:,}")


def pooled_fe_nostart(years, members):
    rows_ = [(t, c, float(spread(c, months(t, "octnov")) - spread(c, months(t - 1, "octnov"))), float(primary(c, t - 1)))
             for t in years for c in members]
    Yv = [r_[2] for r_ in rows_]
    Xv = [r_[3] for r_ in rows_]
    for _ in range(50):
        for g in (0, 1):
            by = defaultdict(list)
            for i, r_ in enumerate(rows_):
                by[r_[g]].append(i)
            for idx in by.values():
                my = sum(Yv[i] for i in idx) / len(idx)
                mx = sum(Xv[i] for i in idx) / len(idx)
                for i in idx:
                    Yv[i] -= my
                    Xv[i] -= mx
    return sum(x * y for x, y in zip(Xv, Yv)) / sum(x * x for x in Xv) * 100


put("pool_fe_nostart", q(pooled_fe_nostart(recent, TEN), 1))


def within_r2(years, members, with_start):
    rows_ = [(t, float(spread(c, months(t, "octnov")) - spread(c, months(t - 1, "octnov"))), float(primary(c, t - 1)),
              float(spread(c, months(t - 1, "octnov")))) for t in years for c in members]
    by = defaultdict(list)
    for r_ in rows_:
        by[r_[0]].append(r_)
    dm = []
    for rs in by.values():
        m = [st.mean(r_[i] for r_ in rs) for i in (1, 2, 3)]
        dm += [(r_[1] - m[0], r_[2] - m[1], r_[3] - m[2]) for r_ in rs]
    tss = sum(y * y for y, _, _ in dm)
    if not with_start:
        b = sum(x * y for y, x, _ in dm) / sum(x * x for _, x, _ in dm)
        rss = sum((y - b * x) ** 2 for y, x, _ in dm)
    else:
        sxx = sum(x * x for _, x, _ in dm); szz = sum(z * z for _, _, z in dm); sxz = sum(x * z for _, x, z in dm)
        sxy = sum(x * y for y, x, _ in dm); szy = sum(z * y for y, _, z in dm)
        det = sxx * szz - sxz * sxz
        bx = (szz * sxy - sxz * szy) / det; bz = (sxx * szy - sxz * sxy) / det
        rss = sum((y - bx * x - bz * z) ** 2 for y, x, z in dm)
    return 1 - rss / tss


put("r2_def", q(within_r2(recent, TEN, False) * 100, 0))
put("r2_both", q(within_r2(recent, TEN, True) * 100, 0))


def within_r2_start(years, members):
    rows_ = [(t, float(spread(c, months(t, "octnov")) - spread(c, months(t - 1, "octnov"))), float(spread(c, months(t - 1, "octnov"))))
             for t in years for c in members]
    by = defaultdict(list)
    for r_ in rows_:
        by[r_[0]].append(r_)
    dm = []
    for rs in by.values():
        m = [st.mean(r_[i] for r_ in rs) for i in (1, 2)]
        dm += [(r_[1] - m[0], r_[2] - m[1]) for r_ in rs]
    b = sum(x * y for y, x in dm) / sum(x * x for _, x in dm)
    return 1 - sum((y - b * x) ** 2 for y, x in dm) / sum(y * y for y, _ in dm)


put("r2_start", q(within_r2_start(recent, TEN) * 100, 0))
put("pool_2023_bp", q(Decimal(V["fr_it_prim_gap"]) * Decimal(V["pool_2023_2026"]), 0))
put("fr_it_dec25_bp", q((Y["FR"]["2025-12"] - Y["IT"]["2025-12"]) * 100, 1))
put("fr_be_gap", q(spread("FR", AUT) - spread("BE", AUT)))
write("chart_changes.csv", ["year", "members", "rank_corr_change_with_deficit_before_interest", "rank_corr_change_with_debt",
                            "partial_with_deficit_before_interest_given_starting_spread",
                            "rank_corr_after_subtracting_beta_times_mean_change"],
      [(t, C[t]["n"], q(C[t]["prim"], 6), q(C[t]["debt"], 4), q(C[t]["pprim"], 6), q(ADJ[t], 4)) for t in CY])


# ---------------------------------------------------------------- robustness: counts across versions
def sizes(cut):
    return [c for c in MEMBERS if AM[(c, "UDGG_EUR_BN")][2025] >= cut]


def levels_count(group, window="octnov", avg5=False, drop=()):
    n = 0
    for yr in since:
        k = [c for c in members_in(group, yr, window) if c not in drop]
        if avg5:
            k = [c for c in k if all((yr - j) in EDP[(c, "B9")] for j in range(1, 4))]
        sp = [spread(c, months(yr, window)) for c in k]
        dt = [debt(c, yr - 1) for c in k]
        df = [(sum(deficit(c, yr - j) for j in range(1, 4)) / 3) if avg5 else deficit(c, yr - 1) for c in k]
        n += spearman(dt, sp) > spearman(df, sp)
    return n


def changes_count(group, window="octnov", drop=(), measure="prim", corr=None, key="prim"):
    return sum(1 for t in recent if change_stats(group, t, drop, window, measure, corr)[key] > 0)


def levels_count_pearson(group):
    n = 0
    for yr in since:
        k = members_in(group, yr, "octnov")
        sp = [spread(c, months(yr, "octnov")) for c in k]
        n += pearson([debt(c, yr - 1) for c in k], sp) > pearson([deficit(c, yr - 1) for c in k], sp)
    return n


assert len(sizes(50)) == 12 and len(sizes(250)) == 8 and len(sizes(300)) == 7
VERS = [("Main: the ten, Oct–Nov", levels_count(TEN), changes_count(TEN), changes_count(TEN, key="pprim")),
        ("Whole-year averages", levels_count(TEN, "year"), changes_count(TEN, "year"), changes_count(TEN, "year", key="pprim")),
        ("Three-year average deficits", levels_count(TEN, avg5=True), changes_count(TEN, measure="prim3"), changes_count(TEN, measure="prim3", key="pprim")),
        ("Headline deficit, not before interest", levels_count(TEN), changes_count(TEN, measure="def"), changes_count(TEN, measure="def", key="pprim")),
        ("Pearson, not rank, correlation", levels_count_pearson(TEN), changes_count(TEN, corr=pearson), changes_count(TEN, corr=pearson, key="pprim")),
        ("Without France", levels_count(TEN, drop=("FR",)), changes_count(TEN, drop=("FR",)), changes_count(TEN, drop=("FR",), key="pprim")),
        ("Without France and Greece", levels_count(TEN, drop=("FR", "GR")), changes_count(TEN, drop=("FR", "GR")), changes_count(TEN, drop=("FR", "GR"), key="pprim")),
        ("Twelve, debt above €50bn", levels_count(sizes(50)), changes_count(sizes(50)), changes_count(sizes(50), key="pprim")),
        ("Eight, debt above €250bn", levels_count(sizes(250)), changes_count(sizes(250)), changes_count(sizes(250), key="pprim")),
        ("Seven, debt above €300bn", levels_count(sizes(300)), changes_count(sizes(300)), changes_count(sizes(300), key="pprim")),
        ("All members of the time", levels_count(MEMBERS), changes_count(MEMBERS), changes_count(MEMBERS, key="pprim"))]
rt = ["| Version | Levels (of\u00a016) | Changes (of\u00a08) | Starting spread held (of\u00a08) |", "|---|---:|---:|---:|"]
rcsv = []
for lab, lv, cg, cp in VERS:
    lvs = f"{lv} (same)" if lab.startswith("Headline") else str(lv)
    rt.append(f"| {lab} | {lvs} | {cg} | {cp} |")
    rcsv.append((lab, lvs, cg, cp))
loo_l = [levels_count(TEN, drop=(c,)) for c in TEN]
loo_c = [changes_count(TEN, drop=(c,)) for c in TEN]
loo_p = [changes_count(TEN, drop=(c,), key="pprim") for c in TEN]
rt.append(f"| One member left out (lowest to highest) | {min(loo_l)} to {max(loo_l)} | {min(loo_c)} to {max(loo_c)} | {min(loo_p)} to {max(loo_p)} |")
rcsv.append(("One member left out (lowest-highest)", f"{min(loo_l)}-{max(loo_l)}", f"{min(loo_c)}-{max(loo_c)}", f"{min(loo_p)}-{max(loo_p)}"))
R = {r_[0]: r_[1:] for r_ in rcsv}
put("table_robust", "\n".join(rt))
write("table_robustness.csv", ["version", "years_2011_2026_debt_ranks_levels_ahead_of_deficit",
                               "years_2019_2026_change_ranks_positively_with_deficit_measure",
                               "years_2019_2026_partial_holding_starting_spread_positive"], rcsv)
put("rob_all_levels", R["All members of the time"][0])
put("rob_all_changes", str(R["All members of the time"][1]))
put("rob_head_changes", str(R["Headline deficit, not before interest"][1]))
put("rob_nofrgr_changes", str(R["Without France and Greece"][1]))
put("rob_nofr_changes", str(R["Without France"][1]))
put("loo_c_min", str(min(loo_c)))
yearly_all = []
for g in ("ten", "all"):
    for w in ("octnov", "year"):
        for yr in YEARS:
            h = H[(g, w, yr)]
            yearly_all.append((g, w, yr, h["n"], q(h["debt"], 4), q(h["def"], 4), q(h["prim"], 4), q(h["pdef"], 4)))
write("table_yearly_all_versions.csv", ["members", "months", "year", "n", "rank_corr_debt", "rank_corr_deficit",
                                        "rank_corr_deficit_before_interest", "partial_deficit_given_debt"], yearly_all)
alls = [H[("all", "octnov", yr)] for yr in since]
put("all_def_ahead", str(sum(1 for h in alls if h["def"] > h["debt"])))

# ---------------------------------------------------------------- the ten in autumn 2026, sorted by debt
rows = []
for c in TEN:
    rows.append((c, q(debt(c, 2025), 1), q(primary(c, 2025), 1), q(spread(c, AUT)), q(spread(c, AUT) - spread(c, W19))))
rows.sort(key=lambda r: -Decimal(r[1]))
rank_sp = {r[0]: i + 1 for i, r in enumerate(sorted(rows, key=lambda r: -Decimal(r[3])))}
rank_dt = {r[0]: i + 1 for i, r in enumerate(rows)}
tbl = ["| Member | Debt, % of GDP | Deficit before interest, % of GDP | Spread, points | Change since 2019, points |", "|---|---:|---:|---:|---:|"]
for r in rows:
    chs = "0.00" if Decimal(r[4]) == 0 else ('+' if Decimal(r[4]) > 0 else '') + r[4].replace('-', '−')
    tbl.append(f"| {NAMES[r[0]]} | {r[1]} | {r[2].replace('-', '−')} | {r[3]} | {chs} |")
put("table_ten", "\n".join(tbl))
write("table_ten.csv", ["country", "debt_2025", "deficit_before_interest_2025", "deficit_2025", "spread_2019", "spread_autumn_2026",
                        "change_since_2019", "rank_by_debt", "rank_by_spread"],
      [(NAMES[r[0]], r[1], r[2], q(deficit(r[0], 2025), 1), q(spread(r[0], W19)), r[3], "0.00" if Decimal(r[4]) == 0 else r[4], rank_dt[r[0]], rank_sp[r[0]]) for r in rows])
assert rank_sp["FR"] == 1 and rank_dt["FR"] == 3 and rank_dt["GR"] == 1 and rank_sp["GR"] == 4 and rank_sp["IT"] == 2
off = {c: rank_sp[c] - rank_dt[c] for c in TEN}
assert max(abs(v) for c, v in off.items() if c not in ("FR", "GR")) <= 1, off
put("n_within_one", "eight")
assert sum(1 for c in TEN if abs(off[c]) <= 1) == 8
rose = [r[0] for r in rows if Decimal(r[4]) > 0]
put("n_rose", str(len(rose)))
for r in rows:
    c = r[0]
    put(f"{c}_debt", r[1])
    put(f"{c}_prim", r[2].replace("-", "−"))
    put(f"{c}_prim_abs", q(abs(Decimal(r[2])), 1))
    put(f"{c}_s26", r[3])
    put(f"{c}_chg", ("+" if Decimal(r[4]) > 0 else "") + r[4].replace("-", "−"))
    put(f"{c}_def", q(deficit(c, 2025), 1).replace("-", "−"))
# France against Italy, monthly, from 2007
fr_it = [m for m in sorted(Y["FR"]) if Y["FR"][m] > Y["IT"][m]]
assert fr_it[0] == "2025-12" and all(m >= "2025-12" for m in fr_it)
put("fr_above_it_n", "seven")
assert len(fr_it) == 7
assert all(m in fr_it for m in ("2026-08", "2026-09", "2026-10", "2026-11"))
put("FR_IT_nov", q(Y["FR"]["2026-11"] - Y["IT"]["2026-11"]))

with open(os.path.join(OUT, "values.json"), "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
print(json.dumps({k: v for k, v in V.items() if not k.startswith("table")}, indent=0, ensure_ascii=False))

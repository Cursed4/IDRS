#!/usr/bin/env python3
"""Is the world really trading less, or only trading fewer goods?  (draft v7, 18 December 2026)

Reads docs/data/world-trade/raw_wdi_countries.csv and raw_wdi_world.csv (written by fetch.py) and
writes the derived CSVs next to them, plus content/analyses/world-trade/values.json.
Python standard library only. Run from the repository root:

    python analysis/world-trade/analyse.py

Definitions
- Trade = exports + imports of goods and services (national accounts), % of GDP, current US$.
- Goods = merchandise exports + imports (WTO, customs basis); services = service exports + imports
  (balance of payments). They come from different sources and need not add up to trade.
- World figures are ratios of the World Bank's own world totals (code WLD).
- The other economies = the world less China. Their goods trade with China is approximated by China's own
  goods exports plus imports (each of China's flows is some other economy's flow with China); their goods
  trade with each other = world goods less twice China's goods. All three over world GDP less China's.
- Volume = the same national-accounts trade and GDP at constant 2015 US$.
- Windows: averages of 2006-08 and 2022-24; the latest year is given beside them.
- China's normal level: each year, a least-squares line of log(trade/GDP) on log(population) and
  log(GDP per head) across every other economy with GDP of at least $100bn (current US$) and the data;
  the normal level is the line's value at China's population and GDP per head. Checks: $50bn and $250bn
  floors, and every economy with a squared log-population term added.
"""
import csv
import json
import math
import os

SLUG = "world-trade"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")

START, END, LATEST = 2000, 2024, 2025
WA, WB = (2006, 2007, 2008), (2022, 2023, 2024)
GDP, POP = "NY.GDP.MKTP.CD", "SP.POP.TOTL"
TRADE = ["NE.EXP.GNFS.CD", "NE.IMP.GNFS.CD"]
GOODS = ["TX.VAL.MRCH.CD.WT", "TM.VAL.MRCH.CD.WT"]
SERV = ["BX.GSR.NFSV.CD", "BM.GSR.NFSV.CD"]
KDT = ["NE.EXP.GNFS.KD", "NE.IMP.GNFS.KD"]
KGDP = "NY.GDP.MKTP.KD"
QTY = ["TX.QTY.MRCH.XD.WD", "TM.QTY.MRCH.XD.WD"]

V = {}


def r1(x, d=1):
    """Round half away from zero, as the page prints it."""
    q = 10 ** d
    return math.floor(abs(x) * q + 0.5) / q * (1 if x >= 0 else -1)


def put(key, value, dec=1):
    """Store a value for the text, rounded as it will be printed."""
    if isinstance(value, float):
        value = r1(value, dec)
        V[key] = f"{value:,.{dec}f}"
    else:
        V[key] = value
    return value


def mean(f, ys):
    return sum(f(y) for y in ys) / len(ys)


# ---------- load ----------
rows = list(csv.DictReader(open(os.path.join(DATA, "raw_wdi_countries.csv"))))
X, NAME = {}, {}
META = ("iso3", "economy", "region", "income_group", "year")
for r in rows:
    NAME[r["iso3"]] = r["economy"]
    for s, v in r.items():
        # a zero is a gap, not a value: the API gives Venezuela's exports and imports as 0 for 1991-2011
        if s not in META and v and float(v) != 0:
            X[(r["iso3"], int(r["year"]), s)] = float(v)
ECON = sorted(NAME)
WLD = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_wdi_world.csv"))):
    for k, v in r.items():
        if k != "year" and v:
            WLD[(int(r["year"]), k)] = float(v)


def w(y, s):
    return WLD[(y, s)]


def cn(y, s):
    return X[("CHN", y, s)]


# ---------- the world, China and the other economies, by year ----------
def world_trade(y):      return 100 * sum(w(y, s) for s in TRADE) / w(y, GDP)
def world_vol(y):        return 100 * sum(w(y, s) for s in KDT) / w(y, KGDP)
def world_goods(y):      return 100 * sum(w(y, s) for s in GOODS) / w(y, GDP)
def world_serv(y):       return 100 * sum(w(y, s) for s in SERV) / w(y, GDP)
def china_trade(y):      return 100 * sum(cn(y, s) for s in TRADE) / cn(y, GDP)
def china_goods(y):      return 100 * sum(cn(y, s) for s in GOODS) / cn(y, GDP)
def china_share(y):      return 100 * cn(y, GDP) / w(y, GDP)
def others_gdp(y):       return w(y, GDP) - cn(y, GDP)
def others_goods(y):     return 100 * sum(w(y, s) - cn(y, s) for s in GOODS) / others_gdp(y)
def others_with_cn(y):   return 100 * sum(cn(y, s) for s in GOODS) / others_gdp(y)
def others_each(y):      return 100 * (sum(w(y, s) for s in GOODS) - 2 * sum(cn(y, s) for s in GOODS)) / others_gdp(y)
def china_ex(y):         return 100 * cn(y, "NE.EXP.GNFS.CD") / cn(y, GDP)
def china_im(y):         return 100 * cn(y, "NE.IMP.GNFS.CD") / cn(y, GDP)


for y in range(START, LATEST + 1):
    assert abs(others_goods(y) - others_with_cn(y) - others_each(y)) < 1e-9


# the economies that publish constant-price trade: GDP, exports and imports at 2015 prices and in current
# dollars in every year 2000-2024 (China publishes no constant-price trade in the WDI, so it is not among them)
def has(c, series, years):
    return all((c, y, s) in X for s in series for y in years)


VPANEL = [c for c in ECON if has(c, KDT + [KGDP] + TRADE + [GDP], range(START, END + 1))]
assert "CHN" not in VPANEL and "USA" in VPANEL


def measured_vol(y):
    return 100 * sum(X[(c, y, s)] for c in VPANEL for s in KDT) / sum(X[(c, y, KGDP)] for c in VPANEL)


put("n_vpanel", len(VPANEL), 0)
put("m_kwt_b", mean(lambda y: 100 * sum(X[(c, y, KGDP)] for c in VPANEL) / w(y, KGDP), WB), 0)

# ---------- the windows table ----------
SERIES = [  # key, label, function, latest year shown
    (None, "World", None),
    ("w_val", "Trade, value", world_trade),
    ("w_vol", "Trade, volume", world_vol),
    ("wg", "Goods", world_goods),
    ("ws", "Services", world_serv),
    (None, "China", None),
    ("cn", "Trade", china_trade),
    ("cn_sh", "Share of world GDP", china_share),
    (None, "Other economies, goods", None),
    ("og", "All partners", others_goods),
    ("oc", "With China", others_with_cn),
    ("oe", "With each other", others_each),
    (None, f"{len(VPANEL)} measured economies", None),
    ("mv", "Trade, volume", measured_vol),
]
table = ["| % of GDP | 2006–08 | 2022–24 | 2024 |", "|---|---:|---:|---:|"]
TROWS = []
for k, lab, f in SERIES:
    if k is None:
        table.append(f"| **{lab}** | | | |")
        group = lab
        continue
    a, b, z = put(f"{k}_a", mean(f, WA)), put(f"{k}_b", mean(f, WB)), put(f"{k}_2024", f(END))
    put(f"{k}_2008", f(2008))
    put(f"{k}_d", r1(b - a))
    table.append(f"| {lab} | {V[k + '_a']} | {V[k + '_b']} | {V[k + '_2024']} |")
    TROWS.append([f"{group}: {lab}", f"{mean(f, WA):.3f}", f"{mean(f, WB):.3f}", f"{f(END):.3f}"])
V["table_windows"] = "\n".join(table)
# change in the world's goods and services shares, from the rounded figures shown
put("wg_fall", r1(r1(mean(world_goods, WA)) - r1(mean(world_goods, WB))))
put("ws_rise", r1(r1(mean(world_serv, WB)) - r1(mean(world_serv, WA))))
# China's share of world output: how many times larger, from the rounded figures shown
put("cn_sh_x", r1(r1(mean(china_share, WB)) / r1(mean(china_share, WA))))

# ---------- the world's goods share since 2015 ----------
S15 = range(2015, LATEST + 1)
for k, f in (("wg", world_goods), ("cn", china_trade)):
    lo = min(S15, key=f)
    hi = max(S15, key=f)
    put(f"{k}15_lo", f(lo)); put(f"{k}15_lo_year", lo, 0)
    put(f"{k}15_hi", f(hi)); put(f"{k}15_hi_year", hi, 0)
    put(f"{k}_2015", f(2015)); put(f"{k}_2025", f(LATEST)); put(f"{k}_2014", f(2014))
put("wg15_avg", mean(world_goods, S15))
put("wg_2025", world_goods(LATEST))
# the 2008-to-2015 fall, from the rounded figures shown
put("wg_0815_fall", r1(r1(world_goods(2008)) - r1(world_goods(2015))))
# 2025 goods data are as complete as 2024's (economies with both goods series), so 2025 is used for goods
n_g = lambda y: sum(1 for c in ECON if all((c, y, s) in X for s in GOODS))
assert n_g(LATEST) >= n_g(END) - 1, (n_g(LATEST), n_g(END))
put("n_goods_2025", n_g(LATEST), 0)
# the national-accounts trade data for 2025 are incomplete (no United States, no Japan)
assert ("USA", LATEST, "NE.EXP.GNFS.CD") not in X and ("CHN", LATEST, "NE.EXP.GNFS.CD") in X

# the other economies: trade with China since 2014, trade with each other since 2015
S14 = range(2014, LATEST + 1)
put("oc14_lo", min(others_with_cn(y) for y in S14)); put("oc14_hi", max(others_with_cn(y) for y in S14))
put("oc_2000", others_with_cn(2000)); put("oc_2025", others_with_cn(LATEST)); put("oc_2014", others_with_cn(2014))
put("oe_2011_13", mean(others_each, (2011, 2012, 2013)))
put("oe15_avg", mean(others_each, S15))
put("oe_2025", others_each(LATEST))
# the step in 2015: value of world trade relative to its volume (2015 = 100 by construction of the volume series)
relp = lambda y: 100 * world_trade(y) / world_vol(y)
put("relp_2014", relp(2014), 0); put("relp_2015", relp(2015), 0)
put("oe_2014", others_each(2014)); put("oe_2015", others_each(2015)); put("oe_2016", others_each(2016))

# ---------- other windows, as a check ----------
for tag, ys in (("0507", (2005, 2006, 2007)), ("1113", (2011, 2012, 2013)), ("2324", (2023, 2024))):
    put(f"og_{tag}", mean(others_goods, ys))
    put(f"wg_{tag}", mean(world_goods, ys))
    put(f"w_val_{tag}", mean(world_trade, ys))
# within how many points of the 2006-08 average the others' goods share sits on each later window and in 2024
gaps = [abs(r1(mean(others_goods, ys)) - r1(mean(others_goods, WA))) for ys in ((2005, 2006, 2007), (2011, 2012, 2013), WB, (2023, 2024), (END,))]
put("og_maxgap", max(gaps))

# ---------- China's normal level for its population and income ----------
def ols(ys, xs):
    """Least squares with a constant; returns coefficients and the residual standard deviation."""
    n, k = len(ys), len(xs[0]) + 1
    A = [[1.0] + list(x) for x in xs]
    M = [[sum(A[i][p] * A[i][q] for i in range(n)) for q in range(k)] for p in range(k)]
    v = [sum(A[i][p] * ys[i] for i in range(n)) for p in range(k)]
    for p in range(k):
        for q in range(p + 1, k):
            f = M[q][p] / M[p][p]
            for c in range(k):
                M[q][c] -= f * M[p][c]
            v[q] -= f * v[p]
    b = [0.0] * k
    for p in reversed(range(k)):
        b[p] = (v[p] - sum(M[p][c] * b[c] for c in range(p + 1, k))) / M[p][p]
    res = [ys[i] - sum(b[p] * A[i][p] for p in range(k)) for i in range(n)]
    return b, math.sqrt(sum(e * e for e in res) / (n - k)), res


def inverse(M):
    """Inverse of a small square matrix (Gauss-Jordan)."""
    k = len(M)
    A = [list(row) + [1.0 if i == j else 0.0 for j in range(k)] for i, row in enumerate(M)]
    for p in range(k):
        piv = max(range(p, k), key=lambda r: abs(A[r][p]))
        A[p], A[piv] = A[piv], A[p]
        d = A[p][p]
        A[p] = [x / d for x in A[p]]
        for r in range(k):
            if r != p:
                f = A[r][p]
                A[r] = [x - f * y for x, y in zip(A[r], A[p])]
    return [row[k:] for row in A]


def norm(y, floor=100e9, squared=False):
    """China's normal trade/GDP in year y. Returns (n, normal %, rank of China's gap among n + 1, residual sd)."""
    def xs(c):
        lp, lpc = math.log(X[(c, y, POP)]), math.log(X[(c, y, GDP)] / X[(c, y, POP)])
        return (lp, lp * lp, lpc) if squared else (lp, lpc)
    pts = [c for c in ECON if c != "CHN" and all((c, y, s) in X for s in TRADE + [GDP, POP]) and X[(c, y, GDP)] >= floor]
    ly = [math.log(sum(X[(c, y, s)] for s in TRADE) / X[(c, y, GDP)]) for c in pts]
    b, sd, res = ols(ly, [xs(c) for c in pts])
    fit = b[0] + sum(bb * xx for bb, xx in zip(b[1:], xs("CHN")))
    gap = math.log(china_trade(y) / 100) - fit
    rank = 1 + sum(1 for e in res if e > gap)
    # prediction range for one economy at China's population and income: fit +/- 2 standard errors of prediction
    A = [[1.0] + list(xs(c)) for c in pts]
    Minv = inverse([[sum(r[p] * r[q] for r in A) for q in range(len(b))] for p in range(len(b))])
    x0 = [1.0] + list(xs("CHN"))
    se = sd * math.sqrt(1 + sum(x0[p] * Minv[p][q] * x0[q] for p in range(len(b)) for q in range(len(b))))
    return len(pts), 100 * math.exp(fit), rank, sd, 100 * math.exp(fit - 2 * se), 100 * math.exp(fit + 2 * se)


SPECS = [("n100", 100e9, False), ("n50", 50e9, False), ("n250", 250e9, False), ("nall", 0, True)]
NORM = {(tag, y): norm(y, fl, sq) for tag, fl, sq in SPECS for y in range(START, END + 1)}
for y in (2006, 2008, 2015, END):
    put(f"cn_{y}", china_trade(y))
    for tag, _, _ in SPECS:
        n_, p_, rk, sd = NORM[(tag, y)][:4]
        put(f"{tag}_{y}", p_)
        put(f"{tag}_n_{y}", n_, 0)
        put(f"{tag}_rank_{y}", rk, 0)
# China's rank among the economies above $100bn (1 = furthest above its own line), and its gap in standard deviations
ordinal = lambda n: f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"
for y in (2006, END):
    n_, p_, rk, sd = NORM[("n100", y)][:4]
    put(f"rank_{y}", ordinal(rk)); put(f"of_{y}", n_ + 1, 0)
    put(f"z_{y}", math.log(china_trade(y) / p_) / sd)
# one standard deviation of the gaps, as a factor (the lowest and highest years)
put("sdx_lo", math.exp(min(NORM[("n100", y)][3] for y in range(START, END + 1))))
put("sdx_hi", math.exp(max(NORM[("n100", y)][3] for y in range(START, END + 1))))
# China's trade as a multiple of its normal level (main line), from the rounded figures shown
for y in (2006, 2008, END):
    put(f"cnx_{y}", r1(r1(china_trade(y)) / r1(NORM[("n100", y)][1]), 2), 2)
# the range of the normal level across the three floors, in 2008 and 2024
for y in (2008, END):
    ps = [NORM[(t, y)][1] for t in ("n100", "n50", "n250")]
    put(f"nr_lo_{y}", min(ps), 0); put(f"nr_hi_{y}", max(ps), 0)
# China is above every one of the four lines in every year 2000-2024
assert all(china_trade(y) > NORM[(t, y)][1] for t, _, _ in SPECS for y in range(START, END + 1))
put("sd_lo", min(NORM[("n100", y)][3] for y in range(START, END + 1)), 2)
put("sd_hi", max(NORM[("n100", y)][3] for y in range(START, END + 1)), 2)
# a straight line through every economy, the micro-states included, for the record (Limits)
put("lin_all_2008", norm(2008, 0, False)[1]); put("lin_all_2024", norm(END, 0, False)[1])
# the economies China is compared with: how many have GDP of $100bn or more
put("n100_lo", min(NORM[("n100", y)][0] for y in range(START, END + 1)), 0)
put("n100_hi", max(NORM[("n100", y)][0] for y in range(START, END + 1)), 0)

# ---------- v8: the prediction range, the four lines on the windows, the multiples in 2024 ----------
for y in (2006, 2015, END):
    put(f"pr_lo_{y}", NORM[("n100", y)][4]); put(f"pr_hi_{y}", NORM[("n100", y)][5])
# China is inside the range in every year: the line cannot call even 2006 abnormal at that level of confidence
assert all(NORM[("n100", y)][4] < china_trade(y) < NORM[("n100", y)][5] for y in range(START, END + 1))
# China's rank as a share of the economies compared (top x%), 2006 and 2024
for y in (2006, END):
    put(f"top_{y}", r1(100 * NORM[("n100", y)][2] / (NORM[("n100", y)][0] + 1), 0), 0)
for tag, _, _ in SPECS:
    put(f"{tag}_wa", mean(lambda y: NORM[(tag, y)][1], WA)); put(f"{tag}_wb", mean(lambda y: NORM[(tag, y)][1], WB))
    put(f"{tag}_x24", r1(r1(china_trade(END)) / r1(NORM[(tag, END)][1]), 2), 2)
xs24 = [r1(r1(china_trade(END)) / r1(NORM[(t, END)][1]), 2) for t, _, _ in SPECS]
put("x24_lo", min(xs24), 2); put("x24_hi", max(xs24), 2)
# the largest fall in the normal level between the windows, against China's own fall (rounded figures shown)
# computed from the unrounded window averages, which the page does not print (round 8 fact-checker: 4.1, not 4.2)
nfall = max(mean(lambda y: NORM[(t, y)][1], WA) - mean(lambda y: NORM[(t, y)][1], WB) for t, _, _ in SPECS)
put("n_fall_max", r1(nfall)); put("cn_fall_w", r1(r1(mean(china_trade, WA)) - r1(mean(china_trade, WB))))
put("n_fall_share", r1(100 * r1(nfall) / r1(r1(mean(china_trade, WA)) - r1(mean(china_trade, WB))), 0), 0)
# since 2015 China's own ratio has not fallen; the main line's normal level rose
put("n100_2015", NORM[("n100", 2015)][1]); put("cnx_2015", r1(r1(china_trade(2015)) / r1(NORM[("n100", 2015)][1]), 2), 2)

# India, the only economy of similar population, against the same line (fitted without China, India included)
def own_gap(c, y, floor=100e9):
    pts = [e for e in ECON if e != "CHN" and all((e, y, k) in X for k in TRADE + [GDP, POP]) and X[(e, y, GDP)] >= floor]
    xs = lambda e: (math.log(X[(e, y, POP)]), math.log(X[(e, y, GDP)] / X[(e, y, POP)]))
    b_, _, _ = ols([math.log(sum(X[(e, y, k)] for k in TRADE) / X[(e, y, GDP)]) for e in pts], [xs(e) for e in pts])
    return 100 * sum(X[(c, y, k)] for k in TRADE) / X[(c, y, GDP)], 100 * math.exp(b_[0] + sum(bb * xx for bb, xx in zip(b_[1:], xs(c))))
ia, ip = own_gap("IND", END)
put("ind_2024", ia); put("ind_norm_2024", ip); put("ind_x24", r1(r1(ia) / r1(ip), 2), 2)
assert ia / ip > 1.5

# ---------- v8: accounting split of the change in world goods trade ----------
# world goods / world GDP = (1 - s) * others' goods ratio + s * China's goods ratio, s = China's share of world GDP
def parts(ys):
    return (mean(lambda y: cn(y, GDP) / w(y, GDP), ys), mean(others_goods, ys), mean(china_goods, ys))


def split(A, B):
    """Change in world goods/GDP split into China's own ratio, China's weight and the other economies' ratio,
    in both orders of calculation. Returns (total, [own, weight, others] for each order)."""
    (s0, o0, c0), (s1, o1, c1) = parts(A), parts(B)
    tot = ((1 - s1) * o1 + s1 * c1) - ((1 - s0) * o0 + s0 * c0)
    one = [s0 * (c1 - c0), (s1 - s0) * (c1 - o1), (1 - s0) * (o1 - o0)]
    two = [s1 * (c1 - c0), (s1 - s0) * (c0 - o0), (1 - s1) * (o1 - o0)]
    assert abs(sum(one) - tot) < 1e-9 and abs(sum(two) - tot) < 1e-9
    return tot, one, two


S1525 = tuple(range(2015, LATEST + 1))
for tag, B in (("b", WB), ("s", S1525)):
    tot, one, two = split(WA, B)
    put(f"sp_{tag}_tot", tot)
    for i, nm in enumerate(("own", "wt", "oth")):
        put(f"sp_{tag}_{nm}_lo", min(one[i], two[i])); put(f"sp_{tag}_{nm}_hi", max(one[i], two[i]))
    cpart = [one[0] + one[1], two[0] + two[1]]
    put(f"sp_{tag}_cn_lo", min(cpart)); put(f"sp_{tag}_cn_hi", max(cpart))
    pcts = sorted(100 * c / tot for c in cpart)
    put(f"sp_{tag}_cn_pct_lo", r1(pcts[0], 0), 0); put(f"sp_{tag}_cn_pct_hi", r1(pcts[1], 0), 0)
# the other economies over 2015-25
put("og_s", mean(others_goods, S1525)); put("oe_s", mean(others_each, S1525)); put("oc_s", mean(others_with_cn, S1525))
put("wg_s", mean(world_goods, S1525))
put("og_s_fall", r1(r1(mean(others_goods, WA)) - r1(mean(others_goods, S1525))))
put("oe_s_fall", r1(r1(mean(others_each, WA)) - r1(mean(others_each, S1525))))
put("og_2006", others_goods(2006)); put("cng_2006", china_goods(2006)); put("cng_2024", china_goods(END)); put("cng_2025", china_goods(LATEST)); put("og_2025", others_goods(LATEST)); put("oe_2006", others_each(2006))

# ---------- China: exports and imports, goods volume against value ----------
for k, f in (("cnex", china_ex), ("cnim", china_im), ("cng", china_goods)):
    put(f"{k}_a", mean(f, WA)); put(f"{k}_b", mean(f, WB))
put("cnex_2025", china_ex(LATEST)); put("cnim_2025", china_im(LATEST))


def goods_vol(c, y):
    """Goods trade at 2015 prices: UNCTAD volume indices (2015 = 100) times 2015 dollar values, over GDP at 2015 prices."""
    return 100 * sum(X[(c, y, q)] / 100 * X[(c, 2015, s)] for q, s in zip(QTY, GOODS)) / X[(c, y, KGDP)]


put("cngv_a", mean(lambda y: goods_vol("CHN", y), WA)); put("cngv_b", mean(lambda y: goods_vol("CHN", y), WB))
# falls as % of the starting level, from the rounded figures shown
put("cngv_fallpct", r1(100 * (1 - r1(mean(lambda y: goods_vol("CHN", y), WB)) / r1(mean(lambda y: goods_vol("CHN", y), WA))), 0), 0)
put("cng_fallpct", r1(100 * (1 - r1(mean(china_goods, WB)) / r1(mean(china_goods, WA))), 0), 0)

# share of China's goods fall (in logs) that is relative prices, from the rounded figures shown
lv = math.log(r1(mean(lambda y: goods_vol("CHN", y), WB)) / r1(mean(lambda y: goods_vol("CHN", y), WA)))
lval = math.log(r1(mean(china_goods, WB)) / r1(mean(china_goods, WA)))
put("price_share", r1(100 * (1 - lv / lval), 0), 0)

# ---------- background: growth of world trade and output in volume ----------
def cagr(v0, v1, n):
    return 100 * ((v1 / v0) ** (1 / n) - 1)


tv = lambda y: sum(w(y, s) for s in KDT)
put("wtv_g_pre", cagr(tv(1990), tv(2008), 18)); put("wgv_g_pre", cagr(w(1990, KGDP), w(2008, KGDP), 18))
put("wtv_g_post", cagr(tv(2008), tv(END), END - 2008)); put("wgv_g_post", cagr(w(2008, KGDP), w(END, KGDP), END - 2008))
put("wdi_trd_2008", WLD[(2008, "NE.TRD.GNFS.ZS")])

# ---------- the test: two-year averages over 2026-27 ----------
CN_LO, CN_HI, WG_LO = 35.0, 41.0, 42.0
put("cn_line_lo", CN_LO, 0); put("cn_line_hi", CN_HI, 0); put("wg_line", WG_LO, 0)
avg2 = lambda f, y: (f(y) + f(y + 1)) / 2          # the average of y and y + 1
pairs = range(2015, LATEST)                        # 2015-16 to 2024-25
cn2 = {y: avg2(china_trade, y) for y in range(START, LATEST)}
wg2 = {y: avg2(world_goods, y) for y in range(START, LATEST)}
# China: the lower line is below every two-year average since 2015 except 2019-20; the upper above all of them
assert [y for y in pairs if cn2[y] < CN_LO] == [2019] and all(cn2[y] < CN_HI for y in pairs) and cn2[2014] > CN_HI
put("cn2_1920", cn2[2019]); put("cn2_2425", cn2[2024]); put("cn2_1415", cn2[2014])
put("cn2_lo", min(cn2[y] for y in pairs if y != 2019)); put("cn2_hi", max(cn2[y] for y in pairs))
# world goods: below every two-year average since 2003-04 (2003-04: 40.9)
assert all(wg2[y] > WG_LO for y in range(2004, LATEST)) and wg2[2003] < WG_LO
put("wg2_lo", min(wg2[y] for y in range(2004, LATEST))); put("wg2_lo_year", min(range(2004, LATEST), key=lambda y: wg2[y]), 0)
put("wg2_lo_year2", min(range(2004, LATEST), key=lambda y: wg2[y]) + 1, 0)
put("wg2_2425", wg2[2024])
# a repeat of 2015-16 from the 2025 level (each year's change in points added to 2025): the average fails the line
rep = [world_goods(LATEST) - (world_goods(2014) - world_goods(2015)), world_goods(LATEST) - (world_goods(2014) - world_goods(2016))]
put("rep15", rep[0]); put("rep16", rep[1]); put("rep_avg", sum(rep) / 2)
assert sum(rep) / 2 < WG_LO
put("cn_2025", china_trade(LATEST)); put("wg_2025", world_goods(LATEST))

# ---------- files ----------
def write_csv(name, header, rws):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(header)
        wr.writerows(rws)


def fmt(v, d=4):
    return "" if v is None else f"{v:.{d}f}"


write_csv("chart_goods_world.csv", ["year", "others_goods_all_partners", "china_goods", "others_goods_with_each_other", "world_goods", "world_services"],
          [[y, fmt(others_goods(y)), fmt(china_goods(y)), fmt(others_each(y)), fmt(world_goods(y)), fmt(world_serv(y) if y <= END else None)]
           for y in range(START, LATEST + 1)])
write_csv("spark_world_goods.csv", ["year", "world_goods"], [[y, fmt(world_goods(y))] for y in range(2006, LATEST + 1)])
write_csv("chart_china_norm.csv", ["year", "china_trade", "normal_level", "range_top", "range_bottom"],
          [[y, fmt(china_trade(y)), fmt(NORM[("n100", y)][1]), fmt(NORM[("n100", y)][5]), fmt(NORM[("n100", y)][4])] for y in range(START, END + 1)])
write_csv("table_china_norm.csv",
          ["year", "china_trade_pct_gdp"] + [f"{t}_{c}" for t, _, _ in SPECS for c in ("economies", "normal_level", "china_rank")]
          + ["n100_range_bottom", "n100_range_top"],
          [[y, fmt(china_trade(y), 2)] + [v for t, _, _ in SPECS for v in (NORM[(t, y)][0], fmt(NORM[(t, y)][1], 2), NORM[(t, y)][2])]
           + [fmt(NORM[("n100", y)][4], 2), fmt(NORM[("n100", y)][5], 2)]
           for y in range(START, END + 1)])
write_csv("table_windows.csv", ["series_pct_of_gdp", "average_2006_2008", "average_2022_2024", "year_2024"], TROWS)
write_csv("chart_others_goods.csv", ["year", "others_goods_all_partners", "others_goods_with_china", "others_goods_with_each_other"],
          [[y, fmt(others_goods(y)), fmt(others_with_cn(y)), fmt(others_each(y))] for y in range(START, LATEST + 1)])
write_csv("panel_economies.csv", ["iso3", "economy"], [[c, NAME[c]] for c in VPANEL])

with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for k in sorted(V):
    if not k.startswith("table"):
        print(f"{k:22s} {V[k]}")
print(V["table_windows"])

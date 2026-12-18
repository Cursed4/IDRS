#!/usr/bin/env python3
"""Is the world really trading less, or only trading fewer goods?  (draft v11, 18 December 2026)

Reads docs/data/world-trade/raw_wdi_countries.csv and raw_wdi_world.csv (written by fetch.py) and
writes the derived CSVs next to them, plus content/analyses/world-trade/values.json.
Python standard library only. Run from the repository root:

    python analysis/world-trade/analyse.py

Definitions
- Goods = merchandise exports + imports (WTO, customs basis), % of GDP, current US$. The page measures goods
  throughout; goods and services (national accounts) appear only for the world, in the first paragraph.
- Goods at 2015 prices = UNCTAD's volume indices (2015 = 100) times the 2015 dollar values, over GDP at 2015 prices.
- World figures are ratios of the World Bank's own world totals (code WLD).
- The other economies = the world less China. Their goods trade with China is approximated by China's own
  goods exports plus imports; with each other = world goods less twice China's. Over world GDP less China's.
- Windows: averages of 2006-08, 2011-13 and 2022-24, and 2025.
- China's imports against its output and investment: UNCTAD import volume index, GDP and gross capital formation
  at 2015 prices (NE.GDI.TOTL.KD), growth over two-year spans.
- Size benchmark: every pair of economies trades in proportion to the product of their real GDPs (2015 prices), scaled
  to the 2006-08 level of each flow (the other economies with each other; with China).
- Other price bases: each volume index and real GDP rebased to 2008, 2010 or 2024 dollar values.
- China's imports by product: UN Comtrade (raw_comtrade_china_imports.csv, written by fetch.py --comtrade).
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
WA, WM, WB = (2006, 2007, 2008), (2011, 2012, 2013), (2022, 2023, 2024)
GDP = "NY.GDP.MKTP.CD"
TRADE = ["NE.EXP.GNFS.CD", "NE.IMP.GNFS.CD"]
GOODS = ["TX.VAL.MRCH.CD.WT", "TM.VAL.MRCH.CD.WT"]
SERV = ["BX.GSR.NFSV.CD", "BM.GSR.NFSV.CD"]
KDT = ["NE.EXP.GNFS.KD", "NE.IMP.GNFS.KD"]
KGDP = "NY.GDP.MKTP.KD"
QTY = ["TX.QTY.MRCH.XD.WD", "TM.QTY.MRCH.XD.WD"]
GCF = "NE.GDI.TOTL.KD"    # gross capital formation (fixed investment and inventories), constant 2015 US$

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
def china_goods(y):      return 100 * sum(cn(y, s) for s in GOODS) / cn(y, GDP)
def china_share(y):      return 100 * cn(y, GDP) / w(y, GDP)
def others_gdp(y):       return w(y, GDP) - cn(y, GDP)
def others_goods(y):     return 100 * sum(w(y, s) - cn(y, s) for s in GOODS) / others_gdp(y)
def others_with_cn(y):   return 100 * sum(cn(y, s) for s in GOODS) / others_gdp(y)
def others_each(y):      return 100 * (sum(w(y, s) for s in GOODS) - 2 * sum(cn(y, s) for s in GOODS)) / others_gdp(y)


# goods at 2015 prices: UNCTAD volume indices (2015 = 100) times 2015 dollar values, over GDP at 2015 prices
def gv15(y, who):
    get = (lambda s: w(y, s)) if who == "WLD" else (lambda s: X[(who, y, s)])
    get15 = (lambda s: w(2015, s)) if who == "WLD" else (lambda s: X[(who, 2015, s)])
    return sum(get(q) / 100 * get15(s) for q, s in zip(QTY, GOODS))


def world_goods_v(y):    return 100 * gv15(y, "WLD") / w(y, KGDP)
def china_goods_v(y):    return 100 * gv15(y, "CHN") / cn(y, KGDP)
def others_kgdp(y):      return w(y, KGDP) - cn(y, KGDP)
def others_goods_v(y):   return 100 * (gv15(y, "WLD") - gv15(y, "CHN")) / others_kgdp(y)
def others_with_cn_v(y): return 100 * gv15(y, "CHN") / others_kgdp(y)
def others_each_v(y):    return 100 * (gv15(y, "WLD") - 2 * gv15(y, "CHN")) / others_kgdp(y)


PY_ALL = range(2005, LATEST + 1)
for y in PY_ALL:
    assert abs(others_goods(y) - others_with_cn(y) - others_each(y)) < 1e-9
    assert abs(others_goods_v(y) - others_with_cn_v(y) - others_each_v(y)) < 1e-9
    s = cn(y, KGDP) / w(y, KGDP)
    assert abs(world_goods_v(y) - ((1 - s) * others_goods_v(y) + s * china_goods_v(y))) < 1e-9
# China's volume indices start in 2005; 2025 is in for China and the world
assert ("CHN", 2004, QTY[0]) not in X and ("CHN", 2005, QTY[0]) in X and (LATEST, QTY[1]) in WLD

# ---------- goods and services, the world (the first half of the title) ----------
for k, f in (("w_val", world_trade), ("w_vol", world_vol), ("ws", world_serv)):
    put(f"{k}_a", mean(f, WA)); put(f"{k}_b", mean(f, WB)); put(f"{k}_2024", f(END))
# the national-accounts trade data for 2025 are incomplete (no United States, no Japan), so they stop in 2024
assert ("USA", LATEST, "NE.EXP.GNFS.CD") not in X

# ---------- size: what the other economies' trade would be if every pair traded in proportion to both GDPs ----------
# Flow i->j = k * Y_i * Y_j / Y_world. Then, over the others' GDP: their trade with each other (exports plus imports)
# is 2k * ((1 - s)^2 - H) / (1 - s), with s China's share of world real GDP and H the sum of squared shares of the
# other economies; their trade with China is 2k * s. Each is scaled to its own 2006-08 level.
def shares(y):
    W_ = w(y, KGDP)
    return {e: X[(e, y, KGDP)] / W_ for e in ECON if (e, y, KGDP) in X}


def g_each(y):
    s = shares(y); sc = s["CHN"]
    return ((1 - sc) ** 2 - sum(v * v for e, v in s.items() if e != "CHN")) / (1 - sc)


def g_cn(y):
    return cn(y, KGDP) / w(y, KGDP)


k_each = mean(others_each_v, WA) / mean(g_each, WA)
k_cn = mean(others_with_cn_v, WA) / mean(g_cn, WA)
size_each = lambda y: k_each * g_each(y)
size_cn = lambda y: k_cn * g_cn(y)
size_all = lambda y: size_each(y) + size_cn(y)
# economies with no real GDP in a year are left out of H; their output is in the world total (about 9% of it in 2006)
cover = mean(lambda y: sum(v for e, v in shares(y).items() if e != "CHN") / (1 - g_cn(y)), WA)
assert 0.97 < cover <= 1.0, cover

# ---------- the windows table (2015 prices unless stated) ----------
W3 = (2023, 2024, 2025)
COLS = [("a", WA), ("b", WB), ("25", (LATEST,))]
china_share_v = lambda y: 100 * cn(y, KGDP) / w(y, KGDP)
ROWS = [
    (None, "World", None, None),
    ("wg", "Goods, in dollars", world_goods, None),
    ("wgv", "Goods", world_goods_v, None),
    (None, "China", None, None),
    ("cngv", "Goods", china_goods_v, None),
    ("cn_shv", "Share of world GDP", china_share_v, None),
    (None, "Other economies", None, None),
    ("ogv", "Goods, all partners", others_goods_v, size_all),
    ("oev", "with each other", others_each_v, size_each),
    ("ocv", "with China", others_with_cn_v, size_cn),
]
table = ["| % of GDP, 2015 prices | 2006–08 | 2022–24 | 2025 | Size predicts, 2022–24 |", "|---|---:|---:|---:|---:|"]
TROWS = []
for k, lab, f, sz in ROWS:
    if k is None:
        table.append(f"| **{lab}** | | | | |"); group = lab; continue
    for t, ys in COLS:
        put(f"{k}_{t}", mean(f, ys))
    cells = [V[f"{k}_{t}"] for t, _ in COLS]
    if sz:
        put(f"{k}_sz", mean(sz, WB)); cells.append(V[f"{k}_sz"])
    else:
        cells.append("")
    table.append(f"| {lab} | " + " | ".join(cells) + " |")
    TROWS.append([f"{group}: {lab}"] + [f"{mean(f, ys):.3f}" for _, ys in COLS] + [f"{mean(sz, WB):.3f}" if sz else ""])
V["table_windows"] = "\n".join(table)
# the others' rows in dollars, for the text
for k, f in (("og", others_goods), ("oe", others_each), ("oc", others_with_cn), ("cng", china_goods)):
    put(f"{k}_a", mean(f, WA)); put(f"{k}_b", mean(f, WB))
assert mean(others_goods, WB) > mean(others_goods, WA)      # "in dollars their ratio rose"
d = lambda k, t0, t1: r1(float(V[f"{k}_{t1}"]) - float(V[f"{k}_{t0}"]))
put("wgv_fall", -d("wgv", "a", "b")); put("wg_fall", -d("wg", "a", "b"))
put("ogv_fall", -d("ogv", "a", "b")); put("oev_fall", -d("oev", "a", "b")); put("ocv_rise", d("ocv", "a", "b"))
put("cngv_fall", -d("cngv", "a", "b"))
# shortfall against size in 2022-24, from the figures shown, and how it splits between the two flows
put("ogv_gap", r1(float(V["ogv_sz"]) - float(V["ogv_b"]))); put("oev_gap", r1(float(V["oev_sz"]) - float(V["oev_b"])))
put("ocv_gap", r1(float(V["ocv_sz"]) - float(V["ocv_b"])))
put("oev_szfall", r1(float(V["oev_a"]) - float(V["oev_sz"]))); put("ocv_szrise", r1(float(V["ocv_sz"]) - float(V["ocv_a"])))
put("ocv_x", float(V["ocv_b"]) / float(V["ocv_a"]), 2); put("ocv_szx", float(V["ocv_sz"]) / float(V["ocv_a"]), 2)
put("ogv_szx", float(V["ogv_sz"]) / float(V["ogv_a"]), 3)
assert abs(float(V["ogv_sz"]) - float(V["ogv_a"])) < 0.25        # "size predicts it about flat"
assert float(V["oev_gap"]) > 0 and float(V["ocv_gap"]) > 0          # below size on both flows
# the gap to size in 2025 and the record since 2015 (the headline's disproof line is the 2006-08 level)
put("ogv_2025_sz", size_all(LATEST))
put("ogv_max15", max(others_goods_v(y) for y in range(2015, LATEST + 1)))
put("ogv_max15_year", max(range(2015, LATEST + 1), key=others_goods_v), 0)
assert all(others_goods_v(y) < mean(others_goods_v, WA) for y in range(2015, LATEST + 1))
# China's flows with the others, split into China's exports and imports (2015 prices), against size (x2.0)
for nm, q, sv in (("cx", QTY[0], GOODS[0]), ("cm", QTY[1], GOODS[1])):
    f = (lambda q, sv: lambda y: 100 * X[("CHN", y, q)] / 100 * X[("CHN", 2015, sv)] / others_kgdp(y))(q, sv)
    put(f"{nm}_a", mean(f, WA)); put(f"{nm}_b", mean(f, WB)); put(f"{nm}_x", mean(f, WB) / mean(f, WA), 2)

# ---------- accounting split of the fall in world goods/GDP, on several bases, value and volume ----------
# world goods / world GDP = (1 - s) * others' ratio + s * China's ratio, s = China's share of world GDP
def split(A, B, vol=False):
    """By-country accounting of the change in world goods/GDP: China's own ratio, China's weight, the others' own
    ratio, in both orders of calculation. Returns China's part (own + weight) in %, sorted, and each component's
    range in % of the change."""
    sh = (lambda y: cn(y, KGDP) / w(y, KGDP)) if vol else (lambda y: cn(y, GDP) / w(y, GDP))
    o, c = (others_goods_v, china_goods_v) if vol else (others_goods, china_goods)
    (s0, o0, c0), (s1, o1, c1) = [(mean(sh, ys), mean(o, ys), mean(c, ys)) for ys in (A, B)]
    tot = ((1 - s1) * o1 + s1 * c1) - ((1 - s0) * o0 + s0 * c0)
    one = [s0 * (c1 - c0), (s1 - s0) * (c1 - o1), (1 - s0) * (o1 - o0)]
    two = [s1 * (c1 - c0), (s1 - s0) * (c0 - o0), (1 - s1) * (o1 - o0)]
    assert abs(sum(one) - tot) < 1e-9 and abs(sum(two) - tot) < 1e-9
    pc = sorted(100 * (p[0] + p[1]) / tot for p in (one, two))
    comp = [sorted((100 * one[i] / tot, 100 * two[i] / tot)) for i in range(3)]
    return pc, comp


BASES = [  # tag, label, start, end
    ("0507", "2005–07 to 2022–24", (2005, 2006, 2007), WB),
    ("ab", "2006–08 to 2022–24", WA, WB),
    ("a3", "2006–08 to 2023–25", WA, W3),
    ("m3", "2011–13 to 2023–25", WM, W3),
    ("0824", "2008 to 2024", (2008,), (END,)),
    ("0825", "2008 to 2025", (2008,), (LATEST,)),
]
NB, WJ = "\u00a0", "\u2060"   # period labels must not break inside a table cell (no-break space; word joiner after a dash)
bt = ["| Years compared | Fall, points | Others’ part, % | China’s part, % |", "|---|---:|---:|---:|"]
BROWS, OTH_UNR = [], []
for tag, lab, A, B in BASES:
    (pv, _), (pq, cq) = split(A, B), split(A, B, vol=True)
    fall = mean(world_goods_v, A) - mean(world_goods_v, B)
    put(f"bs_{tag}_fall", fall)
    put(f"bs_{tag}_q_lo", r1(pq[0], 0), 0); put(f"bs_{tag}_q_hi", r1(pq[1], 0), 0)
    put(f"bs_{tag}_o_lo", r1(100 - pq[1], 0), 0); put(f"bs_{tag}_o_hi", r1(100 - pq[0], 0), 0)
    put(f"bs_{tag}_v_lo", r1(pv[0], 0), 0); put(f"bs_{tag}_v_hi", r1(pv[1], 0), 0)
    assert abs(cq[2][0] - (100 - pq[1])) < 1e-9
    OTH_UNR.append(100 - pq[1])
    bt.append(f"| {lab.replace(' ', NB).replace('–', '–' + WJ)} | {V[f'bs_{tag}_fall']} | {V[f'bs_{tag}_o_lo']}–{V[f'bs_{tag}_o_hi']} | {V[f'bs_{tag}_q_lo']}–{V[f'bs_{tag}_q_hi']} |")
    BROWS.append([lab, f"{mean(world_goods_v, A):.3f}", f"{mean(world_goods_v, B):.3f}", f"{fall:.3f}", f"{100 - pq[1]:.2f}", f"{100 - pq[0]:.2f}",
                  f"{pq[0]:.2f}", f"{pq[1]:.2f}", f"{mean(world_goods, A):.3f}", f"{mean(world_goods, B):.3f}", f"{pv[0]:.2f}", f"{pv[1]:.2f}"])
V["table_bases"] = "\n".join(bt)
put("bso_lo", min(float(V[f"bs_{t}_o_lo"]) for t, _, _, _ in BASES), 0)
put("bso_hi", max(float(V[f"bs_{t}_o_hi"]) for t, _, _, _ in BASES), 0)
put("bsq_lo", min(float(V[f"bs_{t}_q_lo"]) for t, _, _, _ in BASES), 0)
put("bsq_hi", max(float(V[f"bs_{t}_q_hi"]) for t, _, _, _ in BASES), 0)
# words: "at least 44%" must hold unrounded on every row; "more than half on five of six" likewise
put("oth_min_unr", min(OTH_UNR), 1)
assert min(OTH_UNR) >= 44.0 and min(OTH_UNR) < 45.0
put("n_half", sum(1 for v in OTH_UNR if v > 50), 0)
assert sum(1 for v in OTH_UNR if v > 50) == 5
# dollars, for the text
vs = [float(V[f"bs_{t}_v_{e}"]) for t, _, _, _ in BASES[1:] for e in ("lo", "hi")]
put("bsv_lo", min(vs), 0); put("bsv_hi", max(vs), 0)


# ---------- other price bases: volume indices and real GDP rebased to the dollar values of 2008, 2010 or 2024 ----------
def gvP(y, who, P):
    g = (lambda yy, s: w(yy, s)) if who == "WLD" else (lambda yy, s: X[(who, yy, s)])
    return sum(g(y, q) / g(P, q) * g(P, s) for q, s in zip(QTY, GOODS))


def gdpP(y, who, P):
    g = (lambda yy, s: w(yy, s)) if who == "WLD" else (lambda yy, s: X[(who, yy, s)])
    return g(y, KGDP) / g(P, KGDP) * g(P, GDP)


def others_part_P(A, B, P):
    sh = lambda y: gdpP(y, "CHN", P) / gdpP(y, "WLD", P)
    o = lambda y: 100 * (gvP(y, "WLD", P) - gvP(y, "CHN", P)) / (gdpP(y, "WLD", P) - gdpP(y, "CHN", P))
    c = lambda y: 100 * gvP(y, "CHN", P) / gdpP(y, "CHN", P)
    (s0, o0, c0), (s1, o1, c1) = [(mean(sh, ys), mean(o, ys), mean(c, ys)) for ys in (A, B)]
    tot = ((1 - s1) * o1 + s1 * c1) - ((1 - s0) * o0 + s0 * c0)
    return [100 * (1 - s0) * (o1 - o0) / tot, 100 * (1 - s1) * (o1 - o0) / tot], (o0, o1)


# at 2015 prices this must reproduce the main calculation
assert abs(others_part_P(WA, WB, 2015)[1][0] - mean(others_goods_v, WA)) < 1e-9
PROWS = []
for P in (2008, 2010, 2015, 2024):
    parts = [v for _, _, A, B in BASES for v in others_part_P(A, B, P)[0]]
    o0, o1 = others_part_P(WA, WB, P)[1]
    put(f"pb{P}_lo", r1(min(parts), 0), 0); put(f"pb{P}_hi", r1(max(parts), 0), 0)
    put(f"pb{P}_a", o0); put(f"pb{P}_b", o1)
    assert o1 < o0 and min(parts) >= 44.0
    PROWS.append([P, f"{o0:.3f}", f"{o1:.3f}", f"{min(parts):.2f}", f"{max(parts):.2f}"])
assert r1(min(float(V[f"pb{P}_lo"]) for P in (2008, 2010, 2015, 2024)), 0) == 45
# on the three other price bases: the lowest and highest of the others' part
put("pbx_lo", min(float(V[f"pb{P}_lo"]) for P in (2008, 2010, 2024)), 0); put("pbx_hi", max(float(V[f"pb{P}_hi"]) for P in (2008, 2010, 2024)), 0)

# ---------- China: prices against volume ----------
lv = math.log(float(V["cngv_b"]) / float(V["cngv_a"]))
lval = math.log(float(V["cng_b"]) / float(V["cng_a"]))
put("price_share", r1(100 * (1 - lv / lval), 0), 0)
exq, imq, rg = (lambda y: X[("CHN", y, QTY[0])]), (lambda y: X[("CHN", y, QTY[1])]), (lambda y: X[("CHN", y, KGDP)])
gr = lambda f, y0, y1: 100 * (f(y1) / f(y0) - 1)

# ---------- background: growth of world trade and output in volume (goods and services) ----------
def cagr(v0, v1, n):
    return 100 * ((v1 / v0) ** (1 / n) - 1)


tv = lambda y: sum(w(y, s) for s in KDT)
put("wtv_g_pre", cagr(tv(1990), tv(2008), 18)); put("wgv_g_pre", cagr(w(1990, KGDP), w(2008, KGDP), 18))
put("wtv_g_post", cagr(tv(2008), tv(END), END - 2008)); put("wgv_g_post", cagr(w(2008, KGDP), w(END, KGDP), END - 2008))
assert V["wtv_g_post"] == V["wgv_g_post"]                # the text says "both grew"
# the WDI's own world trade share (NE.TRD.GNFS.ZS) on the same windows, beside the page's ratio of world totals
put("wdi_trd_a", mean(lambda y: w(y, "NE.TRD.GNFS.ZS"), WA)); put("wdi_trd_b", mean(lambda y: w(y, "NE.TRD.GNFS.ZS"), WB))
# Hong Kong's goods trade, % of world GDP (current dollars), on the windows
hk = lambda y: 100 * sum(X[("HKG", y, s)] for s in GOODS) / w(y, GDP)
put("hk_a", mean(hk, WA)); put("hk_b", mean(hk, WB))

# ---------- the test: China's import volume against half its real GDP growth, and against its investment ----------
# Fails if, from 2025 to 2027, import volume grows by at least half as much as real GDP (in %) or at least as much as
# investment (gross capital formation at 2015 prices). Past record: every two-year span from 2005-07 to 2023-25.
inv = lambda y: X[("CHN", y, GCF)]
margin = lambda y: min(0.5 * gr(rg, y, y + 2), gr(inv, y, y + 2)) - gr(imq, y, y + 2)   # > 0: passes
passes = lambda y: margin(y) > 0
before = list(range(2005, 2020))        # spans 2005-07 ... 2019-21 (ending by 2021)
after = list(range(2020, LATEST - 1))   # spans 2020-22 ... 2023-25
assert len(before) == 15 and len(after) == 4
p_before = [y for y in before if passes(y)]
assert p_before == [2007, 2013, 2014, 2017], p_before
assert all(passes(y) for y in after)
put("n_before", len(before), 0); put("n_pass_before", len(p_before), 0); put("n_fail_before", len(before) - len(p_before), 0)
put("mg_1820", -margin(2018)); put("mg_2224", margin(2022)); put("mg_1719", margin(2017)); put("mg_2325", margin(2023))
put("mg_2022", margin(2020)); put("mg_2123", margin(2021))
assert margin(2018) < 0 and margin(2022) > 0
assert [y for y in after if y < 2022 <= y + 2] == [2020, 2021] and 2022 in after   # "two span the 2022 fall, a third starts from it"
put("im_1719", gr(imq, 2017, 2019)); put("gdp_1719", gr(rg, 2017, 2019))
put("el_1521", gr(imq, 2015, 2021) / gr(rg, 2015, 2021), 2)
put("el_1925", gr(imq, 2019, LATEST) / gr(rg, 2019, LATEST), 2)
for y0, y1 in ((2015, 2021), (2021, LATEST), (2019, LATEST), (2023, LATEST), (2022, LATEST), (2021, 2022)):
    t = f"{str(y0)[2:]}{str(y1)[2:]}"
    put(f"im_{t}", gr(imq, y0, y1)); put(f"inv_{t}", gr(inv, y0, y1)); put(f"gdp_{t}", gr(rg, y0, y1)); put(f"ex_{t}", gr(exq, y0, y1))
put("half_gdp_2325", 0.5 * gr(rg, 2023, LATEST))
put("im_2122_abs", -gr(imq, 2021, 2022)); assert gr(imq, 2021, 2022) < 0
assert gr(imq, 2021, LATEST) < min(gr(rg, 2021, LATEST), gr(inv, 2021, LATEST))
# the chart's end labels (index, 2019 = 100) and the 2019-25 changes printed beside them
for k, f in (("im", imq), ("inv", inv), ("gdp", rg), ("ex", exq)):
    put(f"{k}_i25", 100 * f(LATEST) / f(2019))
    assert abs(float(V[f"{k}_i25"]) - 100 - float(V[f"{k}_1925"])) < 0.051

# ---------- China's imports by product (UN Comtrade, China's own reports) ----------
CT = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comtrade_china_imports.csv"))):
    CT[(int(r["year"]), r["hs_code"])] = r
# chapters add to the WDI's merchandise imports within 0.5% in the years used
for y in (2019, 2021, 2025):
    tot = sum(float(r["value_usd"]) for (yy, c), r in CT.items() if yy == y and len(c) == 2)
    assert abs(tot / cn(y, GOODS[1]) - 1) < 0.005, (y, tot)


def tonnes(y, c):
    """Weight in kg: the first of net weight, quantity and alternative quantity that is given in kg (unit code 8)."""
    r = CT[(y, c)]
    for v, u in ((r["net_weight_kg"], "8"), (r["qty"], r["qty_unit_code"]), (r["alt_qty"], r["alt_qty_unit_code"])):
        if v and float(v) > 0 and u == "8":
            return float(v)
    raise SystemExit(f"no weight for {c} in {y}")


RAW = [("260111", "Iron ore"), ("270900", "Crude oil"), ("270112", "Coal (bituminous)"), ("120190", "Soya beans"),
       ("271111", "Liquefied natural gas"), ("260300", "Copper ore")]
rt = ["| Million tonnes | 2019 | 2025 | Change, % |", "|---|---:|---:|---:|"]
RROWS, RCH = [], []
for c, lab in RAW:
    t19, t21, t25 = (tonnes(y, c) / 1e9 for y in (2019, 2021, 2025))
    ch = 100 * (r1(t25) / r1(t19) - 1); RCH.append(ch)     # from the rounded tonnes shown
    rt.append(f"| {lab} | {t19:,.1f} | {t25:,.1f} | +{r1(ch):.1f} |")
    RROWS.append([c, lab, f"{t19:.3f}", f"{t21:.3f}", f"{t25:.3f}", f"{ch:.2f}"])
V["table_raw"] = "\n".join(rt)
put("raw_lo", min(RCH)); put("raw_hi", max(RCH))
assert min(RCH) > gr(imq, 2019, LATEST)          # every one grew faster in tonnes than total import volume
raw_val = lambda y: sum(float(CT[(y, c)]["value_usd"]) for c, _ in RAW)
# what the rest of China's imports must have done: the six, weighted by their 2019 values, against the total volume
w19 = {c: float(CT[(2019, c)]["value_usd"]) for c, _ in RAW}
raw_g = sum(w19[c] * 100 * (tonnes(LATEST, c) / tonnes(2019, c) - 1) for c, _ in RAW) / sum(w19.values())
sh19 = raw_val(2019) / cn(2019, GOODS[1])
rest_g = (gr(imq, 2019, LATEST) - sh19 * raw_g) / (1 - sh19)
put("raw_g", raw_g); put("rest_g", rest_g, 0); put("rest_sh19", 100 * (1 - sh19), 0)
assert rest_g < gr(imq, 2019, LATEST)
put("raw_sh19", 100 * raw_val(2019) / cn(2019, GOODS[1])); put("raw_sh25", 100 * raw_val(LATEST) / cn(LATEST, GOODS[1]))
# machinery, electrical equipment, vehicles and instruments (HS 84, 85, 87, 90), dollars, against GDP in dollars
MAN = ("84", "85", "87", "90")
man = lambda y: sum(float(CT[(y, c)]["value_usd"]) for c in MAN)
for y in (2005, 2015, 2019, 2021, 2023, LATEST):
    put(f"man_{y}", 100 * man(y) / cn(y, GDP))
put("man_g1925", gr(man, 2019, LATEST)); put("ngdp_g1925", gr(lambda y: cn(y, GDP), 2019, LATEST))
assert man(LATEST) / cn(LATEST, GDP) > man(2023) / cn(2023, GDP)     # the ratio rose in 2023-25: said in the text

# ---------- files ----------
def write_csv(name, header, rws):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(header)
        wr.writerows(rws)


def fmt(v, d=4):
    return "" if v is None else f"{v:.{d}f}"


YR = range(2005, LATEST + 1)
write_csv("chart_goods_world.csv", ["year", "world_goods", "china_goods", "others_goods_with_each_other", "others_goods_with_china"],
          [[y, fmt(world_goods(y)), fmt(china_goods(y)), fmt(others_each(y)), fmt(others_with_cn(y))] for y in YR])
write_csv("chart_goods_volume.csv", ["year", "world_goods_2015_prices", "china_goods_2015_prices", "others_all_partners_2015_prices",
                                     "others_with_each_other_2015_prices", "others_with_china_2015_prices",
                                     "size_others_all_partners", "size_others_with_each_other", "size_others_with_china"],
          [[y, fmt(world_goods_v(y)), fmt(china_goods_v(y)), fmt(others_goods_v(y)), fmt(others_each_v(y)), fmt(others_with_cn_v(y)),
            fmt(size_all(y)), fmt(size_each(y)), fmt(size_cn(y))] for y in YR])
for y in (2006, LATEST):
    put(f"ogv_{y}", others_goods_v(y)); put(f"ogv_sz_{y}", size_all(y))
write_csv("chart_china_volumes.csv", ["year", "import_volume_2019_100", "investment_2019_100", "real_gdp_2019_100", "export_volume_2019_100"],
          [[y, fmt(100 * imq(y) / imq(2019)), fmt(100 * inv(y) / inv(2019)), fmt(100 * rg(y) / rg(2019)), fmt(100 * exq(y) / exq(2019))] for y in range(2015, LATEST + 1)])
write_csv("spark_world_goods_volume.csv", ["year", "world_goods_2015_prices"], [[y, fmt(world_goods_v(y))] for y in range(2006, LATEST + 1)])
put("spk_2006", world_goods_v(2006)); put("spk_2025", world_goods_v(LATEST))
write_csv("table_windows.csv", ["series_pct_of_gdp_2015_prices_unless_stated", "average_2006_2008", "average_2022_2024", "year_2025",
                                "size_predicts_2022_2024"], TROWS)
write_csv("table_bases.csv", ["years_compared", "world_goods_2015_prices_start", "world_goods_2015_prices_end", "fall_points",
                              "others_part_lo", "others_part_hi", "china_part_lo", "china_part_hi",
                              "world_goods_dollars_start", "world_goods_dollars_end", "china_part_dollars_lo", "china_part_dollars_hi"], BROWS)
write_csv("table_price_bases.csv", ["prices_of", "others_goods_all_partners_2006_2008", "others_goods_all_partners_2022_2024",
                                    "others_part_lo_six_bases", "others_part_hi_six_bases"], PROWS)
write_csv("table_raw_materials.csv", ["hs_code", "product", "mt_2019", "mt_2021", "mt_2025", "change_2019_2025_pct"], RROWS)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for k in sorted(V):
    if not k.startswith("table"):
        print(f"{k:22s} {V[k]}")
print(V["table_windows"]); print(V["table_bases"]); print(V["table_raw"])

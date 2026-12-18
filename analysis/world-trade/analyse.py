#!/usr/bin/env python3
"""Is the world really trading less, or only trading fewer goods?  (draft v10, 18 December 2026)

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

# ---------- the windows table: goods ----------
W3 = (2023, 2024, 2025)
COLS = [("a", WA), ("m", WM), ("b", WB), ("25", (LATEST,))]
ROWS = [
    (None, "World", None),
    ("wg", "Goods", world_goods),
    ("wgv", "Goods at 2015 prices", world_goods_v),
    (None, "China", None),
    ("cng", "Goods", china_goods),
    ("cngv", "Goods at 2015 prices", china_goods_v),
    ("cn_sh", "Share of world GDP", china_share),
    (None, "Other economies", None),
    ("og", "Goods, all partners", others_goods),
    ("oc", "Goods with China", others_with_cn),
    ("oe", "Goods with each other", others_each),
    ("oev", "Goods with each other, 2015 prices", others_each_v),
    ("ocv", "Goods with China, 2015 prices", others_with_cn_v),
]
table = ["| % of GDP | 2006–08 | 2011–13 | 2022–24 | 2025 |", "|---|---:|---:|---:|---:|"]
TROWS = []
for k, lab, f in ROWS:
    if k is None:
        table.append(f"| **{lab}** | | | | |"); group = lab; continue
    cells = [put(f"{k}_{t}", mean(f, ys)) for t, ys in COLS]
    table.append(f"| {lab} | " + " | ".join(V[f"{k}_{t}"] for t, _ in COLS) + " |")
    TROWS.append([f"{group}: {lab}"] + [f"{mean(f, ys):.3f}" for _, ys in COLS])
V["table_windows"] = "\n".join(table)
for k, f in (("wg", world_goods), ("cng", china_goods), ("cngv", china_goods_v), ("oe", others_each), ("og", others_goods), ("oev", others_each_v), ("wgv", world_goods_v)):
    for y in (2006, 2008, 2015, 2016, END):
        put(f"{k}_{y}", f(y))
    put(f"{k}_w3", mean(f, W3))
# changes quoted in the text, from the rounded figures shown in the table
d = lambda k, t0, t1: r1(float(V[f"{k}_{t1}"]) - float(V[f"{k}_{t0}"]))
put("wg_fall", -d("wg", "a", "b")); put("wgv_fall", -d("wgv", "a", "b"))
put("oev_fall", -d("oev", "a", "b")); put("ocv_rise", d("ocv", "a", "b")); put("oc_rise", d("oc", "a", "b")); put("oe_fall", -d("oe", "a", "b"))
put("cng_fall", -d("cng", "a", "b")); put("cngv_fall", -d("cngv", "a", "b"))
put("cn_sh_x", r1(float(V["cn_sh_b"]) / float(V["cn_sh_a"])))
# the share of the others' fall with each other (2015 prices) that their rise with China offsets, from the table
put("ocv_offset", r1(100 * float(V["ocv_rise"]) / float(V["oev_fall"]), 0), 0)

# the world's goods share since 2015: the range and the average
S15 = tuple(range(2015, LATEST + 1))
lo, hi = min(S15, key=world_goods), max(S15, key=world_goods)
put("wg15_lo", world_goods(lo)); put("wg15_lo_year", lo, 0); put("wg15_hi", world_goods(hi)); put("wg15_hi_year", hi, 0)
put("wg_s", mean(world_goods, S15)); put("wgv_s", mean(world_goods_v, S15))
put("wg_2014", world_goods(2014))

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
# grouped by flow instead: goods trade with China at one end (counted at both ends) and among the others,
# % of world GDP, at 2015 prices
invc_v = lambda y: 100 * 2 * gv15(y, "CHN") / w(y, KGDP)
amg_v = lambda y: 100 * (gv15(y, "WLD") - 2 * gv15(y, "CHN")) / w(y, KGDP)
for y in PY_ALL:
    assert abs(invc_v(y) + amg_v(y) - world_goods_v(y)) < 1e-9
bt = ["| 2015 prices | World goods, start | End | Fall, points | China’s part | Others’ part |",
      "|---|---:|---:|---:|---:|---:|"]
BROWS, FLOW, OWN, WT, OTH = [], [], [], [], []
for tag, lab, A, B in BASES:
    a, b = r1(mean(world_goods_v, A)), r1(mean(world_goods_v, B))
    (pv, _), (pq, cq) = split(A, B), split(A, B, vol=True)
    fall = r1(a - b)
    put(f"bs_{tag}_fall", fall)
    for nm, pc in (("v", pv), ("q", pq)):
        put(f"bs_{tag}_{nm}_lo", r1(pc[0], 0), 0); put(f"bs_{tag}_{nm}_hi", r1(pc[1], 0), 0)
    # the others' part is 100 less China's, order by order
    put(f"bs_{tag}_o_lo", r1(100 - pq[1], 0), 0); put(f"bs_{tag}_o_hi", r1(100 - pq[0], 0), 0)
    assert abs(cq[2][0] - (100 - pq[1])) < 1e-9
    OWN += cq[0]; WT += cq[1]; OTH += cq[2]
    fl = 100 * (mean(amg_v, B) - mean(amg_v, A)) / (mean(world_goods_v, B) - mean(world_goods_v, A))
    FLOW.append(fl)
    bt.append(f"| {lab} | {a:.1f} | {b:.1f} | {fall:.1f} | {V[f'bs_{tag}_q_lo']}–{V[f'bs_{tag}_q_hi']}% | {V[f'bs_{tag}_o_lo']}–{V[f'bs_{tag}_o_hi']}% |")
    BROWS.append([lab, f"{mean(world_goods_v, A):.3f}", f"{mean(world_goods_v, B):.3f}", f"{pq[0]:.1f}", f"{pq[1]:.1f}",
                  f"{cq[0][0]:.1f}", f"{cq[0][1]:.1f}", f"{cq[1][0]:.1f}", f"{cq[1][1]:.1f}", f"{fl:.1f}",
                  f"{mean(world_goods, A):.3f}", f"{mean(world_goods, B):.3f}", f"{pv[0]:.1f}", f"{pv[1]:.1f}"])
V["table_bases"] = "\n".join(bt)
put("bsq_lo", min(float(V[f"bs_{t}_q_lo"]) for t, _, _, _ in BASES), 0)
put("bsq_hi", max(float(V[f"bs_{t}_q_hi"]) for t, _, _, _ in BASES), 0)
put("bso_lo", min(float(V[f"bs_{t}_o_lo"]) for t, _, _, _ in BASES), 0)
put("bso_hi", max(float(V[f"bs_{t}_o_hi"]) for t, _, _, _ in BASES), 0)
assert float(V["bso_lo"]) >= 45
put("own_lo", min(OWN), 0); put("own_hi", max(OWN), 0); put("wt_lo", min(WT), 0); put("wt_hi", max(WT), 0)
put("flow_lo", min(FLOW), 0); put("flow_hi", max(FLOW), 0)
assert min(FLOW) > 100        # by flow, trade among the others fell by more than the whole fall, on every base
put("invcv_a", mean(invc_v, WA)); put("invcv_b", mean(invc_v, WB)); put("amgv_a", mean(amg_v, WA)); put("amgv_b", mean(amg_v, WB))
# dollars, for the text: China's part on the five bases from 2006 (from 2005-07 the dollar fall is too small to divide)
vs = [float(V[f"bs_{t}_v_{e}"]) for t, _, _, _ in BASES[1:] for e in ("lo", "hi")]
put("bsv_lo", min(vs), 0); put("bsv_hi", max(vs), 0)
put("wg_0507", mean(world_goods, (2005, 2006, 2007)))
assert r1(mean(world_goods, (2005, 2006, 2007)) - mean(world_goods, WB)) < 1.0

# ---------- size: a gravity benchmark ----------
# if every economy trades with every other in proportion to its share of world output, an economy's trade/GDP
# scales with the share of world output outside it, 1 - s. From the rounded shares shown in the table:
s_a, s_b = float(V["cn_sh_a"]) / 100, float(V["cn_sh_b"]) / 100
put("oms_a", 1 - s_a, 3); put("oms_b", 1 - s_b, 3)
grav = r1(float(V["cng_a"]) * r1(1 - s_b, 3) / r1(1 - s_a, 3))
put("grav_cng_b", grav); put("grav_fall", r1(float(V["cng_a"]) - grav))
put("grav_pct", r1(100 * r1(float(V["cng_a"]) - grav) / float(V["cng_fall"]), 0), 0)

# ---------- China: prices against volume, and volumes by direction ----------
lv = math.log(float(V["cngv_b"]) / float(V["cngv_a"]))
lval = math.log(float(V["cng_b"]) / float(V["cng_a"]))
put("price_share", r1(100 * (1 - lv / lval), 0), 0)
exq, imq, rg = (lambda y: X[("CHN", y, QTY[0])]), (lambda y: X[("CHN", y, QTY[1])]), (lambda y: X[("CHN", y, KGDP)])
gr = lambda f, y0, y1: 100 * (f(y1) / f(y0) - 1)
put("ex_1525", gr(exq, 2015, LATEST)); put("im_1525", gr(imq, 2015, LATEST)); put("gdp_1525", gr(rg, 2015, LATEST))

# ---------- background: growth of world trade and output in volume (goods and services) ----------
def cagr(v0, v1, n):
    return 100 * ((v1 / v0) ** (1 / n) - 1)


tv = lambda y: sum(w(y, s) for s in KDT)
put("wtv_g_pre", cagr(tv(1990), tv(2008), 18)); put("wgv_g_pre", cagr(w(1990, KGDP), w(2008, KGDP), 18))
put("wtv_g_post", cagr(tv(2008), tv(END), END - 2008)); put("wgv_g_post", cagr(w(2008, KGDP), w(END, KGDP), END - 2008))
assert V["wtv_g_post"] == V["wgv_g_post"]                # the text says "both grew"

# ---------- the test: China's import volume against half its real GDP growth, and against its investment ----------
# Fails if, from 2025 to 2027, import volume grows by at least half as much as real GDP (in %) or at least as much as
# investment (gross capital formation at 2015 prices). Past record: every two-year span from 2005-07 to 2023-25.
inv = lambda y: X[("CHN", y, GCF)]
passes = lambda y: gr(imq, y, y + 2) < min(0.5 * gr(rg, y, y + 2), gr(inv, y, y + 2))
before = list(range(2005, 2020))        # spans 2005-07 ... 2019-21 (ending by 2021)
after = list(range(2020, LATEST - 1))   # spans 2020-22 ... 2023-25
assert len(before) == 15 and len(after) == 4
p_before = [y for y in before if passes(y)]
assert p_before == [2007, 2013, 2014, 2017], p_before
assert all(passes(y) for y in after)
put("n_before", len(before), 0); put("n_pass_before", len(p_before), 0); put("n_fail_before", len(before) - len(p_before), 0)
put("el_1719", gr(imq, 2017, 2019) / gr(rg, 2017, 2019), 2)
put("im_1719", gr(imq, 2017, 2019)); put("gdp_1719", gr(rg, 2017, 2019))
put("el_1521", gr(imq, 2015, 2021) / gr(rg, 2015, 2021), 2)
for y0, y1 in ((2015, 2021), (2021, LATEST), (2019, LATEST), (2015, LATEST), (2023, LATEST), (2022, LATEST), (2021, 2022)):
    t = f"{str(y0)[2:]}{str(y1)[2:]}"
    put(f"im_{t}", gr(imq, y0, y1)); put(f"inv_{t}", gr(inv, y0, y1)); put(f"gdp_{t}", gr(rg, y0, y1)); put(f"ex_{t}", gr(exq, y0, y1))
put("half_gdp_2325", 0.5 * gr(rg, 2023, LATEST))
put("im_2122_abs", -gr(imq, 2021, 2022)); assert gr(imq, 2021, 2022) < 0
# "about twice": investment's rise over 2019-25 against imports', from the figures shown
assert 1.9 <= float(V["inv_1925"]) / float(V["im_1925"]) <= 2.1
# "since 2021 they have lagged both"
assert gr(imq, 2021, LATEST) < min(gr(rg, 2021, LATEST), gr(inv, 2021, LATEST))
# the 2019-25 changes as printed must match the chart's end labels (index, 2019 = 100)
for k, f in (("im", imq), ("inv", inv), ("gdp", rg), ("ex", exq)):
    put(f"{k}_i25", 100 * f(LATEST) / f(2019))
    assert abs(float(V[f"{k}_i25"]) - 100 - float(V[f"{k}_1925"])) < 0.051
# gravity at 2015 prices: China's share of world GDP at 2015 prices on the windows
sv_a = r1(100 * mean(lambda y: cn(y, KGDP) / w(y, KGDP), WA)); sv_b = r1(100 * mean(lambda y: cn(y, KGDP) / w(y, KGDP), WB))
put("cn_shv_a", sv_a); put("cn_shv_b", sv_b)
put("omsv_a", 1 - sv_a / 100, 3); put("omsv_b", 1 - sv_b / 100, 3)
gv = r1(float(V["cngv_a"]) * r1(1 - sv_b / 100, 3) / r1(1 - sv_a / 100, 3))
put("grav_cngv_b", gv); put("gravv_fall", r1(float(V["cngv_a"]) - gv))
put("gravv_pct", r1(100 * r1(float(V["cngv_a"]) - gv) / float(V["cngv_fall"]), 0), 0)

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
write_csv("chart_goods_volume.csv", ["year", "world_goods_2015_prices", "china_goods_2015_prices", "others_with_each_other_2015_prices", "others_with_china_2015_prices"],
          [[y, fmt(world_goods_v(y)), fmt(china_goods_v(y)), fmt(others_each_v(y)), fmt(others_with_cn_v(y))] for y in YR])
write_csv("chart_china_volumes.csv", ["year", "import_volume_2019_100", "investment_2019_100", "real_gdp_2019_100", "export_volume_2019_100"],
          [[y, fmt(100 * imq(y) / imq(2019)), fmt(100 * inv(y) / inv(2019)), fmt(100 * rg(y) / rg(2019)), fmt(100 * exq(y) / exq(2019))] for y in range(2015, LATEST + 1)])
write_csv("spark_world_goods.csv", ["year", "world_goods"], [[y, fmt(world_goods(y))] for y in range(2006, LATEST + 1)])
write_csv("table_windows.csv", ["series_pct_of_gdp", "average_2006_2008", "average_2011_2013", "average_2022_2024", "year_2025"], TROWS)
write_csv("table_bases.csv", ["start_to_end", "world_goods_2015_prices_start", "world_goods_2015_prices_end", "china_part_lo", "china_part_hi",
                              "china_own_ratio_lo", "china_own_ratio_hi", "china_weight_lo", "china_weight_hi", "among_others_by_flow",
                              "world_goods_dollars_start", "world_goods_dollars_end", "china_part_dollars_lo", "china_part_dollars_hi"], BROWS)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for k in sorted(V):
    if not k.startswith("table"):
        print(f"{k:22s} {V[k]}")
print(V["table_windows"]); print(V["table_bases"])

#!/usr/bin/env python3
"""Is the world really trading less, or only trading fewer goods?  (draft v9, 18 December 2026)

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
GFCF = "NE.GDI.TOTL.KD"   # gross capital formation, constant 2015 US$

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


for y in range(2005, LATEST + 1):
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
    sh = (lambda y: cn(y, KGDP) / w(y, KGDP)) if vol else (lambda y: cn(y, GDP) / w(y, GDP))
    o, c = (others_goods_v, china_goods_v) if vol else (others_goods, china_goods)
    (s0, o0, c0), (s1, o1, c1) = [(mean(sh, ys), mean(o, ys), mean(c, ys)) for ys in (A, B)]
    tot = ((1 - s1) * o1 + s1 * c1) - ((1 - s0) * o0 + s0 * c0)
    one = [s0 * (c1 - c0), (s1 - s0) * (c1 - o1), (1 - s0) * (o1 - o0)]
    two = [s1 * (c1 - c0), (s1 - s0) * (c0 - o0), (1 - s1) * (o1 - o0)]
    assert abs(sum(one) - tot) < 1e-9 and abs(sum(two) - tot) < 1e-9
    pc = sorted(100 * (p[0] + p[1]) / tot for p in (one, two))
    return pc


BASES = [  # tag, label, start, end
    ("0507", "2005–07 to 2022–24", (2005, 2006, 2007), WB),
    ("ab", "2006–08 to 2022–24", WA, WB),
    ("a3", "2006–08 to 2023–25", WA, W3),
    ("m3", "2011–13 to 2023–25", WM, W3),
    ("0824", "2008 to 2024", (2008,), (END,)),
    ("0825", "2008 to 2025", (2008,), (LATEST,)),
]
bt = ["| Start to end | World goods, start | End | Fall, points | China’s part, value | China’s part, 2015 prices |",
      "|---|---:|---:|---:|---:|---:|"]
BROWS = []
for tag, lab, A, B in BASES:
    a, b = r1(mean(world_goods, A)), r1(mean(world_goods, B))
    pv, pq = split(A, B), split(A, B, vol=True)
    fall = r1(a - b)
    put(f"bs_{tag}_fall", fall)
    for nm, pc in (("v", pv), ("q", pq)):
        put(f"bs_{tag}_{nm}_lo", r1(pc[0], 0), 0); put(f"bs_{tag}_{nm}_hi", r1(pc[1], 0), 0)
    cell = lambda nm: f"{V[f'bs_{tag}_{nm}_lo']}–{V[f'bs_{tag}_{nm}_hi']}%"
    bt.append(f"| {lab} | {a:.1f} | {b:.1f} | {fall:.1f} | {cell('v')} | {cell('q')} |")
    BROWS.append([lab, f"{mean(world_goods, A):.3f}", f"{mean(world_goods, B):.3f}", f"{pv[0]:.1f}", f"{pv[1]:.1f}", f"{pq[0]:.1f}", f"{pq[1]:.1f}"])
V["table_bases"] = "\n".join(bt)
# the 2005-07 base: a fall too small to divide
assert r1(mean(world_goods, (2005, 2006, 2007)) - mean(world_goods, WB)) < 1.0
# at 2015 prices China's part runs from about a third to just over a half on every base (the 2005-07 base included:
# in volume its fall, unlike the dollar fall, is not small)
qs_lo = [float(V[f"bs_{t}_q_lo"]) for t, _, _, _ in BASES]; qs_hi = [float(V[f"bs_{t}_q_hi"]) for t, _, _, _ in BASES]
put("bsq_lo", min(qs_lo), 0); put("bsq_hi", max(qs_hi), 0)
assert 33 <= min(qs_lo) and max(qs_hi) <= 56
put("wgv_0507", mean(world_goods_v, (2005, 2006, 2007)))
vs = [float(V[f"bs_{t}_v_{e}"]) for t, _, _, _ in BASES[1:] for e in ("lo", "hi")]
put("bsv_lo", min(vs), 0); put("bsv_hi", max(vs), 0)

# grouped by flow instead: goods trade with China at one end (counted at both ends) and among the others, % of world GDP
invc = lambda y: 100 * 2 * sum(cn(y, s) for s in GOODS) / w(y, GDP)
amg = lambda y: 100 * (sum(w(y, s) for s in GOODS) - 2 * sum(cn(y, s) for s in GOODS)) / w(y, GDP)
put("invc_a", mean(invc, WA)); put("invc_b", mean(invc, WB)); put("amg_a", mean(amg, WA)); put("amg_b", mean(amg, WB))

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
put("ex_0815", gr(exq, 2008, 2015)); put("im_0815", gr(imq, 2008, 2015)); put("gdp_0815", gr(rg, 2008, 2015))
put("ex_2025", exq(LATEST)); put("im_2025", imq(LATEST)); put("gdpi_2025", 100 * rg(LATEST) / rg(2015))
# two-year spans since 2015: in which did import volume grow at least as fast as real GDP?
spans = list(range(2015, LATEST - 1))                    # 2015-17 ... 2023-25
assert len(spans) == 9                                   # the text says "nine"
im_fast = [y for y in spans if gr(imq, y, y + 2) >= gr(rg, y, y + 2)]
assert im_fast == [2016, 2019], im_fast
put("n_spans", len(spans), 0)
put("imfast_1", f"{im_fast[0]}–{str(im_fast[0] + 2)[2:]}"); put("imfast_2", f"{im_fast[1]}–{str(im_fast[1] + 2)[2:]}")
put("im_1618", gr(imq, 2016, 2018)); put("gdp_1618", gr(rg, 2016, 2018))
put("im_1921", gr(imq, 2019, 2021)); put("gdp_1921", gr(rg, 2019, 2021))
put("im_2325", gr(imq, 2023, LATEST)); put("gdp_2325", gr(rg, 2023, LATEST))

# ---------- background: growth of world trade and output in volume (goods and services) ----------
def cagr(v0, v1, n):
    return 100 * ((v1 / v0) ** (1 / n) - 1)


tv = lambda y: sum(w(y, s) for s in KDT)
put("wtv_g_pre", cagr(tv(1990), tv(2008), 18)); put("wgv_g_pre", cagr(w(1990, KGDP), w(2008, KGDP), 18))
put("wtv_g_post", cagr(tv(2008), tv(END), END - 2008)); put("wgv_g_post", cagr(w(2008, KGDP), w(END, KGDP), END - 2008))
assert V["wtv_g_post"] == V["wgv_g_post"]                # the text says "both grew"

# ---------- the test: China's import volume against its real GDP and its investment ----------
# Fails if, from 2025 to 2027, import volume grows at least as fast as real GDP or as investment (gross capital
# formation at 2015 prices), whichever grew less. Past record: every two-year span since 2015.
inv = lambda y: X[("CHN", y, GFCF)]
bench = lambda y0, y1: min(gr(rg, y0, y1), gr(inv, y0, y1))
fail_spans = [y for y in spans if gr(imq, y, y + 2) >= bench(y, y + 2)]
assert fail_spans == [2016, 2019], fail_spans
put("n_fail", len(fail_spans), 0)
for y0, y1 in ((2015, 2021), (2021, LATEST), (2015, LATEST), (2008, 2015)):
    t = f"{str(y0)[2:]}{str(y1)[2:]}"
    put(f"im_{t}", gr(imq, y0, y1)); put(f"inv_{t}", gr(inv, y0, y1)); put(f"gdp_{t}", gr(rg, y0, y1)); put(f"ex_{t}", gr(exq, y0, y1))
put("inv_1618", gr(inv, 2016, 2018)); put("inv_1921", gr(inv, 2019, 2021)); put("inv_2325", gr(inv, 2023, LATEST))
# since 2021 import volume has grown more slowly than both in every two-year span
assert all(gr(imq, y, y + 2) < bench(y, y + 2) for y in range(2020, LATEST - 1))
# the 2021-25 changes as printed must match the chart's end labels (index, 2021 = 100)
for k, f in (("im", imq), ("inv", inv), ("gdp", rg)):
    put(f"{k}_i25", 100 * f(LATEST) / f(2021)); put(f"{k}_i15", 100 * f(2015) / f(2021))
    assert abs(float(V[f"{k}_i25"]) - 100 - float(V[f"{k}_2125"])) < 0.051
put("im_2125_abs", -float(V["im_2125"]))
assert float(V["im_2125"]) < 0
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
write_csv("chart_china_volumes.csv", ["year", "import_volume_2021_100", "investment_2021_100", "real_gdp_2021_100", "export_volume_2021_100"],
          [[y, fmt(100 * imq(y) / imq(2021)), fmt(100 * inv(y) / inv(2021)), fmt(100 * rg(y) / rg(2021)), fmt(100 * exq(y) / exq(2021))] for y in range(2015, LATEST + 1)])
write_csv("spark_world_goods.csv", ["year", "world_goods"], [[y, fmt(world_goods(y))] for y in range(2006, LATEST + 1)])
write_csv("table_windows.csv", ["series_pct_of_gdp", "average_2006_2008", "average_2011_2013", "average_2022_2024", "year_2025"], TROWS)
write_csv("table_bases.csv", ["start_to_end", "world_goods_start", "world_goods_end", "china_part_value_lo", "china_part_value_hi",
                              "china_part_2015_prices_lo", "china_part_2015_prices_hi"], BROWS)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for k in sorted(V):
    if not k.startswith("table"):
        print(f"{k:22s} {V[k]}")
print(V["table_windows"]); print(V["table_bases"])

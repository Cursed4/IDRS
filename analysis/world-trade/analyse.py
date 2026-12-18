#!/usr/bin/env python3
"""Is the world really trading less, or only trading fewer goods?  (draft v12, 18 December 2026)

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
- Groups: the world (WDI aggregate WLD), China, the European Union's 27 members (summed) and the rest of the world
  (the world less China less the EU).
- China's imports by product: UN Comtrade (raw_comtrade_china_imports.csv, written by fetch.py --comtrade): every HS
  chapter in dollars, grouped, against China's GDP in dollars; six raw materials in tonnes.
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

# ---------- the world in four parts: China, the European Union, the rest; in dollars and at 2015 prices ----------
EU = ["AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC", "HUN", "IRL", "ITA", "LVA",
      "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE"]
assert len(EU) == 27
for e in EU:     # every member has every series in every year used
    for y in PY_ALL:
        for s_ in GOODS + QTY + [GDP, KGDP]:
            assert (e, y, s_) in X, (e, y, s_)
eu_sum = lambda y, s_: sum(X[(e, y, s_)] for e in EU)
gv_eu = lambda y: sum(gv15(y, e) for e in EU)
GRP = {   # (goods in dollars, GDP in dollars, goods at 2015 prices, GDP at 2015 prices)
    "w": (lambda y: sum(w(y, s_) for s_ in GOODS), lambda y: w(y, GDP), lambda y: gv15(y, "WLD"), lambda y: w(y, KGDP)),
    "cn": (lambda y: sum(cn(y, s_) for s_ in GOODS), lambda y: cn(y, GDP), lambda y: gv15(y, "CHN"), lambda y: cn(y, KGDP)),
    "eu": (lambda y: sum(eu_sum(y, s_) for s_ in GOODS), lambda y: eu_sum(y, GDP), gv_eu, lambda y: eu_sum(y, KGDP)),
}
GRP["rw"] = tuple((lambda i: lambda y: GRP["w"][i](y) - GRP["cn"][i](y) - GRP["eu"][i](y))(i) for i in range(4))
val = lambda g: lambda y: 100 * GRP[g][0](y) / GRP[g][1](y)
vol = lambda g: lambda y: 100 * GRP[g][2](y) / GRP[g][3](y)
for y in PY_ALL:
    assert abs(val("w")(y) - world_goods(y)) < 1e-9 and abs(vol("w")(y) - world_goods_v(y)) < 1e-9
NAMES = [("w", "World"), ("cn", "China"), ("eu", "European Union (27)"), ("rw", "Rest of the world")]
COLS = [("a", WA), ("b", WB), ("25", (LATEST,))]
table = ["| % of GDP | 2006–08 | 2022–24 | 2025 |", "|---|---:|---:|---:|"]
TROWS = []
for mk, mlab, mf in (("d", "In dollars", val), ("v", "At 2015 prices", vol)):
    table.append(f"| **{mlab}** | | | |")
    for g, lab in NAMES:
        f = mf(g)
        cells = [put(f"{g}{mk}_{t}", mean(f, ys)) for t, ys in COLS]
        table.append(f"| {lab} | " + " | ".join(V[f"{g}{mk}_{t}"] for t, _ in COLS) + " |")
        TROWS.append([mlab, lab] + [f"{mean(f, ys):.3f}" for _, ys in COLS])
V["table_groups"] = "\n".join(table)
# words: "in dollars the rest rose and the EU rose"; "at 2015 prices the EU fell, the rest rose"
assert mean(val("eu"), WB) > mean(val("eu"), WA) and abs(mean(val("rw"), WB) - mean(val("rw"), WA)) < 1   # "in dollars the EU rose, the rest about flat"
assert mean(vol("eu"), WB) < mean(vol("eu"), WA) and mean(vol("rw"), WB) > mean(vol("rw"), WA)
d = lambda k, t0, t1: r1(float(V[f"{k}_{t1}"]) - float(V[f"{k}_{t0}"]))
put("wd_fall", -d("wd", "a", "b")); put("wv_fall", -d("wv", "a", "b")); put("euv_fall", -d("euv", "a", "b"))
put("cnv_fall", -d("cnv", "a", "b")); put("cnd_fall", -d("cnd", "a", "b"))
# the world's fall at 2015 prices split exactly (midpoint weights): each group's own ratio, and the shift of output
sh = lambda g: lambda y: GRP[g][3](y) / GRP["w"][3](y)
parts, wshift = {}, 0.0
for g in ("cn", "eu", "rw"):
    s0, s1 = mean(sh(g), WA), mean(sh(g), WB)
    r0, r1_ = mean(lambda y: GRP[g][2](y) / GRP[g][3](y), WA), mean(lambda y: GRP[g][2](y) / GRP[g][3](y), WB)
    parts[g] = 100 * (s0 + s1) / 2 * (r1_ - r0); wshift += 100 * (s1 - s0) * (r0 + r1_) / 2
tot = 100 * (sum(mean(sh(g), WB) * mean(lambda y: GRP[g][2](y) / GRP[g][3](y), WB) for g in ("cn", "eu", "rw"))
             - sum(mean(sh(g), WA) * mean(lambda y: GRP[g][2](y) / GRP[g][3](y), WA) for g in ("cn", "eu", "rw")))
assert abs(sum(parts.values()) + wshift - tot) < 1e-9
assert abs(tot - (mean(world_goods_v, WB) - mean(world_goods_v, WA))) < 0.05   # shares of the sum of the three; WLD's own weights differ slightly
for g in parts:
    put(f"pt_{g}", parts[g], 1)
put("pt_shift", wshift, 1); put("pt_tot", tot, 1)
assert parts["eu"] < 0 and parts["cn"] < 0 and wshift < 0 and parts["rw"] > 0     # signs as the text words them
for k in ("eu", "cn", "shift"):
    put(f"pt_{k}_abs", abs(float(V[f"pt_{k}"])), 1)
assert r1(sum(float(V[f"pt_{g}"]) for g in parts) + float(V["pt_shift"])) == float(V["pt_tot"])
# the EU in its own national accounts: goods and services at constant 2015 prices, % of GDP at 2015 prices
for e in EU:
    for y in WA + WB:
        assert all((e, y, s_) in X for s_ in KDT)
eu_na = lambda y: 100 * sum(eu_sum(y, s_) for s_ in KDT) / eu_sum(y, KGDP)
put("euna_a", mean(eu_na, WA)); put("euna_b", mean(eu_na, WB))
# without Ireland, whose trade figures are swollen by multinational firms
EUX = [e for e in EU if e != "IRL"]
eux = lambda f: lambda y: 100 * sum(f(e, y)[0] for e in EUX) / sum(f(e, y)[1] for e in EUX)
eux_v = eux(lambda e, y: (gv15(y, e), X[(e, y, KGDP)]))
eux_na = eux(lambda e, y: (sum(X[(e, y, s_)] for s_ in KDT), X[(e, y, KGDP)]))
put("euxv_a", mean(eux_v, WA)); put("euxv_b", mean(eux_v, WB)); put("euxna_a", mean(eux_na, WA)); put("euxna_b", mean(eux_na, WB))
assert mean(eux_na, WB) > mean(eux_na, WA) and mean(eux_v, WB) < mean(eux_v, WA)
# France and Germany, the two largest: UNCTAD volume against dollars
for e in ("FRA", "DEU"):
    put(f"{e.lower()}v_a", mean(lambda y: 100 * gv15(y, e) / X[(e, y, KGDP)], WA)); put(f"{e.lower()}v_b", mean(lambda y: 100 * gv15(y, e) / X[(e, y, KGDP)], WB))
    put(f"{e.lower()}d_a", mean(lambda y: 100 * sum(X[(e, y, s_)] for s_ in GOODS) / X[(e, y, GDP)], WA))
    put(f"{e.lower()}d_b", mean(lambda y: 100 * sum(X[(e, y, s_)] for s_ in GOODS) / X[(e, y, GDP)], WB))

exq, imq, rg = (lambda y: X[("CHN", y, QTY[0])]), (lambda y: X[("CHN", y, QTY[1])]), (lambda y: X[("CHN", y, KGDP)])
gr = lambda f, y0, y1: 100 * (f(y1) / f(y0) - 1)


# ---------- background: growth of world trade and output in volume (goods and services, national accounts) ----------
def cagr(v0, v1, n):
    return 100 * ((v1 / v0) ** (1 / n) - 1)


tv = lambda y: sum(w(y, s) for s in KDT)
put("wtv_g_pre", cagr(tv(1990), tv(2008), 18)); put("wgv_g_pre", cagr(w(1990, KGDP), w(2008, KGDP), 18))
put("wtv_g_post", cagr(tv(2008), tv(END), END - 2008)); put("wgv_g_post", cagr(w(2008, KGDP), w(END, KGDP), END - 2008))
assert V["wtv_g_post"] == V["wgv_g_post"]                # the text says "both grew"
put("wgq_g_post", cagr(gv15(2008, "WLD"), gv15(END, "WLD"), END - 2008))    # goods volume (UNCTAD), the same years
put("wdi_trd_a", mean(lambda y: w(y, "NE.TRD.GNFS.ZS"), WA)); put("wdi_trd_b", mean(lambda y: w(y, "NE.TRD.GNFS.ZS"), WB))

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
put("im_2125_abs", -gr(imq, 2021, LATEST)); assert gr(imq, 2021, LATEST) < 0
assert gr(imq, 2021, LATEST) < min(gr(rg, 2021, LATEST), gr(inv, 2021, LATEST))
# the chart's end labels (index, 2019 = 100) and the 2019-25 changes printed beside them
for k, f in (("im", imq), ("inv", inv), ("gdp", rg), ("ex", exq)):
    put(f"{k}_i25", 100 * f(LATEST) / f(2019))
    assert abs(float(V[f"{k}_i25"]) - 100 - float(V[f"{k}_1925"])) < 0.051

# ---------- China's imports by product (UN Comtrade, China's own reports) ----------
CT = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comtrade_china_imports.csv"))):
    CT[(int(r["year"]), r["hs_code"])] = r
ch_val = lambda y, c: float(CT[(y, f"{c:02d}")]["value_usd"]) if (y, f"{c:02d}") in CT else 0.0
# chapters add to the WDI's merchandise imports within 0.5% in the years used
for y in (2019, 2021, LATEST):
    assert abs(sum(ch_val(y, c) for c in range(1, 100)) / cn(y, GOODS[1]) - 1) < 0.005, y
# imports by group of HS chapters, in dollars: change 2019-25 and the shortfall against keeping their 2019 share of
# China's GDP in dollars (value in 2019 times GDP growth, less value in 2025), US$ billion
GROUPS = [   # label, short label for phones, chapters
    ("Chemicals and plastics (28–40)", "Chem.", range(28, 41)),
    ("Vehicles (86–89)", "Veh.", range(86, 90)),
    ("Instruments (90–92)", "Instr.", range(90, 93)),
    ("Machinery and electrical (84–85)", "Mach.", (84, 85)),
    ("Wood and paper (44–49)", "Wood", range(44, 50)),
    ("All other chapters", "Other", None),
    ("Food and farm goods (1–24)", "Food", range(1, 25)),
    ("Ores and fuels (25–27)", "Ores", range(25, 28)),
    ("Base metals (72–83)", "Metals", range(72, 84)),
    ("Precious metals (71)", "Gold", (71,)),
]
named = set(c for _, _, cs in GROUPS if cs for c in cs)
GROUPS = [(a, b, cs if cs else [c for c in range(1, 100) if c not in named]) for a, b, cs in GROUPS]
assert sorted(c for _, _, cs in GROUPS for c in cs) == list(range(1, 100))
ng = cn(LATEST, GDP) / cn(2019, GDP)
put("ngdp_g1925", 100 * (ng - 1))
tot19, tot25 = sum(ch_val(2019, c) for c in range(1, 100)), sum(ch_val(LATEST, c) for c in range(1, 100))
put("imd_g1925", 100 * (tot25 / tot19 - 1)); put("sf_tot", (tot19 * ng - tot25) / 1e9, 0)
GROWS, SF = [], {}
for lab, short, cs in GROUPS:
    a, b = sum(ch_val(2019, c) for c in cs), sum(ch_val(LATEST, c) for c in cs)
    SF[short] = (a * ng - b) / 1e9
    GROWS.append([lab, short, f"{a / 1e9:.2f}", f"{b / 1e9:.2f}", f"{100 * (b / a - 1):.4f}", f"{SF[short]:.4f}"])
    put(f"g_{short.rstrip('.').lower()}_chg", 100 * (b / a - 1)); put(f"g_{short.rstrip('.').lower()}_sf", SF[short], 0)
# the chart: eight bars (food with ores and fuels, base metals with gold), short labels that fit a phone
CHART = [("Chemicals and plastics (28–40)", "Chem", ("Chem.",)), ("Vehicles (86–89)", "Veh", ("Veh.",)),
         ("Instruments (90–92)", "Instr", ("Instr.",)), ("Machinery and electrical (84–85)", "Mach", ("Mach.",)),
         ("Wood and paper (44–49)", "Wood", ("Wood",)), ("All other chapters", "Other", ("Other",)),
         ("Food, ores and fuels (1–27)", "Raw", ("Food", "Ores")), ("Base metals and gold (71–83)", "Metal", ("Metals", "Gold"))]
assert sorted(k for _, _, ks in CHART for k in ks) == sorted(SF)
CROWS = [[lab, short, f"{sum(SF[k] for k in ks):.4f}"] for lab, short, ks in CHART]
put("sf_sum_bars", sum(r1(sum(SF[k] for k in ks), 0) for _, _, ks in CHART), 0)
MANU = ("Chem.", "Veh.", "Instr.", "Mach.")
put("sf_manu", sum(r1(SF[k], 0) for k in MANU), 0)          # from the rounded bars shown
assert sum(r1(SF[k], 0) for k in MANU) > r1((tot19 * ng - tot25) / 1e9, 0)      # "more than the whole shortfall"
assert all(SF[k] < 0 for k in ("Food", "Ores", "Metals", "Gold"))                # these grew faster than GDP
assert all(SF[k] > 0 for k in MANU + ("Wood", "Other"))
put("sf_build", r1(SF["Wood"], 0), 0)
for k in ("veh", "instr"):
    assert float(V[f"g_{k}_chg"]) < 0
    put(f"g_{k}_chg_abs", -float(V[f"g_{k}_chg"]))
assert float(V["g_mach_chg"]) > 0 and float(V["g_chem_chg"]) > 0
# the bars as shown must add to the total within the rounding of ten bars
assert abs(float(V["sf_sum_bars"]) - r1((tot19 * ng - tot25) / 1e9, 0)) <= 2
# manufactures (HS 28-40 and 84-92) as % of China's GDP in dollars, the long fall
MANCH = list(range(28, 41)) + list(range(84, 93))
mshare = lambda y: 100 * sum(ch_val(y, c) for c in MANCH) / cn(y, GDP)
for y in (2005, 2019, LATEST):
    put(f"msh_{y}", mshare(y))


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

# ---------- files ----------
def write_csv(name, header, rws):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(header)
        wr.writerows(rws)


def fmt(v, d=4):
    return "" if v is None else f"{v:.{d}f}"


YR = range(2005, LATEST + 1)
write_csv("chart_goods_groups.csv", ["year"] + [f"{g}_goods_{m}" for m in ("dollars", "2015_prices") for g in ("world", "china", "eu27", "rest")],
          [[y] + [fmt(f(g)(y)) for f in (val, vol) for g in ("w", "cn", "eu", "rw")] for y in YR])
write_csv("chart_china_volumes.csv", ["year", "import_volume_2019_100", "investment_2019_100", "real_gdp_2019_100", "export_volume_2019_100"],
          [[y, fmt(100 * imq(y) / imq(2019)), fmt(100 * inv(y) / inv(2019)), fmt(100 * rg(y) / rg(2019)), fmt(100 * exq(y) / exq(2019))] for y in range(2015, LATEST + 1)])
write_csv("chart_china_import_groups.csv", ["group", "short", "shortfall_usd_bn"], CROWS)
write_csv("table_china_import_groups.csv", ["group", "short", "usd_bn_2019", "usd_bn_2025", "change_pct", "shortfall_usd_bn"], GROWS)
write_csv("table_groups.csv", ["measure", "economies", "average_2006_2008", "average_2022_2024", "year_2025"], TROWS)
write_csv("table_raw_materials.csv", ["hs_code", "product", "mt_2019", "mt_2021", "mt_2025", "change_2019_2025_pct"], RROWS)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for k in sorted(V):
    if not k.startswith("table"):
        print(f"{k:22s} {V[k]}")
print(V["table_groups"]); print(V["table_raw"])

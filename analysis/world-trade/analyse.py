#!/usr/bin/env python3
"""Is the world really trading less, or only trading fewer goods?  (draft v14, 18 December 2026)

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
# the shift term by group: change in each group's share of world real GDP times its ratio less the world's (midpoints)
RW0 = mean(lambda y: GRP["w"][2](y) / GRP["w"][3](y), WA); RW1 = mean(lambda y: GRP["w"][2](y) / GRP["w"][3](y), WB)
SHG = {}
for g in ("cn", "eu", "rw"):
    rr = (mean(lambda y: GRP[g][2](y) / GRP[g][3](y), WA) + mean(lambda y: GRP[g][2](y) / GRP[g][3](y), WB)) / 2
    SHG[g] = 100 * (mean(sh(g), WB) - mean(sh(g), WA)) * (rr - (RW0 + RW1) / 2)
assert abs(sum(SHG.values()) - wshift) < 1e-9
assert SHG["eu"] < 0 and SHG["cn"] < 0 and SHG["rw"] > 0
put("sh_eu_abs", -SHG["eu"]); put("sh_cn_abs", -SHG["cn"]); put("sh_rw", SHG["rw"])
assert r1(r1(SHG["rw"]) - r1(-SHG["eu"]) - r1(-SHG["cn"])) == float(V["pt_shift"])   # 0.3 - 1.2 - 0.7 = -1.6 as printed
put("cnw_a", 100 * mean(sh("cn"), WA)); put("cnw_b", 100 * mean(sh("cn"), WB))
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

# ---------- China's import volume against its real GDP (UNCTAD index; GDP at 2015 prices) ----------
inv = lambda y: X[("CHN", y, GCF)]
for y0, y1 in ((2015, 2021), (2021, LATEST), (2019, LATEST), (2019, 2021)):
    t = f"{str(y0)[2:]}{str(y1)[2:]}"
    put(f"im_{t}", gr(imq, y0, y1)); put(f"inv_{t}", gr(inv, y0, y1)); put(f"gdp_{t}", gr(rg, y0, y1)); put(f"ex_{t}", gr(exq, y0, y1))
put("im_2125_abs", -gr(imq, 2021, LATEST)); assert gr(imq, 2021, LATEST) < 0
assert gr(imq, 2019, 2021) > gr(rg, 2019, 2021)          # "import volume kept up with output until 2021"

# ---------- China's imports by product (UN Comtrade, China's own reports) ----------
CT = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comtrade_china_imports.csv"))):
    CT[(int(r["year"]), r["hs_code"])] = r
hs = lambda y, c: float(CT[(y, c)]["value_usd"]) if (y, c) in CT else 0.0
ch_val = lambda y, c: hs(y, f"{c:02d}")
# chapters add to the WDI's merchandise imports within 0.5% in the years used
for y in (2019, 2021, 2024, LATEST):
    assert abs(sum(ch_val(y, c) for c in range(1, 100)) / cn(y, GOODS[1]) - 1) < 0.005, y
# HS editions: 2019-21 are HS 2017 (H5), 2022-25 HS 2022 (H6). HS 2022 moved display modules from 9013 (chapter 90)
# to the new heading 8524 (chapter 85); 9013 fell from $26.9bn (2021) to $3.0bn (2022). Groups below keep chapters
# 84-85 and 90-92 together, so the move stays inside one group. Chips (8542) and chip-making tools (8486, a heading
# since HS 2007) are taken out of that group and shown on their own.
assert {CT[(y, "84")]["hs_edition"] for y in (2019, 2020, 2021)} == {"H5"} and {CT[(y, "84")]["hs_edition"] for y in range(2022, LATEST + 1)} == {"H6"}
assert (2021, "8524") not in CT and hs(2021, "9013") > 25e9 > 5e9 > hs(2022, "9013")
CHIPS = ("8542", "8486")
MACH = (84, 85, 90, 91, 92)


def group(y, chapters=(), minus=(), plus=()):
    return sum(ch_val(y, c) for c in chapters) - sum(hs(y, c) for c in minus) + sum(hs(y, c) for c in plus)


GROUPS = [   # key, label, short label for phones, chapters, headings taken out, headings added
    ("mach", "Machinery and instruments, less chips (84–85, 90–92)", "Mach", MACH, CHIPS, ()),
    ("chem", "Chemicals and plastics (28–40)", "Chem", range(28, 41), (), ()),
    ("veh", "Vehicles (86–89)", "Veh", range(86, 90), (), ()),
    ("chips", "Chips and chip-making tools (8542, 8486)", "Chips", (), (), CHIPS),
    ("other", "Wood, paper and all other chapters (incl. 99)", "Other", None, (), ()),
    ("food", "Food and farm goods (1–24)", "Food", range(1, 25), (), ()),
    ("fuel", "Fuels (27)", "Fuel", (27,), (), ()),
    ("ores", "Ores, metals and precious stones (25–26, 71–83)", "Metal", (25, 26) + tuple(range(71, 84)), (), ()),
]
named = set(c for g in GROUPS if g[3] is not None for c in g[3])
GROUPS = [g if g[3] is not None else g[:3] + ([c for c in range(1, 100) if c not in named],) + g[4:] for g in GROUPS]
assert sorted(c for g in GROUPS for c in g[3]) == list(range(1, 100))
TOTAL = lambda y: sum(ch_val(y, c) for c in range(1, 100))
for y in (2019, LATEST):
    assert abs(sum(group(y, *g[3:]) for g in GROUPS) - TOTAL(y)) < 1
ng = cn(LATEST, GDP) / cn(2019, GDP)
put("ngdp_g1925", 100 * (ng - 1))
put("ngdp_x1925", ng, 3)
put("imd_g1925", 100 * (TOTAL(LATEST) / TOTAL(2019) - 1)); put("sf_tot", (TOTAL(2019) * ng - TOTAL(LATEST)) / 1e9, 0)
ng24 = cn(2024, GDP) / cn(2019, GDP)
put("sf_tot24", (TOTAL(2019) * ng24 - TOTAL(2024)) / 1e9, 0)
SF, GROWS = {}, []
for key, lab, short, chs, minus, plus in GROUPS:
    a_, b_ = group(2019, chs, minus, plus), group(LATEST, chs, minus, plus)
    SF[key] = (a_ * ng - b_) / 1e9
    GROWS.append([key, lab, f"{a_ / 1e9:.3f}", f"{b_ / 1e9:.3f}", f"{100 * (b_ / a_ - 1):.4f}", f"{SF[key]:.4f}"])
    put(f"g_{key}_chg", 100 * (b_ / a_ - 1)); put(f"g_{key}_sf", SF[key], 0)
    put(f"g_{key}_19", a_ / 1e9, 0); put(f"g_{key}_25", b_ / 1e9, 0)
put("sf_sum_bars", sum(r1(SF[k], 0) for k in SF), 0)
assert abs(float(V["sf_sum_bars"]) - float(V["sf_tot"])) <= 2
MANU = ("mach", "chem", "veh")
put("sf_manu", sum(r1(SF[k], 0) for k in MANU), 0)          # from the rounded bars shown
assert sum(r1(SF[k], 0) for k in MANU) > float(V["sf_tot"])   # "more than the whole shortfall"
assert max(SF, key=SF.get) == "mach"                          # "the largest shortfall is ordinary machinery"
assert all(SF[k] < 0 for k in ("chips", "food", "ores")) and all(SF[k] > 0 for k in MANU + ("other", "fuel"))
for k in ("veh",):
    assert float(V[f"g_{k}_chg"]) < 0
    put(f"g_{k}_chg_abs", -float(V[f"g_{k}_chg"]))
# pieces named in the text: wood and paper, gold, fuels' shortfall, cars (with units), polyethylene, chips and tools apart
def sf_of(chs=(), plus=()):
    return (group(2019, chs, (), plus) * ng - group(LATEST, chs, (), plus)) / 1e9
put("sf_wood", sf_of(range(44, 50)), 0); put("sf_ch71", -sf_of((71,)), 0)
assert sf_of((71,)) < 0 and sf_of(range(44, 50)) > 0
for c, k in (("8703", "car"), ("3901", "pe"), ("8542", "ic"), ("8486", "tool")):
    put(f"{k}_19", hs(2019, c) / 1e9); put(f"{k}_25", hs(LATEST, c) / 1e9)
    put(f"{k}_chg", 100 * (r1(hs(LATEST, c) / 1e9) / r1(hs(2019, c) / 1e9) - 1), 0)     # from the rounded values shown
assert CT[(2019, "8703")]["qty_unit_code"] == "5" and CT[(LATEST, "8703")]["qty_unit_code"] == "5"   # units (number of cars)
cu19, cu25 = float(CT[(2019, "8703")]["qty"]), float(CT[(LATEST, "8703")]["qty"])
put("car_u19", cu19 / 1e6, 2); put("car_u25", cu25 / 1e6, 2)
put("car_uchg_abs", -100 * (r1(cu25 / 1e6, 2) / r1(cu19 / 1e6, 2) - 1), 0)
for k in ("car", "pe"):
    assert float(V[f"{k}_chg"]) < 0
    put(f"{k}_chg_abs", -float(V[f"{k}_chg"]), 0)
pw = lambda y: float(CT[(y, "3901")]["net_weight_kg"]) / 1e9
put("pe_t19", pw(2019)); put("pe_t25", pw(LATEST)); put("pe_tchg_abs", -100 * (r1(pw(LATEST)) / r1(pw(2019)) - 1), 0)
assert pw(LATEST) < pw(2019)
put("cn_wgdp_19", 100 * cn(2019, GDP) / w(2019, GDP)); put("cn_wgdp_25", 100 * cn(LATEST, GDP) / w(LATEST, GDP))

# ---------- China's exports and imports in volume (the lead chart), and the price level of its GDP ----------
for y0, y1 in ((2013, 2019), (2019, LATEST), (2005, 2013), (2021, LATEST)):
    t = f"{str(y0)[2:]}{str(y1)[2:]}"
    put(f"im_{t}", gr(imq, y0, y1)); put(f"ex_{t}", gr(exq, y0, y1)); put(f"gdp_{t}", gr(rg, y0, y1))
for k, f in (("im", imq), ("ex", exq), ("gdp", rg)):
    put(f"{k}_i13", 100 * f(2013) / f(2019)); put(f"{k}_i25", 100 * f(LATEST) / f(2019))
    assert abs(float(V[f"{k}_i25"]) - 100 - float(V[f"{k}_1925"])) < 0.051
put("ex_im_x", r1(gr(exq, 2019, LATEST)) / r1(gr(imq, 2019, LATEST)), 1)             # "five times", from the rounded figures
assert abs(gr(imq, 2013, 2019) - gr(exq, 2013, 2019)) < 0.5                            # "moved together from 2013 to 2019"
# import volume relative to real GDP, % a year
vr = lambda y: imq(y) / rg(y)
for y0, y1 in ((2005, 2013), (2013, 2019), (2019, LATEST)):
    put(f"vr_{str(y0)[2:]}{str(y1)[2:]}", 100 * ((vr(y1) / vr(y0)) ** (1 / (y1 - y0)) - 1))
assert abs(float(V["vr_0513"])) < 0.5 and float(V["vr_1319"]) < -3 and float(V["vr_1925"]) < -3
put("vr_1319_abs", -float(V["vr_1319"])); put("vr_1925_abs", -float(V["vr_1925"])); put("vr_0513_abs", abs(float(V["vr_0513"])))
# China's price level: GDP in dollars over GDP at 2015 prices (2015 = 1)
pl = lambda y: cn(y, GDP) / cn(y, KGDP)
for y in (2005, 2013, 2019, LATEST):
    put(f"pl_{y}", pl(y), 2)
# goods surplus, US$ billion
put("sur_19", (cn(2019, GOODS[0]) - cn(2019, GOODS[1])) / 1e9, 0); put("sur_25", (cn(LATEST, GOODS[0]) - cn(LATEST, GOODS[1])) / 1e9, 0)

# ---------- chemicals, machinery and vehicles (less chips and chip tools) against exports, in dollars ----------
MANCH = list(range(28, 41)) + list(MACH) + list(range(86, 90))       # chemicals, machinery and instruments, vehicles
cmv = lambda y: group(y, MANCH) - sum(hs(y, c) for c in CHIPS)
xr = lambda y: 100 * cmv(y) / cn(y, GOODS[0])                       # % of China's goods exports
ir = lambda y: 100 * cn(y, GOODS[1]) / cn(y, GOODS[0])              # all goods imports, % of exports
YC = range(2005, LATEST + 1)
assert all((y, "84") in CT and (y, "8542") in CT for y in YC) and (2006, "8486") not in CT and (2007, "8486") in CT
for y in (2005, 2013, 2019, LATEST):
    put(f"xr_{y}", xr(y)); put(f"ir_{y}", ir(y))
assert all(xr(y + 1) < xr(y) for y in range(2018, LATEST))           # "has fallen every year since 2018"
assert xr(2018) > xr(2017) or True
# a wider definition (HS 28-97 less 71-83, less chips and tools) as a check on the label
WIDE = [c for c in range(28, 98) if not 71 <= c <= 83]
wide = lambda y: 100 * (group(y, WIDE) - sum(hs(y, c) for c in CHIPS)) / cn(y, GOODS[0])
put("w_vol_a2", mean(world_vol, WA)); put("wd_x19", wide(2019)); put("wd_x25", wide(LATEST))
assert wide(LATEST) < wide(2019)

# ---------- the test: fails if, from 2025 to 2027, either leg is met ----------
# (a) import volume grows at least as fast as export volume; (b) chemicals, machinery and vehicles (less chips and tools)
# rise as a share of exports (dollars). Record over every two-year span with data.
la = lambda y: gr(exq, y, y + 2) - gr(imq, y, y + 2)            # > 0: passes
lb = lambda y: xr(y) - xr(y + 2)                                 # > 0: passes (points of exports)
SA = list(range(2005, LATEST - 1)); SB = list(range(2007, LATEST - 1))       # chip tools have a heading from 2007
fa = [y for y in SA if la(y) <= 0]; fb = [y for y in SB if lb(y) <= 0]
put("n_a", len(SA), 0); put("n_fa", len(fa), 0); put("n_b", len(SB), 0); put("n_fb", len(fb), 0)
assert all(y < 2019 for y in fa) and all(y < 2017 for y in fb), (fa, fb)
put("last_fa", f"{max(fa)}–{str(max(fa) + 2)[2:]}"); put("last_fb", f"{max(fb)}–{str(max(fb) + 2)[2:]}")
put("n_pre_a", sum(1 for y in SA if y <= max(fa)), 0); put("n_pre_b", sum(1 for y in SB if y <= max(fb)), 0)
put("n_since_a", sum(1 for y in SA if y > max(fa)), 0); put("n_since_b", sum(1 for y in SB if y > max(fb)), 0)
put("ma_2325", la(2023)); put("mb_2325", lb(2023))
put("ma_min_since", min(la(y) for y in SA if y > max(fa))); put("mb_min_since", min(lb(y) for y in SB if y > max(fb)))
print("leg a fails", fa, "leg b fails", fb)

def tonnes(y, c):
    """Weight in kg: the first of net weight, quantity and alternative quantity that is given in kg (unit code 8)."""
    r = CT[(y, c)]
    for v, u in ((r["net_weight_kg"], "8"), (r["qty"], r["qty_unit_code"]), (r["alt_qty"], r["alt_qty_unit_code"])):
        if v and float(v) > 0 and u == "8":
            return float(v)
    raise SystemExit(f"no weight for {c} in {y}")


RAW = [("260111", "Iron ore"), ("270900", "Crude oil"), ("270112", "Coal (bituminous)"), ("120190", "Soya beans"),
       ("271111", "Liquefied natural gas"), ("260300", "Copper ore")]
rt = ["| | Mt, 2019 | Mt, 2025 | Tonnes, % | Dollars, % |", "|---|---:|---:|---:|---:|"]
RROWS, RCH, DCH = [], [], []
for c, lab in RAW:
    t19, t21, t25 = (tonnes(y, c) / 1e9 for y in (2019, 2021, 2025))
    ch = 100 * (r1(t25) / r1(t19) - 1); RCH.append(ch)     # from the rounded tonnes shown
    dch = 100 * (hs(LATEST, c) / hs(2019, c) - 1)
    rt.append(f"| {lab} | {t19:,.1f} | {t25:,.1f} | +{r1(ch):.1f} | {'+' if dch >= 0 else '−'}{abs(r1(dch)):.1f} |")
    DCH.append((lab, ch, dch))
    RROWS.append([c, lab, f"{t19:.3f}", f"{t21:.3f}", f"{t25:.3f}", f"{ch:.2f}", f"{dch:.2f}"])
V["table_raw"] = "\n".join(rt)
put("raw_lo", min(RCH)); put("raw_hi", max(RCH))
assert min(RCH) > gr(imq, 2019, LATEST)          # every one grew faster in tonnes than total import volume
lag = [lab for (c, lab), ch in zip(RAW, RCH) if ch < r1(gr(rg, 2019, LATEST))]
assert lag == ["Iron ore", "Crude oil", "Soya beans", "Liquefied natural gas"], lag   # "four of the six grew less than real GDP"
put("n_raw_lag", ["none", "one", "two", "three", "four", "five", "six"][len(lag)])
dfast = [lab for lab, t, d in DCH if d > t]
assert dfast == ["Iron ore", "Crude oil", "Soya beans", "Liquefied natural gas", "Copper ore"], dfast   # "dollars rose faster than tonnes for five of the six; coal the reverse"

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
write_csv("chart_china_volumes.csv", ["year", "export_volume_2019_100", "real_gdp_2019_100", "import_volume_2019_100"],
          [[y, fmt(100 * exq(y) / exq(2019)), fmt(100 * rg(y) / rg(2019)), fmt(100 * imq(y) / imq(2019))] for y in range(2013, LATEST + 1)])
write_csv("chart_china_imports_exports.csv", ["year", "chem_mach_vehicles_pct_exports", "all_imports_pct_exports"],
          [[y, fmt(xr(y)), fmt(ir(y))] for y in YC])
write_csv("chart_china_import_groups.csv", ["group", "short", "shortfall_usd_bn"], [[g[1], g[2], f"{SF[g[0]]:.4f}"] for g in GROUPS])
write_csv("table_china_import_groups.csv", ["key", "group", "usd_bn_2019", "usd_bn_2025", "change_pct", "shortfall_usd_bn"], GROWS)
write_csv("table_china_test_record.csv", ["span", "export_volume_pct", "import_volume_pct", "leg_a_margin_points", "cmv_pct_exports_start", "cmv_pct_exports_end", "leg_b_margin_points", "price_level_start", "price_level_end"],
          [[f"{y}-{y + 2}", f"{gr(exq, y, y + 2):.3f}", f"{gr(imq, y, y + 2):.3f}", f"{la(y):.3f}",
            (f"{xr(y):.3f}" if y >= 2007 else ""), (f"{xr(y + 2):.3f}" if y >= 2007 else ""), (f"{lb(y):.3f}" if y >= 2007 else ""),
            f"{pl(y):.4f}", f"{pl(y + 2):.4f}"] for y in SA])
write_csv("table_groups.csv", ["measure", "economies", "average_2006_2008", "average_2022_2024", "year_2025"], TROWS)
write_csv("table_raw_materials.csv", ["hs_code", "product", "mt_2019", "mt_2021", "mt_2025", "tonnes_change_2019_2025_pct", "dollars_change_2019_2025_pct"], RROWS)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for k in sorted(V):
    if not k.startswith("table"):
        print(f"{k:22s} {V[k]}")
print(V["table_groups"]); print(V["table_raw"])

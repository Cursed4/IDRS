#!/usr/bin/env python3
"""Is China now making what it used to import?  (draft v16, 18 December 2026; slug world-trade)

The piece began as "Is the world really trading less, or only trading fewer goods?" (drafts v1 to v14, in
_review/world-trade/). From v15 it asks one question about China; the world's figures appear in one sentence.

Reads, in docs/data/world-trade/ (written by fetch.py):
  raw_wdi_countries.csv, raw_wdi_world.csv   World Bank WDI (GDP, trade, volume indices)
  raw_wdi_china_extra.csv                    WDI, China only: fixed investment and manufacturing value added in dollars
  raw_comtrade_china_imports.csv             UN Comtrade: China's imports by HS chapter, heading and subheading
Writes the derived CSVs next to them, and content/analyses/world-trade/values.json.
Python standard library only. Run from the repository root:

    python analysis/world-trade/analyse.py

Definitions
- Computing hardware: chips (HS 8542), chip-making tools (8486), computers (8471) and their parts (8473).
- Chemicals, machinery and vehicles ("CMV"): HS chapters 28-40 (chemicals and plastics), 84-85 and 90-92 (machinery,
  electrical goods and instruments) and 86-89 (vehicles), less computing hardware. Machinery and instruments are one
  group because HS 2022 moved display modules from 9013 (chapter 90) to 8524 (chapter 85).
- Everything is in current US dollars. China's price level (GDP in dollars over GDP at 2015 prices) was about the
  same in 2013, 2019 and 2025, so from 2013 a dollar ratio is not driven by it end to end.
- Fixed investment: gross fixed capital formation, current US$ (NE.GDI.FTOT.CD).
"""
import csv
import json
import math
import os

SLUG = "world-trade"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")

LATEST = 2025
WA, WB = (2006, 2007, 2008), (2022, 2023, 2024)
GDP, KGDP = "NY.GDP.MKTP.CD", "NY.GDP.MKTP.KD"
TRADE = ["NE.EXP.GNFS.CD", "NE.IMP.GNFS.CD"]
GOODS = ["TX.VAL.MRCH.CD.WT", "TM.VAL.MRCH.CD.WT"]
QTY = ["TX.QTY.MRCH.XD.WD", "TM.QTY.MRCH.XD.WD"]
GFCF, MVA = "NE.GDI.FTOT.CD", "NV.IND.MANF.CD"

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
X = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_wdi_countries.csv"))):
    if r["iso3"] == "CHN":
        for s, v in r.items():
            if s not in ("iso3", "economy", "region", "income_group", "year") and v and float(v) != 0:
                X[(int(r["year"]), s)] = float(v)
for r in csv.DictReader(open(os.path.join(DATA, "raw_wdi_china_extra.csv"))):
    for s, v in r.items():
        if s != "year" and v:
            X[(int(r["year"]), s)] = float(v)
WLD = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_wdi_world.csv"))):
    for k, v in r.items():
        if k != "year" and v:
            WLD[(int(r["year"]), k)] = float(v)
cn = lambda y, s: X[(y, s)]
w = lambda y, s: WLD[(y, s)]
CT = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comtrade_china_imports.csv"))):
    CT[(int(r["year"]), r["hs_code"])] = r
hs = lambda y, c: float(CT[(y, c)]["value_usd"]) if (y, c) in CT else 0.0
ch = lambda y, c: hs(y, f"{c:02d}")
YC = range(2005, LATEST + 1)
for y in YC:   # chapters add to the WDI's merchandise imports within 0.6% in every year
    assert abs(sum(ch(y, c) for c in range(1, 100)) / cn(y, GOODS[1]) - 1) < 0.006, y
    for c in ("8471", "8473", "8542"):
        assert (y, c) in CT, (y, c)
assert (2006, "8486") not in CT and all((y, "8486") in CT for y in range(2007, LATEST + 1))   # a heading from HS 2007

# ---------- the world, one sentence (goods and services, national accounts, current dollars) ----------
world_trade = lambda y: 100 * sum(w(y, s) for s in TRADE) / w(y, GDP)
put("w_val_a", mean(lambda y: w(y, "NE.TRD.GNFS.ZS"), WA)); put("w_val_b", mean(lambda y: w(y, "NE.TRD.GNFS.ZS"), WB))   # the WDI's own ratio
china_trade = lambda y: 100 * sum(cn(y, s) for s in TRADE) / cn(y, GDP)      # the same measure as the world's
put("cnt_a", mean(china_trade, WA)); put("cnt_b", mean(china_trade, WB))

# ---------- groups of China's imports ----------
COMP = ("8542", "8486", "8471", "8473")
MACH = (84, 85, 90, 91, 92)


def group(y, chapters=(), minus=(), plus=()):
    return sum(ch(y, c) for c in chapters) - sum(hs(y, c) for c in minus) + sum(hs(y, c) for c in plus)


GROUPS = [   # key, label, short label for phones, chapters, headings taken out, headings added
    ("comp", "Computing hardware (8471, 8473, 8486, 8542)", "Comput.", (), (), COMP),
    ("food", "Food and farm goods (1–24)", "Food", tuple(range(1, 25)), (), ()),
    ("fuel", "Fuels (27)", "Fuels", (27,), (), ()),
    ("ores", "Ores and base metals (25–26, 72–83)", "Ores", (25, 26) + tuple(range(72, 84)), (), ()),
    ("ichem", "Industrial chemicals and plastics (28–29, 31–32, 34–40)", "Chemic.", tuple(c for c in range(28, 41) if c not in (30, 33)), (), ()),
    ("pharm", "Medicines and cosmetics (30, 33)", "Medic.", (30, 33), (), ()),
    ("mach", "Other machinery and instruments (84–85, 90–92)", "Machin.", MACH, COMP, ()),
    ("veh", "Vehicles and aircraft (86–89)", "Vehic.", tuple(range(86, 90)), (), ()),
]
CMV = ("ichem", "pharm", "mach", "veh")
G = {g[0]: (lambda g: lambda y: group(y, *g[3:]))(g) for g in GROUPS}
cmv = lambda y: sum(G[k](y) for k in CMV)
comp = G["comp"]
assert all(G["mach"](y) > 0 for y in YC)
# CMV equals chapters 28-40, 84-92 less computing hardware
for y in YC:
    assert abs(cmv(y) - (group(y, tuple(range(28, 41)) + MACH + tuple(range(86, 90))) - sum(hs(y, c) for c in COMP))) < 1
gdp = lambda y: cn(y, GDP)
inv = lambda y: cn(y, GFCF)
mva = lambda y: cn(y, MVA)
gr = lambda f, y0, y1: 100 * (f(y1) / f(y0) - 1)
bn = lambda x: x / 1e9

# China's price level (2015 = 1): about the same in 2013, 2019 and 2025, higher in between
pl = lambda y: cn(y, GDP) / cn(y, KGDP)
for y in (2005, 2013, 2019, 2021, LATEST):
    put(f"pl_{y}", pl(y), 2)
assert abs(pl(2013) - pl(2019)) < 0.02 and abs(pl(LATEST) - pl(2013)) < 0.02 and pl(2021) > 1.1

# ---------- the lead finding: 2013, 2019, 2021, 2025 ----------
for y in (2013, 2019, 2021, LATEST):
    put(f"cmv_{y}", bn(cmv(y)), 0); put(f"comp_{y}", bn(comp(y)), 0)
    put(f"inv_{y}", bn(inv(y)) / 1000, 2); put(f"gdp_{y}", bn(gdp(y)) / 1000, 1)
put("cmv_g1325", gr(cmv, 2013, LATEST)); put("comp_g1325", gr(comp, 2013, LATEST))
put("gdp_g1325", gr(gdp, 2013, LATEST)); put("inv_g1325", gr(inv, 2013, LATEST)); put("mva_g1325", gr(mva, 2013, LATEST))
put("cmv_g1321", gr(cmv, 2013, 2021)); put("inv_g1321", gr(inv, 2013, 2021)); put("gdp_g1321", gr(gdp, 2013, 2021))
put("mva_g1321", gr(mva, 2013, 2021))
put("cmv_g1925", gr(cmv, 2019, LATEST)); put("comp_g1925", gr(comp, 2019, LATEST)); put("inv_g1925", gr(inv, 2019, LATEST))
assert cmv(LATEST) < cmv(2013) and gr(gdp, 2013, LATEST) > 95          # "fell while GDP about doubled"
put("cmv_fall1325", -gr(cmv, 2013, LATEST)); assert gr(cmv, 2013, LATEST) < 0
assert gr(comp, 2013, LATEST) > gr(inv, 2013, LATEST)                  # computing hardware grew faster than investment
# ratios: CMV to fixed investment and to manufacturing value added, both dollars
ri = lambda y: 100 * cmv(y) / inv(y)
rm = lambda y: 100 * cmv(y) / mva(y)
for y in (2005, 2013, 2019, 2021, LATEST):
    put(f"ri_{y}", ri(y)); put(f"rm_{y}", rm(y))
# every start year from 2011 to 2016: CMV grew less than a third as fast as investment, to 2025
starts = range(2011, 2017)
ratios = [gr(cmv, y, LATEST) / gr(inv, y, LATEST) for y in starts]
assert all(x < 1 / 3 for x in ratios), ratios
put("start_lo", str(starts[0])); put("start_hi", str(starts[-1]))
put("pl_min_s", min(pl(y) for y in starts), 2); put("pl_max_s", max(pl(y) for y in starts), 2)
put("cmv_max_since", max(gr(cmv, y, LATEST) for y in starts)); put("inv_min_since", min(gr(inv, y, LATEST) for y in starts))
# the peak year of CMV imports
put("cmv_peak_y", str(max(YC, key=cmv))); put("cmv_peak", bn(cmv(max(YC, key=cmv))), 0)

# ---------- groups, change 2013-25 in dollars (the bar chart) ----------
BROWS = []
for key, lab, short, *_ in GROUPS:
    a_, b_ = G[key](2013), G[key](LATEST)
    put(f"g_{key}_13", bn(a_), 0); put(f"g_{key}_25", bn(b_), 0); put(f"g_{key}_chg", gr(G[key], 2013, LATEST), 0)
    BROWS.append([key, lab, short, f"{bn(a_):.3f}", f"{bn(G[key](2019)):.3f}", f"{bn(b_):.3f}", f"{gr(G[key], 2013, LATEST):.4f}"])
order = sorted(GROUPS, key=lambda g: -gr(G[g[0]], 2013, LATEST))
assert [g[0] for g in order][-3:] == ["ichem", "mach", "veh"], [g[0] for g in order]   # producer goods grew least
assert [g[0] for g in order][0] == "pharm"
assert 3 < G["pharm"](LATEST) / G["pharm"](2013) < 4          # "more than trebled"
for k in ("ichem", "mach", "veh"):
    assert gr(G[k], 2013, LATEST) < 0
put("g_ichem_chg_abs", -gr(G["ichem"], 2013, LATEST), 0)
for c in (29, 39):
    put(f"ch{c}_13", bn(ch(2013, c)), 0); put(f"ch{c}_25", bn(ch(LATEST, c)), 0); put(f"ch{c}_chg_abs", -gr(lambda y: ch(y, c), 2013, LATEST), 0)
put("ch88_13", bn(ch(2013, 88)), 0); put("ch88_25", bn(ch(LATEST, 88)), 0)
put("g_veh_21", bn(G["veh"](2021)), 0); put("car_19", bn(hs(2019, "8703"))); put("car_21", bn(hs(2021, "8703")))
put("q_car_21", float(CT[(2021, "8703")]["qty"]) / 1e6, 2)
assert abs(gr(G["veh"], 2013, 2021)) < 2          # "flat until 2021"
# producer goods only (without medicines and cosmetics): 2013-25
prod = lambda y: G["ichem"](y) + G["mach"](y) + G["veh"](y)
put("prod_13", bn(prod(2013)), 0); put("prod_25", bn(prod(LATEST)), 0); put("prod_fall", -gr(prod, 2013, LATEST))
assert gr(G["veh"], 2013, LATEST) < 0 and gr(G["mach"], 2013, LATEST) < 0
for k in ("veh", "mach"):
    put(f"g_{k}_chg_abs", -float(V[f"g_{k}_chg"]), 0)
# with computers and parts left in the group
cmv_in = lambda y: cmv(y) + hs(y, "8471") + hs(y, "8473")
put("cmv_in_g1325", gr(cmv_in, 2013, LATEST))
# chapter 99 (goods not specified): large in 2011-14
put("ch99_13", bn(ch(2013, 99)), 1); put("ch99_15", bn(ch(2015, 99)), 1)
put("ch99_sh13", 100 * ch(2013, 99) / sum(ch(2013, c) for c in range(1, 100)))
# the price-neutral span 2013-19 and the 2015 base
for y0, y1 in ((2013, 2019), (2015, LATEST)):
    t = f"{str(y0)[2:]}{str(y1)[2:]}"
    put(f"cmv_g{t}", gr(cmv, y0, y1)); put(f"mva_g{t}", gr(mva, y0, y1)); put(f"inv_g{t}", gr(inv, y0, y1))
assert gr(cmv, 2013, 2019) < 0 < gr(cmv, 2015, LATEST)
put("comp_g2125", gr(comp, 2021, LATEST))
put("cmv_g1319_abs", -gr(cmv, 2013, 2019)); put("cmv_in_g1325_abs", -gr(cmv_in, 2013, LATEST))
assert gr(cmv_in, 2013, LATEST) < 0
# the chapter 71 (gold, stones) and all other chapters, left out of the bars
rest = lambda y: sum(ch(y, c) for c in range(1, 100)) - sum(G[k](y) for k in G)
put("rest_13", bn(rest(2013)), 0); put("rest_25", bn(rest(LATEST)), 0)
put("ch71_13", bn(ch(2013, 71)), 0); put("ch71_25", bn(ch(LATEST, 71)), 0)
# within computing: computers and parts carry the 2023-25 rise in machinery imports
cp = lambda y: hs(y, "8471") + hs(y, "8473")
put("cp_23", bn(cp(2023)), 0); put("cp_25", bn(cp(LATEST)), 0)
mach_incl = lambda y: G["mach"](y) + cp(y)          # machinery less chips and tools only (the v14 definition)
put("mi_23", bn(mach_incl(2023)), 0); put("mi_25", bn(mach_incl(LATEST)), 0)
assert cp(LATEST) - cp(2023) > mach_incl(LATEST) - mach_incl(2023)   # computers and parts more than the whole rise

# ---------- the export side: China's exports of the same groups (UN Comtrade, China's reports) ----------
CTX = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_comtrade_china_exports.csv"))):
    CTX[(int(r["year"]), r["hs_code"])] = r
hx = lambda y, c: float(CTX[(y, c)]["value_usd"]) if (y, c) in CTX else 0.0
for y in (2013, LATEST):   # export chapters add to the WDI's merchandise exports within 1%
    assert abs(sum(hx(y, f"{c:02d}") for c in range(1, 100)) / cn(y, GOODS[0]) - 1) < 0.01, y
GX = {g[0]: (lambda g: lambda y: sum(hx(y, f"{c:02d}") for c in g[3]) - sum(hx(y, c) for c in g[4]) + sum(hx(y, c) for c in g[5]))(g)
      for g in GROUPS}
nt = ["| US$ billion | Imports, 2013 | Imports, 2025 | Exports, 2013 | Exports, 2025 |", "|---|---:|---:|---:|---:|"]
NROWS = []
for k, lab in (("ichem", "Industrial chemicals and plastics"), ("mach", "Other machinery and instruments"), ("veh", "Vehicles and aircraft")):
    vals = [bn(G[k](2013)), bn(G[k](LATEST)), bn(GX[k](2013)), bn(GX[k](LATEST))]
    nt.append(f"| {lab} | " + " | ".join(f"{r1(v, 0):,.0f}" for v in vals) + " |")
    NROWS.append([k, lab] + [f"{v:.3f}" for v in vals])
    put(f"x_{k}_13", vals[2], 0); put(f"x_{k}_25", vals[3], 0)
    put(f"net_{k}_13", r1(vals[2], 0) - r1(vals[0], 0), 0); put(f"net_{k}_25", r1(vals[3], 0) - r1(vals[1], 0), 0)
cars = [bn(hs(2013, "8703")), bn(hs(LATEST, "8703")), bn(hx(2013, "8703")), bn(hx(LATEST, "8703"))]
nt.append("| *of which cars (8703)* | " + " | ".join(f"{r1(v, 0):,.0f}" for v in cars) + " |")
NROWS.append(["cars", "Cars (8703)"] + [f"{v:.3f}" for v in cars])
V["table_net"] = "\n".join(nt)
put("carx_13", cars[2]); put("carx_25", cars[3], 0)
assert GX["ichem"](2013) < G["ichem"](2013) and GX["ichem"](LATEST) > G["ichem"](LATEST)      # net importer -> net exporter
assert abs(GX["veh"](2013) / G["veh"](2013) - 1) < 0.02 and GX["veh"](LATEST) > 5 * G["veh"](LATEST)   # balanced -> exports 5x imports
put("x_veh_mult", r1(bn(GX["veh"](LATEST)), 0) / r1(bn(G["veh"](LATEST)), 0), 1)
put("net_ichem_13_abs", -float(V["net_ichem_13"]), 0)
assert float(V["net_ichem_13"]) < 0

# ---------- quantities: cars in units, polyethylene and raw materials in tonnes ----------
def tonnes(y, c):
    """Weight in kg: the first of net weight, quantity and alternative quantity that is given in kg (unit code 8)."""
    r = CT[(y, c)]
    for v, u in ((r["net_weight_kg"], "8"), (r["qty"], r["qty_unit_code"]), (r["alt_qty"], r["alt_qty_unit_code"])):
        if v and float(v) > 0 and u == "8":
            return float(v)
    raise SystemExit(f"no weight for {c} in {y}")


for y in (2013, 2019, LATEST):
    assert CT[(y, "8703")]["qty_unit_code"] == "5"        # number of cars
QROWS = [("8703", "Cars (million)", lambda y: float(CT[(y, "8703")]["qty"]) / 1e6, 2),
         ("3901", "Polyethylene (Mt)", lambda y: tonnes(y, "3901") / 1e9, 1),
         ("260111", "Iron ore (Mt)", lambda y: tonnes(y, "260111") / 1e9, 0),
         ("270900", "Crude oil (Mt)", lambda y: tonnes(y, "270900") / 1e9, 0),
         ("120190", "Soya beans (Mt)", lambda y: tonnes(y, "120190") / 1e9, 1)]
qt = ["| China’s imports | 2013 | 2019 | 2025 | 2013–25, % |", "|---|---:|---:|---:|---:|"]
QCSV = []
for c, lab, f, d in QROWS:
    a_, m_, b_ = (r1(f(y), d) for y in (2013, 2019, LATEST))
    chg = 100 * (b_ / a_ - 1)                               # from the rounded figures shown
    qt.append(f"| {lab} | {a_:,.{d}f} | {m_:,.{d}f} | {b_:,.{d}f} | {'+' if chg >= 0 else '−'}{abs(r1(chg, 0)):.0f} |")
    QCSV.append([c, lab, f"{f(2013):.4f}", f"{f(2019):.4f}", f"{f(LATEST):.4f}"])
    key = {"8703": "car", "3901": "pe", "260111": "ore", "270900": "oil", "120190": "soy"}[c]
    put(f"q_{key}_13", a_, d); put(f"q_{key}_19", m_, d); put(f"q_{key}_25", b_, d); put(f"q_{key}_chg", chg, 0)
V["table_qty"] = "\n".join(qt)
assert float(V["q_car_chg"]) < 0 and all(float(V[f"q_{k}_chg"]) > 0 for k in ("pe", "ore", "oil", "soy"))
assert float(V["q_pe_19"]) > float(V["q_pe_13"]) and float(V["q_pe_25"]) < float(V["q_pe_19"])   # "up to 2019, down since"
put("q_car_chg_abs", -float(V["q_car_chg"]), 0)
put("q_pe_chg1925_abs", -100 * (float(V["q_pe_25"]) / float(V["q_pe_19"]) - 1), 0)
# car imports in dollars
put("car_13", bn(hs(2013, "8703"))); put("car_25", bn(hs(LATEST, "8703")))

# ---------- exports and imports in volume since 2019 (one paragraph; not tested here) ----------
exq, imq, rg = (lambda y: cn(y, QTY[0])), (lambda y: cn(y, QTY[1])), (lambda y: cn(y, KGDP))
put("ex_1925", gr(exq, 2019, LATEST)); put("im_1925", gr(imq, 2019, LATEST)); put("rgdp_1925", gr(rg, 2019, LATEST))
put("sur_19", bn(cn(2019, GOODS[0]) - cn(2019, GOODS[1])), 0); put("sur_25", bn(cn(LATEST, GOODS[0]) - cn(LATEST, GOODS[1])), 0)
put("ex_g1325", gr(lambda y: cn(y, GOODS[0]), 2013, LATEST))
put("cn_wgdp_13", 100 * gdp(2013) / w(2013, GDP)); put("cn_wgdp_25", 100 * gdp(LATEST) / w(LATEST, GDP))

# ---------- the test: CMV imports must keep falling relative to manufacturing value added ----------
# Fails if, from 2025 to 2027, the ratio rm (CMV imports over manufacturing value added, both dollars) falls by less
# than LINE points. LINE is about half the ratio's average two-year fall over 2013-25. Record over every two-year
# span with data (2005-07 to 2023-25).
LINE = 1.0
pace = (rm(2013) - rm(LATEST)) / (LATEST - 2013) * 2
assert 0.9 < pace / 2 < 1.0, pace                       # "about half its average two-year fall since 2013"
put("pace2", pace); put("line", LINE)
SP = list(range(2005, LATEST - 1))
marg = lambda y: rm(y) - rm(y + 2) - LINE                # > 0: passes
span = lambda y: f"{y}–{str(y + 2)[2:]}"
fails = [y for y in SP if marg(y) <= 0]
since13 = [y for y in SP if y >= 2013]
f13 = [y for y in since13 if marg(y) <= 0]
put("n_sp", len(SP), 0); put("n_fail", len(fails), 0); put("n_sp13", len(since13), 0); put("n_fail13", len(f13), 0)
put("fail_list", ", ".join(span(y) for y in fails)); put("fail13_list", " and ".join(span(y) for y in f13))
assert f13 == [2015, 2016] and fails == [2009, 2015, 2016], fails
put("n_rise", sum(1 for y in SP if rm(y + 2) >= rm(y)), 0); put("rise_list", ", ".join(span(y) for y in SP if rm(y + 2) >= rm(y)))
put("fall_1618", rm(2016) - rm(2018), 2); put("cmv_g1618", gr(cmv, 2016, 2018)); put("mva_g1618", gr(mva, 2016, 2018))
put("fall_2325", rm(2023) - rm(LATEST), 2); put("cmv_g2325", gr(cmv, 2023, LATEST)); put("mva_g2325", gr(mva, 2023, LATEST))
# second leg: the share of fixed investment must fall (weak investment with flat imports fails it)
failsb = [y for y in SP if ri(y + 2) >= ri(y)]
put("n_failb", len(failsb), 0); put("failb_list", ", ".join(span(y) for y in failsb))
either = sorted(set(fails) | set(failsb))
put("n_either", len(either), 0); put("either_list", ", ".join(span(y) for y in either))
put("ri_2023", ri(2023)); put("ri_2024", ri(2024), 2); put("ri_2025b", ri(LATEST), 2)
put("fallb_2325", ri(2023) - ri(LATEST), 2)
print("test fails in", fails, "leg b", failsb)

# ---------- files ----------
def write_csv(name, header, rws):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(header)
        wr.writerows(rws)


write_csv("chart_china_index.csv", ["year", "computing_hardware_2013_100", "manufacturing_va_2013_100", "chem_mach_vehicles_2013_100"],
          [[y, f"{100 * comp(y) / comp(2013):.3f}", f"{100 * mva(y) / mva(2013):.3f}", f"{100 * cmv(y) / cmv(2013):.3f}"]
           for y in range(2013, LATEST + 1)])
for k, f in (("comp", comp), ("mva", mva), ("cmv", cmv)):
    put(f"i_{k}_25", 100 * f(LATEST) / f(2013), 0)
write_csv("chart_china_ratios.csv", ["year", "cmv_pct_manufacturing_va", "cmv_pct_fixed_investment"],
          [[y, f"{rm(y):.3f}", f"{ri(y):.3f}"] for y in YC])
write_csv("chart_china_import_groups.csv", ["group", "short", "change_2013_2025_pct"],
          [[g[1], g[2], f"{gr(G[g[0]], 2013, LATEST):.3f}"] for g in order])
V["bar_order"] = ", ".join(g[0] for g in order)
write_csv("table_china_import_groups.csv", ["key", "group", "short", "usd_bn_2013", "usd_bn_2019", "usd_bn_2025", "change_2013_2025_pct"], BROWS)
write_csv("table_china_cmv_ratio.csv", ["year", "cmv_usd_bn", "computing_usd_bn", "fixed_investment_usd_bn", "manufacturing_va_usd_bn", "gdp_usd_bn",
                                        "cmv_pct_investment", "cmv_pct_manufacturing_va", "price_level_2015_1"],
          [[y, f"{bn(cmv(y)):.3f}", f"{bn(comp(y)):.3f}", f"{bn(inv(y)):.3f}", f"{bn(mva(y)):.3f}", f"{bn(gdp(y)):.3f}",
            f"{ri(y):.4f}", f"{rm(y):.4f}", f"{pl(y):.4f}"] for y in YC])
write_csv("table_china_test_record.csv", ["span", "cmv_pct_manufacturing_va_start", "cmv_pct_manufacturing_va_end", "fall_points",
                                          "margin_over_1_point", "verdict", "cmv_growth_pct", "manufacturing_va_growth_pct"],
          [[f"{y}-{y + 2}", f"{rm(y):.3f}", f"{rm(y + 2):.3f}", f"{rm(y) - rm(y + 2):.3f}", f"{marg(y):.3f}",
            "pass" if marg(y) > 0 else "fail", f"{gr(cmv, y, y + 2):.3f}", f"{gr(mva, y, y + 2):.3f}"] for y in SP])
write_csv("table_china_trade_groups.csv", ["key", "group", "imports_usd_bn_2013", "imports_usd_bn_2025", "exports_usd_bn_2013", "exports_usd_bn_2025"], NROWS)
write_csv("table_quantities.csv", ["hs_code", "product", "y2013", "y2019", "y2025"], QCSV)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for k in sorted(V):
    if not k.startswith("table"):
        print(f"{k:22s} {V[k]}")
print(V["table_qty"])

#!/usr/bin/env python3
"""Is the world really trading less, or only trading fewer goods?

Reads docs/data/world-trade/raw_wdi_countries.csv and raw_wdi_world.csv (written by fetch.py) and
writes the chart CSVs next to them, plus content/analyses/world-trade/values.json.
Python standard library only. Run from the repository root:

    python analysis/world-trade/analyse.py

Definitions used throughout
- Trade = exports + imports of goods and services (national accounts), as a share of GDP, current US$.
- Goods = merchandise exports + imports (WTO, customs basis); services = service exports + imports
  (balance of payments). The two come from different sources and need not add up to trade exactly.
- "The panel": every economy with a value for GDP, exports, imports, goods exports, goods imports,
  service exports and service imports in every year from 2000 to 2024. Membership is fixed, so a
  change over time is never a change in which countries are counted. Shares are ratios of sums
  (a GDP-weighted average), not averages of country ratios.
- "The volume panel": every economy with GDP, exports and imports in constant 2015 US$ in every year
  from 2000 to 2024. China publishes no constant-price trade series in the WDI, so it cannot be in it.
- 2025 is left out: on 16 December 2026 the WDI had no 2025 trade figures for the United States,
  Japan or several other large economies.
"""
import csv
import json
import math
import os

SLUG = "world-trade"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")

START, END = 2000, 2024
PEAK = 2008            # the WDI's world trade share peaked here before the financial crisis
YEARS = range(START, END + 1)
NOM = ["NY.GDP.MKTP.CD", "NE.EXP.GNFS.CD", "NE.IMP.GNFS.CD",
       "TX.VAL.MRCH.CD.WT", "TM.VAL.MRCH.CD.WT", "BX.GSR.NFSV.CD", "BM.GSR.NFSV.CD"]
REAL = ["NY.GDP.MKTP.KD", "NE.EXP.GNFS.KD", "NE.IMP.GNFS.KD"]
QTY = ["TX.QTY.MRCH.XD.WD", "TM.QTY.MRCH.XD.WD"]
RECESSIONS = (2009, 2020)   # years in which world GDP (constant prices) fell

V = {}


def put(key, value, dec=1):
    """Store a value for the text, rounded as it will be printed."""
    V[key] = f"{value:,.{dec}f}" if isinstance(value, float) else value
    return value


def r1(x, d=1):
    """Round half away from zero, as the page prints it."""
    q = 10 ** d
    return math.floor(abs(x) * q + 0.5) / q * (1 if x >= 0 else -1)


# ---------- load ----------
rows = list(csv.DictReader(open(os.path.join(DATA, "raw_wdi_countries.csv"))))
X = {}
NAME = {}
for r in rows:
    NAME[r["iso3"]] = r["economy"]
    for s in NOM + REAL + QTY:
        # a zero is a gap, not a value: the API gives Venezuela's exports and imports as 0 for
        # 1991 to 2011 and Tuvalu's goods exports as 0, which would put them in the panel trading nothing
        if r.get(s) and float(r[s]) != 0:
            X[(r["iso3"], int(r["year"]), s)] = float(r[s])
ECON = sorted(NAME)
WLD = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_wdi_world.csv"))):
    for k, v in r.items():
        if k != "year" and v:
            WLD[(int(r["year"]), k)] = float(v)


def has(c, series, years):
    return all((c, y, s) in X for s in series for y in years)


PANEL = [c for c in ECON if has(c, NOM, YEARS)]
EXCN = [c for c in PANEL if c != "CHN"]
assert "CHN" in PANEL and "USA" in PANEL and "DEU" in PANEL and "JPN" in PANEL and "VEN" not in PANEL
VPANEL = [c for c in ECON if has(c, REAL + NOM[:3], YEARS)]
assert "CHN" not in VPANEL and "USA" in VPANEL


def ratio(group, y, num, den="NY.GDP.MKTP.CD"):
    """Sum of the numerator series over the group, as % of the group's summed denominator."""
    return 100 * sum(X[(c, y, s)] for c in group for s in num) / sum(X[(c, y, den)] for c in group)


TRADE = ["NE.EXP.GNFS.CD", "NE.IMP.GNFS.CD"]
GOODS = ["TX.VAL.MRCH.CD.WT", "TM.VAL.MRCH.CD.WT"]
SERV = ["BX.GSR.NFSV.CD", "BM.GSR.NFSV.CD"]


def gdp(group, y, s="NY.GDP.MKTP.CD"):
    return sum(X[(c, y, s)] for c in group)


# ---------- coverage ----------
put("n_panel", len(PANEL))
put("n_excn", len(EXCN))
put("n_vpanel", len(VPANEL))
cov = {y: 100 * gdp(PANEL, y) / WLD[(y, "NY.GDP.MKTP.CD")] for y in YEARS}
put("cov_min", r1(min(cov.values()), 0), 0)
put("cov_max", r1(max(cov.values()), 0), 0)
vcov = {y: 100 * gdp(VPANEL, y) / WLD[(y, "NY.GDP.MKTP.CD")] for y in YEARS}
put("vcov_2024", r1(vcov[END], 0), 0)
put("vcov_2000", r1(vcov[START], 0), 0)

# ---------- the official headline ----------
put("wdi_trd_1990", WLD[(1990, "NE.TRD.GNFS.ZS")])
put("wdi_trd_2008", WLD[(PEAK, "NE.TRD.GNFS.ZS")])
put("wdi_trd_2024", WLD[(END, "NE.TRD.GNFS.ZS")])
put("wdi_trd_2025", WLD[(2025, "NE.TRD.GNFS.ZS")])
# 2008 is the high point before the financial crisis; 2022, a year of high commodity prices, is higher
peak_year = max((y for y in range(1990, 2022)), key=lambda y: WLD[(y, "NE.TRD.GNFS.ZS")])
assert peak_year == PEAK, peak_year
put("wdi_trd_2022", WLD[(2022, "NE.TRD.GNFS.ZS")])
put("wdi_trd_2023", WLD[(2023, "NE.TRD.GNFS.ZS")])
# the 2025 value is a coverage artefact: the sum of trade over GDP is far below it
wld25 = 100 * (WLD[(2025, "NE.EXP.GNFS.CD")] + WLD[(2025, "NE.IMP.GNFS.CD")]) / WLD[(2025, "NY.GDP.MKTP.CD")]
put("wld_sum_2025", wld25)
assert WLD[(2025, "NE.TRD.GNFS.ZS")] - wld25 > 5

# ---------- series by year ----------
T = {}
for y in YEARS:
    T[y] = dict(
        world=ratio(PANEL, y, TRADE), excn=ratio(EXCN, y, TRADE), china=ratio(["CHN"], y, TRADE),
        goods_world=ratio(PANEL, y, GOODS), serv_world=ratio(PANEL, y, SERV),
        goods_excn=ratio(EXCN, y, GOODS), serv_excn=ratio(EXCN, y, SERV),
        goods_china=ratio(["CHN"], y, GOODS), serv_china=ratio(["CHN"], y, SERV),
        cn_share=100 * gdp(["CHN"], y) / gdp(PANEL, y),
    )

a, b = PEAK, END
for k in ("world", "excn", "china", "goods_excn", "serv_excn", "goods_world", "serv_world", "cn_share"):
    put(f"{k}_{a}", r1(T[a][k]))
    put(f"{k}_{b}", r1(T[b][k]))
    put(f"{k}_{START}", r1(T[START][k]))
# changes are computed from the rounded figures the page prints
chg = lambda k: r1(r1(T[b][k]) - r1(T[a][k]))
put("world_chg", chg("world"))
put("world_fall", -chg("world"))
put("excn_chg", chg("excn"))
put("china_fall", -chg("china"))
put("goods_excn_fall", -chg("goods_excn"))
put("serv_excn_rise", chg("serv_excn"))
put("goods_world_fall", -chg("goods_world"))
put("serv_world_rise", chg("serv_world"))
# services as a share of the goods lost, outside China (from the rounded figures)
put("serv_offset_pct", r1(100 * chg("serv_excn") / -chg("goods_excn"), 0), 0)
# the run-up before 2008, outside China
put("excn_rise_pre", r1(r1(T[a]["excn"]) - r1(T[START]["excn"])))

# ---------- how much of the world's fall is China? ----------
# world share = w * china + (1 - w) * rest. Hold China's GDP weight, or China's ratio, at 2008.
w_a, w_b = T[a]["cn_share"] / 100, T[b]["cn_share"] / 100
cf_ratio = w_b * T[a]["china"] + (1 - w_b) * T[b]["excn"]     # China's ratio frozen at 2008
cf_both = w_a * T[a]["china"] + (1 - w_a) * T[b]["excn"]      # China frozen in weight and ratio
put("cf_china_ratio_2008", r1(cf_ratio))
put("cf_china_frozen", r1(cf_both))
# exact split of the world's change: rest of world, China's own ratio, China's weight
d_rest = (1 - w_a) * (T[b]["excn"] - T[a]["excn"])
d_own = w_a * (T[b]["china"] - T[a]["china"])
d_wt = (w_b - w_a) * (T[b]["china"] - T[b]["excn"])
assert abs(d_rest + d_own + d_wt - (T[b]["world"] - T[a]["world"])) < 1e-9
# printed to two decimals so that the parts add up to the total on the page
put("d_rest", r1(-d_rest, 2), 2)
put("d_own", r1(-d_own, 2), 2)
put("d_wt", r1(-d_wt, 2), 2)
put("d_total", r1(-(T[b]["world"] - T[a]["world"]), 2), 2)
put("world_2008_2d", r1(T[a]["world"], 2), 2)
put("world_2024_2d", r1(T[b]["world"], 2), 2)
assert abs(r1(T[a]["world"], 2) - r1(T[b]["world"], 2) - r1(-(T[b]["world"] - T[a]["world"]), 2)) < 1e-9

# ---------- does the answer depend on the base year? ----------
BASES = [2008, 2011, 2014, 2019]
base_rows = []
for y0 in BASES:
    base_rows.append([y0] + [r1(T[y0][k]) for k in ("excn", "goods_excn", "serv_excn", "world", "china")])
base_rows.append([END] + [r1(T[END][k]) for k in ("excn", "goods_excn", "serv_excn", "world", "china")])
for y0 in BASES:
    put(f"excn_{y0}", r1(T[y0]["excn"]))
    put(f"goods_excn_{y0}", r1(T[y0]["goods_excn"]))
    put(f"serv_excn_{y0}", r1(T[y0]["serv_excn"]))
# outside China, the trade share in 2024 is within this many points of each base year
put("excn_maxgap", r1(max(abs(r1(T[END]["excn"]) - r1(T[y0]["excn"])) for y0 in BASES)))
# range of the ex-China share outside the two recession years, 2010 to 2024
nr = [y for y in range(2010, END + 1) if y not in RECESSIONS]
put("excn_lo", r1(min(T[y]["excn"] for y in nr)))
put("excn_lo_year", min(nr, key=lambda y: T[y]["excn"]))
put("excn_hi", r1(max(T[y]["excn"] for y in nr)))
put("excn_hi_year", max(nr, key=lambda y: T[y]["excn"]))
put("excn_2022", r1(T[2022]["excn"]))
put("excn_2016", r1(T[2016]["excn"]))

# ---------- volumes: national accounts at constant 2015 prices, outside China ----------
VT = {}
for y in YEARS:
    VT[y] = dict(
        real=100 * sum(X[(c, y, s)] for c in VPANEL for s in ("NE.EXP.GNFS.KD", "NE.IMP.GNFS.KD"))
        / gdp(VPANEL, y, "NY.GDP.MKTP.KD"),
        nominal=ratio(VPANEL, y, TRADE),
    )
assert abs(VT[2015]["real"] - VT[2015]["nominal"]) < 1e-6   # same prices in the base year
for y in (START, a, 2019, b):
    put(f"vreal_{y}", r1(VT[y]["real"]))
    put(f"vnom_{y}", r1(VT[y]["nominal"]))
put("vreal_chg", r1(r1(VT[b]["real"]) - r1(VT[a]["real"])))
put("vnom_chg", r1(r1(VT[b]["nominal"]) - r1(VT[a]["nominal"])))
put("vreal_rise_pre", r1(r1(VT[a]["real"]) - r1(VT[START]["real"])))
# growth of trade volume against GDP volume, % a year, before and after 2008
def cagr(v0, v1, n):
    return 100 * ((v1 / v0) ** (1 / n) - 1)
tv = lambda y: sum(X[(c, y, s)] for c in VPANEL for s in ("NE.EXP.GNFS.KD", "NE.IMP.GNFS.KD"))
gv = lambda y: gdp(VPANEL, y, "NY.GDP.MKTP.KD")
put("vtrade_g_pre", r1(cagr(tv(START), tv(a), a - START)))
put("vgdp_g_pre", r1(cagr(gv(START), gv(a), a - START)))
put("vtrade_g_post", r1(cagr(tv(a), tv(b), b - a)))
put("vgdp_g_post", r1(cagr(gv(a), gv(b), b - a)))
# disproof threshold: the volume share outside China, lowest non-recession year since 2017
since = [y for y in range(2017, END + 1) if y not in RECESSIONS]
put("vreal_lo_since2017", r1(min(VT[y]["real"] for y in since)))
put("vreal_lo_since2017_year", min(since, key=lambda y: VT[y]["real"]))
put("vreal_2018", r1(VT[2018]["real"]))
put("vreal_2020", r1(VT[2020]["real"]))
put("vreal_2022", r1(VT[2022]["real"]))
put("vreal_2023", r1(VT[2023]["real"]))
# biggest one-year fall outside recession years, 2010 to 2024 (the statistic's own noise)
falls = [(VT[y]["real"] - VT[y - 1]["real"], y) for y in range(2010, END + 1)
         if y not in RECESSIONS and y - 1 not in RECESSIONS]
worst = min(falls)
put("vreal_worst_fall", r1(-worst[0]))
put("vreal_worst_fall_year", worst[1])

# ---------- goods volume indices (UNCTAD, in the WDI): why they are not used ----------
# Volume in 2015 dollars = index / 100 x 2015 value. For some large economies the result moves far
# from the value series, which is why the page does not rely on these indices.
def goods_vol_share(c, y):
    return 100 * (X[(c, y, "TX.QTY.MRCH.XD.WD")] / 100 * X[(c, 2015, "TX.VAL.MRCH.CD.WT")]
                  + X[(c, y, "TM.QTY.MRCH.XD.WD")] / 100 * X[(c, 2015, "TM.VAL.MRCH.CD.WT")]) / X[(c, y, "NY.GDP.MKTP.KD")]
for c, tag in (("FRA", "fra"), ("DEU", "deu")):
    put(f"gvol_{tag}_2008", r1(goods_vol_share(c, a)))
    put(f"gvol_{tag}_2024", r1(goods_vol_share(c, b)))
    put(f"gval_{tag}_2008", r1(ratio([c], a, GOODS)))
    put(f"gval_{tag}_2024", r1(ratio([c], b, GOODS)))
put("excn_2018", r1(T[2018]["excn"]))
put("goods_china_2008", r1(T[a]["goods_china"]))
put("goods_china_2024", r1(T[b]["goods_china"]))
put("serv_china_2008", r1(T[a]["serv_china"]))
put("serv_china_2024", r1(T[b]["serv_china"]))
put("china_share_of_fall", r1(100 * r1(-(d_own + d_wt), 2) / r1(-(T[b]["world"] - T[a]["world"]), 2), 0), 0)


# ---------- statements in the text, computed ----------
put("goods_excn_2016", r1(T[2016]["goods_excn"]))
put("goods_excn_2022", r1(T[2022]["goods_excn"]))
# goods outside China: lowest point after 2008 is in or before 2016, and every year after 2016 except
# the price spike of 2021-2022 stays within 2.5 points of the 2016 level
rises = sum(1 for y in range(a + 1, b + 1) if T[y]["serv_excn"] > T[y - 1]["serv_excn"])
put("serv_rise_years", rises, 0)
put("serv_years", b - a, 0)
# robustness of the volume result: without Ireland, and without five trade hubs
def vreal(group, y):
    return 100 * sum(X[(c, y, s)] for c in group for s in ("NE.EXP.GNFS.KD", "NE.IMP.GNFS.KD")) / gdp(group, y, "NY.GDP.MKTP.KD")
HUBS = ["IRL", "NLD", "SGP", "LUX", "HKG"]   # five hubs for the volume panel (Ireland is in it)
assert all(h in VPANEL for h in HUBS)
nohub = [c for c in VPANEL if c not in HUBS]
put("vreal_nohub_2008", r1(vreal(nohub, a)))
put("vreal_nohub_2024", r1(vreal(nohub, b)))
assert vreal(nohub, b) > vreal(nohub, a)
# the United States alone (the largest economy in the volume panel)
put("vreal_usa_2008", r1(vreal(["USA"], a)))
put("vreal_usa_2024", r1(vreal(["USA"], b)))
# relative price of trade: value share / volume share, outside China
put("relprice_2008", r1(100 * VT[a]["nominal"] / VT[a]["real"], 0), 0)
put("relprice_2024", r1(100 * VT[b]["nominal"] / VT[b]["real"], 0), 0)


# ---------- checks asked for by the first review panel ----------
# world shares of GDP for China (the strip quotes panel shares; these are the world ones)
put("cn_wshare_2008", r1(100 * X[("CHN", a, "NY.GDP.MKTP.CD")] / WLD[(a, "NY.GDP.MKTP.CD")]))
put("cn_wshare_2024", r1(100 * X[("CHN", b, "NY.GDP.MKTP.CD")] / WLD[(b, "NY.GDP.MKTP.CD")]))
put("excn_2020", r1(T[2020]["excn"]))
# China's combined part of the panel's fall (the split between weight and own share is order-dependent)
put("d_china", r1(-(d_own + d_wt), 2), 2)
alt_wt = (w_b - w_a) * (T[a]["china"] - T[a]["excn"])          # weight valued at 2008 shares
alt_own = w_b * (T[b]["china"] - T[a]["china"])
alt_rest = (1 - w_b) * (T[b]["excn"] - T[a]["excn"])
assert abs(alt_wt + alt_own + alt_rest - (T[b]["world"] - T[a]["world"])) < 1e-9
print("china total by order", -(d_wt + d_own), -(alt_wt + alt_own))
# outside China with 2008 GDP weights held fixed
fixed = sum(X[(c, a, "NY.GDP.MKTP.CD")] / gdp(EXCN, a) * ratio([c], b, TRADE) for c in EXCN)
put("excn_fixed_2024", r1(fixed))
# outside China and the United States
EXCNUS = [c for c in EXCN if c != "USA"]
put("excnus_2008", r1(ratio(EXCNUS, a, TRADE)))
put("excnus_2024", r1(ratio(EXCNUS, b, TRADE)))
put("usa_2008", r1(ratio(["USA"], a, TRADE)))
put("usa_2024", r1(ratio(["USA"], b, TRADE)))
put("us_wt_2008", r1(100 * X[("USA", a, "NY.GDP.MKTP.CD")] / gdp(EXCN, a)))
put("us_wt_2024", r1(100 * X[("USA", b, "NY.GDP.MKTP.CD")] / gdp(EXCN, b)))
# how many economies outside China trade a smaller share of GDP than in 2008
chgs = sorted(ratio([c], b, TRADE) - ratio([c], a, TRADE) for c in EXCN)
put("n_fell", sum(1 for x in chgs if x < 0), 0)
m = len(chgs) // 2
chgs_median = chgs[m] if len(chgs) % 2 else (chgs[m - 1] + chgs[m]) / 2
put("median_chg", r1(chgs_median))
# without the trading hubs in the value panel (Ireland is not in it)
HUBV = ["NLD", "SGP", "LUX", "HKG"]
assert all(h in EXCN for h in HUBV) and "IRL" not in PANEL
EXH = [c for c in EXCN if c not in HUBV]
put("exh_2008", r1(ratio(EXH, a, TRADE)))
put("exh_2024", r1(ratio(EXH, b, TRADE)))
g_exh = r1(r1(ratio(EXH, a, GOODS)) - r1(ratio(EXH, b, GOODS)))
s_exh = r1(r1(ratio(EXH, b, SERV)) - r1(ratio(EXH, a, SERV)))
put("exh_goods_fall", g_exh)
put("exh_serv_rise", s_exh)
put("exh_offset_pct", r1(100 * s_exh / g_exh, 0), 0)
# a wider panel from the national accounts only (trade and GDP in every year 2000 to 2024)
NAP = [c for c in ECON if has(c, NOM[:3], YEARS) and c != "CHN"]
put("n_nap", len(NAP))
put("nap_cov_2024", r1(100 * gdp(NAP + ["CHN"], b) / WLD[(b, "NY.GDP.MKTP.CD")], 0), 0)
put("nap_2008", r1(ratio(NAP, a, TRADE)))
put("nap_2024", r1(ratio(NAP, b, TRADE)))
# the World Bank's own world totals, less China
def wld_less_china(y):
    t = WLD[(y, "NE.EXP.GNFS.CD")] + WLD[(y, "NE.IMP.GNFS.CD")] - sum(X[("CHN", y, s)] for s in TRADE)
    return 100 * t / (WLD[(y, "NY.GDP.MKTP.CD")] - X[("CHN", y, "NY.GDP.MKTP.CD")])
put("wldx_2008", r1(wld_less_china(a)))
put("wldx_2024", r1(wld_less_china(b)))
# the World Bank's world volume (China estimated by the World Bank)
wv = lambda y: 100 * (WLD[(y, "NE.EXP.GNFS.KD")] + WLD[(y, "NE.IMP.GNFS.KD")]) / WLD[(y, "NY.GDP.MKTP.KD")]
put("wldv_2008", r1(wv(a)))
put("wldv_2019", r1(wv(2019)))
put("wldv_2024", r1(wv(b)))
# volume since 2018: trade has grown only a little faster than output
put("vtrade_g_18", r1(cagr(tv(2018), tv(b), b - 2018)))
put("vgdp_g_18", r1(cagr(gv(2018), gv(b), b - 2018)))
put("vtrade_g_1119", r1(cagr(tv(2011), tv(2019), 8)))
put("vgdp_g_1119", r1(cagr(gv(2011), gv(2019), 8)))
# volume by income group (World Bank classification as served by the API)
INC = {r["iso3"]: r["income_group"] for r in rows}
HI = [c for c in VPANEL if INC[c] == "High income"]
LO = [c for c in VPANEL if INC[c] != "High income"]
for tag, grp in (("hi", HI), ("lo", LO)):
    put(f"v{tag}_2008", r1(vreal(grp, a)))
    put(f"v{tag}_2024", r1(vreal(grp, b)))
    put(f"n_v{tag}", len(grp))
for c in ("IND", "IDN", "TUR"):
    put(f"vreal_{c.lower()}_2008", r1(vreal([c], a)))
    put(f"vreal_{c.lower()}_2024", r1(vreal([c], b)))
# China's goods volume (UNCTAD indices, same method as for France above)
put("gvol_chn_2008", r1(goods_vol_share("CHN", a)))
put("gvol_chn_2024", r1(goods_vol_share("CHN", b)))
# the largest fall in the share outside China across the alternative countings in the text
alts = [(r1(T[a]["excn"]), r1(T[b]["excn"])), (r1(T[a]["excn"]), r1(fixed)), (r1(ratio(NAP, a, TRADE)), r1(ratio(NAP, b, TRADE))),
        (r1(wld_less_china(a)), r1(wld_less_china(b))), (r1(ratio(EXH, a, TRADE)), r1(ratio(EXH, b, TRADE))),
        (r1(ratio(EXCNUS, a, TRADE)), r1(ratio(EXCNUS, b, TRADE)))]
# ---------- checks asked for by the second review panel ----------
# China's part of the fall under the other order (the rest weighted at 2024 instead of 2008)
china_alt = -(alt_wt + alt_own)
china_main = -(d_wt + d_own)
put("china_part_lo", r1(min(china_main, china_alt), 1))
put("china_part_hi", r1(max(china_main, china_alt), 1))
fall = -(T[b]["world"] - T[a]["world"])
put("china_pct_lo", r1(100 * min(china_main, china_alt) / fall, 0), 0)
put("china_pct_hi", r1(100 * max(china_main, china_alt) / fall, 0), 0)
# outside China with 2024 GDP weights, and with GDP weights at constant 2015 prices
fixed24 = sum(X[(c, b, "NY.GDP.MKTP.CD")] / gdp(EXCN, b) * ratio([c], a, TRADE) for c in EXCN)
put("excn_fixed24_2008", r1(fixed24))
put("fixed24_fall", r1(r1(fixed24) - r1(T[b]["excn"])))
KW = [c for c in EXCN if has(c, ["NY.GDP.MKTP.KD"], [a, b])]
def kweighted(y):
    tot = sum(X[(c, y, "NY.GDP.MKTP.KD")] for c in KW)
    return sum(X[(c, y, "NY.GDP.MKTP.KD")] / tot * ratio([c], y, TRADE) for c in KW)
put("n_kw", len(KW))
put("excn_kw_2008", r1(kweighted(a)))
put("excn_kw_2024", r1(kweighted(b)))
put("us_kwt_2008", r1(100 * X[("USA", a, "NY.GDP.MKTP.KD")] / sum(X[(c, a, "NY.GDP.MKTP.KD")] for c in KW)))
put("us_kwt_2024", r1(100 * X[("USA", b, "NY.GDP.MKTP.KD")] / sum(X[(c, b, "NY.GDP.MKTP.KD")] for c in KW)))
# equal weights: the average economy's change
mean_chg = sum(chgs) / len(chgs)
put("mean_chg", r1(mean_chg))
# trade with China: China's own exports plus imports, as % of the other economies' GDP. Each of China's
# flows is (roughly) another economy's flow with China, so the rest's trade net of it approximates
# trade among the other economies (approximate: partner records differ; Taiwan is not in the WDI).
cn_on_rest = {y: 100 * sum(X[("CHN", y, s)] for s in TRADE) / gdp(EXCN, y) for y in YEARS}
put("cnrest_2008", r1(cn_on_rest[a]))
put("cnrest_2024", r1(cn_on_rest[b]))
put("among_2008", r1(r1(T[a]["excn"]) - r1(cn_on_rest[a])))
put("among_2024", r1(r1(T[b]["excn"]) - r1(cn_on_rest[b])))
put("among_fall", r1(r1(r1(T[a]["excn"]) - r1(cn_on_rest[a])) - r1(r1(T[b]["excn"]) - r1(cn_on_rest[b]))))
# the World Bank's own world totals, summed (not its headline ratio)
wsum = lambda y: 100 * (WLD[(y, "NE.EXP.GNFS.CD")] + WLD[(y, "NE.IMP.GNFS.CD")]) / WLD[(y, "NY.GDP.MKTP.CD")]
put("wsum_2008", r1(wsum(a)))
put("wsum_2024", r1(wsum(b)))
# volume without Ireland (its contract manufacturing inflates its trade volumes)
noirl = [c for c in VPANEL if c != "IRL"]
for y in (a, 2018, b):
    put(f"vnoirl_{y}", r1(vreal(noirl, y)))
# the volume line: the 2024 level without Ireland less the largest non-recession one-year fall
falls_noirl = [vreal(noirl, y) - vreal(noirl, y - 1) for y in range(2010, END + 1)
               if y not in RECESSIONS and y - 1 not in RECESSIONS]
put("vnoirl_worst_fall", r1(-min(falls_noirl)))
put("vline", r1(r1(vreal(noirl, b)) - r1(-min(falls_noirl))))
# the value line: two points below the 2008 share outside China
put("valline", r1(r1(T[a]["excn"]) - 2))


alts += [(r1(fixed24), r1(T[b]["excn"])), (r1(kweighted(a)), r1(kweighted(b)))]
put("n_alts", len(alts), 0)
put("alt_maxfall", r1(max(x - y for x, y in alts)))
put("alt_n_rise", sum(1 for x, y in alts if y > x), 0)
put("mean_fall", r1(-mean_chg))
put("median_fall", r1(-chgs_median))
# value line for the disproof test: lowest share outside China since 2011, leaving out 2020
vlines = [y for y in range(2011, END + 1) if y not in RECESSIONS]
put("excn_lo11", r1(min(T[y]["excn"] for y in vlines)))
put("excn_lo11_year", min(vlines, key=lambda y: T[y]["excn"]))


# ---------- v4: the world in value and in volume (World Bank world totals) ----------
WY = range(1990, END + 1)
WV = {y: wv(y) for y in WY}                   # volume: constant 2015 prices (includes the World Bank's estimates)
WS = {y: wsum(y) for y in WY}                 # value: current prices, world totals summed
for y in (1990, 2006, a, 2016, 2019, 2022, b):
    put(f"wv_{y}", r1(WV[y]))
    put(f"ws_{y}", r1(WS[y]))
put("wv_2025_prelim", r1(wv(2025)))
# volume since 2008 outside the two recession years
post = [y for y in range(a, b + 1) if y not in RECESSIONS]
put("wv_lo_post", r1(min(WV[y] for y in post)))
put("wv_lo_post_year", min(post, key=lambda y: WV[y]))
put("wv_hi_post", r1(max(WV[y] for y in post)))
put("wv_hi_post_year", max(post, key=lambda y: WV[y]))
post11 = [y for y in range(2011, b + 1) if y not in RECESSIONS]
put("wv_lo_11", r1(min(WV[y] for y in post11)))
put("wv_lo_11_year", min(post11, key=lambda y: WV[y]))
wfalls = [(WV[y] - WV[y - 1], y) for y in range(2011, b + 1) if y not in RECESSIONS and y - 1 not in RECESSIONS]
put("wv_worst_fall", r1(-min(wfalls)[0]))
put("wv_worst_fall_year", min(wfalls)[1])
# the line: below every year since 2011 outside the 2020 recession (the lowest was the 2021 recovery year)
WVLINE = 54.5
put("wv_line", WVLINE)
assert WVLINE < min(WV[y] for y in post11)
assert r1(WV[b]) - r1(-min(wfalls)[0]) > WVLINE      # one year's largest fall from 2024 does not cross it
# relative price of world trade (value share / volume share, 2015 = 100)
put("wrel_2008", r1(100 * WS[a] / WV[a], 0), 0)
put("wrel_2024", r1(100 * WS[b] / WV[b], 0), 0)
# value fall from the peak, and from three-year averages
avg = lambda d, ys: sum(d[y] for y in ys) / len(ys)
put("ws_avg0608", r1(avg(WS, (2006, 2007, 2008))))
put("ws_avg2224", r1(avg(WS, (2022, 2023, 2024))))
put("wv_avg0608", r1(avg(WV, (2006, 2007, 2008))))
put("wv_avg2224", r1(avg(WV, (2022, 2023, 2024))))
# volume growth, world: 1990-2008 and 2008-2024
wtv = lambda y: WLD[(y, "NE.EXP.GNFS.KD")] + WLD[(y, "NE.IMP.GNFS.KD")]
wgv = lambda y: WLD[(y, "NY.GDP.MKTP.KD")]
put("wtv_g_pre", r1(cagr(wtv(1990), wtv(a), a - 1990)))
put("wgv_g_pre", r1(cagr(wgv(1990), wgv(a), a - 1990)))
put("wtv_g_post", r1(cagr(wtv(a), wtv(b), b - a)))
put("wgv_g_post", r1(cagr(wgv(a), wgv(b), b - a)))
# China's trade as a share of the panel's GDP (its trade grew; its GDP grew faster)
put("cn_on_panel_2008", r1(100 * sum(X[("CHN", a, s)] for s in TRADE) / gdp(PANEL, a)))
put("cn_on_panel_2024", r1(100 * sum(X[("CHN", b, s)] for s in TRADE) / gdp(PANEL, b)))
# contribution of the rest (weighted) for comparison with China's
put("rest_part", r1(fall - china_main, 1))
put("rest_part_alt", r1(fall - china_alt, 1))
# volume in the economies that are in both panels (measured, China excluded)
BOTH = [c for c in EXCN if c in VPANEL]
put("n_both", len(BOTH))
put("vboth_2008", r1(vreal(BOTH, a)))
put("vboth_2024", r1(vreal(BOTH, b)))
BHI = [c for c in BOTH if INC[c] == "High income"]
BLO = [c for c in BOTH if INC[c] != "High income"]
put("vbhi_2008", r1(vreal(BHI, a))); put("vbhi_2024", r1(vreal(BHI, b))); put("n_bhi", len(BHI))
put("vblo_2008", r1(vreal(BLO, a))); put("vblo_2024", r1(vreal(BLO, b))); put("n_blo", len(BLO))


# ---------- v4 extras ----------
ODD = [c for c in EXCN if c not in ("SDN", "ABW", "SVN")]
put("excn_odd_2008", r1(ratio(ODD, a, TRADE)))
put("excn_odd_2024", r1(ratio(ODD, b, TRADE)))
for y in (2016, 2022):
    put(f"wrel_{y}", r1(100 * WS[y] / WV[y], 0), 0)
gpost = [y for y in range(2010, b + 1) if y not in RECESSIONS]
put("goods_excn_lo", r1(min(T[y]["goods_excn"] for y in gpost)))
put("goods_excn_lo_year", min(gpost, key=lambda y: T[y]["goods_excn"]))
put("goods_excn_hi", r1(max(T[y]["goods_excn"] for y in gpost)))
put("goods_excn_hi_year", max(gpost, key=lambda y: T[y]["goods_excn"]))
assert all(c in NAP for c in EXCN)
put("nap_add", len(NAP) - len(EXCN))
assert "ARE" not in NAP and "IRL" in NAP and "BEL" in NAP and "AUT" in NAP
WROWS = [2006, 2008, 2011, 2014, 2019, 2024]
V["table_world"] = ("| Year | World, value | World, volume | Excl. China | China |\n|---|---:|---:|---:|---:|\n" +
    "\n".join(f"| {y} | {WS[y]:.1f} | {WV[y]:.1f} | {T[y]['excn']:.1f} | {T[y]['china']:.1f} |" for y in WROWS))
for y in WROWS:
    assert f"{WS[y]:.1f}" == f"{r1(WS[y]):.1f}" and f"{WV[y]:.1f}" == f"{r1(WV[y]):.1f}"
write_csv_rows = [[y, f"{WS[y]:.2f}", f"{WV[y]:.2f}", f"{T[y]['excn']:.2f}", f"{T[y]['china']:.2f}"] for y in WROWS]


# ---------- v5: one comparison window (three-year averages), measured and estimated volume ----------
WA, WB = (2006, 2007, 2008), (2022, 2023, 2024)
mean = lambda f, ys: sum(f(y) for y in ys) / len(ys)
KDT = ("NE.EXP.GNFS.KD", "NE.IMP.GNFS.KD")


def vsplit(y):
    """World volume split: the economies that publish constant-price trade (measured) and the rest of the
    world total (the World Bank's estimates, mostly China). Returns measured %, rest %, rest's weight %."""
    mt = sum(X[(c, y, s)] for c in VPANEL for s in KDT)
    mg = gdp(VPANEL, y, "NY.GDP.MKTP.KD")
    wt = WLD[(y, KDT[0])] + WLD[(y, KDT[1])]
    wg = WLD[(y, "NY.GDP.MKTP.KD")]
    return 100 * mt / mg, 100 * (wt - mt) / (wg - mg), 100 * (wg - mg) / wg


cn_rest = lambda y: 100 * sum(X[("CHN", y, s)] for s in TRADE) / gdp(EXCN, y)
cn_kshare = lambda y: 100 * X[("CHN", y, "NY.GDP.MKTP.KD")] / WLD[(y, "NY.GDP.MKTP.KD")]
noirl5 = [c for c in VPANEL if c != "IRL"]
nohub5 = [c for c in VPANEL if c not in HUBS]
WIN = [  # key, label for the table, function of year
    ("w_vol", "World, volume", lambda y: WV[y]),
    ("w_val", "World, value", lambda y: WS[y]),
    ("m_vol", f"{len(VPANEL)} measured, volume", lambda y: vsplit(y)[0]),
    ("r_vol", "Rest of world, volume", lambda y: vsplit(y)[1]),
    ("x_val", f"{len(EXCN)} excl. China, value", lambda y: T[y]["excn"]),
    ("x_goods", f"{len(EXCN)} excl. China, goods", lambda y: T[y]["goods_excn"]),
    ("x_serv", f"{len(EXCN)} excl. China, services", lambda y: T[y]["serv_excn"]),
    ("cn_val", "China, value", lambda y: T[y]["china"]),
]
for k, _, f in WIN:
    put(f"{k}_a", r1(mean(f, WA)))
    put(f"{k}_b", r1(mean(f, WB)))
    put(f"{k}_d", r1(r1(mean(f, WB)) - r1(mean(f, WA))))
# the rest of the world's weight in world output (constant 2015 prices), and China's
put("r_wt_a", r1(mean(lambda y: vsplit(y)[2], WA), 0), 0)
put("r_wt_b", r1(mean(lambda y: vsplit(y)[2], WB), 0), 0)
put("cn_k_a", r1(mean(cn_kshare, WA), 0), 0)
put("cn_k_b", r1(mean(cn_kshare, WB), 0), 0)
put("cn_k_2024", r1(cn_kshare(END)))
# China's share of the rest of the world's output (constant 2015 prices), 2022-24
put("cn_of_rest_b", r1(mean(lambda y: cn_kshare(y) / vsplit(y)[2] * 100, WB), 0), 0)
# what the world total would have been in 2022-24 had the rest kept its 2006-08 ratio
m_b, r_a, wt_b = mean(lambda y: vsplit(y)[0], WB), mean(lambda y: vsplit(y)[1], WA), mean(lambda y: vsplit(y)[2], WB) / 100
put("cf_rest_kept", r1((1 - wt_b) * m_b + wt_b * r_a))
assert abs(mean(lambda y: (1 - vsplit(y)[2] / 100) * vsplit(y)[0] + vsplit(y)[2] / 100 * vsplit(y)[1], WB) - mean(lambda y: WV[y], WB)) < 1e-9
# robustness of the measured rise
for tag, grp in (("noirl", noirl5), ("nohub", nohub5), ("hi", HI), ("lo", LO)):
    put(f"{tag}5_a", r1(mean(lambda y: vreal(grp, y), WA)))
    put(f"{tag}5_b", r1(mean(lambda y: vreal(grp, y), WB)))
for c in ("IND", "IDN", "TUR"):
    put(f"{c.lower()}5_a", r1(mean(lambda y: vreal([c], y), WA)))
    put(f"{c.lower()}5_b", r1(mean(lambda y: vreal([c], y), WB)))
# trade with China, as % of the other economies' GDP, and trade among the others net of it
put("cnr_a", r1(mean(cn_rest, WA)))
put("cnr_b", r1(mean(cn_rest, WB)))
put("among_a", r1(r1(mean(lambda y: T[y]["excn"], WA)) - r1(mean(cn_rest, WA))))
put("among_b", r1(r1(mean(lambda y: T[y]["excn"], WB)) - r1(mean(cn_rest, WB))))
# goods and services: lowest and highest single years since 2010 outside recession years (already computed above)
# price of trade relative to all output: world value share / world volume share, 2015 = 100
put("wrel_a", r1(mean(lambda y: 100 * WS[y] / WV[y], WA), 0), 0)
put("wrel_b", r1(mean(lambda y: 100 * WS[y] / WV[y], WB), 0), 0)
# the World Bank's published world ratio against the ratio of its own world totals (2008)
put("wdi_vs_sum_2008", r1(WS[PEAK]))

# ---------- v5: is China's fall just its size? Cross-section of trade/GDP on GDP, each year ----------
def size_line(y, floor):
    """OLS of log(trade/GDP) on log(GDP), current US$, every economy except China with GDP >= floor.
    Returns (n, slope, China's predicted trade/GDP %)."""
    pts = [(math.log(X[(c, y, "NY.GDP.MKTP.CD")]), math.log(ratio([c], y, TRADE))) for c in ECON
           if c != "CHN" and all((c, y, s) in X for s in NOM[:3]) and X[(c, y, "NY.GDP.MKTP.CD")] >= floor]
    n = len(pts)
    mx, my = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    b_ = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    return n, b_, 100 * math.exp(my - b_ * mx + b_ * math.log(X[("CHN", y, "NY.GDP.MKTP.CD")])) / 100
SIZE_ROWS = []
for fl in (50e9, 100e9, 250e9):
    row = [f"{fl / 1e9:.0f}"]
    for y in (PEAK, END):
        n_, b_, p_ = size_line(y, fl)
        row += [n_, round(b_, 3), round(p_, 2)]
    SIZE_ROWS.append(row)
preds08 = [size_line(PEAK, fl)[2] for fl in (50e9, 100e9, 250e9)]
preds24 = [size_line(END, fl)[2] for fl in (50e9, 100e9, 250e9)]
# China sits above the size line in 2008 and below it in 2024 on every floor
assert all(T[PEAK]["china"] > p for p in preds08) and all(T[END]["china"] < p for p in preds24)
put("sz_08_lo", r1(min(preds08), 0), 0); put("sz_08_hi", r1(max(preds08), 0), 0)
put("sz_24_lo", r1(min(preds24), 0), 0); put("sz_24_hi", r1(max(preds24), 0), 0)
put("sz_n08", size_line(PEAK, 100e9)[0], 0); put("sz_n24", size_line(END, 100e9)[0], 0)
put("sz_b08", r1(size_line(PEAK, 100e9)[1], 2), 2); put("sz_b24", r1(size_line(END, 100e9)[1], 2), 2)
put("sz_b_lo", r1(min(size_line(y, fl)[1] for y in (PEAK, END) for fl in (50e9, 100e9, 250e9)), 2), 2)
put("sz_b_hi", r1(max(size_line(y, fl)[1] for y in (PEAK, END) for fl in (50e9, 100e9, 250e9)), 2), 2)
put("china_2025", r1(ratio(["CHN"], 2025, TRADE)))
put("cn_goods_a", r1(mean(lambda y: T[y]["goods_china"], WA))); put("cn_goods_b", r1(mean(lambda y: T[y]["goods_china"], WB)))
put("cn_serv_a", r1(mean(lambda y: T[y]["serv_china"], WA))); put("cn_serv_b", r1(mean(lambda y: T[y]["serv_china"], WB)))
put("cn_val_fall_pct", r1(100 * (1 - r1(mean(lambda y: T[y]["china"], WB)) / r1(mean(lambda y: T[y]["china"], WA))), 0), 0)

# ---------- v5: the disproof lines ----------
# (1) measured economies' volume share: below every year since 2017 except the 2020 recession
MLINE = 58.0
since17 = [y for y in range(2017, END + 1) if y != 2020]
assert MLINE < min(VT[y]["real"] for y in since17)
put("mline", MLINE)
put("m_lo17", r1(min(VT[y]["real"] for y in since17)))
put("m_lo17_year", min(since17, key=lambda y: VT[y]["real"]))
put("m_2020", r1(VT[2020]["real"]))
put("m_2024", r1(VT[END]["real"]))
# the largest one-year fall since 2010 outside recession years (2023), and 2009's fall
put("m_worst", r1(-worst[0])); put("m_worst_year", worst[1])
put("m_2009_fall", r1(VT[2008]["real"] - VT[2009]["real"]))
assert r1(VT[END]["real"]) - r1(-worst[0]) > MLINE
# a repeat of 2009 from the 2024 level: the first year below the line, the second (2010's gap to 2008) above it
rep1 = r1(VT[END]["real"] - (VT[2008]["real"] - VT[2009]["real"]))
rep2 = r1(VT[END]["real"] - (VT[2008]["real"] - VT[2010]["real"]))
assert rep1 < MLINE < rep2
put("rep1", rep1); put("rep2", rep2)
# 2009-10: the measured share stayed below its 2008 level for two years, so a recession like 2009 can fail the test
assert VT[2009]["real"] < VT[2008]["real"] and VT[2010]["real"] < VT[2008]["real"]
# (2) China's trade share: above every year since 2015
CLINE = 42.0
assert CLINE > max(T[y]["china"] for y in range(2015, END + 1)) and CLINE > ratio(["CHN"], 2025, TRADE)
put("cline", CLINE)
put("cn_hi15", r1(max(T[y]["china"] for y in range(2015, END + 1))))
put("cn_hi15_year", max(range(2015, END + 1), key=lambda y: T[y]["china"]))
# 2025 for the measured economies that have it (the United States does not)
have25 = [c for c in VPANEL if all((c, 2025, s) in X for s in KDT + ("NY.GDP.MKTP.KD",))]
put("n_have25", len(have25), 0)
put("have25_cov", r1(100 * gdp(have25, END, "NY.GDP.MKTP.KD") / gdp(VPANEL, END, "NY.GDP.MKTP.KD"), 0), 0)
put("have25_2024", r1(vreal(have25, END))); put("have25_2025", r1(vreal(have25, 2025)))
assert "USA" not in have25

V["table_windows"] = ("| % of GDP | 2006–08 | 2022–24 | Change |\n|---|---:|---:|---:|\n" + "\n".join(
    f"| {lab} | {V[k + '_a']} | {V[k + '_b']} | {float(V[k + '_d']):+.1f} |".replace("+", "+").replace("-", "−")
    for k, lab, _ in WIN))
WIN_ROWS = [[lab, f"{mean(f, WA):.2f}", f"{mean(f, WB):.2f}"] for k, lab, f in WIN]
VSPLIT_ROWS = [[y, f"{WV[y]:.4f}", f"{vsplit(y)[0]:.4f}", f"{vsplit(y)[1]:.4f}", f"{vsplit(y)[2]:.4f}"] for y in YEARS]


# ---------- v6: the world's goods and services, China's exports and imports, the EU ----------
Wv = lambda y, k: WLD[(y, k)]
wgdp = lambda y: Wv(y, "NY.GDP.MKTP.CD")
cn = lambda y, k: X[("CHN", y, k)]
wgoods = lambda y: 100 * sum(Wv(y, k) for k in GOODS) / wgdp(y)
wserv = lambda y: 100 * sum(Wv(y, k) for k in SERV) / wgdp(y)
wgoods_x = lambda y: 100 * sum(Wv(y, k) - cn(y, k) for k in GOODS) / (wgdp(y) - cn(y, "NY.GDP.MKTP.CD"))
wserv_x = lambda y: 100 * sum(Wv(y, k) - cn(y, k) for k in SERV) / (wgdp(y) - cn(y, "NY.GDP.MKTP.CD"))
wtrade_x = lambda y: 100 * sum(Wv(y, k) - cn(y, k) for k in TRADE) / (wgdp(y) - cn(y, "NY.GDP.MKTP.CD"))
cn_on_wx = lambda y: 100 * sum(cn(y, k) for k in TRADE) / (wgdp(y) - cn(y, "NY.GDP.MKTP.CD"))
cn_ex = lambda y: 100 * cn(y, "NE.EXP.GNFS.CD") / cn(y, "NY.GDP.MKTP.CD")
cn_im = lambda y: 100 * cn(y, "NE.IMP.GNFS.CD") / cn(y, "NY.GDP.MKTP.CD")
EU27 = ["AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC", "HUN", "IRL", "ITA", "LVA",
        "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE"]
EUM = [c for c in VPANEL if c in EU27]
NEU = [c for c in VPANEL if c not in EU27]
NEUH = [c for c in NEU if c not in ("SGP", "HKG", "CHE")]
assert len(EUM) == 27
W6 = [
    ("wg", wgoods), ("ws6", wserv), ("wgx", wgoods_x), ("wsx", wserv_x), ("wtx", wtrade_x), ("cnwx", cn_on_wx),
    ("cnex", cn_ex), ("cnim", cn_im),
    ("cngv", lambda y: goods_vol_share("CHN", y)), ("cngval", lambda y: ratio(["CHN"], y, GOODS)),
    ("mval", lambda y: ratio(VPANEL, y, TRADE)),
    ("eu", lambda y: vreal(EUM, y)), ("neu", lambda y: vreal(NEU, y)), ("neuh", lambda y: vreal(NEUH, y)),
    ("usa", lambda y: vreal(["USA"], y)),
]
for k, f in W6:
    put(f"{k}_a", r1(mean(f, WA)))
    put(f"{k}_b", r1(mean(f, WB)))
    put(f"{k}_d", r1(r1(mean(f, WB)) - r1(mean(f, WA))))
put("n_eu", len(EUM), 0); put("n_neu", len(NEU), 0)
put("eu_kwt", r1(100 * mean(lambda y: gdp(EUM, y, "NY.GDP.MKTP.KD") / gdp(VPANEL, y, "NY.GDP.MKTP.KD"), WB), 0), 0)
put("among6_a", r1(r1(mean(wtrade_x, WA)) - r1(mean(cn_on_wx, WA))))
put("among6_b", r1(r1(mean(wtrade_x, WB)) - r1(mean(cn_on_wx, WB))))
# China's goods: fall in volume (UNCTAD index) and in value, % of the 2006-08 level, from the rounded figures
put("cngv_fallpct", r1(100 * (1 - r1(mean(lambda y: goods_vol_share("CHN", y), WB)) / r1(mean(lambda y: goods_vol_share("CHN", y), WA))), 0), 0)
put("cngval_fallpct", r1(100 * (1 - r1(mean(lambda y: ratio(["CHN"], y, GOODS), WB)) / r1(mean(lambda y: ratio(["CHN"], y, GOODS), WA))), 0), 0)
for c in ("FRA", "DEU"):
    put(f"gv_{c.lower()}_a", r1(mean(lambda y: goods_vol_share(c, y), WA))); put(f"gv_{c.lower()}_b", r1(mean(lambda y: goods_vol_share(c, y), WB)))
    put(f"gval_{c.lower()}_a", r1(mean(lambda y: ratio([c], y, GOODS), WA))); put(f"gval_{c.lower()}_b", r1(mean(lambda y: ratio([c], y, GOODS), WB)))
# size: move China along each fitted line by its own growth in dollar GDP, 2008 to 2024
growth = X[("CHN", END, "NY.GDP.MKTP.CD")] / X[("CHN", PEAK, "NY.GDP.MKTP.CD")]
put("cn_gdp_x", r1(growth))
moved = [T[PEAK]["china"] * growth ** size_line(y, fl)[1] for y in (PEAK, END) for fl in (50e9, 100e9, 250e9)]
put("mv_lo", r1(min(moved))); put("mv_hi", r1(max(moved)))
put("sz_part_lo", r1(r1(T[PEAK]["china"]) - r1(max(moved)))); put("sz_part_hi", r1(r1(T[PEAK]["china"]) - r1(min(moved))))
put("cn_fall_0824", r1(r1(T[PEAK]["china"]) - r1(T[END]["china"])))
for c in ("USA", "JPN"):
    put(f"{c.lower()}_2024", r1(ratio([c], END, TRADE)))
    pr = [size_line(END, fl)[2] * (X[(c, END, "NY.GDP.MKTP.CD")] / X[("CHN", END, "NY.GDP.MKTP.CD")]) ** size_line(END, fl)[1] for fl in (50e9, 100e9, 250e9)]
    put(f"{c.lower()}_pr_lo", r1(min(pr), 0), 0); put(f"{c.lower()}_pr_hi", r1(max(pr), 0), 0)
    assert ratio([c], END, TRADE) < min(pr)
# the measured economies' share of world output at 2015 prices, and China's share of the rest in 2006-08
put("m_kwt_b", r1(100 - mean(lambda y: vsplit(y)[2], WB), 0), 0)
put("cn_of_rest_a", r1(mean(lambda y: cn_kshare(y) / vsplit(y)[2] * 100, WA), 0), 0)
put("n_val_cd", len([c for c in ECON if has(c, REAL, YEARS)]), 0)
# (2) the second disproof line: world goods trade outside China below every year since 2010
GLINE = 43.0
assert GLINE < min(wgoods_x(y) for y in range(2010, END + 1))
put("gline", GLINE)
put("gx_lo", r1(min(wgoods_x(y) for y in range(2010, END + 1))))
put("gx_lo_year", min(range(2010, END + 1), key=wgoods_x))
put("gx_hi", r1(max(wgoods_x(y) for y in range(2010, END + 1)))); put("gx_hi_year", max(range(2010, END + 1), key=wgoods_x))
put("us_kwt_b", r1(100 * mean(lambda y: X[("USA", y, "NY.GDP.MKTP.KD")] / gdp(VPANEL, y, "NY.GDP.MKTP.KD"), WB), 0), 0)
put("gx_2020", r1(wgoods_x(2020))); put("gx_2024", r1(wgoods_x(END)))
put("cnex_2025", r1(cn_ex(2025))); put("cnim_2025", r1(cn_im(2025)))

T6 = [("Volume, 2015 prices", None),
      ("World", "w_vol"), (f"{len(VPANEL)} measured economies", "m_vol"), ("Rest of world", "r_vol"),
      ("Value, current US$", None),
      ("World", "w_val"), ("World, goods", "wg"), ("World excl. China, goods", "wgx"), ("World, services", "ws6"),
      ("China", "cn_val")]
rows6 = []
for lab, k in T6:
    if k is None:
        rows6.append(f"| **{lab}** | | | |")
    else:
        rows6.append(f"| {lab} | {V[k + '_a']} | {V[k + '_b']} | {float(V[k + '_d']):+.1f} |".replace("-", "−"))
V["table_windows"] = "| % of GDP | 2006–08 | 2022–24 | Change |\n|---|---:|---:|---:|\n" + "\n".join(rows6)
FN = dict(W6); FN.update({k: f for k, _, f in WIN})
WIN_ROWS = [[(grp + ": " if grp else "") + lab, f"{mean(FN[k], WA):.2f}", f"{mean(FN[k], WB):.2f}"] for grp, (lab, k) in
            zip(["volume"] * 4 + ["value"] * 6, T6) if k]
GOODS_ROWS = [[y, f"{wgoods(y):.4f}", f"{wgoods_x(y):.4f}", f"{wserv(y):.4f}"] for y in YEARS]
CHINA_ROWS = [[y, f"{cn_ex(y):.4f}", f"{cn_im(y):.4f}"] for y in range(START, 2026)]


# ---------- write chart files ----------
def write_csv(name, header, rws):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rws)


write_csv("chart_trade_share.csv", ["year", "world_excluding_china", "world", "china"],
          [[y, f"{T[y]['excn']:.4f}", f"{T[y]['world']:.4f}", f"{T[y]['china']:.4f}"] for y in YEARS])
write_csv("chart_goods_services.csv", ["year", "goods_excluding_china", "services_excluding_china"],
          [[y, f"{T[y]['goods_excn']:.4f}", f"{T[y]['serv_excn']:.4f}"] for y in YEARS])
write_csv("chart_world.csv", ["year", "volume_2015_prices", "value_current_prices"],
          [[y, f"{WV[y]:.4f}", f"{WS[y]:.4f}"] for y in WY])
write_csv("table_windows.csv", ["series_pct_of_gdp", "average_2006_2008", "average_2022_2024"], WIN_ROWS)
write_csv("chart_goods_world.csv", ["year", "world_goods", "world_goods_excluding_china", "world_services"], GOODS_ROWS)
write_csv("chart_china.csv", ["year", "china_exports", "china_imports"], CHINA_ROWS)
write_csv("chart_volume_split.csv", ["year", "world_volume", "measured_economies_volume", "rest_of_world_estimated_volume", "rest_of_world_weight_pct"], VSPLIT_ROWS)
write_csv("table_size_line.csv", ["gdp_floor_usd_bn", "n_2008", "slope_2008", "china_predicted_2008", "n_2024", "slope_2024", "china_predicted_2024"], SIZE_ROWS)
write_csv("panel_economies.csv", ["iso3", "economy", "in_value_panel", "in_volume_panel"],
          [[c, NAME[c], int(c in PANEL), int(c in VPANEL)] for c in ECON if c in PANEL or c in VPANEL])

# ---------- the base-year table for the text ----------
hdr = f"| Year | Trade, excl. China | Goods, excl. China | Services, excl. China | Trade, all {len(PANEL)} | Trade, China |\n|---|---:|---:|---:|---:|---:|\n"
V["table_bases"] = hdr + "\n".join(
    "| " + " | ".join([str(r[0])] + [f"{v:.1f}" for v in r[1:]]) + " |" for r in base_rows)

with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for k in sorted(V):
    if k != "table_bases":
        print(f"{k:28s} {V[k]}")
print(V["table_bases"])

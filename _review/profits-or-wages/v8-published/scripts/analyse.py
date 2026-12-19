#!/usr/bin/env python3
"""Analysis for "Did profits or wages drive euro-area inflation?"

Reads the raw Eurostat files written by fetch.py in docs/data/profits-or-wages/ and writes the chart and table
CSVs next to them, plus content/analyses/profits-or-wages/values.json (every number quoted on the page).

Definitions (annual accounts by industry, nama_10_a64, current prices, euro area EA20, NACE sections A to T):
  output            P1 (basic prices)
  inputs            P2, intermediate consumption
  labour            D1, compensation of employees
  production taxes  D29X39, other taxes less other subsidies on production
  profits           B1G - D1 - D29X39 = gross operating surplus and mixed income (B2A3G)
  margin on sales   profits / output
  profit share      profits / gross value added (B1G)
  labour-adjusted   profits less an imputed wage for the self-employed: (employed - employees) times
                    compensation per employee, industry by industry (nama_10_a64_e)
Quarterly (namq_10_gdp, seasonally and calendar adjusted, EA20): the GDP deflator's year-on-year change split
into the contributions of compensation of employees, gross operating surplus and mixed income, and taxes less
subsidies on production and imports, each per unit of real GDP (the standard income-side decomposition).

Python standard library only. Run from the repository root:  python analysis/profits-or-wages/analyse.py
"""
import collections
import csv
import json
import math
import os

SLUG = "profits-or-wages"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")

SECTIONS = list("ABCDEFGHIJKLMNOPQRST")
SECTION_NAMES = {
    "A": "Agriculture, forestry and fishing", "B": "Mining and quarrying", "C": "Manufacturing",
    "D": "Electricity, gas and steam", "E": "Water, sewerage and waste", "F": "Construction",
    "G": "Wholesale and retail trade", "H": "Transport and storage", "I": "Accommodation and food",
    "J": "Information and communication", "K": "Finance and insurance", "L": "Real estate",
    "M": "Professional and scientific", "N": "Administrative and support", "O": "Public administration",
    "P": "Education", "Q": "Health and social work", "R": "Arts and recreation", "S": "Other services",
    "T": "Households as employers",
}
SECTION_SHORT = {
    "A": "Farming", "B": "Mining", "C": "Manufacturing", "D": "Energy", "E": "Water, waste", "F": "Construction",
    "G": "Trade", "H": "Transport", "I": "Hotels, food", "J": "Info, comms", "K": "Finance", "L": "Real estate",
    "M": "Professional", "N": "Admin, support", "O": "Public admin", "P": "Education", "Q": "Health",
    "R": "Arts", "S": "Other services", "T": "Households",
}
COUNTRIES = ["EA20", "DE", "FR", "IT", "ES", "NL"]
COUNTRY_NAMES = {"EA20": "Euro area", "DE": "Germany", "FR": "France", "IT": "Italy", "ES": "Spain",
                 "NL": "Netherlands"}
FIRST, LAST = 1999, 2025
V = {}


def fmt(x, d=1, plus=False):
    s = f"{x:.{d}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    if plus and not s.startswith("-") and float(s) != 0:
        s = "+" + s
    return s.replace("-", "\u2212")


def rnd(x, d):
    """Round half away from zero (what a reader does by hand)."""
    m = 10 ** d
    return math.copysign(math.floor(abs(x) * m + 0.5 + 1e-9) / m, x)


def read(name, keys):
    d = collections.defaultdict(dict)
    with open(os.path.join(DATA, name)) as f:
        for r in csv.DictReader(f):
            d[tuple(r[k] for k in keys)][r["period"]] = float(r["value"])
    return d


def write(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


A = read("raw_eurostat_nama_10_a64.csv", ["geo", "nace_r2", "na_item"])
AE = read("raw_eurostat_nama_10_a64_e.csv", ["geo", "nace_r2", "na_item"])
Q = read("raw_eurostat_namq_10_gdp.csv", ["geo", "unit", "na_item"])


def acc(geo, ind, y):
    y = str(y)
    P1 = A[(geo, ind, "P1")][y]
    P2 = A[(geo, ind, "P2")][y]
    VA = A[(geo, ind, "B1G")][y]
    D1 = A[(geo, ind, "D1")][y]
    TX = A[(geo, ind, "D29X39")][y]
    return {"P1": P1, "P2": P2, "VA": VA, "D1": D1, "TX": TX, "PI": VA - D1 - TX}


def imputed_self(geo, ind, y):
    y = str(y)
    emp = AE.get((geo, ind, "EMP_DC"), {}).get(y)
    sal = AE.get((geo, ind, "SAL_DC"), {}).get(y)
    if emp is None or sal is None or sal == 0:
        return None
    return A[(geo, ind, "D1")][y] / sal * (emp - sal)


def total(geo, y, adj=False):
    """Sum over the sections (checked against the published TOTAL)."""
    t = collections.Counter()
    for s in SECTIONS:
        a = acc(geo, s, y)
        for k, v in a.items():
            t[k] += v
        if adj:
            imp = imputed_self(geo, s, y)
            if imp is None:
                return None
            t["IMP"] += imp
    return t


# ---------------------------------------------------------------- checks: sections add up to the total
for y in range(FIRST, LAST + 1):
    t = total("EA20", y)
    pub = acc("EA20", "TOTAL", y)
    for k in ["P1", "P2", "VA", "D1", "TX"]:
        assert abs(t[k] - pub[k]) < 0.5 + 1e-6 * abs(pub[k]), (y, k, t[k], pub[k])

# ---------------------------------------------------------------- 1. shares of output, euro area
rows = []
SH = {}
for y in range(FIRST, LAST + 1):
    t = total("EA20", y)
    ta = total("EA20", y, adj=True)
    sh = {
        "inputs": rnd(t["P2"] / t["P1"] * 100, 2),
        "labour": rnd(t["D1"] / t["P1"] * 100, 2),
        "taxes": rnd(t["TX"] / t["P1"] * 100, 2),
        "profits": rnd(t["PI"] / t["P1"] * 100, 2),
        "profit_va": rnd(t["PI"] / t["VA"] * 100, 2),
        "labour_va": rnd(t["D1"] / t["VA"] * 100, 2),
        "adj_margin": rnd((ta["PI"] - ta["IMP"]) / ta["P1"] * 100, 2) if ta else None,
        "adj_va": rnd((ta["PI"] - ta["IMP"]) / ta["VA"] * 100, 2) if ta else None,
        "output_bn": rnd(t["P1"] / 1000, 0),
    }
    SH[y] = sh
    rows.append([y, int(sh["output_bn"]), f'{sh["inputs"]:.2f}', f'{sh["labour"]:.2f}', f'{sh["taxes"]:.2f}',
                 f'{sh["profits"]:.2f}', f'{sh["profit_va"]:.2f}', f'{sh["labour_va"]:.2f}',
                 "" if sh["adj_margin"] is None else f'{sh["adj_margin"]:.2f}',
                 "" if sh["adj_va"] is None else f'{sh["adj_va"]:.2f}'])
write("table_shares.csv",
      ["year", "output_eur_bn", "inputs_pct_of_output", "labour_pct_of_output", "production_taxes_pct_of_output",
       "profits_pct_of_output", "profits_pct_of_value_added", "labour_pct_of_value_added",
       "profits_less_imputed_self_employed_pay_pct_of_output",
       "profits_less_imputed_self_employed_pay_pct_of_value_added"], rows)

BASE = 2019
rows = []
for y in range(2010, LAST + 1):
    rows.append([y] + [f"{rnd(SH[y][k] - SH[BASE][k], 2):.2f}" for k in ["inputs", "labour", "profits"]]
                + [f"{rnd(SH[y]['profit_va'] - SH[BASE]['profit_va'], 2):.2f}"])
write("chart_lead_shares.csv", ["year", "inputs_pp", "labour_pp", "profits_pp", "profit_share_of_value_added_pp"],
      rows)

for y in [1999, 2008, 2015, 2019, 2020, 2021, 2022, 2023, 2024, 2025]:
    for k in ["inputs", "labour", "taxes", "profits", "profit_va", "labour_va", "adj_margin", "adj_va"]:
        V[f"{k}_{y}"] = fmt(SH[y][k], 2)
    V[f"output_bn_{y}"] = f"{int(SH[y]['output_bn']):,}"
for a, b in [(2019, 2021), (2021, 2022), (2022, 2023), (2021, 2023), (2019, 2022), (2019, 2023), (2019, 2025), (2021, 2025),
             (2023, 2025)]:
    for k in ["inputs", "labour", "taxes", "profits", "profit_va", "labour_va", "adj_margin", "adj_va"]:
        d = rnd(SH[b][k] - SH[a][k], 2)
        V[f"d_{k}_{a}_{b}"] = fmt(d, 2, plus=True)
        V[f"d_{k}_{a}_{b}_abs"] = fmt(abs(d), 2)
# share of the 2022 rise in inputs' share that came out of labour's share and out of profits'
din = rnd(SH[2022]["inputs"] - SH[2019]["inputs"], 2)
dlab = rnd(SH[2022]["labour"] - SH[2019]["labour"], 2)
dpro = rnd(SH[2022]["profits"] - SH[2019]["profits"], 2)
dtax = rnd(SH[2022]["taxes"] - SH[2019]["taxes"], 2)
assert abs(din + dlab + dpro + dtax) < 0.021, (din, dlab, dpro, dtax)
V["labour_part_2022_pct"] = fmt(-dlab / din * 100, 0)
V["profit_part_2022_pct"] = fmt(-dpro / din * 100, 0)
# the long range of the margin on sales
m_years = range(FIRST, LAST + 1)
mins = min(m_years, key=lambda y: SH[y]["profits"])
maxs = max(m_years, key=lambda y: SH[y]["profits"])
V["margin_min"], V["margin_min_year"] = fmt(SH[mins]["profits"], 2), str(mins)
V["margin_max"], V["margin_max_year"] = fmt(SH[maxs]["profits"], 2), str(maxs)
mx_va = max(m_years, key=lambda y: SH[y]["profit_va"])
V["va_max"], V["va_max_year"] = fmt(SH[mx_va]["profit_va"], 2), str(mx_va)
# rank of 2022's profit share of value added and of its margin on sales, 1999-2025
V["va_2023_rank"] = str(sorted(m_years, key=lambda y: -SH[y]["profit_va"]).index(2023) + 1)
V["margin_2022_rank_low"] = str(sorted(m_years, key=lambda y: SH[y]["profits"]).index(2022) + 1)
V["n_years"] = str(LAST - FIRST + 1)

# ---------------------------------------------------------------- 2. within-industry changes in the margin
def margin(geo, s, y, adj=False):
    a = acc(geo, s, y)
    pi = a["PI"]
    if adj:
        imp = imputed_self(geo, s, y)
        if imp is None:
            return None
        pi -= imp
    return pi / a["P1"] * 100


def within(geo, y0, y1, wy=None, adj=False, drop=()):
    """Change in the margin on sales holding each section's share of output at year wy (default y0)."""
    wy = y0 if wy is None else wy
    secs = [s for s in SECTIONS if s not in drop]
    W = sum(acc(geo, s, wy)["P1"] for s in secs)
    c = {}
    for s in secs:
        m0, m1 = margin(geo, s, y0, adj), margin(geo, s, y1, adj)
        if m0 is None or m1 is None:
            return None
        c[s] = acc(geo, s, wy)["P1"] / W * (m1 - m0)
    return c


# industries chart: 2019->2022 at 2019 output weights and 2022->2023 at 2022 weights (each period at its own
# starting year's weights, as in the yearly series). 2019, not 2021, is the base: in 2020-21 pandemic subsidies on
# production (D39) raised operating surplus, and their end in 2022 would count as a fall in margins.
# Totals are summed unrounded and rounded once; the contributions shown are rounded so that they add up to the
# rounded total (largest remainder), and the caption says so.
B0 = 2019


def lr_round(c, keys, d=2):
    """Round contributions so that the shown values add up to the rounded total (largest remainder)."""
    m = 10 ** d
    tot = round(sum(c[k] for k in keys) * m)
    fl = {k: math.floor(c[k] * m) for k in keys}
    left = tot - sum(fl.values())
    order_ = sorted(keys, key=lambda k: -(c[k] * m - fl[k]))
    for k in order_[:left]:
        fl[k] += 1
    return {k: fl[k] / m for k in keys}


c1 = within("EA20", B0, 2022, wy=B0)
c2 = within("EA20", 2022, 2023, wy=2022)
c4 = within("EA20", B0, 2025, wy=B0)
c21 = within("EA20", 2021, 2022, wy=2021)
wb = {s: acc("EA20", s, B0)["P1"] / sum(acc("EA20", x, B0)["P1"] for x in SECTIONS) * 100 for s in SECTIONS}
# the chart shows sections with a contribution of 0.05 points or more in either period; the rest are summed
big = [s for s in SECTIONS if max(abs(c1[s]), abs(c2[s])) >= 0.045]
small = [s for s in SECTIONS if s not in big]
g1 = {s: c1[s] for s in big}; g1["OTHER"] = sum(c1[s] for s in small)
g2 = {s: c2[s] for s in big}; g2["OTHER"] = sum(c2[s] for s in small)
def split_round(g):
    """Energy's shown value is the rounded total less the rounded total without energy, so that "total less
    energy" read off the chart equals the unrounded ex-energy sum rounded once; the rest by largest remainder."""
    tot = sum(g.values())
    out = {"D": rnd(tot, 2) - rnd(tot - g["D"], 2)}
    rest = {k: v for k, v in g.items() if k != "D"}
    m = 100
    target = round(rnd(tot - g["D"], 2) * m)
    fl = {k: math.floor(v * m) for k, v in rest.items()}
    for k in sorted(rest, key=lambda k: -(rest[k] * m - fl[k]))[:target - sum(fl.values())]:
        fl[k] += 1
    out.update({k: fl[k] / m for k in rest})
    return out


d1 = split_round(g1); d2 = split_round(g2)
order = sorted(big, key=lambda s: (-d2[s], -d1[s]))
rows = []
for s in order:
    rows.append([SECTION_NAMES[s], SECTION_SHORT[s], f"{d1[s]:.2f}", f"{d2[s]:.2f}"])
rows.append([f"Other {len(small)} industries", f"Other {len(small)}", f"{d1['OTHER']:.2f}", f"{d2['OTHER']:.2f}"])
V["small_n"] = str(len(small))
V["small_names"] = "; ".join(SECTION_NAMES[s].lower() for s in small)
write("chart_industries.csv", ["industry", "short", "2019_to_2022_pp_2019_weights", "2022_to_2023_pp_2022_weights"],
      rows)
rows = []
for s in SECTIONS:
    rows.append([s, SECTION_NAMES[s], f"{wb[s]:.2f}"]
                + [f"{margin('EA20', s, y):.2f}" for y in [2019, 2021, 2022, 2023, 2024, 2025]]
                + [f"{c1[s]:.4f}", f"{c2[s]:.4f}", f"{c4[s]:.4f}"])
write("table_industries.csv",
      ["section", "industry", "share_of_output_2019_pct", "margin_2019", "margin_2021", "margin_2022", "margin_2023",
       "margin_2024", "margin_2025", "contribution_2019_to_2022_pp_2019_weights",
       "contribution_2022_to_2023_pp_2022_weights", "contribution_2019_to_2025_pp_2019_weights"], rows)
s1, s2, s4 = sum(c1.values()), sum(c2.values()), sum(c4.values())
assert abs(sum(d1.values()) - rnd(s1, 2)) < 1e-9 and abs(sum(d2.values()) - rnd(s2, 2)) < 1e-9
V["within_19_22"] = fmt(rnd(s1, 2), 2, plus=True)
V["within_22_23"] = fmt(rnd(s2, 2), 2, plus=True)
V["within_19_25"] = fmt(rnd(s4, 2), 2, plus=True)
V["within_21_22"] = fmt(rnd(sum(c21.values()), 2), 2, plus=True)
V["up_19_22_n"] = str(sum(margin("EA20", s, 2022) > margin("EA20", s, B0) for s in SECTIONS))
V["up_22_23_n"] = str(sum(margin("EA20", s, 2023) > margin("EA20", s, 2022) for s in SECTIONS))
V["up_19_25_n"] = str(sum(margin("EA20", s, 2025) > margin("EA20", s, B0) for s in SECTIONS))
V["n_sections"] = str(len(SECTIONS))
top3 = sorted(big, key=lambda s: -d2[s])[:3]
_t3 = [SECTION_SHORT[s].lower() if i else SECTION_SHORT[s] for i, s in enumerate(top3)]
V["top3_22_23"] = ", ".join(_t3[:-1]) + " and " + _t3[-1]
V["top3_22_23_sum"] = fmt(sum(d2[s] for s in top3), 2, plus=True)
for s in big:
    V[f"c1922_{s}"] = fmt(d1[s], 2, plus=True)
    V[f"c2223_{s}"] = fmt(d2[s], 2, plus=True)
for s in SECTIONS:
    V[f"w19_{s}"] = fmt(wb[s], 1)
    for y in [2019, 2021, 2022, 2023, 2025]:
        V[f"m_{s}_{y}"] = fmt(margin("EA20", s, y), 2)
# without energy: the shown total less energy's shown contribution (weights not rescaled)
V["noD_19_22"] = fmt(rnd(s1 - c1["D"], 2), 2, plus=True)
V["noD_22_23"] = fmt(rnd(s2 - c2["D"], 2), 2, plus=True)
assert abs(rnd(s1, 2) - d1["D"] - rnd(s1 - c1["D"], 2)) < 1e-9 and abs(rnd(s2, 2) - d2["D"] - rnd(s2 - c2["D"], 2)) < 1e-9
V["noD_19_25"] = fmt(rnd(s4 - c4["D"], 2), 2, plus=True)
# market sectors: without real estate, public services and households as employers, reweighted to their output
drop = ("L", "O", "P", "Q", "T")
for (y0, y1, wy) in [(B0, 2022, B0), (2022, 2023, 2022), (B0, 2025, B0)]:
    cc = within("EA20", y0, y1, wy=wy, drop=drop)
    V[f"within_mkt_{y0}_{y1}"] = fmt(rnd(sum(cc.values()), 2), 2, plus=True)
    ca = within("EA20", y0, y1, wy=wy, adj=True)
    V[f"within_adj_{y0}_{y1}"] = fmt(rnd(sum(ca.values()), 2), 2, plus=True)
    cn = within("EA20", y0, y1, wy=wy, drop=drop + ("D",))
    V[f"within_mktnoD_{y0}_{y1}"] = fmt(rnd(sum(cn.values()), 2), 2, plus=True)
agg = rnd(SH[2022]["profits"] - SH[B0]["profits"], 2)
V["between_19_22"] = fmt(agg - rnd(s1, 2), 2, plus=True)
# proportional benchmark: the 2019-22 rise in inputs' share shared out in proportion to 2019 value-added shares
va19 = rnd(100 - SH[B0]["inputs"], 2)
din_ = rnd(SH[2022]["inputs"] - SH[B0]["inputs"], 2)
V["va_share_out_2019"] = fmt(va19, 2)
V["prop_labour"] = fmt(din_ * SH[B0]["labour"] / va19, 2)
V["prop_profits"] = fmt(din_ * SH[B0]["profits"] / va19, 2)
# markup over total costs (profits over output less profits) and the margin it implies
for y in [2019, 2022, 2023, 2025]:
    t = total("EA20", y)
    V[f"markup_{y}"] = fmt(t["PI"] / (t["P1"] - t["PI"]) * 100, 2)
# energy and mining by country
for g in COUNTRIES:
    for s in ["D", "B"]:
        for y in [2019, 2022, 2023]:
            V[f"m_{g}_{s}_{y}"] = fmt(margin(g, s, y), 1)

# ---------------------------------------------------------------- 3. countries
rows = []
for g in COUNTRIES:
    out = {}
    for y in [2019, 2021, 2022, 2023, 2025]:
        t = total(g, y) if g == "EA20" else acc(g, "TOTAL", y)
        out[y] = (rnd(t["PI"] / t["P1"] * 100, 2), rnd(t["PI"] / t["VA"] * 100, 2), rnd(t["D1"] / t["P1"] * 100, 2))
    dm = rnd(out[2022][0] - out[2019][0], 2)
    dv = rnd(out[2022][1] - out[2019][1], 2)
    dm3 = rnd(out[2023][0] - out[2019][0], 2)
    dm5 = rnd(out[2025][0] - out[2019][0], 2)
    rows.append([COUNTRY_NAMES[g], g, f"{dm:.2f}", f"{dv:.2f}"])
    V[f"cty_dm_{g}"] = fmt(dm, 2, plus=True)
    V[f"cty_dv_{g}"] = fmt(dv, 2, plus=True)
    V[f"cty_dm3_{g}"] = fmt(dm3, 2, plus=True)
    V[f"cty_dm5_{g}"] = fmt(dm5, 2, plus=True)
    V[f"cty_dl_{g}"] = fmt(rnd(out[2022][2] - out[2019][2], 2), 2, plus=True)
    for y in out:
        V[f"cty_m_{g}_{y}"] = fmt(out[y][0], 2)
        V[f"cty_v_{g}_{y}"] = fmt(out[y][1], 2)
    if g != "EA20":
        cw = within(g, 2019, 2022, wy=2019)
        V[f"cty_within_{g}"] = fmt(rnd(sum(cw.values()), 2), 2, plus=True) if cw else "n/a"

write("chart_countries.csv", ["country", "code", "margin_on_sales_change_2019_to_2022_pp",
                              "profit_share_of_value_added_change_2019_to_2022_pp"], rows)
rows = []
for g in COUNTRIES:
    for y in [2019, 2021, 2022, 2023, 2024, 2025]:
        t = total(g, y) if g == "EA20" else acc(g, "TOTAL", y)
        rows.append([COUNTRY_NAMES[g], g, y, f"{t['PI'] / t['P1'] * 100:.2f}", f"{t['PI'] / t['VA'] * 100:.2f}",
                     f"{t['D1'] / t['P1'] * 100:.2f}", f"{t['P2'] / t['P1'] * 100:.2f}"])
write("table_countries.csv", ["country", "code", "year", "profits_pct_of_output", "profits_pct_of_value_added",
                              "labour_pct_of_output", "inputs_pct_of_output"], rows)
V["cty_margin_fell_n"] = str(sum(float(V[f"cty_dm_{g}"].replace("\u2212", "-")) < 0 for g in COUNTRIES[1:]))
V["cty_va_rose_n"] = str(sum(float(V[f"cty_dv_{g}"].replace("\u2212", "-")) > 0 for g in COUNTRIES[1:]))
V["cty_m23_rose_n"] = str(sum(float(V[f"cty_dm3_{g}"].replace("\u2212", "-")) > 0 for g in COUNTRIES[1:]))

# ---------------------------------------------------------------- 4. quarterly GDP deflator decomposition
G = "EA20"


def qlag(q, n=4):
    y, k = int(q[:4]), int(q[-1])
    t = y * 4 + k - 1 - n
    return f"{t // 4}-Q{t % 4 + 1}"


CP = lambda it: Q[(G, "CP_MEUR", it)]
CLV = lambda it: Q[(G, "CLV20_MEUR", it)]
quarters = sorted(CP("B1GQ"))
DEF = {}
for q in quarters:
    l = qlag(q)
    if l not in CP("B1GQ"):
        continue
    R1, R0 = CLV("B1GQ")[q], CLV("B1GQ")[l]
    P0 = CP("B1GQ")[l] / R0
    d = {"deflator": (CP("B1GQ")[q] / R1 / P0 - 1) * 100}
    for k, it in [("labour", "D1"), ("profits", "B2A3G"), ("taxes", "D2X3")]:
        d[k] = (CP(it)[q] / R1 - CP(it)[l] / R0) / P0 * 100
    assert abs(d["deflator"] - d["labour"] - d["profits"] - d["taxes"]) < 0.02, (q, d)
    for k, it in [("imports", "P7"), ("consumption", "P3"), ("exports", "P6")]:
        d[k] = ((CP(it)[q] / CLV(it)[q]) / (CP(it)[l] / CLV(it)[l]) - 1) * 100
    d["real_gdp"] = (R1 / R0 - 1) * 100
    DEF[q] = d
rows = []
for q in quarters:
    if q in DEF and q >= "2019-Q1":
        d = DEF[q]
        rows.append([q] + [f"{rnd(d[k], 2):.2f}" for k in ["labour", "profits", "taxes", "deflator", "imports",
                                                             "consumption", "real_gdp"]])
write("chart_deflator.csv", ["quarter", "labour_costs_pp", "profits_pp", "taxes_pp", "gdp_deflator_pct",
                             "import_deflator_pct", "consumption_deflator_pct", "real_gdp_pct"], rows)
LASTQ = max(DEF)
V["lastq"] = LASTQ.replace("-Q", " Q")
qn = {"Q1": "first", "Q2": "second", "Q3": "third", "Q4": "fourth"}
V["lastq_words"] = f"{qn[LASTQ[-2:]]} quarter of {LASTQ[:4]}"
for q in ["2022-Q4", "2023-Q1", "2023-Q2", "2024-Q4", "2025-Q3", "2026-Q1", "2026-Q2", LASTQ]:
    key = q.replace("-", "")
    for k in ["labour", "profits", "taxes", "deflator", "imports", "consumption", "real_gdp"]:
        V[f"q_{k}_{key}"] = fmt(rnd(DEF[q][k], 2), 2)
# annual (sum of four seasonally adjusted quarters) contributions
rows = []
ANN = {}
for y in range(2000, 2027):
    qs = [f"{y}-Q{k}" for k in range(1, 5)]
    ps = [f"{y - 1}-Q{k}" for k in range(1, 5)]
    if not all(q in CP("B1GQ") for q in qs):
        continue
    S = lambda it, unit, qq: sum(Q[(G, unit, it)][x] for x in qq)
    R1, R0 = S("B1GQ", "CLV20_MEUR", qs), S("B1GQ", "CLV20_MEUR", ps)
    P0 = S("B1GQ", "CP_MEUR", ps) / R0
    d = {"deflator": (S("B1GQ", "CP_MEUR", qs) / R1 / P0 - 1) * 100}
    for k, it in [("labour", "D1"), ("profits", "B2A3G"), ("taxes", "D2X3")]:
        d[k] = (S(it, "CP_MEUR", qs) / R1 - S(it, "CP_MEUR", ps) / R0) / P0 * 100
    d["imports"] = ((S("P7", "CP_MEUR", qs) / S("P7", "CLV20_MEUR", qs))
                    / (S("P7", "CP_MEUR", ps) / S("P7", "CLV20_MEUR", ps)) - 1) * 100
    ANN[y] = d
    rows.append([y] + [f"{rnd(d[k], 2):.2f}" for k in ["deflator", "labour", "profits", "taxes", "imports"]])
write("table_deflator_annual.csv", ["year", "gdp_deflator_pct", "labour_costs_pp", "profits_pp", "taxes_pp",
                                    "import_deflator_pct"], rows)
for y in [2019, 2021, 2022, 2023, 2024, 2025]:
    for k in ["deflator", "labour", "profits", "taxes", "imports"]:
        V[f"a_{k}_{y}"] = fmt(rnd(ANN[y][k], 2), 2)
    V[f"a_profit_part_{y}_pct"] = fmt(rnd(ANN[y]["profits"], 2) / rnd(ANN[y]["deflator"], 2) * 100, 0)

# ---------------------------------------------------------------- 5. the test: yearly within-industry margin changes
rows = []
hist = []
for y in range(FIRST + 1, LAST + 1):
    c = within("EA20", y - 1, y)
    ch = sum(c.values())
    imp = ANN[y]["imports"] if y in ANN else None
    hist.append((y, ch, imp))
    rows.append([y, f"{ch:.2f}", "" if imp is None else f"{rnd(imp, 2):.2f}"])
HX = {}
for i, (y, ch, imp) in enumerate(hist):
    c = within("EA20", y - 1, y)
    HX[y] = ch - c["D"]
    rows[i].insert(2, f"{HX[y]:.2f}")
write("table_test.csv", ["year", "within_industry_margin_change_pp_prior_year_weights",
                         "same_without_energy_contribution_pp", "import_deflator_change_pct"], rows)
TX_ = 0.20
V["tx_thresh"] = fmt(TX_, 2)
yrs_x = [y for y in HX if y >= FIRST + 1]
V["tx_n_above"] = str(sum(1 for y in yrs_x if HX[y] >= TX_ - 1e-12))
V["tx_years_above"] = ", ".join(str(y) for y in yrs_x if HX[y] >= TX_ - 1e-12)
V["tx_n_below"] = str(sum(1 for y in yrs_x if HX[y] <= -TX_ + 1e-12))
up2 = [y for y, ch, imp in hist if imp is not None and imp >= 2.0]
V["tx_imp2_years"] = ", ".join(str(y) for y in up2)
V["tx_imp2_n"] = str(len(up2))
V["tx_imp2_max"] = fmt(rnd(max(HX[y] for y in up2), 2), 2, plus=True)
V["tx_imp2_max_year"] = str(max(up2, key=lambda y: HX[y]))
V["tx_imp2_above_n"] = str(sum(1 for y in up2 if HX[y] >= TX_ - 1e-12))
mx = sum(HX[y] for y in yrs_x) / len(yrs_x)
V["tx_sd"] = fmt((sum((HX[y] - mx) ** 2 for y in yrs_x) / (len(yrs_x) - 1)) ** 0.5, 2)
V["tx_2022"] = fmt(rnd(HX[2022], 2), 2, plus=True)
V["tx_2023"] = fmt(rnd(HX[2023], 2), 2, plus=True)
V["tx_2025"] = fmt(rnd(HX[2025], 2), 2, plus=True)
THRESH = 0.40
V["test_thresh"] = fmt(THRESH, 2)
n_up = sum(1 for _, ch, _ in hist if ch >= THRESH - 1e-9)
V["test_n_hist"] = str(len(hist))
V["test_n_above"] = str(n_up)
V["test_years_above"] = ", ".join(str(y) for y, ch, _ in hist if ch >= THRESH - 1e-9)
shock = [(y, ch, imp) for y, ch, imp in hist if imp is not None and imp >= 4.0]
V["shock_years"] = ", ".join(str(y) for y, _, _ in shock)
V["shock_n"] = str(len(shock))
V["shock_changes"] = ", ".join(fmt(rnd(ch, 2), 2, plus=True) for _, ch, _ in shock)
V["shock_above_n"] = str(sum(1 for _, ch, _ in shock if ch >= THRESH - 1e-9))
V["shock_max"] = fmt(max(ch for _, ch, _ in shock), 2, plus=True)
_m = sum(ch for _, ch, _ in hist) / len(hist)
sd = (sum((ch - _m) ** 2 for _, ch, _ in hist) / (len(hist) - 1)) ** 0.5
V["hist_sd"] = fmt(sd, 2)
V["hist_max"] = fmt(max(ch for _, ch, _ in hist), 2, plus=True)
V["hist_max_year"] = str(max(hist, key=lambda x: x[1])[0])
V["hist_2023"] = fmt(dict((y, ch) for y, ch, _ in hist)[2023], 2, plus=True)
V["hist_2022"] = fmt(dict((y, ch) for y, ch, _ in hist)[2022], 2, plus=True)
for y in [2000, 2011, 2022]:
    V[f"imp_{y}"] = fmt(rnd(ANN[y]["imports"], 2), 2) if y in ANN else "n/a"
V["first_year"], V["last_year"] = str(FIRST), str(LAST)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
print(len(V), "values")
for k in ["within_19_22", "within_22_23", "within_19_25", "within_21_22", "between_19_22", "top3_22_23",
          "top3_22_23_sum",
           "labour_part_2022_pct",
          "profit_part_2022_pct", "test_n_above", "test_n_hist", "test_years_above", "shock_years", "shock_changes",
          "hist_sd", "hist_max", "hist_max_year", "va_2023_rank", "margin_2022_rank_low", "a_profit_part_2022_pct",
          "a_profit_part_2023_pct", "cty_margin_fell_n", "cty_va_rose_n", "cty_m23_rose_n", "up_19_22_n",
          "up_22_23_n", "up_19_25_n", "labour_part_2022_pct", "d_taxes_2019_2021"]:
    print(k, V[k])
for g in COUNTRIES[1:]:
    print(g, V[f"cty_dm_{g}"], V[f"cty_dv_{g}"], V[f"cty_within_{g}"], V[f"cty_dm3_{g}"], V[f"cty_dm5_{g}"])

# ---------------------------------------------------------------- 6. margins against input prices, and extras
V2 = {}
xs = [(ch, imp, dict((y, i) for y, _, i in hist).get(y - 1)) for y, ch, imp in hist]
xs = [(c, i, l) for c, i, l in xs if l is not None]


def ols(y, X):
    """Least squares with an intercept; returns coefficients and classical standard errors."""
    n, k = len(y), len(X[0]) + 1
    Z = [[1.0] + list(r) for r in X]
    ZtZ = [[sum(Z[t][i] * Z[t][j] for t in range(n)) for j in range(k)] for i in range(k)]
    Zty = [sum(Z[t][i] * y[t] for t in range(n)) for i in range(k)]
    # invert ZtZ (Gauss-Jordan)
    M = [row[:] + [1.0 if i == j else 0.0 for j in range(k)] for i, row in enumerate(ZtZ)]
    for i in range(k):
        p = M[i][i]
        M[i] = [v / p for v in M[i]]
        for r in range(k):
            if r != i:
                f = M[r][i]
                M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    inv = [row[k:] for row in M]
    b = [sum(inv[i][j] * Zty[j] for j in range(k)) for i in range(k)]
    res = [y[t] - sum(b[i] * Z[t][i] for i in range(k)) for t in range(n)]
    s2 = sum(r * r for r in res) / (n - k)
    se = [math.sqrt(s2 * inv[i][i]) for i in range(k)]
    return b, se, n


ys = [c for c, _, _ in xs]
b, se, n = ols(ys, [(i, l) for _, i, l in xs])
V2["reg_n"] = str(n)
V2["reg_first"] = str(hist[1][0])
V2["reg_b_imp10"] = fmt(b[1] * 10, 2, plus=True)
V2["reg_se_imp10"] = fmt(se[1] * 10, 2)
V2["reg_b_lag10"] = fmt(b[2] * 10, 2, plus=True)
V2["reg_se_lag10"] = fmt(se[2] * 10, 2)
b1, se1, n1 = ols([c for c, _, _ in xs], [(i,) for _, i, _ in xs])
V2["reg1_b_imp10"] = fmt(b1[1] * 10, 2, plus=True)
V2["reg1_se_imp10"] = fmt(se1[1] * 10, 2)
# without 2022-23
xs2 = [(c, i, l) for (c, i, l), (y, _, _) in zip(xs, hist[1:]) if y not in (2022, 2023)]
b2, se2, n2 = ols([c for c, _, _ in xs2], [(i, l) for _, i, l in xs2])
V2["reg_ex_b_imp10"] = fmt(b2[1] * 10, 2, plus=True)
V2["reg_ex_se_imp10"] = fmt(se2[1] * 10, 2)
V2["reg_ex_b_lag10"] = fmt(b2[2] * 10, 2, plus=True)
V2["reg_ex_se_lag10"] = fmt(se2[2] * 10, 2)
V2["reg_ex_n"] = str(n2)
# 2026 so far: import deflator, first three quarters on a year earlier
q26 = [f"2026-Q{k}" for k in range(1, 5) if f"2026-Q{k}" in CP("B1GQ")]
q25 = [q.replace("2026", "2025") for q in q26]
imp26 = ((sum(CP("P7")[q] for q in q26) / sum(CLV("P7")[q] for q in q26))
         / (sum(CP("P7")[q] for q in q25) / sum(CLV("P7")[q] for q in q25)) - 1) * 100
V2["imp_2026_ytd"] = fmt(rnd(imp26, 2), 2)
V2["n_q26"] = str(len(q26))
V2["q_profit_share_lastq_pct"] = fmt(rnd(DEF[LASTQ]["profits"], 2) / rnd(DEF[LASTQ]["deflator"], 2) * 100, 0)
pred = b[0] + b[1] * imp26 + b[2] * ANN[2025]["imports"]
V2["pred_2026"] = fmt(pred, 2, plus=True)
V2["resid_sd"] = fmt(math.sqrt(sum((c - (b[0] + b[1] * i + b[2] * l)) ** 2 for c, i, l in xs) / (n - 3)), 2)
# years chart
rows = []
for y, ch, imp in hist:
    rows.append([y, f"{ch:.2f}", f"{HX[y]:.2f}"])
# v6: chart dropped
# write("chart_years.csv", ["year", "within_industry_margin_change_pp", "without_energy_contribution_pp"], rows)
V["tx_min_year"] = str(min(HX, key=HX.get))
V["tx_min"] = fmt(rnd(min(HX.values()), 2), 2, plus=True)
V["tx_max_year"] = str(max(HX, key=HX.get))
V["tx_max"] = fmt(rnd(max(HX.values()), 2), 2, plus=True)
V.update(V2)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
for k, v in V2.items():
    print(k, v)

# ---------------------------------------------------------------- 7. unit profits and unit labour costs, annual growth
V3 = {}
rows = []
for y in range(2000, 2027):
    qs = [f"{y}-Q{k}" for k in range(1, 5)]
    ps = [f"{y - 1}-Q{k}" for k in range(1, 5)]
    if not all(q in CP("B1GQ") for q in qs):
        continue
    S = lambda it, unit, qq: sum(Q[(G, unit, it)][x] for x in qq)
    R1, R0 = S("B1GQ", "CLV20_MEUR", qs), S("B1GQ", "CLV20_MEUR", ps)
    g = {k: ((S(it, "CP_MEUR", qs) / R1) / (S(it, "CP_MEUR", ps) / R0) - 1) * 100
         for k, it in [("ulc", "D1"), ("upr", "B2A3G"), ("utx", "D2X3"), ("defl", "B1GQ")]}
    sh = {k: S(it, "CP_MEUR", ps) / S("B1GQ", "CP_MEUR", ps) * 100 for k, it in [("lab", "D1"), ("pro", "B2A3G")]}
    rows.append([y] + [f"{rnd(g[k], 2):.2f}" for k in ["defl", "ulc", "upr", "utx"]]
                + [f"{rnd(sh['lab'], 2):.2f}", f"{rnd(sh['pro'], 2):.2f}"])
    if y in (2019, 2021, 2022, 2023, 2024, 2025):
        for k in g:
            V3[f"g_{k}_{y}"] = fmt(rnd(g[k], 2), 1)
        V3[f"sh_lab_prev_{y}"] = fmt(rnd(sh["lab"], 2), 1)
        V3[f"sh_pro_prev_{y}"] = fmt(rnd(sh["pro"], 2), 1)
write("table_unit_costs.csv", ["year", "gdp_deflator_pct", "unit_labour_cost_pct", "unit_profit_pct",
                               "unit_taxes_pct", "labour_share_of_gdp_previous_year_pct",
                               "profit_share_of_gdp_previous_year_pct"], rows)
V.update(V3)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
for k, v in V3.items():
    print(k, v)

# ---------------------------------------------------------------- 8. small derived values used in the text
V4 = {}
for k in ["a_imports_2023", "within_19_25", "within_19_22", "hist_2022"]:
    V4[k + "_abs"] = V[k].lstrip("+\u2212")
assert min(hist, key=lambda x: x[1])[0] == 2022 and max(hist, key=lambda x: x[1])[0] == 2023
V4["hist_min_year"] = "2022"
for s in ["C", "D", "L"]:
    for y in [2019, 2022, 2023]:
        a = acc("EA20", s, y)
        V4[f"ic_{s}_{y}"] = fmt(a["P2"] / a["P1"] * 100, 2)
ly = max(int(y) for y in A[("EA20", "L68A", "P1")])
V4["l68a_year"] = str(ly)
V4["l68a_share"] = fmt(A[("EA20", "L68A", "P1")][str(ly)] / A[("EA20", "L", "P1")][str(ly)] * 100, 0)
V.update(V4)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
for k, v in V4.items():
    print(k, v)

# ---------------------------------------------------------------- 9. net of depreciation (B2A3N)
AN = read("raw_eurostat_nama_10_a64_net.csv", ["geo", "nace_r2", "na_item"])


def net_margin(geo, s, y):
    return AN[(geo, s, "B2A3N")][str(y)] / acc(geo, s, y)["P1"] * 100


V5 = {}
rows = []
for y in range(FIRST, LAST + 1):
    P = sum(acc("EA20", s, y)["P1"] for s in SECTIONS)
    N = sum(AN[("EA20", s, "B2A3N")][str(y)] for s in SECTIONS)
    PI = sum(acc("EA20", s, y)["PI"] for s in SECTIONS)
    rows.append([y, f"{rnd(N / P * 100, 2):.2f}", f"{rnd((PI - N) / P * 100, 2):.2f}"])
    if y in (2019, 2021, 2022, 2023, 2025):
        V5[f"net_{y}"] = fmt(rnd(N / P * 100, 2), 2)
        V5[f"cfc_{y}"] = fmt(rnd(PI / P * 100, 2) - rnd(N / P * 100, 2), 2)   # gross less net, as shown
write("table_net.csv", ["year", "net_profits_pct_of_output", "consumption_of_fixed_capital_pct_of_output"], rows)
NET = {int(r[0]): float(r[1]) for r in rows}
V5["d_net_2019_2022"] = fmt(rnd(NET[2022] - NET[2019], 2), 2, plus=True)
V5["d_net_2022_2023"] = fmt(rnd(NET[2023] - NET[2022], 2), 2, plus=True)
V5["d_net_2019_2025"] = fmt(rnd(NET[2025] - NET[2019], 2), 2, plus=True)
V5["net_min_year"] = str(min(NET, key=NET.get))
for (y0, y1) in [(B0, 2022), (2022, 2023), (B0, 2025)]:
    W = sum(acc("EA20", s, B0)["P1"] for s in SECTIONS)
    ch = rnd(sum(acc("EA20", s, B0)["P1"] / W * (net_margin("EA20", s, y1) - net_margin("EA20", s, y0))
                 for s in SECTIONS), 2)
    V5[f"within_net_{y0}_{y1}"] = fmt(ch, 2, plus=True)
V.update(V5)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
for k, v in V5.items():
    print(k, v)

# ---------------------------------------------------------------- 10. robustness: base years and measures
rows = []
V6 = {}
rng = {}
for base in range(2010, 2020):
    for (meas, fn) in [("gross", lambda s, y: margin("EA20", s, y)),
                       ("gross_self_employed_imputed", lambda s, y: margin("EA20", s, y, adj=True)),
                       ("net", lambda s, y: net_margin("EA20", s, y))]:
        W = sum(acc("EA20", s, base)["P1"] for s in SECTIONS)
        out = []
        for y1 in [2022, 2023, 2025]:
            ch = rnd(sum(acc("EA20", s, base)["P1"] / W * (fn(s, y1) - fn(s, base)) for s in SECTIONS), 2)
            out.append(ch)
            rng.setdefault((meas, y1), []).append(ch)
        rows.append([base, meas] + [f"{c:.2f}" for c in out])
write("table_robustness.csv", ["base_year", "measure", "within_change_to_2022_pp", "within_change_to_2023_pp",
                               "within_change_to_2025_pp"], rows)
for (meas, y1), v in rng.items():
    V6[f"rob_{meas}_{y1}_lo"] = fmt(min(v), 2, plus=True)
    V6[f"rob_{meas}_{y1}_hi"] = fmt(max(v), 2, plus=True)
V6["rob_all_2022_max"] = fmt(max(max(v) for (m, y), v in rng.items() if y == 2022), 2, plus=True)
V6["rob_all_2022_min"] = fmt(min(min(v) for (m, y), v in rng.items() if y == 2022), 2, plus=True)
V6["rob_n"] = str(len(rows))
V6["rob_2022_neg_n"] = str(sum(1 for r in rows if float(r[2]) < 0))
V.update(V6)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- 11. sums of displayed parts
V["a_sumparts_2022"] = fmt(sum(rnd(ANN[2022][k], 2) for k in ["labour", "profits", "taxes"]), 2)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- 12. 2019 to 2023, and refining by country
c3 = within("EA20", B0, 2023, wy=B0)
V["within_19_23"] = fmt(rnd(sum(c3.values()), 2), 2, plus=True)
V["noD_19_23"] = fmt(rnd(sum(c3.values()) - c3["D"], 2), 2, plus=True)
V["within_adj_2019_2023"] = fmt(rnd(sum(within("EA20", B0, 2023, wy=B0, adj=True).values()), 2), 2, plus=True)
rob23 = [r for r in csv.reader(open(os.path.join(DATA, "table_robustness.csv")))][1:]
V["rob_2023_pos_n"] = str(sum(1 for r in rob23 if float(r[3]) > 0))
for g in COUNTRIES[1:]:
    for y in [2019, 2022, 2023]:
        try:
            V[f"m_{g}_C19_{y}"] = fmt(margin(g, "C19", y), 1)
        except KeyError:
            V[f"m_{g}_C19_{y}"] = "n/a"
V["c19_ea20_published"] = "yes" if "2022" in A.get(("EA20", "C19", "P1"), {}) else "no"
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- 13. v3: measures, benchmark, subsidies, composition
def mg(geo, s, y, pre=False, adj=False, net=False):
    """Margin on sales: profits after (default) or before other taxes less subsidies on production, or net of
    depreciation (B2A3N), with or without an imputed wage for the self-employed."""
    a = acc(geo, s, y)
    pi = AN[(geo, s, "B2A3N")][str(y)] if net else a["PI"] + (a["TX"] if pre else 0.0)
    if adj:
        pi -= imputed_self(geo, s, y)
    return pi / a["P1"] * 100


def wchange(y0, y1, drop=(), wy=None, **k):
    wy = y0 if wy is None else wy
    secs = [s for s in SECTIONS if s not in drop]
    W = sum(acc("EA20", s, wy)["P1"] for s in secs)
    return sum(acc("EA20", s, wy)["P1"] / W * (mg("EA20", s, y1, **k) - mg("EA20", s, y0, **k)) for s in secs)


MEAS = [("after", False, False, "After production subsidies and taxes (headline)"),
        ("after_imputed", False, True, "After subsidies, self-employed pay imputed"),
        ("before", True, False, "Before production subsidies and taxes"),
        ("before_imputed", True, True, "Before subsidies, self-employed pay imputed"),
        ("net", "net", False, "Net of depreciation, after subsidies"),
        ("net_imputed", "net", True, "Net of depreciation, self-employed pay imputed")]
SCOPES = [("all", (), "All industries"), ("no_energy", ("D",), "Without energy"),
          ("market_no_energy", ("D", "L", "O", "P", "Q", "T"), "Market industries without energy")]
rows, allv = [], {2022: [], 2023: [], 2025: []}
for mk, pre, adj, mname in MEAS:
    for sk, drop, sname in SCOPES:
        kw = {"net": True} if pre == "net" else {"pre": pre}
        vals = {y: rnd(wchange(B0, y, drop, adj=adj, **kw), 2) for y in (2022, 2023, 2025)}
        for y in vals:
            allv[y].append(vals[y])
        rows.append([mname, sname] + [f"{vals[y]:.2f}" for y in (2022, 2023, 2025)])
        V[f"mx_{mk}_{sk}_22"] = fmt(vals[2022], 2, plus=True)
        V[f"mx_{mk}_{sk}_23"] = fmt(vals[2023], 2, plus=True)
        V[f"mx_{mk}_{sk}_25"] = fmt(vals[2025], 2, plus=True)
write("table_measures.csv", ["measure", "industries", "change_2019_to_2022_pp", "change_2019_to_2023_pp",
                             "change_2019_to_2025_pp"], rows)
V["mx_n"] = str(len(rows))
for y in allv:
    V[f"mx_min_{y}"] = fmt(min(allv[y]), 2, plus=True)
    V[f"mx_max_{y}"] = fmt(max(allv[y]), 2, plus=True)
    V[f"mx_pos_{y}"] = str(sum(1 for v in allv[y] if v > 0))
srt = sorted(allv[2022])
V["mx_median_2022"] = fmt((srt[len(srt) // 2 - 1] + srt[len(srt) // 2]) / 2, 2, plus=True)
# constant-margin benchmark: profits' share of value added if every section kept its 2019 margin on sales
rows = []
BM = {}
for y in range(2015, LAST + 1):
    num = sum(margin("EA20", s, B0) / 100 * acc("EA20", s, y)["P1"] for s in SECTIONS)
    va = sum(acc("EA20", s, y)["VA"] for s in SECTIONS)
    BM[y] = rnd(num / va * 100, 2)
    rows.append([y, f"{rnd(SH[y]['profit_va'] - SH[B0]['profit_va'], 2):.2f}", f"{rnd(BM[y] - SH[B0]['profit_va'], 2):.2f}",
                 f"{SH[y]['profit_va']:.2f}", f"{BM[y]:.2f}"])
write("chart_benchmark.csv", ["year", "actual_change_since_2019_pp", "constant_2019_margins_change_since_2019_pp",
                              "actual_profit_share_of_value_added_pct", "constant_2019_margins_profit_share_pct"], rows)
for y in (2021, 2022, 2023, 2025):
    V[f"bm_{y}"] = fmt(BM[y], 2)
    V[f"bm_d_{y}"] = fmt(rnd(BM[y] - SH[B0]["profit_va"], 2), 2, plus=True)
    V[f"bm_gap_{y}"] = fmt(rnd(SH[y]["profit_va"] - BM[y], 2), 2, plus=True)
# energy: other taxes less subsidies on production as a share of its output
for g in ("EA20", "DE", "FR"):
    for y in (2019, 2022):
        a = acc(g, "D", y)
        V[f"tx_D_{g}_{y}"] = fmt(a["TX"] / a["P1"] * 100, 2)
        V[f"pre_D_{g}_{y}"] = fmt(mg(g, "D", y, pre=True), 2)
V["c1922_D_pre"] = fmt(rnd(within("EA20", B0, 2022)["D"] + 0, 2), 2, plus=True)
_sD = acc("EA20", "D", B0)["P1"] / sum(acc("EA20", x, B0)["P1"] for x in SECTIONS)
V["c1922_D_pre"] = fmt(rnd(_sD * (mg("EA20", "D", 2022, pre=True) - mg("EA20", "D", B0, pre=True)), 2), 2, plus=True)
# composition: between-industry part of the 2019-22 change, by section (exact: sum of m1 * change in weight)
P0 = sum(acc("EA20", s, B0)["P1"] for s in SECTIONS)
P2_ = sum(acc("EA20", s, 2022)["P1"] for s in SECTIONS)
btw = {s: margin("EA20", s, 2022) * (acc("EA20", s, 2022)["P1"] / P2_ - acc("EA20", s, B0)["P1"] / P0) for s in SECTIONS}
V["btw_total"] = fmt(rnd(sum(btw.values()), 2), 2, plus=True)
V["btw_L"] = fmt(rnd(btw["L"], 2), 2, plus=True)
V["w_L_2019"] = fmt(acc("EA20", "L", B0)["P1"] / P0 * 100, 2)
V["w_L_2022"] = fmt(acc("EA20", "L", 2022)["P1"] / P2_ * 100, 2)
# headline test at 0.30 on the whole-economy series
T3 = 0.30
V["t3"] = fmt(T3, 2)
V["t3_n_above"] = str(sum(1 for y, ch, _ in hist if ch >= T3))
V["t3_years"] = ", ".join(str(y) for y, ch, _ in hist if ch >= T3)
V["t3_imp2_n_above"] = str(sum(1 for y, ch, imp in hist if imp is not None and imp >= 2.0 and ch >= T3))
V["imp2_max_all"] = fmt(rnd(max(ch for y, ch, imp in hist if imp is not None and imp >= 2.0), 2), 2, plus=True)
V["imp2_max_all_year"] = str(max(((y, ch) for y, ch, imp in hist if imp is not None and imp >= 2.0), key=lambda t: t[1])[0])
V["pred_sd_ratio"] = fmt((T3 - (b[0] + b[1] * imp26 + b[2] * ANN[2025]["imports"])) / math.sqrt(sum((c - (b[0] + b[1] * i + b[2] * l)) ** 2 for c, i, l in xs) / (n - 3)), 1)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
V["btw_L_abs"] = V["btw_L"].lstrip("+\u2212")
V["t3_years_and"] = " and ".join(V["t3_years"].split(", "))
V["tx_2021"] = fmt(rnd(HX[2021], 2), 2, plus=True)
V["va_out_2022"] = fmt(rnd(100 - SH[2022]["inputs"], 2), 2)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- 14. v4: money, imports, test at 0.15, displayed-consistent values
V["eur_bn_per_point_2022"] = f"{rnd(sum(acc('EA20', s, 2022)['P1'] for s in SECTIONS) / 100 / 1000, 0):,.0f}"
mk_secs = [s for s in SECTIONS if s not in ("D", "L", "O", "P", "Q", "T")]
V["eur_bn_market_054"] = f"{rnd(sum(acc('EA20', s, 2022)['P1'] for s in mk_secs) * float(V['mx_after_imputed_market_no_energy_22'].lstrip('+')) / 100 / 1000, 0):,.0f}"
for y in (2019, 2022):
    imp = sum(Q[(G, "CP_MEUR", "P7")][f"{y}-Q{k}"] for k in range(1, 5))
    V[f"imp_out_{y}"] = fmt(imp / sum(acc("EA20", s, y)["P1"] for s in SECTIONS) * 100, 2)
V["imp_out_d"] = fmt(float(V["imp_out_2022"]) - float(V["imp_out_2019"]), 2, plus=True)
T4 = 0.15
V["t4"] = fmt(T4, 2)
V["t4_n_above"] = str(sum(1 for y, ch, _ in hist if ch >= T4))
V["t4_years"] = " and ".join(", ".join(str(y) for y, ch, _ in hist if ch >= T4).rsplit(", ", 1))
up2h = [(y, ch) for y, ch, imp in hist if imp is not None and imp >= 2.0]
V["t4_imp2_n_above"] = str(sum(1 for y, ch in up2h if ch >= T4))
V["imp2_n"] = str(len(up2h))
# 2021 without energy, as in the measures table (weights rescaled)
V["noD_resc_2021"] = fmt(rnd(wchange(2020, 2021, ("D",)), 2), 2, plus=True)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- 15. v4 extras
V["pre_D_EA20_2023"] = fmt(mg("EA20", "D", 2023, pre=True), 2)
V["pre_all_19_21"] = fmt(rnd(wchange(B0, 2021, pre=True), 2), 2, plus=True)
V["after_all_19_21"] = fmt(rnd(wchange(B0, 2021), 2), 2, plus=True)
V["mx_rise_impute_n"] = str(sum(1 for r in csv.reader(open(os.path.join(DATA, "table_measures.csv"))) if "imputed" in r[0] and r[2] != "change_2019_to_2022_pp" and float(r[2]) > 0))
V["labour_2019_v"] = V["labour_2019"]
rob = [r for r in csv.reader(open(os.path.join(DATA, "table_robustness.csv")))][1:]
for meas in ("gross", "gross_self_employed_imputed", "net"):
    v22 = [float(r[2]) for r in rob if r[1] == meas]
    V[f"rob10_{meas}_lo"] = fmt(min(v22), 2, plus=True)
    V[f"rob10_{meas}_hi"] = fmt(max(v22), 2, plus=True)
    V[f"rob10_{meas}_neg"] = str(sum(1 for v in v22 if v < 0))
V["rob10_n_bases"] = str(len([r for r in rob if r[1] == "gross"]))
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
V["hist_2015"] = fmt(rnd(dict((y, ch) for y, ch, _ in hist)[2015], 2), 2, plus=True)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
# every value on the page, for readers of the data page

# ---------------------------------------------------------------- 16. v5: margins against import-price direction
rise2 = [(y, ch) for y, ch, imp in hist if imp is not None and imp >= 2.0]
fall = [(y, ch) for y, ch, imp in hist if imp is not None and imp < 0]
fall_x09 = [(y, ch) for y, ch in fall if y != 2009]
V["rise2_mean"] = fmt(rnd(sum(c for _, c in rise2) / len(rise2), 2), 2, plus=True)
V["fall_n"] = str(len(fall))
V["fall_years"] = ", ".join(str(y) for y, _ in fall)
V["fallx_n"] = str(len(fall_x09))
V["fallx_mean"] = fmt(rnd(sum(c for _, c in fall_x09) / len(fall_x09), 2), 2, plus=True)
V["fallx_pos_n"] = str(sum(1 for _, c in fall_x09 if c > 0))
V["fall_2009"] = fmt(rnd(dict(fall)[2009], 2), 2, plus=True)
V["fallx_mean_ex23"] = fmt(rnd(sum(c for y, c in fall_x09 if y != 2023) / (len(fall_x09) - 1), 2), 2, plus=True)
V["imp_2015"] = fmt(rnd(ANN[2015]["imports"], 2), 2)
V["rise2_below0_n"] = str(sum(1 for _, c in rise2 if c < 0))
# probability of crossing the test line if the regression is right (normal approximation)
_pred = b[0] + b[1] * imp26 + b[2] * ANN[2025]["imports"]
_s = math.sqrt(sum((c - (b[0] + b[1] * i + b[2] * l)) ** 2 for c, i, l in xs) / (n - 3))
V["p_false_alarm_pct"] = fmt(100 * 0.5 * math.erfc((0.15 - _pred) / _s / math.sqrt(2)), 0)
V["net_2023"] = fmt(rnd(sum(AN[("EA20", s_, "B2A3N")]["2023"] for s_ in SECTIONS) / sum(acc("EA20", s_, 2023)["P1"] for s_ in SECTIONS) * 100, 2), 2)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
V["imp_2015_abs"] = V["imp_2015"].lstrip("\u2212")
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- 17. v6: the constant-split benchmark, year by year
def null_change(y, pre=False):
    """Change in the margin on sales (previous-year weights) if every section kept last year's split of value
    added between profits and the rest: margin = last year's profit share of value added x this year's value
    added / output."""
    W = sum(acc("EA20", s, y - 1)["P1"] for s in SECTIONS)
    t = 0.0
    for s in SECTIONS:
        a0, a1 = acc("EA20", s, y - 1), acc("EA20", s, y)
        p0 = a0["PI"] + (a0["TX"] if pre else 0.0)
        t += a0["P1"] / W * (p0 / a0["VA"] * a1["VA"] / a1["P1"] * 100 - p0 / a0["P1"] * 100)
    return t


rows, RES = [], {}
for y, ch, imp in hist:
    nl = null_change(y)
    RES[y] = ch - nl
    pre_act = wchange(y - 1, y, wy=y - 1, pre=True)
    pre_res = pre_act - null_change(y, pre=True)
    rows.append([y, f"{ch:.2f}", f"{nl:.2f}", f"{RES[y]:.2f}", f"{pre_res:.2f}", "" if imp is None else f"{imp:.2f}"])
    if y in (2021, 2022, 2023, 2024, 2025, 2015, 2009):
        V[f"nl_{y}"] = fmt(rnd(nl, 2), 2, plus=True)
        V[f"res_{y}"] = fmt(rnd(RES[y], 2), 2, plus=True)
        V[f"pres_{y}"] = fmt(rnd(pre_res, 2), 2, plus=True)
write("table_constant_split.csv", ["year", "margin_change_pp", "constant_split_benchmark_pp", "actual_less_benchmark_pp",
                          "actual_less_benchmark_before_subsidies_pp", "import_deflator_change_pct"], rows)
yrs = sorted(RES)
mres = sum(RES.values()) / len(RES)
V["res_sd"] = fmt((sum((v - mres) ** 2 for v in RES.values()) / (len(RES) - 1)) ** 0.5, 2)
T5 = 0.30
V["t5"] = fmt(T5, 2)
V["t5_n"] = str(sum(1 for v in RES.values() if v >= T5))
V["t5_years"] = ", ".join(str(y) for y in yrs if RES[y] >= T5)
V["res_max_year"] = str(max(RES, key=RES.get))
V["res_min_year"] = str(min(RES, key=RES.get))
V["res_2425"] = fmt(rnd(RES[2024] + RES[2025], 2), 2, plus=True)
V["res_2125"] = fmt(rnd(sum(RES[y] for y in range(2021, 2026)), 2), 2, plus=True)
bR, seR, nR = ols([RES[y] for y, _, imp in hist], [(imp,) for y, _, imp in hist])
V["resreg_b10"] = fmt(bR[1] * 10, 2, plus=True)
V["resreg_se10"] = fmt(seR[1] * 10, 2)
sel = [(y, imp) for y, _, imp in hist if y not in (2021, 2022, 2023)]
bR2, seR2, _ = ols([RES[y] for y, _ in sel], [(imp,) for _, imp in sel])
V["resreg_ex_b10"] = fmt(bR2[1] * 10, 2, plus=True)
V["resreg_ex_se10"] = fmt(seR2[1] * 10, 2)
V["resreg_pred_2026"] = fmt(rnd(bR[0] + bR[1] * imp26, 2), 2, plus=True)
_s5 = math.sqrt(sum((RES[y] - (bR[0] + bR[1] * imp)) ** 2 for y, _, imp in hist) / (nR - 2))
V["resreg_s"] = fmt(_s5, 2)
V["p5_false_alarm_pct"] = fmt(100 * 0.5 * math.erfc((T5 - (bR[0] + bR[1] * imp26)) / _s5 / math.sqrt(2)), 0)
# 2023 by industry group
c23m = wchange(2022, 2023, ("D", "L", "O", "P", "Q", "T"), wy=2022)
V["mkt_noD_22_23"] = fmt(rnd(c23m, 2), 2, plus=True)
c23 = within("EA20", 2022, 2023, wy=2022)
V["noDL_22_23"] = fmt(rnd(sum(c23.values()) - c23["D"] - c23["L"], 2), 2, plus=True)
V["va_out_2019"] = fmt(rnd(100 - SH[2019]["inputs"], 2), 2)
V["d_taxes_2019_2022_abs"] = V["d_taxes_2019_2022"].lstrip("+\u2212")
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
# ---------------------------------------------------------------- 18. v6: the split of value added against the cycle
# PRE[y]: actual yearly change in the margin on sales within industries BEFORE other taxes less subsidies on
# production, less the constant-split benchmark (each industry keeps last year's profit share of value added).
# It is the within-industry change in profits' share of value added, expressed in points of output.
# Regressed on the same year's import-deflator change and real GDP growth (annual, sum of four quarters).
def _gdp_growth(y, nq=4):
    qs = [f"{y}-Q{k}" for k in range(1, nq + 1)]
    ps = [f"{y - 1}-Q{k}" for k in range(1, nq + 1)]
    return (sum(CLV("B1GQ")[q] for q in qs) / sum(CLV("B1GQ")[q] for q in ps) - 1) * 100


PRE = {}
for y, ch, imp in hist:
    PRE[y] = wchange(y - 1, y, wy=y - 1, pre=True) - null_change(y, pre=True)
GROW = {y: _gdp_growth(y) for y in PRE}
IMP = {y: imp for y, _, imp in hist}
YRS = sorted(PRE)
bg, seg, ng = ols([PRE[y] for y in YRS], [(IMP[y], GROW[y]) for y in YRS])
_FIT_IN = {y: bg[0] + bg[1] * IMP[y] + bg[2] * GROW[y] for y in YRS}
V["g_s_in"] = fmt(math.sqrt(sum((PRE[y] - _FIT_IN[y]) ** 2 for y in YRS) / (ng - 3)), 2)
V["g_in_pred_2022"] = fmt(rnd(_FIT_IN[2022], 2), 2, plus=True)
V["g_in_imp_2022"] = fmt(rnd(bg[1] * IMP[2022], 2), 2, plus=True)
V["g_in_imp_2022_ci"] = fmt(rnd(1.96 * seg[1] * IMP[2022], 2), 2)
V["g_in_imp_2022_hi"] = fmt(rnd(bg[1] * IMP[2022] + 1.96 * seg[1] * IMP[2022], 2), 2, plus=True)
bi, sei, _ = ols([PRE[y] for y in YRS], [(IMP[y],) for y in YRS])
EXY = [y for y in YRS if y not in (2020, 2021, 2022, 2023)]
# v7 yardstick: real GDP growth only, fitted on the 22 years outside 2020-23, so the episode does not shape its
# own prediction; the import-price change is left out of the prediction because it is what the rival says matters
by, sey, ny = ols([PRE[y] for y in EXY], [(GROW[y],) for y in EXY])
FIT = {y: by[0] + by[1] * GROW[y] for y in YRS}
sg = math.sqrt(sum((PRE[y] - FIT[y]) ** 2 for y in EXY) / (ny - 2))
V["y_b"], V["y_se"], V["y_const"], V["y_n"] = fmt(by[1], 2, plus=True), fmt(sey[1], 2), fmt(by[0], 2, plus=True), str(ny)
_r = [PRE[y] - FIT[y] for y in EXY]
V["y_ac"] = fmt(sum(a * b for a, b in zip(_r[1:], _r[:-1])) / sum(a * a for a in _r), 2)
V["y_max_fit_miss"] = fmt(rnd(max(abs(v) for v in _r), 2), 2)
V["y_max_fit_miss_year"] = str(EXY[max(range(len(_r)), key=lambda i: abs(_r[i]))])
V["y_max_pos_fit"] = fmt(rnd(max(_r), 2), 2, plus=True)
V["y_max_pos_fit_year"] = str(EXY[max(range(len(_r)), key=lambda i: _r[i])])
# robustness: growth measured fourth quarter on fourth quarter
_Q4 = {y: (CLV("B1GQ")[f"{y}-Q4"] / CLV("B1GQ")[f"{y - 1}-Q4"] - 1) * 100 for y in YRS}
b4_, se4_, n4_ = ols([PRE[y] for y in EXY], [(_Q4[y],) for y in EXY])
V["q4_gr_2022"] = fmt(rnd(_Q4[2022], 2), 2)
V["q4_pred_2022"] = fmt(rnd(b4_[0] + b4_[1] * _Q4[2022], 2), 2, plus=True)
V["q4_u_2022"] = fmt(rnd(rnd(PRE[2022], 2) - rnd(b4_[0] + b4_[1] * _Q4[2022], 2), 2), 2, plus=True)
V["q4_b"], V["q4_se"] = fmt(b4_[1], 2, plus=True), fmt(se4_[1], 2)
_bxi, _, _ = ols([PRE[y] for y in EXY], [(GROW[y], IMP[y]) for y in EXY])
V["yi_pred_2022"] = fmt(rnd(_bxi[0] + _bxi[1] * GROW[2022] + _bxi[2] * IMP[2022], 2), 2, plus=True)
V["yi_u_2022"] = fmt(rnd(rnd(PRE[2022], 2) - rnd(_bxi[0] + _bxi[1] * GROW[2022] + _bxi[2] * IMP[2022], 2), 2), 2, plus=True)
bx, sex, nx = ols([PRE[y] for y in EXY], [(IMP[y], GROW[y]) for y in EXY])
bh_, seh_, _ = ols([RES[y] for y in YRS], [(IMP[y], GROW[y]) for y in YRS])
V["g_n"], V["g_first"], V["g_ex_n"] = str(ng), str(YRS[0]), str(nx)
V["g_b_imp10"], V["g_se_imp10"] = fmt(bg[1] * 10, 2, plus=True), fmt(seg[1] * 10, 2)
V["g_b_gdp"], V["g_se_gdp"] = fmt(bg[2], 2, plus=True), fmt(seg[2], 2)
V["g_const"] = fmt(bg[0], 2, plus=True)
V["g_s"] = fmt(sg, 2)
V["i_b_imp10"], V["i_se_imp10"] = fmt(bi[1] * 10, 2, plus=True), fmt(sei[1] * 10, 2)
V["gx_b_imp10"], V["gx_se_imp10"] = fmt(bx[1] * 10, 2, plus=True), fmt(sex[1] * 10, 2)
V["gx_b_gdp"], V["gx_se_gdp"] = fmt(bx[2], 2, plus=True), fmt(sex[2], 2)
V["gh_b_imp10"], V["gh_se_imp10"] = fmt(bh_[1] * 10, 2, plus=True), fmt(seh_[1] * 10, 2)
V["gh_b_gdp"], V["gh_se_gdp"] = fmt(bh_[2], 2, plus=True), fmt(seh_[2], 2)
# displayed (rounded) yearly values; every sum on the page is a sum of these
rP = {y: rnd(PRE[y], 2) for y in YRS}
rF = {y: rnd(FIT[y], 2) for y in YRS}
rH = {y: rnd(RES[y], 2) for y in YRS}
rows = []
cP = cF = cH = 0.0
CUM = {}
for y in YRS:
    if y >= 2020:
        cP, cF, cH = cP + rP[y], cF + rF[y], cH + rH[y]
    CUM[y] = (rnd(cP, 2), rnd(cF, 2), rnd(cH, 2))
    rows.append([y, f"{rP[y]:.2f}", f"{rF[y]:.2f}", f"{rP[y] - rF[y]:.2f}", f"{rH[y]:.2f}", f"{rnd(GROW[y], 2):.2f}",
                 f"{rnd(IMP[y], 2):.2f}", "" if y < 2020 else f"{CUM[y][0]:.2f}", "" if y < 2020 else f"{CUM[y][1]:.2f}",
                 "" if y < 2020 else f"{CUM[y][2]:.2f}"])
write("table_split_cycle.csv", ["year", "profit_share_change_before_subsidies_pp_of_output",
                                "predicted_from_growth_pp_fitted_outside_2020_23", "unexplained_pp",
                                "profit_share_change_after_subsidies_pp_of_output", "real_gdp_growth_pct",
                                "import_deflator_change_pct", "cumulative_since_2019_before_subsidies_pp",
                                "cumulative_since_2019_predicted_pp", "cumulative_since_2019_after_subsidies_pp"], rows)
write("chart_split.csv", ["year", "actual_pp", "predicted_pp"],
      [[y, f"{rP[y]:.2f}", f"{rF[y]:.2f}"] for y in YRS])
for y in range(2019, 2026):
    V[f"p_{y}"] = fmt(rP[y], 2, plus=True)
    V[f"f_{y}"] = fmt(rF[y], 2, plus=True)
    V[f"u_{y}"] = fmt(rnd(rP[y] - rF[y], 2), 2, plus=True)
    V[f"h_{y}"] = fmt(rH[y], 2, plus=True)
    V[f"gr_{y}"] = fmt(rnd(GROW[y], 2), 2, plus=True)
    if y >= 2020:
        V[f"cp_{y}"] = fmt(CUM[y][0], 2, plus=True)
        V[f"cf_{y}"] = fmt(CUM[y][1], 2, plus=True)
        V[f"ch_{y}"] = fmt(CUM[y][2], 2, plus=True)
        V[f"cu_{y}"] = fmt(rnd(CUM[y][0] - CUM[y][1], 2), 2, plus=True)
# two-year sums of the displayed yearly values
two = {y: rnd(rP[y - 1] + rP[y], 2) for y in YRS if y - 1 in rP}
V["two_2122"] = fmt(two[2022], 2, plus=True)
_rank = sorted(two, key=lambda k: -two[k])
V["two_2122_rank"] = str(_rank.index(2022) + 1)
_other = [k for k in _rank if k not in (2021, 2022, 2023)]
V["two_next"] = fmt(two[_other[0]], 2, plus=True)
V["two_next_years"] = f"{_other[0] - 1}\u2013{str(_other[0])[2:]}"
V["two_u_2122"] = fmt(rnd(rP[2021] - rF[2021] + rP[2022] - rF[2022], 2), 2, plus=True)
V["u_sd_n_2022"] = fmt(rnd(rP[2022] - rF[2022], 2) / rnd(sg, 2), 1)
V["n_u_ge_021"] = str(sum(1 for y in YRS if rnd(rP[y] - rF[y], 2) >= rnd(rP[2022] - rF[2022], 2)))
V["u_max_year"] = str(max(YRS, key=lambda y: rP[y] - rF[y]))
_u22 = rnd(rP[2022] - rF[2022], 2)
_ge = [y for y in YRS if rnd(rP[y] - rF[y], 2) >= _u22 and y != 2022]
V["u_ge_years"] = " and ".join(str(y) for y in _ge)
V["u_ge_vals"] = " and ".join(fmt(rnd(rP[y] - rF[y], 2), 2, plus=True) for y in _ge)
V["u_neg_2425"] = fmt(rnd(rP[2024] - rF[2024] + rP[2025] - rF[2025], 2), 2, plus=True)
V["p_2324"] = fmt(rnd(rP[2023] + rP[2024] + rP[2025], 2), 2, plus=True)
V["g_ex_first"] = str(EXY[0])
for _y in (2021, 2022):
    V[f"gr_{_y}_n"] = fmt(rnd(GROW[_y], 2), 2)
V["hist_2022_abs"] = V["hist_2022"].lstrip("+\u2212")
V["u_max"] = fmt(rnd(max(rP[y] - rF[y] for y in YRS), 2), 2, plus=True)
# 2026: first three quarters
g26 = _gdp_growth(2026, 3)
V["gr_2026_ytd"] = fmt(rnd(g26, 2), 2)
p26 = by[0] + by[1] * g26
V["g_pred_2026"] = fmt(rnd(p26, 2), 2, plus=True)
T6 = 0.20
V["t6"] = fmt(T6, 2)
V["t6_fa_pct"] = fmt(100 * 0.5 * math.erfc((T6 - p26) / sg / math.sqrt(2)), 0)
_m2122 = p26 + rnd(rP[2022] - rF[2022], 2)
V["m2122"] = fmt(rnd(_m2122, 2), 2, plus=True)
V["t6_power_pct"] = fmt(100 * 0.5 * math.erfc((T6 - _m2122) / sg / math.sqrt(2)), 0)
V["t6_n_hist"] = str(sum(1 for y in YRS if rP[y] >= T6))
V["t6_years_hist"] = " and ".join(", ".join(str(y) for y in YRS if rP[y] >= T6).rsplit(", ", 1))
V["t6_n_hist_u"] = str(sum(1 for y in YRS if rnd(rP[y] - rF[y], 2) >= T6))
# quarterly: profits' share of factor income (gross operating surplus and mixed income over itself plus pay)
rows = []
for y in range(2019, 2027):
    qs = [f"{y}-Q{k}" for k in range(1, 4)]
    pi = sum(CP("B2A3G")[q] for q in qs)
    d1 = sum(CP("D1")[q] for q in qs)
    rows.append([y, f"{rnd(pi / (pi + d1) * 100, 2):.2f}"])
    V[f"qs_{y}"] = fmt(rnd(pi / (pi + d1) * 100, 2), 2)
write("table_factor_shares_q1_q3.csv", ["year", "profits_share_of_pay_plus_profits_q1_to_q3_pct"], rows)
V["qs_d_19_22"] = fmt(float(V["qs_2022"]) - float(V["qs_2019"]), 2, plus=True)
V["qs_d_19_26"] = fmt(float(V["qs_2026"]) - float(V["qs_2019"]), 2, plus=True)
V["qs_d_25_26"] = fmt(float(V["qs_2026"]) - float(V["qs_2025"]), 2, plus=True)
V["eur_bn_two_2122"] = f"{rnd(float(V['eur_bn_per_point_2022'].replace(',', '')) * two[2022], 0):,.0f}"
V["eur_bn_cu_2022"] = f"{rnd(float(V['eur_bn_per_point_2022'].replace(',', '')) * rnd(CUM[2022][0] - CUM[2022][1], 2), 0):,.0f}"
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
# ---------------------------------------------------------------- 19. v7: five countries, same measure
def pre_gain(geo, y):
    """Within-industry change in profits' share of value added before production subsidies (value added less
    pay), in points of output, at last year's output weights; sections with all items in both years."""
    secs = []
    for s_ in SECTIONS:
        try:
            a0, a1 = acc(geo, s_, y - 1), acc(geo, s_, y)
        except KeyError:
            continue
        if a0["VA"] > 0 and a1["P1"] > 0:
            secs.append((a0, a1))
    W = sum(a0["P1"] for a0, _ in secs)
    return sum(a0["P1"] / W * ((a1["VA"] - a1["D1"]) / a1["P1"] - (a0["VA"] - a0["D1"]) / a0["VA"] * a1["VA"] / a1["P1"])
               for a0, a1 in secs) * 100


def cgrowth(geo, y):
    c = lambda q: Q[(geo, "CLV20_MEUR", "B1GQ")][q]
    return (sum(c(f"{y}-Q{k}") for k in range(1, 5)) / sum(c(f"{y - 1}-Q{k}") for k in range(1, 5)) - 1) * 100


CG = {}
rows = []
for geo in COUNTRIES:
    for y in range(2000, LAST + 1):
        try:
            CG[(geo, y)] = (pre_gain(geo, y), cgrowth(geo, y))
        except KeyError:
            pass
for geo in COUNTRIES:
    vals = {y: rnd(CG[(geo, y)][0], 2) for y in range(2020, 2026)}
    cum22 = rnd(vals[2020] + vals[2021] + vals[2022], 2)
    cum25 = rnd(sum(vals.values()), 2)
    rows.append([geo] + [f"{vals[y]:.2f}" for y in range(2020, 2026)] + [f"{cum22:.2f}", f"{cum25:.2f}"]
                + [f"{rnd(CG[(geo, y)][1], 2):.2f}" for y in (2021, 2022)])
    for y in (2021, 2022):
        V[f"cp_{geo}_{y}"] = fmt(vals[y], 2, plus=True)
        V[f"cg_{geo}_{y}"] = fmt(rnd(CG[(geo, y)][1], 1), 1)
    V[f"cc22_{geo}"] = fmt(cum22, 2, plus=True)
    V[f"cc25_{geo}"] = fmt(cum25, 2, plus=True)
write("table_countries_split.csv", ["geo"] + [f"gain_{y}_pp" for y in range(2020, 2026)]
      + ["since_2019_at_2022_pp", "since_2019_at_2025_pp", "real_gdp_growth_2021_pct", "real_gdp_growth_2022_pct"], rows)
# panel of the five countries, 2000-2025: country effects; then country and year effects
_C5 = COUNTRIES[1:]
_obs = [(g_, y) for g_ in _C5 for y in range(2000, LAST + 1) if (g_, y) in CG]
_yrs = sorted(set(y for _, y in _obs))
def _dm(withyears):
    X = []
    for g_, y in _obs:
        r = [CG[(g_, y)][1]] + [1.0 if g_ == c else 0.0 for c in _C5[1:]]
        if withyears:
            r += [1.0 if y == t else 0.0 for t in _yrs[1:]]
        X.append(r)
    return ols([CG[o][0] for o in _obs], X)
_b1, _s1, _n1 = _dm(False)
_b2, _s2, _n2 = _dm(True)
V["pn_n"] = str(_n1)
V["pn_b_c"], V["pn_se_c"] = fmt(_b1[1], 2, plus=True), fmt(_s1[1], 2)
V["pn_b_cy"], V["pn_se_cy"] = fmt(_b2[1], 2, plus=True), fmt(_s2[1], 2)
V["pt_to_va_2022"] = fmt(100 / (100 - SH[2022]["inputs"]), 1)
V["cp_2022_va"] = fmt(rnd(CUM[2022][0] * 100 / (100 - SH[2022]["inputs"]), 1), 1, plus=True)
V["u_2022_va"] = fmt(rnd(rnd(rP[2022] - rF[2022], 2) * 100 / (100 - SH[2022]["inputs"]), 1), 1, plus=True)
V["eur_bn_u_2022"] = f"{rnd(float(V['eur_bn_per_point_2022'].replace(',', '')) * rnd(rP[2022] - rF[2022], 2), 0):,.0f}"
V["eur_bn_cp_2022"] = f"{rnd(float(V['eur_bn_per_point_2022'].replace(',', '')) * CUM[2022][0], 0):,.0f}"
V["sd6"] = fmt(rnd(sg * math.sqrt(6), 2), 2)
# the import-only reading (sellers' inflation) for 2026 and its chance of crossing the line
_si = math.sqrt(sum((PRE[y] - bi[0] - bi[1] * IMP[y]) ** 2 for y in YRS) / (len(YRS) - 2))
V["i_pred_2026"] = fmt(rnd(bi[0] + bi[1] * imp26, 2), 2, plus=True)
V["i_power_pct"] = fmt(100 * 0.5 * math.erfc((T6 - (bi[0] + bi[1] * imp26)) / _si / math.sqrt(2)), 0)
V["n_fit_ge_u22"] = str(sum(1 for y in EXY if abs(PRE[y] - FIT[y]) >= rnd(rP[2022] - rF[2022], 2)))
for _y in (2023, 2024, 2025):
    V[f"p_{_y}_abs"] = V[f"p_{_y}"].lstrip("+\u2212")
for _y in (2020, 2021):
    V[f"hist_{_y}"] = fmt(rnd(dict((y, ch) for y, ch, _ in hist)[_y], 2), 2, plus=True)
for _k in ("labour", "profits"):
    V[f"a_{_k}_2023"] = fmt(rnd(ANN[2023][_k], 2), 2)
V["taxes_swing_1920"] = fmt(rnd(float(V["taxes_2019"]) - float(V["taxes_2020"].replace("\u2212", "-")), 2), 2)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
# ---------------------------------------------------------------- 20. v8: uncertainty of sums, units, pre-subsidy shares
_rho = float(V["y_ac"])
def _sd_sum(k, rho=_rho):
    """Standard deviation of a sum of k yearly misses with first-order autocorrelation rho (AR(1))."""
    return sg * math.sqrt(k + 2 * sum((k - j) * rho ** j for j in range(1, k)))
V["sd6_ar"] = fmt(rnd(_sd_sum(6), 2), 2)
V["sd3_ar"] = fmt(rnd(_sd_sum(3), 2), 2)
V["sd3"] = fmt(rnd(sg * math.sqrt(3), 2), 2)
V["z_cu22_ar"] = fmt(rnd(CUM[2022][0] - CUM[2022][1], 2) / rnd(_sd_sum(3), 2), 1)
V["z_cu25_ar"] = fmt(rnd(CUM[2025][0] - CUM[2025][1], 2) / rnd(_sd_sum(6), 2), 1)
V["cu25_share_of_cu23_pct"] = fmt(rnd(CUM[2025][0] - CUM[2025][1], 2) / rnd(CUM[2023][0] - CUM[2023][1], 2) * 100, 0)
_k = 100 / (100 - SH[2022]["inputs"])
V["p_2022_va"] = fmt(rnd(rP[2022] * _k, 1), 1, plus=True)
V["f_2022_va"] = fmt(rnd(rF[2022] * _k, 1), 1, plus=True)
# prediction standard error for 2026, with the yardstick's parameter uncertainty
_xm = sum(GROW[y] for y in EXY) / len(EXY)
_sxx = sum((GROW[y] - _xm) ** 2 for y in EXY)
_spe = sg * math.sqrt(1 + 1 / len(EXY) + (g26 - _xm) ** 2 / _sxx)
V["spe_2026"] = fmt(_spe, 2)
V["t6_fa_pct_pe"] = fmt(100 * 0.5 * math.erfc((T6 - p26) / _spe / math.sqrt(2)), 0)
V["t6_power_pct_pe"] = fmt(100 * 0.5 * math.erfc((T6 - _m2122) / _spe / math.sqrt(2)), 0)
# profits before production subsidies as a share of value added (value added less pay), whole economy
for y in (2019, 2022, 2023, 2025):
    t_ = total("EA20", y)
    V[f"pre_va_{y}"] = fmt(rnd((t_["VA"] - t_["D1"]) / t_["VA"] * 100, 2), 2)
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
# ---------------------------------------------------------------- 21. v8: subsidies, industries, country yardsticks, level
# after-subsidy series against the same kind of yardstick (growth only, fitted outside 2020-23)
bha, _, nha = ols([RES[y] for y in EXY], [(GROW[y],) for y in EXY])
_sha = math.sqrt(sum((RES[y] - bha[0] - bha[1] * GROW[y]) ** 2 for y in EXY) / (nha - 2))
rFA = {y: rnd(bha[0] + bha[1] * GROW[y], 2) for y in YRS}
for y in (2020, 2021, 2022, 2023, 2024, 2025):
    V[f"ha_u_{y}"] = fmt(rnd(rH[y] - rFA[y], 2), 2, plus=True)
V["ha_s"] = fmt(_sha, 2)
V["ha_cu_2022"] = fmt(rnd(sum(rH[y] - rFA[y] for y in (2020, 2021, 2022)), 2), 2, plus=True)
V["ha_cu_2025"] = fmt(rnd(sum(rH[y] - rFA[y] for y in range(2020, 2026)), 2), 2, plus=True)
V["cu_2022_2"] = V["cu_2022"]
# 2022 by industry: before-subsidy gain, and the change in other taxes less subsidies on production (points of output)
W21 = sum(acc("EA20", s_, 2021)["P1"] for s_ in SECTIONS)
rows, IND22 = [], {}
for s_ in SECTIONS:
    a0, a1 = acc("EA20", s_, 2021), acc("EA20", s_, 2022)
    w = a0["P1"] / W21
    g_ = w * ((a1["VA"] - a1["D1"]) / a1["P1"] - (a0["VA"] - a0["D1"]) / a0["VA"] * a1["VA"] / a1["P1"]) * 100
    tx = w * (a1["TX"] / a1["P1"] - a0["TX"] / a0["P1"]) * 100
    IND22[s_] = (g_, tx)
    rows.append([s_, SECTION_NAMES[s_], f"{g_:.4f}", f"{tx:.4f}"])
write("table_industries_2022_split.csv", ["section", "industry", "gain_before_subsidies_2022_pp_of_output",
                                          "change_in_net_production_taxes_2022_pp_of_output"], rows)
V["tx_swing_2022"] = fmt(rnd(sum(t for _, t in IND22.values()), 2), 2, plus=True)
for s_ in ("C", "H", "I", "D"):
    V[f"ind22_{s_}"] = fmt(rnd(IND22[s_][0], 2), 2, plus=True)
    V[f"indtx22_{s_}"] = fmt(rnd(IND22[s_][1], 2), 2, plus=True)
V["ind22_CH"] = fmt(rnd(rnd(IND22["C"][0], 2) + rnd(IND22["H"][0], 2), 2), 2, plus=True)
# each country's own yardstick (growth only, fitted outside 2020-23)
for geo in COUNTRIES[1:]:
    ys_ = [y for y in range(2000, LAST + 1) if (geo, y) in CG and y not in (2020, 2021, 2022, 2023)]
    bc, _, nc = ols([CG[(geo, y)][0] for y in ys_], [(CG[(geo, y)][1],) for y in ys_])
    sc = math.sqrt(sum((CG[(geo, y)][0] - bc[0] - bc[1] * CG[(geo, y)][1]) ** 2 for y in ys_) / (nc - 2))
    mis = {y: rnd(CG[(geo, y)][0], 2) - rnd(bc[0] + bc[1] * CG[(geo, y)][1], 2) for y in range(2020, 2026)}
    V[f"cm22_{geo}"] = fmt(rnd(mis[2022], 2), 2, plus=True)
    V[f"cmz_{geo}"] = fmt(rnd(rnd(mis[2022], 2) / rnd(sc, 2), 1), 1)
    V[f"cs_{geo}"] = fmt(sc, 2)
    V[f"cb_{geo}"] = fmt(bc[1], 2, plus=True)
    V[f"cmc22_{geo}"] = fmt(rnd(mis[2020] + mis[2021] + mis[2022], 2), 2, plus=True)
    V[f"cmc25_{geo}"] = fmt(rnd(sum(mis.values()), 2), 2, plus=True)
# level of profits' share of value added before subsidies, 1999-2025
PVA = {}
for y in range(FIRST, LAST + 1):
    t_ = total("EA20", y)
    PVA[y] = rnd((t_["VA"] - t_["D1"]) / t_["VA"] * 100, 2)
V["pre_va_2019_rank_low_9919"] = str(sorted(PVA[y] for y in range(FIRST, 2020)).index(PVA[2019]) + 1)
V["pre_va_2022_rank_high"] = str(sorted(PVA.values(), reverse=True).index(PVA[2022]) + 1)
V["pre_va_n"] = str(len(PVA))
V["pre_va_max"] = fmt(max(PVA.values()), 2)
V["pre_va_max_year"] = str(max(PVA, key=PVA.get))
V["pre_va_mean_9919"] = fmt(rnd(sum(PVA[y] for y in range(FIRST, 2020)) / (2020 - FIRST), 2), 2)
write("table_profit_share_before_subsidies.csv", ["year", "value_added_less_pay_pct_of_value_added"],
      [[y, f"{PVA[y]:.2f}"] for y in sorted(PVA)])
# margins on sales: yearly values add to this; 2019 weights give within_19_22
V["hist_sum_20_22"] = fmt(rnd(float(V["hist_2020"].replace("\u2212", "-")) + float(V["hist_2021"].replace("\u2212", "-")) + float(V["hist_2022"].replace("\u2212", "-")), 2), 2, plus=True)
V["qs_d_25_26_abs"] = V["qs_d_25_26"].lstrip("+\u2212")
V["cu25_gone_pct"] = fmt(100 - rnd(CUM[2025][0] - CUM[2025][1], 2) / rnd(CUM[2023][0] - CUM[2023][1], 2) * 100, 0)
V["tx_swing_2022_abs"] = V["tx_swing_2022"].lstrip("+\u2212")
with open(OUT, "w") as f:
    json.dump(dict(sorted(V.items())), f, indent=1, ensure_ascii=False)
# every value on the page (only keys the page uses), for readers of the data page
import re as _re
_src = open(os.path.join(ROOT, "content", "analyses", SLUG, "piece.md")).read() + open(os.path.join(ROOT, "content", "analyses", SLUG, "charts.json")).read()
_used = set(_re.findall(r"\{\{v:([a-z0-9_]+)\}\}", _src))
write("table_values.csv", ["key", "value"], [[k, V[k]] for k in sorted(_used) if k in V])

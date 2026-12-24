#!/usr/bin/env python3
"""ASML company deep dive.

Reads the raw files in docs/data/asml/ (raw_*.csv, written by fetch.py or typed from the source documents,
see docs/data/asml/SOURCES.md) and writes the chart CSVs next to them, plus values.json and company.json in
content/companies/asml/. Python standard library only. Run from the repository root:

    python analysis/asml/analyse.py

All ASML figures are US GAAP, in euros, for fiscal years ending 31 December. Canon's fiscal year is the calendar
year; Nikon's ends on 31 March, so "Nikon 2025" below means its year to March 2026 (nine of twelve months in 2025).
"""
import csv
import json
import os

SLUG = "asml"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
PIECE = os.path.join(ROOT, "content", "companies", SLUG)
YEARS = ["2021", "2022", "2023", "2024", "2025"]


def rows(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(name, header, body):
    with open(os.path.join(DATA, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(body)


def n0(x):  # 12,345
    return f"{x:,.0f}"


def f1(x):
    return f"{x:.1f}"


def pct(a, b, dec=1):
    """Percentage change from b to a."""
    return 100 * (a / b - 1)


def agree(shown_a, shown_b, exact_a, exact_b, dec=0):
    """A change quoted next to two rounded figures must be the same whether it is worked out from the rounded
    figures shown or from the unrounded ones. Fails loudly otherwise, so the sentence gets reworded."""
    r1, r2 = round(pct(shown_a, shown_b), dec), round(pct(exact_a, exact_b), dec)
    assert r1 == r2, f"rounded figures {shown_a}, {shown_b} give {r1}, exact give {r2}"
    return r2


v = {}

# ------------------------------------------------------------------ annual, FY2021 to FY2025
annual = {r["fiscal_year"]: {k: float(x) for k, x in r.items() if k != "fiscal_year" and x != ""} for r in rows("raw_asml_annual.csv")}
enduse = {r["fiscal_year"]: {k: float(x) for k, x in r.items() if k != "fiscal_year"} for r in rows("raw_asml_enduse.csv")}
quarterly = {r["quarter"]: {k: float(x) for k, x in r.items() if k not in ("quarter", "latest_release_used") and x != ""} for r in rows("raw_asml_quarterly.csv")}
QS = sorted(quarterly)

for y in YEARS:  # the end-use chart was read from an image: its three parts must add up to the printed total and to the text table
    e = enduse[y]
    assert e["installed_base_management"] + e["logic_systems"] + e["memory_systems"] == e["total_net_sales_label"] == annual[y]["total_net_sales"], y
    annual[y]["service"] = e["installed_base_management"]
    annual[y]["systems"] = e["logic_systems"] + e["memory_systems"]

# FY2025 cash flow is the sum of the four quarters in the statements (the five-year deck table stops at FY2024)
q25 = [quarterly[f"2025Q{i}"] for i in (1, 2, 3, 4)]
annual["2025"]["cash_from_operations"] = int(sum(q["cash_from_operations"] for q in q25) + 0.5)   # 12,658.5 -> 12,659
annual["2025"]["capex_ppe_and_intangibles"] = round(sum(q["purchase_ppe"] + q["purchase_intangibles"] for q in q25))
annual["2025"]["free_cash_flow"] = round(sum(q["cash_from_operations"] + q["purchase_ppe"] + q["purchase_intangibles"] for q in q25))
# cross-checks between the quarterly statements and the five-year table
for y in ("2023", "2024", "2025"):
    qq = [quarterly[f"{y}Q{i}"] for i in (1, 2, 3, 4)]
    assert abs(sum(q["total_net_sales"] for q in qq) - annual[y]["total_net_sales"]) < 1.5, y
    assert sum(q["litho_units"] for q in qq) == annual[y]["litho_units"], y
    assert abs(sum(q["net_bookings"] for q in qq) - annual[y]["net_bookings"]) <= 1.5, y
    assert abs(sum(q["net_system_sales"] for q in qq) - annual[y]["systems"]) < 1.5, y
for y in ("2023", "2024"):
    qq = [quarterly[f"{y}Q{i}"] for i in (1, 2, 3, 4)]
    assert abs(sum(q["cash_from_operations"] for q in qq) - annual[y]["cash_from_operations"]) < 1.5, y

for y in YEARS:
    a = annual[y]
    a["op_margin"] = 100 * a["income_from_operations"] / a["total_net_sales"]
    a["net_margin"] = 100 * a["net_income"] / a["total_net_sales"]
    a["rd_pct"] = -100 * a["rd_costs"] / a["total_net_sales"]
    a["service_share"] = 100 * a["service"] / a["total_net_sales"]
    a["rev_per_system"] = a["systems"] / a["litho_units"]
    a["book_to_bill"] = a["net_bookings"] / a["systems"]
    yy = y[2:]
    v[f"sales_{yy}"] = n0(a["total_net_sales"])
    v[f"sales_bn_{yy}"] = f1(a["total_net_sales"] / 1000)
    v[f"systems_{yy}"] = n0(a["systems"])
    v[f"service_{yy}"] = n0(a["service"])
    v[f"gm_{yy}"] = f1(a["gross_margin_pct"])
    v[f"opm_{yy}"] = f1(a["op_margin"])
    v[f"ni_{yy}"] = n0(a["net_income"])
    v[f"eps_{yy}"] = f"{a['eps_basic']:.2f}"
    v[f"units_{yy}"] = n0(a["litho_units"])
    v[f"bookings_{yy}"] = n0(a["net_bookings"])
    v[f"bookings_bn_{yy}"] = f1(a["net_bookings"] / 1000)
    v[f"fcf_{yy}"] = n0(a["free_cash_flow"])
    v[f"rd_{yy}"] = n0(-a["rd_costs"])
    v[f"rd_pct_{yy}"] = f1(a["rd_pct"])
    v[f"rev_per_system_{yy}"] = f1(a["rev_per_system"])
    v[f"btb_{yy}"] = f"{a['book_to_bill']:.2f}"

A21, A22, A23, A24, A25 = (annual[y] for y in YEARS)
v["sales_growth_21_25"] = f"{agree(32.7, 18.6, A25['total_net_sales'], A21['total_net_sales']):.0f}"
v["sales_growth_25"] = f1(pct(A25["total_net_sales"], A24["total_net_sales"]))
v["sales_growth_24"] = f1(pct(A24["total_net_sales"], A23["total_net_sales"]))
v["sales_growth_23"] = f1(pct(A23["total_net_sales"], A22["total_net_sales"]))
v["sales_growth_22"] = f1(pct(A22["total_net_sales"], A21["total_net_sales"]))
v["ni_growth_25"] = f1(pct(A25["net_income"], A24["net_income"]))
v["opm_change_25"] = f1(round(A25["op_margin"], 1) - round(A24["op_margin"], 1))
v["units_growth_21_25"] = f1(pct(A25["litho_units"], A21["litho_units"]))
v["units_change_25"] = f"{-pct(A25['litho_units'], A24['litho_units']):.0f}"
v["systems_growth_21_25"] = f"{pct(A25['systems'], A21['systems']):.0f}"
v["systems_growth_25"] = f1(pct(A25["systems"], A24["systems"]))
v["service_growth_21_25"] = f"{pct(A25['service'], A21['service']):.0f}"
v["service_growth_25"] = f1(pct(A25["service"], A24["service"]))
v["rev_per_system_growth_21_25"] = f"{pct(round(A25['rev_per_system'], 1), round(A21['rev_per_system'], 1)):.0f}"
gms = [annual[y]["gross_margin_pct"] for y in YEARS]
v["gm_min"], v["gm_max"] = f1(min(gms)), f1(max(gms))
v["gm_range"] = f1(max(gms) - min(gms))
v["gm_min_year"] = YEARS[gms.index(min(gms))]
v["gm_max_year"] = YEARS[gms.index(max(gms))]
books = [annual[y]["net_bookings"] for y in YEARS]
v["bookings_min_bn"], v["bookings_max_bn"] = f1(min(books) / 1000), f1(max(books) / 1000)
v["bookings_min_year"], v["bookings_max_year"] = YEARS[books.index(min(books))], YEARS[books.index(max(books))]
v["bookings_fall_22_24"] = f"{-pct(A24['net_bookings'], A22['net_bookings']):.0f}"
v["bookings_rise_25"] = f"{pct(A25['net_bookings'], A24['net_bookings']):.0f}"
v["sales_rise_22_24"] = f"{pct(A24['total_net_sales'], A22['total_net_sales']):.0f}"
# what the increase in sales from FY2021 to FY2025 was made of
inc = A25["total_net_sales"] - A21["total_net_sales"]
v["inc_21_25"] = n0(inc)
v["inc_logic"] = n0(enduse["2025"]["logic_systems"] - enduse["2021"]["logic_systems"])
v["inc_memory"] = n0(enduse["2025"]["memory_systems"] - enduse["2021"]["memory_systems"])
v["inc_service"] = n0(A25["service"] - A21["service"])
v["inc_logic_share"] = f"{100 * (enduse['2025']['logic_systems'] - enduse['2021']['logic_systems']) / inc:.0f}"
v["inc_memory_share"] = f"{100 * (enduse['2025']['memory_systems'] - enduse['2021']['memory_systems']) / inc:.0f}"
v["inc_service_share"] = f"{100 * (A25['service'] - A21['service']) / inc:.0f}"
v["service_share_25"] = f1(A25["service_share"])
v["service_share_21"] = f1(A21["service_share"])
v["logic_share_25"] = f"{100 * enduse['2025']['logic_systems'] / A25['total_net_sales']:.0f}"
v["memory_share_25"] = f"{100 * enduse['2025']['memory_systems'] / A25['total_net_sales']:.0f}"
v["service_share_25_0"] = f"{A25['service_share']:.0f}"
assert int(v["logic_share_25"]) + int(v["memory_share_25"]) + int(v["service_share_25_0"]) == 100
v["fcf_5y"] = n0(sum(annual[y]["free_cash_flow"] for y in YEARS))
v["ni_5y"] = n0(sum(annual[y]["net_income"] for y in YEARS))
v["fcf_to_ni_5y"] = f"{100 * sum(annual[y]['free_cash_flow'] for y in YEARS) / sum(annual[y]['net_income'] for y in YEARS):.0f}"
v["inv_21"], v["inv_24"] = n0(A21["inventories"]), n0(A24["inventories"])
v["cfo_23"], v["cfo_24"] = n0(A23["cash_from_operations"]), n0(A24["cash_from_operations"])
v["fcf_min"] = n0(min(annual[y]["free_cash_flow"] for y in YEARS))
v["fcf_max"] = n0(max(annual[y]["free_cash_flow"] for y in YEARS))
v["fcf_min_year"] = min(YEARS, key=lambda y: annual[y]["free_cash_flow"])
v["fcf_max_year"] = max(YEARS, key=lambda y: annual[y]["free_cash_flow"])

# ------------------------------------------------------------------ other typed facts
other = {}
for r in rows("raw_asml_other.csv"):
    other.setdefault(r["key"], []).append((r["period"], float(r["value"]) if r["key"] != "capital_markets_day" else r["value"]))


def o(key, period=None):
    for p, x in other[key]:
        if period is None or p == period:
            return x
    raise KeyError((key, period))


backlog24, backlog25 = o("backlog", "end of 2024"), o("backlog", "end of 2025")
v["backlog_24"], v["backlog_25"] = n0(backlog24), n0(backlog25)
v["backlog_bn_25"] = f1(backlog25 / 1000)
v["backlog_cover_25"] = f1(backlog25 / A25["systems"])
v["backlog_cover_months_25"] = f"{12 * backlog25 / A25['systems']:.0f}"
# backlog identity: opening backlog + bookings - system sales, against the reported closing backlog
v["backlog_implied_25"] = n0(backlog24 + A25["net_bookings"] - A25["systems"])
v["backlog_gap_25"] = n0(backlog24 + A25["net_bookings"] - A25["systems"] - backlog25)

euv24, euv25 = o("euv_system_sales", "FY2024"), o("euv_system_sales", "FY2025")
duv24, duv25 = o("duv_system_sales", "FY2024"), o("duv_system_sales", "FY2025")
ne24, ne25 = o("euv_systems_recognised", "FY2024"), o("euv_systems_recognised", "FY2025")
nd24, nd25 = o("duv_systems_recognised", "FY2024"), o("duv_systems_recognised", "FY2025")
mi25 = o("metrology_inspection_sales", "FY2025")
v["euv_sales_24"], v["euv_sales_25"] = f1(euv24), f1(euv25)
v["duv_sales_24"], v["duv_sales_25"] = f1(duv24), f1(duv25)
v["euv_n_24"], v["euv_n_25"] = n0(ne24), n0(ne25)
v["duv_n_24"], v["duv_n_25"] = n0(nd24), n0(nd25)
v["mi_sales_25"] = n0(mi25)
v["euv_per_system_24"] = f"{1000 * euv24 / ne24:.0f}"
v["euv_per_system_25"] = f"{1000 * euv25 / ne25:.0f}"
v["duv_per_system_24"] = f"{1000 * duv24 / nd24:.0f}"
v["duv_per_system_25"] = f"{1000 * duv25 / nd25:.0f}"
v["euv_per_system_growth"] = f"{pct(round(1000 * euv25 / ne25), round(1000 * euv24 / ne24)):.0f}"
v["euv_vs_duv_price"] = f1(round(1000 * euv25 / ne25) / round(1000 * duv25 / nd25))
v["euv_sales_growth_25"] = f"{pct(euv25, euv24):.0f}"
v["duv_sales_fall_25"] = f"{-pct(duv25, duv24):.0f}"
v["returned_25"] = f1(o("returned_to_shareholders"))
v["dividend_25"] = f"{o('dividend_per_share'):.2f}"
for k in ("exe", "nxe", "arf_immersion", "arf_dry", "krf_iline", "metrology_inspection", "service"):
    v[f"bridge_{k}"] = f1(abs(o(f"sales_bridge_{k}")))
bridge_sum = sum(o(f"sales_bridge_{k}") for k in ("exe", "nxe", "arf_immersion", "arf_dry", "krf_iline", "metrology_inspection", "service"))
assert abs(bridge_sum - (A25["total_net_sales"] - A24["total_net_sales"]) / 1000) < 0.06, bridge_sum
v["bridge_total"] = f1(bridge_sum)
v["bridge_euv"] = f1(o("sales_bridge_exe") + o("sales_bridge_nxe"))

# ------------------------------------------------------------------ breakdown of system sales, units by technology
bd = {}
for r in rows("raw_asml_breakdown.csv"):
    bd.setdefault(r["fiscal_year"], {}).setdefault(r["group"], {})[r["item"]] = float(r["value"])
for y in ("2023", "2024", "2025"):
    assert sum(bd[y]["units"].values()) == annual[y]["litho_units"], y           # image-read units add to the total in the text table
    assert abs(sum(bd[y]["technology"].values()) - 100) <= 1, y                  # rounded percentages
    assert abs(sum(bd[y]["region"].values()) - 100) <= 1 and sum(bd[y]["end_use"].values()) == 100, y
    assert abs(bd[y]["net_system_sales"]["total"] - annual[y]["systems"]) < 1.5, y
    yy = y[2:]
    v[f"top_two_share_{yy}"] = f"{bd[y]['technology']['EUV'] + bd[y]['technology']['ArFi']:.0f}"
    v[f"euv_share_{yy}"] = f"{bd[y]['technology']['EUV']:.0f}"
    v[f"arfi_share_{yy}"] = f"{bd[y]['technology']['ArFi']:.0f}"
    v[f"old_share_{yy}"] = f"{bd[y]['technology']['ArF dry'] + bd[y]['technology']['KrF'] + bd[y]['technology']['I-line']:.0f}"
    v[f"china_sys_{yy}"] = f"{bd[y]['region']['China']:.0f}"
    v[f"taiwan_sys_{yy}"] = f"{bd[y]['region']['Taiwan']:.0f}"
    v[f"korea_sys_{yy}"] = f"{bd[y]['region']['South Korea']:.0f}"
    v[f"usa_sys_{yy}"] = f"{bd[y]['region']['USA']:.0f}"
    for t, key in (("EUV", "euv"), ("ArFi", "arfi"), ("ArF dry", "arfdry"), ("KrF", "krf"), ("I-line", "iline")):
        v[f"u_{key}_{yy}"] = n0(bd[y]["units"][t])
assert bd["2025"]["units"]["EUV"] == ne25 and bd["2024"]["units"]["EUV"] == ne24
assert sum(bd["2025"]["units"][t] for t in ("ArFi", "ArF dry", "KrF", "I-line")) == nd25
v["mi_share_25"] = f"{bd['2025']['technology']['Metrology and inspection']:.0f}"

canon = {r["fiscal_year"]: {k: float(r[k]) for k in ("krf", "i_line", "total")} for r in rows("raw_canon_units.csv")}
nikon = {str(int(r["year_ending_march"]) - 1): {k: float(r[k]) for k in ("i_line", "krf", "arf_dry", "arf_immersion", "total")} for r in rows("raw_nikon_units.csv")}
for c in canon.values():
    assert c["krf"] + c["i_line"] == c["total"]
u25 = bd["2025"]["units"]
TECH = [("EUV", "EUV", "EUV", u25["EUV"], 0, 0),
        ("ArF immersion", "ArFi", "ArF imm.", u25["ArFi"], 0, nikon["2025"]["arf_immersion"]),
        ("ArF dry", "ArF dry", "ArF dry", u25["ArF dry"], 0, nikon["2025"]["arf_dry"]),
        ("KrF", "KrF", "KrF", u25["KrF"], canon["2025"]["krf"], nikon["2025"]["krf"]),
        ("i-line", "I-line", "i-line", u25["I-line"], canon["2025"]["i_line"], nikon["2025"]["i_line"])]
SHORT = {"EUV": "EUV", "ArFi": "ArFi", "ArF dry": "ArF dry", "KrF": "KrF", "I-line": "i-line"}
SHORT2 = {"EUV": "EUV", "ArFi": "ArF imm.", "ArF dry": "ArF dry", "KrF": "KrF", "I-line": "i-line"}
SHORT3 = {"EUV": "EUV", "ArFi": "ArFi", "ArF dry": "ArF", "KrF": "KrF", "I-line": "i-line"}
write_csv("chart_units_2025.csv", ["technology", "label", "short", "asml", "canon_and_nikon", "canon", "nikon", "share_of_asml_system_sales_pct"],
          [[t[0], f"{t[0]} ({bd['2025']['technology'][t[1]]:.0f}%)", f"{SHORT[t[1]]} {bd['2025']['technology'][t[1]]:.0f}%", int(t[3]), int(t[4] + t[5]), int(t[4]), int(t[5]),
            int(bd["2025"]["technology"][t[1]])] for t in TECH])
tot_asml, tot_canon, tot_nikon = sum(t[3] for t in TECH), canon["2025"]["total"], nikon["2025"]["total"]
assert tot_asml == A25["litho_units"]
v["rivals_units_25"] = n0(tot_canon + tot_nikon)
v["canon_units_25"], v["nikon_units_25"] = n0(tot_canon), n0(tot_nikon)
v["canon_krf_25"], v["canon_iline_25"] = n0(canon["2025"]["krf"]), n0(canon["2025"]["i_line"])
v["nikon_iline_25"], v["nikon_krf_25"] = n0(nikon["2025"]["i_line"]), n0(nikon["2025"]["krf"])
v["nikon_arfdry_25"], v["nikon_arfi_25"] = n0(nikon["2025"]["arf_dry"]), n0(nikon["2025"]["arf_immersion"])
v["nikon_arfi_24"] = n0(nikon["2024"]["arf_immersion"])
v["nikon_arfi_23"] = n0(nikon["2023"]["arf_immersion"])
v["all_units_25"] = n0(tot_asml + tot_canon + tot_nikon)
v["asml_unit_share_25"] = f"{100 * tot_asml / (tot_asml + tot_canon + tot_nikon):.0f}"
v["rivals_iline_25"] = n0(canon["2025"]["i_line"] + nikon["2025"]["i_line"])
v["rivals_krf_25"] = n0(canon["2025"]["krf"] + nikon["2025"]["krf"])
v["iline_ratio_25"] = f1((canon["2025"]["i_line"] + nikon["2025"]["i_line"]) / u25["I-line"])
v["asml_iline_share_25"] = f"{100 * u25['I-line'] / (u25['I-line'] + canon['2025']['i_line'] + nikon['2025']['i_line']):.0f}"
v["asml_krf_share_25"] = f"{100 * u25['KrF'] / (u25['KrF'] + canon['2025']['krf'] + nikon['2025']['krf']):.0f}"
v["top_two_units_25"] = n0(u25["EUV"] + u25["ArFi"])
# the older classes (KrF and i-line), where all three compete: FY2023 against FY2025
old = {}
for y in ("2023", "2024", "2025"):
    a_ = bd[y]["units"]["KrF"] + bd[y]["units"]["I-line"]
    c_ = canon[y]["total"]
    n_ = nikon[y]["krf"] + nikon[y]["i_line"]
    old[y] = (a_, c_, n_, 100 * a_ / (a_ + c_ + n_))
    v[f"old_asml_{y[2:]}"], v[f"old_canon_{y[2:]}"], v[f"old_nikon_{y[2:]}"] = n0(a_), n0(c_), n0(n_)
    v[f"old_asml_share_{y[2:]}"] = f"{old[y][3]:.0f}"
v["old_share_points_lost"] = f"{round(old['2023'][3]) - round(old['2025'][3]):.0f}"
v["old_asml_fall"] = f"{-pct(old['2025'][0], old['2023'][0]):.0f}"
v["old_canon_rise"] = f"{pct(old['2025'][1], old['2023'][1]):.0f}"
v["sales_growth_23_25"] = f1(pct(A25["total_net_sales"], A23["total_net_sales"]))  # quoted next to the figures in millions
write_csv("chart_older_machines.csv", ["fiscal_year", "asml", "canon", "nikon", "asml_share_pct"],
          [[y, int(old[y][0]), int(old[y][1]), int(old[y][2]), f"{old[y][3]:.1f}"] for y in ("2023", "2024", "2025")])
# rivals' revenue, upper bound: the whole segment that contains their lithography machines, at each company's own average euro rate
nikon_eur = o("nikon_precision_equipment_revenue") / o("nikon_average_eur_rate")
canon_eur = o("canon_industrial_sales") / 1000 / o("canon_average_eur_rate")
v["nikon_segment_yen"] = f1(o("nikon_precision_equipment_revenue"))
v["nikon_rate"] = f"{o('nikon_average_eur_rate'):.0f}"
v["canon_segment_yen"] = f1(o("canon_industrial_sales") / 1000)
v["canon_rate"] = f"{o('canon_average_eur_rate'):.2f}"
v["nikon_segment_eur"] = f1(round(nikon_eur, 2))
v["canon_segment_eur"] = f1(round(canon_eur, 2))
rivals_eur = round(nikon_eur, 1) + round(canon_eur, 1)
v["rivals_segment_eur"] = f1(rivals_eur)
v["asml_vs_rivals_value"] = f"{round(A25['systems'] / 1000, 1) / rivals_eur:.0f}"
v["systems_bn_25"] = f1(A25["systems"] / 1000)

# ------------------------------------------------------------------ concentration
conc = {}
for r in rows("raw_asml_concentration.csv"):
    conc[(r["measure"], r["fiscal_year"])] = float(r["value"])
for y in ("2024", "2025"):
    yy = y[2:]
    three = conc[("china_share", y)] + conc[("taiwan_share", y)] + conc[("south_korea_share", y)]
    v[f"china_{yy}"], v[f"taiwan_{yy}"], v[f"korea_{yy}"] = f1(conc[("china_share", y)]), f1(conc[("taiwan_share", y)]), f1(conc[("south_korea_share", y)])
    v[f"three_{yy}"] = f1(three)
    v[f"top1_{yy}"] = f1(conc[("largest_customer_share", y)])
    v[f"top2_{yy}"] = f1(conc[("two_largest_customers_share", y)])
    v[f"top1_sales_{yy}"] = n0(conc[("largest_customer_sales", y)])
    v[f"second_{yy}"] = f1(conc[("two_largest_customers_share", y)] - conc[("largest_customer_share", y)])
    # the share ASML prints must match sales to the largest customer divided by total sales
    assert abs(100 * conc[("largest_customer_sales", y)] / annual[y]["total_net_sales"] - conc[("largest_customer_share", y)]) < 0.06, y
v["taiwan_23"], v["korea_23"] = f1(conc[("taiwan_share", "2023")]), f1(conc[("south_korea_share", "2023")])
v["top1_23"] = f1(conc[("largest_customer_share", "2023")])
v["top1_sales_23"] = n0(conc[("largest_customer_sales", "2023")])
t23, t24, t25 = (conc[("largest_customer_sales", y)] for y in ("2023", "2024", "2025"))
v["top1_fall_24"] = n0(t23 - t24)
v["top1_fall_24_bn"] = f1((t23 - t24) / 1000)
v["top1_fall_24_pct_sales"] = f1(100 * (t23 - t24) / A23["total_net_sales"])
v["top1_rise_25"] = n0(t25 - t24)
v["top1_rise_25_bn"] = f1((t25 - t24) / 1000)
v["top1_rise_25_share_of_growth"] = f"{100 * (t25 - t24) / (A25['total_net_sales'] - A24['total_net_sales']):.0f}"
v["sales_rise_24"] = n0(A24["total_net_sales"] - A23["total_net_sales"])
v["sales_rise_25"] = n0(A25["total_net_sales"] - A24["total_net_sales"])
# rivals' share of the two newest classes (EUV and ArF immersion), by units
for y in ("2023", "2024", "2025"):
    top_asml = bd[y]["units"]["EUV"] + bd[y]["units"]["ArFi"]
    v[f"rivals_top_share_{y[2:]}"] = f"{100 * nikon[y]['arf_immersion'] / (top_asml + nikon[y]['arf_immersion']):.0f}"
    v[f"top_units_{y[2:]}"] = n0(top_asml)
# the two largest customers together: sales implied by the printed shares, and their part in FY2025's growth
top2_24 = conc[("two_largest_customers_share", "2024")] * A24["total_net_sales"] / 100
top2_25 = conc[("two_largest_customers_share", "2025")] * A25["total_net_sales"] / 100
v["top2_sales_24"], v["top2_sales_25"] = n0(top2_24), n0(top2_25)
v["top2_rise_25"] = n0(round(top2_25) - round(top2_24))
v["top2_rise_25_share_of_growth"] = f"{100 * (round(top2_25) - round(top2_24)) / (A25['total_net_sales'] - A24['total_net_sales']):.0f}"
v["china_points_25"] = f1(conc[("china_share", "2024")] - conc[("china_share", "2025")])
# immersion machines: the one contested class with real money in it
for y in ("2023", "2024", "2025"):
    a_i, n_i = bd[y]["units"]["ArFi"], nikon[y]["arf_immersion"]
    v[f"imm_share_{y[2:]}"] = f"{100 * a_i / (a_i + n_i):.0f}"
    v[f"imm_all_{y[2:]}"] = n0(a_i + n_i)
    v[f"nikon_arfdry_{y[2:]}"] = n0(nikon[y]["arf_dry"])
arfi_price = round(bd["2025"]["technology"]["ArFi"] / 100 * A25["systems"] / bd["2025"]["units"]["ArFi"])
v["arfi_price_25"] = f"{arfi_price:.0f}"
v["nikon_lost_imm"] = n0(nikon["2023"]["arf_immersion"] - nikon["2025"]["arf_immersion"])
lost_bn = round((nikon["2023"]["arf_immersion"] - nikon["2025"]["arf_immersion"]) * arfi_price / 1000, 1)
v["nikon_lost_imm_bn"] = f1(lost_bn)
rise_23_25 = round((A25["total_net_sales"] - A23["total_net_sales"]) / 1000, 1)
v["sales_rise_23_25_bn"] = f1(rise_23_25)
assert lost_bn / rise_23_25 < 0.2
assert 1/3 < lost_bn / round((A25["systems"] - A23["systems"]) / 1000, 1) < 0.4          # "a little over a third" of the rise in machine sales
v["krf_iline_share_25"] = f"{bd['2025']['technology']['KrF'] + bd['2025']['technology']['I-line']:.0f}"
v["krf_iline_share_23"] = f"{bd['2023']['technology']['KrF'] + bd['2023']['technology']['I-line']:.0f}"
v["systems_rise_22_24"] = f"{pct(A24['systems'], A22['systems']):.0f}"
v["systems_bn_22"], v["systems_bn_24"] = f1(A22["systems"] / 1000), f1(A24["systems"] / 1000)
v["gm_20"] = f1(annual["2020"]["gross_margin_pct"])
# FY2024: who took fewer machines and who took more (net system sales by ship-to region, from whole-percent shares, so approximate)
reg = lambda y, r: bd[y]["region"][r] / 100 * bd[y]["net_system_sales"]["total"]
REG = ["Taiwan", "South Korea", "China", "USA"]
chg = {r: round((reg("2024", r) - reg("2023", r)) / 1000, 1) for r in REG}
chg_other = round(sum(reg("2024", r) - reg("2023", r) for r in ("Japan", "Rest of Asia", "EMEA")) / 1000, 1)
chg_service = round((A24["service"] - A23["service"]) / 1000, 1)
cover_rows = [("Taiwan", "Taiwan", chg["Taiwan"]), ("South Korea", "S. Korea", chg["South Korea"]), ("China", "China", chg["China"]),
              ("United States", "US", chg["USA"]), ("Other regions", "Other", chg_other), ("Service and upgrades", "Serv.", chg_service)]
assert abs(sum(c for _, _, c in cover_rows) - (A24["total_net_sales"] - A23["total_net_sales"]) / 1000) < 0.15, cover_rows
write_csv("chart_cover_fy2024.csv", ["buyer", "short", "change_in_asml_sales_eur_bn"], [[a, b, f"{c:.1f}"] for a, b, c in cover_rows])
v["cov_taiwan"], v["cov_korea"] = f1(-chg["Taiwan"]), f1(-chg["South Korea"])
v["cov_tw_kr"] = f1(-(chg["Taiwan"] + chg["South Korea"]))
v["cov_china"], v["cov_usa"], v["cov_other"], v["cov_service"] = f1(chg["China"]), f1(chg["USA"]), f1(chg_other), f1(chg_service)
v["cov_made_up"] = f1(chg["China"] + chg["USA"] + chg_other + chg_service)
v["cov_china_share"] = f"{100 * chg['China'] / (chg['China'] + chg['USA'] + chg_other + chg_service):.0f}"
v["cov_net"] = f1(round(sum(c for _, _, c in cover_rows), 1))
# the same year by share of total net sales (one decimal, as printed in the annual report)
for y in ("2023", "2024", "2025"):
    v[f"taiwan_sales_{y[2:]}"] = f1(conc[("taiwan_share", y)] * annual[y]["total_net_sales"] / 1e5)
    v[f"korea_sales_{y[2:]}"] = f1(conc[("south_korea_share", y)] * annual[y]["total_net_sales"] / 1e5)
v["others_rise_24"] = f1((A24["total_net_sales"] - A23["total_net_sales"] + t23 - t24) / 1000)
v["euv_fall_24"] = f"{-o('euv_sales_change_pct'):.0f}"
# order book in months of the year's machine sales
v["backlog_months_23"] = f"{12 * o('backlog', 'end of 2023') * 1000 / A23['systems']:.0f}"
v["backlog_months_24"] = f"{12 * backlog24 / A24['systems']:.0f}"
# growth won from rivals, against two denominators
rise_sys = (A25["systems"] - A23["systems"]) / 1000
v["systems_rise_23_25_bn"] = f1(rise_sys)
v["service_rise_23_25_bn"] = f1((A25["service"] - A23["service"]) / 1000)
v["nikon_bound_share_systems"] = f"{100 * lost_bn / round(rise_sys, 1):.0f}"
v["nikon_bound_share_total"] = f"{100 * lost_bn / rise_23_25:.0f}"
v["asml_imm_gain_units"] = n0(bd["2025"]["units"]["ArFi"] - bd["2023"]["units"]["ArFi"])
v["nikon_arfi_forecast"] = f"{o('nikon_arfi_forecast'):.0f}"
v["m9_bookings_25"] = f1(sum(quarterly[f"2025Q{i}"]["net_bookings"] for i in (1, 2, 3)) / 1000)
v["q4_share_bookings_25"] = f"{100 * quarterly['2025Q4']['net_bookings'] / A25['net_bookings']:.0f}"
v["memory_growth_21_25"] = f"{pct(enduse['2025']['memory_systems'], enduse['2021']['memory_systems']):.0f}"
v["logic_growth_21_25"] = f"{pct(enduse['2025']['logic_systems'], enduse['2021']['logic_systems']):.0f}"
v["taiwan_points_25"] = f1(conc[("taiwan_share", "2025")] - conc[("taiwan_share", "2024")])
v["taiwan_korea_25"] = f1(conc[("taiwan_share", "2025")] + conc[("south_korea_share", "2025")])
v["taiwan_korea_24"] = f1(conc[("taiwan_share", "2024")] + conc[("south_korea_share", "2024")])
china24 = A24["total_net_sales"] * conc[("china_share", "2024")] / 100
china25 = A25["total_net_sales"] * conc[("china_share", "2025")] / 100
v["china_fall_25_pct_sales"] = f1(100 * (china24 - china25) / A24["total_net_sales"])
v["china_sales_24"], v["china_sales_25"] = f1(china24 / 1000), f1(china25 / 1000)
v["china_sales_fall"] = f"{-pct(round(china25 / 1000, 1), round(china24 / 1000, 1)):.0f}"
v["exchina_sales_24"], v["exchina_sales_25"] = f1((A24["total_net_sales"] - china24) / 1000), f1((A25["total_net_sales"] - china25) / 1000)
v["exchina_growth"] = f"{pct(round((A25['total_net_sales'] - china25) / 1000, 1), round((A24['total_net_sales'] - china24) / 1000, 1)):.0f}"
tw24 = A24["total_net_sales"] * conc[("taiwan_share", "2024")] / 100
tw25 = A25["total_net_sales"] * conc[("taiwan_share", "2025")] / 100
v["taiwan_sales_24"], v["taiwan_sales_25"] = f1(tw24 / 1000), f1(tw25 / 1000)
v["taiwan_sales_growth"] = f"{pct(round(tw25 / 1000, 1), round(tw24 / 1000, 1)):.0f}"
write_csv("chart_concentration.csv", ["measure", "short", "fy2024", "fy2025"], [
    ["China", "China", v["china_24"], v["china_25"]],
    ["Taiwan", "Taiwan", v["taiwan_24"], v["taiwan_25"]],
    ["South Korea", "Korea", v["korea_24"], v["korea_25"]],
    ["Largest customer", "Top 1", v["top1_24"], v["top1_25"]],
    ["Two largest customers", "Top 2", v["top2_24"], v["top2_25"]]])

# ------------------------------------------------------------------ v3: who supplied the growth, and what covered FY2024
S24, S25, S23 = A24["total_net_sales"], A25["total_net_sales"], A23["total_net_sales"]
rise25 = S25 - S24
top2_24r, top2_25r = round(top2_24), round(top2_25)           # sales implied by the printed two-largest shares, to the nearest million
rest_24, rest_25 = S24 - top2_24r, S25 - top2_25r
v["rest_sales_24"], v["rest_sales_25"] = n0(rest_24), n0(rest_25)
v["rest_rise_25"] = n0(rest_25 - rest_24)
v["rest_growth_25"] = f"{pct(rest_25, rest_24):.0f}"
v["top2_growth_25"] = f"{pct(top2_25r, top2_24r):.0f}"
v["top2_rise_25_bn"] = f1((top2_25r - top2_24r) / 1000)
v["rest_rise_25_bn"] = f1((rest_25 - rest_24) / 1000)
v["sales_rise_25_bn"] = f1(rise25 / 1000)
assert v["sales_rise_25_bn"] == v["bridge_total"]
# the share of growth must be the same from the billions shown and from the millions
assert round(100 * float(v["top2_rise_25_bn"]) / float(v["sales_rise_25_bn"])) == int(v["top2_rise_25_share_of_growth"])
# rounding of the printed shares (each to 0.05 of a point) moves the 86% by less than a point either way
lo86 = 100 * ((37.95 * S25 - 30.55 * S24) / 100) / rise25
hi86 = 100 * ((38.05 * S25 - 30.45 * S24) / 100) / rise25
assert 85 <= lo86 and hi86 <= 87.5, (lo86, hi86)
v["proportional_share"] = v["top2_24"]                         # what the two largest would have supplied had every customer grown in step
second_24, second_25 = top2_24r - t24, top2_25r - t25
g1, g2, g3 = (t25 - t24) / 1000, (second_25 - second_24) / 1000, (rest_25 - rest_24) / 1000
assert abs(round(g1, 1) + round(g2, 1) + round(g3, 1) - round(rise25 / 1000, 1)) < 1e-9
assert round(round(g1, 1) + round(g2, 1), 1) == float(v["top2_rise_25_bn"])
write_csv("chart_growth_by_customer.csv", ["customer", "short", "change_in_net_sales_eur_bn", "sales_fy2024_eur_m", "sales_fy2025_eur_m"], [
    ["Largest customer", "Largest", f1(g1), f"{t24:.1f}", f"{t25:.1f}"],
    ["Second-largest customer", "Second", f1(g2), f"{second_24:.1f}", f"{second_25:.1f}"],
    ["All other customers", "All others", f1(g3), f"{rest_24:.0f}", f"{rest_25:.0f}"]])
v["top1_rise_25_bn"], v["second_rise_25_bn"] = f1(g1), f1(g2)
v["three_24"] = f1(conc[("china_share", "2024")] + conc[("taiwan_share", "2024")] + conc[("south_korea_share", "2024")])
# inside "everyone else": customers in China, and the rest (only if neither of the two largest is counted in China, which cannot be known)
china_drop = round(china24) - round(china25)
v["china_sales_24_m"], v["china_sales_25_m"] = n0(round(china24)), n0(round(china25))
v["china_drop_25_bn"] = f1(china_drop / 1000)
other_24, other_25 = rest_24 - round(china24), rest_25 - round(china25)
v["other_exchina_24"], v["other_exchina_25"] = n0(other_24), n0(other_25)
v["other_exchina_rise_bn"] = f1((other_25 - other_24) / 1000)
v["other_exchina_growth"] = f"{pct(other_25, other_24):.0f}"
assert abs(float(v["rest_rise_25_bn"]) - (float(v["other_exchina_rise_bn"]) - float(v["china_drop_25_bn"]))) < 0.05
# two years together: the largest customer in FY2025 against the largest in FY2023
v["top1_25_vs_23_bn"] = f1((t23 - t25) / 1000)
assert t25 < t23
v["exlargest_rise_23_25_bn"] = f1(((S25 - t25) - (S23 - t23)) / 1000)
assert abs(float(v["sales_rise_23_25_bn"]) + float(v["top1_25_vs_23_bn"]) - float(v["exlargest_rise_23_25_bn"])) < 0.05
# FY2024, the other direction
v["systems_fall_24"] = f1(-pct(A24["systems"], A23["systems"]))
v["systems_fall_24_m"] = n0(A23["systems"] - A24["systems"])
v["systems_23"] = n0(A23["systems"])
v["service_rise_24_bn"] = f1((A24["service"] - A23["service"]) / 1000)
v["logic_fall_24_bn"] = f1((enduse["2023"]["logic_systems"] - enduse["2024"]["logic_systems"]) / 1000)
v["memory_rise_24_bn"] = f1((enduse["2024"]["memory_systems"] - enduse["2023"]["memory_systems"]) / 1000)
v["logic_rise_25_bn"] = f1((enduse["2025"]["logic_systems"] - enduse["2024"]["logic_systems"]) / 1000)
v["memory_fall_25_bn"] = f1((enduse["2024"]["memory_systems"] - enduse["2025"]["memory_systems"]) / 1000)
v["service_rise_25_bn"] = f1((A25["service"] - A24["service"]) / 1000)
china_extra = reg("2024", "China") - reg("2023", "China")
without_china = 100 * (A24["systems"] - china_extra - A23["systems"]) / A23["systems"]
assert without_china < -10 and 100 * (-0.2 - 2.6) / 21.9 < -10      # "more than a tenth", from exact and from displayed figures
v["cov_increases"] = f1(chg["China"] + chg["USA"] + chg_other)       # machines only
v["cov_china_share_machines"] = f"{100 * chg['China'] / (chg['China'] + chg['USA'] + chg_other):.0f}"
v["china_share_fall_sys"] = f"{bd['2024']['region']['China'] - bd['2025']['region']['China']:.0f}"
# where rivals do sell: KrF and i-line, in money (whole-percentage shares, so approximate)
ki23 = (bd["2023"]["technology"]["KrF"] + bd["2023"]["technology"]["I-line"]) / 100 * A23["systems"]
ki25 = (bd["2025"]["technology"]["KrF"] + bd["2025"]["technology"]["I-line"]) / 100 * A25["systems"]
v["krf_iline_bn_23"], v["krf_iline_bn_25"] = f1(ki23 / 1000), f1(ki25 / 1000)
assert 0.45 < ki25 / ki23 < 0.55                                    # "roughly halved"
v["rivals_old_23"] = n0(old["2023"][1] + old["2023"][2])
v["rivals_old_25"] = n0(old["2025"][1] + old["2025"][2])
# EUV in FY2025's growth (ASML's own bridge)
v["bridge_euv_share"] = f"{100 * float(v['bridge_euv']) / float(v['bridge_total']):.0f}"
v["nikon_arfi_max"] = n0(max(n_["arf_immersion"] for n_ in nikon.values()))
# class shares of FY2025 system sales, with the rivals' machine counts
write_csv("chart_classes_2025.csv", ["class", "label", "short", "share_of_asml_system_sales_pct", "asml_units", "canon_and_nikon_units"],
          [[t[0], f"{t[0]}|rivals sold {int(t[4] + t[5])}", f"{SHORT2[t[1]]}|rivals {int(t[4] + t[5])}", int(bd["2025"]["technology"][t[1]]), int(t[3]), int(t[4] + t[5])] for t in TECH])
assert sum(int(t[4] + t[5]) for t in TECH[:2]) == 0             # the title says rivals reported none in the two top classes

# ------------------------------------------------------------------ v4: first halves by region (statutory interim reports), exact figures
hreg = {}
for r in rows("raw_asml_halfyear_regions.csv"):
    hreg.setdefault(r["half_year"], {})[r["region"]] = float(r["total_net_sales_eur_m"])
HALVES = ["2023H1", "2024H1", "2025H1", "2026H1"]
H = {}
for h in HALVES:
    g = hreg[h]
    assert abs(sum(x for k, x in g.items() if k != "Total") - g["Total"]) < 0.25, h          # regions add to the printed total
    y = h[:4]
    assert abs(quarterly[f"{y}Q1"]["total_net_sales"] + quarterly[f"{y}Q2"]["total_net_sales"] - g["Total"]) < 0.25, h   # and to the US GAAP quarters
    tk = g["Taiwan"] + g["South Korea"]
    H[h] = {"tk": tk, "china": g["China"], "rest": g["Total"] - tk - g["China"], "total": g["Total"], "korea": g["South Korea"], "taiwan": g["Taiwan"], "us": g["United States"]}
    yy = y[2:]
    for k in ("tk", "china", "rest", "total"):
        v[f"h_{k}_{yy}"] = n0(H[h][k])
        v[f"h_{k}_bn_{yy}"] = f1(H[h][k] / 1000)
        if k != "total":
            v[f"h_{k}_share_{yy}"] = f1(100 * H[h][k] / H[h]["total"])
write_csv("chart_halfyear_regions.csv", ["first_half_of", "taiwan_and_south_korea_eur_bn", "china_eur_bn", "everywhere_else_eur_bn", "total_eur_bn",
                                         "taiwan_and_south_korea_share_pct", "china_share_pct", "everywhere_else_share_pct"],
          [[h[:4], f"{H[h]['tk'] / 1000:.2f}", f"{H[h]['china'] / 1000:.2f}", f"{H[h]['rest'] / 1000:.2f}", f"{H[h]['total'] / 1000:.2f}",
            f1(100 * H[h]["tk"] / H[h]["total"]), f1(100 * H[h]["china"] / H[h]["total"]), f1(100 * H[h]["rest"] / H[h]["total"])] for h in HALVES])
for a_, b_ in (("2023H1", "2024H1"), ("2024H1", "2025H1"), ("2025H1", "2026H1")):
    yy = b_[2:4]
    for k in ("tk", "china", "rest", "total"):
        d_ = H[b_][k] - H[a_][k]
        v[f"h_d_{k}_{yy}"] = n0(abs(d_))
        v[f"h_d_{k}_bn_{yy}"] = f1(abs(d_) / 1000)
    v[f"h_total_pct_{yy}"] = f1(abs(pct(H[b_]["total"], H[a_]["total"])))
    # the total moved the same way as Taiwan and South Korea in every comparison
    assert (H[b_]["tk"] - H[a_]["tk"]) * (H[b_]["total"] - H[a_]["total"]) > 0, b_
assert H["2024H1"]["total"] < H["2023H1"]["total"] and H["2025H1"]["total"] > H["2024H1"]["total"] and H["2026H1"]["total"] > H["2025H1"]["total"]
v["h_tk_share_of_rise_26"] = f"{100 * (H['2026H1']['tk'] - H['2025H1']['tk']) / (H['2026H1']['total'] - H['2025H1']['total']):.0f}"
v["h_korea_rise_26"] = n0(H["2026H1"]["korea"] - H["2025H1"]["korea"])
v["h_taiwan_rise_26"] = n0(H["2026H1"]["taiwan"] - H["2025H1"]["taiwan"])
v["h_rest_growth_26"] = f1(pct(H["2026H1"]["rest"], H["2025H1"]["rest"]))
v["h_total_growth_26"] = f1(pct(H["2026H1"]["total"], H["2025H1"]["total"]))
v["h_us_25"], v["h_us_26"] = n0(H["2025H1"]["us"]), n0(H["2026H1"]["us"])
v["h_china_cover_24"] = f"{100 * (H['2024H1']['china'] - H['2023H1']['china']) / (H['2023H1']['tk'] - H['2024H1']['tk']):.0f}"
rests = [H[h]["rest"] / 1000 for h in HALVES]
v["h_rest_min_bn"], v["h_rest_max_bn"] = f1(min(rests)), f1(max(rests))
assert max(rests) < 3.05 and min(rests) > 2.2
# the same split for full years, from the shares the annual reports print (one decimal)
for y in ("2023", "2024", "2025"):
    v[f"tk_share_{y[2:]}"] = f1(conc[("taiwan_share", y)] + conc[("south_korea_share", y)])
tkfy = {y: (conc[("taiwan_share", y)] + conc[("south_korea_share", y)]) * annual[y]["total_net_sales"] / 100 for y in ("2023", "2024", "2025")}
v["tk_sales_24"], v["tk_sales_25"] = n0(tkfy["2024"]), n0(tkfy["2025"])
v["tk_rise_25"] = n0(round(tkfy["2025"]) - round(tkfy["2024"]))
v["tk_share_of_rise_25"] = f"{100 * (round(tkfy['2025']) - round(tkfy['2024'])) / (S25 - S24):.0f}"
restfy = {y: (100 - conc[("taiwan_share", y)] - conc[("south_korea_share", y)] - conc[("china_share", y)]) for y in ("2024", "2025")}
v["rest_share_24"], v["rest_share_25"] = f1(restfy["2024"]), f1(restfy["2025"])
v["rest_fy_sales_24"], v["rest_fy_sales_25"] = n0(restfy["2024"] * S24 / 100), n0(restfy["2025"] * S25 / 100)
v["rest_fy_fall_bn"] = f1((restfy["2024"] * S24 - restfy["2025"] * S25) / 1e5)
assert abs(float(v["rest_share_25"]) - (100 - float(v["three_25"]))) < 0.05
# second half of 2025 for the same group: full year (from shares) less the first half
rest_h2_25 = restfy["2025"] * S25 / 100 - H["2025H1"]["rest"]
v["rest_h2_share_25"] = f"{100 * rest_h2_25 / (S25 - H['2025H1']['total']):.0f}"
# first halves by class of machine and by end use (interim report 2026)
hmix = {}
for r in rows("raw_asml_halfyear_mix.csv"):
    hmix[(r["half_year"], r["group"], r["item"])] = (int(r["units"]), float(r["net_system_sales_eur_m"]))
for h in ("2025H1", "2026H1"):
    y = h[:4]
    tech = {k[2]: x for k, x in hmix.items() if k[0] == h and k[1] == "technology"}
    assert abs(sum(x[1] for k, x in tech.items() if k != "Total") - tech["Total"][1]) < 0.25 and sum(x[0] for k, x in tech.items() if k != "Total") == tech["Total"][0]
    assert abs(quarterly[f"{y}Q1"]["net_system_sales"] + quarterly[f"{y}Q2"]["net_system_sales"] - tech["Total"][1]) < 0.25
    assert tech["Total"][0] - tech["Metrology and inspection"][0] == quarterly[f"{y}Q1"]["litho_units"] + quarterly[f"{y}Q2"]["litho_units"]
    eu = {k[2]: x for k, x in hmix.items() if k[0] == h and k[1] == "end_use"}
    assert abs(eu["Logic"][1] + eu["Memory"][1] - eu["Total"][1]) < 0.25 and abs(eu["Total"][1] - tech["Total"][1]) < 0.25
    yy = y[2:]
    v[f"h_euv_{yy}"] = n0(tech["EXE"][1] + tech["NXE"][1])
    v[f"h_euv_units_{yy}"] = str(tech["EXE"][0] + tech["NXE"][0])
    v[f"h_arfi_{yy}"] = n0(tech["ArF immersion"][1])
    v[f"h_arfi_units_{yy}"] = str(tech["ArF immersion"][0])
    v[f"h_systems_{yy}"] = n0(tech["Total"][1])
    v[f"h_logic_{yy}"], v[f"h_memory_{yy}"] = n0(eu["Logic"][1]), n0(eu["Memory"][1])
    v[f"h_euv_share_{yy}"] = f"{100 * (tech['EXE'][1] + tech['NXE'][1]) / tech['Total'][1]:.0f}"
    v[f"h_service_{yy}"] = n0(H[h]["total"] - tech["Total"][1])
gv = lambda k: float(v[k].replace(",", ""))
v["h_euv_rise_26"] = n0(gv("h_euv_26") - gv("h_euv_25"))
v["h_systems_rise_26"] = n0(gv("h_systems_26") - gv("h_systems_25"))
v["h_arfi_fall_26"] = n0(gv("h_arfi_25") - gv("h_arfi_26"))
v["h_logic_fall_26"] = n0(gv("h_logic_25") - gv("h_logic_26"))
v["h_memory_rise_26"] = n0(gv("h_memory_26") - gv("h_memory_25"))
v["h_logic_fall_bn_26"], v["h_memory_rise_bn_26"] = f1((gv("h_logic_25") - gv("h_logic_26")) / 1000), f1((gv("h_memory_26") - gv("h_memory_25")) / 1000)
v["h_service_growth_26"] = f"{pct(gv('h_service_26'), gv('h_service_25')):.0f}"
assert gv("h_euv_rise_26") > gv("h_systems_rise_26")          # EUV rose by more than all machine sales together
# the dated test: the share of FY2026 sales that customers outside China, Taiwan and South Korea must reach in the second half
v["test_rest_share"] = v["rest_share_25"]
# second half of 2024 against second half of 2023: full year (shares) less first half (exact)
h2_tot = lambda y: annual[y]["total_net_sales"] - H[y + "H1"]["total"]
h2_tk = lambda y: tkfy[y] - H[y + "H1"]["tk"]
v["h2_total_rise_24_bn"] = f1((h2_tot("2024") - h2_tot("2023")) / 1000)
v["h2_tk_rise_24_bn"] = f1((h2_tk("2024") - h2_tk("2023")) / 1000)
assert abs(h2_tk("2024") - h2_tk("2023")) < 300          # "almost flat": within the rounding of the printed shares
v["tk_rise_25_bn"] = f1((round(tkfy["2025"]) - round(tkfy["2024"])) / 1000)
assert round(tkfy["2025"]) - round(tkfy["2024"]) > S25 - S24 and H["2026H1"]["tk"] - H["2025H1"]["tk"] > H["2026H1"]["total"] - H["2025H1"]["total"]
# KrF and i-line separately, ASML against Canon and Nikon together (2023 and 2025)
for y in ("2023", "2025"):
    v[f"rivals_krf_{y[2:]}"] = n0(canon[y]["krf"] + nikon[y]["krf"])
    v[f"canon_iline_{y[2:]}"] = n0(canon[y]["i_line"])
v["second_growth_25"] = f"{pct(second_25, second_24):.0f}"
v["top2_other_tk_note"] = ""
v["q3_sales_25_m"] = n0(quarterly["2025Q3"]["total_net_sales"])
v["tk_fall_fy24_bn"] = f1((tkfy["2023"] - tkfy["2024"]) / 1000)

# ------------------------------------------------------------------ v5: every half-year, each place separately
# Second halves are the full year (annual-report shares, one decimal, so approximate) less the first half (interim reports, exact).
def fy_region(y, key):
    return conc[(key, y)] * annual[y]["total_net_sales"] / 100
HY = {}                                              # label -> dict(taiwan, korea, china, rest, total); None where not available
for y in ("2023", "2024", "2025", "2026"):
    g = hreg[y + "H1"]
    HY[f"H1 {y}"] = {"taiwan": g["Taiwan"], "korea": g["South Korea"], "china": g["China"], "total": g["Total"],
                     "rest": g["Total"] - g["Taiwan"] - g["South Korea"] - g["China"]}
    if y == "2026":
        continue
    tot = annual[y]["total_net_sales"] - g["Total"]
    tw, ko = fy_region(y, "taiwan_share") - g["Taiwan"], fy_region(y, "south_korea_share") - g["South Korea"]
    ch = fy_region(y, "china_share") - g["China"] if ("china_share", y) in conc else None      # no China share for FY2023 in the reports used
    HY[f"H2 {y}"] = {"taiwan": tw, "korea": ko, "china": ch, "total": tot, "rest": (tot - tw - ko - ch) if ch is not None else None}
ORDER = ["H1 2023", "H2 2023", "H1 2024", "H2 2024", "H1 2025", "H2 2025", "H1 2026"]
XS = {"H1 2023": "2023-06", "H2 2023": "2023-12", "H1 2024": "2024-06", "H2 2024": "2024-12", "H1 2025": "2025-06", "H2 2025": "2025-12", "H1 2026": "2026-06"}
bn = lambda x: "" if x is None else f"{x / 1000:.1f}"
write_csv("chart_halfyear_places.csv", ["half_year", "x", "taiwan_eur_bn", "south_korea_eur_bn", "china_eur_bn", "everywhere_else_eur_bn", "total_eur_bn", "basis"],
          [[h, XS[h], bn(HY[h]["taiwan"]), bn(HY[h]["korea"]), bn(HY[h]["china"]), bn(HY[h]["rest"]), bn(HY[h]["total"]),
            "interim report, exact" if h.startswith("H1") else "full year from printed shares less first half, approximate"] for h in ORDER])
BARS = [h for h in ORDER if HY[h]["rest"] is not None]
three = lambda h: HY[h]["taiwan"] + HY[h]["korea"] + HY[h]["china"]
write_csv("chart_halfyear_three_and_rest.csv", ["half_year", "short", "taiwan_south_korea_and_china_eur_bn", "everywhere_else_eur_bn", "everywhere_else_share_pct"],
          [[h, h.replace(" 20", " "), bn(three(h)), bn(HY[h]["rest"]), f1(100 * HY[h]["rest"] / HY[h]["total"])] for h in BARS])
for h in BARS:
    k = h.replace(" ", "_").lower()                   # h1_2023 ...
    v[f"p_three_bn_{k}"], v[f"p_rest_bn_{k}"] = bn(three(h)), bn(HY[h]["rest"])
    v[f"p_rest_share_{k}"] = f"{100 * HY[h]['rest'] / HY[h]['total']:.0f}" if h.startswith("H2") else f1(100 * HY[h]["rest"] / HY[h]["total"])
    v[f"p_china_bn_{k}"] = bn(HY[h]["china"])
for h in ORDER:
    k = h.replace(" ", "_").lower()
    v[f"p_taiwan_bn_{k}"], v[f"p_korea_bn_{k}"] = bn(HY[h]["taiwan"]), bn(HY[h]["korea"])
# like-for-like falls in the rest of the world's share, first halves and second halves
assert HY["H1 2026"]["rest"] / HY["H1 2026"]["total"] < HY["H1 2025"]["rest"] / HY["H1 2025"]["total"] < HY["H1 2024"]["rest"] / HY["H1 2024"]["total"]
assert HY["H2 2025"]["rest"] / HY["H2 2025"]["total"] < HY["H2 2024"]["rest"] / HY["H2 2024"]["total"]
# growth supplied by the three economies
three_fy = {y: (conc[("taiwan_share", y)] + conc[("south_korea_share", y)] + conc[("china_share", y)]) * annual[y]["total_net_sales"] / 100 for y in ("2024", "2025")}
v["three_fy_bn_24"], v["three_fy_bn_25"] = f1(three_fy["2024"] / 1000), f1(three_fy["2025"] / 1000)
v["three_rise_25_bn"] = f1((three_fy["2025"] - three_fy["2024"]) / 1000)
v["rest_fy_bn_24"], v["rest_fy_bn_25"] = f1(restfy["2024"] * S24 / 1e5), f1(restfy["2025"] * S25 / 1e5)
assert abs(float(v["three_rise_25_bn"]) - float(v["rest_fy_fall_bn"]) - float(v["sales_rise_25_bn"])) < 0.11
assert float(v["three_rise_25_bn"]) > float(v["sales_rise_25_bn"])
d3_26 = three("H1 2026") - three("H1 2025")
v["three_rise_h26"] = n0(d3_26)
v["three_share_of_rise_h26"] = f"{100 * d3_26 / (HY['H1 2026']['total'] - HY['H1 2025']['total']):.0f}"
d3_23_26 = three("H1 2026") - three("H1 2023")
v["three_rise_h23_26"] = n0(d3_23_26)
v["total_rise_h23_26"] = n0(HY["H1 2026"]["total"] - HY["H1 2023"]["total"])
v["rest_rise_h23_26"] = n0(HY["H1 2026"]["rest"] - HY["H1 2023"]["rest"])
v["three_share_h26"] = f1(100 * three("H1 2026") / HY["H1 2026"]["total"])
assert abs(float(v["three_share_h26"]) + float(v["h_rest_share_26"]) - 100) < 0.11
# each place by itself: full-year changes (from shares, in billions) and first-half changes (exact)
for key, nm in (("taiwan_share", "taiwan"), ("south_korea_share", "korea")):
    v[f"{nm}_fy_change_24_bn"] = f1(abs(fy_region("2024", key) - fy_region("2023", key)) / 1000)
    v[f"{nm}_fy_change_25_bn"] = f1(abs(fy_region("2025", key) - fy_region("2024", key)) / 1000)
assert fy_region("2024", "taiwan_share") < fy_region("2023", "taiwan_share") and fy_region("2024", "south_korea_share") < fy_region("2023", "south_korea_share")
v["china_fy_bn_24"], v["china_fy_bn_25"] = f1(fy_region("2024", "china_share") / 1000), f1(fy_region("2025", "china_share") / 1000)
v["h_taiwan_26"], v["h_taiwan_23"] = n0(HY["H1 2026"]["taiwan"]), n0(HY["H1 2023"]["taiwan"])
assert HY["H1 2026"]["taiwan"] < HY["H1 2023"]["taiwan"]
v["h_korea_26"], v["h_korea_25"] = n0(HY["H1 2026"]["korea"]), n0(HY["H1 2025"]["korea"])
v["h_china_h2_share_25"] = f"{100 * HY['H2 2025']['china'] / HY['H2 2025']['total']:.0f}"
v["h_china_h2_share_24"] = f"{100 * HY['H2 2024']['china'] / HY['H2 2024']['total']:.0f}"
# from the FY2023 base: the pair's part in the two-year rise
pair_rise_23_25 = tkfy["2025"] - tkfy["2023"]
v["pair_rise_23_25_bn"] = f1(pair_rise_23_25 / 1000)
assert float(v["pair_rise_23_25_bn"]) < 0.35 * float(v["sales_rise_23_25_bn"])
# the largest customer against whole places (FY2023)
assert conc[("largest_customer_share", "2023")] > conc[("taiwan_share", "2023")] > conc[("south_korea_share", "2023")]
# standard (NXE) and High NA (EXE) EUV machines, first halves: sales per machine
for h, yy in (("2025H1", "25"), ("2026H1", "26")):
    nxe, exe = hmix[(h, "technology", "NXE")], hmix[(h, "technology", "EXE")]
    v[f"h_nxe_units_{yy}"], v[f"h_exe_units_{yy}"] = str(nxe[0]), str(exe[0])
    v[f"h_nxe_each_{yy}"] = f"{nxe[1] / nxe[0]:.0f}"
    v[f"h_exe_each_{yy}"] = f"{exe[1] / exe[0]:.0f}"
    v[f"h_exe_sales_{yy}"] = n0(exe[1])
v["h_service_rise_26"] = n0(gv("h_service_26") - gv("h_service_25"))
v["h_service_share_of_rise_26"] = f"{100 * (gv('h_service_26') - gv('h_service_25')) / (HY['H1 2026']['total'] - HY['H1 2025']['total']):.0f}"
v["cur_debt_h26"] = n0(o("short_term_borrowings_and_current_debt"))
v["ltd_h26"] = n0(o("long_term_debt_interim"))
assert abs(o("long_term_debt_interim") - quarterly["2026Q2"]["long_term_debt"]) < 0.06
v["debt_total_h26_bn"] = f1((o("short_term_borrowings_and_current_debt") + o("long_term_debt_interim")) / 1000)
v["cl_cur_dec25"], v["cl_cur_jun26"] = n0(o("contract_liabilities_current", "31 December 2025")), n0(o("contract_liabilities_current", "28 June 2026"))
assert abs(o("contract_liabilities_noncurrent_interim") - quarterly["2026Q2"]["contract_liabilities_noncurrent"]) < 0.06
v["cash_h26"] = n0(quarterly["2026Q2"]["cash_and_equivalents"] + quarterly["2026Q2"]["short_term_investments"])

# ------------------------------------------------------------------ 2026 so far
m9_26 = [quarterly[f"2026Q{i}"] for i in (1, 2, 3)]
m9_25 = [quarterly[f"2025Q{i}"] for i in (1, 2, 3)]
S = lambda qq, k: sum(q[k] for q in qq)
v["m9_sales_26"], v["m9_sales_25"] = n0(S(m9_26, "total_net_sales")), n0(S(m9_25, "total_net_sales"))
v["m9_sales_bn_26"] = f1(S(m9_26, "total_net_sales") / 1000)
v["m9_sales_growth"] = f1(pct(S(m9_26, "total_net_sales"), S(m9_25, "total_net_sales")))
v["m9_systems_growth"] = f1(pct(S(m9_26, "net_system_sales"), S(m9_25, "net_system_sales")))
v["m9_service_growth"] = f1(pct(S(m9_26, "net_service_sales"), S(m9_25, "net_service_sales")))
v["m9_units_26"], v["m9_units_25"] = n0(S(m9_26, "litho_units")), n0(S(m9_25, "litho_units"))
v["m9_units_growth"] = f1(pct(S(m9_26, "litho_units"), S(m9_25, "litho_units")))
v["m9_units_growth_0"] = f"{pct(S(m9_26, 'litho_units'), S(m9_25, 'litho_units')):.0f}"
v["m9_gm_26"] = f1(100 * S(m9_26, "gross_profit") / S(m9_26, "total_net_sales"))
v["m9_gm_25"] = f1(100 * S(m9_25, "gross_profit") / S(m9_25, "total_net_sales"))
v["m9_opm_26"] = f1(100 * S(m9_26, "income_from_operations") / S(m9_26, "total_net_sales"))
v["m9_opm_25"] = f1(100 * S(m9_25, "income_from_operations") / S(m9_25, "total_net_sales"))
v["m9_ni_26"], v["m9_ni_25"] = n0(S(m9_26, "net_income")), n0(S(m9_25, "net_income"))
v["m9_ni_growth"] = f"{pct(S(m9_26, 'net_income'), S(m9_25, 'net_income')):.0f}"
v["m9_service_26"] = n0(S(m9_26, "net_service_sales"))
v["m9_service_share_26"] = f1(100 * S(m9_26, "net_service_sales") / S(m9_26, "total_net_sales"))
v["m9_buybacks_26"] = f1(-S(m9_26, "purchase_treasury_shares") / 1000)
v["m9_dividends_26"] = f1(-S(m9_26, "dividend_paid") / 1000)
v["m9_rev_per_system_26"] = f1(S(m9_26, "net_system_sales") / S(m9_26, "litho_units"))
q3, q3p, q2 = quarterly["2026Q3"], quarterly["2025Q3"], quarterly["2026Q2"]
v["q3_sales"] = n0(q3["total_net_sales"])
v["q3_sales_bn"] = f1(q3["total_net_sales"] / 1000)
v["q3_sales_bn_25"] = f1(q3p["total_net_sales"] / 1000)
v["q3_sales_growth"] = f"{pct(q3['total_net_sales'], q3p['total_net_sales']):.0f}"
v["q3_gm"] = f1(q3["gross_margin_pct"])  # as printed by ASML; 6,699.8 / 11,662.0 sits on the rounding edge
v["q3_opm"] = f1(100 * q3["income_from_operations"] / q3["total_net_sales"])
v["q3_units"] = n0(q3["litho_units"])
v["q3_cfo"] = n0(q3["cash_from_operations"])
v["ni_q3"] = n0(q3["net_income"])
v["q3_gain"] = n0(o("gain_on_equity_investments"))
v["q3_contract_liab"] = n0(q3["contract_liabilities_noncurrent"])
v["q2_contract_liab"] = n0(q2["contract_liabilities_noncurrent"])
v["contract_liab_rise"] = f1((q3["contract_liabilities_noncurrent"] - q2["contract_liabilities_noncurrent"]) / 1000)
q4p = quarterly["2025Q4"]
v["ar_q4_25"], v["ar_q3_26"] = n0(q4p["accounts_receivable"]), n0(q3["accounts_receivable"])
v["ar_q2_26"] = n0(q2["accounts_receivable"])
v["contract_liab_q4_25"] = n0(q4p["contract_liabilities_noncurrent"])
v["cash_q3_26"] = n0(q3["cash_and_equivalents"] + q3["short_term_investments"])
v["debt_q3_26"] = n0(q3["long_term_debt"])
v["q3_buybacks"] = f1(-q3["purchase_treasury_shares"] / 1000)
v["buyback_programme"] = f"{o('buyback_programme'):.0f}"
v["exe_n_25"] = f"{o('exe_systems_recognised'):.0f}"
v["q3_payroll"] = n0(q3["payroll_fte"])
v["q3_inventories"] = f1(q3["inventories"] / 1000)
gq = [(q, quarterly[q]["gross_margin_pct"]) for q in QS]
for q, g in gq:  # the printed ratio must agree with gross profit over sales
    assert abs(g - 100 * quarterly[q]["gross_profit"] / quarterly[q]["total_net_sales"]) < 0.06, q
pre26 = [g for q, g in gq if q < "2026Q1"]
v["gm_q_min_pre26"], v["gm_q_max_pre26"] = f1(min(pre26)), f1(max(pre26))
v["n_quarters_pre26"] = str(len(pre26))
ORD = {"1": "first", "2": "second", "3": "third", "4": "fourth"}
qname = lambda q: f"the {ORD[q[-1]]} quarter of {q[:4]}"
v["first_quarter"] = qname(QS[0])
g_lo, g_hi = o("guidance_2026_sales_low", "issued 14 Oct 2026"), o("guidance_2026_sales_high", "issued 14 Oct 2026")
g0_lo, g0_hi = o("guidance_2026_sales_low", "issued 28 Jan 2026"), o("guidance_2026_sales_high", "issued 28 Jan 2026")
v["guide_lo"], v["guide_hi"] = f"{g_lo:.0f}", f"{g_hi:.0f}"
# the disproof test in the published unit: the two-largest share of FY2026 sales at which they supply exactly half of the rise
def half_share(s26):
    return 100 * (top2_25r + 0.5 * (s26 - S25)) / s26
v["test_share"] = f"{half_share(500 * (g_lo + g_hi)):.0f}"
assert round(half_share(1000 * g_lo)) == round(half_share(1000 * g_hi)) == int(v["test_share"])   # the same anywhere in the guided range
v["guide_mid"] = f1((g_lo + g_hi) / 2)
need_h2 = lambda fy: 100 * (restfy["2025"] / 100 * fy - H["2026H1"]["rest"]) / (fy - H["2026H1"]["total"])
v["test_h2_need"] = f"{need_h2(500 * (g_lo + g_hi)):.0f}"
assert round(need_h2(1000 * g_lo)) == round(need_h2(1000 * g_hi)) == int(v["test_h2_need"])
v["guide_h2_lo"], v["guide_h2_hi"] = f"{g_lo - H['2026H1']['total'] / 1000:.0f}", f"{g_hi - H['2026H1']['total'] / 1000:.0f}"
v["guide_rise_lo"], v["guide_rise_hi"] = f1(g_lo - round(S25 / 1000, 1)), f1(g_hi - round(S25 / 1000, 1))
v["guide0_lo"], v["guide0_hi"] = f"{g0_lo:.0f}", f"{g0_hi:.0f}"
v["guide_apr_lo"], v["guide_apr_hi"] = f"{o('guidance_2026_sales_low', 'issued 15 Apr 2026'):.0f}", f"{o('guidance_2026_sales_high', 'issued 15 Apr 2026'):.0f}"
v["guide_jul_lo"], v["guide_jul_hi"] = f"{o('guidance_2026_sales_low', 'issued 15 Jul 2026'):.0f}", f"{o('guidance_2026_sales_high', 'issued 15 Jul 2026'):.0f}"
v["guide_growth_lo"] = f"{pct(g_lo, round(A25['total_net_sales'] / 1000, 1)):.0f}"
v["guide_growth_hi"] = f"{pct(g_hi, round(A25['total_net_sales'] / 1000, 1)):.0f}"
v["guide_mid_raise"] = f"{pct((g_lo + g_hi) / 2, (g0_lo + g0_hi) / 2):.0f}"
v["guide_gm"] = f"{o('guidance_2026_gross_margin'):.0f}"
v["guide_q4_lo"], v["guide_q4_hi"] = f1(o("guidance_q4_2026_sales_low")), f1(o("guidance_q4_2026_sales_high"))
# the full-year range less nine months of sales should equal the fourth-quarter range ASML gives
assert abs(g_lo - S(m9_26, "total_net_sales") / 1000 - o("guidance_q4_2026_sales_low")) < 0.06
assert abs(g_hi - S(m9_26, "total_net_sales") / 1000 - o("guidance_q4_2026_sales_high")) < 0.06
v["opp30_lo"], v["opp30_hi"] = f"{o('opportunity_2030_sales_low'):.0f}", f"{o('opportunity_2030_sales_high'):.0f}"
v["cap_euv"], v["cap_duvi"], v["cap_inc"] = f"{o('capacity_2026_low_na_euv'):.0f}", f"{o('capacity_2026_duv_immersion'):.0f}", f"{o('capacity_increase_2027'):.0f}"
v["cap_euv_27"] = f"{o('capacity_2026_low_na_euv') * (1 + o('capacity_increase_2027') / 100):.0f}"
v["last_bookings_quarter"] = qname(max(q for q in QS if "net_bookings" in quarterly[q]))
qb = [quarterly[q]["net_bookings"] for q in QS if "net_bookings" in quarterly[q]]
v["q_bookings_min"], v["q_bookings_max"] = f1(min(qb) / 1000), f1(max(qb) / 1000)
v["q_bookings_n"] = str(len(qb))
v["q4_25_bookings"] = f1(quarterly["2025Q4"]["net_bookings"] / 1000)

write_csv("chart_quarterly.csv", ["quarter", "total_net_sales_eur_bn", "net_system_sales_eur_bn", "net_service_sales_eur_bn", "gross_margin_pct", "litho_units", "net_bookings_eur_bn"],
          [[q.replace("Q", "-Q"), f"{quarterly[q]['total_net_sales'] / 1000:.2f}", f"{quarterly[q]['net_system_sales'] / 1000:.2f}",
            f"{quarterly[q]['net_service_sales'] / 1000:.2f}", f1(quarterly[q]["gross_margin_pct"]),
            int(quarterly[q]["litho_units"]), (f"{quarterly[q]['net_bookings'] / 1000:.2f}" if "net_bookings" in quarterly[q] else "")] for q in QS])
write_csv("chart_sales_by_end_use.csv", ["fiscal_year", "logic_systems_eur_bn", "memory_systems_eur_bn", "installed_base_eur_bn", "total_eur_bn"],
          [[y, f"{enduse[y]['logic_systems'] / 1000:.1f}", f"{enduse[y]['memory_systems'] / 1000:.1f}", f"{enduse[y]['installed_base_management'] / 1000:.1f}",
            f"{annual[y]['total_net_sales'] / 1000:.1f}"] for y in YEARS])
write_csv("chart_orders_and_sales.csv", ["fiscal_year", "net_bookings_eur_bn", "total_net_sales_eur_bn", "net_system_sales_eur_bn", "gross_margin_pct"],
          [[y, f"{annual[y]['net_bookings'] / 1000:.1f}", f"{annual[y]['total_net_sales'] / 1000:.1f}", f"{annual[y]['systems'] / 1000:.1f}", f1(annual[y]["gross_margin_pct"])] for y in YEARS])

# free cash flow in the table is the difference of the two rows above it as displayed (house rule), not the rounded unrounded figure
for y in YEARS:
    annual[y]["fcf_shown"] = int(n0(annual[y]["cash_from_operations"]).replace(",", "")) - int(n0(-annual[y]["capex_ppe_and_intangibles"]).replace(",", ""))
    assert abs(annual[y]["fcf_shown"] - annual[y]["free_cash_flow"]) <= 1, y
FIN = [("Net system sales", "systems", n0), ("Net service and field option sales", "service", n0), ("Total net sales", "total_net_sales", n0),
       ("Gross profit", "gross_profit", n0), ("Gross margin, %", "gross_margin_pct", f1), ("Research and development costs", "rd_costs", lambda x: n0(-x)),
       ("Income from operations", "income_from_operations", n0), ("Operating margin, %", "op_margin", f1), ("Net income", "net_income", n0),
       ("Basic earnings per share, €", "eps_basic", lambda x: f"{x:.2f}"), ("Lithography systems sold, units", "litho_units", n0),
       ("Net bookings", "net_bookings", n0), ("Net cash from operating activities", "cash_from_operations", n0),
       ("Purchases of property, plant, equipment and intangibles", "capex_ppe_and_intangibles", lambda x: n0(-x)), ("Free cash flow", "fcf_shown", n0)]
write_csv("financials_five_years.csv", ["item"] + [f"FY{y}" for y in YEARS], [[lab] + [fn(annual[y][k]).replace(",", "") for y in YEARS] for lab, k, fn in FIN])
def md_table(head, items):
    t = "| " + head + " | " + " | ".join(YEARS) + " |\n|---|" + "---:|" * 5 + "\n"
    return t + "\n".join("| " + lab + " | " + " | ".join(fn(annual[y][k]) for y in YEARS) + " |" for lab, k, fn in items)


eps = lambda x: f"{x:.2f}"
def group(title, items):
    return "| **" + title + "** | | | | | |\n" + "\n".join("| " + lab + " | " + " | ".join(fn(annual[y][k]) for y in YEARS) + " |" for lab, k, fn in items)


v["table_financials"] = ("| € million | " + " | ".join("FY" + y[2:] for y in YEARS) + " |\n|---|" + "---:|" * 5 + "\n" + "\n".join([
    group("Income (US GAAP)", [
        ("Machine sales", "systems", n0), ("Service and upgrades", "service", n0), ("Total net sales", "total_net_sales", n0),
        ("Gross margin, %", "gross_margin_pct", f1), ("R&D costs", "rd_costs", lambda x: n0(-x)),
        ("Operating income", "income_from_operations", n0), ("Operating margin, %", "op_margin", f1), ("Net income", "net_income", n0),
        ("Earnings per share, €", "eps_basic", eps)]),
    group("Machines and orders (ASML's measures)", [
        ("Lithography machines sold", "litho_units", n0), ("Net bookings", "net_bookings", n0)]),
    group("Cash", [
        ("Cash from operations", "cash_from_operations", n0), ("Capital spending", "capex_ppe_and_intangibles", lambda x: n0(-x)),
        ("Free cash flow", "fcf_shown", n0)])]))
tbl2 = "| Machines sold | ASML 2025 | Canon 2025 | Nikon to Mar 2026 | ASML share |\n|---|---:|---:|---:|---:|\n"
for t in TECH:
    tbl2 += f"| {t[0]} | {int(t[3])} | {int(t[4])} | {int(t[5])} | {100 * t[3] / (t[3] + t[4] + t[5]):.0f}% |\n"
tbl2 += f"| All | {int(tot_asml)} | {int(tot_canon)} | {int(tot_nikon)} | {100 * tot_asml / (tot_asml + tot_canon + tot_nikon):.0f}% |"
v["table_units"] = tbl2

# ------------------------------------------------------------------ v6: every quarter by place (machine sales, ship-to location)
# Whole percentages read from the pie charts in ASML's quarterly investor presentations (raw_asml_quarterly_regions.csv).
# This is a second basis: machines only, by ship-to location. The half-year figures above are total net sales
# (machines plus service and upgrades) by the location of the customer's factory.
qreg = {}
for r in rows("raw_asml_quarterly_regions.csv"):
    qreg.setdefault(r["quarter"], {}).setdefault(r["group"], {})[r["item"]] = float(r["value"])
QR = sorted(qreg)
assert QR == ["2024Q1", "2024Q2", "2024Q3", "2024Q4", "2025Q1", "2025Q2", "2025Q3", "2025Q4", "2026Q1", "2026Q2"]
THREE = ("Taiwan", "South Korea", "China")
QP = {}
for qk in QR:
    g = qreg[qk]
    assert sum(g["region"].values()) == 100 and g["end_use"]["Logic"] + g["end_use"]["Memory"] == 100, qk
    assert sum(g["units"].values()) == quarterly[qk]["litho_units"], qk        # the unit bars on the same slide add to the statements' count
    sysq = quarterly[qk]["net_system_sales"]
    sh = {r: g["region"].get(r, 0.0) for r in ("Taiwan", "South Korea", "China", "USA", "Japan", "Rest of Asia", "EMEA")}
    QP[qk] = {"sys": sysq, "share": sh, "rest_share": 100 - sum(sh[r] for r in THREE), "memory": g["end_use"]["Memory"],
              "eur": {r: sh[r] * sysq / 100 for r in sh}}
    QP[qk]["eur"]["rest"] = QP[qk]["rest_share"] * sysq / 100
    QP[qk]["eur"]["memory"] = QP[qk]["memory"] * sysq / 100
# quarters weighted by machine sales must reproduce the full-year shares on the yearly slides (both rounded: within about a point)
BD_NAME = {"Taiwan": "Taiwan", "South Korea": "South Korea", "China": "China", "USA": "USA", "Japan": "Japan", "Rest of Asia": "Rest of Asia", "EMEA": "EMEA"}
for y in ("2024", "2025"):
    ys = sum(QP[f"{y}Q{i}"]["sys"] for i in (1, 2, 3, 4))
    assert abs(ys - annual[y]["systems"]) < 1.5
    for r, nm in BD_NAME.items():
        got = 100 * sum(QP[f"{y}Q{i}"]["eur"][r] for i in (1, 2, 3, 4)) / ys
        assert abs(got - bd[y]["region"][nm]) <= 1.05, (y, r, got, bd[y]["region"][nm])
    mem = 100 * sum(QP[f"{y}Q{i}"]["eur"]["memory"] for i in (1, 2, 3, 4)) / ys
    assert abs(mem - bd[y]["end_use"]["Memory"]) <= 1.05, (y, mem)
QLAB = lambda qk: f"Q{qk[-1]} {qk[:4]}"
write_csv("chart_quarterly_places.csv", ["quarter", "label", "short", "taiwan_pct", "south_korea_pct", "china_pct", "everywhere_else_pct", "memory_chips_pct", "net_system_sales_eur_m"],
          [[qk.replace("Q", "-Q"), QLAB(qk), f"Q{qk[-1]} {qk[2:4]}", int(QP[qk]["share"]["Taiwan"]), int(QP[qk]["share"]["South Korea"]), int(QP[qk]["share"]["China"]),
            int(QP[qk]["rest_share"]), int(QP[qk]["memory"]), f"{QP[qk]['sys']:.1f}"] for qk in QR])
for qk in QR:
    k = qk.lower()
    for r, nm in (("Taiwan", "taiwan"), ("South Korea", "korea"), ("China", "china")):
        v[f"q_{nm}_{k}"] = f"{QP[qk]['share'][r]:.0f}"
    v[f"q_rest_{k}"] = f"{QP[qk]['rest_share']:.0f}"
    v[f"q_rest_bn_{k}"] = f1(QP[qk]["eur"]["rest"] / 1000)
tq = "| Quarter | Taiwan | S. Korea | China | Elsewhere |\n|---|---:|---:|---:|---:|\n"
tq += "\n".join(f"| {QLAB(qk)} | {QP[qk]['share']['Taiwan']:.0f}% | {QP[qk]['share']['South Korea']:.0f}% | {QP[qk]['share']['China']:.0f}% | {QP[qk]['rest_share']:.0f}% |" for qk in QR)
v["table_quarters"] = tq
# which place led in each quarter, and how often the lead changed
lead = [max(THREE, key=lambda r: QP[qk]["share"][r]) for qk in QR]
v["q_lead_changes"] = str(sum(1 for a_, b_ in zip(lead, lead[1:]) if a_ != b_))
v["q_lead_changes_word"] = ["no", "one", "two", "three", "four", "five", "six"][int(v["q_lead_changes"])]
assert lead[:3] == ["China"] * 3 and lead[-2:] == ["South Korea"] * 2 and lead[5] == "Taiwan"
v["q_china_first3_lo"] = f"{min(QP[qk]['share']['China'] for qk in QR[:3]):.0f}"
v["q_china_first3_hi"] = f"{max(QP[qk]['share']['China'] for qk in QR[:3]):.0f}"
v["q_china_last"] = f"{QP[QR[-1]]['share']['China']:.0f}"
v["q_korea_26_lo"] = f"{min(QP[qk]['share']['South Korea'] for qk in QR[-2:]):.0f}"
v["q_korea_26_hi"] = f"{max(QP[qk]['share']['South Korea'] for qk in QR[-2:]):.0f}"
v["q_korea_min"] = f"{min(QP[qk]['share']['South Korea'] for qk in QR):.0f}"
v["q_taiwan_min"], v["q_taiwan_max"] = f"{min(QP[qk]['share']['Taiwan'] for qk in QR):.0f}", f"{max(QP[qk]['share']['Taiwan'] for qk in QR):.0f}"
# everywhere else, quarter by quarter: fourth quarters against the others
q4s = [qk for qk in QR if qk.endswith("Q4")]
others = [qk for qk in QR if not qk.endswith("Q4")]
v["q_rest_q4_24"], v["q_rest_q4_25"] = (f"{QP[qk]['rest_share']:.0f}" for qk in q4s)
v["q_rest_other_lo"], v["q_rest_other_hi"] = f"{min(QP[qk]['rest_share'] for qk in others):.0f}", f"{max(QP[qk]['rest_share'] for qk in others):.0f}"
assert min(QP[qk]["rest_share"] for qk in q4s) > max(QP[qk]["rest_share"] for qk in others)      # both fourth quarters are above every other quarter
v["q_rest_q4_24_bn"], v["q_rest_q4_25_bn"] = (f1(QP[qk]["eur"]["rest"] / 1000) for qk in q4s)
for qk in q4s:   # what the fourth-quarter lumps were: the United States and Japan
    yy = qk[2:4]
    v[f"q_us_q4_{yy}"], v[f"q_japan_q4_{yy}"] = f"{QP[qk]['share']['USA']:.0f}", f"{QP[qk]['share']['Japan']:.0f}"
    assert QP[qk]["share"]["USA"] + QP[qk]["share"]["Japan"] >= QP[qk]["rest_share"] - 2
# the same split by half-year, to set beside the half-year figures for total net sales
def half_b(y, h):
    ks = [f"{y}Q1", f"{y}Q2"] if h == 1 else [f"{y}Q3", f"{y}Q4"]
    out = {r: sum(QP[k]["eur"][r] for k in ks) for r in ("Taiwan", "South Korea", "China", "rest", "memory")}
    out["sys"] = sum(QP[k]["sys"] for k in ks)
    return out
HB = {f"H{h} {y}": half_b(y, h) for y in ("2024", "2025") for h in (1, 2)}
HB["H1 2026"] = half_b("2026", 1)
for h, b in HB.items():
    k = h.replace(" ", "_").lower()
    v[f"b_rest_share_{k}"] = f"{100 * b['rest'] / b['sys']:.0f}"
    v[f"b_rest_bn_{k}"] = f1(b["rest"] / 1000)
    v[f"b_sys_bn_{k}"] = f1(b["sys"] / 1000)
    for r, nm in (("Taiwan", "taiwan"), ("South Korea", "korea"), ("China", "china")):
        v[f"b_{nm}_share_{k}"] = f"{100 * b[r] / b['sys']:.0f}"
        v[f"b_{nm}_bn_{k}"] = f1(b[r] / 1000)
for y in ("2023", "2024", "2025"):
    v[f"b_rest_share_fy{y[2:]}"] = f"{100 - sum(bd[y]['region'][r] for r in THREE):.0f}"
# the whole record of "everywhere else" on both bases
a_share = lambda h: (f1(100 * HY[h]["rest"] / HY[h]["total"]) + "%") if h.startswith("H1") else ("about " + f"{100 * HY[h]['rest'] / HY[h]['total']:.0f}%")
rec = [("First half 2023", f1(100 * HY["H1 2023"]["rest"] / HY["H1 2023"]["total"]) + "%", "not found"),
       ("Full year 2023", "not published", v["b_rest_share_fy23"] + "%"),
       ("First half 2024", a_share("H1 2024"), v["b_rest_share_h1_2024"] + "%"),
       ("Second half 2024", a_share("H2 2024"), v["b_rest_share_h2_2024"] + "%"),
       ("Full year 2024", v["rest_share_24"] + "%", v["b_rest_share_fy24"] + "%"),
       ("First half 2025", a_share("H1 2025"), v["b_rest_share_h1_2025"] + "%"),
       ("Second half 2025", a_share("H2 2025"), v["b_rest_share_h2_2025"] + "%"),
       ("Full year 2025", v["rest_share_25"] + "%", v["b_rest_share_fy25"] + "%"),
       ("First half 2026", a_share("H1 2026"), v["b_rest_share_h1_2026"] + "%")]
v["table_rest_record"] = ("| Share taken outside the three | Of all sales | Of machine sales |\n|---|---:|---:|\n"
                          + "\n".join(f"| {a_} | {b_} | {c_} |" for a_, b_, c_ in rec))
write_csv("chart_everywhere_else_record.csv", ["period", "share_of_total_net_sales_by_customer_factory", "share_of_machine_sales_by_ship_to"],
          [[a_, b_, c_] for a_, b_, c_ in rec])
# first-half record: the highest share so far is the hurdle for the dated test
h1_shares = {h: 100 * HY[h]["rest"] / HY[h]["total"] for h in ("H1 2023", "H1 2024", "H1 2025", "H1 2026")}
h1_max = max(h1_shares, key=h1_shares.get)
v["test_h1_hurdle"] = f1(h1_shares[h1_max])
v["test_h1_hurdle_half"] = "first half of " + h1_max[-4:]
assert h1_max == "H1 2024" and v["test_h1_hurdle"] == v["h_rest_share_24"]
assert h1_shares["H1 2026"] == min(h1_shares.values())
v["h1_rest_lo_23_25"] = f1(min(h1_shares[h] for h in ("H1 2023", "H1 2024", "H1 2025")))
v["h1_rest_hi_23_25"] = f1(max(h1_shares[h] for h in ("H1 2023", "H1 2024", "H1 2025")))
# stress tests of the dated test against mechanical outcomes, from the first half of 2026
g26 = HY["H1 2026"]
v["stress_china_zero"] = f1(100 * g26["rest"] / (g26["total"] - g26["china"]))          # China falls to nothing, everyone else unchanged
assert float(v["stress_china_zero"]) > float(v["test_h1_hurdle"])
# how much "everywhere else" would have to grow, with the three unchanged, to pass the hurdle
need_rest = float(v["test_h1_hurdle"]) / (100 - float(v["test_h1_hurdle"])) * three("H1 2026")
v["stress_rest_needed_bn"] = f1(need_rest / 1000)
v["stress_rest_needed_growth"] = f"{pct(need_rest, g26['rest']):.0f}"
# China's fall that would trip the test alone
china_fall_needed = g26["total"] - g26["rest"] / (float(v["test_h1_hurdle"]) / 100)      # with everything else unchanged
v["stress_china_trip_bn"] = f1(china_fall_needed / 1000)
v["h_china_bn_2026"] = f1(g26["china"] / 1000)
assert china_fall_needed < g26["china"] and float(v["stress_china_trip_bn"]) < float(v["h_china_bn_2026"])
# if the three grow by a fifth, what everywhere else must do
need_rest20 = float(v["test_h1_hurdle"]) / (100 - float(v["test_h1_hurdle"])) * three("H1 2026") * 1.2
v["stress_rest_needed_growth_20"] = f"{pct(need_rest20, g26['rest']):.0f}"
# the first, weaker reading: FY2026 against FY2025's share, in euros at guided sales
hur_lo, hur_hi = restfy["2025"] / 100 * g_lo, restfy["2025"] / 100 * g_hi
v["test_fy_hurdle_lo_bn"], v["test_fy_hurdle_hi_bn"] = f1(hur_lo), f1(hur_hi)
v["test_h2_hurdle_lo_bn"], v["test_h2_hurdle_hi_bn"] = f1(hur_lo - g26["rest"] / 1000), f1(hur_hi - g26["rest"] / 1000)
v["p_rest_bn_h2_2024_"], v["p_rest_bn_h2_2025_"] = bn(HY["H2 2024"]["rest"]), bn(HY["H2 2025"]["rest"])
# first halves in the lead chart's own numbers
v["three_h23_bn"], v["three_h26_bn"] = bn(three("H1 2023")), bn(three("H1 2026"))
v["rest_h23_bn"], v["rest_h26_bn"] = bn(HY["H1 2023"]["rest"]), bn(HY["H1 2026"]["rest"])
v["total_h23_bn"], v["total_h26_bn"] = bn(HY["H1 2023"]["total"]), bn(HY["H1 2026"]["total"])
v["three_rise_h23_26_bn"] = f1(float(v["three_h26_bn"]) - float(v["three_h23_bn"]))
v["rest_rise_h23_26_bn"] = f1(float(v["rest_h26_bn"]) - float(v["rest_h23_bn"]))
for h in ("H1 2023", "H1 2024", "H1 2025", "H1 2026"):
    k = h[-4:]
    v[f"h_rest_m_{k}"] = n0(HY[h]["rest"])
    v[f"h_three_m_{k}"] = n0(three(h))
    for nm in ("taiwan", "korea", "china"):
        v[f"h_{nm}_m_{k}"] = n0(HY[h][nm])
    v[f"h_total_m_{k}"] = n0(HY[h]["total"])
# each place's change between the first halves of 2023 and 2026 (exact)
for nm in ("taiwan", "korea", "china", "rest", "total"):
    d_ = HY["H1 2026"][nm] - HY["H1 2023"][nm]
    v[f"h_d23_26_{nm}"] = ("-" if d_ < 0 else "") + n0(abs(d_))
v["h_korea_share_of_rise_23_26"] = f"{100 * (HY['H1 2026']['korea'] - HY['H1 2023']['korea']) / (HY['H1 2026']['total'] - HY['H1 2023']['total']):.0f}"
# what is inside "everywhere else" in the first half of 2026
g26r = hreg["2026H1"]
v["h_us_m_2026"], v["h_japan_m_2026"], v["h_emea_m_2026"], v["h_singapore_m_2026"] = n0(g26r["United States"]), n0(g26r["Japan"]), n0(g26r["EMEA"]), n0(g26r["Singapore"])
v["h_us_m_2023"], v["h_us_m_2025"] = n0(hreg["2023H1"]["United States"]), n0(hreg["2025H1"]["United States"])
assert abs(g26r["United States"] + g26r["Japan"] + g26r["EMEA"] + g26r["Singapore"] + g26r["Rest of Asia"] - g26["rest"]) < 0.25
v["h_us_share_2023"], v["h_us_share_2026"] = f1(100 * hreg["2023H1"]["United States"] / hreg["2023H1"]["Total"]), f1(100 * g26r["United States"] / g26r["Total"])
# machines and service by place in first halves: total net sales (customer's factory) less machine sales (ship-to).
# The difference is service and upgrades only if the two attributions name the same places; ASML publishes no such split.
IMP = {}
for y in ("2024", "2025", "2026"):
    a_, b_ = HY[f"H1 {y}"], HB[f"H1 {y}"]
    serv_total = a_["total"] - b_["sys"]
    assert abs(serv_total - (quarterly[f"{y}Q1"]["net_service_sales"] + quarterly[f"{y}Q2"]["net_service_sales"])) < 0.5
    IMP[y] = {"taiwan": a_["taiwan"] - b_["Taiwan"], "korea": a_["korea"] - b_["South Korea"], "china": a_["china"] - b_["China"], "rest": a_["rest"] - b_["rest"], "total": serv_total}
    assert all(x > 0 for x in IMP[y].values())
    for nm in ("taiwan", "korea", "china", "rest"):
        v[f"imp_service_{nm}_bn_{y}"] = f1(IMP[y][nm] / 1000)
        v[f"imp_service_{nm}_share_{y}"] = f"{100 * IMP[y][nm] / serv_total:.0f}"
    v[f"imp_service_total_bn_{y}"] = f1(serv_total / 1000)
    v[f"imp_machines_rest_bn_{y}"] = f1(b_["rest"] / 1000)
    v[f"imp_total_rest_bn_{y}"] = f1(a_["rest"] / 1000)
ti = "| First half, € billion | 2024 | 2025 | 2026 |\n|---|---:|---:|---:|\n"
ti += "| All sales outside the three | " + " | ".join(v[f"imp_total_rest_bn_{y}"] for y in ("2024", "2025", "2026")) + " |\n"
ti += "| Machines (ship-to), approx. | " + " | ".join(v[f"imp_machines_rest_bn_{y}"] for y in ("2024", "2025", "2026")) + " |\n"
ti += "| Difference: service and upgrades, approx. | " + " | ".join(v[f"imp_service_rest_bn_{y}"] for y in ("2024", "2025", "2026")) + " |\n"
ti += "| Difference as a share of all service and upgrades | " + " | ".join(v[f"imp_service_rest_share_{y}"] + "%" for y in ("2024", "2025", "2026")) + " |"
v["table_rest_split"] = ti
# the difference must be recomputable from the billions shown
for y in ("2024", "2025", "2026"):
    assert abs(float(v[f"imp_total_rest_bn_{y}"]) - float(v[f"imp_machines_rest_bn_{y}"]) - float(v[f"imp_service_rest_bn_{y}"])) < 0.051, y
# worst case from the rounding of three quarterly shares (each to half a point) in each of two quarters
v["imp_round_err_bn"] = f1(1.5 / 100 * HB["H1 2026"]["sys"] / 1000)
# even at the worst rounding in both halves, machine sales outside the three did not rise between the first halves of 2025 and 2026
assert HB["H1 2026"]["rest"] + 1.5 / 100 * HB["H1 2026"]["sys"] < HB["H1 2025"]["rest"] - 1.5 / 100 * HB["H1 2025"]["sys"]
# does South Korea's share move with memory's share? ten quarters, whole percentages
def corr(xs, ys):
    n_ = len(xs); mx, my = sum(xs) / n_, sum(ys) / n_
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    return sxy / (sum((x - mx) ** 2 for x in xs) * sum((y - my) ** 2 for y in ys)) ** 0.5
ko_s, me_s = [QP[k]["share"]["South Korea"] for k in QR], [QP[k]["memory"] for k in QR]
tw_s, cn_s = [QP[k]["share"]["Taiwan"] for k in QR], [QP[k]["share"]["China"] for k in QR]
v["corr_korea_memory"] = f"{corr(ko_s, me_s):.2f}"
v["corr_taiwan_memory"] = f"{corr(tw_s, me_s):.2f}"
v["corr_china_memory"] = f"{corr(cn_s, me_s):.2f}"
v["q_n"] = str(len(QR))
v["q_memory_26_lo"], v["q_memory_26_hi"] = f"{min(me_s[-2:]):.0f}", f"{max(me_s[-2:]):.0f}"
v["q_memory_max_before_26"] = f"{max(me_s[:-2]):.0f}"
# first half of 2026 against the first half of 2025, by class of machine (interim report 2026): where the units and the money were
hm = lambda h, item: hmix[(h, "technology", item)]
v["h_krf_units_25"], v["h_krf_units_26"] = str(hm("2025H1", "KrF")[0]), str(hm("2026H1", "KrF")[0])
v["h_krf_rise_26"] = n0(hm("2026H1", "KrF")[1] - hm("2025H1", "KrF")[1])
v["h_euv_units_rise_26"] = str(int(v["h_euv_units_26"]) - int(v["h_euv_units_25"]))
v["h_units_25"], v["h_units_26"] = (str(int(quarterly[f"{y}Q1"]["litho_units"] + quarterly[f"{y}Q2"]["litho_units"])) for y in ("2025", "2026"))
v["h_units_rise_26"] = str(int(v["h_units_26"]) - int(v["h_units_25"]))
v["h_krf_units_rise_26"] = str(hm("2026H1", "KrF")[0] - hm("2025H1", "KrF")[0])
v["h_arfi_fall_bn_26"] = f1((hm("2025H1", "ArF immersion")[1] - hm("2026H1", "ArF immersion")[1]) / 1000)
# stated capacity against machines sold
v["h_nxe_share_of_capacity"] = f"{100 * hm('2026H1', 'NXE')[0] / o('capacity_2026_low_na_euv'):.0f}"
# contract liabilities, both parts over the same period (31 December 2025 to 28 June 2026)
v["cl_non_dec25"], v["cl_non_jun26"] = n0(quarterly["2025Q4"]["contract_liabilities_noncurrent"]), n0(quarterly["2026Q2"]["contract_liabilities_noncurrent"])
v["cl_total_dec25"] = n0(quarterly["2025Q4"]["contract_liabilities_noncurrent"] + o("contract_liabilities_current", "31 December 2025"))
v["cl_total_jun26"] = n0(quarterly["2026Q2"]["contract_liabilities_noncurrent"] + o("contract_liabilities_current", "28 June 2026"))
v["cl_total_dec25_bn"] = f1((quarterly["2025Q4"]["contract_liabilities_noncurrent"] + o("contract_liabilities_current", "31 December 2025")) / 1000)
v["cl_total_jun26_bn"] = f1((quarterly["2026Q2"]["contract_liabilities_noncurrent"] + o("contract_liabilities_current", "28 June 2026")) / 1000)
# customers both ways, FY2023 to FY2025
v["top1_sales_bn_23"], v["top1_sales_bn_24"], v["top1_sales_bn_25"] = f1(t23 / 1000), f1(t24 / 1000), f1(t25 / 1000)
v["second_sales_bn_24"], v["second_sales_bn_25"] = f1(second_24 / 1000), f1(second_25 / 1000)

# first halves by place, exact, as a table (interim reports)
FH = ["H1 2023", "H1 2024", "H1 2025", "H1 2026"]
tf = "| First half, € million | 2023 | 2024 | 2025 | 2026 |\n|---|---:|---:|---:|---:|\n"
hu = lambda x: f"{int(x + 0.5):,}"                 # round half up, as a reader would (Python's own rounding goes to even)
tf = "| First half, €m | 2023 | 2024 | 2025 | 2026 |\n|---|---:|---:|---:|---:|\n"
for lab, key in (("Taiwan", "taiwan"), ("South Korea", "korea"), ("China", "china")):
    tf += f"| {lab} | " + " | ".join(hu(HY[h][key]) for h in FH) + " |\n"
tf += "| Elsewhere | " + " | ".join(hu(HY[h]["rest"]) for h in FH) + " |\n"
tf += "| Total | " + " | ".join(hu(HY[h]["total"]) for h in FH) + " |\n"
tf += "| **Elsewhere, % of all sales** | " + " | ".join("**" + f1(100 * HY[h]["rest"] / HY[h]["total"]) + "**" for h in FH) + " |"
v["table_first_halves"] = tf
for h in FH:      # rows are rounded separately: they must add to the printed total within 1
    assert abs(sum(int(HY[h][k] + 0.5) for k in ("taiwan", "korea", "china", "rest")) - int(HY[h]["total"] + 0.5)) <= 1, h
# words in the text that depend on the data
assert all(20 <= float(v[f"imp_service_rest_share_{y}"]) <= 28 for y in ("2024", "2025", "2026"))                  # "about a quarter of all service each time"
assert 30 <= float(v["h_china_h2_share_24"]) <= 36 and 30 <= float(v["h_china_h2_share_25"]) <= 36          # "about a third" in each second half
mem_h26 = hmix[("2026H1", "end_use", "Memory")][1] / hmix[("2026H1", "end_use", "Total")][1]
assert 0.49 < mem_h26 < 0.51                                                                             # "memory took half of machine sales"
assert h1_shares["H1 2025"] < h1_shares["H1 2024"] and h1_shares["H1 2026"] < h1_shares["H1 2025"]          # each year-end was followed by a lower first half
assert lead[5] == "Taiwan" and lead[6] == "China"                                                         # Taiwan led in Q2 2025 only
assert float(v["b_rest_share_fy25"]) > float(v["b_rest_share_fy23"])                                      # "rose" from FY2023 to FY2025
assert all(h1_shares["H1 2026"] < h1_shares[h] for h in ("H1 2023", "H1 2024"))                             # a smaller share than it began with, from either base
assert min(float(v[f"imp_service_rest_share_{y}"]) for y in ("2024", "2025", "2026")) > max(float(v[f"b_rest_share_h1_{y}"]) for y in ("2024", "2025", "2026"))  # service spread wider than machines
# changes between the first halves of 2023 and 2026 in billions (must add up as displayed)
dd = {nm: (HY["H1 2026"][nm] - HY["H1 2023"][nm]) / 1000 for nm in ("taiwan", "korea", "china", "rest", "total")}
for nm in dd:
    v[f"h_d23_26_{nm}_bn"] = f1(abs(dd[nm]))
assert dd["taiwan"] < 0 and abs(round(dd["korea"], 1) + round(dd["china"], 1) + round(dd["rest"], 1) + round(dd["taiwan"], 1) - round(dd["total"], 1)) < 1e-9
# from the first half of 2024 (Taiwan's low) to the first half of 2026
d2 = {nm: (HY["H1 2026"][nm] - HY["H1 2024"][nm]) / 1000 for nm in ("taiwan", "korea", "china", "rest", "total")}
for nm in d2:
    v[f"h_d24_26_{nm}_bn"] = f1(abs(d2[nm]))
assert d2["china"] < 0 and min(d2["taiwan"], d2["korea"], d2["rest"]) > 0
assert abs(round(d2["korea"], 1) + round(d2["taiwan"], 1) + round(d2["rest"], 1) + round(d2["china"], 1) - round(d2["total"], 1)) < 0.11
v["h_d24_26_sum_ok"] = "yes" if abs(round(d2["korea"], 1) + round(d2["taiwan"], 1) + round(d2["rest"], 1) + round(d2["china"], 1) - round(d2["total"], 1)) < 1e-9 else "no"
# the half-year in which the handover failed, in billions
v["h_fall_tk_24_bn"] = f1((HY["H1 2023"]["taiwan"] + HY["H1 2023"]["korea"] - HY["H1 2024"]["taiwan"] - HY["H1 2024"]["korea"]) / 1000)
v["h_rise_china_24_bn"] = f1((HY["H1 2024"]["china"] - HY["H1 2023"]["china"]) / 1000)
v["h_fall_total_24_bn"] = f1((HY["H1 2023"]["total"] - HY["H1 2024"]["total"]) / 1000)
# China in the first half of 2026
v["h_china_share_2026"] = f1(100 * g26["china"] / g26["total"])
v["h_china_share_2025"] = f1(100 * HY["H1 2025"]["china"] / HY["H1 2025"]["total"])
v["h_china_fall_26_pct"] = f"{-pct(g26['china'], HY['H1 2025']['china']):.0f}"
v["h_korea_share_2026"] = f1(100 * g26["korea"] / g26["total"])
v["h_taiwan_share_2026"] = f1(100 * g26["taiwan"] / g26["total"])
# quarterly machine sales in euros: the range of the total and of each place over the ten quarters
qe = lambda r: [QP[k]["eur"][r] / 1000 for k in QR]
v["q_sys_min_bn"], v["q_sys_max_bn"] = f1(min(QP[k]["sys"] for k in QR) / 1000), f1(max(QP[k]["sys"] for k in QR) / 1000)
for r, nm in (("Taiwan", "taiwan"), ("South Korea", "korea"), ("China", "china")):
    v[f"q_{nm}_min_bn"], v[f"q_{nm}_max_bn"] = f1(min(qe(r))), f1(max(qe(r)))
ratio = lambda xs: max(xs) / min(xs)
v["q_sys_ratio"] = f1(ratio([QP[k]["sys"] for k in QR]))
for r, nm in (("Taiwan", "taiwan"), ("South Korea", "korea"), ("China", "china")):
    v[f"q_{nm}_ratio"] = f1(ratio(qe(r)))
    assert ratio(qe(r)) > 1.5 * ratio([QP[k]["sys"] for k in QR])
v["q_first"], v["q_last"] = "first quarter of 2024", "second quarter of 2026"
v["q_taiwan_2025q2"], v["q_taiwan_2025q3"] = f"{QP['2025Q2']['share']['Taiwan']:.0f}", f"{QP['2025Q3']['share']['Taiwan']:.0f}"
# cash at the end of the third quarter of 2026
v["cash_q3_26"] = n0(quarterly["2026Q3"]["cash_and_equivalents"] + quarterly["2026Q3"]["short_term_investments"])
# lead chart file: add the share column check
assert v["p_rest_bn_h1_2023"] == v["rest_h23_bn"] and v["p_three_bn_h1_2026"] == v["three_h26_bn"]
# units table with "not reported" where a maker's table has no such class
NR = "n/r"
tbl3 = "| Machines sold | ASML 2025 | Canon 2025 | Nikon to Mar 2026 | ASML share |\n|---|---:|---:|---:|---:|\n"
for t in TECH:
    canon_cell = NR if t[0] in ("EUV", "ArF immersion", "ArF dry") else str(int(t[4]))
    nikon_cell = NR if t[0] == "EUV" else str(int(t[5]))
    tbl3 += f"| {t[0]} | {int(t[3])} | {canon_cell} | {nikon_cell} | {100 * t[3] / (t[3] + t[4] + t[5]):.0f}% |\n"
tbl3 += f"| All | {int(tot_asml)} | {int(tot_canon)} | {int(tot_nikon)} | {100 * tot_asml / (tot_asml + tot_canon + tot_nikon):.0f}% |"
v["table_units"] = tbl3
write_csv("chart_classes_2025.csv", ["class", "label", "short", "share_of_asml_system_sales_pct", "asml_units", "canon_and_nikon_units"],
          [[t[0], f"{t[0]}|rivals: {int(t[4] + t[5])} sold", f"{SHORT2[t[1]]}|rivals {int(t[4] + t[5])}", int(bd["2025"]["technology"][t[1]]), int(t[3]), int(t[4] + t[5])] for t in TECH])

# growth to the first half of 2026 from each earlier first half: everywhere else's part, in billions as displayed
for base in ("2023", "2024", "2025"):
    dr = (HY["H1 2026"]["rest"] - HY[f"H1 {base}"]["rest"]) / 1000
    dt = (HY["H1 2026"]["total"] - HY[f"H1 {base}"]["total"]) / 1000
    v[f"g_rest_from_{base}_bn"], v[f"g_total_from_{base}_bn"] = f1(dr), f1(dt)
    v[f"g_rest_share_from_{base}"] = f"{100 * dr / dt:.0f}"
    assert 0 < dr and 100 * dr / dt < 12          # little of the growth from any base
assert v["g_rest_from_2023_bn"] == v["h_d23_26_rest_bn"] and v["g_total_from_2023_bn"] == v["h_d23_26_total_bn"]
# the other side: full years of machine sales by ship-to (whole-percentage shares, so approximate)
rest_m = {y: (100 - sum(bd[y]["region"][r] for r in THREE)) / 100 * annual[y]["systems"] for y in ("2023", "2024", "2025")}
v["b_rest_fy_rise_23_25_bn"] = f1((rest_m["2025"] - rest_m["2023"]) / 1000)
v["b_sys_rise_23_25_bn"] = f1((annual["2025"]["systems"] - annual["2023"]["systems"]) / 1000)
assert v["b_sys_rise_23_25_bn"] == v["systems_rise_23_25_bn"]
for y in ("2023", "2024", "2025"):
    v[f"b_us_japan_share_fy{y[2:]}"] = f"{bd[y]['region']['USA'] + bd[y]['region']['Japan']:.0f}"
v["h_us_m_2023_1"], v["h_us_m_2026_1"] = f"{hreg['2023H1']['United States']:,.1f}", f"{hreg['2026H1']['United States']:,.1f}"

# "so far they have not fallen together": in no quarter did machine sales to all three places fall on the quarter before,
# and in no first half did all sales to all three fall on the year before
for a_, b_ in zip(QR, QR[1:]):
    assert not all(QP[b_]["eur"][r] < QP[a_]["eur"][r] for r in THREE), b_
for a_, b_ in zip(FH, FH[1:]):
    assert not all(HY[b_][k] < HY[a_][k] for k in ("taiwan", "korea", "china")), b_

# ------------------------------------------------------------------ v7: largest destination among ALL places, twelve-month shares, EUV by quarter
ALLREG = ("Taiwan", "South Korea", "China", "USA", "Japan", "Rest of Asia", "EMEA")
lead_all = [max(ALLREG, key=lambda r: QP[qk]["share"][r]) for qk in QR]
for qk in QR:   # no ties for the lead in any quarter
    top = sorted((QP[qk]["share"][r] for r in ALLREG), reverse=True)
    assert top[0] > top[1], qk
changes_all = sum(1 for a_, b_ in zip(lead_all, lead_all[1:]) if a_ != b_)
WORDS = ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
v["q_lead_changes_all"] = str(changes_all)
v["q_lead_changes_all_word"] = WORDS[changes_all]
assert lead_all[3] == "USA" and lead_all.count("USA") == 1          # the United States was the largest destination once, in Q4 2024
v["q_us_2024q4"], v["q_china_2024q4_"] = f"{QP['2024Q4']['share']['USA']:.0f}", f"{QP['2024Q4']['share']['China']:.0f}"
v["q_lead_changes_three_word"] = WORDS[int(v["q_lead_changes"])]
# quarter-to-quarter comparisons available
v["q_changes_n_word"] = WORDS[len(QR) - 1]
v["q1_24_sys_fall_pct"] = f"{-pct(quarterly['2024Q1']['net_system_sales'], quarterly['2023Q4']['net_system_sales']):.0f}"
# rolling four-quarter share of machine sales outside the three (whole-percentage quarterly shares weighted by euros)
ROLL = {}
for i in range(3, len(QR)):
    ks = QR[i - 3:i + 1]
    tot_ = sum(QP[k]["sys"] for k in ks)
    ROLL[QR[i]] = {"share": 100 * sum(QP[k]["eur"]["rest"] for k in ks) / tot_, "rest": sum(QP[k]["eur"]["rest"] for k in ks), "sys": tot_}
# the first row is FY2023: the full-year share from ASML's yearly slide (no quarterly split was found for 2023)
write_csv("chart_elsewhere_share.csv", ["quarter", "label", "elsewhere_pct_of_machine_sales_in_the_quarter", "elsewhere_pct_of_machine_sales_last_four_quarters", "basis_of_four_quarter_figure"],
          [["2023-Q4", "FY 23", "", f"{100 - sum(bd['2023']['region'][r] for r in THREE):.0f}", "full-year share printed on ASML's yearly slide"]]
          + [[qk.replace("Q", "-Q"), QLAB(qk), int(QP[qk]["rest_share"]), (f"{ROLL[qk]['share']:.2f}" if qk in ROLL else ""),
              ("quarterly shares weighted by net system sales" if qk in ROLL else "")] for qk in QR])
for qk, r_ in ROLL.items():
    v[f"roll_rest_{qk.lower()}"] = f"{r_['share']:.0f}"
    v[f"roll_rest_bn_{qk.lower()}"] = f1(r_["rest"] / 1000)
    v[f"roll_sys_bn_{qk.lower()}"] = f1(r_["sys"] / 1000)
    assert abs(r_["share"] - round(r_["share"]) ) < 0.45 or qk not in ("2024Q4", "2025Q2", "2025Q4", "2026Q2"), (qk, r_["share"])   # the quoted ones are not on a rounding edge
v["roll_first"], v["roll_last"] = v["roll_rest_2024q4"], v["roll_rest_2026q2"]
assert v["roll_last"] == v["b_rest_share_fy23"]                       # "back where it was in FY2023", in whole percentages
assert v["roll_rest_2025q4"] == v["b_rest_share_fy25"]                 # the quarters reproduce the printed full-year share for FY2025
v["roll_peak_bn"], v["roll_peak_q"] = f1(max(r_["rest"] for r_ in ROLL.values()) / 1000), max(ROLL, key=lambda k: ROLL[k]["rest"])
assert v["roll_peak_q"] == "2025Q2"
# all sales (customer's factory) over twelve months: full years from printed shares; years to June = full year less first half plus next first half
rest_fy_eur = {y: restfy[y] / 100 * annual[y]["total_net_sales"] for y in ("2024", "2025")}
ttm = {}
ttm["Jun 2025"] = (rest_fy_eur["2024"] - HY["H1 2024"]["rest"] + HY["H1 2025"]["rest"], annual["2024"]["total_net_sales"] - HY["H1 2024"]["total"] + HY["H1 2025"]["total"])
ttm["Jun 2026"] = (rest_fy_eur["2025"] - HY["H1 2025"]["rest"] + HY["H1 2026"]["rest"], annual["2025"]["total_net_sales"] - HY["H1 2025"]["total"] + HY["H1 2026"]["total"])
v["ttm_rest_share_jun25"], v["ttm_rest_share_jun26"] = f1(100 * ttm["Jun 2025"][0] / ttm["Jun 2025"][1]), f1(100 * ttm["Jun 2026"][0] / ttm["Jun 2026"][1])
v["ttm_rest_bn_jun25"], v["ttm_rest_bn_jun26"] = f1(ttm["Jun 2025"][0] / 1000), f1(ttm["Jun 2026"][0] / 1000)
rec12 = [("December 2023", "not in the reports used", v["b_rest_share_fy23"] + "%"),
         ("December 2024", v["rest_share_24"] + "%", v["roll_rest_2024q4"] + "%"),
         ("June 2025", v["ttm_rest_share_jun25"] + "%", v["roll_rest_2025q2"] + "%"),
         ("December 2025", v["rest_share_25"] + "%", v["roll_rest_2025q4"] + "%"),
         ("June 2026", v["ttm_rest_share_jun26"] + "%", v["roll_rest_2026q2"] + "%")]
v["table_rest_12m"] = ("| Twelve months to | Of all sales | Of machine sales |\n|---|---:|---:|\n" + "\n".join(f"| {a_} | {b_} | {c_} |" for a_, b_, c_ in rec12))
write_csv("chart_everywhere_else_record.csv", ["twelve_months_to", "share_of_total_net_sales_by_customer_factory", "share_of_machine_sales_by_ship_to"], [list(r_) for r_ in rec12])
# shares of growth, side by side (percentages from unrounded figures)
for base in ("2023", "2024", "2025"):
    v[f"g_rest_pct_from_{base}"] = f"{100 * (HY['H1 2026']['rest'] - HY[f'H1 {base}']['rest']) / (HY['H1 2026']['total'] - HY[f'H1 {base}']['total']):.0f}"
v["g_rest_pct_fy23_25_machines"] = f"{100 * (rest_m['2025'] - rest_m['2023']) / (annual['2025']['systems'] - annual['2023']['systems']):.0f}"
# FY2025 against FY2024, all sales: everywhere else's part of the rise
v["g_rest_fy25_bn"] = f1((rest_fy_eur["2025"] - rest_fy_eur["2024"]) / 1000)
assert rest_fy_eur["2025"] < rest_fy_eur["2024"]
# the dated test: FY2026 share of all sales outside the three against FY2025's, under two repeats of history
fy_mid = 500 * (g_lo + g_hi)
h2_26 = fy_mid - g26["total"]
sh_h2_24, sh_h2_25 = HY["H2 2024"]["rest"] / HY["H2 2024"]["total"], HY["H2 2025"]["rest"] / HY["H2 2025"]["total"]
v["h2_rest_share_24_1"], v["h2_rest_share_25_1"] = f1(100 * sh_h2_24), f1(100 * sh_h2_25)
v["test_fy26_if_h2_like_25"] = f1(100 * (g26["rest"] + sh_h2_25 * h2_26) / fy_mid)
v["test_fy26_if_h2_like_24"] = f1(100 * (g26["rest"] + sh_h2_24 * h2_26) / fy_mid)
assert float(v["test_fy26_if_h2_like_25"]) < float(v["test_rest_share"]) < float(v["test_fy26_if_h2_like_24"])      # the test separates the two
for lo_hi in (1000 * g_lo, 1000 * g_hi):       # the same to one decimal anywhere in the guided range? record the range if not
    pass
v["test_fy26_if_h2_like_25_lo"] = f1(min(100 * (g26["rest"] + sh_h2_25 * (t_ - g26["total"])) / t_ for t_ in (1000 * g_lo, 1000 * g_hi)))
v["test_fy26_if_h2_like_25_hi"] = f1(max(100 * (g26["rest"] + sh_h2_25 * (t_ - g26["total"])) / t_ for t_ in (1000 * g_lo, 1000 * g_hi)))
v["test_fy26_if_h2_like_24_lo"] = f1(min(100 * (g26["rest"] + sh_h2_24 * (t_ - g26["total"])) / t_ for t_ in (1000 * g_lo, 1000 * g_hi)))
v["test_fy26_if_h2_like_24_hi"] = f1(max(100 * (g26["rest"] + sh_h2_24 * (t_ - g26["total"])) / t_ for t_ in (1000 * g_lo, 1000 * g_hi)))
v["h2_share_of_fy26_guided"] = f"{100 * h2_26 / fy_mid:.0f}"
# EUV's share of machine sales by quarter, against where the machines went
euv_s = [qreg[k]["technology"]["EUV"] for k in QR]
for k in QR:
    assert sum(qreg[k]["technology"].values()) == 100, k
for y in ("2024", "2025"):      # quarters weighted by machine sales reproduce the yearly slide's class shares to about a point
    ys = sum(QP[f"{y}Q{i}"]["sys"] for i in (1, 2, 3, 4))
    for cls_ in ("EUV", "ArFi", "ArF dry", "KrF", "I-line", "Metrology and inspection"):
        got = sum(qreg[f"{y}Q{i}"]["technology"][cls_] * QP[f"{y}Q{i}"]["sys"] for i in (1, 2, 3, 4)) / ys
        assert abs(got - bd[y]["technology"][cls_]) <= 1.05, (y, cls_, got)
tk_s = [QP[k]["share"]["Taiwan"] + QP[k]["share"]["South Korea"] for k in QR]
rest_s = [QP[k]["rest_share"] for k in QR]
v["q_euv_min"], v["q_euv_max"] = f"{min(euv_s):.0f}", f"{max(euv_s):.0f}"
v["corr_euv_tk"], v["corr_euv_china"], v["corr_euv_rest"] = f"{corr(euv_s, tk_s):.2f}", f"{corr(euv_s, cn_s):.2f}", f"{corr(euv_s, rest_s):.2f}"
v["q_euv_2026q1"], v["q_euv_2026q2"] = f"{euv_s[-2]:.0f}", f"{euv_s[-1]:.0f}"
v["q_tk_2026q1"], v["q_tk_2026q2"] = f"{tk_s[-2]:.0f}", f"{tk_s[-1]:.0f}"
v["corr_korea_memory_pre26"] = f"{corr(ko_s[:-2], me_s[:-2]):.2f}"
write_csv("chart_euv_and_places.csv", ["quarter", "euv_pct_of_machine_sales", "taiwan_and_south_korea_pct", "china_pct", "everywhere_else_pct", "memory_chips_pct"],
          [[QLAB(k), int(e_), int(t_), int(c_), int(r_), int(m_)] for k, e_, t_, c_, r_, m_ in zip(QR, euv_s, tk_s, cn_s, rest_s, me_s)])
# Taiwan and South Korea together, and China, in first halves of all sales (exact)
for h in FH:
    k = h[-4:]
    v[f"h_tk_share_{k}"] = f1(100 * (HY[h]["taiwan"] + HY[h]["korea"]) / HY[h]["total"])
v["h_china_fall_24_26_pct"] = f"{-pct(HY['H1 2026']['china'], HY['H1 2024']['china']):.0f}"
v["h_china_bn_2024"] = f1(HY["H1 2024"]["china"] / 1000)
# cross-check: full-year sales by country in ASML's tax reports (selling entity's country) against the share-derived full years
tax = {(r["fiscal_year"], r["country"]): float(r["total_net_external_sales_eur_m"]) for r in rows("raw_asml_tax_report.csv")}
for y in ("2024", "2025"):
    for country, key in (("Taiwan", "taiwan_share"), ("South Korea", "south_korea_share"), ("China", "china_share")):
        lo_, hi_ = (conc[(key, y)] - 0.05) / 100 * annual[y]["total_net_sales"], (conc[(key, y)] + 0.05) / 100 * annual[y]["total_net_sales"]
        assert lo_ - 1 <= tax[(y, country)] <= hi_ + 1, (y, country, tax[(y, country)], lo_, hi_)
# third quarter of 2026: cash from operations against net income, and contract liabilities recognised after a year
v["q3_cfo_to_ni"] = f1(q3["cash_from_operations"] / q3["net_income"])
assert q3["cash_from_operations"] > 2 * q3["net_income"]
v["q3_ltd"] = n0(q3["long_term_debt"])
v["cl_non_rise_q3_bn"] = f1((q3["contract_liabilities_noncurrent"] - q2["contract_liabilities_noncurrent"]) / 1000)
# customers: the second-largest's share in each year
assert v["second_24"] == "13.9" and v["second_25"] == "14.1"
# "about three times or more" for each place's quarterly range
assert all(float(v[f"q_{nm}_ratio"]) >= 2.9 for nm in ("taiwan", "korea", "china"))

# after round 7: figures a reader can redo from what is displayed
v["b_rest_fy_rise_23_25_m"] = n0(rest_m["2025"] - rest_m["2023"])
v["b_sys_rise_23_25_m"] = n0(annual["2025"]["systems"] - annual["2023"]["systems"])
assert round(100 * round(rest_m["2025"] - rest_m["2023"]) / round(annual["2025"]["systems"] - annual["2023"]["systems"])) == int(v["g_rest_pct_fy23_25_machines"])
v["guide_mid_bn"] = f1((g_lo + g_hi) / 2)
v["q_roa_q4_25"] = f"{QP['2025Q4']['share']['Rest of Asia']:.0f}"
assert int(v["q_us_q4_25"]) + int(v["q_japan_q4_25"]) + int(v["q_roa_q4_25"]) == int(v["q_rest_q4_25"])
assert int(v["q_us_q4_24"]) + int(v["q_japan_q4_24"]) == int(v["q_rest_q4_24"])
write_csv("chart_classes_2025.csv", ["class", "label", "short", "share_of_asml_system_sales_pct", "asml_units", "canon_and_nikon_units"],
          [[t[0], f"{t[0]}|rivals: " + (f"{int(t[4] + t[5])} sold" if t[4] + t[5] else "none reported"), f"{SHORT2[t[1]]}|rivals: " + (str(int(t[4] + t[5])) if t[4] + t[5] else "none"),
            int(bd["2025"]["technology"][t[1]]), int(t[3]), int(t[4] + t[5])] for t in TECH])

# ------------------------------------------------------------------ v8: the claim as strong as the record, the residual split, one test
# (a) Machine sales shipped elsewhere, one basis per column: ASML's yearly slides for FY2023 to FY2025 (whole percentages),
#     and for the year to June 2026 the four quarterly shares weighted by each quarter's net system sales.
TTM26 = QR[6:10]
assert TTM26 == ["2025Q3", "2025Q4", "2026Q1", "2026Q2"]
ttm_sys = sum(QP[k]["sys"] for k in TTM26)
ttm_share = {r: 100 * sum(QP[k]["eur"][r] for k in TTM26) / ttm_sys for r in ALLREG}
ttm_rest = 100 - sum(ttm_share[r] for r in THREE)
assert abs(ttm_rest - ROLL["2026Q2"]["share"]) < 1e-9
PARTS = (("United States", "USA"), ("Japan", "Japan"), ("Europe, Middle East, Africa", "EMEA"), ("Rest of Asia", "Rest of Asia"))
nil = lambda x: "nil" if round(x) == 0 else f"{x:.0f}"
for lab, r in PARTS:
    assert abs(ttm_share[r] - round(ttm_share[r])) < 0.48, (r, ttm_share[r])          # none of the displayed whole numbers sits on a rounding edge
assert abs(ttm_rest - round(ttm_rest)) < 0.2
ts = "| % of machine sales | FY2023 | FY2024 | FY2025 | To June 2026 |\n|---|---:|---:|---:|---:|\n"
for lab, r in PARTS:
    ts += f"| {lab} | " + " | ".join(nil(bd[y]["region"][r]) for y in ("2023", "2024", "2025")) + f" | {nil(ttm_share[r])} |\n"
ts += "| **Elsewhere** | " + " | ".join(f"**{100 - sum(bd[y]['region'][x] for x in THREE):.0f}**" for y in ("2023", "2024", "2025")) + f" | **{ttm_rest:.0f}** |"
v["table_elsewhere_split"] = ts
for y in ("2023", "2024", "2025"):          # the parts on each yearly slide add to the residual exactly
    assert sum(bd[y]["region"][r] for _, r in PARTS) == 100 - sum(bd[y]["region"][x] for x in THREE)
for key, r in (("us", "USA"), ("japan", "Japan"), ("emea", "EMEA"), ("roa", "Rest of Asia")):
    for y in ("2023", "2024", "2025"):
        v[f"e_{key}_fy{y[2:]}"] = nil(bd[y]["region"][r])
    v[f"e_{key}_ttm26"] = nil(ttm_share[r])
v["e_rest_ttm26"] = f"{ttm_rest:.0f}"
assert v["e_rest_ttm26"] == v["b_rest_share_fy23"] == "17"
# the lead chart: four bars on that basis, with the United States' part under each
write_csv("chart_elsewhere_years.csv", ["period", "label", "short", "elsewhere_pct_of_machine_sales", "united_states_pct", "japan_pct", "emea_pct", "rest_of_asia_pct", "basis"],
          [[f"FY{y}", f"FY{y}|of which United States {bd[y]['region']['USA']:.0f}%", f"FY{y[2:]}|US {bd[y]['region']['USA']:.0f}%",
            f"{100 - sum(bd[y]['region'][x] for x in THREE):.0f}", f"{bd[y]['region']['USA']:.0f}", f"{bd[y]['region']['Japan']:.0f}", f"{bd[y]['region']['EMEA']:.0f}",
            f"{bd[y]['region']['Rest of Asia']:.0f}", "full-year shares printed on ASML's yearly slide"] for y in ("2023", "2024", "2025")]
          + [["Year to June 2026", f"Year to June 2026|of which United States {ttm_share['USA']:.0f}%", f"To Jun 26|US {ttm_share['USA']:.0f}%",
              f"{ttm_rest:.1f}", f"{ttm_share['USA']:.1f}", f"{ttm_share['Japan']:.1f}", f"{ttm_share['EMEA']:.1f}", f"{ttm_share['Rest of Asia']:.1f}",
              "quarterly shares (Q3 2025 to Q2 2026) weighted by net system sales"]])
# in euros, from the figures displayed: 17% of each total
e23, e26 = float(v["b_rest_share_fy23"]) / 100 * annual["2023"]["systems"], ttm_rest / 100 * ttm_sys
v["e_rest_bn_fy23"], v["e_rest_bn_ttm26"] = f1(e23 / 1000), f1(e26 / 1000)
v["e_sys_bn_fy23"], v["e_sys_bn_ttm26"] = f1(annual["2023"]["systems"] / 1000), f1(ttm_sys / 1000)
assert v["e_sys_bn_ttm26"] == v["roll_sys_bn_2026q2"] and v["e_rest_bn_ttm26"] == v["roll_rest_bn_2026q2"]
for sh_, tot_, shown in ((17, float(v["e_sys_bn_fy23"]), v["e_rest_bn_fy23"]), (17, float(v["e_sys_bn_ttm26"]), v["e_rest_bn_ttm26"])):
    assert f1(sh_ / 100 * tot_) == shown, (sh_, tot_, shown)                          # a reader multiplying the displayed share by the displayed total gets the displayed euros
share_of_rise = 100 * (e26 - e23) / (ttm_sys - annual["2023"]["systems"])
shown_rise = 100 * (float(v["e_rest_bn_ttm26"]) - float(v["e_rest_bn_fy23"])) / (float(v["e_sys_bn_ttm26"]) - float(v["e_sys_bn_fy23"]))
assert round(share_of_rise) == round(shown_rise) == 17
v["e_rest_share_of_rise_23_26"] = f"{share_of_rise:.0f}"
# (no growth rate is quoted beside these billions: 26.0 over 21.9 gives 19%, the millions give 18%)
# from the FY2024 and FY2025 bases, machine sales elsewhere fell while the total rose
for y in ("2024", "2025"):
    ey = (100 - sum(bd[y]["region"][x] for x in THREE)) / 100 * annual[y]["systems"]
    v[f"e_rest_bn_fy{y[2:]}"] = f1(ey / 1000)
    v[f"e_sys_bn_fy{y[2:]}"] = f1(annual[y]["systems"] / 1000)
    assert e26 < ey and ttm_sys > annual[y]["systems"]
# all sales in first halves (exact): the parts of elsewhere
for h_, yk in (("2023H1", "2023"), ("2024H1", "2024"), ("2025H1", "2025"), ("2026H1", "2026")):
    g_ = hreg[h_]
    v[f"h_us_share_{yk}"] = f1(100 * g_["United States"] / g_["Total"])
    v[f"h_japan_share_{yk}"] = f1(100 * g_["Japan"] / g_["Total"])
    v[f"h_emea_share_{yk}"] = f1(100 * g_["EMEA"] / g_["Total"])
assert float(v["h_us_share_2026"]) < float(v["h_us_share_2023"])
# (b) the same record leaving China out: elsewhere as a share of sales outside China
for h in ("H1 2023", "H1 2024", "H1 2025", "H1 2026", "H2 2024", "H2 2025"):
    k = h.replace(" ", "_").lower()
    v[f"exchina_rest_share_{k}"] = f1(100 * HY[h]["rest"] / (HY[h]["total"] - HY[h]["china"]))
exc = [float(v[f"exchina_rest_share_h1_{y}"]) for y in ("2023", "2024", "2025", "2026")]
assert exc[3] == min(exc)                                                              # lowest of the four first halves in 2026
v["h_china_share_fall_24_26"] = f1(float(v["h_china_share_24"]) - float(v["h_china_share_26"]))
v["h_rest_share_fall_24_26"] = f1(float(v["h_rest_share_24"]) - float(v["h_rest_share_26"]))
# (c) EUV's share against Taiwan and South Korea's: how much survives each check
def partial(x_, y_, z_):
    rxy, rxz, ryz = corr(x_, y_), corr(x_, z_), corr(y_, z_)
    return (rxy - rxz * ryz) / ((1 - rxz ** 2) * (1 - ryz ** 2)) ** 0.5
diff = lambda s_: [b_ - a_ for a_, b_ in zip(s_, s_[1:])]
v["corr_euv_tk_pre26"] = f"{corr(euv_s[:-2], tk_s[:-2]):.2f}"
v["corr_euv_tk_changes"] = f"{corr(diff(euv_s), diff(tk_s)):.2f}"
v["corr_euv_tk_given_china"] = f"{partial(euv_s, tk_s, cn_s):.2f}"
assert float(v["corr_euv_tk"]) > 0.7 and float(v["corr_euv_tk_given_china"]) < 0.2 and float(v["corr_euv_tk_pre26"]) < 0.45
v["corr_korea_memory_changes"] = f"{corr(diff(ko_s), diff(me_s)):.2f}"
assert float(v["corr_korea_memory_changes"]) > 0.8 and float(v["corr_korea_memory_pre26"]) > 0.6
# (d) chance: three unrelated series, each as likely to fall as to rise, show no joint fall in nine comparisons (7/8)^9 of the time
v["chance_no_joint_fall_pct"] = f"{100 * (7 / 8) ** (len(QR) - 1):.0f}"
assert v["chance_no_joint_fall_pct"] == "30"
# (e) cash: how much of each year's cash from operations arrived in its fourth quarter
for y in ("2024", "2025"):
    q4c = quarterly[f"{y}Q4"]["cash_from_operations"]
    fyc = sum(quarterly[f"{y}Q{i}"]["cash_from_operations"] for i in (1, 2, 3, 4))
    assert abs(fyc - annual[y]["cash_from_operations"]) < 1
    v[f"cfo_q4_{y[2:]}"], v[f"cfo_fy_{y[2:]}"] = n0(q4c), n0(annual[y]["cash_from_operations"])
    assert q4c / fyc > 0.85
v["q3_debt_repaid"] = n0(o("repayment_of_debt_and_finance_leases"))
v["q3_buyback_m"] = n0(-q3["purchase_treasury_shares"])
v["q3_gm_26"] = f1(q3["gross_margin_pct"])
v["canon_krf_projection"] = n0(o("canon_krf_projection"))
assert o("canon_krf_projection") > canon["2025"]["krf"]
# (f) the test: elsewhere's share of second-half sales (FY2026 annual report less the first half) against the second half of 2025
h2_25, h2_24 = HY["H2 2025"], HY["H2 2024"]
v["h2_25_total_bn"], v["h2_26_total_bn"] = f1(h2_25["total"] / 1000), f1(h2_26 / 1000)
assert f1(float(v["guide_mid_bn"]) - float(v["total_h26_bn"])) == v["h2_26_total_bn"]             # 44.5 less 18.1, as displayed
v["h2_26_growth"] = f"{agree(float(v['h2_26_total_bn']), float(v['h2_25_total_bn']), h2_26, h2_25['total']):.0f}"
need = sh_h2_25 * h2_26
v["h2_test_need_bn"] = f1(need / 1000)
assert f1(float(v["h2_rest_share_25_1"]) / 100 * float(v["h2_26_total_bn"])) == v["h2_test_need_bn"]
assert need > h2_24["rest"] > h2_25["rest"]                                           # more than either second half before
v["h2_test_need_growth"] = f"{pct(need, h2_25['rest']):.0f}"
# the second-half share at which the full-year share would pass FY2025's (anywhere in the guided range, to one decimal)
need_fy = [100 * (restfy["2025"] / 100 * t_ - g26["rest"]) / (t_ - g26["total"]) for t_ in (1000 * g_lo, fy_mid, 1000 * g_hi)]
assert max(need_fy) - min(need_fy) < 0.11
v["h2_share_for_fy_test"] = f1(need_fy[1])
assert float(v["h2_share_for_fy_test"]) > float(v["h2_rest_share_25_1"])                # so the second-half test is the stricter one for the claim
# the same second halves from the tax reports' euros for the United States... not used: a third basis (selling company's country)
# data-dependent words in the v8 text
assert int(v["e_japan_ttm26"]) == 2 * int(v["e_japan_fy23"])                             # "Japan's share doubled"
assert v["e_emea_ttm26"] == "nil" and v["e_emea_fy23"] == "4"
assert int(v["e_us_fy24"]) == max(int(v[f"e_us_fy{y}"]) for y in ("23", "24", "25"))        # FY2024 was the United States' year
assert v["q_china_2024q2"] == "49" and v["q_china_2026q2"] == "14" and v["q_korea_2024q2"] == "28" and v["q_korea_2026q2"] == "43"
assert float(v["three_share_h26"]) > max(100 - float(v[f"h_rest_share_{y}"]) for y in ("23", "24", "25"))    # the three's largest first-half share of the four
assert 78 <= float(v["three_25"]) <= 84 and 78 <= float(v["three_share_h26"]) <= 84                      # "four-fifths of sales go to three economies"
assert 50 <= float(v["h2_test_need_growth"]) <= 60                                                    # "elsewhere could grow by half and the claim would stand"
assert int(v["e_us_ttm26"]) - int(v["e_us_fy23"]) == 1                                                # the United States "ended a point above where it began"
assert float(v["h_china_share_26"]) < float(v["h_china_share_25"])                                    # China's first-half share fell in 2026, as ASML forecast
assert sorted(float(v[f"h_rest_share_{y}"]) for y in ("23", "24", "25"))[0] > 19 and float(v["h_rest_share_26"]) < 17   # "held for three years and fell in 2026"
# customers on both bases (billions as displayed)
v["top1_rise_24_25_bn"] = f1((t25 - t24) / 1000)
v["sales_rise_24_25_bn"] = f1((S25 - S24) / 1000)
assert f1(float(v["top1_sales_bn_25"]) - float(v["top1_sales_bn_24"])) == v["top1_rise_24_25_bn"]
assert f1(float(v["exlargest_rise_23_25_bn"]) - (float(v["top1_sales_bn_23"]) - float(v["top1_sales_bn_25"]))) == v["sales_rise_23_25_bn"]

# ------------------------------------------------------------------ v9: every cut in one table, the parts to one decimal, where 2026's growth went, a test that China cannot move
# (a) the parts of elsewhere: the last column to one decimal, so that the parts add to the total as displayed
one = lambda x: "nil" if round(x, 1) == 0 else f"{x:.1f}"
ts = "| % of machine sales | FY2023 | FY2024 | FY2025 | Year to June 2026 |\n|---|---:|---:|---:|---:|\n"
for lab, r in PARTS:
    ts += f"| {lab} | " + " | ".join(nil(bd[y]["region"][r]) for y in ("2023", "2024", "2025")) + f" | {one(ttm_share[r])} |\n"
ts += "| **Elsewhere** | " + " | ".join(f"**{100 - sum(bd[y]['region'][x] for x in THREE):.0f}**" for y in ("2023", "2024", "2025")) + f" | **{ttm_rest:.1f}** |"
v["table_elsewhere_split"] = ts
assert abs(sum(round(ttm_share[r], 1) for _, r in PARTS) - round(ttm_rest, 1)) < 1e-9          # 11.4 + 4.1 + nil + 1.5 = 17.0, as displayed
for key, r in (("us", "USA"), ("japan", "Japan"), ("emea", "EMEA"), ("roa", "Rest of Asia")):
    v[f"e_{key}_ttm26_1"] = one(ttm_share[r])
v["e_rest_ttm26_1"] = f"{ttm_rest:.1f}"
# elsewhere without Europe, the Middle East and Africa
for y in ("2023", "2024", "2025"):
    v[f"e_exemea_fy{y[2:]}"] = f"{100 - sum(bd[y]['region'][x] for x in THREE) - bd[y]['region']['EMEA']:.0f}"
    assert int(v[f"e_exemea_fy{y[2:]}"]) == sum(int(bd[y]["region"][r]) for r in ("USA", "Japan", "Rest of Asia"))
v["e_exemea_ttm26"] = f"{ttm_rest - ttm_share['EMEA']:.0f}"
assert v["e_exemea_ttm26"] == "17" and v["e_exemea_fy23"] == "13" and ttm_share["EMEA"] == 0
# from FY2024 or FY2025 the United States' share fell and no part gained more than half a point
for y in ("2024", "2025"):
    assert ttm_share["USA"] < bd[y]["region"]["USA"]
    assert all(ttm_share[r] - bd[y]["region"][r] <= 0.5 for _, r in PARTS), y
# the weighted-quarter method against ASML's printed yearly figures, where both exist
v["roll_rest_2025q4_1"] = f"{ROLL['2025Q4']['share']:.1f}"
v["roll_rest_2024q4_1"] = f"{ROLL['2024Q4']['share']:.1f}"
assert v["roll_rest_2024q4_1"] == "26.0" and v["roll_rest_2025q4_1"] == "19.6"
assert all(ROLL[k]["share"] <= float(v[f"b_rest_share_fy{k[2:4]}"]) for k in ("2024Q4", "2025Q4"))     # the method reads at or below the printed figure both times
v["roll_rest_2025q2_"] = v["roll_rest_2025q2"]
# the lead chart: EMEA's part under each bar
write_csv("chart_elsewhere_years.csv", ["period", "label", "short", "elsewhere_pct_of_machine_sales", "united_states_pct", "japan_pct", "emea_pct", "rest_of_asia_pct", "basis"],
          [[f"FY{y}", f"FY{y}|of which EMEA {nil(bd[y]['region']['EMEA'])}" + ("%" if bd[y]["region"]["EMEA"] else ""), f"FY{y[2:]}|EMEA {nil(bd[y]['region']['EMEA'])}" + ("%" if bd[y]["region"]["EMEA"] else ""),
            f"{100 - sum(bd[y]['region'][x] for x in THREE):.0f}", f"{bd[y]['region']['USA']:.0f}", f"{bd[y]['region']['Japan']:.0f}", f"{bd[y]['region']['EMEA']:.0f}",
            f"{bd[y]['region']['Rest of Asia']:.0f}", "full-year shares printed on ASML's yearly slide"] for y in ("2023", "2024", "2025")]
          + [["Year to June 2026", "Year to June 2026|of which EMEA nil", "To June 2026|EMEA nil",
              f"{ttm_rest:.1f}", f"{ttm_share['USA']:.1f}", f"{ttm_share['Japan']:.1f}", f"{ttm_share['EMEA']:.1f}", f"{ttm_share['Rest of Asia']:.1f}",
              "quarterly shares (Q3 2025 to Q2 2026) weighted by net system sales"]])
# (b) every cut of elsewhere's share in one table
tg = "| Elsewhere's share, % | 2023 | 2024 | 2025 | 2026 |\n|---|---:|---:|---:|---:|\n"
tg += f"| Machine sales, whole year | {v['b_rest_share_fy23']} | {v['b_rest_share_fy24']} | {v['b_rest_share_fy25']} | {v['e_rest_ttm26_1']}* |\n"
tg += f"| All sales, whole year | no figure | {v['rest_share_24']} | {v['rest_share_25']} | {v['ttm_rest_share_jun26']}* |\n"
tg += "| All sales, first half | " + " | ".join(v[f"h_rest_share_{y}"] for y in ("23", "24", "25", "26")) + " |\n"
tg += "| All sales outside China, first half | " + " | ".join(v[f"exchina_rest_share_h1_{y}"] for y in ("2023", "2024", "2025", "2026")) + " |\n"
tg += f"| All sales outside China, second half | no figure | {v['exchina_rest_share_h2_2024']} | {v['exchina_rest_share_h2_2025']} | the test |"
v["table_elsewhere_grid"] = tg
# no row shows a gain to 2026 from the year before, and only the first row is not below its 2023 figure
assert float(v["e_rest_ttm26_1"]) < float(v["b_rest_share_fy25"]) and float(v["ttm_rest_share_jun26"]) < float(v["rest_share_25"])
assert float(v["h_rest_share_26"]) < float(v["h_rest_share_25"]) and float(v["exchina_rest_share_h1_2026"]) < float(v["exchina_rest_share_h1_2025"])
assert float(v["h_rest_share_26"]) < float(v["h_rest_share_23"]) and float(v["exchina_rest_share_h1_2026"]) < float(v["exchina_rest_share_h1_2023"])
# (c) where the growth of the first half of 2026 went (differences of the table's displayed millions, which equal the exact differences rounded half up)
for nm, key in (("korea", "korea"), ("taiwan", "taiwan"), ("china", "china"), ("rest", "rest"), ("total", "total")):
    shown = int(HY["H1 2026"][key] + 0.5) - int(HY["H1 2025"][key] + 0.5)
    exact = HY["H1 2026"][key] - HY["H1 2025"][key]
    assert abs(shown - exact) <= 1, (nm, shown, exact)
    v[f"h_d25_26_{nm}_m"] = n0(abs(shown))
assert HY["H1 2026"]["china"] < HY["H1 2025"]["china"] and HY["H1 2026"]["korea"] - HY["H1 2025"]["korea"] > HY["H1 2026"]["total"] - HY["H1 2025"]["total"]
# South Korea's share against memory's share, with China's share held fixed, and a rough interval for ten points
v["corr_korea_memory_given_china"] = f"{partial(ko_s, me_s, cn_s):.2f}"
import math
def fisher(r_, n_):
    z_, se_ = math.atanh(r_), 1 / math.sqrt(n_ - 3)
    return math.tanh(z_ - 1.96 * se_), math.tanh(z_ + 1.96 * se_)
lo_, hi_ = fisher(corr(ko_s, me_s), len(QR))
v["corr_korea_memory_lo"], v["corr_korea_memory_hi"] = f"{lo_:.2f}", f"{hi_:.2f}"
lo_, hi_ = fisher(corr(euv_s, tk_s), len(QR))
v["corr_euv_tk_lo"], v["corr_euv_tk_hi"] = f"{lo_:.1f}", f"{hi_:.1f}"
assert float(v["corr_korea_memory_given_china"]) > 0.8 and float(v["corr_korea_memory_lo"]) > 0.4
# (d) the test, made independent of China: elsewhere's share of second-half sales outside China.
#     Precision: move each of the three printed one-decimal shares by 0.05 either way and take the widest result.
def exchina_h2(y, dt=0.0, dk=0.0, dc=0.0):
    S_ = annual[y]["total_net_sales"]
    tw = (conc[("taiwan_share", y)] + dt) / 100 * S_ - HY[f"H1 {y}"]["taiwan"]
    ko = (conc[("south_korea_share", y)] + dk) / 100 * S_ - HY[f"H1 {y}"]["korea"]
    ch = (conc[("china_share", y)] + dc) / 100 * S_ - HY[f"H1 {y}"]["china"]
    tot = S_ - HY[f"H1 {y}"]["total"]
    return 100 * (tot - tw - ko - ch) / (tot - ch)
base25 = exchina_h2("2025")
assert f1(base25) == v["exchina_rest_share_h2_2025"]
spread = [exchina_h2("2025", a_, b_, c_) for a_ in (-0.05, 0.05) for b_ in (-0.05, 0.05) for c_ in (-0.05, 0.05)]
v["exchina_h2_25_err"] = f1(max(max(spread) - base25, base25 - min(spread)))
assert float(v["exchina_h2_25_err"]) <= 0.5
v["test_exchina_hi"], v["test_exchina_lo"] = f1(round(base25, 1) + 1), f1(round(base25, 1) - 1)        # a band of one point either side: twice the worst rounding error
# the same statistic in euros: elsewhere against Taiwan and South Korea together, second half of 2025
v["h2_25_tk_bn"], v["h2_25_rest_bn"] = f1((h2_25["taiwan"] + h2_25["korea"]) / 1000), f1(h2_25["rest"] / 1000)
assert v["h2_25_rest_bn"] == v["p_rest_bn_h2_2025_"]
assert f1(100 * float(v["h2_25_rest_bn"]) / (float(v["h2_25_rest_bn"]) + float(v["h2_25_tk_bn"]))) in (v["exchina_rest_share_h2_2025"], f1(float(v["exchina_rest_share_h2_2025"]) + 0.1), f1(float(v["exchina_rest_share_h2_2025"]) - 0.1))
# the early reading: machine sales by ship-to place, third and fourth quarters, elsewhere as a share of machine sales outside China
for h in ("H2 2024", "H2 2025"):
    b_ = HB[h]
    v[f"b_exchina_rest_share_{h.replace(' ', '_').lower()}"] = f"{100 * b_['rest'] / (b_['sys'] - b_['China']):.0f}"
# the test run on first halves: against the claim in 2024, for it in 2025 and 2026
assert exc[1] > exc[0] + 1 and exc[2] < exc[1] - 1 and exc[3] < exc[2] - 1
# (e) cash and the balance sheet, both sides
v["m9_cfo_26"] = n0(sum(quarterly[f"2026Q{i}"]["cash_from_operations"] for i in (1, 2, 3)))
v["ar_q4_25_"], v["ar_q2_26_"], v["ar_q3_26_"] = n0(quarterly["2025Q4"]["accounts_receivable"]), n0(quarterly["2026Q2"]["accounts_receivable"]), n0(quarterly["2026Q3"]["accounts_receivable"])
assert quarterly["2026Q3"]["accounts_receivable"] > quarterly["2026Q2"]["accounts_receivable"] > quarterly["2025Q4"]["accounts_receivable"]
v["q3_gain_1"] = f1(o("gain_on_equity_investments"))
# immersion machines against stated capacity, first half of 2026
v["h_arfi_half_capacity"] = f"{o('capacity_2026_duv_immersion') / 2:.0f}"
assert hm("2026H1", "ArF immersion")[0] < 0.7 * o("capacity_2026_duv_immersion") / 2          # well below half a year's stated capacity
assert hm("2026H1", "NXE")[0] > 0.85 * o("capacity_2026_low_na_euv") / 2                        # standard EUV machines close to it
# EUV and ArF immersion together, each period
tt_h26 = 100 * (hm("2026H1", "EXE")[1] + hm("2026H1", "NXE")[1] + hm("2026H1", "ArF immersion")[1]) / hm("2026H1", "Total")[1]
v["top_two_share_h26"] = f"{tt_h26:.0f}"
assert min(int(v["top_two_share_23"]), int(v["top_two_share_24"]), int(v["top_two_share_h26"])) > 80       # "more than four-fifths in every period"
assert int(v["top_two_share_25"]) == 90

# ------------------------------------------------------------------ after round 9: corrections to statements two fact-checkers could not redo
# the first-half rise in machine sales, which EUV's rise exceeds
h_sys_rise = hm("2026H1", "Total")[1] - hm("2025H1", "Total")[1]
v["h_sys_rise_26"] = n0(h_sys_rise)
assert (hm("2026H1", "EXE")[1] + hm("2026H1", "NXE")[1]) - (hm("2025H1", "EXE")[1] + hm("2025H1", "NXE")[1]) > h_sys_rise
# cash from operations: the third quarter against the nine months, and the first half
h1_cfo = quarterly["2026Q1"]["cash_from_operations"] + quarterly["2026Q2"]["cash_from_operations"]
assert h1_cfo < 0 and q3["cash_from_operations"] > sum(quarterly[f"2026Q{i}"]["cash_from_operations"] for i in (1, 2, 3))
v["h1_cfo_out_26"] = n0(-h1_cfo)
# what the test would take in euros if China keeps its first-half share of the second half that guidance implies
china_sh = float(v["h_china_share_26"]) / 100
need_x = float(v["test_exchina_hi"]) / 100 * (1 - china_sh) * float(v["h2_26_total_bn"])
v["h2_test_need_exchina_bn"] = f1(need_x)
assert need_x > float(v["p_rest_bn_h2_2024_"]) > float(v["p_rest_bn_h2_2025_"])
# the band against the rounding error
assert (float(v["test_exchina_hi"]) - float(v["exchina_rest_share_h2_2025"])) > 2 * float(v["exchina_h2_25_err"])       # "more than twice"
# the class chart: "none reported" only where no rival's table has the class (EUV); Nikon reports immersion machines and sold none
def rivals_label(t, short=False):
    n_ = int(t[4] + t[5])
    if t[0] == "EUV":
        return "no rival" if short else "no rival reports one"
    if n_ == 0:                                    # Nikon reports the class and sold none; Canon's table has no such class
        return "Nikon: 0" if short else "Nikon: 0 sold"
    return f"rivals: {n_}" if short else f"rivals: {n_} sold"
write_csv("chart_classes_2025.csv", ["class", "label", "short", "share_of_asml_system_sales_pct", "asml_units", "canon_and_nikon_units"],
          [[t[0], f"{t[0]}|" + rivals_label(t), f"{SHORT2[t[1]]}|" + rivals_label(t, True), int(bd["2025"]["technology"][t[1]]), int(t[3]), int(t[4] + t[5])] for t in TECH])
assert nikon["2025"]["arf_immersion"] == 0

# ------------------------------------------------------------------ v10: the claim as a forecast with two tests; the first half of 2026 as the lead
# (a) the lead chart: change in first-half sales by place, 2025 to 2026 (differences of the interim reports' displayed millions)
G10 = {"South Korea": int(v["h_d25_26_korea_m"].replace(",", "")), "Taiwan": int(v["h_d25_26_taiwan_m"].replace(",", "")),
       "China": -int(v["h_d25_26_china_m"].replace(",", "")), "Elsewhere": int(v["h_d25_26_rest_m"].replace(",", ""))}
# each bar is the difference of two figures in the first-half table as displayed (whole millions), so the bars add to 2,661
# where the exact total is 2,660 (2,671.9 + 752.8 + 64.5 - 829.0 = 2,660.2): the chart says so
v["g10_bar_sum_m"] = n0(sum(G10.values()))
assert sum(G10.values()) - int(v["h_d25_26_total_m"].replace(",", "")) == 1
write_csv("chart_growth_h1_2026.csv", ["place", "label", "short", "change_in_net_sales_eur_m"],
          [[k, k, {"South Korea": "S. Korea", "Elsewhere": "Elsewhere"}.get(k, k), x] for k, x in G10.items()])
gains = sum(x for x in G10.values() if x > 0)                                                # 3,490: the rise outside China
v["g10_gains_m"] = n0(gains)
v["g10_korea_gross_pct"] = f"{100 * G10['South Korea'] / gains:.0f}"
v["g10_taiwan_gross_pct"] = f"{100 * G10['Taiwan'] / gains:.0f}"
v["g10_rest_gross_pct"] = f"{100 * G10['Elsewhere'] / gains:.0f}"
assert (v["g10_korea_gross_pct"], v["g10_taiwan_gross_pct"], v["g10_rest_gross_pct"]) == ("77", "22", "2")
# the third quarter, which has no figure by place in the documents used
v["q3_rise_m"] = n0(q3["total_net_sales"] - quarterly["2025Q3"]["total_net_sales"])
assert q3["total_net_sales"] - quarterly["2025Q3"]["total_net_sales"] > int(v["h_d25_26_total_m"].replace(",", ""))

# (b) South Korea's part of the year-on-year rise in sales outside China, every half-year where it can be computed
def exc_parts(h):
    d_ = HY[h]
    return {"korea": d_["korea"], "taiwan": d_["taiwan"], "rest": d_["rest"], "tot": d_["total"] - d_["china"]}
KP = {}
for a_, b_ in (("H1 2024", "H1 2025"), ("H2 2024", "H2 2025"), ("H1 2025", "H1 2026")):
    ea, eb = exc_parts(a_), exc_parts(b_)
    KP[b_] = {k: eb[k] - ea[k] for k in eb}
v["kp_h1_2025"] = f"{100 * KP['H1 2025']['korea'] / KP['H1 2025']['tot']:.0f}"
v["kp_h1_2026"] = f"{100 * KP['H1 2026']['korea'] / KP['H1 2026']['tot']:.0f}"
assert v["kp_h1_2026"] == v["g10_korea_gross_pct"]           # the same 77%: China is the only place that fell
v["kp_h2_2025_rise_bn"] = f1(KP["H2 2025"]["tot"] / 1000)        # 0.1: too small a rise for a share of it to mean anything
assert abs(KP["H2 2025"]["tot"]) < 200
v["kp_h1_2025_rise_bn"], v["kp_h1_2026_rise_bn"] = f1(KP["H1 2025"]["tot"] / 1000), f1(KP["H1 2026"]["tot"] / 1000)
# what the test returns if every place outside China grows in step: South Korea's share of second-half 2025 sales outside China
e25 = exc_parts("H2 2025")
v["kp_instep"] = f"{100 * e25['korea'] / e25['tot']:.0f}"
v["h2_25_korea_bn"], v["h2_25_exc_bn"] = f1(e25["korea"] / 1000), f1(e25["tot"] / 1000)
v["h1_26_korea_share_exc"] = f1(100 * HY["H1 2026"]["korea"] / (HY["H1 2026"]["total"] - HY["H1 2026"]["china"]))
v["test_k_lo"], v["test_k_hi"] = "48", "52"
assert int(v["kp_instep"]) < int(v["test_k_lo"]) and int(v["kp_h1_2025"]) < int(v["test_k_lo"]) and int(v["kp_h1_2026"]) > int(v["test_k_hi"])
# in euros, on ASML's guidance (midpoint) with China keeping its first-half share of the second half
h2_exc_26 = (1 - float(v["h_china_share_26"]) / 100) * float(v["h2_26_total_bn"]) * 1000
rise_exc = h2_exc_26 - e25["tot"]
v["h2_26_exc_bn"], v["h2_26_exc_rise_bn"] = f1(h2_exc_26 / 1000), f1(rise_exc / 1000)
v["test_k_need_bn"] = f"{(e25['korea'] + 0.5 * rise_exc) / 1000:.0f}"
assert v["test_k_need_bn"] == "9"
v["h1_26_korea_bn"] = f1(HY["H1 2026"]["korea"] / 1000)
# rounding: one-decimal shares move each figure by up to 0.05% of the year's sales (FY2026 taken at the guided midpoint)
d25, d26 = 0.0005 * annual["2025"]["total_net_sales"], 0.0005 * float(v["guide_mid_bn"]) * 1000
k_err = 100 * (d25 + d26) * 1.5 / rise_exc
v["test_k_err"] = f1(k_err)
assert 2 > 3 * k_err                                                    # the band (two points either side) is more than three times the rounding error
# the elsewhere half in the same unit: elsewhere's part of the second-half rise outside China that the 33.5% line implies
v["test_rest_instep"] = v["exchina_rest_share_h2_2025"]

# (c) memory, EUV and South Korea: one reading, first halves of 2025 and 2026
v["h_memory_units_25"], v["h_memory_units_26"] = str(hmix[("2025H1", "end_use", "Memory")][0]), str(hmix[("2026H1", "end_use", "Memory")][0])
v["h_logic_units_25"], v["h_logic_units_26"] = str(hmix[("2025H1", "end_use", "Logic")][0]), str(hmix[("2026H1", "end_use", "Logic")][0])
ko_h = {y: sum(QP[f"{y}Q{i}"]["eur"]["South Korea"] for i in (1, 2)) for y in ("2025", "2026")}
v["h_korea_sys_rise_bn"] = f1((ko_h["2026"] - ko_h["2025"]) / 1000)
v["h_euv_rise_bn"] = f1(int(v["h_euv_rise_26"].replace(",", "")) / 1000)
v["h_memory_rise_bn"] = f1(int(v["h_memory_rise_26"].replace(",", "")) / 1000)
assert (v["h_korea_sys_rise_bn"], v["h_euv_rise_bn"], v["h_memory_rise_bn"]) == ("2.3", "2.0", "2.2")
# like-for-like correlations, all against South Korea's share, n = 10, with rough intervals
v["corr_euv_korea"] = f"{corr(euv_s, ko_s):.2f}"
v["corr_euv_korea_given_china"] = f"{partial(euv_s, ko_s, cn_s):.2f}"
v["corr_euv_korea_given_memory"] = f"{partial(euv_s, ko_s, me_s):.2f}"
lo_, hi_ = fisher(corr(euv_s, ko_s), len(QR)); v["corr_euv_korea_lo"], v["corr_euv_korea_hi"] = f"{lo_:.2f}", f"{hi_:.2f}"
lo_, hi_ = fisher(corr(ko_s[:-2], me_s[:-2]), len(QR) - 2); v["corr_korea_memory_pre26_lo"], v["corr_korea_memory_pre26_hi"] = f"{lo_:.2f}", f"{hi_:.2f}"
v["corr_memory_euv"] = f"{corr(me_s, euv_s):.2f}"
write_csv("chart_korea_memory.csv", ["quarter", "label", "south_korea_pct_of_machine_sales", "memory_chips_pct_of_machine_sales", "euv_pct_of_machine_sales"],
          [[k.replace("Q", "-Q"), QLAB(k), int(a_), int(b_), int(c_)] for k, a_, b_, c_ in zip(QR, ko_s, me_s, euv_s)])
v["q_korea_min"], v["q_korea_max"] = f"{min(ko_s):.0f}", f"{max(ko_s):.0f}"
v["q_memory_min"], v["q_memory_max"] = f"{min(me_s):.0f}", f"{max(me_s):.0f}"
# chance of no joint fall in nine changes, at each place's observed rate of quarterly falls
falls = {r: sum(QP[b_]["eur"][r] < QP[a_]["eur"][r] for a_, b_ in zip(QR, QR[1:])) / (len(QR) - 1) for r in THREE}
v["chance_no_joint_fall_obs"] = f"{100 * (1 - falls['Taiwan'] * falls['South Korea'] * falls['China']) ** (len(QR) - 1):.0f}"

# (d) company economics: gross margin by line (annual report 2025), receivables sold, capital returned
for y, yy in (("FY2024", "24"), ("FY2025", "25")):
    ss, sv = o("net_system_sales_ar", y), o("net_service_sales_ar", y)
    cs, cv = o("cost_of_system_sales", y), o("cost_of_service_sales", y)
    yr = y[2:]
    assert abs(ss + sv - annual[yr]["total_net_sales"]) < 1 and abs(cs + cv - (annual[yr]["total_net_sales"] - annual[yr]["gross_profit"])) < 1, y
    v[f"gm_sys_{yy}"], v[f"gm_srv_{yy}"] = f1(100 * (ss - cs) / ss), f1(100 * (sv - cv) / sv)
assert (v["gm_sys_24"], v["gm_sys_25"], v["gm_srv_24"], v["gm_srv_25"]) == ("52.2", "53.5", "48.2", "50.9")
v["fact_24"], v["fact_25"], v["fact_26"] = f1(o("receivables_sold_factoring", "first half of 2024")), f1(o("receivables_sold_factoring", "first half of 2025")), "nil"
assert o("receivables_sold_factoring", "first half of 2026") == 0
v["ar_rise_h1_26"] = n0(quarterly["2026Q2"]["accounts_receivable"] - quarterly["2025Q4"]["accounts_receivable"])
v["inv_q3_26"] = n0(quarterly["2026Q3"]["inventories"])
for y in ("2023", "2024", "2025"):
    div_ = -sum(quarterly[f"{y}Q{i}"]["dividend_paid"] for i in (1, 2, 3, 4))
    bb_ = -sum(quarterly[f"{y}Q{i}"]["purchase_treasury_shares"] for i in (1, 2, 3, 4))
    v[f"ret_div_{y[2:]}"], v[f"ret_bb_{y[2:]}"], v[f"ret_tot_{y[2:]}"] = n0(div_), n0(bb_), n0(div_ + bb_)
div_ = -sum(quarterly[f"2026Q{i}"]["dividend_paid"] for i in (1, 2, 3)); bb_ = -sum(quarterly[f"2026Q{i}"]["purchase_treasury_shares"] for i in (1, 2, 3))
v["ret_div_m9_26"], v["ret_bb_m9_26"], v["ret_tot_m9_26"] = n0(div_), n0(bb_), n0(div_ + bb_)
assert div_ > 0 and bb_ > 0
v["service_rise_h1_26"] = v["h_service_rise_26"]

# (e) v10 tables: every cut of elsewhere's share (machine row in whole numbers, service row added), and the South Korea test on its own past
tg = "| Elsewhere's share, % | 2023 | 2024 | 2025 | 2026 |\n|---|---:|---:|---:|---:|\n"
tg += f"| Machine sales, whole year | {v['b_rest_share_fy23']} | {v['b_rest_share_fy24']} | {v['b_rest_share_fy25']} | {float(v['e_rest_ttm26_1']):.0f}* |\n"
tg += f"| All sales, whole year | no figure | {v['rest_share_24']} | {v['rest_share_25']} | {v['ttm_rest_share_jun26']}* |\n"
tg += "| All sales, first half | " + " | ".join(v[f"h_rest_share_{y}"] for y in ("23", "24", "25", "26")) + " |\n"
tg += "| All sales outside China, first half | " + " | ".join(v[f"exchina_rest_share_h1_{y}"] for y in ("2023", "2024", "2025", "2026")) + " |\n"
tg += f"| All sales outside China, second half | no figure | {v['exchina_rest_share_h2_2024']} | {v['exchina_rest_share_h2_2025']} | test 2 |\n"
tg += "| Service and upgrades, first half (rough) | no figure | " + " | ".join(v[f"imp_service_rest_share_{y}"] for y in ("2024", "2025", "2026")) + " |"
v["table_grid10"] = tg
tk = "| Year on year | Rise in sales outside China | South Korea's part |\n|---|---:|---:|\n"
tk += f"| First half of 2025 | €{v['kp_h1_2025_rise_bn']}bn | {v['kp_h1_2025']}% |\n"
tk += f"| Second half of 2025 | €{v['kp_h2_2025_rise_bn']}bn | too small to divide |\n"
tk += f"| First half of 2026 | €{v['kp_h1_2026_rise_bn']}bn | {v['kp_h1_2026']}% |\n"
tk += f"| Second half of 2026 | about €{v['h2_26_exc_rise_bn']}bn if guidance is met | test 1 |"
v["table_korea_test"] = tk
assert float(v["kp_h1_2026_rise_bn"]) == 3.5 and v["g10_gains_m"] == "3,490"

# ------------------------------------------------------------------ v11: after round 10
# (a) words the fact-checker could not match: FY2025 memory was flat, not "the reverse"; ASML's share of the three older classes by count
v["memory_fall_25_m"] = n0(enduse["2024"]["memory_systems"] - enduse["2025"]["memory_systems"])
assert 0 < enduse["2024"]["memory_systems"] - enduse["2025"]["memory_systems"] < 200
old_cls = [t for t in TECH if t[0] in ("ArF dry", "KrF", "i-line")]
assert len(old_cls) == 3
a_old, all_old = sum(t[3] for t in old_cls), sum(t[3] + t[4] + t[5] for t in old_cls)
v["asml_old_units"], v["all_old_units"], v["asml_old_share"] = str(int(a_old)), str(int(all_old)), f"{100 * a_old / all_old:.0f}"
assert v["asml_old_share"] == "36"
v["fact_25"] = f"{o('receivables_sold_factoring', 'first half of 2025'):,.1f}"
v["corr_korea_memory_pre26_lo"] = v["corr_korea_memory_pre26_lo"].replace("-", "\u2212")
# (b) South Korea's part of the rise outside China from every first-half base, and for full years (FY2025 on FY2024, from printed shares)
def kpart(a_, b_):
    ea, eb = exc_parts(a_), exc_parts(b_)
    return 100 * (eb["korea"] - ea["korea"]) / (eb["tot"] - ea["tot"]), 100 * (eb["taiwan"] - ea["taiwan"]) / (eb["tot"] - ea["tot"])
k24, t24 = kpart("H1 2024", "H1 2026"); k23, t23 = kpart("H1 2023", "H1 2026")
v["kp_from_h1_2024"], v["tp_from_h1_2024"], v["kp_from_h1_2023"] = f"{k24:.0f}", f"{t24:.0f}", f"{k23:.0f}"
fy_ex = {y: annual[y]["total_net_sales"] * (1 - conc[("china_share", y)] / 100) for y in ("2024", "2025")}
fy_k = {y: annual[y]["total_net_sales"] * conc[("south_korea_share", y)] / 100 for y in ("2024", "2025")}
fy_t = {y: annual[y]["total_net_sales"] * conc[("taiwan_share", y)] / 100 for y in ("2024", "2025")}
v["kp_fy25"] = f"{100 * (fy_k['2025'] - fy_k['2024']) / (fy_ex['2025'] - fy_ex['2024']):.0f}"
v["tp_fy25"] = f"{100 * (fy_t['2025'] - fy_t['2024']) / (fy_ex['2025'] - fy_ex['2024']):.0f}"
assert (v["kp_from_h1_2024"], v["kp_from_h1_2023"], v["kp_fy25"]) == ("49", "92", "34")
# (c) test 1 as a share: on guidance, with China at its first-half share, more than half the rise means South Korea above this share of second-half sales outside China
for frac, key in ((0.48, "lo"), (0.52, "hi")):
    v[f"test_k_share_{key}"] = f"{100 * (e25['korea'] + frac * rise_exc) / h2_exc_26:.0f}"
v["h2_25_korea_share_exc"] = f1(100 * e25["korea"] / e25["tot"])
# if South Korea only holds its first-half level in the second half
flat_k = 100 * (HY["H1 2026"]["korea"] - e25["korea"]) / rise_exc
v["test_k_if_flat"] = f"{flat_k:.0f}"
# a floor: below this rise in second-half sales outside China, test 1 is void (a share of a small rise is unstable)
v["test_k_floor_bn"] = "3"
assert float(v["h2_26_exc_rise_bn"]) > 3 * float(v["test_k_floor_bn"])
# a year-end lump to South Korea, all else in step: how large it must be to pass both tests
def lump_tests(extra_k):
    g = (h2_exc_26 - extra_k) / e25["tot"]               # everyone outside China grows by g, then South Korea gets the lump
    k26, r26 = e25["korea"] * g + extra_k, e25["rest"] * g
    return 100 * (k26 - e25["korea"]) / rise_exc, 100 * r26 / h2_exc_26
lump = next(x for x in range(0, 8000, 50) if lump_tests(x)[0] > 52)
v["lump_k_bn"] = f1(lump / 1000)
assert lump_tests(lump)[1] < float(v["test_exchina_lo"])          # the same lump also passes test 3 ("would pass tests 1 and 3")
v["lump_k_machines"] = f"{lump / (hm('2026H1', 'NXE')[1] / hm('2026H1', 'NXE')[0]):.0f}"
# a year-end delivery of €2bn to the United States, all else in step: test 2
g_us = (h2_exc_26 - 2000) / e25["tot"]
v["lump_us_test2"] = f1(100 * (e25["rest"] * g_us + 2000) / h2_exc_26)
assert float(v["lump_us_test2"]) > float(v["test_exchina_hi"])
# service is spread more evenly than machine sales: South Korea's share of first-half 2026 service outside China
v["service_korea_share_exc_26"] = f"{100 * IMP['2026']['korea'] / (IMP['2026']['total'] - IMP['2026']['china']):.0f}"
# the nearest rival inside test 1's band: Taiwan and South Korea grow in step, elsewhere flat in euros
tk25 = e25["korea"] + e25["taiwan"]
g_tk = (h2_exc_26 - e25["rest"]) / tk25
v["test_k_tk_instep"] = f1(100 * (e25["korea"] * g_tk - e25["korea"]) / rise_exc)
assert float(v["test_k_lo"]) <= float(v["test_k_tk_instep"]) <= float(v["test_k_hi"])
# if the second half grows in step (test 1 fails), South Korea's part of the whole year's rise outside China, FY2026 on FY2025
g_all = h2_exc_26 / e25["tot"]
k_fy26 = HY["H1 2026"]["korea"] + e25["korea"] * g_all
exc_fy26 = (HY["H1 2026"]["total"] - HY["H1 2026"]["china"]) + h2_exc_26
v["test_rest_instep_bn"] = f1(e25["rest"] * g_all / 1000)
v["kp_fy26_if_instep"] = f"{100 * (k_fy26 - fy_k['2025']) / (exc_fy26 - fy_ex['2025']):.0f}"
# South Korea's share of machine sales in each quarter of 2026: not one lump
v["q_korea_2026q1_"], v["q_korea_2026q2_"] = v["q_korea_2026q1"], v["q_korea_2026q2"]
# precision of test 2's own 2026 figure at guidance (shares of FY2026 to 0.05 of a point)
# (d) the United States: flat in the first half
v["h_us_m_2025_1"] = f"{HY['H1 2025']['total'] and hreg['2025H1']['United States']:,.1f}"
v["h_us_m_2026_1"] = f"{hreg['2026H1']['United States']:,.1f}"
assert abs(hreg["2026H1"]["United States"] - hreg["2025H1"]["United States"]) < 5
# (e) cash: returns against free cash flow, and the buy-back programme
v["ret_to_fcf_25"] = f"{100 * (int(v['ret_tot_25'].replace(',', ''))) / int(n0(annual['2025']['fcf_shown']).replace(',', '')):.0f}"
v["fcf_25_shown"] = n0(annual["2025"]["fcf_shown"])
v["ar_rise_q3_26"] = n0(quarterly["2026Q3"]["accounts_receivable"] - quarterly["2026Q2"]["accounts_receivable"])
v["fcf_5y_shown"] = n0(sum(annual[y]["fcf_shown"] for y in YEARS))
v["ni_5y"] = n0(sum(annual[y]["net_income"] for y in YEARS))
v["fcf_to_ni_5y_shown"] = f"{100 * sum(annual[y]['fcf_shown'] for y in YEARS) / sum(annual[y]['net_income'] for y in YEARS):.0f}"
assert v["fcf_to_ni_5y_shown"] == v["fcf_to_ni_5y"]
# (f) the grid, cut to the four rows that share a basis with the tests, dashes for no figure
tg = "| Elsewhere's share, % | 2023 | 2024 | 2025 | 2026 |\n|---|---:|---:|---:|---:|\n"
tg += f"| Machine sales, year | {v['b_rest_share_fy23']} | {v['b_rest_share_fy24']} | {v['b_rest_share_fy25']} | {float(v['e_rest_ttm26_1']):.0f}* |\n"
tg += "| All sales, first half | " + " | ".join(v[f"h_rest_share_{y}"] for y in ("23", "24", "25", "26")) + " |\n"
tg += "| Outside China, first half | " + " | ".join(v[f"exchina_rest_share_h1_{y}"] for y in ("2023", "2024", "2025", "2026")) + " |\n"
tg += f"| Outside China, second half | – | {v['exchina_rest_share_h2_2024']} | {v['exchina_rest_share_h2_2025']} | ? |"
v["table_grid11"] = tg
tk = "| Year on year | Rise outside China | South Korea's part |\n|---|---:|---:|\n"
tk += f"| First half of 2025 | €{v['kp_h1_2025_rise_bn']}bn | {v['kp_h1_2025']}% |\n"
tk += f"| Second half of 2025 | €{v['kp_h2_2025_rise_bn']}bn | – |\n"
tk += f"| First half of 2026 | €{v['kp_h1_2026_rise_bn']}bn | {v['kp_h1_2026']}% |\n"
tk += f"| Second half of 2026 | about €{v['h2_26_exc_rise_bn']}bn† | ? |"
v["table_korea_test11"] = tk

# ------------------------------------------------------------------ v12: a third test on end use (memory), the tests in one table, the record of all three
# machine sales by end use in every half-year: first halves exact (interim reports), second halves = full year (five-year table, exact millions) less the first half
EU = {}
for y in ("2023", "2024", "2025", "2026"):
    h = f"{y}H1"
    EU[f"H1 {y}"] = {"memory": hmix[(h, "end_use", "Memory")][1], "logic": hmix[(h, "end_use", "Logic")][1], "total": hmix[(h, "end_use", "Total")][1]}
    assert abs(EU[f"H1 {y}"]["memory"] + EU[f"H1 {y}"]["logic"] - EU[f"H1 {y}"]["total"]) < 0.25, y
for y in ("2023", "2024", "2025"):
    e = enduse[y]
    assert abs(e["memory_systems"] + e["logic_systems"] - sum(quarterly[f"{y}Q{i}"]["net_system_sales"] for i in (1, 2, 3, 4))) < 1, y
    EU[f"H2 {y}"] = {k: e[f"{k}_systems"] - EU[f"H1 {y}"][k] for k in ("memory", "logic")}
    EU[f"H2 {y}"]["total"] = EU[f"H2 {y}"]["memory"] + EU[f"H2 {y}"]["logic"]
# first halves of 2024 to 2026 equal the quarterly statements' machine sales
for y in ("2024", "2025", "2026"):
    assert abs(quarterly[f"{y}Q1"]["net_system_sales"] + quarterly[f"{y}Q2"]["net_system_sales"] - EU[f"H1 {y}"]["total"]) < 0.25, y
def mpart(a_, b_):
    d_tot = EU[b_]["total"] - EU[a_]["total"]
    return d_tot, 100 * (EU[b_]["memory"] - EU[a_]["memory"]) / d_tot
MP = {b_: mpart(a_, b_) for a_, b_ in (("H1 2023", "H1 2024"), ("H2 2023", "H2 2024"), ("H1 2024", "H1 2025"), ("H2 2024", "H2 2025"), ("H1 2025", "H1 2026"))}
assert MP["H1 2024"][0] < 0                                  # machine sales fell: no share of a rise
assert abs(MP["H2 2025"][0]) < 200                            # too small to divide
v["mp_h2_2024"], v["mp_h1_2025"], v["mp_h1_2026"] = (f"{MP[k][1]:.0f}" for k in ("H2 2024", "H1 2025", "H1 2026"))
v["mp_h2_2024_rise_bn"], v["mp_h1_2025_rise_bn"], v["mp_h1_2026_rise_bn"] = (f1(MP[k][0] / 1000) for k in ("H2 2024", "H1 2025", "H1 2026"))
v["mp_h2_2025_rise_bn"] = f1(MP["H2 2025"][0] / 1000)
assert (v["mp_h2_2024"], v["mp_h1_2025"], v["mp_h1_2026"]) == ("70", "20", "147")
v["h2_25_memory_m"], v["h2_25_sys_m"] = n0(EU["H2 2025"]["memory"]), n0(EU["H2 2025"]["total"])
v["mp_instep"] = f"{100 * EU['H2 2025']['memory'] / EU['H2 2025']['total']:.0f}"
v["h1_26_memory_share_sys"] = f"{100 * EU['H1 2026']['memory'] / EU['H1 2026']['total']:.0f}"
v["h2_25_memory_share_sys"] = v["mp_instep"]
assert int(v["mp_instep"]) < 50 < int(v["mp_h1_2026"])
# the second half of 2026 so far: the third quarter's machine sales against a year earlier
q3_sys_rise = quarterly["2026Q3"]["net_system_sales"] - quarterly["2025Q3"]["net_system_sales"]
v["q3_sys_rise_m"], v["q3_sys_rise_bn"] = n0(q3_sys_rise), f1(q3_sys_rise / 1000)
v["test_m_floor_bn"] = "2"
assert q3_sys_rise > 1000 * float(v["test_m_floor_bn"])
# on guidance: the fourth quarter at the midpoint of ASML's range, split between machines and service as the third quarter was (an assumption)
q4_mid = 1000 * float(v["guide_mid_bn"]) - sum(quarterly[f"2026Q{i}"]["total_net_sales"] for i in (1, 2, 3))   # the year at the guided midpoint less nine months
q4_sys = q4_mid * quarterly["2026Q3"]["net_system_sales"] / quarterly["2026Q3"]["total_net_sales"]
h2_sys_26 = quarterly["2026Q3"]["net_system_sales"] + q4_sys
rise_sys = h2_sys_26 - EU["H2 2025"]["total"]
v["h2_26_sys_bn"], v["h2_26_sys_rise_bn"] = f1(h2_sys_26 / 1000), f1(rise_sys / 1000)
need_m = EU["H2 2025"]["memory"] + 0.5 * rise_sys
v["test_m_need_bn"], v["test_m_need_share"] = f1(need_m / 1000), f"{100 * need_m / h2_sys_26:.0f}"
v["test_m_if_flat"] = f"{100 * (EU['H1 2026']['memory'] - EU['H2 2025']['memory']) / rise_sys:.0f}"
assert float(v["test_m_if_flat"]) < 50                       # memory holding its first-half level fails test 2
v["h1_26_memory_bn"] = f1(EU["H1 2026"]["memory"] / 1000)
v["q3_srv_26"], v["q3_srv_25"] = n0(quarterly["2026Q3"]["net_service_sales"]), n0(quarterly["2025Q3"]["net_service_sales"])
v["q3_gm_25"] = f1(quarterly["2025Q3"]["gross_margin_pct"])
# the three tests in one table, and their record
tt = "| Second half of 2026 | Fails | Undecided | Holds |\n|---|---:|---:|---:|\n"
tt += f"| 1. South Korea's part of the rise in sales outside China | below {v['test_k_lo']}% | {v['test_k_lo']}–{v['test_k_hi']}% | above {v['test_k_hi']}% |\n"
tt += "| 2. Memory's part of the rise in machine sales | 50% or less | – | above 50% |\n"
tt += f"| 3. Elsewhere's share of sales outside China | above {v['test_exchina_hi']}% | {v['test_exchina_lo']}–{v['test_exchina_hi']}% | below {v['test_exchina_lo']}% |"
v["table_tests12"] = tt
tr = "| Half-year | Test 1 | Test 2 | Test 3 |\n|---|---:|---:|---:|\n"
tr += f"| Second half of 2024 | – | {v['mp_h2_2024']}% | {v['exchina_rest_share_h2_2024']}% |\n"
tr += f"| First half of 2025 | {v['kp_h1_2025']}% | {v['mp_h1_2025']}% | {v['exchina_rest_share_h1_2025']}% |\n"
tr += f"| Second half of 2025 | – | – | {v['exchina_rest_share_h2_2025']}% |\n"
tr += f"| First half of 2026 | {v['kp_h1_2026']}% | {v['mp_h1_2026']}% | {v['exchina_rest_share_h1_2026']}% |\n"
tr += f"| Growth in step from 2025's second half | {v['kp_instep']}% | {v['mp_instep']}% | {v['exchina_rest_share_h2_2025']}% |"
v["table_record12"] = tr
v["q_memory_2026q1"], v["q_memory_2026q2"] = f"{me_s[-2]:.0f}", f"{me_s[-1]:.0f}"
assert QR[-2:] == ["2026Q1", "2026Q2"]
# lead chart: "Korea" as the short label
write_csv("chart_growth_h1_2026.csv", ["place", "label", "short", "change_in_net_sales_eur_m"],
          [[k, k, {"South Korea": "Korea"}.get(k, k), x] for k, x in G10.items()])

# ------------------------------------------------------------------ v13: after round 12
# (a) a year-end lump ON TOP of in-step growth (the wording "more to South Korea"): what it takes to pass tests 1 and 3,
#     and €2bn more to the United States on top of in-step growth
g_in = h2_exc_26 / e25["tot"]
def ontop(extra_k=0.0, extra_r=0.0):
    k26, r26 = e25["korea"] * g_in + extra_k, e25["rest"] * g_in + extra_r
    tot26 = h2_exc_26 + extra_k + extra_r
    return 100 * (k26 - e25["korea"]) / (tot26 - e25["tot"]), 100 * r26 / tot26
lump2 = next(x for x in range(0, 12000, 100) if ontop(extra_k=x)[0] > float(v["test_k_hi"]))       # rounded up to the next €0.1bn
assert ontop(extra_k=lump2)[1] < float(v["test_exchina_lo"])
v["lump_k_ontop_bn"] = f1(lump2 / 1000)
assert ontop(extra_k=lump2)[0] > float(v["test_k_hi"])
v["lump_k_ontop_machines"] = f"{lump2 / (hm('2026H1', 'NXE')[1] / hm('2026H1', 'NXE')[0]):.0f}"
v["lump_us_ontop_test3"] = f1(ontop(extra_r=2000)[1])
assert float(v["lump_us_ontop_test3"]) > float(v["test_exchina_hi"])
# (b) a measure with no base: South Korea's share of first-half sales outside China, 2023 to 2026
for y in ("2023", "2024", "2025", "2026"):
    d_ = HY[f"H1 {y}"]
    v[f"k_share_exc_h1_{y}"] = f1(100 * d_["korea"] / (d_["total"] - d_["china"]))
assert max(float(v[f"k_share_exc_h1_{y}"]) for y in ("2023", "2024", "2025")) == float(v["k_share_exc_h1_2024"])
v["k_share_exc_gap_24_26"] = f1(float(v["k_share_exc_h1_2026"]) - float(v["k_share_exc_h1_2024"]))
# (c) memory's share less South Korea's share of machine sales, each quarter (both whole percentages)
gaps = [int(b_) - int(a_) for a_, b_ in zip(ko_s, me_s)]
v["gap_mk_2024_lo"], v["gap_mk_2024_hi"] = str(min(gaps[:4])), str(max(gaps[:4]))
v["gap_mk_2026q1"], v["gap_mk_2026q2"] = str(gaps[-2]), str(gaps[-1])
v["gap_mk_2025_lo"], v["gap_mk_2025_hi"] = str(min(gaps[4:8])), str(max(gaps[4:8]))
assert QR[4] == "2025Q1" and QR[7] == "2025Q4"
assert QR[0] == "2024Q1" and gaps[-2:] == [6, 6] and (min(gaps[:4]), max(gaps[:4])) == (14, 21)
opp = sum(1 for i in range(1, len(QR)) if (ko_s[i] - ko_s[i - 1]) * (me_s[i] - me_s[i - 1]) < 0)
v["koreamemory_opposite_n"] = str(opp)
assert opp == 2
# (d) nine months of 2026 against nine months of 2025 (quarterly statements)
for y in ("2025", "2026"):
    qq = [quarterly[f"{y}Q{i}"] for i in (1, 2, 3)]
    ts, gp, oi = sum(q["total_net_sales"] for q in qq), sum(q["gross_profit"] for q in qq), sum(q["income_from_operations"] for q in qq)
    v[f"m9_sales_{y[2:]}"], v[f"m9_gm_{y[2:]}"], v[f"m9_opm_{y[2:]}"] = n0(ts), f1(100 * gp / ts), f1(100 * oi / ts)
# net cash at one date: 28 June 2026 (interim report, EU-IFRS)
v["net_cash_h26_bn"] = f1((o("cash_and_short_term_investments_interim") if False else int(v["cash_h26"].replace(",", ""))) / 1000 - float(v["debt_total_h26_bn"]))
# (e) what passing takes, as shares of second-half sales (on guidance; tests 1 and 2 are set on the rise, so these are equivalents)
v["test_m_need_share_1"] = f1(100 * need_m / h2_sys_26)
v["test_k_need_hold_bn"] = f1((e25["korea"] + 0.52 * rise_exc) / 1000)
v["test_m_if_flat_share_sales"] = f1(100 * EU["H1 2026"]["memory"] / h2_sys_26)
tp = "| Share of half-year sales, % | To pass in H2 2026† | H2 2025 | H1 2026 |\n|---|---:|---:|---:|\n"
v["test_k_share_hi_1"] = f1(100 * (e25["korea"] + 0.52 * rise_exc) / h2_exc_26)
v["test_k_share_lo_1"] = f1(100 * (e25["korea"] + 0.48 * rise_exc) / h2_exc_26)
tp += f"| 1. South Korea, of sales outside China | above {v['test_k_share_hi_1']} | {v['h2_25_korea_share_exc']} | {v['h1_26_korea_share_exc']} |\n"
tp += f"| 2. Memory, of machine sales | above {v['test_m_need_share_1']} | {f1(100 * EU['H2 2025']['memory'] / EU['H2 2025']['total'])} | {f1(100 * EU['H1 2026']['memory'] / EU['H1 2026']['total'])} |\n"
tp += f"| 3. Elsewhere, of sales outside China | below {v['test_exchina_lo']} | {v['exchina_rest_share_h2_2025']} | {v['exchina_rest_share_h1_2026']} |"
v["table_pass13"] = tp
tt = "| Second half of 2026 | Fails | Holds |\n|---|---:|---:|\n"
tt += f"| 1. South Korea's part of the rise in sales outside China | below {v['test_k_lo']}% | above {v['test_k_hi']}% |\n"
tt += "| 2. Memory's part of the rise in machine sales | 50% or less | above 50% |\n"
tt += f"| 3. Elsewhere's share of sales outside China | above {v['test_exchina_hi']}% | below {v['test_exchina_lo']}% |"
v["table_tests13"] = tt
tr = "| Half-year | South Korea | Memory | Elsewhere |\n|---|---:|---:|---:|\n"
tr += f"| Second half of 2024 | – | {v['mp_h2_2024']}% | {v['exchina_rest_share_h2_2024']}% |\n"
tr += f"| First half of 2025 | {v['kp_h1_2025']}% | {v['mp_h1_2025']}% | {v['exchina_rest_share_h1_2025']}% |\n"
tr += f"| Second half of 2025 | – | – | {v['exchina_rest_share_h2_2025']}% |\n"
tr += f"| First half of 2026 | {v['kp_h1_2026']}% | {v['mp_h1_2026']}% | {v['exchina_rest_share_h1_2026']}% |\n"
tr += f"| In step from the second half of 2025 | {v['kp_instep']}% | {v['mp_instep']}% | {v['exchina_rest_share_h2_2025']}% |"
v["table_record13"] = tr
# downloads for the two analytical tables (house rule: every table on the page has a file)
write_csv("table_elsewhere_share.csv", ["measure", "2023", "2024", "2025", "2026"],
          [["machine sales, whole year (2026: year to June, four quarterly shares weighted by sales)", v["b_rest_share_fy23"], v["b_rest_share_fy24"], v["b_rest_share_fy25"], f"{float(v['e_rest_ttm26_1']):.0f}"],
           ["all sales, first half"] + [v[f"h_rest_share_{y}"] for y in ("23", "24", "25", "26")],
           ["all sales outside China, first half"] + [v[f"exchina_rest_share_h1_{y}"] for y in ("2023", "2024", "2025", "2026")],
           ["all sales outside China, second half", "", v["exchina_rest_share_h2_2024"], v["exchina_rest_share_h2_2025"], ""]])
write_csv("table_tests_record.csv", ["half_year", "south_korea_pct_of_rise_in_sales_outside_china", "memory_pct_of_rise_in_machine_sales", "elsewhere_pct_of_sales_outside_china",
                                     "rise_in_sales_outside_china_eur_bn", "rise_in_machine_sales_eur_bn"],
          [["H2 2024", "", v["mp_h2_2024"], v["exchina_rest_share_h2_2024"], "", v["mp_h2_2024_rise_bn"]],
           ["H1 2025", v["kp_h1_2025"], v["mp_h1_2025"], v["exchina_rest_share_h1_2025"], v["kp_h1_2025_rise_bn"], v["mp_h1_2025_rise_bn"]],
           ["H2 2025", "", "", v["exchina_rest_share_h2_2025"], v["kp_h2_2025_rise_bn"], v["mp_h2_2025_rise_bn"]],
           ["H1 2026", v["kp_h1_2026"], v["mp_h1_2026"], v["exchina_rest_share_h1_2026"], v["kp_h1_2026_rise_bn"], v["mp_h1_2026_rise_bn"]],
           ["in step from H2 2025", v["kp_instep"], v["mp_instep"], v["exchina_rest_share_h2_2025"], "", ""]])
# the rise outside China: the exact figure and the sum of the rows as displayed differ by one (3,489.2 against 3,490)
v["g10_gains_bn"] = f1(gains / 1000)
# the lead chart: full label on every width (bars wrap their labels)
write_csv("chart_growth_h1_2026.csv", ["place", "label", "short", "change_in_net_sales_eur_m"],
          [[k, k, k, x] for k, x in G10.items()])

# ------------------------------------------------------------------ v14: after round 13
# (a) test 2 as a level: memory's share of second-half machine sales above its share in every half-year before 2026
MSH = {h: 100 * EU[h]["memory"] / EU[h]["total"] for h in EU}
pre26 = {h: x for h, x in MSH.items() if not h.endswith("2026")}
assert len(pre26) == 6
top_h = max(pre26, key=pre26.get)
assert top_h == "H1 2024"
v["test_m_level"] = f1(pre26[top_h])                                   # 41.8
v["test_m_level_half"] = "first half of 2024"
assert max(MSH, key=MSH.get) == "H1 2026" and len(MSH) == 7         # "the highest of the seven half-years since 2023"
v["mem_share_avg_pre26"] = f1(sum(pre26.values()) / len(pre26))        # six half-years, exact
v["mem_share_avg_q"] = f1(sum(me_s) / len(me_s))                        # ten quarters, whole percentages
for h in ("H1 2023", "H2 2023", "H1 2024", "H2 2024", "H1 2025", "H2 2025", "H1 2026"):
    v["msh_" + h.replace(" ", "_").lower()] = f1(MSH[h])
lev = float(v["test_m_level"])
assert float(v["msh_h2_2025"]) < lev and float(v["mem_share_avg_q"]) < lev and float(v["mem_share_avg_pre26"]) < lev < float(v["msh_h1_2026"])
# on guidance (the same second-half machine sales as before): the memory sales the level asks for, and memory flat at its first-half level
v["test_m_level_need_bn"] = f1(lev / 100 * h2_sys_26 / 1000)
v["test_m_level_if_flat"] = f1(100 * EU["H1 2026"]["memory"] / h2_sys_26)
assert float(v["test_m_level_if_flat"]) < lev
# a return to the ten-quarter average share would have passed the old test (memory above half the rise) but fails this one
old_need_share = 100 * need_m / h2_sys_26
assert old_need_share < float(v["mem_share_avg_q"]) < lev
# China inside test 2: machine sales shipped to China, second half of 2025 against the first half of 2026 (quarterly shares, so approximate)
ch_h2_25 = QP["2025Q3"]["eur"]["China"] + QP["2025Q4"]["eur"]["China"]
ch_h1_26 = QP["2026Q1"]["eur"]["China"] + QP["2026Q2"]["eur"]["China"]
ch_fall = ch_h2_25 - ch_h1_26
v["china_sys_h2_25_bn"], v["china_sys_h1_26_bn"], v["china_sys_fall_bn"] = f1(ch_h2_25 / 1000), f1(ch_h1_26 / 1000), f1(ch_fall / 1000)
# if all of that fall were logic machines that would otherwise have been sold, memory's share at the level line would be lifted by:
lift = lev - lev * h2_sys_26 / (h2_sys_26 + ch_fall)
v["test_m_china_lift"] = f"{lift:.0f}"
v["test_m_level_exchina"] = f1(lev * (h2_sys_26 + ch_fall) / h2_sys_26)
v["test_m_hi"] = v["test_m_level_exchina"]                                 # holds above: the level with China's fall taken out
v["test_m_hi_need_bn"] = f1(float(v["test_m_hi"]) / 100 * h2_sys_26 / 1000)
v["h1_26_memory_bn_1"] = f1(EU["H1 2026"]["memory"] / 1000)
# mechanical outcome: machine sales outside China grow in step from H2 2025, China stays at its first-half level,
# and (worst case for the test) everything shipped to China was logic, so memory grows with the rest
g_out = (h2_sys_26 - ch_h1_26) / (EU["H2 2025"]["total"] - ch_h2_25)
v["t2_instep_exchina"] = f1(100 * EU["H2 2025"]["memory"] * g_out / h2_sys_26)
assert lev < float(v["t2_instep_exchina"]) < float(v["test_m_hi"])         # undecided: growth in step cannot pass test 2

# (b) test 3 against both half-years: a year earlier, and the first half plus the smaller of the two second-half rises seen
r = {k: float(v[f"exchina_rest_share_{k}"]) for k in ("h1_2024", "h2_2024", "h1_2025", "h2_2025", "h1_2026")}
seas24, seas25 = r["h2_2024"] - r["h1_2024"], r["h2_2025"] - r["h1_2025"]
v["seas_rise_24"], v["seas_rise_25"] = f1(seas24), f1(seas25)
seas = min(seas24, seas25)
assert seas == seas25
base_a, base_b = r["h2_2025"], r["h1_2026"] + seas
v["test3_base_b"] = f1(base_b)                                             # 27.2
assert base_b < base_a
v["test3_hi"], v["test3_lo"] = f1(base_b + 1), f1(base_b - 1)              # 28.2 fails above, 26.2 holds below
assert float(v["test3_hi"]) < float(v["exchina_rest_share_h2_2025"])     # growth in step from H2 2025 fails test 3
# where outcomes land
v["t3_rest_flat_h2_25"] = f1(100 * e25["rest"] / h2_exc_26)              # elsewhere's sales unchanged on a year earlier
v["t3_rest_flat_h1_26"] = f1(100 * HY["H1 2026"]["rest"] / h2_exc_26)     # elsewhere at its first-half level
assert float(v["t3_rest_flat_h2_25"]) < float(v["test3_lo"])
# how fast elsewhere may grow on a year earlier and still hold (on guidance)
v["t3_rest_max_growth"] = f"{100 * (float(v['test3_lo']) / 100 * h2_exc_26 / e25['rest'] - 1):.0f}"
v["h2_26_exc_growth"] = f"{100 * (h2_exc_26 / e25['tot'] - 1):.0f}"
# the record of test 3's statistic, both halves
# lumps on top of growth in step, against the new lines
lump3 = next(x for x in range(0, 15000, 100) if ontop(extra_k=x)[0] > float(v["test_k_hi"]))
assert lump3 == lump2
v["lump_k_ontop_test3"] = f1(ontop(extra_k=lump3)[1])
pass
lump_k3 = next(x for x in range(0, 30000, 100) if ontop(extra_k=x)[1] < float(v["test3_lo"]))
v["lump_k_test3_bn"] = f1(lump_k3 / 1000)

# (c) test 1's guard: South Korea's share of machine sales in each of the third and fourth quarters of 2026 (the Q4 presentation shows both)
v["ko_q_avg"] = f1(sum(ko_s) / len(ko_s))                                  # 27.4
v["test1_guard"] = "28"
assert float(v["ko_q_avg"]) < int(v["test1_guard"])
guard_n = sum(1 for x in ko_s if x >= int(v["test1_guard"]))
v["test1_guard_n"] = str(guard_n)
assert guard_n == 4
v["ko_2025q3"], v["ko_2025q4"] = f"{ko_s[6]:.0f}", f"{ko_s[7]:.0f}"
assert QR[6] == "2025Q3" and ko_s[6] < 28 and ko_s[7] < 28

# (d) the upgrades account: service and upgrades in the rise of 2026 so far
def qsum(y, key, qs=(1, 2, 3)):
    return sum(quarterly[f"{y}Q{i}"][key] for i in qs)
srv_rise9 = qsum("2026", "net_service_sales") - qsum("2025", "net_service_sales")
tot_rise9 = qsum("2026", "total_net_sales") - qsum("2025", "total_net_sales")
v["m9_srv_rise_m"], v["m9_tot_rise_m"], v["m9_srv_rise_pct"] = n0(srv_rise9), n0(tot_rise9), f"{100 * srv_rise9 / tot_rise9:.0f}"
v["m9_srv_26"], v["m9_srv_25"] = n0(qsum("2026", "net_service_sales")), n0(qsum("2025", "net_service_sales"))
v["m9_srv_growth"] = f"{100 * (qsum('2026', 'net_service_sales') / qsum('2025', 'net_service_sales') - 1):.0f}"
v["m9_sys_growth"] = f"{100 * (qsum('2026', 'net_system_sales') / qsum('2025', 'net_system_sales') - 1):.0f}"
assert int(v["m9_srv_growth"]) > int(v["m9_sys_growth"])

# (e) cash in 2026 and the balance sheet at 27 September 2026 (quarterly statements; flows are per quarter)
v["cfo_h1_26"] = n0(qsum("2026", "cash_from_operations", (1, 2)))
assert qsum("2026", "cash_from_operations", (1, 2)) < 0
capex9 = -(qsum("2026", "purchase_ppe") + qsum("2026", "purchase_intangibles"))
v["m9_capex_26"] = n0(capex9)
v["m9_fcf_26"] = n0(qsum("2026", "cash_from_operations") - capex9)
v["m9_buyback_26"] = n0(-qsum("2026", "purchase_treasury_shares"))
v["m9_div_26"] = n0(-qsum("2026", "dividend_paid"))
v["m9_returns_26"] = n0(-qsum("2026", "purchase_treasury_shares") - qsum("2026", "dividend_paid"))
v["cash_sti_q3_26"] = n0(q3["cash_and_equivalents"] + q3["short_term_investments"])
assert v["cash_sti_q3_26"] == v["cash_q3_26"]
v["cl_non_q3_26_bn"], v["cl_non_q2_26_bn"] = f1(q3["contract_liabilities_noncurrent"] / 1000), f1(quarterly["2026Q2"]["contract_liabilities_noncurrent"] / 1000)
v["q4_guide_lo"], v["q4_guide_hi"], v["q4_guide_gm"] = v["guide_q4_lo"], v["guide_q4_hi"], f"{o('guidance_q4_2026_gross_margin'):.0f}"
# Q4 guidance against nine months and the full-year range (ASML's own figures must agree)
assert abs(float(v["guide_lo"]) * 1000 - qsum("2026", "total_net_sales") - 14200) < 100

# (f) class chart: on phones one number under each class (the subtitle explains it)
write_csv("chart_classes_2025.csv", ["class", "label", "short", "share_of_asml_system_sales_pct", "asml_units", "canon_and_nikon_units"],
          [[r_["class"], r_["label"], r_["short"].split("|")[0] + "|" + r_["canon_and_nikon_units"], r_["share_of_asml_system_sales_pct"], r_["asml_units"], r_["canon_and_nikon_units"]]
           for r_ in rows("chart_classes_2025.csv")])

# (g) the tests and their record, v14
tt = "| Second half of 2026 | Fails | Holds |\n|---|---:|---:|\n"
tt += f"| 1. South Korea's part of the rise in sales outside China | below {v['test_k_lo']}% | above {v['test_k_hi']}%* |\n"
tt += f"| 2. Memory's share of machine sales | {v['test_m_level']}% or less | above {v['test_m_hi']}% |\n"
tt += f"| 3. Elsewhere's share of sales outside China | above {v['test3_hi']}% | below {v['test3_lo']}% |"
v["table_tests14"] = tt
tp = "| % of half-year sales | To pass in H2 2026† | H2 2025 | H1 2026 |\n|---|---:|---:|---:|\n"
tp += f"| 1. South Korea, of sales outside China | above {v['test_k_share_hi_1']} | {v['h2_25_korea_share_exc']} | {v['h1_26_korea_share_exc']} |\n"
tp += f"| 2. Memory, of machine sales | above {v['test_m_hi']} | {v['msh_h2_2025']} | {v['msh_h1_2026']} |\n"
tp += f"| 3. Elsewhere, of sales outside China | below {v['test3_lo']} | {v['exchina_rest_share_h2_2025']} | {v['exchina_rest_share_h1_2026']} |"
v["table_pass14"] = tp
tr = "| Half | S. Korea | Memory | Elsewhere |\n|---|---:|---:|---:|\n"
tr += f"| H1 2023 | – | {v['msh_h1_2023']} | {v['exchina_rest_share_h1_2023']} |\n"
tr += f"| H2 2023 | – | {v['msh_h2_2023']} | – |\n"
tr += f"| H1 2024 | – | {v['msh_h1_2024']} | {v['exchina_rest_share_h1_2024']} |\n"
tr += f"| H2 2024 | – | {v['msh_h2_2024']} | {v['exchina_rest_share_h2_2024']} |\n"
tr += f"| H1 2025 | {v['kp_h1_2025']} | {v['msh_h1_2025']} | {v['exchina_rest_share_h1_2025']} |\n"
tr += f"| H2 2025 | – | {v['msh_h2_2025']} | {v['exchina_rest_share_h2_2025']} |\n"
tr += f"| H1 2026 | {v['kp_h1_2026']} | {v['msh_h1_2026']} | {v['exchina_rest_share_h1_2026']} |"
v["table_record14"] = tr
write_csv("table_tests_record.csv", ["half_year", "south_korea_pct_of_rise_in_sales_outside_china", "memory_pct_of_machine_sales", "elsewhere_pct_of_sales_outside_china",
                                     "rise_in_sales_outside_china_eur_bn"],
          [["H1 2023", "", v["msh_h1_2023"], v["exchina_rest_share_h1_2023"], ""],
           ["H2 2023", "", v["msh_h2_2023"], "", ""],
           ["H1 2024", "", v["msh_h1_2024"], v["exchina_rest_share_h1_2024"], ""],
           ["H2 2024", "", v["msh_h2_2024"], v["exchina_rest_share_h2_2024"], ""],
           ["H1 2025", v["kp_h1_2025"], v["msh_h1_2025"], v["exchina_rest_share_h1_2025"], v["kp_h1_2025_rise_bn"]],
           ["H2 2025", "", v["msh_h2_2025"], v["exchina_rest_share_h2_2025"], v["kp_h2_2025_rise_bn"]],
           ["H1 2026", v["kp_h1_2026"], v["msh_h1_2026"], v["exchina_rest_share_h1_2026"], v["kp_h1_2026_rise_bn"]]])


# ------------------------------------------------------------------ v15: after round 14
from decimal import Decimal, ROUND_HALF_UP
def n0u(x):  # whole millions, halves rounded up (as a reader would)
    return f"{int(Decimal(str(round(x, 4))).quantize(Decimal('1'), rounding=ROUND_HALF_UP)):,}"
v["m9_buyback_26"] = n0u(-qsum("2026", "purchase_treasury_shares"))       # 6,148.5 -> 6,149
v["m9_div_26"] = n0u(-qsum("2026", "dividend_paid"))
v["cfo_h1_26_abs"] = n0u(-qsum("2026", "cash_from_operations", (1, 2)))
v["buyback_prog_bn"] = f"{o('buyback_programme'):.0f}"
# test 3: holds below the first half plus the smaller second-half rise, fails above the first half plus the larger one
v["test3_lo"] = f1(r["h1_2026"] + min(seas24, seas25))                    # 27.2
v["test3_hi"] = f1(r["h1_2026"] + max(seas24, seas25))                    # 30.3
assert (v["test3_lo"], v["test3_hi"]) == ("27.2", "30.3")
assert float(v["test3_hi"]) < float(v["exchina_rest_share_h2_2025"])     # growth in step from H2 2025 still fails
v["t3_rest_max_growth"] = f"{100 * (float(v['test3_lo']) / 100 * h2_exc_26 / e25['rest'] - 1):.0f}"
v["lump_k_ontop_test3"] = f1(ontop(extra_k=lump2)[1])
assert float(v["lump_k_ontop_test3"]) < float(v["test3_lo"])              # a Korean lump on top of in-step growth would pass test 3
# test 2: the gap between its two lines
v["test3_band"] = {"3.1": "about three"}[f1(float(v["test3_hi"]) - float(v["test3_lo"]))]
v["test_m_gap"] = f1(float(v["test_m_hi"]) - float(v["test_m_level"]))     # 6.5
# with China's mix of logic and memory unchanged between the halves, in-step growth outside China gives at most this
best = max(100 * ((EU["H2 2025"]["memory"] - f * ch_h2_25) * g_out + f * ch_h1_26) / h2_sys_26
           for f in [i / 100 for i in range(0, 84)])
assert abs(best - float(v["t2_instep_exchina"])) < 0.05                     # the all-logic case is the maximum
# test 1 in shares: passing allows South Korea's share of sales outside China to fall from its first-half level
assert float(v["test_k_share_hi_1"]) < float(v["h1_26_korea_share_exc"])
# the first half of 2024: sales outside China fell
v["exc_fall_h1_2024_bn"] = f1(-(exc_parts("H1 2024")["tot"] - (HY["H1 2023"]["total"] - HY["H1 2023"]["china"])) / 1000)
assert exc_parts("H1 2024")["tot"] < HY["H1 2023"]["total"] - HY["H1 2023"]["china"]
# receivables in the third quarter of 2026
v["ar_q4_25_bn"], v["ar_q3_26_bn"] = f1(quarterly["2025Q4"]["accounts_receivable"] / 1000), f1(quarterly["2026Q3"]["accounts_receivable"] / 1000)
v["ar_rise_q3_26_bn"] = f1((quarterly["2026Q3"]["accounts_receivable"] - quarterly["2026Q2"]["accounts_receivable"]) / 1000)
assert quarterly["2026Q3"]["accounts_receivable"] > 3 * quarterly["2025Q4"]["accounts_receivable"]
# EUV against stated capacity: first-half standard EUV machines at an annual rate
v["h_nxe_annual_rate"] = str(2 * int(v["h_nxe_units_26"]))
# class chart on phones: say what each number is
lab = {"EUV": "EUV|none reported", "ArF immersion": "ArF imm.|Nikon sold 0"}
write_csv("chart_classes_2025.csv", ["class", "label", "short", "share_of_asml_system_sales_pct", "asml_units", "canon_and_nikon_units"],
          [[r_["class"], r_["label"], lab.get(r_["class"], r_["short"].split("|")[0] + "|rivals sold " + r_["canon_and_nikon_units"]), r_["share_of_asml_system_sales_pct"], r_["asml_units"], r_["canon_and_nikon_units"]]
           for r_ in rows("chart_classes_2025.csv")])
# tables, v15
tt = "| Second half of 2026 | Fails | Holds |\n|---|---:|---:|\n"
tt += f"| 1. South Korea's part of the rise in sales outside China | below {v['test_k_lo']}% | above {v['test_k_hi']}%* |\n"
tt += f"| 2. Memory's share of machine sales | {v['test_m_level']}% or less | above {v['test_m_hi']}% |\n"
tt += f"| 3. Elsewhere's share of sales outside China | above {v['test3_hi']}% | below {v['test3_lo']}% |"
v["table_tests15"] = tt
tr = "| Half | S. Korea | Memory | Elsewhere |\n|---|---:|---:|---:|\n"
tr += f"| H1 2023 | – | {v['msh_h1_2023']} | {v['exchina_rest_share_h1_2023']} |\n"
tr += f"| H2 2023 | – | {v['msh_h2_2023']} | – |\n"
tr += f"| H1 2024 | fall | {v['msh_h1_2024']} | {v['exchina_rest_share_h1_2024']} |\n"
tr += f"| H2 2024 | – | {v['msh_h2_2024']} | {v['exchina_rest_share_h2_2024']} |\n"
tr += f"| H1 2025 | {v['kp_h1_2025']} | {v['msh_h1_2025']} | {v['exchina_rest_share_h1_2025']} |\n"
tr += f"| H2 2025 | – | {v['msh_h2_2025']} | {v['exchina_rest_share_h2_2025']} |\n"
tr += f"| H1 2026 | {v['kp_h1_2026']} | {v['msh_h1_2026']} | {v['exchina_rest_share_h1_2026']} |"
v["table_record15"] = tr
write_csv("table_tests_record.csv", ["half_year", "south_korea_pct_of_rise_in_sales_outside_china", "memory_pct_of_machine_sales", "elsewhere_pct_of_sales_outside_china",
                                     "rise_in_sales_outside_china_eur_bn"],
          [["H1 2023", "", v["msh_h1_2023"], v["exchina_rest_share_h1_2023"], ""],
           ["H2 2023", "", v["msh_h2_2023"], "", ""],
           ["H1 2024", "fall", v["msh_h1_2024"], v["exchina_rest_share_h1_2024"], "-" + v["exc_fall_h1_2024_bn"]],
           ["H2 2024", "", v["msh_h2_2024"], v["exchina_rest_share_h2_2024"], ""],
           ["H1 2025", v["kp_h1_2025"], v["msh_h1_2025"], v["exchina_rest_share_h1_2025"], v["kp_h1_2025_rise_bn"]],
           ["H2 2025", "", v["msh_h2_2025"], v["exchina_rest_share_h2_2025"], v["kp_h2_2025_rise_bn"]],
           ["H1 2026", v["kp_h1_2026"], v["msh_h1_2026"], v["exchina_rest_share_h1_2026"], v["kp_h1_2026_rise_bn"]]])
# a small table for 2026 so far (house rule: every table has a download)
m9 = [["Net sales, €m", v["m9_sales_25"], v["m9_sales_26"]],
      ["Gross margin, %", v["m9_gm_25"], v["m9_gm_26"]],
      ["Operating margin, %", v["m9_opm_25"], v["m9_opm_26"]],
      ["Service and upgrades, €m", v["m9_srv_25"], v["m9_srv_26"]]]
v["table_m9"] = "| First nine months | 2025 | 2026 |\n|---|---:|---:|\n" + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in m9)
write_csv("table_nine_months.csv", ["measure", "nine_months_2025", "nine_months_2026"], m9)

# ------------------------------------------------------------------ v16: after round 15
# (a) the standfirst: South Korea's first-half rise against ASML's whole first-half rise (differences of displayed millions)
v["h1_korea_rise_m"], v["h1_total_rise_m"] = v["h_d25_26_korea_m"], v["h_d25_26_total_m"]
assert G10["South Korea"] > int(v["h_d25_26_total_m"].replace(",", ""))          # "more than ASML's whole rise"
# (b) test 2 outside China: memory's share of machine sales outside China if a share f of China's machine sales was memory,
#     each half-year with quarterly ship-to data; the first half of 2026 is the highest only above a crossing value of f
HQ = {"H1 2024": ("2024Q1", "2024Q2"), "H2 2024": ("2024Q3", "2024Q4"), "H1 2025": ("2025Q1", "2025Q2"),
      "H2 2025": ("2025Q3", "2025Q4"), "H1 2026": ("2026Q1", "2026Q2")}
CHS = {h: QP[a]["eur"]["China"] + QP[b]["eur"]["China"] for h, (a, b) in HQ.items()}
def mem_out(h, f):
    return 100 * (EU[h]["memory"] - f * CHS[h]) / (EU[h]["total"] - CHS[h])
FS = (0.0, 0.25, 0.5)
write_csv("table_memory_outside_china.csv", ["half_year", "china_machine_sales_eur_m_approx"] + [f"memory_pct_of_machine_sales_outside_china_if_{int(100 * f)}pct_of_china_was_memory" for f in FS],
          [[h, f"{CHS[h]:.0f}"] + [f1(mem_out(h, f)) for f in FS] for h in HQ])
cross = next(i / 1000 for i in range(0, 1001) if all(mem_out("H1 2026", i / 1000) > mem_out(h, i / 1000) for h in HQ if h != "H1 2026"))
v["t2_cross_f"] = f"{100 * cross:.0f}"                                                # about 30
assert 25 <= 100 * cross <= 35
v["t2_out_h1_2024_f0"], v["t2_out_h1_2026_f0"] = f1(mem_out("H1 2024", 0)), f1(mem_out("H1 2026", 0))
assert mem_out("H1 2024", 0) > mem_out("H1 2026", 0)
# (c) test 3: the stricter of two seasonal bases. Holds below the first half times the smaller year-end ratio of shares
#     (and below first half plus the smaller rise); fails above first half plus the larger rise (and above the larger ratio)
rat24, rat25 = r["h2_2024"] / r["h1_2024"], r["h2_2025"] / r["h1_2025"]
v["seas_ratio_24"], v["seas_ratio_25"] = f"{rat24:.2f}", f"{rat25:.2f}"
lo_add, lo_rat = r["h1_2026"] + min(seas24, seas25), r["h1_2026"] * min(rat24, rat25)
hi_add, hi_rat = r["h1_2026"] + max(seas24, seas25), r["h1_2026"] * max(rat24, rat25)
v["test3_lo"] = f1(min(lo_add, lo_rat))                                                # 25.6
v["test3_hi"] = f1(max(hi_add, hi_rat))                                                # 30.3
assert (v["test3_lo"], v["test3_hi"]) == ("25.6", "30.3")
v["test3_lo_add"] = f1(lo_add)
v["test3_band"] = f1(float(v["test3_hi"]) - float(v["test3_lo"]))
assert float(v["test3_hi"]) < float(v["exchina_rest_share_h2_2025"])                  # growth in step from H2 2025 still fails
v["t3_rest_max_growth"] = f"{100 * (float(v['test3_lo']) / 100 * h2_exc_26 / e25['rest'] - 1):.0f}"
v["lump_k_ontop_test3"] = f1(ontop(extra_k=lump2)[1])
assert float(v["test3_lo"]) < float(v["lump_k_ontop_test3"]) < float(v["test3_hi"])  # the Korean lump on top no longer passes test 3: undecided
lump_k16 = next(x for x in range(0, 30000, 100) if ontop(extra_k=x)[1] < float(v["test3_lo"]))
v["lump_k_test3_bn"] = f1(lump_k16 / 1000)
assert lump_k16 > lump2
# (d) the objection: a swing back to Taiwan and logic (FY2025's rise; logic's machine count in the first half)
assert int(v["h_logic_units_26"]) > int(v["h_logic_units_25"]) and int(v["tp_fy25"]) > 50
v["h_logic_units_rise"] = str(int(v["h_logic_units_26"]) - int(v["h_logic_units_25"]))
# (e) return on equity: net income over the average of opening and closing shareholders' equity (year-end balance sheets)
EQ = {y: float(annual[y]["shareholders_equity"]) for y in ("2020", "2021", "2022", "2023", "2024") if annual[y].get("shareholders_equity") not in (None, "")}
EQ["2025"] = quarterly["2025Q4"]["total_equity"]
for y in YEARS:
    annual[y]["roe"] = 100 * annual[y]["net_income"] / ((EQ[str(int(y) - 1)] + EQ[y]) / 2)
v["roe_25"], v["roe_24"] = f1(annual["2025"]["roe"]), f1(annual["2024"]["roe"])
v["table_financials"] = ("| € million | " + " | ".join("FY" + y[2:] for y in YEARS) + " |\n|---|" + "---:|" * 5 + "\n" + "\n".join([
    group("Income (US GAAP)", [
        ("Machine sales", "systems", n0), ("Service and upgrades", "service", n0), ("Total net sales", "total_net_sales", n0),
        ("Gross margin, %", "gross_margin_pct", f1), ("R&D costs", "rd_costs", lambda x: n0(-x)),
        ("Operating income", "income_from_operations", n0), ("Operating margin, %", "op_margin", f1), ("Net income", "net_income", n0),
        ("Return on equity, %", "roe", f1), ("Earnings per share, €", "eps_basic", eps)]),
    group("Machines and orders (ASML's measures)", [
        ("Lithography machines sold", "litho_units", n0), ("Net bookings", "net_bookings", n0)]),
    group("Cash", [
        ("Cash from operations", "cash_from_operations", n0), ("Capital spending", "capex_ppe_and_intangibles", lambda x: n0(-x)),
        ("Free cash flow", "fcf_shown", n0)])]))
FIN16 = FIN[:9] + [("Return on equity, %", "roe", f1)] + FIN[9:]
write_csv("financials_five_years.csv", ["item"] + [f"FY{y}" for y in YEARS], [[lab] + [fn(annual[y][k]).replace(",", "") for y in YEARS] for lab, k, fn in FIN16])
# (f) margins in 2026: guidance through the year, and operating costs growing more slowly than sales (nine months)
def ov(key, period):
    return int(o(key, period))
v["gm_guide_jan_lo"], v["gm_guide_jan_hi"] = str(ov("guidance_2026_gross_margin_low", "issued 28 Jan 2026")), str(ov("guidance_2026_gross_margin_high", "issued 28 Jan 2026"))
v["gm_guide_jul_lo"], v["gm_guide_jul_hi"] = str(ov("guidance_2026_gross_margin_low", "issued 15 Jul 2026")), str(ov("guidance_2026_gross_margin_high", "issued 15 Jul 2026"))
v["gm_guide_oct"] = str(ov("guidance_2026_gross_margin", "issued 14 Oct 2026"))
m9 = {}
for y in ("2025", "2026"):
    qq = [quarterly[f"{y}Q{i}"] for i in (1, 2, 3)]
    m9[y] = {k: sum(q[k] for q in qq) for k in ("total_net_sales", "rd_costs", "sga_costs", "gross_profit", "income_from_operations")}
opex_g = 100 * ((m9["2026"]["rd_costs"] + m9["2026"]["sga_costs"]) / (m9["2025"]["rd_costs"] + m9["2025"]["sga_costs"]) - 1)
sales_g = 100 * (m9["2026"]["total_net_sales"] / m9["2025"]["total_net_sales"] - 1)
v["m9_opex_growth"], v["m9_sales_growth"] = f"{opex_g:.0f}", f"{sales_g:.0f}"
assert opex_g < sales_g
v["m9_opex_m_25"], v["m9_opex_m_26"] = n0(-(m9["2025"]["rd_costs"] + m9["2025"]["sga_costs"])), n0(-(m9["2026"]["rd_costs"] + m9["2026"]["sga_costs"]))

# (g) tables, v16: the tests with what holding means; the record table as in v15
tt = "| Second half of 2026 | Fails | Holds |\n|---|---:|---:|\n"
tt += f"| 1. South Korea's part of the rise in sales outside China | below {v['test_k_lo']}% | above {v['test_k_hi']}%* |\n"
tt += f"| 2. Memory's share of machine sales | {v['test_m_level']}% or less | above {v['test_m_hi']}% |\n"
tt += f"| 3. Elsewhere's share of sales outside China | above {v['test3_hi']}% | below {v['test3_lo']}% |"
v["table_tests16"] = tt

# ------------------------------------------------------------------ v17: after round 16
# (a) test 3 on one rule (points): holds below first half + the smaller year-end rise, fails above first half + the larger
v["test3_lo"], v["test3_hi"] = f1(lo_add), f1(hi_add)
assert (v["test3_lo"], v["test3_hi"]) == ("27.2", "30.3")
v["test3_band"] = f1(hi_add - lo_add)
# the ratio rule gives a band narrower than the rounding: shown as the reason it is not used (three decimals so it can be redone)
v["seas_ratio_24_3"], v["seas_ratio_25_3"] = f"{rat24:.3f}", f"{rat25:.3f}"
v["t3_ratio_lo"], v["t3_ratio_hi"] = f1(lo_rat), f1(hi_rat)
assert float(v["t3_ratio_hi"]) - float(v["t3_ratio_lo"]) < 0.5
v["t3_rest_max_growth"] = f"{100 * (float(v['test3_lo']) / 100 * h2_exc_26 / e25['rest'] - 1):.0f}"
# (b) the Korean lump on top of in-step growth: the exact crossing of test 1's line, to €0.1bn (bisection)
lo_, hi_ = 0.0, 12000.0
for _ in range(60):
    mid = (lo_ + hi_) / 2
    if ontop(extra_k=mid)[0] > float(v["test_k_hi"]): hi_ = mid
    else: lo_ = mid
v["lump_k_ontop_bn"] = f1(hi_ / 1000)                                  # 4.3
v["lump_k_ontop_test3"] = f1(ontop(extra_k=hi_)[1])
assert abs(ontop(extra_k=hi_)[1] - lo_add) < 0.1                       # lands on test 3's holding line
lump_k17 = next(x for x in range(0, 30000, 100) if ontop(extra_k=x)[1] < float(v["test3_lo"]))
v["lump_k_test3_bn"] = f1(lump_k17 / 1000)
# (c) the crossing share of China's purchases that were memory, to one decimal
v["t2_cross_f"] = f1(100 * cross)                                      # 29.3
# (d) the second-half machine sales assumed behind test 2's upper line
v["h2_sys_26_bn"] = f1(h2_sys_26 / 1000)
# (e) test 2 with China all logic and growth in step outside China: China's second-half machine sales below which test 2 passes
def t2_share(C):
    g = (h2_sys_26 - C) / (EU["H2 2025"]["total"] - ch_h2_25)
    return 100 * EU["H2 2025"]["memory"] * g / h2_sys_26
cpass = next(c for c in range(int(ch_h1_26), -1, -10) if t2_share(c) > float(v["test_m_hi"]))
v["t2_china_pass_bn"] = f1(cpass / 1000)
assert t2_share(ch_h1_26) < float(v["test_m_hi"])

# (f) lumps: the first-half rise in EUV machine sales (standard and High NA) and in EUV machine count
euv_rise = (hm("2026H1", "NXE")[1] + hm("2026H1", "EXE")[1]) - (hm("2025H1", "NXE")[1] + hm("2025H1", "EXE")[1])
euv_units = (hm("2026H1", "NXE")[0] + hm("2026H1", "EXE")[0]) - (hm("2025H1", "NXE")[0] + hm("2025H1", "EXE")[0])
v["h_euv_rise_m"], v["h_euv_units_rise"] = n0(euv_rise), f"{euv_units:.0f}"
assert euv_units == 7

# (g) the tests table after the v17 lines (round 17 found the table built before them); buy-backs from the reported nine-month column
tt = "| Second half of 2026 | Fails | Holds |\n|---|---:|---:|\n"
tt += f"| 1. South Korea's part of the rise in sales outside China | below {v['test_k_lo']}% | above {v['test_k_hi']}%* |\n"
tt += f"| 2. Memory's share of machine sales | {v['test_m_level']}% or less | above {v['test_m_hi']}% |\n"
tt += f"| 3. Elsewhere's share of sales outside China | above {v['test3_hi']}% | below {v['test3_lo']}% |"
v["table_tests17"] = tt
assert "below 27.2%" in tt
bb9, dv9 = o("purchase_treasury_shares_nine_months"), o("dividend_paid_nine_months")
assert abs(bb9 + qsum("2026", "purchase_treasury_shares")) < 0.5 and abs(dv9 + qsum("2026", "dividend_paid")) < 0.5
v["m9_buyback_26"], v["m9_div_26"], v["m9_returns_26"] = n0(bb9), n0(dv9), n0(bb9 + dv9)

# (h) FY2025 on FY2024: elsewhere's part of the rise outside China (why 34 + 78 exceeds 100)
fy_r = {y: fy_ex[y] - fy_k[y] - fy_t[y] for y in ("2024", "2025")}
v["rp_fy25"] = f"{100 * (fy_r['2025'] - fy_r['2024']) / (fy_ex['2025'] - fy_ex['2024']):.0f}"
assert fy_r["2025"] < fy_r["2024"] and int(v["kp_fy25"]) + int(v["tp_fy25"]) + int(v["rp_fy25"]) in (99, 100, 101)

# ------------------------------------------------------------------ v18: two tests (place and end use), derivations in a fold-out
# (a) test 1 at its holding line, read from the first half to the second (guidance midpoint, China at its first-half share):
#     South Korea's part of that sequential rise, from the one-decimal billions the page shows
x_h1_26 = HY["H1 2026"]["total"] - HY["H1 2026"]["china"]
v["h1_26_exc_bn"] = f1(x_h1_26 / 1000)
seq = (float(v["test_k_need_hold_bn"]) - float(v["h1_26_korea_bn"])) / (float(v["h2_26_exc_bn"]) - float(v["h1_26_exc_bn"]))
k_hold = e25["korea"] + 0.52 * rise_exc
seq_exact = (k_hold - HY["H1 2026"]["korea"]) / (h2_exc_26 - x_h1_26)
v["t1_seq_part"] = f"{100 * seq:.0f}"
assert abs(seq - seq_exact) < 0.02 and 0.28 < seq < 0.38                 # "about a third"
# (b) net cash at 27 September 2026, an estimate: cash and short-term investments less long-term debt less the current
#     debt of 28 June after the €1,000m repaid in the third quarter (the Q3 statements do not show the current part)
cur_est = int(v["cur_debt_h26"].replace(",", "")) - int(v["q3_debt_repaid"].replace(",", ""))
v["cur_debt_q3_est"] = n0(cur_est)
v["net_cash_q3_26_est"] = n0(int(v["cash_sti_q3_26"].replace(",", "")) - int(v["q3_ltd"].replace(",", "")) - cur_est)
assert v["net_cash_q3_26_est"] == "10,037"
# (c) memory's share of machine sales: the range over the seven half-years (how far an end use can swing)
v["msh_min"], v["msh_max"] = f1(min(MSH.values())), f1(max(MSH.values()))
assert (v["msh_min"], v["msh_max"]) == (v["msh_h1_2023"], v["msh_h1_2026"])
# test 2's upper line, redone from millions the page shows: the level times (second-half machine sales + China's fall) over second-half machine sales
v["h2_sys_26_m"], v["china_sys_fall_m"] = n0(h2_sys_26), n0(ch_fall)
hm_, fm_ = int(v["h2_sys_26_m"].replace(",", "")), int(v["china_sys_fall_m"].replace(",", ""))
assert f1(float(v["test_m_level"]) * (hm_ + fm_) / hm_) == v["test_m_hi"]
# ------------------------------------------------------------------ v19: after round 18
# (a) the first-half table's highlighted row is the measure the argument uses: South Korea's share of sales outside China
tf = "| First half, €m | 2023 | 2024 | 2025 | 2026 |\n|---|---:|---:|---:|---:|\n"
for lab, key in (("Taiwan", "taiwan"), ("South Korea", "korea"), ("China", "china"), ("Elsewhere", "rest"), ("Total", "total")):
    tf += f"| {lab} | " + " | ".join(hu(HY[h][key]) for h in FH) + " |\n"
tf += "| **South Korea, % of sales outside China** | " + " | ".join("**" + v[f"k_share_exc_h1_{h[-4:]}"] + "**" for h in FH) + " |"
v["table_first_halves"] = tf
# (b) test 1's failing line in euros, and what it asks of South Korea against the first half (from the one-decimal billions shown)
v["test_k_need_fail_bn"] = f1((e25["korea"] + 0.48 * rise_exc) / 1000)                       # 8.9
# round 19: the growth is quoted beside the millions it comes from (from the one-decimal billions it would read 25.4%, unrounded 25.8%)
k_fail_m = e25["korea"] + 0.48 * rise_exc
v["test_k_need_fail_m"], v["h1_26_korea_m"] = n0(k_fail_m), n0(HY["H1 2026"]["korea"])
v["t1_fail_k_growth"] = f"{100 * (int(v['test_k_need_fail_m'].replace(',', '')) / int(v['h1_26_korea_m'].replace(',', '')) - 1):.0f}"
assert v["t1_fail_k_growth"] == "26"
v["t1_exc_growth_h1_h2"] = f"{100 * (float(v['h2_26_exc_bn']) / float(v['h1_26_exc_bn']) - 1):.0f}"
assert int(v["t1_fail_k_growth"]) < int(v["t1_exc_growth_h1_h2"])
v["test_k_need_hold_share"] = f"{100 * float(v['test_k_need_hold_bn']) / float(v['h2_26_exc_bn']):.0f}"   # 42, from the billions shown
assert v["test_k_need_hold_share"] == "42" and float(v["test_k_need_hold_share"]) < float(v["h1_26_korea_share_exc"])
# (c) test 2's void rule: machine sales shipped to China in the second half (FY2026 yearly slide less Q1 and Q2) below this
assert v["t2_china_pass_bn"] == "1.5"
# (d) the older classes: rivals' KrF and i-line machines against ASML's (chart_older_machines.csv)
OM = {r_["fiscal_year"]: r_ for r_ in rows("chart_older_machines.csv")}
v["old_asml_23"], v["old_asml_25"] = OM["2023"]["asml"], OM["2025"]["asml"]
v["old_riv_23"] = str(int(OM["2023"]["canon"]) + int(OM["2023"]["nikon"]))
v["old_riv_25"] = str(int(OM["2025"]["canon"]) + int(OM["2025"]["nikon"]))
v["old_share_23"], v["old_share_25"] = f"{float(OM['2023']['asml_share_pct']):.0f}", f"{float(OM['2025']['asml_share_pct']):.0f}"
assert int(v["old_riv_25"]) > int(v["old_riv_23"]) and int(v["old_asml_25"]) < int(v["old_asml_23"])
assert v["old_share_23"] == f"{100 * int(v['old_asml_23']) / (int(v['old_asml_23']) + int(v['old_riv_23'])):.0f}"
# v20 words "the two classes where rivals are taking share": rivals' share of units rises in KrF and in i-line
# separately (each maker's own year), and not in ArF dry (Nikon the only rival reporting it).
_riv = {"KrF": ("krf", "krf"), "I-line": ("i_line", "i_line")}
for _t, (_ck, _nk) in _riv.items():
    _sh = []
    for _y in ("2023", "2025"):
        _r = canon[_y][_ck] + nikon[_y][_nk]
        _sh.append(_r / (_r + bd[_y]["units"][_t]))
    assert _sh[1] > _sh[0], (_t, _sh)
_sh = [nikon[_y]["arf_dry"] / (nikon[_y]["arf_dry"] + bd[_y]["units"]["ArF dry"]) for _y in ("2023", "2025")]
assert _sh[1] <= _sh[0], ("ArF dry", _sh)
# (e) prepayments beside cash: contract liabilities at 28 June (both parts) and the long-dated part at 27 September
v["cl_non_jun26_m"] = n0(o("contract_liabilities_noncurrent_interim"))       # the two parts are quoted separately (no total: rounding)
v["cl_non_q3_26_m"] = n0(q3["contract_liabilities_noncurrent"])
# (f) 2026 guidance against ASML's 2030 range (restated January 2026) and planned capacity
v["opp30_lo"], v["opp30_hi"] = f"{o('opportunity_2030_sales_low'):.0f}", f"{o('opportunity_2030_sales_high'):.0f}"
assert float(v["guide_lo"]) >= float(v["opp30_lo"])
# (h) class chart on phones: shorter second labels so neighbours do not run together at 320px (the subtitle says what they count)
CL = rows("chart_classes_2025.csv")
write_csv("chart_classes_2025.csv", ["class", "label", "short", "share_of_asml_system_sales_pct", "asml_units", "canon_and_nikon_units"],
          [[r_["class"], r_["label"], r_["short"].split("|")[0] + "|" + ("none" if r_["class"] == "EUV" else r_["canon_and_nikon_units"] + " sold"),
            r_["share_of_asml_system_sales_pct"], r_["asml_units"], r_["canon_and_nikon_units"]] for r_ in CL])
# (d2) the two tests, built after every line is final, and asserted against the values the text uses
tt = "| Second half of 2026 | Fails | Holds |\n|---|---:|---:|\n"
tt += f"| 1. South Korea's part of the rise in sales outside China | below {v['test_k_lo']}% | above {v['test_k_hi']}% |\n"
tt += f"| 2. Memory's share of machine sales | {v['test_m_level']}% or less | above {v['test_m_hi']}% |"
v["table_tests18"] = tt
v["table_tests19"] = tt.replace("| Second half of 2026 |", "| Second half of 2026, per cent |").replace("% |", " |").replace("%", "")
for frag in ("below 48 |", "above 52 |", "41.8 or less |", "above 48.3 |"):
    assert frag in v["table_tests19"] + "\n", frag
assert (v["test_k_lo"], v["test_k_hi"], v["test_m_level"], v["test_m_hi"]) == ("48", "52", "41.8", "48.3")
for frag in ("below 48%", "above 52%", "41.8% or less", "above 48.3%"):
    assert frag in tt
assert int(v["kp_instep"]) < int(v["test_k_lo"]) and float(v["mem_share_avg_q"]) < float(v["test_m_level"])     # in-step growth and an average share both fail
assert float(v["test_m_level"]) < float(v["t2_instep_exchina"]) < float(v["test_m_hi"])                    # China held, all logic: undecided
assert float(v["test_k_hi"]) < 100 * (e25["korea"] * g_in + float(v["lump_k_ontop_bn"]) * 1000 - e25["korea"]) / (h2_exc_26 + float(v["lump_k_ontop_bn"]) * 1000 - e25["tot"]) + 0.5
tr = "| Half-year | South Korea, % of the rise outside China | Memory, % of machine sales |\n|---|---:|---:|\n"
REC = [("H1 2023", "–", v["msh_h1_2023"]), ("H2 2023", "–", v["msh_h2_2023"]), ("H1 2024", "fall", v["msh_h1_2024"]),
       ("H2 2024", "–", v["msh_h2_2024"]), ("H1 2025", v["kp_h1_2025"], v["msh_h1_2025"]), ("H2 2025", "–", v["msh_h2_2025"]),
       ("H1 2026", v["kp_h1_2026"], v["msh_h1_2026"])]
tr += "\n".join(f"| {a} | {b} | {c} |" for a, b, c in REC)
v["table_record18"] = tr
v["table_record19"] = "| Half-year | Memory, % of machine sales |\n|---|---:|\n" + "\n".join("| " + a.replace(" ", "\u00a0") + f" | {c} |" for a, b, c in REC)
assert v["kp_h1_2025"] == "29" and v["kp_h1_2026"] == "77"
v["ar_multiple"] = f"{quarterly['2026Q3']['accounts_receivable'] / quarterly['2025Q4']['accounts_receivable']:.1f}"
assert max(float(c) for a, b, c in REC[:-1]) == float(v["test_m_level"])
write_csv("table_tests_record.csv", ["half_year", "south_korea_pct_of_rise_in_sales_outside_china", "memory_pct_of_machine_sales", "rise_in_sales_outside_china_eur_bn"],
          [[a, "" if b == "–" else b, c, {"H1 2024": "-" + v["exc_fall_h1_2024_bn"], "H1 2025": v["kp_h1_2025_rise_bn"], "H2 2025": v["kp_h2_2025_rise_bn"], "H1 2026": v["kp_h1_2026_rise_bn"]}.get(a, "")]
           for a, b, c in REC])

# ------------------------------------------------------------------ market value
price = rows("raw_asml_share_price.csv")
last = price[-1]
adm = rows("raw_asml_shares_admitted.csv")[-1]
shares = float(adm["shares_admitted_to_trading"])
close = float(last["close_eur"])
mv = shares * close / 1e9
v["price_date"] = last["date"]
d = last["date"].split("-")
MONTHS = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
v["price_date_long"] = f"{int(d[2])} {MONTHS[int(d[1])]} {d[0]}"
v["price_date_short"] = f"{int(d[2])} {MONTHS[int(d[1])][:3]} {d[0]}"
v["close"] = f"{close:,.2f}"
v["admitted_shares_m"] = f1(shares / 1e6)
v["market_value"] = f"{mv:.0f}"
v["wavg_shares_m"] = f1(o("weighted_average_shares_basic"))
v["market_value_wavg"] = f"{o('weighted_average_shares_basic') * close / 1e3:.0f}"

company = {
    "sector": "Chip-making equipment, Netherlands",
    "stats": [
        {"label": "Revenue", "value": f"€{v['sales_bn_25']}bn", "note": f"+{pct(A25['total_net_sales'], A24['total_net_sales']):.0f}% y/y"},
        {"label": "Net income", "value": f"€{A25['net_income'] / 1000:.1f}bn", "note": f"+{pct(A25['net_income'], A24['net_income']):.0f}% y/y"},
        {"label": "Op. margin", "value": f"{v['opm_25']}%", "note": f"+{v['opm_change_25']} pts y/y"},
        {"label": "Market value", "value": f"€{v['market_value_wavg']}bn", "note": f"at {v['price_date_short']}"},
    ],
    "revenue": {"labels": ["FY21", "FY25"], "values": [round(annual[y]["total_net_sales"] / 1000, 1) for y in YEARS],
                "range": f"€{v['sales_bn_21']}bn to €{v['sales_bn_25']}bn"},
    "mix": [{"name": "logic machines", "pct": int(v["logic_share_25"])}, {"name": "memory machines", "pct": int(v["memory_share_25"])},
            {"name": "service and upgrades", "pct": int(v["service_share_25_0"])}],
}

# ------------------------------------------------------------------ publication (run 18): the rise outside China as a
# reader gets it from the first-half table (total less China, 2026 less 2025, as displayed), not the sum of the rounded bars
_rows = {ln.split("|")[1].strip(): [int(c.strip().replace(",", "")) for c in ln.split("|")[2:6]]
         for ln in v["table_first_halves"].splitlines() if ln.startswith("| ") and ln.split("|")[1].strip() in ("Total", "China")}
_exc = [t - c for t, c in zip(_rows["Total"], _rows["China"])]
v["g10_exc_rise_m"] = n0(_exc[3] - _exc[2])                                                   # 15,210 - 11,721 = 3,489
assert v["g10_exc_rise_m"] == "3,489" and v["g10_gains_m"] == "3,490"
for _k, _place in (("g10_korea_gross_pct", "South Korea"), ("g10_taiwan_gross_pct", "Taiwan"), ("g10_rest_gross_pct", "Elsewhere")):
    assert v[_k] == f"{100 * G10[_place] / (_exc[3] - _exc[2]):.0f}", _k                     # shares unchanged on 3,489

# ------------------------------------------------------------------ run 54 (first improvement): the rivals in the first
# half of 2026, on calendar halves (January to June) for all three makers, from Canon's quarterly presentations and
# Nikon's quarterly business data (raw_canon_quarterly_units.csv, raw_nikon_quarterly_units.csv; parsed, not typed)
CQ = {(r["quarter"], r["class"]): r for r in rows("raw_canon_quarterly_units.csv")}
cq = lambda q, c: int(CQ[(q, c)]["units_in_quarter"])
for c in ("krf", "i_line"):                                        # Canon's quarters add to its published full year 2025
    assert sum(cq(f"2025Q{i}", c) for i in (1, 2, 3, 4)) == canon["2025"][c], c
NQ = {(r["fiscal_year"], r["months"], r["class"]): int(r["units"]) for r in rows("raw_nikon_quarterly_units.csv")}
for fy in ("2025", "2026"):                                        # Nikon's quarterly files agree with its full-year files
    for c in ("i_line", "krf", "arf_dry", "arf_immersion"):
        assert NQ[(f"year to March {fy}", "April to March", c)] == nikon[str(int(fy) - 1)][c], (fy, c)
def nikon_h1(y, c):
    """Nikon's units in January to June of calendar year y: January-March is the year to March y less April-December,
    April-June is April-September less July-September of the year to March y+1."""
    jan_mar = NQ[(f"year to March {y}", "April to March", c)] - NQ[(f"year to March {y}", "April to December", c)]
    apr_jun = NQ[(f"year to March {y + 1}", "April to September", c)] - NQ[(f"year to March {y + 1}", "July to September", c)]
    assert jan_mar >= 0 and apr_jun >= 0
    return jan_mar + apr_jun
HM = {(r["half_year"], r["item"]): int(r["units"]) for r in rows("raw_asml_halfyear_mix.csv") if r["group"] == "technology"}
CLS54 = [("ArF immersion", "ArF immersion", "arf_immersion"), ("ArF dry", "ArF dry", "arf_dry"), ("KrF", "KrF", "krf"), ("i-line", "I-line", "i_line")]
H54 = {}
for lab, akey, key in CLS54:
    for y in (2025, 2026):
        a = HM[(f"{y}H1", akey)]
        c = (cq(f"{y}Q1", key) + cq(f"{y}Q2", key)) if key in ("krf", "i_line") else None
        n = nikon_h1(y, key)
        H54[(lab, y)] = (a, c, n)
share54 = lambda a, c, n: 100 * a / (a + (c or 0) + n)
tbl54 = "| Machines sold | ASML | Canon | Nikon | ASML share, % |\n|---|---:|---:|---:|---:|\n"
csv54 = []
for lab, akey, key in CLS54:
    (a5, c5, n5), (a6, c6, n6) = H54[(lab, 2025)], H54[(lab, 2026)]
    cc = "n/r" if c5 is None else f"{c5} → {c6}"
    tbl54 += f"| {lab.replace('-', '\u2011')} | {a5} → {a6} | {cc} | {n5} → {n6} | {share54(a5, c5, n5):.0f} → {share54(a6, c6, n6):.0f} |\n"
    csv54 += [[lab, y, *H54[(lab, y)][:1], "" if H54[(lab, y)][1] is None else H54[(lab, y)][1], H54[(lab, y)][2],
               f"{share54(*H54[(lab, y)]):.1f}"] for y in (2025, 2026)]
# KrF and i-line together
old54 = {y: [sum(H54[(lab, y)][i] for lab in ("KrF", "i-line")) for i in range(3)] for y in (2025, 2026)}
for y in (2025, 2026):
    csv54.append(["KrF and i-line", y, *old54[y], f"{share54(*old54[y]):.1f}"])
a5, c5, n5 = old54[2025]; a6, c6, n6 = old54[2026]
tbl54 += f"| **KrF + i\u2011line** | {a5} → {a6} | {c5} → {c6} | {n5} → {n6} | {share54(a5, c5, n5):.0f} → {share54(a6, c6, n6):.0f} |"
v["table_units_h1"] = tbl54
write_csv("table_units_first_halves.csv", ["class", "year_january_to_june", "asml_units", "canon_units", "nikon_units", "asml_share_pct"], csv54)
k5, k6 = H54[("KrF", 2025)], H54[("KrF", 2026)]
i5, i6 = H54[("i-line", 2025)], H54[("i-line", 2026)]
v["h54_asml_krf_25"], v["h54_asml_krf_26"] = str(k5[0]), str(k6[0])
v["h54_canon_krf_25"], v["h54_canon_krf_26"] = str(k5[1]), str(k6[1])
v["h54_nikon_krf_25"], v["h54_nikon_krf_26"] = str(k5[2]), str(k6[2])
v["h54_krf_share_25"], v["h54_krf_share_26"] = f"{share54(*k5):.0f}", f"{share54(*k6):.0f}"
v["h54_old_share_25"], v["h54_old_share_26"] = f"{share54(*old54[2025]):.0f}", f"{share54(*old54[2026]):.0f}"
v["h54_asml_iline_25"], v["h54_asml_iline_26"] = str(i5[0]), str(i6[0])
v["h54_canon_iline_25"], v["h54_canon_iline_26"] = str(i5[1]), str(i6[1])
v["h54_iline_share_25"], v["h54_iline_share_26"] = f"{share54(*i5):.0f}", f"{share54(*i6):.0f}"
v["h54_asml_krf_rise"] = str(k6[0] - k5[0])
v["h54_rivals_krf_rise"] = str((k6[1] + k6[2]) - (k5[1] + k5[2]))
assert k6[0] - k5[0] > 3 * ((k6[1] + k6[2]) - (k5[1] + k5[2]))     # "far more than the rivals' rise"
# the full-year shares quoted earlier on the page (KrF and i-line together, FY2023 and FY2025) for the comparison
# Canon's projection for 2026, document by document
proj = [("January", cq("2025Q4", "krf") and int(CQ[("2025Q4", "krf")]["full_year_projection_this_document"]), int(CQ[("2025Q4", "i_line")]["full_year_projection_this_document"]))]
for q, mon in (("2026Q1", "April"), ("2026Q2", "July"), ("2026Q3", "October")):
    proj.append((mon, int(CQ[(q, "krf")]["full_year_projection_this_document"]), int(CQ[(q, "i_line")]["full_year_projection_this_document"])))
v["canon_proj_krf_jan"], v["canon_proj_krf_oct"] = str(proj[0][1]), str(proj[-1][1])
v["canon_proj_iline_jan"], v["canon_proj_iline_oct"] = str(proj[0][2]), str(proj[-1][2])
v["canon_proj_krf_max"] = str(max(p[1] for p in proj))
assert proj[-1][1] == min(p[1] for p in proj)                       # October's KrF projection is the lowest of the four
v["canon_9m_krf_26"] = str(sum(cq(f"2026Q{i}", "krf") for i in (1, 2, 3)))
v["canon_9m_krf_25"] = str(sum(cq(f"2025Q{i}", "krf") for i in (1, 2, 3)))
v["canon_q4_krf_implied"] = str(proj[-1][1] - int(v["canon_9m_krf_26"]))
v["canon_q4_krf_25"] = str(cq("2025Q4", "krf"))
v["h54_nikon_arfdry_25"], v["h54_nikon_arfdry_26"] = str(H54[("ArF dry", 2025)][2]), str(H54[("ArF dry", 2026)][2])
assert share54(*H54[("ArF dry", 2026)]) < share54(*H54[("ArF dry", 2025)])       # "its share fell"
assert all(18 <= round(share54(*H54[("i-line", y)])) <= 22 for y in (2025, 2026))  # "about a fifth"
assert int(v["old_share_25"]) < int(v["h54_old_share_26"]) < int(v["old_share_23"])   # "sits between the two"
assert abs(int(v["h54_old_share_25"]) - int(v["old_share_25"])) <= 1                 # "close to the full year"
# round 1 of the improvement: the rivals' side of the same numbers, value shares, and how much the counts can say
v["nikon_imm_fc_aug25"] = str(NQ[("year to March 2026", "forecast of 7 August 2025", "arf_immersion")])
v["nikon_imm_fc_nov25"] = str(NQ[("year to March 2026", "forecast of 6 November 2025", "arf_immersion")])
assert v["nikon_imm_fc_aug25"] == "3" and v["nikon_imm_fc_nov25"] == "0" and nikon["2025"]["arf_immersion"] == 0
v["canon_proj_krf_apr"], v["canon_proj_krf_jul"] = str(proj[1][1]), str(proj[2][1])
v["canon_krf_25_actual"] = str(int(canon["2025"]["krf"]))
v["canon_proj_krf_rise_pct"] = f"{100 * (proj[-1][1] / canon['2025']['krf'] - 1):.0f}"
# KrF and i-line share with Canon's i-line held at its 2025 first-half count: how much of the rise is Canon's i-line fall
_a6, _c6, _n6 = old54[2026]
v["h54_old_share_26_iline_held"] = f"{100 * _a6 / (_a6 + _c6 - H54[('i-line', 2026)][1] + H54[('i-line', 2025)][1] + _n6):.0f}"
# Fisher's exact test (two-sided) on ASML's count against the rivals' count, 2025 against 2026
from math import comb
def fisher2(a, b, c, d):
    n1, n2, k = a + b, c + d, a + c
    pr = lambda x: comb(n1, x) * comb(n2, k - x) / comb(n1 + n2, k)
    p0 = pr(a)
    return sum(pr(x) for x in range(max(0, k - n2), min(k, n1) + 1) if pr(x) <= p0 * (1 + 1e-9))
_k5, _k6 = H54[("KrF", 2025)], H54[("KrF", 2026)]
v["fisher_krf"] = f"{fisher2(_k5[0], _k5[1] + _k5[2], _k6[0], _k6[1] + _k6[2]):.2f}"
_o5, _o6 = old54[2025], old54[2026]
v["fisher_old"] = f"{fisher2(_o5[0], _o5[1] + _o5[2], _o6[0], _o6[1] + _o6[2]):.2f}"
# value: KrF and i-line in ASML's machine sales, first halves (interim report, € million)
HMV = {(r["half_year"], r["item"]): float(r["net_system_sales_eur_m"]) for r in rows("raw_asml_halfyear_mix.csv") if r["group"] == "technology"}
for y in (2025, 2026):
    old_eur = HMV[(f"{y}H1", "KrF")] + HMV[(f"{y}H1", "I-line")]
    v[f"h54_old_eur_{y}"] = n0(old_eur)
    v[f"h54_old_value_share_{y}"] = f1(100 * old_eur / HMV[(f"{y}H1", "Total")])
v["h54_krf_avg_eur_m_26"] = f1(HMV[("2026H1", "KrF")] / H54[("KrF", 2026)][0])
# round 3: one percentage point of the year's machine sales (first half exact plus the second half as used in test 2),
# the precision of a second-half China figure built from ASML's whole-percentage shares by place
_fy_sys = HMV[("2026H1", "Total")] + float(v["h2_sys_26_m"].replace(",", ""))
v["t2_china_band_bn"] = f1(0.01 * _fy_sys / 1000)
# round 2: Canon's whole projection, not only KrF
v["canon_proj_total_oct"] = str(proj[-1][1] + proj[-1][2])
v["canon_total_25_actual"] = str(int(canon["2025"]["total"]))
v["canon_iline_25_actual"] = str(int(canon["2025"]["i_line"]))
assert proj[-1][1] + proj[-1][2] < canon["2025"]["total"] and proj[-1][2] < canon["2025"]["i_line"]   # "fewer in all", "fewer i-line"
# one-sided Fisher p for the combined classes, so the direction is stated
def fisher1(a, b, c, d):
    n1, n2, k = a + b, c + d, a + c
    pr = lambda x: comb(n1, x) * comb(n2, k - x) / comb(n1 + n2, k)
    return sum(pr(x) for x in range(max(0, k - n2), a + 1))          # ASML's 2025 count this low or lower
v["fisher_old_one"] = f"{fisher1(_o5[0], _o5[1] + _o5[2], _o6[0], _o6[1] + _o6[2]):.2f}"
# Nikon's immersion machines: none in the eighteen months from April 2025 to September 2026, forecast unchanged
nk_imm = NQ[("year to March 2026", "April to March", "arf_immersion")] + NQ[("year to March 2027", "April to September", "arf_immersion")]
assert nk_imm == 0
assert nikon_h1(2025, "arf_immersion") > 0                           # its last ones came in January to March 2025
v["nikon_imm_jan_mar_25"] = str(NQ[("year to March 2025", "April to March", "arf_immersion")] - NQ[("year to March 2025", "April to December", "arf_immersion")])
v["nikon_arfi_forecast_nov"] = str(NQ[("year to March 2027", "forecast of 5 November 2026", "arf_immersion")])
assert v["nikon_arfi_forecast_nov"] == v["nikon_arfi_forecast"]
assert NQ[("year to March 2027", "forecast of 6 August 2026", "arf_immersion")] == int(v["nikon_arfi_forecast"])   # "in August and again in November 2026"

# "Where it is heading": three business scenarios for FY2026 to FY2028 (projection.py, added 24 December 2026)
import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import projection
projection.run(v)

os.makedirs(PIECE, exist_ok=True)
with open(os.path.join(PIECE, "values.json"), "w", encoding="utf-8") as f:
    json.dump(v, f, indent=1, sort_keys=True, ensure_ascii=False)
with open(os.path.join(PIECE, "company.json"), "w", encoding="utf-8") as f:
    json.dump(company, f, indent=1, ensure_ascii=False)
print(f"{len(v)} values written")
import sys
if "--print" in sys.argv:
    for k in sorted(v):
        if not k.startswith("table_"):
            print(f"  {k}: {v[k]}")

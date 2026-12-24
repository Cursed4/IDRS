"""ASML: three business scenarios (low, central, high) for FY2026 to FY2028 ("Where it is heading").

Called from analyse.py with its values dict, so a plain `python3 analysis/asml/analyse.py` rebuilds everything.
Reads only the raw files in docs/data/asml/ (see SOURCES.md) and writes:
  chart_projection_revenue.csv   total net sales, EUR bn: actuals FY2020-FY2025, then each scenario to FY2028
  chart_projection_margin.csv    operating margin, %: the same layout
  table_projection.csv           every scenario figure and every assumption, year by year
and adds pj_* keys to the values dict.

These are scenarios built from stated assumptions, not forecasts. They cover the business only:
no share price, no valuation.

The model (version 4, 24 December 2026), for FY2027 and FY2028:
  sales            = low-NA EUV machines x EUR 231.33m + immersion machines x EUR 83.29m (first-half 2026 prices)
                     + service and upgrades + the rest (High NA, older DUV, metrology)
  the rest         = FY2026's figure is what guidance leaves after the other three lines; later years: low case twice
                     its first-half 2026 level, high case its FY2026 level, central case midway
  gross margin     = low 51.3% (FY2023-24); central about 56% (ASML's FY2026 guidance); high on a straight line
                     joining the ends of ASML's two separate 2030 ranges (56% at EUR 44bn, 60% at EUR 60bn), held at
                     the ends (this pairing is the page's assumption, not ASML's)
  operating income = gross margin x sales - (R&D + SG&A), costs grown from FY2026
FY2026 is nine months reported plus ASML's fourth-quarter guidance of 14 Oct 2026.
"""
import csv
import os
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
DATA = os.path.join(ROOT, "docs", "data", "asml")
SC = ("low", "central", "high")
YEARS = (2026, 2027, 2028)


def r1(x):
    """Round half up to one decimal (as displayed)."""
    return float(Decimal(str(x)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))


def r0(x):
    return int(Decimal(str(x)).quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def rows(name):
    with open(os.path.join(DATA, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write(name, header, body):
    with open(os.path.join(DATA, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(body)


def run(v):
    annual = {int(r["fiscal_year"]): r for r in rows("raw_asml_annual.csv")}
    quarters = {r["quarter"]: r for r in rows("raw_asml_quarterly.csv")}
    mix = {(r["half_year"], r["group"], r["item"]): r for r in rows("raw_asml_halfyear_mix.csv")}
    units = {(int(r["fiscal_year"]), r["item"]): float(r["value"])
             for r in rows("raw_asml_breakdown.csv") if r["group"] == "units"}
    other = {}
    for r in rows("raw_asml_other.csv"):
        other.setdefault(r["key"], []).append((r["period"], r["value"]))

    def o(key, period=None):
        for p, x in other[key]:
            if period is None or p == period:
                return float(x)
        raise KeyError((key, period))

    # ---- inputs, all from the raw files ---------------------------------------------------------------
    q26 = [quarters[f"2026Q{i}"] for i in (1, 2, 3)]
    sales_9m = sum(float(q["total_net_sales"]) for q in q26)                      # EUR m
    opinc_9m = sum(float(q["income_from_operations"]) for q in q26)
    srv_9m = sum(float(q["net_service_sales"]) for q in q26)
    srv_q3 = float(quarters["2026Q3"]["net_service_sales"])
    q4_lo, q4_hi = o("guidance_q4_2026_sales_low") * 1000, o("guidance_q4_2026_sales_high") * 1000
    q4_sales = {"low": q4_lo, "central": (q4_lo + q4_hi) / 2, "high": q4_hi}
    q4_gm = o("guidance_q4_2026_gross_margin") / 100
    q4_opex = (o("guidance_q4_2026_rd_costs") + o("guidance_q4_2026_sga_costs")) * 1000
    opex_9m = -sum(float(q["rd_costs"]) + float(q["sga_costs"]) for q in q26)
    assert abs(o("guidance_2026_sales_low", "issued 14 Oct 2026") * 1000 - (sales_9m + q4_lo)) < 100   # FY guidance = 9M + Q4 guidance
    assert abs(o("guidance_2026_sales_high", "issued 14 Oct 2026") * 1000 - (sales_9m + q4_hi)) < 100

    def line(half, item):
        r = mix[(half, "technology", item)]
        return float(r["units"]), float(r["net_system_sales_eur_m"])
    nxe_h1_26, nxe_sales_h1_26 = line("2026H1", "NXE")
    arfi_h1_26, arfi_sales_h1_26 = line("2026H1", "ArF immersion")
    arfi_h1_25, _ = line("2025H1", "ArF immersion")
    price = round(nxe_sales_h1_26 / nxe_h1_26, 2)                                  # EUR m per low-NA EUV machine, as shown
    price_i = round(arfi_sales_h1_26 / arfi_h1_26, 2)                              # EUR m per immersion machine, as shown
    nxe_25 = o("nxe_systems_recognised", "FY2025")
    arfi_25 = units[(2025, "ArFi")]
    cap26, cap26_i = o("capacity_2026_low_na_euv"), o("capacity_2026_duv_immersion")
    cap_up27 = o("capacity_increase_2027") / 100
    cap_up28 = o("capacity_2028_further_increase_investigated") / 100
    euv_fall_24 = units[(2024, "EUV")] / units[(2023, "EUV")] - 1                 # all EUV machines, FY2023 -> FY2024
    srv = {y: sum(float(quarters[f"{y}Q{i}"]["net_service_sales"]) for i in (1, 2, 3, 4)) for y in (2023, 2024, 2025)}
    assert abs(srv[2024] - o("net_service_sales_ar", "FY2024")) < 1 and abs(srv[2025] - o("net_service_sales_ar", "FY2025")) < 1
    srv_g24, srv_g25 = round(srv[2024] / srv[2023] - 1, 3), round(srv[2025] / srv[2024] - 1, 3)   # as shown, one decimal of a per cent
    gm_2324 = float(annual[2024]["gross_margin_pct"]) / 100
    gm_26 = o("guidance_2026_gross_margin", "issued 14 Oct 2026") / 100           # "around 56%" for the full year
    assert float(annual[2023]["gross_margin_pct"]) == float(annual[2024]["gross_margin_pct"])
    opp_lo, opp_hi = o("opportunity_2030_sales_low") * 1000, o("opportunity_2030_sales_high") * 1000
    gm30_lo, gm30_hi = o("opportunity_2030_gross_margin_low") / 100, o("opportunity_2030_gross_margin_high") / 100
    opex = {y: -(float(annual[y]["rd_costs"]) + float(annual[y]["sga_costs"])) for y in annual}
    opex_g_2125 = round((opex[2025] / opex[2021]) ** (1 / 4) - 1, 3)               # yearly, FY2021 -> FY2025, as shown
    opex_g_24 = round(opex[2024] / opex[2023] - 1, 3)                              # FY2024, as shown
    opex_g_25 = round(opex[2025] / opex[2024] - 1, 3)
    opex_26 = r0(opex_9m + q4_opex)
    opex_g_26 = opex_26 / opex[2025] - 1

    def gm_line(sales):
        """A straight line joining the ends of ASML's two separate 2030 ranges (sales EUR 44bn to 60bn, gross margin
        56% to 60%): 56% at EUR 44bn, 60% at EUR 60bn, held at the ends. The pairing is this page's assumption."""
        x = min(max(sales, opp_lo), opp_hi)
        return gm30_lo + (x - opp_lo) / (opp_hi - opp_lo) * (gm30_hi - gm30_lo)

    # ---- assumptions ----------------------------------------------------------------------------------
    # FY2026, every case: 65 low-NA EUV machines (stated capacity), immersion at twice the first half,
    # service: nine months plus a fourth quarter equal to the third; the rest (High NA, older DUV, metrology)
    # is what is left of the guided total, so the cases differ in FY2026 only by the guidance range.
    srv_26 = r0(srv_9m + srv_q3)
    cap27, cap28_full = cap26 * (1 + cap_up27), cap26 * (1 + cap_up27) * (1 + cap_up28)
    cap27_i, cap28_i = cap26_i * (1 + cap_up27), cap26_i * (1 + cap_up27) * (1 + cap_up28)
    nxe = {
        "low": {2026: cap26, 2027: 2 * nxe_h1_26, 2028: r0(2 * nxe_h1_26 * (1 + euv_fall_24))},
        "central": {2026: cap26, 2027: r0(cap27), 2028: r0(cap26 * (1 + cap_up27) * (1 + cap_up28 / 2))},
        "high": {2026: cap26, 2027: r0(cap27), 2028: r0(cap28_full)},
    }
    arfi = {
        "low": {2026: 2 * arfi_h1_26, 2027: 2 * arfi_h1_26, 2028: 2 * arfi_h1_26},
        "central": {2026: 2 * arfi_h1_26, 2027: r0((2 * arfi_h1_26 + arfi_25) / 2), 2028: arfi_25},
        "high": {2026: 2 * arfi_h1_26, 2027: arfi_25, 2028: r0(cap27_i)},
    }
    g_srv = {"low": None, "central": srv_g24, "high": srv_g25}   # low: halfway back to FY2025's level in 2027, at it in 2028
    opex_g = {"low": opex_g_24, "central": opex_g_25, "high": opex_g_2125}

    rest_h1x2 = r0(2 * (float(mix[("2026H1", "technology", "Total")]["net_system_sales_eur_m"]) - nxe_sales_h1_26 - arfi_sales_h1_26))
    rest_c26 = sales_9m + q4_sales["central"] - cap26 * price - 2 * arfi_h1_26 * price_i - (srv_9m + srv_q3)

    # ---- the scenarios --------------------------------------------------------------------------------
    res = {}
    for s in SC:
        sales26 = sales_9m + q4_sales[s]
        op26 = opinc_9m + q4_gm * q4_sales[s] - q4_opex
        rest = sales26 - nxe[s][2026] * price - arfi[s][2026] * price_i - srv_26
        out = {2026: {"sales": sales26, "op": op26, "nxe": nxe[s][2026], "arfi": arfi[s][2026], "srv": srv_26,
                      "rest": rest, "opex": opex_26, "gm": None}}
        sv, ox = srv_26, opex_26
        for y in (2027, 2028):
            # every line in whole EUR millions, so the page's sums can be redone exactly
            sv = r0(sv * (1 + g_srv[s])) if s != "low" else {2027: r0((srv_26 + srv[2025]) / 2), 2028: r0(srv[2025])}[y]
            ox = r0(ox * (1 + opex_g[s]))
            rest_y = {"low": rest_h1x2, "central": r0((rest_h1x2 + r0(rest_c26)) / 2), "high": r0(rest)}[s]
            sales = r0(nxe[s][y] * price) + r0(arfi[s][y] * price_i) + sv + rest_y
            g = {"low": gm_2324, "central": gm_26, "high": round(gm_line(sales), 3)}[s]
            op = r0(g * sales) - ox
            out[y] = {"sales": sales, "op": op, "nxe": nxe[s][y], "arfi": arfi[s][y], "srv": sv, "rest": rest_y,
                      "opex": ox, "gm": g}
        res[s] = out

    def margin(d):
        """Operating margin in whole per cent, from operating income and sales in whole EUR millions as written to
        table_projection.csv (the page shows sales in EUR bn and the margin; the file lets a reader redo it)."""
        return r0(100 * r0(d["op"]) / r0(d["sales"]))

    for y in YEARS:
        assert res["low"][y]["sales"] <= res["central"][y]["sales"] <= res["high"][y]["sales"]
        assert margin(res["low"][y]) <= margin(res["central"][y]) <= margin(res["high"][y])

    # ---- chart files ----------------------------------------------------------------------------------
    hist_years = sorted(y for y in annual if y >= 2020)
    hist_m = {y: r0(100 * float(annual[y]["income_from_operations"]) / float(annual[y]["total_net_sales"])) for y in hist_years}
    body_s, body_m = [], []
    for y in hist_years + list(YEARS):
        if y in annual:
            a = r1(float(annual[y]["total_net_sales"]) / 1000)
            link = y == 2025
            body_s.append([y, a] + ([a, a, a] if link else ["", "", ""]))
            body_m.append([y, hist_m[y]] + ([hist_m[y]] * 3 if link else ["", "", ""]))
        else:
            body_s.append([y, ""] + [r1(res[s][y]["sales"] / 1000) for s in SC])
            body_m.append([y, ""] + [margin(res[s][y]) for s in SC])
    write("chart_projection_revenue.csv", ["fiscal_year", "actual", "low", "central", "high"], body_s)
    write("chart_projection_margin.csv", ["fiscal_year", "actual", "low", "central", "high"], body_m)

    tbl = []
    for s in SC:
        for y in YEARS:
            d = res[s][y]
            tbl.append([s, y, r0(d["sales"]), r0(d["op"]), margin(d), int(d["nxe"]), r0(d["nxe"] * price),
                        int(d["arfi"]), r0(d["arfi"] * price_i), r0(d["srv"]), r0(d["rest"]), r0(d["opex"]),
                        f"{100 * (q4_gm if d['gm'] is None else d['gm']):.1f}" + (" (Q4 only)" if d["gm"] is None else "")])
    write("table_projection.csv",
          ["scenario", "fiscal_year", "total_net_sales_eur_m", "income_from_operations_eur_m", "operating_margin_pct",
           "low_na_euv_machines", "low_na_euv_sales_eur_m", "immersion_machines", "immersion_sales_eur_m",
           "service_and_upgrades_eur_m", "rest_eur_m", "rd_plus_sga_eur_m", "gross_margin_pct_assumed"], tbl)

    # ---- values for the text ----------------------------------------------------------------------------
    pv = {}
    for s in SC:
        for y in YEARS:
            d = res[s][y]
            k = f"pj_{s[0]}{str(y)[2:]}"
            pv[k + "_sales"] = f"{r1(d['sales'] / 1000):.1f}"
            pv[k + "_op"] = f"{r1(d['op'] / 1000):.1f}"
            pv[k + "_margin"] = str(margin(d))
            pv[k + "_nxe"] = str(int(d["nxe"]))
            pv[k + "_arfi"] = str(int(d["arfi"]))
            pv[k + "_srv"] = f"{r1(d['srv'] / 1000):.1f}"
            pv[k + "_opex"] = f"{r1(d['opex'] / 1000):.1f}"
            if d["gm"] is not None:
                pv[k + "_gm"] = f"{100 * d['gm']:.1f}"
    c27 = res["central"][2027]
    pv["pj_c27_nxe_sales"] = f"{r1(c27['nxe'] * price / 1000):.1f}"
    pv["pj_c27_arfi_sales"] = f"{r1(c27['arfi'] * price_i / 1000):.1f}"
    pv["pj_c27_rest"] = f"{r1(c27['rest'] / 1000):.1f}"
    pv["pj_c27_gp"] = f"{r1(c27['gm'] * c27['sales'] / 1000):.1f}"
    # the worked example must add up as displayed
    parts = [float(pv[x]) for x in ("pj_c27_nxe_sales", "pj_c27_arfi_sales", "pj_c27_srv", "pj_c27_rest")]
    assert abs(sum(parts) - float(pv["pj_c27_sales"])) < 0.15, (parts, pv["pj_c27_sales"])
    assert abs(float(pv["pj_c27_gp"]) - float(pv["pj_c27_opex"]) - float(pv["pj_c27_op"])) < 0.15
    pv["pj_sales_9m"] = f"{r1(sales_9m / 1000):.1f}"
    pv["pj_q4_lo"], pv["pj_q4_hi"] = f"{q4_lo / 1000:.1f}", f"{q4_hi / 1000:.1f}"
    pv["pj_q4_gm"] = f"{100 * q4_gm:.0f}"
    pv["pj_q4_opex"] = f"{q4_opex / 1000:.1f}"
    pv["pj_price"] = f"{price:.1f}"
    pv["pj_price_i"] = f"{price_i:.1f}"
    # the worked example's machine lines, redone from the displayed prices
    assert f"{r1(round(price, 1) * res['central'][2027]['nxe'] / 1000):.1f}" == f"{r1(res['central'][2027]['nxe'] * price / 1000):.1f}"
    assert f"{r1(round(price_i, 1) * res['central'][2027]['arfi'] / 1000):.1f}" == f"{r1(res['central'][2027]['arfi'] * price_i / 1000):.1f}"
    pv["pj_nxe_h1_26"] = str(int(nxe_h1_26))
    pv["pj_nxe_sales_h1_26"] = f"{nxe_sales_h1_26:,.1f}"
    pv["pj_arfi_h1_26"], pv["pj_arfi_h1_25"] = str(int(arfi_h1_26)), str(int(arfi_h1_25))
    pv["pj_arfi_sales_h1_26"] = f"{arfi_sales_h1_26:,.1f}"
    pv["pj_arfi_25"] = str(int(arfi_25))
    pv["pj_nxe_25"] = str(int(nxe_25))
    pv["pj_cap26"], pv["pj_cap26_i"] = str(int(cap26)), str(int(cap26_i))
    pv["pj_cap_up27"] = f"{100 * cap_up27:.0f}"
    pv["pj_cap_up28"] = f"{100 * cap_up28:.0f}"
    pv["pj_cap_up28_half"] = f"{50 * cap_up28:.0f}"
    pv["pj_cap27"], pv["pj_cap27_i"] = f"{cap27:.1f}", f"{cap27_i:.0f}"
    pv["pj_cap28"], pv["pj_cap28_i"] = f"{cap28_full:.1f}", f"{cap28_i:.1f}"
    pv["pj_euv_fall_24"] = f"{-100 * euv_fall_24:.0f}"
    pv["pj_euv_23"], pv["pj_euv_24"] = str(int(units[(2023, "EUV")])), str(int(units[(2024, "EUV")]))
    pv["pj_srv_9m"] = f"{r1(srv_9m / 1000):.1f}"
    pv["pj_srv_q3"] = f"{r1(srv_q3 / 1000):.1f}"
    pv["pj_srv_26"] = f"{r1(srv_26 / 1000):.1f}"
    pv["pj_srv_g24"], pv["pj_srv_g25"] = f"{100 * srv_g24:.1f}", f"{100 * srv_g25:.1f}"
    pv["pj_srv_q3_g"] = f"{100 * (srv_q3 / float(quarters['2025Q3']['net_service_sales']) - 1):.0f}"
    pv["pj_rest_26_c"] = f"{r1(res['central'][2026]['rest'] / 1000):.1f}"
    pv["pj_rest_h1_26"] = f"{r1((float(mix[('2026H1', 'technology', 'Total')]['net_system_sales_eur_m']) - nxe_sales_h1_26 - arfi_sales_h1_26) / 1000):.1f}"
    # what the guided FY2026 total implies for the second half (the split by line is unknown until the FY2026 report)
    h1_sys = float(mix[("2026H1", "technology", "Total")]["net_system_sales_eur_m"])
    h2_sys_c = sales_9m + q4_sales["central"] - srv_26 - h1_sys
    pv["pj_h1_sys"] = f"{r1(h1_sys / 1000):.1f}"
    pv["pj_h2_sys_c"] = f"{r1(h2_sys_c / 1000):.1f}"
    pv["pj_h2_nxe_c"] = str(int(cap26 - nxe_h1_26))
    pv["pj_rest_gap_c"] = f"{r1(res['central'][2026]['rest'] / 1000 - 2 * float(pv['pj_rest_h1_26'])):.1f}"
    pv["pj_gm_2324"] = f"{100 * gm_2324:.1f}"
    pv["pj_gm30_lo"], pv["pj_gm30_hi"] = f"{100 * gm30_lo:.0f}", f"{100 * gm30_hi:.0f}"
    pv["pj_opp30_lo"], pv["pj_opp30_hi"] = f"{opp_lo / 1000:.0f}", f"{opp_hi / 1000:.0f}"
    pv["pj_opex_26"] = f"{r1(opex_26 / 1000):.1f}"
    pv["pj_opex_g_24"], pv["pj_opex_g_25"] = f"{100 * opex_g_24:.1f}", f"{100 * opex_g_25:.1f}"
    pv["pj_opex_g_2125"], pv["pj_opex_g_26"] = f"{100 * opex_g_2125:.1f}", f"{100 * opex_g_26:.1f}"
    pv["pj_s25"] = f"{r1(s25 / 1000):.1f}" if False else f"{r1(float(annual[2025]['total_net_sales']) / 1000):.1f}"
    pv["pj_s20"] = f"{r1(float(annual[2020]['total_net_sales']) / 1000):.1f}"
    pv["pj_m20"], pv["pj_m25"] = str(hist_m[2020]), str(hist_m[2025])
    pv["pj_m_min"], pv["pj_m_max"] = str(min(hist_m.values())), str(max(hist_m.values()))
    pv["pj_gm_at_c27"] = f"{100 * gm_line(res['central'][2027]['sales']):.1f}"

    for x in SC:
        pv[f"pj_{x[0]}27_srv_q"] = f"{r1(res[x][2027]['srv'] / 4000):.1f}"
    pv["pj_srv_q1_26"] = f"{r1(float(quarters['2026Q1']['net_service_sales']) / 1000):.1f}"
    pv["pj_rest_h1x2"] = f"{r1(rest_h1x2 / 1000):.1f}"
    pv["pj_rest_c27"] = f"{r1(res['central'][2027]['rest'] / 1000):.1f}"
    pv["pj_l27_srv_vs_q3"] = f"{r0(100 * (1 - res['low'][2027]['srv'] / 4 / srv_q3))}"
    pv["pj_c27_srv_vs_q3"] = f"{r0(100 * (res['central'][2027]['srv'] / 4 / srv_q3 - 1))}"
    pv["pj_h27_srv_vs_q3"] = f"{r0(100 * (res['high'][2027]['srv'] / 4 / srv_q3 - 1))}"
    pv["pj_gm_jan26_lo"] = f"{o('guidance_2026_gross_margin_low', 'issued 28 Jan 2026'):.0f}"
    pv["pj_gm_jan26_hi"] = f"{o('guidance_2026_gross_margin_high', 'issued 28 Jan 2026'):.0f}"
    pv["pj_jan26_mid_gap"] = f"{r1(r1((sales_9m + q4_sales['central']) / 1000) - (o('guidance_2026_sales_low', 'issued 28 Jan 2026') + o('guidance_2026_sales_high', 'issued 28 Jan 2026')) / 2):.1f}"
    pv["pj_c26_nxe_sales"] = f"{r1(cap26 * price / 1000):.1f}"
    pv["pj_c26_arfi_sales"] = f"{r1(2 * arfi_h1_26 * price_i / 1000):.1f}"
    pv["pj_c27_arfi_mid"] = str(arfi["central"][2027])
    pv["pj_price_h1_25"] = f"{r0(float(mix[('2025H1', 'technology', 'NXE')]['net_system_sales_eur_m']) / float(mix[('2025H1', 'technology', 'NXE')]['units']))}"
    pv["pj_price_i_h1_25"] = f"{r0(float(mix[('2025H1', 'technology', 'ArF immersion')]['net_system_sales_eur_m']) / arfi_h1_25)}"
    pv["pj_srv_23"] = f"{r1(srv[2023] / 1000):.1f}"

    pv["pj_jan26_hi"] = f"{o('guidance_2026_sales_high', 'issued 28 Jan 2026'):.0f}"
    pv["pj_jan26_lo"] = f"{o('guidance_2026_sales_low', 'issued 28 Jan 2026'):.0f}"
    pv["pj_jan26_gap"] = f"{r1(r1((sales_9m + q4_sales['central']) / 1000) - o('guidance_2026_sales_high', 'issued 28 Jan 2026')):.1f}"
    pv["pj_l27_fall"] = f"{r0(100 * (1 - r1(res['low'][2027]['sales'] / 1000) / r1(res['low'][2026]['sales'] / 1000)))}"

    # sensitivity: FY2028 sales and operating margin with one assumption at its low and high value, the rest central
    def case28(over):
        a = {"nxe": nxe["central"][2028], "arfi": arfi["central"][2028], "srv": res["central"][2028]["srv"],
             "ox": opex_g["central"], "gm": gm_26, "rest": res["central"][2028]["rest"], "p": price}
        a.update(over)
        sales = r0(a["nxe"] * a["p"]) + r0(a["arfi"] * price_i) + r0(a["srv"]) + r0(a["rest"])
        ox = r0(r0(opex_26 * (1 + a["ox"])) * (1 + a["ox"]))
        g = round(gm_line(sales), 3) if a["gm"] == "line" else a["gm"]
        return sales, r0(g * sales) - ox
    sens = [("Low-NA EUV machines", "nxe", nxe["low"][2028], nxe["high"][2028]),
            ("Immersion machines", "arfi", arfi["low"][2028], arfi["high"][2028]),
            ("Service and upgrades", "srv", res["low"][2028]["srv"], res["high"][2028]["srv"]),
            ("The rest", "rest", res["low"][2028]["rest"], res["high"][2028]["rest"]),
            ("Low-NA EUV price, 10% lower or higher", "p", round(price * 0.9, 2), round(price * 1.1, 2)),
            ("Gross margin", "gm", gm_2324, "line"),
            ("R&D and SG&A growth", "ox", opex_g["low"], opex_g["high"])]
    rows_s = []
    for name, key, lo_, hi_ in sens:
        a, b = case28({key: lo_}), case28({key: hi_})
        sw = r1(r1(b[0] / 1000) - r1(a[0] / 1000))
        rows_s.append((sw, name, a, b))
        pv[f"pj_sens_{key}_lo"], pv[f"pj_sens_{key}_hi"] = f"{r1(a[0] / 1000):.1f}", f"{r1(b[0] / 1000):.1f}"
        pv[f"pj_sens_{key}_mlo"], pv[f"pj_sens_{key}_mhi"] = str(r0(100 * r0(a[1]) / r0(a[0]))), str(r0(100 * r0(b[1]) / r0(b[0])))
        pv[f"pj_sens_{key}_sw"] = f"{sw:.1f}"
    rows_s.sort(key=lambda t: -t[0])
    pv["pj_sens_top"], pv["pj_sens_second"] = rows_s[0][1], rows_s[1][1]
    mw = {n: abs(r0(100 * r0(b[1]) / r0(b[0])) - r0(100 * r0(a[1]) / r0(a[0]))) for _, n, a, b in rows_s}
    pv["pj_sens_mtop"] = max(mw, key=mw.get)
    pv["pj_sens_mtop_pts"] = str(mw[pv["pj_sens_mtop"]])
    pv["pj_table_sens"] = ("| Assumption moved, FY2028 | Sales, €bn | Operating margin |\n|---|---:|---:|\n"
        + "\n".join(f"| {n} | " + ("no change" if r1(a[0] / 1000) == r1(b[0] / 1000) else f"{r1(a[0] / 1000):.1f} to {r1(b[0] / 1000):.1f}")
                    + f" | {r0(100 * r0(a[1]) / r0(a[0]))}% to {r0(100 * r0(b[1]) / r0(b[0]))}% |" for sw, n, a, b in rows_s))
    # the rest at twice its first half instead of the FY2026 residual
    alt = case28({"rest": res["low"][2028]["rest"]})
    pv["pj_c28_sales_restalt"] = f"{r1(alt[0] / 1000):.1f}"
    pv["pj_c28_margin_restalt"] = str(r0(100 * r0(alt[1]) / r0(alt[0])))
    assert abs(case28({})[0] - res["central"][2028]["sales"]) < 1 and abs(case28({})[1] - res["central"][2028]["op"]) < 1

    # ---- the tables on the page -------------------------------------------------------------------------
    L, C, H = nxe["low"], nxe["central"], nxe["high"]
    Li, Ci, Hi = arfi["low"], arfi["central"], arfi["high"]
    pv["pj_table_assumptions"] = (
        "| Assumption | Low | Central | High |\n|---|---:|---:|---:|\n"
        f"| Low-NA EUV machines, FY2027 | {L[2027]:.0f} | {C[2027]} | {H[2027]} |\n"
        f"| Low-NA EUV machines, FY2028 | {L[2028]} | {C[2028]} | {H[2028]} |\n"
        f"| Immersion machines, FY2027 | {Li[2027]:.0f} | {Ci[2027]:.0f} | {Hi[2027]:.0f} |\n"
        f"| Immersion machines, FY2028 | {Li[2028]:.0f} | {Ci[2028]:.0f} | {Hi[2028]:.0f} |\n"
        f"| Service and upgrades, FY2027, €bn | {r1(res['low'][2027]['srv'] / 1000):.1f} | {r1(res['central'][2027]['srv'] / 1000):.1f} | {r1(res['high'][2027]['srv'] / 1000):.1f} |\n"
        f"| Service and upgrades, FY2028, €bn | {r1(res['low'][2028]['srv'] / 1000):.1f} | {r1(res['central'][2028]['srv'] / 1000):.1f} | {r1(res['high'][2028]['srv'] / 1000):.1f} |\n"
        f"| The rest, each year, €bn | {r1(res['low'][2028]['rest'] / 1000):.1f} | {r1(res['central'][2028]['rest'] / 1000):.1f} | {r1(res['high'][2028]['rest'] / 1000):.1f} |\n"
        f"| Gross margin, FY2027 | {100 * gm_2324:.1f}% | {100 * res['central'][2027]['gm']:.1f}% | {100 * res['high'][2027]['gm']:.1f}% |\n"
        f"| Gross margin, FY2028 | {100 * gm_2324:.1f}% | {100 * res['central'][2028]['gm']:.1f}% | {100 * res['high'][2028]['gm']:.1f}% |\n"
        f"| R&D and SG&A, growth a year | {100 * opex_g['low']:.1f}% | {100 * opex_g['central']:.1f}% | {100 * opex_g['high']:.1f}% |")
    lines = ["| Result | Low | Central | High |", "|---|---:|---:|---:|"]
    for y in (2027, 2028):
        lines.append(f"| Sales, FY{y}, € billion | " + " | ".join(f"{r1(res[x][y]['sales'] / 1000):.1f}" for x in SC) + " |")
    for y in (2027, 2028):
        lines.append(f"| Operating margin, FY{y} | " + " | ".join(f"{margin(res[x][y])}%" for x in SC) + " |")
    pv["pj_table_results"] = "\n".join(lines)
    rec = ["| Made 24 December 2026 | Low | Central | High |", "|---|---:|---:|---:|"]
    for y in YEARS:
        rec.append(f"| Sales, FY{y}, €bn | " + " | ".join(f"{r1(res[x][y]['sales'] / 1000):.1f}" for x in SC) + " |")
    for y in YEARS:
        rec.append(f"| Operating margin, FY{y} | " + " | ".join(f"{margin(res[x][y])}%" for x in SC) + " |")
    for y in YEARS:
        rec.append(f"| Low-NA EUV machines, FY{y} | " + " | ".join(f"{res[x][y]['nxe']:.0f}" for x in SC) + " |")
    pv["pj_table_record"] = "\n".join(rec)
    # words on the page that are figures
    c28 = r1(res["central"][2028]["sales"] / 1000)
    assert opp_lo / 1000 <= c28 < opp_hi / 1000                                      # "the central case stays inside it"
    assert opp_lo / 1000 <= r1((sales_9m + q4_lo) / 1000)                            # 2026 guidance at the bottom of the range
    assert min(hist_m.values()) <= margin(res["low"][2028]) <= max(hist_m.values())  # "back inside the FY2020-25 range"
    assert all(margin(res[x][2026]) == 42 for x in SC)                               # "every case has a 42% operating margin"
    assert pv["pj_sens_top"] == "Low-NA EUV machines" and pv["pj_sens_second"] == "Service and upgrades"
    assert pv["pj_sens_mtop"] == "Gross margin"                                       # "the gross margin moves the operating margin most"
    assert float(pv["pj_sens_ox_lo"]) == float(pv["pj_sens_ox_hi"]) == float(pv["pj_sens_gm_lo"])   # costs and margin move only the margin
    assert srv[2024] > srv[2023] and srv[2025] > srv[2024]                          # service grew in FY2024 and FY2025
    assert arfi["central"][2028] > cap26_i and arfi["central"][2028] < cap27_i            # above 2026 capacity, below planned 2027
    assert r0(cap27) == 85 or abs(cap27 - 85) < 1
    # worked example: operating income as a reader redoes it from the displayed figures (about, within EUR 0.15bn of exact)
    _shown = float(pv["pj_c27_gm"]) / 100 * float(pv["pj_c27_sales"]) - float(pv["pj_c27_opex"])
    assert abs(_shown - res["central"][2027]["op"] / 1000) < 0.15
    pv["pj_c27_op1"] = f"{r1(_shown):.1f}"
    assert all(r1(res["low"][y]["sales"] / 1000) < opp_lo / 1000 for y in (2027, 2028))   # "the low case falls below it"
    assert r1(res["low"][2027]["sales"]) < r1(res["low"][2026]["sales"])
    assert r0(100 * r1(_shown) / float(pv["pj_c27_sales"])) == margin(res["central"][2027])
    # ---- figures in EUR million that let a reader rebuild FY2026 and the worked example --------------------
    c26, c27 = res["central"][2026], res["central"][2027]
    m = lambda x: f"{r0(x):,}"
    pv["pj_price2"], pv["pj_price_i2"] = f"{price:.2f}", f"{price_i:.2f}"
    pv["pj_g24_2"], pv["pj_g25_ox2"] = f"{100 * srv_g24:.1f}", f"{100 * opex_g_25:.1f}"
    pv["pj_m_rest_c27_exact"] = f"{(rest_h1x2 + r0(rest_c26)) / 2:,.1f}"
    parts26 = [r0(c26["nxe"] * price), r0(c26["arfi"] * price_i), r0(c26["srv"]), r0(c26["rest"])]
    assert sum(parts26) == r0(c26["sales"])
    pv["pj_table_fy26"] = ("| FY2026, central case | €m |\n|---|---:|\n"
        f"| Low-NA EUV: 65 × €{price:.2f}m | {m(parts26[0])} |\n"
        f"| Immersion: 80 × €{price_i:.2f}m | {m(parts26[1])} |\n"
        f"| Service and upgrades: nine months {m(srv_9m)} + fourth quarter {m(srv_q3)} | {m(parts26[2])} |\n"
        f"| The rest: what is left | {m(parts26[3])} |\n"
        f"| Sales: nine months {m(sales_9m)} + fourth quarter {m(q4_sales['central'])} | {m(c26['sales'])} |\n"
        f"| Operating income: nine months {m(opinc_9m)} + {100 * q4_gm:.0f}% × {m(q4_sales['central'])} − {m(q4_opex)} | {m(c26['op'])} |")
    assert r0(opinc_9m + round(q4_gm * q4_sales["central"]) - q4_opex) == r0(c26["op"])
    for k, x in (("pj_m_opinc_9m", opinc_9m), ("pj_m_opex_9m", opex_9m), ("pj_m_opex_26", opex_26), ("pj_m_q4_opex", q4_opex),
                 ("pj_m_h2_sys", h2_sys_c), ("pj_m_h1_sys", h1_sys), ("pj_m_rest_26", c26["rest"]), ("pj_m_rest_h1x2", rest_h1x2),
                 ("pj_m_rest_c27", c27["rest"]), ("pj_m_srv_26", srv_26), ("pj_m_srv_25", srv[2025]),
                 ("pj_m_c27_nxe", c27["nxe"] * price), ("pj_m_c27_arfi", c27["arfi"] * price_i), ("pj_m_c27_srv", c27["srv"]),
                 ("pj_m_c27_sales", c27["sales"]), ("pj_m_c27_gp", gm_26 * c27["sales"]), ("pj_m_c27_opex", c27["opex"]),
                 ("pj_m_c27_op", c27["op"]), ("pj_m_rest_h26", res["high"][2026]["rest"])):
        pv[k] = m(x)
    parts27 = [r0(c27["nxe"] * price), r0(c27["arfi"] * price_i), r0(c27["srv"]), r0(c27["rest"])]
    assert sum(parts27) == r0(c27["sales"]) and r0(gm_26 * c27["sales"]) - r0(c27["opex"]) == r0(c27["op"])
    assert r0(srv_26 * (1 + round(srv_g24, 4))) == r0(c27["srv"]) and r0(opex_26 * (1 + round(opex_g_25, 4))) == r0(c27["opex"])
    assert r0(85 * round(price, 2)) == parts27[0] and r0(c27["arfi"] * round(price_i, 2)) == parts27[1]
    assert abs((rest_h1x2 + c26["rest"]) / 2 - c27["rest"]) < 1
    # signal cut-offs: midway between neighbouring cases
    cut = lambda a, b: f"{r1((a + b) / 2):.1f}"
    pv["pj_cut_s_lc"] = cut(res["low"][2027]["sales"] / 1000, res["central"][2027]["sales"] / 1000)
    pv["pj_cut_s_ch"] = cut(res["central"][2027]["sales"] / 1000, res["high"][2027]["sales"] / 1000)
    pv["pj_cut_gm_lc"] = cut(100 * gm_2324, 100 * gm_26)
    pv["pj_cut_gm_ch"] = cut(100 * gm_26, 100 * res["high"][2027]["gm"])
    pv["pj_gm_26"] = f"{100 * gm_26:.0f}"
    # the low case's fall in FY2027, by line
    l26, l27 = res["low"][2026], res["low"][2027]
    d = {k: r0(l27[k] - l26[k]) for k in ("srv", "rest")}
    d["nxe"] = r0((l27["nxe"] - l26["nxe"]) * price)
    d["all"] = r0(l27["sales"] - l26["sales"])
    for k, x in d.items():
        pv[f"pj_m_lfall_{k}"] = f"{-x:,}"
    pv["pj_lfall_rest_share"] = f"{r0(100 * d['rest'] / d['all'])}"
    # the gap between central and high in FY2027, by line
    h27 = res["high"][2027]
    pv["pj_m_ch_gap"] = f"{r0(h27['sales'] - c27['sales']):,}"
    pv["pj_m_ch_gap_rest"] = f"{r0(h27['rest'] - c27['rest']):,}"
    pv["pj_backlog_25"] = f"{o('backlog', 'end of 2025') / 1000:.1f}"
    pv["pj_h2_annual"] = f"{r1(2 * (float(quarters['2026Q3']['total_net_sales']) + q4_sales['central']) / 1000):.1f}"
    pv["pj_arfi_cut_lc"] = f"{r0((arfi['low'][2027] + arfi['central'][2027]) / 4)}"
    pv["pj_arfi_cut_ch"] = f"{r0((arfi['central'][2027] + arfi['high'][2027]) / 4)}"
    pv["pj_arfi_h_lo"], pv["pj_arfi_h_c"], pv["pj_arfi_h_h"] = (f"{arfi[x][2027] / 2:.0f}" for x in SC)
    pv["pj_opex_g_26_shown"] = f"{100 * opex_g_26:.1f}"
    pv["pj_gm_c28_line"] = f"{100 * gm_line(res['central'][2028]['sales']):.1f}"
    pv["pj_cut_srv_lc"] = cut(res["low"][2027]["srv"] / 4000, res["central"][2027]["srv"] / 4000)
    pv["pj_cut_srv_ch"] = cut(res["central"][2027]["srv"] / 4000, res["high"][2027]["srv"] / 4000)
    pv["pj_jan26_mid"] = f"{(o('guidance_2026_sales_low', 'issued 28 Jan 2026') + o('guidance_2026_sales_high', 'issued 28 Jan 2026')) / 2:.1f}"
    pv["pj_q4_annual"] = f"{r0(4 * q4_sales['central'] / 1000)}"
    pv["pj_exe_price"] = f"{r0(float(mix[('2026H1', 'technology', 'EXE')]['net_system_sales_eur_m']) / float(mix[('2026H1', 'technology', 'EXE')]['units']))}"
    pv["pj_exe_h1_26"] = f"{float(mix[('2026H1', 'technology', 'EXE')]['net_system_sales_eur_m']):,.1f}"
    pv["pj_l27_fall"] = f"{r0(100 * (1 - r1(res['low'][2027]['sales'] / 1000) / r1(res['low'][2026]['sales'] / 1000)))}"
    assert margin(res["low"][2028]) == min(hist_m.values())                          # "as low as FY2020's"
    assert r1(res["low"][2028]["sales"] / 1000) < r1(float(annual[2025]["total_net_sales"]) / 1000)   # "below FY2025's"
    assert opex_g_26 < min(opex_g.values())                                          # "FY2026's 4.0% is below all three"
    pv["pj_gap_units"] = f"{r0((c26['rest'] - rest_h1x2) / price)}"
    pv["pj_m_gap"] = f"{r0(c26['rest']) - r0(rest_h1x2):,}"
    assert int(pv["pj_gap_units"]) == 23 and cap26 + 23 > cap26
    assert r1(res["high"][2027]["sales"] / 1000) <= opp_hi / 1000 < r1(res["high"][2028]["sales"] / 1000)   # "high passes its top in FY2028"
    assert o("guidance_2026_sales_low", "issued 28 Jan 2026") <= r1(res["low"][2027]["sales"] / 1000) <= o("guidance_2026_sales_high", "issued 28 Jan 2026")
    assert r1(res["central"][2027]["sales"] / 1000) < int(pv["pj_q4_annual"]) and abs(r1(res["central"][2028]["sales"] / 1000) - int(pv["pj_q4_annual"])) < 2.5
    assert margin(res["central"][2026]) < margin(res["central"][2027]) <= margin(res["central"][2028])   # "edge up", "rise"
    # immersion signal with 2025's first-half share
    sh25 = arfi_h1_25 / arfi_25
    pv["pj_arfi_sh25"] = f"{r0(100 * sh25)}"
    hv = {x: arfi[x][2027] * sh25 for x in SC}
    pv["pj_arfi_s_lo"], pv["pj_arfi_s_c"], pv["pj_arfi_s_h"] = (str(r0(hv[x])) for x in SC)
    pv["pj_arfi_scut_lc"] = str(r0((hv["low"] + hv["central"]) / 2))
    pv["pj_arfi_scut_ch"] = str(r0((hv["central"] + hv["high"]) / 2))
    # the 2026 gap under other splits: Q4 service above Q3 as in 2024 and 2025; immersion at 2025's first-half share
    r44 = round(float(quarters["2024Q4"]["net_service_sales"]) / float(quarters["2024Q3"]["net_service_sales"]), 3)
    r45 = round(float(quarters["2025Q4"]["net_service_sales"]) / float(quarters["2025Q3"]["net_service_sales"]), 3)
    pv["pj_q4q3_24"], pv["pj_q4q3_25"] = f"{r44:.3f}", f"{r45:.3f}"
    gap = r0(rest_c26) - rest_h1x2
    add_srv_lo, add_srv_hi = r0(r0(srv_q3) * (r45 - 1)), r0(r0(srv_q3) * (r44 - 1))
    arfi_alt = round(arfi_h1_26 * arfi_25 / arfi_h1_25, 1)
    add_arfi = r0((arfi_alt - 2 * arfi_h1_26) * price_i)
    pv["pj_arfi_alt26"] = f"{arfi_alt:.1f}"
    pv["pj_m_srv_q3"] = f"{r0(srv_q3):,}"
    pv["pj_m_add_srv_lo"], pv["pj_m_add_srv_hi"], pv["pj_m_add_arfi"] = f"{add_srv_lo:,}", f"{add_srv_hi:,}", f"{add_arfi:,}"
    pv["pj_m_gap_alt_lo"] = f"{gap - add_srv_lo - add_arfi:,}"
    pv["pj_m_gap_alt_hi"] = f"{gap - add_srv_hi - add_arfi:,}"
    pv["pj_gap_share_26"] = f"{r0(100 * gap / r0(c26['sales']))}"
    pv["pj_m_l26_sales"] = f"{r0(res['low'][2026]['sales']):,}"
    assert r0(res["low"][2026]["sales"]) < opp_lo
    pv["pj_jan_bias_c27"] = f"{r1(float(pv['pj_c27_sales']) - float(pv['pj_jan26_mid_gap'])):.1f}"
    assert float(pv["pj_jan_bias_c27"]) < float(pv["pj_cut_s_lc"])                     # a cautious central guide reads as low
    _jb = float(pv["pj_jan_bias_c27"])
    assert abs(_jb - float(pv["pj_l27_sales"])) < abs(float(pv["pj_c27_sales"]) - _jb)   # "nearer the low case's than its own"
    sh26 = nxe_h1_26 / cap26
    pv["pj_nxe_sh26"] = f"{r0(100 * sh26)}"
    pv["pj_nxe_s_lo"], pv["pj_nxe_s_c"] = str(r0(nxe["low"][2027] * sh26)), str(r0(nxe["central"][2027] * sh26))
    pv["pj_nxe_scut"] = str(r0((nxe["low"][2027] + nxe["central"][2027]) * sh26 / 2))
    pv["pj_srv_worst"] = f"{100 * (srv[2023] / (srv[2023] + 0) - 1):.0f}"
    rest_h1 = r0(float(mix[("2026H1", "technology", "Total")]["net_system_sales_eur_m"]) - nxe_sales_h1_26 - arfi_sales_h1_26)
    pv["pj_m_rest_h2_rate"] = f"{2 * (r0(rest_c26) - rest_h1):,}"
    pv["pj_m_rest_h2_rate_bn"] = f"{r1(2 * (r0(rest_c26) - rest_h1) / 1000):.1f}"
    for y_, k_ in ((2021, "21"), (2023, "23"), (2024, "24"), (2025, "25")):
        pv[f"pj_m_opex_{k_}"] = f"{r0(opex[y_]):,}"
    pv["pj_m20_exact"] = f"{100 * float(annual[2020]['income_from_operations']) / float(annual[2020]['total_net_sales']):.1f}"
    pv["pj_l28_margin_exact"] = f"{100 * res['low'][2028]['op'] / res['low'][2028]['sales']:.1f}"
    assert float(pv["pj_l28_margin_exact"]) < float(pv["pj_m20_exact"])
    # signals table (first half of 2027 and service), cut-offs halfway between neighbouring cases
    nxe_h1_25 = float(mix[("2025H1", "technology", "NXE")]["units"])
    sh25n = nxe_h1_25 / nxe_25
    pv["pj_nxe_sh25"] = f"{r0(100 * sh25n)}"
    pv["pj_nxe_h1_25"] = str(int(nxe_h1_25))
    sig = []
    nv = {x: nxe[x][2027] * sh25n for x in SC}
    iv = {x: arfi[x][2027] * sh25 for x in SC}
    rv = {x: res[x][2027]["rest"] / 2000 for x in SC}
    sv_ = {x: res[x][2027]["srv"] / 4000 for x in SC}
    def cutp(d, f):
        return f(d["low"]) , f(d["central"]), f(d["high"]), f((d["low"] + d["central"]) / 2), f((d["central"] + d["high"]) / 2)
    i0 = lambda x: str(r0(x))
    b1 = lambda x: f"{r1(x):.1f}"
    rows_sig = [("Low-NA EUV machines, first half of 2027", cutp(nv, i0), True),
                ("Immersion machines, first half of 2027", cutp(iv, i0), False),
                ("The rest, first half of 2027, €bn", cutp(rv, b1), False),
                ("Service and upgrades, quarterly average in 2027, €bn", cutp(sv_, b1), False)]
    lines_sig = ["| Signal | Low | Central | High | Cut-offs |", "|---|---:|---:|---:|---:|"]
    for name, (a_, b_, c_, k1, k2), same in rows_sig:
        lines_sig.append(f"| {name} | {a_} | {b_} | {c_} | {k1} |" if same else f"| {name} | {a_} | {b_} | {c_} | {k1} / {k2} |")
    pv["pj_table_signals"] = "\n".join(lines_sig)
    assert nxe["central"][2027] == nxe["high"][2027]
    # FY2027 sensitivity for the two largest sales swings
    pv["pj_sw27_nxe"] = f"{r1((nxe['high'][2027] - nxe['low'][2027]) * price / 1000):.1f}"
    pv["pj_sw27_rest"] = f"{r1((res['high'][2027]['rest'] - res['low'][2027]['rest']) / 1000):.1f}"
    assert float(pv["pj_sw27_nxe"]) > float(pv["pj_sw27_rest"])
    # operating income against sales in the low case, FY2026 to FY2028
    pv["pj_l_sales_fall"] = f"{r0(100 * (1 - res['low'][2028]['sales'] / res['low'][2026]['sales']))}"
    pv["pj_l_op_fall"] = f"{r0(100 * (1 - res['low'][2028]['op'] / res['low'][2026]['op']))}"
    # FY2028 with the rest at the central value in every case
    for x in ("low", "high"):
        pv[f"pj_{x[0]}28_sales_restc"] = f"{r1((res[x][2028]['sales'] - res[x][2028]['rest'] + res['central'][2028]['rest']) / 1000):.1f}"
    pv["pj_rest_share_26"] = f"{r0(100 * r0(rest_c26) / r0(c26['sales']))}"
    pv["pj_m_c_rest_drop"] = f"{r1((r0(rest_c26) - res['central'][2027]['rest']) / 1000):.1f}"
    assert r1(res["central"][2027]["sales"] / 1000) < float(pv["pj_h2_annual"])         # "below the second half's yearly rate"
    assert int(pv["pj_lfall_rest_share"]) > 50                                           # "more than half of the low case's fall"
    pv["pj_ch_gap_rest_share"] = f"{r0(100 * (res['high'][2027]['rest'] - res['central'][2027]['rest']) / (res['high'][2027]['sales'] - res['central'][2027]['sales']))}"
    assert abs((r1((res["central"][2027]["sales"] - res["low"][2027]["sales"]) / 1000)) - 14.7) < 0.05
    pv["pj_jan_bias_vs_gap"] = "yes" if float(pv["pj_jan26_mid_gap"]) > r1((res["high"][2027]["sales"] - res["central"][2027]["sales"]) / 1000) else "no"
    assert pv["pj_jan_bias_vs_gap"] == "yes"                                             # "larger than the gap between central and high"
    pv["pj_m_ch_gap_bn"] = f"{r1((res['high'][2027]['sales'] - res['central'][2027]['sales']) / 1000):.1f}"
    v.update(pv)
    return res

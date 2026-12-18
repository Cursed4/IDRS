"""Novo Nordisk company deep dive: chart files, values.json and company.json from the raw CSVs.

Usage:  python analysis/novo-nordisk/fetch.py && python analysis/novo-nordisk/analyse.py
Every figure the page quotes is computed here from docs/data/novo-nordisk/*.csv.
"""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "docs", "data", "novo-nordisk")
CONTENT = os.path.join(ROOT, "content", "companies", "novo-nordisk")
V = {}


def rd(name):
    with open(os.path.join(DATA, name)) as f:
        return list(csv.DictReader(f))


def wr(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def f1(x):
    return f"{x:.1f}"


def bn(x, d=1):
    """DKK million -> DKK billion string (Unicode minus)."""
    return f"{x / 1000:,.{d}f}".replace("-", "−")


def put(k, v):
    assert k not in V or V[k] == v, (k, V[k], v)
    V[k] = v


def main():
    q = {r["quarter"]: {k: (float(v) if v not in ("", None) else None) for k, v in r.items() if k != "quarter"}
         for r in rd("quarterly_figures.csv")}
    ar = {}
    for r in rd("annual_report_figures.csv"):
        ar[(r["period"], r["item"])] = float(r["value"])
    A = lambda y, it: ar[(str(y), it)]
    years = list(range(2021, 2026))

    # ---------------- returns on capital ----------------
    lead = []
    for y in years:
        roic = A(y, "roic_pct")
        prod = ""
        if y >= 2022:
            ex_prev = A(y - 1, "noa_end") - A(y - 1, "auc_end")
            ex_now = A(y, "noa_end") - A(y, "auc_end")
            prod = round(100 * A(y, "nopat") / ((ex_prev + ex_now) / 2), 1)
            put(f"prod_{y}", f1(prod))
        put(f"roic_{y}", f1(roic))
        lead.append([y, roic, prod])
    wr("chart_returns.csv", ["year", "roic_pct_novo", "return_excl_construction_pct"], lead)

    assets = []
    for y in years:
        noa, auc = A(y, "noa_end"), A(y, "auc_end")
        assets.append([y, round((noa - auc) / 1000, 1), round(auc / 1000, 1)])
        put(f"noa_{y}", bn(noa))
        put(f"auc_{y}", bn(auc))
        put(f"nopat_{y}", bn(A(y, "nopat")))
    wr("chart_assets.csv", ["year", "operating_assets_excl_construction_dkk_bn", "assets_under_construction_dkk_bn"], assets)
    put("noa_x_23_25", f"{A(2025, 'noa_end') / A(2023, 'noa_end'):.1f}")
    put("nopat_up_23_25_pct", f"{100 * (A(2025, 'nopat') / A(2023, 'nopat') - 1):.0f}")
    d_nopat = A(2025, "nopat") - A(2023, "nopat")
    d_noa = A(2025, "noa_end") - A(2023, "noa_end")
    put("d_nopat_23_25", bn(d_nopat))
    put("d_noa_23_25", bn(d_noa))
    put("incr_return_23_25", f1(100 * d_nopat / d_noa))
    put("auc_share_25_pct", f"{100 * A(2025, 'auc_end') / A(2025, 'noa_end'):.0f}")
    put("auc_share_d_noa_pct", f"{100 * (A(2025, 'auc_end') - A(2023, 'auc_end')) / d_noa:.0f}")
    # tax rate implied by Novo's own ROIC numerator
    t25 = 1 - A(2025, "nopat") / A(2025, "ebit")
    put("tax_25_pct", f1(100 * t25))
    # 2025 with the restructuring cost (about DKK 8bn, Novo's own round figure) added back
    r_restr = 100 * (A(2025, "ebit") + A(2025, "restructuring_cost_approx")) * (1 - t25) / A(2025, "noa_avg")
    put("roic_25_ex_restr", f"{r_restr:.0f}")
    # 2025 with the 2024 purchase of the three Catalent sites taken out of the average assets
    r_excat = 100 * A(2025, "nopat") / (A(2025, "noa_avg") - A(2024, "acquisitions"))
    put("roic_25_ex_catalent", f"{r_excat:.0f}")
    put("restr_bn", f"{A(2025, 'restructuring_cost_approx') / 1000:.0f}")
    put("catalent_2024", bn(A(2024, "acquisitions")))
    put("auc_imp_2025", bn(A(2025, "auc_impairment")))

    # Net operating assets at 30 Sep 2026 and the 2027 hurdle
    bal = {r["item"]: float(r["dkk_m_30_sep_2026"]) for r in rd("balance_2026q3.csv")}
    noa_q3 = [v for k, v in bal.items() if k.startswith("Net operating assets")][0]
    put("noa_2026q3", bn(noa_q3))
    hurdle = 40.0
    nopat_need = hurdle / 100 * noa_q3
    ebit_need = nopat_need / (1 - t25)
    put("hurdle", f"{hurdle:.0f}")
    put("prod_line", "60")
    put("nopat_need", bn(nopat_need))
    put("ebit_need", bn(ebit_need, 0))
    put("ebit_need_up_pct", f"{100 * (ebit_need / A(2025, 'ebit') - 1):.0f}")

    # ---------------- sales ----------------
    for y in years:
        put(f"sales_{y}", bn(A(y, "net_sales")))
    put("sales_x_21_25", f"{A(2025, 'net_sales') / A(2021, 'net_sales'):.1f}")
    # 2026: adjusted (excludes the Q1 2026 340B reversal)
    s9_26 = sum(q[f"2026-Q{i}"]["adj_sales_dkk_m"] for i in (1, 2, 3))
    s9_25 = sum(q[f"2025-Q{i}"]["net_sales_dkk_m"] for i in (1, 2, 3))
    put("adj9m_2026", bn(s9_26))
    put("sales9m_2025", bn(s9_25))
    put("adj9m_chg_pct", f1(100 * (s9_26 / s9_25 - 1)).replace("-", "−"))
    put("reversal_340b", bn(sum(q[f"2026-Q{i}"]["net_sales_dkk_m"] for i in (1, 2, 3)) - s9_26))
    g = {r["item"]: float(r["value"]) for r in rd("annual_report_figures.csv") if r["period"] == "2026"}
    put("guide_feb", f"{g['guidance_adj_sales_growth_cer_low_pct_feb']:.0f}% to {g['guidance_adj_sales_growth_cer_high_pct_feb']:.0f}%".replace("-", "−"))
    put("guide_nov", f"{g['guidance_adj_sales_growth_cer_low_pct_nov']:.0f}% to +{g['guidance_adj_sales_growth_cer_high_pct_nov']:.0f}%".replace("-", "−"))
    put("capex_guide_feb", f"{g['guidance_capex_dkk_bn_feb']:.0f}")
    put("capex_guide_nov", f"{g['guidance_capex_dkk_bn_nov']:.0f}")
    allr = {(r["period"], r["item"]): float(r["value"]) for r in rd("annual_report_figures.csv")}
    put("loe_price_lo", f"{-allr[('2026', 'early_loe_price_decline_low_pct')]:.0f}")
    put("loe_price_hi", f"{-allr[('2026', 'early_loe_price_decline_high_pct')]:.0f}")
    put("early_loe_h1", f"{allr[('2026-H1', 'early_loe_markets_sales_growth_pct')]:.0f}".replace("-", "−"))
    put("late_loe_h1", f"+{allr[('2026-H1', 'late_loe_markets_sales_growth_pct')]:.0f}")
    put("io_vol_share", f"{allr[('2026-07', 'io_glp1_volume_share_pct')]:.0f}")
    put("oral_share", f"{allr[('2026-10', 'us_wegovy_pill_oral_nbrx_share_approx_pct')]:.0f}")
    put("nbrx_share", f"{allr[('2026-10', 'us_wegovy_obesity_nbrx_share_min_pct')]:.0f}")
    put("imp_9m_26", f1(allr[('2026-9M', 'major_impairments_dkk_bn')]))
    put("imp_mfg_9m_26", f1(allr[('2026-9M', 'impairment_manufacturing_rightsizing_dkk_bn')]))
    put("diab_share_25", f1(allr[('2025', 'diabetes_value_share_pct')]))
    put("diab_share_chg_25", f1(-allr[('2025', 'diabetes_value_share_change_pts')]))
    put("glp1_diab_share_25", f1(allr[('2025', 'glp1_diabetes_value_share_pct')]))
    put("ob_share_24", f1(allr[('2024', 'obesity_volume_share_pct')]))
    put("ob_share_25", f1(allr[('2025', 'obesity_volume_share_pct')]))
    put("ob_mkt_25", f"{allr[('2025', 'obesity_market_volume_growth_pct')]:.0f}")
    put("ob_sales_cer_25", f"{allr[('2025', 'obesity_sales_growth_cer_pct')]:.0f}")

    # regions, 2023 Q1 to 2026 Q3 (restated structure; 2026 adjusted)
    rows = []
    for k in sorted(q):
        if k < "2023-Q1":
            continue
        rows.append([k, round(q[k]["us_dkk_m"] / 1000, 1), round(q[k]["io_dkk_m"] / 1000, 1)])
    wr("chart_regions.csv", ["quarter", "us_operations_dkk_bn", "international_operations_dkk_bn"], rows)
    us_peak = max(rows, key=lambda r: r[1])
    put("us_peak_q", us_peak[0].replace("-", " "))
    put("us_peak", f1(us_peak[1]))
    put("us_26q3", f1(rows[-1][1]))
    put("io_26q3", f1(rows[-1][2]))
    put("io_23q1", f1(rows[0][2]))
    put("us_23q1", f1(rows[0][1]))

    def roll(key, end_q):
        ks = sorted(q)
        i = ks.index(end_q)
        return sum(q[k][key] for k in ks[i - 3:i + 1])
    us24, us25, usl = roll("us_dkk_m", "2024-Q4"), roll("us_dkk_m", "2025-Q4"), roll("us_dkk_m", "2026-Q3")
    io24, io25, iol = roll("io_dkk_m", "2024-Q4"), roll("io_dkk_m", "2025-Q4"), roll("io_dkk_m", "2026-Q3")
    for k, v in dict(us24=us24, us25=us25, usl=usl, io24=io24, io25=io25, iol=iol).items():
        put(k, bn(v))
    put("usl_chg_pct", f1(100 * (float(bn(usl)) / float(bn(us25)) - 1)).replace("-", "−"))
    put("iol_chg_pct", f1(100 * (float(bn(iol)) / float(bn(io25)) - 1)))
    put("us_share_25", f"{100 * us25 / A(2025, 'net_sales'):.0f}")

    # US gross-to-net (all US sales): the share of list-price sales Novo keeps
    gtn = []
    for y in (2023, 2024, 2025):
        us_net = sum(q[f"{y}-Q{i}"]["us_dkk_m"] for i in range(1, 5))
        gross_us = us_net + A(y, "us_deductions")
        keep = 100 * us_net / gross_us
        put(f"us_net_{y}", bn(us_net))
        put(f"us_gross_{y}", bn(gross_us))
        put(f"us_keep_{y}", f1(keep))
        gtn.append([y, round(us_net), round(gross_us), round(keep, 1)])
    wr("us_gross_to_net.csv", ["year", "us_net_sales_dkk_m", "us_gross_sales_dkk_m", "net_as_pct_of_gross"], gtn)

    # Wegovy in the US, Q3 2026: sales per prescription (sold unit), injection and pill
    sc_rx = A("2026-Q3", "us_wegovy_sc_rx_m_approx")
    pill_rx = A("2026-Q3", "us_wegovy_pill_rx_m_approx")
    sc_sales = q["2026-Q3"]["us_wegovy_dkk_m"]
    pill_sales = q["2026-Q3"]["us_wegovy_pill_dkk_m"]
    per_sc = sc_sales / sc_rx  # DKK million / million units = DKK per unit
    per_pill = pill_sales / pill_rx
    put("us_weg_sc_sales", f"{sc_sales:,.0f}")
    put("us_weg_pill_sales", f"{pill_sales:,.0f}")
    put("sc_rx", f1(sc_rx))
    put("pill_rx", f1(pill_rx))
    put("per_sc", f"{round(per_sc, -1):,.0f}")
    put("per_pill", f"{round(per_pill, -1):,.0f}")
    put("pill_vs_sc_pct", f"{100 * round(per_pill, -1) / round(per_sc, -1):.0f}")
    put("pill_rx_share_pct", f"{100 * pill_rx / (pill_rx + sc_rx):.0f}")
    put("pill_sales_share_pct", f"{100 * pill_sales / (pill_sales + sc_sales):.0f}")
    wr("chart_wegovy_us.csv", ["label", "short", "dkk_per_prescription"],
       [["Wegovy injection", "Injection", round(per_sc, -1)], ["Wegovy pill", "Pill", round(per_pill, -1)]])
    put("us_obesity_26q3", f"{q['2026-Q3']['us_obesity_dkk_m']:,.0f}")

    # 2025 product mix (Q4 2025 workbook, full-year columns typed in the quarterly file as quarters)
    mix_items = [("Ozempic and other GLP-1 for diabetes", "GLP-1 diabetes", "glp1_dkk_m"),
                 ("Wegovy and Saxenda (obesity)", "Obesity", "obesity_dkk_m"),
                 ("Insulin", "Insulin", "insulin_dkk_m"),
                 ("Rare disease", "Rare disease", "rare_dkk_m")]
    tot = A(2025, "net_sales")
    mix = []
    acc = 0
    for lab, short, key in mix_items:
        v = sum(q[f"2025-Q{i}"][key] for i in range(1, 5))
        acc += v
        mix.append([lab, short, round(100 * v / tot), round(v / 1000, 1)])
    other = tot - acc
    assert 0 <= other < 2500, other
    mix.append(["Other diabetes care", "Other", round(100 * other / tot), round(other / 1000, 1)])
    wr("chart_mix_2025.csv", ["label", "short", "share_of_sales_pct", "sales_dkk_bn"], mix)
    for lab, short, pct, v in mix:
        put("mix_" + short.split()[0].lower().replace("-", ""), str(pct))
        put("mixbn_" + short.split()[0].lower().replace("-", ""), f1(v))
    put("glp1_obes_share", str(round(100 * (sum(q[f"2025-Q{i}"]["glp1_dkk_m"] + q[f"2025-Q{i}"]["obesity_dkk_m"] for i in range(1, 5))) / tot)))

    # ---------------- five-year table ----------------
    def row(lab, key, fmt=lambda v: bn(v)):
        return f"| {lab} | " + " | ".join(fmt(A(y, key)) for y in years) + " |"
    lines = ["| DKK billion, fiscal years | 2021 | 2022 | 2023 | 2024 | 2025 |", "|---|---:|---:|---:|---:|---:|",
             row("Net sales", "net_sales"), row("Operating profit", "ebit"),
             "| Operating margin, % | " + " | ".join(f1(A(y, "op_margin_pct")) for y in years) + " |",
             row("Net profit", "net_profit"), row("Capital spending (plant)", "capex"),
             row("Acquisitions", "acquisitions"), row("Free cash flow", "fcf"),
             "| Net debt (cash if negative) | " + " | ".join(bn(-A(y, "net_debt")) for y in years) + " |",
             row("Net operating assets, year end", "noa_end"),
             row("of which plant under construction", "auc_end"),
             "| Return on invested capital, % | " + " | ".join(f1(A(y, "roic_pct")) for y in years) + " |"]
    put("table_financials", "\n".join(lines))
    for y in years:
        put(f"capex_{y}", bn(A(y, "capex")))
        put(f"capex_pct_{y}", f"{100 * A(y, 'capex') / A(y, 'net_sales'):.0f}")
        put(f"ebit_{y}", bn(A(y, "ebit")))
        put(f"margin_{y}", f1(A(y, "op_margin_pct")))
        put(f"netdebt_{y}", bn(-A(y, "net_debt")))
        put(f"netcash_{y}", bn(A(y, "net_debt")))
    put("capex_sum_23_25", bn(sum(A(y, "capex") for y in (2023, 2024, 2025))))
    put("capex_9m_2026", bn(sum(q[f"2026-Q{i}"]["capex_dkk_m"] for i in (1, 2, 3))))
    put("adj_ebit_9m_2026", bn(sum(q[f"2026-Q{i}"]["adj_ebit_dkk_m"] for i in (1, 2, 3))))
    put("ebit_9m_2025", bn(sum(q[f"2025-Q{i}"]["ebit_dkk_m"] for i in (1, 2, 3))))

    # ---------------- company card ----------------
    sp = rd("share_price.csv")
    p_now, sh_now = float(sp[0]["b_share_avg_repurchase_price_dkk"]), float(sp[0]["total_a_and_b_shares"])
    p_25, sh_25 = float(sp[1]["b_share_avg_repurchase_price_dkk"]), float(sp[1]["total_a_and_b_shares"])
    mv_now, mv_25 = p_now * sh_now / 1e9, p_25 * sh_25 / 1e9
    put("mv_now", f"{mv_now:,.0f}")
    put("mv_25", f"{mv_25:,.0f}")
    put("price_now", f"{p_now:.2f}")
    put("mv_chg_pct", f"{100 * (round(mv_now) / round(mv_25) - 1):.0f}")
    s24, s25 = A(2024, "net_sales"), A(2025, "net_sales")
    np24, np25 = A(2024, "net_profit"), A(2025, "net_profit")
    company = {
        "sector": "Medicines for diabetes and obesity, Denmark",
        "stats": [
            {"label": "Revenue", "value": f"DKK {s25 / 1000:.0f}bn", "note": f"FY25, {100 * (s25 / s24 - 1):+.1f}% y/y".replace("-", "−")},
            {"label": "Net income", "value": f"DKK {np25 / 1000:.0f}bn", "note": f"FY25, {100 * (np25 / np24 - 1):+.1f}% y/y".replace("-", "−")},
            {"label": "Op. margin", "value": f"{A(2025, 'op_margin_pct'):.1f}%", "note": f"FY25, {A(2025, 'op_margin_pct') - A(2024, 'op_margin_pct'):+.1f} pts y/y".replace("-", "−")},
            {"label": "Market value", "value": f"DKK {mv_now:,.0f}bn", "note": f"at 11 Dec 2026, {100 * (round(mv_now) / round(mv_25) - 1):+.0f}% since end-2025".replace("-", "−")},
        ],
        "revenue": {"labels": ["FY21", "FY25"], "values": [round(A(y, "net_sales") / 1000, 1) for y in years],
                    "range": f"DKK {A(2021, 'net_sales') / 1000:.0f}bn to DKK {A(2025, 'net_sales') / 1000:.0f}bn"},
        "mix": [{"name": "GLP-1 diabetes", "pct": mix[0][2]}, {"name": "obesity", "pct": mix[1][2]},
                {"name": "insulin", "pct": mix[2][2]}, {"name": "other", "pct": 100 - mix[0][2] - mix[1][2] - mix[2][2]}],
    }
    os.makedirs(CONTENT, exist_ok=True)
    with open(os.path.join(CONTENT, "company.json"), "w") as f:
        json.dump(company, f, indent=1, ensure_ascii=False)
    with open(os.path.join(CONTENT, "values.json"), "w") as f:
        json.dump(V, f, indent=1, ensure_ascii=False)
    for k in sorted(V):
        if k != "table_financials":
            print(k, "=", V[k])
    print(V["table_financials"])


if __name__ == "__main__":
    main()

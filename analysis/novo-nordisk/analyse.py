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


def _r(x, d):
    from decimal import Decimal, ROUND_HALF_UP
    return Decimal(repr(x)).quantize(Decimal(1).scaleb(-d), rounding=ROUND_HALF_UP)


def f1(x):
    return f"{_r(x, 1)}"


def bn(x, d=1):
    """DKK million -> DKK billion string (Unicode minus)."""
    return f"{_r(x / 1000, d):,}".replace("-", "−")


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
        put(f"noa_avg_{y}", bn(A(y, "noa_avg")))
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
    put("early_loe_h1_abs", f"{-allr[('2026-H1', 'early_loe_markets_sales_growth_pct')]:.0f}")
    put("late_loe_h1_abs", f"{allr[('2026-H1', 'late_loe_markets_sales_growth_pct')]:.0f}")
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
    gap_last = rows[-1][1] - rows[-1][2]
    assert all(r[1] - r[2] > gap_last for r in rows if r[0][:4] in ("2024", "2025"))  # "closer than in any quarter of 2024 or 2025"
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
    mix_items = [("GLP-1 for diabetes (Ozempic, Rybelsus, Victoza)", "GLP-1 diabetes", "glp1_dkk_m"),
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
             row("Acquisitions", "acquisitions"), row("Intangible assets bought", "intangible_purchases"),
             row("Free cash flow", "fcf"),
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


    # ---------------- v2: obesity sales per patient-year (the test) ----------------
    ob = {y: sum(q[f"{y}-Q{i}"]["obesity_dkk_m"] for i in range(1, 5)) for y in (2022, 2023, 2024, 2025)}
    p23, p24 = A(2023, "patients_obesity_m"), A(2024, "patients_obesity_m")
    g_pat_24 = 100 * (p24 / p23 - 1)
    g_pat_25 = A(2025, "patients_obesity_growth_pct")
    g_sal_24 = 57.0  # Annual Report 2024 p33, obesity sales growth at CER
    assert A(2024, "obesity_sales_growth_cer_pct") == g_sal_24
    g_sal_25 = A(2025, "obesity_sales_growth_cer_pct")
    pp24 = 100 * ((1 + g_sal_24 / 100) / (1 + g_pat_24 / 100) - 1)
    pp25 = 100 * ((1 + g_sal_25 / 100) / (1 + g_pat_25 / 100) - 1)
    lo24 = 100 * ((1 + g_sal_24 / 100) / ((p24 + 0.05) / (p23 - 0.05)) - 1)
    hi24 = 100 * ((1 + g_sal_24 / 100) / ((p24 - 0.05) / (p23 + 0.05)) - 1)
    p22 = A(2022, "patients_obesity_m")
    g_pat_23 = 100 * (p23 / p22 - 1)
    g_sal_23 = A(2023, "obesity_sales_growth_cer_pct")
    pp23 = 100 * ((1 + g_sal_23 / 100) / (1 + g_pat_23 / 100) - 1)
    put("obpat_g23", f"{g_pat_23:.0f}")
    put("obsal_g23", f"{g_sal_23:.0f}")
    put("obpp_23", f"+{pp23:.0f}")
    put("obpp_23_abs", f"{pp23:.0f}")
    put("obpp_24_abs", f"{-pp24:.0f}")
    put("obpp_25_abs", f"{-pp25:.0f}")
    put("obpp_23_lo", f"+{100 * ((1 + g_sal_23 / 100) / ((p23 + 0.05) / (p22 - 0.05)) - 1):.0f}")
    put("obpp_23_hi", f"+{100 * ((1 + g_sal_23 / 100) / ((p23 - 0.05) / (p22 + 0.05)) - 1):.0f}")
    put("obpat_22", f1(p22))
    put("obpat_g24", f"{g_pat_24:.0f}")
    put("obpat_g25", f"{g_pat_25:.0f}")
    put("obsal_g24", f"{g_sal_24:.0f}")
    put("obsal_g25", f"{g_sal_25:.0f}")
    put("obpp_24", f"{pp24:.0f}".replace("-", "−"))
    put("obpp_25", f"{pp25:.0f}".replace("-", "−"))
    put("obpp_24_lo", f"{lo24:.0f}".replace("-", "−"))
    put("obpp_24_hi", f"{hi24:.0f}".replace("-", "−"))
    put("obpat_23", f1(p23))
    put("obpat_24", f1(p24))
    g_dsal = A(2025, "diabetes_sales_growth_cer_pct")
    g_dpat = A(2025, "patients_diabetes_growth_pct")
    put("dpp_25", f"{100 * ((1 + g_dsal / 100) / (1 + g_dpat / 100) - 1):+.0f}".replace("-", "−"))
    put("dsal_g25", f"{g_dsal:.0f}")
    put("dpat_g25", f"{-g_dpat:.0f}")
    wr("chart_obesity_per_patient.csv", ["year", "patients_reached_growth_pct", "sales_growth_cer_pct", "sales_per_patient_year_change_pct"],
       [[2023, round(g_pat_23), round(g_sal_23), round(pp23)], [2024, round(g_pat_24), round(g_sal_24), round(pp24)],
        [2025, round(g_pat_25), round(g_sal_25), round(pp25)]])
    # the test: 2026 sales per patient-year at CER down 10% or more
    line = 15
    put("test_line", str(line))
    # mix alone: pill share of US Wegovy prescriptions from Q3's 47% to 60%, each form at its Q3 sales per prescription
    rel = round(per_pill, -1) / round(per_sc, -1)
    sh0 = pill_rx / (pill_rx + sc_rx)
    mix_eff = 100 * ((0.60 * rel + 0.40) / (sh0 * rel + (1 - sh0)) - 1)
    put("mix_share_to", "60")
    put("mix_eff", f"{mix_eff:.0f}".replace("-", "−"))
    put("mix_eff_abs", f"{-mix_eff:.0f}")
    pill_up = 15
    put("pill_up", str(pill_up))
    put("pill_q4_line", f"{round(round(per_pill, -1) * (1 + pill_up / 100), -1):,.0f}")
    put("inj_line", "10")
    put("inj_rx_noise", f"{100 * (sc_rx + 0.05) / sc_rx - 100:.1f}")
    put("pill_vs_sc_lo", f"{100 * (pill_sales / (pill_rx + 0.05)) / (sc_sales / (sc_rx - 0.05)):.0f}")
    put("pill_vs_sc_hi", f"{100 * (pill_sales / (pill_rx - 0.05)) / (sc_sales / (sc_rx + 0.05)):.0f}")
    put("selfpay", f"{A('2026-08', 'us_wegovy_pill_selfpay_share_approx_pct'):.0f}")
    put("highdose", f"{A('2026-08', 'us_wegovy_pill_trx_9_25mg_share_approx_pct'):.0f}")
    g9 = A("2026-9M", "adj_obesity_growth_cer_pct")
    put("ob9m_26_cer", f"{g9:.0f}")
    need = 100 * ((1 + g9 / 100) / (1 - line / 100) - 1)
    put("ob_need_pat", f"{need:.0f}")
    put("adj9m_dkk", f1(A("2026-9M", "adj_sales_growth_dkk_pct")))
    put("adj9m_cer", f1(A("2026-9M", "adj_sales_growth_cer_pct")))
    put("guide_aug", "−6% to 0%")
    put("guide_may", "−12% to −4%")
    assert A("2026", "guidance_adj_sales_growth_cer_low_pct_may") == -12 and A("2026", "guidance_adj_sales_growth_cer_high_pct_may") == -4
    assert A("2026", "guidance_adj_sales_growth_cer_low_pct_aug") == -6 and A("2026", "guidance_adj_sales_growth_cer_high_pct_aug") == 0

    # ---------------- v2: where the extra assets went, and the return without Catalent ----------------
    auc23, auc25 = A(2023, "auc_end"), A(2025, "auc_end")
    use23 = A(2023, "ppe_end") - auc23
    use25 = A(2025, "ppe_end") - auc25
    int23, int25 = A(2023, "intangibles_incl_goodwill"), A(2025, "intangible_assets") + A(2025, "goodwill")
    D = lambda x: float(_r(x / 1000, 1))  # displayed DKK bn
    for k, v in dict(auc23=auc23, auc25=auc25, use23=use23, use25=use25, int23=int23, int25=int25).items():
        put("bs_" + k, bn(v))
    br = [("Plant under construction", "Construction", D(auc25) - D(auc23)),
          ("Plant in use", "Plant in use", D(use25) - D(use23)),
          ("Intangible assets and goodwill", "Intangibles", D(int25) - D(int23))]
    tot_disp = D(A(2025, "noa_end")) - D(A(2023, "noa_end"))
    br.append(("Working capital and other, net", "Other", tot_disp - sum(b[2] for b in br)))
    wr("chart_asset_bridge.csv", ["label", "short", "change_2023_to_2025_dkk_bn"], [[a, b, round(c, 1)] for a, b, c in br])
    for a, b, c in br:
        put("br_" + b.split()[0].lower(), f"{round(c, 1):.1f}")
    put("br_total", f"{tot_disp:.1f}")
    cat_ex_auc = A(2024, "catalent_purchase_price") - A(2024, "catalent_auc")
    put("cat_price", bn(A(2024, "catalent_purchase_price")))
    put("cat_auc", bn(A(2024, "catalent_auc")))
    put("prov_q2_25", f1(A('2025-Q2', 'provision_340b_reversal_dkk_bn')))
    put("cat_cash", bn(A(2024, "catalent_cash_consideration")))
    put("cat_ppe", bn(A(2024, "catalent_ppe")))
    put("cat_gw", bn(A(2024, "catalent_goodwill")))
    put("cat_nonplant", bn(A(2024, "catalent_purchase_price") - A(2024, "catalent_ppe")))
    put("auc_tr_24", bn(A(2024, "auc_transfers_out")))
    put("auc_tr_25", bn(A(2025, "auc_transfers_out")))
    put("intang_25", bn(A(2025, "intangible_purchases")))
    org = {}
    for y in (2023, 2024, 2025):
        def ex(yy):
            v = A(yy, "noa_end") - A(yy, "auc_end")
            return v - cat_ex_auc if yy >= 2024 else v
        org[y] = 100 * A(y, "nopat") / ((ex(y - 1) + ex(y)) / 2)
        put(f"org_{y}", f1(org[y]))
    rows = []
    for y in years:
        r = [y, A(y, "roic_pct"), (round(float(V[f"prod_{y}"]), 1) if y >= 2022 else ""), (round(org[y], 1) if y >= 2023 else "")]
        rows.append(r)
    wr("chart_returns.csv", ["year", "roic_pct_novo", "return_excl_construction_pct", "return_excl_construction_and_catalent_pct"], rows)
    put("gm_24", f1(A(2024, "gross_margin_pct")))
    put("gm_25", f1(A(2025, "gross_margin_pct")))
    pr = {r["product"]: float(r["total_dkk_m"]) for r in rd("products_2025.csv")}
    put("sema_share", f"{100 * (pr['Ozempic'] + pr['Rybelsus'] + pr['Wegovy']) / pr['Total sales']:.0f}")
    put("per_sc_lo", f"{round(sc_sales / (sc_rx + 0.05), -1):,.0f}")
    put("per_sc_hi", f"{round(sc_sales / (sc_rx - 0.05), -1):,.0f}")
    put("per_pill_lo", f"{round(pill_sales / (pill_rx + 0.05), -1):,.0f}")
    put("per_pill_hi", f"{round(pill_sales / (pill_rx - 0.05), -1):,.0f}")


    # ---------------- v5: obesity sales per patient-year, moving annual totals each quarter ----------------
    mat = {r["period_end"]: float(r["obesity_people_reached_mat_m"]) for r in rd("obesity_people_reached_mat.csv")}
    ks = sorted(q)
    def ob_q(k):
        d = q[k]
        return d["obesity_adj_dkk_m"] if k >= "2026-Q1" else d["obesity_dkk_m"]
    rows, ppy = [], {}
    for per in sorted(mat):
        i = ks.index(per)
        sales = sum(ob_q(k) for k in ks[i - 3:i + 1])
        ppy[per] = sales / mat[per]
        rows.append([per, round(sales), mat[per], round(ppy[per], -1)])
    wr("chart_obesity_mat.csv", ["quarter", "obesity_sales_12m_dkk_m", "obesity_people_reached_12m_m", "sales_per_patient_year_dkk"], rows)
    first, last = sorted(mat)[0], sorted(mat)[-1]
    put("mat_first_q", first.replace("-", " "))
    put("mat_ppy_first", f"{round(ppy[first], -1):,.0f}")
    put("mat_ppy_last", f"{round(ppy[last], -1):,.0f}")
    put("mat_ppy_sep25", f"{round(ppy['2025-Q3'], -1):,.0f}")
    yoy = 100 * (round(ppy[last], -1) / round(ppy["2025-Q3"], -1) - 1)
    put("mat_yoy", f"{-yoy:.0f}")
    put("mat_pat_g_printed", "75")
    assert round(100 * (mat[last] / mat["2025-Q3"] - 1)) == 75
    s_last = float(rows[-1][1]); s_prev = [r for r in rows if r[0] == "2025-Q3"][0][1]
    put("mat_sales_last", bn(s_last))
    put("mat_sales_sep25", bn(s_prev))
    put("mat_ppy_last_lo", f"{round(s_last / (mat[last] + 0.05), -1):,.0f}")
    put("mat_ppy_last_hi", f"{round(s_last / (mat[last] - 0.05), -1):,.0f}")
    put("mat_sales_g", f"{100 * (s_last / s_prev - 1):.0f}")
    put("mat_pat_last", f1(mat[last]))
    put("mat_pat_sep25", f1(mat["2025-Q3"]))
    put("mat_pat_g", f"{100 * (mat[last] / mat['2025-Q3'] - 1):.0f}")
    lo = 100 * ((s_last / (mat[last] + 0.05)) / (s_prev / (mat["2025-Q3"] - 0.05)) - 1)
    hi = 100 * ((s_last / (mat[last] - 0.05)) / (s_prev / (mat["2025-Q3"] + 0.05)) - 1)
    put("mat_yoy_lo", f"{-hi:.0f}")
    put("mat_yoy_hi", f"{-lo:.0f}")
    falls = all(ppy[a] > ppy[b] for a, b in zip(sorted(mat), sorted(mat)[1:]))
    assert falls
    put("mat_n", str(len(mat) - 1))
    put("mat_ppy_q2_26", f"{round(ppy['2026-Q2'], -1):,.0f}")
    put("mat_q2_27_line", f"{round(round(ppy['2026-Q2'], -1) * (1 - line / 100), -2):,.0f}")
    # US share of obesity sales
    pr = {r["product"]: (float(r["total_dkk_m"]), float(r["us_operations_dkk_m"])) for r in rd("products_2025.csv")}
    put("us_ob_share_25", f"{100 * pr['Total Obesity care'][1] / pr['Total Obesity care'][0]:.0f}")
    us9 = sum(q[f"2026-Q{i}"]["us_obesity_dkk_m"] for i in (1, 2, 3)); ob9 = sum(q[f"2026-Q{i}"]["obesity_adj_dkk_m"] for i in (1, 2, 3))
    put("us_ob_share_9m26", f"{100 * us9 / ob9:.0f}")
    # pill-mix scenario scaled to group obesity sales (US Wegovy's share of Q3 2026 obesity sales)
    usw_share = (sc_sales + pill_sales) / q["2026-Q3"]["obesity_adj_dkk_m"]
    put("usw_share", f"{100 * usw_share:.0f}")
    put("mix_eff_group", f"{-mix_eff * usw_share:.0f}")
    # 2026 average pill share, Q1-Q3, from each quarter's US sales at Q3 2026 sales per prescription (an estimate)
    shares = []
    for i in (1, 2, 3):
        pr_q = q[f"2026-Q{i}"]["us_wegovy_pill_dkk_m"] / per_pill
        sc_q = q[f"2026-Q{i}"]["us_wegovy_dkk_m"] / per_sc
        shares.append(pr_q / (pr_q + sc_q))
        put(f"pill_sh_q{i}", f"{100 * shares[-1]:.0f}")
    sh_avg = sum(shares) / 3
    put("pill_sh_avg", f"{100 * sh_avg:.0f}")
    mix_avg = 100 * ((0.60 * rel + 0.40) / (sh_avg * rel + (1 - sh_avg)) - 1)
    put("mix_avg_us", f"{-mix_avg:.0f}")
    put("mix_avg_group", f"{-mix_avg * usw_share:.0f}")
    for to in (55, 60, 70):
        e = 100 * ((to / 100 * rel + (1 - to / 100)) / (sh0 * rel + (1 - sh0)) - 1)
        put(f"mix_from47_{to}", f"{-e * usw_share:.0f}")
    put("inj_q3_cer", f"{-A('2026-Q3', 'us_wegovy_inj_sales_growth_cer_pct'):.0f}")
    put("inj_9m_cer", f"{-A('2026-9M', 'us_wegovy_inj_sales_growth_cer_pct'):.0f}")
    put("inj_selfpay", f"{A('2026-Q3', 'us_wegovy_inj_selfpay_share_approx_pct'):.0f}")
    put("hd_share", f"{A('2026-Q3', 'us_wegovy_hd_share_of_inj_rx_approx_pct'):.0f}")
    put("pill_rx_q1", f1(A('2026-Q1', 'us_wegovy_pill_rx_m_approx')))
    put("pill_rx_q2", f1(A('2026-Q2', 'us_wegovy_pill_rx_m_approx')))
    put("list_cut", f"{A('2027-01', 'us_wegovy_list_price_cut_approx_pct'):.0f}")
    put("list_usd", f"{A('2027-01', 'us_wegovy_list_price_usd'):.0f}")
    put("fx_sens", f"{5 * float(V['us_ob_share_9m26']) / 100:.0f}")
    # Catalent premium only (know-how, goodwill, other intangibles at acquisition)
    prem = A(2024, "catalent_knowhow") + A(2024, "catalent_goodwill") + A(2024, "catalent_other_intangibles")
    put("cat_prem", bn(prem))
    # premium at carrying value: know-how as carried at each year end (goodwill is not amortised; other intangibles 90 at cost)
    prem_c = {yy: A(yy, "catalent_knowhow_carrying") + A(2024, "catalent_goodwill") + A(2024, "catalent_other_intangibles") for yy in (2024, 2025)}
    put("cat_prem_25", bn(prem_c[2025]))
    orgp = {}
    for y in (2023, 2024, 2025):
        def exp(yy):
            v = A(yy, "noa_end") - A(yy, "auc_end")
            return v - prem_c[yy] if yy >= 2024 else v
        orgp[y] = 100 * A(y, "nopat") / ((exp(y - 1) + exp(y)) / 2)
        put(f"orgp_{y}", f1(orgp[y]))
    rows = []
    for y in years:
        rows.append([y, A(y, "roic_pct"), (round(float(V[f"prod_{y}"]), 1) if y >= 2022 else ""), (round(orgp[y], 1) if y >= 2023 else "")])
    wr("chart_returns.csv", ["year", "roic_pct_novo", "return_excl_construction_pct", "return_excl_construction_and_catalent_premium_pct"], rows)
    put("rev_ob", f1(A("2026-9M", "obesity_340b_reversal_dkk_bn")))
    put("new_mkts", f"{A(2025, 'wegovy_new_markets'):.0f}")

    # ---------------- company card ----------------
    sp = rd("share_price.csv")
    p_now = float(sp[0]["b_share_avg_repurchase_price_dkk"])
    sh_now = float(sp[0]["total_a_and_b_shares"]) - float(sp[0]["treasury_b_shares"])
    p_25, sh_25 = float(sp[1]["b_share_avg_repurchase_price_dkk"]), float(sp[1]["total_a_and_b_shares"])
    mv_now, mv_25 = p_now * sh_now / 1e9, p_25 * sh_25 / 1e9
    put("mv_now", f"{mv_now:,.0f}")
    put("price_now", f"{p_now:.2f}")
    put("px_chg_pct", f"{100 * (p_now / p_25 - 1):.0f}".replace("-", "−"))
    s24, s25 = A(2024, "net_sales"), A(2025, "net_sales")
    np24, np25 = A(2024, "net_profit"), A(2025, "net_profit")
    company = {
        "sector": "Medicines for diabetes and obesity, Denmark",
        "stats": [
            {"label": "Revenue", "value": f"{s25 / 1000:.0f}bn", "note": f"DKK, FY25, {100 * (s25 / s24 - 1):+.1f}% y/y".replace("-", "−")},
            {"label": "Net income", "value": f"{np25 / 1000:.0f}bn", "note": f"DKK, FY25, {100 * (np25 / np24 - 1):+.1f}% y/y".replace("-", "−")},
            {"label": "Op. margin", "value": f"{A(2025, 'op_margin_pct'):.1f}%", "note": f"FY25, {A(2025, 'op_margin_pct') - A(2024, 'op_margin_pct'):+.1f} pts y/y".replace("-", "−")},
            {"label": "Market value", "value": f"{mv_now / 1000:.2f}tn", "note": "DKK, 11 Dec 2026"},
        ],
        "revenue": {"labels": ["FY21", "FY25"], "values": [round(A(y, "net_sales") / 1000, 1) for y in years],
                    "range": f"DKK {A(2021, 'net_sales') / 1000:.0f}bn to DKK {A(2025, 'net_sales') / 1000:.0f}bn"},
        "mix": [{"name": "GLP-1 diabetes", "pct": mix[0][2]}, {"name": "obesity", "pct": mix[1][2]},
                {"name": "insulin", "pct": mix[2][2]}, {"name": "other", "pct": 100 - mix[0][2] - mix[1][2] - mix[2][2]}],
    }
    os.makedirs(CONTENT, exist_ok=True)
    with open(os.path.join(CONTENT, "company.json"), "w") as f:
        json.dump(company, f, indent=1, ensure_ascii=False)
    # the data notes must describe what this script does (a stale line blocked two review rounds)
    src = open(os.path.join(DATA, "SOURCES.md")).read()
    for must in ("36,834", "40,944", "15,245", "obesity_people_reached_mat.csv", "chart_obesity_mat.csv", "2.6bn"):
        assert must in src, must
    assert "82,743" not in src and "6,104 of assets" not in src
    with open(os.path.join(CONTENT, "values.json"), "w") as f:
        json.dump(V, f, indent=1, ensure_ascii=False)
    for k in sorted(V):
        if k != "table_financials":
            print(k, "=", V[k])
    print(V["table_financials"])


if __name__ == "__main__":
    main()

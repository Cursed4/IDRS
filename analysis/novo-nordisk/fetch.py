"""Fetch Novo Nordisk's own financial workbooks and reports and write raw CSVs.

Source: novonordisk.com, Investors > Financial results (company publications), and the company's
share-repurchase announcements (Nasdaq Copenhagen company announcements, as distributed by Ritzau).
Usage:  python analysis/novo-nordisk/fetch.py      # download (cached) and write docs/data/novo-nordisk/*.csv

Quarterly figures: each Q4 workbook carries eight quarters (two years); each quarter is taken from the
NEWEST workbook that contains it (later workbooks carry restatements, e.g. the 2025 regional structure).
2026 quarters come from the 2026 workbooks, which also give 'adjusted' figures that exclude the
one-off reversal of the US 340B provision in Q1 2026 (DKK 26,760 million of sales).
Annual-report figures that are not in the workbooks are typed below with their PDF page, and checked.
"""
import csv
import os
import re
import urllib.request

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.join(ROOT, "docs", "data", "novo-nordisk")
B = "https://www.novonordisk.com/content/dam/nncorp/global/en/investors/"

FILES = [
    ("pdfs/financial-results/2021/Q4-2021-financial-workbook.xlsx", "q4_2021_wb.xlsx"),
    ("irmaterial/downloadable_financial_data/2023/q4-2023-financial-data.xlsx", "q4_2023_wb.xlsx"),
    ("irmaterial/annual_report/2026/Q4-2025-financial-workbook.xlsx", "q4_2025_wb.xlsx"),
    ("pdfs/financial-results/2026/Q1-2026-financial-workbook.xlsx", "q1_2026_wb.xlsx"),
    ("pdfs/financial-results/2026/Financial%20Workbook%20Q2%202026.xlsx", "q2_2026_wb.xlsx"),
    ("pdfs/financial-results/2026/Q3-2026-financial-workbook.xlsx", "q3_2026_wb.xlsx"),
    ("pdfs/financial-results/2026/Q3-2026-full-presentation.pdf", "q3_2026_pres.pdf"),
    ("pdfs/financial-results/2026/Q1-2026-investor-presentation.pdf", "q1_2026_pres.pdf"),
    ("pdfs/financial-results/2026/Q4-2025-investor-presentation-4Feb.pdf", "q4_2025_pres.pdf"),
    ("irmaterial/annual_report/2026/novo-nordisk-annual-report-2025.pdf", "ar2025.pdf"),
    ("irmaterial/annual_report/2025/novo-nordisk-annual-report-2024.pdf", "ar2024.pdf"),
    ("irmaterial/annual_report/2024/novo-nordisk-annual-report-2023.pdf", "ar2023.pdf"),
]
# Quarterly financial reports (company announcements), full text with the "people/patients reached" table
# (moving annual totals). Distributed by GlobeNewswire and Ritzau for Novo Nordisk.
REPORTS = [
    ("https://via.ritzau.dk/files/90446/14780480/337806/en", "ann_q4_2025.pdf", "2025-Q4", "Company announcement, financial report 1 January to 31 December 2025 (3 February 2026)"),
    ("https://ml-eu.globenewswire.com/Resource/Download/2c05f453-837b-4311-9d2c-53303c9628d0", "ann_q1_2026.pdf", "2026-Q1", "Company announcement, financial report 1 January to 31 March 2026 (6 May 2026)"),
    ("https://ml-eu.globenewswire.com/Resource/Download/59861be7-056f-420d-985b-a7e976f8426d", "ann_q2_2026.pdf", "2026-Q2", "Company announcement, financial report 1 January to 30 June 2026 (4 August 2026)"),
    ("https://ml-eu.globenewswire.com/Resource/Download/8d56aec0-b469-4180-81ee-3c3c000beca2", "ann_q3_2026.pdf", "2026-Q3", "Company announcement No 65/2026, financial report 1 January to 30 September 2026 (4 November 2026)"),
]
# Obesity people/patients reached, moving annual total (millions), as printed: (period, value, report, pdf page)
MAT = [("2024-Q4", 2.2, "2025-Q4", 25), ("2025-Q4", 3.6, "2025-Q4", 25),
       ("2025-Q1", 2.6, "2026-Q1", 18), ("2026-Q1", 4.1, "2026-Q1", 18),
       ("2025-Q2", 2.9, "2026-Q2", 22), ("2026-Q2", 4.9, "2026-Q2", 22),
       ("2025-Q3", 3.2, "2026-Q3", 19), ("2026-Q3", 5.6, "2026-Q3", 19)]
BUYBACK = ("https://via.ritzau.dk/pressemeddelelse/15348489/novo-nordisk-as?publisherId=90446", "buyback_2026-12-14.html")


def get(url, name):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name)
    if not os.path.exists(path) or os.path.getsize(path) < 1000:
        with urllib.request.urlopen(url, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def norm(s):
    s = str(s or "").replace("\xa0", " ").replace("®", "")
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"(?<=[a-z)])\d(,\d)*$", "", s).strip()  # footnote digits


def num(v):
    if v is None or isinstance(v, str):
        return None
    v = float(v)
    return round(v / 1e6) if abs(v) >= 1e7 else v  # the 2026 workbooks store whole kroner


# Labels in the quarterly sheets (old and new names) -> our item name.
QITEMS = {
    "Net sales": "net_sales",
    "Operating profit": "ebit", "Operating profit (EBIT)": "ebit",
    "Net profit": "net_profit",
    "Capital expenditure": "capex", "Capital expenditure (PP&E)": "capex",
    "Free cash flow": "fcf",
    "Total GLP-1": "glp1",
    "Total insulin": "insulin",
    "Obesity care (Saxenda and Wegovy)": "obesity", "Total Obesity care": "obesity",
    "Wegovy": "wegovy",
    "Biopharm total": "rare", "Rare disease total": "rare",
    "US Operations": "us", "The US": "us_old",
    "International Operations": "io",
}


def quarterly_from_q4(path):
    """{(year, q): {item: value}} from a Q4 workbook's first sheet (eight quarters)."""
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb.worksheets[0]
    rows = list(ws.iter_rows(values_only=True))
    # A header is a row with years followed by a row with Q4 Q3 Q2 Q1. A sheet can hold a second,
    # restated block further down (the Q4 2025 workbook restates 2023 regions); it overrides the first.
    out, cols, seen = {}, {}, set()
    for i, r in enumerate(rows):
        years = [(j, int(float(v))) for j, v in enumerate(r)
                 if re.fullmatch(r"20[12]\d(\.0)?", str(v).strip() if v is not None else "")]
        if years and i + 1 < len(rows):
            qrow = rows[i + 1]
            new = {}
            for j, y in years:
                for k in range(4):
                    qv = str(qrow[j + k] or "").strip() if j + k < len(qrow) else ""
                    if re.fullmatch(r"Q[1-4]", qv):
                        new[(y, int(qv[1]))] = j + k
            if new:
                cols, seen = new, set()
                continue
        lab = norm(r[0])
        if lab.startswith("- ") or lab.startswith("-"):
            lab = lab.lstrip("- ").strip()
        if lab in QITEMS and lab not in seen and cols:
            seen.add(lab)
            for key, j in cols.items():
                v = num(r[j])
                if v is not None:
                    out.setdefault(key, {})[QITEMS[lab]] = v
    return out


def highlights_2026(path, q):
    """Quarter's reported and adjusted figures from a 2026 workbook."""
    wb = openpyxl.load_workbook(path, data_only=True)
    d = {}
    for r in wb["Performance highlights"].iter_rows(values_only=True):
        lab = norm(r[0])
        m = {"Net sales": "net_sales", "Adjusted net sales": "adj_sales", "Operating profit (EBIT)": "ebit",
             "Adjusted operating profit (EBIT)": "adj_ebit", "Net profit": "net_profit",
             "Capital expenditure (PP&E)": "capex", "Free cash flow": "fcf",
             "Wegovy injectable": "wegovy", "Wegovy pill": "wegovy_pill"}
        if lab in m and m[lab] not in d:
            d[m[lab]] = num(r[1])
    ws = wb["Adjusted sales - Q"]
    for r in ws.iter_rows(values_only=True):
        if norm(r[0]) == "Total adjusted sales":
            d["us"], d["io"] = num(r[4]), num(r[5])
            assert d["us"] + d["io"] == num(r[3]) == d["adj_sales"], (q, r)
        if norm(r[1]) in ("Total GLP-1 diabetes",) and "glp1_diab" not in d:
            d["glp1_diab"] = num(r[3])
        if norm(r[1]) == "Total insulin" and "insulin" not in d:
            d["insulin"] = num(r[3])
        if norm(r[1]).lower() in ("total obesity", "total obesity care") and "obesity_adj" not in d:
            d["obesity_adj"] = num(r[3])
            d["us_obesity"] = num(r[4])
        if norm(r[1]).lower() in ("blood & endocrine disorders total", "rare disease total", "blood & endocrine disorders") and "rare" not in d:
            d["rare"] = num(r[3])
        if norm(r[1]) == "Wegovy injectable" and "us_wegovy" not in d:
            d["us_wegovy"] = num(r[4])
        if norm(r[1]) == "Wegovy pill" and "us_wegovy_pill" not in d:
            d["us_wegovy_pill"] = num(r[4])
    return d


def balance_2026q3(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    d, seen = {}, {}
    for r in wb["BS"].iter_rows(values_only=True):
        lab = norm(r[0])
        if not lab or num(r[1]) is None:
            continue
        seen[lab] = seen.get(lab, 0) + 1
        key = lab if seen[lab] == 1 else lab + " (2)"
        d[key] = round(float(r[1]) / 1e6)  # whole kroner -> DKK million
    return d


# ---- Figures typed from the annual reports (PDF page numbers), checked in main() ----
# Net operating assets (NOA), year end, and ROIC numerator (operating profit after tax), DKK million.
AR = [
    # year, item, value, document, pdf page
    (2021, "noa_end", 78959, "Annual Report 2023", 84), (2022, "noa_end", 84529, "Annual Report 2023", 84),
    (2023, "noa_end", 100602, "Annual Report 2023", 84), (2024, "noa_end", 218493, "Annual Report 2025", 117),
    (2025, "noa_end", 290880, "Annual Report 2025", 117),
    (2021, "noa_avg", 68634, "Annual Report 2023", 84), (2022, "noa_avg", 81744, "Annual Report 2023", 84),
    (2023, "noa_avg", 92566, "Annual Report 2023", 84), (2024, "noa_avg", 159548, "Annual Report 2024", 136),
    (2025, "noa_avg", 254687, "Annual Report 2025", 117),
    (2021, "nopat", 47384, "Annual Report 2023", 84), (2022, "nopat", 60146, "Annual Report 2023", 84),
    (2023, "nopat", 81957, "Annual Report 2023", 84), (2024, "nopat", 101901, "Annual Report 2024", 136),
    (2025, "nopat", 100212, "Annual Report 2025", 117),
    (2021, "roic_pct", 69.0, "Annual Report 2025", 8), (2022, "roic_pct", 73.6, "Annual Report 2025", 8),
    (2023, "roic_pct", 88.5, "Annual Report 2025", 8), (2024, "roic_pct", 63.9, "Annual Report 2025", 8),
    (2025, "roic_pct", 39.3, "Annual Report 2025", 8),
    # Assets under construction (carrying amount, year end), note on property, plant and equipment
    # 2021 construction: printed in AR2023 as the 2022 opening cost (construction carries no depreciation)
    (2021, "auc_end", 11091, "Annual Report 2023", 63), (2022, "auc_end", 22361, "Annual Report 2023", 63),
    (2023, "auc_end", 39663, "Annual Report 2023", 63), (2024, "auc_end", 85497, "Annual Report 2025", 96),
    (2025, "auc_end", 130622, "Annual Report 2025", 96),
    (2025, "ppe_end", 208378, "Annual Report 2025", 96), (2024, "ppe_end", 161680, "Annual Report 2025", 96),
    (2023, "ppe_end", 90961, "Annual Report 2023", 63),
    (2025, "auc_impairment", 3575, "Annual Report 2025", 96), (2024, "auc_impairment", 524, "Annual Report 2025", 96),
    # Five-year overview
    (2021, "net_sales", 140800, "Annual Report 2025", 8), (2022, "net_sales", 176954, "Annual Report 2025", 8),
    (2023, "net_sales", 232261, "Annual Report 2025", 8), (2024, "net_sales", 290403, "Annual Report 2025", 8),
    (2025, "net_sales", 309064, "Annual Report 2025", 8),
    (2021, "ebit", 58644, "Annual Report 2025", 8), (2022, "ebit", 74809, "Annual Report 2025", 8),
    (2023, "ebit", 102574, "Annual Report 2025", 8), (2024, "ebit", 128339, "Annual Report 2025", 8),
    (2025, "ebit", 127658, "Annual Report 2025", 8),
    (2021, "net_profit", 47757, "Annual Report 2025", 8), (2022, "net_profit", 55525, "Annual Report 2025", 8),
    (2023, "net_profit", 83683, "Annual Report 2025", 8), (2024, "net_profit", 100988, "Annual Report 2025", 8),
    (2025, "net_profit", 102434, "Annual Report 2025", 8),
    (2021, "capex", 6335, "Annual Report 2025", 8), (2022, "capex", 12146, "Annual Report 2025", 8),
    (2023, "capex", 25806, "Annual Report 2025", 8), (2024, "capex", 47164, "Annual Report 2025", 8),
    (2025, "capex", 60140, "Annual Report 2025", 8),
    (2021, "acquisitions", 18283, "Annual Report 2025", 8), (2022, "acquisitions", 7075, "Annual Report 2025", 8),
    (2023, "acquisitions", 0, "Annual Report 2025", 8), (2024, "acquisitions", 82163, "Annual Report 2025", 8),
    (2025, "acquisitions", 0, "Annual Report 2025", 8),
    (2021, "fcf", 29319, "Annual Report 2025", 8), (2022, "fcf", 57362, "Annual Report 2025", 8),
    (2023, "fcf", 68326, "Annual Report 2025", 8), (2024, "fcf", -14707, "Annual Report 2025", 8),
    (2025, "fcf", 28295, "Annual Report 2025", 8),
    (2021, "net_debt", -5031, "Annual Report 2025", 8), (2022, "net_debt", 2319, "Annual Report 2025", 8),
    (2023, "net_debt", 8950, "Annual Report 2025", 8), (2024, "net_debt", -69713, "Annual Report 2025", 8),
    (2025, "net_debt", -95424, "Annual Report 2025", 8),
    (2021, "op_margin_pct", 41.7, "Annual Report 2025", 8), (2022, "op_margin_pct", 42.3, "Annual Report 2025", 8),
    (2023, "op_margin_pct", 44.2, "Annual Report 2025", 8), (2024, "op_margin_pct", 44.2, "Annual Report 2025", 8),
    (2025, "op_margin_pct", 41.3, "Annual Report 2025", 8),
    (2025, "closing_share_price_dkk", 325, "Annual Report 2025", 8),
    (2025, "shares_total_m", 4465, "Annual Report 2025", 8),
    (2025, "restructuring_cost_approx", 8000, "Annual Report 2025", 16),
    # Gross-to-net (note 2.1)
    (2023, "gross_sales", 608645, "Annual Report 2025", 88), (2024, "gross_sales", 680563, "Annual Report 2025", 88),
    (2025, "gross_sales", 729423, "Annual Report 2025", 88),
    (2023, "us_deductions", 357928, "Annual Report 2025", 88), (2024, "us_deductions", 367039, "Annual Report 2025", 88),
    (2025, "us_deductions", 394631, "Annual Report 2025", 88),
    (2023, "nonus_deductions", 18456, "Annual Report 2025", 88), (2024, "nonus_deductions", 23121, "Annual Report 2025", 88),
    (2025, "nonus_deductions", 25728, "Annual Report 2025", 88),
    # Obesity market (Novo's statements, IQVIA-based): market volume growth and Novo's volume share
    (2024, "obesity_market_volume_growth_pct", 119, "Annual Report 2024", 33),
    (2024, "obesity_volume_share_pct", 70.4, "Annual Report 2024", 33),
    (2025, "obesity_market_volume_growth_pct", 104, "Annual Report 2025", 15),
    (2025, "obesity_volume_share_pct", 59.6, "Annual Report 2025", 15),
    (2024, "obesity_sales_growth_cer_pct", 57, "Annual Report 2024", 33),
    (2023, "obesity_sales_growth_cer_pct", 154, "Annual Report 2023", 34),
    (2025, "obesity_sales_growth_cer_pct", 31, "Annual Report 2025", 15),
    (2025, "diabetes_value_share_pct", 30.1, "Annual Report 2025", 15),
    (2024, "gross_margin_pct", 84.7, "Annual Report 2025", 8), (2025, "gross_margin_pct", 81.0, "Annual Report 2025", 8),
    (2021, "intangible_purchases", 1050, "Annual Report 2025", 8), (2022, "intangible_purchases", 2607, "Annual Report 2025", 8),
    (2023, "intangible_purchases", 13090, "Annual Report 2025", 8), (2024, "intangible_purchases", 4145, "Annual Report 2025", 8),
    (2025, "intangible_purchases", 29973, "Annual Report 2025", 8),
    # patients reached (volume divided by the annual dose per patient; Annual Report 2025 p56 accounting policy)
    (2021, "patients_total_m", 34.9, "Annual Report 2025", 8), (2022, "patients_total_m", 36.9, "Annual Report 2025", 8),
    (2023, "patients_total_m", 41.6, "Annual Report 2025", 8), (2024, "patients_total_m", 45.2, "Annual Report 2025", 8),
    (2025, "patients_total_m", 45.6, "Annual Report 2025", 8),
    (2022, "patients_obesity_m", 0.6, "Annual Report 2024", 75), (2023, "patients_obesity_m", 1.1, "Annual Report 2024", 75),
    (2024, "patients_obesity_m", 2.2, "Annual Report 2024", 75),
    (2022, "patients_diabetes_m", 36.3, "Annual Report 2024", 75), (2023, "patients_diabetes_m", 40.5, "Annual Report 2024", 75),
    (2024, "patients_diabetes_m", 43.0, "Annual Report 2024", 75),
    (2025, "patients_obesity_growth_pct", 64, "Annual Report 2025", 52),
    (2025, "patients_diabetes_growth_pct", -2, "Annual Report 2025", 52),
    (2025, "diabetes_sales_growth_cer_pct", 4, "Annual Report 2025", 15),
    # Catalent fill-finish sites (note 5.3): final purchase price allocation
    (2024, "catalent_purchase_price", 81739, "Annual Report 2025", 110),  # final allocation (provisional: 82,743)
    (2024, "catalent_cash_consideration", 82146, "Annual Report 2025", 110),
    (2024, "catalent_ppe", 24034, "Annual Report 2025", 110),
    (2024, "catalent_goodwill", 15245, "Annual Report 2025", 110),
    (2024, "catalent_knowhow", 41102, "Annual Report 2025", 110),
    (2024, "catalent_other_intangibles", 90, "Annual Report 2025", 110),
    (2024, "catalent_knowhow_carrying", 40944, "Annual Report 2025", 95),
    (2025, "catalent_knowhow_carrying", 36834, "Annual Report 2025", 95),
    (2025, "wegovy_new_markets", 35, "Annual Report 2025", 52),
    (2024, "catalent_auc", 6104, "Annual Report 2025", 96),
    # transfers out of assets under construction into plant in use (note 3.3)
    (2024, "auc_transfers_out", 6453, "Annual Report 2025", 96), (2025, "auc_transfers_out", 6613, "Annual Report 2025", 96),
    # ROIC denominator components (intangible assets including goodwill)
    (2023, "intangibles_incl_goodwill", 60406, "Annual Report 2023", 84),
    (2025, "intangible_assets", 110208, "Annual Report 2025", 117), (2025, "goodwill", 19845, "Annual Report 2025", 117),
    (2025, "diabetes_value_share_change_pts", -3.6, "Annual Report 2025", 15),
    (2025, "glp1_diabetes_value_share_pct", 45.8, "Annual Report 2025", 15),
]
# Q3 2026 investor presentation (4 Nov 2026), slide 9: US Wegovy total prescriptions in Q3 2026,
# million sold units, as printed on the chart ("~4.1" injection, "~3.6" pill); slide 14: 2026 outlook.
PRES = [
    ("2026-Q3", "us_wegovy_sc_rx_m_approx", 4.1, "Q3 2026 investor presentation", 9),
    ("2026-Q3", "us_wegovy_pill_rx_m_approx", 3.6, "Q3 2026 investor presentation", 9),
    ("2026", "guidance_adj_sales_growth_cer_low_pct_feb", -13, "Full year 2025 investor presentation", 18),
    ("2026", "guidance_adj_sales_growth_cer_high_pct_feb", -5, "Full year 2025 investor presentation", 18),
    ("2026", "guidance_adj_sales_growth_cer_low_pct_nov", -2, "Q3 2026 investor presentation", 14),
    ("2026", "guidance_adj_sales_growth_cer_high_pct_nov", 2, "Q3 2026 investor presentation", 14),
    ("2026", "guidance_capex_dkk_bn_feb", 55, "Full year 2025 investor presentation", 18),
    ("2026", "guidance_capex_dkk_bn_nov", 50, "Q3 2026 investor presentation", 14),
    # slide 88: weekly injectable GLP-1 diabetes sales, H1 2026 against H1 2025; price decline in early-LoE markets
    ("2026-9M", "adj_sales_growth_dkk_pct", 0.2, "Q3 2026 financial workbook (Performance highlights)", 0),
    ("2026-9M", "adj_sales_growth_cer_pct", 2.4, "Q3 2026 financial workbook (Performance highlights)", 0),
    ("2026-9M", "adj_obesity_growth_cer_pct", 20, "Q3 2026 financial workbook (Sales IFRS reconciliation - YTD)", 0),
    ("2026", "guidance_adj_sales_growth_cer_low_pct_may", -12, "Q1 2026 investor presentation", 11),
    ("2026", "guidance_adj_sales_growth_cer_high_pct_may", -4, "Q1 2026 investor presentation", 11),
    ("2026", "guidance_adj_sales_growth_cer_low_pct_aug", -6, "Q3 2026 investor presentation", 14),
    ("2026", "guidance_adj_sales_growth_cer_high_pct_aug", 0, "Q3 2026 investor presentation", 14),
    ("2026-H1", "early_loe_markets_sales_growth_pct", -15, "Q3 2026 investor presentation", 88),
    ("2026-H1", "late_loe_markets_sales_growth_pct", 32, "Q3 2026 investor presentation", 88),
    ("2026", "early_loe_price_decline_low_pct", -50, "Q3 2026 investor presentation", 88),
    ("2026", "early_loe_price_decline_high_pct", -70, "Q3 2026 investor presentation", 88),
    # slide 7 (IQVIA, July 2026, rolling three months) and slide 9 (IQVIA, 2 October 2026)
    ("2026-Q3", "us_wegovy_inj_sales_growth_cer_pct", -13, "Q3 2026 financial report (company announcement)", 8),
    ("2026-9M", "us_wegovy_inj_sales_growth_cer_pct", -15, "Q3 2026 financial report (company announcement)", 8),
    ("2026-Q3", "us_wegovy_inj_selfpay_share_approx_pct", 35, "Q3 2026 financial report (company announcement)", 5),
    ("2026-Q3", "us_wegovy_hd_share_of_inj_rx_approx_pct", 5, "Q3 2026 financial report (company announcement)", 5),
    ("2026-Q1", "us_wegovy_pill_rx_m_approx", 1.3, "Q1 2026 financial report (company announcement)", 5),
    ("2026-Q2", "us_wegovy_pill_rx_m_approx", 2.9, "Q2 2026 financial report (company announcement)", 5),
    ("2027-01", "us_wegovy_list_price_cut_approx_pct", 50, "Q3 2026 financial report (company announcement)", 15),
    ("2027-01", "us_wegovy_list_price_usd", 675, "Q3 2026 financial report (company announcement)", 15),
    ("2026-9M", "obesity_340b_reversal_dkk_bn", 2.4, "Q3 2026 financial workbook (Sales IFRS reconciliation - YTD)", 0),
    ("2025-Q2", "provision_340b_reversal_dkk_bn", 2.6, "Q2 2026 financial report (company announcement)", 4),
    ("2026-08", "us_wegovy_pill_selfpay_share_approx_pct", 90, "Q3 2026 investor presentation", 82),
    ("2026-08", "us_wegovy_pill_trx_9_25mg_share_approx_pct", 30, "Q3 2026 investor presentation", 82),
    ("2026-07", "io_glp1_volume_share_pct", 54, "Q3 2026 investor presentation", 7),
    ("2026-10", "us_wegovy_obesity_nbrx_share_min_pct", 50, "Q3 2026 investor presentation", 9),
    ("2026-10", "us_wegovy_pill_oral_nbrx_share_approx_pct", 80, "Q3 2026 investor presentation", 9),
    # Q3 2026 financial workbook, sheet BS, note 2: major impairments in the first nine months of 2026
    ("2026-9M", "major_impairments_dkk_bn", 15.0, "Q3 2026 financial workbook (BS, note 2)", 0),
    ("2026-9M", "impairment_manufacturing_rightsizing_dkk_bn", 4.1, "Q3 2026 financial workbook (BS, note 2)", 0),
]


def ar_checks(ar):
    for y in range(2022, 2026):
        avg = (ar[(y, "noa_end")] + ar[(y - 1, "noa_end")]) / 2
        assert abs(avg - ar[(y, "noa_avg")]) <= 1, (y, avg)
    for y in range(2021, 2026):
        r = 100 * ar[(y, "nopat")] / ar[(y, "noa_avg")]
        assert abs(r - ar[(y, "roic_pct")]) < 0.051, (y, r)
        m = 100 * ar[(y, "ebit")] / ar[(y, "net_sales")]
        assert abs(m - ar[(y, "op_margin_pct")]) < 0.051, (y, m)
    # all 2024 acquisitions = Catalent cash consideration - cash acquired (664) + another site (681), note 5.3
    assert ar[(2024, "catalent_cash_consideration")] - 664 + 681 == ar[(2024, "acquisitions")]
    for y in (2023, 2024, 2025):
        assert ar[(y, "gross_sales")] - ar[(y, "us_deductions")] - ar[(y, "nonus_deductions")] == ar[(y, "net_sales")], y


def buyback():
    import html as H
    p = get(*BUYBACK)
    t = open(p, encoding="utf-8", errors="ignore").read()
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    t = re.sub(r"\s+", " ", H.unescape(re.sub(r"<[^>]+>", " ", t)))
    assert "Bagsværd, Denmark, 14 December 2026" in t
    m = re.search(r"11 December 2026 ([\d,]+) ([\d.]+) ([\d,]+)", t)
    tre = re.search(r"owns a total of ([\d,]+) B shares", t)
    tot = re.search(r"total amount of A and B shares in the company is ([\d,]+)", t)
    return {"date": "2026-12-11", "avg_price_dkk": float(m.group(2)),
            "treasury_shares": int(tre.group(1).replace(",", "")), "total_shares": int(tot.group(1).replace(",", ""))}


def main():
    paths = {name: get(B + rel, name) for rel, name in FILES}
    os.makedirs(OUT, exist_ok=True)
    q = {}
    for name in ["q4_2021_wb.xlsx", "q4_2023_wb.xlsx", "q4_2025_wb.xlsx"]:  # oldest first; newer override
        for k, d in quarterly_from_q4(paths[name]).items():
            q.setdefault(k, {}).update(d)
    for i, name in enumerate(["q1_2026_wb.xlsx", "q2_2026_wb.xlsx", "q3_2026_wb.xlsx"], start=1):
        q[(2026, i)] = highlights_2026(paths[name], i)
    for k in q:  # before 2023 the regions follow the old structure (North America / International)
        if k[0] < 2023 and "io" in q[k]:
            q[k]["io_old"] = q[k].pop("io")
    keys = sorted(k for k in q if k[0] >= 2021)
    items = ["net_sales", "adj_sales", "us", "io", "us_old", "io_old", "glp1", "glp1_diab", "insulin", "obesity", "obesity_adj", "wegovy",
             "wegovy_pill", "us_obesity", "us_wegovy", "us_wegovy_pill", "rare", "ebit", "adj_ebit", "net_profit", "capex", "fcf"]
    with open(os.path.join(OUT, "quarterly_figures.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["quarter"] + [i + "_dkk_m" for i in items])
        for k in keys:
            w.writerow([f"{k[0]}-Q{k[1]}"] + [q[k].get(i, "") for i in items])
    ar = {(y, it): v for y, it, v, _, _ in AR}
    ar_checks(ar)
    # quarterly sums against the annual reports (2021 to 2025)
    for y in range(2021, 2026):
        for it in ("net_sales", "ebit", "net_profit"):
            s = sum(q[(y, k)][it] for k in range(1, 5))
            assert abs(s - ar[(y, it)]) <= 2, (y, it, s, ar[(y, it)])
    with open(os.path.join(OUT, "annual_report_figures.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["period", "item", "value", "unit", "document", "pdf_page"])
        for y, it, v, doc, pg in AR:
            unit = "markets" if it.endswith("_markets") else "%" if it.endswith("_pct") else ("percentage points" if it.endswith("_pts") else ("DKK" if it.endswith("_dkk") else ("million" if it.endswith("_m") else "DKK million")))
            w.writerow([y, it, v, unit, doc, pg])
        for per, it, v, doc, pg in PRES:
            pg = pg or ""
            unit = "%" if it.endswith("_pct") or "_pct_" in it else ("DKK billion" if "dkk_bn" in it else ("USD" if it.endswith("_usd") else "million units"))
            w.writerow([per, it, v, unit, doc, pg])
    # 2025 sales by product (full-year sheet of the Q4 2025 workbook)
    wbp = openpyxl.load_workbook(paths["q4_2025_wb.xlsx"], data_only=True)
    prod = {}
    for r in wbp["Sales - YTD"].iter_rows(values_only=True):
        lab = norm(r[2] or r[1] or r[0])
        if lab in ("Ozempic", "Victoza", "Rybelsus", "Wegovy", "Saxenda", "Total Obesity care", "Total sales") and lab not in prod:
            prod[lab] = (num(r[3]), num(r[4]), num(r[5]))
    with open(os.path.join(OUT, "products_2025.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["product", "total_dkk_m", "us_operations_dkk_m", "international_operations_dkk_m"])
        for k, v in prod.items():
            w.writerow([k, *v])
    assert prod["Total sales"][0] == ar[(2025, "net_sales")]
    wb = openpyxl.load_workbook(paths["q3_2026_wb.xlsx"], data_only=True)
    for r in wb["Performance highlights"].iter_rows(values_only=True):
        if norm(r[0]) == "Adjusted net sales":
            assert round(100 * r[5], 1) == 0.2 and round(100 * r[6], 1) == 2.4, r
    for r in wb["Sales IFRS reconciliation - YTD"].iter_rows(values_only=True):
        if norm(r[0]) == "Total Obesity":
            assert round(100 * r[10]) == 20, r
            assert round(r[3] / 1e9, 1) == 2.4, r
    # obesity people reached (moving annual totals) from the quarterly reports: check each typed value in the text
    import subprocess
    docs = {}
    for url, name, per, title in REPORTS:
        path = get(url, name)
        txt = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True).stdout
        pages = txt.split("\f")
        docs[per] = (title, pages)
    with open(os.path.join(OUT, "obesity_people_reached_mat.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["period_end", "obesity_people_reached_mat_m", "document", "pdf_page"])
        for per, v, rep, pg in sorted(MAT):
            title, pages = docs[rep]
            page = pages[pg - 1]
            i = re.search(r"(?:People|Patients) reached with Novo(?: Nordisk(?:'s|’s)?)? obesity(?: care)? products", page, re.I).end()
            nums = re.findall(r"\b\d+\.\d\b", page[i:i + 400])
            m = nums[:2] if len(nums) >= 2 else None
            assert m, (rep, pg)
            cur, prev = float(m[0]), float(m[1])
            assert v in (cur, prev), (per, v, cur, prev)
            w.writerow([per, v, title, pg])
    bb = buyback()
    with open(os.path.join(OUT, "share_price.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "b_share_avg_repurchase_price_dkk", "total_a_and_b_shares", "treasury_b_shares", "document"])
        w.writerow([bb["date"], bb["avg_price_dkk"], bb["total_shares"], bb["treasury_shares"],
                    "Company announcement 'Share repurchase programme', 14 December 2026"])
        w.writerow(["2025-12-31", ar[(2025, "closing_share_price_dkk")], ar[(2025, "shares_total_m")] * 1_000_000, "",
                    "Annual Report 2025, five-year overview (closing share price)"])
    # balance sheet at 30 Sep 2026 -> net operating assets on the annual report's definition
    bs = balance_2026q3(paths["q3_2026_wb.xlsx"])
    noa = (bs["TOTAL EQUITY"] - bs["Investments in associated companies"] - bs["Other financial assets"]
           - bs["Marketable securities"] - bs["Derivative financial instruments"] - bs["Cash at bank"]
           + bs["Borrowings"] + bs["Borrowings (2)"] + bs["Derivative financial instruments (2)"])
    # the same formula on the 31 December 2025 balance sheet must give the annual report's 290,880
    wb25 = openpyxl.load_workbook(paths["q4_2025_wb.xlsx"], data_only=True)
    b25, seen25 = {}, {}
    for r in wb25["BS"].iter_rows(values_only=True):
        lab = norm(r[0])
        if not lab or not isinstance(r[1], (int, float)):
            continue
        seen25[lab] = seen25.get(lab, 0) + 1
        b25[lab if seen25[lab] == 1 else lab + " (2)"] = r[1]
    noa25 = (b25["TOTAL EQUITY"] - b25["Investments in associated companies"] - b25["Other financial assets"]
             - b25["Marketable securities"] - b25["Derivative financial instruments"] - b25["Cash at bank"]
             + b25["Borrowings"] + b25["Borrowings (2)"] + b25["Derivative financial instruments (2)"])
    assert round(noa25) == ar[(2025, "noa_end")], noa25
    with open(os.path.join(OUT, "balance_2026q3.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["item", "dkk_m_30_sep_2026"])
        for k, v in bs.items():
            w.writerow([k, v])
        w.writerow(["Net operating assets (computed: equity less associates, other financial assets, "
                    "marketable securities, derivative assets and cash, plus borrowings and derivative liabilities)", noa])
    print("quarters", len(keys), "NOA 30 Sep 2026", noa, "buyback", bb)


if __name__ == "__main__":
    main()

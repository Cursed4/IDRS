"""Fetch Nubank's (Nu Holdings) own historical-data workbook and share price, and Banco Central do Brasil series.

Sources (all fetched by this script; nothing typed by hand):
  1. Nu Holdings, "Nu Holdings Historical Data 3Q26" workbook, from the company's investor-relations results
     centre (www.investidores.nu > Financials > Results Center; files served by the site's document host
     filemanager-cdn.mziq.com). Quarterly, 2020 Q1 to 2026 Q3, US$ million unless noted.
  2. Nu Holdings share price (NYSE: NU), daily close, from the "Stock chart and quote" page of the same
     investor-relations site (data served by api.mziq.com/mzstockinfo for the site).
  3. Banco Central do Brasil, SGS time series (api.bcb.gov.br): Selic, household credit arrears and balances.
  4. Banco Central do Brasil, IF.data (olinda.bcb.gov.br, IFDATA OData service): prudential conglomerates'
     household credit by type and days overdue (report 11), and the summary (report 1).
Usage:  python3 analysis/nubank/fetch.py   # writes docs/data/nubank/raw_*.csv (downloads cached in _cache/)
"""
import csv, datetime, json, os, re, urllib.request, urllib.parse
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, "_cache")
OUT = os.path.join(ROOT, "docs", "data", "nubank")
UA = {"User-Agent": "Mozilla/5.0 (research; IDRS)"}

WB_URL = "https://filemanager-cdn.mziq.com/published/59a081d2-0d63-4bb5-b786-4c07ae26bc74/b9bbe504-18e8-40ab-8c88-d5a3dcc5b556"
PRICE_URL = "https://api.mziq.com/mzstockinfo/c4cb3508-d0cf-11ea-a33e-0ad9964cf5a7/history?from={a}&to={b}&idiom=0&adjusted=false"
SGS = {  # code: (short name, title as published by the BCB)
    "4189": ("selic", "Taxa de juros - Selic acumulada no mês anualizada base 252 (% a.a.)"),
    "21129": ("arrears_card", "Inadimplência da carteira de crédito com recursos livres - Pessoas físicas - Cartão de crédito total (%)"),
    "21114": ("arrears_personal_nonpayroll", "Inadimplência da carteira de crédito com recursos livres - Pessoas físicas - Crédito pessoal não consignado (%)"),
    "21112": ("arrears_household_free", "Inadimplência da carteira de crédito com recursos livres - Pessoas físicas - Total (%)"),
    "20590": ("balance_card", "Saldo da carteira de crédito com recursos livres - Pessoas físicas - Cartão de crédito total (R$ milhões)"),
}
IFD = "https://olinda.bcb.gov.br/olinda/servico/IFDATA/versao/v1/odata/"
PEERS = {"C0084693": "Nubank", "C0080099": "Itaú Unibanco", "C0080075": "Bradesco", "C0080329": "Banco do Brasil",
         "C0080185": "Santander Brasil", "C0080738": "Caixa", "C0080996": "Inter", "C0084820": "Mercado Pago",
         "C0088022": "PicPay", "C0084844": "C6", "C0080336": "BTG Pactual"}
# September 2025 and 2026 (prudential conglomerates; before 2025 report 11 was published only for financial
# conglomerates, a different basis, so earlier years are not used). The 202509 file repeats every record three
# times; identical records are counted once.
MONTHS = ["202503", "202506", "202509", "202512", "202603", "202606", "202609"]
# Workbook lines kept: (sheet, line label as printed)
KEEP = {
    "Managerial P&L ": ["Total Revenue", "Credit Income", "Float Income", "Fee Revenue", "Total Direct Costs", "Funding Cost",
                        "Cost of Credit", "Transaction Cost", "Revenue-Based Taxes", "Gross Profit", "Operating Expenses",
                        "Customer Support and Operations", "G&A Expenses", "Marketing Expenses", "EBT", "Income Taxes", "Net Income"],
    "Managerial indicators": ["Average Revenue per Active Customer (ARPAC) - US$", "Cost to Serve per Active Customer - US$",
                              "Credit Card non-IEP", "Credit Card IEP", "Loans to customers", "Total Interest Earning Portfolio (IEP)",
                              "Total Interest Earning Assets (IEA)", "Deposits", "Credit Card Receivables (Gross)",
                              "Loan to Customers (Gross)", "Risk-adjusted NIM (%)", "Efficiency Ratio (%)"],
    "Operating figures": ["Brazil", "Mexico", "Colombia", "Total", "Credit Card (Consumer + SME)", "Unsecured Lending (Consumer + SME)"],
    "NPLs": ["15-90 days NPL", "90+ NPL"],
    "FX Rates": ["BRL/USD Average", "BRL/USD End of the Period"],
    "IFRS - Statement of Income": ["Total revenue", "Net income (loss) for the period", "Profit (loss) before income taxes",
                                   "Weighted average number of outstanding shares – Basic (in thousands of shares)"],
    "IFRS - Revenue breakdown ": ["Interest income – credit card", "Interest income – loan", "Total interest income and gains net of losses on financial instruments",
                                  "Credit and debit card income", "Late fees", "Total fee and commission income"],
    "IFRS - Credit operations": ["Credit Card Receivables", "Total loans", "Total credit card expected credit loss", "Loan expected credit loss",
                                 "Total write-offs", "Total Recoveries"],
}


def get(url, name, data=None):
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, name)
    if not os.path.exists(path) or os.path.getsize(path) < 200:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def qlabel(v):
    if isinstance(v, datetime.datetime):
        y, m = v.year, v.month
    else:
        mt = re.match(r"(\d\d)/(\d\d)/(\d{4})", str(v).strip())
        if not mt:
            return None
        y, m = int(mt.group(3)), int(mt.group(2))
    return f"{y}-Q{(m - 1) // 3 + 1}"


def workbook():
    wb = openpyxl.load_workbook(get(WB_URL, "nu_historical_data_3q26.xlsx"), data_only=True, read_only=True)
    rows_out = []
    for sheet, labels in KEEP.items():
        ws = wb[sheet]
        hdr = None; block = ""; seen = {}
        for row in ws.iter_rows(values_only=True):
            cells = list(row)
            qs = [qlabel(c) for c in cells]
            if sum(1 for q in qs if q) >= 4:
                hdr = qs; continue
            lab = next((str(c).strip() for c in cells[:3] if c not in (None, "")), "")
            if not lab or hdr is None:
                continue
            nums = [(hdr[i], c) for i, c in enumerate(cells) if i < len(hdr) and hdr[i] and isinstance(c, (int, float))]
            if not nums:
                block = lab; continue
            if lab in labels:
                key = (lab, block)
                if key in seen:
                    continue
                seen[key] = 1
                for q, v in nums:
                    rows_out.append([sheet.strip(), block, lab, q, repr(float(v))])
    with open(os.path.join(OUT, "raw_nu_quarterly.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["sheet", "block", "line", "quarter", "value"]); w.writerows(rows_out)
    print("raw_nu_quarterly.csv", len(rows_out))


def price():
    rows = []
    for a, b, nm in [("2025-12-01", "2025-12-19", "nu_price_2025-12.json"), ("2026-12-01", "2026-12-18", "nu_price_2026-12.json")]:
        d = json.load(open(get(PRICE_URL.format(a=a, b=b) + "&tickers=NU", nm)))
        for t in d["data"]["tickers"]:
            for h in t["history"]:
                rows.append([t["ticker"], h["date"], h["closed"]])
    rows.sort(key=lambda r: r[1])
    with open(os.path.join(OUT, "raw_nu_price.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["ticker", "date", "close_usd"]); w.writerows(rows)
    print("raw_nu_price.csv", len(rows))


def sgs():
    rows = []
    for code, (short, title) in SGS.items():
        url = f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{code}/dados?formato=json&dataInicial=01/01/2019&dataFinal=31/12/2026"
        for o in json.load(open(get(url, f"sgs_{code}.json"))):
            dd, mm, yy = o["data"].split("/")
            rows.append([code, short, f"{yy}-{mm}", o["valor"]])
    with open(os.path.join(OUT, "raw_bcb_sgs.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["sgs_code", "series", "month", "value"]); w.writerows(rows)
    print("raw_bcb_sgs.csv", len(rows))


def lead_names(am):
    """Conglomerate code -> name of its lead institution, from the IF.data register for the month."""
    q = {"@AnoMes": am, "$format": "json"}
    url = IFD + "IfDataCadastro(AnoMes=@AnoMes)?" + urllib.parse.urlencode(q, safe="@$'")
    names = {}
    for x in json.load(open(get(url, f"ifdata_cadastro_{am}.json")))["value"]:
        c = x.get("CodConglomeradoPrudencial")
        if c and x.get("CnpjInstituicaoLider") and x["CodInst"] == x["CnpjInstituicaoLider"]:
            names[c] = x["NomeInstituicao"]
    return names


def ifdata():
    rows = []; res = []
    for am in MONTHS:
        q = {"@AnoMes": am, "@TipoInstituicao": "1", "@Relatorio": "'11'", "$format": "json"}
        url = IFD + "IfDataValores(AnoMes=@AnoMes,TipoInstituicao=@TipoInstituicao,Relatorio=@Relatorio)?" + urllib.parse.urlencode(q, safe="@$'")
        data = json.load(open(get(url, f"ifdata_r11_{am}.json")))["value"]
        tot = {}; seen = set(); lead = lead_names("202609")
        for x in data:
            key = (x["CodInst"], x["Grupo"], x["NomeColuna"], x["Saldo"])
            if key in seen:
                continue
            seen.add(key)
            if x["Saldo"] is None:
                continue
            g = x["Grupo"] or ""; c = x["NomeColuna"]
            if c in ("Total", "Vencido a Partir de 15 Dias") or g == "":
                tot[(g, c)] = tot.get((g, c), 0.0) + x["Saldo"]
                if x["CodInst"] in PEERS:
                    rows.append([am, x["CodInst"], PEERS[x["CodInst"]], g or "(all household)", c, repr(x["Saldo"])])
                elif g == "Cartão de Crédito":
                    rows.append([am, x["CodInst"], lead.get(x["CodInst"], x["CodInst"]), g, c, repr(x["Saldo"])])
        for (g, c), v in sorted(tot.items()):
            rows.append([am, "ALL", "All prudential conglomerates", g or "(all household)", c, repr(v)])
        q["@Relatorio"] = "'1'"
        url = IFD + "IfDataValores(AnoMes=@AnoMes,TipoInstituicao=@TipoInstituicao,Relatorio=@Relatorio)?" + urllib.parse.urlencode(q, safe="@$'")
        seen = set()
        for x in json.load(open(get(url, f"ifdata_r1_{am}.json")))["value"]:
            key = (x["CodInst"], x["NomeColuna"], x["Saldo"])
            if key in seen:
                continue
            seen.add(key)
            if x["CodInst"] in PEERS and x["NomeColuna"] in ("Carteira de Crédito", "Captações", "Ativo Total", "Patrimônio Líquido"):
                res.append([am, x["CodInst"], PEERS[x["CodInst"]], x["NomeColuna"], repr(x["Saldo"])])
    with open(os.path.join(OUT, "raw_ifdata_household_credit.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["yyyymm", "cod_conglomerate", "name", "credit_type", "column", "reais"]); w.writerows(rows)
    with open(os.path.join(OUT, "raw_ifdata_summary.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["yyyymm", "cod_conglomerate", "name", "item", "reais"]); w.writerows(res)
    print("raw_ifdata_household_credit.csv", len(rows), "raw_ifdata_summary.csv", len(res))


RELEASE_URL = "https://filemanager-cdn.mziq.com/published/59a081d2-0d63-4bb5-b786-4c07ae26bc74/f7e01169-851b-410e-9b33-92a97ad0835c"
RELEASE_FACTS = [  # (key, regular expression on the release text with spaces removed, what it is)
    ("brazil_adults_served_pct", r"Nuserves(\d+)%oftheadultpopulation", "Share of Brazilian adults who are customers, per the company"),
    ("deposit_cost_pct_of_interbank", r"costofdepositsfellto(\d+)%oftheinterbankrate", "Cost of deposits, % of the interbank rate, Q3 2026"),
    ("new_markets_efficiency_bps", r"withinNu'scommitmentofupto(\d+)bpsineachof2026and2027", "Nu US and Nu Global: most they may add to the efficiency ratio, basis points, in each of 2026 and 2027"),
    ("efficiency_ratio_pct", r"Theefficiencyratiowas([\d.]+)%", "Efficiency ratio, Q3 2026, %"),
    ("nu_us_launch_september_day", r"NuUSlaunchedonSeptember(\d+)", "Day in September 2026 on which Nu US (US accounts) launched"),
    ("nu_global_live_october_day", r"NuGlobal,astablecoin-basedmulti-currencyaccount,wentliveonOctober(\d+)", "Day in October 2026 on which Nu Global, a stablecoin-based multi-currency account, went live"),
]
FS2_URL = "https://api.mziq.com/mzfilemanager/v2/d/59a081d2-0d63-4bb5-b786-4c07ae26bc74/b4d27ecb-504c-b153-475c-fdc1609e2aa9?origin=2"
FS2_FACTS = [  # (key, regular expression on the text with spaces removed, what it is)
    ("fund_quota_obligations_jun2026_usd_k", r"Obligationsforquotasofinvestmentfunds([\d,]+)[–-]", "Obligations for quotas of investment funds (non-controlling interests in consolidated funds), 30 June 2026, US$ thousand (nil at 31 December 2025)"),
    ("consolidates_investment_funds", r"(theCompanyconsolidatedinvestmentfundsasofJune30,2026andDecember31,2025)", "Statement that the group consolidates investment funds in which it holds a substantial interest"),
    ("fidc_senior_quota", r"(Fortheseniorquotaofaspecificcreditrightsinvestmentfund)", "Statement that the group holds the senior quota of a specific credit rights investment fund (FIDC), measured at fair value"),
]


def release():
    import subprocess
    pdf = get(RELEASE_URL, "nu_3q26_earnings_release.pdf")
    txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout
    flat = re.sub(r"\s+", "", txt.replace("\u200b", ""))
    rows = []
    for key, rx, what in RELEASE_FACTS:
        m = re.search(rx, flat)
        assert m, key
        rows.append([key, m.group(1), what, "Nu Holdings, Third Quarter 2026 Financial Results (12 November 2026)"])
    pdf2 = get(FS2_URL, "nu_2q26_financial_statements.pdf")
    txt2 = subprocess.run(["pdftotext", "-layout", pdf2, "-"], capture_output=True, text=True, check=True).stdout
    flat2 = re.sub(r"\s+", "", txt2)
    for key, rx, what in FS2_FACTS:
        m = re.search(rx, flat2)
        assert m, key
        rows.append([key, m.group(1), what, "Nu Holdings, unaudited interim condensed consolidated financial statements, 30 June 2026 (IFRS)"])
    with open(os.path.join(OUT, "raw_nu_documents.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["item", "value", "what", "document"]); w.writerows(rows)
    print("raw_nu_documents.csv", len(rows))


PILLAR3 = [("2025-H2", "https://cdn.nubank.com.br/p4rc/docs/anexo-pilar3-circular-3930-q4-2025.xlsx", "pilar3_q4_2025.xlsx"),
           ("2026-H1", "https://cdn.nubank.com.br/p4rc/docs/anexo-pilar3-circular-3930-q2-2026.xlsx", "pilar3_q2_2026.xlsx")]
CR2_ROWS = {"1": "problem_assets_start", "2": "became_problem_assets", "3": "ceased_problem_assets", "4": "written_off", "5": "other_adjustments", "6": "problem_assets_end"}


def pillar3():
    """Nubank prudential conglomerate, Pillar 3 annex (Circular 3,930), tables CR2 (R$ thousand) and SEC1 (R$).
    Listed at https://nubank.com.br/transparencia/relatorios-financeiros. CR2 is half-yearly (the June and December
    annexes); the June 2025 annex mixes units and is not used."""
    rows = []
    for half, url, name in PILLAR3:
        wb = openpyxl.load_workbook(get(url, name), data_only=True, read_only=True)
        for r in wb["CR2"].iter_rows(values_only=True):
            v = [x for x in r if x not in (None, "")]
            if v and str(v[0]).strip() in CR2_ROWS and len(v) >= 3:
                rows.append([half, "CR2", CR2_ROWS[str(v[0]).strip()], str(v[1]).strip(), "R$ thousand", repr(float(v[2]))])
        for r in wb["SEC1"].iter_rows(values_only=True):
            v = [x for x in r if x not in (None, "")]
            if v and str(v[0]).strip() in ("1", "3", "4", "6") and len(v) >= 11:
                rows.append([half, "SEC1", "row_" + str(v[0]).strip(), str(v[1]).strip(), "R$",
                             "retained=%s;sponsor=%s;investor=%s" % (float(v[4]), float(v[7]), float(v[10]))])
    # check the movement adds up in each half
    for half in ("2025-H2", "2026-H1"):
        d = {r[2]: float(r[5]) for r in rows if r[0] == half and r[1] == "CR2"}
        tot = d["problem_assets_start"] + d["became_problem_assets"] + d["ceased_problem_assets"] + d["written_off"] + d["other_adjustments"]
        assert abs(tot - d["problem_assets_end"]) < 5, (half, tot, d)
    with open(os.path.join(OUT, "raw_pillar3_cr2_sec1.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["half_year", "table", "item", "label_as_printed", "unit", "value"]); w.writerows(rows)
    print("raw_pillar3_cr2_sec1.csv", len(rows))


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    workbook(); price(); sgs(); ifdata(); release(); pillar3()

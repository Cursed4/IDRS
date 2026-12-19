"""Nubank deep dive: turn raw files into chart CSVs, values.json and company.json.

Inputs (docs/data/nubank/, written by fetch.py): raw_nu_quarterly.csv, raw_nu_price.csv, raw_bcb_sgs.csv,
raw_ifdata_household_credit.csv, raw_ifdata_summary.csv.
Usage:  python3 analysis/nubank/analyse.py
Every figure quoted on the page is written to values.json from here. Ratios and changes quoted beside
rounded figures are computed from the rounded figures as displayed (house rule), and say so where it matters.
"""
import csv, collections, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "docs", "data", "nubank")
CONTENT = os.path.join(ROOT, "content", "companies", "nubank")
V = {}


def r1(x): return round(x + 0.0, 1)
def fmt1(x): return f"{x:.1f}"
def fmt0(x): return f"{x:,.0f}"


def wcsv(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)


# ---------- company workbook ----------
Q = collections.defaultdict(dict)
for r in csv.DictReader(open(os.path.join(DATA, "raw_nu_quarterly.csv"))):
    Q[(r["sheet"], r["block"], r["line"])][r["quarter"]] = float(r["value"])


def s(sheet, block, line):
    d = Q[(sheet, block, line)]
    assert d, (sheet, block, line)
    return d


rev = s("IFRS - Statement of Income", "US$", "Total revenue")
ni = s("IFRS - Statement of Income", "Operating (expenses) income", "Net income (loss) for the period")
pbt = s("IFRS - Statement of Income", "Operating (expenses) income", "Profit (loss) before income taxes")
shares = s("IFRS - Statement of Income", "Operating (expenses) income", "Weighted average number of outstanding shares – Basic (in thousands of shares)")
card_int = s("IFRS - Revenue breakdown", "US$", "Interest income – credit card")
loan_int = s("IFRS - Revenue breakdown", "US$", "Interest income – loan")
tot_int = s("IFRS - Revenue breakdown", "US$", "Total interest income and gains net of losses on financial instruments")
fees = s("IFRS - Revenue breakdown", "US$", "Total fee and commission income")
card_bal = s("IFRS - Credit operations", "Credit card receivables", "Credit Card Receivables")
loan_bal = s("IFRS - Credit operations", "Lending receivables", "Total loans")
wo = s("IFRS - Credit operations", "Other receivables", "Total write-offs")
rec = s("IFRS - Credit operations", "Other receivables", "Total Recoveries")
npl90 = s("NPLs", "Nu Holdings Credit Portfolio", "90+ NPL")
npl15 = s("NPLs", "Nu Holdings Credit Portfolio", "15-90 days NPL")
fx = s("FX Rates", "FX Rates", "BRL/USD Average")
fxe = s("FX Rates", "FX Rates", "BRL/USD End of the Period")
active = s("Operating figures", "Number of active customers (# MM) - Nu Holdings", "Total")
cust_br = s("Operating figures", "Number of customers (# MM)", "Brazil")
cust_mx = s("Operating figures", "Number of customers (# MM)", "Mexico")
cust_co = s("Operating figures", "Number of customers (# MM)", "Colombia")
deposits = s("Managerial indicators", "Liquidity Position", "Deposits")
eff = s("Managerial indicators", "Efficiency Ratio (%)", "Efficiency Ratio (%)")
coc = s("Managerial P&L", "US$", "Cost of Credit")
mrev = s("Managerial P&L", "US$", "Total Revenue")


def year(d, y, n=4):
    qs = [f"{y}-Q{i}" for i in range(1, n + 1)]
    assert all(q in d for q in qs), (y, n)
    return sum(d[q] for q in qs)


YEARS = ["2021", "2022", "2023", "2024", "2025"]
# Five-year table (IFRS, US$ million) plus nine months of 2026 and 2025 for comparison
fin = []
for y in YEARS + ["9M2025", "9M2026"]:
    if y.startswith("9M"):
        yy, n = y[2:], 3
    else:
        yy, n = y, 4
    q_end = f"{yy}-Q{n}"
    row = {
        "period": y,
        "revenue": year(rev, yy, n), "net_income": year(ni, yy, n), "pretax": year(pbt, yy, n),
        "card_interest": year(card_int, yy, n), "loan_interest": year(loan_int, yy, n),
        "other_interest": year(tot_int, yy, n) - year(card_int, yy, n) - year(loan_int, yy, n),
        "fees": year(fees, yy, n), "cost_of_credit": -year(coc, yy, n),
        "portfolio_end": card_bal[q_end] + loan_bal[q_end], "deposits_end": deposits[q_end],
        "active_customers_end_m": active[q_end],
        "net_writeoffs": -wo[q_end] - rec[q_end],
    }
    row["pretax_margin"] = row["pretax"] / row["revenue"] * 100
    fin.append(row)
F = {r["period"]: r for r in fin}
wcsv("table_financials.csv",
     ["period", "revenue_usd_m", "card_interest_usd_m", "loan_interest_usd_m", "other_interest_and_gains_usd_m", "fees_usd_m",
      "pretax_profit_usd_m", "pretax_margin_pct", "net_income_usd_m", "cost_of_credit_managerial_usd_m",
      "credit_portfolio_end_usd_m", "deposits_end_usd_m", "active_customers_end_m", "net_writeoffs_usd_m"],
     [[r["period"], round(r["revenue"]), round(r["card_interest"]), round(r["loan_interest"]), round(r["other_interest"]), round(r["fees"]),
       round(r["pretax"]), r1(r["pretax_margin"]), round(r["net_income"]), round(r["cost_of_credit"]),
       round(r["portfolio_end"]), round(r["deposits_end"]), r1(r["active_customers_end_m"]), round(r["net_writeoffs"])] for r in fin])

# displayed values ($bn to one decimal for card; table in $m)
for y in YEARS:
    V[f"rev_{y}"] = fmt0(F[y]["revenue"]); V[f"ni_{y}"] = fmt0(F[y]["net_income"])
for r in fin:
    k = r["period"].lower() if r["period"].startswith("9M") else r["period"]
    k = k.replace("9m20", "9m")
    V[f"pbt_{k}"] = fmt0(r["pretax"]); V[f"pm_{k}"] = fmt1(r["pretax_margin"])
    V[f"portb_{k}"] = fmt1(r["portfolio_end"] / 1000); V[f"depb_{k}"] = fmt1(r["deposits_end"] / 1000)
    V[f"actm_{k}"] = fmt1(r["active_customers_end_m"])
V["rev_9m26"] = fmt0(F["9M2026"]["revenue"]); V["rev_9m25"] = fmt0(F["9M2025"]["revenue"])
V["ni_9m26"] = fmt0(F["9M2026"]["net_income"]); V["ni_9m25"] = fmt0(F["9M2025"]["net_income"])
rev25 = round(F["2025"]["revenue"]); rev24 = round(F["2024"]["revenue"])
ni25 = round(F["2025"]["net_income"]); ni24 = round(F["2024"]["net_income"])
V["rev_g25"] = fmt1((rev25 / rev24 - 1) * 100); V["ni_g25"] = fmt1((ni25 / ni24 - 1) * 100)
V["rev_x_21_25"] = fmt1(round(F["2025"]["revenue"]) / round(F["2021"]["revenue"]))
pm25 = r1(F["2025"]["pretax_margin"]); pm24 = r1(F["2024"]["pretax_margin"])
V["pm25"] = fmt1(pm25); V["pm24"] = fmt1(pm24); V["pm_chg"] = f"{pm25 - pm24:+.1f}"
V["pm_9m26"] = fmt1(F["9M2026"]["pretax_margin"]); V["pm_9m25"] = fmt1(F["9M2025"]["pretax_margin"])
# revenue mix FY2025 (IFRS revenue lines; shares of total revenue)
mix = [("Credit-card interest", F["2025"]["card_interest"]), ("Loan interest", F["2025"]["loan_interest"]),
       ("Other interest and gains", F["2025"]["other_interest"]), ("Fees and commissions", F["2025"]["fees"])]
tot = sum(v for _, v in mix)
assert abs(tot - F["2025"]["revenue"]) < 1.0, (tot, F["2025"]["revenue"])
mixp = [(n, round(v / tot * 100)) for n, v in mix]
wcsv("chart_mix.csv", ["line", "short", "share_pct", "usd_m"], [[n, n.split()[0], p, round(v)] for (n, v), (_, p) in zip(mix, mixp)])
for (n, p) in mixp:
    V["mix_" + n.split()[0].lower().replace("-", "")] = str(p)
V["mix_credit"] = str(round((F["2025"]["card_interest"] + F["2025"]["loan_interest"]) / tot * 100))
fee_share_21 = F["2021"]["fees"] / F["2021"]["revenue"] * 100
V["fee_share_21"] = str(round(fee_share_21))

# ---------- growth: customers against revenue per customer (Q3 on Q3, in reais) ----------
gro = []
for a, b in [("2022-Q3", "2023-Q3"), ("2023-Q3", "2024-Q3"), ("2024-Q3", "2025-Q3"), ("2025-Q3", "2026-Q3")]:
    rb_a = rev[a] * fx[a]; rb_b = rev[b] * fx[b]
    g = math.log(rb_b / rb_a) * 100
    gc = math.log(active[b] / active[a]) * 100
    gp = g - gc
    lab = f"Q3 {a[:4]}–Q3 {b[2:4]}"
    gro.append([lab, f"Q3 {a[2:4]}–{b[2:4]}", r1(gc), r1(gp), r1(g), r1(gp / g * 100)])
gro = [r[:5] + [r1(r[3] / r[4] * 100)] for r in gro]  # share from the displayed components
wcsv("chart_growth.csv", ["period", "short", "customers_logpts", "revenue_per_customer_logpts", "revenue_logpts", "per_customer_share_pct"], gro)
for i, row in enumerate(gro):
    k = ["23", "24", "25", "26"][i]
    # shares computed from the displayed (rounded) components
    V[f"g_cust_{k}"] = fmt1(row[2]); V[f"g_pc_{k}"] = fmt1(row[3]); V[f"g_tot_{k}"] = fmt1(row[2] + row[3])
    V[f"g_share_{k}"] = fmt1(row[3] / (row[2] + row[3]) * 100)
V["act_q3_25"] = fmt1(active["2025-Q3"]); V["act_q3_26"] = fmt1(active["2026-Q3"])
V["cust_br"] = fmt1(cust_br["2026-Q3"]); V["cust_mx"] = fmt1(cust_mx["2026-Q3"]); V["cust_co"] = fmt1(cust_co["2026-Q3"])
V["cust_all"] = fmt1(round(cust_br["2026-Q3"], 1) + round(cust_mx["2026-Q3"], 1) + round(cust_co["2026-Q3"], 1))
V["fx_q3_25"] = f"{fx['2025-Q3']:.2f}"; V["fx_q3_26"] = f"{fx['2026-Q3']:.2f}"

# ---------- credit quality ----------
port = {q: card_bal[q] + loan_bal[q] for q in card_bal if q in loan_bal}
qs = sorted(npl90)
SG = collections.defaultdict(dict)
for r in csv.DictReader(open(os.path.join(DATA, "raw_bcb_sgs.csv"))):
    SG[r["series"]][r["month"]] = float(r["value"])
qend = {"Q1": "03", "Q2": "06", "Q3": "09", "Q4": "12"}
arrears = []
for q in qs:
    if q < "2020-Q1":
        continue
    m = f"{q[:4]}-{qend[q[5:]]}"
    arrears.append([q, round(npl90[q] * 100, 2), SG["arrears_card"].get(m, ""), SG["arrears_personal_nonpayroll"].get(m, "")])
wcsv("chart_arrears.csv", ["quarter", "nubank_group_npl90_pct", "brazil_banks_card_90d_pct", "brazil_banks_personal_nonpayroll_90d_pct"], arrears)
A = {r[0]: r for r in arrears}
V["npl90_q3_24"] = fmt1(A["2024-Q3"][1]); V["npl90_q3_25"] = fmt1(A["2025-Q3"][1]); V["npl90_q3_26"] = fmt1(A["2026-Q3"][1])
V["npl90_max_before"] = fmt1(max(A[q][1] for q in A if q < "2026-Q3"))
V["npl15_q3_25"] = fmt1(npl15["2025-Q3"] * 100); V["npl15_q3_26"] = fmt1(npl15["2026-Q3"] * 100)
V["mkt_card_sep24"] = "%.2f" % (SG["arrears_card"]["2024-09"]); V["mkt_card_sep25"] = "%.2f" % (SG["arrears_card"]["2025-09"]); V["mkt_card_sep26"] = "%.2f" % (SG["arrears_card"]["2026-09"])
V["mkt_pers_sep25"] = "%.2f" % SG["arrears_personal_nonpayroll"]["2025-09"]; V["mkt_pers_sep26"] = "%.2f" % SG["arrears_personal_nonpayroll"]["2026-09"]
V["mkt_card_chg"] = f"{float(V['mkt_card_sep26']) - float(V['mkt_card_sep25']):+.2f}"
V["npl90_chg"] = f"{float(V['npl90_q3_26']) - float(V['npl90_q3_25']):+.1f}"
V["selic_sep24"] = f"{SG['selic']['2024-09']:.2f}"; V["selic_sep26"] = f"{SG['selic']['2026-09']:.2f}"; V["selic_sep25"] = f"{SG['selic']['2025-09']:.2f}"
# 90+ balances against the book a year earlier (seasoning check, group IFRS basis)
lag = npl90["2026-Q3"] * port["2026-Q3"] / port["2025-Q3"] * 100
V["npl90_lag"] = fmt1(lag)
V["port_q3_25"] = fmt1(port["2025-Q3"] / 1000); V["port_q3_26"] = fmt1(port["2026-Q3"] / 1000)
V["port_g"] = str(round((round(port["2026-Q3"] / 1000, 1) / round(port["2025-Q3"] / 1000, 1) - 1) * 100))
# net write-offs, annualised, against the average gross book (quarter-end average)
nw = {}
for y, n in [("2024", 3), ("2025", 3), ("2026", 3), ("2023", 4), ("2024", 4), ("2025", 4)]:
    net = -wo[f"{y}-Q{n}"] - rec[f"{y}-Q{n}"]
    prev_q4 = f"{int(y) - 1}-Q4"
    pts = [port[prev_q4]] + [port[f"{y}-Q{i}"] for i in range(1, n + 1)]
    avg = sum(pts) / len(pts)
    nw[(y, n)] = (net, avg, net / avg * 100 * 4 / n)
V["nwo_9m25"] = fmt1(nw[("2025", 3)][2]); V["nwo_9m26"] = fmt1(nw[("2026", 3)][2]); V["nwo_fy23"] = fmt1(nw[("2023", 4)][2])
V["nwo_9m25_m"] = fmt0(nw[("2025", 3)][0]); V["nwo_9m26_m"] = fmt0(nw[("2026", 3)][0])
V["nwo_g"] = str(round((round(nw[("2026", 3)][0]) / round(nw[("2025", 3)][0]) - 1) * 100))
wcsv("table_writeoffs.csv", ["period", "net_writeoffs_usd_m", "average_gross_book_usd_m", "annualised_rate_pct"],
     [[f"{'FY' if n == 4 else '9M'}{y}", round(v[0]), round(v[1]), r1(v[2])] for (y, n), v in sorted(nw.items(), key=lambda t: (t[0][1], t[0][0]))])
# coverage and cushion
ecl = -s("IFRS - Credit operations", "Credit card expected credit loss", "Total credit card expected credit loss")["2026-Q3"] - \
      s("IFRS - Credit operations", "Lending receivables", "Loan expected credit loss")["2026-Q3"]
V["ecl_q3_26"] = fmt1(ecl / 1000)
# cushion, on the managerial P&L throughout (cost of credit and pre-tax profit, both as the company defines them)
mebt = s("Managerial P&L", "US$", "EBT")
V["coc_9m26"] = fmt0(F["9M2026"]["cost_of_credit"]); V["mebt_9m26"] = fmt0(year(mebt, "2026", 3))
V["cushion_pct"] = str(round(round(year(mebt, "2026", 3)) / round(F["9M2026"]["cost_of_credit"]) * 100))

# ---------- central bank per-bank figures (IF.data, prudential conglomerates) ----------
I = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_ifdata_household_credit.csv"))):
    I[(r["yyyymm"], r["name"], r["credit_type"], r["column"])] = float(r["reais"])
CARD, NONPAY, PAY = "Cartão de Crédito", "Empréstimo sem Consignação em Folha", "Empréstimo com Consignação em Folha"
TOT, OD = "Total", "Vencido a Partir de 15 Dias"
ALL = "All prudential conglomerates"
peers = ["Nubank", ALL, "Itaú Unibanco", "Bradesco", "Banco do Brasil", "Santander Brasil", "Mercado Pago", "Inter"]
short = {"Nubank": "Nubank", ALL: "All banks", "Itaú Unibanco": "Itaú", "Bradesco": "Bradesco", "Banco do Brasil": "B. do Brasil",
         "Santander Brasil": "Santander", "Mercado Pago": "M. Pago", "Inter": "Inter"}
OTH = "Other banks"
for am in ("202509", "202609"):
    for t in (CARD, NONPAY):
        for col in (TOT, OD):
            I[(am, OTH, t, col)] = I[(am, ALL, t, col)] - I[(am, "Nubank", t, col)]
short[OTH] = "Others"
lead = []; table = []
for n in peers + [OTH]:
    row = {}
    for t, tag in [(CARD, "card"), (NONPAY, "pers")]:
        a = I[("202509", n, t, TOT)] / 1e9; b = I[("202609", n, t, TOT)] / 1e9
        oa = I[("202509", n, t, OD)] / 1e9; ob = I[("202609", n, t, OD)] / 1e9
        # displayed to one decimal (R$ bn); changes from the displayed figures
        a, b, oa, ob = round(a, 1), round(b, 1), round(oa, 2), round(ob, 2)
        row[tag] = (a, b, oa, ob, (b / a - 1) * 100, (ob / oa - 1) * 100, oa / a * 100, ob / b * 100)
    c = row["card"]; p = row["pers"]
    if n not in ("Inter", OTH):
        lead.append([short[n] if n == ALL else n, short[n], r1(c[4]), r1(c[5])])
    table.append([n, c[0], c[1], r1(c[4]), c[2], c[3], r1(c[5]), r1(c[6]), r1(c[7]), p[0], p[1], p[2], p[3], r1(p[6]), r1(p[7])])
    k = short[n].lower().replace(". ", "").replace(" ", "")
    V[f"card_book_g_{k}"] = fmt1(c[4]); V[f"card_od_g_{k}"] = f"{c[5]:+.1f}".replace("-", "−"); V[f"card_od_abs_{k}"] = fmt1(abs(c[5]))
    V[f"card_od_sep25_{k}"] = fmt1(c[6]); V[f"card_od_sep26_{k}"] = fmt1(c[7])
    V[f"card_book_sep25_{k}"] = fmt1(c[0]); V[f"card_book_sep26_{k}"] = fmt1(c[1])
    V[f"card_odbal_sep25_{k}"] = f"{c[2]:.2f}"; V[f"card_odbal_sep26_{k}"] = f"{c[3]:.2f}"
    V[f"pers_od_sep25_{k}"] = fmt1(p[6]); V[f"pers_od_sep26_{k}"] = fmt1(p[7])
    V[f"pers_od_g_{k}"] = f"{p[5]:+.1f}".replace("-", "−"); V[f"pers_book_g_{k}"] = fmt1(p[4])
wcsv("chart_card_arrears_by_bank.csv", ["bank", "short", "card_book_change_pct", "card_overdue_15d_change_pct"], lead)
wcsv("table_household_credit_by_bank.csv",
     ["bank", "card_book_sep2025_brl_bn", "card_book_sep2026_brl_bn", "card_book_change_pct", "card_overdue15_sep2025_brl_bn",
      "card_overdue15_sep2026_brl_bn", "card_overdue15_change_pct", "card_overdue15_share_sep2025_pct", "card_overdue15_share_sep2026_pct",
      "personal_nonpayroll_book_sep2025_brl_bn", "personal_nonpayroll_book_sep2026_brl_bn", "personal_nonpayroll_overdue15_sep2025_brl_bn",
      "personal_nonpayroll_overdue15_sep2026_brl_bn", "personal_nonpayroll_overdue15_share_sep2025_pct", "personal_nonpayroll_overdue15_share_sep2026_pct"],
     table)
cx = "Caixa"
ob_ex = (I[("202609", OTH, CARD, TOT)] - I[("202609", cx, CARD, TOT)]) / (I[("202509", OTH, CARD, TOT)] - I[("202509", cx, CARD, TOT)])
V["oth_book_g_excaixa"] = fmt1((ob_ex - 1) * 100); V["caixa_book_sep25"] = fmt1(I[("202509", cx, CARD, TOT)] / 1e9); V["caixa_book_sep26"] = fmt1(I[("202609", cx, CARD, TOT)] / 1e9)
oo_ex = (I[("202609", OTH, CARD, OD)] - I[("202609", cx, CARD, OD)]) / (I[("202509", OTH, CARD, OD)] - I[("202509", cx, CARD, OD)])
V["oth_od_g_excaixa"] = fmt1((oo_ex - 1) * 100)
# lagged denominator (overdue Sept 2026 against the book of Sept 2025), displayed figures
for n in ["Nubank", ALL]:
    k = short[n].lower().replace(" ", "")
    c = I[("202609", n, CARD, OD)] / 1e9; b0 = I[("202509", n, CARD, TOT)] / 1e9
    V[f"card_od_lag_{k}"] = fmt1(round(c, 2) / round(b0, 1) * 100)
# market shares of household card credit, Sept 2026 (top lenders among prudential conglomerates)
names = sorted(set(k[1] for k in I if k[0] == "202609" and k[1] not in (ALL, OTH)))
allc = I[("202609", ALL, CARD, TOT)]
share = sorted(((n, I[("202609", n, CARD, TOT)] / allc * 100) for n in names if ("202609", n, CARD, TOT) in I), key=lambda t: -t[1])
share6 = [x for x in share if x[0] in ("Itaú Unibanco", "Nubank", "Bradesco", "Banco do Brasil", "Santander Brasil", "Mercado Pago")]
wcsv("chart_card_share.csv", ["bank", "short", "share_pct"], [[n, short.get(n, n), r1(v)] for n, v in share6])
for n, v in share6:
    V["share_" + short[n].lower().replace(". ", "").replace(" ", "")] = fmt1(v)
V["share_nubank_sep25"] = fmt1(I[("202509", "Nubank", CARD, TOT)] / I[("202509", ALL, CARD, TOT)] * 100)
V["all_card_sep26"] = fmt0(allc / 1e9)
V["sgs_card_sep26"] = fmt0(SG["balance_card"]["2026-09"] / 1000)
# Nubank Brazil household book in reais (IF.data) for scale
V["nu_pf_sep26"] = fmt1(I[("202609", "Nubank", "(all household)", "Total da Carteira de Pessoa Física")] / 1e9)

# ---------- market value ----------
P = {r["date"]: float(r["close_usd"]) for r in csv.DictReader(open(os.path.join(DATA, "raw_nu_price.csv")))}
d26 = max(d for d in P if d.startswith("2026-12")); d25 = max(d for d in P if d.startswith("2025-12") and d[5:] <= d26[5:])
# The workbook labels the share count "in thousands of shares", but the figures (about 4,835 for Q3 2026) are
# millions: the same release gives earnings per share of $0.22 on net income of $1,092 million.
assert 0.20 < ni["2026-Q3"] / shares["2026-Q3"] < 0.25
mv26 = P[d26] * shares["2026-Q3"] / 1000; mv25 = P[d25] * shares["2025-Q3"] / 1000
V["px26"] = f"{P[d26]:.2f}"; V["px25"] = f"{P[d25]:.2f}"; V["px_date"] = d26; V["px_date25"] = d25
V["shares_q3_26"] = fmt0(shares["2026-Q3"]); V["shares_q3_25"] = fmt0(shares["2025-Q3"]); V["mv26"] = fmt1(mv26); V["mv25"] = fmt1(mv25)
V["mv_g"] = fmt1((round(mv26, 1) / round(mv25, 1) - 1) * 100)

company = {
    "sector": "Digital bank, Brazil, Mexico and Colombia",
    "stats": [
        {"label": "Revenue", "value": f"${rev25 / 1000:.1f}bn", "note": f"US$, FY25, +{V['rev_g25']}% y/y"},
        {"label": "Net income", "value": f"${ni25 / 1000:.2f}bn", "note": f"US$, FY25, +{V['ni_g25']}% y/y"},
        {"label": "Pre-tax margin", "value": f"{V['pm25']}%", "note": f"FY25, {V['pm_chg']} pts y/y"},
        {"label": "Market value", "value": f"${V['mv26']}bn", "note": f"US$, {int(d26[8:])} Dec 2026, {float(V['mv_g']):+.1f}% y/y".replace("-", "−")},
    ],
    "revenue": {"labels": ["FY21", "FY25"], "values": [round(F[y]["revenue"] / 1000, 2) for y in YEARS],
                "range": f"${F['2021']['revenue'] / 1000:.1f}bn to ${F['2025']['revenue'] / 1000:.1f}bn"},
    "mix": [{"name": "card interest", "pct": mixp[0][1]}, {"name": "loan interest", "pct": mixp[1][1]},
            {"name": "other interest", "pct": mixp[2][1]}, {"name": "fees", "pct": mixp[3][1]}],
}
assert sum(m["pct"] for m in company["mix"]) == 100, company["mix"]
os.makedirs(CONTENT, exist_ok=True)
json.dump(V, open(os.path.join(CONTENT, "values.json"), "w"), indent=1, ensure_ascii=False, sort_keys=True)
json.dump(company, open(os.path.join(CONTENT, "company.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps(V, indent=0, ensure_ascii=False)[:6000])

mebt_q = s("Managerial P&L", "US$", "EBT")
# ---------- quarterly overdue shares, Nubank against all other conglomerates (IF.data, March 2025 to September 2026) ----------
QX = {}
QM = ["202503", "202506", "202509", "202512", "202603", "202606", "202609"]
qrows = []
for m in QM:
    row = [f"{m[:4]}-Q{int(m[4:]) // 3}"]
    for t in (CARD, NONPAY):
        nb = I[(m, "Nubank", t, TOT)]; no = I[(m, "Nubank", t, OD)]
        ob = I[(m, ALL, t, TOT)] - nb; oo = I[(m, ALL, t, OD)] - no
        # the same without Caixa, whose card coverage changed during 2025 (quoted as a check)
        cxb = I.get((m, "Caixa", t, TOT), 0.0); cxo = I.get((m, "Caixa", t, OD), 0.0)
        QX.setdefault(m, {})[t] = (oo - cxo) / (ob - cxb) * 100
        row += [round(nb / 1e9, 1), round(no / 1e9, 2), round(no / nb * 100, 3), round(ob / 1e9, 1), round(oo / 1e9, 2), round(oo / ob * 100, 3)]
    qrows.append(row)
wcsv("chart_overdue_quarterly.csv",
     ["quarter", "nubank_card_book_brl_bn", "nubank_card_overdue15_brl_bn", "nubank_card_overdue15_pct",
      "other_banks_card_book_brl_bn", "other_banks_card_overdue15_brl_bn", "other_banks_card_overdue15_pct",
      "nubank_personal_book_brl_bn", "nubank_personal_overdue15_brl_bn", "nubank_personal_overdue15_pct",
      "other_banks_personal_book_brl_bn", "other_banks_personal_overdue15_brl_bn", "other_banks_personal_overdue15_pct"], qrows)
QQ = {r[0]: r for r in qrows}
for q in QQ:
    k = q[2:4] + q[5:].lower()  # e.g. 25q1
    r = QQ[q]
    V[f"nc_book_{k}"] = fmt1(r[1]); V[f"nc_od_{k}"] = f"{r[2]:.2f}"; V[f"nc_pct_{k}"] = fmt1(r[3]); V[f"oc_pct_{k}"] = fmt1(r[6])
    V[f"np_book_{k}"] = fmt1(r[7]); V[f"np_od_{k}"] = f"{r[8]:.2f}"; V[f"np_pct_{k}"] = fmt1(r[9]); V[f"op_pct_{k}"] = fmt1(r[12])
    V[f"oc_book_{k}"] = fmt1(r[4]); V[f"oc_od_{k}"] = f"{r[5]:.2f}"
# the one-quarter step, March to June 2026 (from displayed balances)
for tag, ib, io in (("nc", 1, 2), ("np", 7, 8)):
    a, b = QQ["2026-Q1"], QQ["2026-Q2"]
    V[f"{tag}_step_od"] = fmt1((b[io] / a[io] - 1) * 100).replace("-", "−")
    V[f"{tag}_step_od_abs"] = fmt1(abs((b[io] / a[io] - 1) * 100))
    V[f"{tag}_step_book"] = f"{(b[ib] / a[ib] - 1) * 100:+.1f}".replace("-", "−")  # from balances as displayed (R$0.1bn)
    V[f"{tag}_step_book_abs"] = fmt1(abs((b[ib] / a[ib] - 1) * 100))
    V[f"{tag}_step_pts"] = fmt1(round(a[ib + 2], 1) - round(b[ib + 2], 1))
n_above_card = sum(1 for r in qrows if round(r[3], 1) > round(r[6], 1)); n_above_pers = sum(1 for r in qrows if round(r[9], 1) > round(r[12], 1))
V["n_q"] = str(len(qrows)); V["n_above_card"] = str(n_above_card); V["n_above_pers"] = str(n_above_pers)
# rise before and after the step (percentage points, from displayed shares)
V["nc_rise_pre"] = fmt1(round(QQ["2026-Q1"][3], 1) - round(QQ["2025-Q1"][3], 1)); V["oc_rise_pre"] = fmt1(round(QQ["2026-Q1"][6], 1) - round(QQ["2025-Q1"][6], 1))
V["np_rise_pre"] = fmt1(round(QQ["2026-Q1"][9], 1) - round(QQ["2025-Q1"][9], 1)); V["op_rise_pre"] = fmt1(round(QQ["2026-Q1"][12], 1) - round(QQ["2025-Q1"][12], 1))
V["nc_rise_post"] = fmt1(round(QQ["2026-Q3"][3], 1) - round(QQ["2026-Q2"][3], 1)); V["oc_rise_post"] = fmt1(round(QQ["2026-Q3"][6], 1) - round(QQ["2026-Q2"][6], 1))
V["np_rise_post"] = fmt1(round(QQ["2026-Q3"][9], 1) - round(QQ["2026-Q2"][9], 1)); V["op_rise_post"] = fmt1(round(QQ["2026-Q3"][12], 1) - round(QQ["2026-Q2"][12], 1))
# group IFRS write-offs by quarter (de-cumulated within each year), to see whether Q2 2026 stands out
wq = []
for y in ("2025", "2026"):
    prev = 0.0; prevr = 0.0
    for i in range(1, 5):
        q = f"{y}-Q{i}"
        if q not in wo:
            continue
        g = -wo[q] - prev; rr = rec[q] - prevr; prev = -wo[q]; prevr = rec[q]
        wq.append([q, round(g), round(rr), round(g - rr)])
wcsv("table_writeoffs_quarterly.csv", ["quarter", "gross_writeoffs_usd_m", "recoveries_usd_m", "net_writeoffs_usd_m"], wq)
WQ = {r[0]: r for r in wq}
for q in WQ:
    V["wo_" + q[2:4] + q[5:].lower()] = fmt0(WQ[q][1])
# the other one-quarter step (March to June 2025) and the changes between and after the steps (points, displayed shares)
def d1(a, b, i): return round(QQ[b][i], 1) - round(QQ[a][i], 1)
for tag, i in (("nc", 3), ("oc", 6), ("np", 9), ("op", 12)):
    V[f"{tag}_step25"] = fmt1(d1("2025-Q1", "2025-Q2", i))
    V[f"{tag}_between"] = fmt1(d1("2025-Q2", "2026-Q1", i))
    V[f"{tag}_after"] = fmt1(d1("2026-Q2", "2026-Q3", i))
    V[f"{tag}_whole"] = f"{d1('2025-Q1', '2026-Q3', i):+.1f}".replace("-", "−")
for tag, ib in (("nc", 1), ("np", 7)):
    V[f"{tag}_book25_g"] = fmt1((QQ["2025-Q2"][ib] / QQ["2025-Q1"][ib] - 1) * 100)
V["rec_26q1"] = fmt0(WQ["2026-Q1"][2]); V["rec_26q2"] = fmt0(WQ["2026-Q2"][2])
V["nwo_26q1"] = fmt0(WQ["2026-Q1"][3]); V["nwo_26q2"] = fmt0(WQ["2026-Q2"][3])
mfl = s("Managerial P&L", "US$", "Float Income"); mfc = s("Managerial P&L", "US$", "Funding Cost")
V["float_q3_26"] = fmt0(mfl["2026-Q3"]); V["funding_q3_26"] = fmt0(-mfc["2026-Q3"])
# IFRS group books in reais (period-end rate) against the central bank's Brazilian household books, each quarter
gap_rows = []
for m in QM:
    q = f"{m[:4]}-Q{int(m[4:]) // 3}"
    ic = card_bal[q] * fxe[q] / 1000; il = loan_bal[q] * fxe[q] / 1000
    cc = I[(m, "Nubank", CARD, TOT)] / 1e9
    cl = sum(I[(m, "Nubank", t, TOT)] for t in (NONPAY, PAY, "Outros Créditos") if (m, "Nubank", t, TOT) in I) / 1e9
    lab = {"03": "Mar", "06": "Jun", "09": "Sep", "12": "Dec"}[m[4:]] + " " + m[2:4]
    # gaps from the displayed books (R$0.1bn)
    prev = gap_rows[-1] if gap_rows else None
    gi = "" if prev is None else r1((ic / prev[-2] - 1) * 100); gc = "" if prev is None else r1((cc / prev[-1] - 1) * 100)
    gap_rows.append([lab, q, round(ic, 1), round(cc, 1), round(round(ic, 1) - round(cc, 1), 1), round(il, 1), round(cl, 1), round(round(il, 1) - round(cl, 1), 1), gi, gc, ic, cc])
wcsv("chart_book_gap.csv", ["label", "quarter", "ifrs_group_card_brl_bn", "bcb_brazil_card_brl_bn", "card_gap_brl_bn",
                            "ifrs_group_loans_brl_bn", "bcb_brazil_household_loans_brl_bn", "loan_gap_brl_bn",
                            "ifrs_group_card_growth_pct", "bcb_brazil_card_growth_pct"], [r[:10] for r in gap_rows])
G = {r[1]: r for r in gap_rows}
for q, r in G.items():
    k = q[2:4] + q[5:].lower()
    V[f"gap_card_{k}"] = fmt1(r[4]); V[f"gap_loan_{k}"] = fmt1(r[7]).replace("-", "−"); V[f"gap_loan_{k}_abs"] = fmt1(abs(r[7]))
    V[f"ifrs_card_{k}"] = fmt1(r[2]); V[f"cb_card_{k}"] = fmt1(r[3])
V["gap_card_jump"] = fmt1(G["2026-Q2"][4] - G["2026-Q1"][4]); V["gap_loan_jump"] = fmt1(G["2026-Q2"][7] - G["2026-Q1"][7])
V["gap_jump_total"] = fmt1(round(G["2026-Q2"][4] - G["2026-Q1"][4], 1) + round(G["2026-Q2"][7] - G["2026-Q1"][7], 1))
prior = [round(G[b][4] - G[a][4], 1) for a, b in (("2025-Q1", "2025-Q2"), ("2025-Q2", "2025-Q3"), ("2025-Q3", "2025-Q4"), ("2025-Q4", "2026-Q1"))]
V["gap_card_prior_max"] = fmt1(max(prior))
V["gap_card_min_pre"] = fmt1(min(G[q][4] for q in ("2025-Q1", "2025-Q2", "2025-Q3", "2025-Q4", "2026-Q1")))
V["gap_card_max_pre"] = fmt1(max(G[q][4] for q in ("2025-Q1", "2025-Q2", "2025-Q3", "2025-Q4", "2026-Q1")))
V["gap_jump_ratio"] = fmt1(float(V["gap_card_jump"]) / max(prior))
V["gap_card_26q3_rise"] = fmt1(G["2026-Q3"][4] - G["2026-Q2"][4])
# growth rates of the two card books from unrounded balances (the books are not shown on the page)
def ib(q): return card_bal[q] * fxe[q] / 1000
def cbk(m): return I[(m, "Nubank", CARD, TOT)] / 1e9
V["ifrs_card_g_26q2"] = fmt1((ib("2026-Q2") / ib("2026-Q1") - 1) * 100)
V["ifrs_card_g_25q2"] = fmt1((ib("2025-Q2") / ib("2025-Q1") - 1) * 100)
V["cb_card_g_25q2"] = fmt1((cbk("202506") / cbk("202503") - 1) * 100)
V["_unused"] = fmt1((G["2026-Q2"][2] / G["2026-Q1"][2] - 1) * 100); V["cb_card_g_26q2"] = f"{(G['2026-Q2'][3] / G['2026-Q1'][3] - 1) * 100:+.1f}".replace("-", "−")

# portfolio growth in reais (period-end rates, displayed US$bn and rates)
V["port_g_brl"] = str(round((round(port["2026-Q3"] / 1000, 1) * round(fxe["2026-Q3"], 2)) / (round(port["2025-Q3"] / 1000, 1) * round(fxe["2025-Q3"], 2)) * 100 - 100))
# outside the two step quarters: sum of the between and after changes (displayed)
for tag in ("nc", "oc", "np", "op"):
    V[f"{tag}_nonstep"] = fmt1(float(V[f"{tag}_between"]) + float(V[f"{tag}_after"]))
# excluding only the 2026 step quarter (displayed shares): March 2025 to March 2026 plus June to September 2026
for tag, i in (("nc", 3), ("oc", 6), ("np", 9), ("op", 12)):
    V[f"{tag}_ex26"] = fmt1(d1("2025-Q1", "2026-Q1", i) + d1("2026-Q2", "2026-Q3", i))
# other banks without Caixa: changes leaving out the June 2026 quarter (from unrounded shares; checks only)
def dx(a, b, t): return QX[b][t] - QX[a][t]
V["ocx_ex26"] = fmt1(dx("202503", "202603", CARD) + dx("202606", "202609", CARD)); V["opx_ex26"] = fmt1(dx("202503", "202603", NONPAY) + dx("202606", "202609", NONPAY))
V["ocx_step25"] = fmt1(dx("202503", "202506", CARD))
# customers added in Mexico and Colombia by quarter (millions, as printed to 0.1)
for q0, q1 in (("2025-Q3", "2025-Q4"), ("2025-Q4", "2026-Q1"), ("2026-Q1", "2026-Q2"), ("2026-Q2", "2026-Q3")):
    k = q1[2:4] + q1[5:].lower()
    V[f"mx_add_{k}"] = fmt1(round(cust_mx[q1], 1) - round(cust_mx[q0], 1)); V[f"co_add_{k}"] = fmt1(round(cust_co[q1], 1) - round(cust_co[q0], 1))
# Pillar 3, CR2: movement in the prudential conglomerate's problem assets (R$ thousand -> R$ bn, one decimal)
P3 = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_pillar3_cr2_sec1.csv"))):
    if r["table"] == "CR2":
        P3[(r["half_year"], r["item"])] = round(float(r["value"]) / 1e6, 2)
P3K = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_pillar3_cr2_sec1.csv"))):
    if r["table"] == "CR2":
        P3K[(r["half_year"], r["item"])] = int(round(float(r["value"])))
for h, k in (("2025-H2", "h225"), ("2026-H1", "h126")):
    for it in ("problem_assets_start", "became_problem_assets", "ceased_problem_assets", "written_off", "problem_assets_end", "other_adjustments"):
        V[f"p3k_{it}_{k}"] = f"{P3K[(h, it)]:,}".replace("-", "−")
for h, k in (("2025-H2", "h225"), ("2026-H1", "h126")):
    for it in ("problem_assets_start", "became_problem_assets", "ceased_problem_assets", "written_off", "problem_assets_end", "other_adjustments"):
        V[f"p3_{it}_{k}"] = f"{abs(P3[(h, it)]):.2f}"
    V[f"p3_change_{k}_abs"] = f"{abs(P3[(h, 'problem_assets_end')] - P3[(h, 'problem_assets_start')]):.2f}"
    V[f"p3_change_{k}"] = f"{P3[(h, 'problem_assets_end')] - P3[(h, 'problem_assets_start')]:+.1f}".replace("-", "−")
sw = (P3[("2026-H1", "problem_assets_end")] - P3[("2026-H1", "problem_assets_start")]) - (P3[("2025-H2", "problem_assets_end")] - P3[("2025-H2", "problem_assets_start")])
d_wo = P3[("2026-H1", "written_off")] - P3[("2025-H2", "written_off")]
d_new = P3[("2026-H1", "became_problem_assets")] - P3[("2025-H2", "became_problem_assets")]
d_cure = P3[("2026-H1", "ceased_problem_assets")] - P3[("2025-H2", "ceased_problem_assets")]
d_oth = sw - d_wo - d_new - d_cure
# the three components as displayed (one decimal), their sum, and shares of that sum (from the displayed figures)
cw, cn, cc3 = round(abs(d_wo), 2), round(abs(d_new), 2), round(abs(d_cure), 2)
tot3 = round(cw + cn + cc3, 2)
V["p3_sum3"] = f"{tot3:.2f}"; V["p3_d_wo"] = f"{cw:.2f}"; V["p3_d_new"] = f"{cn:.2f}"; V["p3_d_cure"] = f"{cc3:.2f}"
# write-offs: a higher rate against a larger opening stock (from the displayed figures)
wr = abs(P3[("2025-H2", "written_off")]) / P3[("2025-H2", "problem_assets_start")]
at_rate = P3[("2026-H1", "problem_assets_start")] * round(wr * 100, 1) / 100
V["p3_wo_rate_h225"] = fmt1(wr * 100); V["p3_wo_rate_h126"] = fmt1(abs(P3[("2026-H1", "written_off")]) / P3[("2026-H1", "problem_assets_start")] * 100)
V["p3_wo_at_rate"] = f"{at_rate:.2f}"; V["p3_wo_rate_eff"] = f"{abs(P3[('2026-H1', 'written_off')]) - at_rate:.2f}"; V["p3_wo_stock_eff"] = f"{at_rate - abs(P3[('2025-H2', 'written_off')]):.2f}"
V["p3_share_rate"] = str(round((abs(P3[("2026-H1", "written_off")]) - at_rate) / tot3 * 100))
# group IFRS gross write-offs in reais by half-year, at each quarter's average rate
def wo_brl(qs): return sum(WQ[q][1] * fx[q] for q in qs) / 1000
V["ifrs_wo_brl_h225"] = fmt1(wo_brl(["2025-Q3", "2025-Q4"])); V["ifrs_wo_brl_h126"] = fmt1(wo_brl(["2026-Q1", "2026-Q2"]))
V["p3_share_wo"] = str(round(cw / tot3 * 100)); V["p3_share_new"] = str(round(cn / tot3 * 100)); V["p3_share_cure"] = str(round(cc3 / tot3 * 100))
assert int(V["p3_share_wo"]) + int(V["p3_share_new"]) + int(V["p3_share_cure"]) == 100
V["p3_wo_g"] = str(round((abs(P3[("2026-H1", "written_off")]) / abs(P3[("2025-H2", "written_off")]) - 1) * 100))
V["p3_new_g"] = str(abs(round((P3[("2026-H1", "became_problem_assets")] / P3[("2025-H2", "became_problem_assets")] - 1) * 100)))
assert abs(d_oth) < 0.15, d_oth
wcsv("table_problem_assets.csv", ["half_year", "start_brl_bn", "became_problem_brl_bn", "cured_brl_bn", "written_off_brl_bn", "other_adjustments_brl_bn", "end_brl_bn", "group_ifrs_gross_writeoffs_brl_bn"],
     [[h] + [P3[(h, it)] for it in ("problem_assets_start", "became_problem_assets", "ceased_problem_assets", "written_off", "other_adjustments", "problem_assets_end")] + [r1(wo_brl(qq))]
      for h, qq in (("2025-H2", ["2025-Q3", "2025-Q4"]), ("2026-H1", ["2026-Q1", "2026-Q2"]))])
# size of the step in reais against the rise in group write-offs that quarter
V["step_brl"] = fmt1((QQ["2026-Q1"][2] - QQ["2026-Q2"][2]) + (QQ["2026-Q1"][8] - QQ["2026-Q2"][8]))
V["wo_rise_q2_brl"] = fmt1((WQ["2026-Q2"][1] - WQ["2026-Q1"][1]) * round(fx["2026-Q2"], 2) / 1000)
V["fx_q2_26"] = f"{fx['2026-Q2']:.2f}"
# managerial cost of credit and pre-tax profit by quarter; conglomerate summary credit (report 1)
for q in ("2026-Q1", "2026-Q2", "2026-Q3"):
    V["coc_" + q[2:4] + q[5:].lower()] = fmt0(-coc[q]); V["mebt_" + q[2:4] + q[5:].lower()] = fmt0(mebt_q[q])
RS = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_ifdata_summary.csv"))):
    RS[(r["yyyymm"], r["name"], r["item"])] = float(r["reais"])
a = RS[("202603", "Nubank", "Carteira de Crédito")] / 1e9; b = RS[("202606", "Nubank", "Carteira de Crédito")] / 1e9
V["r1_credit_26q1"] = fmt1(a); V["r1_credit_26q2"] = fmt1(b); V["r1_credit_g"] = fmt1((round(b, 1) / round(a, 1) - 1) * 100)
# margins that do not depend on where taxes are booked
V["netm_9m25"] = fmt1(F["9M2025"]["net_income"] / F["9M2025"]["revenue"] * 100); V["netm_9m26"] = fmt1(F["9M2026"]["net_income"] / F["9M2026"]["revenue"] * 100)
V["mebtm_9m25"] = fmt1(year(mebt_q, "2025", 3) / year(mrev, "2025", 3) * 100); V["mebtm_9m26"] = fmt1(year(mebt_q, "2026", 3) / year(mrev, "2026", 3) * 100)
mtax = s("Managerial P&L", "US$", "Income Taxes"); mni = s("Managerial P&L", "US$", "Net Income")
V["mtax_9m25"] = fmt1(-year(mtax, "2025", 3) / year(mebt_q, "2025", 3) * 100); V["mtax_9m26"] = fmt1(-year(mtax, "2026", 3) / year(mebt_q, "2026", 3) * 100)
V["mni_9m26"] = fmt0(year(mni, "2026", 3)); V["mni_9m25"] = fmt0(year(mni, "2025", 3))
V["tax_9m25"] = fmt1((1 - F["9M2025"]["net_income"] / F["9M2025"]["pretax"]) * 100); V["tax_9m26"] = fmt1((1 - F["9M2026"]["net_income"] / F["9M2026"]["pretax"]) * 100)
# managerial cost of credit and the allowance
V["coc_9m25"] = fmt0(F["9M2025"]["cost_of_credit"])
V["coc_g"] = str(round((round(F["9M2026"]["cost_of_credit"]) / round(F["9M2025"]["cost_of_credit"]) - 1) * 100))
ecl_all = {}
for q in ("2025-Q3", "2026-Q3"):
    e = -s("IFRS - Credit operations", "Credit card expected credit loss", "Total credit card expected credit loss")[q] - \
        s("IFRS - Credit operations", "Lending receivables", "Loan expected credit loss")[q]
    ecl_all[q] = e
    k = q[2:4]
    V[f"ecl_{k}"] = f"{e / 1000:.2f}"; V[f"ecl_pct_{k}"] = fmt1(round(e / 1000, 2) / round(port[q] / 1000, 1) * 100)
    V[f"cov_{k}"] = fmt1(round(e / 1000, 2) / (round(port[q] / 1000, 1) * round(npl90[q] * 100, 1) / 100))
V["ecl_q3_26"] = fmt1(ecl_all["2026-Q3"] / 1000)
# 90+ over interest-earning balances
iep = s("Managerial indicators", "Balances EoP", "Total Interest Earning Portfolio (IEP)")
for q in ("2025-Q3", "2026-Q3"):
    V["iep_share_" + q[2:4]] = str(round(iep[q] / port[q] * 100))

assert "Other banks" not in names and ALL not in names
# ---------- how many large card lenders saw overdue card balances fall (book of R$10bn or more in Sept 2026) ----------
big = []
for n in names:
    try:
        b = I[("202609", n, CARD, TOT)] / 1e9; oa = I[("202509", n, CARD, OD)]; ob = I[("202609", n, CARD, OD)]
    except KeyError:
        continue
    if b >= 10:
        big.append((n, round(b, 1), (ob / oa - 1) * 100, (I[("202609", n, CARD, TOT)] / I[("202509", n, CARD, TOT)] - 1) * 100))
big.sort(key=lambda t: -t[1])
wcsv("table_large_card_lenders.csv", ["bank_conglomerate_as_named_by_bcb", "card_book_sep2026_brl_bn", "card_overdue15_change_pct", "card_book_change_pct"],
     [[n, b, r1(g), r1(bg)] for n, b, g, bg in big])
V["n_big"] = str(len(big)); V["n_big_fall"] = str(sum(1 for _, _, g, _ in big if g < 0))
fallers = [n for n, _, g, _ in big if g < 0]
assert fallers == ["Nubank", "BANCO BMG S.A."], fallers
bmg = "BANCO BMG S.A."
V["bmg_book_g"] = fmt1(abs((I[("202609", bmg, CARD, TOT)] / I[("202509", bmg, CARD, TOT)] - 1) * 100))  # from unrounded balances (not shown on the page)
V["bmg_card_book"] = fmt1([b for n, b, _, _ in big if n == "BANCO BMG S.A."][0])
V["bmg_card_od_g"] = fmt1(-[g for n, _, g, _ in big if n == "BANCO BMG S.A."][0])
json.dump(V, open(os.path.join(CONTENT, "values.json"), "w"), indent=1, ensure_ascii=False, sort_keys=True)
print("large card lenders:", big)

# ---------- company statements from the Q3 2026 release; per-customer figures from the workbook ----------
for r in csv.DictReader(open(os.path.join(DATA, "raw_nu_documents.csv"))):
    V["rel_" + r["item"]] = r["value"]
V["rel_fund_quota_usd_m"] = fmt1(float(V["rel_fund_quota_obligations_jun2026_usd_k"].replace(",", "")) / 1000)
arpac = s("Managerial indicators", "US$", "Average Revenue per Active Customer (ARPAC) - US$")
cts = s("Managerial indicators", "US$", "Cost to Serve per Active Customer - US$")
V["arpac_q3_26"] = fmt1(arpac["2026-Q3"]); V["cts_q3_26"] = fmt1(abs(cts["2026-Q3"]))
V["eff_q3_26"] = fmt1(eff["2026-Q3"] * 100)
assert V["eff_q3_26"] == V["rel_efficiency_ratio_pct"], (V["eff_q3_26"], V["rel_efficiency_ratio_pct"])

# ---------- the two measures of overdue balances, in reais (group IFRS against central bank, Brazil households) ----------
rec_rows = []
for q, am in [("2025-Q3", "202509"), ("2026-Q3", "202609")]:
    grp_book = round(port[q] / 1000, 1)                       # US$ bn, as displayed
    grp_od_pct = round((npl15[q] + npl90[q]) * 100, 1)       # 15-90 plus 90+, % as displayed
    rate = round(fxe[q], 2)
    grp_od_brl = grp_book * grp_od_pct / 100 * rate           # R$ bn, from displayed figures
    br_od = sum(I[(am, "Nubank", t, OD)] for t in (CARD, NONPAY, PAY, "Outros Créditos")) / 1e9
    br_book = I[(am, "Nubank", "(all household)", "Total da Carteira de Pessoa Física")] / 1e9
    k = q[2:4]
    V[f"grp_book_{k}"] = fmt1(grp_book); V[f"grp_od_pct_{k}"] = fmt1(grp_od_pct); V[f"fxe_{k}"] = f"{rate:.2f}"
    V[f"grp_od_brl_{k}"] = fmt1(grp_od_brl); V[f"br_od_{k}"] = fmt1(br_od); V[f"br_book_{k}"] = fmt1(br_book)
    V[f"od_gap_{k}"] = f"{round(grp_od_brl, 1) - round(br_od, 1):+.1f}"
    rec_rows.append([q, grp_book, grp_od_pct, rate, r1(grp_od_brl), r1(br_book), r1(br_od)])
wcsv("table_two_measures.csv", ["quarter", "group_book_usd_bn", "group_overdue15_pct_ifrs", "brl_per_usd_end", "group_overdue15_brl_bn",
                                "bcb_brazil_household_book_brl_bn", "bcb_brazil_household_overdue15_brl_bn"], rec_rows)
json.dump(V, open(os.path.join(CONTENT, "values.json"), "w"), indent=1, ensure_ascii=False, sort_keys=True)

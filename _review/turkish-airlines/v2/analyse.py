#!/usr/bin/env python3
"""Turkish Airlines company deep dive, step 3 of 3.

Reads the raw CSVs in docs/data/turkish-airlines/ (written by extract.py from the company's own US$ IFRS
statements, its historical-financials and traffic workbooks, IMF exchange rates and consumer prices, the
Borsa Istanbul bulletin and the central bank's dollar rate) and writes the chart CSVs next to them, plus
values.json and company.json in content/companies/turkish-airlines/. Python standard library only.

    python3 analysis/turkish-airlines/analyse.py

Conventions. Fiscal years end 31 December; all company figures are US$ (the group's functional and
presentation currency). "Operating expenses" are the group's expenses by nature (cost of sales plus
marketing and sales plus general administrative expenses). "Net operating profit" is revenue less those
expenses (the company's own name for it in its historical-financials workbook); its margin is the
operating margin used on this page. "Pay" is the personnel line of expenses by nature; "pay per employee"
divides it by the average number of employees each statement reports. The lira's real exchange rate
against the dollar is (Turkish CPI / US CPI) / (lira per dollar), from monthly averages; a rise means a
dearer lira. Changes are in log points (100 x natural log of the ratio), so that parts add up.
"""
import csv, json, math, os, statistics as st
from decimal import Decimal, ROUND_HALF_UP

SLUG = "turkish-airlines"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
PIECE = os.path.join(ROOT, "content", "companies", SLUG)
os.makedirs(PIECE, exist_ok=True)
v = {}


def r(x, d=1):
    q = Decimal(1).scaleb(-d)
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))


def s(x, d=1, plus=False):
    t = f"{r(x, d):,.{d}f}"
    if plus and r(x, d) > 0:
        t = "+" + t
    return t.replace("-", "\u2212")


def put(k, x, d=1, plus=False):
    v[k] = s(x, d, plus)
    return r(x, d)


def write_csv(name, header, body):
    with open(os.path.join(DATA, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(body)


def lg(a, b):
    return 100 * math.log(a / b)


def ols(x, y):
    mx, my = st.mean(x), st.mean(y)
    sxx = sum((a - mx) ** 2 for a in x)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx
    a = my - b * mx
    res = [c - a - b * q for q, c in zip(x, y)]
    sd = math.sqrt(sum(e * e for e in res) / (len(x) - 2))
    return a, b, sd / math.sqrt(sxx), sd, res


# ------------------------------------------------------------------ inputs
Y = {int(x["year"]): {k: (int(val) if val.lstrip("-").isdigit() else val) for k, val in x.items()}
     for x in csv.DictReader(open(os.path.join(DATA, "raw_year_end_reports.csv")))}
N = {x["period"]: {k: (int(val) if val.lstrip("-").isdigit() else val) for k, val in x.items()}
     for x in csv.DictReader(open(os.path.join(DATA, "raw_nine_months.csv")))}
M = {x["month"]: x for x in csv.DictReader(open(os.path.join(DATA, "macro_monthly.csv")))}
ASK = {int(x["year"]): x for x in csv.DictReader(open(os.path.join(DATA, "raw_traffic_ask.csv")))}
HF = {}
for x in csv.DictReader(open(os.path.join(DATA, "historical_financials.csv"))):
    HF[(x["sheet"], x["item"], x["period"])] = float(x["value_usd_m_or_unit"])
MV = next(csv.DictReader(open(os.path.join(DATA, "market_value.csv"))))
PEERS = list(csv.DictReader(open(os.path.join(DATA, "peers_exfuel_cask.csv"))))
YEARS = list(range(2012, 2026))


def mavg(col, y, months=range(1, 13)):
    vals = [float(M[f"{y}-{m:02d}"][col]) for m in months if f"{y}-{m:02d}" in M and M[f"{y}-{m:02d}"][col]]
    return sum(vals) / len(vals), len(vals)


def common(y, months=range(1, 13)):
    return [m for m in months if all(M.get(f"{y}-{m:02d}", {}).get(c) for c in ("cpi_turkey", "cpi_us", "try_per_usd_avg"))]


def rer(y, months=range(1, 13)):
    ms = common(y, months)
    return (mavg("cpi_turkey", y, ms)[0] / mavg("cpi_us", y, ms)[0]) / mavg("try_per_usd_avg", y, ms)[0]


# months behind each average (US CPI has no October 2025 value in the IMF file)
assert mavg("cpi_us", 2025)[1] == 11 and all(mavg(c, y)[1] == 12 for y in YEARS for c in ("cpi_turkey", "try_per_usd_avg"))
assert all(mavg("cpi_us", y)[1] == 12 for y in YEARS if y != 2025)
assert mavg("try_per_usd_avg", 2026, range(1, 10))[1] == 9 and mavg("cpi_us", 2026, range(1, 10))[1] == 9

# ------------------------------------------------------------------ yearly series
pay = {y: Y[y]["personnel"] / Y[y]["avg_employees"] * 1000 for y in YEARS}  # US$ thousand per employee
R = {y: rer(y) for y in YEARS}
PUS = {y: mavg("cpi_us", y, common(y))[0] for y in YEARS}
assert len(common(2025)) == 11 and all(len(common(y)) == 12 for y in YEARS if y != 2025)
real = {y: pay[y] / (R[y] * PUS[y]) for y in YEARS}  # real lira pay per employee (Turkish-CPI deflated), arbitrary units
share = {y: {k: 100 * Y[y][k] / Y[y]["revenue"] for k in ("personnel", "fuel")} for y in YEARS}
for y in YEARS:
    share[y]["other"] = 100 * (Y[y]["total_operating_expenses"] - Y[y]["personnel"] - Y[y]["fuel"]) / Y[y]["revenue"]
    share[y]["margin"] = 100 * (Y[y]["revenue"] - Y[y]["total_operating_expenses"]) / Y[y]["revenue"]
# net operating profit equals the workbook's "NET OPERATING PROFIT" for 2022-2025
for y in (2022, 2023, 2024, 2025):
    assert Y[y]["revenue"] - Y[y]["total_operating_expenses"] == HF[("Income Statements", "NET OPERATING PROFIT", str(y))]

B = 2019
lead = []
for y in YEARS:
    lead.append([y, r(100 * real[y] / real[B], 4), r(100 * R[y] / R[B], 4), r(100 * pay[y] / pay[B], 4)])
write_csv("chart_lead.csv", ["year", "real_lira_pay_per_employee_2019_100", "lira_real_rate_vs_usd_2019_100", "dollar_pay_per_employee_2019_100"], lead)
for y in (2012, 2022, 2025):
    put(f"payidx_{y}", 100 * pay[y] / pay[B], 0)
    put(f"rerix_{y}", 100 * R[y] / R[B], 0)
    put(f"realix_{y}", 100 * real[y] / real[B], 0)
for y in YEARS:
    put(f"pay_{y}", pay[y], 1)
    put(f"pers_{y}", share[y]["personnel"], 1)
    put(f"fuel_{y}", share[y]["fuel"], 1)
    put(f"margin_{y}", share[y]["margin"], 1)
    put(f"emp_{y}", Y[y]["avg_employees"], 0)
write_csv("chart_shares.csv", ["year", "pay_pct_of_revenue", "fuel_pct_of_revenue", "net_operating_margin_pct"],
          [[y, r(share[y]["personnel"], 4), r(share[y]["fuel"], 4), r(share[y]["margin"], 4)] for y in YEARS])
pre = [share[y]["personnel"] for y in range(2012, 2020)]
put("pers_pre_min", min(pre)); put("pers_pre_max", max(pre))
assert share[2025]["personnel"] == max(share[y]["personnel"] for y in YEARS)  # "highest since 2012"
assert share[2025]["fuel"] < min(share[y]["fuel"] for y in range(2012, 2025) if y not in (2020,))
v["fuel_low_note"] = "lowest since 2012 apart from 2020"
assert share[2020]["fuel"] < share[2025]["fuel"]
premarg = [share[y]["margin"] for y in range(2012, 2020)]
put("marg_pre_min", min(premarg)); put("marg_pre_max", max(premarg))
put("marg_pre_mean", st.mean(premarg))
v["marg_pre_min_year"] = str(min(range(2012, 2020), key=lambda y: share[y]["margin"]))

# ------------------------------------------------------------------ the rule: yearly changes
ch = {y: (lg(pay[y], pay[y - 1]), lg(R[y], R[y - 1])) for y in YEARS[1:]}
PAND = (2020, 2021, 2022)
fit_years = [y for y in YEARS[1:] if y not in PAND]
a, b, se, sd, res = ols([ch[y][1] for y in fit_years], [ch[y][0] for y in fit_years])
put("rule_a", a); put("rule_b", b, 2); put("rule_se", se, 2); put("rule_sd", sd)
v["n_fit"] = str(len(fit_years))
put("rule_corr", st.correlation([ch[y][1] for y in fit_years], [ch[y][0] for y in fit_years]), 2)
aa, ba, sea, sda, _ = ols([ch[y][1] for y in YEARS[1:]], [ch[y][0] for y in YEARS[1:]])
put("all_b", ba, 2); put("all_se", sea, 2); put("all_sd", sda)
put("all_corr", st.correlation([ch[y][1] for y in YEARS[1:]], [ch[y][0] for y in YEARS[1:]]), 2)
# before the pandemic only (2013-2019)
pre_years = [y for y in fit_years if y <= 2019]
a7, b7, se7, sd7, _ = ols([ch[y][1] for y in pre_years], [ch[y][0] for y in pre_years])
put("pre_b", b7, 2); put("pre_a", a7); put("pre_se", se7, 2)
v["n_pre"] = str(len(pre_years))
# leave-one-out: largest miss when each fitted year is predicted from the others
loo = []
for y in fit_years:
    others = [q for q in fit_years if q != y]
    a1, b1, _, _, _ = ols([ch[q][1] for q in others], [ch[q][0] for q in others])
    loo.append((y, ch[y][0] - (a1 + b1 * ch[y][1]), b1))
put("loo_bmin", min(x[2] for x in loo), 2); put("loo_bmax", max(x[2] for x in loo), 2)
put("loo_maxmiss", max(abs(x[1]) for x in loo))
v["loo_maxmiss_year"] = str(max(loo, key=lambda x: abs(x[1]))[0])
rows = []
for y in YEARS[1:]:
    pred = a + b * ch[y][1]
    rows.append([y, r(ch[y][1], 2), r(ch[y][0], 2), r(pred, 2), r(ch[y][0] - pred, 2), "pandemic years, not fitted" if y in PAND else "fitted"])

for y in YEARS[1:]:
    put(f"dpay_{y}", ch[y][0], 1, True); put(f"drer_{y}", ch[y][1], 1, True)
    put(f"pred_{y}", a + b * ch[y][1], 1, True)
# table of the rule (markdown), from the rounded values shown
# ---- the claim: real lira pay per employee against the real rate
dreal = {y: lg(real[y], real[y - 1]) for y in YEARS[1:]}
dus = {y: lg(PUS[y], PUS[y - 1]) for y in YEARS[1:]}
for y in YEARS[1:]:
    assert abs(ch[y][0] - ch[y][1] - dus[y] - dreal[y]) < 1e-9
ra, rb, rse, rsd, _ = ols([ch[y][1] for y in fit_years], [dreal[y] for y in fit_years])
put("real_a", ra); put("real_b", rb, 2); put("real_se", rse, 2); put("real_resid_sd", rsd)
put("real_corr", st.correlation([ch[y][1] for y in fit_years], [dreal[y] for y in fit_years]), 2)
rmean, rsdv = st.mean([dreal[y] for y in fit_years]), st.stdev([dreal[y] for y in fit_years])
put("real_mean", rmean, 1, True); put("real_sd", rsdv)
lag_years = [y for y in fit_years if y - 1 in ch]
la, lb, lse, _, _ = ols([ch[y - 1][1] for y in lag_years], [dreal[y] for y in lag_years])
put("lag_b", lb, 2); put("lag_se", lse, 2); v["n_lag"] = str(len(lag_years))
f23 = [y for y in fit_years if y != 2023]
_, b23, se23, _, _ = ols([ch[y][1] for y in f23], [dreal[y] for y in f23])
put("real_b_no2023", b23, 2)
v["n_real_up"] = str(sum(1 for y in YEARS[1:] if dreal[y] > 0)); v["n_years"] = str(len(YEARS) - 1)
assert v["n_real_up"] == "9" and v["n_years"] == "13"
# nominal: dollar pay against the lira per dollar, fitted years
dE = {y: lg(mavg("try_per_usd_avg", y, common(y))[0], mavg("try_per_usd_avg", y - 1, common(y - 1))[0]) for y in YEARS[1:]}
put("nominal_corr", st.correlation([-dE[y] for y in fit_years], [ch[y][0] for y in fit_years]), 2)
# 95% prediction interval for one new year: mean +/- t(9, 0.975) * sd * sqrt(1 + 1/n)
T9 = 2.262  # Student t, 9 degrees of freedom, two-sided 95%
n_ = len(fit_years)
half = T9 * r(rsdv) * math.sqrt(1 + 1 / n_)
put("pi_half", half, 1)
put("pi_lo", r(rmean) - r(half), 1, True); put("pi_hi", r(rmean) + r(half), 1, True)
for y in YEARS[1:]:
    put(f"dreal_{y}", dreal[y], 1, True); put(f"dus_{y}", dus[y], 1, True)
rows_r = []
tl = ["| Year | Lira, real | US prices | Real lira pay | Dollar pay |", "|---|---:|---:|---:|---:|"]
for y in YEARS[1:]:
    lab = f"{y}*" if y in PAND else str(y)
    tl.append(f"| {lab} | {s(ch[y][1], 1, True)} | {s(dus[y], 1, True)} | {s(dreal[y], 1, True)} | {s(ch[y][0], 1, True)} |")
    rows_r.append([y, r(ch[y][1], 3), r(dus[y], 3), r(dreal[y], 3), r(ch[y][0], 3), "pandemic years, not fitted" if y in PAND else "fitted"])
v["table_rule"] = "\n".join(tl)
write_csv("chart_yearly_changes.csv", ["year", "lira_real_rate_change_logpts", "us_prices_change_logpts", "real_lira_pay_per_employee_change_logpts",
                                        "dollar_pay_per_employee_change_logpts", "status"], rows_r)

# 9M 2026 against 9M 2025: out of the fitted sample
p26 = N["9M 2026"]["personnel"] / N["9M 2026"]["avg_employees"] * 1000
p25 = N["9M 2025"]["personnel"] / N["9M 2025"]["avg_employees"] * 1000
r26, r25 = rer(2026, range(1, 10)), rer(2025, range(1, 10))
d9p, d9r = lg(p26, p25), lg(r26, r25)
put("d9_pay", d9p, 1, True); put("d9_rer", d9r, 1, True)
put("d9_pred", a + b * d9r, 1, True); put("d9_miss", d9p - (a + b * d9r), 1, True)
put("pay9_26", p26, 1); put("pay9_25", p25, 1)
u26 = mavg("cpi_us", 2026, common(2026, range(1, 10)))[0]; u25 = mavg("cpi_us", 2025, common(2025, range(1, 10)))[0]
assert len(common(2026, range(1, 10))) == 9 and len(common(2025, range(1, 10))) == 9
d9u = lg(u26, u25); d9real = d9p - d9r - d9u
put("d9_us", d9u, 1, True); put("d9_real", d9real, 1, True)
put("d9_rival", -(d9r + d9u), 1, True)  # pay fixed in dollars: real lira pay falls by the real rise plus US inflation
put("d9_pay_pct", 100 * (p26 / p25 - 1), 1, True)
assert r(mean_real_lo := r(rmean) - r(half)) < d9real < r(rmean) + r(half)
assert -(d9r + d9u) < r(rmean) - r(half)
put("cpi_tr_9m", lg(mavg("cpi_turkey", 2026, range(1, 10))[0], mavg("cpi_turkey", 2025, range(1, 10))[0]), 1)
put("fx_9m", lg(mavg("try_per_usd_avg", 2026, range(1, 10))[0], mavg("try_per_usd_avg", 2025, range(1, 10))[0]), 1)
assert abs(r(lg(mavg("cpi_turkey", 2026, range(1, 10))[0], mavg("cpi_turkey", 2025, range(1, 10))[0])) - r(d9u) - r(lg(mavg("try_per_usd_avg", 2026, range(1, 10))[0], mavg("try_per_usd_avg", 2025, range(1, 10))[0])) - r(d9r)) < 0.15

# test lines for 2026 and 2027
put("band", 2 * r(sd), 1)
v["test_rule"] = f"{v['rule_a']} + {v['rule_b']} \u00d7"

# ------------------------------------------------------------------ decomposition of dollar pay per employee
def decomp(y0, y1):
    tot = lg(pay[y1], pay[y0]); fx = lg(R[y1], R[y0]); us = lg(PUS[y1], PUS[y0]); rl = lg(real[y1], real[y0])
    assert abs(tot - fx - us - rl) < 1e-9
    return tot, fx, us, rl
dt = ["| Log points | 2012 to 2019 | 2019 to 2022 | 2022 to 2025 |", "|---|---:|---:|---:|"]
parts = [decomp(2012, 2019), decomp(2019, 2022), decomp(2022, 2025)]
names = ["Dollar pay per employee", "of which: lira's real rate", "of which: US prices", "of which: real lira pay"]
for i, nm in enumerate(names):
    dt.append(f"| {nm} | " + " | ".join(s(p[i], 1, True) for p in parts) + " |")
v["table_decomp"] = "\n".join(dt)
for tag, p in zip(("a", "b", "c"), parts):
    for i, k in enumerate(("tot", "fx", "us", "real")):
        put(f"dc_{tag}_{k}", p[i], 1, True)
put("realpay_2022_vs_2019", 100 * (real[2022] / real[2019] - 1), 0)

# personnel cost per seat-kilometre (US cents) and staff per seat-km
ask = {y: float(ASK[y]["ask_bn_months_available"]) for y in (2019, 2022, 2025)}
assert all(ASK[y]["months"] == "12" for y in (2019, 2022, 2025))
for y in (2022, 2023, 2024, 2025):
    assert abs(float(ASK[y]["ask_bn_months_available"]) - HF[("Income Statements", "ASK (Available Seat Kilometers - billions)", str(y))]) < 0.07
pc = {y: Y[y]["personnel"] / ask[y] / 10 for y in ask}  # $m per bn ASK /10 = US cents per ASK
for y in ask:
    put(f"pcask_{y}", pc[y], 2)
put("pcask_ratio", r(pc[2025], 2) / r(pc[2022], 2), 2)
put("ask_2019", ask[2019], 1); put("ask_2022", ask[2022], 1); put("ask_2025", ask[2025], 1)
spa = lambda y: Y[y]["avg_employees"] / ask[y]
put("d_pcask", lg(pc[2025], pc[2022]), 1, True)
put("d_staffask", lg(spa(2025), spa(2022)), 1, True)
put("d_payhead", lg(pay[2025], pay[2022]), 1, True)
assert abs(lg(pc[2025], pc[2022]) - lg(spa(2025), spa(2022)) - lg(pay[2025], pay[2022])) < 1e-9
put("emp_jump_2023", Y[2023]["avg_employees"] - Y[2022]["avg_employees"], 0)

# ------------------------------------------------------------------ margin bridge
def bridge(s0, s1):
    return {k: s1[k] - s0[k] for k in ("personnel", "fuel", "other", "margin")}
s9 = {}
for p in ("9M 2025", "9M 2026"):
    q = N[p]
    s9[p] = {"personnel": 100 * q["personnel"] / q["revenue"], "fuel": 100 * q["fuel"] / q["revenue"],
             "other": 100 * (q["total_operating_expenses"] - q["personnel"] - q["fuel"]) / q["revenue"],
             "margin": 100 * (q["revenue"] - q["total_operating_expenses"]) / q["revenue"]}
rs = lambda d: {k: r(x) for k, x in d.items()}
b1 = bridge(rs(share[2022]), rs(share[2025])); b2 = bridge(rs(s9["9M 2025"]), rs(s9["9M 2026"]))
st_ = ["| % of revenue | 2022 | 2025 | 9M 2025 | 9M 2026 |", "|---|---:|---:|---:|---:|"]
for k, nm in (("personnel", "Pay"), ("fuel", "Fuel"), ("other", "Other operating expenses"), ("margin", "Net operating margin")):
    st_.append(f"| {nm} | " + " | ".join(s(d[k]) for d in (share[2022], share[2025], s9["9M 2025"], s9["9M 2026"])) + " |")
v["table_shares"] = "\n".join(st_)
write_csv("chart_bridge.csv", ["item", "short", "y2022_to_2025_pts", "m9_2025_to_2026_pts"],
          [["Pay", "Pay", r(b1["personnel"], 2), r(b2["personnel"], 2)], ["Fuel", "Fuel", r(b1["fuel"], 2), r(b2["fuel"], 2)],
           ["Other costs", "Other", r(b1["other"], 2), r(b2["other"], 2)],
           ["Net operating margin", "Margin", r(b1["margin"], 2), r(b2["margin"], 2)]])
for k, val in b1.items():
    put(f"br1_{k}", val, 1, True)
for k, val in b2.items():
    put(f"br2_{k}", val, 1, True)
for p, tag in (("9M 2025", "9m25"), ("9M 2026", "9m26")):
    for k, val in s9[p].items():
        put(f"{k}_{tag}", val, 1)
# the bridge's parts add to the margin change (cost shares up = margin down)
for bb in (b1, b2):
    assert abs(bb["personnel"] + bb["fuel"] + bb["other"] + bb["margin"]) < 0.25

# what a 10% real move in the lira does at 2025 scale (rule slope, pay share of revenue)
put("lira10_pay_m", Y[2025]["personnel"] * (1.1 ** b - 1), 0)
put("lira10_pts", 100 * Y[2025]["personnel"] * (1.1 ** b - 1) / Y[2025]["revenue"], 1)
put("lira10_pct", 100 * (1.1 ** b - 1), 0)

# ------------------------------------------------------------------ five years of financials
def hf(item, per):
    return HF[("Income Statements", item, per)]
fy = [2021, 2022, 2023, 2024, 2025]
rows_t = [
    ("Revenue", [Y[y]["revenue"] for y in fy], hf("Sales Revenue", "9M'26")),
    ("Operating expenses", [Y[y]["total_operating_expenses"] for y in fy], N["9M 2026"]["total_operating_expenses"]),
    ("of which fuel", [Y[y]["fuel"] for y in fy], N["9M 2026"]["fuel"]),
    ("of which pay", [Y[y]["personnel"] for y in fy], N["9M 2026"]["personnel"]),
    ("Net operating profit", [Y[y]["revenue"] - Y[y]["total_operating_expenses"] for y in fy], hf("NET OPERATING PROFIT", "9M'26")),
]
assert hf("Sales Revenue", "9M'26") == N["9M 2026"]["revenue"]
assert N["9M 2026"]["revenue"] - N["9M 2026"]["total_operating_expenses"] == hf("NET OPERATING PROFIT", "9M'26")
NP2021 = 959  # 31_12_2022_eng_usd.pdf, statement of profit or loss, comparative column
np_ = [NP2021] + [hf("PROFIT FOR THE PERIOD", str(y)) for y in fy[1:]]
OCF = {x["period"]: int(x["net_cash_from_operating_activities_usd_m"]) for x in csv.DictReader(open(os.path.join(DATA, "raw_cash_flow.csv")))}
X21 = next(csv.DictReader(open(os.path.join(DATA, "raw_2021_extra.csv"))))
assert int(X21["fy2022"]) == hf("OPERATING PROFIT BEFORE INVESTMENT ACTIVITIES", "2022")
opbi = [int(X21["fy2021"])] + [hf("OPERATING PROFIT BEFORE INVESTMENT ACTIVITIES", str(y)) for y in fy[1:]]
capex = [None] + [hf("NET CAPEX (Purchase of Property and Equipment and Prepayments for the Purchase of Aircraft)", str(y)) for y in fy[1:]]
nd = {y: HF[("Income Statements", "NET DEBT", str(y))] for y in fy[1:]}
def c(x):
    return "n/a" if x is None else f"{int(x):,}".replace("-", "\u2212")
ft = ["| US$ million | 2021 | 2022 | 2023 | 2024 | 2025 |", "|---|---:|---:|---:|---:|---:|"]
for nm, vals, _ in rows_t:
    ft.append(f"| {nm} | " + " | ".join(c(x) for x in vals) + " |")
ft.append("| Net operating margin | " + " | ".join(s(share[y]["margin"]) + "%" for y in fy) + " |")
ft.append("| Operating profit before investment activities | " + " | ".join(c(x) for x in opbi) + " |")
ft.append("| Its margin | " + " | ".join(s(100 * o / Y[y]["revenue"]) + "%" for o, y in zip(opbi, fy)) + " |")
ft.append("| Profit for the year | " + " | ".join(c(x) for x in np_) + " |")
ft.append("| Operating cash flow | " + " | ".join(c(OCF[str(y)]) for y in fy) + " |")
ft.append("| Net capital spending | " + " | ".join(c(x) for x in capex) + " |")
ft.append("| Net debt, year end | n/a | " + " | ".join(c(nd[y]) for y in fy[1:]) + " |")
n9 = ["| US$ million | 9M 2025 | 9M 2026 |", "|---|---:|---:|"]
P9 = ("9M'25", "9M'26")
n9.append("| Revenue | " + " | ".join(c(N[p]["revenue"]) for p in ("9M 2025", "9M 2026")) + " |")
n9.append("| Operating expenses | " + " | ".join(c(N[p]["total_operating_expenses"]) for p in ("9M 2025", "9M 2026")) + " |")
n9.append("| of which fuel | " + " | ".join(c(N[p]["fuel"]) for p in ("9M 2025", "9M 2026")) + " |")
n9.append("| of which pay | " + " | ".join(c(N[p]["personnel"]) for p in ("9M 2025", "9M 2026")) + " |")
n9.append("| Net operating profit | " + " | ".join(c(hf("NET OPERATING PROFIT", q)) for q in P9) + " |")
n9.append("| Net operating margin | " + " | ".join(s(s9[p]["margin"]) + "%" for p in ("9M 2025", "9M 2026")) + " |")
n9.append("| Operating profit before investment activities | " + " | ".join(c(hf("OPERATING PROFIT BEFORE INVESTMENT ACTIVITIES", q)) for q in P9) + " |")
n9.append("| Profit for the period | " + " | ".join(c(hf("PROFIT FOR THE PERIOD", q)) for q in P9) + " |")
n9.append("| Operating cash flow | " + " | ".join(c(OCF[p]) for p in ("9M 2025", "9M 2026")) + " |")
n9.append("| Net debt, period end | " + " | ".join(c(HF[("Income Statements", "NET DEBT", q)]) for q in P9) + " |")
v["table_nine"] = "\n".join(n9)
put("opbi_m_2025", 100 * opbi[-1] / Y[2025]["revenue"], 1)
put("other_op_inc_2025", hf("Other Operating Income", "2025") / 1000, 2)
put("mfr_credits_2025", HF[("Note 22", "Manufacturers' credits", "2025")] / 1000, 2)
put("ocf_2025", OCF["2025"] / 1000, 1); put("capex_net_2025", capex[-1] / 1000, 1)
put("rask_9m25", 100 * N["9M 2025"]["revenue"] / float(ASK[2025]["ask_bn_jan_sep"]) / 1000, 2)
put("rask_9m26", 100 * N["9M 2026"]["revenue"] / float(ASK[2026]["ask_bn_jan_sep"]) / 1000, 2)
put("cask_9m25", 100 * N["9M 2025"]["total_operating_expenses"] / float(ASK[2025]["ask_bn_jan_sep"]) / 1000, 2)
put("cask_9m26", 100 * N["9M 2026"]["total_operating_expenses"] / float(ASK[2026]["ask_bn_jan_sep"]) / 1000, 2)
put("rask_chg", 100 * (r(float(v["rask_9m26"]), 2) / r(float(v["rask_9m25"]), 2) - 1), 0)
put("cask_chg", 100 * (r(float(v["cask_9m26"]), 2) / r(float(v["cask_9m25"]), 2) - 1), 0)
v["table_financials"] = "\n".join(ft)
for y in fy:
    put(f"rev_{y}", Y[y]["revenue"] / 1000, 1)
put("np_2025", hf("PROFIT FOR THE PERIOD", "2025") / 1000, 1)
put("np_2023", hf("PROFIT FOR THE PERIOD", "2023") / 1000, 1)
put("np_9m26", hf("PROFIT FOR THE PERIOD", "9M'26") / 1000, 2)
put("np_9m25", hf("PROFIT FOR THE PERIOD", "9M'25") / 1000, 2)
put("deftax_2023", HF[("Income Statements", "Deferred Tax (Expense)/Income", "2023")] / 1000, 1)
put("inflation_tax_2023", HF[("Note 25", "- income from inflation differences", "2023")] / 1000, 1)
put("nd_9m26", HF[("Income Statements", "NET DEBT", "9M'26")] / 1000, 1)
put("nd_2025", nd[2025] / 1000, 1)
put("nd_ebitda_9m26", HF[("Income Statements", "NET DEBT/EBITDA LTM", "9M'26")], 1)
put("nd_ebitda_2025", HF[("Income Statements", "NET DEBT/EBITDA LTM", "2025")], 1)
inv = sum(HF[("Note 23", k, "2025")] for k in ("Interest income from financial investment", "Income from investment incentives",
                                              "Gain on sale of financial investments", "Gain on sale of fixed assets"))
assert inv == 1389
put("inv_income_2025", inv / 1000, 1)
put("inv_interest_2025", HF[("Note 23", "Interest income from financial investment", "2025")] / 1000, 1)
put("capex_2025", HF[("Income Statements", "GROSS CAPEX (Includes additions to Property, Equipment and Right of Use Assets)", "2025")] / 1000, 1)
put("rev_9m26", N["9M 2026"]["revenue"] / 1000, 1); put("rev_9m25", N["9M 2025"]["revenue"] / 1000, 1)
put("rev_9m_chg", 100 * (N["9M 2026"]["revenue"] / N["9M 2025"]["revenue"] - 1), 1)
put("fuel_9m_chg", 100 * (N["9M 2026"]["fuel"] / N["9M 2025"]["fuel"] - 1), 0)
put("pers_9m_chg", 100 * (N["9M 2026"]["personnel"] / N["9M 2025"]["personnel"] - 1), 0)

# ------------------------------------------------------------------ revenue mix (2025, note 19 of the workbook)
mixsrc = {"Passenger": hf_ if (hf_ := HF[("Note 19", "Total passenger revenue", "2025")]) else 0,
          "Cargo": HF[("Note 19", "Total cargo revenue", "2025")],
          "Technical": HF[("Note 19", "Technical revenue", "2025")],
          "Other": HF[("Note 19", "Other revenue", "2025")]}
assert sum(mixsrc.values()) == Y[2025]["revenue"]
mix = []
for k, val in mixsrc.items():
    put(f"mix_{k.lower()}", 100 * val / Y[2025]["revenue"], 1)
    mix.append({"name": k.lower(), "pct": r(100 * val / Y[2025]["revenue"], 1)})
put("pax_rev_2025", mixsrc["Passenger"] / 1000, 1); put("cargo_rev_2025", mixsrc["Cargo"] / 1000, 1)
regions = ["Europe", "Asia and Far East", "America", "Africa", "Middle East"]
pc_tot = HF[("Note 19", "Total passenger and cargo revenue", "2025")]
reg = {k: HF[("Note 19", "- " + k, "2025")] for k in regions}
reg["Domestic"] = HF[("Note 19", "Domestic flights", "2025")]
assert abs(sum(reg.values()) - pc_tot) < 1e-6
rt = ["| Passenger and cargo revenue, 2025 | US$ million | Share |", "|---|---:|---:|"]
for k, val in sorted(reg.items(), key=lambda kv: -kv[1]):
    rt.append(f"| {k} | {int(val):,} | {s(100 * val / pc_tot)}% |")
rt.append(f"| Total | {int(pc_tot):,} | 100.0% |")
v["table_regions"] = "\n".join(rt)
put("intl_share", 100 * (pc_tot - reg["Domestic"]) / pc_tot, 0)
put("dom_share", 100 * reg["Domestic"] / pc_tot, 1)
write_csv("chart_mix_2025.csv", ["segment", "revenue_usd_m", "share_pct"],
          [[k, int(val), r(100 * val / Y[2025]["revenue"], 2)] for k, val in mixsrc.items()])
write_csv("table_regions_2025.csv", ["region", "passenger_and_cargo_revenue_usd_m", "share_pct"],
          [[k, int(val), r(100 * val / pc_tot, 2)] for k, val in sorted(reg.items(), key=lambda kv: -kv[1])])

# ------------------------------------------------------------------ peers (company's own compilation)
pr = []
for p in PEERS:
    a0, a1 = float(p["exfuel_cask_2019_usc"]), float(p["exfuel_cask_ltm_usc"])
    pr.append([p["airline"], a0, a1, r(100 * (a1 / a0 - 1), 1)])
write_csv("chart_peers.csv", ["airline", "exfuel_cask_2019_us_cents", "exfuel_cask_ltm_us_cents", "change_pct"], pr)
thy = next(x for x in pr if x[0] == "Turkish Airlines")
put("thy_cask19", thy[1], 1); put("thy_casklt", thy[2], 1); put("thy_cask_chg", thy[3], 0)
others = [x for x in pr if x[0] != "Turkish Airlines"]
put("peer_chg_min", min(x[3] for x in others), 0); put("peer_chg_max", max(x[3] for x in others), 0)
assert thy[2] == min(x[2] for x in pr)
p0 = next(p for p in PEERS if p["airline"] == "Turkish Airlines")
v["thy_ask_chg"] = p0["ask_change_pct"]; v["thy_staff_chg"] = p0["personnel_change_pct"]

# ------------------------------------------------------------------ market value and card
close, shares, usd = float(MV["close_try"]), int(MV["shares"]), float(MV["try_per_usd_cbrt_buying"])
mcap_try = close * shares
put("mcap_trybn", mcap_try / 1e9, 0); put("mcap_usdbn", mcap_try / usd / 1e9, 1)
v["mcap_date"] = "18 Dec 2026"; put("close", close, 2); put("usdtry", usd, 2)
put("rev_chg_25", 100 * (Y[2025]["revenue"] / Y[2024]["revenue"] - 1), 1, True)
put("np_chg_25", 100 * (hf("PROFIT FOR THE PERIOD", "2025") / hf("PROFIT FOR THE PERIOD", "2024") - 1), 0, True)
put("marg_chg_25", r(share[2025]["margin"]) - r(share[2024]["margin"]), 1, True)
put("pers_chg_25", r(share[2025]["personnel"]) - r(share[2024]["personnel"]), 1, True)

for x in csv.DictReader(open(os.path.join(DATA, "facts_investor_presentation.csv"))):
    v["fact_" + x["item"]] = f"{int(x['value']):,}"
put("pax_2025", HF[("Income Statements", "Passengers Carried (million)", "2025")], 1)
put("pay_fall_2020", 100 * (pay[2020] / pay[2019] - 1), 0)
put("emp_chg_2223", 100 * (Y[2023]["avg_employees"] / Y[2022]["avg_employees"] - 1), 0)
put("ask_chg_2223", 100 * (ask_y := float(ASK[2023]["ask_bn_months_available"])) / float(ASK[2022]["ask_bn_months_available"]) - 100, 0)
# for 2026: the rule with the real rate of the first nine months, as a guide only
put("guide26_pay", pay[2025] * math.exp((a + b * d9r) / 100), 1)
# what a no-link rival predicts (mean change of the fitted years) and the real move needed to separate it from the rule

# 2016 was an operating loss year
assert share[2016]["margin"] < 0
put("opex_2025", Y[2025]["total_operating_expenses"] / 1000, 1)
put("pers_of_opex", 100 * Y[2025]["personnel"] / Y[2025]["total_operating_expenses"], 0)
PX = {x["item"]: int(x["passengers_2025"]) for x in csv.DictReader(open(os.path.join(DATA, "raw_passengers_2025.csv")))}
put("transfer_share", 100 * PX["Int-to-Int Transfer Passengers Carried, total"] / PX["Passengers Carried, total"], 0)
put("transfer_m", PX["Int-to-Int Transfer Passengers Carried, total"] / 1e6, 1)
for x in csv.DictReader(open(os.path.join(DATA, "facts_earnings_call.csv"))):
    v["call_" + x["item"]] = x["value"]
# words: the real rate fell 7% or more in 2014, 2015, 2017, 2018 (pay fell) and by less than 5% in 2013, 2016, 2019 (pay rose)
big = [y for y in pre_years if ch[y][1] <= -7]; small = [y for y in pre_years if ch[y][1] > -5]
assert big == [2014, 2015, 2017, 2018] and small == [2013, 2016, 2019]
assert all(ch[y][0] < 0 for y in big) and all(ch[y][0] > 0 for y in small)
assert set(big) | set(small) == set(pre_years)
assert r(lg(R[2025], R[2022])) / r(lg(pay[2025], pay[2022])) > 0.5  # "about half of it from the lira"
assert 1.9 < r(share[2025]["personnel"]) / r(share[2022]["personnel"]) < 2.05  # "double its 2022 share"
assert all(Y[y]["revenue"] > Y[y - 1]["revenue"] for y in range(2022, 2026))
assert share[2023]["margin"] > max(premarg) and share[2025]["margin"] <= max(premarg)
put("lira_share_pcask", 100 * lg(R[2025], R[2022]) / lg(pc[2025], pc[2022]), 0)
# ------------------------------------------------------------------ sparkline
write_csv("chart_spark.csv", ["year", "pay_pct_of_revenue"], [[y, r(share[y]["personnel"], 2)] for y in YEARS])

# ------------------------------------------------------------------ outputs
with open(os.path.join(PIECE, "values.json"), "w", encoding="utf-8") as f:
    json.dump(v, f, indent=1, ensure_ascii=False)
company = {
    "sector": "Airline, Türkiye",
    "stats": [
        {"label": "Revenue", "value": f"${v['rev_2025']}bn", "note": f"{v['rev_chg_25']}% y/y, FY2025"},
        {"label": "Net income", "value": f"${v['np_2025']}bn", "note": f"{v['np_chg_25']}% y/y, FY2025"},
        {"label": "Op. margin", "value": f"{v['margin_2025']}%", "note": f"{v['marg_chg_25']} pts y/y, FY2025"},
        {"label": "Market value", "value": f"${v['mcap_usdbn']}bn", "note": f"at {v['mcap_date']}"},
    ],
    "revenue": {"labels": ["FY21", "FY25"], "values": [r(Y[y]["revenue"] / 1000, 1) for y in fy],
                "range": f"${v['rev_2021']}bn to ${v['rev_2025']}bn"},
    "mix": mix,
}
with open(os.path.join(PIECE, "company.json"), "w", encoding="utf-8") as f:
    json.dump(company, f, indent=1, ensure_ascii=False)
print(len(v), "values")
for k in ("rule_a", "rule_b", "rule_se", "rule_sd", "rule_corr", "all_b", "all_corr", "pre_b", "pre_a", "loo_bmin", "loo_bmax", "loo_maxmiss",
          "loo_maxmiss_year", "d9_pay", "d9_rer", "d9_pred", "d9_miss", "band", "pcask_2019", "pcask_2022", "pcask_2025", "pcask_ratio",
          "d_pcask", "d_staffask", "d_payhead", "lira10_pay_m", "lira10_pts", "mcap_usdbn", "realpay_2022_vs_2019", "thy_cask_chg",
          "peer_chg_min", "peer_chg_max", "marg_pre_min", "marg_pre_max", "pers_pre_min", "pers_pre_max", "cpi_tr_9m", "fx_9m"):
    print(k, v[k])
print(v["table_decomp"]); print(v["table_rule"]); print(v["table_financials"]); print(v["table_regions"])

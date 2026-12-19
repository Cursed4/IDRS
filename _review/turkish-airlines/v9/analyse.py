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
# latest statements rule (as for operating cash flow): a headcount restated in the next year's statements replaces the first figure
RESTATED_EMP = {}
for y in Y:
    q = Y[y].get("restated_avg_employees_next_report")
    if isinstance(q, int) and q != Y[y]["avg_employees"]:
        RESTATED_EMP[y] = (Y[y]["avg_employees"], q); Y[y]["avg_employees"] = q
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
put("d_pcask", lg(pc[2025], pc[2022]), 1, True); put("d_pcask_abs", lg(pc[2025], pc[2022]), 1)
put("d_payhead", lg(pay[2025], pay[2022]), 1, True)
put("d_staffask", lg(spa(2025), spa(2022)), 1, True)
assert v["d_payhead"] == v["dc_c_tot"]  # the same quantity as the decomposition table's
for y in (2022, 2025):
    v[f"payd_{y}"] = f"{round(pay[y] * 1000):,}"; v[f"empn_{y}"] = f"{Y[y]['avg_employees']:,}"
# figures as displayed: whole dollars, whole employees, seat-km to 0.1bn
assert r(lg(round(pay[2025] * 1000), round(pay[2022] * 1000))) == r(lg(pay[2025], pay[2022]))
assert r(lg(Y[2025]["avg_employees"] / r(ask[2025]), Y[2022]["avg_employees"] / r(ask[2022]))) == r(lg(spa(2025), spa(2022)))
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
for k, nm in (("personnel", "Pay"), ("fuel", "Fuel"), ("other", "Other costs"), ("margin", "Net operating margin")):
    st_.append(f"| {nm} | " + " | ".join(s(d[k]) for d in (share[2022], share[2025], s9["9M 2025"], s9["9M 2026"])) + " |")
v["table_shares"] = "\n".join(st_)
write_csv("chart_bridge.csv", ["item", "short", "y2022_to_2025_pts", "m9_2025_to_2026_pts"],
          [["Pay", "Pay", r(b1["personnel"], 2), r(b2["personnel"], 2)], ["Fuel", "Fuel", r(b1["fuel"], 2), r(b2["fuel"], 2)],
           ["Other costs", "Other", r(b1["other"], 2), r(b2["other"], 2)],
           ["Net operating margin", "Margin", r(b1["margin"], 2), r(b2["margin"], 2)]])
for k, val in b1.items():
    put(f"br1_{k}", val, 1, True)
put("br1_fuel_abs", -b1["fuel"], 1)
for k, val in b2.items():
    put(f"br2_{k}", val, 1, True)
for p, tag in (("9M 2025", "9m25"), ("9M 2026", "9m26")):
    for k, val in s9[p].items():
        put(f"{k}_{tag}", val, 1)
# the bridge's parts add to the margin change (cost shares up = margin down)
for bb in (b1, b2):
    assert abs(bb["personnel"] + bb["fuel"] + bb["other"] + bb["margin"]) < 0.25

# what a 10% real move in the lira does at 2025 scale (rule slope, pay share of revenue)
# within the year real lira pay does not move with the real rate, so dollar pay moves one for one
put("lira10_pay_m", Y[2025]["personnel"] * 0.1, 0)
put("lira10_pts", 100 * Y[2025]["personnel"] * 0.1 / Y[2025]["revenue"], 1)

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
    return "n/a" if x is None else f"{int(round(x)):,}".replace("-", "\u2212")
ft = ["| US$ million | 2021 | 2022 | 2023 | 2024 | 2025 |", "|---|---:|---:|---:|---:|---:|"]
for nm, vals, _ in rows_t:
    ft.append(f"| {nm} | " + " | ".join(c(x) for x in vals) + " |")
ft.append("| Net operating margin | " + " | ".join(s(share[y]["margin"]) + "%" for y in fy) + " |")
ft.append("| Operating profit before investment activities | " + " | ".join(c(x) for x in opbi) + " |")
ebr = [None] + [HF[("Income Statements", "EBITDAR (EBITDA + Aircraft Rent Adjustment)", str(y))] for y in fy[1:]]
ft.append("| EBITDAR (company's measure) | " + " | ".join(c(x) for x in ebr) + " |")
ft.append("| EBITDAR margin | n/a | " + " | ".join(s(100 * x / Y[y]["revenue"]) + "%" for x, y in zip(ebr[1:], fy[1:])) + " |")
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
n9.append("| EBITDAR (company's measure) | " + " | ".join(c(HF[("Income Statements", "EBITDAR (EBITDA + Aircraft Rent Adjustment)", q)]) for q in P9) + " |")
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
write_csv("chart_peers.csv", ["airline", "label", "exfuel_cask_2019_us_cents", "exfuel_cask_ltm_us_cents", "change_pct"],
          [[x[0], f"{x[0]} ({s(x[3], 0, True)}%)", x[1], x[2], x[3]] for x in pr])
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

FACT = {}
for x in csv.DictReader(open(os.path.join(DATA, "facts_investor_presentation.csv"))):
    FACT[x["item"]] = float(x["value"])
    v["fact_" + x["item"]] = x["value"] if "." in x["value"] else s(int(x["value"]), 0)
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

# ------------------------------------------------------------------ v3: the lagged response and the ratchet
def olsm(X, yv):
    """Least squares with a constant column already in X; returns coefficients, standard errors, residual sd, (X'X)^-1."""
    n, k = len(yv), len(X[0])
    A = [[sum(X[i][a_] * X[i][b_] for i in range(n)) for b_ in range(k)] + [1.0 if a_ == j else 0.0 for j in range(k)] for a_ in range(k)]
    for c_ in range(k):
        pv = A[c_][c_]; A[c_] = [q / pv for q in A[c_]]
        for r_ in range(k):
            if r_ != c_:
                f_ = A[r_][c_]; A[r_] = [q - f_ * z for q, z in zip(A[r_], A[c_])]
    inv = [row[k:] for row in A]
    Xty = [sum(X[i][a_] * yv[i] for i in range(n)) for a_ in range(k)]
    bb = [sum(inv[a_][j] * Xty[j] for j in range(k)) for a_ in range(k)]
    res_ = [yv[i] - sum(X[i][a_] * bb[a_] for a_ in range(k)) for i in range(n)]
    s_ = math.sqrt(sum(e * e for e in res_) / (n - k))
    return bb, [s_ * math.sqrt(inv[a_][a_]) for a_ in range(k)], s_, inv

R11 = rer(2011)
assert len(common(2011)) == 12
dR = {y: lg(R[y], R[y - 1] if y > 2012 else R11) for y in YEARS}  # 2012 uses 2011
PRE = list(range(2013, 2020))
xs, ys_ = [dR[y - 1] for y in PRE], [dreal[y] for y in PRE]
(la7, lb7), (lse7a, lse7), lsd7, inv7 = olsm([[1, q] for q in xs], ys_)
put("p_a", la7, 2, True); put("p_b", lb7, 2); put("p_se", lse7, 2); put("p_sd", lsd7, 1); v["n_pre"] = str(len(PRE))
put("p_b_pos", -lb7, 2); put("p_share", -100 * lb7, 0)
assert all(q < 0 for q in xs)  # every pre-2020 lag is a real fall of the lira
put("dR_2012", dR[2012], 1, True)
# the same years, same-year and previous-year changes together
(c0, c1, c2), (e0, e1, e2), _, _ = olsm([[1, dR[y], dR[y - 1]] for y in PRE], ys_)
put("p2_same", c1, 2); put("p2_same_se", e1, 2); put("p2_lag", c2, 2); put("p2_lag_se", e2, 2)
# same-year only, 2013-2019
(c0s, c1s), (_, e1s), _, _ = olsm([[1, dR[y]] for y in PRE], ys_)
put("p_same_b", c1s, 2); put("p_same_se", e1s, 2)
# no-link rival on the same years: a constant
put("pre_mean", st.mean(ys_), 1, True); put("pre_sd", st.stdev(ys_), 1)
# conversion at the harmonic mean of monthly rates (a lira flow converted month by month)
def rer_h(y, months=range(1, 13)):
    ms = common(y, months)
    eh = 1 / st.mean(1 / float(M[f"{y}-{m:02d}"]["try_per_usd_avg"]) for m in ms)
    return (mavg("cpi_turkey", y, ms)[0] / mavg("cpi_us", y, ms)[0]) / eh
Rh = {y: rer_h(y) for y in [2011] + YEARS}
realh = {y: pay[y] / (Rh[y] * PUS[y]) for y in YEARS}
(_, lbh), (_, lseh), _, _ = olsm([[1, lg(Rh[y - 1], Rh[y - 2])] for y in PRE], [lg(realh[y], realh[y - 1]) for y in PRE])
put("h_b", lbh, 2); put("h_se", lseh, 2)
# leave-one-out range of the lag slope
loo7 = []
for y in PRE:
    o = [q for q in PRE if q != y]
    (_, bq), _, _, _ = olsm([[1, dR[q - 1]] for q in o], [dreal[q] for q in o])
    loo7.append(bq)
put("p_loo_min", min(loo7), 2); put("p_loo_max", max(loo7), 2)
# the ten non-pandemic years, for comparison (2023 uses the 2022 change)
(_, lb10), (_, lse10), _, _ = olsm([[1, dR[y - 1]] for y in fit_years], [dreal[y] for y in fit_years])
put("ten_b", lb10, 2); put("ten_se", lse10, 2)

# predictions from the pre-2020 pattern, out of sample
def pred7d(x):
    """the pattern as a reader redoes it from the printed constant, slope and lag"""
    return r(la7, 2) + r(lb7, 2) * r(x, 1)


def pred7(x):
    return la7 + lb7 * x
d9R25 = lg(rer(2025, range(1, 10)), rer(2024, range(1, 10)))
OUTS = [(2020, dR[2019], dreal[2020]), (2021, dR[2020], dreal[2021]), (2022, dR[2021], dreal[2022]), (2023, dR[2022], dreal[2023]),
        (2024, dR[2023], dreal[2024]), (2025, dR[2024], dreal[2025]), ("9M 2026", dR[2025], d9real)]
T5 = 2.571  # Student t, 5 degrees of freedom, two-sided 95%
xbar7 = st.mean(xs); sxx7 = sum((q - xbar7) ** 2 for q in xs)
tab = ["| Year | Lira's real change the year before | Real lira pay: pre-2020 pattern | Real lira pay: outturn | Outturn less pattern |", "|---|---:|---:|---:|---:|"]
rows_o = []
for y, x, act in OUTS:
    pr_ = pred7d(x)
    lab = f"{y}*" if y in PAND else str(y)
    tab.append(f"| {lab} | {s(x, 1, True)} | {s(pr_, 1, True)} | {s(act, 1, True)} | {s(r(act) - r(pr_), 1, True)} |")
    rows_o.append([y, r(x, 3), r(pr_, 3), r(act, 3)])
    key = str(y).replace("9M ", "m")
    put(f"o_x_{key}", x, 1, True); put(f"o_p_{key}", pr_, 1, True); put(f"o_a_{key}", act, 1, True)
    put(f"o_m_{key}", r(act) - r(pr_), 1, True)
v["table_out"] = "\n".join(tab)
write_csv("table_out_of_sample.csv", ["year", "lira_real_change_previous_year_logpts", "pre2020_pattern_logpts", "real_lira_pay_change_logpts"], rows_o)
put("d9R25", d9R25, 1, True)
put("o_p_m2026_9m", pred7d(d9R25), 1, True)
# after the lira's real rises (2024, 2025, 9M 2026): totals from the rounded values shown
AFTER = ["2024", "2025", "m2026"]
put("rise_sum", sum(float(v[f"o_x_{k}"].replace("\u2212", "-")) for k in AFTER), 1)
put("act_sum", sum(float(v[f"o_a_{k}"].replace("\u2212", "-")) for k in AFTER), 1, True)
put("pred_sum", sum(float(v[f"o_p_{k}"].replace("\u2212", "-")) for k in AFTER), 1, True)
put("gap_sum", r(float(v["act_sum"].replace("\u2212", "-"))) - r(float(v["pred_sum"].replace("\u2212", "-"))), 1, True)
assert all(float(v[f"o_x_{k}"].replace("\u2212", "-")) > 0 for k in AFTER)
assert all(float(v[f"o_m_{k}"].replace("\u2212", "-")) > 0 for k in AFTER)  # each outturn above the pattern
# pandemic years and 2023 against the pattern
put("pand_pred", sum(r(pred7d(dR[y - 1])) for y in PAND), 1, True)
put("pand_act", sum(r(dreal[y]) for y in PAND), 1, True)
# 95% prediction interval of the pattern for 2026's lag (an extrapolation: every fitted lag was a fall)
x0 = dR[2025]
half7 = T5 * lsd7 * math.sqrt(1 + 1 / len(PRE) + (x0 - xbar7) ** 2 / sxx7)
put("pi7_lo", pred7(x0) - half7, 1, True); put("pi7_hi", pred7(x0) + half7, 1, True)
put("xs_min", min(xs), 1, True); put("xs_max", max(xs), 1, True)

# the test for 2027: the pattern applied to the 2026 real rise (provisional: the first nine months)
put("t27_x", d9r, 1, True)
put("t27_sym", pred7(r(d9r)), 1, True)
put("t27_line", la7 + lb7 * r(d9r) / 2, 1, True)
put("t27_halfsd", (pred7(r(d9r)) - la7) / 2 / lsd7, 1)
assert la7 + lb7 * r(d9r) / 2 < la7  # the fail line sits below the floor
put("t27_line_abs", -(la7 + lb7 * r(d9r) / 2), 1)
put("t26_line_abs", -(la7 + lb7 * r(dR[2025]) / 2), 1)
put("act_sum_abs", float(v["act_sum"].replace("+", "")), 1)
# the company's programme: $300m against the 2025 pay bill
put("prog_pct", 100 * 300 / Y[2025]["personnel"], 1)
put("prog_lp", -100 * math.log(1 - 300 / Y[2025]["personnel"]), 1)

# rival: pay indexed to last year's Turkish inflation (real pay gains when inflation falls), fitted on the same years
def pi_tr(y, months=range(1, 13)):
    return lg(mavg("cpi_turkey", y, months)[0], mavg("cpi_turkey", y - 1, months)[0])
xi = [pi_tr(y - 1) - pi_tr(y) for y in PRE]
(ia, ib), (_, ise), isd, _ = olsm([[1, q] for q in xi], ys_)
put("i_b", ib, 2); put("i_se", ise, 2); put("i_sd", isd, 1)
put("i_x_2025", pi_tr(2024) - pi_tr(2025), 1, True); put("i_p_2025", ia + ib * (pi_tr(2024) - pi_tr(2025)), 1, True)
put("pi_2024", pi_tr(2024), 1); put("pi_2025", pi_tr(2025), 1)
put("corr_lag_infl", st.correlation(xs, xi), 2)
assert ia + ib * (pi_tr(2024) - pi_tr(2025)) > 0 > dreal[2025]
# no mean reversion in real pay itself before 2020
(_, arb), (_, arse), _, _ = olsm([[1, dreal[y - 1]] for y in range(2014, 2020)], [dreal[y] for y in range(2014, 2020)])
put("ar_b", arb, 2); put("ar_se", arse, 2)

# lead chart: previous year's real change of the lira against this year's change in real lira pay
lead = [[str(y), r(dR[y - 1], 3), r(dreal[y], 3)] for y in PRE] + [[str(y), r(dR[y - 1], 3), r(dreal[y], 3)] for y in (2023, 2024, 2025)] + \
       [["9M 2026", r(dR[2025], 3), r(d9real, 3)]]
put("n_fall_up", sum(1 for y in PRE if dreal[y] > 0), 0)
# "rose most after the steepest real falls": the three largest real-pay rises of 2013-19 follow the three largest lagged falls
assert set(sorted(PRE, key=lambda y: -dreal[y])[:3]) == set(sorted(PRE, key=lambda y: dR[y - 1])[:3]) == {2016, 2018, 2019}

# lira treasury: 10% lira appreciation on monetary items at 31 December 2025 (one-off revaluation)
FXS = {x["item"]: x for x in csv.DictReader(open(os.path.join(DATA, "raw_fx_sensitivity_2025.csv")))}
v["tl_sens"] = f"{int(FXS['TL net effect (1+2)']['profit_before_tax_if_currency_up_10pct_usd_m']):,}"
assert v["tl_sens"] == "548"
# cash: 2024 operating cash flow as first reported
OCF1 = next(csv.DictReader(open(os.path.join(DATA, "raw_cash_flow_first_reported.csv"))))
v["ocf24_first"] = f"{int(OCF1['net_cash_from_operating_activities_usd_m']):,}"; v["ocf24_latest"] = f"{OCF['2024']:,}"
assert HF[("Income Statements", "FCFF (Free Cash Flow to Firm: Cash Flow from Operations - Net CAPEX)", "2024")] == int(OCF1["net_cash_from_operating_activities_usd_m"]) - capex[3]
put("nd_2024", nd[2024] / 1000, 1)
put("gcapex_2025", HF[("Income Statements", "GROSS CAPEX (Includes additions to Property, Equipment and Right of Use Assets)", "2025")] / 1000, 2)
put("fcff_2025", HF[("Income Statements", "FCFF (Free Cash Flow to Firm: Cash Flow from Operations - Net CAPEX)", "2025")] / 1000, 1)
put("ebitdar_2025", HF[("Income Statements", "EBITDAR (EBITDA + Aircraft Rent Adjustment)", "2025")] / 1000, 1)
for q, tag in (("9M'25", "9m25"), ("9M'26", "9m26"), ("2025", "2025"), ("2022", "2022")):
    put(f"ebitdar_m_{tag}", 100 * HF[("Income Statements", "EBITDAR (EBITDA + Aircraft Rent Adjustment)", q)] / hf("Sales Revenue", q), 1)


# ------------------------------------------------------------------ v4: same-year link with its interval; pay share split; rivals to the lag
T8 = 2.306  # Student t, 8 degrees of freedom, two-sided 95%
put("real_ci_lo", rb - T8 * rse, 2); put("real_ci_hi", rb + T8 * rse, 2)
put("dollar_link_max", -(rb - T8 * rse), 2)
put("dollar_link_max_pct", -100 * (rb - T8 * rse), 0)
# pay as a share of revenue = (dollar pay per head) x (staff per seat-km) / (revenue per seat-km); dollar pay per head = real rate x US prices x real lira pay
def share_split(y0, y1):
    rv = lambda y: Y[y]["revenue"] / ask_all[y]
    parts = [lg(R[y1], R[y0]), lg(PUS[y1], PUS[y0]), lg(real[y1], real[y0]),
             lg(Y[y1]["avg_employees"] / ask_all[y1], Y[y0]["avg_employees"] / ask_all[y0]), -lg(rv(y1), rv(y0))]
    tot = lg(share[y1]["personnel"], share[y0]["personnel"])
    assert abs(sum(parts) - tot) < 1e-9
    return parts, tot
ask_all = {y: float(ASK[y]["ask_bn_months_available"]) for y in (2019, 2022, 2025)}
sp1, st1 = share_split(2019, 2022); sp2, st2 = share_split(2022, 2025)
# with revenue also in real (US-price) terms, US prices cancel: four parts
def share_split4(y0, y1):
    rrv = lambda y: Y[y]["revenue"] / ask_all[y] / PUS[y]
    parts = [lg(R[y1], R[y0]), lg(real[y1], real[y0]),
             lg(Y[y1]["avg_employees"] / ask_all[y1], Y[y0]["avg_employees"] / ask_all[y0]), -lg(rrv(y1), rrv(y0))]
    assert abs(sum(parts) - lg(share[y1]["personnel"], share[y0]["personnel"])) < 1e-9
    return parts
ask_all.update({y: float(ASK[y]["ask_bn_months_available"]) for y in (2019, 2023, 2024)})
q1, q2 = share_split4(2019, 2022), share_split4(2022, 2025)
names4 = ["The lira's real rate against the dollar", "Real lira pay per employee", "Staff per seat-kilometre", "Real revenue per seat-kilometre (sign reversed)"]
short4 = ["Lira, real", "Real lira pay", "Staff per seat-km", "Real revenue per seat-km"]
q19 = share_split4(2019, 2025)
t4 = ["| Log points | 2019 to 2022 | 2022 to 2025 | 2019 to 2025 |", "|---|---:|---:|---:|"]
for i, nm in enumerate(names4):
    t4.append(f"| {nm} | {s(q1[i], 1, True)} | {s(q2[i], 1, True)} | {s(q19[i], 1, True)} |")
t4.append(f"| **Pay as a share of revenue** | **{s(sum(q1), 1, True)}** | **{s(sum(q2), 1, True)}** | **{s(sum(q19), 1, True)}** |")
v["table_split"] = "\n".join(t4)
for i, k in enumerate(("fx", "real", "staff", "rrev")):
    put(f"q_{k}", q2[i], 1, True); put(f"q1_{k}", q1[i], 1, True)
put("q_rrev_share", 100 * r(q2[3]) / r(sum(q2)), 0)
put("q_tot", sum(q2), 1, True); put("q1_tot", sum(q1), 1, True)
put("p_10", r(la7, 2) + r(lb7, 2) * -10, 1, True)
put("q_fx_share", 100 * r(q2[0]) / r(sum(q2)), 0); put("q_staff_share", 100 * r(q2[2]) / r(sum(q2)), 0); put("q_real_share", 100 * r(q2[1]) / r(sum(q2)), 0)
# staff per billion seat-km by year (the THY Destek transfer was in March 2023)
spk = {y: Y[y]["avg_employees"] / ask_all[y] for y in (2022, 2023, 2024, 2025)}
for y in spk:
    put(f"spk_{y}", spk[y], 0)
put("spk_23", lg(spk[2023], spk[2022]), 1, True); put("spk_2425", lg(spk[2025], spk[2023]), 1, True)
put("spk_23_n", lg(spk[2023], spk[2022]), 1)
put("emp_lp_23", lg(Y[2023]["avg_employees"], Y[2022]["avg_employees"]), 1); put("ask_lp_23", lg(ask_all[2023], ask_all[2022]), 1)
assert r(r(lg(Y[2023]["avg_employees"], Y[2022]["avg_employees"])) - r(lg(ask_all[2023], ask_all[2022]))) == r(lg(spk[2023], spk[2022]))
# 9M 2026: pay's share of revenue barely moved
put("pshare_9m25", s9["9M 2025"]["personnel"], 1); put("pshare_9m26", s9["9M 2026"]["personnel"], 1)
put("rpk_9m_lp", lg(N["9M 2026"]["revenue"] / float(ASK[2026]["ask_bn_jan_sep"]), N["9M 2025"]["revenue"] / float(ASK[2025]["ask_bn_jan_sep"])), 1, True)
spk9 = lambda p_, y: N[p_]["avg_employees"] / float(ASK[y]["ask_bn_jan_sep"])
put("spk_9m_lp", lg(spk9("9M 2026", 2026), spk9("9M 2025", 2025)), 1, True)
assert abs(lg(s9["9M 2026"]["personnel"], s9["9M 2025"]["personnel"]) - (d9p + lg(spk9("9M 2026", 2026), spk9("9M 2025", 2025)) - lg(N["9M 2026"]["revenue"] / float(ASK[2026]["ask_bn_jan_sep"]), N["9M 2025"]["revenue"] / float(ASK[2025]["ask_bn_jan_sep"])))) < 1e-9
# the ten-year fit with same-year and lagged changes together
(_, j1, j2), (_, je1, je2), _, _ = olsm([[1, dR[y], dR[y - 1]] for y in fit_years], [dreal[y] for y in fit_years])
put("j_same", j1, 2); put("j_same_se", je1, 2); put("j_lag", j2, 2); put("j_lag_se", je2, 2)
put("j_keep_pct", 100 * (1 + r(j2, 2)), 0)
# rival: lira pay reset each January by last year's rise in lira per dollar (dollar pay at last year's rate); real change = dE(t-1) - inflation(t)
def dE(y, months=range(1, 13)):
    return lg(mavg("try_per_usd_avg", y, months)[0], mavg("try_per_usd_avg", y - 1, months)[0])
def dE_c(y):  # lira per dollar over the months common to all three series, as everywhere on the page
    return lg(mavg("try_per_usd_avg", y, common(y))[0], mavg("try_per_usd_avg", y - 1, common(y - 1))[0])
def pi_c(y):
    return lg(mavg("cpi_turkey", y, common(y))[0], mavg("cpi_turkey", y - 1, common(y - 1))[0])
lagd = {y: dE_c(y - 1) - pi_c(y) for y in fit_years}
lagd["9M 2026"] = dE_c(2025) - pi_tr(2026, range(1, 10))
for k in (2016, 2019, 2023, 2024, "9M 2026"):
    put(f"ld_{str(k).replace('9M ', 'm')}", lagd[k], 1, True)
put("ld_rmse", math.sqrt(st.mean((dreal[y] - lagd[y]) ** 2 for y in fit_years)), 1)
put("nr_rmse", math.sqrt(st.mean((dreal[y] - rmean) ** 2 for y in fit_years)), 1)
assert float(v["ld_rmse"]) > 2 * float(v["nr_rmse"])
# 2019 to 2025 in one step: the base-year check
q3 = share_split4(2019, 2025)
for i, k in enumerate(("fx", "real", "staff", "rrev")):
    put(f"q3_{k}", q3[i], 1, True)
put("q3_tot", sum(q3), 1, True); put("q3_fx_abs", -q3[0], 1)
put("undo_pct", 100 * r(lg(R[2025], R[2022])) / -r(lg(R[2022], R[2019])), 0)
# lag chart: the pattern against the outturn after 2022
write_csv("chart_lag.csv", ["period", "pre2020_pattern_logpts", "real_lira_pay_change_logpts"],
          [[str(y) if y != "9M 2026" else "9M 2026", r(pred7d(x), 3), r(act, 3)] for y, x, act in OUTS if y not in PAND])
names_sp = ["The lira's real rate against the dollar", "US prices", "Real lira pay per employee", "Staff per seat-kilometre", "Revenue per seat-kilometre (a fall raises the share)"]
short_sp = ["Lira, real", "US prices", "Real lira pay", "Staff per seat-km", "Revenue per seat-km"]
tsp = ["| Log points | 2019 to 2022 | 2022 to 2025 |", "|---|---:|---:|"]
for i, nm in enumerate(names_sp):
    tsp.append(f"| {nm} | {s(sp1[i], 1, True)} | {s(sp2[i], 1, True)} |")
tsp.append(f"| **Pay as a share of revenue** | **{s(st1, 1, True)}** | **{s(st2, 1, True)}** |")
v["table_split5"] = "\n".join(tsp)
names4c = ["The lira's real rate against the dollar", "Real lira pay per employee", "Staff per seat-kilometre", "Real revenue per seat-kilometre (sign reversed)", "Pay as a share of revenue"]
short4c = ["Lira, real", "Real lira pay", "Staff per seat-km", "Real revenue (reversed)", "Pay's share"]
write_csv("chart_lead.csv", ["part", "short", "logpts_2019_to_2022", "logpts_2022_to_2025"],
          [[nm, sh, r(a_, 3), r(b_, 3)] for nm, sh, a_, b_ in zip(names4c, short4c, q1 + [sum(q1)], q2 + [sum(q2)])])
for i, k in enumerate(("fx", "us", "real", "staff", "rev")):
    put(f"sp_{k}", sp2[i], 1, True); put(f"sp1_{k}", sp1[i], 1, True)
put("sp_tot", st2, 1, True); put("sp1_tot", st1, 1, True)
put("sp_fx_share", 100 * r(sp2[0]) / r(st2), 0); put("sp_staff_share", 100 * r(sp2[3]) / r(st2), 0)
put("sp_real_share", 100 * r(sp2[2]) / r(st2), 0)
assert sorted(range(5), key=lambda i: -sp2[i])[:2] == [0, 3]  # the lira and staffing are the two largest parts
put("pers_2019", share[2019]["personnel"], 1)
# the lag: control for pay indexed in January to last December's inflation
def pidd(y):
    return lg(float(M[f"{y}-12"]["cpi_turkey"]), float(M[f"{y - 1}-12"]["cpi_turkey"]))
def pi_cm(y):  # yearly-average Turkish inflation over the months common to all three series, as everywhere on the page
    return lg(mavg("cpi_turkey", y, common(y))[0], mavg("cpi_turkey", y - 1, common(y - 1))[0])
idx = {y: pidd(y - 1) - pi_cm(y) for y in range(2013, 2026)}
(_, ci1, ci2), (_, cie1, cie2), _, _ = olsm([[1, idx[y], dR[y - 1]] for y in PRE], ys_)
put("ix_idx", ci1, 2); put("ix_idx_se", cie1, 2); put("ix_lag", ci2, 2); put("ix_lag_se", cie2, 2)
(_, io1), (_, ioe1), _, _ = olsm([[1, idx[y]] for y in PRE], ys_)
put("ix_only", io1, 2); put("ix_only_se", ioe1, 2)
put("ix_sum_after", sum(r(idx[y]) for y in (2024, 2025)), 1, True)
# profit-sharing: real lira pay on last year's net operating margin, 2013-19
(pa_, pb_), (_, pbe_), _, _ = olsm([[1, share[y - 1]["margin"]] for y in PRE], ys_)
put("ps_b", pb_, 2); put("ps_se", pbe_, 2)
ps_pred = [pa_ + pb_ * share[2023]["margin"], pa_ + pb_ * share[2024]["margin"], pa_ + pb_ * share[2025]["margin"]]
put("ps_sum", sum(ps_pred), 1, True)  # unrounded sum
# separate slopes after lagged falls and lagged rises, ten non-pandemic years
(_, fb, rb2), (_, fbe, rbe), _, _ = olsm([[1, min(dR[y - 1], 0), max(dR[y - 1], 0)] for y in fit_years], [dreal[y] for y in fit_years])
put("split_fall", fb, 2); put("split_fall_se", fbe, 2); put("split_rise", rb2, 2); put("split_rise_se", rbe, 2)
# the 2026 test: half way between the ten-year mean (no response) and full dollar pay (real lira pay falls by the real rise plus US prices)
put("t26_mid", (r(rmean) + r(-(d9r + d9u))) / 2, 1, True)
put("t26_mid_abs", -(r(rmean) + r(-(d9r + d9u))) / 2, 1)
put("t26_sds", (r(rmean) - r(-(d9r + d9u))) / 2 / r(rsdv), 1)  # each forecast's distance from the line, in ordinary-year sds
put("sep_needed", 4 * r(rsdv) - r(rmean) - r(d9u), 1)
put("sep_needed_25", 4 * r(rsdv) - r(rmean) - r(dus[2025]), 1)  # at 2025's US inflation
put("four_sd", 4 * r(rsdv), 1)  # real rise needed for each forecast to sit two sds from the line
# lira exposure in the company's terms (9M 2026)
put("try_cost_bn", FACT["expenses_in_try_pct_9m2026"] / 100 * N["9M 2026"]["total_operating_expenses"] / 1000, 1)
put("try_rev_bn", FACT["revenue_in_try_pct_9m2026"] / 100 * N["9M 2026"]["revenue"] / 1000, 1)
put("try_short_bn", r(FACT["expenses_in_try_pct_9m2026"] / 100 * N["9M 2026"]["total_operating_expenses"] / 1000) - r(FACT["revenue_in_try_pct_9m2026"] / 100 * N["9M 2026"]["revenue"] / 1000), 1)
put("pay_of_try_cost", 100 * N["9M 2026"]["personnel"] / (FACT["expenses_in_try_pct_9m2026"] / 100 * N["9M 2026"]["total_operating_expenses"]), 0)
for k in ("lease_obligations_2025_usd_m", "lease_obligations_30sep2026_usd_m", "bank_borrowings_2025_usd_m", "cash_and_st_investments_2025_usd_m"):
    put(k.replace("_usd_m", "_bn"), FACT[k] / 1000, 1)
v["icd_9m"] = s(FACT["inflation_currency_difference_9m2026_usd_m"], 0); v["icd_9m_abs"] = s(-FACT["inflation_currency_difference_9m2026_usd_m"], 0); v["icd_3q"] = s(FACT["inflation_currency_difference_3q2026_usd_m"], 0)
v["restated_2018"] = f"{RESTATED_EMP[2018][1]:,}"; v["first_2018"] = f"{RESTATED_EMP[2018][0]:,}"

# unsigned copies for sentences that say "rose"
for k in ("real_mean", "pand_act", "d9_real", "d9_rer", "dreal_2023", "q3_real"):
    assert v[k].startswith("+"); v[k + "_n"] = v[k][1:]
# net debt as the statements define it; ten-percent move on the nine-month lira short
NDS = {x["date"]: int(x["net_debt_usd_m"]) for x in csv.DictReader(open(os.path.join(DATA, "raw_net_debt_statements.csv")))}
put("nds_2025", NDS["2025-12-31"] / 1000, 1); put("nds_2024", NDS["2024-12-31"] / 1000, 1)
put("nds_x", NDS["2025-12-31"] / HF[("Income Statements", "EBITDA (EBIT + Depreciation)", "2025")], 1)
put("bs_net_2025", (FACT["lease_obligations_2025_usd_m"] + FACT["bank_borrowings_2025_usd_m"] - FACT["cash_and_st_investments_2025_usd_m"]) / 1000, 1)
put("ebitda_2025", HF[("Income Statements", "EBITDA (EBIT + Depreciation)", "2025")] / 1000, 2)
assert HF[("Income Statements", "EBITDA (EBIT + Depreciation)", "2025")] == HF[("Income Statements", "EBITDA (EBIT + Depreciation)", "2024")]  # the workbook repeats 5,059
put("short10", 0.1 * float(v["try_short_bn"]), 2)
v["fact_fuel_hedge_2027_pct"] = str(int(FACT["fuel_hedge_2027_pct"]))
# mean absolute misses, beside the root-mean-square ones
put("ld_mae", st.mean(abs(dreal[y] - lagd[y]) for y in fit_years), 1); put("nr_mae", st.mean(abs(dreal[y] - rmean) for y in fit_years), 1)
put("j_rev_pct", -100 * r(j2, 2), 0)
# the test, rebuilt on the ten-year fit with this year's and last year's change (printed coefficients)
(ja, _, _), _, jsd, _ = olsm([[1, dR[y], dR[y - 1]] for y in fit_years], [dreal[y] for y in fit_years])
put("j_a", ja, 2, True); put("j_sd", jsd, 1)
jf = lambda x, xl: r(ja, 2) + r(j1, 2) * r(x, 1) + r(j2, 2) * r(xl, 1)
put("t6_claim", jf(d9r, dR[2025]), 1, True)
put("t6_line", (r(jf(d9r, dR[2025])) + r(-(d9r + d9u))) / 2, 1, True)
put("t6_line_abs", -(r(jf(d9r, dR[2025])) + r(-(d9r + d9u))) / 2, 1)
put("t6_sds", (r(jf(d9r, dR[2025])) - r(-(d9r + d9u))) / 2 / r(jsd), 1)
# real rise x needed (with last year's change equal to x, US inflation 3) for each forecast to sit two residual sds from the line:
# claim - rival = ja + (j1 + 1) x + j2 x + us  >= 4 sd
put("t6_need", (4 * r(jsd) - r(ja, 2) - 3.0) / (r(j1, 2) + 1 + r(j2, 2)), 1)
# with 2022 in the fit (and all thirteen years), the same-year slope
for tag, ys in (("w22", fit_years + [2022]), ("all", YEARS[1:])):
    (_, bb_), (_, ee_), _, _ = olsm([[1, dR[y]] for y in ys], [dreal[y] for y in ys])
    put(f"s_{tag}", bb_, 2); put(f"s_{tag}_se", ee_, 2)
# v7 checks: robust standard error, January indexation as a control, December-to-December timing
def hc3_slope(xv, yv):
    n = len(xv); mx = st.mean(xv); my = st.mean(yv); sxx = sum((q - mx) ** 2 for q in xv)
    b_ = sum((q - mx) * (w - my) for q, w in zip(xv, yv)) / sxx; a_ = my - b_ * mx
    hs = [1 / n + (q - mx) ** 2 / sxx for q in xv]
    e_ = [w - a_ - b_ * q for q, w in zip(xv, yv)]
    var = sum(((q - mx) ** 2) * (ei ** 2) / (1 - h) ** 2 for q, ei, h in zip(xv, e_, hs)) / sxx ** 2
    return b_, math.sqrt(var)
bh, seh = hc3_slope([dR[y] for y in fit_years], [dreal[y] for y in fit_years])
put("real_se_hc3", seh, 2)
put("real_ci_lo_hc3", bh - T8 * seh, 2); put("real_ci_hi_hc3", bh + T8 * seh, 2)
(_, ci_r, ci_i), (_, cie_r, cie_i), _, _ = olsm([[1, dR[y], idx[y]] for y in fit_years], [dreal[y] for y in fit_years])
T7 = 2.365  # Student t, 7 degrees of freedom
put("ix_c_b", ci_r, 2); put("ix_c_se", cie_r, 2); put("ix_c_lo", ci_r - T7 * cie_r, 2); put("ix_c_hi", ci_r + T7 * cie_r, 2)
put("ix_c_idx", ci_i, 2); put("ix_c_idx_se", cie_i, 2)
put("ix_c_pass_lo", 100 * (1 + ci_r - T7 * cie_r), 0); put("ix_c_link_max", -100 * (ci_r - T7 * cie_r), 0)
put("plain_pass_lo", 100 * (1 + rb - T8 * rse), 0)
# December-to-December real rate changes
def rer_m(y, m):
    q = M[f"{y}-{m:02d}"]
    return float(q["cpi_turkey"]) / float(q["cpi_us"]) / float(q["try_per_usd_avg"])
dRd = {y: lg(rer_m(y, 12), rer_m(y - 1, 12)) for y in range(2012, 2025)}
dRd[2025] = lg(rer_m(2025, 12), rer_m(2024, 12)) if M["2025-12"]["cpi_us"] else None
assert dRd[2025] is not None
(_, dd1), (_, dde1), _, _ = olsm([[1, dRd[y]] for y in fit_years], [dreal[y] for y in fit_years])
put("dd_same", dd1, 2); put("dd_same_se", dde1, 2)
(_, dl1), (_, dle1), _, _ = olsm([[1, dRd[y - 1]] for y in PRE], [dreal[y] for y in PRE])
put("dd_lag", dl1, 2); put("dd_lag_se", dle1, 2)

# 2022 back in, with last year's change as well (eleven years)
w22 = fit_years + [2022]
(_, k1, k2), (_, ke1, ke2), _, _ = olsm([[1, dR[y], dR[y - 1]] for y in w22], [dreal[y] for y in w22])
put("w22j_same", k1, 2); put("w22j_same_se", ke1, 2); put("w22j_lag", k2, 2); put("w22j_lag_se", ke2, 2)
put("rpk_9m_disp", lg(r(float(v["rask_9m26"]), 2), r(float(v["rask_9m25"]), 2)), 1, True)
# unrestricted: lira pay per employee growth on the change in lira per dollar and Turkish inflation (common months)
dlira = {y: ch[y][0] + dE_c(y) for y in fit_years}  # dollar pay change + lira per dollar change
(_, u1, u2), (_, ue1, ue2), _, _ = olsm([[1, dE_c(y), pi_cm(y)] for y in fit_years], [dlira[y] for y in fit_years])
put("u_dollar", u1, 2); put("u_dollar_se", ue1, 2); put("u_infl", u2, 2); put("u_infl_se", ue2, 2)
put("u_dollar_hi", u1 + T7 * ue1, 2); put("u_dollar_hi_pct", 100 * (u1 + T7 * ue1), 0)
put("u_pass", 100 * (1 - u1), 0); put("u_pass_lo", 100 - r(100 * (u1 + T7 * ue1), 0), 0)
put("pay10_9m_bn", N["9M 2026"]["personnel"] * 0.1 / 1000, 2)
# the page's own nine-month check: real rise times the net lira short, against the company's inflation-currency charge
put("d9_rer_pct", 100 * (math.exp(r(float(v["d9_rer"].replace("+", ""))) / 100) - 1), 1)
put("icd_rough_bn", r(float(v["d9_rer_pct"])) / 100 * float(v["try_short_bn"]), 2)
put("d9_real_flat", -r(d9r), 1, True)  # real dollar pay flat: real lira pay falls by the real rise
put("us_in_rrev", q2[3] - (-lg(Y[2025]["revenue"] / ask_all[2025], Y[2022]["revenue"] / ask_all[2022])), 1)
put("nom_rpk_2225", -lg(Y[2025]["revenue"] / ask_all[2025], Y[2022]["revenue"] / ask_all[2022]), 1, True)
put("nom_rpk_2225_n", -lg(Y[2025]["revenue"] / ask_all[2025], Y[2022]["revenue"] / ask_all[2022]), 1)
assert r(q2[3]) == r(r(-lg(Y[2025]["revenue"] / ask_all[2025], Y[2022]["revenue"] / ask_all[2022])) + r(lg(PUS[2025], PUS[2022])))
# 2025 cash after leases, interest and dividends
CF = {x["item"]: int(x["usd_m_2025"]) for x in csv.DictReader(open(os.path.join(DATA, "raw_cash_flow_2025_items.csv")))}
after = OCF["2025"] - capex[-1] + CF["lease_payments"] + CF["interest_paid"] + CF["dividends_paid"]
put("cf_after_bn", after / 1000, 2, True); put("lease_pay_bn", -CF["lease_payments"] / 1000, 2); put("int_paid_bn", -CF["interest_paid"] / 1000, 2)
put("div_bn", -CF["dividends_paid"] / 1000, 2); put("int_rec_bn", (CF["interest_received_investing"] + CF["interest_received_financing"]) / 1000, 2)
# split 2023 to 2025 (after the transfer)
q23 = share_split4(2023, 2025)
for i, k in enumerate(("fx", "real", "staff", "rrev")):
    put(f"q23_{k}", q23[i], 1, True)
put("q23_tot", sum(q23), 1, True)
# low and central ends of the five same-year tests without 2022 (pass-through = 1 + slope)
lows = {"plain": 100 * (1 + rb - T8 * rse), "robust": 100 * (1 + rb - T8 * seh), "december": 100 * (1 + dd1 - T8 * dde1),
        "control": 100 * (1 + ci_r - T7 * cie_r), "unrestricted": 100 - 100 * (u1 + T7 * ue1)}
put("low_min", min(r(q, 0) for q in lows.values()), 0); put("low_max", max(r(q, 0) for q in lows.values()), 0)
put("ocf_2025_2", OCF["2025"] / 1000, 2); put("capex_net_2025_2", capex[-1] / 1000, 2)
assert abs(r(OCF["2025"] / 1000, 2) - r(capex[-1] / 1000, 2) - r(-CF["lease_payments"] / 1000, 2) - r(-CF["interest_paid"] / 1000, 2) - r(-CF["dividends_paid"] / 1000, 2) - r(after / 1000, 2)) < 0.006
# the table of tests (built last, from final values)
tt = ["| Test | Reading | Slope (s.e.) |", "|---|---|---:|",
      f"| Same year | Pay held in dollars (−1) ruled out | {v['real_b']} ({v['real_se']}) |",
      f"| Same year, robust errors | The same | {v['real_b']} ({v['real_se_hc3']}) |",
      f"| Same year, December rates | The same | {v['dd_same']} ({v['dd_same_se']}) |",
      f"| Same year, plus indexation | A dollar link up to {v['ix_c_link_max']}% not ruled out | {v['ix_c_b']} ({v['ix_c_se']}) |",
      f"| Lira pay on lira per dollar | A dollar link up to {v['u_dollar_hi_pct']}% not ruled out | {v['u_dollar']} ({v['u_dollar_se']}) |",
      f"| Same year, with 2022 | Pay held in dollars not ruled out | {v['s_w22']} ({v['s_w22_se']}) |",
      f"| Same year, every year | Uninformative | {v['s_all']} ({v['s_all_se']}) |",
      f"| Year before, 2013–19 | A catch-up after real falls | {v['p_b']} ({v['p_se']}) |",
      f"| Year before, December rates | No catch-up | {v['dd_lag']} ({v['dd_lag_se']}) |"]
v["table_tests"] = "\n".join(tt)
# ------------------------------------------------------------------ sparkline
write_csv("chart_spark.csv", ["year", "pay_pct_of_revenue"], [[y, r(share[y]["personnel"], 2)] for y in YEARS])

# ------------------------------------------------------------------ outputs
with open(os.path.join(PIECE, "values.json"), "w", encoding="utf-8") as f:
    json.dump(v, f, indent=1, ensure_ascii=False)
company = {
    "sector": "Airline, Türkiye",
    "stats": [
        {"label": "Revenue", "value": f"${v['rev_2025']}bn", "note": f"{v['rev_chg_25']}% y/y, FY2025"},
        {"label": "Profit", "value": f"${v['np_2025']}bn", "note": f"{v['np_chg_25']}% y/y, FY2025"},
        {"label": "Net op. margin", "value": f"{v['margin_2025']}%", "note": f"{v['marg_chg_25']} pts y/y, FY2025"},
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

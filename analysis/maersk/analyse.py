#!/usr/bin/env python3
"""Maersk company deep dive.

Reads docs/data/maersk/quarterly_figures.csv (Maersk's own quarterly-figures workbooks, written by fetch.py),
docs/data/maersk/zim_quarterly.csv (ZIM's quarterly press releases, fetch.py --zim) and
docs/data/maersk/raw_maersk_reports.csv (figures typed from Maersk's annual and interim reports, with pages),
and writes the chart CSVs next to them, plus values.json and company.json in content/companies/maersk/.
Python standard library only. Run from the repository root:

    python analysis/maersk/analyse.py

All Maersk figures are IFRS, US dollars, fiscal years ending 31 December. A quarter is taken from the newest
workbook that contains it, so restated figures replace first reports. FFE = forty-foot equivalent unit
(one 40-foot container); TEU = twenty-foot equivalent (half an FFE).
"""
import csv
import json
import math
import os
import statistics as st

SLUG = "maersk"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
PIECE = os.path.join(ROOT, "content", "companies", SLUG)
YEARS = ["2021", "2022", "2023", "2024", "2025"]
EBIT = "Profit before financial items (EBIT)"

v = {}


def write_csv(name, header, body):
    with open(os.path.join(DATA, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(body)


def n0(x):
    return f"{x:,.0f}"


def b1(x_m):  # $ million -> "12.3" (billions, one decimal), true minus sign
    return f"{x_m / 1000:.1f}".replace("-", "\u2212")


def mn(x):  # a number string with a true minus sign
    return str(x).replace("-", "\u2212")


def corr(a, b):
    ma, mb = st.mean(a), st.mean(b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(
        sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))


def ols(x, y):
    mx, my = st.mean(x), st.mean(y)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    return my - b * mx, b


# ------------------------------------------------------------------ load
with open(os.path.join(DATA, "quarterly_figures.csv"), newline="", encoding="utf-8") as f:
    raw = list(csv.reader(f))
QH = raw[0][2:]
D = {}
for r in raw[1:]:
    D.setdefault((r[0], r[1]), {}).update({q: float(x) for q, x in zip(QH, r[2:]) if x})


def ser(block, *labels):
    """Merge every row of a block whose label starts with one of the labels (later workbooks' wording)."""
    out = {}
    for (b, l), vals in D.items():
        if b == block and any(l.startswith(x) for x in labels):
            for q, x in vals.items():
                out.setdefault(q, x)
    return out


QS = [q for q in QH if q >= "2020-Q1"]          # 2020-Q1 .. 2026-Q3 (2020 from the Q1 2020 to Q4 2021 workbook)
QZ = [q for q in QS if q >= "2021-Q1"]          # ZIM comparison from 2021
LAST = QS[-1]
assert LAST == "2026-Q3", LAST
g_rev, g_ebit = ser("Group", "Revenue"), ser("Group", EBIT)
g_ebitda = ser("Group", "Profit before depreciation")
g_np = ser("Group", "Profit/loss for the period", "Profit for the period", "Profit/loss for the year")
oc_rev, oc_ebit = ser("Ocean", "Revenue"), ser("Ocean", EBIT)
ls_rev, ls_ebit = ser("Logistics & Services", "Revenue"), ser("Logistics & Services", EBIT)
te_rev, te_ebit = ser("Terminals", "Revenue"), ser("Terminals", EBIT)
rate = ser("Ocean", "Loaded freight rate")
vol = ser("Ocean", "Loaded volumes")
bunker = ser("Ocean", "Bunker costs")
cap = ser("Ocean", "Average operated fleet capacity")
for s_ in (g_rev, g_ebit, oc_rev, oc_ebit, ls_rev, ls_ebit, te_rev, te_ebit, rate, vol, bunker):
    missing = [q for q in QS if q not in s_]
    assert not missing, missing

# typed figures from the reports (five-year summary, interim Q3 2026, guidance, sensitivities)
with open(os.path.join(DATA, "raw_maersk_reports.csv"), newline="", encoding="utf-8") as f:
    rep_raw = {r["item"]: r["value"] for r in csv.DictReader(f)}


def _num(x):
    try:
        return float(x)
    except ValueError:
        return x


rep = {k: _num(x) for k, x in rep_raw.items()}


def yr(s_, y):
    qs = [q for q in QS if q.startswith(y)]
    assert len(qs) == 4, (y, qs)
    return sum(s_[q] for q in qs)


def m9(s_, y):
    return sum(s_[f"{y}-Q{i}"] for i in (1, 2, 3))


# the annual sums of the quarters must equal the five-year summary in Annual Report 2025
for y in YEARS:
    assert round(yr(g_rev, y)) == rep[f"revenue_{y}"], y
    assert round(yr(g_ebit, y)) == rep[f"ebit_{y}"], y
for key, s_ in (("revenue_9m2026", g_rev), ("ebit_9m2026", g_ebit)):
    assert round(m9(s_, "2026")) == rep[key], key

# ------------------------------------------------------------------ five years of financials
fin_rows = [
    ("Revenue", "revenue"), ("EBITDA", "ebitda"), ("Operating profit (EBIT)", "ebit"),
    ("Profit for the year", "profit"), ("Operating cash flow", "cfo"), ("CAPEX", "capex"),
    ("Lease repayments", "lease"), ("Free cash flow", "fcf"), ("Net debt, year end", "nibd"),
]
# free cash flow is Maersk's own figure (its definition also counts dividends from joint ventures, interest and
# other items, so it is not CFO less CAPEX less lease repayments)
tbl = ["| $ billion | " + " | ".join(YEARS) + " |", "|---|" + "---:|" * 5]
for label, key in fin_rows:
    tbl.append(f"| {label} | " + " | ".join(b1(rep[f'{key}_{y}']) for y in YEARS) + " |")
# margin from the billions as displayed, so a reader can redo it from the table
disp_m = {y: 100 * round(rep[f"ebit_{y}"] / 1000, 1) / round(rep[f"revenue_{y}"] / 1000, 1) for y in YEARS}
tbl.append("| EBIT margin | " + " | ".join(f"{disp_m[y]:.1f}%" for y in YEARS) + " |")
v["table_financials"] = "\n".join(tbl)
for y in YEARS:
    v[f"rev_{y}"] = b1(rep[f"revenue_{y}"])
    v[f"ebit_{y}"] = b1(rep[f"ebit_{y}"])
    v[f"ebitm_{y}"] = f"{disp_m[y]:.1f}"
    v[f"profit_{y}"] = b1(rep[f"profit_{y}"])
    v[f"fcf_{y}"] = b1(rep[f"fcf_{y}"])
v["rev_2025_m"] = n0(rep["revenue_2025"])
v["rev_2024_m"] = n0(rep["revenue_2024"])
v["rev_chg_25"] = f"{100 * (rep['revenue_2025'] / rep['revenue_2024'] - 1):.1f}"
v["owners_2025"] = b1(rep["profit_owners_2025"])
v["owners_chg_25"] = f"{100 * (rep['profit_owners_2025'] / rep['profit_owners_2024'] - 1):.0f}"
v["profit_chg_25"] = f"{100 * (rep['profit_2025'] / rep['profit_2024'] - 1):.0f}"
v["ebitm_chg_25"] = f"{disp_m['2025'] - disp_m['2024']:.1f}"
# 9M 2026 against 9M 2025
nine = ["| $ billion | 9M 2025 | 9M 2026 |", "|---|---:|---:|"]
for label, key in (("Revenue", "revenue"), ("Operating profit (EBIT)", "ebit"), ("Operating cash flow", "cfo"),
                   ("Free cash flow", "fcf")):
    nine.append(f"| {label} | {b1(rep[key + '_9m2025'])} | {b1(rep[key + '_9m2026'])} |")
nine.append(f"| Net debt, 30 September | {b1(rep['nibd_9m2025'])} | {b1(rep['nibd_9m2026'])} |")
v["table_nine"] = "\n".join(nine)
for key in ("revenue", "ebit", "cfo", "fcf", "nibd"):
    v[f"{key}_9m26"] = b1(rep[key + "_9m2026"])
    v[f"{key}_9m25"] = b1(rep[key + "_9m2025"])
v["nibd_9m26_neg"] = b1(-rep["nibd_9m2026"])
v["mcap_q3_26"] = b1(rep["mcap_2026q3"])
v["mcap_q3_25"] = b1(rep["mcap_2025q3"])
v["mcap_chg"] = f"{100 * (rep['mcap_2026q3'] / rep['mcap_2025q3'] - 1):.0f}"
v["buyback_done"] = n0(rep["buyback_done_q3_2026"])
# guidance
v["g_feb_lo"], v["g_feb_hi"] = f"{rep['guid_feb_ebit_lo']:.1f}", f"{rep['guid_feb_ebit_hi']:.1f}"
v["g_feb_lo_pos"] = f"{-rep['guid_feb_ebit_lo']:.1f}"
v["g_nov_lo"], v["g_nov_hi"] = f"{rep['guid_nov_ebit_lo']:.1f}", f"{rep['guid_nov_ebit_hi']:.1f}"
u9 = rep["underlying_ebit_9m2026"]
v["u9"] = b1(u9)
v["q4_lo"] = f"{rep['guid_nov_ebit_lo'] - u9 / 1000:.1f}"
v["q4_hi"] = f"{rep['guid_nov_ebit_hi'] - u9 / 1000:.1f}"
v["sens_rate"] = f"{rep['sens_rate_bn']:.1f}"
v["sens_vol"] = f"{rep['sens_vol_bn']:.2f}"
v["sens_bunker"] = f"{rep['sens_bunker_bn']:.1f}"
v["sens_rate_nov"], v["sens_vol_nov"], v["sens_bunker_nov"] = f"{rep['sens_rate_nov_bn']:.1f}", f"{rep['sens_vol_nov_bn']:.2f}", f"{rep['sens_bunker_nov_bn']:.1f}"
v["dep_change"] = n0(rep["dep_change_2026"])

# ------------------------------------------------------------------ segments by year
seg = {"Ocean": (oc_rev, oc_ebit), "Logistics & Services": (ls_rev, ls_ebit), "Terminals": (te_rev, te_ebit)}
segtbl = ["| EBIT, $ billion | " + " | ".join(YEARS) + " |", "|---|" + "---:|" * 5]
for name, (r_, e_) in seg.items():
    segtbl.append(f"| {name} | " + " | ".join(b1(yr(e_, y)) for y in YEARS) + " |")
segtbl.append("| Group, after other items | " + " | ".join(b1(yr(g_ebit, y)) for y in YEARS) + " |")
v["table_segments"] = "\n".join(segtbl)
for y in YEARS:
    v[f"oc_{y}"] = b1(yr(oc_ebit, y))
    v[f"ls_{y}"] = b1(yr(ls_ebit, y))
    v[f"te_{y}"] = b1(yr(te_ebit, y))
    v[f"nonoc_{y}"] = b1(yr(ls_ebit, y) + yr(te_ebit, y))
nonoc = {y: yr(ls_ebit, y) + yr(te_ebit, y) for y in YEARS}
v["nonoc_min"] = b1(min(nonoc.values()))
v["nonoc_max"] = b1(max(nonoc.values()))
assert min(nonoc, key=nonoc.get) == "2023" and max(nonoc, key=nonoc.get) == "2025"
ocy = {y: yr(oc_ebit, y) for y in YEARS}
v["oc_min"], v["oc_max"] = b1(min(ocy.values())), b1(max(ocy.values()))
assert min(ocy, key=ocy.get) == "2025" and max(ocy, key=ocy.get) == "2022"
for y in ("2026",):
    v["oc_9m26"], v["ls_9m26"], v["te_9m26"] = b1(m9(oc_ebit, y)), b1(m9(ls_ebit, y)), b1(m9(te_ebit, y))
    v["oc_9m25"], v["ls_9m25"], v["te_9m25"] = b1(m9(oc_ebit, "2025")), b1(m9(ls_ebit, "2025")), b1(m9(te_ebit, "2025"))
# Logistics fell with the ocean cycle (2022 -> 2023); terminals did not
v["ls_fall_22_23"] = f"{100 * (1 - yr(ls_ebit, '2023') / yr(ls_ebit, '2022')):.0f}"
v["te_rise_21_25"] = f"{100 * (yr(te_ebit, '2025') / yr(te_ebit, '2021') - 1):.0f}"
v["ls_rise_21_25"] = f"{100 * (yr(ls_ebit, '2025') / yr(ls_ebit, '2021') - 1):.0f}"
v["ls_rev_rise_21_25"] = f"{100 * (yr(ls_rev, '2025') / yr(ls_rev, '2021') - 1):.0f}"
# FY2025 mix: share of segment revenue and of segment EBIT (three segments, before other items)
tot_r = sum(yr(r_, "2025") for r_, e_ in seg.values())
tot_e = sum(yr(e_, "2025") for r_, e_ in seg.values())
mix_rows = []
mix = []
short = {"Ocean": "Ocean", "Logistics & Services": "Logistics", "Terminals": "Terminals"}
for name, (r_, e_) in seg.items():
    rs, es = 100 * yr(r_, "2025") / tot_r, 100 * yr(e_, "2025") / tot_e
    mix_rows.append([name, short[name], f"{rs:.0f}", f"{es:.0f}"])
    mix.append({"name": name.replace("Logistics & Services", "logistics").lower() if name != "Ocean" else "ocean",
                "pct": round(rs)})
    key = short[name].lower()
    v[f"rs_{key}"], v[f"es_{key}"] = f"{rs:.0f}", f"{es:.0f}"
assert sum(m["pct"] for m in mix) == 100, mix
write_csv("chart_mix_2025.csv", ["label", "short", "share_of_segment_revenue_pct", "share_of_segment_ebit_pct"], mix_rows)
v["seg_rev_2025"] = b1(tot_r)
v["seg_ebit_2025"] = b1(tot_e)
v["ls_margin_25"] = f"{100 * yr(ls_ebit, '2025') / yr(ls_rev, '2025'):.1f}"
v["te_margin_25"] = f"{100 * yr(te_ebit, '2025') / yr(te_rev, '2025'):.1f}"
v["oc_margin_25"] = f"{100 * yr(oc_ebit, '2025') / yr(oc_rev, '2025'):.1f}"

# ------------------------------------------------------------------ quarterly: rate, fuel, profit per container
qrows = []
net = {}
epf = {}
for q in QS:
    fuel = bunker[q] / vol[q] * 1000             # bunker cost per loaded FFE, $
    net[q] = rate[q] - fuel
    epf[q] = oc_ebit[q] / vol[q] * 1000          # Ocean EBIT per loaded FFE, $
    qrows.append([q, f"{rate[q]:.0f}", f"{fuel:.0f}", f"{net[q]:.0f}", f"{epf[q]:.0f}", f"{vol[q]:.0f}",
                  f"{oc_ebit[q]:.0f}", f"{ls_ebit[q]:.0f}", f"{te_ebit[q]:.0f}", f"{ls_ebit[q] + te_ebit[q]:.0f}",
                  f"{g_ebit[q]:.0f}"])
write_csv("chart_quarterly.csv", ["quarter", "loaded_freight_rate_usd_per_ffe", "bunker_cost_per_loaded_ffe_usd",
                                  "rate_net_of_fuel_usd_per_ffe", "ocean_ebit_per_loaded_ffe_usd",
                                  "loaded_volume_k_ffe", "ocean_ebit_usd_m", "logistics_ebit_usd_m",
                                  "terminals_ebit_usd_m", "logistics_plus_terminals_ebit_usd_m", "group_ebit_usd_m"],
          qrows)
# displayed (rounded) values are what the text quotes
NET = {q: round(net[q]) for q in QS}
EPF = {q: round(epf[q]) for q in QS}
RATE = {q: round(rate[q]) for q in QS}
for q in QS:
    k = q.replace("-", "").lower()
    v[f"net_{k}"], v[f"epf_{k}"], v[f"rate_{k}"] = n0(NET[q]), n0(EPF[q]), n0(RATE[q])
    v[f"oce_{k}"] = n0(oc_ebit[q])
    v[f"nonoc_{k}"] = n0(ls_ebit[q] + te_ebit[q])
    v[f"vol_{k}"] = n0(vol[q])
    v[f"fuel_{k}"] = n0(round(bunker[q] / vol[q] * 1000))

# correlations over the 23 quarters
cr = corr([oc_ebit[q] for q in QS], [rate[q] for q in QS])
cv = corr([oc_ebit[q] for q in QS], [vol[q] for q in QS])
v["corr_rate"], v["corr_vol"] = f"{cr:.2f}", mn(f"{cv:.2f}")
v["corr_net"] = f"{corr([oc_ebit[q] for q in QS], [net[q] for q in QS]):.2f}"
v["n_q"] = str(len(QS))
v["vol_min"], v["vol_max"] = f"{min(vol[q] for q in QS) / 1000:.2f}", f"{max(vol[q] for q in QS) / 1000:.2f}"
v["rate_min"], v["rate_max"] = n0(min(RATE.values())), n0(max(RATE.values()))
v["vol_swing"] = f"{100 * (max(vol[q] for q in QS) / min(vol[q] for q in QS) - 1):.0f}"
v["rate_swing"] = f"{max(RATE.values()) / min(RATE.values()):.1f}"
# quarterly swings: standard deviation
v["sd_oc"] = b1(st.pstdev([oc_ebit[q] for q in QS]))
v["sd_nonoc"] = n0(st.pstdev([ls_ebit[q] + te_ebit[q] for q in QS]))
qnon = {q: ls_ebit[q] + te_ebit[q] for q in QS}
v["qnon_min"], v["qnon_max"] = n0(min(qnon.values())), n0(max(qnon.values()))
v["qnon_min_q"], v["qnon_max_q"] = min(qnon, key=qnon.get), max(qnon, key=qnon.get)
v["qoc_min"], v["qoc_max"] = n0(min(oc_ebit[q] for q in QS)), n0(max(oc_ebit[q] for q in QS))
v["qoc_min_q"] = min(QS, key=lambda q: oc_ebit[q])
v["qoc_min_pos"] = n0(-min(oc_ebit[q] for q in QS))
v["qoc_max_q"] = max(QS, key=lambda q: oc_ebit[q])
# quarters in which Ocean lost money, and the group's EBIT in them
loss_q = [q for q in QS if oc_ebit[q] < 0]
v["n_loss"] = str(len(loss_q))
v["loss_quarters"] = ", ".join(loss_q)
v["n_loss_group_pos"] = str(sum(1 for q in loss_q if g_ebit[q] > 0))
assert v["n_loss"] == "5" and v["n_loss_group_pos"] == "4", (loss_q, [g_ebit[q] for q in loss_q])
v["loss_group_neg_q"] = ", ".join(q for q in loss_q if g_ebit[q] <= 0)
v["te_q_min_neg"] = ("\u2212$" if min(te_ebit[q] for q in QS) < 0 else "$") + n0(abs(min(te_ebit[q] for q in QS)))
v["te_q_min_pos"] = n0(-min(te_ebit[q] for q in QS)); assert min(te_ebit[q] for q in QS) < 0
v["te_q_min"], v["te_q_max"] = n0(min(te_ebit[q] for q in QS)), n0(max(te_ebit[q] for q in QS))
v["ls_q_min"], v["ls_q_max"] = n0(min(ls_ebit[q] for q in QS)), n0(max(ls_ebit[q] for q in QS))
v["te_q_min_q"] = min(QS, key=lambda q: te_ebit[q]); v["ls_q_min_q"] = min(QS, key=lambda q: ls_ebit[q])

# break-even: Ocean EBIT per FFE against the loaded rate, two windows
for tag, lo in (("all", "2020-Q1"), ("since23", "2023-Q1")):
    Q = [q for q in QS if q >= lo]
    a, b = ols([rate[q] for q in Q], [epf[q] for q in Q])
    v[f"be_{tag}"] = n0(-a / b)
    v[f"slope_{tag}"] = f"{b:.2f}"
    v[f"nq_{tag}"] = str(len(Q))
    if tag == "since23":
        annual_ffe = st.mean([vol[q] for q in Q]) * 4 * 1000
        v["slope_bn_per_100"] = f"{b * 100 * annual_ffe / 1e9:.1f}"
        v["annual_ffe_m"] = f"{annual_ffe / 1e6:.1f}"
        resid = [epf[q] - (a + b * rate[q]) for q in Q]
        v["be_resid_sd"] = n0(st.pstdev(resid))
        v["be_resid_max"] = n0(max(abs(r_) for r_ in resid))
        v["be_resid_n_out"] = str(sum(1 for r_ in resid if abs(r_) > st.pstdev(resid)))
        # what profit per container a rate after fuel of $2,000 has come with since 2023 (fit on the rate after fuel)
        a2, b2 = ols([net[q] for q in Q], [epf[q] for q in Q])
        v["epf_at_2000"] = n0(a2 + b2 * 2000)
# the 2026 fall in depreciation (useful life 20 -> 25 years) flatters 2026 EBIT per FFE
# actual reduction in depreciation, first nine months of 2026, over the loaded containers of those quarters
v["dep_per_ffe_26"] = n0(rep["dep_reduction_9m_2026"] * 1e6 / (m9(vol, "2026") * 1000))
v["dep_9m"] = n0(rep["dep_reduction_9m_2026"])

# fuel's part of the 2026 rise in the loaded rate (Q1 -> Q3 2026, displayed rounded values)
fuel_q = {q: round(bunker[q] / vol[q] * 1000) for q in QS}
d_rate = RATE["2026-Q3"] - RATE["2026-Q1"]
d_fuel = fuel_q["2026-Q3"] - fuel_q["2026-Q1"]
assert NET["2026-Q3"] - NET["2026-Q1"] in (d_rate - d_fuel - 1, d_rate - d_fuel, d_rate - d_fuel + 1)
v["d_rate_26"], v["d_fuel_26"] = n0(d_rate), n0(d_fuel)
v["fuel_share_26"] = f"{100 * d_fuel / d_rate:.0f}"

# ------------------------------------------------------------------ the episodes and the test
LINE = 2000
v["line"] = n0(LINE)
above = [q for q in QS if NET[q] >= LINE]
v["n_above"] = str(len(above))
# episodes: runs of consecutive quarters at or above the line
runs, cur = [], []
for q in QS:
    if NET[q] >= LINE:
        cur.append(q)
    elif cur:
        runs.append(cur)
        cur = []
if cur:
    runs.append(cur)
assert [r_[0] for r_ in runs] == ["2021-Q1", "2024-Q3", "2026-Q2"], runs
v["run1"], v["run2"], v["run3"] = (f"{r_[0]} to {r_[-1]}" for r_ in runs)
v["run1_n"], v["run2_n"], v["run3_n"] = (str(len(r_)) for r_ in runs)
for i, r_ in enumerate(runs[:2], 1):
    pk = max(r_, key=lambda q: NET[q])
    after = QS[QS.index(r_[-1]) + 1]
    v[f"run{i}_peak_q"], v[f"run{i}_peak"] = pk, n0(NET[pk])
    v[f"run{i}_after_q"], v[f"run{i}_after"] = after, n0(NET[after])
    v[f"run{i}_peak_to_below"] = str(QS.index(after) - QS.index(pk))
assert v["run1_peak_q"] == "2022-Q2" and v["run2_peak_q"] == "2024-Q3"
v["n2020_max"] = n0(max(NET[q] for q in QS if q.startswith("2020")))
v["n2020_min"] = n0(min(NET[q] for q in QS if q.startswith("2020")))
# quarters below the line since 2023: the highest of them, so a reader sees the gap
calm = [q for q in QS if q >= "2023-Q1" and NET[q] < LINE]
v["calm_max"] = n0(max(NET[q] for q in calm))
v["calm_max_q"] = max(calm, key=lambda q: NET[q])
v["calm_n"] = str(len(calm))
v["net_2025_mean"] = n0(st.mean([NET[q] for q in QS if q.startswith("2025")]))
v["rate_2025_mean"] = n0(st.mean([RATE[q] for q in QS if q.startswith("2025")]))
v["calm_mean"] = n0(st.mean([NET[q] for q in calm]))
dis = [q for q in QS if q >= "2023-Q1" and NET[q] >= LINE]
v["dis_min"], v["dis_min_q"] = n0(min(NET[q] for q in dis)), min(dis, key=lambda q: NET[q])
# what Ocean earned per FFE at the line on the since-2023 fit
a23, b23 = ols([rate[q] for q in QS if q >= "2023-Q1"], [epf[q] for q in QS if q >= "2023-Q1"])
# quarterly Ocean EBIT in calm quarters since 2023
v["calm_oc_mean"] = n0(st.mean([oc_ebit[q] for q in calm]))
v["calm_nonoc_mean"] = n0(st.mean([ls_ebit[q] + te_ebit[q] for q in calm]))

for y in YEARS:
    v[f"voly_{y}"] = f"{yr(vol, y) / 1000:.1f}"
v["te_jv_2025"] = n0(yr(ser("Terminals", "Result from joint ventures", "Share of profit"), "2025")) if ser("Terminals", "Result from joint ventures", "Share of profit") else ""
v["cap_avg_2025q4_m"] = f"{cap['2025-Q4'] / 1000:.1f}"

# ------------------------------------------------------------------ the test: Ocean profit per loaded container
PLINE = 450   # the test line, on the 2026-27 depreciation basis (vessel lives of 25 years)
OLDLINE = 400  # the same line on the earlier basis (20 years): 450 less about $53, rounded


def L(q):
    """The line that applies to a quarter, like for like: $400 before 2026, $450 from 2026."""
    return OLDLINE if q < "2026-Q1" else PLINE


v["pline"] = n0(PLINE)
v["pline_old"] = "400"
pruns, cur = [], []
for q in QS:
    if EPF[q] >= L(q):
        cur.append(q)
    elif cur:
        pruns.append(cur)
        cur = []
if cur:
    pruns.append(cur)
assert [r_[0] for r_ in pruns] == ["2021-Q1", "2024-Q3", "2026-Q3"] and pruns[0][-1] == "2023-Q2", pruns
v["prun1"], v["prun2"], v["prun3"] = (f"{r_[0]} to {r_[-1]}" if len(r_) > 1 else r_[0] for r_ in pruns)
for i, r_ in enumerate(pruns[:2], 1):
    pk = max(r_, key=lambda q: EPF[q])
    v[f"ppk{i}_q"], v[f"ppk{i}"] = pk, n0(EPF[pk])
    for k_ in (2, 3, 4):
        q_ = QS[QS.index(pk) + k_]
        v[f"ppk{i}_plus{k_}_q"], v[f"ppk{i}_plus{k_}"] = q_, ("\u2212$" + n0(-EPF[q_])) if EPF[q_] < 0 else "$" + n0(EPF[q_])
assert v["ppk1_q"] == "2022-Q3" and v["ppk2_q"] == "2024-Q3"
assert EPF[QS[QS.index("2022-Q3") + 4]] < OLDLINE and EPF[QS[QS.index("2024-Q3") + 4]] < OLDLINE
assert EPF[QS[QS.index("2022-Q3") + 3]] >= OLDLINE and EPF[QS[QS.index("2024-Q3") + 2]] < OLDLINE  # Covid: not yet at three
# base rate: every quarter at or above the line, and profit per container four quarters later
base = []
base5 = {}
# 2026 quarters put back on the earlier (20-year) depreciation basis, as every cell in the record table is
_dep9 = rep["dep_reduction_9m_2026"] * 1e6 / (sum(vol[q] for q in QS if q.startswith("2026")) * 1000)
EPF_OLD = {q: (round(epf[q] - _dep9) if q >= "2026-Q1" else EPF[q]) for q in QS}
for q in QS:
    if EPF[q] >= L(q) and QS.index(q) + 4 < len(QS):
        q4 = QS[QS.index(q) + 4]
        base.append((q, EPF[q], q4, EPF[q4]))
        if QS.index(q) + 5 < len(QS):
            base5[q] = EPF_OLD[QS[QS.index(q) + 5]]
v["base_n"] = str(len(base))
v["base_below"] = str(sum(1 for b_ in base if b_[3] < L(b_[2])))
v["base5_below"] = str(sum(1 for q, x in base5.items() if x < OLDLINE))
v["base5_n"] = str(len(base5))
after_peak = [b_ for b_ in base if b_[0] >= "2022-Q3"]
v["base_after_n"] = str(len(after_peak))
v["base_after_below"] = str(sum(1 for b_ in after_peak if b_[3] < L(b_[2])))
assert v["base_after_below"] == v["base_after_n"] == "6"
before_peak = [b_ for b_ in base if b_[0] < "2022-Q3"]
v["base_before_n"] = str(len(before_peak))
v["base_before_below"] = str(sum(1 for b_ in before_peak if b_[3] < L(b_[2])))
def usd(x):
    return ("\u2212$" + n0(-x)) if x < 0 else "$" + n0(x)


bt = ["| At or above $" + n0(OLDLINE) + " | $ per container | Four quarters on | Five quarters on |",
      "|---|---:|---:|---:|"]
for q, e_, q4, e4 in base:
    pk_mark = " (peak)" if q in ("2022-Q3", "2024-Q3") else ""
    bt.append(f"| {q[5:]} {q[:4]}{pk_mark} | ${n0(e_)} | {usd(e4)} | {usd(base5[q]) if q in base5 else chr(8211)} |")
v["table_base"] = "\n".join(bt)
write_csv("chart_base_rate.csv", ["quarter_at_or_above_line", "ocean_ebit_per_ffe_usd", "four_quarters_later",
                                   "ocean_ebit_per_ffe_four_quarters_later_usd", "five_quarters_later",
                                   "ocean_ebit_per_ffe_five_quarters_later_usd_earlier_basis"],
          [[q, f"{e_}", q4, f"{e4}", QS[QS.index(q) + 5] if q in base5 else "", f"{base5[q]}" if q in base5 else ""]
           for q, e_, q4, e4 in base])
assert all(q4 < "2026-Q1" for q, e_, q4, e4 in base)  # four-quarters-on cells are all before the depreciation change
with open(os.path.join(DATA, "chart_quarterly.csv"), newline="", encoding="utf-8") as f:
    cq = list(csv.reader(f))
write_csv("chart_quarterly.csv", cq[0] + ["forecast_line_usd_per_ffe"], [r_ + [str(L(r_[0]))] for r_ in cq[1:]])
# from the FIRST quarter of each earlier spell, five quarters on (the test's half year is four and five quarters after Q3 2026)
v["first5_1_q"], v["first5_1"] = "2022-Q2", n0(EPF["2022-Q2"])
v["first5_2_q"], v["first5_2"] = "2025-Q4", ("\u2212$" + n0(-EPF["2025-Q4"])) if EPF["2025-Q4"] < 0 else "$" + n0(EPF["2025-Q4"])
assert pruns[0][0] == "2021-Q1" and QS[QS.index("2021-Q1") + 5] == "2022-Q2" and QS[QS.index("2024-Q3") + 5] == "2025-Q4"
# the Red Sea case: closed through 2025, profit per container below the line two quarters after its peak
v["rs_plus2_q"], v["rs_plus2"] = "2025-Q1", n0(EPF["2025-Q1"])
assert EPF["2025-Q1"] < OLDLINE
# fourth quarters below third quarters, 2022-2025
v["q4_below_q3"] = str(sum(1 for y in ("2022", "2023", "2024", "2025") if EPF[y + "-Q4"] < EPF[y + "-Q3"]))
assert v["q4_below_q3"] == "4"
# a statistical benchmark with no theory: AR(1) on profit per container fitted Q1 2023 to Q3 2026, projected from Q3 2026
Qa = [q for q in QS if q >= "2023-Q1"]
xa, ya = [epf[q] for q in Qa[:-1]], [epf[q] for q in Qa[1:]]
c0, c1 = ols(xa, ya)
proj = epf["2026-Q3"]
for _ in range(5):
    proj = c0 + c1 * proj
v["ar1_5q"] = n0(proj)
# companion reading on the rate: the loaded rate at which the since-2023 fit gives the line
# refit on ONE depreciation basis: take the 2026 cut in depreciation per loaded container back out of 2026's quarters
dep_ffe = rep["dep_reduction_9m_2026"] * 1e6 / (m9(vol, "2026") * 1000)
epf_old = {q: epf[q] - (dep_ffe if q >= "2026-Q1" else 0) for q in QS}
Qf = [q for q in QS if q >= "2023-Q1"]
ao, bo = ols([rate[q] for q in Qf], [epf_old[q] for q in Qf])
v["be_old"] = n0(-ao / bo)
v["slope_old"] = f"{bo:.2f}"
res_o = [epf_old[q] - (ao + bo * rate[q]) for q in Qf]
v["be_old_sd"], v["be_old_max"] = n0(st.pstdev(res_o)), n0(max(abs(x) for x in res_o))
v["rate_at_line"] = n0((OLDLINE - ao) / bo)   # $400 on the earlier basis = $450 on the 2026 basis
ral = []
for y0 in ("2020", "2021", "2022", "2023", "2024"):
    Qy = [q for q in QS if q >= y0 + "-Q1"]
    a_, b_ = ols([rate[q] for q in Qy], [epf_old[q] for q in Qy])
    ral.append((OLDLINE - a_) / b_)
v["ral_min"], v["ral_max"] = n0(round(min(ral), -1)), n0(round(max(ral), -1))
# Maersk's own after-tax ROIC
v["roic_mae_2025"] = f"{100 * ser('Group', 'Return on invested capital after tax')['2025-Q4']:.1f}"
v["roic_mae_ltm"] = f"{100 * ser('Group', 'Return on invested capital after tax')['2026-Q3']:.1f}"
# other revenue (including hubs) per loaded container: a second congestion channel
orv = ser("Ocean", "Other revenue, including hubs")
v["orv_25q3"], v["orv_26q3"] = n0(orv["2025-Q3"] / vol["2025-Q3"] * 1000), n0(orv["2026-Q3"] / vol["2026-Q3"] * 1000)
v["orv_2022"] = n0(yr(orv, "2022") / yr(vol, "2022") * 1000)
# fleet
v["fleet_total_26q3"] = n0(ser("Ocean", "Fleet owned")["2026-Q3"] + ser("Ocean", "Fleet chartered")["2026-Q3"])
v["owned_26q3"], v["chartered_26q3"] = n0(ser("Ocean", "Fleet owned")["2026-Q3"]), n0(ser("Ocean", "Fleet chartered")["2026-Q3"])
# Logistics from the 2023 trough
ls_ic = ser("Logistics & Services", "Invested capital")
v["ls_d_ebit23"] = n0(yr(ls_ebit, "2025") - yr(ls_ebit, "2023"))
v["ls_d_ic23"] = b1(ls_ic["2025-Q4"] - ls_ic["2023-Q4"])
v["ls_inc_ret23"] = f"{100 * (yr(ls_ebit, '2025') - yr(ls_ebit, '2023')) / (ls_ic['2025-Q4'] - ls_ic['2023-Q4']):.0f}"
v["ls_inc_ret23"] = f"{100 * (yr(ls_ebit, '2025') - yr(ls_ebit, '2023')) / (ls_ic['2025-Q4'] - ls_ic['2023-Q4']):.0f}"
# fourth against third quarter, group underlying EBIT, 2022-2025, and what the guidance implies for 2026
uebit = {}
for (b_, l_), vals in D.items():
    if b_ == "Group" and l_ in ("Underlying EBIT", "Underlying EBIT3"):
        uebit.update(vals)
assert round(uebit["2026-Q3"]) == rep["underlying_ebit_q3_2026"]
def _qq(y):
    a_, b_ = uebit[y + "-Q3"], uebit[y + "-Q4"]
    if a_ > 0 and b_ < 0:   # a change across zero is not a percentage
        return f"from ${n0(a_)}m to a loss of ${n0(-b_)}m in {y}"
    return f"{100 * (b_ / a_ - 1):+.0f}% in {y}".replace("-", "\u2212")


v["q3q4_hist"] = ", ".join(_qq(y) for y in ("2020", "2021", "2022", "2023", "2024", "2025"))
v["q4_lo_m"] = n0(rep["guid_nov_ebit_lo"] * 1000 - u9)
v["q4_hi_m"] = n0(rep["guid_nov_ebit_hi"] * 1000 - u9)
v["q4_mid_m"] = n0((rep["guid_nov_ebit_lo"] + rep["guid_nov_ebit_hi"]) * 500 - u9)
v["uq3_m"] = n0(rep["underlying_ebit_q3_2026"])
v["q4_imp_lo"] = f"{100 * ((rep['guid_nov_ebit_lo'] * 1000 - u9) / rep['underlying_ebit_q3_2026'] - 1):+.0f}".replace("-", "\u2212")
v["q4_imp_hi"] = f"{100 * ((rep['guid_nov_ebit_hi'] * 1000 - u9) / rep['underlying_ebit_q3_2026'] - 1):+.0f}".replace("-", "\u2212")
# why $400: the median quarter of 2020-25; and the "back under within four quarters of the peak" finding at other lines
v["median_2025"] = n0(st.median([EPF[q] for q in QS if q < "2026-Q1"]))
rob = []
for line_ in (300, 400, 500):
    ok = all(min(EPF[QS[QS.index(pk) + k_]] for k_ in range(1, 5)) < line_ for pk in ("2022-Q3", "2024-Q3"))
    rob.append(ok)
assert all(rob)
# a cost-of-capital anchor: Ocean's pre-tax discount rate on its invested capital at Q3 2026, per loaded container
# (2025 volumes), on the earlier depreciation basis, plus the 2026 depreciation effect
coc = rep["disc_rate_ocean_pretax_2025"] / 100 * ser("Ocean", "Invested capital")["2026-Q3"] * 1e6 / (yr(vol, "2025") * 1000)
v["coc_ffe"] = n0(coc)
v["coc_ffe_new"] = n0(round(coc + dep_ffe, -1))
v["oc_ic_26q3"] = b1(ser("Ocean", "Invested capital")["2026-Q3"])
# the same on average 2025 invested capital (end-2024 and end-2025), the year whose volumes are used
oic = ser("Ocean", "Invested capital")
coc25 = rep["disc_rate_ocean_pretax_2025"] / 100 * (oic["2024-Q4"] + oic["2025-Q4"]) / 2 * 1e6 / (yr(vol, "2025") * 1000)
v["coc_ffe"] = n0(coc25)
v["coc_ffe_new"] = n0(round(coc25 + dep_ffe, -1))
v["oc_ic_25avg"] = b1((oic["2024-Q4"] + oic["2025-Q4"]) / 2)
# Terminals' rise since 2021 without the 2025 reversal
v["te_rise_ex"] = f"{100 * ((yr(te_ebit, '2025') - rep['te_reversal_q3_2025']) / yr(te_ebit, '2021') - 1):.0f}"
# Logistics: amortisation in 2024 (EBITA less EBIT), the last year the workbooks give EBITA
ebita = ser("Logistics & Services", "Profit after depreciation and impairment losses, before amortisations")
v["ls_ebita_2024"] = n0(yr(ebita, "2024"))
v["ls_amort_2024"] = n0(yr(ebita, "2024") - yr(ls_ebit, "2024"))
v["lease_int_2025"] = n0(rep["lease_interest_paid_2025"])
# operated fleet capacity (TEU) per loaded FFE in the quarter: higher when ships are tied up
cpf = {q: cap[q] / vol[q] for q in QS if q in cap}
v["cpf_26q3"], v["cpf_25q3"] = f"{cpf['2026-Q3']:.3f}", f"{cpf['2025-Q3']:.3f}"
v["cpf_2025"] = f"{st.mean([cpf[q] for q in QS if q.startswith('2025')]):.3f}"
# ---- what kind of squeeze: Maersk's own fleet, per loaded container (mechanism markers) ----
# capacity: the 2020-21 workbook calls it "average nominal fleet capacity", later workbooks "average operated";
# the four 2021 quarters are identical under both names, so they are one series
cap_nom = ser("Ocean", "Average nominal fleet capacity")
assert all(cap_nom[q] == cap[q] for q in QS if q.startswith("2021")), "capacity series do not join in 2021"
capj = {q: cap.get(q, cap_nom.get(q)) for q in QS}
fuel_t = ser("Ocean", "Bunker consumption (tonne")      # tonnes, Q1 2020 to Q4 2025
fuel_f = ser("Ocean", "Bunker consumption (FOE")        # fuel-oil-equivalent tonnes, Q1 2025 to Q3 2026
assert min(fuel_t) == "2020-Q1" and max(fuel_t) == "2025-Q4" and min(fuel_f) == "2025-Q1", (min(fuel_t), max(fuel_t), min(fuel_f))
cpb = {q: capj[q] / vol[q] for q in QS}                 # TEU of fleet per loaded FFE carried in the quarter


def fpb(q, unit):
    src = fuel_t if unit == "t" else fuel_f
    return src[q] / vol[q]                              # tonnes of fuel per loaded FFE


def yoy_cap(q):
    p_ = QS[QS.index(q) - 4]
    return 100 * (cpb[q] / cpb[p_] - 1)


def yoy_fuel(q):
    p_ = QS[QS.index(q) - 4]
    unit = "f" if q >= "2026-Q1" else "t"               # both quarters in the same unit
    return 100 * (fpb(q, unit) / fpb(p_, unit) - 1)


QM = [q for q in QS if q >= "2021-Q1"]
mech = [[q, f"{capj[q]:g}", f"{vol[q]:g}", f"{cpb[q]:.3f}", f"{yoy_cap(q):.1f}",
         f"{fuel_t[q]:g}" if q in fuel_t else "", f"{fuel_f[q]:g}" if q in fuel_f else "",
         f"{fpb(q, 'f' if q >= '2026-Q1' else 't'):.3f}", f"{yoy_fuel(q):.1f}"] for q in QM]
write_csv("chart_fleet_markers.csv", ["quarter", "avg_fleet_capacity_k_teu", "loaded_volumes_k_ffe", "capacity_teu_per_loaded_ffe",
                                       "capacity_per_loaded_ffe_change_on_year_pct", "bunker_consumption_k_tonnes",
                                       "bunker_consumption_k_foe_tonnes", "fuel_tonnes_per_loaded_ffe",
                                       "fuel_per_loaded_ffe_change_on_year_pct"], mech)
YC = {q: round(yoy_cap(q), 1) for q in QM}
YF = {q: round(yoy_fuel(q), 1) for q in QM}


def pct(x):
    return ("+" if x > 0 else ("\u2212" if x < 0 else "")) + f"{abs(x):.1f}"


for q in ("2026-Q1", "2026-Q2", "2026-Q3"):
    v[f"yc_{q[2:4]}{q[5:].lower()}"], v[f"yf_{q[2:4]}{q[5:].lower()}"] = pct(YC[q]), pct(YF[q])
c22 = [YC[q] for q in QM if q.startswith("2022")]
f24 = [YF[q] for q in QM if q.startswith("2024")]
v["yc_25q1"] = pct(YC["2025-Q1"])
v["yc22_lo"], v["yc22_hi"] = pct(min(c22)), pct(max(c22))
v["yf24_lo"], v["yf24_hi"] = pct(min(f24)), pct(max(f24))
assert min(c22) > 0 and min(f24) > 0
v["yc26_max"], v["yf26_max"] = pct(max(YC[q] for q in QM if q >= "2026")), pct(max(YF[q] for q in QM if q >= "2026"))
v["cpb_26q3"], v["cpb_25q3"] = f"{cpb['2026-Q3']:.2f}", f"{cpb['2025-Q3']:.2f}"
v["fpb_26q3"], v["fpb_25q3"] = f"{fpb('2026-Q3', 'f'):.3f}", f"{fpb('2025-Q3', 'f'):.3f}"
# lowest fuel per loaded container in the record: compare within one unit (tonnes to 2025, FOE tonnes 2025-26)
v["fpb_low_foe"] = str(min(fuel_f, key=lambda q: fuel_f[q] / vol[q]) == "2026-Q3")
assert v["fpb_low_foe"] == "True"
# 2026-Q3 FOE against the lowest quarter on the tonne basis (2020-25): FOE tonnes run 1-2% below tonnes
ov = [fuel_f[q] / fuel_t[q] for q in ("2025-Q1", "2025-Q2", "2025-Q3", "2025-Q4")]
v["foe_t_lo"], v["foe_t_hi"] = f"{100 * (1 - max(ov)):.1f}", f"{100 * (1 - min(ov)):.1f}"
qlow_t = min(fuel_t, key=lambda q: fuel_t[q] / vol[q])
v["fpb_low_t_q"], v["fpb_low_t"] = qlow_t, f"{fuel_t[qlow_t] / vol[qlow_t]:.3f}"
assert fpb("2026-Q3", "f") < fuel_t[qlow_t] / vol[qlow_t] * min(ov)
v["idle_teu_k"], v["idle_pct"], v["idle_ships"] = n0(rep["idle_teu_k_q3_2026"]), f"{rep['idle_pct_q3_2026']:.1f}", n0(rep["idle_vessels_q3_2026"])
v["bunker_cons_q3_chg"] = f"{rep['bunker_consumption_change_q3_2026_pct']:.1f}"
# 2026-Q3 Maersk's own reported changes on a year earlier, cross-checked against the workbook
assert abs(100 * (fuel_f["2026-Q3"] / fuel_f["2025-Q3"] - 1) - rep["bunker_consumption_change_q3_2026_pct"]) < 0.05
v["cap_yoy_26q3"] = f"{100 * (capj['2026-Q3'] / capj['2025-Q3'] - 1):.1f}"
v["vol_yoy_26q3"] = pct(round(100 * (vol['2026-Q3'] / vol['2025-Q3'] - 1), 1))
# volume-neutral markers: fuel burned per TEU of fleet capacity (longer or faster sailing raises it, ships waiting at
# ports lower it) and the split of capacity per container into fleet growth and volume growth
def fpc(q, unit):
    src = fuel_t if unit == "t" else fuel_f
    return src[q] / capj[q]


def yoy_fpc(q):
    p_ = QS[QS.index(q) - 4]
    unit = "f" if q >= "2026-Q1" else "t"
    return 100 * (fpc(q, unit) / fpc(p_, unit) - 1)


def yoy_s(d, q):
    return 100 * (d[q] / d[QS[QS.index(q) - 4]] - 1)


YP = {q: round(yoy_fpc(q), 1) for q in QM}
YK = {q: round(yoy_s(capj, q), 1) for q in QM}
YV = {q: round(yoy_s(vol, q), 1) for q in QM}
_hcost = ser("Ocean", "Container handling costs")
HPF = {q: _hcost[q] / vol[q] * 1000 for q in QS}       # container handling cost per loaded FFE, $
YH = {q: round(yoy_s(HPF, q), 1) for q in QM}
fl = [[q, f"{yoy_s(HPF, q):.1f}", f"{yoy_fpc(q):.1f}", f"{yoy_s(capj, q):.1f}", f"{yoy_s(vol, q):.1f}"] for q in QM]
write_csv("chart_fleet_fuel.csv", ["quarter", "handling_cost_per_loaded_ffe_change_on_year_pct", "fuel_per_teu_capacity_change_on_year_pct",
                                   "fleet_capacity_change_on_year_pct", "loaded_volumes_change_on_year_pct"], fl)
for y in ("2021", "2022", "2023", "2024", "2025"):
    hy = [YH[q] for q in QM if q.startswith(y)]
    v[f"yh{y[2:]}_min"], v[f"yh{y[2:]}_max"] = pct(min(hy)), pct(max(hy))
for q in ("2026-Q1", "2026-Q2", "2026-Q3"):
    v["yh_" + q[2:4] + q[5:].lower()] = pct(YH[q])
# the ratio split: total handling spend and loaded volumes, change on a year earlier
YS = {q: round(yoy_s(_hcost, q), 1) for q in QM}

s22 = [YS[q] for q in QM if q.startswith("2022")]; v22_ = [round(yoy_s(vol, q), 1) for q in QM if q.startswith("2022")]
v["ys22_lo"], v["ys22_hi"] = pct(min(s22)), pct(max(s22))
v["yv22_lo2"], v["yv22_hi2"] = pct(max(v22_)), pct(min(v22_))
v["ys_26q3"], v["ys_26q2"], v["ys_26q1"] = pct(YS["2026-Q3"]), pct(YS["2026-Q2"]), pct(YS["2026-Q1"])
v["ys_max_since22"] = str(YS["2026-Q3"] > max(s22))
hpf25 = sum(_hcost[q] for q in QS if q.startswith("2025")) / sum(vol[q] for q in QS if q.startswith("2025")) * 1000
v["hpf_2025"] = n0(hpf25); v["hpf_thr"] = n0(round(hpf25 * 1.05))
v["hpf_26q3_vs25"] = f"{100 * (round(HPF['2026-Q3']) / round(hpf25) - 1):.1f}"
v["hpf_max_q"] = max(QS, key=lambda q: HPF[q]); v["hpf_26q3_rec"] = str(max(QS, key=lambda q: HPF[q]) == "2026-Q3")
v["corr_hpf_epf"] = f"{st.correlation([yoy_s(HPF, q) for q in QM], [EPF[q] - EPF[QS[QS.index(q) - 4]] for q in QM]):.2f}"
v["n_under400"] = str(sum(1 for q in QS if q < "2026-Q1" and EPF[q] < 400)); v["n_2025q"] = str(sum(1 for q in QS if q < "2026-Q1"))
v["pline_half"] = n0(400 + round(dep_ffe / 2 / 5) * 5)
# APM Terminals' revenue per move, a rough tariff index: handling cost per container net of it
rpm = ser("Terminals", "Terminal revenue per move", "Revenue per move")
assert all(q in rpm for q in QS if q >= "2021-Q1"), [q for q in QS if q not in rpm]
def yoy_defl(q):
    p_ = QS[QS.index(q) - 4]
    return 100 * ((HPF[q] / rpm[q]) / (HPF[p_] / rpm[p_]) - 1)
v["rpm_26q3"], v["rpm_25q3"] = n0(rpm["2026-Q3"]), n0(rpm["2025-Q3"])
v["rpm_yoy_26q3"] = pct(round(100 * (rpm["2026-Q3"] / rpm["2025-Q3"] - 1), 1))
v["yd_26q1"], v["yd_26q2"], v["yd_26q3"] = (pct(round(yoy_defl(q), 1)) for q in ("2026-Q1", "2026-Q2", "2026-Q3"))
d22 = [round(yoy_defl(q), 1) for q in QS if q.startswith("2022")]
v["yd22_lo"], v["yd22_hi"] = pct(min(d22)), pct(max(d22))
fl2 = [[q, f"{yoy_s(HPF, q):.1f}", f"{yoy_defl(q):.1f}", f"{yoy_s(_hcost, q):.1f}", f"{yoy_s(vol, q):.1f}", f"{HPF[q]:.0f}", f"{rpm[q]:g}"] for q in QM]
write_csv("chart_handling.csv", ["quarter", "handling_cost_per_loaded_ffe_change_on_year_pct", "net_of_terminal_revenue_per_move_change_on_year_pct",
                                 "handling_spend_change_on_year_pct", "loaded_volumes_change_on_year_pct",
                                 "handling_cost_per_loaded_ffe_usd", "apm_terminals_revenue_per_move_usd"], fl2)
v["pk_fall_23q1"] = f"{100 * (1 - EPF['2023-Q1'] / EPF['2022-Q3']):.0f}"
assert YH["2022-Q4"] > 0 and YH["2023-Q1"] < 0
v["yh_max_since22"] = str(max(YH[q] for q in QM if "2023-Q1" <= q < "2026-Q3") < YH["2026-Q3"])
assert v["yh_max_since22"] == "True"   # Q3 2026's rise is the largest since 2022
for q in ("2026-Q1", "2026-Q2", "2026-Q3", "2025-Q1"):
    k_ = q[2:4] + q[5:].lower()
    v["yp_" + k_], v["yk_" + k_], v["yv_" + k_] = pct(YP[q]), pct(YK[q]), pct(YV[q])
p24 = [YP[q] for q in QM if q.startswith("2024")]
p22 = [YP[q] for q in QM if q.startswith("2022")]
p25 = [YP[q] for q in QM if q.startswith("2025")]
p26 = [YP[q] for q in QM if q >= "2026"]
v["yp24_lo"], v["yp24_hi"] = pct(min(p24)), pct(max(p24))
v["yp22_lo"], v["yp22_hi"] = pct(max(p22)), pct(min(p22))   # all falls: "from -5.9% to -9.6%"
v["yp25_lo"], v["yp25_hi"] = pct(max(p25)), pct(min(p25))
v["yp26_lo"], v["yp26_hi"] = pct(max(p26)), pct(min(p26))
assert min(p24) > 0 and max(p22) < 0 and max(p25) < 0 and max(p26) < 0
k22 = [YK[q] for q in QM if q.startswith("2022")]; v22 = [YV[q] for q in QM if q.startswith("2022")]
v["yk22_lo"], v["yk22_hi"], v["yv22_lo"], v["yv22_hi"] = pct(min(k22)), pct(max(k22)), pct(max(v22)), pct(min(v22))
assert max(v22) < 0
# capacity per loaded container in levels against Q3 2023, the last quarter before the Red Sea detour
v["cpb_23q3"] = f"{cpb['2023-Q3']:.3f}"
v["cpb_26q3_3"] = f"{cpb['2026-Q3']:.3f}"
v["cpb_vs23"] = pct(round(100 * (round(cpb['2026-Q3'], 3) / round(cpb['2023-Q3'], 3) - 1), 1))
v["cpb_21_lo"], v["cpb_21_hi"] = f"{min(cpb[q] for q in QS if q.startswith('2021')):.3f}", f"{max(cpb[q] for q in QS if q.startswith('2021')):.3f}"
# correlation of capacity per container with volumes (changes on the year), Q1 2021 to Q3 2026
v["corr_cpb_vol"] = f"{st.correlation([yoy_cap(q) for q in QM], [yoy_s(vol, q) for q in QM]):.2f}"  # unrounded changes
v["yc_21q3"] = pct(YC["2021-Q3"])
v["cfo25_b"] = f"{rep['cfo_2025'] / 1000:.1f}"
v["capex_yr_lo"], v["capex_yr_hi"] = f"{rep['capex_guid_2026_27_lo'] / 2:.1f}", f"{rep['capex_guid_2026_27_hi'] / 2:.1f}"
v["capex25_b"] = f"{-rep['capex_2025'] / 1000:.1f}"
v["fpc_26q3"] = f"{fpc('2026-Q3', 'f'):.3f}"
v["fpc_23q3"] = f"{fpc('2023-Q3', 't'):.3f}"
v["fpc_below23"] = f"{100 * (1 - round(fpc('2026-Q3', 'f'), 3) / round(fpc('2023-Q3', 't'), 3)):.1f}"
v["fpc_vs23"] = pct(round(100 * (round(fpc('2026-Q3', 'f'), 3) / round(fpc('2023-Q3', 't'), 3) - 1), 1))
assert fpc("2026-Q3", "f") / min(ov) < fpc("2023-Q3", "t")   # still lower after allowing for the unit change
bp = ser("Ocean", "Bunker price, average (USD per tonne)"); bpf = ser("Ocean", "Bunker price, average (USD per FOE")
def yoy_bp(q):
    p_ = QS[QS.index(q) - 4]
    src = bpf if q >= "2026-Q1" else bp
    return 100 * (src[q] / src[p_] - 1)
v["corr_fpc_bp"] = f"{st.correlation([yoy_bp(q) for q in QM], [yoy_fpc(q) for q in QM]):.2f}"
v["n_fpc_fall"] = str(sum(1 for q in QM if YP[q] < 0)); v["n_qm"] = str(len(QM))
v["yv_21q2"] = pct(YV["2021-Q2"])
# container handling cost per loaded FFE (a congestion marker the test reads), and its change on a year earlier
_hc = ser("Ocean", "Container handling costs")
hpf = {q: _hc[q] / vol[q] * 1000 for q in QS}
v["hpf_26q3"], v["hpf_25q3"] = n0(hpf["2026-Q3"]), n0(hpf["2025-Q3"])
v["hpf_yoy_26q3"] = pct(round(100 * (hpf["2026-Q3"] / hpf["2025-Q3"] - 1), 1))
v["hpf_yoy_22"] = ", ".join(pct(round(100 * (hpf[q] / hpf[QS[QS.index(q) - 4]] - 1), 1)) for q in QS if q.startswith("2022"))
# do logistics and terminals cushion Ocean? correlation of changes on a year earlier in EBIT ($m), Q1 2021 to Q3 2026
def dd(d, q):
    return d[q] - d[QS[QS.index(q) - 4]]
QM22 = [q for q in QM if q >= "2022-Q1"]
v["corr_ls_oc22"] = f"{st.correlation([dd(oc_ebit, q) for q in QM22], [dd(ls_ebit, q) for q in QM22]):.2f}"
v["corr_te_oc22"] = f"{st.correlation([dd(oc_ebit, q) for q in QM22], [dd(te_ebit, q) for q in QM22]):.2f}"
v["n_qm22"] = str(len(QM22))
v["rpm_maersk"] = f"{rep['apm_rev_per_move_change_q3_2026_pct']:g}"
v["corr_ls_oc"] = f"{st.correlation([dd(oc_ebit, q) for q in QM], [dd(ls_ebit, q) for q in QM]):.2f}"
v["corr_te_oc"] = f"{st.correlation([dd(oc_ebit, q) for q in QM], [dd(te_ebit, q) for q in QM]):.2f}"
# AR(1) projections on the test's basis: how many start years give a pass
# cost inflation: Q3 2026 against Q3 2024, at almost the same loaded rate (profit on the earlier depreciation basis)
v["epf_old_26q3"] = n0(round(epf["2026-Q3"] - dep_ffe))
v["epf_24q3"], v["rate_24q3"] = n0(EPF["2024-Q3"]), n0(rate["2024-Q3"])
v["cost_gap_2426"] = n0(EPF["2024-Q3"] - round(epf["2026-Q3"] - dep_ffe))
# capex guidance against the first nine months, lease repayments and payouts
v["capex_9m26"] = f"{-sum(ser('Group', 'CAPEX')[q] for q in ('2026-Q1', '2026-Q2', '2026-Q3')) / 1000:.1f}"
v["capex_left_lo"] = f"{rep['capex_guid_2026_27_lo'] - float(v['capex_9m26']):.1f}"
v["lease_rep_2025"] = f"{-rep['lease_2025'] / 1000:.1f}"
v["capex_lease_share"] = f"{100 * (rep['capex_guid_2026_27_lo'] / 2 + float(v['lease_rep_2025'])) / float(v['cfo25_b']):.0f}"
v["capex_lease_share_hi"] = f"{100 * (rep['capex_guid_2026_27_hi'] / 2 + float(v['lease_rep_2025'])) / float(v['cfo25_b']):.0f}"
v["payout_9m"] = f"{rep['dividend_paid_2026'] + rep['buyback_done_q3_2026'] / 1000:.1f}"
v["fcf_9m26_b"] = f"{rep['fcf_9m2026'] / 1000:.1f}"
v["div_lo"], v["div_hi"] = f"{rep['dividend_policy_payout_lo_pct']:g}", f"{rep['dividend_policy_payout_hi_pct']:g}"
# the after-peak pattern at other lines: every quarter at or above the line from a peak on is under it four quarters later
def after_peak_holds(line):
    for pk in ("2022-Q3", "2024-Q3"):
        end = "2023-Q4" if pk == "2022-Q3" else "2025-Q4"
        for q in QS:
            if pk <= q <= end and EPF[q] >= line and QS.index(q) + 4 < len(QS) and EPF_OLD[QS[QS.index(q) + 4]] >= line:
                return False
    return True


holds = [ln for ln in range(100, 1001, 50) if after_peak_holds(ln)]
# above the lower peak ($893) the Red Sea spell drops out of the check, so quote lines both spells reach
both = [ln for ln in holds if ln <= min(EPF["2022-Q3"], EPF["2024-Q3"])]
v["ap_lo"], v["ap_hi"] = n0(min(both)), n0(max(both))
assert holds == list(range(min(holds), max(holds) + 1, 50)), holds
v["netw_chg"], v["hand_chg"] = f"{rep['network_cost_ex_bunker_change_q3_2026_pct']:g}", f"{rep['handling_cost_change_q3_2026_pct']:g}"
nw, ch = ser("Ocean", "Network costs, excluding bunker"), ser("Ocean", "Container handling costs")
assert round(100 * (nw["2026-Q3"] / nw["2025-Q3"] - 1)) == 12 and round(100 * (ch["2026-Q3"] / ch["2025-Q3"] - 1), 1) == 9.3
# Terminals' share of the three segments' EBIT, each year
v["te_share_years"] = ", ".join(f"{100 * yr(te_ebit, y) / (yr(oc_ebit, y) + yr(ls_ebit, y) + yr(te_ebit, y)):.0f}% in {y}" for y in YEARS)
# Ocean: four quarters weaker than third, 2022-25, on profit per container
v["oc_q4_weaker"] = str(sum(1 for y in ("2022", "2023", "2024", "2025") if EPF[y + "-Q4"] < EPF[y + "-Q3"]))
# newbuild order against the operated fleet; free cash flow guidance against distributions
v["nb_share"] = f"{100 * rep['newbuild_ships'] * rep['newbuild_teu_each'] / cap['2026-Q3'] / 1000:.0f}"
# how often quarters from Q3 2023 to Q2 2026 were under the line: the base rate a pass must beat
v["calm_share"] = f"{sum(1 for q in QS if '2023-Q3' <= q <= '2026-Q2' and EPF[q] < L(q))} of {sum(1 for q in QS if '2023-Q3' <= q <= '2026-Q2')}"
# lead chart file (to the latest quarter; the test quarter is named in the title)
lead = [[q, f"{EPF[q]}", str(L(q))] for q in QS]
write_csv("chart_lead.csv", ["quarter", "ocean_ebit_per_loaded_ffe_usd", "line_usd_per_ffe"], lead)
# the AR(1) benchmark from other start years
ar = {}
for y0 in ("2020", "2021", "2022", "2023", "2024"):
    Qb = [q for q in QS if q >= y0 + "-Q1"]
    c0_, c1_ = ols([epf_old[q] for q in Qb[:-1]], [epf_old[q] for q in Qb[1:]])
    pr = epf_old["2026-Q3"]
    for _ in range(5):
        pr = c0_ + c1_ * pr
    ar[y0] = pr
v["ar1_min"], v["ar1_max"] = n0(min(ar.values())), n0(max(ar.values()))
v["ar1_22"] = n0(ar["2022"])
# the same projections on the test's (2026) depreciation basis, for the strip
v["ar1_new_23"] = n0(round(ar["2023"] + dep_ffe))
v["ar1_new_lo22"] = n0(round(min(ar[y] for y in ("2020", "2021", "2022")) + dep_ffe))
v["ar1_new_hi22"] = n0(round(max(ar[y] for y in ("2020", "2021", "2022")) + dep_ffe))
assert ar["2023"] + dep_ffe < 450 and ar["2024"] < ar["2023"] + 1e9
v["ar1_new_24"] = n0(round(ar["2024"] + dep_ffe))
# the test reads the half year: average of the four- and five-quarter projections (on the test's basis)
arh = {}
for y0 in ("2020", "2021", "2022", "2023", "2024"):
    Qb = [q for q in QS if q >= y0 + "-Q1"]
    c0_, c1_ = ols([epf_old[q] for q in Qb[:-1]], [epf_old[q] for q in Qb[1:]])
    pr, path = epf_old["2026-Q3"], []
    for _ in range(5):
        pr = c0_ + c1_ * pr
        path.append(pr)
    arh[y0] = (path[3] + path[4]) / 2 + dep_ffe
# long-run means each fit implies (earlier basis): the fits that include the Covid years revert to high means
arm = {}
for y0 in ("2020", "2021", "2022", "2023", "2024"):
    Qb = [q for q in QS if q >= y0 + "-Q1"]
    c0_, c1_ = ols([epf_old[q] for q in Qb[:-1]], [epf_old[q] for q in Qb[1:]])
    arm[y0] = c0_ / (1 - c1_)
v["arm_list"] = ", ".join("$" + n0(arm[y]) for y in ("2020", "2021", "2022", "2023", "2024"))
v["arh_list"] = ", ".join("$" + n0(arh[y]) for y in ("2020", "2021", "2022", "2023", "2024"))
v["arh_pass_n"] = str(sum(1 for y in arh if arh[y] < PLINE)); v["arh_fail_n"] = str(sum(1 for y in arh if arh[y] >= PLINE))
fuel_pf = {q: bunker[q] / vol[q] * 1000 for q in ("2024-Q3", "2026-Q3")}
v["fuel_pf_26q3"], v["fuel_pf_24q3"] = n0(fuel_pf["2026-Q3"]), n0(fuel_pf["2024-Q3"])
v["raf_26q3"], v["raf_24q3"] = n0(rate["2026-Q3"] - fuel_pf["2026-Q3"]), n0(rate["2024-Q3"] - fuel_pf["2024-Q3"])
v["fuel_gap"] = n0(round(fuel_pf["2026-Q3"]) - round(fuel_pf["2024-Q3"]))
v["nonfuel_gap"] = n0(int(v["cost_gap_2426"].replace(",", "")) - int(v["fuel_gap"].replace(",", "")))
# the fit's misses in 2026 (earlier basis) and the rate at which Q3 2026's cost level reaches the line
for q in ("2026-Q1", "2026-Q2", "2026-Q3"):
    r_ = epf_old[q] - (ao + bo * rate[q])
    v["res_" + q[2:4] + q[5:].lower()] = ("\u2212$" + n0(-r_)) if r_ < 0 else "$" + n0(r_)
v["rate_line_26cost"] = n0(round(rate["2026-Q3"] - (epf["2026-Q3"] - PLINE) / bo, -1))
v["rate_line_26cost_1"] = n0(round(rate["2026-Q3"] - (epf["2026-Q3"] - PLINE) / 1.0, -1))
v["wait_peak"], v["wait_h1"] = f"{rep['port_wait_peak_2026_hours']:.1f}", f"{rep['port_wait_h1_2026_hours']:.1f}"
_left_lo, _left_hi = rep["capex_guid_2026_27_lo"] - float(v["capex_9m26"]), rep["capex_guid_2026_27_hi"] - float(v["capex_9m26"])
v["capex_left_hi"] = f"{_left_hi:.1f}"
v["capex_5q_lo"], v["capex_5q_hi"] = f"{_left_lo / 1.25:.1f}", f"{_left_hi / 1.25:.1f}"
v["capex5_share_lo"] = f"{100 * (float(v['capex_5q_lo']) + float(v['lease_rep_2025'])) / float(v['cfo25_b']):.0f}"
v["capex5_share_hi"] = f"{100 * (float(v['capex_5q_hi']) + float(v['lease_rep_2025'])) / float(v['cfo25_b']):.0f}"
v["sens_slope"] = f"{rep['sens_rate_bn'] * 1e9 / (100 * yr(vol, '2025') * 1000):.2f}"
# per-container bridge of Ocean EBIT, Q3 2024 to Q3 2026 (2026 depreciation put back on the earlier basis)
def oc_line(*labels):
    return ser("Ocean", *labels)
_fr, _orv = oc_line("Freight revenue"), oc_line("Other revenue")
_nw, _cogs = oc_line("Network costs, excluding bunker"), oc_line("Cost of goods sold")
_oth, _ebitda = oc_line("Other income/costs"), oc_line("Profit before depreciation")
_opx = oc_line("Total operating costs")
def pf(d, q):
    return d[q] / vol[q] * 1000
def bridge_items(q):
    sga = _opx[q] - _hcost[q] - bunker[q] - _nw[q] - _cogs[q]
    da = _ebitda[q] - oc_ebit[q]
    return [("Freight revenue", pf(_fr, q)), ("Other revenue, including hubs and storage", pf(_orv, q)),
            ("Container handling", -pf(_hcost, q)), ("Fuel", -pf(bunker, q)), ("Network costs other than fuel", -pf(_nw, q)),
            ("Goods sold and other operating costs", -pf(_cogs, q)), ("Selling and administration", -sga / vol[q] * 1000),
            ("Other income and costs", pf(_oth, q)),
            ("Depreciation (earlier basis)", -(da / vol[q] * 1000 + (dep_ffe if q >= "2026-Q1" else 0)))]
b24, b26 = bridge_items("2024-Q3"), bridge_items("2026-Q3")
assert abs(sum(x for _, x in b24) - epf["2024-Q3"]) < 0.5 and abs(sum(x for _, x in b26) - epf_old["2026-Q3"]) < 0.5
# rows rounded so that they add to the change in the displayed profits ($893 to $716): largest remainder
_raw = [(n, x26 - x24) for (n, x24), (_, x26) in zip(b24, b26)]
tot = round(epf_old["2026-Q3"]) - round(epf["2024-Q3"])
_fl = [(n, math.floor(x)) for n, x in _raw]
_short = tot - sum(d for _, d in _fl)
_order = sorted(range(len(_raw)), key=lambda i: -(_raw[i][1] - math.floor(_raw[i][1])))
_add = set(_order[:_short])
rows_b = [(n, d + (1 if i in _add else 0)) for i, (n, d) in enumerate(_fl)]
assert sum(d for _, d in rows_b) == tot
bt2 = ["| Per loaded container, Q3 2024 to Q3 2026 | Change in profit |", "|---|---:|"]
for n, d in rows_b:
    bt2.append(f"| {n} | {usd(d) if d < 0 else '+$' + n0(d)} |")
bt2.append(f"| **Total** | **{usd(tot)}** |")
v["table_bridge"] = "\n".join(bt2)
v["bridge_total"] = n0(-tot)
assert abs(tot - (epf_old["2026-Q3"] - epf["2024-Q3"])) < 3, tot
write_csv("chart_cost_bridge.csv", ["item", "q3_2024_usd_per_loaded_ffe", "q3_2026_usd_per_loaded_ffe_earlier_depreciation_basis", "change_usd",
                                    "change_usd_as_shown_rounded_to_total"],
          [[n, f"{x24:.1f}", f"{x26:.1f}", f"{x26 - x24:.1f}", f"{d}"] for ((n, x24), (_, x26)), (_, d) in zip(zip(b24, b26), rows_b)])
d_ = dict(rows_b)
v["br_orv"] = n0(d_["Other revenue, including hubs and storage"]); v["br_fuel"] = n0(-d_["Fuel"])
v["br_nonfuel_cost"] = n0(-(d_["Container handling"] + d_["Network costs other than fuel"] + d_["Goods sold and other operating costs"]))
v["rate_fall_pct"] = f"{100 * (1 - float(v['rate_line_26cost'].replace(',', '')) / rate['2026-Q3']):.0f}"
v["h2_ebit_cap"] = f"{PLINE * (vol['2026-Q3'] + vol['2025-Q4']) / 1e6:.1f}"
v["oc_ebit_26q3_b"] = f"{oc_ebit['2026-Q3'] / 1000:.1f}"
Q23 = [q for q in QS if q >= "2023-Q1"]
write_csv("chart_segments_2023.csv", ["quarter", "ocean_ebit_usd_m", "terminals_ebit_usd_m", "logistics_ebit_usd_m", "group_ebit_usd_m"],
          [[q, f"{oc_ebit[q]:g}", f"{te_ebit[q]:g}", f"{ls_ebit[q]:g}", f"{g_ebit[q]:g}"] for q in Q23])
v["oc23_min_pos"], v["oc23_max"] = n0(-min(oc_ebit[q] for q in Q23)), n0(max(oc_ebit[q] for q in Q23))
v["te23_min"], v["te23_max"] = n0(min(te_ebit[q] for q in Q23)), n0(max(te_ebit[q] for q in Q23))
v["ls23_min"], v["ls23_max"] = n0(min(ls_ebit[q] for q in Q23)), n0(max(ls_ebit[q] for q in Q23))
assert min(te_ebit[q] for q in Q23) > 0 and min(ls_ebit[q] for q in Q23) > 0
# Terminals and Logistics in the quarters Ocean lost money (levels)
lq = [q for q in QS if oc_ebit[q] < 0]
v["te_lossq_min"], v["te_lossq_max"] = n0(min(te_ebit[q] for q in lq)), n0(max(te_ebit[q] for q in lq))
v["ls_lossq_min"], v["ls_lossq_max"] = n0(min(ls_ebit[q] for q in lq)), n0(max(ls_ebit[q] for q in lq))
# second-half averages of profit per container, 2020-25 (earlier basis), against $400
h2 = {y: (oc_ebit[f"{y}-Q3"] + oc_ebit[f"{y}-Q4"]) / (vol[f"{y}-Q3"] + vol[f"{y}-Q4"]) * 1000 for y in ("2020", "2021", "2022", "2023", "2024", "2025")}
v["h2_list"] = ", ".join(usd(round(h2[y])) for y in h2)
v["h2_above_n"] = str(sum(1 for y in h2 if h2[y] >= 400))
v["rate_fall_pct_1"] = f"{100 * (1 - float(v['rate_line_26cost_1'].replace(',', '')) / rate['2026-Q3']):.0f}"
# implied Q4 2026 Ocean EBIT per container, roughly: group underlying EBIT implied by guidance less Q3's logistics and terminals
_q4lo, _q4hi = float(v["q4_lo_m"].replace(",", "")), float(v["q4_hi_m"].replace(",", ""))
_lt = ls_ebit["2026-Q3"] + te_ebit["2026-Q3"]
v["q4oc_lo"], v["q4oc_hi"] = n0(round((_q4lo - _lt) / vol["2026-Q3"] * 1000, -1)), n0(round((_q4hi - _lt) / vol["2026-Q3"] * 1000, -1))
v["lt_26q3"] = n0(_lt)
_lr = ser("Group", "Repayments of lease liabilities", "Capital lease instalments")
v["lease_9m26"] = f"{-sum(_lr[q] for q in ('2026-Q1', '2026-Q2', '2026-Q3')) / 1000:.1f}"
v["lease_26_rate"] = f"{float(v['lease_9m26']) / 0.75:.1f}"
v["capex5_share26_lo"] = f"{100 * (float(v['capex_5q_lo']) + float(v['lease_26_rate'])) / float(v['cfo25_b']):.0f}"
v["capex5_share26_hi"] = f"{100 * (float(v['capex_5q_hi']) + float(v['lease_26_rate'])) / float(v['cfo25_b']):.0f}"
_raf26 = rate["2026-Q3"] - bunker["2026-Q3"] / vol["2026-Q3"] * 1000
v["raf_line_fixed"] = n0(round(_raf26 - (epf["2026-Q3"] - PLINE), -1))
v["raf_line_fit"] = n0(round(_raf26 - (epf["2026-Q3"] - PLINE) / bo, -1))
v["br_oth"] = n0(-dict(rows_b)["Other income and costs"])
v["gap_ex_oth"] = n0(-(tot - dict(rows_b)["Other income and costs"]))
v["rate_diff_2426"] = n0(rate["2026-Q3"] - rate["2024-Q3"])
v["contract_2022"] = f"{rep['contract_share_2022_pct']:g}"
v["ar1_pass_n"] = str(sum(1 for y in ar if ar[y] + dep_ffe < PLINE)); v["ar1_n"] = str(len(ar))

assert all(ar[y] < OLDLINE for y in ("2023", "2024")) and abs(ar["2022"] - OLDLINE) < 10
# calm quarters on this measure since Q3 2023 (after the Covid spell ended), Q3 2023 to Q2 2026 outside the Red Sea spell
calm_p = [q for q in QS if "2023-Q3" <= q <= "2026-Q2" and EPF[q] < L(q)]
v["pcalm_n"] = str(len(calm_p))
v["pcalm_max"], v["pcalm_max_q"] = n0(max(EPF[q] for q in calm_p)), max(calm_p, key=lambda q: EPF[q])
v["pcalm_mean"] = n0(st.mean([EPF[q] for q in calm_p]))
v["epf_2025_mean"] = n0(yr(oc_ebit, "2025") / yr(vol, "2025") * 1000)   # annual EBIT over annual loaded volume
assert all(EPF[q] < OLDLINE for q in QS if q.startswith("2025"))
v["q4_below_q3_all"] = str(sum(1 for y in ("2020", "2021", "2022", "2023", "2024", "2025") if EPF[y + "-Q4"] < EPF[y + "-Q3"]))
assert v["q4_below_q3_all"] == "4"
# Logistics: the return on the capital added since 2021
d_e = yr(ls_ebit, "2025") - yr(ls_ebit, "2021")
d_ic = ser("Logistics & Services", "Invested capital")["2025-Q4"] - ser("Logistics & Services", "Invested capital")["2021-Q4"]
v["ls_d_ebit"], v["ls_d_ic"], v["ls_inc_ret"] = n0(d_e), b1(d_ic), f"{100 * d_e / d_ic:.1f}"
v["dr_oc"], v["dr_ls"] = f"{rep['disc_rate_ocean_pretax_2025']:.1f}", f"{rep['disc_rate_ls_pretax_2025']:.1f}"
v["hr_25"], v["hr_24"] = f"{rep['ocean_headroom_2025']:.1f}", f"{rep['ocean_headroom_2024']:.1f}"
v["hr_dr"] = f"{rep['ocean_headroom_disc_change']:.1f}"
v["te_imp_46"] = n0(rep["te_impairment_2025"])
v["te_rev_108"] = n0(rep["te_reversal_q3_2025"])
# what the line means in dollars: line x the average loaded volume of the last four quarters
vol4 = st.mean([vol[q] for q in QS[-4:]])
v["pline_q_bn"] = f"{PLINE * vol4 * 1000 / 1e9:.1f}"
v["q3_26_oc_bn"] = b1(oc_ebit["2026-Q3"])
# non-fuel cost per loaded container drifts up: rate after fuel less profit per container
nfc = {q: net[q] - epf[q] for q in QS}
v["nfc_2020"] = n0(st.mean([nfc[q] for q in QS if q.startswith("2020")]))
v["nfc_2025"] = n0(st.mean([nfc[q] for q in QS if q.startswith("2025")]))
v["nfc_2026q3"] = n0(nfc["2026-Q3"])
# Maersk's own unit cost at fixed fuel prices (basis changed in 2026: "fixed energy", 2025 restated)
uc_old = ser("Ocean", "Unit cost, fixed bunker")
uc_new = ser("Ocean", "Unit cost, fixed energy")
v["uc_2020"] = n0(st.mean([uc_old[q] for q in QS if q.startswith("2020")]))
v["uc_2026q3"], v["uc_2025q3"] = n0(uc_new["2026-Q3"]), n0(uc_new["2025-Q3"])
v["uc_yoy"] = f"{100 * (uc_new['2026-Q3'] / uc_new['2025-Q3'] - 1):.1f}"
# operating profit over average invested capital (Q4 2024 and Q4 2025 ends), 2025, before tax
ic = {name: ser(name, "Invested capital") for name in ("Ocean", "Logistics & Services", "Terminals")}
for name, key in (("Ocean", "oc"), ("Logistics & Services", "ls"), ("Terminals", "te")):
    avg = (ic[name]["2024-Q4"] + ic[name]["2025-Q4"]) / 2
    v[f"roic_{key}"] = f"{100 * yr(seg[name][1], '2025') / avg:.0f}"
v["ls_ic_2021"], v["ls_ic_2025"] = b1(ic["Logistics & Services"]["2021-Q4"]), b1(ic["Logistics & Services"]["2025-Q4"])
# terminals' moves for Maersk's own Ocean segment, 2025
mv_oc = ser("Terminals", "Ocean segment")
mv_all = ser("Terminals", "Volumes (moves")
v["te_own_share"] = f"{100 * yr(mv_oc, '2025') / yr(mv_all, '2025'):.0f}"
# sensitivities per 1 per cent of 2025's average rate and volume
rate25 = yr({q: rate[q] * vol[q] for q in QS}, "2025") / yr(vol, "2025")
v["sens_rate_1pct"] = f"{rep['sens_rate_bn'] / (100 / rate25 * 100):.2f}"
v["sens_vol_1pct"] = f"{rep['sens_vol_bn'] / (100000 / (yr(vol, '2025') * 1000) * 100):.3f}"
v["sens_rate_pct"] = f"{100 * 100 / rate25:.1f}"
v["sens_vol_pct"] = f"{100 * 100000 / (yr(vol, '2025') * 1000):.1f}"
v["util"] = n0(rep["utilisation_q3_2026"])
v["dem_lo"], v["dem_hi"], v["dem_26"] = n0(rep["demand_growth_q3_2026_lo"]), n0(rep["demand_growth_q3_2026_hi"]), n0(rep["demand_growth_2026_guid"])
v["gem_rel"] = n0(rep["gemini_reliability_2025"])
v["ew_yoy"] = f"{100 * (rep["ew_rate_q3_2026"] / rep["ew_rate_q3_2025"] - 1):.0f}"; v["ew_26"], v["ew_25"] = n0(rep["ew_rate_q3_2026"]), n0(rep["ew_rate_q3_2025"])

# how much of the gap between the spot index and Maersk's average rate its East-West rate closes (percentage points)
# computed from the displayed whole percentages, so a reader can redo it
_s, _m = round(rep["scfi_yoy_q3_2026"]), round(100 * (rate["2026-Q3"] / rate["2025-Q3"] - 1))
_e = round(100 * (rep["ew_rate_q3_2026"] / rep["ew_rate_q3_2025"] - 1))
v["gap_pts"], v["ew_pts"], v["gap_left"] = str(_s - _m), str(_e - _m), str(_s - _e)
v["ew_share_gap"] = f"{100 * (_e - _m) / (_s - _m):.0f}"
v["rating_moodys"], v["rating_sp"] = rep["rating_moodys"].split(" (")[0], rep["rating_sp"].split(" (")[0]
v["q4_mid"] = f"{(rep['guid_nov_ebit_lo'] + rep['guid_nov_ebit_hi']) / 2 - u9 / 1000:.1f}"
# guidance path and balance sheet
for k_ in ("jun", "aug"):
    v[f"g_{k_}_lo"], v[f"g_{k_}_hi"] = f"{rep[f'guid_{k_}_ebit_lo']:.1f}", f"{rep[f'guid_{k_}_ebit_hi']:.1f}"
v["uq3"] = b1(rep["underlying_ebit_q3_2026"])
v["scfi_yoy"] = n0(rep["scfi_yoy_q3_2026"])
v["leases"] = b1(rep["lease_liab_noncurrent_2026q3"] + rep["lease_liab_current_2026q3"])
v["netcash_ex_leases"] = f"{rep['net_cash_ex_leases_2026q3']:.1f}"
v["capex_lo"], v["capex_hi"] = f"{rep['capex_guid_2026_27_lo']:.0f}", f"{rep['capex_guid_2026_27_hi']:.0f}"
v["fcf_guid"] = f"{rep['fcf_guid_2026']:.1f}"
v["div_paid"] = f"{rep['dividend_paid_2026']:.1f}"
v["nb_ships"], v["nb_teu"] = n0(rep["newbuild_ships"]), n0(rep["newbuild_teu_each"])
v["nb_total_m"] = f"{rep['newbuild_ships'] * rep['newbuild_teu_each'] / 1e6:.2f}"
for y in ("2022", "2023", "2024"):
    v[f"fg_{y}"] = f"{rep[f'industry_fleet_growth_{y}']:.0f}"
# 2025 FCF: Maersk's measure against CFO less CAPEX less lease repayments
v["fcf_simple_2025"] = b1(rep["cfo_2025"] + rep["capex_2025"] + rep["lease_2025"])
# ------------------------------------------------------------------ fleet
v["cap_2023q4"], v["cap_2025q4"], v["cap_2026q3"] = n0(cap["2023-Q4"]), n0(cap["2025-Q4"]), n0(cap["2026-Q3"])
v["cap_rise_23_25"] = f"{100 * (cap['2025-Q4'] / cap['2023-Q4'] - 1):.0f}"
v["vol_rise_23_25"] = f"{100 * (yr(vol, '2025') / yr(vol, '2023') - 1):.0f}"
v["fleet_growth_2025"] = f"{rep['industry_fleet_growth_2025']:.1f}"
v["fleet_growth_q3_26"] = f"{rep['industry_fleet_growth_q3_2026']:.1f}"
v["deliveries_2025"] = f"{rep['industry_deliveries_2025_m_teu']:.1f}"

# ------------------------------------------------------------------ ZIM
with open(os.path.join(DATA, "zim_quarterly.csv"), newline="", encoding="utf-8") as f:
    zim = {r["quarter"]: r for r in csv.DictReader(f)}
zr = {q: float(zim[q]["avg_freight_rate_usd_per_teu"]) for q in QZ}
zr_all = zr
# ZIM and Maersk in Q3 2026 against their Red Sea peaks (Q3 2024)
v["zim_rs_peak"], v["mae_rs_peak"] = n0(zr_all["2024-Q3"]), n0(rate["2024-Q3"])
v["rate_26q3"] = n0(rate["2026-Q3"])

zrows = []
for q in QZ:
    zrows.append([q, f"{100 * rate[q] / rate['2021-Q1']:.0f}", f"{100 * zr[q] / zr['2021-Q1']:.0f}"])
write_csv("chart_zim.csv", ["quarter", "maersk_loaded_rate_index_2021q1_100", "zim_avg_rate_index_2021q1_100"], zrows)
YY = [q for q in QZ if q >= "2022-Q1"]
prev = lambda q: f"{int(q[:4]) - 1}{q[4:]}"
v["corr_zim_yoy"] = f"{corr([rate[q] / rate[prev(q)] - 1 for q in YY], [zr[q] / zr[prev(q)] - 1 for q in YY]):.2f}"
v["n_yoy"] = str(len(YY))
zi = {q: round(100 * zr[q] / zr["2021-Q1"]) for q in QZ}
mi = {q: round(100 * rate[q] / rate["2021-Q1"]) for q in QZ}
v["zi_peak"], v["mi_peak"] = str(max(zi.values())), str(max(mi.values()))
v["zi_peak_q"], v["mi_peak_q"] = max(zi, key=zi.get), max(mi, key=mi.get)
v["zi_low"], v["mi_low"] = str(min(zi.values())), str(min(mi.values()))
v["zi_low_q"], v["mi_low_q"] = min(zi, key=zi.get), min(mi, key=mi.get)
v["zi_26q3"], v["mi_26q3"] = str(zi["2026-Q3"]), str(mi["2026-Q3"])
v["zim_yoy_26q3"] = f"{100 * (zr['2026-Q3'] / zr['2025-Q3'] - 1):.0f}"
v["mae_yoy_26q3"] = f"{100 * (rate['2026-Q3'] / rate['2025-Q3'] - 1):.0f}"
v["zim_rate_26q3"], v["zim_rate_25q3"] = n0(zr["2026-Q3"]), n0(zr["2025-Q3"])

# ------------------------------------------------------------------ assertions on words used in the text
assert all(NET[q] < LINE for q in QS if q.startswith("2025"))       # "under the line in every quarter of 2025"
assert int(v["run1_peak_to_below"]) <= 4 and int(v["run2_peak_to_below"]) <= 4   # "a year or less"
assert all(oc_ebit[q] < 0 for q in ["2025-Q4"])
assert cr > 0.95 and abs(cv) < 0.2
assert float(v["fuel_share_26"]) < 20
assert all(NET[q] < LINE for q in calm) and len(calm) >= 8

# quarter labels for the text: "2023-Q4" -> "Q4 2023"; spells "2021-Q1 to 2023-Q1" -> "Q1 2021 to Q1 2023"
def ql(q):
    return f"{q[5:]} {q[:4]}"


for k in list(v):
    if k.endswith("_q") or k in ("run1", "run2", "run3", "loss_quarters"):
        v[k] = ", ".join(" to ".join(ql(x) for x in part.split(" to ")) for part in v[k].split(", "))

# ------------------------------------------------------------------ outputs
os.makedirs(PIECE, exist_ok=True)
with open(os.path.join(PIECE, "values.json"), "w", encoding="utf-8") as f:
    json.dump(v, f, indent=1, ensure_ascii=False)
company = {
    "sector": "Container shipping and logistics, Denmark",
    "stats": [
        {"label": "Revenue", "value": f"${v['rev_2025']}bn", "note": f"{v['rev_chg_25']}% y/y".replace("-", "−")},
        {"label": "Net income", "value": f"${v['owners_2025']}bn", "note": f"{v['owners_chg_25']}% y/y, owners' share".replace("-", "−")},
        {"label": "Op. margin", "value": f"{v['ebitm_2025']}%", "note": f"{v['ebitm_chg_25']} pts y/y".replace("-", "−")},
        {"label": "Market value", "value": f"${v['mcap_q3_26']}bn", "note": f"at 30 Sep 2026, +{v['mcap_chg']}% y/y"},
    ],
    "revenue": {"labels": ["FY21", "FY25"], "values": [float(v[f"rev_{y}"]) for y in YEARS],
                "range": f"${v['rev_2021']}bn to ${v['rev_2025']}bn"},
    "mix": mix,
}
with open(os.path.join(PIECE, "company.json"), "w", encoding="utf-8") as f:
    json.dump(company, f, indent=1, ensure_ascii=False)
print(len(v), "values")

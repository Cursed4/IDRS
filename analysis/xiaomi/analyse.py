"""Xiaomi deep dive: raw CSVs (from parse.py and fetch_memory.py) -> chart CSVs, tables, values.json, company.json.

Every figure on the page is computed here from the raw files in docs/data/xiaomi/. Derived figures are computed from
the figures as displayed (rounded the way the page shows them), so a reader redoing a sum gets the page's answer.
Usage: python3 analysis/xiaomi/fetch.py && python3 analysis/xiaomi/fetch_memory.py && python3 analysis/xiaomi/parse.py
       && python3 analysis/xiaomi/analyse.py
"""
import csv, json, os, collections
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "docs", "data", "xiaomi")
CONTENT = os.path.join(ROOT, "content", "companies", "xiaomi")
os.makedirs(CONTENT, exist_ok=True)
V = {}


def r(x, d=1):
    q = Decimal(1).scaleb(-d)
    return float(Decimal(repr(float(x))).quantize(q, rounding=ROUND_HALF_UP))


def f(x, d=1, plus=False):
    x = r(x, d)
    s = "{:,.{}f}".format(abs(x), d)
    sign = "−" if x < 0 else ("+" if plus and x > 0 else "")
    return sign + s


def put(k, v):
    assert k not in V, k
    V[k] = v


def rcsv(name):
    return list(csv.DictReader(open(os.path.join(DATA, name))))


def wcsv(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(header); w.writerows(rows)


QL = lambda q: "Q%s %s" % (q[-1], q[:4])          # 2026-Q3 -> Q3 2026
QS = lambda q: "Q%s %s" % (q[-1], q[2:4])          # 2026-Q3 -> Q3 26
KEY = lambda q: q.replace("-", "").lower()          # 2026-Q3 -> 2026q3

# ---------------------------------------------------------------- quarterly lines and units
L = collections.defaultdict(dict)
for row in rcsv("raw_quarterly_lines.csv"):
    L[row["quarter"]][row["line"]] = (float(row["revenue_rmb_m"]), float(row["cost_of_sales_rmb_m"]))
U = {row["quarter"]: row for row in rcsv("raw_quarterly_units.csv")}
QS_ALL = sorted(L)
for q in QS_ALL:  # the lines add up to the reported totals
    t = L[q]["total"]
    parts = [L[q][k] for k in ["smartphones", "iot", "internet", "other", "ev_segment"] if k in L[q]]
    assert abs(sum(p[0] for p in parts) - t[0]) < 0.2 and abs(sum(p[1] for p in parts) - t[1]) < 0.2, q

phone = {}
for q in QS_ALL:
    rev, cost = L[q]["smartphones"]
    sh = float(U[q]["shipments_m"]); asp = float(U[q]["asp_rmb"])
    assert abs(rev / asp - sh) < 0.06, (q, rev / asp, sh)  # the company's ASP and shipments agree with revenue
    gp = r(rev - cost, 1)
    rpp_, cpp_ = r(rev / sh, 0), r(cost / sh, 0)
    phone[q] = {"rev": rev, "cost": cost, "gp": gp, "ship": sh, "asp": asp,
                "gm": r(100 * gp / rev, 1), "gpp": r(gp / sh, 0), "gpp1": r(gp / sh, 1), "cpp": cpp_, "rpp": rpp_}

rows = []
for q in QS_ALL:
    p = phone[q]
    rows.append([q, QS(q), "%.1f" % p["rev"], "%.1f" % p["cost"], "%.1f" % p["gp"], "%.1f" % p["ship"], "%.1f" % p["asp"],
                 "%.0f" % p["rpp"], "%.0f" % p["cpp"], "%.1f" % p["gpp1"], "%.1f" % p["gm"]])
wcsv("chart_phone_per_unit.csv", ["quarter", "label", "phone_revenue_rmb_m", "phone_cost_of_sales_rmb_m",
                                  "phone_gross_profit_rmb_m", "shipments_m", "asp_rmb_stated",
                                  "revenue_per_phone_rmb", "cost_per_phone_rmb", "gross_profit_per_phone_rmb",
                                  "gross_margin_pct"], rows)

for q in QS_ALL:
    k = KEY(q); p = phone[q]
    put("gpp_" + k, f(p["gpp1"], 1)); put("gm_" + k, f(p["gm"], 1)); put("ship_" + k, f(p["ship"], 1))
    put("cpp_" + k, f(p["cpp"], 0)); put("rpp_" + k, f(p["rpp"], 0)); put("asp_" + k, f(p["asp"], 1))


def agg(qs):
    rev = r(sum(phone[q]["rev"] for q in qs), 1); cost = r(sum(phone[q]["cost"] for q in qs), 1)
    sh = r(sum(phone[q]["ship"] for q in qs), 1); gp = r(rev - cost, 1)
    return {"rev": rev, "cost": cost, "gp": gp, "ship": sh, "gpp": r(gp / sh, 0), "gpp1": r(gp / sh, 1), "cpp": r(cost / sh, 0),
            "rpp": r(rev / sh, 0), "gm": r(100 * gp / rev, 1)}


nine = {y: agg(["%d-Q%d" % (y, i) for i in (1, 2, 3)]) for y in range(2021, 2027)}
full = {y: agg(["%d-Q%d" % (y, i) for i in (1, 2, 3, 4)]) for y in range(2021, 2026)}
for y in (2025, 2026):
    n = nine[y]
    for k in ["rev", "cost", "gp"]:
        put("n9_%s_%d" % (k, y), f(n[k] / 1000, 1))  # RMB bn, one decimal
    put("n9_ship_%d" % y, f(n["ship"], 1)); put("n9_gpp_%d" % y, f(n["gpp"], 0)); put("n9_cpp_%d" % y, f(n["cpp"], 0))
    put("n9_rpp_%d" % y, f(n["rpp"], 0)); put("n9_gm_%d" % y, f(n["gm"], 1))
a, b = nine[2025], nine[2026]
put("n9_ship_chg", f(100 * (b["ship"] - a["ship"]) / a["ship"], 1)); put("n9_ship_chg_abs", f(abs(100 * (b["ship"] - a["ship"]) / a["ship"]), 1))
put("n9_rpp_chg_rmb", f(b["rpp"] - a["rpp"], 0)); put("n9_cpp_chg_rmb", f(b["cpp"] - a["cpp"], 0))
put("n9_gpp_chg_rmb", f(b["gpp"] - a["gpp"], 0, plus=True))
put("n9_rpp_chg", f(100 * (b["rpp"] - a["rpp"]) / a["rpp"], 1)); put("n9_cpp_chg", f(100 * (b["cpp"] - a["cpp"]) / a["cpp"], 1))
put("n9_gp_chg_bn", f(r(b["gp"] / 1000, 1) - r(a["gp"] / 1000, 1), 1))
put("n9_gp_chg_pct", f(100 * (r(b["gp"] / 1000, 1) - r(a["gp"] / 1000, 1)) / r(a["gp"] / 1000, 1), 0))
# what the 2025 per-phone profit on 2026's smaller volume would give, and what 2025's volume at 2026 per-phone profit
put("n9_gp_volume_part_bn", f((b["ship"] - a["ship"]) * a["gpp"] / 1000, 1))
put("n9_gp_unit_part_bn", f((b["gpp"] - a["gpp"]) * b["ship"] / 1000, 1))
put("n9_gp_unit_part_abs", f(abs((b["gpp"] - a["gpp"]) * b["ship"] / 1000), 1))
put("n9_gp_volume_part_abs", f(abs((b["ship"] - a["ship"]) * a["gpp"] / 1000), 1))
put("n9_gp_chg_abs", f(abs(r(b["gp"] / 1000, 1) - r(a["gp"] / 1000, 1)), 1))
assert abs(((b["ship"] - a["ship"]) * a["gpp"] + (b["gpp"] - a["gpp"]) * b["ship"]) / 1000
           - (r(b["gp"] / 1000, 1) - r(a["gp"] / 1000, 1))) < 0.2
for y in range(2021, 2026):
    put("fy_gpp1_%d" % y, f(full[y]["gp"] / full[y]["ship"], 1))
    put("fy_gpp_%d" % y, f(full[y]["gpp"], 0)); put("fy_ship_%d" % y, f(full[y]["ship"], 1)); put("fy_gm_%d" % y, f(full[y]["gm"], 1))
for y in range(2021, 2025):
    put("n9_gpp_%d" % y, f(nine[y]["gpp"], 0))
# record of per-phone gross profit
gpps = [(phone[q]["gpp"], q) for q in QS_ALL]
lo, hi = min(gpps), max(gpps)
put("gpp_min", f(lo[0], 0))  # whole-renminbi in the range sentence; put("gpp_min_q", QL(lo[1])); put("gpp_max", f(hi[0], 0)); put("gpp_max_q", QL(hi[1]))
q26 = ["2026-Q1", "2026-Q2", "2026-Q3"]
put("gpp_2026_lo", f(min(phone[q]["gpp"] for q in q26), 0)); put("gpp_2026_hi", f(max(phone[q]["gpp"] for q in q26), 0))
# two-quarter averages (gross profit over shipments) over the record: how often below the fail line
PASS, FAIL = 115, 100
put("test_pass", str(PASS)); put("test_fail", str(FAIL))
pairs = []
for i in range(len(QS_ALL) - 1):
    qa, qb = QS_ALL[i], QS_ALL[i + 1]
    g = agg([qa, qb])
    pairs.append((qa, qb, g["gpp"]))
below = [p for p in pairs if p[2] < FAIL]; between = [p for p in pairs if FAIL <= p[2] < PASS]
put("pairs_n", str(len(pairs))); put("pairs_below", str(len(below))); put("pairs_between", str(len(between)))
put("pairs_below_list", ", ".join("%s–%s" % (QS(p[0]), QS(p[1])) for p in below))
wcsv("table_two_quarter_record.csv", ["first_quarter", "second_quarter", "gross_profit_per_phone_rmb"],
     [[p[0], p[1], "%.0f" % p[2]] for p in pairs])
# last four quarters' margins against every quarter from Q1 2023 to Q3 2025
last4 = ["2025-Q4", "2026-Q1", "2026-Q2", "2026-Q3"]
lo4, hi4 = min(phone[q]["gm"] for q in last4), max(phone[q]["gm"] for q in last4)
before = [phone[q]["gm"] for q in QS_ALL if "2023-Q1" <= q <= "2025-Q3"]
assert hi4 < min(before), (hi4, min(before))
put("gm_last4_lo", f(lo4, 1)); put("gm_last4_hi", f(hi4, 1)); put("gm_2023_2025_min", f(min(before), 1))
# year-on-year change in revenue and cost per phone, from the displayed per-phone figures
rows = []
for q in QS_ALL:
    qa = "%d-%s" % (int(q[:4]) - 1, q[5:])
    if q >= "2024-Q1" and qa in phone:
        u = lambda x, k: x[k] / x["ship"]
        rows.append([q, QS(q), "%.0f" % r(u(phone[q], "rev") - u(phone[qa], "rev"), 0), "%.0f" % r(u(phone[q], "cost") - u(phone[qa], "cost"), 0),
                     "%.0f" % r(u(phone[q], "gp") - u(phone[qa], "gp"), 0)])  # all three from the unrounded per-phone figures
wcsv("chart_yoy_per_phone.csv", ["quarter", "label", "revenue_per_phone_change_rmb", "cost_per_phone_change_rmb",
                                 "gross_profit_per_phone_change_rmb"], rows)
Y = {row[0]: row for row in rows}
neg = [row for row in rows if row[0] >= "2024-Q2" and row[0] <= "2026-Q2"]
assert all(float(row[4]) < 0 for row in neg) and float(Y["2026-Q3"][4]) > 0 and float(Y["2024-Q1"][4]) > 0
put("neg_run_n", ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"][len(neg)])
gaps = [abs(float(row[4])) for row in rows]
put("gap_lo", f(min(gaps), 0)); put("gap_hi", f(max(gaps), 0))
put("drpp_2025q4_abs", f(abs(float(Y["2025-Q4"][2])), 0))
for q in ["2025-Q4", "2026-Q1", "2026-Q2", "2026-Q3"]:
    put("dgpp_" + KEY(q), f(float(Y[q][4]), 0, plus=True)); put("dgpp_abs_" + KEY(q), f(abs(float(Y[q][4])), 0))
for q in ["2025-Q4", "2026-Q1", "2026-Q2", "2026-Q3"]:
    put("drpp_" + KEY(q), f(float(Y[q][2]), 0)); put("dcpp_" + KEY(q), f(float(Y[q][3]), 0))
put("gap_asp_max", f(max(abs(phone[q]["rpp"] - phone[q]["asp"]) for q in QS_ALL), 1))
# the per-phone test: two quarters against the same two quarters a year earlier
pp = {}
for i in range(len(QS_ALL) - 1):
    qa, qb = QS_ALL[i], QS_ALL[i + 1]
    g = agg([qa, qb]); pp[(qa, qb)] = g
yo = []
for (qa, qb), g in sorted(pp.items()):
    ka = ("%d-%s" % (int(qa[:4]) - 1, qa[5:]), "%d-%s" % (int(qb[:4]) - 1, qb[5:]))
    if ka in pp:
        yo.append((qa, qb, pp[ka]["gpp1"], g["gpp1"], pp[ka]["gm"], g["gm"]))
wcsv("table_two_quarter_year_on_year.csv", ["first_quarter", "second_quarter", "gpp_year_earlier_rmb", "gpp_rmb",
                                            "gm_year_earlier_pct", "gm_pct"], [[y[0], y[1], "%.1f" % y[2], "%.1f" % y[3], "%.1f" % y[4], "%.1f" % y[5]] for y in yo])
put("yo_n", str(len(yo))); put("yo_fell", str(sum(1 for y in yo if y[3] < y[2]))); put("yo_rose", str(sum(1 for y in yo if y[3] >= y[2])))
TEST_LINE = pp[("2025-Q4", "2026-Q1")]["gpp1"]; TEST_B = pp[("2026-Q2", "2026-Q3")]["gpp1"]
put("test_line", f(TEST_LINE, 1)); put("test_b", f(TEST_B, 1))
# no-change base rate: change from a Q2-Q3 pair to the following Q4-Q1 pair, applied to the latest Q2-Q3 pair
chg = []
for y_ in range(2021, 2026):
    a2, b2 = pp[("%d-Q2" % y_, "%d-Q3" % y_)]["gpp1"], pp[("%d-Q4" % y_, "%d-Q1" % (y_ + 1))]["gpp1"]
    chg.append((y_, b2 / a2 - 1))
passes = sum(1 for y_, c in chg if TEST_B * (1 + c) >= TEST_LINE)
put("nc_pass", str(passes)); put("nc_n", str(len(chg)))
put("nc_list", ", ".join("%s%%" % f(100 * c, 1, plus=True) for y_, c in chg))
ss = [(y_, pp[("%d-Q2" % y_, "%d-Q3" % y_)]["gpp1"], pp[("%d-Q2" % (y_ + 1), "%d-Q3" % (y_ + 1))]["gpp1"]) for y_ in range(2021, 2026)]
put("ss_rose", str(sum(1 for y_, a3, b3 in ss if b3 >= a3))); put("ss_n", str(len(ss)))
put("mem_band", "3.00")
# Japan's quarterly unit value against the band: every quarter since Q4 2025 and every quarter before

for k_, qq in [("pp_q223_q323", ("2023-Q2", "2023-Q3")), ("pp_q224_q324", ("2024-Q2", "2024-Q3")), ("pp_q225_q325", ("2025-Q2", "2025-Q3")), ("pp_q226_q326", ("2026-Q2", "2026-Q3")), ("pp_q424_q125", ("2024-Q4", "2025-Q1")),
               ("pp_q425_q126", ("2025-Q4", "2026-Q1"))]:
    put(k_, f(pp[qq]["gpp1"], 1)); put(k_.replace("pp_", "ppm_"), f(pp[qq]["gm"], 1))
for k_, qq in [("pp_q126_q226", ("2026-Q1", "2026-Q2")), ("pp_q125_q225", ("2025-Q1", "2025-Q2"))]:
    put(k_, f(pp[qq]["gpp1"], 1))
put("n9_gpp1_2025", f(nine[2025]["gp"] / nine[2025]["ship"], 1)); put("n9_gpp1_2026", f(nine[2026]["gp"] / nine[2026]["ship"], 1))
put("pp_q226_q326_gp", f(pp[("2026-Q2", "2026-Q3")]["gp"] / 1000, 2)); put("pp_q225_q325_gp", f(pp[("2025-Q2", "2025-Q3")]["gp"] / 1000, 2))
put("gp_q3_chg_pct", f(100 * (phone["2026-Q3"]["gp"] - phone["2025-Q3"]["gp"]) / phone["2025-Q3"]["gp"], 0))
put("gp_q3_chg_pct_abs", f(abs(100 * (phone["2026-Q3"]["gp"] - phone["2025-Q3"]["gp"]) / phone["2025-Q3"]["gp"]), 0))
put("pp_q425_q126_gp", f(pp[("2025-Q4", "2026-Q1")]["gp"] / 1000, 2))
l4 = agg(["2025-Q4", "2026-Q1", "2026-Q2", "2026-Q3"]); p4 = agg(["2024-Q4", "2025-Q1", "2025-Q2", "2025-Q3"])
put("l4_gpp", f(l4["gp"] / l4["ship"], 1)); put("p4_gpp", f(p4["gp"] / p4["ship"], 1))
put("ship_q2q3_2026", f(pp[("2026-Q2", "2026-Q3")]["ship"], 1))
# composition bound: what the phones no longer shipped must have earned a year earlier for like-for-like profit per phone to have risen
def comp(prev, cur):
    gp0 = sum(phone[q]["gp"] for q in prev); sh0 = sum(phone[q]["ship"] for q in prev)
    sh1 = sum(phone[q]["ship"] for q in cur); gpp1 = sum(phone[q]["gp"] for q in cur) / sh1
    return (gp0 - sh1 * gpp1) / (sh0 - sh1), sh0 - sh1
b_, n_ = comp(["2025-Q2", "2025-Q3"], ["2026-Q2", "2026-Q3"]); put("comp_q2q3", f(b_, 1)); put("comp_q2q3_lost", f(n_, 1))
b_, n_ = comp(["2025-Q3"], ["2026-Q3"]); put("comp_q3", f(b_, 1))
put("pp_drop_needed_pct", f(100 * (TEST_B - TEST_LINE) / TEST_B, 0))
# objection: at the Q2-Q3 2025 margin, Q2-Q3 2026 revenue per phone would carry
g25, g26 = pp[("2025-Q2", "2025-Q3")], pp[("2026-Q2", "2026-Q3")]
put("rpp_q2q3_2026", f(g26["rev"] / g26["ship"], 0)); put("gpp_at_q2q3_2025_gm", f(g25["gm"] / 100 * r(g26["rev"] / g26["ship"], 0), 0))
put("rpp_q2q3_2025", f(g25["rev"] / g25["ship"], 0)); put("cpp_q2q3_2025", f(g25["cost"] / g25["ship"], 0)); put("cpp_q2q3_2026", f(g26["cost"] / g26["ship"], 0))
put("drpp_q2q3", f(r(g26["rev"] / g26["ship"], 0) - r(g25["rev"] / g25["ship"], 0), 0)); put("dcpp_q2q3", f(r(g26["cost"] / g26["ship"], 0) - r(g25["cost"] / g25["ship"], 0), 0))
put("drpp_q2q3_pct", f(100 * (r(g26["rev"] / g26["ship"], 0) / r(g25["rev"] / g25["ship"], 0) - 1), 1)); put("dcpp_q2q3_pct", f(100 * (r(g26["cost"] / g26["ship"], 0) / r(g25["cost"] / g25["ship"], 0) - 1), 1))
put("absorbed_rmb", f(r(g25["gm"] / 100 * r(g26["rev"] / g26["ship"], 0), 0) - r(g26["gp"] / g26["ship"], 0), 0))
# the margin test: phone gross margin over two neighbouring quarters (total gross profit over total revenue)
M_HOLD, M_FAIL = full[2025]["gm"], nine[2025]["gm"]  # 10.9 (FY2025) and 11.7 (9M 2025)
put("mt_hold", f(M_HOLD, 1)); put("mt_fail", f(M_FAIL, 1))
mp = []
for i in range(len(QS_ALL) - 1):
    qa, qb = QS_ALL[i], QS_ALL[i + 1]
    g = agg([qa, qb]); mp.append((qa, qb, g["gm"], g["gpp"]))
wcsv("table_two_quarter_record.csv", ["first_quarter", "second_quarter", "gross_margin_pct", "gross_profit_per_phone_rmb"],
     [[p[0], p[1], "%.1f" % p[2], "%.0f" % p[3]] for p in mp])
lowm = [p for p in mp if p[2] < M_HOLD]; highm = [p for p in mp if p[2] >= M_FAIL]; midm = [p for p in mp if M_HOLD <= p[2] < M_FAIL]
put("mp_n", str(len(mp))); put("mp_low", str(len(lowm))); put("mp_high", str(len(highm))); put("mp_mid", str(len(midm)))
assert sum(1 for p in lowm if p[0] < "2024") == 5 and all(p[0] >= "2025-Q3" for p in lowm if p[0] >= "2024"), lowm
# base rate: a pair below the hold line followed by the next non-overlapping pair at or above the fail line
jumps = [(mp[i], mp[i + 2]) for i in range(len(mp) - 2) if mp[i][2] < M_HOLD and mp[i + 2][2] >= M_FAIL]
put("mp_jump_n", str(len(jumps))); put("mp_jump_list", "; ".join("%s–%s %.1f%% to %s–%s %.1f%%" % (QS(a_[0]), QS(a_[1]), a_[2], QS(b_[0]), QS(b_[1]), b_[2]) for a_, b_ in jumps))
put("mp_lowstart_n", str(sum(1 for i in range(len(mp) - 2) if mp[i][2] < M_HOLD)))
put("mp_low_list", ", ".join("%s–%s" % (QS(p[0]), QS(p[1])) for p in lowm))
for qa, qb in [("2024-Q4", "2025-Q1"), ("2025-Q4", "2026-Q1"), ("2025-Q2", "2025-Q3"), ("2026-Q2", "2026-Q3")]:
    g = agg([qa, qb]); put("pm_%s_%s" % (KEY(qa), KEY(qb)), f(g["gm"], 1))
# gross margin needed to return per-phone profit to 2025's level at 2026's revenue per phone
put("gm_at_2025_gpp", f(100 * a["gpp"] / b["rpp"], 1))
put("gpp_at_2025_gm", f(a["gm"] / 100 * b["rpp"], 0)); put("gpp_at_fy2025_gm", f(full[2025]["gm"] / 100 * b["rpp"], 0))
# revenue x margin decomposition of the fall in phone gross profit (displayed bn figures)
R25, R26 = a["rev"] / 1000, b["rev"] / 1000; G25, G26 = a["gp"] / 1000, b["gp"] / 1000  # unrounded
mpart = G26 - G25 / R25 * R26; rpart = G25 / R25 * (R26 - R25)
put("dec_margin_part", f(abs(mpart), 1)); put("dec_revenue_part", f(abs(rpart), 1))
assert abs(mpart + rpart - (G26 - G25)) < 1e-9
# shipments lost: the market's fall (as Xiaomi reports it, citing Omdia) against share
# (filled after the market statements are read below)
# Q4 2025 + Q1 2026: the latest Q4-plus-Q1 pair, the test's window a year earlier
g = agg(["2025-Q4", "2026-Q1"]); put("pair_q425_q126", f(g["gpp"], 0))
g = agg(["2024-Q4", "2025-Q1"]); put("pair_q424_q125", f(g["gpp"], 0))

# ---------------------------------------------------------------- business lines, nine months
names = {"smartphones": "Smartphones", "iot": "IoT and lifestyle", "internet": "Internet services",
         "other": "Other", "ev_segment": "Cars, AI and other new initiatives"}
rows, gpl = [], {}
for k in ["smartphones", "iot", "internet", "ev_segment", "other"]:
    vals = {}
    for y in (2025, 2026):
        qs = ["%d-Q%d" % (y, i) for i in (1, 2, 3)]
        rev = r(sum(L[q][k][0] for q in qs), 1); cost = r(sum(L[q][k][1] for q in qs), 1)
        vals[y] = (r(rev / 1000, 1), r((rev - cost) / 1000, 1), r(100 * (rev - cost) / rev, 1), rev)
    gpl[k] = vals
    rows.append([names[k], "%.1f" % vals[2025][1], "%.1f" % vals[2026][1], "%.1f" % (vals[2026][1] - vals[2025][1]),
                 "%.1f" % vals[2025][0], "%.1f" % vals[2026][0], "%.1f" % vals[2025][2], "%.1f" % vals[2026][2]])
wcsv("chart_gross_profit_by_line.csv", ["line", "gp_9m2025_rmb_bn", "gp_9m2026_rmb_bn", "change_rmb_bn",
                                        "revenue_9m2025_rmb_bn", "revenue_9m2026_rmb_bn", "gm_9m2025_pct", "gm_9m2026_pct"], rows)
for k, short in [("smartphones", "ph"), ("iot", "iot"), ("internet", "int"), ("ev_segment", "ev"), ("other", "oth")]:
    v = gpl[k]
    put("gp9_%s_2025" % short, f(v[2025][1], 1)); put("gp9_%s_2026" % short, f(v[2026][1], 1))
    put("gp9_%s_chg" % short, f(v[2026][1] - v[2025][1], 1, plus=True))
    put("gp9_%s_chg_abs" % short, f(abs(v[2026][1] - v[2025][1]), 1))
    put("rev9_%s_2025" % short, f(v[2025][0], 1)); put("rev9_%s_2026" % short, f(v[2026][0], 1))
    put("rev9_%s_chg" % short, f(100 * (v[2026][3] - v[2025][3]) / v[2025][3], 1, plus=True))  # unrounded millions
    put("rev9_%s_chg_abs" % short, f(abs(100 * (v[2026][3] - v[2025][3]) / v[2025][3]), 1))
    put("gm9_%s_2025" % short, f(v[2025][2], 1)); put("gm9_%s_2026" % short, f(v[2026][2], 1))
tot_chg = sum(r(gpl[k][2026][1] - gpl[k][2025][1], 1) for k in gpl)
put("gp9_total_chg", f(tot_chg, 1, plus=True))
put("gp9_total_2025", f(sum(gpl[k][2025][1] for k in gpl), 1)); put("gp9_total_2026", f(sum(gpl[k][2026][1] for k in gpl), 1))

ms = {row["quarter"]: row for row in rcsv("raw_market_share_statements.csv")}
put("shipchg_stated_2026q2", ms["2026-Q2"]["xiaomi_shipments_change_yoy_pct_as_stated"].lstrip("-"))
put("share_2025q3", ms["2025-Q3"]["xiaomi_share_pct_as_stated"]); put("share_2026q3", ms["2026-Q3"]["xiaomi_share_pct_as_stated"])
put("mkt_chg_2026q3", ms["2026-Q3"]["market_change_yoy_pct_as_stated"].lstrip("-")); put("mkt_chg_2026q2", ms["2026-Q2"]["market_change_yoy_pct_as_stated"].lstrip("-"))
lost_m, lost_s = 0.0, 0.0
for q in ["2026-Q2", "2026-Q3"]:
    qa = "%d-%s" % (int(q[:4]) - 1, q[5:])
    put("ship_chg_" + KEY(q), f(abs(100 * (phone[q]["ship"] - phone[qa]["ship"]) / phone[qa]["ship"]), 1))
    mk = float(ms[q]["market_change_yoy_pct_as_stated"]) / 100
    at_share = r(phone[qa]["ship"] * (1 + mk), 1)  # shipments had Xiaomi moved with the market
    lost = r(phone[qa]["ship"] - phone[q]["ship"], 1); mkt = r(phone[qa]["ship"] - at_share, 1)
    put("atshare_" + KEY(q), f(at_share, 1)); put("lost_" + KEY(q), f(lost, 1)); put("lostmkt_" + KEY(q), f(mkt, 1))
    lost_m += mkt; lost_s += lost
put("lost_q2q3", f(lost_s, 1)); put("lostmkt_q2q3", f(lost_m, 1)); put("lostmkt_share_pct", f(100 * r(lost_m, 1) / r(lost_s, 1), 0))

for q in ["2025-Q3", "2026-Q3"]:
    rv, cs = L[q]["internet"]; put("intgm_" + KEY(q), f(100 * (rv - cs) / rv, 1))
# ---------------------------------------------------------------- stated reasons (table of the company's own words)
reasons = {row["quarter"]: row for row in rcsv("raw_margin_statements.csv")}

# ---------------------------------------------------------------- inventories
inv = rcsv("raw_inventories.csv")
rows = []
for row in inv:
    rm = r(float(row["raw_materials_rmb_k"]) / 1e6, 1); fg = r(float(row["finished_goods_rmb_k"]) / 1e6, 1)
    tot = r(float(row["inventories_rmb_k"]) / 1e6, 1)
    rows.append([row["date"], "%s %s" % (["Mar", "Jun", "Sep", "Dec"][int(row["date"][5:7]) // 3 - 1], row["date"][2:4]),
                 "%.1f" % rm, "%.1f" % fg, "%.1f" % tot])
wcsv("chart_inventories.csv", ["date", "label", "raw_materials_rmb_bn", "finished_goods_rmb_bn", "inventories_total_rmb_bn"], rows)
I = {row[0]: row for row in rows}
for d in ["2024-12-31", "2025-09-30", "2025-12-31", "2026-03-31", "2026-06-30", "2026-09-30", "2021-09-30", "2023-09-30"]:
    k = d[:7].replace("-", "")
    put("rm_" + k, I[d][2]); put("fg_" + k, I[d][3]); put("inv_" + k, I[d][4])
put("rm_mult_9m", f(float(I["2026-09-30"][2]) / float(I["2025-12-31"][2]), 1))
put("rm_rise_9m", f(float(I["2026-09-30"][2]) - float(I["2025-12-31"][2]), 1))
rm_hist = max((float(row[2]), row[0]) for row in rows if row[0] < "2026-01-01")
put("rm_prev_max", f(rm_hist[0], 1)); put("rm_prev_max_d", rm_hist[1])
# raw materials against a quarter of phone and IoT cost of sales (Q3 2026)
c = r((L["2026-Q3"]["smartphones"][1] + L["2026-Q3"]["iot"][1]) / 1000, 1)
put("cost_ph_iot_q326", f(c, 1)); put("rm_over_cost_q326", f(float(I["2026-09-30"][2]) / c, 2))
cg = r(L["2026-Q3"]["total"][1] / 1000, 1)
put("cost_group_q326", f(cg, 1)); put("rm_over_group_cost_q326", f(float(I["2026-09-30"][2]) / cg, 1))
put("rm_202512_over_cost_q425", f(float(I["2025-12-31"][2]) / r(L["2025-Q4"]["total"][1] / 1000, 1), 2))
put("cost_group_q425", f(r(L["2025-Q4"]["total"][1] / 1000, 1), 1))
put("inv_202512_over_cost_q425", f(float([x for x in inv if x["date"] == "2025-12-31"][0]["inventories_rmb_k"]) / 1000 / L["2025-Q4"]["total"][1], 2))
seg = {row["date"]: row for row in inv}
put("wd_2026q3", f(float(seg["2026-09-30"]["inventory_writedown_rmb_k"]) / 1e6, 2))
put("wd_2025q3", f(float(seg["2025-09-30"]["inventory_writedown_rmb_k"]) / 1e6, 2))
w26, w25 = r(float(seg["2026-09-30"]["inventory_writedown_9m_rmb_k"]) / 1e6, 2), r(float(seg["2025-09-30"]["inventory_writedown_9m_rmb_k"]) / 1e6, 2)
put("wd_9m2026", f(w26, 2))
for q_, d_ in [("2026-Q2", "2026-06-30")]:
    put("wd_" + KEY(q_), f(float(seg[d_]["inventory_writedown_rmb_k"]) / 1e6, 2))
put("rm_q2_rise", f(float(I["2026-06-30"][2]) - float(I["2026-03-31"][2]), 1)); put("rm_q1_rise", f(float(I["2026-03-31"][2]) - float(I["2025-12-31"][2]), 1)); put("rm_q3_rise", f(float(I["2026-09-30"][2]) - float(I["2026-06-30"][2]), 1))
put("wd_9m2025", f(w25, 2)); put("wd_9m_chg", f(100 * (w26 - w25) / w25, 0))
put("inv_seg_201225", f(float(seg["2025-12-31"]["smartphone_aiot_segment_rmb_k"]) / 1e6, 1))
put("inv_seg_202609", f(float(seg["2026-09-30"]["smartphone_aiot_segment_rmb_k"]) / 1e6, 1))
# stock condition for the decisive window: raw materials over the quarter's group cost of sales
put("stock_line", "0.35")
# phone and home-device segment: inventories over the segment's cost of sales in the quarter
segr = []
for x in inv:
    if x["smartphone_aiot_segment_rmb_k"]:
        q_ = "%s-Q%d" % (x["date"][:4], int(x["date"][5:7]) // 3)
        c_ = sum(L[q_][k][1] for k in ["smartphones", "iot", "internet", "other"])
        segr.append((q_, float(x["smartphone_aiot_segment_rmb_k"]) / 1000 / c_))
wcsv("table_segment_stock_ratio.csv", ["quarter_end", "smartphone_aiot_inventory_over_quarter_cost_of_sales"], [[q_, "%.2f" % r(v_, 2)] for q_, v_ in segr])
SR = dict(segr)
put("seg_line", "0.90")
falls = [segr[i][1] - segr[i + 1][1] for i in range(len(segr) - 1)]
put("segr_max_fall", f(max(falls), 2)); put("segr_needed_fall", f(SR["2026-Q3"] - 0.90, 2))
pre_ = [v_ for q_, v_ in segr if "2024-Q2" <= q_ <= "2025-Q2"]
put("segr_pre_lo", f(min(pre_), 2)); put("segr_pre_hi", f(max(pre_), 2))
assert max(pre_) < 0.90
for q_ in ["2025-Q4", "2026-Q3"]:
    put("segr_" + KEY(q_), f(SR[q_], 2))
put("rm_ratio_202512", f(float([x for x in inv if x["date"] == "2025-12-31"][0]["raw_materials_rmb_k"]) / 1000 / L["2025-Q4"]["total"][1], 2))
put("rm_ratio_202609", f(float([x for x in inv if x["date"] == "2026-09-30"][0]["raw_materials_rmb_k"]) / 1000 / L["2026-Q3"]["total"][1], 2))
rr = [(float(x["raw_materials_rmb_k"]) / 1000 / L["%s-Q%d" % (x["date"][:4], int(x["date"][5:7]) // 3)]["total"][1], x["date"]) for x in inv]
pre = [(v_, d_) for v_, d_ in rr if d_ < "2026"]
put("rm_ratio_max_pre2026", f(max(pre)[0], 2)); put("rm_ratio_max_pre2026_d", max(pre)[1])
put("rm_ratio_med_2023_2025", f(sorted(v_ for v_, d_ in rr if "2023" <= d_ < "2026")[len([1 for v_, d_ in rr if "2023" <= d_ < "2026"]) // 2], 2))

# ---------------------------------------------------------------- memory chip import unit values (Japan, US customs)
mem = rcsv("raw_comtrade_memory_imports.csv") if os.path.exists(os.path.join(DATA, "raw_comtrade_memory_imports.csv")) else []
mq = collections.defaultdict(lambda: collections.defaultdict(lambda: [0.0, 0.0, 0]))
for row in mem:
    if not row["quantity_units"] or float(row["quantity_units"]) <= 0:
        continue
    y, m = int(row["period"][:4]), int(row["period"][5:7])
    q = "%d-Q%d" % (y, (m - 1) // 3 + 1)
    d = mq[row["reporter"]][q]; d[0] += float(row["value_usd"]); d[1] += float(row["quantity_units"]); d[2] += 1
memq = sorted(set(q for rep in mq for q in mq[rep] if q >= "2021-Q1"))
rows = []
for q in memq:
    vals = []
    for rep in ["Japan", "United States"]:
        d = mq[rep].get(q)
        vals.append("%.2f" % r(d[0] / d[1], 2) if d and d[2] == 3 else "")
    if any(vals):
        rows.append([q, QS(q)] + vals)
wcsv("chart_memory_unit_values.csv", ["quarter", "label", "japan_usd_per_unit", "us_usd_per_unit"], rows)
MU = {row[0]: row for row in rows}
for rep, col, short in [("Japan", 2, "jp"), ("United States", 3, "us")]:
    for q in ["2021-Q1", "2023-Q2", "2023-Q3", "2024-Q3", "2025-Q3", "2025-Q4", "2026-Q1", "2026-Q2", "2026-Q3"]:
        if q in MU and MU[q][col]:
            put("mu_%s_%s" % (short, KEY(q)), MU[q][col])
    vals = [(float(MU[q][col]), q) for q in MU if MU[q][col] and q < "2026-Q1"]
    if vals:
        put("mu_%s_min" % short, "%.2f" % min(vals)[0]); put("mu_%s_min_q" % short, QL(min(vals)[1]))
# Japan, January–June 2026 against January–June 2025 (both complete): value over units
jp = [row for row in mem if row["reporter"] == "Japan" and row["quantity_units"] and float(row["quantity_units"]) > 0]
def jpuv(a, b):
    sel = [row for row in jp if a <= row["period"] <= b]
    assert len(sel) == 6, (a, b, len(sel))
    return r(sum(float(x["value_usd"]) for x in sel) / sum(float(x["quantity_units"]) for x in sel), 2)
h25, h26 = jpuv("2025-01", "2025-06"), jpuv("2026-01", "2026-06")
put("mu_jp_h12025", "%.2f" % h25); put("mu_jp_h12026", "%.2f" % h26); put("mu_jp_h1_mult", f(h26 / h25, 1))
est = sorted(row["period"] for row in jp if row["qty_estimated"] == "True")
put("mu_jp_est", ", ".join(est) if est else "none")
def corr(x, y):
    n = len(x); mx = sum(x) / n; my = sum(y) / n
    sxy = sum((p - mx) * (q - my) for p, q in zip(x, y))
    return sxy / (sum((p - mx) ** 2 for p in x) ** 0.5 * sum((q - my) ** 2 for q in y) ** 0.5), n
for lag in (0, 1):
    xs, ym, yg = [], [], []
    for i, q in enumerate(QS_ALL):
        if i - lag < 0:
            continue
        mq = QS_ALL[i - lag]
        if mq in MU and MU[mq][2]:
            xs.append(float(MU[mq][2])); ym.append(phone[q]["gm"]); yg.append(phone[q]["gpp"])
    cm, n = corr(xs, ym); cg, _ = corr(xs, yg)
    put("corr_gm_lag%d" % lag, f(cm, 2)); put("corr_gpp_lag%d" % lag, f(cg, 2)); put("corr_n_lag%d" % lag, str(n))
us_missing = sorted(row["period"] for row in mem if row["reporter"] == "United States" and row["period"] >= "2021-01"
                    and (not row["quantity_units"] or float(row["quantity_units"]) <= 0))
put("mu_us_missing_n", str(len(us_missing)))
jp25 = [float(MU[q][2]) for q in MU if q.startswith("2025") and MU[q][2]]
put("mu_jp_2025_lo", "%.2f" % min(jp25)); put("mu_jp_2025_hi", "%.2f" % max(jp25))
def jpw(months):
    sel = [row for row in jp if row["period"] in months]
    return r(sum(float(x["value_usd"]) for x in sel) / sum(float(x["quantity_units"]) for x in sel), 2), len(sel)
v_, n_ = jpw(["2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09"]); assert n_ == 6
put("mu_jp_q2q3_2026", "%.2f" % v_)
put("mu_jp_pre2026_max", "%.2f" % max(float(MU[q][2]) for q in MU if MU[q][2] and q < "2026-Q1"))

# ---------------------------------------------------------------- group results, five years
ann = {row["period"]: row for row in rcsv("raw_annual_results.csv")}
rows = []
for y in range(2021, 2026):
    a_ = ann["FY%d" % y]
    rev = r(float(a_["revenue"]) / 1000, 1); gp = r(float(a_["gross_profit"]) / 1000, 1)
    op = r(float(a_["operating_profit"]) / 1000, 1); pr = r(float(a_["profit"]) / 1000, 1)
    adj = r(float(a_["adjusted_net_profit"]) / 1000, 1); ocf = r(float(a_["operating_cash_flow"]) / 1000, 1)
    gm_u = r(100 * float(a_["gross_profit"]) / float(a_["revenue"]), 1)  # gross profit is not shown: margin from the millions
    rows.append(["FY%d" % y, "%.1f" % rev, "%.1f" % gp, "%.1f" % gm_u, "%.1f" % op,
                 "%.1f" % r(100 * op / rev, 1), "%.1f" % pr, "%.1f" % adj, "%.1f" % ocf])
    put("fy%d_rev" % y, f(rev, 1)); put("fy%d_gp" % y, f(gp, 1)); put("fy%d_op" % y, f(op, 1)); put("fy%d_profit" % y, f(pr, 1))
    put("fy%d_adj" % y, f(adj, 1)); put("fy%d_ocf" % y, f(ocf, 1)); put("fy%d_gm" % y, f(gm_u, 1))
    put("fy%d_opm" % y, f(100 * op / rev, 1))
for lab in ["9M2025", "9M2026"]:
    a_ = ann[lab]
    rev = r(float(a_["revenue"]) / 1000, 1); gp = r(float(a_["gross_profit"]) / 1000, 1)
    op = r(float(a_["operating_profit"]) / 1000, 1); pr = r(float(a_["profit"]) / 1000, 1)
    adj = r(float(a_["adjusted_net_profit"]) / 1000, 1)
    gm_u = r(100 * float(a_["gross_profit"]) / float(a_["revenue"]), 1)
    rows.append([lab, "%.1f" % rev, "%.1f" % gp, "%.1f" % gm_u, "%.1f" % op, "%.1f" % r(100 * op / rev, 1),
                 "%.1f" % pr, "%.1f" % adj, ""])
    k = lab.lower()
    put(k + "_rev", f(rev, 1)); put(k + "_gp", f(gp, 1)); put(k + "_op", f(op, 1)); put(k + "_profit", f(pr, 1))
    put(k + "_adj", f(adj, 1)); put(k + "_gm", f(gm_u, 1)); put(k + "_opm", f(100 * op / rev, 1))
wcsv("table_five_years.csv", ["period", "revenue_rmb_bn", "gross_profit_rmb_bn", "gross_margin_pct", "operating_profit_rmb_bn",
                              "operating_margin_pct", "profit_rmb_bn", "adjusted_net_profit_rmb_bn",
                              "operating_cash_flow_rmb_bn"], rows)
T5 = {row[0]: row for row in rows}
qr = {row["quarter"]: row for row in rcsv("raw_quarterly_results.csv")}
core = {}
for y in (2025, 2026):
    op_ = float(ann["9M%d" % y]["operating_profit"]); fv_ = sum(float(qr["%d-Q%d" % (y, i)]["fair_value_gains"]) for i in (1, 2, 3))
    core[y] = r((op_ - fv_) / 1000, 1); put("core_9m%d" % y, f(core[y], 1))
put("core_chg_pct", f(abs(100 * (core[2026] - core[2025]) / core[2025]), 0))
for y in (2025, 2026):
    fv = r(sum(float(qr["%d-Q%d" % (y, i)]["fair_value_gains"]) for i in (1, 2, 3)) / 1000, 1)
    put("fv_9m%d" % y, f(fv, 1))
    put("fv_share_9m%d" % y, f(100 * fv / float(T5["9M%d" % y][4]), 0))
for y in range(2021, 2026):
    fv = r(float(ann["FY%d" % y]["fair_value_gains"]) / 1000, 1)
    put("fv_fy%d" % y, f(fv, 1))
put("fv_share_fy2025", f(100 * float(V["fv_fy2025"]) / float(T5["FY2025"][4]), 0))
put("adj_chg_9m", f(abs(100 * (float(T5["9M2026"][7]) - float(T5["9M2025"][7])) / float(T5["9M2025"][7])), 1))  # from the displayed figures
put("rev_chg_9m", f(100 * (float(T5["9M2026"][1]) - float(T5["9M2025"][1])) / float(T5["9M2025"][1]), 1))
put("gp_chg_9m_bn", f(float(T5["9M2026"][2]) - float(T5["9M2025"][2]), 1))
assert abs((float(T5["9M2026"][2]) - float(T5["9M2025"][2])) - tot_chg) < 0.25, (tot_chg,)

# ---------------------------------------------------------------- cash and debt, 2025-26
cd = {row["quarter"]: row for row in rcsv("raw_cash_and_debt.csv")}
put("ocf_9m2026", f(float(cd["2026-Q3"]["operating_cash_flow_year_to_date_rmb_k"]) / 1e6, 1))
put("ocf_9m2025", f(float(cd["2025-Q3"]["operating_cash_flow_year_to_date_rmb_k"]) / 1e6, 1))
put("ocf_q32026", f(float(cd["2026-Q3"]["operating_cash_flow_quarter_rmb_m"]) / 1000, 1))
for q in ["2025-Q3", "2025-Q4", "2026-Q1", "2026-Q2", "2026-Q3"]:
    put("cashres_" + KEY(q), cd[q]["cash_resources_rmb_bn_as_stated"]); put("debt_" + KEY(q), cd[q]["total_borrowings_rmb_bn_as_stated"])
put("cashres_chg_9m", f(float(cd["2026-Q3"]["cash_resources_rmb_bn_as_stated"]) - float(cd["2025-Q4"]["cash_resources_rmb_bn_as_stated"]), 1))
put("debt_chg_9m", f(float(cd["2026-Q3"]["total_borrowings_rmb_bn_as_stated"]) - float(cd["2025-Q4"]["total_borrowings_rmb_bn_as_stated"]), 1, plus=True))
put("ocf_9m2026_abs", f(abs(float(cd["2026-Q3"]["operating_cash_flow_year_to_date_rmb_k"]) / 1e6), 1))
put("ocf_q32026_abs", f(abs(float(cd["2026-Q3"]["operating_cash_flow_quarter_rmb_m"]) / 1000), 1))
put("inv_chg_q3", f(float(I["2026-09-30"][4]) - float(I["2026-06-30"][4]), 1))
put("ocf_ex_q32026_abs", cd["2026-Q3"]["operating_cash_flow_quarter_ex_fintech_rmb_bn_as_stated"].lstrip("-"))
put("ocf_ex_q3_over_cash_pct", f(100 * float(cd["2026-Q3"]["operating_cash_flow_quarter_ex_fintech_rmb_bn_as_stated"].lstrip("-")) / float(cd["2026-Q3"]["cash_resources_rmb_bn_as_stated"]), 0))
put("ocf_q3_over_cash_pct", f(100 * abs(float(cd["2026-Q3"]["operating_cash_flow_quarter_rmb_m"]) / 1000) / float(cd["2026-Q3"]["cash_resources_rmb_bn_as_stated"]), 0))
put("cce_202609", f(float(cd["2026-Q3"]["cash_and_equivalents_rmb_k"]) / 1e6, 1))
put("tp_202606", f(float(cd["2026-Q2"]["trade_payables_rmb_k"]) / 1e6, 1))
put("prep_202512", f(float(cd["2025-Q4"]["prepayments_and_other_receivables_rmb_k"]) / 1e6, 1))
put("prep_202609", f(float(cd["2026-Q3"]["prepayments_and_other_receivables_rmb_k"]) / 1e6, 1))
put("tp_202512", f(float(cd["2025-Q4"]["trade_payables_rmb_k"]) / 1e6, 1))
put("tp_202609", f(float(cd["2026-Q3"]["trade_payables_rmb_k"]) / 1e6, 1))
cb = {row["quarter"]: row for row in rcsv("raw_capex_buybacks_2026.csv")}
capex9 = r(sum(float(cb["2026-Q%d" % i]["capex_quarter_rmb_m"]) for i in (1, 2, 3)) / 1000, 1)
put("capex_9m2026", f(capex9, 1)); put("buyback_hkd_2026", cb["2026-Q3"]["repurchases_year_to_date_hkd_bn_as_stated"])
put("inv_inc_cf_q3", cb["2026-Q3"]["inventory_increase_cash_flow_rmb_bn_as_stated"])
put("ocf_less_capex_9m", f(-float(V["ocf_9m2026_abs"]) - capex9, 1))
put("inv_seg_ev_202512", f(float([x for x in inv if x["date"] == "2025-12-31"][0]["inventories_rmb_k"]) / 1e6 - float(V["inv_seg_201225"]), 1))
put("inv_seg_ev_202609", f(float([x for x in inv if x["date"] == "2026-09-30"][0]["inventories_rmb_k"]) / 1e6 - float(V["inv_seg_202609"]), 1))
put("inv_chg_9m", f(float(I["2026-09-30"][4]) - float(I["2025-12-31"][4]), 1))

# ---------------------------------------------------------------- the car business
evop = {row["quarter"]: float(row["operating_income_rmb_bn_as_stated"]) for row in rcsv("raw_new_initiatives_operating.csv")}
rows = []
for q in [q for q in QS_ALL if "ev_segment" in L[q] and L[q]["ev_segment"][0] > 0 and q >= "2025-Q1"]:
    rev, cost = L[q]["ev_segment"]
    dl = U[q].get("deliveries") or ""
    rows.append([q, QS(q), "%.1f" % r(rev / 1000, 1), "%.1f" % r(100 * (rev - cost) / rev, 1), dl,
                 "%.1f" % evop[q] if q in evop else ""])
wcsv("table_new_initiatives.csv", ["quarter", "label", "segment_revenue_rmb_bn", "segment_gross_margin_pct",
                                   "vehicle_deliveries", "operating_income_rmb_bn_as_stated"], rows)
for row in rows:
    k = KEY(row[0])
    put("evrev_" + k, row[2]); put("evgm_" + k, row[3])
    if row[4]:
        put("dl_" + k, "{:,}".format(int(row[4])))
    if row[5]:
        put("evop_" + k, f(float(row[5]), 1, plus=True))
dl25 = sum(int(U["2025-Q%d" % i]["deliveries"]) for i in (1, 2, 3)); dl26 = sum(int(U["2026-Q%d" % i]["deliveries"]) for i in (1, 2, 3))
put("dl_9m2025", "{:,}".format(dl25)); put("dl_9m2026", "{:,}".format(dl26)); put("dl_9m_chg", f(100 * (dl26 - dl25) / dl25, 1, plus=True))
dlfy25 = dl25 + int(U["2025-Q4"]["deliveries"]); put("dl_fy2025", "{:,}".format(dlfy25))
put("dl_target_2026", "550,000"); put("dl_needed_q4", "{:,}".format(550000 - dl26))
put("dl_best_q", "{:,}".format(max(int(U[q]["deliveries"]) for q in U if U[q].get("deliveries"))))
put("dl_needed_mult", f((550000 - dl26) / max(int(U[q]["deliveries"]) for q in U if U[q].get("deliveries")), 1))
put("evop_9m2026", f(abs(sum(evop["2026-Q%d" % i] for i in (1, 2, 3))), 1)); put("evop_fy2025", f(evop["FY2025"], 1))
evasp = {q: int(U[q]["ev_asp_rmb"]) for q in U if U[q].get("ev_asp_rmb")}
put("evasp_2025q3", "{:,}".format(evasp["2025-Q3"])); put("evasp_2026q2", "{:,}".format(evasp["2026-Q2"]))

# ---------------------------------------------------------------- Samsung, the rival with its own memory unit
sam = {row["quarter"]: row for row in rcsv("raw_samsung_quarterly.csv")}
rows = []
for q in sorted(sam):
    s = sam[q]
    rows.append([q, QS(q), s["mx_nw_sales_krw_tn"], s["mx_nw_operating_profit_krw_tn"], s["memory_sales_krw_tn"],
                 "%.1f" % r(100 * float(s["mx_nw_operating_profit_krw_tn"]) / float(s["mx_nw_sales_krw_tn"]), 1)])
wcsv("table_samsung.csv", ["quarter", "label", "mx_nw_sales_krw_tn", "mx_nw_operating_profit_krw_tn", "memory_sales_krw_tn",
                           "mx_nw_operating_margin_pct"], rows)
S = {row[0]: row for row in rows}
for q in ["2024-Q3", "2024-Q4", "2025-Q1", "2025-Q2", "2025-Q3", "2025-Q4", "2026-Q1", "2026-Q2", "2026-Q3"]:
    k = KEY(q)
    put("sam_mxop_" + k, f(float(S[q][3]), 1)); put("sam_mxs_" + k, f(float(S[q][2]), 1)); put("sam_mem_" + k, f(float(S[q][4]), 1))
    put("sam_mxm_" + k, f(float(S[q][5]), 1))
put("sam_mem_mult", f(float(S["2026-Q3"][4]) / float(S["2025-Q3"][4]), 1))
s9 = lambda y, c: sum(float(S["%d-Q%d" % (y, i)][c]) for i in (1, 2, 3))
put("sam_mxop_9m2025", f(s9(2025, 3), 1)); put("sam_mxop_9m2026", f(s9(2026, 3), 1))
put("sam_mxs_9m2025", f(s9(2025, 2), 1)); put("sam_mxs_9m2026", f(s9(2026, 2), 1))

# ---------------------------------------------------------------- market value and the company card
mv = rcsv("raw_market_value.csv")[0]
mvb = r(float(mv["market_value_hkd_m"]) / 1000, 0)
put("mv_hkd_bn", f(mvb, 0)); put("price_hkd", mv["close_hkd"]); put("shares_bn", f(int(mv["shares_total"]) / 1e9, 2))
fy = {y: ann["FY%d" % y] for y in range(2021, 2026)}
rev25, rev24 = r(float(fy[2025]["revenue"]) / 1000, 1), r(float(fy[2024]["revenue"]) / 1000, 1)
pr25, pr24 = r(float(fy[2025]["profit"]) / 1000, 1), r(float(fy[2024]["profit"]) / 1000, 1)
opm25 = r(100 * r(float(fy[2025]["operating_profit"]) / 1000, 1) / rev25, 1)
opm24 = r(100 * r(float(fy[2024]["operating_profit"]) / 1000, 1) / rev24, 1)
mix = {k: sum(L["2025-Q%d" % i][k][0] for i in (1, 2, 3, 4)) for k in ["smartphones", "iot", "internet", "other", "ev_segment"]}
tot = sum(mix.values())
pct = {k: int(r(100 * v / tot, 0)) for k, v in mix.items()}
company = {
    "sector": "Phones, home devices, internet services and electric cars, China",
    "stats": [
        {"label": "Revenue", "value": "RMB %.0fbn" % rev25, "note": "FY25, %s%% y/y" % f(100 * (rev25 - rev24) / rev24, 1, plus=True)},
        {"label": "Net income", "value": "RMB %.1fbn" % pr25, "note": "FY25, profit for the year, %s%% y/y" % f(100 * (pr25 - pr24) / pr24, 1, plus=True)},
        {"label": "Op. margin", "value": "%.1f%%" % opm25, "note": "FY25, %s pts y/y" % f(opm25 - opm24, 1, plus=True)},
        {"label": "Market value", "value": "HK$%sbn" % f(mvb, 0), "note": "18 Dec 2026, class A and B shares at the class B price"},
    ],
    "revenue": {"labels": ["FY21", "FY25"], "values": [r(float(fy[y]["revenue"]) / 1000, 0) for y in range(2021, 2026)],
                "range": "RMB %.0fbn to RMB %.0fbn" % (r(float(fy[2021]["revenue"]) / 1000, 0), r(float(fy[2025]["revenue"]) / 1000, 0))},
    "mix": [{"name": "phones", "pct": pct["smartphones"]}, {"name": "IoT, home", "pct": pct["iot"]},
            {"name": "cars, AI", "pct": pct["ev_segment"]}, {"name": "internet, other", "pct": pct["internet"] + pct["other"]}],
}
assert sum(m["pct"] for m in company["mix"]) == 100, company["mix"]
for m in company["mix"]:
    put("mix25_" + m["name"].split(",")[0].replace(" ", ""), str(m["pct"]))
put("fy2025_rev_chg", f(100 * (rev25 - rev24) / rev24, 1, plus=True)); put("fy2025_rev_chg_abs", f(100 * (rev25 - rev24) / rev24, 1))

json.dump(V, open(os.path.join(CONTENT, "values.json"), "w"), indent=1, ensure_ascii=False, sort_keys=True)
json.dump(company, open(os.path.join(CONTENT, "company.json"), "w"), indent=1, ensure_ascii=False)
print(len(V), "values")

#!/usr/bin/env python3
"""Do remittances cushion a country when its currency falls?

Reads the raw files in docs/data/remittances-and-currency-falls/ (written by fetch.py) and writes the chart
and table CSVs next to them, plus content/analyses/remittances-and-currency-falls/values.json.
Python standard library only. Run from the repository root:

    python analysis/remittances-and-currency-falls/analyse.py

Design.
- Remittances: personal transfers plus compensation of employees received, US$, quarterly (IMF BOP).
  Every comparison uses four-quarter sums, so seasons cancel.
- Exchange rate: the quarter's average of the IMF's monthly average rates, domestic currency per US$.
- A sharp fall: a quarter in which the currency's dollar value is at least 20% below its value four quarters
  earlier. Only the first such quarter counts as the event quarter; another event in the same country needs
  eight quarters in a row with no such fall first.
- Sample: events from 2006 Q1 (four quarters of base data are needed) in economies whose remittances were at
  least 2% of GDP (IMF WEO, US$) in the year before the event's year, with remittance data for every window.
- The year before: the four quarters before the event quarter. The year after: the event quarter and the three
  after it. The second year: the four quarters after that.
- Comparison: the median change over the same quarters of every other economy in the file with data for both
  windows. "Excess growth" is the country's change less that median, in percentage points.
- Purchasing power at home: remittances times the exchange rate, divided by the consumer price index.
"""
import csv
import json
import math
import os
import random
import statistics as st
from collections import defaultdict

SLUG = "remittances-and-currency-falls"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")
TH, MINSH, GAP = 0.20, 2.0, 8
CLUSTERS = [("2008-Q4", "2009-Q4"), ("2014-Q3", "2016-Q1")]
V = {}


def put(k, v):
    V[k] = v


def r1(x):
    return round(x + 1e-12, 1) if x >= 0 else -round(-x + 1e-12, 1)


def f1(x, plus=False):
    s = f"{abs(r1(x)):.1f}"
    return ("+" if plus and r1(x) > 0 else "−" if r1(x) < 0 else "") + s


def write_csv(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def read(name):
    with open(os.path.join(DATA, name), newline="") as f:
        return list(csv.DictReader(f))


# ---------- load ----------
NAMES = {r["code"]: r["name"] for r in read("raw_imf_country_names.csv")}
SHORT = {"EGY": "Egypt", "TJK": "Tajikistan", "KGZ": "Kyrgyzstan", "MDA": "Moldova", "UKR": "Ukraine",
         "GEO": "Georgia", "AZE": "Azerbaijan", "ARM": "Armenia", "PAK": "Pakistan", "LKA": "Sri Lanka",
         "NGA": "Nigeria", "GHA": "Ghana", "HTI": "Haiti", "LSO": "Lesotho", "LBN": "Lebanon", "LBR": "Liberia",
         "SRB": "Serbia", "POL": "Poland", "MEX": "Mexico", "UGA": "Uganda", "MNG": "Mongolia", "BLR": "Belarus",
         "SWZ": "Eswatini", "MDG": "Madagascar", "KIR": "Kiribati", "HUN": "Hungary", "UZB": "Uzbekistan",
         "MMR": "Myanmar", "BDI": "Burundi", "ZWE": "Zimbabwe", "FJI": "Fiji", "SUR": "Suriname", "GMB": "The Gambia",
         "BGD": "Bangladesh", "VEN": "Venezuela", "BOL": "Bolivia", "IND": "India", "PHL": "Philippines"}
PT, CE = defaultdict(dict), defaultdict(dict)
for r in read("raw_imf_bop_remittances.csv"):
    (PT if r["indicator"] == "D752_S1W" else CE)[r["country"]][r["quarter"]] = float(r["usd"])
# a quarter needs personal transfers; compensation of employees is added where reported
REM = {c: {t: v + CE[c].get(t, 0.0) for t, v in PT[c].items()} for c in PT}
ERM = defaultdict(dict)
for r in read("raw_imf_er_monthly.csv"):
    ERM[r["country"]][r["month"]] = float(r["lcu_per_usd"])
CPI = defaultdict(dict)
for r in read("raw_imf_cpi_quarterly.csv"):
    CPI[r["country"]][r["quarter"]] = float(r["cpi_index"])
GDP = {(r["country"], int(r["year"])): float(r["gdp_usd"]) for r in read("raw_imf_weo_gdp_usd.csv")}
PREM = defaultdict(dict)
for r in read("raw_imf_cper_premium.csv"):
    PREM[r["country"]][r["month"]] = float(r["premium_pct"])

Q = [f"{y}-Q{q}" for y in range(2004, 2027) for q in range(1, 5)]
IX = {t: i for i, t in enumerate(Q)}
LASTQ = max(t for c in REM for t in REM[c])


def months(t):
    y, q = t.split("-Q")
    return [f"{y}-M{3 * (int(q) - 1) + k:02d}" for k in (1, 2, 3)]


def qer(c, t):
    v = [ERM[c].get(m) for m in months(t)]
    return sum(v) / 3 if all(v) else None


QE = {c: {t: qer(c, t) for t in Q if qer(c, t)} for c in REM}


def s4(d, i):
    if i < 3 or i >= len(Q):
        return None
    v = [d.get(Q[j]) for j in range(i - 3, i + 1)]
    return sum(v) if all(x is not None for x in v) else None


def real_series(c):
    out = {}
    for t, x in REM[c].items():
        e, p = QE[c].get(t), CPI[c].get(t)
        if e and p:
            out[t] = x * e / p
    return out


REAL = {c: real_series(c) for c in REM}


def growth(d, a, b):
    """Change from the four quarters ending at index a to the four ending at index b."""
    x, y = s4(d, a), s4(d, b)
    return y / x - 1 if x and y and x > 0 and y > 0 else None


def med_others(a, b, ex):
    g = [growth(REM[c], a, b) for c in REM if c != ex]
    g = [x for x in g if x is not None]
    return st.median(g), len(g)


def share(c, y):
    v = [REM[c].get(f"{y}-Q{k}") for k in range(1, 5)]
    g = GDP.get((c, y))
    return sum(v) / g * 100 if all(x is not None for x in v) and g and y <= 2025 else None


def events(th=TH, gap=GAP):
    out = []
    for c in REM:
        e, last = QE[c], -99
        for t in Q:
            i = IX[t]
            if i < 4 or t not in e or Q[i - 4] not in e:
                continue
            f = e[Q[i - 4]] / e[t] - 1
            if f <= -th:
                if i - last > gap:
                    out.append((c, t, f))
                last = i
    return out


def in_cluster(t):
    return any(a <= t <= b for a, b in CLUSTERS)


def sample(th=TH, minsh=MINSH, horizon=3, start="2006-Q1"):
    res = []
    for c, t, f in events(th):
        if t < start:
            continue
        i = IX[t]
        sh = share(c, int(t[:4]) - 1)
        if sh is None or sh < minsh:
            continue
        a, b = i - 1, i + horizon
        g = growth(REM[c], a, b)
        if g is None:
            continue
        m, n = med_others(a, b, c)
        gp = growth(REM[c], i - 5, i - 1)
        mp = med_others(i - 5, i - 1, c)[0] if gp is not None else None
        rr = growth(REAL[c], a, b)
        res.append(dict(c=c, t=t, fall=f, sh=sh, g=g, m=m, n=n, ex=g - m, real=rr,
                        pre=gp, mpre=mp, exp=(gp - mp) if gp is not None else None, cl=in_cluster(t)))
    return res


def sign_p(k, n):
    """Two-sided sign test."""
    tail = sum(math.comb(n, j) for j in range(0, min(k, n - k) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def boot_ci(xs, reps=20000, seed=42):
    rnd = random.Random(seed)
    ms = sorted(st.median(rnd.choices(xs, k=len(xs))) for _ in range(reps))
    return ms[int(0.025 * reps)], ms[int(0.975 * reps) - 1]


# ---------- main sample ----------
S1 = sample()                    # year after
S2 = {(r["c"], r["t"]): r for r in sample(horizon=7)}   # second year (four quarters ending t+7 against t-1)
n = len(S1)
put("n", n)
put("n_countries", len({r["c"] for r in S1}))
put("first_event", min(r["t"] for r in S1).replace("-", " "))
put("last_event", max(r["t"] for r in S1).replace("-", " "))
put("last_quarter", LASTQ.replace("-", " "))
ex1 = [r["ex"] * 100 for r in S1]
put("ex1_med", f1(st.median(ex1)))
put("ex1_med_abs", f"{abs(r1(st.median(ex1))):.1f}")
k1 = sum(x > 0 for x in ex1)
put("ex1_pos", k1)
put("ex1_neg", n - k1)
put("ex1_p", f"{sign_p(k1, n):.2f}")
lo, hi = boot_ci(ex1)
put("ex1_ci", f"{f1(lo)} to {f1(hi, True)}")
put("g1_med", f1(st.median([r["g"] * 100 for r in S1]), True))
put("m1_med", f1(st.median([r["m"] * 100 for r in S1]), True))
put("ex1_min", f1(min(ex1)))
put("ex1_max", f1(max(ex1), True))
# second year
S2l = [S2[(r["c"], r["t"])] for r in S1 if (r["c"], r["t"]) in S2]
ex2 = [r["ex"] * 100 for r in S2l]
put("n2", len(S2l))
put("ex2_med", f1(st.median(ex2), True))
k2 = sum(x > 0 for x in ex2)
put("ex2_pos", k2)
put("ex2_p", f"{sign_p(k2, len(ex2)):.2f}")
lo2, hi2 = boot_ci(ex2)
put("ex2_ci", f"{f1(lo2)} to {f1(hi2, True)}")
# the year before
pre = [r["exp"] * 100 for r in S1 if r["exp"] is not None]
put("n_pre", len(pre))
put("pre_med", f1(st.median(pre)))
put("pre_pos", sum(x > 0 for x in pre))
# purchasing power
rl = [r["real"] * 100 for r in S1 if r["real"] is not None]
put("n_real", len(rl))
put("real_med", f1(st.median(rl), True))
put("real_pos", sum(x > 0 for x in rl))
put("fall_med", f1(-st.median([r["fall"] * 100 for r in S1])))

# ---------- the same statistic in ordinary quarters (placebo) ----------
# every country-quarter in the same economies, at least 8 quarters from any of their 20% falls
evq = defaultdict(set)
for c, t, f in events():
    for j in range(IX[t] - 8, IX[t] + 12):
        evq[c].add(j)
plc = []
for c in {r["c"] for r in S1}:
    for i in range(IX["2006-Q1"], len(Q) - 3):
        if i in evq[c]:
            continue
        g = growth(REM[c], i - 1, i + 3)
        if g is None:
            continue
        plc.append(g - med_others(i - 1, i + 3, c)[0])
plc = [x * 100 for x in plc]
put("plc_n", len(plc))
put("plc_med", f1(st.median(plc), True))
put("plc_pos_pct", f"{100 * sum(x > 0 for x in plc) / len(plc):.0f}")

# ---------- two other yardsticks ----------
# (a) only other economies where remittances were at least 2% of GDP in the year before the event's year
def med_dep(a, b, ex, y):
    g = [growth(REM[c], a, b) for c in REM if c != ex and (share(c, y) or 0) >= MINSH]
    g = [x for x in g if x is not None]
    return st.median(g)
exd = [(r["g"] - med_dep(IX[r["t"]] - 1, IX[r["t"]] + 3, r["c"], int(r["t"][:4]) - 1)) * 100 for r in S1]
put("exd_med", f1(st.median(exd)))
put("exd_pos", sum(x > 0 for x in exd))
# (b) each country's own normal: its median excess growth in ordinary quarters (as in the placebo below)
evq0 = defaultdict(set)
for c, t, f in events():
    for j in range(IX[t] - 8, IX[t] + 12):
        evq0[c].add(j)
own = {}
for c in {r["c"] for r in S1}:
    xs = []
    for i in range(IX["2006-Q1"], len(Q) - 3):
        if i in evq0[c]:
            continue
        g = growth(REM[c], i - 1, i + 3)
        if g is not None:
            xs.append(g - med_others(i - 1, i + 3, c)[0])
    own[c] = st.median(xs) if len(xs) >= 8 else None
exo = [(r["ex"] - own[r["c"]]) * 100 for r in S1 if own[r["c"]] is not None]
put("exo_n", len(exo))
put("exo_med", f1(st.median(exo)))
put("exo_pos", sum(x > 0 for x in exo))

# ---------- robustness grid ----------
grid = []
for th in (0.15, 0.20, 0.25, 0.30):
    for ms in (1.0, 2.0, 5.0):
        a = sample(th, ms, 3)
        b = sample(th, ms, 7)
        e1 = [r["ex"] * 100 for r in a]
        e2 = [r["ex"] * 100 for r in b]
        grid.append((f"{int(th * 100)}%", f"{ms:.0f}%", len(a), f1(st.median(e1)), sum(x > 0 for x in e1),
                     len(b), f1(st.median(e2), True), sum(x > 0 for x in e2)))
write_csv("table_robustness.csv", ["fall_at_least", "remittances_at_least_pct_gdp", "n_year1", "median_excess_year1_pp",
                                   "rose_faster_year1", "n_year2", "median_excess_year2_pp", "rose_faster_year2"], grid)
y1meds = [float(g[3].replace("−", "-")) for g in grid]
put("grid_y1_lo", f1(min(y1meds)))
put("grid_y1_hi", f1(max(y1meds), True) if max(y1meds) > 0 else f1(max(y1meds)))
put("grid_y1_allneg", all(x < 0 for x in y1meds))
y2meds = [float(g[6].replace("−", "-")) for g in grid]
put("grid_y2_lo", f1(min(y2meds), True))
put("grid_y2_hi", f1(max(y2meds), True))
put("grid_n", len(grid))
put("grid_y2_neg", sum(x < 0 for x in y2meds))

# ---------- rival: falls that came with world shocks ----------
nc = [r for r in S1 if not r["cl"]]
cl = [r for r in S1 if r["cl"]]
put("n_cl", len(cl))
put("n_nc", len(nc))
put("cl_med", f1(st.median([r["ex"] * 100 for r in cl])))
put("nc_med", f1(st.median([r["ex"] * 100 for r in nc])))
put("nc_pos", sum(r["ex"] > 0 for r in nc))
put("cl_pos", sum(r["ex"] > 0 for r in cl))

# ---------- the per-event table and the lead chart ----------
rows = []
for r in sorted(S1, key=lambda r: r["ex"]):
    r2 = S2.get((r["c"], r["t"]))
    rows.append((SHORT.get(r["c"], NAMES.get(r["c"], r["c"])), r["c"], r["t"], f"{-r['fall'] * 100:.1f}", f"{r['sh']:.1f}",
                 f"{r['g'] * 100:.1f}", f"{r['m'] * 100:.1f}", f"{r['ex'] * 100:.1f}",
                 f"{r2['ex'] * 100:.1f}" if r2 else "", f"{r['real'] * 100:.1f}" if r["real"] is not None else "",
                 "yes" if r["cl"] else "no"))
write_csv("table_events.csv", ["country", "code", "event_quarter", "fall_in_dollar_value_pct", "remittances_pct_gdp_year_before",
                               "remittance_change_year1_pct", "others_median_change_pct", "excess_year1_pp", "excess_year2_pp",
                               "purchasing_power_change_year1_pct", "in_world_shock_window"], rows)

# lead: distribution of excess growth in the year after, counts by band
bands = [(-1e9, -20, "Below −20"), (-20, -10, "−20 to −10"), (-10, 0, "−10 to 0"), (0, 10, "0 to 10"), (10, 20, "10 to 20"), (20, 1e9, "Above 20")]
lead = []
for a, b, lab in bands:
    c1 = sum(a <= x < b for x in ex1)
    c2 = sum(a <= x < b for x in ex2)
    lead.append((lab, c1, c2))
write_csv("chart_lead_distribution.csv", ["excess_growth_pp", "first_year", "second_year"], lead)
assert sum(x[1] for x in lead) == n and sum(x[2] for x in lead) == len(ex2)
put("lead_below_m10", lead[0][1] + lead[1][1])
put("lead_above_10", lead[4][1] + lead[5][1])

# medians chart: own change, others' change, purchasing power
mrows = [("Year before the fall", f"{st.median([r['pre'] * 100 for r in S1 if r['pre'] is not None]):.1f}",
          f"{st.median([r['mpre'] * 100 for r in S1 if r['pre'] is not None]):.1f}"),
         ("Year after", f"{st.median([r['g'] * 100 for r in S1]):.1f}", f"{st.median([r['m'] * 100 for r in S1]):.1f}"),
         ("Over two years", f"{st.median([r['g'] * 100 for r in S2l]):.1f}", f"{st.median([r['m'] * 100 for r in S2l]):.1f}")]
write_csv("chart_medians.csv", ["window", "countries_whose_currency_fell", "other_economies_same_quarters"], mrows)
put("pre_g_med", f1(float(mrows[0][1]), True))
put("pre_m_med", f1(float(mrows[0][2]), True))
put("y2_g_med", f1(float(mrows[2][1]), True))
put("y2_m_med", f1(float(mrows[2][2]), True))

# ---------- Egypt, quarterly ----------
eg = []
for t in Q:
    if t < "2015-Q1" or t not in REM["EGY"]:
        continue
    eg.append((t, f"{REM['EGY'][t] / 1e9:.2f}", f"{QE['EGY'][t]:.2f}" if t in QE["EGY"] else ""))
write_csv("chart_egypt.csv", ["quarter", "remittances_usd_bn", "egp_per_usd"], eg)
e = {t: float(v) for t, v, _ in eg}
put("egy_2022q2", f"{e['2022-Q2']:.2f}")
put("egy_2023q3", f"{e['2023-Q3']:.2f}")
put("egy_2026q1", f"{e['2026-Q1']:.2f}")
put("egy_last", f"{e[eg[-1][0]]:.2f}")
put("egy_lastq", eg[-1][0].replace("-", " "))
put("egy_drop", f"{(e['2023-Q3'] / e['2022-Q2'] - 1) * 100:.1f}")
put("egy_rise", f"{(e['2026-Q1'] / e['2023-Q3'] - 1) * 100:.1f}")
egr = {t: float(x) for t, _, x in eg if x}
put("egy_er_2023q2", f"{egr['2023-Q2']:.2f}")
put("egy_er_2024q1", f"{egr['2024-Q1']:.2f}")
put("egy_er_2024q2", f"{egr['2024-Q2']:.2f}")
put("egy_er_2016q3", f"{egr['2016-Q3']:.2f}")
put("egy_er_2017q1", f"{egr['2017-Q1']:.2f}")
put("egy_2016q3", f"{e['2016-Q3']:.2f}")
put("egy_2017q3", f"{e['2017-Q3']:.2f}")
# held quarters 2023 Q2 to 2024 Q1: the rate's range
held = [egr[t] for t in ("2023-Q2", "2023-Q3", "2023-Q4")]
put("egy_held_range", f"{min(held):.2f} to {max(held):.2f}")

# ---------- Nigeria: the measured gap ----------
ng = []
for t in Q:
    if t < "2019-Q1" or t not in REM["NGA"]:
        continue
    p = [PREM["NGA"].get(m) for m in months(t)]
    p = [x for x in p if x is not None]
    ng.append((t, f"{REM['NGA'][t] / 1e9:.2f}", f"{sum(p) / len(p):.1f}" if len(p) == 3 else ""))
write_csv("chart_nigeria.csv", ["quarter", "remittances_usd_bn", "parallel_premium_pct"], ng)
hi_q = [(t, float(r)) for t, r, p in ng if p and float(p) >= 30]
lo_q = [(t, float(r)) for t, r, p in ng if p and float(p) < 5]
put("ng_hi_n", len(hi_q))
put("ng_lo_n", len(lo_q))
put("ng_hi_avg", f"{st.mean(x for _, x in hi_q):.2f}")
put("ng_lo_avg", f"{st.mean(x for _, x in lo_q):.2f}")
put("ng_diff", f"{(round(st.mean(x for _, x in lo_q), 2) / round(st.mean(x for _, x in hi_q), 2) - 1) * 100:.1f}")
put("ng_hi_span", f"{hi_q[0][0].replace('-', ' ')} to {hi_q[-1][0].replace('-', ' ')}")
put("ng_lo_span", f"{lo_q[0][0].replace('-', ' ')} to {lo_q[-1][0].replace('-', ' ')}")
pq = [(float(p), float(r)) for t, r, p in ng if p]
mx, my = st.mean(a for a, _ in pq), st.mean(b for _, b in pq)
cor = sum((a - mx) * (b - my) for a, b in pq) / math.sqrt(sum((a - mx) ** 2 for a, _ in pq) * sum((b - my) ** 2 for _, b in pq))
put("ng_cor", f"{cor:.2f}")
put("ng_cor_n", len(pq))
put("ng_last_prem_q", [t for t, r, p in ng if p][-1].replace("-", " "))

put("egy16_rise", f"{(e['2017-Q3'] / e['2016-Q3'] - 1) * 100:.1f}")
# other economies over the same Nigerian quarters: average of the low-premium quarters over the high-premium ones
oth = []
for c in REM:
    if c == "NGA":
        continue
    a = [REM[c].get(t) for t, _ in hi_q]
    b = [REM[c].get(t) for t, _ in lo_q]
    if all(x is not None for x in a + b) and st.mean(a) > 0:
        oth.append((st.mean(b) / st.mean(a) - 1) * 100)
put("ng_oth_n", len(oth))
put("ng_oth_med", f1(st.median(oth), True))

# ---------- forward test: how often would the claim fail by chance? ----------
# draw 6 events from the 47 with replacement; failure line: more than two-thirds (5 or 6 of 6) grew faster
rnd = random.Random(7)
reps = 20000
fails = 0
for _ in range(reps):
    d = rnd.choices(ex1, k=6)
    if sum(x > 0 for x in d) >= 5:
        fails += 1
put("fwd_falsefail", f"{100 * fails / reps:.0f}")
fails_m = sum(st.median(rnd.choices(ex1, k=6)) > 10 for _ in range(reps))
put("fwd_falsefail_med", f"{100 * fails_m / reps:.0f}")

# figures named in the text
EV = {(r["c"], r["t"]): r for r in S1}
for k, (c, t) in {"TJK": ("TJK", "2015-Q2"), "LBN": ("LBN", "2023-Q1"), "GEO": ("GEO", "2015-Q2"), "UKR": ("UKR", "2022-Q3")}.items():
    put(f"sh_{k}", f"{EV[(c, t)]['sh']:.1f}")
ru = [EV[(c, t)]["ex"] * 100 for c, t in (("TJK", "2015-Q2"), ("MDA", "2015-Q1"), ("GEO", "2015-Q2"))]
put("ru_lo", f1(max(ru)))
put("ru_hi", f1(min(ru)))
# the robustness table typed in piece.md must match table_robustness.csv
PIECE = os.path.join(ROOT, "content", "analyses", SLUG, "piece.md")
if os.path.exists(PIECE):
    G = {(g[0], g[1] + ("%" if not g[1].endswith("%") else "")): g for g in grid}
    for line in open(PIECE, encoding="utf-8"):
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(cells) == 6 and cells[0].endswith("%") and cells[0][0].isdigit():
            g = G[(cells[0], cells[1])]
            assert [cells[2], cells[3], cells[4], cells[5]] == [str(g[2]), g[3], str(g[4]), g[6]], (cells, g)

# headline checks
assert k1 < n / 2, "the claim needs fewer than half rising faster"
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, ensure_ascii=False)
print(json.dumps(V, indent=1, ensure_ascii=False))

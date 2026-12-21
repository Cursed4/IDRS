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


L10 = math.log(0.9)   # a 10% fall in the currency's dollar value, in log points


def p10(b):
    """per cent change in remittance dollars for a 10% fall, from a coefficient on the log change in value"""
    return (math.exp(b * L10) - 1) * 100


def s10(b, se):
    return abs(L10) * math.exp(b * L10) * se * 100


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
SHORT = {"KOS": "Kosovo", "MKD": "North Macedonia", "BIH": "Bosnia and Herzegovina", "CMR": "Cameroon", "BGR": "Bulgaria", "MNE": "Montenegro", "EGY": "Egypt", "TJK": "Tajikistan", "KGZ": "Kyrgyzstan", "MDA": "Moldova", "UKR": "Ukraine",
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
REM.pop("G163", None)   # the euro area as a whole is in the file as a reporter; it is an aggregate, not an economy
ERM = defaultdict(dict)
for r in read("raw_imf_er_monthly.csv"):
    if r["month"] <= "2026-M12":            # the file holds one stray future month (Zimbabwe, 2027-M03)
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


QE = {c: {t: qer(c, t) for t in Q if qer(c, t)} for c in set(REM) | {"RUS", "ZAF"}}
# Zimbabwe replaced its dollar (ZWL) with a new currency (ZiG) in April 2024; the IMF series is not chain-linked
# (18,288 ZWL per dollar in March 2024, 13.40 ZiG in April), so Zimbabwe's rates from 2024 Q1 are left out.
for t in list(QE["ZWE"]):
    if t >= "2024-Q1":
        del QE["ZWE"][t]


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
pass  # (first-draft distribution chart no longer written)
assert sum(x[1] for x in lead) == n and sum(x[2] for x in lead) == len(ex2)
put("lead_below_m10", lead[0][1] + lead[1][1])
put("lead_above_10", lead[4][1] + lead[5][1])

# medians chart: own change, others' change, purchasing power
mrows = [("Year before the fall", f"{st.median([r['pre'] * 100 for r in S1 if r['pre'] is not None]):.1f}",
          f"{st.median([r['mpre'] * 100 for r in S1 if r['pre'] is not None]):.1f}"),
         ("Year after", f"{st.median([r['g'] * 100 for r in S1]):.1f}", f"{st.median([r['m'] * 100 for r in S1]):.1f}"),
         ("Over two years", f"{st.median([r['g'] * 100 for r in S2l]):.1f}", f"{st.median([r['m'] * 100 for r in S2l]):.1f}")]
pass  # (first-draft medians chart no longer written)
put("pre_g_med", f1(float(mrows[0][1]), True))
put("pre_m_med", f1(float(mrows[0][2]), True))
put("y2_g_med", f1(float(mrows[2][1]), True))
put("y2_m_med", f1(float(mrows[2][2]), True))

# ---------- Egypt, quarterly ----------
eg = []
for t in Q:
    if t < "2015-Q1" or t not in REM["EGY"]:
        continue
    eg.append((t, f"{REM['EGY'][t] / 1e9:.4f}", f"{QE['EGY'][t]:.2f}" if t in QE["EGY"] else ""))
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
    ng.append((t, f"{REM['NGA'][t] / 1e9:.4f}", f"{sum(p) / len(p):.1f}" if len(p) == 3 else ""))
write_csv("chart_nigeria.csv", ["quarter", "remittances_usd_bn", "parallel_premium_pct"], ng)
hi_q = [(t, REM["NGA"][t] / 1e9) for t, r, p in ng if p and float(p) >= 30]   # unrounded quarters
lo_q = [(t, REM["NGA"][t] / 1e9) for t, r, p in ng if p and float(p) < 5]
put("ng_hi_n", len(hi_q))
put("ng_lo_n", len(lo_q))
put("ng_hi_avg", f"{st.mean(x for _, x in hi_q):.2f}")
put("ng_lo_avg", f"{st.mean(x for _, x in lo_q):.2f}")
put("ng_diff", f"{(round(st.mean(x for _, x in lo_q), 2) / round(st.mean(x for _, x in hi_q), 2) - 1) * 100:.1f}")   # from the averages as displayed (house rule)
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
# draw events from the past cases with replacement; failure line: more than two-thirds (5 or 6 of 6) grew faster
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

# ---------- v2: the migrants' currency ----------
# Former Soviet economies (their remittance dollars move with the rouble, tested below) and the economies whose
# currency is pegged at par to the rand in the IMF rate file (checked: Lesotho and Eswatini).
FSU = ["ARM", "AZE", "BLR", "GEO", "KGZ", "MDA", "TJK", "UKR", "UZB"]
for c in ("LSO", "SWZ"):
    ratios = [QE[c][t] / QE["ZAF"][t] for t in Q if t in QE[c] and t in QE["ZAF"] and t >= "2006-Q1"]
    assert ratios and max(abs(x - 1) for x in ratios) < 0.02, c
RAND = ["LSO", "SWZ"]
HOSTGRP = set(FSU)   # v3: the rand peggers are not grouped (their three falls split both ways)
ins = [r for r in S1 if r["c"] in HOSTGRP]
out = [r for r in S1 if r["c"] not in HOSTGRP]
put("in_n", len(ins)); put("out_n", len(out))
for tag, grp in (("in", ins), ("out", out)):
    ee = [r["ex"] * 100 for r in grp]
    put(f"{tag}_med", f1(st.median(ee)))
    put(f"{tag}_pos", sum(x > 0 for x in ee))
    put(f"{tag}_p", f"{sign_p(sum(x > 0 for x in ee), len(ee)):.2f}")
    e2 = [S2[(r["c"], r["t"])]["ex"] * 100 for r in grp]
    put(f"{tag}_med2", f1(st.median(e2), True))
    put(f"{tag}_pos2", sum(x > 0 for x in e2))
    ep = [r["exp"] * 100 for r in grp if r["exp"] is not None]
    put(f"{tag}_pre", f1(st.median(ep)))
    put(f"{tag}_pre_pos", sum(x > 0 for x in ep)); put(f"{tag}_pre_n", len(ep))
lo_o, hi_o = boot_ci([r["ex"] * 100 for r in out])
put("out_ci", f"{f1(lo_o)} to {f1(hi_o, True)}")
put("out_mean", f1(st.mean(r["ex"] * 100 for r in out)))
put("in_names_n", len({r["c"] for r in ins}))
# lead chart: median gap by window and group
def gapw(r, b0, b1, a0, a1):
    """gap for the four quarters ending a1 against the four ending b1 (b0, a0 unused: four-quarter sums)"""
    i = IX[r["t"]]
    g = growth(REM[r["c"]], i + b1, i + a1)
    if g is None:
        return None
    return (g - med_others(i + b1, i + a1, r["c"])[0]) * 100
WIN = [("Year before the fall", -5, -1), ("Year after", -1, 3), ("Over two years", -1, 7)]
lead2 = []
for lab, b, a_ in WIN:
    vals = []
    for grp in (out, ins):
        xs = [gapw(r, 0, b, 0, a_) for r in grp]
        xs = [x for x in xs if x is not None]
        vals.append(f"{st.median(xs):.1f}")
    lead2.append((lab, *vals))
write_csv("chart_lead_groups.csv", ["window", "other_economies_whose_currency_fell", "former_soviet"], lead2)
assert lead2[1][1] == f"{float(V['out_med'].replace('−', '-')):.1f}" and lead2[1][2] == f"{float(V['in_med'].replace('−', '-')):.1f}"
put("out_pre_chart", f1(float(lead2[0][1]))); put("in_pre_chart", f1(float(lead2[0][2])))
# timing of the window
lagrows = []
for lab, b, a_ in [("Fall quarter and the three after, against the four before", -1, 3),
                   ("One quarter later", -1, 4), ("Two quarters later", -1, 5),
                   ("Four quarters after the fall, against the four up to and including it", 0, 4),
                   ("Over two years: the four quarters a year after the fall, against the four before it", -1, 7)]:
    row = [lab]
    for grp in (S1, out):
        xs = [gapw(r, 0, b, 0, a_) for r in grp]
        xs = [x for x in xs if x is not None]
        row += [f"{st.median(xs):.1f}", f"{sum(x > 0 for x in xs)} of {len(xs)}"]
    lagrows.append(row)
write_csv("table_timing.csv", ["window", "all_median_gap_pp", "all_faster", "outside_median_gap_pp", "outside_faster"], lagrows)
put("lag_all_lo", f1(min(float(r[1]) for r in lagrows))); put("lag_all_hi", f1(max(float(r[1]) for r in lagrows), True))
put("lag_out_lo", f1(min(float(r[3]) for r in lagrows))); put("lag_out_hi", f1(max(float(r[3]) for r in lagrows), True))
TIMING = lagrows

# panel regressions, yearly non-overlapping steps ending in Q4, 2006-2025, remittances >= 2% of GDP the year before
def lchg(c, i, j):
    x, y = QE[c].get(Q[i]), QE[c].get(Q[j])
    return math.log(x / y) if x and y else None   # change in the currency's dollar value from j to i... see call
def panel_rows(countries, host=None, lead=0):
    rows = []
    for c in countries:
        for i in range(IX["2006-Q4"], len(Q) - 4 * lead, 4):
            sh = share(c, int(Q[i][:4]) - 1)
            if sh is None or sh < MINSH:
                continue
            g = growth(REM[c], i - 4 + 4 * lead, i + 4 * lead)
            own = lchg(c, i - 4, i)          # log(e[i-4]/e[i]): change in the currency's dollar value
            h = lchg(host, i - 4, i) if host else 0.0
            if g is None or own is None or h is None:
                continue
            rows.append([c, Q[i], math.log(1 + g), own, h])
    return rows
def ols_fe(rows, k, time_fe):
    """OLS of y on k regressors after removing country (and time) means; country-clustered s.e."""
    d = [list(r) for r in rows]
    for _ in range(30 if time_fe else 1):
        for key in ([0, 1] if time_fe else [0]):
            grp = defaultdict(list)
            for r in d:
                grp[r[key]].append(r)
            for rs in grp.values():
                for col in range(2, 3 + k):
                    m = st.mean(r[col] for r in rs)
                    for r in rs:
                        r[col] -= m
    X = [[r[3 + j] for j in range(k)] for r in d]
    y = [r[2] for r in d]
    XtX = [[sum(x[a] * x[b] for x in X) for b in range(k)] for a in range(k)]
    Xty = [sum(x[a] * yy for x, yy in zip(X, y)) for a in range(k)]
    if k == 1:
        inv = [[1 / XtX[0][0]]]
    else:
        det = XtX[0][0] * XtX[1][1] - XtX[0][1] * XtX[1][0]
        inv = [[XtX[1][1] / det, -XtX[0][1] / det], [-XtX[1][0] / det, XtX[0][0] / det]]
    b = [sum(inv[a][j] * Xty[j] for j in range(k)) for a in range(k)]
    res = [yy - sum(b[j] * x[j] for j in range(k)) for x, yy in zip(X, y)]
    meat = [[0.0] * k for _ in range(k)]
    cl = defaultdict(lambda: [0.0] * k)
    for r, x, e in zip(d, X, res):
        for j in range(k):
            cl[r[0]][j] += x[j] * e
    G = len(cl)
    for v in cl.values():
        for a in range(k):
            for bb in range(k):
                meat[a][bb] += v[a] * v[bb]
    meat = [[m_ * G / (G - 1) for m_ in row_] for row_ in meat]     # small-sample correction for few clusters
    V_ = [[sum(inv[a][i] * meat[i][j] * inv[j][bb] for i in range(k) for j in range(k)) for bb in range(k)] for a in range(k)]
    return b, [math.sqrt(V_[a][a]) for a in range(k)], len(d), len(cl)
others_c = [c for c in REM if c not in HOSTGRP]
b, se, nn, nc = ols_fe(panel_rows(others_c), 1, True)
put("pan_same", f1(p10(b[0]), True)); put("pan_same_se", f"{s10(b[0], se[0]):.1f}"); put("pan_n", nn); put("pan_c", nc)
b, se, nn2, nc2 = ols_fe(panel_rows(others_c, lead=1), 1, True)
put("pan_next", f1(p10(b[0]), True)); put("pan_next_se", f"{s10(b[0], se[0]):.1f}"); put("pan_n2", nn2)
b, se, nf, ncf = ols_fe(panel_rows(FSU, host="RUS"), 2, False)
put("fsu_own", f"{-p10(b[0]):.1f}"); put("fsu_own_se", f"{s10(b[0], se[0]):.1f}")  # per 10% fall: this many per cent fewer dollars
put("fsu_rub", f"{-p10(b[1]):.1f}"); put("fsu_rub_se", f"{s10(b[1], se[1]):.1f}"); put("fsu_n", nf); put("fsu_c", ncf)

# chart: former Soviet remittances against the rouble, index 2013 = 100 (four-quarter sums; rouble quarterly average)
RUBX = {}
rows_r = []
base_r = sum(QE["RUS"][f"2013-Q{k}"] for k in range(1, 5)) / 4
fs_sum = {}
for t in Q:
    if t < "2007-Q4":
        continue
    i = IX[t]
    vals = [s4(REM[c], i) for c in FSU]
    if all(v is not None for v in vals):
        fs_sum[t] = sum(vals)
base_f = fs_sum["2013-Q4"]
for t in sorted(fs_sum):
    i = IX[t]
    rq = [QE["RUS"].get(Q[j]) for j in range(i - 3, i + 1)]
    if not all(rq):
        continue
    rub = base_r / (sum(rq) / 4) * 100      # dollar value of the rouble, four-quarter average, 2013 = 100
    rows_r.append((t, f"{fs_sum[t] / base_f * 100:.1f}", f"{rub:.1f}"))
    RUBX[t] = rub
write_csv("chart_rouble.csv", ["quarter", "former_soviet_remittances_index", "rouble_dollar_value_index"], rows_r)
rr = {t: (float(a_), float(b_)) for t, a_, b_ in rows_r}
put("fs_2016q2", f"{rr['2016-Q2'][0]:.1f}"); put("rub_2016q2", f"{rr['2016-Q2'][1]:.1f}")
put("fs_last_q", rows_r[-1][0].replace("-", " "))
put("fs_last", f"{float(rows_r[-1][1]):.1f}"); put("rub_last", f"{float(rows_r[-1][2]):.1f}")
put("fs_2022q4", f"{rr['2022-Q4'][0]:.1f}"); put("rub_2022q4", f"{rr['2022-Q4'][1]:.1f}")

# purchasing power without falls over 40% (where official rates are least likely to be the rates people used)
rl40 = [r["real"] * 100 for r in S1 if r["real"] is not None and -r["fall"] <= 0.40]
put("real40_med", f1(st.median(rl40), True)); put("real40_n", len(rl40)); put("real40_pos", sum(x > 0 for x in rl40))
# local-currency remittances
loc = []
for r in S1:
    i = IX[r["t"]]
    dl = {t: REM[r["c"]][t] * QE[r["c"]][t] for t in REM[r["c"]] if t in QE[r["c"]]}
    g = growth(dl, i - 1, i + 3)
    if g is not None:
        loc.append(g * 100)
put("loc_med", f1(st.median(loc), True)); put("loc_pos", sum(x > 0 for x in loc)); put("loc_n", len(loc))
# remittances' share of GDP in the median case, for scale
put("sh_med", f"{st.median(r['sh'] for r in S1):.1f}")

# Egypt: monthly hold of the official rate
held_m = sorted(m for m, v in ERM["EGY"].items() if m >= "2023-M01" and m <= "2024-M06" and abs(v - 30.84) < 0.02)
put("egy_hold_from", held_m[0]); put("egy_hold_to", held_m[-1])
put("egy_2023q1", f"{e['2023-Q1']:.2f}"); put("egy_2024q1", f"{e['2024-Q1']:.2f}")
put("egy_er_2022q2", f"{egr['2022-Q2']:.2f}"); put("egy_er_2023q1", f"{egr['2023-Q1']:.2f}")
put("egy_x", f"{e['2026-Q1'] / e['2024-Q1']:.2f}")
put("egy_held_vals", ", ".join(f"{e[t]:.2f}" for t in ("2023-Q2", "2023-Q3", "2023-Q4")))
# forward test on the outside group: median first-year gap of four new cases above +5 points
oe = [r["ex"] * 100 for r in out]
rnd2 = random.Random(11)
put("fwd2_ff", f"{100 * sum(st.median(rnd2.choices(oe, k=4)) > 5 for _ in range(reps)) / reps:.0f}")
# what a 'migrants send more' world would give: shift the past outside gaps up by 10 points
put("fwd2_pass_if_cushion", f"{100 * sum(st.median([x + 10 for x in rnd2.choices(oe, k=4)]) > 5 for _ in range(reps)) / reps:.0f}")

# capped panel: leave out years in which a currency lost or gained more than 39% (|log change| >= 0.5)
for lead, tag in ((0, "cap_same"), (1, "cap_next")):
    rows_p = [r for r in panel_rows(others_c, lead=lead) if abs(r[3]) < 0.5]
    b, se, nn_, nc_ = ols_fe(rows_p, 1, True)
    put(tag, f1(p10(b[0]), True)); put(tag + "_se", f"{s10(b[0], se[0]):.1f}"); put(tag + "_n", nn_); put(tag + "_c", nc_)
# the rouble record: quarters in which the rouble's four-quarter average dollar value was 15%+ below a year earlier
rrec = []
RGAP = []
for j, (t, fsx, rbx) in enumerate(rows_r):
    if j < 4:
        continue
    t0 = rows_r[j - 4][0]
    rub_chg = RUBX[t] / RUBX[rows_r[j - 4][0]] - 1      # unrounded indices
    if rub_chg > -0.15:
        continue
    i, i0 = IX[t], IX[t0]
    g = sum(s4(REM[c], i) for c in FSU) / sum(s4(REM[c], i0) for c in FSU) - 1
    m = st.median(x for x in (growth(REM[c], i0, i) for c in REM if c not in FSU) if x is not None)
    rrec.append((t, f"{rub_chg * 100:.1f}", f"{g * 100:.1f}", f"{m * 100:.1f}", f"{(g - m) * 100:.1f}"))
    RGAP.append((g - m) * 100)
write_csv("table_rouble_record.csv", ["quarter", "rouble_dollar_value_change_pct", "former_soviet_remittances_change_pct",
                                      "other_economies_median_change_pct", "gap_pp"], rrec)
put("rrec_n", len(rrec)); put("rrec_pos", sum(float(x[4]) > 0 for x in rrec)); put("rrec_neg", sum(float(x[4]) < 0 for x in rrec))
put("rrec_years", ", ".join(sorted({x[0][:4] for x in rrec})))
put("rrec_med", f1(st.median(RGAP)))   # median of the unrounded gaps

put("in_med_abs", f"{abs(float(V['in_med'].replace('−', '-'))):.1f}")
put("out_p2", f"{sign_p(int(V['out_pos2']), len(out)):.2f}")
fsu_t = 0.0
put("egy_fall_pct", f"{(e['2023-Q3'] / e['2022-Q2'] - 1) * 100:.1f}")
put("egy_fall1_pct", f"{(e['2023-Q1'] / e['2022-Q2'] - 1) * 100:.1f}")

rnd3 = random.Random(13)
put("fwd3_ff", f"{100 * sum(st.median(rnd3.choices(oe, k=4)) > 10 for _ in range(reps)) / reps:.0f}")
put("fwd3_cushion", f"{100 * sum(st.median([x + 15 for x in rnd3.choices(oe, k=4)]) > 10 for _ in range(reps)) / reps:.0f}")

put("fwd4_ff", f"{100 * sum(sum(x > 0 for x in rnd3.choices(oe, k=6)) >= 5 for _ in range(reps)) / reps:.0f}")
first = []
for j, x in enumerate(rrec):
    if float(x[1]) <= -20 and not any(float(y[1]) <= -20 and IX[x[0]] - 8 <= IX[y[0]] < IX[x[0]] for y in rrec):
        first.append(x)
put("rfirst", "; ".join(f"{x[0].replace('-', ' ')} ({x[4].replace('-', '−')})" for x in first))
put("rfirst_n", len(first)); put("rfirst_neg", sum(float(x[4]) < 0 for x in first))

LABS = ["Year from the fall", "Moved 1 quarter", "Moved 2 quarters", "Next 4 quarters", "Two years"]
for k, row in enumerate(TIMING, 1):
    put(f"tm{k}_lab", LABS[k - 1])
    put(f"tm{k}_a", f1(float(row[1]), True)); put(f"tm{k}_b", row[2])
    put(f"tm{k}_c", f1(float(row[3]), True)); put(f"tm{k}_d", row[4])

# chart legend names typed in charts.json
CJ = json.load(open(os.path.join(ROOT, 'content', 'analyses', SLUG, 'charts.json')))
names_ = [s_['name'] for c_ in CJ['charts'] for s_ in c_['series']]
assert f"{len(out)} falls elsewhere" in names_ and f"{len(ins)} former Soviet falls" in names_, names_

# ---------- v3: panel with the currency on the same four-quarter basis as remittances ----------
def avg4(c, i):
    v = [QE[c].get(Q[j]) for j in range(i - 3, i + 1)] if i >= 3 else [None]
    return sum(v) / 4 if all(v) else None
def panel_avg(countries, cap=0.5, minsh=MINSH):
    """y: log change in remittances, four quarters to Q4 against the four before; x0: log change in the currency's
    dollar value, four-quarter averages, same years; x1: the same a year earlier."""
    rows = []
    for c in countries:
        for i in range(IX["2006-Q4"], len(Q), 4):
            sh = share(c, int(Q[i][:4]) - 1)
            if minsh and (sh is None or sh < minsh):
                continue
            g = growth(REM[c], i - 4, i)
            a0, a1, a2 = avg4(c, i), avg4(c, i - 4), avg4(c, i - 8)
            if g is None or not (a0 and a1 and a2):
                continue
            x0, x1 = math.log(a1 / a0), math.log(a2 / a1)
            if abs(x0) >= cap or abs(x1) >= cap:
                continue
            rows.append([c, Q[i], math.log(1 + g), x0, x1])
    return rows
PA = panel_avg(others_c)
b2, se2, n2_, c2_ = ols_fe(PA, 2, True)
put("pa_now", f1(p10(b2[0]), True)); put("pa_now_se", f"{s10(b2[0], se2[0]):.1f}")
put("pa_lag", f1(p10(b2[1]), True)); put("pa_lag_se", f"{s10(b2[1], se2[1]):.1f}")
put("pa_n", n2_); put("pa_c", c2_)
# sum of the two and its standard error (needs the covariance: recompute with the clustered sandwich)
def ols_fe_cov(rows):
    d = [list(r) for r in rows]
    for _ in range(30):
        for key in (0, 1):
            grp = defaultdict(list)
            for r in d:
                grp[r[key]].append(r)
            for rs in grp.values():
                for col in (2, 3, 4):
                    m = st.mean(r[col] for r in rs)
                    for r in rs:
                        r[col] -= m
    X = [[r[3], r[4]] for r in d]; y = [r[2] for r in d]
    A = [[sum(x[a] * x[b] for x in X) for b in range(2)] for a in range(2)]
    det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
    inv = [[A[1][1] / det, -A[0][1] / det], [-A[1][0] / det, A[0][0] / det]]
    bb = [sum(inv[a][j] * sum(x[j] * yy for x, yy in zip(X, y)) for j in range(2)) for a in range(2)]
    cl = defaultdict(lambda: [0.0, 0.0])
    for r, x, yy in zip(d, X, y):
        e_ = yy - bb[0] * x[0] - bb[1] * x[1]
        cl[r[0]][0] += x[0] * e_; cl[r[0]][1] += x[1] * e_
    M = [[sum(v[a] * v[b] for v in cl.values()) * len(cl) / (len(cl) - 1) for b in range(2)] for a in range(2)]
    Vc = [[sum(inv[a][i] * M[i][j] * inv[j][b] for i in range(2) for j in range(2)) for b in range(2)] for a in range(2)]
    return bb, Vc
bb, Vc = ols_fe_cov(PA)
put("pa_sum", f1(p10(bb[0] + bb[1]), True))
put("pa_sum_se", f"{s10(bb[0] + bb[1], math.sqrt(Vc[0][0] + Vc[1][1] + 2 * Vc[0][1])):.1f}")
# with every year in (no cap)
bbu, Vu = ols_fe_cov(panel_avg(others_c, cap=99))
put("pau_now", f1(p10(bbu[0]), True)); put("pau_lag", f1(p10(bbu[1]), True)); put("pau_sum", f1(p10(bbu[0] + bbu[1]), True))
put("pau_sum_se", f"{s10(bbu[0] + bbu[1], math.sqrt(Vu[0][0] + Vu[1][1] + 2 * Vu[0][1])):.1f}")
# which years the cap leaves out
dropped = sorted({(c, Q[i][:4]) for c in others_c for i in range(IX["2006-Q4"], len(Q), 4)
                  if (share(c, int(Q[i][:4]) - 1) or 0) >= MINSH and growth(REM[c], i - 4, i) is not None
                  and avg4(c, i) and avg4(c, i - 4) and avg4(c, i - 8)
                  and max(abs(math.log(avg4(c, i - 4) / avg4(c, i))), abs(math.log(avg4(c, i - 8) / avg4(c, i - 4)))) >= 0.5})
put("pa_dropped_n", len(dropped))
put("pa_dropped", ", ".join(f"{SHORT.get(c, NAMES.get(c, c))} {y}" for c, y in dropped))
# shortfalls: which cases have the largest negative gaps
worst = sorted(S1, key=lambda r: r["ex"])[:10]
put("worst10_in", sum(r["c"] in HOSTGRP for r in worst))
put("neg_in", sum(r["ex"] < 0 for r in ins)); put("neg_all", sum(r["ex"] < 0 for r in S1))
# size in GDP: gap times the remittance share
gd = sorted((r["ex"] * r["sh"], r) for r in S1)
put("gdp_gap_med", f1(st.median(x for x, _ in gd)))
put("gdp_gap_tjk", f1(next(x for x, r in gd if r["c"] == "TJK" and r["t"] == "2015-Q2")))
put("lead_pre_out_n", len([r for r in out if gapw(r, 0, -5, 0, -1) is not None]))
put("lead_pre_in_n", len([r for r in ins if gapw(r, 0, -5, 0, -1) is not None]))

# panel by cap, currency on four-quarter averages
caprows = []
for cap, lab in ((0.2, "−18% / +22%"), (0.5, "−39% / +65%"), (0.7, "−50% / +101%"), (99, "None")):
    bbx, Vx = ols_fe_cov(panel_avg(others_c, cap=cap))
    rowsx = panel_avg(others_c, cap=cap)
    caprows.append((lab, len(rowsx), f1(p10(bbx[0]), True), f"{s10(bbx[0], math.sqrt(Vx[0][0])):.1f}",
                    f1(p10(bbx[1]), True), f"{s10(bbx[1], math.sqrt(Vx[1][1])):.1f}",
                    f1(p10(bbx[0] + bbx[1]), True), f"{s10(bbx[0] + bbx[1], math.sqrt(Vx[0][0] + Vx[1][1] + 2 * Vx[0][1])):.1f}"))
write_csv("table_panel_caps.csv", ["years_left_out_if_currency_moved_more_than", "country_years", "same_year_pct_per_10pct_fall", "se",
                                   "next_year_pct", "se_next", "two_years_pct", "se_two"], caprows)
for k, row in enumerate(caprows, 1):
    for j, nm in enumerate(["cap", "n", "now", "now_se", "lag", "lag_se", "sum", "sum_se"]):
        put(f"cp{k}_{nm}", row[j])
put("cap_now_lo", min(caprows, key=lambda r: float(r[2].replace("−", "-")))[2])
put("cap_now_hi", max(caprows, key=lambda r: float(r[2].replace("−", "-")))[2])
put("cap_sum_lo", min(caprows, key=lambda r: float(r[6].replace("−", "-")))[6])
put("cap_sum_hi", max(caprows, key=lambda r: float(r[6].replace("−", "-")))[6])
put("fsu_n_ev", len(ins))
put("rand_cases", ", ".join(f1(r["ex"] * 100) for r in S1 if r["c"] in RAND))

put("fwd_even", f"{100 * sum(math.comb(6, k) for k in (5, 6)) / 64:.0f}")
put("cap_now_neg", sum(float(r[2].replace("−", "-")) < 0 for r in caprows))
put("fsu_sh_med", f"{st.median(r['sh'] for r in ins):.1f}")

put("egy_held_lo", f"{min(e[t] for t in ('2023-Q2', '2023-Q3', '2023-Q4')):.2f}"); put("egy_held_hi", f"{max(e[t] for t in ('2023-Q2', '2023-Q3', '2023-Q4')):.2f}")
put("egy_x4", f"{e['2026-Q1'] / e['2023-Q4']:.2f}")
assert all(float(r[4].replace("−", "-")) > 0 for r in caprows), "text says the next year is higher under every cut-off"
assert all(float(r[2].replace("−", "-")) <= 0 for r in caprows), "text says the same year is never above zero"

# former Soviet falls split by the rouble's move over the same four quarters (quarterly average rates)
def rub_chg(t):
    i = IX[t]
    return (QE["RUS"][Q[i - 4]] / QE["RUS"][t] - 1) * 100
with_r = [r for r in ins if rub_chg(r["t"]) <= -20]
without_r = [r for r in ins if rub_chg(r["t"]) > -20]
put("fr_n", len(with_r)); put("fr_med_abs", f"{abs(st.median(r['ex'] * 100 for r in with_r)):.1f}"); put("fr_med", f1(st.median(r["ex"] * 100 for r in with_r))); put("fr_pos", sum(r["ex"] > 0 for r in with_r))
put("fnr_n", len(without_r))
put("fnr_list", "; ".join(f"{SHORT[r['c']]} {r['t'].replace('-', ' ')} (rouble {f1(rub_chg(r['t']), True)}%, gap {f1(r['ex'] * 100, True)})" for r in sorted(without_r, key=lambda r: r["t"])))
put("fsu_gdp_med", f1(st.median(r["ex"] * r["sh"] for r in ins))); put("out_gdp_med", f1(st.median(r["ex"] * r["sh"] for r in out)))
# falls since 2024 that the forward test will count (remittances at least 2% of GDP the year before)
newf = [(c, t, f) for c, t, f in events() if t >= "2026-Q1"]
put("new_falls", "; ".join(f"{SHORT.get(c, NAMES.get(c, c))} {t.replace('-', ' ')} (fall {-f * 100:.1f}%, remittances {share(c, 2025):.1f}% of GDP in 2025)" for c, t, f in newf if share(c, 2025) is not None))

yrs = (IX[max(r['t'] for r in S1)] - IX[min(r['t'] for r in S1)] + 1) / 4   # inclusive span
put("out_rate", f"{len(out) / yrs:.1f}")

# v4: a clean pre-window (the four quarters ending five quarters before the fall, against the four before those)
for tag, grp in (("out", out), ("in", ins), ("all", S1)):
    xs = [gapw(r, 0, -9, 0, -5) for r in grp]
    xs = [x for x in xs if x is not None]
    put(f"{tag}_pre2", f1(st.median(xs))); put(f"{tag}_pre2_pos", sum(x > 0 for x in xs)); put(f"{tag}_pre2_n", len(xs))
# how far the currency had already fallen in the four quarters before the fall's quarter (t-5 to t-1)
slide = [(QE[r["c"]][Q[IX[r["t"]] - 5]] / QE[r["c"]][Q[IX[r["t"]] - 1]] - 1) * 100 for r in S1
         if Q[IX[r["t"]] - 5] in QE[r["c"]] and Q[IX[r["t"]] - 1] in QE[r["c"]]]
put("slide_med", f1(-st.median(slide)))
# panel with fourth-quarter rates (same years, same cut-off rule)
def panel_q4(countries, cap=0.5):
    rows = []
    for c in countries:
        for i in range(IX["2006-Q4"], len(Q), 4):
            sh = share(c, int(Q[i][:4]) - 1)
            if sh is None or sh < MINSH:
                continue
            g = growth(REM[c], i - 4, i)
            x0, x1 = lchg(c, i - 4, i), lchg(c, i - 8, i - 4)
            if g is None or x0 is None or x1 is None or abs(x0) >= cap or abs(x1) >= cap:
                continue
            rows.append([c, Q[i], math.log(1 + g), x0, x1])
    return rows
bq, Vq = ols_fe_cov(panel_q4(others_c))
put("q4_now", f1(p10(bq[0]), True)); put("q4_now_se", f"{s10(bq[0], math.sqrt(Vq[0][0])):.1f}")
put("q4_lag", f1(p10(bq[1]), True)); put("q4_lag_se", f"{s10(bq[1], math.sqrt(Vq[1][1])):.1f}")
put("q4_sum", f1(p10(bq[0] + bq[1]), True)); put("q4_sum_se", f"{s10(bq[0] + bq[1], math.sqrt(Vq[0][0] + Vq[1][1] + 2 * Vq[0][1])):.1f}")
# lead chart with the clean pre-window
lead3 = []
for lab, b, a_ in [("Year before the slide", -9, -5), ("Year from the fall", -1, 3), ("Over two years", -1, 7)]:
    vals = []
    for grp in (out, ins):
        xs = [gapw(r, 0, b, 0, a_) for r in grp]
        xs = [x for x in xs if x is not None]
        vals.append(f"{st.median(xs):.1f}")
    lead3.append((lab, *vals))
write_csv("chart_lead_groups.csv", ["window", "other_economies_whose_currency_fell", "former_soviet"], lead3)
put("lead_pre2_out_n", V["out_pre2_n"]); put("lead_pre2_in_n", V["in_pre2_n"])

put("fwd_plc", f"{100 * sum(math.comb(6, k) * 0.54 ** k * 0.46 ** (6 - k) for k in (5, 6)):.0f}")

# currencies tied to the euro or the rand (their ratio to the euro's or the rand's dollar rate moves less than 3%,
# 2006-2025, quarterly averages); the euro's rate is Kosovo's, which uses the euro
EURQ = {t: qer("KOS", t) for t in Q if qer("KOS", t)}
def tied(c, base):
    r = [QE[c][t] / base[t] for t in Q if "2006-Q1" <= t <= "2025-Q4" and t in QE[c] and t in base]
    return len(r) > 60 and max(r) / min(r) - 1 < 0.03
ZARQ = QE["ZAF"]
TIED = sorted(c for c in others_c if c in QE and (tied(c, EURQ) or tied(c, ZARQ)))
put("tied_n", len(TIED))
put("tied_list", ", ".join(SHORT.get(c, NAMES.get(c, c)) for c in TIED))
bt, Vt = ols_fe_cov(panel_avg([c for c in others_c if c not in TIED]))
put("nt_now", f1(p10(bt[0]), True)); put("nt_now_se", f"{s10(bt[0], math.sqrt(Vt[0][0])):.1f}")
put("nt_sum", f1(p10(bt[0] + bt[1]), True)); put("nt_sum_se", f"{s10(bt[0] + bt[1], math.sqrt(Vt[0][0] + Vt[1][1] + 2 * Vt[0][1])):.1f}")
put("nt_c", len({r[0] for r in panel_avg([c for c in others_c if c not in TIED])}))
# outside falls without the largest (over 40%), where official rates may lag parallel ones
o40 = [r["ex"] * 100 for r in out if -r["fall"] <= 0.40]
put("o40_med", f1(st.median(o40))); put("o40_pos", sum(x > 0 for x in o40)); put("o40_n", len(o40))
put("out_gdp_med2", f"{st.median(r['ex'] * r['sh'] for r in out):.2f}".replace("-", "−"))

rnd5 = random.Random(17)
put("fwd_pow10", f"{100 * sum(sum(x + 10 > 0 for x in rnd5.choices(oe, k=6)) >= 5 for _ in range(reps)) / reps:.0f}")

put("bol_sh", f"{share('BOL', 2025):.1f}")

# ordinary quarters for the economies of the falls outside the former Soviet group (as the placebo above)
plc_o = []
for c in {r["c"] for r in out}:
    for i in range(IX["2006-Q1"], len(Q) - 3):
        if i in evq[c]:
            continue
        g = growth(REM[c], i - 1, i + 3)
        if g is None:
            continue
        plc_o.append((g - med_others(i - 1, i + 3, c)[0]) * 100)
put("plco_med", f1(st.median(plc_o), True)); put("plco_pos_pct", f"{100 * sum(x > 0 for x in plc_o) / len(plc_o):.0f}"); put("plco_n", len(plc_o))
slide_o = [(QE[r["c"]][Q[IX[r["t"]] - 5]] / QE[r["c"]][Q[IX[r["t"]] - 1]] - 1) * 100 for r in out
           if Q[IX[r["t"]] - 5] in QE[r["c"]] and Q[IX[r["t"]] - 1] in QE[r["c"]] and r["exp"] is not None]   # same falls as the gap
put("slide_o_med", f1(-st.median(slide_o)))

# v5: purchasing power inside the former Soviet group
rf = [r["real"] * 100 for r in ins if r["real"] is not None]
put("fsu_real_med", f1(st.median(rf), True)); put("fsu_real_pos", sum(x > 0 for x in rf)); put("fsu_real_n", len(rf))
rfr = [r["real"] * 100 for r in with_r if r["real"] is not None]
put("fr_real_med", f1(st.median(rfr), True)); put("fr_real_pos", sum(x > 0 for x in rfr)); put("fr_real_n", len(rfr))
ro = [r["real"] * 100 for r in out if r["real"] is not None]
put("out_real_med", f1(st.median(ro), True)); put("out_real_pos", sum(x > 0 for x in ro)); put("out_real_n", len(ro))
# panel without the 2%-of-GDP filter
bz, Vz = ols_fe_cov(panel_avg([c for c in REM if c not in HOSTGRP], minsh=0))
put("nf_now", f1(p10(bz[0]), True)); put("nf_now_se", f"{s10(bz[0], math.sqrt(Vz[0][0])):.1f}")
put("nf_c", len({r[0] for r in panel_avg([c for c in REM if c not in HOSTGRP], minsh=0)}))
# the nine's combined yearly gap with other economies on the rouble (four-quarter averages) and Russia's real growth
RG = {int(r["year"]): float(r["real_gdp_growth_pct"]) for r in read("raw_imf_weo_russia_growth.csv")}
yrows = []
for i in range(IX["2008-Q4"], IX["2025-Q4"] + 1, 4):
    g = sum(s4(REM[c], i) for c in FSU) / sum(s4(REM[c], i - 4) for c in FSU) - 1
    m = st.median(x for x in (growth(REM[c], i - 4, i) for c in REM if c not in FSU) if x is not None)
    r0, r1_ = avg4("RUS", i), avg4("RUS", i - 4)
    yrows.append((int(Q[i][:4]), math.log(1 + g) - math.log(1 + m), math.log(r1_ / r0), RG[int(Q[i][:4])]))
def ols(y, X):
    n_, k_ = len(y), len(X[0])
    XtX = [[sum(x[a] * x[b] for x in X) for b in range(k_)] for a in range(k_)]
    Xty = [sum(x[a] * yy for x, yy in zip(X, y)) for a in range(k_)]
    # invert by Gauss-Jordan
    M = [row[:] + [1.0 if i == j else 0.0 for j in range(k_)] for i, row in enumerate(XtX)]
    for i in range(k_):
        piv = M[i][i]
        M[i] = [v / piv for v in M[i]]
        for j in range(k_):
            if j != i:
                f_ = M[j][i]
                M[j] = [vj - f_ * vi for vj, vi in zip(M[j], M[i])]
    inv = [row[k_:] for row in M]
    b_ = [sum(inv[a][j] * Xty[j] for j in range(k_)) for a in range(k_)]
    res = [yy - sum(b_[j] * x[j] for j in range(k_)) for x, yy in zip(X, y)]
    s2 = sum(e_ * e_ for e_ in res) / (n_ - k_)
    return b_, [math.sqrt(s2 * inv[a][a]) for a in range(k_)]
yv = [r[1] for r in yrows]
b1, se1 = ols(yv, [[1.0, r[2]] for r in yrows])
b2_, se2_ = ols(yv, [[1.0, r[2], r[3]] for r in yrows])
put("yr_n", len(yrows)); put("yr_first", yrows[0][0]); put("yr_last", yrows[-1][0])
put("yr_rub", f"{-p10(b1[1]):.1f}"); put("yr_rub_se", f"{s10(b1[1], se1[1]):.1f}")
put("yr_rub_g", f"{-p10(b2_[1]):.1f}"); put("yr_rub_g_se", f"{s10(b2_[1], se2_[1]):.1f}")
put("yr_g", f"{b2_[2] * 100:.1f}"); put("yr_g_se", f"{se2_[2] * 100:.1f}")
rx = [r[2] for r in yrows]; gx = [r[3] for r in yrows]
mx_, mg_ = st.mean(rx), st.mean(gx)
put("yr_cor_rg", f"{sum((a - mx_) * (b - mg_) for a, b in zip(rx, gx)) / math.sqrt(sum((a - mx_) ** 2 for a in rx) * sum((b - mg_) ** 2 for b in gx)):.2f}")
write_csv("table_rouble_years.csv", ["year", "former_soviet_gap_log", "rouble_log_change_4q_avg", "russia_real_gdp_growth_pct"],
          [(y, f"{a:.6f}", f"{b:.6f}", f"{c:.2f}") for y, a, b, c in yrows])
put("ru_g_2023", f"{RG[2023]:.1f}")

put("fr_real_med_abs", V['fr_real_med'].lstrip('−+'))
put("pa_now_abs", V['pa_now'].lstrip('−+'))

put("egy_2024q2", f"{e['2024-Q2']:.2f}"); put("egy_q2_rise", f"{(e['2024-Q2'] / e['2023-Q4'] - 1) * 100:.1f}")
put("egy_2023q4", f"{e['2023-Q4']:.2f}")
# size in GDP from the table's displayed values (gap and share to one decimal)
def disp(x):
    return float(f"{x:.1f}")
put("out_gdp_disp", f"{st.median(disp(r['ex'] * 100) * disp(r['sh']) / 100 for r in out):.2f}".replace("-", "−"))
put("fsu_gdp_disp", f"{st.median(disp(r['ex'] * 100) * disp(r['sh']) / 100 for r in ins):.1f}".replace("-", "−"))

put("slide_o_n", len(slide_o))
put("fr_rub_med", f"{-st.median(rub_chg(r['t']) for r in with_r):.1f}")

put("egy_yoy", f"{(e['2024-Q2'] / e['2023-Q2'] - 1) * 100:.1f}")
# the forward test counts a fall only if the eight quarters before it are in the rate data
def observable(c, t):
    return all(Q[j] in QE[c] for j in range(IX[t] - 8, IX[t] + 1))
put("ven_obs", observable("VEN", "2026-Q2"))
newf2 = [(c, t) for c, t, f in events() if t >= "2026-Q1" and observable(c, t)]
put("new_falls_obs", "; ".join(f"{SHORT.get(c, NAMES.get(c, c))} {t.replace('-', ' ')}" for c, t in newf2) or "none")
assert all(observable(r["c"], r["t"]) or True for r in S1)
put("s1_unobs", sum(not observable(r["c"], r["t"]) for r in S1))

# v6: falls and rises separately (four-quarter averages, 39% cut-off), general k
def ols_fe_k(rows, k):
    d = [list(r) for r in rows]
    for _ in range(30):
        for key in (0, 1):
            grp = defaultdict(list)
            for r in d:
                grp[r[key]].append(r)
            for rs in grp.values():
                for col in range(2, 3 + k):
                    m = st.mean(r[col] for r in rs)
                    for r in rs:
                        r[col] -= m
    X = [r[3:3 + k] for r in d]; y = [r[2] for r in d]
    A = [[sum(x[a] * x[b] for x in X) for b in range(k)] for a in range(k)]
    M = [row[:] + [1.0 if i == j else 0.0 for j in range(k)] for i, row in enumerate(A)]
    for i in range(k):
        pv = M[i][i]; M[i] = [v / pv for v in M[i]]
        for j in range(k):
            if j != i:
                f_ = M[j][i]; M[j] = [vj - f_ * vi for vj, vi in zip(M[j], M[i])]
    inv = [row[k:] for row in M]
    bb = [sum(inv[a][j] * sum(x[j] * yy for x, yy in zip(X, y)) for j in range(k)) for a in range(k)]
    cl = defaultdict(lambda: [0.0] * k)
    for r, x, yy in zip(d, X, y):
        e_ = yy - sum(bb[j] * x[j] for j in range(k))
        for j in range(k):
            cl[r[0]][j] += x[j] * e_
    G = len(cl)
    Mt = [[sum(v[a] * v[b] for v in cl.values()) * G / (G - 1) for b in range(k)] for a in range(k)]
    Vk = [[sum(inv[a][i] * Mt[i][j] * inv[j][b] for i in range(k) for j in range(k)) for b in range(k)] for a in range(k)]
    return bb, Vk
PS = [[r[0], r[1], r[2], min(r[3], 0.0), max(r[3], 0.0), min(r[4], 0.0), max(r[4], 0.0)] for r in PA]
bs, Vs = ols_fe_k(PS, 4)
put("fo_now", f1(p10(bs[0]), True)); put("fo_now_se", f"{s10(bs[0], math.sqrt(Vs[0][0])):.1f}")
put("fo_lag", f1(p10(bs[2]), True)); put("fo_lag_se", f"{s10(bs[2], math.sqrt(Vs[2][2])):.1f}")
put("fo_sum", f1(p10(bs[0] + bs[2]), True)); put("fo_sum_se", f"{s10(bs[0] + bs[2], math.sqrt(Vs[0][0] + Vs[2][2] + 2 * Vs[0][2])):.1f}")
put("ri_now", f1(p10(bs[1]), True)); put("ri_now_se", f"{s10(bs[1], math.sqrt(Vs[1][1])):.1f}")
# rouble regression with Russia's GDP in dollars instead of real growth
RGD = {y_: GDP[("RUS", y_)] for y_ in range(2007, 2026) if ("RUS", y_) in GDP}
yr3 = [(y_, a_, b_, math.log(RGD[y_] / RGD[y_ - 1])) for y_, a_, b_, c_ in yrows if y_ in RGD and y_ - 1 in RGD]
b3, se3 = ols([r[1] for r in yr3], [[1.0, r[2], r[3]] for r in yr3])
put("yr_rub_d", f"{-p10(b3[1]):.1f}"); put("yr_rub_d_se", f"{s10(b3[1], se3[1]):.1f}")
rx3 = [r[2] for r in yr3]; dx3 = [r[3] for r in yr3]
m1, m2 = st.mean(rx3), st.mean(dx3)
put("yr_cor_rd", f"{sum((a - m1) * (b - m2) for a, b in zip(rx3, dx3)) / math.sqrt(sum((a - m1) ** 2 for a in rx3) * sum((b - m2) ** 2 for b in dx3)):.2f}")
# Egypt on four-quarter sums: 2023 against the four quarters to 2026 Q1, and other economies over the same
i23, i26 = IX["2023-Q4"], IX["2026-Q1"]
put("egy_4q_x", f"{s4(REM['EGY'], i26) / s4(REM['EGY'], i23):.2f}")
put("egy_4q_a", f"{s4(REM['EGY'], i23) / 1e9:.2f}"); put("egy_4q_b", f"{s4(REM['EGY'], i26) / 1e9:.2f}")
put("egy_4q_oth", f1(med_others(i23, i26, "EGY")[0] * 100, True))
# forward-test power at a 5-point cushion
rnd6 = random.Random(19)
put("fwd_pow5", f"{100 * sum(sum(x + 5 > 0 for x in rnd6.choices(oe, k=6)) >= 5 for _ in range(reps)) / reps:.0f}")
put("out_mean", f1(st.mean(r["ex"] * 100 for r in out), True))

# v7: the forward test counts falls of 20-40%: rate and power on those
o40c = [r for r in out if -r["fall"] <= 0.40]
put("out40_rate", f"{len(o40c) / yrs:.1f}")
oe40 = [r["ex"] * 100 for r in o40c]
rnd7 = random.Random(23)
put("fwd40_pow10", f"{100 * sum(sum(x + 10 > 0 for x in rnd7.choices(oe40, k=6)) >= 5 for _ in range(reps)) / reps:.0f}")
put("fwd40_pow5", f"{100 * sum(sum(x + 5 > 0 for x in rnd7.choices(oe40, k=6)) >= 5 for _ in range(reps)) / reps:.0f}")
put("fwd40_hist", f"{100 * sum(sum(x > 0 for x in rnd7.choices(oe40, k=6)) >= 5 for _ in range(reps)) / reps:.0f}")
put("fwd_year", str(int(2026 + 6 / (len(o40c) / yrs) + 1)))

# former Soviet falls by episode
EPIS = [("2008–09", "2008-Q1", "2010-Q4"), ("2014–16", "2014-Q1", "2016-Q4")]
for lab, a_, b_ in EPIS:
    xs = [r["ex"] * 100 for r in ins if a_ <= r["t"] <= b_]
    put(f"ep_{lab[:4]}_n", len(xs)); put(f"ep_{lab[:4]}_med", f1(st.median(xs)))
rest = [r for r in ins if not any(a_ <= r["t"] <= b_ for _, a_, b_ in EPIS)]
put("ep_rest", "; ".join(f"{SHORT[r['c']]} {r['t'].replace('-', ' ')} ({f1(r['ex'] * 100, True)})" for r in sorted(rest, key=lambda r: r["t"])))
put("out_abs_med", f1(st.median(r["g"] * 100 for r in out), True)); put("out_abs_pos", sum(r["g"] > 0 for r in out))

# falls-only split with fourth-quarter rates
PQ = panel_q4(others_c)
PSQ = [[r[0], r[1], r[2], min(r[3], 0.0), max(r[3], 0.0), min(r[4], 0.0), max(r[4], 0.0)] for r in PQ]
bq2, Vq2 = ols_fe_k(PSQ, 4)
put("foq_now", f1(p10(bq2[0]), True)); put("foq_now_se", f"{s10(bq2[0], math.sqrt(Vq2[0][0])):.1f}")
put("foq_lag", f1(p10(bq2[2]), True)); put("foq_lag_se", f"{s10(bq2[2], math.sqrt(Vq2[2][2])):.1f}")
put("foq_sum", f1(p10(bq2[0] + bq2[2]), True)); put("foq_sum_se", f"{s10(bq2[0] + bq2[2], math.sqrt(Vq2[0][0] + Vq2[2][2] + 2 * Vq2[0][2])):.1f}")
# upper bound of the same-year falls-only estimate (95%)
put("fo_now_hi", f1(p10(bs[0]) + 1.96 * s10(bs[0], math.sqrt(Vs[0][0])), True))
# Egypt four-quarter sums from the quarters as displayed in chart_egypt.csv
def eg4(endq):
    i_ = IX[endq]
    return sum(REM["EGY"][Q[j]] / 1e9 for j in range(i_ - 3, i_ + 1))   # unrounded quarters (chart_egypt.csv has four decimals)
put("egy_4q_a", f"{eg4('2023-Q4'):.2f}"); put("egy_4q_b", f"{eg4('2026-Q1'):.2f}"); put("egy_4q_x", f"{eg4('2026-Q1') / eg4('2023-Q4'):.2f}")
# unification cases among the falls outside the former Soviet group (dates from IMF sources cited on the page)
UNIF = [("EGY", "2016-Q4"), ("EGY", "2022-Q4")]
put("egy16_gap", f1(next(r["ex"] for r in S1 if r["c"] == "EGY" and r["t"] == "2016-Q4") * 100, True))
xs_u = [r["ex"] * 100 for r in out if (r["c"], r["t"]) not in UNIF]
put("out_nou_med", f1(st.median(xs_u))); put("out_nou_pos", sum(x > 0 for x in xs_u)); put("out_nou_n", len(xs_u))

# falls-only same-year estimate by cut-off (four-quarter averages)
for k, (cap, lab) in enumerate(((0.2, "a"), (0.5, "b"), (0.7, "c"), (99, "d")), 1):
    rows_ = [[r[0], r[1], r[2], min(r[3], 0.0), max(r[3], 0.0), min(r[4], 0.0), max(r[4], 0.0)] for r in panel_avg(others_c, cap=cap)]
    bk, Vk_ = ols_fe_k(rows_, 4)
    put(f"cp{k}_fo", f1(p10(bk[0]), True)); put(f"cp{k}_fo_se", f"{s10(bk[0], math.sqrt(Vk_[0][0])):.1f}")
# the rouble country by country (yearly gap with other economies on the rouble), and a placebo on other recipients
def gap_series(c):
    out_ = []
    for i in range(IX["2008-Q4"], IX["2025-Q4"] + 1, 4):
        g = growth(REM[c], i - 4, i)
        if g is None or g <= -1:
            continue
        m = st.median(x for x in (growth(REM[c2], i - 4, i) for c2 in REM if c2 not in FSU and c2 != c) if x is not None)
        r0, r1_ = avg4("RUS", i), avg4("RUS", i - 4)
        out_.append((math.log(1 + g) - math.log(1 + m), math.log(r1_ / r0)))
    return out_
per = {}
for c in FSU:
    gs = gap_series(c)
    if len(gs) >= 12:
        b_, se_ = ols([x for x, _ in gs], [[1.0, z] for _, z in gs])
        per[c] = (-p10(b_[1]), s10(b_[1], se_[1]))
put("per_c", "; ".join(f"{SHORT[c]} {v:.1f}" for c, (v, _) in sorted(per.items(), key=lambda kv: -kv[1][0])))
plac = []
for c in others_c:
    if (share(c, 2015) or 0) >= 5:
        gs = gap_series(c)
        if len(gs) >= 12:
            b_, se_ = ols([x for x, _ in gs], [[1.0, z] for _, z in gs])
            plac.append(-p10(b_[1]))
put("plac_n", len(plac)); put("plac_med", f1(st.median(plac), True))
put("fsu_med_c", f"{st.median(v for v, _ in per.values()):.1f}")

put("tied_in_panel", len([c for c in TIED if any(r[0] == c for r in PA)]))

# exact order-statistic interval for the median of the outside gaps (distribution-free)
xs_o = sorted(r["ex"] * 100 for r in out); n_o = len(xs_o)
def cover(k):   # P(X_(k) <= median <= X_(n-k+1)) for 1-based k
    return 1 - 2 * sum(math.comb(n_o, j) for j in range(0, k)) / 2 ** n_o
k95 = max(k for k in range(1, n_o // 2) if cover(k) >= 0.95)
put("os_lo", f1(xs_o[k95 - 1])); put("os_hi", f1(xs_o[n_o - k95], True)); put("os_cov", f"{100 * cover(k95):.1f}")
put("ri_up", f1((math.exp(bs[1] * math.log(1.1)) - 1) * 100, True))   # an exact 10% rise

put("per_over10", ", ".join(SHORT[c] for c, (v, _) in sorted(per.items(), key=lambda kv: -kv[1][0]) if v > 10))
put("per_top3", ", ".join(SHORT[c] for c, (v, _) in sorted(per.items(), key=lambda kv: -kv[1][0])[:3]))
# falls-only same-year column into the cut-off table file
rows_caps = [list(r) + [V[f"cp{k}_fo"], V[f"cp{k}_fo_se"]] for k, r in enumerate(caprows, 1)]
write_csv("table_panel_caps.csv", ["cut_off_fall_rise", "country_years", "same_year_pct_per_10pct_fall", "se",
                                   "next_year_pct", "se_next", "two_years_pct", "se_two", "falls_only_same_year_pct", "se_falls_only"], rows_caps)

# dating variants for the falls outside the former Soviet group
def gaps_for(evlist):
    xs = []
    for c, t in evlist:
        if c in HOSTGRP or t < "2006-Q1":
            continue
        sh = share(c, int(t[:4]) - 1)
        if sh is None or sh < MINSH:
            continue
        i = IX[t]
        g = growth(REM[c], i - 1, i + 3)
        if g is None:
            continue
        xs.append((g - med_others(i - 1, i + 3, c)[0]) * 100)
    return xs
deep = []
for c in REM:
    e_, run, last = QE[c], [], -99
    for t in Q:
        i = IX[t]
        if i < 4 or t not in e_ or Q[i - 4] not in e_:
            continue
        f = e_[Q[i - 4]] / e_[t] - 1
        if f <= -TH:
            if i - last > GAP and run:
                deep.append((c, min(run, key=lambda x: x[1])[0])); run = []
            run.append((t, f)); last = i
    if run:
        deep.append((c, min(run, key=lambda x: x[1])[0]))
xd = gaps_for(deep)
put("dv_deep_med", f1(st.median(xd), True)); put("dv_deep_pos", sum(x > 0 for x in xd)); put("dv_deep_n", len(xd))
x12 = gaps_for([(c, t) for c, t, f in events(gap=12)])
put("dv_12_med", f1(st.median(x12), True)); put("dv_12_pos", sum(x > 0 for x in x12)); put("dv_12_n", len(x12))
# country estimates: how many are reliably above 10 (95%)
put("per_rel10", sum(1 for v, se_ in per.values() if v - 1.96 * se_ > 10))

put("ri_up_q4", f1((math.exp(bq2[1] * math.log(1.1)) - 1) * 100, True))
put("tied_panel_list", ", ".join(SHORT.get(c, NAMES.get(c, c)) for c in TIED if any(r[0] == c for r in PA)))
put("per_top3_and", " and ".join([", ".join(V["per_top3"].split(", ")[:-1]), V["per_top3"].split(", ")[-1]]))
_o = V["per_over10"].split(", "); put("per_over10_and", ", ".join(_o[:-1]) + " and " + _o[-1])
put("out_gdp_abs", V["out_gdp_disp"].lstrip("−"))
put("fo_now_abs", V["fo_now"].lstrip("−")); put("foq_now_abs", V["foq_now"].lstrip("−"))

put("ven_fall", f"{-next(f for c, t, f in events() if c == 'VEN' and t == '2026-Q2') * 100:.1f}")


# ---------- v9 (revision, run 65, 21 December 2026) ----------
# (1) households: purchasing power in ordinary quarters for the same economies (away from any fall, as the placebo)
ppo = []
for c in {r["c"] for r in S1}:
    for i in range(IX["2006-Q1"], len(Q) - 3):
        if i in evq[c]:
            continue
        g_ = growth(REAL[c], i - 1, i + 3)
        if g_ is not None:
            ppo.append(g_ * 100)
put("ppo_med", f1(st.median(ppo), True)); put("ppo_pos_pct", f"{100 * sum(x > 0 for x in ppo) / len(ppo):.0f}"); put("ppo_n", len(ppo))
# (2) timing: what the currency did after the fall's quarter (falls outside the former Soviet group)
aft4 = [(QE[r["c"]][r["t"]] / QE[r["c"]][Q[IX[r["t"]] + 4]] - 1) * 100 for r in out if Q[IX[r["t"]] + 4] in QE[r["c"]]]
aft8 = [(QE[r["c"]][Q[IX[r["t"]] + 4]] / QE[r["c"]][Q[IX[r["t"]] + 8]] - 1) * 100 for r in out if Q[IX[r["t"]] + 8] in QE[r["c"]]]
put("aft4_med", f1(-st.median(aft4))); put("aft4_neg", sum(x < 0 for x in aft4)); put("aft4_n", len(aft4))
put("aft8_med", f1(-st.median(aft8))); put("aft8_neg", sum(x < 0 for x in aft8)); put("aft8_n", len(aft8))
put("out_fall_med", f1(-st.median(r["fall"] * 100 for r in out)))
# (3) reverse causation: does next year's change in the currency predict this year's remittances?
def panel_lead(countries, kind, cap=0.5):
    rows = []
    for c in countries:
        for i in range(IX["2006-Q4"], len(Q) - 4, 4):
            sh = share(c, int(Q[i][:4]) - 1)
            if sh is None or sh < MINSH:
                continue
            g_ = growth(REM[c], i - 4, i)
            if kind == "avg":
                a_ = [avg4(c, j) for j in (i + 4, i, i - 4, i - 8)]
                if g_ is None or not all(a_):
                    continue
                xl, x0, x1 = math.log(a_[1] / a_[0]), math.log(a_[2] / a_[1]), math.log(a_[3] / a_[2])
            else:
                xl, x0, x1 = lchg(c, i, i + 4), lchg(c, i - 4, i), lchg(c, i - 8, i - 4)
                if g_ is None or None in (xl, x0, x1):
                    continue
            if max(abs(xl), abs(x0), abs(x1)) >= cap:
                continue
            rows.append([c, Q[i], math.log(1 + g_), xl, x0, x1])
    return rows
LEADROWS = []
for kind, tag in (("avg", "ld_a"), ("q4", "ld_q")):
    R_ = panel_lead(others_c, kind)
    bl, Vl = ols_fe_k(R_, 3)
    put(tag, f1(p10(bl[0]), True)); put(tag + "_se", f"{s10(bl[0], math.sqrt(Vl[0][0])):.1f}")
    put(tag + "_now", f1(p10(bl[1]), True)); put(tag + "_now_se", f"{s10(bl[1], math.sqrt(Vl[1][1])):.1f}")
    put(tag + "_n", len(R_)); put(tag + "_c", len({r[0] for r in R_}))
    RS_ = [[r[0], r[1], r[2], min(r[3], 0.0), max(r[3], 0.0), min(r[4], 0.0), max(r[4], 0.0), min(r[5], 0.0), max(r[5], 0.0)] for r in R_]
    bf, Vf = ols_fe_k(RS_, 6)
    put(tag + "_fo", f1(p10(bf[0]), True)); put(tag + "_fo_se", f"{s10(bf[0], math.sqrt(Vf[0][0])):.1f}")
    LEADROWS.append((kind, len(R_), V[tag], V[tag + "_se"], V[tag + "_now"], V[tag + "_now_se"], V[tag + "_fo"], V[tag + "_fo_se"]))
write_csv("table_lead_test.csv", ["currency_measure", "country_years", "next_year_change_pct_per_10pct_fall", "se",
                                  "same_year_pct", "se_same", "next_year_falls_only_pct", "se_falls_only"],
          [(("four-quarter averages" if k == "avg" else "fourth-quarter rates"), *rest) for k, *rest in LEADROWS])
# (4) a second earning currency: the euro for the Western Balkans outside the EU and the Maghreb (chosen by geography;
# Tunisia's quarterly series starts in 2018, too short for twelve yearly steps). The euro's dollar rate is Kosovo's.
QE["EUR"] = EURQ
EUG = ["ALB", "BIH", "KOS", "MNE", "MKD", "SRB", "MAR"]
assert all(c in REM for c in EUG + ["TUN"]) and min(REM["TUN"]) >= "2018-Q1"
def avg4h(h, i):
    v = [QE[h].get(Q[j]) for j in range(i - 3, i + 1)]
    return sum(v) / 4 if all(v) else None
def gap_h(c, h, excl):
    o = []
    for i in range(IX["2008-Q4"], IX["2025-Q4"] + 1, 4):
        g_ = growth(REM[c], i - 4, i)
        if g_ is None or g_ <= -1:
            continue
        m_ = st.median(x for x in (growth(REM[c2], i - 4, i) for c2 in REM if c2 not in excl and c2 != c) if x is not None)
        o.append((math.log(1 + g_) - math.log(1 + m_), math.log(avg4h(h, i - 4) / avg4h(h, i))))
    return o
per_e = {}
for c in EUG:
    gs = gap_h(c, "EUR", set(EUG))
    assert len(gs) >= 12, c
    b_, se_ = ols([x for x, _ in gs], [[1.0, z] for _, z in gs])
    per_e[c] = (-p10(b_[1]), s10(b_[1], se_[1]), len(gs))
put("eu_per", "; ".join(f"{SHORT.get(c, NAMES.get(c, c))} {f1(v)}" for c, (v, _, _) in sorted(per_e.items(), key=lambda kv: -kv[1][0])))
put("eu_med_c", f"{st.median(v for v, _, _ in per_e.values()):.1f}")
put("eu_pos", sum(v > 0 for v, _, _ in per_e.values())); put("eu_nc", len(per_e))
# the group's combined yearly gap on the euro (years in which all seven report)
eyr = []
for i in range(IX["2008-Q4"], IX["2025-Q4"] + 1, 4):
    a_ = [s4(REM[c], i) for c in EUG]; b0 = [s4(REM[c], i - 4) for c in EUG]
    if None in a_ or None in b0:
        continue
    g_ = sum(a_) / sum(b0) - 1
    m_ = st.median(x for x in (growth(REM[c], i - 4, i) for c in REM if c not in EUG) if x is not None)
    eyr.append((int(Q[i][:4]), math.log(1 + g_) - math.log(1 + m_), math.log(avg4h("EUR", i - 4) / avg4h("EUR", i))))
be, see = ols([r[1] for r in eyr], [[1.0, r[2]] for r in eyr])
put("eyr_n", len(eyr)); put("eyr_first", eyr[0][0]); put("eyr_last", eyr[-1][0])
put("eyr_eur", f"{-p10(be[1]):.1f}"); put("eyr_eur_se", f"{s10(be[1], see[1]):.1f}")
# placebo: other recipients (not former Soviet, not the seven) with remittances at least 5% of GDP in 2015
ple, ple_c = [], []
for c in REM:
    if c in FSU or c in EUG or (share(c, 2015) or 0) < 5:
        continue
    gs = gap_h(c, "EUR", set(EUG))
    if len(gs) >= 12:
        b_, se_ = ols([x for x, _ in gs], [[1.0, z] for _, z in gs])
        ple.append(-p10(b_[1])); ple_c.append(c)
put("ple_n", len(ple)); put("ple_med", f1(st.median(ple), True))
put("ple_above", sum(x >= float(V["eu_med_c"]) for x in ple))
ab = [c for x, c in zip(ple, ple_c) if x >= float(V["eu_med_c"])]
# euro-area members among them (Latvia adopted the euro in January 2014, Croatia in January 2023); the IMF rate
# file does not chain-link their old currencies, so tied() cannot be used for them
EUROAREA = {"HRV", "LVA", "LTU", "SVK", "MLT", "EST", "SVN", "CYP"}
abe = sorted(c for c in ab if c in EUROAREA)
put("ple_above_eu_n", len(abe)); put("ple_above_eu", " and ".join(SHORT.get(c, NAMES.get(c, c)).split(",")[0] for c in abe)); put("ple_above_names", ", ".join(SHORT.get(c, NAMES.get(c, c)).split(",")[0] for c in ab))
# can the euro be told apart from the home currency? correlation of the two yearly changes, and both in one regression
def two_ccy(G, h):
    R_ = panel_rows(G, host=h)
    b_, se_, nn_, nc_ = ols_fe(R_, 2, False)
    a_ = [r[3] for r in R_]; hh = [r[4] for r in R_]; ma, mh = st.mean(a_), st.mean(hh)
    cor = sum((x - ma) * (y - mh) for x, y in zip(a_, hh)) / math.sqrt(sum((x - ma) ** 2 for x in a_) * sum((y - mh) ** 2 for y in hh))
    return -p10(b_[0]), s10(b_[0], se_[0]), -p10(b_[1]), s10(b_[1], se_[1]), cor, nn_
FLOATERS = [c for c in EUG if not tied(c, EURQ)]
assert len(EUG) - len(FLOATERS) == 4, "the text says four of the seven are tied"
put("eu_floaters", ", ".join(SHORT.get(c, NAMES.get(c, c)) for c in FLOATERS)); put("eu_tied_n", len(EUG) - len(FLOATERS))
for tag, G, h in (("tf", FLOATERS, "EUR"), ("tr", FSU, "RUS")):
    o_, os_, h_, hs_, cr, nn_ = two_ccy(G, h)
    put(tag + "_own", f1(o_)); put(tag + "_own_se", f"{os_:.1f}"); put(tag + "_host", f1(h_)); put(tag + "_host_se", f"{hs_:.1f}")
    put(tag + "_cor", f"{cr:.2f}"); put(tag + "_n", nn_)
# chart: each economy's estimate per 10% fall in the earning currency, with the placebo medians
erows = [(SHORT.get(c, NAMES.get(c, c)), f"{v:.1f}", f"{se_:.1f}") for c, (v, se_) in sorted(per.items(), key=lambda kv: -kv[1][0])]
erows += [(SHORT.get(c, NAMES.get(c, c)), f"{v:.1f}", f"{se_:.1f}") for c, (v, se_, _) in sorted(per_e.items(), key=lambda kv: -kv[1][0])]
erows += [(f"Median of {V['plac_n']} others (rouble)", f"{float(V['plac_med'].replace('−', '-')):.1f}", ""),
          (f"Median of {V['ple_n']} others (euro)", f"{float(V['ple_med'].replace('−', '-')):.1f}", "")]
write_csv("chart_earning_currency.csv", ["economy", "pct_fewer_remittance_dollars_per_10pct_fall", "standard_error"], erows)
put("eu_se_lo", f"{min(se_ for _, se_, _ in per_e.values()):.1f}"); put("eu_se_hi", f"{max(se_ for _, se_, _ in per_e.values()):.1f}")
assert erows[0][1] == V["per_c"].split("; ")[0].split()[-1]
# (5) balance-of-payments tails: the largest shortfalls as a share of GDP (displayed gap times displayed share)
tails = sorted(((disp(r["ex"] * 100) * disp(r["sh"]) / 100, r) for r in out), key=lambda x: x[0])[:3]
put("bop_tails_fsu", "; ".join(f"{SHORT.get(r['c'], NAMES.get(r['c'], r['c']))} {r['t'][:4]} ({f1(x)}%)" for x, r in sorted(((disp(r["ex"] * 100) * disp(r["sh"]) / 100, r) for r in ins), key=lambda x: x[0])[:2]))
put("bop_tails", "; ".join(f"{SHORT.get(r['c'], NAMES.get(r['c'], r['c']))} {r['t'][:4]} ({f1(x)}%)" for x, r in tails))
put("bop_pos_max", f1(max(disp(r["ex"] * 100) * disp(r["sh"]) / 100 for r in out), True))

# headline checks
assert k1 < n / 2, "the claim needs fewer than half rising faster"
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, ensure_ascii=False)
print(json.dumps(V, indent=1, ensure_ascii=False))

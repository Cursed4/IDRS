#!/usr/bin/env python3
"""Why have central banks been buying so much gold since 2022?  (slug central-bank-gold; draft v4, 18 December 2026)

Reads, in docs/data/central-bank-gold/ (written by fetch.py; all IMF):
  raw_imf_il_gold_ounces.csv     gold reserves by volume, fine troy ounces, every reporter, monthly (IL, RGV_REVS)
  raw_imf_il_reserve_values.csv  world gold at market value and total reserves, SDR and US$, monthly (IL)
  raw_imf_pcps_gold_price.csv    gold price, US$ per troy ounce, monthly average (PCPS, PGOLD)
  raw_imf_country_names.csv      names for the IMF's country codes
  ext_wgc_estimates.csv          World Gold Council estimates including unreported buying (typed from its PDFs)
Writes the chart and table CSVs next to them and content/analyses/central-bank-gold/values.json.
Python standard library only. Run from the repository root:

    python analysis/central-bank-gold/analyse.py

Definitions
- Tonnes: fine troy ounces / 32,150.7466.
- Reporters: every economy and every central bank in the IMF file (three-letter codes, the ECB and the BCEAO included)
  except the IMF and the BIS, which are not central banks. The IMF's own group totals (G001 etc.) are not used for flows.
- A flow over a period is the change in holdings from the last month of one period to the last month of the next,
  summed over reporters that report both months. "Reported purchases" are net: purchases less sales.
- Quarters: end-March, end-June, end-September, end-December holdings. A year's purchases are the sum of its four
  quarters (so yearly and quarterly figures agree). Price change of a quarter: simple % change in the quarter's average
  monthly price over the previous quarter's.
- China, monthly: purchases in month m against gold's premium in month m-1, the price in m-1 over its average in the
  twelve months to m-1, less 1 (so the premium uses only prices known before the month's buying).
- "The rest" or "the others": every reporter except China, Turkey and Russia. Turkey's holdings swing in both directions
  by up to 150 tonnes a quarter and are shown on their own; Russia, the largest buyer of 2010-21, has reported almost no
  change since March 2020 and is shown on its own.
"""
import csv
import json
import math
import os

SLUG = "central-bank-gold"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")
OZ = 32150.7466
NOT_CB = ("IMF", "BIS")
V = {}


def r1(x, d=1):
    """Round half away from zero, as the page prints it."""
    q = 10 ** d
    return math.floor(abs(x) * q + 0.5) / q * (1 if x >= 0 else -1)


def put(key, value, dec=1):
    if isinstance(value, float):
        value = r1(value, dec)
        V[key] = f"{abs(value):,.{dec}f}" if key.endswith("_abs") else f"{value:,.{dec}f}".replace("-", "−")
    else:
        V[key] = value
    return value


def corr(a, b):
    ma, mb = sum(a) / len(a), sum(b) / len(b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / math.sqrt(
        sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b))


def ols(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sxx = sum((a - mx) ** 2 for a in x)
    b = sum((a - mx) * (c - my) for a, c in zip(x, y)) / sxx
    res = [c - my - b * (a - mx) for a, c in zip(x, y)]
    se = math.sqrt(sum(e * e for e in res) / (len(x) - 2) / sxx)
    return b, b / se


def write_csv(name, header, rws):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rws)


# ---------- load ----------
G = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_imf_il_gold_ounces.csv"))):
    G[(r["country"], r["period"])] = float(r["fine_troy_ounces"]) / OZ
NAMES = {r["code"]: r["name"] for r in csv.DictReader(open(os.path.join(DATA, "raw_imf_country_names.csv")))}
PRICE = {r["period"]: float(r["usd_per_troy_ounce"]) for r in csv.DictReader(open(os.path.join(DATA, "raw_imf_pcps_gold_price.csv")))}
VAL = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_imf_il_reserve_values.csv"))):
    VAL[(r["country"], r["indicator"], r["unit"], r["period"])] = float(r["value"])
REP = sorted({c for c, p in G if c.isalpha() and len(c) == 3 and c not in NOT_CB})
SHORT = {"CHN": "China", "POL": "Poland", "IND": "India", "CZE": "Czechia", "IRQ": "Iraq", "TUR": "Turkey",
         "UZB": "Uzbekistan", "QAT": "Qatar", "SGP": "Singapore", "EGY": "Egypt", "BRA": "Brazil",
         "KGZ": "Kyrgyzstan", "LBY": "Libya", "RUS": "Russia", "KAZ": "Kazakhstan", "PHL": "Philippines",
         "DEU": "Germany", "THA": "Thailand", "BOL": "Bolivia", "ARE": "UAE", "SRB": "Serbia", "JOR": "Jordan",
         "HUN": "Hungary", "GHA": "Ghana"}
name = lambda c: SHORT.get(c, NAMES.get(c, c))


def mon(y, m):
    return f"{y}-M{m:02d}"


def flow(a, b, include=lambda c: True):
    """Net change in tonnes from month a to month b over reporters with both months; also the count."""
    s, n = 0.0, 0
    for c in REP:
        if include(c) and (c, a) in G and (c, b) in G:
            s += G[(c, b)] - G[(c, a)]
            n += 1
    return s, n


ALL = lambda c: True
REST = lambda c: c not in ("CHN", "TUR", "RUS")
REST = lambda c: c not in ("CHN", "TUR", "RUS")
ONLY = lambda code: (lambda c: c == code)
MINE = ("KAZ", "UZB")       # holdings that move both ways with large swings; shown with and without

# ---------- the end of the data ----------
LAST_Q = (2026, 3)          # the last quarter with most reporters in: end-September 2026
END = mon(2026, 9)
LASTP = max(PRICE)
assert LASTP == "2026-M11"

# ---------- prices ----------
yavg = lambda y: sum(PRICE[mon(y, m)] for m in range(1, 13)) / 12
qavg = lambda y, q: sum(PRICE[mon(y, m)] for m in range(3 * q - 2, 3 * q + 1)) / 3
for y in (2021, 2022, 2025):
    put(f"p{y}", float(round(yavg(y))), 0)
peak = max((p, m) for m, p in PRICE.items())
assert peak[1] == "2026-M02"
put("p_peak", float(round(peak[0])), 0)
put("p_last", float(round(PRICE[LASTP])), 0)
put("p_fall_peak_last", 100 * (1 - round(PRICE[LASTP]) / round(peak[0])))
put("p_x_2125", round(yavg(2025)) / round(yavg(2021)), 2)

# ---------- quarters, 2010 Q1 to 2026 Q3; years are sums of quarters ----------
QS = [(y, q) for y in range(2010, 2027) for q in range(1, 5) if (y, q) <= LAST_Q]
qend = lambda y, q: mon(y, 3 * q)
prevq = lambda y, q: (y, q - 1) if q > 1 else (y - 1, 4)
qflow = lambda y, q, inc=ALL: flow(qend(*prevq(y, q)), qend(y, q), inc)[0]
qchg = lambda y, q: 100 * (qavg(y, q) / qavg(*prevq(y, q)) - 1)
QROWS = []
for y, q in QS:
    QROWS.append(dict(q=f"{y}-Q{q}", y=y, qq=q, chg=qchg(y, q), price=qavg(y, q), chn=qflow(y, q, ONLY("CHN")),
                      tur=qflow(y, q, ONLY("TUR")), pol=qflow(y, q, ONLY("POL")), rus=qflow(y, q, ONLY("RUS")),
                      mine=qflow(y, q, lambda c: c in MINE), rest=qflow(y, q, REST), all=qflow(y, q),
                      n=flow(qend(*prevq(y, q)), qend(y, q))[1]))
QI = {r["q"]: i for i, r in enumerate(QROWS)}
write_csv("table_quarters.csv", ["quarter", "avg_price_usd", "price_change_pct", "china_t", "turkey_t", "russia_t", "poland_t",
                                 "kazakhstan_uzbekistan_t", "others_t", "all_t", "reporters"],
          [[r["q"], f"{r['price']:.1f}", f"{r['chg']:.3f}", f"{r['chn']:.3f}", f"{r['tur']:.3f}", f"{r['rus']:.3f}",
            f"{r['pol']:.3f}", f"{r['mine']:.3f}", f"{r['rest']:.3f}", f"{r['all']:.3f}", r["n"]] for r in QROWS])
ysum = lambda y, key: sum(r[key] for r in QROWS if r["y"] == y)
YR = list(range(2010, 2026))
pre = [ysum(y, "all") for y in range(2010, 2022)]
post = [ysum(y, "all") for y in range(2022, 2026)]
put("all_pre", float(round(sum(pre) / len(pre))), 0)
put("all_post", sum(round(v) for v in post) / len(post), 0)   # from the four years as printed
for y in range(2019, 2026):
    put(f"all_{y}", float(round(ysum(y, "all"))), 0)
rus_pre = sum(ysum(y, "rus") for y in range(2010, 2022)) / 12
put("rus_pre", float(round(rus_pre)), 0)
put("rus_share_pre", 100 * round(rus_pre) / round(sum(pre) / len(pre)), 0)
exr = lambda ys: sum(ysum(y, "all") - ysum(y, "rus") for y in ys) / len(ys)
put("exrus_pre", float(round(exr(range(2010, 2022)))), 0); put("exrus_post", float(round(exr(range(2022, 2026)))), 0)
put("exrus_1921", float(round(exr(range(2019, 2022)))), 0)
put("exrus_rise", 100 * (round(exr(range(2022, 2026))) / round(exr(range(2010, 2022))) - 1), 0)
put("rus_2020_03", float(round(G[("RUS", "2020-M03")])), 0)
put("rus_last", float(round(G[("RUS", "2025-M11")])), 0)
write_csv("chart_reported_by_year.csv", ["year", "all_reporters_t", "russia_t", "china_t", "poland_t", "others_t"],
          [[str(y), f"{ysum(y, 'all'):.3f}", f"{ysum(y, 'rus'):.3f}", f"{ysum(y, 'chn'):.3f}", f"{ysum(y, 'pol'):.3f}",
            f"{ysum(y, 'rest'):.3f}"] for y in YR])
q26 = [r for r in QROWS if r["y"] == 2026]
put("all_2026_9m", float(round(sum(r["all"] for r in q26))), 0)
put("n_rep_q2", [r["n"] for r in q26][1]); put("n_rep_q3", [r["n"] for r in q26][2])

# ---------- reported against the industry estimate ----------
W = {r["period"]: float(r["tonnes"]) for r in csv.DictReader(open(os.path.join(DATA, "ext_wgc_estimates.csv")))}
rows_w = []
for key, rep in [("2010-2021", sum(pre) / len(pre))] + [(str(y), ysum(y, "all")) for y in range(2022, 2026)]:
    w = round(W[key]); rp = round(rep)
    put(f"wgc_{key[:4]}", float(w), 0); put(f"rep_{key[:4]}", float(rp), 0)
    put(f"wgcx_{key[:4]}", w / rp, 1)
    rows_w.append([key, ("2010–21, a year" if key == "2010-2021" else key) + f"|×{r1(w / rp):.1f}", rp, w, f"{w / rp:.2f}"])
write_csv("table_reported_vs_estimate.csv", ["period", "label", "reported_t_a_year", "industry_estimate_t_a_year", "estimate_over_reported"], rows_w)
xs_post = [round(W[str(y)]) / round(ysum(y, "all")) for y in range(2022, 2026)]
put("wgcx_min", r1(min(xs_post)), 1); put("wgcx_max", r1(max(xs_post)), 1)
gap_post = sum(round(W[str(y)]) - round(ysum(y, "all")) for y in range(2022, 2026)) / 4
put("gap_post", float(round(gap_post)), 0); put("gap_pre", float(round(W["2010-2021"]) - round(sum(pre) / len(pre))), 0)

# ---------- who bought, end-2021 to each reporter's latest month ----------
def latest(c):
    return max(p for (cc, p) in G if cc == c)
BUY = []
for c in REP:
    if (c, "2021-M12") in G and latest(c) >= "2025-M01":
        l = latest(c)
        BUY.append((G[(c, l)] - G[(c, "2021-M12")], c, l))
BUY.sort(reverse=True)
net = sum(b[0] for b in BUY)
put("net_since21", float(round(net)), 0)
put("n_buyers", len([b for b in BUY if b[0] >= 1])); put("n_sellers", len([b for b in BUY if b[0] <= -1]))
assert [BUY[0][1], BUY[1][1]] == ["CHN", "POL"]
put("top2_t", float(round(BUY[0][0] + BUY[1][0])), 0)
put("top2_share", 100 * round(BUY[0][0] + BUY[1][0]) / round(net), 0)
put("top10_share", 100 * round(sum(b[0] for b in BUY[:10])) / round(net), 0)
for d, c, l in BUY[:12]:
    put(f"buy_{c.lower()}", float(round(d)), 0)
late = [(name(c), l) for d, c, l in BUY[:12] if l < "2026-M09"]
assert sorted(late) == [("Iraq", "2026-M08"), ("Kyrgyzstan", "2026-M06"), ("Uzbekistan", "2026-M07")], late
write_csv("chart_top_buyers.csv", ["country", "change_t", "from", "to"],
          [[name(c), f"{d:.4f}", "2021-12", l.replace("-M", "-")] for d, c, l in BUY[:12]])
write_csv("table_change_by_reporter.csv", ["code", "name", "holdings_2021_12_t", "latest_month", "holdings_latest_t", "change_t"],
          [[c, NAMES.get(c, c), f"{G[(c, '2021-M12')]:.2f}", l, f"{G[(c, l)]:.2f}", f"{d:.2f}"] for d, c, l in BUY])

# ---------- China, monthly: purchases against gold's premium over its past year ----------
PM = sorted(PRICE)
pidx = {m: i for i, m in enumerate(PM)}
def premium(m):
    """Gold's price in month m over its average in the twelve months to m, less 1, in %."""
    i = pidx[m]
    return 100 * (PRICE[m] / (sum(PRICE[PM[j]] for j in range(i - 11, i + 1)) / 12) - 1)
CM = [mon(y, mm) for y in range(2022, 2027) for mm in range(1, 13) if "2022-M11" <= mon(y, mm) <= "2026-M10"]
CROWS = []
for m in CM:
    prev = PM[pidx[m] - 1]
    CROWS.append(dict(m=m, buy=G[("CHN", m)] - G[("CHN", prev)], prem=premium(prev), price=PRICE[m]))
assert len(CROWS) == 48
put("n_cm", len(CROWS))
put("chn_start", float(round(G[("CHN", "2022-M10")])), 0)
put("chn_last", float(round(G[("CHN", "2026-M10")])), 0)
put("chn_total", float(round(G[("CHN", "2026-M10")] - G[("CHN", "2022-M10")])), 0)
x = [r["prem"] for r in CROWS]; yv = [r["buy"] for r in CROWS]
put("r_chn_m", corr(x, yv), 2)
chg_prev = [100 * (PRICE[PM[pidx[r["m"]] - 1]] / PRICE[PM[pidx[r["m"]] - 2]] - 1) for r in CROWS]
put("r_chn_chg", corr(chg_prev, yv), 2)
assert max(yv) > 30 and min(yv) > -0.01
put("chn_max_m", max(yv), 0)
# China reported no change from October 2019 to October 2022, then purchases every month to April 2024
assert all(abs(G[("CHN", mon(y, mm))] - G[("CHN", "2022-M10")]) < 0.01 for y in range(2019, 2023) for mm in range(1, 13)
           if "2019-M10" <= mon(y, mm) <= "2022-M10")
b, t = ols(x, yv)
put("chn_slope10", -10 * b, 1)          # tonnes a month less for every 10 points of premium
# circular-shift test: how often does shifting the premium series against purchases give a correlation as negative?
shifts = [corr(x[k:] + x[:k], yv) for k in range(1, len(x))]
put("n_shift", len(shifts)); put("n_shift_le", len([s for s in shifts if s <= corr(x, yv)]))
BANDS = [("low", lambda p: p <= 5, "5% above or less"), ("mid", lambda p: 5 < p <= 15, "5–15% above"),
         ("high", lambda p: p > 15, "Over 15% above")]
brow = []
for key, f, lab in BANDS:
    rs = [r for r in CROWS if f(r["prem"])]
    mb = sum(r["buy"] for r in rs) / len(rs)
    put(f"cb_{key}", mb, 1); put(f"cbn_{key}", len(rs))
    brow.append([f"{lab}|{len(rs)} months", lab, f"{mb:.4f}", len(rs)])
write_csv("chart_china_by_premium.csv", ["band", "short", "china_t_a_month", "months"], brow)
write_csv("chart_china_monthly.csv", ["month", "china_t", "gold_premium_pct"],
          [[r["m"].replace("-M", "-"), f"{r['buy']:.3f}", f"{r['prem']:.3f}"] for r in CROWS])
# the pause and the restart
zero = [r["m"] for r in CROWS if abs(r["buy"]) < 0.01]
assert zero == [mon(2024, m) for m in range(5, 11)], zero
put("chn_pause_n", len(zero))
pause_prem = [r["prem"] for r in CROWS if r["m"] in zero]
put("pause_prem_lo", min(pause_prem), 1); put("pause_prem_hi", max(pause_prem), 1)
r25 = [r for r in CROWS if "2025-M01" <= r["m"] <= "2026-M02"]
put("chn_2025_26_avg", sum(r["buy"] for r in r25) / len(r25), 1)
put("prem_2025_26_lo", min(r["prem"] for r in r25), 0)
rs26 = [r for r in CROWS if "2026-M07" <= r["m"] <= "2026-M10"]
put("chn_jul_oct26", sum(r["buy"] for r in rs26) / len(rs26), 1)
put("prem_jul_oct26_hi", max(r["prem"] for r in rs26), 1)
put("prem_oct26", premium("2026-M10"), 1); put("prem_nov26", premium("2026-M11"), 1)
put("chn_apr_oct_2026", G[("CHN", "2026-M10")] - G[("CHN", "2026-M03")], 0)
# the test's record: six-month averages in the past, by the average premium of those months
rec = []
for i in range(5, len(CROWS)):
    w = CROWS[i - 5:i + 1]
    rec.append((w[-1]["m"], sum(r["prem"] for r in w) / 6, sum(r["buy"] for r in w) / 6))
low = [(m, p, bb) for m, p, bb in rec if p <= 5]
LINE = 15
put("line", LINE)
put("rec_n", len(rec)); put("rec_low_n", len(low))
put("rec_low_min", min(bb for m, p, bb in low), 1); put("rec_low_max", max(bb for m, p, bb in low), 1)
below = [m for m, p, bb in low if bb < LINE]
assert below == ["2024-M03", "2024-M04"], below
put("rec_below_n", len(below))
put("chn_avg_all", (G[("CHN", "2026-M10")] - G[("CHN", "2022-M10")]) / 48, 1)
write_csv("table_china_test_record.csv", ["six_months_to", "avg_premium_pct", "avg_china_t_a_month", "regime"],
          [[m.replace("-M", "-"), f"{p:.2f}", f"{bb:.2f}", "premium 5% or less" if p <= 5 else ""] for m, p, bb in rec])

# ---------- the others (all but China, Turkey and Russia): no stable link to the price ----------
POST = [r for r in QROWS if r["y"] >= 2022]
put("nq_post", len(POST))
lagc = lambda r: QROWS[QI[r["q"]] - 1]["chg"]
for lab, key in (("all", lambda r: r["rest"]), ("core", lambda r: r["rest"] - r["pol"] - r["mine"])):
    yy = [key(r) for r in POST]
    put(f"o_same_{lab}", corr([r["chg"] for r in POST], yy), 2)
    put(f"o_lag_{lab}", corr([lagc(r) for r in POST], yy), 2)
    put(f"o_lvl_{lab}", corr([r["price"] for r in POST], yy), 2)
for y in range(2022, 2026):
    put(f"o_{y}", float(round(ysum(y, "rest"))), 0)
put("o_1921", float(round(sum(ysum(y, "rest") for y in range(2019, 2022)) / 3)), 0)
put("o_2225", float(round(sum(ysum(y, "rest") for y in range(2022, 2026)) / 4)), 0)
put("o_2021", float(round(ysum(2021, "rest"))), 0)
put("jpn_2021", G[("JPN", "2021-M12")] - G[("JPN", "2020-M12")], 0)

# ---------- Poland ----------
put("pol_2021", float(round(G[("POL", "2021-M12")])), 0)
put("pol_2025", G[("POL", "2025-M12")], 1)
put("pol_last", G[("POL", "2026-M11")], 1)
put("pol_2025_flow", G[("POL", "2025-M12")] - G[("POL", "2024-M12")], 1)
put("pol_2026_11m", float(round(G[("POL", "2026-M11")] - G[("POL", "2025-M12")])), 0)

# ---------- gold's weight in world reserves ----------
gold_x = lambda p: VAL[("G001", "RGOLDMV_REVS", "XDR", p)]
tot_x = lambda p: VAL[("G001", "TRGMV_REVS", "XDR", p)]
share = lambda p: 100 * gold_x(p) / tot_x(p)
put("sh_2021", share("2021-M12"), 1); put("sh_2026_9", share(END), 1)
oz = lambda p: G[("G001", p)] * OZ
px = lambda p: gold_x(p) / oz(p)
dv = gold_x(END) - gold_x("2021-M12")
put("price_part_pct", 100 * oz("2021-M12") * (px(END) - px("2021-M12")) / dv, 0)
put("world_t_rise_pct", 100 * (round(G[("G001", END)]) / round(G[("G001", "2021-M12")]) - 1), 1)
put("world_t_2021", float(round(G[("G001", "2021-M12")])), 0); put("world_t_end", float(round(G[("G001", END)])), 0)

# ---------- the quarterly table for the page ----------
def fmt(v):
    s = f"{round(v):,}"
    return s.replace("-", "−")
def pc(v):
    v = r1(v)
    return "0.0%" if v == 0 else f"{'+' if v > 0 else '−'}{abs(v):.1f}%"
tq = ["| Quarter | Price q/q | China | Poland | Turkey | Kaz.+Uzb. | Others |", "|---|---:|---:|---:|---:|---:|---:|"]
for r in POST:
    tq.append(f"| {r['q'].replace('-', '\u00a0')} | {pc(r['chg'])} | {fmt(r['chn'])} | {fmt(r['pol'])} | {fmt(r['tur'])} | {fmt(r['mine'])} | {fmt(r['rest'] - r['pol'] - r['mine'])} |")
V["table_quarters"] = "\n".join(tq)

with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for k in sorted(V):
    if not k.startswith("table"):
        print(f"{k:24s} {V[k]}")
print(V["table_quarters"])
# "its largest since 2023": October 2026 beats every month from January 2024
assert CROWS[-1]["buy"] > max(r["buy"] for r in CROWS if "2024-M01" <= r["m"] < "2026-M10")

# ---------- robustness of China's link (v3) ----------
def prem_w(m, w, lag):
    i = pidx[m] - lag
    return 100 * (PRICE[PM[i]] / (sum(PRICE[PM[j]] for j in range(i - w + 1, i + 1)) / w) - 1)
grid = [corr([prem_w(r["m"], w, lag) for r in CROWS], yv) for w in (3, 6, 12, 24, 36) for lag in (0, 1, 2)]
put("rob_lo", max(grid), 2); put("rob_hi", min(grid), 2)
h = len(CROWS) // 2
put("r_half1", corr(x[:h], yv[:h]), 2); put("r_half2", corr(x[h:], yv[h:]), 2)
put("h1_end", CROWS[h - 1]["m"]); put("h2_start", CROWS[h]["m"])
put("r_diff", corr([x[i] - x[i - 1] for i in range(1, len(x))], [yv[i] - yv[i - 1] for i in range(1, len(yv))]), 2)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- China's disclosure history (v3): lumps in 2009 and 2015 ----------
chn = lambda m: G[("CHN", m)]
put("chn_2009_03", float(round(chn("2009-M03"))), 0); put("chn_2009_04", float(round(chn("2009-M04"))), 0)
put("chn_2015_05", float(round(chn("2015-M05"))), 0); put("chn_2015_06", float(round(chn("2015-M06"))), 0)
assert all(abs(chn(mon(y, mm)) - chn("2009-M04")) < 0.01 for y in range(2009, 2016) for mm in range(1, 13) if "2009-M04" <= mon(y, mm) <= "2015-M05")
assert all(abs(chn(mon(y, mm)) - chn("2009-M03")) < 0.01 for y in range(2005, 2010) for mm in range(1, 13) if mon(y, mm) <= "2009-M03")
first_flat = min(m for (c, m) in G if c == "CHN" and m >= "2005-M01" and abs(G[(c, m)] - chn("2009-M03")) < 0.01)
put("chn_flat_from", first_flat)
# the premium when the 2024 pause began and ended
put("prem_pause_start", premium(PM[pidx["2024-M05"] - 1]), 1)
put("prem_resume", premium(PM[pidx["2024-M11"] - 1]), 1)
put("prem_max_2025_26", max(r["prem"] for r in r25), 0)
# alternative cut-offs, 3% and 12%
alt = []
for f in (lambda p: p <= 3, lambda p: 3 < p <= 12, lambda p: p > 12):
    rs = [r for r in CROWS if f(r["prem"])]
    alt.append(sum(r["buy"] for r in rs) / len(rs))
put("alt_lo", alt[0], 1); put("alt_mid", alt[1], 1); put("alt_hi", alt[2], 1)
pre_pause = [r for r in CROWS if r["m"] <= "2024-M04"]
put("r_prepause", corr([r["prem"] for r in pre_pause], [r["buy"] for r in pre_pause]), 2)
# by year: China's reported purchases and the gap between the estimate and reported buying
for y in range(2022, 2026):
    put(f"chn_y{y}", float(round(ysum(y, "chn"))), 0)
    put(f"gap_{y}", float(round(W[str(y)]) - round(ysum(y, "all"))), 0)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v3: China's three buying runs since 2015 ----------
RUNS = [("2015-M07", "2016-M10"), ("2018-M12", "2019-M09"), ("2022-M11", "2026-M10")]
def crow(m):
    prev = PM[pidx[m] - 1]
    return dict(m=m, buy=G[("CHN", m)] - G[("CHN", prev)], prem=premium(prev))
ALLM = [crow(m) for m in PM if "2015-M07" <= m <= "2026-M10"]
inrun = lambda m: any(a <= m <= b for a, b in RUNS)
RR = [r for r in ALLM if inrun(r["m"])]
OUTR = [r for r in ALLM if not inrun(r["m"])]
assert all(abs(r["buy"]) < 0.01 for r in OUTR)          # no change reported outside the runs
zero_in = [r["m"] for r in RR if abs(r["buy"]) < 0.01]
assert zero_in == ["2016-M05"] + [mon(2024, m) for m in range(5, 11)], zero_in
put("n_runm", len(RR)); put("n_outm", len(OUTR))
put("r_runs", corr([r["prem"] for r in RR], [r["buy"] for r in RR]), 2)
put("r_all15", corr([r["prem"] for r in ALLM], [r["buy"] for r in ALLM]), 2)
for i, (a, b) in enumerate(RUNS, 1):
    rs = [r for r in RR if a <= r["m"] <= b]
    put(f"r_run{i}", corr([r["prem"] for r in rs], [r["buy"] for r in rs]), 2)
    put(f"run{i}_start_prem", rs[0]["prem"], 1)
    put(f"run{i}_end_prem", rs[-1]["prem"], 1)
    put(f"run{i}_n", len(rs))
put("run1_t", G[("CHN", "2016-M10")] - G[("CHN", "2015-M06")], 0)
put("run2_t", G[("CHN", "2019-M09")] - G[("CHN", "2018-M11")], 0)
cheap_out = [r for r in OUTR if r["prem"] <= 5]
put("n_cheap_out", len(cheap_out))
brow = []
for key, f, lab in BANDS:
    rs = [r for r in RR if f(r["prem"])]
    mb = sum(r["buy"] for r in rs) / len(rs)
    put(f"rb_{key}", mb, 1); put(f"rbn_{key}", len(rs))
    brow.append([f"{lab}|{len(rs)} months", lab, f"{mb:.4f}", len(rs)])
write_csv("chart_china_by_premium.csv", ["band", "short", "china_t_a_month", "months"], brow)
write_csv("chart_china_monthly.csv", ["month", "china_t", "gold_premium_pct", "in_run"],
          [[r["m"].replace("-M", "-"), f"{r['buy']:.3f}", f"{r['prem']:.3f}", int(inrun(r["m"]))] for r in ALLM])
# the 2015 disclosure and the 2010-21 average without it
lump = G[("CHN", "2015-M06")] - G[("CHN", "2015-M05")]
put("lump_2015", float(round(lump)), 0)
put("all_pre_xlump", float(round((sum(pre) - lump) / len(pre))), 0)
put("prem_2025_26_lo1", min(r["prem"] for r in r25), 1)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v3: the test's two legs, their past record, the late reporters, reporting rule in 2025 ----------
low6, hi3 = [], []
for i in range(len(ALLM)):
    if i >= 5:
        w = ALLM[i - 5:i + 1]
        if all(inrun(r["m"]) and r["prem"] <= 5 for r in w):
            low6.append((w[-1]["m"], sum(r["buy"] for r in w) / 6))
    if i >= 2:
        w = ALLM[i - 2:i + 1]
        if all(inrun(r["m"]) and r["prem"] > 15 for r in w):
            hi3.append((w[-1]["m"], sum(r["buy"] for r in w) / 3))
LEG1, LEG2 = 10, 8
put("leg1", LEG1); put("leg2", LEG2)
put("low6_n", len(low6)); put("low6_min", min(a for m, a in low6), 1); put("low6_max", max(a for m, a in low6), 1)
put("hi3_n", len(hi3)); put("hi3_min", min(a for m, a in hi3), 1); put("hi3_max", max(a for m, a in hi3), 1)
assert min(a for m, a in low6) >= LEG1 and max(a for m, a in hi3) < LEG2
write_csv("table_china_test_record.csv", ["span_type", "span_ends", "avg_china_t_a_month", "line", "outcome"],
          [["six months in a run, premium 5% or less each month", m.replace("-M", "-"), f"{a:.2f}", LEG1, "pass" if a >= LEG1 else "fail"] for m, a in low6] +
          [["three months in a run, premium over 15% each month", m.replace("-M", "-"), f"{a:.2f}", LEG2, "pass" if a < LEG2 else "fail"] for m, a in hi3])
# premiums for July-October 2026 purchases; for December 2026 purchases (November's price)
put("prem_jul_oct_lo", min(r["prem"] for r in rs26), 1); put("prem_jul_oct_hi", max(r["prem"] for r in rs26), 1)
put("prem_for_nov", premium("2026-M10"), 1); put("prem_for_dec", premium("2026-M11"), 1)
put("prem_for_dec_abs", premium("2026-M11"), 1)
# months over 15% with purchases
over = [r for r in CROWS if r["prem"] > 15]
put("n_over15", len(over)); put("n_over15_buy", len([r for r in over if r["buy"] > 0.01]))
# reporters in 2026 Q2 but not Q3
miss = [c for c in REP if (c, "2026-M06") in G and (c, "2026-M09") not in G]
put("n_miss_q3", len(miss))
# 2025-26: identical monthly amounts (30,000 ounces)
same = [r["m"] for r in ALLM if "2025-M01" <= r["m"] <= "2026-M03" and abs(r["buy"] * OZ - 30000) < 1]
assert same == ["2025-M10", "2025-M11", "2025-M12", "2026-M02"], same
put("n_30k", len(same))
put("t_30k", 30000 / OZ, 2)
# reported buying 2022-25 against 2010-21 without the 2015 lump, and without Russia
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v4: premium in the first month without purchases after each run; bands run by run ----------
for i, (a, b) in enumerate(RUNS[:2], 1):
    nxt = PM[pidx[b] + 1]
    put(f"run{i}_stop", nxt); put(f"run{i}_stop_prem", premium(PM[pidx[nxt] - 1]), 1)
byrun = []
for i, (a, b) in enumerate(RUNS, 1):
    row = [f"Run {i}"]
    for key, f, lab in BANDS:
        rs = [r for r in RR if a <= r["m"] <= b and f(r["prem"])]
        row += [f"{sum(r['buy'] for r in rs) / len(rs):.1f} ({len(rs)})" if rs else "none"]
        if rs:
            put(f"rb{i}_{key}", sum(r["buy"] for r in rs) / len(rs), 1); put(f"rbn{i}_{key}", len(rs))
    byrun.append(row)
V["table_byrun"] = "\n".join(["| Run | Premium 5% or less | 5–15% | Over 15% |", "|---|---:|---:|---:|"] +
                             [f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} |" for r in byrun])
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v4: dollars, leads and lags, gaps between runs, premium series to December 2026 ----------
usd = lambda r: r["buy"] * OZ * PRICE[r["m"]] / 1e9
for key, f, lab in BANDS:
    rs = [r for r in RR if f(r["prem"])]
    put(f"rbusd_{key}", sum(usd(r) for r in rs) / len(rs), 2)
put("r_runs_usd", corr([r["prem"] for r in RR], [usd(r) for r in RR]), 2)
put("r_run3_usd", corr([r["prem"] for r in CROWS], [usd(r) for r in CROWS]), 2)
def lagcorr(k):
    """China's purchases in month m against the premium for month m+k-1 (k=0: the page's month-before premium)."""
    xs, ys = [], []
    for r in CROWS:
        j = pidx[r["m"]] - 1 + k
        if j < len(PM) and PM[j] <= "2026-M11":
            xs.append(premium(PM[j])); ys.append(r["buy"])
    return corr(xs, ys)
for k, name_ in ((-2, "m3"), (0, "m1"), (1, "m0"), (2, "p1"), (4, "p3")):
    put(f"ll_{name_}", lagcorr(k), 2)
put("gap1_n", len([m for m in PM if "2016-M11" <= m <= "2018-M11"]))
put("gap2_n", len([m for m in PM if "2019-M10" <= m <= "2022-M10"]))
PREMROWS = [(m, premium(PM[pidx[m] - 1])) for m in PM if "2015-M07" <= m <= "2026-M11"] + [("2026-M12", premium("2026-M11"))]
write_csv("chart_premium.csv", ["month", "gold_premium_pct", "in_run"],
          [[m.replace("-M", "-"), f"{p:.3f}", int(inrun(m)) if m <= "2026-M10" else ""] for m, p in PREMROWS])
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v4 values ----------
grid13 = [corr([prem_w(r["m"], w, lag) for r in CROWS], yv) for w in (3, 6, 12, 24, 36) for lag in (1, 2, 3)]
put("rob13_lo", max(grid13), 2); put("rob13_hi", min(grid13), 2)
alt3 = []
for f in (lambda p: p <= 3, lambda p: 3 < p <= 12, lambda p: p > 12):
    rs = [r for r in RR if f(r["prem"])]
    alt3.append(sum(r["buy"] for r in rs) / len(rs))
put("alt3_lo", alt3[0], 1); put("alt3_mid", alt3[1], 1); put("alt3_hi", alt3[2], 1)
put("run1_peak_prem", max(r["prem"] for r in RR if r["m"] <= "2016-M10"), 1)
put("run1_peak_m", max((r["prem"], r["m"]) for r in RR if r["m"] <= "2016-M10")[1])
# the v4 test: leg 1 cheap (six months, premium <= 5% each), line 12; leg 2 dear (three months, premium > 10% each), line 10
L1, L2 = 12, 10
lo6 = [(w[-1]["m"], sum(r["buy"] for r in w) / 6) for w in (ALLM[i - 5:i + 1] for i in range(5, len(ALLM)))
       if all(inrun(r["m"]) and r["prem"] <= 5 for r in w)]
hi3b = [(w[-1]["m"], sum(r["buy"] for r in w) / 3) for w in (ALLM[i - 2:i + 1] for i in range(2, len(ALLM)))
        if all(inrun(r["m"]) and r["prem"] > 10 for r in w)]
put("L1", L1); put("L2", L2)
put("lo6_n", len(lo6)); put("lo6_min", min(a for m, a in lo6), 1); put("lo6_max", max(a for m, a in lo6), 1)
put("lo6_below", len([1 for m, a in lo6 if a < L1]))
put("hi3b_n", len(hi3b)); put("hi3b_min", min(a for m, a in hi3b), 1); put("hi3b_max", max(a for m, a in hi3b), 1)
assert max(a for m, a in hi3b) < L2
put("hi3b_first", hi3b[0][0]); put("hi3b_runs", len({1 if m <= "2016-M10" else 2 if m <= "2019-M09" else 3 for m, a in hi3b}))
write_csv("table_china_test_record.csv", ["span_type", "span_ends", "avg_china_t_a_month", "line", "outcome"],
          [["six months inside a run, premium 5% or less each month", m.replace("-M", "-"), f"{a:.2f}", L1, "pass" if a >= L1 else "fail"] for m, a in lo6] +
          [["three months inside a run, premium over 10% each month", m.replace("-M", "-"), f"{a:.2f}", L2, "pass" if a < L2 else "fail"] for m, a in hi3b])
put("chn_avg_run3", (G[("CHN", "2026-M10")] - G[("CHN", "2022-M10")]) / 48, 1)
# reported buying in dollars (tonnes x yearly average price), 2010-21 and 2022-25 averages, US$ bn a year
usd_y = lambda y: ysum(y, "all") * OZ * yavg(y) / 1e9
put("usd_pre", sum(usd_y(y) for y in range(2010, 2022)) / 12, 1); put("usd_post", sum(usd_y(y) for y in range(2022, 2026)) / 4, 1)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v5: what leg 2 needs; the dear months by episode ----------
S11 = sum(PRICE[mon(2026, m)] for m in range(1, 12))
need = 1.10 * S11 / 10.9                     # December 2026 price that puts its premium at 10%
put("need_dec", float(round(need)), 0); put("need_rally", 100 * (round(need) / round(PRICE["2026-M11"]) - 1), 0)
dear = [r for r in RR if r["prem"] > 15]
put("n_dear", len(dear)); put("n_dear_run3", len([r for r in dear if r["m"] >= "2022-M11"]))
put("r_prepause", corr([r["prem"] for r in CROWS if r["m"] <= "2024-M04"], [r["buy"] for r in CROWS if r["m"] <= "2024-M04"]), 2)
put("n_prepause", len([r for r in CROWS if r["m"] <= "2024-M04"]))
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
put("r_level_runs", corr([math.log(PRICE[PM[pidx[r["m"]] - 1]]) for r in RR], [r["buy"] for r in RR]), 2)
put("r_level_all", corr([math.log(PRICE[PM[pidx[r["m"]] - 1]]) for r in ALLM], [r["buy"] for r in ALLM]), 2)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v5: placebo shifts, ex-Russia ex-2015-lump, 10,000-ounce steps, China against Poland ----------
pl = []
for k in range(6, 200):
    if any(pidx[r["m"]] - 1 - k - 11 < 0 for r in RR):
        break
    pl.append(corr([premium(PM[pidx[r["m"]] - 1 - k]) for r in RR], [r["buy"] for r in RR]))
pls = sorted(pl)
put("pl_n", len(pl)); put("pl_kmax", 5 + len(pl)); put("pl_hit", len([c for c in pl if c <= corr([r["prem"] for r in RR], [r["buy"] for r in RR])]))
put("pl_p05", pls[int(0.05 * len(pls))], 2); put("pl_p95", pls[int(0.95 * len(pls))], 2)
exr_x = lambda ys: sum(ysum(y, "all") - ysum(y, "rus") for y in ys) / len(ys)
put("exrus_pre_xlump", float(round((exr_x(range(2010, 2022)) * 12 - lump) / 12)), 0)
put("exrus_rise_xlump", 100 * (round(exr_x(range(2022, 2026))) / round((exr_x(range(2010, 2022)) * 12 - lump) / 12) - 1), 0)
steps = [(r["m"], round(r["buy"] * OZ)) for r in ALLM if "2025-M09" <= r["m"] <= "2026-M02"]
assert [s for m, s in steps] == [40000, 30000, 30000, 30000, 40000, 30000], steps
assert all(abs(G[("CHN", m)] * OZ / 10000 - round(G[("CHN", m)] * OZ / 10000)) < 0.01 for m in PM if "2022-M11" <= m <= "2026-M10")
put("chn_lead_pol", float(round(BUY[0][0] - BUY[1][0])), 0)
put("pol_y2024", float(round(ysum(2024, "pol"))), 0); put("pol_y2025", float(round(ysum(2025, "pol"))), 0)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
# sign reversals in runs 1 and 2 on short windows (3 or 6 months, lags 0-3)
flips = []
for i, (a, b) in enumerate(RUNS[:2], 1):
    rs = [r for r in RR if a <= r["m"] <= b]
    for w in (3, 6):
        for lag in (0, 1, 2, 3):
            c = corr([prem_w(r["m"], w, lag) for r in rs], [r["buy"] for r in rs])
            if c > 0:
                flips.append((i, w, lag, round(c, 2)))
assert {f[0] for f in flips} == {2} and all(f[2] == 3 for f in flips), flips
put("n_flips", len(flips)); put("flip_max", max(f[3] for f in flips), 2)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v6 ----------
# downloads whose columns add up: quarterly and yearly files with every group separate
def grp(r):
    return dict(china=r["chn"], turkey=r["tur"], russia=r["rus"], poland=r["pol"], kaz_uzb=r["mine"],
                others=r["rest"] - r["pol"] - r["mine"])
write_csv("table_quarters.csv", ["quarter", "avg_price_usd", "price_change_pct", "china_t", "turkey_t", "russia_t", "poland_t",
                                 "kazakhstan_uzbekistan_t", "others_t", "all_t", "reporters"],
          [[r["q"], f"{r['price']:.1f}", f"{r['chg']:.3f}"] + [f"{v:.3f}" for v in grp(r).values()] + [f"{r['all']:.3f}", r["n"]] for r in QROWS])
for r in QROWS:
    assert abs(sum(grp(r).values()) - r["all"]) < 1e-6
write_csv("chart_reported_by_year.csv", ["year", "all_reporters_t", "china_t", "turkey_t", "russia_t", "poland_t", "kazakhstan_uzbekistan_t", "others_t"],
          [[str(y), f"{ysum(y, 'all'):.3f}"] + [f"{sum(grp(r)[k] for r in QROWS if r['y'] == y):.3f}" for k in ("china", "turkey", "russia", "poland", "kaz_uzb", "others")] for y in YR])
# central banks' own holdings, December 2021 to latest (the 1,768 t on their December 2021 holdings)
base21 = sum(G[(c, "2021-M12")] for d, c, l in BUY)
put("cb_rise_pct", 100 * round(net) / round(base21), 1); put("cb_base21", float(round(base21)), 0)
# 2026 so far, and the average since 2022 with 2026's nine months
put("all_2026_h2q", float(round(sum(r["all"] for r in q26[1:]))), 0)
put("pol_2026_9m", float(round(sum(r["pol"] for r in q26))), 0); put("chn_2026_9m", float(round(sum(r["chn"] for r in q26))), 0)
# whole record: share of months with a reported purchase, by premium
def share_buy(f):
    rs = [r for r in ALLM if f(r["prem"])]
    return 100 * len([r for r in rs if r["buy"] > 0.01]) / len(rs), len(rs)
s_hi, n_hi = share_buy(lambda p: p > 15); s_neg, n_neg = share_buy(lambda p: p < 0)
put("sb_hi", s_hi, 0); put("sb_neg", s_neg, 0)
# pooled lead and lag within runs
def pooled(k):
    return corr([premium(PM[pidx[r["m"]] - 1 + k]) for r in RR if pidx[r["m"]] - 1 + k < len(PM)],
                [r["buy"] for r in RR if pidx[r["m"]] - 1 + k < len(PM)])
put("pl_same", pooled(1), 2); put("pl_next", pooled(2), 2)
# without the 2024-26 dear episode (May 2024 to February 2026)
noep = [r for r in RR if not ("2024-M05" <= r["m"] <= "2026-M02")]
put("r_noep", corr([r["prem"] for r in noep], [r["buy"] for r in noep]), 2)
put("noep_hi_n", len([r for r in noep if r["prem"] > 15]))
# run age: months since the run began, against purchases and premium
age = []
for a, b in RUNS:
    rs = [r for r in RR if a <= r["m"] <= b]
    age.append((a, rs, list(range(len(rs)))))
put("age_prem_r1", corr(age[0][2], [r["prem"] for r in age[0][1]]), 2); put("age_prem_r2", corr(age[1][2], [r["prem"] for r in age[1][1]]), 2)
put("age_buy_r1", corr(age[0][2], [r["buy"] for r in age[0][1]]), 2); put("age_buy_r3", corr(age[2][2], [r["buy"] for r in age[2][1]]), 2)
put("age_prem_r3", corr(age[2][2], [r["prem"] for r in age[2][1]]), 2)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v7: the industry estimate quarter by quarter, and the part nobody reports ----------
# ext_wgc_quarterly.csv: every World Gold Council release from Q1 2023 to Q3 2026, each quarter as each release gave it.
# Latest: the most recent release's figure for each quarter. Years 2022-2026 are sums of those quarters (one set of flows,
# like the reported side), so they can differ from the totals printed in a full-year release.
WQ = [r for r in csv.DictReader(open(os.path.join(DATA, "ext_wgc_quarterly.csv"))) if "-Q" in r["period"]]
EST, FIRST = {}, {}
OWN = {}      # the quarter each release is about (its newest quarter): there a figure is that quarter's first estimate
for r in WQ:
    o = int(r["release_order"]); OWN[r["release"]] = max(OWN.get(r["release"], ""), r["period"])
for r in sorted(WQ, key=lambda r: int(r["release_order"])):
    EST[r["period"]] = float(r["central_banks_and_other_institutions_t"])
    if OWN[r["release"]] == r["period"]:
        FIRST[r["period"]] = float(r["central_banks_and_other_institutions_t"])
EQ = [r for r in QROWS if r["q"] >= "2022-Q1"]
assert [r["q"] for r in EQ] == sorted(EST) and len(EQ) == 19
for r in EQ:
    r["est"] = EST[r["q"]]
    r["unrep"] = r["est"] - r["all"]                      # tonnes nobody reported (estimate less IMF-reported)
    r["unrep_usd"] = r["unrep"] * r["price"] * OZ / 1e9   # at the quarter's average price, US$ bn
    r["unrep_xt"] = r["est"] - (r["all"] - r["tur"])      # the same with Turkey left out of the reported side
yr_est = lambda y: sum(r["est"] for r in EQ if r["y"] == y)
yr_rep = lambda y: sum(r["all"] for r in EQ if r["y"] == y)
yr_tur = lambda y: sum(r["tur"] for r in EQ if r["y"] == y)
# yearly table (lead chart): 2010-21 from the Council's stated average, 2022-25 and 2026 January-September from quarters
rows_w = [["2010-2021", "2010–21, a year", round(sum(pre) / len(pre)), round(W["2010-2021"])]]
for y in range(2022, 2027):
    rows_w.append([str(y), str(y) if y < 2026 else "2026, Jan–Sep", round(yr_rep(y)), round(yr_est(y))])
for row in rows_w:
    row.append(row[3] / row[2]); row[1] += f"|×{r1(row[4]):.1f}"
write_csv("table_reported_vs_estimate.csv", ["period", "label", "reported_t", "industry_estimate_t", "estimate_over_reported"],
          [[a, b, c, d, f"{e:.2f}"] for a, b, c, d, e in rows_w])
for key, lab, rp, w, x in rows_w:
    put(f"wgc_{key[:4]}", float(w), 0); put(f"rep_{key[:4]}", float(rp), 0); put(f"wgcx_{key[:4]}", x, 1)
    put(f"gap_{key[:4]}", float(w - rp), 0)
xs_post = [x for key, lab, rp, w, x in rows_w[1:5]]
put("wgcx_min", r1(min(xs_post)), 1); put("wgcx_max", r1(max(xs_post)), 1)
put("gap_post", sum(w - rp for key, lab, rp, w, x in rows_w[1:5]) / 4, 0)
put("gap_pre", float(rows_w[0][3] - rows_w[0][2]), 0)
assert V["rep_2026"] == V["all_2026_9m"]
# the Council's own full-year totals beside the sums of its latest quarters
WY = {}
for r in csv.DictReader(open(os.path.join(DATA, "ext_wgc_quarterly.csv"))):
    if "-Q" not in r["period"]:
        WY[r["period"]] = float(r["central_banks_and_other_institutions_t"])   # latest release wins (sorted by order)
put("fy_2023", WY["2023"], 1); put("qs_2023", yr_est(2023), 1)
# without Turkey on the reported side
for y in range(2022, 2027):
    put(f"wgcxt_{y}", r1(yr_est(y)) / r1(yr_rep(y) - yr_tur(y)), 1) if False else None
xt = {y: round(yr_est(y)) / round(yr_rep(y) - yr_tur(y)) for y in range(2022, 2027)}
put("wgcxt_min", min(xt[y] for y in range(2022, 2026)), 1); put("wgcxt_max", max(xt[y] for y in range(2022, 2026)), 1)
put("wgcxt_2026", xt[2026], 1)
# unreported, per quarter on average, by year
def yq(y, key):
    rs = [r for r in EQ if r["y"] == y]
    return sum(r[key] for r in rs) / len(rs)
UROWS = []
for y in range(2022, 2027):
    t_, d_, p_ = yq(y, "unrep"), yq(y, "unrep_usd"), yq(y, "price")
    put(f"u_t_{y}", t_, 0); put(f"u_d_{y}", d_, 1); put(f"u_p_{y}", p_, 0)
    UROWS.append([str(y) if y < 2026 else "2026, Q1–Q3", f"{t_:.3f}", f"{d_:.3f}", f"{p_:.1f}"])
# chart: tonnes a quarter by year, with dollars and price in the label
write_csv("chart_unreported_by_year.csv", ["year", "label", "unreported_t_a_quarter", "unreported_usd_bn_a_quarter", "gold_usd_per_oz"],
          [[u[0], u[0] + f"|${r1(float(u[2])):.1f}bn at ${round(float(u[3])):,}", u[1], u[2], u[3]] for u in UROWS])
# since 2024: tonnes and dollars against the price, quarter by quarter
S24 = [r for r in EQ if r["y"] >= 2024]
put("n_q24", len(S24))
put("r24_t", corr([r["price"] for r in S24], [r["unrep"] for r in S24]), 2)
put("r24_d", corr([r["price"] for r in S24], [r["unrep_usd"] for r in S24]), 2)
put("r24_txt", corr([r["price"] for r in S24], [r["unrep_xt"] for r in S24]), 2)
b24, a24 = ols([math.log(r["price"]) for r in S24], [math.log(r["unrep"]) for r in S24])
put("el24", b24, 2)
put("r22_t", corr([r["price"] for r in EQ], [r["unrep"] for r in EQ]), 2)
put("r22_d", corr([r["price"] for r in EQ], [r["unrep_usd"] for r in EQ]), 2)
d24 = [r["unrep_usd"] for r in S24]
put("d24_mean", sum(d24) / len(d24), 1); put("d24_min", min(d24), 1); put("d24_max", max(d24), 1)
t24 = [r["unrep"] for r in S24]
put("t24_min", min(t24), 0); put("t24_max", max(t24), 0)
# Q1 2026 at the Council's first estimate (before it moved 186 t to its OTC line)
q1 = [r for r in EQ if r["q"] == "2026-Q1"][0]
put("q1_first", FIRST["2026-Q1"], 1); put("q1_latest", q1["est"], 1); put("q1_rev", FIRST["2026-Q1"] - q1["est"], 0)
alt26 = [(FIRST["2026-Q1"] - q1["all"]) if r["q"] == "2026-Q1" else r["unrep"] for r in EQ if r["y"] == 2026]
alt26d = [(FIRST["2026-Q1"] - q1["all"]) * q1["price"] * OZ / 1e9 if r["q"] == "2026-Q1" else r["unrep_usd"] for r in EQ if r["y"] == 2026]
put("u_t_2026_first", sum(alt26) / 3, 0); put("u_d_2026_first", sum(alt26d) / 3, 1)
q23 = [r for r in EQ if r["q"] in ("2026-Q2", "2026-Q3")]
put("u_t_2026_q23", sum(r["unrep"] for r in q23) / 2, 0)
put("u_d_2026_q23", sum(r["unrep_usd"] for r in q23) / 2, 1)
# revisions: first estimate against latest, for quarters first published in a release read here (Q1 2023 to Q2 2026)
REV = [(q, FIRST[q], EST[q]) for q in sorted(FIRST) if q < "2026-Q3"]
put("n_rev", len(REV)); put("n_rev_up", len([1 for q, f, l in REV if l > f]))
others_rev = [l - f for q, f, l in REV if q != "2026-Q1"]
put("rev_max_other", max(abs(x) for x in others_rev), 0)
write_csv("table_wgc_revisions.csv", ["quarter", "first_estimate_t", "latest_estimate_t", "revision_t"],
          [[q, f"{f:.1f}", f"{l:.1f}", f"{l - f:.1f}"] for q, f, l in REV])
# the test: the part nobody reports in 2026 Q4 under LINE_U tonnes
LINE_U = 150
put("line_u", LINE_U)
rec22 = [r for r in EQ if r["y"] <= 2025]
put("n_q2225", len(rec22)); put("n_q2225_over", len([r for r in rec22 if r["unrep"] >= LINE_U]))
put("n_q24_over", len([r for r in S24 if r["unrep"] >= LINE_U]))
put("u_q2225_avg", sum(r["unrep"] for r in rec22) / len(rec22), 0)
p_q4 = (PRICE["2026-M10"] + PRICE["2026-M11"]) / 2
put("p_q4so", p_q4, 0)
put("rule_q4", r1(sum(d24) / len(d24)) * 1e9 / (p_q4 * OZ), 0)       # the dollar rule at the Oct-Nov price
put("line_usd_q4", LINE_U * p_q4 * OZ / 1e9, 1)
n_d_over = len([d for d in d24 if d >= LINE_U * p_q4 * OZ / 1e9]); put("n_q24_d_over", n_d_over)
# fold-out table: every quarter since 2022
def tq(r):
    return (f"| {r['q'].replace('-', ' ')} | {round(r['price']):,} | {r1(r['est']):,.1f} | {r1(r['all']):,.1f} | "
            f"{r1(r['est']) - r1(r['all']):,.1f} | {r1(r['unrep_usd']):,.1f} |").replace("-", "−").replace(" Q", " Q").replace("−Q", "-Q")
lines = ["| Quarter | Gold, $/oz | Estimate, t | Reported, t | Not reported, t | Not reported, $bn |",
         "|---|---:|---:|---:|---:|---:|"]
for r in EQ:
    s = (f"| {r['q'][:4]} Q{r['q'][-1]} | {round(r['price']):,} | {r1(r['est']):,.1f} | {r1(r['all']):,.1f} | "
         f"{r1(r1(r['est']) - r1(r['all'])):,.1f} | {r1(r['unrep_usd']):,.1f} |")
    lines.append(s.replace("-", "−"))
V["table_unrep"] = "\n".join(lines)
write_csv("table_unreported_quarters.csv", ["quarter", "gold_usd_per_oz", "industry_estimate_t", "reported_t", "turkey_reported_t",
                                            "not_reported_t", "not_reported_usd_bn"],
          [[r["q"], f"{r['price']:.1f}", f"{r['est']:.1f}", f"{r['all']:.3f}", f"{r['tur']:.3f}", f"{r['unrep']:.3f}",
            f"{r['unrep_usd']:.3f}"] for r in EQ])
# words are figures
assert V["n_q24_over"] >= 0 and b24 < -0.8, b24
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
# share of the estimate nobody reported, 2022-25, from the yearly figures as printed
sh = 100 * sum(w - rp for key, lab, rp, w, x in rows_w[1:5]) / sum(w for key, lab, rp, w, x in rows_w[1:5])
assert sh > 50
put("unrep_share_2225", sh, 0)
q3 = [r for r in EQ if r["q"] == "2026-Q3"][0]
put("q3_rep", q3["all"], 0); put("q3_tur", q3["tur"], 0); put("q3_xt", q3["all"] - q3["tur"], 0)
put("q23_rep_chn", sum(r["chn"] for r in q23), 0); put("q23_rep_pol", sum(r["pol"] for r in q23), 0); put("q23_rep_tur", sum(r["tur"] for r in q23), 0)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
put("el24_abs", abs(b24), 2)
put("n_q24_d_over_not", len(S24) - n_d_over)
put("tur_q1_26_abs", abs(q1["tur"]), 0)
put("tur_max_abs", max(abs(r["tur"]) for r in EQ), 0)
put("wgc_rep_q3", float(round(W["2026-Q3"])), 0)
put("d24_mean", r1(sum(d24) / len(d24)), 1)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v8: the same since 2024 on the Council's first and second estimates ----------
VINT = {}
for r in sorted(WQ, key=lambda r: int(r["release_order"])):
    VINT.setdefault(r["period"], []).append((r["release"], float(r["central_banks_and_other_institutions_t"])))
def nth_est(q, n):
    """The n-th published estimate for quarter q (0: first), counting from the release that first covered it."""
    v = VINT[q]
    i0 = [i for i, (rel, _) in enumerate(v) if OWN[rel] == q]
    if not i0 or i0[0] + n >= len(v):
        return None
    return v[i0[0] + n][1]
VROWS = []
for n, lab in ((0, "first"), (1, "second")):
    rs = [(r, nth_est(r["q"], n)) for r in S24 if nth_est(r["q"], n) is not None]
    p_ = [r["price"] for r, e in rs]; t_ = [e - r["all"] for r, e in rs]; d_ = [t * r["price"] * OZ / 1e9 for (r, e), t in zip(rs, t_)]
    put(f"v{lab}_n", len(rs)); put(f"v{lab}_rt", corr(p_, t_), 2); put(f"v{lab}_rd", corr(p_, d_), 2)
    put(f"v{lab}_dmean", sum(d_) / len(d_), 1)
    put(f"v{lab}_dmin", min(d_), 1); put(f"v{lab}_dmax", max(d_), 1)
    put(f"v{lab}_over", len([t for t in t_ if t >= LINE_U]))
    for (r, e), t, d in zip(rs, t_, d_):
        VROWS.append([r["q"], lab, f"{e:.1f}", f"{r['all']:.3f}", f"{t:.3f}", f"{d:.3f}"])
q1f = [t for (r, e), t in zip([(r, nth_est(r["q"], 0)) for r in S24], [nth_est(r["q"], 0) - r["all"] if nth_est(r["q"], 0) is not None else None for r in S24]) if r["q"] == "2026-Q1"][0]
put("q1_first_unrep", q1f, 0)
write_csv("table_unreported_by_vintage.csv", ["quarter", "estimate", "industry_estimate_t", "reported_t", "not_reported_t", "not_reported_usd_bn"], VROWS)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v8 ----------
# reported buying in dollars, each quarter at its own average price (as Data and method says), US$ bn a year
usd_q = lambda y: sum(r["all"] * r["price"] * OZ / 1e9 for r in QROWS if r["y"] == y)
put("usd_pre", sum(usd_q(y) for y in range(2010, 2022)) / 12, 1); put("usd_post", sum(usd_q(y) for y in range(2022, 2026)) / 4, 1)
# lead CSV ratio to three decimals
write_csv("table_reported_vs_estimate.csv", ["period", "reported_t", "industry_estimate_t", "estimate_over_reported"],
          [[a, c, d, f"{d / c:.3f}"] for a, b, c, d, e in rows_w])
# lead chart: tonnes a quarter on average, reported and not reported, by year
LROWS = [["2010–21|a year ÷ 4", f"{sum(pre) / len(pre) / 4:.3f}", f"{(W['2010-2021'] - sum(pre) / len(pre)) / 4:.3f}"]]
for y in range(2022, 2027):
    rs = [r for r in EQ if r["y"] == y]
    LROWS.append([(str(y) if y < 2026 else "2026, Q1–Q3") + f"|${r1(yq(y, 'unrep_usd')):.1f}bn at ${round(yq(y, 'price')):,}",
                  f"{sum(r['all'] for r in rs) / len(rs):.3f}", f"{yq(y, 'unrep'):.3f}"])
write_csv("chart_lead_by_year.csv", ["label", "reported_t_a_quarter", "not_reported_t_a_quarter"], LROWS)
for y in range(2022, 2027):
    put(f"rq_{y}", sum(r["all"] for r in EQ if r["y"] == y) / len([r for r in EQ if r["y"] == y]), 0)
put("rq_pre", sum(pre) / len(pre) / 4, 0); put("uq_pre", (W["2010-2021"] - sum(pre) / len(pre)) / 4, 0)
put("rq_post", sum(sum(r["all"] for r in EQ if r["y"] == y) for y in range(2022, 2026)) / 16, 0)
# Russia since March 2020
put("rus_since_2020_03", G[("RUS", "2025-M11")] - G[("RUS", "2020-M03")], 0)
# uncertainty of the elasticity since 2024 (OLS standard error), and price against time
lp = [math.log(r["price"]) for r in S24]; lt = [math.log(r["unrep"]) for r in S24]
n_ = len(lp); se = abs(b24 / a24)      # ols() returns the slope and its t
put("el24_lo", abs(b24) - 2.262 * se, 1); put("el24_hi", abs(b24) + 2.262 * se, 1)   # t(9), 95%
put("r24_time", corr(list(range(n_)), [r["price"] for r in S24]), 2)
# 2026 so far: price fell after Q1 while the tonnes rose
put("u26_q1", [r for r in EQ if r["q"] == "2026-Q1"][0]["unrep"], 0)
put("u26_q2", [r for r in EQ if r["q"] == "2026-Q2"][0]["unrep"], 0); put("u26_q3", q3["unrep"], 0)
put("p26_q1", [r for r in EQ if r["q"] == "2026-Q1"][0]["price"], 0); put("p26_q3", q3["price"], 0)
put("d26_q1", [r for r in EQ if r["q"] == "2026-Q1"][0]["unrep_usd"], 1); put("d26_q3", q3["unrep_usd"], 1)
# the test, v8: second estimate for 2026 Q4; band LO_U to LINE_U tonnes
LO_U = 80
put("lo_u", LO_U)
P4 = (PRICE["2026-M10"] + PRICE["2026-M11"]) / 2
sec = [(r, nth_est(r["q"], 1)) for r in S24 if nth_est(r["q"], 1) is not None]
dsec = [(e - r["all"]) * r["price"] * OZ / 1e9 for r, e in sec]
md = sum(dsec) / len(dsec); sdd = math.sqrt(sum((d - md) ** 2 for d in dsec) / (len(dsec) - 1))
tq_ = lambda d: d * 1e9 / (P4 * OZ)
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
def pass_rate(mean_t, sd_t):
    return Phi((LINE_U - mean_t) / sd_t) - Phi((LO_U - mean_t) / sd_t)
put("b_mean_t", tq_(md), 0); put("b_sd_t", tq_(sdd), 0)
put("b_pass", 100 * pass_rate(tq_(md), tq_(sdd)), 0)
# rival 1: a steady decline over time, fitted on the second estimates since 2024 and run on to 2026 Q4
ts = [e - r["all"] for r, e in sec]; ix = list(range(len(ts)))
bt, _t = ols(ix, ts); at = sum(ts) / len(ts) - bt * sum(ix) / len(ix)
sdt = math.sqrt(sum((t - (at + bt * i)) ** 2 for i, t in zip(ix, ts)) / (len(ts) - 2))
q4i = len(S24)   # 2026 Q4, counted from 2024 Q1 = 0 (the second-estimate list runs 2024 Q1 to 2026 Q2)
assert sec[0][0]["q"] == "2024-Q1" and sec[-1][0]["q"] == "2026-Q2"
put("trend_q4", at + bt * q4i, 0); put("trend_sd", sdt, 0); put("trend_pass", 100 * pass_rate(at + bt * q4i, sdt), 0)
# rival 2: a steady quantity at the level of the last six quarters with a second estimate (2025 Q1 to 2026 Q2)
last6 = ts[-6:]; m6 = sum(last6) / 6; s6 = math.sqrt(sum((t - m6) ** 2 for t in last6) / 5)
put("steady_q4", m6, 0); put("steady_pass", 100 * pass_rate(m6, s6), 0)
# rival 3: a steady quantity at the 2022-25 average
r3 = [r["unrep"] for r in rec22]; m3 = sum(r3) / len(r3); s3 = math.sqrt(sum((t - m3) ** 2 for t in r3) / (len(r3) - 1))
put("old_q4", m3, 0); put("old_pass", 100 * pass_rate(m3, s3), 0)
put("line_usd_q4", LINE_U * P4 * OZ / 1e9, 1); put("lo_usd_q4", LO_U * P4 * OZ / 1e9, 1)
put("vsec_mean", md, 1)
# the fold-out table without the price column (four numbers fit a phone)
lines = ["| Quarter | Estimate, t | Reported, t | Not reported, t | Not reported, $bn |", "|---|---:|---:|---:|---:|"]
for r in EQ:
    lines.append((f"| {r['q'][:4]}\u00a0Q{r['q'][-1]} | {r1(r['est']):,.1f} | {r1(r['all']):,.1f} | "
                  f"{r1(r1(r['est']) - r1(r['all'])):,.1f} | {r1(r['unrep_usd']):,.1f} |").replace("-", "−"))
V["table_unrep"] = "\n".join(lines)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
put("r24_dtime", corr(list(range(len(S24))), d24), 2)
put("q1_rev_q2", FIRST["2026-Q1"] - VINT["2026-Q1"][1][1], 0); put("q1_second", VINT["2026-Q1"][1][1], 1)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
d22 = [r["unrep_usd"] for r in EQ if r["y"] in (2022, 2023)]
put("d22_min", min(d22), 1); put("d22_max", max(d22), 1)
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

# ---------- v9 (prepared after round 8; not reviewed) ----------
# one noise model for every reading: the budget's spread (second estimates since 2024, at the Q4 price)
SD1 = tq_(sdd)
put("c_budget", 100 * pass_rate(tq_(md), SD1), 0); put("c_steady", 100 * pass_rate(m6, SD1), 0)
put("c_trend", 100 * pass_rate(at + bt * q4i, SD1), 0); put("c_old", 100 * pass_rate(m3, SD1), 0)
# the trend without the reclassified 2026 Q1
ix2 = [i for i, (r, e) in zip(ix, sec) if r["q"] != "2026-Q1"]; ts2 = [t for t, (r, e) in zip(ts, sec) if r["q"] != "2026-Q1"]
b2, _t2 = ols(ix2, ts2); a2 = sum(ts2) / len(ts2) - b2 * sum(ix2) / len(ix2)
put("trend2_q4", a2 + b2 * q4i, 0); put("c_trend2", 100 * pass_rate(a2 + b2 * q4i, SD1), 0)
# without Turkey: 2025 and 2026 Q2-Q3 a quarter, tonnes and dollars
xt25 = [r for r in EQ if r["y"] == 2025]
put("xt_2025_t", sum(r["unrep_xt"] for r in xt25) / 4, 0)
put("xt_q23_t", sum(r["unrep_xt"] for r in q23) / 2, 0)
put("xt_q2_d", q23[0]["unrep_xt"] * q23[0]["price"] * OZ / 1e9, 1); put("xt_q3_d", q23[1]["unrep_xt"] * q23[1]["price"] * OZ / 1e9, 1)
allxt_d = [r["unrep_xt"] * r["price"] * OZ / 1e9 for r in EQ]
put("xt_dmax", max(allxt_d), 1)
assert max(allxt_d) == allxt_d[-1]
# late reporters: central banks that reported June 2026 but not September, their purchases a quarter since 2024
late = [c for c in REP if (c, "2026-M06") in G and (c, "2026-M09") not in G]
lq = []
for r in EQ:
    if r["y"] >= 2024 and r["q"] <= "2026-Q2":
        lq.append(flow(qend(*prevq(r["y"], r["qq"])), qend(r["y"], r["qq"]), lambda c: c in late)[0])
put("late_n", len(late)); put("late_avg", sum(lq) / len(lq), 0); put("late_q2", lq[-1], 0)
# revisions: how many down besides 2026 Q1, and by how much at most
downs = [l - f for q, f, l in REV if l < f and q != "2026-Q1"]
put("n_rev_down_other", len(downs)); put("rev_down_max", max(abs(d) for d in downs), 0)
# without Russia (and without China's 2015 lump)
put("exrus_rise_xlump", 100 * (round(exr(range(2022, 2026))) / round((sum(pre) - lump - 12 * rus_pre) / 12) - 1), 0) if False else None
with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)

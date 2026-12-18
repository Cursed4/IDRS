#!/usr/bin/env python3
"""Why have central banks been buying so much gold since 2022?  (slug central-bank-gold; draft v1, 18 December 2026)

Reads, in docs/data/central-bank-gold/ (written by fetch.py; all IMF):
  raw_imf_il_gold_ounces.csv     gold reserves by volume, fine troy ounces, every reporter, monthly (IL, RGV_REVS)
  raw_imf_il_reserve_values.csv  world gold at market value and total reserves, SDR and US$, monthly (IL)
  raw_imf_pcps_gold_price.csv    gold price, US$ per troy ounce, monthly average (PCPS, PGOLD)
  raw_imf_cofer.csv              currency shares of allocated foreign-exchange reserves, world, quarterly (COFER)
  raw_imf_country_names.csv      names for the IMF's country codes
Writes the chart and table CSVs next to them and content/analyses/central-bank-gold/values.json.
Python standard library only. Run from the repository root:

    python analysis/central-bank-gold/analyse.py

Definitions
- Tonnes: fine troy ounces / 32,150.7466.
- Reporters: every economy and every central bank in the IMF file (three-letter codes, the ECB and the BCEAO included)
  except the IMF and the BIS, which are not central banks. The IMF's own group totals (G001 etc.) are not used for flows.
- A flow over a period is the change in holdings from the last month of one period to the last month of the next,
  summed over reporters that report both months. "Reported purchases" are net: purchases less sales.
- Quarters: end-March, end-June, end-September, end-December holdings. Price change of a quarter: change in the
  quarter's average monthly price over the previous quarter's.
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
COFER = {}
for r in csv.DictReader(open(os.path.join(DATA, "raw_imf_cofer.csv"))):
    if r["indicator"] == "AFXRA" and r["measure"] == "SHRO_PT":
        COFER[(r["currency"], r["period"])] = float(r["value"])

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
ONLY = lambda code: (lambda c: c == code)

# ---------- the end of the data ----------
LAST_Q = (2026, 3)          # the last quarter with most reporters in: end-September 2026
END = mon(2026, 9)
n_end, n_dec = flow(mon(2025, 12), END)[1], flow(mon(2024, 12), mon(2025, 12))[1]
put("n_rep_end", n_end); put("n_rep_2025", n_dec)
assert n_end >= 95, n_end
LASTP = max(PRICE)
put("price_last_month", LASTP)

# ---------- prices ----------
yavg = lambda y: sum(PRICE[mon(y, m)] for m in range(1, 13)) / 12
qavg = lambda y, q: sum(PRICE[mon(y, m)] for m in range(3 * q - 2, 3 * q + 1)) / 3
for y in (2010, 2019, 2021, 2022, 2023, 2024, 2025):
    put(f"p{y}", float(round(yavg(y))), 0)
peak = max((p, m) for m, p in PRICE.items())
put("p_peak", float(round(peak[0])), 0); put("p_peak_month", peak[1])
assert peak[1] == "2026-M02"
put("p_last", float(round(PRICE[LASTP])), 0)
assert LASTP == "2026-M11"
# fall computed from the rounded prices the page prints
put("p_fall_peak_last", 100 * (1 - round(PRICE[LASTP]) / round(peak[0])))
p26 = sum(PRICE[mon(2026, m)] for m in range(1, 10)) / 9
put("p2026_9m", float(round(p26)), 0)
put("p_x_2125", round(yavg(2025)) / round(yavg(2021)), 2)

# ---------- yearly reported purchases ----------
YR = list(range(2010, 2026))
yflow = lambda y, inc=ALL: flow(mon(y - 1, 12), mon(y, 12), inc)[0]
rows_year = []
for y in YR:
    rows_year.append([y, yflow(y), yflow(y, ONLY("RUS")), yflow(y, ONLY("CHN")), yflow(y, ONLY("TUR")),
                      yflow(y, REST), flow(mon(y - 1, 12), mon(y, 12))[1], yavg(y)])
f26 = lambda inc=ALL: flow(mon(2025, 12), END, inc)[0]
pre = [r for r in rows_year if 2010 <= r[0] <= 2021]
post = [r for r in rows_year if 2022 <= r[0] <= 2025]
avg = lambda rs, i: sum(r[i] for r in rs) / len(rs)
put("all_pre", float(round(avg(pre, 1))), 0); put("all_post", float(round(avg(post, 1))), 0)
put("rus_pre", float(round(avg(pre, 2))), 0); put("rus_post", float(round(avg(post, 2))), 0)
exr_pre, exr_post = round(avg(pre, 1) - avg(pre, 2)), round(avg(post, 1) - avg(post, 2))
put("exrus_pre", float(exr_pre), 0); put("exrus_post", float(exr_post), 0)
put("exrus_rise", 100 * (exr_post / exr_pre - 1), 0)
rus_share_pre = sum(r[2] for r in pre) / sum(r[1] for r in pre)
put("rus_share_pre", 100 * rus_share_pre, 0)
# Russia's holdings flat since early 2020 (largest monthly move after March 2020, in tonnes)
rus_moves = [abs(G[("RUS", mon(y, m))] - G[("RUS", mon(y, m - 1) if m > 1 else mon(y - 1, 12))])
             for y in range(2020, 2026) for m in range(1, 13)
             if (y, m) > (2020, 3) and ("RUS", mon(y, m)) in G and ("RUS", mon(y, m - 1) if m > 1 else mon(y - 1, 12)) in G]
put("rus_2020_03", float(round(G[("RUS", "2020-M03")])), 0)
put("rus_last", float(round(G[("RUS", "2025-M11")])), 0)
put("rus_net_since2020", G[("RUS", "2025-M11")] - G[("RUS", "2020-M03")], 0)
# by year, for the chart: China, the rest (not China or Turkey); and the rest by year in words
for r in rows_year:
    put(f"exrus_{r[0]}", float(round(r[1] - r[2])), 0)
    if r[0] >= 2019:
        put(f"rest_{r[0]}", float(round(r[5])), 0)
        put(f"chn_{r[0]}", float(round(r[3])), 0)
        put(f"tur_{r[0]}", float(round(r[4])), 0)
        put(f"all_{r[0]}", float(round(r[1])), 0)
put("rest_2026_9m", float(round(f26(REST))), 0); put("chn_2026_9m", float(round(f26(ONLY("CHN")))), 0)
put("tur_2026_9m", float(round(f26(ONLY("TUR")))), 0); put("all_2026_9m", float(round(f26())), 0)
rest22, rest25 = round(rows_year[YR.index(2022)][5]), round(rows_year[YR.index(2025)][5])
put("rest_x_2225", rest25 / rest22, 1)
# dollars spent by the rest (tonnes x average price), 2022 and 2025, US$ bn
spend = lambda t, p: t * OZ * p / 1e9
put("rest_usd_2022", spend(rest22, round(yavg(2022))), 0)
put("rest_usd_2025", spend(rest25, round(yavg(2025))), 0)
write_csv("chart_buyers_by_year.csv", ["year", "label", "china_t", "rest_t", "turkey_t", "all_t", "avg_price_usd", "reporters"],
          [[str(r[0]), f"{r[0]}|${round(r[7]):,}", f"{r[3]:.4f}", f"{r[5]:.4f}", f"{r[4]:.4f}", f"{r[1]:.4f}", f"{r[7]:.1f}", r[6]]
           for r in rows_year if r[0] >= 2019] +
          [["2026 Jan–Sep", f"2026 Jan–Sep|${round(p26):,}", f"{f26(ONLY('CHN')):.4f}", f"{f26(REST):.4f}", f"{f26(ONLY('TUR')):.4f}",
            f"{f26():.4f}", f"{p26:.1f}", n_end]])
write_csv("table_reported_by_year.csv", ["year", "all_reporters_t", "russia_t", "china_t", "turkey_t", "rest_t", "reporters", "avg_price_usd"],
          [[r[0], f"{r[1]:.2f}", f"{r[2]:.2f}", f"{r[3]:.2f}", f"{r[4]:.2f}", f"{r[5]:.2f}", r[6], f"{r[7]:.1f}"] for r in rows_year])
write_csv("chart_reported_by_year.csv", ["year", "all_reporters_t", "russia_t"],
          [[str(r[0]), f"{r[1]:.2f}", f"{r[2]:.2f}"] for r in rows_year])

# ---------- quarters, 2010 Q1 to 2026 Q3 ----------
QS = [(y, q) for y in range(2010, 2027) for q in range(1, 5) if (y, q) <= LAST_Q]
qend = lambda y, q: mon(y, 3 * q)
prevq = lambda y, q: (y, q - 1) if q > 1 else (y - 1, 4)
qflow = lambda y, q, inc=ALL: flow(qend(*prevq(y, q)), qend(y, q), inc)[0]
qchg = lambda y, q: 100 * (qavg(y, q) / qavg(*prevq(y, q)) - 1)
QROWS = []
for y, q in QS:
    QROWS.append(dict(q=f"{y}-Q{q}", y=y, qq=q, chg=qchg(y, q), price=qavg(y, q), chn=qflow(y, q, ONLY("CHN")),
                      tur=qflow(y, q, ONLY("TUR")), pol=qflow(y, q, ONLY("POL")), rest=qflow(y, q, REST), all=qflow(y, q),
                      n=flow(qend(*prevq(y, q)), qend(y, q))[1]))
write_csv("table_quarters.csv", ["quarter", "avg_price_usd", "price_change_pct", "china_t", "turkey_t", "poland_t", "rest_t", "all_t", "reporters"],
          [[r["q"], f"{r['price']:.1f}", f"{r['chg']:.2f}", f"{r['chn']:.2f}", f"{r['tur']:.2f}", f"{r['pol']:.2f}",
            f"{r['rest']:.2f}", f"{r['all']:.2f}", r["n"]] for r in QROWS])
POST = [r for r in QROWS if r["y"] >= 2022]
PRE = [r for r in QROWS if r["y"] <= 2021]
put("nq_post", len(POST)); put("nq_pre", len(PRE))
assert len(POST) == 19
for lab, rs in (("post", POST), ("pre", PRE)):
    for who in ("rest", "chn", "all"):
        x = [math.log(1 + r["chg"] / 100) for r in rs]
        yv = [r[who] for r in rs]
        put(f"r_{who}_{lab}", corr(x, yv), 2)
        b, t = ols(x, yv)
        put(f"t_{who}_{lab}", t, 1)
# before 2022, the rest without Russia, Kazakhstan and Uzbekistan
EX3 = lambda c: c not in ("CHN", "TUR", "RUS", "KAZ", "UZB")
xp = [math.log(1 + r["chg"] / 100) for r in PRE]
put("r_rest3_pre", corr(xp, [qflow(r["y"], r["qq"], EX3) for r in PRE]), 2)
put("rest3_q_pre", sum(qflow(r["y"], r["qq"], EX3) for r in PRE) / len(PRE), 0)
put("rest3_q_post", sum(qflow(r["y"], r["qq"], EX3) for r in POST) / len(POST), 0)
put("r_rest3_post", corr([math.log(1 + r["chg"] / 100) for r in POST], [qflow(r["y"], r["qq"], EX3) for r in POST]), 2)
# without 2026 (the fall after the peak), and the rest without Poland
x22_25 = [r for r in POST if r["y"] <= 2025]
put("r_rest_2225", corr([r["chg"] for r in x22_25], [r["rest"] for r in x22_25]), 2)
put("r_chn_2225", corr([r["chg"] for r in x22_25], [r["chn"] for r in x22_25]), 2)
put("r_restxpol_post", corr([r["chg"] for r in POST], [r["rest"] - r["pol"] for r in POST]), 2)
# bins by the quarter's price change
BINS = [("fell", lambda c: c < 0, "Gold fell"), ("mid", lambda c: 0 <= c <= 10, "Rose 0–10%"), ("big", lambda c: c > 10, "Rose over 10%")]
brows = []
for key, test, lab in BINS:
    rs = [r for r in POST if test(r["chg"])]
    put(f"nb_{key}", len(rs))
    mr, mc = sum(r["rest"] for r in rs) / len(rs), sum(r["chn"] for r in rs) / len(rs)
    put(f"b_rest_{key}", float(round(mr)), 0); put(f"b_chn_{key}", float(round(mc)), 0)
    brows.append([f"{lab}|{len(rs)} quarters", f"{lab} ({len(rs)})", f"{mc:.4f}", f"{mr:.4f}"])
    V[f"q_{key}"] = ", ".join(r["q"].replace("-", " ") for r in rs)
write_csv("chart_quarters_by_price.csv", ["group", "short", "china_t", "rest_t"], brows)
# the four big-rise quarters
put("big_qs", V["q_big"])
# rest's quarterly average by year (2025) and the test lines
rest25q = sum(r["rest"] for r in POST if r["y"] == 2025) / 4
put("rest25q", float(round(rest25q)), 0)
restxpol25q = sum(r["rest"] - r["pol"] for r in POST if r["y"] == 2025) / 4
put("restxpol25q", float(round(restxpol25q)), 0)
# The test: three-quarter averages of the rest without Poland (Poland reached its 700-tonne target in November 2026)
base = round(restxpol25q)
LO, HI = round(base / 3), 2 * base
put("line_lo", float(LO), 0); put("line_hi", float(HI), 0)
xs = [r["rest"] - r["pol"] for r in QROWS]
rec = []
for i, r in enumerate(QROWS):
    if r["y"] >= 2022 and (r["y"], r["qq"]) >= (2022, 3):
        rec.append((r["q"], sum(xs[i - 2:i + 1]) / 3))
put("n_rec", len(rec))
below = [(q, a) for q, a in rec if round(a) < LO]
above = [(q, a) for q, a in rec if round(a) > HI]
put("n_rec_below", len(below)); put("n_rec_above", len(above))
assert len(below) == 1 and below[0][0] == "2024-Q2" and not above
put("rec_low", float(round(below[0][1])), 0)
put("rec_min_ok", float(round(min(a for q, a in rec if round(a) >= LO))), 0)
put("rec_max", float(round(max(a for q, a in rec))), 0)
put("rec_last", float(round(rec[-1][1])), 0)
write_csv("table_test_record.csv", ["three_quarters_ending", "rest_less_poland_avg_t_per_quarter", "line_low", "line_high", "outside"],
          [[q, f"{a:.2f}", LO, HI, "below" if round(a) < LO else ("above" if round(a) > HI else "")] for q, a in rec])

# ---------- reported against the industry estimate (World Gold Council, which adds unreported buying) ----------
W = {r["period"]: float(r["tonnes"]) for r in csv.DictReader(open(os.path.join(DATA, "ext_wgc_estimates.csv")))}
put("wgc_2024", float(round(W["2024"])), 0); put("wgc_2025", float(round(W["2025"])), 0); put("wgc_pre", float(round(W["2010-2021"])), 0)
put("wgc_x_2024", round(W["2024"]) / round(rows_year[YR.index(2024)][1]), 1)
put("wgc_x_2025", round(W["2025"]) / round(rows_year[YR.index(2025)][1]), 1)
put("wgc_x_pre", round(W["2010-2021"]) / round(avg(pre, 1)), 1)
put("wgc_gap_2024", float(round(W["2024"]) - round(rows_year[YR.index(2024)][1])), 0)
put("wgc_gap_2025", float(round(W["2025"]) - round(rows_year[YR.index(2025)][1])), 0)
put("wgc_gap_pre", float(round(W["2010-2021"]) - round(avg(pre, 1))), 0)
for r in POST:
    if r["y"] == 2026:
        put(f"rest_{r['y']}q{r['qq']}", float(round(r["rest"])), 0)
        put(f"restxpol_{r['y']}q{r['qq']}", float(round(r["rest"] - r["pol"])), 0)
        put(f"chn_{r['y']}q{r['qq']}", float(round(r["chn"])), 0)
        put(f"pchg_{r['y']}q{r['qq']}", r["chg"], 1)
        put(f"pchg_{r['y']}q{r['qq']}_abs", r["chg"], 1)
for r in POST:
    if (r["y"], r["qq"]) in ((2024, 2), (2025, 4)):
        put(f"rest_{r['y']}q{r['qq']}", float(round(r["rest"])), 0)
        put(f"pchg_{r['y']}q{r['qq']}", r["chg"], 1)

# ---------- China's pause ----------
zero = [mon(2024, m) for m in range(5, 11) if abs(G[("CHN", mon(2024, m))] - G[("CHN", mon(2024, m - 1))]) < 0.01]
assert zero == [mon(2024, m) for m in range(5, 11)]
put("chn_pause_months", len(zero))
put("chn_2024_04", float(round(G[("CHN", "2024-M04")])), 0)
put("chn_apr_oct_2026", G[("CHN", "2026-M10")] - G[("CHN", "2026-M03")], 0)
put("chn_last", float(round(G[("CHN", "2026-M10")])), 0)
put("chn_2021", float(round(G[("CHN", "2021-M12")])), 0)

# ---------- who bought, end-2021 to each reporter's latest month ----------
def latest(c):
    ps = sorted(p for (cc, p) in G if cc == c)
    return ps[-1]
BUY = []
for c in REP:
    if (c, "2021-M12") in G:
        l = latest(c)
        if l >= "2025-M01":
            BUY.append((G[(c, l)] - G[(c, "2021-M12")], c, l))
BUY.sort(reverse=True)
net = sum(b[0] for b in BUY)
gross_buy = sum(b[0] for b in BUY if b[0] > 0)
put("net_since21", float(round(net)), 0)
put("n_buyers", len([b for b in BUY if b[0] >= 1]))
put("n_sellers", len([b for b in BUY if b[0] <= -1]))
top2 = BUY[0][0] + BUY[1][0]
assert [BUY[0][1], BUY[1][1]] == ["CHN", "POL"]
put("top2_share", 100 * round(top2) / round(net), 0)
put("top2_t", float(round(top2)), 0)
top10 = sum(b[0] for b in BUY[:10])
put("top10_share", 100 * round(top10) / round(net), 0)
for i, (d, c, l) in enumerate(BUY[:12]):
    put(f"buy_{c.lower()}", float(round(d)), 0)
put("buy_rus", float(round([b for b in BUY if b[1] == "RUS"][0][0])), 0)
sellers = sorted(BUY)[:3]
V["top_sellers"] = ", ".join(f"{name(c)} (−{abs(round(d))} t)" for d, c, l in sellers)
write_csv("chart_top_buyers.csv", ["country", "change_t", "from", "to"],
          [[name(c), f"{d:.4f}", "2021-12", l] for d, c, l in BUY[:12]])
write_csv("table_change_by_reporter.csv", ["code", "name", "holdings_2021_12_t", "latest_month", "holdings_latest_t", "change_t"],
          [[c, NAMES.get(c, c), f"{G[(c, '2021-M12')]:.2f}", l, f"{G[(c, l)]:.2f}", f"{d:.2f}"] for d, c, l in BUY])
put("pol_2021", float(round(G[("POL", "2021-M12")])), 0)
put("pol_2025", G[("POL", "2025-M12")], 1)
put("pol_last", G[("POL", "2026-M11")], 1)
put("pol_2026_11m", float(round(G[("POL", "2026-M11")] - G[("POL", "2025-M12")])), 0)
put("pol_2025_flow", G[("POL", "2025-M12")] - G[("POL", "2024-M12")], 1)
# Poland's share of the rest's buying, Jan-Sep 2026
put("pol_share_rest_2026", 100 * round(f26(ONLY("POL"))) / round(f26(REST)), 0)
put("pol_2026_9m", float(round(f26(ONLY("POL")))), 0)

# ---------- gold in world reserves, by value ----------
gold_x = lambda p: VAL[("G001", "RGOLDMV_REVS", "XDR", p)]
tot_x = lambda p: VAL[("G001", "TRGMV_REVS", "XDR", p)]
share = lambda p: 100 * gold_x(p) / tot_x(p)
SH = [(f"{y}-12", share(mon(y, 12))) for y in range(2005, 2026)] + [("2026-09", share(END))]
write_csv("chart_gold_share.csv", ["period", "gold_share_pct"], [[p, f"{s:.3f}"] for p, s in SH])
for p in ("2005-M12", "2021-M12", "2025-M12", END):
    put("sh_" + p[:4] + ("_9" if p == END else ""), share(p), 1)
# split of the rise in the value of world official gold, end-2021 to end-September 2026 (SDR, IMF world total)
oz = lambda p: G[("G001", p)] * OZ
px = lambda p: gold_x(p) / oz(p)
dv = gold_x(END) - gold_x("2021-M12")
price_part = oz("2021-M12") * (px(END) - px("2021-M12"))
put("price_part_pct", 100 * price_part / dv, 0)
put("world_t_2021", float(round(G[("G001", "2021-M12")])), 0)
put("world_t_end", float(round(G[("G001", END)])), 0)
put("world_t_rise_pct", 100 * (round(G[("G001", END)]) / round(G[("G001", "2021-M12")]) - 1), 1)
put("gold_usd_2021", VAL[("G001", "TRGMV_REVS", "USD", "2021-M12")] * gold_x("2021-M12") / tot_x("2021-M12") / 1e9, 0)
put("gold_usd_end", VAL[("G001", "TRGMV_REVS", "USD", END)] * gold_x(END) / tot_x(END) / 1e9, 0)

# ---------- currency shares of foreign-exchange reserves ----------
for cur in ("CI_USD", "CI_CNY", "CI_EUR"):
    for p in ("2015-Q4", "2021-Q4", "2026-Q3"):
        if (cur, p) not in COFER:
            continue
        put(f"{cur[3:].lower()}_{p[:4]}{p[-2:].lower()}", COFER[(cur, p)], 1)
rc = lambda cur, p: r1(COFER[(cur, p)])
put("usd_pp_pre", rc("CI_USD", "2021-Q4") - rc("CI_USD", "2015-Q4"), 1)
put("usd_pp_post", rc("CI_USD", "2026-Q3") - rc("CI_USD", "2021-Q4"), 1)
put("usd_pp_pre_abs", rc("CI_USD", "2021-Q4") - rc("CI_USD", "2015-Q4"), 1)
put("usd_pp_post_abs", rc("CI_USD", "2026-Q3") - rc("CI_USD", "2021-Q4"), 1)
write_csv("table_cofer_shares.csv", ["quarter", "usd_pct", "eur_pct", "cny_pct"],
          [[p, f"{COFER[('CI_USD', p)]:.2f}", f"{COFER[('CI_EUR', p)]:.2f}", f"{COFER[('CI_CNY', p)]:.2f}"]
           for p in sorted({p for (c, p) in COFER if c == "CI_CNY"})])

# ---------- tables for the page ----------
def fmt(x):
    s = f"{round(x):,}"
    return s.replace("-", "−")
tq = ["| Quarter | Gold price change | China (t) | Turkey (t) | The rest (t) | Of which Poland (t) |",
      "|---|---:|---:|---:|---:|---:|"]
for r in POST:
    tq.append(f"| {r['q'].replace('-', ' ')} | {('+' if r['chg'] >= 0 else '−')}{abs(r1(r['chg'])):.1f}% | {fmt(r['chn'])} | {fmt(r['tur'])} | {fmt(r['rest'])} | {fmt(r['pol'])} |")
V["table_quarters"] = "\n".join(tq)

with open(OUT, "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for k in sorted(V):
    if not k.startswith("table"):
        print(f"{k:24s} {V[k]}")
print(V["table_quarters"])

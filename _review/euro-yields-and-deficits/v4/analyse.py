#!/usr/bin/env python3
"""Analysis for "Are bond markets judging euro-area governments by their deficits?"

Reads the raw files written by fetch.py in docs/data/euro-yields-and-deficits/ and writes the chart and table
files there, plus content/analyses/euro-yields-and-deficits/values.json (every number the page quotes).

Definitions
  spread      a member's 10-year government bond yield (ECB convergence yield, monthly average) less Germany's,
              percentage points; a year's spread is the average of October and November (or of all months, as a check).
  debt        general government gross debt at the end of the previous year, per cent of GDP (Eurostat).
  deficit     general government net borrowing in the previous year, per cent of GDP (Eurostat B9, sign flipped);
              primary deficit = deficit less interest payable (D41PAY).
  the ten     the members whose government debt was above EUR 200bn at the end of 2025 (AMECO, Autumn 2026): France,
              Italy, Spain, Belgium, the Netherlands, Austria, Greece, Portugal, Finland, Ireland. All used the euro
              throughout 2009-2026.
  rank corr.  Spearman correlation across members (ties averaged). Partial: deficit with spread, debt held fixed.

All rounding is half-up on decimal arithmetic. Python standard library only. Run from the repository root after fetch.py.
"""
import csv
import json
import math
import os
import statistics as st
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP

SLUG = "euro-yields-and-deficits"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG)

NAMES = {"AT": "Austria", "BE": "Belgium", "CY": "Cyprus", "DE": "Germany", "EE": "Estonia", "ES": "Spain",
         "FI": "Finland", "FR": "France", "GR": "Greece", "HR": "Croatia", "IE": "Ireland", "IT": "Italy",
         "LT": "Lithuania", "LU": "Luxembourg", "LV": "Latvia", "MT": "Malta", "NL": "Netherlands",
         "PT": "Portugal", "SI": "Slovenia", "SK": "Slovakia"}
# Year each member adopted the euro (ECB, "Which countries use the euro", read 20 December 2026)
EURO_SINCE = {"AT": 1999, "BE": 1999, "CY": 2008, "DE": 1999, "EE": 2011, "ES": 1999, "FI": 1999, "FR": 1999,
              "GR": 2001, "HR": 2023, "IE": 1999, "IT": 1999, "LT": 2015, "LU": 1999, "LV": 2014, "MT": 2008,
              "NL": 1999, "PT": 1999, "SI": 2007, "SK": 2009}
V = {}


def q(x, nd=2):
    d = x if isinstance(x, Decimal) else Decimal(repr(x))
    return str(d.quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))


def put(key, value):
    V[key] = value


def read(name):
    with open(os.path.join(DATA, name)) as f:
        return list(csv.DictReader(f))


def write(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def ranks(v):
    s = sorted(v)
    return [(s.index(x) + len(s) - 1 - s[::-1].index(x)) / 2 + 1 for x in v]


def spearman(xs, ys):
    return st.correlation(ranks([float(v) for v in xs]), ranks([float(v) for v in ys]))


def partial(x, y, z):
    """Spearman partial correlation of x and y holding z fixed."""
    a, b, c = spearman(x, y), spearman(x, z), spearman(y, z)
    den = (1 - b * b) * (1 - c * c)
    return (a - b * c) / math.sqrt(den) if den > 1e-12 else float("nan")


# ---------------------------------------------------------------- data
Y = defaultdict(dict)
for x in read("raw_ecb_irs.csv"):
    Y[x["country"]][x["month"]] = Decimal(x["yield"])
EDP = defaultdict(dict)
for x in read("raw_eurostat_edp.csv"):
    cc = "GR" if x["country"] == "EL" else x["country"]
    EDP[(cc, x["item"])][int(x["year"])] = Decimal(x["value"])
AM = defaultdict(dict)
for x in read("raw_ameco_forecasts.csv"):
    AM[(x["country"], x["item"])][int(x["year"])] = Decimal(x["value"])

MEMBERS = sorted(c for c in Y if c != "DE")
assert len(MEMBERS) == 19
assert max(Y["DE"]) == "2026-11"
TEN = [c for c in MEMBERS if AM[(c, "UDGG_EUR_BN")][2025] >= 200]
assert sorted(TEN) == ["AT", "BE", "ES", "FI", "FR", "GR", "IE", "IT", "NL", "PT"], TEN
assert all(EURO_SINCE[c] <= 2009 for c in TEN)
put("ten_names", "France, Italy, Spain, Belgium, the Netherlands, Austria, Greece, Portugal, Finland and Ireland")


def spread(c, ms):
    ms = [m for m in ms if m in Y[c]]          # Greece has no yield for July 2015
    return sum(Y[c][m] - Y["DE"][m] for m in ms) / len(ms)


def debt(c, yr):
    return EDP[(c, "GD")][yr]


def deficit(c, yr):
    return -EDP[(c, "B9")][yr]


def primary(c, yr):
    return -EDP[(c, "B9")][yr] - EDP[(c, "D41PAY")][yr]


def months(yr, window):
    if window == "octnov":
        return [f"{yr}-10", f"{yr}-11"]
    return [f"{yr}-{m:02d}" for m in range(1, 13) if f"{yr}-{m:02d}" <= "2026-11"]


def members_in(group, yr, window):
    return [c for c in group if EURO_SINCE[c] <= yr and all(m in Y[c] for m in months(yr, window) if m != "2015-07")
            and (yr - 1) in EDP[(c, "B9")] and (yr - 1) in EDP[(c, "D41PAY")]]


def year_stats(group, yr, window="octnov", drop=None):
    k = [c for c in members_in(group, yr, window) if c != drop]
    sp = [spread(c, months(yr, window)) for c in k]
    dt = [debt(c, yr - 1) for c in k]
    df = [deficit(c, yr - 1) for c in k]
    pr = [primary(c, yr - 1) for c in k]
    return {"n": len(k), "debt": spearman(dt, sp), "def": spearman(df, sp), "prim": spearman(pr, sp),
            "pdef": partial(df, sp, dt), "pprim": partial(pr, sp, dt)}


YEARS = list(range(2009, 2027))
H = {(g, w, yr): year_stats(grp, yr, w) for g, grp in (("ten", TEN), ("all", MEMBERS)) for w in ("octnov", "year")
     for yr in YEARS}
LOO = {yr: min(year_stats(TEN, yr, drop=c)["debt"] for c in TEN) for yr in YEARS}

# ---------------------------------------------------------------- lead chart: the ten, debt against deficit, each year
write("chart_yearly.csv", ["year", "members", "rank_corr_spread_debt", "rank_corr_spread_deficit",
                           "rank_corr_spread_primary_deficit", "lowest_debt_corr_leaving_one_member_out"],
      [(yr, H[("ten", "octnov", yr)]["n"], q(H[("ten", "octnov", yr)]["debt"], 6), q(H[("ten", "octnov", yr)]["def"], 6),
        q(H[("ten", "octnov", yr)]["prim"], 6), q(LOO[yr], 4)) for yr in YEARS])
ten = {yr: H[("ten", "octnov", yr)] for yr in YEARS}
since = [yr for yr in YEARS if yr >= 2011]
assert all(ten[yr]["debt"] > ten[yr]["def"] for yr in since)
assert all(ten[yr]["debt"] < ten[yr]["def"] for yr in (2009, 2010))
assert all(ten[yr]["prim"] < ten[yr]["def"] for yr in YEARS)
assert all(H[("ten", "year", yr)]["debt"] > H[("ten", "year", yr)]["def"] for yr in since if yr >= 2012)
assert H[("ten", "year", 2011)]["debt"] < H[("ten", "year", 2011)]["def"]
put("y2011_debt", q(H[("ten", "year", 2011)]["debt"]))
put("y2011_def", q(H[("ten", "year", 2011)]["def"]))
assert sum(1 for c in MEMBERS if c not in TEN and EURO_SINCE[c] > 2009) == 4
put("ten_debt_min", q(min(ten[yr]["debt"] for yr in since)))
put("ten_debt_max", q(max(ten[yr]["debt"] for yr in since)))
put("ten_loo_min", q(min(LOO[yr] for yr in since)))
for yr in (2009, 2010, 2026):
    for k in ("debt", "def", "prim"):
        put(f"ten_{k}_{yr}", q(ten[yr][k]))
for a, b in ((2011, 2016), (2017, 2023), (2024, 2026)):
    for k in ("def", "prim", "debt"):
        vals = [ten[yr][k] for yr in range(a, b + 1)]
        put(f"ten_{k}_{a}_{b}", f"{q(min(vals))} to {q(max(vals))}".replace("-", "−"))
LINE = Decimal("0.60")
put("line", q(LINE))
assert all(Decimal(repr(ten[yr]["debt"])) >= LINE for yr in since)
assert all(Decimal(repr(ten[yr]["debt"])) < LINE for yr in (2009, 2010))


# ---------------------------------------------------------------- robustness table: periods x versions
def period(g, w, k, a, b):
    vals = [H[(g, w, yr)][k] for yr in range(a, b + 1)]
    return (q(min(vals)) + " to " + q(max(vals))).replace("-", "−")


rob = ["| Members and months | Years | Debt | Deficit | Primary deficit | Deficit, debt held |",
       "|---|---|---:|---:|---:|---:|"]
csvrows = []
for g, w, lab in (("ten", "octnov", "The ten, October–November"), ("ten", "year", "The ten, whole year"),
                  ("all", "octnov", "All 19, October–November")):
    for a, b in ((2011, 2016), (2017, 2023), (2024, 2026)):
        cells = [period(g, w, k, a, b) for k in ("debt", "def", "prim", "pdef")]
        rob.append(f"| {lab} | {a}–{str(b)[2:]} | " + " | ".join(cells) + " |")
        csvrows.append((lab, f"{a}-{b}") + tuple(c.replace("−", "-") for c in cells))
put("table_robust", "\n".join(rob))
write("table_robustness.csv", ["members_and_months", "years", "rank_corr_debt_min_to_max", "rank_corr_deficit_min_to_max",
                               "rank_corr_primary_deficit_min_to_max", "partial_deficit_given_debt_min_to_max"], csvrows)
yearly_all = []
for g in ("ten", "all"):
    for w in ("octnov", "year"):
        for yr in YEARS:
            h = H[(g, w, yr)]
            yearly_all.append((g, w, yr, h["n"], q(h["debt"], 4), q(h["def"], 4), q(h["prim"], 4), q(h["pdef"], 4),
                               q(h["pprim"], 4)))
write("table_yearly_all_versions.csv", ["members", "months", "year", "n", "rank_corr_debt", "rank_corr_deficit",
                                        "rank_corr_primary_deficit", "partial_deficit_given_debt",
                                        "partial_primary_given_debt"], yearly_all)
allv = {yr: H[("all", "octnov", yr)] for yr in since}
put("all_debt_min", q(min(h["debt"] for h in allv.values())))
put("all_debt_max", q(max(h["debt"] for h in allv.values())))
put("all_debt_2026", q(H[("all", "octnov", 2026)]["debt"]))
put("all_def_2026", q(H[("all", "octnov", 2026)]["def"]))
put("all_prim_2026", q(H[("all", "octnov", 2026)]["prim"]))
put("n_since", str(len(since)))
put("pdef_ten_2024_2026", period("ten", "octnov", "pdef", 2024, 2026))
put("pdef_ten_2024_2026_year", period("ten", "year", "pdef", 2024, 2026))
put("pdef_ten_2017_2023", period("ten", "octnov", "pdef", 2017, 2023))

# ---------------------------------------------------------------- the ten in autumn 2026, sorted by debt
AUT = ["2026-10", "2026-11"]
rows = []
for c in TEN:
    rows.append((c, q(debt(c, 2025), 1), q(deficit(c, 2025), 1), q(primary(c, 2025), 1),
                 q(spread(c, [f"2019-{m:02d}" for m in range(1, 13)])), q(spread(c, AUT))))
rows.sort(key=lambda r: -Decimal(r[1]))
rank_sp = {r[0]: i + 1 for i, r in enumerate(sorted(rows, key=lambda r: -Decimal(r[5])))}
rank_dt = {r[0]: i + 1 for i, r in enumerate(rows)}
write("chart_ten.csv", ["country", "short", "debt_2025", "spread_autumn_2026"],
      [(f"{NAMES[r[0]]} ({q(Decimal(r[1]), 0)}%)", r[0], r[1], r[5]) for r in rows])
tbl = ["| Member | Debt 2025 | Deficit 2025 | Primary deficit 2025 | Spread 2019 | Spread autumn 2026 | Rank by debt | Rank by spread |",
       "|---|---:|---:|---:|---:|---:|---:|---:|"]
for r in rows:
    tbl.append(f"| {NAMES[r[0]]} | {r[1]} | {r[2].replace('-', '−')} | {r[3].replace('-', '−')} | {r[4]} | {r[5]} | "
               f"{rank_dt[r[0]]} | {rank_sp[r[0]]} |")
put("table_ten", "\n".join(tbl))
write("table_ten.csv", ["country", "debt_2025", "deficit_2025", "primary_deficit_2025", "spread_2019", "spread_autumn_2026",
                        "rank_by_debt", "rank_by_spread"],
      [(NAMES[r[0]],) + r[1:] + (rank_dt[r[0]], rank_sp[r[0]]) for r in rows])
assert rank_sp["FR"] == 1 and rank_dt["FR"] == 3 and rank_dt["GR"] == 1 and rank_sp["GR"] == 4 and rank_sp["IT"] == 2
off = {c: rank_sp[c] - rank_dt[c] for c in TEN}
assert max(abs(v) for c, v in off.items() if c not in ("FR", "GR")) <= 1, off
put("n_within_one", str(sum(1 for c in TEN if abs(off[c]) <= 1)))
for r in rows:
    c = r[0]
    put(f"{c}_debt", r[1])
    put(f"{c}_def", r[2].replace("-", "−"))
    put(f"{c}_def_abs", q(abs(Decimal(r[2])), 1))
    put(f"{c}_prim", r[3].replace("-", "−"))
    put(f"{c}_s19", r[4])
    put(f"{c}_s26", r[5])
assert Decimal(rows[0][2]) < 0 and rows[0][0] == "GR"
# France against Italy, monthly, from 2007
fr_it = [m for m in sorted(Y["FR"]) if Y["FR"][m] > Y["IT"][m]]
assert fr_it[0] == "2025-12" and all(m >= "2025-12" for m in fr_it)
put("fr_above_it_n", str(len(fr_it)))


with open(os.path.join(OUT, "values.json"), "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
for yr in YEARS:
    h = ten[yr]
    print(yr, h["n"], "debt %.2f def %.2f prim %.2f pdef %.2f | loo %.2f | all debt %.2f def %.2f" % (
        h["debt"], h["def"], h["prim"], h["pdef"], LOO[yr], H[("all", "octnov", yr)]["debt"], H[("all", "octnov", yr)]["def"]))
print(json.dumps({k: v for k, v in V.items() if not k.startswith("table")}, indent=0, ensure_ascii=False))

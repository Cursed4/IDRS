#!/usr/bin/env python3
"""Analysis for "Are bond markets judging euro-area governments by their deficits?" (levels and one-year changes)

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

# ---------------------------------------------------------------- levels: the ten, debt against deficit, each year
write("chart_yearly.csv", ["year", "members", "rank_corr_spread_debt", "rank_corr_spread_deficit",
                           "rank_corr_spread_deficit_before_interest", "lowest_debt_corr_leaving_one_member_out"],
      [(yr, H[("ten", "octnov", yr)]["n"], q(H[("ten", "octnov", yr)]["debt"], 6), q(H[("ten", "octnov", yr)]["def"], 6),
        q(H[("ten", "octnov", yr)]["prim"], 6), q(LOO[yr], 4)) for yr in YEARS])
ten = {yr: H[("ten", "octnov", yr)] for yr in YEARS}
since = [yr for yr in YEARS if yr >= 2011]
assert all(ten[yr]["debt"] > ten[yr]["def"] for yr in since)
assert all(ten[yr]["debt"] < ten[yr]["def"] for yr in (2009, 2010))
put("ten_debt_min", q(min(ten[yr]["debt"] for yr in since)))
put("ten_debt_max", q(max(ten[yr]["debt"] for yr in since)))
for yr in (2009, 2010, 2026):
    for k in ("debt", "def", "prim"):
        put(f"ten_{k}_{yr}", q(ten[yr][k]))
put("ten_def_2017_2023", (q(min(ten[yr]["def"] for yr in range(2017, 2024))) + " to " + q(max(ten[yr]["def"] for yr in range(2017, 2024)))))


# ---------------------------------------------------------------- changes: one-year change in spread against last year's deficit before interest
def change_stats(group, t, drop=(), window="octnov"):
    k = [c for c in group if c not in drop and EURO_SINCE[c] <= t - 1 and all(m in Y[c] for m in months(t, window) + months(t - 1, window) if m != "2015-07")
         and (t - 1) in EDP[(c, "D41PAY")]]
    ch = [spread(c, months(t, window)) - spread(c, months(t - 1, window)) for c in k]
    s0 = [spread(c, months(t - 1, window)) for c in k]
    pr = [primary(c, t - 1) for c in k]
    dt = [debt(c, t - 1) for c in k]
    return {"n": len(k), "prim": spearman(pr, ch), "debt": spearman(dt, ch), "pprim": partial(pr, ch, s0)}


CY = list(range(2011, 2027))
C = {t: change_stats(TEN, t) for t in CY}
write("chart_changes.csv", ["year", "members", "rank_corr_change_with_deficit_before_interest", "rank_corr_change_with_debt",
                            "partial_with_deficit_before_interest_given_starting_spread"],
      [(t, C[t]["n"], q(C[t]["prim"], 6), q(C[t]["debt"], 4), q(C[t]["pprim"], 4)) for t in CY])
recent = [t for t in CY if t >= 2019]
early = [t for t in CY if t <= 2018]
assert all(C[t]["prim"] > 0 for t in recent)
put("chg_recent_min", q(min(C[t]["prim"] for t in recent)))
put("chg_recent_max", q(max(C[t]["prim"] for t in recent)))
put("chg_early_pos", str(sum(1 for t in early if C[t]["prim"] > 0)))
put("chg_early_nonpos", str(sum(1 for t in early if C[t]["prim"] <= 0)))
put("chg_2026", q(C[2026]["prim"]))
put("chg_recent_n", str(len(recent)))
put("chg_early_n", str(len(early)))
put("chg_recent_partial_min", q(min(C[t]["pprim"] for t in recent)))
put("chg_recent_partial_max", q(max(C[t]["pprim"] for t in recent)))
assert all(C[t]["pprim"] > 0 for t in recent)
# the long change: 2019 (whole year) to autumn 2026
AUT = ["2026-10", "2026-11"]
W19 = [f"2019-{m:02d}" for m in range(1, 13)]
lch = [spread(c, AUT) - spread(c, W19) for c in TEN]
put("long_prim", q(spearman([primary(c, 2025) for c in TEN], lch)))
put("long_debt", q(spearman([debt(c, 2025) for c in TEN], lch)))
put("long_def", q(spearman([deficit(c, 2025) for c in TEN], lch)))


# ---------------------------------------------------------------- robustness: counts across versions
def sizes(cut):
    return [c for c in MEMBERS if AM[(c, "UDGG_EUR_BN")][2025] >= cut]


def levels_count(group, window="octnov", avg5=False, drop=()):
    n = 0
    for yr in since:
        k = [c for c in members_in(group, yr, window) if c not in drop]
        if avg5:
            k = [c for c in k if all((yr - j) in EDP[(c, "B9")] for j in range(1, 4))]
        sp = [spread(c, months(yr, window)) for c in k]
        dt = [debt(c, yr - 1) for c in k]
        df = [(sum(deficit(c, yr - j) for j in range(1, 4)) / 3) if avg5 else deficit(c, yr - 1) for c in k]
        n += spearman(dt, sp) > spearman(df, sp)
    return n


def changes_count(group, window="octnov", drop=(), years=None):
    return sum(1 for t in (years or recent) if change_stats(group, t, drop, window)["prim"] > 0)


VERS = [("The ten (debt above €200bn), October–November", TEN, "octnov", False),
        ("The ten, whole-year averages", TEN, "year", False),
        ("The ten, three-year average deficit", TEN, "octnov", True),
        ("Twelve with debt above €50bn", sizes(50), "octnov", False),
        ("Eight with debt above €250bn", sizes(250), "octnov", False),
        ("Seven with debt above €300bn", sizes(300), "octnov", False),
        ("All members of the time", MEMBERS, "octnov", False)]
assert len(sizes(50)) == 12 and len(sizes(250)) == 8 and len(sizes(300)) == 7
rt = ["| Version | Levels: years debt ranks ahead, of 16 | Changes: years positive since 2019, of 8 |", "|---|---:|---:|"]
rcsv = []
for lab, grp, w, a5 in VERS:
    lv = levels_count(grp, w, a5)
    cg = changes_count(grp, w) if not a5 else changes_count(grp, w)
    rt.append(f"| {lab} | {lv} | {cg} |")
    rcsv.append((lab, lv, cg))
loo_l = [levels_count(TEN, drop=(c,)) for c in TEN]
loo_c = [changes_count(TEN, drop=(c,)) for c in TEN]
rt.append(f"| The ten, leaving out one member at a time | {min(loo_l)} to {max(loo_l)} | {min(loo_c)} to {max(loo_c)} |")
rcsv.append(("The ten, leaving out one member at a time (min-max)", f"{min(loo_l)}-{max(loo_l)}", f"{min(loo_c)}-{max(loo_c)}"))
put("table_robust", "\n".join(rt))
write("table_robustness.csv", ["version", "years_2011_2026_debt_ranks_levels_ahead_of_deficit",
                               "years_2019_2026_change_ranks_positively_with_deficit_before_interest"], rcsv)
R = {lab: (lv, cg) for lab, lv, cg in rcsv}
put("rob_all_levels", str(R["All members of the time"][0]))
put("rob_all_changes", str(R["All members of the time"][1]))
put("rob_year_levels", str(R["The ten, whole-year averages"][0]))
put("rob_lev_min", str(min(int(v[0]) for k, v in R.items() if "leaving" not in k)))
put("rob_chg_min", str(min(int(v[1]) for k, v in R.items() if "leaving" not in k)))
put("loo_l_min", str(min(loo_l)))
big = [v for k, v in R.items() if "leaving" not in k and k != "All members of the time"]
put("large_lev_min", str(min(min(int(v[0]) for v in big), min(loo_l))))
put("large_lev_max", str(max(max(int(v[0]) for v in big), max(loo_l))))
put("large_chg_min", str(min(min(int(v[1]) for v in big), min(loo_c))))
put("large_chg_max", str(max(max(int(v[1]) for v in big), max(loo_c))))
put("loo_c_min", str(min(loo_c)))
yearly_all = []
for g in ("ten", "all"):
    for w in ("octnov", "year"):
        for yr in YEARS:
            h = H[(g, w, yr)]
            yearly_all.append((g, w, yr, h["n"], q(h["debt"], 4), q(h["def"], 4), q(h["prim"], 4), q(h["pdef"], 4)))
write("table_yearly_all_versions.csv", ["members", "months", "year", "n", "rank_corr_debt", "rank_corr_deficit",
                                        "rank_corr_deficit_before_interest", "partial_deficit_given_debt"], yearly_all)
alls = [H[("all", "octnov", yr)] for yr in since]
put("all_def_ahead", str(sum(1 for h in alls if h["def"] > h["debt"])))

# ---------------------------------------------------------------- the ten in autumn 2026, sorted by debt
rows = []
for c in TEN:
    rows.append((c, q(debt(c, 2025), 1), q(primary(c, 2025), 1), q(spread(c, AUT)), q(spread(c, AUT) - spread(c, W19))))
rows.sort(key=lambda r: -Decimal(r[1]))
rank_sp = {r[0]: i + 1 for i, r in enumerate(sorted(rows, key=lambda r: -Decimal(r[3])))}
rank_dt = {r[0]: i + 1 for i, r in enumerate(rows)}
tbl = ["| Member | Debt 2025 | Deficit before interest 2025 | Spread autumn 2026 | Change since 2019 |", "|---|---:|---:|---:|---:|"]
for r in rows:
    tbl.append(f"| {NAMES[r[0]]} | {r[1]} | {r[2].replace('-', '−')} | {r[3]} | {('+' if Decimal(r[4]) > 0 else '') + r[4].replace('-', '−')} |")
put("table_ten", "\n".join(tbl))
write("table_ten.csv", ["country", "debt_2025", "deficit_before_interest_2025", "deficit_2025", "spread_2019", "spread_autumn_2026",
                        "change_since_2019", "rank_by_debt", "rank_by_spread"],
      [(NAMES[r[0]], r[1], r[2], q(deficit(r[0], 2025), 1), q(spread(r[0], W19)), r[3], r[4], rank_dt[r[0]], rank_sp[r[0]]) for r in rows])
assert rank_sp["FR"] == 1 and rank_dt["FR"] == 3 and rank_dt["GR"] == 1 and rank_sp["GR"] == 4 and rank_sp["IT"] == 2
off = {c: rank_sp[c] - rank_dt[c] for c in TEN}
assert max(abs(v) for c, v in off.items() if c not in ("FR", "GR")) <= 1, off
put("n_within_one", "eight")
assert sum(1 for c in TEN if abs(off[c]) <= 1) == 8
rose = [r[0] for r in rows if Decimal(r[4]) > 0]
put("n_rose", str(len(rose)))
for r in rows:
    c = r[0]
    put(f"{c}_debt", r[1])
    put(f"{c}_prim", r[2].replace("-", "−"))
    put(f"{c}_s26", r[3])
    put(f"{c}_chg", ("+" if Decimal(r[4]) > 0 else "") + r[4].replace("-", "−"))
    put(f"{c}_def", q(deficit(c, 2025), 1).replace("-", "−"))
# France against Italy, monthly, from 2007
fr_it = [m for m in sorted(Y["FR"]) if Y["FR"][m] > Y["IT"][m]]
assert fr_it[0] == "2025-12" and all(m >= "2025-12" for m in fr_it)
put("fr_above_it_n", "seven")
assert len(fr_it) == 7

with open(os.path.join(OUT, "values.json"), "w") as f:
    json.dump(V, f, indent=1, sort_keys=True, ensure_ascii=False)
print(json.dumps({k: v for k, v in V.items() if not k.startswith("table")}, indent=0, ensure_ascii=False))

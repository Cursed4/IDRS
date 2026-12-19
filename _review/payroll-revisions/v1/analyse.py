"""Analysis for "Are the first US jobs figures too high when hiring slows?" (payroll-revisions).

Reads docs/data/payroll-revisions/raw_*.csv (written by fetch.py) and writes the derived CSVs next to them,
plus content/analyses/payroll-revisions/values.json (every number quoted on the page).
Standard library only.

Definitions
  - Monthly change of month t in a vintage: level(t) - level(t-1) in that vintage (thousands, seasonally adjusted).
  - First, second, third estimate: the change in the first, second and third vintages that carry it.
  - Latest: the change in the newest vintage on file (EMPLOY26M11, mid-November 2026).
  - Year to March y: April of y-1 to March of y (the month the annual benchmark is set on).
  - Two monthly revisions of a year: sum over its 12 months of (third - first).
  - Later revisions: sum of (latest - third): annual benchmarks, seasonal re-estimation and other changes.
  - Change in first-estimate pace: sum of first estimates for year y less the sum for year y-1 (known in real time
    once March of y has its first estimate).
"""
import csv, json, math, os, statistics as st
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SLUG = "payroll-revisions"
D = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")
V = {}


def r(x, d=0):
    q = Decimal(1).scaleb(-d)
    return float(Decimal(repr(x)).quantize(q, rounding=ROUND_HALF_UP))


def f(x, d=0, plus=False):
    v = r(x, d)
    if v == 0:
        v = 0.0
    s = ("{:,.%df}" % d).format(abs(v))
    if v < 0:
        return "\u2212" + s
    return ("+" if plus and v > 0 else "") + s


def wcsv(name, header, rows):
    with open(os.path.join(D, name), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for row in rows:
            w.writerow(["" if x is None else x for x in row])


def ols(y, X):
    n, k = len(y), len(X[0])
    A = [[sum(X[i][a] * X[i][b] for i in range(n)) for b in range(k)] + [1.0 if a == j else 0.0 for j in range(k)] for a in range(k)]
    for i in range(k):
        p = A[i][i]
        A[i] = [v / p for v in A[i]]
        for j in range(k):
            if j != i:
                m = A[j][i]
                A[j] = [a - m * b for a, b in zip(A[j], A[i])]
    inv = [row[k:] for row in A]
    Xty = [sum(X[i][a] * y[i] for i in range(n)) for a in range(k)]
    b = [sum(inv[a][c] * Xty[c] for c in range(k)) for a in range(k)]
    res = [y[i] - sum(b[a] * X[i][a] for a in range(k)) for i in range(n)]
    s2 = sum(e * e for e in res) / (n - k)
    se = [math.sqrt(s2 * inv[a][a]) for a in range(k)]
    return b, se, res, math.sqrt(s2)


def ac1(e):
    m = st.mean(e)
    return sum((e[i] - m) * (e[i - 1] - m) for i in range(1, len(e))) / sum((x - m) ** 2 for x in e)


# ---------------------------------------------------------------- 1. vintages -> first, second, third, latest
with open(os.path.join(D, "raw_philfed_employ_vintages.csv")) as fh:
    rd = csv.reader(fh)
    hdr = next(rd)
    vints = hdr[1:]
    lev = {}
    for row in rd:
        lev[row[0]] = [float(x) if x != "" else None for x in row[1:]]
months = sorted(lev)


def prev(m):
    y, mo = int(m[:4]), int(m[5:])
    return "%04d-%02d" % ((y, mo - 1) if mo > 1 else (y - 1, 12))


def vlabel(v):  # EMPLOY26M11 -> 2026-11
    yy, mm = int(v[6:8]), int(v[9:])
    return "%04d-%02d" % (1900 + yy if yy >= 64 else 2000 + yy, mm)


est = {}  # month -> [first, second, third, ...]; also vintage of first
firstv = {}
latest = {}
for m in months:
    p = prev(m)
    if p not in lev:
        continue
    a, b = lev[m], lev[p]
    seq = []
    for j in range(len(vints)):
        if a[j] is not None and b[j] is not None:
            if not seq:
                firstv[m] = vlabel(vints[j])
            seq.append(a[j] - b[j])
    if seq:
        est[m] = seq
        if a[-1] is not None and b[-1] is not None:
            latest[m] = a[-1] - b[-1]
first = {m: s[0] for m, s in est.items()}
second = {m: s[1] for m, s in est.items() if len(s) > 1}
third = {m: s[2] for m, s in est.items() if len(s) > 2}
V["latest_vintage"] = "November 2026"
V["n_vintages"] = f(len(vints))
V["last_month"] = "October 2026"
assert vlabel(vints[-1]) == "2026-11" and max(latest) == "2026-10"

# Cross-check with the Philadelphia Fed's own first/second/third table.
chk = n_chk = 0
with open(os.path.join(D, "raw_philfed_employ_first_second_third.csv")) as fh:
    for row in csv.DictReader(fh):
        m = row["month"]
        if m < "1965-01" or m not in est:
            continue
        for key, dct in (("first", first), ("second", second), ("third", third)):
            if row[key] != "" and m in dct:
                n_chk += 1
                chk += abs(float(row[key]) - dct[m]) < 0.6
V["xchk_n"] = f(n_chk)
V["xchk_match"] = f(chk)
V["xchk_pct"] = f(100.0 * chk / n_chk, 1)
print("cross-check", chk, "of", n_chk)

wcsv("monthly_estimates.csv", ["month", "first_vintage", "first", "second", "third", "latest_nov2026"],
     [[m, firstv[m], "%g" % first[m], "%g" % second[m] if m in second else None, "%g" % third[m] if m in third else None,
       "%g" % latest[m] if m in latest else None] for m in months if m in est and m >= "1965-01"])

# ---------------------------------------------------------------- 2. years to March
rec_m = {}
with open(os.path.join(D, "raw_usrec.csv")) as fh:
    for row in csv.DictReader(fh):
        rec_m[row["month"]] = int(float(row["usrec"]))


def ymar(m):
    y, mo = int(m[:4]), int(m[5:])
    return y if mo <= 3 else y + 1


Y = {}
for m in months:
    if m in first and m >= "1965-04":
        Y.setdefault(ymar(m), []).append(m)
years = {}
for y, ms in sorted(Y.items()):
    if len(ms) != 12 or not all(m in third for m in ms):
        continue
    F = sum(first[m] for m in ms)
    S2 = sum(second[m] for m in ms)
    T3 = sum(third[m] for m in ms)
    L = sum(latest[m] for m in ms) if all(m in latest for m in ms) else None
    ms10 = [m for m in ms if int(m[5:]) not in (11, 12)]
    years[y] = dict(F=F, S2=S2, T3=T3, L=L, rec=int(any(rec_m.get(m, 0) for m in ms)),
                    samp10=sum(third[m] - first[m] for m in ms10),
                    later10=sum(latest[m] - third[m] for m in ms10) if y <= 2025 else None)
for y in years:
    if y - 1 in years:
        years[y]["dF"] = years[y]["F"] - years[y - 1]["F"]
    years[y]["samp"] = years[y]["T3"] - years[y]["F"]
    years[y]["r2"] = years[y]["S2"] - years[y]["F"]
    # later revisions only once the year has been through at least one benchmark (years to March 2025 and before)
    years[y]["later"] = years[y]["L"] - years[y]["T3"] if y <= 2025 else None
    years[y]["total"] = years[y]["L"] - years[y]["F"] if y <= 2025 else None
YS = sorted(y for y in years if "dF" in years[y])
PAN = (2021, 2022)
V["first_year"] = str(YS[0])
assert YS[0] == 1967 and YS[-1] == 2026
rec_years = [y for y in YS if years[y]["rec"]]


def sample(lo, hi=2026, excl=PAN, extra=None, need="samp"):
    out = [y for y in YS if lo <= y <= hi and y not in excl and years[y][need] is not None]
    if extra:
        out = [y for y in out if extra(y)]
    return out


def fit(ys, comp, trend=False):
    if comp == "samp" and trend == "10":
        comp, trend = "samp10", False
    if comp == "later" and trend == "10":
        comp, trend = "later10", False
    X = [[1.0, years[y]["dF"]] + ([y - 2000.0] if trend else []) for y in ys]
    return ols([years[y][comp] for y in ys], X)


# ---------------------------------------------------------------- 3. headline and robustness
specs = [
    ("Years to March 1967\u20132026", sample(1967), sample(1967, 2025, need="later"), False),
    ("1975\u20132026", sample(1975), sample(1975, 2025, need="later"), False),
    ("1985\u20132026", sample(1985), sample(1985, 2025, need="later"), False),
    ("1995\u20132026", sample(1995), sample(1995, 2025, need="later"), False),
    ("1985\u20132026, no recession years", sample(1985, extra=lambda y: not years[y]["rec"]),
     sample(1985, 2025, need="later", extra=lambda y: not years[y]["rec"]), False),
    ("1985\u20132026, without 2009", sample(1985, excl=PAN + (2009,)), sample(1985, 2025, excl=PAN + (2009,), need="later"), False),
    ("1985\u20132026, with 2021 and 2022", sample(1985, excl=()), sample(1985, 2025, excl=(), need="later"), False),
    ("1985\u20132026, without November and December", sample(1985), sample(1985, 2025, need="later"), "10"),
    ("1985\u20132026, with a time trend", sample(1985), sample(1985, 2025, need="later"), True),
]
rob = []
slopes = []
for lab, ys, ysl, tr in specs:
    b, se, res, sd = fit(ys, "samp", tr)
    bl, sel, _, _ = fit(ysl, "later", tr)
    rob.append([lab, len(ys), f(100 * b[1], 1), f(100 * se[1], 1), f(b[1] / se[1], 1), f(100 * bl[1], 1), f(100 * sel[1], 1), f(bl[1] / sel[1], 1)])
    slopes.append((lab, b[1], se[1], bl[1], sel[1], len(ys), len(ysl)))
wcsv("table_robustness.csv", ["sample", "years", "two_revisions_per_100k", "se", "t", "later_revisions_per_100k", "se_later", "t_later"], rob)
# chart: slopes by sample
short = ["From 1967", "From 1975", "From 1985", "From 1995", "No recessions", "No 2009", "With 2021\u201322", "No Nov\u2013Dec", "With a trend"]
wcsv("chart_slopes.csv", ["sample", "short", "two_monthly_revisions", "later_revisions"],
     [[s[0], short[i], r(100 * s[1], 1), r(100 * s[3], 1)] for i, s in enumerate(slopes) if short[i] != "With a trend"])
two = [r(100 * s[1], 1) for s in slopes]
lat = [r(100 * s[3], 1) for s in slopes]
V["slope_min"] = f(min(two), 1)
V["slope_max"] = f(max(two), 1)
V["t_min"] = f(min(s[1] / s[2] for s in slopes), 1)
V["t_max"] = f(max(s[1] / s[2] for s in slopes), 1)
V["lat_min"] = f(min(lat), 1)
V["lat_max"] = f(max(lat), 1)
V["lat_t_min"] = f(min(s[3] / s[4] for s in slopes), 1)
V["lat_t_max"] = f(max(s[3] / s[4] for s in slopes), 1)
V["n_specs"] = str(len(slopes))
assert min(two) > 0
n_lat_sig = sum(1 for s in slopes if s[3] / s[4] >= 2)
V["lat_sig"] = str(n_lat_sig)

H = sample(1985)
b, se, res, sd = fit(H, "samp")
V["h_n"] = str(len(H))
V["h_b"] = f(100 * b[1], 1)
V["h_se"] = f(100 * se[1], 1)
V["h_t"] = f(b[1] / se[1], 1)
V["h_a"] = f(b[0])
V["h_sd"] = f(sd)
V["h_ac1"] = f(ac1(res), 2)
rho = r(ac1(res), 2)
V["h_t_adj"] = f(r(b[1] / se[1], 1) * math.sqrt((1 - rho) / (1 + rho)), 1)
V["rec_years_n"] = str(len([y for y in H if years[y]["rec"]]))
bt, set_, rest, sdt = fit(H, "samp", True)
V["tr_b"] = f(100 * bt[1], 1)
V["tr_trend"] = f(bt[2])
V["tr_trend_abs"] = f(abs(bt[2]))
V["tr_trend_t"] = f(bt[2] / set_[2], 1)
V["tr_sd"] = f(sdt)
bl, sel, resl, sdl = fit(sample(1985, 2025, need="later"), "later")
V["hl_b"] = f(100 * bl[1], 1)
V["hl_se"] = f(100 * sel[1], 1)
V["hl_t"] = f(bl[1] / sel[1], 1)
V["hl_n"] = str(len(sample(1985, 2025, need="later")))

# ---------------------------------------------------------------- 4. out of sample (expanding window)
oos = []
e_m = e_n = e_0 = 0.0
hits = n = 0
for y in H:
    tr = [q for q in YS if q < y and q not in PAN and q >= 1967]
    bb, _, _, _ = fit(tr, "samp")
    pred = bb[0] + bb[1] * years[y]["dF"]
    naive = st.mean(years[q]["samp"] for q in tr)
    act = years[y]["samp"]
    e_m += (act - pred) ** 2
    e_n += (act - naive) ** 2
    e_0 += act ** 2
    n += 1
    hits += (pred > 0) == (act > 0)
    oos.append((y, act, pred, naive))
V["oos_n"] = str(n)
V["oos_rmse"] = f(math.sqrt(e_m / n))
V["oos_rmse_naive"] = f(math.sqrt(e_n / n))
V["oos_gain"] = f(100 * (1 - math.sqrt(e_m / n) / math.sqrt(e_n / n)))
V["oos_hits"] = str(hits)
V["oos_hits_naive"] = str(sum(1 for y, a, p, nv in oos if (nv > 0) == (a > 0)))

# lead chart: actual against the out-of-sample prediction, years to March 1985-2026 (pandemic years blank)

# ---------------------------------------------------------------- 5. bins
bins = [("Slowed by more than 500,000", lambda d: d < -500), ("Within 500,000", lambda d: -500 <= d <= 500),
        ("Sped up by more than 500,000", lambda d: d > 500)]
brow = []
for lab, cond in bins:
    ys = [y for y in H if cond(years[y]["dF"])]
    vals = [years[y]["samp"] for y in ys]
    neg = sum(1 for v in vals if v < 0)
    brow.append([lab, len(ys), neg, len(ys) - neg, r(st.mean(vals)), r(st.median(vals))])
labs = ["Slowed by over 500,000 (cut jobs in %d of %d)" % (brow[0][2], brow[0][1]),
        "Within 500,000 (added jobs in %d of %d)" % (brow[1][3], brow[1][1]),
        "Sped up by over 500,000 (added jobs in %d of %d)" % (brow[2][3], brow[2][1])]
shorts = ["Slowed: %d of %d cut" % (brow[0][2], brow[0][1]), "Within: %d of %d added" % (brow[1][3], brow[1][1]),
          "Sped up: %d of %d added" % (brow[2][3], brow[2][1])]
wcsv("chart_bins.csv", ["first_estimates_against_year_before", "short", "years", "revisions_cut_jobs", "revisions_added_jobs", "mean", "median"],
     [[labs[i], shorts[i]] + row[1:] for i, row in enumerate(brow)])
for i, k in enumerate(("slow", "mid", "fast")):
    V["bin_%s_n" % k] = str(brow[i][1])
    V["bin_%s_neg" % k] = str(brow[i][2])
    V["bin_%s_pos" % k] = str(brow[i][3])
    V["bin_%s_mean" % k] = f(brow[i][4], 0, True)
    V["bin_%s_med" % k] = f(brow[i][5], 0, True)
assert sum(b[1] for b in brow) == len(H)

# ---------------------------------------------------------------- 6. drift: residuals by period from the pace-only rule fitted 1985-2018
B0 = sample(1985, 2018)
b0, se0, _, sd0 = fit(B0, "samp")
V["pre_b"] = f(100 * b0[1], 1)
V["pre_a"] = f(b0[0], 0, True)
V["pre_sd"] = f(sd0)
V["pre_n"] = str(len(B0))
resid = {y: years[y]["samp"] - (b0[0] + b0[1] * years[y]["dF"]) for y in H}
recent = [y for y in H if y >= 2019]
assert len(recent) == 6 and sum(1 for y in recent if years[y]["dF"] < 0) == 5 and all(years[y]["dF"] < 0 for y in recent if y >= 2023)
# lead chart: the two monthly revisions against the 1985-2018 rule's prediction, years to March 1985-2026 (2021-22 blank)
lead = []
for y in range(1985, 2027):
    if y in PAN:
        lead.append([y, None, None])
    else:
        lead.append([y, r(years[y]["samp"]), r(b0[0] + b0[1] * years[y]["dF"])])
wcsv("chart_lead.csv", ["year_to_march", "two_monthly_revisions", "rule_fitted_1985_2018"], lead)
V["rule26"] = f(b0[0] + b0[1] * years[2026]["dF"], 0, True)
V["resid26"] = f(resid[2026], 0, True)
V["recent_years"] = ", ".join(str(y) for y in recent)
V["recent_n"] = str(len(recent))
V["recent_neg_resid"] = str(sum(1 for y in recent if resid[y] < 0))
V["recent_mean_resid"] = f(st.mean(resid[y] for y in recent), 0, True)
V["pre_mean_resid_9504"] = f(st.mean(resid[y] for y in H if 1995 <= y <= 2004), 0, True)
V["recent_neg_samp"] = str(sum(1 for y in recent if years[y]["samp"] < 0))
# longest earlier run of negative residuals
run = best = 0
for y in [q for q in H if q < 2019]:
    run = run + 1 if resid[y] < 0 else 0
    best = max(best, run)
V["pre_longest_neg_run"] = str(best)
e8589 = [resid[y] for y in range(1985, 1990)]
assert all(e < 0 for e in e8589) and resid[1990] > 0
V["res8589"] = f(st.mean(e8589), 0, True)
V["res8589_abs"] = f(abs(st.mean(e8589)))
V["recent_resid_min_abs"] = f(min(abs(resid[y]) for y in recent))
V["recent_resid_max_abs"] = f(max(abs(resid[y]) for y in recent))
V["resid2019"] = f(resid[2019], 0, True)

# ---------------------------------------------------------------- 7. recent years table
rt = []
for y in range(2017, 2027):
    if y not in years:
        continue
    d = years[y]
    rt.append([y, r(d["F"]), r(d["T3"]), r(d["L"]) if d["L"] is not None and y <= 2025 else None, r(d["dF"]), r(d["samp"]),
               r(d["later"]) if d["later"] is not None else None, r(resid[y]) if y in resid else None])
wcsv("table_recent_years.csv", ["year_to_march", "first_estimates", "third_estimates", "latest_nov2026", "change_in_first_estimate_pace",
                                "two_monthly_revisions", "later_revisions", "two_revisions_less_1985_2018_rule"], rt)
for y in (2019, 2020, 2023, 2024, 2025, 2026):
    d = years[y]
    V["res%d" % y] = f(resid[y], 0, True)
    V["F%d" % y] = f(d["F"])
    V["T%d" % y] = f(d["T3"])
    V["dF%d" % y] = f(d["dF"], 0, True)
    V["s%d" % y] = f(d["samp"], 0, True)
    if y <= 2025:
        V["L%d" % y] = f(d["L"])
        V["lat%d" % y] = f(d["later"], 0, True)
        V["tot%d" % y] = f(d["total"], 0, True)
V["L2026_now"] = f(years[2026]["L"])
V["pan_down_m"] = f(abs(years[2021]["dF"]) / 1000, 1)
V["pan_up_m"] = f(years[2022]["dF"] / 1000, 1)
assert years[2021]["dF"] < 0 < years[2022]["dF"]
V["recent_mean_resid_abs"] = f(abs(st.mean(resid[y] for y in recent)))
V["wA_0_abs"] = f(abs(bw[0] + shW)) if False else V.get("wA_0_abs", "")
sl = {s_[0]: s_ for s_ in slopes}
V["slope_norec"] = f(100 * sl["1985\u20132026, no recession years"][1], 1)
V["t_norec"] = f(sl["1985\u20132026, no recession years"][1] / sl["1985\u20132026, no recession years"][2], 1)
V["slope_nond"] = f(100 * sl["1985\u20132026, without November and December"][1], 1)
V["t_nond"] = f(sl["1985\u20132026, without November and December"][1] / sl["1985\u20132026, without November and December"][2], 1)


# ---------------------------------------------------------------- 8. the two readings of the recent lean, and the test on the year to March 2027
R = recent
# (A) lean: the 1985-2018 rule shifted by the mean residual since 2019
shiftA = st.mean(resid[y] for y in R)
# (B) steeper slope, no shift: intercept of the 1985-2018 rule kept, slope fitted to the years since 2019
bB = sum((years[y]["samp"] - b0[0]) * years[y]["dF"] for y in R) / sum(years[y]["dF"] ** 2 for y in R)
V["B_slope"] = f(100 * bB, 1)
def predA(d): return b0[0] + b0[1] * d + shiftA
def predB(d): return b0[0] + bB * d
def ncdf(z): return 0.5 * (1 + math.erf(z / math.sqrt(2)))
for lab, d in (("0", 0.0), ("p500", 500.0), ("m500", -500.0)):
    V["A_" + lab] = f(predA(d), 0, True)
    V["B_" + lab] = f(predB(d), 0, True)
# at an unchanged pace, chance that the revisions add jobs under each reading (normal, s.d. of the 1985-2018 rule)
V["pA_pos"] = f(100 * (1 - ncdf((0 - predA(0)) / sd0)))
V["pB_pos"] = f(100 * (1 - ncdf((0 - predB(0)) / sd0)))
V["gap_sd"] = f((predB(0) - predA(0)) / sd0, 1)
# partial year: April-October 2026 first estimates against April-October 2025
p26 = ["2026-%02d" % m for m in range(4, 11)]
p25 = ["2025-%02d" % m for m in range(4, 11)]
V["part_F27"] = f(sum(first[m] for m in p26))
V["part_F26"] = f(sum(first[m] for m in p25))
V["part_dF"] = f(sum(first[m] for m in p26) - sum(first[m] for m in p25), 0, True)
q26 = ["2026-%02d" % m for m in range(4, 9)]
assert all(m in third for m in q26) and "2026-09" not in third
V["part_samp"] = f(sum(third[m] - first[m] for m in q26), 0, True)
V["part_samp_F"] = f(sum(first[m] for m in q26))
V["part_samp_T"] = f(sum(third[m] for m in q26))
q25 = ["2025-%02d" % m for m in range(4, 9)]
V["part_samp25"] = f(sum(third[m] - first[m] for m in q25), 0, True)
# second estimate's part of the pace link
b2, se2, _, _ = fit(H, "r2")
V["r2_b"] = f(100 * b2[1], 1)
V["r2_share"] = f(100 * b2[1] / b[1])


# ---------------------------------------------------------------- 9. the test window: September to March (no third estimate yet for September 2026 to March 2027)
def win(y):  # September of y-1 to March of y
    return ["%04d-%02d" % (y - 1, m) for m in range(9, 13)] + ["%04d-%02d" % (y, m) for m in range(1, 4)]
W = {}
for y in range(1966, 2027):
    ms, mp = win(y), win(y - 1)
    if all(m in third for m in ms) and all(m in first for m in mp):
        W[y] = dict(samp=sum(third[m] - first[m] for m in ms), dF=sum(first[m] for m in ms) - sum(first[m] for m in mp))
WB = [y for y in W if 1985 <= y <= 2018]
bw, sew, resw, sdw = ols([W[y]["samp"] for y in WB], [[1.0, W[y]["dF"]] for y in WB])
WR = [y for y in W if y >= 2019 and y not in PAN]
assert WR == [2019, 2020, 2023, 2024, 2025, 2026]
residw = {y: W[y]["samp"] - (bw[0] + bw[1] * W[y]["dF"]) for y in WR}
shW = st.mean(residw.values())
bBw = sum((W[y]["samp"] - bw[0]) * W[y]["dF"] for y in WR) / sum(W[y]["dF"] ** 2 for y in WR)
V["w_b"] = f(100 * bw[1], 1)
V["w_t"] = f(bw[1] / sew[1], 1)
V["w_a"] = f(bw[0], 0, True)
V["w_sd"] = f(sdw)
V["w_n"] = str(len(WB))
V["w_shift"] = f(shW, 0, True)
V["w_shift_abs"] = f(abs(shW))
V["w_neg_resid"] = str(sum(1 for v in residw.values() if v < 0))
V["w_B_slope"] = f(100 * bBw, 1)
V["wA_0"] = f(bw[0] + shW, 0, True)
V["wA_0_abs"] = f(abs(bw[0] + shW))
assert bw[0] + shW < 0
V["wB_0"] = f(bw[0], 0, True)
V["wpA_pos"] = f(100 * (1 - ncdf(-(bw[0] + shW) / sdw)))
V["wpB_pos"] = f(100 * (1 - ncdf(-bw[0] / sdw)))
# historical record of the rule "revisions add jobs when the window's first estimates are no lower than a year before", 1985-2018
hist = [y for y in WB if W[y]["dF"] >= 0]
V["w_hist_n"] = str(len(hist))
V["w_hist_pos"] = str(sum(1 for y in hist if W[y]["samp"] > 0))
recw = [y for y in WR if W[y]["dF"] >= 0]
V["w_rec_n"] = str(len(recw))
V["w_rec_pos"] = str(sum(1 for y in recw if W[y]["samp"] > 0))
V["w_prev_F"] = f(sum(first[m] for m in win(2026)))
slow = [y for y in W if 1985 <= y <= 2026 and y not in PAN and W[y]["dF"] < -500]
V["w_slow_n"] = str(len(slow))
V["w_slow_pos"] = str(sum(1 for y in slow if W[y]["samp"] > 0))
V["w_slow_neg"] = str(sum(1 for y in slow if W[y]["samp"] < 0))
wcsv("table_test_window.csv", ["march_year", "window", "first_estimates_less_year_before", "two_monthly_revisions", "less_1985_2018_rule"],
     [[y, "Sep %d to Mar %d" % (y - 1, y), r(W[y]["dF"]), r(W[y]["samp"]), r(W[y]["samp"] - (bw[0] + bw[1] * W[y]["dF"]))] for y in sorted(W) if y >= 1985 and y not in PAN])
print("window", {y: (round(W[y]["dF"]), round(W[y]["samp"])) for y in WR})

# All years table (downloadable)
wcsv("table_years_to_march.csv", ["year_to_march", "first_estimates", "second_estimates", "third_estimates", "latest_nov2026",
                                  "change_in_first_estimate_pace", "two_monthly_revisions", "later_revisions", "recession_month_in_year"],
     [[y, r(years[y]["F"]), r(years[y]["S2"]), r(years[y]["T3"]), r(years[y]["L"]) if years[y]["L"] is not None else None,
       r(years[y]["dF"]) if "dF" in years[y] else None, r(years[y]["samp"]), r(years[y]["later"]) if years[y]["later"] is not None else None,
       years[y]["rec"]] for y in sorted(years)])

json.dump(dict(sorted(V.items())), open(OUT, "w"), indent=1, ensure_ascii=False)
for k in sorted(V):
    print(k, V[k])
for row in rob:
    print(row)
for row in brow:
    print(row)
for row in rt:
    print(row)
print([(y, round(a), round(p)) for y, a, p, nv in oos])

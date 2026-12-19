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
import csv, json, math, os, random, statistics as st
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
# A vintage identical to the one before is not a new release (October 2025: no release during the US government
# shutdown, so the Philadelphia Fed's October vintage repeats September's). Such vintages are skipped.
cols = [[lev[m][j] for m in months] for j in range(len(vints))]
dup = [j for j in range(1, len(vints)) if cols[j] == cols[j - 1]]
assert [vints[j] for j in dup] == ["EMPLOY25M10"], [vints[j] for j in dup]
keep = [j for j in range(len(vints)) if j not in dup]
vints = [vints[j] for j in keep]
lev = {m: [lev[m][j] for j in keep] for m in lev}
V["dup_vintage"] = "October 2025"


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

# ---------------------------------------------------------------- 2. benchmark vintages (found in the data)
# For each vintage, the change it makes to the level of March of the previous year against the vintage before.
# The month of the largest such change in each vintage year is that year's benchmark vintage.
vlab = [vlabel(v) for v in vints]
bench = {}
for j in range(1, len(vints)):
    vy = int(vlab[j][:4])
    mar = "%04d-03" % (vy - 1)
    a, b = lev[mar][j], lev[mar][j - 1]
    if a is None or b is None:
        continue
    d = abs(a - b)
    if vy not in bench or d > bench[vy][1]:
        bench[vy] = (vlab[j], d)
bench_v = {v for v, d in bench.values()}
bmon = {}
for vy, (v, d) in bench.items():
    bmon.setdefault(v[5:], []).append(vy)
assert all(bench[y][0][5:] == "02" for y in bench if y >= 2004)
print("benchmark vintage months:", {k: (min(v), max(v), len(v)) for k, v in bmon.items()})
vidx = {v: i for i, v in enumerate(vlab)}
est_v = {}  # month -> vintage labels of first, second, third
for m in est:
    p = prev(m)
    seq = [vlab[j] for j in range(len(vints)) if lev[m][j] is not None and lev[p][j] is not None][:3]
    est_v[m] = seq


def touched(m):  # second or third estimate published in a benchmark vintage
    return any(v in bench_v for v in est_v[m][1:3])


# ---------------------------------------------------------------- 3. years to March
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
    msb = [m for m in ms if not touched(m)]
    years[y] = dict(F=F, S2=sum(second[m] for m in ms), T3=sum(third[m] for m in ms),
                    L=sum(latest[m] for m in ms) if all(m in latest for m in ms) else None,
                    rec=int(any(rec_m.get(m, 0) for m in ms)),
                    sampB=sum(third[m] - first[m] for m in msb), nB=len(msb))
for y in years:
    if y - 1 in years:
        years[y]["dF"] = years[y]["F"] - years[y - 1]["F"]
    years[y]["samp"] = years[y]["T3"] - years[y]["F"]
    years[y]["r2"] = years[y]["S2"] - years[y]["F"]
    years[y]["later"] = years[y]["L"] - years[y]["T3"] if y <= 2025 else None
YS = sorted(y for y in years if "dF" in years[y])
PAN = (2020, 2021, 2022)  # years to March containing March 2020 to March 2022
assert YS[0] == 1967 and YS[-1] == 2026
H = [y for y in YS if 1985 <= y and y not in PAN]
V["h_n"] = str(len(H))
V["pan_m2020_first"] = f(first["2020-03"])
V["pan_m2020_third"] = f(third["2020-03"])
V["pan_m2020_rev"] = f(third["2020-03"] - first["2020-03"], 0, True)


def fit(ys, comp="samp", trend=False, key="dF"):
    X = [[1.0, years[y][key]] + ([y - 2000.0] if trend else []) for y in ys]
    return ols([years[y][comp] for y in ys], X)


# ---------------------------------------------------------------- 4. the pace link (co-movement within the year)
# calendar years for one variant
C = {}
for m in third:
    if m >= "1965-01":
        C.setdefault(int(m[:4]), []).append(m)
cal = {y: dict(F=sum(first[m] for m in ms), samp=sum(third[m] - first[m] for m in ms)) for y, ms in C.items() if len(ms) == 12}
calY = [y for y in sorted(cal) if y >= 1985 and y - 1 in cal and y not in (2020, 2021)]
for y in calY:
    cal[y]["dF"] = cal[y]["F"] - cal[y - 1]["F"]


def calfit(ys):
    return ols([cal[y]["samp"] for y in ys], [[1.0, cal[y]["dF"]] for y in ys])


specs = []
def add(lab, short, res, n):
    b, se = res[0], res[1]
    specs.append((lab, short, b[1], se[1], n))
for lab, short, lo in (("Years to March from 1967", "From 1967", 1967), ("From 1975", "From 1975", 1975),
                       ("From 1985", "From 1985", 1985), ("From 1995", "From 1995", 1995)):
    ys = [y for y in YS if y >= lo and y not in PAN]
    add(lab, short, fit(ys), len(ys))
ys = [y for y in H if not years[y]["rec"]]
add("From 1985, no recession years", "No recessions", fit(ys), len(ys))
ys = [y for y in H if y != 2009]
add("From 1985, without 2009", "No 2009", fit(ys), len(ys))
add("From 1985, without months revised in a benchmark release", "No benchmark months", fit(H, "sampB"), len(H))
add("Calendar years from 1985", "Calendar years", calfit(calY), len(calY))
r_tr = fit(H, trend=True)
add("From 1985, with a time trend", "With a trend", r_tr, len(H))
ys = [y for y in YS if y >= 1985]
r_pan = fit(ys)
rob = [[lab, n, f(100 * b, 1), f(100 * se, 1), f(b / se, 1)] for lab, short, b, se, n in specs]
rob.append(["From 1985, pandemic years included", len(ys), f(100 * r_pan[0][1], 1), f(100 * r_pan[1][1], 1), f(r_pan[0][1] / r_pan[1][1], 1)])
wcsv("table_robustness.csv", ["sample", "years", "slope_per_100k", "se", "t"], rob)
wcsv("chart_slopes.csv", ["sample", "short", "slope_per_100k"], [[lab, short, r(100 * b, 1)] for lab, short, b, se, n in specs])
for key, s_ in zip(["1967", "1975", "1985", "1995", "norec", "no2009", "bench", "cal", "trend"], specs):
    V["rob%s_b" % key] = f(100 * s_[2], 1)
    V["rob%s_t" % key] = f(s_[2] / s_[3], 1)
V["slope_bench"] = V["robbench_b"]
sl = [r(100 * s[2], 1) for s in specs]
V["n_specs"] = str(len(specs))
V["slope_min"] = f(min(sl), 1)
V["slope_max"] = f(max(sl), 1)
V["t_min"] = f(min(s[2] / s[3] for s in specs), 1)
V["t_max"] = f(max(s[2] / s[3] for s in specs), 1)
assert min(sl) > 0
V["pan_slope"] = f(100 * r_pan[0][1], 1)
V["trend_b"] = f(r_tr[0][2], 0, True)
V["trend_t"] = f(r_tr[0][2] / r_tr[1][2], 1)
b, se, res, sd = fit(H)
V["h_b"] = f(100 * b[1], 1)
V["h_se"] = f(100 * se[1], 1)
V["h_t"] = f(b[1] / se[1], 1)
V["h_ac1"] = f(ac1(res), 2)
rho = r(ac1(res), 2)
V["h_t_adj"] = f(r(b[1] / se[1], 1) * math.sqrt((1 - rho) / (1 + rho)), 1)
V["rec_years_n"] = str(sum(1 for y in H if years[y]["rec"]))
b2, _, _, _ = fit(H, "r2")
V["r2_share"] = f(100 * b2[1] / b[1])
# this year's and last year's first estimates entered separately
bs, ses, _, _ = ols([years[y]["samp"] for y in H], [[1.0, years[y]["F"], years[y - 1]["F"]] for y in H])
V["split_now"] = f(100 * bs[1], 1, True)
V["split_prev"] = f(100 * bs[2], 1, True)
V["split_prev_t"] = f(bs[2] / ses[2], 1)

# bins by the change in pace
bins = [("Slowed by over 500,000", lambda d: d < -500), ("Within 500,000", lambda d: -500 <= d <= 500), ("Sped up by over 500,000", lambda d: d > 500)]
brow = []
for lab, cond in bins:
    ys = [y for y in H if cond(years[y]["dF"])]
    vals = [years[y]["samp"] for y in ys]
    brow.append([lab, len(ys), sum(1 for v in vals if v < 0), sum(1 for v in vals if v > 0), r(st.mean(vals))])
assert sum(x[1] for x in brow) == len(H)
shorts = ["Slowed", "Within 500,000", "Sped up"]
wcsv("chart_bins.csv", ["first_estimates_against_year_before", "short", "years", "revisions_cut_jobs", "revisions_added_jobs", "mean"],
     [[brow[i][0] + " (%d years)" % brow[i][1], shorts[i] + " (%d)" % brow[i][1]] + brow[i][1:] for i in range(3)])
for i, k in enumerate(("slow", "mid", "fast")):
    V["bin_%s_n" % k] = str(brow[i][1])
    V["bin_%s_neg" % k] = str(brow[i][2])
    V["bin_%s_pos" % k] = str(brow[i][3])
    V["bin_%s_mean" % k] = f(brow[i][4], 0, True)
V["bin_slow_vs_mid"] = f(brow[0][4] - brow[1][4], 0, True)
V["bin_fast_vs_mid"] = f(brow[2][4] - brow[1][4], 0, True)
# slow years before 2016
slow_pre = [y for y in H if y <= 2015 and years[y]["dF"] < -500]
V["slow_pre_n"] = str(len(slow_pre))
V["slow_pre_pos"] = str(sum(1 for y in slow_pre if years[y]["samp"] > 0))
V["slow_pre_mean"] = f(st.mean(years[y]["samp"] for y in slow_pre), 0, True)
slow67 = [y for y in YS if y <= 2015 and y not in PAN and years[y]["dF"] < -500]
V["slow67_n"] = str(len(slow67))
V["slow67_pos"] = str(sum(1 for y in slow67 if years[y]["samp"] > 0))
V["first_year_slope"] = str(YS[0])
comp = [y for y in slow_pre if -1500 <= years[y]["dF"] <= -800]
V["comp_years"] = ", ".join(str(y) for y in comp)
V["comp_n"] = str(len(comp))
V["comp_pos"] = str(sum(1 for y in comp if years[y]["samp"] > 0))
print("comparable slowdowns", [(y, round(years[y]["dF"]), round(years[y]["samp"])) for y in comp])
rank = sorted([y for y in H if y <= 2026], key=lambda y: years[y]["dF"])
V["rank2023"] = str(rank.index(2023) + 1)
V["slow_pre_med"] = f(st.median(years[y]["samp"] for y in slow_pre), 0, True)
V["slow_pre_no09"] = f(st.mean(years[y]["samp"] for y in slow_pre if y != 2009), 0, True)
V["slow_pre_dF"] = f(st.mean(years[y]["dF"] for y in slow_pre))
V["dF23_mean"] = f(st.mean(years[y]["dF"] for y in (2023, 2024, 2025, 2026)))
V["dF23_mean_abs"] = f(abs(st.mean(years[y]["dF"] for y in (2023, 2024, 2025, 2026))))
V["slow_pre_dF_abs"] = f(abs(st.mean(years[y]["dF"] for y in slow_pre)))
V["dF2009"] = f(years[2009]["dF"])
assert all(years[y]["dF"] > years[2009]["dF"] for y in (2023, 2024, 2025, 2026))
V["other_pre_mean"] = f(st.mean(years[y]["samp"] for y in H if y <= 2015 and years[y]["dF"] >= -500), 0, True)

# ---------------------------------------------------------------- 5. the 1985-2015 rule and the years since
B0 = [y for y in H if y <= 2015]
b0, se0, _, sd0 = fit(B0)
V["pre_n"] = str(len(B0))
V["pre_a"] = f(b0[0], 0, True)
V["pre_b"] = f(100 * b0[1], 1)
V["pre_sd"] = f(sd0)
V["pre_pos"] = str(sum(1 for y in B0 if years[y]["samp"] > 0))
assert sum(1 for y in B0 if years[y]["samp"] > 0) > len(B0) / 2
B03 = [y for y in H if 2003 <= y <= 2015]
b03, _, _, sd03 = fit(B03)
V["b03_b"] = f(100 * b03[1], 1)
V["b03_sd"] = f(sd03)
res03 = {y: years[y]["samp"] - (b03[0] + b03[1] * years[y]["dF"]) for y in H}
V["b03_2023"] = f(res03[2023], 0, True)
V["b03_mean23_abs"] = f(abs(st.mean(res03[y] for y in (2023, 2024, 2025, 2026))))
V["b03_below"] = str(sum(1 for y in (2016, 2017, 2018, 2019, 2023, 2024, 2025, 2026) if res03[y] < 0))
V["s2008"] = f(years[2008]["samp"], 0, True)
V["s2009"] = f(years[2009]["samp"], 0, True)
resid = {y: years[y]["samp"] - (b0[0] + b0[1] * years[y]["dF"]) for y in H}
recent = [y for y in H if y >= 2016]
assert recent == [2016, 2017, 2018, 2019, 2023, 2024, 2025, 2026]
V["recent_n"] = str(len(recent))
V["recent_below"] = str(sum(1 for y in recent if resid[y] < 0))
V["recent_mean_abs"] = f(abs(st.mean(r(resid[y]) for y in recent)))
r23 = [y for y in recent if y >= 2023]
V["r23_min_abs"] = f(min(abs(resid[y]) for y in r23))
V["r23_max_abs"] = f(max(abs(resid[y]) for y in r23))
V["r23_mean_abs"] = f(abs(st.mean(r(resid[y]) for y in r23)))
V["s23_mean_abs"] = f(abs(st.mean(r(years[y]["samp"]) for y in r23)))
V["r1619_mean_abs"] = f(abs(st.mean(r(resid[y]) for y in recent if y <= 2019)))
assert all(years[y]["samp"] < 0 for y in r23) and all(resid[y] < 0 for y in recent)
up = [y for y in recent if years[y]["dF"] > 0]
assert up == [2018, 2019]
for y in up:
    V["dF%d" % y] = f(years[y]["dF"], 0, True)
    V["res%d" % y] = f(resid[y], 0, True)
run = best = 0
for y in B0:
    run = run + 1 if resid[y] < 0 else 0
    best = max(best, run)
V["pre_longest_run"] = str(best)
lead = []
for y in range(1985, 2027):
    lead.append([y, None if y in PAN else r(resid[y])])
wcsv("chart_lead.csv", ["year_to_march", "first_two_revisions_less_1985_2015_pattern"], lead)
V["lead_2026"] = f(resid[2026], 0, True)
V["r2325_min_abs"] = f(min(abs(resid[y]) for y in (2023, 2024, 2025)))
V["r2024_abs"] = f(abs(resid[2024]))
V["r2325_max_abs"] = f(max(abs(resid[y]) for y in (2023, 2024, 2025)))

# break search: shift dummy from year k on, slope on pace common; sup |t| against a simulated null
ks = [k for k in range(1990, 2025) if sum(1 for y in H if y >= k) >= 4 and sum(1 for y in H if y < k) >= 4 and (k not in PAN)]
def shift_t(yv, k):
    bb, ss, _, _ = ols([yv[y] for y in H], [[1.0, years[y]["dF"], 1.0 if y >= k else 0.0] for y in H])
    return bb[2] / ss[2], bb[2]
yv = {y: years[y]["samp"] for y in H}
T = {k: shift_t(yv, k) for k in ks}
kbest = max(ks, key=lambda k: abs(T[k][0]))
bn, _, _, sdn = fit(H)
random.seed(55)
sups = []
for i in range(10000):
    ysim = {y: bn[0] + bn[1] * years[y]["dF"] + random.gauss(0, sdn) for y in H}
    sups.append(max(abs(shift_t(ysim, k)[0]) for k in ks))
sups.sort()
V["brk_best"] = str(kbest)
V["brk_best_t"] = f(T[kbest][0], 1)
V["brk_best_size"] = f(T[kbest][1], 0, True)
V["brk_2016_t"] = f(T[2016][0], 1)
V["brk_2016_size"] = f(T[2016][1], 0, True)
V["brk_crit"] = f(sups[int(0.95 * len(sups))], 1)
V["brk_p"] = f(100 * sum(1 for s_ in sups if s_ >= abs(T[kbest][0])) / len(sups))
V["brk_first_k"] = str(ks[0])
V["brk_last_k"] = str(ks[-1])
wcsv("table_break_search.csv", ["first_year_of_shift", "shift_thousands_a_year", "t"], [[k, r(T[k][1]), r(T[k][0], 2)] for k in ks])
assert all(T[k][0] < 0 for k in range(2014, 2020))
V["brk_p1"] = f(100 * sum(1 for s_ in sups if s_ >= abs(T[kbest][0])) / len(sups), 1)
V["brk_t2"] = f(T[kbest][0], 2)
V["brk_crit2"] = f(sups[int(0.95 * len(sups))], 2)
assert abs(T[kbest][0]) < sups[int(0.95 * len(sups))]
# the same with errors that persist from year to year (AR(1), rho = the residual autocorrelation)
_, _, resn0, _ = fit(B0)
rho_ = ac1(resn0)
random.seed(56)
sups2 = []
for i in range(10000):
    e = random.gauss(0, sdn) / math.sqrt(1 - rho_ ** 2)
    ysim = {}
    for y in H:  # pandemic gap treated as continuous for the error process
        e = rho_ * e + random.gauss(0, sdn)
        ysim[y] = bn[0] + bn[1] * years[y]["dF"] + e
    sups2.append(max(abs(shift_t(ysim, k)[0]) for k in ks))
sups2.sort()
V["brk_rho"] = f(rho_, 2)
V["brk_crit_ar"] = f(sups2[int(0.95 * len(sups2))], 1)
V["brk_p_ar"] = f(100 * sum(1 for s_ in sups2 if s_ >= abs(T[kbest][0])) / len(sups2))
# step and slope change from 2016 together
bss, sss, _, _ = ols([years[y]["samp"] for y in H], [[1.0, years[y]["dF"], 1.0 if y >= 2016 else 0.0, years[y]["dF"] if y >= 2016 else 0.0] for y in H])
V["ss_step"] = f(bss[2], 0, True)
V["ss_step_t"] = f(bss[2] / sss[2], 1)
V["ss_slope"] = f(100 * bss[3], 1, True)
V["ss_slope_t"] = f(bss[3] / sss[3], 1)
# joint test: step and extra slope from 2016 both zero (F, independent errors)
_, _, res_u, _ = ols([years[y]["samp"] for y in H], [[1.0, years[y]["dF"], 1.0 if y >= 2016 else 0.0, years[y]["dF"] if y >= 2016 else 0.0] for y in H])
_, _, res_r, _ = ols([years[y]["samp"] for y in H], [[1.0, years[y]["dF"]] for y in H])
ssu, ssr = sum(e * e for e in res_u), sum(e * e for e in res_r)
Fj = ((ssr - ssu) / 2) / (ssu / (len(H) - 4))
V["joint_F"] = f(Fj, 2)
# p-value of F(2, n-4) by simulation-free formula: F(2, d) upper tail = (1 + 2F/d)^(-d/2)
dfd = len(H) - 4
def joint_F(yv_):
    _, _, ru, _ = ols([yv_[y] for y in H], [[1.0, years[y]["dF"], 1.0 if y >= 2016 else 0.0, years[y]["dF"] if y >= 2016 else 0.0] for y in H])
    _, _, rr, _ = ols([yv_[y] for y in H], [[1.0, years[y]["dF"]] for y in H])
    a_, b_ = sum(e * e for e in ru), sum(e * e for e in rr)
    return ((b_ - a_) / 2) / (a_ / (len(H) - 4))
for lab, rho_j, seed in (("lo", ac1(resn0), 57), ("hi", ac1(res_r), 58)):
    random.seed(seed)
    cnt = 0
    for i in range(2000):
        e = random.gauss(0, sdn) / math.sqrt(1 - rho_j ** 2)
        ysim = {}
        for y in H:
            e = rho_j * e + random.gauss(0, sdn)
            ysim[y] = bn[0] + bn[1] * years[y]["dF"] + e
        cnt += joint_F(ysim) >= Fj
    V["joint_p_ar_" + lab] = f(100 * cnt / 2000, 1)
    V["joint_rho_" + lab] = f(rho_j, 2)
V["joint_p"] = f(100 * (1 + 2 * Fj / dfd) ** (-dfd / 2), 1)
V["post_a"] = f(bss[0] + bss[2], 0, True)
V["post_b"] = f(100 * (bss[1] + bss[3]), 1)
def r2(X):
    yy = [years[y]["samp"] for y in H]
    _, _, res_, _ = ols(yy, X)
    mu = st.mean(yy)
    return 1 - sum(e * e for e in res_) / sum((v - mu) ** 2 for v in yy)
V["r2_trend"] = f(r2([[1.0, years[y]["dF"], y - 2000.0] for y in H]), 2)
V["r2_step16"] = f(r2([[1.0, years[y]["dF"], 1.0 if y >= 2016 else 0.0] for y in H]), 2)
V["r2_none"] = f(r2([[1.0, years[y]["dF"]] for y in H]), 2)
# 1985-89 run
V["res8589_abs"] = f(abs(st.mean(r(resid[y]) for y in range(1985, 1990))))
# benchmark months left out: the recent years against a 1985-2015 pattern fitted the same way
bB_, _, _, _ = fit(B0, "sampB")
residB = {y: years[y]["sampB"] - (bB_[0] + bB_[1] * years[y]["dF"]) for y in recent}
V["benchB_below"] = str(sum(1 for y in recent if residB[y] < 0))
print("benchmark-months-out residuals", {y: round(v) for y, v in residB.items()})
print("break", kbest, T[kbest], "crit", sups[int(0.95 * len(sups))])

# ---------------------------------------------------------------- 6. month by month: news or noise, and the shift in the average
PANM = lambda m: "2020-03" <= m <= "2022-03"
MM = [m for m in months if "1985-04" <= m and m in third and not PANM(m)]
def nw(y, X, L=6):
    bb, ss, res, _ = ols(y, X)
    n, k = len(y), len(X[0])
    import itertools
    # Newey-West covariance
    XtX = [[sum(X[i][a] * X[i][c] for i in range(n)) for c in range(k)] for a in range(k)]
    A = [row[:] + [1.0 if a == j else 0.0 for j in range(k)] for a, row in enumerate(XtX)]
    for i in range(k):
        p = A[i][i]; A[i] = [v / p for v in A[i]]
        for j in range(k):
            if j != i:
                mm = A[j][i]; A[j] = [a - mm * b for a, b in zip(A[j], A[i])]
    inv = [row[k:] for row in A]
    S = [[sum(res[i] ** 2 * X[i][a] * X[i][c] for i in range(n)) for c in range(k)] for a in range(k)]
    for l in range(1, L + 1):
        w = 1 - l / (L + 1)
        for a in range(k):
            for c in range(k):
                S[a][c] += w * sum(res[i] * res[i - l] * (X[i][a] * X[i - l][c] + X[i - l][a] * X[i][c]) for i in range(l, n))
    cov = [[sum(inv[a][p] * S[p][q] * inv[q][c] for p in range(k) for q in range(k)) for c in range(k)] for a in range(k)]
    return bb, [math.sqrt(cov[a][a]) for a in range(k)]
def prevn(m, n):
    for _ in range(n):
        m = prev(m)
    return m
MS = [m for m in MM if m <= "2015-12"]
MS_all = [m for m in MM]
rv = lambda m: third[m] - first[m]
bm1, sm1 = nw([rv(m) for m in MS_all], [[1.0, first[m]] for m in MS_all])
V["m_first_t"] = f(bm1[1] / sm1[1], 1)
mm12 = {m: st.mean(first[prevn(m, i)] for i in range(1, 13)) for m in MS_all}
bm2, sm2 = nw([rv(m) for m in MS_all], [[1.0, first[m] - mm12[m]] for m in MS_all])
V["m_dev_t"] = f(bm2[1] / sm2[1], 1)
V["m_n"] = f(len(MS_all))
# mean monthly revision by period
def mstats(lo, hi):
    ms = [m for m in MM if lo <= m <= hi]
    v = [rv(m) for m in ms]
    return len(ms), st.mean(v), 100.0 * sum(1 for x in v if x < 0) / len(v)
periods = [("Apr 1985 to Dec 1999", "1985-04", "1999-12", "1985\u201399"), ("2000 to 2015", "2000-01", "2015-12", "2000\u201315"),
           ("2016 to Feb 2020", "2016-01", "2020-02", "2016\u2013Feb 2020"), ("Jan 2023 to Aug 2026", "2023-01", "2026-08", "2023\u2013Aug 2026")]
prow = []
for lab, lo, hi, short in periods:
    n, mu, dn = mstats(lo, hi)
    prow.append([lab, short, n, r(mu, 1), r(dn)])
wcsv("chart_monthly_mean.csv", ["period", "short", "months", "mean_two_revisions_per_month", "percent_revised_down"], prow)
for i, k in enumerate(("p1", "p2", "p3", "p4")):
    V[k + "_mean"] = f(prow[i][3], 1, True)
    V[k + "_down"] = f(prow[i][4])
    V[k + "_n"] = str(prow[i][2])
assert max(m for m in MM) == "2026-08"

# HAC tests on monthly means and the noise side
def hac_mean(ms, L=6):
    bb, ss = nw([rv(m) for m in ms], [[1.0] for m in ms], L)
    return bb[0], bb[0] / ss[0]
P2 = [m for m in MM if "2000-01" <= m <= "2015-12"]
P3 = [m for m in MM if "2016-01" <= m <= "2020-02"]
P4 = [m for m in MM if "2023-01" <= m]
P22 = [m for m in MM if "2022-04" <= m <= "2022-12"]
mu22, t22 = hac_mean(P22, 3)
V["p22_t"] = f(t22, 1)
mu4, t4 = hac_mean(P4)
V["p4_t"] = f(t4, 1)
dd = P2 + P3
bd, sd_ = nw([rv(m) for m in dd], [[1.0, 1.0 if m >= "2016-01" else 0.0] for m in dd])
V["p3_diff_t"] = f(bd[1] / sd_[1], 1)
dd = P2 + P4
bd4, sd4 = nw([rv(m) for m in dd], [[1.0, 1.0 if m >= "2023-01" else 0.0] for m in dd])
V["p4_diff"] = f(bd4[1], 1, True)
V["p4_diff_t"] = f(bd4[1] / sd4[1], 1)
V["p4_diff_abs"] = f(abs(r(prow[3][3], 1) - r(prow[1][3], 1)), 1)
V["p22_mean"] = f(st.mean(rv(m) for m in P22), 1, True)
V["p4_mean_abs"] = f(abs(prow[3][3]), 1)
V["p2_mean_abs"] = f(abs(prow[1][3]), 1)
bn3, sn3 = nw([rv(m) for m in MS_all], [[1.0, third[m]] for m in MS_all])
V["m_third_t"] = f(bn3[1] / sn3[1], 1)
# second-less-first and third-less-second, per month
for lab, ms in (("p2", P2), ("p4", P4)):
    V[lab + "_r2"] = f(st.mean(second[m] - first[m] for m in ms), 1, True)
    V[lab + "_r3"] = f(st.mean(third[m] - second[m] for m in ms), 1, True)
# a month's two revisions against the average two revisions of months t-13..t-2 (all published by the month's first release)
TR = [m for m in MS_all if all(prevn(m, i) in third and not PANM(prevn(m, i)) for i in range(2, 14))]
trail = {m: st.mean(rv(prevn(m, i)) for i in range(2, 14)) for m in TR}
btr, str_ = nw([rv(m) for m in TR], [[1.0, trail[m]] for m in TR])
V["trail_b"] = f(btr[1], 2)
bya, sya = nw([years[y]["samp"] for y in H], [[1.0, years[y]["dF"]] for y in H], 2)
V["h_t_nw"] = f(bya[1] / sya[1], 1)
V["n_specs_all"] = str(len(rob))
assert all(float(row[2].replace("\u2212", "-")) > 0 for row in rob)
V["trail_t"] = f(btr[1] / str_[1], 1)
V["trail_n"] = f(len(TR))
TRA = [m for m in MS_all if all(prevn(m, i) in third for i in range(2, 14))]
trail_a = {m: st.mean(rv(prevn(m, i)) for i in range(2, 14)) for m in TRA}
bta, sta = nw([rv(m) for m in TRA], [[1.0, trail_a[m]] for m in TRA])
V["trail_all_b"] = f(bta[1], 2)
V["trail_all_t"] = f(bta[1] / sta[1], 1)
V["trail_all_n"] = f(len(TRA))
# monthly sd since April 2022
V["p4_sd"] = f(st.stdev(rv(m) for m in P4))
# 2026 so far and April-December 2022 against 2000-15; shift dated from April 2022 instead
P26 = [m for m in MM if m >= "2026-01"]
dd = P2 + P26
b26, s26 = nw([rv(m) for m in dd], [[1.0, 1.0 if m >= "2026-01" else 0.0] for m in dd])
V["p26_diff_t"] = f(b26[1] / s26[1], 1)
V["p26_median"] = f(st.median(rv(m) for m in P26), 1, True)
dd = P2 + P22
b22, s22 = nw([rv(m) for m in dd], [[1.0, 1.0 if m >= "2022-04" else 0.0] for m in dd])
V["p22_diff_t"] = f(b22[1] / s22[1], 1)
PA = [m for m in MM if m >= "2022-04"]
dd = P2 + PA
bA, sA = nw([rv(m) for m in dd], [[1.0, 1.0 if m >= "2022-04" else 0.0] for m in dd])
V["pA_diff_t"] = f(bA[1] / sA[1], 1)
# benchmark months out (November and December), monthly
nb = lambda ms: [m for m in ms if int(m[5:]) not in (11, 12)]
V["nb_p4"] = f(st.mean(rv(m) for m in nb(P4)), 1, True)
V["nb_p2"] = f(st.mean(rv(m) for m in nb(P2)), 1, True)
V["tb_p4"] = f(st.mean(rv(m) for m in P4 if not touched(m)), 1, True)
V["tb_p2"] = f(st.mean(rv(m) for m in P2 if not touched(m)), 1, True)
# trailing 12-month average of the first two revisions at March and August 2026, and March-August 2026
def trail12(end):
    ms = [m for m in MM if m <= end][-12:]
    return st.mean(rv(m) for m in ms)
V["tr_mar26"] = f(trail12("2026-03"), 1, True)
V["tr_aug26"] = f(trail12("2026-08"), 1, True)
V["p_marAug26"] = f(st.mean(rv(m) for m in MM if "2026-03" <= m <= "2026-08"), 1, True)
# shutdown cells: values the bank's table leaves blank, filled here from the vintages
V["jul25_rev"] = f(rv("2025-07"), 0, True)
# net revision seen in each release since 2023: the second estimate of the previous month less its first,
# plus the third estimate of the month before that less its second
rel = []
for m in P4:
    a, b_ = prevn(m, 1), prevn(m, 2)
    if a in second and b_ in third and b_ in second and not PANM(a) and not PANM(b_):
        rel.append((second[a] - first[a]) + (third[b_] - second[b_]))
V["rel_mean"] = f(st.mean(rel), 1, True)
# by calendar year, 2000 to 2026 (2020: January-February; 2021 none; 2022: April-December; 2026: January-August)
cy = []
for y in range(2000, 2027):
    ms = [m for m in MM if m[:4] == str(y)]
    if not ms:
        continue
    lab = str(y) + (" (Jan\u2013Feb)" if y == 2020 else " (Apr\u2013Dec)" if y == 2022 else " (Jan\u2013Aug)" if y == 2026 else "")
    cy.append([y, lab, len(ms), r(st.mean(rv(m) for m in ms), 1), r(100.0 * sum(1 for m in ms if rv(m) < 0) / len(ms))])
wcsv("chart_calendar_years.csv", ["year", "label", "months", "mean_two_revisions_per_month", "percent_revised_down"], cy)
CY = {row[0]: row for row in cy}
p2row = prow[1]
wcsv("chart_lead_calendar.csv", ["label", "short", "months", "mean_two_revisions_per_month", "percent_revised_down"],
     [["2000\u201315 average", "2000\u201315 avg", p2row[2], p2row[3], p2row[4]]] +
     [[row[1], str(row[0]), row[2], row[3], row[4]] for row in cy if row[0] >= 2016 and row[0] != 2020])
for y in (2022, 2023, 2024, 2025, 2026):
    V["cy%d" % y] = f(CY[y][3], 1, True)
    V["cy%d_down" % y] = f(CY[y][4])
    V["cy%d_n" % y] = str(CY[y][2])
assert CY[2025][4] == 100
V["cy2026_abs"] = f(abs(CY[2026][3]), 1)
V["cy2024_abs0"] = f(abs(CY[2024][3]))
V["cy2025_abs0"] = f(abs(CY[2025][3]))
assert r(abs(CY[2024][3])) == 20 and r(abs(CY[2025][3])) == 56 and all(CY[y][3] < 0 for y in (2023, 2024, 2025))
# trailing-average guide out of sample: from 2000, slope fitted on months before each month
oe = on = 0.0
k = 0
for m in [q for q in TR if q >= "2000-01"]:
    past = [q for q in TR if q < prevn(m, 2)]
    bb, _, _, _ = ols([rv(q) for q in past], [[1.0, trail[q]] for q in past]) if k % 12 == 0 else (bb, 0, 0, 0)
    k += 1
    oe += (rv(m) - (bb[0] + bb[1] * trail[m])) ** 2
    on += (rv(m) - st.mean(rv(q) for q in past)) ** 2
V["trail_oos_rmse"] = f(math.sqrt(oe / k), 1)
V["trail_oos_naive"] = f(math.sqrt(on / k), 1)
V["trail_oos_n"] = str(k)

# ---------------------------------------------------------------- 7. the test: September 2026 to August 2027 (twelve months)
def win(y):  # September of y-1 to August of y
    return ["%04d-%02d" % (y - 1, m) for m in range(9, 13)] + ["%04d-%02d" % (y, m) for m in range(1, 9)]
W = {}
for y in range(1967, 2027):
    ms, mp = win(y), win(y - 1)
    if all(m in third for m in ms) and all(m in first for m in mp):
        W[y] = dict(samp=sum(rv(m) for m in ms), dF=sum(first[m] for m in ms) - sum(first[m] for m in mp))
WPAN = (2020, 2021, 2022)  # windows containing March 2020 to March 2022
WB = [y for y in W if 1985 <= y <= 2015]
bw, sew, resw, sdw = ols([W[y]["samp"] for y in WB], [[1.0, W[y]["dF"]] for y in WB])
WR = [y for y in W if y >= 2016 and y not in WPAN]
assert WR == [2016, 2017, 2018, 2019, 2023, 2024, 2025, 2026]
residw = {y: W[y]["samp"] - (bw[0] + bw[1] * W[y]["dF"]) for y in W if y >= 1985 and y not in WPAN}
shW = st.mean(residw[y] for y in WR)
sh23 = st.mean(residw[y] for y in WR if y >= 2023)
V["w_a"] = f(bw[0], 0, True)
V["w_b"] = f(100 * bw[1], 1)
V["w_sd"] = f(sdw)
V["w_n"] = str(len(WB))
V["w_below"] = str(sum(1 for y in WR if residw[y] < 0))
V["w_n_recent"] = str(len(WR))
V["w_shift_abs"] = f(abs(shW))
V["w_shift23_abs"] = f(abs(sh23))
V["w_prev_F"] = f(sum(first[m] for m in win(2026)))
def ncdf(z): return 0.5 * (1 + math.erf(z / math.sqrt(2)))
# line: halfway between the old rule and the rule shifted by the 2016-2026 mean miss, at the realised change in pace
V["w_shift23_n"] = str(len([y for y in WR if y >= 2023]))
assert all(residw[y] < 0 for y in WR if y >= 2023)
V["w_shift23_se"] = f(st.stdev(residw[y] for y in WR if y >= 2023) / 2)
gap = r(abs(sh23)) / 2
V["w_line23"] = f(gap)
V["w_err23"] = f(100 * ncdf(-gap / sdw))
resw0 = [residw[y] for y in WB]
rw = ac1(resw0)
V["w_rho"] = f(rw, 2)
last = residw[2026]
V["w_last"] = f(last, 0, True)
mu_c = rw * last
sd_c = sdw * math.sqrt(1 - rw ** 2)
V["w_err_ar"] = f(100 * ncdf((-gap - mu_c) / sd_c))
mu_s = rw * (last - (-r(abs(sh23))))  # deviation of the last window from the shifted pattern, carried forward
V["w_err_ar_shift"] = f(100 * (1 - ncdf((-gap + r(abs(sh23)) - mu_s) / sd_c)))
V["w_ok_ar"] = f(100 - r(100 * ncdf((-gap - mu_c) / sd_c)))
# the steeper-reaction reading (old intercept, slope fitted to the windows since 2016) falls below the line when pace falls by more than:
bBw = sum((W[y]["samp"] - bw[0]) * W[y]["dF"] for y in WR) / sum(W[y]["dF"] ** 2 for y in WR)
V["w_B_slope"] = f(100 * bBw, 1)
thr = gap / (bBw - bw[1])
V["w_sep_thr"] = f(r(thr, -1))
V["w_line0"] = f(r(bw[0]) - gap, 0, True)
V["w_a_r"] = f(r(bw[0]))
V["w_line0_m"] = f((r(bw[0]) - gap) / 12, 1, True)
V["w_ok23"] = f(100 - r(100 * ncdf(-gap / sdw)))
V["w_line_gap"] = f(abs(shW) / 2)
V["w_pass_old"] = f(100 * ncdf(-(abs(shW) / 2) / sdw))     # chance an old-pattern year falls below the line
V["w_pass_new"] = f(100 * ncdf((abs(shW) / 2) / sdw))       # chance a shifted year falls below the line
# a simple version: revisions at an unchanged pace
V["w_old0"] = f(bw[0], 0, True)
V["w_new0"] = f(bw[0] + shW, 0, True)
V["sep26_first"] = f(first["2026-09"])
V["oct26_first"] = f(first["2026-10"])
V["sep26_rev2"] = f(second["2026-09"] - first["2026-09"], 0, True)
V["sep26_second"] = f(second["2026-09"])
wcsv("table_test_window.csv", ["window_ending_august", "first_estimates_less_year_before", "two_monthly_revisions", "less_1985_2015_pattern"],
     [[y, r(W[y]["dF"]), r(W[y]["samp"]), r(residw[y])] for y in sorted(residw)])

# ---------------------------------------------------------------- 8. out of sample (pace rule against the past average)
def oos(start, first_pred):
    em = en = 0.0
    n = 0
    for y in [q for q in H if q >= first_pred]:
        tr = [q for q in YS if start <= q < y and q not in PAN]
        bb, _, _, _ = fit(tr)
        em += (years[y]["samp"] - (bb[0] + bb[1] * years[y]["dF"])) ** 2
        en += (years[y]["samp"] - st.mean(years[q]["samp"] for q in tr)) ** 2
        n += 1
    return math.sqrt(em / n), math.sqrt(en / n), n
a1, a2, n1 = oos(1985, 1995)
V["oos_n"] = str(n1)
V["oos_rule"] = f(a1)
V["oos_mean"] = f(a2)

# ---------------------------------------------------------------- 9. tables
rt = []
for y in (2016, 2017, 2018, 2019, 2023, 2024, 2025, 2026):
    d = years[y]
    rt.append([y, r(d["samp"]), r(resid[y]), r(d["dF"]), r(d["F"]), r(d["T3"])])
    for k, val in (("s", d["samp"]), ("res", resid[y]), ("dF", d["dF"])):
        V["%s%d" % (k, y)] = f(val, 0, True)
    V["F%d" % y] = f(d["F"])
    V["T%d" % y] = f(d["T3"])
wcsv("table_recent_years.csv", ["year_to_march", "two_monthly_revisions", "less_1985_2015_pattern", "change_in_first_estimate_pace",
                                "first_estimates", "third_estimates"], rt)
V["L2025"] = f(years[2025]["L"])
V["lat2025"] = f(years[2025]["later"], 0, True)
V["tot2025"] = f(years[2025]["L"] - years[2025]["F"], 0, True)
V["latest_vintage"] = "November 2026"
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

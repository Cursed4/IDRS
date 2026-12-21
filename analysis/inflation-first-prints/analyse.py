#!/usr/bin/env python3
"""Analysis for "How far can the first print of US core inflation be trusted?" (inflation-first-prints).

Reads docs/data/inflation-first-prints/raw_alfred_*.csv (written by fetch.py) and writes the derived CSVs next to
them, plus content/analyses/inflation-first-prints/values.json (every number quoted on the page).
Standard library only. Run from the repository root:  python3 analysis/inflation-first-prints/analyse.py

Definitions
  - Vintage: the whole history of the index as ALFRED recorded it on one date (one per BEA release or revision).
  - 12-month rate of month m in vintage v: 100 * (index(m) / index(m-12) - 1), both from vintage v.
  - First print of month m: its 12-month rate in the first vintage that carries month m. Months whose first
    vintage is the first vintage on file (August 2000) are left out: their real first print is older than ALFRED.
  - A year on: the rate in the first vintage dated at least 365 days after the first print's vintage.
  - Latest: the rate in the newest vintage on file (25 November 2026).
  - Annual update: in each calendar year, the vintage dated 1 July to 15 October whose change to the 12-month rates of
    the 24 months before it (the last 24 months both vintages carry) has the largest mean absolute size. Every one so
    found also has the largest mean absolute change of any vintage in its year.
  - Change made by an update: mean over those 24 months of (rate in the update vintage - rate in the vintage before).
"""
import csv, json, math, os, statistics as st
import datetime as dt
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SLUG = "inflation-first-prints"
D = os.path.join(ROOT, "docs", "data", SLUG)
OUT = os.path.join(ROOT, "content", "analyses", SLUG, "values.json")
V = {}
MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
       "November", "December"]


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


def put(k, x, d=2, plus=False):
    V[k] = f(x, d, plus)
    return r(x, d)


def wcsv(name, header, rows):
    with open(os.path.join(D, name), "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        for row in rows:
            w.writerow(["" if x is None else x for x in row])


def ols(y, X):
    n, k = len(y), len(X[0])
    A = [[sum(X[i][a] * X[i][b] for i in range(n)) for b in range(k)] + [1.0 if a == j else 0.0 for j in range(k)]
         for a in range(k)]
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
    return b, se, res, inv


def nw_se(y, X, lags):
    """Newey-West (Bartlett) standard errors for OLS with overlapping observations."""
    b, _, e, inv = ols(y, X)
    n, k = len(y), len(X[0])
    S = [[0.0] * k for _ in range(k)]
    for l in range(lags + 1):
        w = 1.0 if l == 0 else 1 - l / (lags + 1)
        for t in range(l, n):
            for a in range(k):
                for c in range(k):
                    v = e[t] * e[t - l] * X[t][a] * X[t - l][c]
                    if l > 0:
                        v += e[t] * e[t - l] * X[t - l][a] * X[t][c]
                    S[a][c] += w * v
    Vb = [[sum(inv[a][p] * S[p][q] * inv[q][c] for p in range(k) for q in range(k)) for c in range(k)] for a in range(k)]
    return b, [math.sqrt(Vb[a][a]) for a in range(k)]


def ym(m, k):
    y, mo = int(m[:4]), int(m[5:7])
    n = y * 12 + mo - 1 + k
    return "%04d-%02d" % (n // 12, n % 12 + 1)


def mname(m, year=True):
    return MON[int(m[5:7]) - 1] + (" " + m[:4] if year else "")


def load(code):
    rows = list(csv.reader(open(os.path.join(D, "raw_alfred_%s.csv" % code))))
    vs = rows[0][1:]
    lev = {v: {} for v in vs}
    for row in rows[1:]:
        for j, v in enumerate(vs, 1):
            if row[j]:
                lev[v][row[0]] = float(row[j])
    dates = [x["vintage_date"] for x in csv.DictReader(open(os.path.join(D, "raw_vintage_dates_%s.csv" % code)))]
    assert [v.split("_")[1] for v in vs] == [d.replace("-", "") for d in dates], code
    return vs, lev


def vdate(v):
    s = v.split("_")[1]
    return dt.date(int(s[:4]), int(s[4:6]), int(s[6:]))


class Series:
    def __init__(self, code):
        self.code = code
        self.vs, self.lev = load(code)
        self.latest = self.vs[-1]
        self.months = sorted(set(m for v in self.vs for m in self.lev[v]))
        self.first = {}
        for m in self.months:
            for v in self.vs:
                if m in self.lev[v] and ym(m, -12) in self.lev[v]:
                    self.first[m] = v
                    break
        # months whose first vintage is the first on file have an older (unrecorded) first print
        self.fp = [m for m in self.months if m in self.first and self.first[m] != self.vs[0]]
        self.updates = self.find_updates()

    def yoy(self, v, m):
        a, b = self.lev[v].get(m), self.lev[v].get(ym(m, -12))
        return None if a is None or b is None else 100 * (a / b - 1)

    def change(self, i, window=24):
        """mean and list of changes to the 12-month rates of the last `window` months of vintage i-1, made by vintage i"""
        a, b = self.vs[i - 1], self.vs[i]
        last = max(self.lev[a])
        d = []
        for k in range(window):
            m = ym(last, -k)
            x, y = self.yoy(a, m), self.yoy(b, m)
            if x is not None and y is not None:
                d.append(y - x)
        return d

    def find_updates(self):
        out = {}
        best_any = {}
        for i in range(1, len(self.vs)):
            d = self.change(i)
            if not d:
                continue
            v = self.vs[i]
            y = vdate(v).year
            ma = st.mean(abs(x) for x in d)
            if y not in best_any or ma > best_any[y][1]:
                best_any[y] = (i, ma)
            dd = vdate(v)
            if dt.date(y, 7, 1) <= dd <= dt.date(y, 10, 15):
                if y not in out or ma > out[y][1]:
                    out[y] = (i, ma)
        return out, best_any

    def ayear(self, m):
        v1 = self.first[m]
        for v in self.vs:
            if (vdate(v) - vdate(v1)).days >= 365:
                return v
        return None


core = Series("PCEPILFE")
head = Series("PCEPI")
assert [v.split("_")[1] for v in core.vs] == [v.split("_")[1] for v in head.vs]
V["n_vintages"] = f(len(core.vs))
V["first_vintage"] = "%d %s %d" % (vdate(core.vs[1]).day, MON[vdate(core.vs[1]).month - 1], vdate(core.vs[1]).year)
V["latest_vintage"] = "%d %s %d" % (vdate(core.latest).day, MON[vdate(core.latest).month - 1], vdate(core.latest).year)
assert core.latest == "PCEPILFE_20261125"
V["latest_month"] = mname(max(core.lev[core.latest]))
V["first_month"] = mname(core.fp[0])
V["n_months"] = f(len(core.fp))

# ---------------------------------------------------------------- 1. annual updates
ups, best_any = core.updates
UPD = {}
for y in sorted(ups):
    i, ma = ups[y]
    if ma < 0.03:       # 2000 and 2003: no update of this kind found (see below)
        continue
    assert best_any[y][0] == i, (y, best_any[y])
    UPD[y] = i
years_up = sorted(UPD)
assert years_up == [2001, 2002] + list(range(2004, 2027)), years_up
V["n_updates_hist"] = str(len([y for y in years_up if y <= 2025]))
# 2003: BEA's comprehensive revision came in December; its largest vintage change that year was small
i03, ma03 = best_any[2003]
V["v2003"] = "%d %s 2003" % (vdate(core.vs[i03]).day, MON[vdate(core.vs[i03]).month - 1])
put("ma2003", ma03, 3)
assert ma03 < 0.03

rows_up = []
U = {}
for y in years_up:
    i = UPD[y]
    res = {}
    for code, s in (("core", core), ("head", head)):
        for w in (12, 24, 36):
            d = s.change(i, w)
            assert len(d) == w, (y, code, w, len(d))
            res[(code, w)] = (st.mean(d), sum(x > 0 for x in d), len(d))
    U[y] = res
    v = core.vs[i]
    prevv = core.vs[i - 1]
    last = max(core.lev[prevv])
    rows_up.append([y, vdate(v).isoformat(), mname(ym(last, -23)) + " – " + mname(last),
                    r(res[("core", 24)][0], 3), res[("core", 24)][1],
                    r(res[("core", 12)][0], 3), r(res[("core", 36)][0], 3),
                    r(res[("head", 24)][0], 3), res[("head", 24)][1]])
wcsv("table_annual_updates.csv",
     ["year", "update_vintage", "months_compared", "core_mean_change_24m_pp", "core_months_raised_of_24",
      "core_mean_change_12m_pp", "core_mean_change_36m_pp", "headline_mean_change_24m_pp", "headline_months_raised_of_24"],
     rows_up)
# lead chart: one bar per update, core, 24 months, two decimals
wcsv("chart_updates.csv", ["year", "short", "core_mean_change_pp"],
     [[str(y), "'" + str(y)[2:], r(U[y][("core", 24)][0], 2)] for y in years_up])
hist = [y for y in years_up if y <= 2025]
c24 = {y: U[y][("core", 24)][0] for y in years_up}
assert all(c24[y] > 0 for y in hist) and c24[2026] < 0
V["n_up_pos"] = str(sum(c24[y] > 0 for y in hist))
for w in (12, 36):
    V["n_pos_w%d" % w] = str(sum(U[y][("core", w)][0] > 0 for y in hist))
V["neg_w12_years"] = " and ".join(str(y) for y in hist if U[y][("core", 12)][0] <= 0)
V["neg_w36_years"] = " and ".join(str(y) for y in hist if U[y][("core", 36)][0] <= 0)
V["n_pos_head"] = str(sum(U[y][("head", 24)][0] > 0 for y in hist))
put("u2026", c24[2026], 2, True)
put("u2026_abs", -c24[2026], 2)
put("u2026_3", c24[2026], 3, True)
put("u2026_w12", U[2026][("core", 12)][0], 2, True)
put("u2026_w36", U[2026][("core", 36)][0], 2, True)
put("u2026_head", U[2026][("head", 24)][0], 2, True)
V["u2026_raised"] = str(U[2026][("core", 24)][1])
V["u2026_lowered"] = str(24 - U[2026][("core", 24)][1] - sum(1 for x in core.change(UPD[2026]) if x == 0))
hv = sorted(r(c24[y], 2) for y in hist)
put("u_med", st.median(hv), 2, True)
put("u_min", hv[0], 2, True)
put("u_max", hv[-1], 2, True)
V["u_min_years"] = " and ".join(str(y) for y in hist if r(c24[y], 2) == hv[0])
V["u_max_year"] = [str(y) for y in hist if r(c24[y], 2) == hv[-1]][0]
put("u_mean_hist", st.mean(r(c24[y], 2) for y in hist), 2, True)
V["n_months_raised_hist"] = f(sum(U[y][("core", 24)][1] for y in hist))
V["n_months_hist"] = f(24 * len(hist))
put("pct_months_raised_hist", 100 * sum(U[y][("core", 24)][1] for y in hist) / (24 * len(hist)), 0)
V["head_neg_years"] = ", ".join(str(y) for y in hist if U[y][("head", 24)][0] <= 0) or "none"
for y in years_up:
    V["u%d" % y] = f(c24[y], 2, True)
    V["uh%d" % y] = f(U[y][("head", 24)][0], 2, True)
V["upd2026_date"] = "30 September 2026"
assert vdate(core.vs[UPD[2026]]) == dt.date(2026, 9, 30)
put("uh2026", U[2026][("head", 24)][0], 2, True)

# ---------------------------------------------------------------- 2. the 2026 update month by month
i26 = UPD[2026]
a26, b26 = core.vs[i26 - 1], core.vs[i26]
last26 = max(core.lev[a26])
assert last26 == "2026-07"
rows = []
for k in range(23, -1, -1):
    m = ym(last26, -k)
    x, y = r(core.yoy(a26, m), 2), r(core.yoy(b26, m), 2)
    rows.append([m, MON[int(m[5:]) - 1][:3] + " " + m[2:4], x, y, r(y - x, 2)])
wcsv("chart_update_2026.csv", ["month", "short", "before_update_pct", "after_update_pct", "change_pp"], rows)
ch26 = {row[0]: row[4] for row in rows}
mn = min(ch26.values())
V["u26_min_month"] = mname([m for m in ch26 if ch26[m] == mn][0])
put("u26_min", mn, 2, True)
put("u26_min_abs", -mn, 2)
for m in ("2025-12", "2026-03", "2026-06", "2026-07"):
    row = [x for x in rows if x[0] == m][0]
    k = m.replace("-", "")
    V["b" + k] = f(row[2], 2)
    V["a" + k] = f(row[3], 2)
    V["c" + k] = f(row[4], 2, True)
h1 = [ch26[m] for m in ch26 if m >= "2026-01"]
put("u26_2026avg", st.mean(h1), 2, True)
put("u26_2026avg_abs", -st.mean(h1), 2)
earlier = [ch26[m] for m in ch26 if m < "2026-01"]
put("u26_pre2026avg", st.mean(earlier), 2, True)
V["n26_2026"] = str(len(h1))
V["n26_pre"] = str(len(earlier))
assert r(st.mean(h1), 2) == r(sum(h1) / len(h1), 2)

# by age within the window: the newest 7 months against the 17 before, in every update
age = []
for y in years_up:
    d = core.change(UPD[y])          # d[0] is the newest month
    age.append([y, r(st.mean(d[:7]), 3), r(st.mean(d[7:]), 3)])
wcsv("table_update_by_age.csv", ["year", "newest_7_months_mean_change_pp", "17_months_before_mean_change_pp"], age)
put("age_new_med", st.median(a[1] for a in age if a[0] <= 2025), 2, True)
put("age_old_med", st.median(a[2] for a in age if a[0] <= 2025), 2, True)
V["age_new_min"] = f(min(a[1] for a in age if a[0] <= 2025), 2, True)
V["age_new_neg"] = ", ".join(str(a[0]) for a in age if a[0] <= 2025 and a[1] < 0) or "none"
V["age_old_neg"] = ", ".join(str(a[0]) for a in age if a[0] <= 2025 and a[2] < 0) or "none"
put("age_new26", age[-1][1], 2, True)
put("age_old26", age[-1][2], 2, True)

# the table on the page: count row, median row, then 2021-2026
def cell(y, k):
    return f(U[y][k][0], 2, True)
tl = []
cnt = lambda k: "%d of %d" % (sum(U[y][k][0] > 0 for y in hist), len(hist))
tl.append("| Updates that raised, 2001–25 | %s | %s | %s | %s |" % (cnt(("core", 24)), cnt(("core", 12)), cnt(("core", 36)), cnt(("head", 24))))
med = lambda k: f(st.median(r(U[y][k][0], 2) for y in hist), 2, True)
tl.append("| Median, 2001–25 | %s | %s | %s | %s |" % (med(("core", 24)), med(("core", 12)), med(("core", 36)), med(("head", 24))))
for y in range(2021, 2027):
    tl.append("| %s%d%s | %s | %s | %s | %s |" % ("**" if y == 2026 else "", y, "**" if y == 2026 else "",
              cell(y, ("core", 24)), cell(y, ("core", 12)), cell(y, ("core", 36)), cell(y, ("head", 24))))
V["table_updates"] = "\n".join(tl)
assert med(("core", 24)) == V["u_med"]
assert r(r(-st.mean(h1), 2) / -r(min(a[1] for a in age if a[0] <= 2025), 2), 1) > 3

# ---------------------------------------------------------------- 3. every first print: a year on and latest
rows = []
rec = {}
for m in core.fp:
    v1 = core.first[m]
    p1 = core.yoy(v1, m)
    va = core.ayear(m)
    pa = core.yoy(va, m) if va else None
    pl = core.yoy(core.latest, m)
    # how much of the year-on revision came at annual-update vintages
    i1 = core.vs.index(v1)
    ia = core.vs.index(va) if va else None
    at_upd = None
    if va:
        at_upd = 0.0
        for i in range(i1 + 1, ia + 1):
            if i in UPD.values():
                at_upd += core.yoy(core.vs[i], m) - core.yoy(core.vs[i - 1], m)
    h1_ = head.yoy(head.first[m], m) if m in head.first else None
    hy = head.yoy(head.ayear(m), m) if (m in head.first and head.ayear(m)) else None
    rec[m] = dict(v1=v1, p1=p1, pa=pa, pl=pl, at_upd=at_upd, h1=h1_, hy=hy)
    rows.append([m, vdate(v1).isoformat(), r(p1, 3), None if pa is None else r(pa, 3), r(pl, 3),
                 None if pa is None else r(pa - p1, 3), None if at_upd is None else r(at_upd, 3)])
wcsv("monthly_first_prints.csv", ["month", "first_print_vintage", "first_print_pct", "a_year_on_pct", "latest_nov2026_pct",
                                  "revision_a_year_on_pp", "of_which_at_annual_updates_pp"], rows)
yr = [m for m in core.fp if rec[m]["pa"] is not None]
V["yr_first"] = mname(yr[0])
V["yr_last"] = mname(yr[-1])
V["n_yr"] = f(len(yr))
revs = [rec[m]["pa"] - rec[m]["p1"] for m in yr]
put("yr_mean", st.mean(revs), 2, True)
put("yr_pct_up", 100 * sum(x > 0 for x in revs) / len(revs), 0)
V["yr_n_up"] = f(sum(x > 0 for x in revs))
V["yr_n_down"] = f(sum(x < 0 for x in revs))
put("yr_mean_abs", st.mean(abs(x) for x in revs), 2)
at = [rec[m]["at_upd"] for m in yr]
put("yr_at_upd", st.mean(at), 2, True)
put("yr_other", st.mean(revs) - st.mean(at), 2, True)
put("yr_share_upd", 100 * st.mean(at) / st.mean(revs), 0)
hrev = [rec[m]["hy"] - rec[m]["h1"] for m in yr if rec[m]["hy"] is not None]
put("yr_head_mean", st.mean(hrev), 2, True)
put("yr_head_pct_up", 100 * sum(x > 0 for x in hrev) / len(hrev), 0)

# by period
PER = [("2000-09", "2007-12", "2000–07"), ("2008-01", "2012-12", "2008–12"), ("2013-01", "2019-12", "2013–19"),
       ("2020-01", "2020-12", "2020"), ("2021-01", "2023-12", "2021–23"), ("2024-01", "2025-12", "2024–25")]
prow = []
for lo, hi, lab in PER:
    ms = [m for m in yr if lo <= m <= hi]
    d = [rec[m]["pa"] - rec[m]["p1"] for m in ms]
    lvl = st.mean(rec[m]["p1"] for m in ms)
    prow.append([lab, mname(ms[0]) + " – " + mname(ms[-1]), len(ms), r(lvl, 2), r(st.mean(d), 2),
                 r(100 * sum(x > 0 for x in d) / len(d), 0)])
    k = lab.replace("–", "_")
    V["p%s_mean" % k] = f(st.mean(d), 2, True)
    V["p%s_up" % k] = f(100 * sum(x > 0 for x in d) / len(d), 0)
    V["p%s_lvl" % k] = f(lvl, 2)
    V["p%s_n" % k] = str(len(ms))
wcsv("chart_periods.csv", ["label", "short", "average_revision_a_year_on_pp"],
     [["%s (first print %s%%)" % (row[0], f(row[3], 2)), row[0], row[4]] for row in prow])
wcsv("table_periods.csv", ["period", "first_print_months", "months", "average_first_print_pct", "average_revision_a_year_on_pp",
                           "percent_revised_up"], prow)
assert all(row[4] > 0 for row in prow if row[0] != "2020")
V["n_periods_pos"] = str(sum(row[4] > 0 for row in prow))

# ---------------------------------------------------------------- 4. rival: revisions follow the direction of inflation
# Real-time regressor: change in the 12-month rate over the 12 months before, both from the first-print vintage.
ys, X = [], []
for m in yr:
    v1 = rec[m]["v1"]
    prior = core.yoy(v1, ym(m, -12))
    ys.append(rec[m]["pa"] - rec[m]["p1"])
    X.append([1.0, rec[m]["p1"] - prior])
b, se_nw = nw_se(ys, X, 12)
put("dir_b", b[1], 3, True)
put("dir_t", b[1] / se_nw[1], 1, True)
put("dir_a", b[0], 2, True)
# Decembers only (no overlap)
dec = [j for j, m in enumerate(yr) if m.endswith("-12")]
bd, sed, _, _ = ols([ys[j] for j in dec], [X[j] for j in dec])
put("dec_b", bd[1], 3, True)
put("dec_t", bd[1] / sed[1], 1, True)
V["dec_n"] = str(len(dec))
# months when inflation was falling in real time: still revised up?
fall = [ys[j] for j in range(len(ys)) if X[j][1] < 0]
rise = [ys[j] for j in range(len(ys)) if X[j][1] > 0]
put("fall_mean", st.mean(fall), 2, True)
put("rise_mean", st.mean(rise), 2, True)
put("fall_up", 100 * sum(x > 0 for x in fall) / len(fall), 0)
V["fall_n"] = f(len(fall))
V["rise_n"] = f(len(rise))
# 2026: inflation was rising in real time before the update
rt26 = [rec[m]["p1"] - core.yoy(rec[m]["v1"], ym(m, -12)) for m in core.fp if "2026-01" <= m <= "2026-07"]
put("rise26", st.mean(rt26), 2, True)
pred26 = b[0] + b[1] * st.mean(rt26)
put("pred26", pred26, 2, True)
# the same for each update: does the size of an update follow the change in inflation over its window?
uy, ux = [], []
for y in hist:
    i = UPD[y]
    a = core.vs[i - 1]
    last = max(core.lev[a])
    ux.append([1.0, core.yoy(a, last) - core.yoy(a, ym(last, -24))])
    uy.append(c24[y])
bu, seu, _, _ = ols(uy, ux)
put("upd_b", bu[1], 3, True)
put("upd_t", bu[1] / seu[1], 1, True)
a = core.vs[UPD[2026] - 1]
last = max(core.lev[a])
put("upd_x26", core.yoy(a, last) - core.yoy(a, ym(last, -24)), 2, True)
put("upd_pred26", bu[0] + bu[1] * (core.yoy(a, last) - core.yoy(a, ym(last, -24))), 2, True)

# ---------------------------------------------------------------- 5. first prints against latest, lead-up to 2026
rows = []
for m in core.fp:
    if m >= "2019-01":
        rows.append([m, r(rec[m]["p1"], 2), r(rec[m]["pl"], 2)])
wcsv("chart_first_latest.csv", ["month", "first_print_pct", "latest_nov2026_pct"], rows)
dd = {row[0]: row for row in rows}
for m in ("2022-09", "2026-07", "2026-10"):
    k = m.replace("-", "")
    V["f" + k] = f(dd[m][1], 2)
    V["l" + k] = f(dd[m][2], 2)
    V["d" + k] = f(dd[m][2] - dd[m][1], 2, True)
gap2123 = [dd[m][2] - dd[m][1] for m in dd if "2021-01" <= m <= "2023-12"]
put("gap2123", st.mean(gap2123), 2, True)
put("gap2123_abs", st.mean(gap2123), 2)
gap26 = [dd[m][2] - dd[m][1] for m in dd if "2026-01" <= m <= "2026-07"]
put("gap26", st.mean(gap26), 2, True)
put("gap26_abs", -st.mean(gap26), 2)
mx = max(dd[m][1] for m in dd if m >= "2026-01")
V["max26_first"] = f(mx, 2)
V["max26_first_month"] = mname([m for m in dd if m >= "2026-01" and dd[m][1] == mx][0])
V["max26_first_latest"] = f([dd[m][2] for m in dd if m >= "2026-01" and dd[m][1] == mx][0], 2)
# months after the update: first prints and their revisions so far
post = [m for m in core.fp if core.vs.index(core.first[m]) >= UPD[2026]]
V["post_first"] = mname(post[0])
V["post_last"] = mname(post[-1])
for m in post:
    k = m.replace("-", "")
    V["pf" + k] = f(rec[m]["p1"], 2)
    V["pl" + k] = f(rec[m]["pl"], 2)

# ---------------------------------------------------------------- 6. the forward test
# Statistic: the change the 2027 annual update makes to core PCE's 12-month rates over the 24 months before it.
V["test_pass"] = "+0.05"
V["test_fail"] = "0.00"
assert r(st.median(hv), 2) >= 0.05
V["n_hist_above_pass"] = str(sum(1 for y in hist if r(c24[y], 2) >= 0.05))
V["n_hist_below_pass"] = str(sum(1 for y in hist if r(c24[y], 2) < 0.05))
V["years_below_pass"] = ", ".join(str(y) for y in hist if r(c24[y], 2) < 0.05)

json.dump(dict(sorted(V.items())), open(OUT, "w"), indent=1, ensure_ascii=False)
for k in sorted(V):
    print(k, V[k])

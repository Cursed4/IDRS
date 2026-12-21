#!/usr/bin/env python3
"""Analysis for "Does the first print of US core inflation run low?" (inflation-first-prints).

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
  - Annual revision: a vintage whose mean absolute change to the 12-month rates of the previous vintage's last 24 months is at least 0.03 points (exactly one a year, 2001-2026; see find_updates).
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
        vs, self.lev = load(code)
        # a vintage that holds only a few recent months cannot give 12-month rates for comparison: ALFRED's
        # 23 December 2003 vintage holds April-November 2003 only. Such vintages are left out (assert: just that one).
        self.short = [v for v in vs if len(self.lev[v]) < 60]
        assert [v.split("_")[1] for v in self.short] == ["20031223"], self.short
        self.vs = [v for v in vs if v not in self.short]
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
        """vintages whose mean absolute change to the last 24 months' 12-month rates is at least 0.03 points.
        Keyed by the year of the revision: a January vintage (5 January 2004) carries the December revision."""
        out, other = {}, []
        for i in range(1, len(self.vs)):
            d = self.change(i)
            if not d:
                continue
            ma = st.mean(abs(x) for x in d)
            dd = vdate(self.vs[i])
            y = dd.year - 1 if dd.month == 1 else dd.year
            if ma >= 0.03:
                assert y not in out, (y, self.vs[i])
                out[y] = (i, ma)
            else:
                other.append(ma)
        return out, max(other)

    def ayear(self, m):
        v1 = self.first[m]
        for v in self.vs:
            if (vdate(v) - vdate(v1)).days >= 365:
                return v
        return None


core = Series("PCEPILFE")
head = Series("PCEPI")
assert [v.split("_")[1] for v in core.vs] == [v.split("_")[1] for v in head.vs]
V["n_vintages"] = f(len(core.vs) + len(core.short))
assert V["n_vintages"] == "318"
V["n_used"] = f(len(core.vs))
V["first_vintage"] = "%d %s %d" % (vdate(core.vs[1]).day, MON[vdate(core.vs[1]).month - 1], vdate(core.vs[1]).year)
V["latest_vintage"] = "%d %s %d" % (vdate(core.latest).day, MON[vdate(core.latest).month - 1], vdate(core.latest).year)
assert core.latest == "PCEPILFE_20261125"
V["latest_month"] = mname(max(core.lev[core.latest]))
V["first_month"] = mname(core.fp[0])
V["n_months"] = f(len(core.fp))

# ---------------------------------------------------------------- 1. annual updates
ups, max_other = core.updates
UPD = {y: ups[y][0] for y in ups}
years_up = sorted(UPD)
assert years_up == list(range(2001, 2027)), years_up
V["n_updates_hist"] = str(len([y for y in years_up if y <= 2025]))
put("max_other", max_other, 3)
put("min_upd_ma", min(ups[y][1] for y in ups), 3)
# 2003: the revision published in December 2003; ALFRED's December vintage is truncated, so it is measured
# between the full vintages of 26 November 2003 and 5 January 2004
assert vdate(core.vs[UPD[2003]]) == dt.date(2004, 1, 5) and vdate(core.vs[UPD[2003] - 1]) == dt.date(2003, 11, 26)
V["short_vintage"] = "23 December 2003"
# how far back did each revision reach? first month whose 12-month rate moved by 0.005 or more
def reach(s_, i):
    a, b = s_.vs[i - 1], s_.vs[i]
    for m in sorted(s_.lev[a]):
        x, y = s_.yoy(a, m), s_.yoy(b, m)
        if x is not None and y is not None and abs(y - x) >= 0.005:
            return m
V["reach2003"] = mname(reach(core, UPD[2003]))
V["reach2026"] = mname(reach(core, UPD[2026]))
V["reach_list"] = "; ".join("%d %s" % (y, reach(core, UPD[y])) for y in years_up)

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
assert [y for y in hist if c24[y] <= 0] == [2003] and c24[2026] < 0 and c24[2026] == min(c24.values())
put("u2003", c24[2003], 2, True)
put("u2003_3", c24[2003], 3, True)
put("u2003_w12", U[2003][("core", 12)][0], 2, True)
put("u2003_w36", U[2003][("core", 36)][0], 2, True)
V["u2003_raised"] = str(U[2003][("core", 24)][1])
V["n_hist"] = str(len(hist))
# sign test: chance of at least this many positive revisions out of 25 if up and down were equally likely
k_pos = sum(c24[y] > 0 for y in hist)
p_sign = sum(math.comb(len(hist), k) for k in range(k_pos, len(hist) + 1)) / 2 ** len(hist)
V["p_sign"] = "1 in %s" % f(r(1 / p_sign, -5))
V["n_up_pos"] = str(sum(c24[y] > 0 for y in hist))
for w in (12, 36):
    V["n_pos_w%d" % w] = str(sum(U[y][("core", w)][0] > 0 for y in hist))
def andj(xs):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]
V["neg_w12_years"] = andj(y for y in hist if U[y][("core", 12)][0] <= 0)
V["neg_w36_years"] = andj(y for y in hist if U[y][("core", 36)][0] <= 0)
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
put("u_med", st.median(c24[y] for y in hist), 2, True)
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
put("age_new_med", st.median(core.change(UPD[y])[:7] and st.mean(core.change(UPD[y])[:7]) for y in hist), 2, True)
put("age_old_med", st.median(st.mean(core.change(UPD[y])[7:]) for y in hist), 2, True)
V["age_new_min"] = f(min(a[1] for a in age if a[0] <= 2025), 2, True)
V["n_age_new_neg"] = str(sum(1 for a in age if a[0] <= 2025 and a[1] < 0))
V["n_age_old_neg"] = str(sum(1 for a in age if a[0] <= 2025 and a[2] < 0))
V["age_new_neg"] = ", ".join(str(a[0]) for a in age if a[0] <= 2025 and a[1] < 0) or "none"
V["age_old_neg"] = ", ".join(str(a[0]) for a in age if a[0] <= 2025 and a[2] < 0) or "none"
put("age_new26", age[-1][1], 2, True)
put("age_old26", age[-1][2], 2, True)
put("age_old26_abs", -age[-1][2], 2)

# the table on the page: count row, median row, then 2021-2026
def cell(y, k):
    return f(U[y][k][0], 2, True)
tl = []
cnt = lambda k: "%d of %d" % (sum(U[y][k][0] > 0 for y in hist), len(hist))
tl.append("| Revisions that raised, 2001–25 | %s | %s | %s | %s |" % (cnt(("core", 24)), cnt(("core", 12)), cnt(("core", 36)), cnt(("head", 24))))
med = lambda k: f(st.median(U[y][k][0] for y in hist), 2, True)
tl.append("| Median, 2001–25 | %s | %s | %s | %s |" % (med(("core", 24)), med(("core", 12)), med(("core", 36)), med(("head", 24))))
for y in range(2021, 2027):
    tl.append("| %s%d%s | %s | %s | %s | %s |" % ("**" if y == 2026 else "", y, "**" if y == 2026 else "",
              cell(y, ("core", 24)), cell(y, ("core", 12)), cell(y, ("core", 36)), cell(y, ("head", 24))))
V["table_updates"] = "\n".join(tl)
assert med(("core", 24)) == V["u_med"]
put("ratio_2003", r(st.mean(h1), 2) / r(age[[a[0] for a in age].index(2003)][1], 2), 1)
put("age2003_new", age[[a[0] for a in age].index(2003)][1], 2, True)

# rival: the 2025 shutdown. Monthly changes revised by the 2026 update, and the 12-month rates of January-July 2026
# recomputed with the new vintage but September-November 2025 monthly changes kept as before the update.
def mom(v, m):
    a, b = core.lev[v].get(m), core.lev[v].get(ym(m, -1))
    return 100 * (a / b - 1)
mrows = []
for k in range(23, -1, -1):
    m = ym(last26, -k)
    x, y = mom(a26, m), mom(b26, m)
    mrows.append([m, r(x, 3), r(y, 3), r(y - x, 3)])
wcsv("table_update_2026_monthly.csv", ["month", "monthly_change_before_pct", "monthly_change_after_pct", "revision_pp"], mrows)
SH = ("2025-09", "2025-10", "2025-11")
def yoy_cf(m):
    """12-month rate of m in the 30 September vintage with the shutdown months' monthly changes as on 26 August"""
    g = 1.0
    for k in range(12):
        mm = ym(m, -k)
        v = a26 if mm in SH else b26
        g *= 1 + mom(v, mm) / 100
    return 100 * (g - 1)
cf = [yoy_cf(m) - core.yoy(a26, m) for m in core.lev[a26] if "2026-01" <= m <= "2026-07"]
for m in [m for m in core.lev[a26] if "2026-01" <= m <= "2026-07"]:
    assert abs(core.yoy(b26, m) - 100 * (math.prod(1 + mom(b26, ym(m, -k)) / 100 for k in range(12)) - 1)) < 1e-9
put("sh_cut_without", st.mean(cf), 2, True)
put("sh_share", 100 * (1 - r(st.mean(cf), 2) / r(st.mean(h1), 2)), 0)   # from the displayed figures
put("sh_sep", [x[3] for x in mrows if x[0] == "2025-09"][0], 2, True)
put("sh_oct_abs", -[x[3] for x in mrows if x[0] == "2025-10"][0], 2)
put("sh_nov_abs", -[x[3] for x in mrows if x[0] == "2025-11"][0], 2)
put("sh_cut_without_abs", -st.mean(cf), 2)
put("sh_oct", [x[3] for x in mrows if x[0] == "2025-10"][0], 2, True)
put("sh_nov", [x[3] for x in mrows if x[0] == "2025-11"][0], 2, True)
n26neg = [x for x in mrows if x[0] >= "2026-01" and x[3] < 0]
V["n26_mom_neg"] = str(len(n26neg))
SH2 = ("2025-10", "2025-11")
def yoy_cf2(m):
    g = 1.0
    for k in range(12):
        mm = ym(m, -k)
        g *= 1 + mom(a26 if mm in SH2 else b26, mm) / 100
    return 100 * (g - 1)
put("sh2_cut_abs", -st.mean(yoy_cf2(m) - core.yoy(a26, m) for m in core.lev[a26] if "2026-01" <= m <= "2026-07"), 2)
assert len(n26neg) == 6   # "six of 2026's seven" in the strip
put("jul26_mom_b", [x[1] for x in mrows if x[0] == "2026-07"][0], 2)
put("jul26_mom_a", [x[2] for x in mrows if x[0] == "2026-07"][0], 2)
assert core.fp.index("2025-09") and vdate(core.first["2025-09"]) == dt.date(2025, 12, 5)
V["sep25_first"] = "5 December 2025"
V["oct25_first"] = "%d %s %d" % (vdate(core.first["2025-10"]).day, MON[vdate(core.first["2025-10"]).month - 1], vdate(core.first["2025-10"]).year)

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
PER = [("2000-07", "2007-12", "2000–07"), ("2008-01", "2012-12", "2008–12"), ("2013-01", "2019-12", "2013–19"),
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
     [["%s|first print %s%%" % (row[0], f(row[3], 2)), row[0], row[4]] for row in prow])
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
j26 = [m for m in core.fp if "2026-01" <= m <= "2026-07"]
put("br_monthly", st.mean(core.yoy(a26, m) - rec[m]["p1"] for m in j26), 2, True)
put("br_after", st.mean(core.yoy(core.latest, m) - core.yoy(b26, m) for m in j26), 2, True)
assert r(st.mean(core.yoy(core.latest, m) - rec[m]["p1"] for m in j26), 2) == r(r(st.mean(core.yoy(a26, m) - rec[m]["p1"] for m in j26), 2) + r(st.mean(h1), 2) + r(st.mean(core.yoy(core.latest, m) - core.yoy(b26, m) for m in j26), 2), 2)
put("now26_abs", -st.mean(core.yoy(core.latest, m) - rec[m]["p1"] for m in core.fp if "2026-01" <= m <= "2026-07"), 2)
put("now26", st.mean(core.yoy(core.latest, m) - rec[m]["p1"] for m in core.fp if "2026-01" <= m <= "2026-07"), 2, True)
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
    if "2019-01" <= m <= "2026-07":
        rows.append([m, r(rec[m]["p1"], 2), r(rec[m]["pl"], 2)])
wcsv("chart_first_latest.csv", ["month", "first_print_pct", "latest_nov2026_pct"], rows)
dd = {row[0]: row for row in rows}
for m in ("2022-09", "2026-07"):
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

# another measure: mean revision to annualised monthly rates over the same 24 months
def mom_s(s_, v, m):
    a, b = s_.lev[v].get(m), s_.lev[v].get(ym(m, -1))
    return None if a is None or b is None else 100 * ((a / b) ** 12 - 1)
mm_ch = {}
for y in years_up:
    i = UPD[y]
    a_, b_ = core.vs[i - 1], core.vs[i]
    last = max(core.lev[a_])
    d = [mom_s(core, b_, ym(last, -k)) - mom_s(core, a_, ym(last, -k)) for k in range(24)]
    mm_ch[y] = st.mean(d)
V["mm_pos"] = str(sum(mm_ch[y] > 0 for y in hist))
put("mm_med", st.median(mm_ch[y] for y in hist), 2, True)
put("mm2026", mm_ch[2026], 2, True)

# monthly changes (not 12-month rates): share raised inside the 2001-2025 windows, and a year on
up_m = tot_m = 0
for y in hist:
    i = UPD[y]
    a_, b_ = core.vs[i - 1], core.vs[i]
    last = max(core.lev[a_])
    for k in range(24):
        d = mom_s(core, b_, ym(last, -k)) - mom_s(core, a_, ym(last, -k))
        tot_m += 1
        up_m += d > 0
V["mm_up"], V["mm_tot"] = f(up_m), f(tot_m)
put("mm_up_pct", 100 * up_m / tot_m, 0)
ya = [mom_s(core, core.ayear(m), m) - mom_s(core, core.first[m], m) for m in yr]
V["ya_m_up"], V["ya_m_down"] = f(sum(x > 0 for x in ya)), f(sum(x < 0 for x in ya))
put("ya_m_pct", 100 * sum(x > 0 for x in ya) / len(ya), 0)
put("ya_m_mean", st.mean(ya), 2, True)
# other windows: number of 2001-2025 revisions that raised the window, and whether 2026 is the largest cut
wrow = []
for w in (6, 12, 24, 36, 48, 60):
    ch_ = {y: st.mean(core.change(UPD[y], w)) for y in years_up}
    lowest = min(ch_, key=ch_.get)
    wrow.append([w, sum(ch_[y] > 0 for y in hist), r(st.median(ch_[y] for y in hist), 3), r(ch_[2026], 3), lowest])
    V["w%d_pos" % w] = str(sum(ch_[y] > 0 for y in hist))
    V["w%d_low" % w] = str(lowest)
wcsv("table_windows.csv", ["window_months", "revisions_2001_2025_raising", "median_change_pp", "change_2026_pp", "year_of_largest_cut"], wrow)
V["largest_upto"] = str(max(w[0] for w in wrow if all(x[4] == 2026 for x in wrow if x[0] <= w[0])))

# base rates for the test: under the hypothesis, the record; under the rival, a normal centred on zero with the
# record's own spread (standard deviation of the unrounded changes, 2001-2025, 2003 included); and two smaller
# spreads as checks (without 2005; 1.4826 x median absolute deviation)
sd = st.stdev([c24[y] for y in hist])
sd_no05 = st.stdev([c24[y] for y in hist if y != 2005])
medc = st.median(c24[y] for y in hist)
sd_mad = 1.4826 * st.median(abs(c24[y] - medc) for y in hist)
put("sd_no05", sd_no05, 3)
put("sd_mad", sd_mad, 3)
put("sd_hist", sd, 2)
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
put("rival_pass", 100 * (1 - Phi(0.045 / sd)), 0)
put("rival_fail", 100 * Phi(0.005 / sd), 0)
put("sd_hist3", sd, 3)
mean_h = st.mean(c24[y] for y in hist)
put("z2026", (c24[2026] - mean_h) / sd, 1, True)
put("z2026_0", c24[2026] / sd, 1, True)
put("mean_h3", mean_h, 3, True)
put("z2026_abs", -(c24[2026] - mean_h) / sd, 1)
put("z2026_0_abs", -c24[2026] / sd, 1)
put("hyp_fail_norm", 100 * Phi((0.005 - mean_h) / sd), 0)
put("hyp_pass_norm", 100 * (1 - Phi((0.045 - mean_h) / sd)), 0)
put("half_pass", 100 * (1 - Phi((0.045 - mean_h / 2) / sd)), 0)
put("rival_pass_lo", 100 * (1 - Phi(0.045 / sd_mad)), 0)
put("rival_pass_mid", 100 * (1 - Phi(0.045 / sd_no05)), 0)
V["hyp_fail_n"] = str(sum(1 for y in hist if r(c24[y], 2) <= 0))
# overlap: successive updates revise the same months; correlation of their changes on the 12 months both cover
pairs = []
for y in years_up[1:]:
    i0, i1 = UPD[y - 1], UPD[y]
    a0 = core.vs[i1 - 1]
    last = max(core.lev[a0])
    for k in range(12, 24):
        m = ym(last, -k)
        x0 = core.yoy(core.vs[i0], m) - core.yoy(core.vs[i0 - 1], m) if core.yoy(core.vs[i0 - 1], m) is not None else None
        x1 = core.yoy(core.vs[i1], m) - core.yoy(core.vs[i1 - 1], m)
        if x0 is not None:
            pairs.append((x0, x1))
mx, my = st.mean(p[0] for p in pairs), st.mean(p[1] for p in pairs)
cor = sum((a - mx) * (b - my) for a, b in pairs) / math.sqrt(sum((a - mx) ** 2 for a, b in pairs) * sum((b - my) ** 2 for a, b in pairs))
put("overlap_corr", cor, 2, True)
# non-overlapping counts of the revision a year on
cy = {}
for m in yr:
    cy.setdefault(m[:4], []).append(rec[m]["pa"] - rec[m]["p1"])
V["cy_n"] = str(len(cy))
V["cy_pos"] = str(sum(st.mean(v) > 0 for v in cy.values()))
V["cy_first"], V["cy_last"] = min(cy), max(cy)
decs = [rec[m]["pa"] - rec[m]["p1"] for m in yr if m.endswith("-12")]
V["dec_pos"] = str(sum(x > 0 for x in decs))
V["dec_cnt"] = str(len(decs))
# full-history revisions: those that moved 12-month rates back to the first year of the file (1991)
def first_common(s_, i):
    a, b = s_.vs[i - 1], s_.vs[i]
    return min(m for m in s_.lev[a] if s_.yoy(a, m) is not None and s_.yoy(b, m) is not None)
full = [y for y in years_up if reach(core, UPD[y]) == first_common(core, UPD[y])]
V["full_years"] = ", ".join(str(y) for y in full)
V["full_vals"] = ", ".join("%d %s" % (y, f(c24[y], 2, True)) for y in full)
V["n_full"] = str(len(full))
V["n_full_pos"] = str(sum(c24[y] > 0 for y in full if y <= 2025))
V["n_full_hist"] = str(len([y for y in full if y <= 2025]))
ordy = [y for y in hist if y not in full]
V["after_full"] = ", ".join("%d %s" % (y + 1, f(c24[y + 1], 2, True)) for y in full if y + 1 <= 2025)
assert all(c24[y + 1] > 0 for y in full if y + 1 <= 2025)
put("ord_med", st.median(c24[y] for y in ordy), 2, True)

json.dump(dict(sorted(V.items())), open(OUT, "w"), indent=1, ensure_ascii=False)
for k in sorted(V):
    print(k, V[k])

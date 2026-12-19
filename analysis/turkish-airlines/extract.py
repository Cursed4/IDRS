#!/usr/bin/env python3
"""Turkish Airlines deep dive, step 2 of 3: read the downloaded documents and write the raw data CSVs.

Reads analysis/turkish-airlines/_cache/ (filled by fetch.py; PDFs are converted to text with `pdftotext -layout`)
and writes to docs/data/turkish-airlines/:
  raw_year_end_reports.csv     revenue, expenses by nature (fuel, personnel, total) and average employees,
                               one row per fiscal year 2012-2025, each from the year's own consolidated
                               US$ IFRS financial statements (2012 and 2013 from the 2014 statements' comparatives)
  raw_nine_months.csv          the same items for 9M 2025 and 9M 2026 (interim statements to 30 September 2026)
  historical_financials.csv    every row of the company's "Historical Financials Summary" workbook (2022 to 9M 2026)
  macro_monthly.csv            lira per US dollar (monthly average), Turkish and US consumer prices (IMF)
  market_value.csv             closing price on Borsa Istanbul, shares in issue and the central bank's dollar rate
  peers_exfuel_cask.csv        the company's own peer comparison of ex-fuel unit cost (3Q 2026 investor presentation)
Python standard library plus openpyxl (for the workbook) and the pdftotext tool.
"""
import csv, os, re, subprocess, zipfile, io
import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
C = os.path.join(HERE, "_cache")
OUT = os.path.join(ROOT, "docs", "data", "turkish-airlines")
os.makedirs(OUT, exist_ok=True)

def text(pdf):
    t = os.path.join(C, pdf[:-4] + ".txt")
    if not os.path.exists(t):
        subprocess.run(["pdftotext", "-layout", os.path.join(C, pdf), t], check=True)
    return open(t, encoding="utf-8").read().split("\n")

def num(s):
    s = s.strip().replace(" ", "")
    neg = s.startswith("(")
    s = s.strip("()").replace(",", "").replace(".", "")  # 2015/2019 statements use "." as thousands separator
    return -int(s) if neg else int(s)

REPORTS = {  # file -> years covered, newest first
    "31_12_2014_eng_usd.pdf": [2014, 2013, 2012],
    "31_12_2015_eng_usd.pdf": [2015, 2014], "31_12_2016_eng_usd.pdf": [2016, 2015],
    "31_12_2017_eng_usd.pdf": [2017, 2016], "31_12_2018_eng_usd.pdf": [2018, 2017],
    "31_12_2019_eng_usd.pdf": [2019, 2018], "31_12_2020_eng_usd.pdf": [2020, 2019],
    "31_12_2021_eng_usd.pdf": [2021, 2020], "31_12_2022_eng_usd.pdf": [2022, 2021],
    "31_12_2023-usd-ifrs-rapor_mzasiz.pdf": [2023, 2022], "31_12_2024-usd-ifrs.pdf": [2024, 2023],
    "final-31_12_2025-usd-ifrs-rapor_mzasiz.pdf": [2025, 2024],
}
NUM = r"(\(?\s?[\d.,]+\)?)"

def nature(L, ncol):
    i = next(k for k, l in enumerate(L) if re.match(r"\s*\d+\.\s+EXPENSES BY NATURE", l))
    rows, total = {}, None
    pat = re.compile(r"^\s{2,}([A-Za-z][A-Za-z ,&\-/()]+?)\s{2,}" + r"\s+".join([NUM] * ncol) + r"\s*$")
    tot = re.compile(r"^\s{20,}" + r"\s+".join([NUM] * ncol) + r"\s*$")
    for l in L[i + 3:i + 80]:
        m = pat.match(l)
        if m:
            rows[m.group(1).strip()] = [num(g) for g in m.groups()[1:]]
            continue
        mt = tot.match(l)
        if mt and rows:
            total = [num(g) for g in mt.groups()]
            break
    for k in range(ncol):
        assert sum(r[k] for r in rows.values()) == total[k], (k, total)
    pick = lambda pre: next(v for k, v in rows.items() if k.lower().startswith(pre))
    return pick("fuel"), pick("personnel"), total, i + 1

def revenue(L, ncol):
    pat = re.compile(r"^\s*(Sales Revenue|Revenue)\s+\d{1,2}\s+" + r"\s+".join([NUM] * ncol) + r"\s*$")
    for k, l in enumerate(L[:500]):
        m = pat.match(l)
        if m:
            return [num(g) for g in m.groups()[1:]]
    raise ValueError("revenue line not found")

def employees(L, years):
    t = " ".join(" ".join(L[:700]).split())
    m = re.search(r"average number of employees working for the Group for the (?:year|years|period) ended 31 December (\d{4})"
                  r"(?:, (\d{4}))?,? and (?:31 December )?(\d{4}),? are ([\d,]+)(?: \(full\))?,? (?:([\d,]+)(?: \(full\))? )?and ([\d,]+)", t)
    assert m, "employees sentence"
    ys = [int(y) for y in m.group(1, 2, 3) if y]
    ns = [int(n.replace(",", "")) for n in m.group(4, 5, 6) if n]
    assert ys == years and len(ns) == len(ys), (ys, ns)
    return ns

# ---- year-end reports: each year from its own statements (2012, 2013 from the 2014 statements)
own = {}
for f, years in REPORTS.items():
    L = text(f)
    fuel, pers, total, line = nature(L, len(years))
    rev = revenue(L, len(years))
    emp = employees(L, years)
    for k, y in enumerate(years):
        if y in own and k > 0:
            own[y]["restated_personnel_next_report"] = pers[k]
            own[y]["restated_avg_employees_next_report"] = emp[k]
            continue
        if y not in own:
            own[y] = dict(year=y, revenue=rev[k], fuel=fuel[k], personnel=pers[k], total_operating_expenses=total[k],
                          avg_employees=emp[k], source=f"{f} (expenses by nature, text line {line}; revenue from the statement of profit or loss)")
fields = ["year", "revenue", "fuel", "personnel", "total_operating_expenses", "avg_employees", "restated_personnel_next_report", "restated_avg_employees_next_report", "source"]
with open(os.path.join(OUT, "raw_year_end_reports.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fields, lineterminator="\n"); w.writeheader()
    for y in sorted(own):
        w.writerow(own[y])

# ---- nine months to 30 September (interim statements 2026, comparatives 2025)
L = text("30_09_2026-usd-ifrs-rapor.pdf")
i = next(k for k, l in enumerate(L) if re.match(r"\s*\d+\.\s+EXPENSES BY NATURE", l))
nm = {}
for l in L[i + 3:i + 60]:
    m = re.match(r"^\s{2,}([A-Za-z][A-Za-z ,&\-/()]+?)\s{2,}" + r"\s+".join([NUM] * 4) + r"\s*$", l)
    if m:
        nm[m.group(1).strip()] = [num(g) for g in m.groups()[1:]]
    mt = re.match(r"^\s{20,}" + r"\s+".join([NUM] * 4) + r"\s*$", l)
    if mt and nm:
        nm["TOTAL"] = [num(g) for g in mt.groups()]; break
for k in range(4):
    assert sum(v[k] for kk, v in nm.items() if kk != "TOTAL") == nm["TOTAL"][k]
t = " ".join(" ".join(L[:600]).split())
m = re.search(r"average number of employees working for the Group for the period ended 30 September 2026 and 2025 are ([\d,]+) and ([\d,]+)", t)
emp9 = [int(m.group(1).replace(",", "")), int(m.group(2).replace(",", ""))]
wb = openpyxl.load_workbook(os.path.join(C, "thyao-historical-financials_2022-3q26_vpub.xlsx"), data_only=True)
ws = wb["Income Statements"]
rows = [list(r) for r in ws.iter_rows(values_only=True)]
hdr = next(r for r in rows if "9M'26" in [str(c).strip() if c else c for c in r])
def wbval(label, col):
    j = [str(c).strip() if c is not None else None for c in hdr].index(col)
    r = next(r for r in rows if any(isinstance(c, str) and c.strip().startswith(label) for c in r[:2]))
    return r[j]
with open(os.path.join(OUT, "raw_nine_months.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "revenue", "fuel", "personnel", "total_operating_expenses", "avg_employees", "source"])
    w.writerow(["9M 2026", wbval("Sales Revenue", "9M'26"), nm["Fuel"][0], nm["Personnel"][0], nm["TOTAL"][0], emp9[0],
                "30_09_2026-usd-ifrs-rapor.pdf, note 17 and note 1; revenue from the historical financials workbook"])
    w.writerow(["9M 2025", wbval("Sales Revenue", "9M'25"), nm["Fuel"][2], nm["Personnel"][2], nm["TOTAL"][2], emp9[1],
                "30_09_2026-usd-ifrs-rapor.pdf (comparatives), note 17 and note 1; revenue from the historical financials workbook"])

# ---- the whole workbook, long format
with open(os.path.join(OUT, "historical_financials.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["sheet", "item", "period", "value_usd_m_or_unit"])
    for wsn in wb.worksheets[1:]:
        hdrs = None
        for r in wsn.iter_rows(values_only=True):
            r = [str(c).strip() if isinstance(c, str) else c for c in r]
            if "9M'26" in r:
                hdrs = [str(c).strip() if c is not None else None for c in r]; continue
            if not hdrs: continue
            lab = next((c for c in r if isinstance(c, str)), None)
            if not lab: continue
            seen = set()
            for j, c in enumerate(r):
                if isinstance(c, (int, float)) and j < len(hdrs) and hdrs[j] and hdrs[j] != "Notes" and hdrs[j] not in seen:
                    seen.add(hdrs[j])
                    w.writerow([wsn.title, " ".join(lab.split()), hdrs[j], c])

# ---- macro (IMF)
er = {r["TIME_PERIOD"]: r["OBS_VALUE"] for r in csv.DictReader(open(os.path.join(C, "imf_er_tur.csv")))}
cpi = {"TUR": {}, "USA": {}}
for r in csv.DictReader(open(os.path.join(C, "imf_cpi_tur_usa.csv"))):
    cpi[r["COUNTRY"]][r["TIME_PERIOD"]] = r["OBS_VALUE"]
months = sorted(set(er) | set(cpi["TUR"]) | set(cpi["USA"]))
with open(os.path.join(OUT, "macro_monthly.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["month", "try_per_usd_avg", "cpi_turkey", "cpi_us"])
    for mth in months:
        w.writerow([mth.replace("-M", "-"), er.get(mth, ""), cpi["TUR"].get(mth, ""), cpi["USA"].get(mth, "")])

# ---- market value: Borsa Istanbul equity bulletin, 18 December 2026; CBRT indicative rate published that day
z = zipfile.ZipFile(os.path.join(C, "thb202612181.zip"))
rd = csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]), encoding="utf-8"), delimiter=";")
h = next(rd)
row = next(r for r in rd if r[1] == "THYAO.E")
close = float(row[h.index("KAPANIS FIYATI")])
x = open(os.path.join(C, "tcmb_18122026.xml"), encoding="utf-8").read()
usd = float(re.search(r'Kod="USD".*?<ForexBuying>([\d.]+)</ForexBuying>', x, re.S).group(1))
L = text("30_09_2026-usd-ifrs-rapor.pdf")
t = " ".join(" ".join(L).split())
shares = int(re.search(r"issued share capital amounts to TL ([\d,]+)", t).group(1).replace(",", ""))
with open(os.path.join(OUT, "market_value.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["date", "close_try", "shares", "try_per_usd_cbrt_buying", "source"])
    w.writerow([row[0], close, shares, usd, "Borsa Istanbul equity market daily bulletin thb202612181 (THYAO.E, KAPANIS FIYATI); "
                "shares: issued capital TL 1,380,000,000 at TL 1 nominal per share (interim statements, 30 Sep 2026); "
                "CBRT indicative US dollar buying rate published 18 Dec 2026"])

# ---- peers: typed from slide 16 of the 3Q 2026 investor presentation (company's own compilation from peers' reports)
peers = [("Turkish Airlines", 4.7, 6.5, 50, 62, 69), ("IAG", 5.4, 7.3, 4, 5, 16), ("United", 6.5, 8.2, 18, 15, 23),
         ("AF-KLM", 6.9, 8.6, 3, 8, -6), ("Delta", 7.2, 11.0, 9, -1, 10), ("Lufthansa Group", 9.5, 12.1, -6, -3, -26)]
with open(os.path.join(OUT, "peers_exfuel_cask.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["airline", "exfuel_cask_2019_usc", "exfuel_cask_ltm_usc", "ask_change_pct", "aircraft_change_pct", "personnel_change_pct", "note"])
    for p in peers:
        w.writerow(list(p) + ["LTM to 3Q 2026 (IAG and AF-KLM: LTM to 2Q 2026); changes LTM against 2019; typed from slide 16, "
                              "Turkish Airlines investor presentation 3Q 2026, which cites company reports"])
print("written:", sorted(os.listdir(OUT)))

# ---- capacity: available seat kilometres by year from the company's monthly traffic workbooks
def ask_year(fname, sheet):
    wbt = openpyxl.load_workbook(os.path.join(C, fname), data_only=True)
    ws = wbt[sheet]
    for r in ws.iter_rows(values_only=True):
        r = list(r)
        lab = next((c for c in r if isinstance(c, str) and c.startswith("Available Seat Km")), None)
        if lab:
            vals = [c for c in r[r.index(lab) + 1:] if isinstance(c, (int, float))]
            return vals  # first match is the TOTAL block
ask_rows = []
for y, f in [(2019, "turkish-airlines-traffic-december-2022.xlsx"), 
             (2021, "turkish-airlines-traffic-december-2022.xlsx"), (2022, "turkish-airlines-traffic-december-2022.xlsx"),
             (2023, "turkish-airlines-traffic-december_2023.xlsx"), (2024, "turkish-airlines-traffic-december_2024.xlsx"),
             (2025, "turkish-airlines-traffic-dec_2025.xlsx"), (2026, "turkish-airlines-traffic-november_2026.xlsx")]:
    vals = ask_year(f, str(y))
    ask_rows.append([y, len(vals), round(sum(vals) / 1e6, 3), round(sum(vals[:9]) / 1e6, 3), f])
with open(os.path.join(OUT, "raw_traffic_ask.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["year", "months", "ask_bn_months_available", "ask_bn_jan_sep", "source_workbook"])
    w.writerows(ask_rows)
print(ask_rows)

# ---- facts typed from the 3Q 2026 investor presentation (ir-presentation-3q26.pdf); slide numbers as printed
facts = [
    ("fleet_total_30sep2026", 567, "slide 21, 'Fleet as of 30.09.2026', Grand Total"),
    ("passenger_aircraft_30sep2026", 539, "slide 21: wide body 144 + narrow body 395"),
    ("cargo_aircraft_30sep2026", 28, "slide 21: cargo total"),
    ("destinations_active_30sep2026", 236, "slide 13 footnote 1: actively flying to 236 destinations in 126 countries"),
    ("countries_active_30sep2026", 126, "slide 13 footnote 1"),
    ("ajet_active_aircraft_9m2026", 103, "AJet slide: number of active aircraft, 9M'26"),
]
assert 144 + 395 == 539 and 539 + 28 == 567
# typed from further pages of the same presentation (PDF page numbers of ir-presentation-3q26.pdf); each value is checked to appear on its page
_irp = os.path.join(C, "ir-presentation-3q26.txt")
if not os.path.exists(_irp):
    subprocess.run(["pdftotext", "-layout", os.path.join(C, "ir-presentation-3q26.pdf"), _irp], check=True)
IRP = open(_irp, encoding="utf-8").read().split("\f")
more = [
    ("expenses_in_try_pct_9m2026", "33.9", 25, "PDF page 25, 'Currency Exposure (9M'26)', Expenses by Currency: TRY"),
    ("expenses_in_usd_pct_9m2026", "53.4", 25, "PDF page 25, Expenses by Currency: USD"),
    ("revenue_in_try_pct_9m2026", "10.7", 25, "PDF page 25, Revenue by Currency: TRY"),
    ("inflation_currency_difference_9m2026_usd_m", "-425", 6, "PDF page 6, profit from main operations bridge 9M'25 to 9M'26: 'Inflation-Currency Difference' (footnote 2: TL and USD currency rates adjusted by inflation)"),
    ("inflation_currency_difference_3q2026_usd_m", "-140", 6, "PDF page 6, the same bridge for 3Q'25 to 3Q'26"),
    ("lease_obligations_2025_usd_m", "14,886", 32, "PDF page 32, balance sheet, Lease Obligations, 2025"),
    ("lease_obligations_30sep2026_usd_m", "16,319", 32, "PDF page 32, Lease Obligations, 30.09.2026"),
    ("bank_borrowings_2025_usd_m", "2,918", 32, "PDF page 32, Bank Borrowings, 2025"),
    ("fuel_hedge_2027_pct", "12%", 26, "PDF page 26, 'Effect of Hedging on Fuel Price': current fuel hedging levels, 2027: 12%"),
    ("cash_and_st_investments_2025_usd_m", "6,273", 32, "PDF page 32, Cash and Cash Eqv. & Short-Term Financial Investments, 2025"),
]
for item, val, pg, where in more:
    assert val in IRP[pg - 1] or val.replace(".", "") in IRP[pg - 1], (item, val)
    facts.append((item, int(val.replace(",", "").replace("%", "")) if "." not in val else val, where))
assert "Inflation-Currency Difference" in IRP[5] and "Expenses by Currency" in IRP[24] and "Lease Obligations" in IRP[31]
with open(os.path.join(OUT, "facts_investor_presentation.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["item", "value", "where"])
    w.writerows(facts)

# ---- passengers in 2025 from the December 2025 traffic workbook (first "Passengers Carried" rows of the
#      TOTAL, then DOMESTIC, then INTERNATIONAL blocks; transfer row in the TOTAL block)
wbt = openpyxl.load_workbook(os.path.join(C, "turkish-airlines-traffic-dec_2025.xlsx"), data_only=True)
blk, got = None, {}
for rr in wbt["2025"].iter_rows(values_only=True):
    rr = [c for c in rr if c is not None]
    if not rr or not isinstance(rr[0], str):
        continue
    lab = rr[0].strip()
    if lab in ("TOTAL", "DOMESTIC", "INTERNATIONAL"):
        blk = lab
        continue
    if blk and (lab, blk) not in got and lab in ("Passengers Carried", "Int-to-Int Transfer Passengers Carried"):
        got[(lab, blk)] = sum(x for x in rr[1:] if isinstance(x, (int, float)))
tot = got[("Passengers Carried", "TOTAL")]
assert tot == got[("Passengers Carried", "DOMESTIC")] + got[("Passengers Carried", "INTERNATIONAL")]
with open(os.path.join(OUT, "raw_passengers_2025.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["item", "passengers_2025", "source"])
    for (lab, b_), n in got.items():
        w.writerow([f"{lab}, {b_.lower()}", int(n), "turkish-airlines-traffic-dec_2025.xlsx, sheet 2025, sum of months"])

# ---- statements from the 3Q 2026 earnings call transcript (4 November 2026); line numbers of pdftotext -layout output
tr = text("thyao-3q26-earnings-call-transcript.pdf")
def has(phrase):
    t = " ".join(" ".join(tr).split())
    assert phrase in t, phrase
    return phrase
calls = [
    ("fuel_price_rise_q3_pct", 54, has("primarily reflecting 54% higher market prices")),
    ("q4_fuel_cask_rise_more_than_pct", 80, has("fuel CASK is projected to be up by more than 80%")),
    ("q4_ebitdar_margin_low_pct", 5, has("we expect an EBITDAR margin of 5 to 10% for the quarter")),
    ("q4_ebitdar_margin_high_pct", 10, has("we expect an EBITDAR margin of 5 to 10% for the quarter")),
    ("savings_2027_usd_m", 300, has("around like a $300 million improvement in cost base")),
    ("middle_east_countries_suspended", 11, has("we suspended operations in 11 countries and on 22 routes in the Middle East region")),
    ("middle_east_capacity_fall_9m_pct", 30, has("Middle East capacity declined by close to 30% year on year in the first nine months")),
    ("h1_2026_inflation_pct", 18, has("The first half year inflation was about 18%")),
    ("mid_year_adjustment", 1, has("mid-year inflation adjustment")),
    ("expect_2027_parallel", 1, has("we are expecting the inflation and Turkish lira depreciation to be parallel")),
    ("hedge_ratio_2026_pct", 50, has("Currently our hedge ratio is around 50%")),
    ("hedge_ratio_2027_low_pct", 15, has("For 2027 hedge ratio is still limited, about like a 15-20% levels")),
    ("hedge_ratio_2027_high_pct", 20, has("For 2027 hedge ratio is still limited, about like a 15-20% levels")),
    ("hedging_gain_9m_usd_m", 180, has("bringing the total to $180 million for the first nine")),
    ("q4_ebitdar_margin_answer_low_pct", 6, has("The EBITDAR margin will be around 6-")),
    ("efficiency_2027_28_low_usd_m", 300, has("with a combined annual contribution of 300 to 350 million US dollars")),
    ("efficiency_2027_28_high_usd_m", 350, has("with a combined annual contribution of 300 to 350 million US dollars")),
    ("pay_steps", 1, has("encouraging early retirement, adjusting the work hours and overtime compensation scheme")),
    ("h2_salary_adjustments", 1, has("higher than expected domestic inflation and the resulting salary adjustments for the second half of the year")),
    ("budgeted_ask_share_of_exfuel_rise_pct", 40, has("roughly 40% of this increase was led by the budgeted ASK growth")),
]
with open(os.path.join(OUT, "facts_earnings_call.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["item", "value", "phrase_in_transcript"])
    w.writerows(calls)

# ---- operating cash flow (statement of cash flows): each year from the latest statements that report it
ocf = {}
for f, years in sorted(REPORTS.items(), key=lambda kv: kv[1][0]):
    L = text(f)
    line = next(l for l in L if re.match(r"\s*Net Cash (Generated )?From Operating Activities", l, re.I))
    nums = [num(g) for g in re.findall(r"\(?[\d][\d.,]*\)?", line)]
    for k, y in enumerate(years[:len(nums)]):
        ocf[y] = (nums[k], f)  # later statements overwrite earlier ones (restated comparatives)
L = text("30_09_2026-usd-ifrs-rapor.pdf")
line = next(l for l in L if re.match(r"\s*Net Cash From Operating Activities", l, re.I))
n9 = [num(g) for g in re.findall(r"\(?[\d][\d.,]*\)?", line)]
with open(os.path.join(OUT, "raw_cash_flow.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "net_cash_from_operating_activities_usd_m", "source"])
    for y in sorted(ocf):
        if y >= 2019:
            w.writerow([y, ocf[y][0], ocf[y][1] + " (latest statements reporting the year)"])
    w.writerow(["9M 2026", n9[0], "30_09_2026-usd-ifrs-rapor.pdf"])
    w.writerow(["9M 2025", n9[1], "30_09_2026-usd-ifrs-rapor.pdf (comparative)"])

# ---- operating profit before investment activities, 2021 (comparative in the 2022 statements)
L = text("31_12_2022_eng_usd.pdf")
k = next(i for i, l in enumerate(L) if l.startswith("OPERATING PROFIT BEFORE"))
m = re.search(r"([\d,]+)\s+([\d,]+)\s*$", L[k + 1])
with open(os.path.join(OUT, "raw_2021_extra.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["item", "fy2022", "fy2021", "source"])
    w.writerow(["operating profit before investment activities", num(m.group(1)), num(m.group(2)), "31_12_2022_eng_usd.pdf, statement of profit or loss"])

# ---- operating cash flow for 2024 as first reported (the 2025 statements restate it)
L = text("31_12_2024-usd-ifrs.pdf")
line = next(l for l in L if re.match(r"\s*Net Cash (Generated )?From Operating Activities", l, re.I))
ocf24_first = [num(g) for g in re.findall(r"\(?[\d][\d.,]*\)?", line)][0]
with open(os.path.join(OUT, "raw_cash_flow_first_reported.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["period", "net_cash_from_operating_activities_usd_m", "source"])
    w.writerow([2024, ocf24_first, "31_12_2024-usd-ifrs.pdf, statement of cash flows (as first reported)"])

# ---- foreign-currency sensitivity, 31 December 2025 (note 34, b.4.1, page 86 of the 2025 statements)
L = text("final-31_12_2025-usd-ifrs-rapor_mzasiz.pdf")
k = next(i for i, l in enumerate(L) if "31 December 2025" in l and i > 0 and any("sensitivity to a 10% increase" in q for q in L[max(0, i - 25):i]))
rows = []
for l in L[k:k + 30]:
    m = re.match(r"\s*(\d+)- (.+?)\s{2,}(\(?[\d,]+\)?|-)\s+(\(?[\d,]+\)?|-)\s+(\(?[\d,]+\)?|-)\s+(\(?[\d,]+\)?|-)\s*$", l)
    if m:
        rows.append([m.group(2).strip()] + [0 if g == "-" else num(g) for g in m.group(3, 4, 5, 6)])
    if l.strip().startswith("TOTAL"):
        m = re.findall(r"\(?[\d,]+\)?", l.split(")", 1)[1])
        rows.append(["TOTAL"] + [num(g) for g in m[:4]])
        break
assert rows[0][0] == "TL net asset / liability" and rows[0][1] == 548 and rows[-1][0] == "TOTAL"
with open(os.path.join(OUT, "raw_fx_sensitivity_2025.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["item", "profit_before_tax_if_currency_up_10pct_usd_m", "profit_before_tax_if_down_10pct_usd_m",
                "equity_if_up_10pct_usd_m", "equity_if_down_10pct_usd_m", "source"])
    for x in rows:
        w.writerow(x + ["final-31_12_2025-usd-ifrs-rapor_mzasiz.pdf, note 34 (b.4.1), page 86: monetary items at 31 December 2025 against the US dollar"])
print("fx sensitivity", rows[0], rows[-1], "OCF 2024 first reported", ocf24_first)

# ---- net debt as the statements define it (capital risk management note, 2025 statements)
L = text("final-31_12_2025-usd-ifrs-rapor_mzasiz.pdf")
k = next(i for i, l in enumerate(L) if l.strip().startswith("Net debt (A)"))
assert "Lease liabilities" in " ".join(L[k - 6:k]) and "Capital risk management" in " ".join(L[k - 30:k])
nd25, nd24 = [num(g) for g in re.findall(r"[\d,]+", L[k].split(")", 1)[1])][:2]
with open(os.path.join(OUT, "raw_net_debt_statements.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["date", "net_debt_usd_m", "definition", "source"])
    for d, x in (("2025-12-31", nd25), ("2024-12-31", nd24)):
        w.writerow([d, x, "total debts (bank borrowings and other financial liabilities) plus lease liabilities, less cash, cash equivalents and time deposits over three months",
                    "final-31_12_2025-usd-ifrs-rapor_mzasiz.pdf, note on capital risk management"])
print("statements net debt", nd25, nd24)

# ---- 2025 financing items from the statement of cash flows (2025 statements)
L = text("final-31_12_2025-usd-ifrs-rapor_mzasiz.pdf")
cf0 = next(i for i, l in enumerate(L) if l.startswith("Net Cash From Operating Activities"))
want = {"Payments of Lease Liabilities": "lease_payments", "Dividend Paid to Shareholders": "dividends_paid", "Interest Paid": "interest_paid",
        "Interest Received": "interest_received"}
got = {}
for l in L[cf0:cf0 + 40]:
    for lab, key in want.items():
        if l.strip().startswith(lab):
            toks = [t for t in l.split(lab, 1)[1].split() if re.fullmatch(r"\(?[\d][\d,]*\)?|-", t)]
            n = 0 if toks[-2] == "-" else num(toks[-2])  # 2025 column (the last two are 2025, 2024)
            got.setdefault(key, []).append(n)
assert got["lease_payments"] == [-2087] and got["dividends_paid"] == [-223] and got["interest_paid"] == [-306] and got["interest_received"] == [886, 529], got
with open(os.path.join(OUT, "raw_cash_flow_2025_items.csv"), "w", newline="") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["item", "usd_m_2025", "source"])
    for key, vals in got.items():
        for j, x in enumerate(vals):
            w.writerow([key + ("" if len(vals) == 1 else ("_investing" if j == 0 else "_financing")), x,
                        "final-31_12_2025-usd-ifrs-rapor_mzasiz.pdf, consolidated statement of cash flows"])
print("cash flow items", got)

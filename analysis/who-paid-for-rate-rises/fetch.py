#!/usr/bin/env python3
"""Download the raw series for "Who paid for the euro area's rate rises: borrowers, savers or banks?"

Writes, in docs/data/who-paid-for-rate-rises/ (long format: series, country, period, value):
  raw_ecb_mir_rates.csv   ECB MFI interest rate statistics (MIR), monthly, per cent a year, euro-denominated business
                          with euro-area residents. Loans on outstanding amounts: households for house purchase (A22),
                          households for consumption and other purposes (A25), non-financial corporations (A20, 2240).
                          Deposits: overnight (L21) and redeemable at notice of up to three months (L23, households)
                          as new business (the ECB treats them as the outstanding rate); with agreed maturity (L22) on
                          outstanding amounts, households (2250) and non-financial corporations (2240).
                          New loans: the ECB's composite cost of borrowing (new business) for households for house
                          purchase (A2C), for consumption and other purposes (A2N) and for corporations (A2I).
  raw_ecb_bsi_stocks.csv  ECB balance sheet items (BSI): stocks held by MFIs excluding the Eurosystem with euro-area
                          residents, all currencies, EUR millions, end of month: the same loan and deposit categories.
  raw_ecb_mir_volumes.csv euro-area volumes of new loans (MIR, EUR millions a month): to non-financial corporations
                          other than revolving loans and overdrafts (A2A) and to households for house purchase (A2C),
                          in total and at a floating rate or fixed for up to one year (F).
  raw_ecb_variable_share.csv  ECB risk assessment indicators (RAI, SVLHPHH): share of variable-rate loans (floating or
                          fixed for up to one year) in new loans for house purchase, per cent, monthly.
  raw_ecb_dfr.csv         ECB deposit facility rate, the dates on which it changed (dataset FM, daily series).
  raw_ecb_ilm.csv         Eurosystem weekly financial statement (ILM): deposit facility and current accounts of credit
                          institutions, EUR millions, weekly.
  raw_ecb_sup_nim.csv     ECB supervisory banking statistics (SUP, I2120): net interest margin of all supervised
                          institutions by country, per cent, quarterly from 2020 Q2 (year to date, annualised by the
                          ECB; banking groups at their highest level of consolidation in the SSM, business abroad
                          included). B01 is the SSM total.

Python standard library and curl. Run from the repository root:

    python analysis/who-paid-for-rate-rises/fetch.py

Then record the fetch date in docs/data/who-paid-for-rate-rises/SOURCES.md and run analyse.py.
"""
import csv
import io
import os
import subprocess
import sys
import time

SLUG = "who-paid-for-rate-rises"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)

EA19 = ["AT", "BE", "CY", "DE", "EE", "ES", "FI", "FR", "GR", "IE", "IT", "LT", "LU", "LV", "MT",
        "NL", "PT", "SI", "SK"]
CC = "+".join(EA19 + ["HR", "U2"])
ECB = "https://data-api.ecb.europa.eu/service/data/{flow}/{key}?format=csvdata&startPeriod={start}"

MIR = [  # (label, key)
    ("loan_hh_house", "M.{cc}.B.A22.A.R.A.2250.EUR.O"),
    ("loan_hh_other", "M.{cc}.B.A25.A.R.A.2250.EUR.O"),
    ("loan_nfc", "M.{cc}.B.A20.A.R.A.2240.EUR.O"),
    ("dep_hh_overnight", "M.{cc}.B.L21.A.R.A.2250.EUR.N"),
    ("dep_hh_notice", "M.{cc}.B.L23.D.R.A.2250.EUR.N"),
    ("dep_hh_agreed", "M.{cc}.B.L22.A.R.A.2250.EUR.O"),
    ("dep_nfc_overnight", "M.{cc}.B.L21.A.R.A.2240.EUR.N"),
    ("dep_nfc_agreed", "M.{cc}.B.L22.A.R.A.2240.EUR.O"),
    ("new_hh_house", "M.{cc}.B.A2C.AM.R.A.2250.EUR.N"),
    ("new_hh_other", "M.{cc}.B.A2N.AM.R.A.2250.EUR.N"),
    ("new_nfc", "M.{cc}.B.A2I.AM.R.A.2240.EUR.N"),
]
BSI = [
    ("loan_hh_total", "M.{cc}.N.A.A20.A.1.U2.2250.Z01.E"),
    ("loan_hh_house", "M.{cc}.N.A.A22.A.1.U2.2250.Z01.E"),
    ("loan_nfc", "M.{cc}.N.A.A20.A.1.U2.2240.Z01.E"),
    ("dep_hh_overnight", "M.{cc}.N.A.L21.A.1.U2.2250.Z01.E"),
    ("dep_hh_agreed", "M.{cc}.N.A.L22.A.1.U2.2250.Z01.E"),
    ("dep_hh_notice", "M.{cc}.N.A.L23.D.1.U2.2250.Z01.E"),
    ("dep_nfc_overnight", "M.{cc}.N.A.L21.A.1.U2.2240.Z01.E"),
    ("dep_nfc_agreed", "M.{cc}.N.A.L22.A.1.U2.2240.Z01.E"),
]
# Euro-area volumes of new loans, total and floating or fixed for up to a year (published for the euro area only)
VOL = [("vol_nfc_total", "M.U2.B.A2A.A.B.A.2240.EUR.N"), ("vol_nfc_float", "M.U2.B.A2A.F.B.A.2240.EUR.N"),
       ("vol_house_total", "M.U2.B.A2C.A.B.A.2250.EUR.N"), ("vol_house_float", "M.U2.B.A2C.F.B.A.2250.EUR.N")]
RAI = [("variable_share_new", "M.{cc}.SVLHPHH.EUR.MIR.Z")]
DFR = "https://data-api.ecb.europa.eu/service/data/FM/D.U2.EUR.4F.KR.DFR.LEV?format=csvdata&startPeriod=1999-01-01"
SUP = [("nim_all_supervised", "Q.{cc}.W0._Z.I2120._T.ALL._Z._Z._Z.PCT.C")]
ILM = [("deposit_facility", "W.U2.C.L020200.U2.EUR"), ("current_accounts", "W.U2.C.L020100.U2.EUR")]


def get(url, tries=4):
    for i in range(tries):
        out = subprocess.run(["curl", "-s", "-m", "240", "-f", url], capture_output=True)
        if out.returncode == 0 and out.stdout:
            return out.stdout.decode("utf-8")
        time.sleep(3 * (i + 1))
    raise SystemExit("could not fetch " + url)


def write(name, rows):
    rows.sort(key=lambda r: (r[0], r[1], r[2]))
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["series", "country", "period", "value"])
        w.writerows(rows)
    print(name, len(rows), "rows")


def pull(flow, series, start, cc=CC):
    rows = []
    for label, key in series:
        body = get(ECB.format(flow=flow, key=key.format(cc=cc), start=start))
        n = 0
        for r in csv.DictReader(io.StringIO(body)):
            if r["OBS_VALUE"] in ("", "NaN"):
                continue
            rows.append([label, r["REF_AREA"], r["TIME_PERIOD"], r["OBS_VALUE"]])
            n += 1
        print(flow, label, n)
    return rows


def main(only):
    os.makedirs(DATA, exist_ok=True)
    if not only or "--mir" in only:
        write("raw_ecb_mir_rates.csv", pull("MIR", MIR, "2003-01"))
    if not only or "--bsi" in only:
        write("raw_ecb_bsi_stocks.csv", pull("BSI", BSI, "2003-01"))
    if not only or "--vol" in only:
        write("raw_ecb_mir_volumes.csv", pull("MIR", VOL, "2003-01", cc=""))
    if not only or "--rai" in only:
        write("raw_ecb_variable_share.csv", pull("RAI", RAI, "2003-01"))
    if not only or "--dfr" in only:
        rows, last = [], None
        for r in sorted(csv.DictReader(io.StringIO(get(DFR))), key=lambda r: r["TIME_PERIOD"]):
            if r["OBS_VALUE"] != last:
                rows.append(["deposit_facility_rate", "U2", r["TIME_PERIOD"], r["OBS_VALUE"]])
                last = r["OBS_VALUE"]
        write("raw_ecb_dfr.csv", rows)
    if not only or "--ilm" in only:
        write("raw_ecb_ilm.csv", pull("ILM", ILM, "2003-01", cc=""))
    if not only or "--sup" in only:
        write("raw_ecb_sup_nim.csv", pull("SUP", SUP, "2020-Q1", cc="+".join(EA19 + ["B01"])))


if __name__ == "__main__":
    main(sys.argv[1:])

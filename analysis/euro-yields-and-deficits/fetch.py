#!/usr/bin/env python3
"""Download the raw series for "Did euro-area governments that borrowed more pay more after the ECB began cutting?"

Writes, in docs/data/euro-yields-and-deficits/ (long format):
  raw_ecb_irs.csv        ECB, long-term interest rates for convergence purposes (dataset IRS): 10-year government
                         bond yields, per cent a year, monthly averages, by euro-area member (key
                         IRS.M.<cc>.L.L40.CI.0000.EUR.N.Z). Columns: country, month, yield.
  raw_ecb_yc.csv         ECB euro-area yield curve (dataset YC), AAA-rated central-government bonds (4F.G_N_A,
                         Svensson model, spot rates SR_2Y, SR_5Y, SR_10Y), per cent, business days.
                         Columns: date, maturity, rate.
  raw_ecb_dfr.csv        ECB deposit facility rate (FM.D.U2.EUR.4F.KR.DFR.LEV), the dates on which it changed.
  raw_eurostat_edp.csv   Eurostat gov_10dd_edpt1 (excessive deficit procedure notification of October 2026):
                         general government net lending (B9) and gross debt (GD), per cent of GDP, 2007-2025.
                         Columns: country, item, year, value (Eurostat codes: EL is Greece).
  raw_ameco_forecasts.csv European Commission AMECO database, Autumn 2026 vintage (published November 2026; the
                         archive copies of older vintages answered with a bot check on 20 December 2026 and are not used). General government net lending under the excessive
                         deficit procedure (UBLGE) and gross debt (UDGG), per cent of GDP, 2022-2028.
                         Columns: vintage, country, item, year, value.

The AMECO zips are kept in analysis/euro-yields-and-deficits/_cache/ (not committed).
Python standard library and curl. Run from the repository root:

    python analysis/euro-yields-and-deficits/fetch.py
"""
import csv
import io
import os
import subprocess
import zipfile

SLUG = "euro-yields-and-deficits"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
CACHE = os.path.join(ROOT, "analysis", SLUG, "_cache")

# Members using the euro throughout 2024-2026 (Bulgaria joined on 1 January 2026 and is left out).
EA = ["AT", "BE", "CY", "DE", "EE", "ES", "FI", "FR", "GR", "HR", "IE", "IT", "LT", "LU", "LV", "MT",
      "NL", "PT", "SI", "SK"]
ISO3 = {"AT": "AUT", "BE": "BEL", "CY": "CYP", "DE": "DEU", "EE": "EST", "ES": "ESP", "FI": "FIN", "FR": "FRA",
        "GR": "GRC", "HR": "HRV", "IE": "IRL", "IT": "ITA", "LT": "LTU", "LU": "LUX", "LV": "LVA", "MT": "MLT",
        "NL": "NLD", "PT": "PRT", "SI": "SVN", "SK": "SVK"}
AMECO = {  # vintage -> download address (the Commission's current bulk file)
    "autumn2026": "https://ec.europa.eu/economy_finance/db_indicators/ameco/documents/ameco0.zip",
}


def get(url, path=None):
    out = subprocess.run(["curl", "-s", "-f", "-L", "-m", "180", url], capture_output=True, check=True).stdout
    if path:
        with open(path, "wb") as f:
            f.write(out)
    return out


def write(name, header, rows):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows))


def ecb(flow, key, start):
    url = f"https://data-api.ecb.europa.eu/service/data/{flow}/{key}?format=csvdata&startPeriod={start}"
    return list(csv.DictReader(io.StringIO(get(url).decode("utf-8"))))


def main():
    os.makedirs(DATA, exist_ok=True)
    os.makedirs(CACHE, exist_ok=True)
    rows = ecb("IRS", "M." + "+".join(EA) + ".L.L40.CI.0000.EUR.N.Z", "2007-01")
    write("raw_ecb_irs.csv", ["country", "month", "yield"],
          sorted((r["REF_AREA"], r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows if r["OBS_VALUE"]))
    rows = ecb("YC", "B.U2.EUR.4F.G_N_A.SV_C_YM.SR_2Y+SR_5Y+SR_10Y", "2021-01-01")
    write("raw_ecb_yc.csv", ["date", "maturity", "rate"],
          sorted((r["TIME_PERIOD"], r["KEY"].rsplit(".", 1)[1], r["OBS_VALUE"]) for r in rows if r["OBS_VALUE"]))
    rows = ecb("FM", "D.U2.EUR.4F.KR.DFR.LEV", "2019-01-01")
    out, last = [], None
    for r in sorted(rows, key=lambda r: r["TIME_PERIOD"]):
        if r["OBS_VALUE"] and r["OBS_VALUE"] != last:
            out.append((r["TIME_PERIOD"], r["OBS_VALUE"]))
            last = r["OBS_VALUE"]
    write("raw_ecb_dfr.csv", ["date_from", "rate"], out)
    url = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/gov_10dd_edpt1/A.PC_GDP.S13.B9+GD."
           "?format=SDMX-CSV&startPeriod=2007")
    rows = list(csv.DictReader(io.StringIO(get(url).decode("utf-8"))))
    write("raw_eurostat_edp.csv", ["country", "item", "year", "value"],
          sorted((r["geo"], r["na_item"], r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows if r["OBS_VALUE"]))
    out = []
    for vintage, url in AMECO.items():
        zpath = os.path.join(CACHE, f"ameco_{vintage}.zip")
        if not os.path.exists(zpath):
            get(url, zpath)
        with zipfile.ZipFile(zpath) as z:
            for name in z.namelist():
                if not name.upper().endswith(".TXT"):
                    continue
                text = z.read(name).decode("latin-1")
                lines = text.splitlines()
                head = [h.strip() for h in lines[0].split(";")]
                for line in lines[1:]:
                    cells = [c.strip() for c in line.split(";")]
                    code = cells[0]
                    parts = code.split(".")
                    if len(parts) != 6 or parts[3] != "319" or parts[5] not in ("UBLGE", "UDGG"):
                        continue
                    cc = {v: k for k, v in ISO3.items()}.get(parts[0])
                    if not cc:
                        continue
                    for i, h in enumerate(head):
                        if h.isdigit() and 2022 <= int(h) <= 2028 and i < len(cells) and cells[i] not in ("", "NA"):
                            out.append((vintage, cc, parts[5], h, cells[i]))
    write("raw_ameco_forecasts.csv", ["vintage", "country", "item", "year", "value"], sorted(set(out)))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Fetch the data for "Do remittances cushion a country when its currency falls?" (slug remittances-and-currency-falls).

All from the IMF's public SDMX 2.1 API (https://api.imf.org/external/sdmx/2.1), no key needed:
  BOP     Balance of Payments (IMF.STA): credits of personal transfers (D752_S1W) and compensation of
          employees (D1), US$, quarterly, every reporting economy. Their sum is "personal remittances" received
          as the IMF's BPM6 manual defines it, less capital transfers between households (not reported quarterly).
  ER      Exchange Rates (IMF.STA): domestic currency per US dollar (XDC_USD), period average, monthly.
  CPI     Consumer Price Index (IMF.STA): all items (CPI._T.IX), quarterly.
  WEO     World Economic Outlook (IMF.RES), as served: GDP in current US$ (NGDPD), annual; Russia's real GDP growth (NGDP_RPCH).
  WPCPER  IMF working-paper dataset of crypto-based parallel exchange rates (IMF.STA): parallel-rate premium
          over the official rate, % (BIT_SHD_PT), monthly, about 30 economies.
Writes raw_*.csv into docs/data/remittances-and-currency-falls/. Standard library only. Run from the repository root:

    python analysis/remittances-and-currency-falls/fetch.py

The World Bank's API (api.worldbank.org) answered with its firewall's error page on 18 December 2026, so the
World Bank's own remittance series are not used.
"""
import csv
import io
import os
import re
import urllib.request

SLUG = "remittances-and-currency-falls"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
API = "https://api.imf.org/external/sdmx/2.1"
HOSTS = {"RUS", "ZAF"}   # exchange rates of two host economies, kept even where their BOP is absent


def get(url, csvfmt=True):
    req = urllib.request.Request(url)
    if csvfmt:
        req.add_header("Accept", "application/vnd.sdmx.data+csv;version=1.0.0")
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read().decode("utf-8")


def rows(text):
    return list(csv.DictReader(io.StringIO(text)))


def write(name, header, data):
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(data)
    print(name, len(data), "rows")


def main():
    os.makedirs(DATA, exist_ok=True)
    # Remittance credits, US$, quarterly, every economy
    t = get(f"{API}/data/IMF.STA,BOP/.CD_T.D752_S1W+D1.USD.Q?startPeriod=2005&detail=dataonly")
    out = [(r["COUNTRY"], r["INDICATOR"], r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows(t) if r["OBS_VALUE"]]
    write("raw_imf_bop_remittances.csv", ["country", "indicator", "quarter", "usd"], sorted(out))
    have = {r[0] for r in out}
    # Exchange rates, monthly averages, domestic currency per US$
    t = get(f"{API}/data/IMF.STA,ER/.XDC_USD.PA_RT.M?startPeriod=2004-01&detail=dataonly")
    out = [(r["COUNTRY"], r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows(t) if r["OBS_VALUE"] and (r["COUNTRY"] in have or r["COUNTRY"] in HOSTS)]
    write("raw_imf_er_monthly.csv", ["country", "month", "lcu_per_usd"], sorted(out))
    # Consumer prices, quarterly index
    t = get(f"{API}/data/IMF.STA,CPI/.CPI._T.IX.Q?startPeriod=2004&detail=dataonly")
    out = [(r["COUNTRY"], r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows(t) if r["OBS_VALUE"] and r["COUNTRY"] in have]
    write("raw_imf_cpi_quarterly.csv", ["country", "quarter", "cpi_index"], sorted(out))
    # GDP in US$, annual (WEO; outturn years only are used)
    t = get(f"{API}/data/IMF.RES,WEO/.NGDPD.A?startPeriod=2004&detail=dataonly")
    out = [(r["COUNTRY"], r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows(t) if r["OBS_VALUE"] and r["COUNTRY"] in have]
    write("raw_imf_weo_gdp_usd.csv", ["country", "year", "gdp_usd"], sorted(out))
    # Russia's real GDP growth (WEO), annual, to test the rouble against Russia's economy
    t = get(f"{API}/data/IMF.RES,WEO/RUS.NGDP_RPCH.A?startPeriod=2004&detail=dataonly")
    out = [(r["COUNTRY"], r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows(t) if r["OBS_VALUE"]]
    write("raw_imf_weo_russia_growth.csv", ["country", "year", "real_gdp_growth_pct"], sorted(out))
    # Crypto-based parallel exchange rate premium, monthly
    t = get(f"{API}/data/IMF.STA,WPCPER/..BIT_SHD_PT.M?detail=dataonly")
    out = [(r["COUNTRY"], r["TIME_PERIOD"], r["OBS_VALUE"]) for r in rows(t) if r["OBS_VALUE"]]
    write("raw_imf_cper_premium.csv", ["country", "month", "premium_pct"], sorted(out))
    # Country names from the BOP structure
    s = get(f"{API}/dataflow/IMF.STA/BOP/latest?references=descendants", csvfmt=False)
    m = re.search(r'<str:Codelist [^>]*id="CL_COUNTRY"(.*?)</str:Codelist>', s, re.S)
    names = dict(re.findall(r'<str:Code id="([^"]+)"[^>]*>.*?<com:Name xml:lang="en">([^<]+)<', m.group(1), re.S))
    write("raw_imf_country_names.csv", ["code", "name"], sorted((c, names[c]) for c in names if c in have))


if __name__ == "__main__":
    main()

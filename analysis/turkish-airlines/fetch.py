"""Download the primary documents and data for the Turkish Airlines deep dive.

Company documents: investor.turkishairlines.com (Turkish Airlines' investor relations site).
Macro data: IMF SDMX API (exchange rates, consumer prices).
Run: python3 analysis/turkish-airlines/fetch.py   (files go to analysis/turkish-airlines/_cache/)
Downloads use curl, as other fetch scripts on this site do.
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
os.makedirs(CACHE, exist_ok=True)
B = "https://investor.turkishairlines.com"

DOCS = [
    # historical financials workbook (2022 to 9M 2026, US$ million, IFRS)
    "/documents/thyao-historical-financials_2022-3q26_vpub.xlsx",
    # consolidated IFRS financial statements in US$ (year ends and latest interim)
    "/documents/30_09_2026-usd-ifrs-rapor.pdf",
    "/documents/raporlar/final-31_12_2025-usd-ifrs-rapor_mzasiz.pdf",
    "/documents/finansal-raporlar/31_12_2024-usd-ifrs.pdf",
    "/documents/financial-results/31_12_2023-usd-ifrs-rapor_mzasiz.pdf",
    "/documents/financial-results/31_12_2022_eng_usd.pdf",
    "/documents/financial-results/31_12_2021_eng_usd.pdf",
    "/documents/financial-results/31_12_2020_eng_usd.pdf",
    "/documents/financial-results/31_12_2019_eng_usd.pdf",
    "/documents/financial-results/31_12_2018_eng_usd.pdf",
    "/documents/financial-results/31_12_2017_eng_usd.pdf",
    "/documents/financial-results/31_12_2016_eng_usd.pdf",
    "/documents/financial-results/31_12_2015_eng_usd.pdf",
    "/documents/financial-results/31_12_2014_eng_usd.pdf",
    "/documents/30_09_2025-usd-ifrs-rapor.pdf",
    # presentations and the 3Q 2026 call transcript
    "/documents/ir-presentation-3q26.pdf",
    "/documents/3q26-earnings-presentation.pdf",
    "/documents/presentations/thyao-3q26-earnings-call-transcript.pdf",
    # traffic workbooks
    "/documents/trafik/turkish-airlines-traffic-november_2026.xlsx",
    "/documents/trafik/turkish-airlines-traffic-dec_2025.xlsx",
    "/documents/trafik/turkish-airlines-traffic-december_2023.xlsx",
    "/documents/turkish-airlines-traffic-december_2024.xlsx",
    "/documents/turkish-airlines-traffic-december-2022.xlsx",
]

IMF = "https://api.imf.org/external/sdmx/2.1/data/"
MACRO = {
    # US dollars per national currency? No: XDC_USD = national currency per US dollar, period average
    "imf_er_tur.csv": IMF + "IMF.STA,ER/TUR.XDC_USD.PA_RT.M?startPeriod=2005-01&detail=dataonly",
    "imf_cpi_tur_usa.csv": IMF + "IMF.STA,CPI/TUR+USA.CPI._T.IX.M?startPeriod=2005-01&detail=dataonly",
}

def curl(url, out, accept=None):
    cmd = ["curl", "-sL", "--fail", "--max-time", "300", "-o", out, url]
    if accept:
        cmd[1:1] = ["-H", "Accept: " + accept]
    r = subprocess.run(cmd)
    return r.returncode == 0

# market value inputs: Borsa Istanbul equity market daily bulletin (session 1) and the CBRT's indicative rates, 18 December 2026
OTHER = {
    "thb202612181.zip": "https://www.borsaistanbul.com/data/thb/2026/12/thb202612181.zip",
    "tcmb_18122026.xml": "https://www.tcmb.gov.tr/kurlar/202612/18122026.xml",
}

def main():
    only_macro = "--macro" in sys.argv
    if not only_macro:
        for d in DOCS:
            out = os.path.join(CACHE, os.path.basename(d))
            if os.path.exists(out) and os.path.getsize(out) > 1000:
                continue
            ok = curl(B + d, out)
            if ok and d.endswith((".xlsx", ".pdf")) and open(out, "rb").read(5) in (b"<!DOC", b"<html", b"\r\n<!D"):
                os.remove(out); ok = False  # the site answers a missing file with an HTML page
            print(("ok  " if ok else "FAIL"), d)
    for name, url in OTHER.items():
        out = os.path.join(CACHE, name)
        if os.path.exists(out) and os.path.getsize(out) > 1000:
            continue
        print(("ok  " if curl(url, out) else "FAIL"), name)
    for name, url in MACRO.items():
        ok = curl(url, os.path.join(CACHE, name), "application/vnd.sdmx.data+csv;version=1.0.0")
        print(("ok  " if ok else "FAIL"), name)

if __name__ == "__main__":
    main()

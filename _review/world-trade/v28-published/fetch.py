#!/usr/bin/env python3
"""Download the raw World Bank series for "Is the world really trading less, or only trading fewer goods?"

Writes, in docs/data/world-trade/:
  raw_wdi_countries.csv  one row per economy and year (1990 to 2025), one column per series,
                         for the 217 economies the World Bank lists (aggregates left out)
  raw_wdi_world.csv      one row per year, the World Bank's own "World" aggregate (WLD) of each series

Values are kept exactly as the API serves them; an empty cell means the API has no value.
Python standard library only. Run from the repository root:

    python analysis/world-trade/fetch.py             # uses analysis/world-trade/_cache/ where a file is there
    python analysis/world-trade/fetch.py --refresh   # downloads everything again (slow: one to three minutes a series)

    python analysis/world-trade/fetch.py --comtrade  # China's imports by product from UN Comtrade (added run 23)
    python analysis/world-trade/fetch.py --comtrade-exports  # China's exports by chapter and heading (added run 25)
    python analysis/world-trade/fetch.py --china     # extra China-only series (added run 25): raw_wdi_china_extra.csv
    python analysis/world-trade/fetch.py --muv       # World Bank MUV index of manufactures prices (added run 26): raw_wb_muv.csv
    python analysis/world-trade/fetch.py --reimports # China's imports from China itself (re-imports), chapters and headings
                                                     # (added run 57, revision round 1): raw_comtrade_china_reimports.csv
    python analysis/world-trade/fetch.py --assembly  # China's imports and exports of eleven electronics and car-part headings
                                                     # (added run 57, first revision): raw_comtrade_china_assembly.csv
    python analysis/world-trade/fetch.py --chem-tonnes  # tonnes of 13 chemical and plastics headings, 2013-25
                                                     # (added 20 December 2026): raw_comtrade_china_chem_tonnes.csv

Then record the fetch date in docs/data/world-trade/SOURCES.md and re-run analyse.py.
"""
import csv
import json
import os
import sys
import time
import urllib.request

SLUG = "world-trade"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, "docs", "data", SLUG)
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cache")
API = "https://api.worldbank.org/v2/{what}?format=json&per_page={n}{extra}"
YEARS = (1990, 2025)

# Series for every economy (World Development Indicators codes).
COUNTRY_SERIES = [
    "NY.GDP.MKTP.CD",     # GDP, current US$
    "NE.EXP.GNFS.CD",     # exports of goods and services, current US$ (national accounts)
    "NE.IMP.GNFS.CD",     # imports of goods and services, current US$ (national accounts)
    "NY.GDP.MKTP.KD",     # GDP, constant 2015 US$
    "NE.EXP.GNFS.KD",     # exports of goods and services, constant 2015 US$
    "NE.IMP.GNFS.KD",     # imports of goods and services, constant 2015 US$
    "TX.VAL.MRCH.CD.WT",  # merchandise exports, current US$ (WTO)
    "TM.VAL.MRCH.CD.WT",  # merchandise imports, current US$ (WTO)
    "BX.GSR.NFSV.CD",     # service exports, current US$ (balance of payments)
    "BM.GSR.NFSV.CD",     # service imports, current US$ (balance of payments)
    "TX.QTY.MRCH.XD.WD",  # merchandise export volume index, 2015 = 100 (UNCTAD)
    "TM.QTY.MRCH.XD.WD",  # merchandise import volume index, 2015 = 100 (UNCTAD)
    "SP.POP.TOTL",        # population, total (added 18 December 2026 for the size line)
    "NE.GDI.TOTL.KD",     # gross capital formation, constant 2015 US$ (added 18 December 2026, run 22)
]
# Extra series read for the World aggregate only.
WORLD_ONLY = [
    "NE.TRD.GNFS.ZS",     # trade, % of GDP
    "TG.VAL.TOTL.GD.ZS",  # merchandise trade, % of GDP
    "BG.GSR.NFSV.GD.ZS",  # trade in services, % of GDP
]


def get(what, n, extra, name):
    path = os.path.join(CACHE, name + ".json")
    if os.path.exists(path) and "--refresh" not in sys.argv:
        with open(path) as f:
            return json.load(f)
    url = API.format(what=what, n=n, extra=extra)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(url, timeout=240) as r:
                body = r.read()
            data = json.loads(body)
            if isinstance(data, list) and len(data) == 2:
                os.makedirs(CACHE, exist_ok=True)
                with open(path, "wb") as f:
                    f.write(body)
                return data
        except Exception as e:  # network errors: wait and retry
            print(f"  retry {name}: {e}")
        time.sleep(5 * (attempt + 1))
    raise SystemExit(f"could not download {name}")


def main():
    os.makedirs(DATA, exist_ok=True)
    meta = get("country", 400, "", "countries")[1]
    economies = {c["id"]: c for c in meta if c["region"]["id"] != "NA"}

    values = {}
    for s in COUNTRY_SERIES:
        print("series", s)
        rows = get(f"country/all/indicator/{s}", 20000, f"&date={YEARS[0]}:{YEARS[1]}", "all_" + s)[1]
        for r in rows:
            if r["countryiso3code"] in economies and r["value"] is not None:
                values[(r["countryiso3code"], int(r["date"]), s)] = r["value"]
    with open(os.path.join(DATA, "raw_wdi_countries.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["iso3", "economy", "region", "income_group", "year"] + COUNTRY_SERIES)
        for iso in sorted(economies):
            c = economies[iso]
            for y in range(YEARS[0], YEARS[1] + 1):
                w.writerow([iso, c["name"], c["region"]["value"], c["incomeLevel"]["value"], y]
                           + [repr_value(values.get((iso, y, s))) for s in COUNTRY_SERIES])

    world = {}
    for s in COUNTRY_SERIES + WORLD_ONLY:
        print("world", s)
        rows = get(f"country/WLD/indicator/{s}", 100, "", "wld_" + s)[1]
        for r in rows:
            if r["value"] is not None:
                world[(int(r["date"]), s)] = r["value"]
    with open(os.path.join(DATA, "raw_wdi_world.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year"] + COUNTRY_SERIES + WORLD_ONLY)
        for y in range(1960, YEARS[1] + 1):
            row = [repr_value(world.get((y, s))) for s in COUNTRY_SERIES + WORLD_ONLY]
            if any(row):
                w.writerow([y] + row)
    print("wrote raw_wdi_countries.csv and raw_wdi_world.csv")


# UN Comtrade, public preview API (no key; one year per call): China's goods imports as China reports them,
# every HS chapter, and the largest raw materials at six digits with their weight.
COMTRADE = ("https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=156&period={y}"
            "&partnerCode=0&cmdCode={c}&flowCode=M")
CT_HS6 = "260111,260300,270900,270112,271111,120190"   # iron ore, copper ore, crude oil, coal, LNG, soya beans
# Added run 24: headings moved or watched across the HS 2022 edition (display modules 9013 -> 8524), chip-making
# tools (8486), integrated circuits (8542), cars (8703, with units), polyethylene (3901). Added run 25: computers (8471)
# and their parts (8473), which carry the 2023-25 rise in machinery imports.
CT_HS4 = "3901,8471,8473,8486,8524,8542,8703,9013"
CT_YEARS = range(2005, 2026)


def comtrade(flow="M"):
    out = []
    for y in CT_YEARS:
        for tag, codes in (("ag2", "AG2"), ("hs6", CT_HS6), ("hs4", CT_HS4)) if flow == "M" else (("ag2", "AG2"), ("hs4", CT_HS4)):
            path = os.path.join(CACHE, f"comtrade_{tag}_{y}.json" if flow == "M" else f"comtrade_{flow}_{tag}_{y}.json")
            if not os.path.exists(path) or "--refresh" in sys.argv:
                for attempt in range(4):
                    try:
                        with urllib.request.urlopen(COMTRADE.format(y=y, c=codes).replace("flowCode=M", f"flowCode={flow}"), timeout=120) as r:
                            body = r.read()
                        if json.loads(body).get("data") is not None:
                            os.makedirs(CACHE, exist_ok=True)
                            with open(path, "wb") as f:
                                f.write(body)
                            break
                    except Exception as e:
                        print(f"  retry comtrade {tag} {y}: {e}")
                    time.sleep(3 * (attempt + 1))
                else:
                    raise SystemExit(f"could not download comtrade {tag} {y}")
                time.sleep(1)
            with open(path) as f:
                for r in json.load(f)["data"]:
                    out.append([y, r["cmdCode"], r["classificationCode"], repr_value(r["primaryValue"]),
                                repr_value(r["netWgt"]), repr_value(r["altQty"]), r["altQtyUnitCode"],
                                repr_value(r["qty"]), r["qtyUnitCode"]])
    out.sort(key=lambda r: (r[0], len(r[1]), r[1]))
    name = "raw_comtrade_china_imports.csv" if flow == "M" else "raw_comtrade_china_exports.csv"
    with open(os.path.join(DATA, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "hs_code", "hs_edition", "value_usd", "net_weight_kg", "alt_qty", "alt_qty_unit_code",
                    "qty", "qty_unit_code"])
        w.writerows(out)
    print("wrote", name, len(out), "rows")


# Added run 25 (v15): China-only series, one small call each, written to raw_wdi_china_extra.csv.
CHINA_EXTRA = [
    "NE.GDI.FTOT.CD",     # gross fixed capital formation, current US$
    "NV.IND.MANF.CD",     # manufacturing, value added, current US$
    "TM.UVI.MRCH.XD.WD",  # import unit value index, 2015 = 100 (UNCTAD)
    "TX.UVI.MRCH.XD.WD",  # export unit value index, 2015 = 100 (UNCTAD)
]


def china_extra():
    vals, upd = {}, {}
    for s in CHINA_EXTRA:
        print("china", s)
        d = get(f"country/CHN/indicator/{s}", 100, f"&date={YEARS[0]}:{YEARS[1]}", "chn_" + s)
        upd[s] = d[0].get("lastupdated")
        for r in d[1]:
            if r["value"] is not None:
                vals[(int(r["date"]), s)] = r["value"]
    with open(os.path.join(DATA, "raw_wdi_china_extra.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year"] + CHINA_EXTRA)
        for y in range(YEARS[0], YEARS[1] + 1):
            w.writerow([y] + [repr_value(vals.get((y, s))) for s in CHINA_EXTRA])
    print("wrote raw_wdi_china_extra.csv; last updated:", upd)


MUV_URL = ("https://thedocs.worldbank.org/en/doc/74e8be41ceb20fa0da750cda2f6b9e4e-0050012026/related/"
           "CMO-Historical-Data-Annual.xlsx")    # the Pink Sheet's annual file, as linked from datacatalog.worldbank.org/search/dataset/0037798


def muv():
    """The Manufactures Unit Value index (2010 = 100) from the Pink Sheet's sheet "Annual Indices (Real)",
    column "Deflator MUV Index". Read with the standard library: an .xlsx file is a zip of XML parts."""
    import re
    import zipfile
    import xml.etree.ElementTree as ET
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, "CMO-Historical-Data-Annual.xlsx")
    if not os.path.exists(path) or "--refresh" in sys.argv:
        # thedocs.worldbank.org serves curl but answers 403 to Python's urllib (as federalreserve.gov does for the
        # dollar piece): save the file with curl and parse the saved copy. The client's name is not changed.
        import subprocess
        subprocess.run(["curl", "-s", "-f", "-m", "120", "-o", path, MUV_URL], check=True)
    z = zipfile.ZipFile(path)
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
          "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
    shared = [("".join(t.text or "" for t in si.iter(f"{{{ns['m']}}}t")))
              for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall("m:si", ns)]
    book = ET.fromstring(z.read("xl/workbook.xml"))
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    sheet = next(s for s in book.find("m:sheets", ns) if s.get("name") == "Annual Indices (Real)")
    target = rels[sheet.get(f"{{{ns['r']}}}id")].lstrip("/")
    xml = ET.fromstring(z.read(target if target.startswith("xl/") else "xl/" + target))

    def cells(row):
        out = {}
        for c in row.findall("m:c", ns):
            col = re.match(r"[A-Z]+", c.get("r")).group()
            v = c.find("m:v", ns)
            if v is not None:
                out[col] = shared[int(v.text)] if c.get("t") == "s" else v.text
        return out

    rows = [cells(r) for r in xml.iter(f"{{{ns['m']}}}row")]
    col = next(k for r in rows for k, v in r.items() if "MUV" in str(v))
    out = [(int(float(r["A"])), r[col]) for r in rows if r.get("A", "").replace(".", "").isdigit() and col in r]
    with open(os.path.join(DATA, "raw_wb_muv.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "muv_index_2010_100"])
        w.writerows(out)
    print("wrote raw_wb_muv.csv:", out[0], "to", out[-1])


# Added run 57 (first revision): headings that separate "assembly moved abroad" from "China makes the parts".
# Parts and components China imports for assembly, and the assembled goods it exports, both flows, 2013 to 2025.
CT_ASSEMBLY = "8504,8507,8517,8528,8529,8532,8533,8534,8536,8541,8708"
CT_ASSEMBLY_YEARS = range(2013, 2026)


def assembly():
    out = []
    for flow in ("M", "X"):
        for y in CT_ASSEMBLY_YEARS:
            path = os.path.join(CACHE, f"comtrade_assembly_{flow}_{y}.json")
            if not os.path.exists(path) or "--refresh" in sys.argv:
                for attempt in range(4):
                    try:
                        url = COMTRADE.format(y=y, c=CT_ASSEMBLY).replace("flowCode=M", f"flowCode={flow}")
                        with urllib.request.urlopen(url, timeout=120) as r:
                            body = r.read()
                        if json.loads(body).get("data") is not None:
                            os.makedirs(CACHE, exist_ok=True)
                            with open(path, "wb") as f:
                                f.write(body)
                            break
                    except Exception as e:
                        print(f"  retry comtrade assembly {flow} {y}: {e}")
                    time.sleep(3 * (attempt + 1))
                else:
                    raise SystemExit(f"could not download comtrade assembly {flow} {y}")
                time.sleep(1.5)
            with open(path) as f:
                for r in json.load(f)["data"]:
                    out.append([y, flow, r["cmdCode"], r["classificationCode"], repr_value(r["primaryValue"]),
                                repr_value(r["netWgt"]), repr_value(r["qty"]), r["qtyUnitCode"]])
    out.sort(key=lambda r: (r[1], r[0], r[2]))
    with open(os.path.join(DATA, "raw_comtrade_china_assembly.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "flow", "hs_code", "hs_edition", "value_usd", "net_weight_kg", "qty", "qty_unit_code"])
        w.writerows(out)
    print("wrote raw_comtrade_china_assembly.csv", len(out), "rows")


# Added run 57 (revision round 1): China's imports with China itself as the partner (goods made in China that come back,
# mostly through bonded zones), every chapter and the headings the page uses, 2005 to 2025.
CT_REIMP = ("https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=156&period={y}"
            "&partnerCode=156&cmdCode={c}&flowCode=M")
CT_REIMP_HS4 = CT_HS4 + "," + CT_ASSEMBLY


def reimports():
    out = []
    for y in CT_YEARS:
        for tag, codes in (("ag2", "AG2"), ("hs4", CT_REIMP_HS4)):
            path = os.path.join(CACHE, f"comtrade_reimp_{tag}_{y}.json")
            if not os.path.exists(path) or "--refresh" in sys.argv:
                for attempt in range(5):
                    try:
                        with urllib.request.urlopen(CT_REIMP.format(y=y, c=codes), timeout=120) as r:
                            body = r.read()
                        if json.loads(body).get("data") is not None:
                            os.makedirs(CACHE, exist_ok=True)
                            with open(path, "wb") as f:
                                f.write(body)
                            break
                    except Exception as e:
                        print(f"  retry comtrade reimports {tag} {y}: {e}")
                    time.sleep(4 * (attempt + 1))
                else:
                    raise SystemExit(f"could not download comtrade reimports {tag} {y}")
                time.sleep(1.5)
            with open(path) as f:
                for r in json.load(f)["data"]:
                    out.append([y, r["cmdCode"], r["classificationCode"], repr_value(r["primaryValue"])])
    out.sort(key=lambda r: (r[0], len(r[1]), r[1]))
    with open(os.path.join(DATA, "raw_comtrade_china_reimports.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "hs_code", "hs_edition", "value_usd"])
        w.writerows(out)
    print("wrote raw_comtrade_china_reimports.csv", len(out), "rows")


# Added 20 December 2026 (revision round 5): tonnes of China's main imported organic chemicals and plastics, so the
# chemicals case is judged on volumes, not dollars. Headings: 2901 acyclic hydrocarbons (ethylene, propylene),
# 2902 cyclic hydrocarbons (p-xylene, benzene, styrene), 2903 halogenated hydrocarbons, 2905 acyclic alcohols (methanol,
# ethylene glycol), 2907 phenols, 2909 ethers, 2917 polycarboxylic acids (terephthalic acid), 2926 nitriles, 290243
# p-xylene; 3901-3903 and 3907 the main plastics in primary forms. Imports from the world (partner 0), 2013 to 2025.
CT_CHEM = "2901,2902,2903,2905,2907,2909,2917,2926,290243,3901,3902,3903,3907"


def chem_tonnes():
    out = []
    for y in range(2013, 2026):
        path = os.path.join(CACHE, f"comtrade_chemt_{y}.json")
        if not os.path.exists(path) or "--refresh" in sys.argv:
            for attempt in range(5):
                try:
                    with urllib.request.urlopen(COMTRADE.format(y=y, c=CT_CHEM), timeout=120) as r:
                        body = r.read()
                    if json.loads(body).get("data") is not None:
                        os.makedirs(CACHE, exist_ok=True)
                        with open(path, "wb") as f:
                            f.write(body)
                        break
                except Exception as e:
                    print(f"  retry comtrade chem tonnes {y}: {e}")
                time.sleep(4 * (attempt + 1))
            else:
                raise SystemExit(f"could not download comtrade chem tonnes {y}")
            time.sleep(1.5)
        with open(path) as f:
            for r in json.load(f)["data"]:
                out.append([y, r["cmdCode"], r["classificationCode"], repr_value(r["primaryValue"]),
                            repr_value(r["netWgt"]), repr_value(r["qty"]), r["qtyUnitCode"], r.get("isNetWgtEstimated", "")])
    out.sort(key=lambda r: (r[0], r[1]))
    with open(os.path.join(DATA, "raw_comtrade_china_chem_tonnes.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "hs_code", "hs_edition", "value_usd", "net_weight_kg", "qty", "qty_unit_code", "net_weight_estimated"])
        w.writerows(out)
    print("wrote raw_comtrade_china_chem_tonnes.csv", len(out), "rows")


def repr_value(v):
    return "" if v is None else repr(v)


if __name__ == "__main__":
    if "--comtrade-exports" in sys.argv:     # added run 25: China's exports, every chapter and the eight headings
        comtrade("X")
    elif "--comtrade" in sys.argv:
        comtrade()
    elif "--china" in sys.argv:
        china_extra()
    elif "--reimports" in sys.argv:
        reimports()
    elif "--assembly" in sys.argv:
        assembly()
    elif "--chem-tonnes" in sys.argv:
        chem_tonnes()
    elif "--muv" in sys.argv:
        muv()
    else:
        main()

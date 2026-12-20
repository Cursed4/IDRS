"""Fetch monthly imports of memory chips (HS 854232, "electronic integrated circuits: memories") by Japan and the
United States from the UN Comtrade public preview API (no key; one period per call), as reported by each country's
customs. Value in US dollars and quantity in units (number of items) let a unit value be computed.
Usage: python3 analysis/xiaomi/fetch_memory.py   # writes docs/data/xiaomi/raw_comtrade_memory_imports.csv
"""
import csv, json, os, time, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, "_cache", "comtrade")
OUT = os.path.join(ROOT, "docs", "data", "xiaomi", "raw_comtrade_memory_imports.csv")
URL = ("https://comtradeapi.un.org/public/v1/preview/C/M/HS?reporterCode=%d&period=%s&partnerCode=0"
       "&cmdCode=854232&flowCode=M")
REPORTERS = {392: "Japan", 842: "United States"}
os.makedirs(CACHE, exist_ok=True)


def get(rep, per):
    path = os.path.join(CACHE, "%d_%s.json" % (rep, per))
    if not os.path.exists(path):
        for attempt in range(5):
            try:
                req = urllib.request.Request(URL % (rep, per), headers={"User-Agent": "Mozilla/5.0 (research; IDRS)"})
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = r.read()
                break
            except Exception as e:  # 429 when called too fast: wait and retry
                time.sleep(5 * (attempt + 1))
        else:
            raise SystemExit("failed %d %s" % (rep, per))
        open(path, "wb").write(data)
        time.sleep(1.2)
    return json.load(open(path))


def main():
    rows = []
    for rep, name in REPORTERS.items():
        for y in range(2020, 2027):
            for m in range(1, 13):
                per = "%d%02d" % (y, m)
                if per > "202610":
                    continue
                d = get(rep, per)
                for x in d.get("data", []):
                    rows.append({"reporter": name, "period": "%d-%02d" % (y, m), "value_usd": x["primaryValue"],
                                 "quantity_units": x.get("qty"), "qty_unit_code": x.get("qtyUnitCode"),
                                 "qty_estimated": x.get("isQtyEstimated"), "net_weight_kg": x.get("netWgt")})
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print(len(rows), "rows")


if __name__ == "__main__":
    main()

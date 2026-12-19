#!/usr/bin/env python3
"""Download the ECB's table of key interest rates (the official page) and save the deposit facility rate with the
date each change takes effect, so a change that is announced but not yet in force (and so not yet in the daily
FM series) can be quoted from a saved file.

    python3 analysis/variable-rate-mortgages/fetch_key_rates.py <slug> [<slug> ...]

writes docs/data/<slug>/raw_ecb_key_rates_page.csv for each slug. Standard library only."""
import csv, html, os, re, sys, urllib.request, datetime as dt

URL = "https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html"
MON = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def rows():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (research data download)"})
    s = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    t = s[s.find("<table"):s.find("</table>")]
    out, year = [], None
    for r in re.findall(r"<tr.*?</tr>", t, re.S):
        c = [html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", r, re.S)]
        if len(c) < 3:
            continue
        if re.fullmatch(r"\d{4}", c[0]):
            year = int(c[0])
        m = re.fullmatch(r"(\d{1,2}) (\w{3})\.?", c[1])
        if not (m and year and re.fullmatch(r"-?\d+(\.\d+)?", c[2])):
            continue
        out.append({"effective_date": dt.date(year, MON[m.group(2)[:3]], int(m.group(1))).isoformat(),
                    "deposit_facility_rate": c[2]})
    assert out, "no rows parsed"
    return sorted(out, key=lambda r: r["effective_date"])


if __name__ == "__main__":
    data = rows()
    for slug in sys.argv[1:]:
        p = os.path.join(ROOT, "docs", "data", slug, "raw_ecb_key_rates_page.csv")
        with open(p, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["effective_date", "deposit_facility_rate"])
            w.writeheader(); w.writerows(data)
        print(p, len(data), "rows, last", data[-1])

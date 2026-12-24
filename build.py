#!/usr/bin/env python3
"""Build the IDRS site. Python standard library only.

    python build.py                 build published pieces into docs/
    python build.py --drafts --out _preview
    python build.py --draft <slug> --out _preview   (published pieces plus that one draft)
                                    build everything, drafts included, into _preview/
    python build.py --check         build, then run the automatic checks (links, data, leftover text)

Safety: the build refuses to write into docs/ until at least one piece has `status: published`,
so the holding page stays in place and the site never goes live empty.

Sources:  content/ (pieces), templates/ (HTML parts and assets), docs/data/ (CSV files, kept in place),
          content/pages/ (about page text), site.json (site settings).
"""
import csv
import datetime as dt
import html
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = json.load(open(os.path.join(ROOT, "site.json"), encoding="utf-8"))
DATA_DIR = os.path.join(ROOT, "docs", "data")
KINDS = {"analyses": "Analysis", "companies": "Company deep dive"}
MINUS = "−"


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def esc(s):
    return html.escape(str(s), quote=True)


def tpl(name, **kw):
    out = read(os.path.join(ROOT, "templates", name))
    for k, v in kw.items():
        out = out.replace("{{" + k + "}}", v)
    return out


# ---------------------------------------------------------------- dates

def parse_date(s):
    return dt.date.fromisoformat(s.strip()) if s and s.strip() else None


def fmt_date(d, year=True):
    return f"{d.day} {d.strftime('%b')}" + (f" {d.year}" if year else "")


def fmt_date_long(d):
    return f"{d.day} {d.strftime('%B')}"


# ---------------------------------------------------------------- pieces

def parse_piece(path):
    text = read(path)
    meta, body = {}, text
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        for line in fm.strip().splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
    return meta, body.strip()


class Piece:
    def __init__(self, section, slug):
        self.section, self.slug = section, slug
        self.dir = os.path.join(ROOT, "content", section, slug)
        self.meta, self.body = parse_piece(os.path.join(self.dir, "piece.md"))
        self.kind = KINDS[section]
        self.url = f"{section}/{slug}/"
        self.values = self._json("values.json", {})
        self.charts = self._json("charts.json", {})
        self.company = self._json("company.json", None)
        self.published = parse_date(self.meta.get("published"))
        self.revised = parse_date(self.meta.get("revised"))
        self.is_published = self.meta.get("status") == "published" and self.published is not None
        for k in ("title", "standfirst", "summary", "claim", "evidence", "objection", "reply", "disproof"):
            if not self.meta.get(k):
                raise SystemExit(f"{section}/{slug}: front matter is missing '{k}'")

    def _json(self, name, default):
        p = os.path.join(self.dir, name)
        return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default

    @property
    def last_change(self):
        return max(d for d in (self.published, self.revised, dt.date.min) if d)

    @property
    def order(self):
        """Newest change first when sorted in reverse. Dates carry no time of day: on a shared date the run
        number (front matter "run: N") decides; without it, a revision of an older piece counts as later than a
        first publication."""
        later = 1 if self.revised and self.published and self.revised > self.published and self.revised == self.last_change else 0
        # optional "run: N" in the front matter breaks ties between pieces published or revised on the same day
        run = int(self.meta.get("run", 0) or 0)
        # the run number, where given, decides first: a later run published or revised later in the day
        return (self.last_change, run, later, self.slug)

    def fill(self, s):
        """Replace {{v:key}} with a value computed by the analysis script (values.json)."""
        def rep(m):
            key = m.group(1)
            if key not in self.values:
                raise SystemExit(f"{self.section}/{self.slug}: value '{key}' is not in values.json")
            return str(self.values[key])
        return re.sub(r"\{\{v:([\w.\-]+)\}\}", rep, s)

    def m(self, key, default=""):
        return self.fill(self.meta.get(key, default))

    def chart(self, cid):
        for c in self.charts.get("charts", []):
            if c["id"] == cid:
                return c
        raise SystemExit(f"{self.section}/{self.slug}: chart '{cid}' is not in charts.json")

    @property
    def lead_chart(self):
        cs = self.charts.get("charts", [])
        if not cs:
            return None
        return self.chart(self.charts.get("lead", cs[0]["id"]))


def load_pieces(drafts):
    out = []
    for section in KINDS:
        base = os.path.join(ROOT, "content", section)
        if not os.path.isdir(base):
            continue
        for slug in sorted(os.listdir(base)):
            if os.path.exists(os.path.join(base, slug, "piece.md")):
                p = Piece(section, slug)
                if p.is_published or (drafts is True) or (isinstance(drafts, str) and slug == drafts):
                    out.append(p)
    out.sort(key=lambda p: p.order, reverse=True)
    return out


# ---------------------------------------------------------------- data and charts

def load_csv(slug, name):
    path = os.path.join(DATA_DIR, slug, name)
    if not os.path.exists(path):
        raise SystemExit(f"data file missing: docs/data/{slug}/{name}")
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def num(s):
    s = (s or "").strip()
    if s in ("", ".", "NA", "NaN", "nan", ".."):
        return None
    return float(s)


def fmt_num(v, f=None):
    f = f or {}
    dec = f.get("dec", 1)
    s = f"{abs(v):,.{dec}f}" if f.get("thousands") else f"{abs(v):.{dec}f}"
    sign = MINUS if v < 0 and float(s.replace(",", "")) != 0 else ("+" if f.get("plus") and v > 0 else "")
    return sign + f.get("prefix", "") + s + f.get("suffix", "")


def chart_spec(piece, c):
    rows = load_csv(piece.slug, c["file"])
    spec = {"type": c.get("type", "line"), "x": [r[c["x"]] for r in rows], "series": []}
    for s in c["series"]:
        item = {"name": s["name"], "values": [num(r[s["col"]]) for r in rows]}
        if "style" in s:
            item["style"] = s["style"]
        if s.get("step"):  # drawn as steps: a change of level shows as a vertical rise at the new point, not a ramp
            item["step"] = True
        if "fmt" in s:  # a series' own number format for its labels (two decimals for a share beside a premium)
            item["fmt"] = s["fmt"]
        if s.get("noEnd"):  # no end label on wide screens: the series ends where others begin (reported years before scenarios)
            item["noEnd"] = True
        spec["series"].append(item)
    if c.get("xm"):  # shorter category labels for phones
        spec["xm"] = [r[c["xm"]] for r in rows]
    if c.get("xl"):  # line charts of a dozen points or fewer: a name for each point on the axis ("H1 2024")
        spec["xl"] = [r[c["xl"]] for r in rows]
    for k in ("yfmt", "ybase", "ymin", "ymax", "highlight", "labels", "marks", "horizontal", "labelBars"):
        if k in c:
            spec[k] = c[k]
    if c.get("labels"):  # a label's own text may quote a computed value
        spec["labels"] = [{k: (piece.fill(v) if isinstance(v, str) else v) for k, v in l.items()} for l in c["labels"]]
    if c.get("bands"):
        spec["bands"] = [{k: (piece.fill(v) if isinstance(v, str) else v) for k, v in b.items()} for b in c["bands"]]
    if c.get("refs"):  # reference lines: "y" is a number or a {{v:key}} from values.json; the label may quote values
        def refy(y):
            return y if isinstance(y, (int, float)) else float(piece.fill(y).replace(MINUS, "-").replace("+", "").replace(",", "").rstrip("%"))
        spec["refs"] = [{"y": refy(r["y"]), "label": piece.fill(r.get("label", ""))} for r in c["refs"]]
    if c.get("groups"):  # bar charts: [{"start": index of the group's first bar, "label": name}]
        spec["groups"] = [{"start": int(g["start"]), "label": piece.fill(g["label"])} for g in c["groups"]]
    return spec


def describe(piece, c, spec):
    """Text description for screen readers, computed from the data."""
    parts = [piece.fill(c["alt"]).rstrip(".") + "."] if c.get("alt") else []
    f = spec.get("yfmt")
    xs = spec["xl"] if spec.get("xl") and len(spec["xl"]) == len(spec["x"]) else spec["x"]   # name points as the axis does ("H1 2024")
    for s in spec["series"]:
        pts = [(x, v) for x, v in zip(xs, s["values"]) if v is not None]
        if not pts:
            continue
        lo, hi = min(pts, key=lambda p: p[1]), max(pts, key=lambda p: p[1])
        if spec["type"] == "bar":
            if spec.get("groups") and s is spec["series"][0]:
                gs = spec["groups"]
                parts.append("Bars in " + str(len(gs)) + " groups: " + "; ".join(
                    f"{g['label']}, {xs[g['start']].split('|')[0]} to {xs[(gs[i + 1]['start'] if i + 1 < len(gs) else len(xs)) - 1].split('|')[0]}" for i, g in enumerate(gs)) + ".")
            parts.append(f"{s['name']}: " + "; ".join(f"{x.replace('|', ', ')} {fmt_num(v, f)}" for x, v in pts[:30]) + ("." if len(pts) <= 30 else f"; and {len(pts) - 30} more in the data file."))
        else:
            def when(v):
                # every period that shows the same rounded value: a tie at the shown precision is not one period
                ts = [x for x, w in pts if fmt_num(w, f) == fmt_num(v, f)]
                if len(ts) == 1:
                    return f"in {ts[0]}"
                if len(ts) <= 3:   # name each period ("in 2012 and 2022")
                    return "in " + ", ".join(ts[:-1]) + " and " + ts[-1]
                ix = [i for i, (x, w) in enumerate(pts) if fmt_num(w, f) == fmt_num(v, f)]
                if ix[-1] - ix[0] == len(ix) - 1:   # a run of consecutive periods
                    return f"in {len(ts)} periods from {ts[0]} to {ts[-1]}"
                return f"in {len(ts)} periods, the first {ts[0]} and the last {ts[-1]}"   # not a run: say so
            parts.append(f"{s['name']}: {fmt_num(pts[0][1], f)} in {pts[0][0]}, {fmt_num(pts[-1][1], f)} in {pts[-1][0]}; "
                         f"lowest {fmt_num(lo[1], f)} {when(lo[1])}, highest {fmt_num(hi[1], f)} {when(hi[1])}.")
    for r in spec.get("refs") or []:
        parts.append(f"Dashed reference line at {fmt_num(r['y'], f)}" + (f": {r['label']}." if r.get("label") else "."))
    return " ".join(parts)


KEY_COLOR = ["#14213D", "#7A1F2B", "#8E5560", "#55636B"]   # style 3: slate-blue line (#7A869F), slate text for contrast
# the phone legend draws each line series as it is drawn in the chart: its colour, dash and end marker
KEY_LINE = [("#14213D", "", "square"), ("#7A1F2B", "", "circle"), ("#8E5560", "4 3", "diamond"), ("#7A869F", "4 3", "triangle")]


def key_glyph(st):
    c, dash, mk = KEY_LINE[st % len(KEY_LINE)]
    d = f' stroke-dasharray="{dash}"' if dash else ""
    m = {"square": f'<rect x="19" y="2" width="7" height="7" fill="{c}"/>',
         "circle": f'<circle cx="22.5" cy="5.5" r="3.6" fill="{c}"/>',
         "diamond": f'<path d="M22.5 1L27 5.5L22.5 10L18 5.5Z" fill="{c}"/>',
         "triangle": f'<path d="M22.5 1L27 9.5L18 9.5Z" fill="{c}"/>'}[mk]
    return (f'<svg class="kg" width="28" height="11" viewBox="0 0 28 11" aria-hidden="true">'
            f'<line x1="0" x2="20" y1="5.5" y2="5.5" stroke="{c}" stroke-width="2.5"{d}/>{m}</svg>')


def figure_html(piece, c, root, level="h2", extra_class=""):
    spec = chart_spec(piece, c)
    cid = f"c-{c['id']}"
    key = ""
    if spec["type"] == "bar" and len(spec["series"]) > 1:
        colors = ["#14213D", "#7A869F"]
        key = "".join(f'<span class="sq" style="color:{colors[i % 2]}"><em>{esc(s["name"])}</em></span>' for i, s in enumerate(spec["series"]))
    elif spec["type"] != "bar":
        for i, s in enumerate(spec["series"]):
            st = s.get("style", i % 4)
            last = next((v for v in reversed(s["values"]) if v is not None), None)
            val = f' <b>{esc(fmt_num(last, spec.get("yfmt")))}</b>' if last is not None else ""
            key += f'<span class="g" style="color:{KEY_COLOR[st]}">{key_glyph(st)}{esc(s["name"])}{val}</span>'
    data_json = json.dumps(spec, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")
    hcls = "" if level == "h2" else ' class="ct"'
    return (
        f'<figure class="chart {extra_class}" data-chart>\n'
        f'  <{level}{hcls} id="{cid}-h">{esc(piece.fill(c["title"]))}</{level}>\n'
        f'  <p class="sub">{esc(piece.fill(c["sub"]))}</p>\n'
        f'  <p class="key" aria-hidden="true">{key}</p>\n'
        f'  <svg role="img" aria-labelledby="{cid}-h {cid}-d"><desc id="{cid}-d">{esc(describe(piece, c, spec))}</desc></svg>\n'
        f'  <script type="application/json">{data_json}</script>\n'
        f'  <figcaption><span>Source: {esc(piece.fill(c["source"]))}</span>'
        f'<a href="{root}data/{piece.slug}/{esc(c["file"])}" download>Download the data (CSV)</a></figcaption>\n'
        f'</figure>'
    )


def sparkline(piece):
    sp = piece.charts.get("spark")
    if not sp:
        return ""
    rows = load_csv(piece.slug, sp["file"])
    pts = [(r[sp["x"]], num(r[sp["col"]])) for r in rows]
    pts = [p for p in pts if p[1] is not None]
    vals = [v for _, v in pts]
    mn, mx = min(vals), max(vals)
    rng = (mx - mn) or 1
    yy = lambda q: 36 - (q - mn) * 30 / rng
    n = len(pts)
    poly = " ".join(f"{i * 272 / (n - 1):.1f},{yy(v):.1f}" for i, (_, v) in enumerate(pts))
    cross = mn < 0 < mx
    zero = (f'<line x1="0" x2="280" y1="{yy(0):.1f}" y2="{yy(0):.1f}" stroke="#55636B" stroke-width="1" '
            f'stroke-dasharray="3 3" vector-effect="non-scaling-stroke"/>') if cross else ""
    f = sp.get("fmt", {})
    y0, y1 = pts[0][0][:4], pts[-1][0][:4]
    return (
        '<div class="spark"><svg viewBox="0 0 280 40" preserveAspectRatio="none" aria-hidden="true">' + zero +
        f'<polyline fill="none" stroke="#14213D" stroke-width="1.5" vector-effect="non-scaling-stroke" points="{poly}"/>'
        f'<circle cx="272" cy="{yy(vals[-1]):.1f}" r="3.5" fill="#7A1F2B"/></svg>'
        f'<p class="yrs" aria-hidden="true"><span>{esc(y0)}</span><span>{esc(y1)}</span></p>'
        f'<p><span>{esc(sp["name"])}{" (dashed: zero)" if cross else ""}</span>'
        f'<b>{esc(fmt_num(vals[-1], f))} in {esc(y1)}, from {esc(fmt_num(vals[0], f))} in {esc(y0)}</b></p></div>'
    )


# ---------------------------------------------------------------- markdown (small subset)

def inline(s):
    s = esc(s)
    # keep number ranges and negative numbers whole on narrow screens: a word joiner (U+2060) after the dash of
    # "2006–08" and after a minus sign ("−€483m"), so neither breaks at the end of a line
    s = re.sub(r"(?<=\d)–(?=\d)", "–\u2060", s)
    s = re.sub(r"−(?=\S)", "−\u2060", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"<em>\1</em>", s)
    return s


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def markdown(text, piece=None, root=""):
    """Supports: ## and ### headings, paragraphs, - and 1. lists, pipe tables, links, bold, italic,
    {{chart:id}} on its own line, '> ' for a marked hypothesis paragraph, and '+++ Summary' ... '+++' for a fold-out block."""
    if piece:
        text = piece.fill(text)
    out, prose_open = [], False

    def open_prose():
        nonlocal prose_open
        if not prose_open:
            out.append('<div class="prose">')
            prose_open = True

    def close_prose():
        nonlocal prose_open
        if prose_open:
            out.append("</div>")
            prose_open = False

    blocks = re.split(r"\n\s*\n", text.strip())
    for b in blocks:
        lines = [l.rstrip() for l in b.strip().splitlines()]
        if not lines or not lines[0]:
            continue
        first = lines[0]
        mchart = re.fullmatch(r"\{\{chart:([\w\-]+)\}\}", first.strip())
        if first.startswith("+++ ") and len(lines) == 1:
            # a fold-out block: "+++ Summary" on its own opens it, "+++" on its own closes it (native <details>, no script)
            close_prose()
            out.append(f'<details class="more"><summary>{inline(first[4:])}</summary>')
            continue
        if first.strip() == "+++":
            close_prose()
            out.append("</details>")
            continue
        if mchart and piece:
            close_prose()
            out.append(figure_html(piece, piece.chart(mchart.group(1)), root, level="h3", extra_class="body-fig"))
        elif first.startswith("### "):
            open_prose()
            out.append(f"<h3>{inline(first[4:])}</h3>")
        elif first.startswith("## "):
            open_prose()
            out.append(f'<h2 id="{slugify(first[3:])}">{inline(first[3:])}</h2>')
        elif all(re.match(r"\s*[-*] ", l) for l in lines):
            open_prose()
            out.append("<ul>" + "".join(f"<li>{inline(re.sub(r'^\s*[-*] ', '', l))}</li>" for l in lines) + "</ul>")
        elif all(re.match(r"\s*\d+\. ", l) for l in lines):
            open_prose()
            out.append("<ol>" + "".join(f"<li>{inline(re.sub(r'^\s*\d+\. ', '', l))}</li>" for l in lines) + "</ol>")
        elif first.startswith("|") and len(lines) > 2:
            close_prose()
            cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
            head, align = cells(lines[0]), cells(lines[1])
            cls = [' class="n"' if a.endswith(":") else "" for a in align]
            def tr(l):
                cs = cells(l)
                if len(cs) > 1 and cs[0] and not any(cs[1:]):  # a label with every other cell empty is a group heading
                    return f'<tr class="grp"><th colspan="{len(head)}" scope="rowgroup">{inline(cs[0].strip("*"))}</th></tr>'
                # a short row label ("Q2–Q3 25", "Jan–Sep 2025") is kept on one line: on phones it broke at the dash
                cell = lambda i, c: f'<span class="nb">{inline(c)}</span>' if i == 0 and len(c) <= 16 and "[" not in c else inline(c)
                return "<tr>" + "".join(f"<td{cls[i] if i < len(cls) else ''}>{cell(i, c)}</td>" for i, c in enumerate(cs)) + "</tr>"
            rows = "".join(tr(l) for l in lines[2:])
            narrow = " narrow" if len(head) <= 3 and all(a.endswith(":") for a in align[1:]) else ""  # few numeric columns: keep to the text width
            # five or more year columns ("FY21" or "2021"): the narrowest phones leave out the second-earliest year and say so (site.css)
            years = " years" if len(head) >= 6 and all(re.match(r"^(FY)?\d{2,4}$", h) for h in head[1:]) else ""
            out.append(f'<div class="tbl{narrow}{years}"><table><thead><tr>' + "".join(f'<th scope="col"{cls[i]}>{inline(h)}</th>' for i, h in enumerate(head)) + f"</tr></thead><tbody>{rows}</tbody></table></div>")
        elif first.startswith("^ "):
            # a note under a table or chart ("^ " in piece.md): caption style, outside the reading column's body text
            close_prose()
            out.append('<p class="tnote">' + inline(" ".join(l.strip() for l in lines)[2:]) + "</p>")
        elif first.startswith("> "):
            open_prose()
            out.append('<p class="hyp">' + inline(" ".join(l.lstrip("> ").strip() for l in lines)) + "</p>")
        else:
            open_prose()
            out.append("<p>" + inline(" ".join(l.strip() for l in lines)) + "</p>")
    close_prose()
    return "\n".join(out)


def plain(md_text):
    s = re.sub(r"\{\{chart:[\w\-]+\}\}", "", md_text)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"^\|[-:| ]+\|$", "", s, flags=re.M)
    s = re.sub(r"^\^ ", "", s, flags=re.M)
    s = re.sub(r"^\+\+\+ ?", "", s, flags=re.M)
    s = re.sub(r"[*#>|]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------- shared parts

def header(root, current, home):
    cur = {f"cur_{k}": (' aria-current="page"' if current == k else "") for k in ("analyses", "companies", "data", "about")}
    return tpl("header.html", root=root, home=home, **cur)


def rail(root, pieces, piece=None, questions=None, compact=False):
    qs = questions or []
    tr = ('<ul class="try" aria-label="Example questions">\n' +
          "".join(f'    <li><button type="button">{esc(q)}</button></li>\n' for q in qs) + "  </ul>") if qs else ""
    recent = [] if compact else sorted((p for p in pieces if p is not piece), key=lambda p: p.order, reverse=True)[:3]   # a page does not list itself
    rv = ""
    if recent:
        items = ""
        for p in recent:
            d = p.last_change
            note = p.m("revised_note") if p.revised else "first published"
            if len(note) > 1 and note[0].isupper() and note[1].islower():   # it follows a date: "18 December, month-end rates…", as in the reference
                note = note[0].lower() + note[1:]
            items += (f'      <li><a href="{root}{p.url}">{esc(p.m("title"))}</a>'
                      f'<time datetime="{d.isoformat()}">{fmt_date_long(d)}, {esc(note)}</time></li>\n')
        rv = f'  <div class="side">\n    <h2>Recently revised</h2>\n    <ol>\n{items}    </ol>\n  </div>'
    data = ""
    if piece and piece.charts.get("datasets"):
        items = "".join(
            f'      <li><a href="{root}data/{piece.slug}/{esc(d["file"])}" download>{esc(d["label"])}</a><span>{esc(piece.fill(d["note"]))}</span></li>\n'
            for d in piece.charts["datasets"][:2])   # two, as in design/reference.html, so the rail ends near the lead chart
        if len(piece.charts["datasets"]) > 2:
            n_csv = len([f for f in os.listdir(os.path.join(DATA_DIR, piece.slug)) if f.endswith(".csv")])  # as the data page lists them
            items += f'      <li><a href="{root}data/#{piece.slug}">All {n_csv} files and their sources</a><span>On the data page</span></li>\n'
        word = "analysis" if piece.section == "analyses" else "company"
        data = f'  <div class="side keep" id="data">\n    <h2>Data for this {word}</h2>\n    <ol>\n{items}    </ol>\n  </div>'
    out = tpl("rail.html", root=root, **{"try": tr, "revised": rv, "data": data})
    if compact:  # list pages: ask box only, so the rows start close under the heading
        out = re.sub(r'  <div class="side">\s*<h2>About</h2>.*?</div>\n', "", out, flags=re.S)
    return out


_SKIP = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>|<code\b.*?</code>|<pre\b.*?</pre>|<[^>]+>)", re.S)


def _typo_text(t):
    t = t.replace("&#x27;", "'").replace("&quot;", '"')
    t = re.sub(r"(?<![\w’'\"])'(?=\w)", "‘", t)          # an opening single quote: after a space, a bracket or the start
    t = t.replace("'", "’")                                # every other one is an apostrophe or a closing quote
    t = re.sub(r'(?<![\w.,;:!?)’%”])"', "“", t)           # an opening double quote
    t = t.replace('"', "”")
    t = re.sub(r"(?<![\w.\-/−–])-(?=\d)", MINUS + "\u2060", t)       # a hyphen before a number is a minus sign ("(-0.34)", " -3%")
    return t


def typo(doc):
    """Curly quotes and apostrophes, and true minus signs, in the text of a page (never inside tags, scripts or code).
    The pieces are written with curly quotes; text from front matter, tables and values.json often is not."""
    parts = _SKIP.split(doc)
    return "".join(p if i % 2 else _typo_text(p) for i, p in enumerate(parts))


def page(out, rel, title, description, main, current=None):
    main = typo(main)   # the footer is left exactly as written
    depth = rel.count("/")
    root = "../" * depth
    home = root or "./"
    if rel == "404.html":  # served at any address, so links must be absolute
        root = home = SITE["base_path"]
        main = main.replace("{{root}}", root)
    canonical = SITE["base_url"] + (rel[:-len("index.html")] if rel.endswith("index.html") else rel)
    doc = tpl("base.html", title=esc(title), description=esc(description), canonical=esc(canonical),
              header=header(root, current, home), footer=tpl("footer.html", root=root), main=main, root=root)
    write(os.path.join(out, rel), doc)


def byline(p):
    s = f'<b>IDRS</b> research, directed by <b>{esc(SITE["author"])}</b>. Published {fmt_date(p.published)}'
    if p.revised and p.revised != p.published:
        s += f", revised {fmt_date(p.revised, year=p.revised.year != p.published.year)}"
    return f'<p class="byline">{s}.</p>'


def kind_line(p):
    return f'<p class="kind"><b>{esc(p.kind)}</b> &nbsp;{esc(p.m("topic"))}</p>'


def position(p, root, read_link):
    btn = f'<a class="read" href="{root}{p.url}">Read the full {"analysis" if p.section == "analyses" else "deep dive"}</a>' if read_link else ""
    return (
        '<div class="position" role="group" aria-label="The argument in brief">\n'
        f'  <div><h3>Claim</h3><p>{inline(p.m("claim"))}</p></div>\n'
        f'  <div><h3>Evidence</h3><p>{inline(p.m("evidence"))}</p></div>\n'
        f'  <div><h3>Strongest objection</h3><p>{inline(p.m("objection"))}</p><p class="reply">Reply: {inline(p.m("reply"))}</p></div>\n'
        f'  <div><h3>What would disprove it</h3><p>{inline(p.m("disproof"))}</p>{btn}</div>\n'
        '</div>'
    )


CONFIDENCE = ("high", "medium", "low")


def findings_of(p):
    """The key findings box: three one-sentence findings (front matter "findings", separated by |)."""
    return [f.strip() for f in p.m("findings").split("|") if f.strip()]


def findings_problems(p):
    """What a published piece's key findings box lacks (checked by --check)."""
    probs = []
    if len(findings_of(p)) != 3:
        probs.append(f"{p.slug}: key findings box needs three findings (has {len(findings_of(p))})")
    for k in ("headline_number", "headline_label", "confidence", "confidence_reason"):
        if not p.meta.get(k):
            probs.append(f"{p.slug}: key findings box is missing '{k}'")
    if p.meta.get("confidence") and p.meta["confidence"] not in CONFIDENCE:
        probs.append(f"{p.slug}: confidence must be high, medium or low")
    return probs


def findings_box(p):
    """Under the headline: the headline number, three findings and a confidence rating with its reason.
    Every figure comes from values.json through {{v:key}}, so it matches the page."""
    fs = findings_of(p)
    if not fs:
        return ""
    items = "".join(f"<li>{inline(f)}</li>" for f in fs)
    conf = p.meta.get("confidence", "")
    return (
        f'<section class="findings" aria-labelledby="kf-h">\n'
        f'  <h2 id="kf-h">Key findings</h2>\n'
        f'  <div class="kf-body">\n'
        f'    <p class="kf-num"><b>{inline(p.m("headline_number"))}</b><span>{inline(p.m("headline_label"))}</span></p>\n'
        f'    <ol>{items}</ol>\n'
        f'  </div>\n'
        f'  <p class="kf-conf"><b>Confidence: {esc(conf)}.</b> {inline(p.m("confidence_reason"))}</p>\n'
        '</section>'
    )


def row(p, root):
    return (
        f'<li><div><p class="meta">{esc(p.m("topic"))}, {fmt_date(p.last_change, year=False)}</p>'
        f'<h3><a href="{root}{p.url}">{esc(p.m("title"))}</a></h3><p class="sum">{inline(p.m("summary"))}</p>'
        f'<p class="dis"><b>Would be disproved by</b> <span>{inline(p.m("disproof_short") or p.m("disproof"))}</span></p></div>'
        f'{sparkline(p)}</li>'
    )


def company_card(p, root):
    c = p.company
    if not c:
        raise SystemExit(f"companies/{p.slug}: company.json is missing")
    st = "".join(f'<div><dt>{esc(s["label"])}</dt><dd>{esc(s["value"])}<small>{esc(s["note"])}</small></dd></div>' for s in c["stats"])
    vals = c["revenue"]["values"]
    top = max(vals)
    bars = ""
    for i, v in enumerate(vals):
        h = max(1, round(32 * v / top))
        bars += f'<rect x="{i * 22}" y="{34 - h}" width="16" height="{h}" fill="{"#14213D" if i == len(vals) - 1 else "#7A869F"}"/>'
    mix_cls = ["a", "b", "c"]
    mix = "".join(f'<i class="{mix_cls[min(i, 2)]}" style="width:{m["pct"]}%"></i>' for i, m in enumerate(c["mix"]))
    mix_txt = ", ".join((m["name"] if i else m["name"][:1].upper() + m["name"][1:]) + f' {m["pct"]}%' for i, m in enumerate(c["mix"]))
    return (
        f'<div class="co"><div class="co-t"><p class="sector">{esc(c["sector"])}. {"Revised" if p.revised and p.revised != p.published else "Published"} {fmt_date(p.last_change, year=False)}</p>'
        f'<h3><a href="{root}{p.url}">{esc(p.m("short_title") or p.m("title"))}</a></h3><p>{inline(p.m("summary"))}</p>'
        f'<p class="dis"><b>Would be disproved by</b> <span>{inline(p.m("disproof_short") or p.m("disproof"))}</span></p></div>'
        f'<div class="co-f"><dl class="stats">{st}</dl>'
        '<div class="foot"><div class="trend"><p class="legend lh">Revenue</p>'
        f'<svg viewBox="0 0 104 34" aria-hidden="true">{bars}</svg>'
        f'<p class="legend yr"><span>{esc(c["revenue"]["labels"][0])}</span><span>{esc(c["revenue"]["labels"][-1])}</span></p>'
        f'<p class="legend">{esc(c["revenue"]["range"])}</p></div>'
        f'<div class="mixw"><p class="legend lh">Revenue mix</p><div class="mix" aria-hidden="true">{mix}</div>'
        f'<p class="legend">{esc(mix_txt)}</p></div></div></div></div>'
    )


def cos_class(n):
    """One or two company cards fill the row; three or more use the three-column grid of the design."""
    return "cos one" if n == 1 else "cos two" if n == 2 else "cos"


def questions_of(p):
    return [q.strip() for q in p.m("questions").split("|") if q.strip()]


# ---------------------------------------------------------------- pages

def build_piece(out, p, pieces):
    root = "../../"
    lead = p.lead_chart
    fig = figure_html(p, lead, root) if lead else ""
    lead_id = lead["id"] if lead else None
    body = re.sub(r"\{\{chart:" + re.escape(lead_id) + r"\}\}\s*", "", p.body) if lead_id else p.body
    note = "\n\n".join(n for n in (corrections_note(p, load_corrections(), root), forecasts_note(p, load_forecasts(), root)) if n)
    if note:  # each piece points from its revision history to its entries in the corrections log and the track record
        body = re.sub(r"(^## Revision history[ \t]*\n)", lambda m: m.group(1) + "\n" + note + "\n", body, count=1, flags=re.M)
    main = (
        '<div class="grid">\n<article class="lead">\n'
        f'<p class="tag">{esc(SITE["long_name"])}</p>\n{kind_line(p)}\n<h1>{esc(p.m("title"))}</h1>\n'
        f'<p class="standfirst">{inline(p.m("standfirst"))}</p>\n{byline(p)}\n{findings_box(p)}\n{fig}\n</article>\n'
        f'<div class="more">\n{position(p, root, False)}\n{markdown(body, p, root)}\n</div>\n'
        f'{rail(root, pieces, p, questions_of(p))}\n</div>'
    )
    page(out, p.url + "index.html", f'{p.m("title")} | IDRS', p.m("description") or p.m("summary"), main, current=p.section)


def build_home(out, pieces):
    analyses = [p for p in pieces if p.section == "analyses"]
    companies = [p for p in pieces if p.section == "companies"]
    lead = analyses[0] if analyses else (pieces[0] if pieces else None)
    if lead:
        fig = figure_html(lead, lead.lead_chart, "") if lead.lead_chart else ""
        top = (
            '<div class="grid">\n<article class="lead">\n'
            f'<p class="tag">{esc(SITE["long_name"])}</p>\n{kind_line(lead)}\n'
            f'<h1><a href="{lead.url}">{esc(lead.m("title"))}</a></h1>\n'
            f'<p class="standfirst">{inline(lead.m("standfirst"))}</p>\n{byline(lead)}\n{fig}\n</article>\n'
            f'<div class="more">\n{position(lead, "", True)}\n</div>\n{rail("", pieces, lead, questions_of(lead))}\n</div>'
        )
    else:
        top = ('<div class="grid">\n<article class="lead">\n<h1>Independent Research on World Economics</h1>\n'
               '<p class="standfirst">The first analysis is in preparation and will appear here.</p>\n</article>\n'
               f'{rail("", pieces)}\n</div>')
    others = [p for p in analyses if p is not lead][:6]
    rows = ('<ul class="rows">\n' + "\n".join(row(p, "") for p in others) + "\n</ul>") if others else \
        '<p class="empty">Further analyses are in preparation. Each will appear here when it has passed its checks.</p>'
    cos = (f'<div class="{cos_class(len(companies[:3]))}">\n' + "\n".join(company_card(p, "") for p in companies[:3]) + "\n</div>") if companies else \
        '<p class="empty">The first company deep dive is in preparation.</p>'
    co_note = "Latest full financial year from each company's own reports, with the change on the year before. Market value at the date shown."
    main = (
        f'{top}\n'
        '<section class="sec" id="analyses" aria-labelledby="h-an">\n'
        '<div class="sec-h"><h2 id="h-an">Analyses</h2><a href="analyses/">All analyses</a>'
        '<p class="note">Every analysis states its claim, its evidence, the strongest objection and what would disprove it.</p></div>\n'
        f'{rows}\n</section>\n'
        '<section class="sec" id="companies" aria-labelledby="h-co">\n'
        f'<div class="sec-h"><h2 id="h-co">Company deep dives</h2><a href="companies/">All companies</a><p class="note">{co_note}</p></div>\n'
        f'{cos}\n</section>'
    )
    page(out, "index.html", f'{SITE["name"]}: {SITE["long_name"]}', SITE["description"], main)


def simple_page(out, rel, pieces, kind, h1, standfirst, inner, title, description, current, wide=False):
    """wide=True puts the content full width under a compact rail (lists); otherwise it sits in the main column."""
    root = "../" * rel.count("/")
    head = f'<p class="kind"><b>{esc(kind)}</b></p>\n<h1>{esc(h1)}</h1>\n<p class="standfirst">{esc(standfirst)}</p>\n'
    if wide:
        main = (f'<div class="grid">\n<article class="lead">\n{head}</article>\n'
                f'<div class="more">\n{inner}\n</div>\n{rail(root, pieces, compact=True)}\n</div>')
    else:
        main = f'<div class="grid">\n<article class="lead">\n{head}{inner}\n</article>\n{rail(root, pieces)}\n</div>'
    page(out, rel, title, description, main, current=current)


def build_lists(out, pieces):
    analyses = [p for p in pieces if p.section == "analyses"]
    companies = [p for p in pieces if p.section == "companies"]
    rows = ('<ul class="rows">\n' + "\n".join(row(p, "../") for p in analyses) + "\n</ul>") if analyses else \
        '<p class="empty">The first analysis is in preparation.</p>'
    simple_page(out, "analyses/index.html", pieces, "Analyses", "All analyses",
                "Each analysis asks one question about the world economy, answers it from published data, and says what would prove the answer wrong.",
                '<div class="sec-h"><h2>Newest first</h2><p class="note">Every analysis states its claim, its evidence, the strongest objection and what would disprove it.</p></div>\n' + rows,
                "All analyses | IDRS", "Every IDRS analysis of the world economy, newest first, each with the test that would disprove it.", "analyses", wide=True)
    cos = ""
    for i in range(0, len(companies), 3):
        cos += f'<div class="{cos_class(len(companies))}">\n' + "\n".join(company_card(p, "../") for p in companies[i:i + 3]) + "\n</div>\n"
    cos = cos or '<p class="empty">The first company deep dive is in preparation.</p>'
    simple_page(out, "companies/index.html", pieces, "Companies", "All company deep dives",
                "One listed company at a time: what it sells, how it makes money, five years of figures from its own reports, and what could break it.",
                '<div class="sec-h"><h2>Newest first</h2><p class="note">Latest full financial year from each company\'s own reports, with the change on the year before. Market value at the date shown.</p></div>\n' + cos,
                "All company deep dives | IDRS", "IDRS company deep dives, built from each company's own annual reports and filings.", "companies", wide=True)


def build_data(out, pieces):
    inner = ""
    for p in pieces:
        ds = p.charts.get("datasets", [])
        if not ds:
            continue
        items = "".join(f'<li><a href="{p.slug}/{esc(d["file"])}" download>{esc(d["label"])}</a><span>{esc(p.fill(d["note"]))}</span></li>\n' for d in ds)
        items += f'<li><a href="{p.slug}/SOURCES.md">Sources for these files</a><span>Source names, series codes, links and fetch dates (plain text)</span></li>\n'
        listed = {d["file"] for d in ds}
        folder = os.path.join(DATA_DIR, p.slug)
        raw = sorted(f for f in os.listdir(folder) if f.endswith(".csv") and f not in listed)
        raw_html = ""
        if raw:  # every other file in the folder: the series as downloaded, and intermediate tables
            raw_html = (f'<div class="prose"><p>The source series as downloaded, and the other files the script reads or writes '
                        f'({len(raw)} CSV files): ' + ", ".join(f'<a href="{p.slug}/{esc(f)}" download>{esc(f)}</a>' for f in raw) + ".</p></div>\n")
        inner += (f'<div class="prose"><h2 id="{p.slug}">{esc(p.m("title"))}</h2>'
                  f'<p>Used in <a href="../{p.url}">this {"analysis" if p.section == "analyses" else "deep dive"}</a>. '
                  f'The script that turns these files into the published figures is in the repository: '
                  f'<a href="{esc(SITE["repo_url"])}/tree/main/analysis/{p.slug}">analysis/{p.slug}/</a>.</p></div>\n'
                  f'<ul class="dl">\n{items}</ul>\n{raw_html}')
    if not inner:
        inner = '<p class="empty">Datasets appear here as each piece is published.</p>'
    simple_page(out, "data/index.html", pieces, "Data", "Every dataset, downloadable",
                "Each figure on this site is computed from the files below. Download them, redo the sums, and report anything that does not match.",
                inner, "Data | IDRS", "Download every dataset behind IDRS research as CSV, with sources, series codes and fetch dates.", "data")


def build_about(out, pieces):
    text = read(os.path.join(ROOT, "content", "pages", "about.md")).replace("{{repo}}", SITE["repo_url"])
    simple_page(out, "about/index.html", pieces, "About and method", "How this research is made",
                "What IDRS covers, the standards every piece is held to, the checks before publication, and how to report an error.",
                markdown(text), "About and method | IDRS",
                "How IDRS research is produced: the standards set by the author, the evidence rules, the checks before publication and how to report an error.", "about")


def build_404(out, pieces):
    main = ('<div class="grid">\n<article class="lead">\n<p class="kind"><b>Page not found</b></p>\n<h1>There is nothing at this address</h1>\n'
            '<p class="standfirst">The page may have moved. Nothing published here is ever deleted, so it will be in one of the lists.</p>\n'
            '<div class="prose first"><ul><li><a href="{{root}}">Home</a></li><li><a href="{{root}}analyses/">All analyses</a></li>'
            '<li><a href="{{root}}companies/">All company deep dives</a></li><li><a href="{{root}}data/">Data</a></li></ul></div>\n</article>\n</div>')
    page(out, "404.html", "Page not found | IDRS", "This page does not exist. Find IDRS research from the home page.", main)


def build_index(out, pieces):
    passages = []
    for p in pieces:
        title = p.m("short_title") or p.m("title")
        arg = (f'Claim: {p.m("claim")} Evidence: {p.m("evidence")} Strongest objection: {p.m("objection")} '
               f'Reply: {p.m("reply")} What would disprove it: {p.m("disproof")}')
        secs = [("The argument in brief", plain(arg))]
        if findings_of(p):
            kf = (f'Headline number: {p.m("headline_number")}, {p.m("headline_label")}. ' + " ".join(findings_of(p))
                  + f' Confidence: {p.meta.get("confidence", "")}. {p.m("confidence_reason")}')
            secs.append(("Key findings", plain(kf)))
        secs += [("Summary", plain(p.m("standfirst") + " " + p.m("summary")))]
        cur, buf = "Introduction", []
        for block in re.split(r"\n\s*\n", p.fill(p.body)):
            if block.startswith("## "):
                if buf:
                    secs.append((cur, plain("\n\n".join(buf))))
                cur, buf = block[3:].strip(), []
            else:
                buf.append(block)
        if buf:
            secs.append((cur, plain("\n\n".join(buf))))
        for name, text in secs:
            if not text or name.lower() in ("sources", "revision history"):
                continue
            figs = re.findall(r"[−\-+]?[$€£]?\d[\d,]*(?:\.\d+)?(?:%|bn|m| pp| percentage points| per cent)?", text)
            anchor = "#kf-h" if name == "Key findings" else "" if name in ("The argument in brief", "Summary", "Introduction") else "#" + slugify(name)
            passages.append({"title": title, "kind": p.kind, "section": name, "url": p.url + anchor,
                             "text": text, "figures": sorted(set(f for f in figs if len(f) > 1))[:40]})
    write(os.path.join(out, "search-index.json"),
          json.dumps({"site": SITE["name"], "built": dt.date.today().isoformat(), "passages": passages}, ensure_ascii=False, indent=1))


def build_sitemap(out, pieces):
    urls = [("", None), ("analyses/", None), ("companies/", None), ("data/", None), ("about/", None), ("corrections/", None), ("track-record/", None)] + [(p.url, p.last_change) for p in pieces]
    body = "".join(f"  <url><loc>{esc(SITE['base_url'] + u)}</loc>" + (f"<lastmod>{d.isoformat()}</lastmod>" if d else "") + "</url>\n" for u, d in urls)
    write(os.path.join(out, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + body + "</urlset>\n")
    write(os.path.join(out, "robots.txt"), f"User-agent: *\nAllow: /\nSitemap: {SITE['base_url']}sitemap.xml\n")


def copy_assets(out):
    dst = os.path.join(out, "assets")
    os.makedirs(dst, exist_ok=True)
    src = os.path.join(ROOT, "templates", "assets")
    for name in ("site.css", "site.js"):
        shutil.copyfile(os.path.join(src, name), os.path.join(dst, name))
    if not os.path.exists(os.path.join(dst, "config.js")):  # never overwrite: the owner edits this file
        shutil.copyfile(os.path.join(src, "config.js"), os.path.join(dst, "config.js"))
    write(os.path.join(out, ".nojekyll"), "")
    if os.path.abspath(out) != os.path.join(ROOT, "docs") and os.path.isdir(DATA_DIR):
        shutil.copytree(DATA_DIR, os.path.join(out, "data"), dirs_exist_ok=True)


# ---------------------------------------------------------------- corrections log

CORRECTIONS = os.path.join(ROOT, "ops", "corrections.csv")
CORR_KINDS = [  # (kind, what it means), in the order the page explains them
    ("Correction", "wrong when published: a figure, a description of the data, or a word that said more than the data show"),
    ("Out of date", "true when written, overtaken by events since"),
    ("Clarification", "a statement made more exact, without changing what it claims"),
    ("Revised claim", "a claim changed at a revision, on new data or a stronger test"),
    ("Revised test", "a disproof test replaced at a revision; the old test is kept here as it was published"),
    ("Revised wording", "a headline or standfirst narrowed to what the evidence carries; the claim itself unchanged"),
]


def load_corrections():
    """ops/corrections.csv: date, piece, original_wording, new_wording, cause, link, kind, earlier_version.
    One row for every change to what a published page said; never edited after the fact."""
    if not os.path.exists(CORRECTIONS):
        return []
    with open(CORRECTIONS, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["d"] = parse_date(r["date"])
    return rows


def corrections_for(p, rows):
    return [r for r in rows if r["piece"] == p.slug]


def corrections_problems(rows, pieces):
    probs = []
    names = {k for k, _ in CORR_KINDS}
    by_slug = {p.slug: p for p in pieces}
    for i, r in enumerate(rows, 2):
        where = f"ops/corrections.csv line {i}"
        if r["piece"] not in by_slug or not by_slug[r["piece"]].is_published:
            probs.append(f"{where}: '{r['piece']}' is not a published piece")
        if r["kind"] not in names:
            probs.append(f"{where}: kind '{r['kind']}' is not one of {sorted(names)}")
        if not r["d"] or not r["original_wording"].strip() or not r["new_wording"].strip() or not r["cause"].strip():
            probs.append(f"{where}: date, original wording, new wording and cause are all required")
        p = by_slug.get(r["piece"])
        if p and r["link"].split("#")[0] != p.url:
            probs.append(f"{where}: link '{r['link']}' does not point at {p.url}")
    return probs


def corrections_note(p, rows, root):
    """A line under a piece's revision history heading pointing to its entries in the corrections log."""
    n = len(corrections_for(p, rows))
    if not n:
        return ""
    what = "change" if n == 1 else "changes"
    return (f"{n} {what} to what this page said after it was published, each with its wording as first published, "
            f"{'is' if n == 1 else 'are'} listed in the [corrections log]({root}corrections/#{p.slug}).")


def build_corrections(out, pieces, rows):
    by_slug = {p.slug: p for p in pieces}
    rows = [r for r in rows if r["piece"] in by_slug]
    groups = {}
    for r in rows:
        groups.setdefault(r["piece"], []).append(r)
    order = sorted(groups, key=lambda s: (max(r["d"] for r in groups[s]), by_slug[s].m("title")), reverse=True)
    counts = {k: sum(r["kind"] == k for r in rows) for k, _ in CORR_KINDS}
    first = min((r["d"] for r in rows), default=None)
    kinds = "".join(f"<li><b>{esc(k)}</b> ({counts[k]}): {esc(m)}.</li>" for k, m in CORR_KINDS)
    if rows:
        plural = {"Correction": "corrections", "Out of date": "out of date", "Clarification": "clarifications",
                  "Revised claim": "revised claims", "Revised test": "revised tests", "Revised wording": "revised wordings"}
        tally = (f"<p>{len(rows)} changes on {len(groups)} pieces since {fmt_date_long(first)} {first.year}: "
                 + ", ".join(f"{counts[k]} {plural[k] if counts[k] != 1 else k.lower()}" for k, _ in CORR_KINDS if counts[k]) + ".</p>")
    else:
        tally = "<p>No published page has been changed yet.</p>"
    inner = (
        '<div class="prose first">\n'
        "<p>A change is listed here when it altered what a published page said: a figure, a claim, a disproof test, "
        "a headline or a statement of fact. The wording marked “As published” is exactly as it appeared on the page, and stays here "
        "whatever happens to the page later. New material that changed nothing already said is recorded only in the "
        "piece's own revision history; versions changed during review, before a piece was first published, are not listed.</p>\n"
        f"{tally}\n<ul>{kinds}</ul>\n"
        "<p>Each entry links to the piece's revision history and to the full source text of the page as it stood "
        "before the change, kept in the project's repository (figures there are written as named values, filled in from "
        "the piece's values file of the same version). To report an error, see the "
        '<a href="../about/#reporting-an-error">method page</a>.</p>\n</div>\n'
    )
    for slug in order:
        p = by_slug[slug]
        items = ""
        for i, r in enumerate(sorted(groups[slug], key=lambda r: r["d"], reverse=True)):
            src = (f'{esc(SITE["repo_url"])}/blob/{esc(r["earlier_version"])}/content/{p.section}/{p.slug}/piece.md'
                   if r.get("earlier_version") else "")
            src_link = f' <a href="{src}">The page before this change (source text)</a>' if src else ""
            items += (
                f'<li class="corr" id="{p.slug}-{r["date"]}-{i + 1}">\n'
                f'<p class="corr-h"><time datetime="{r["date"]}">{fmt_date_long(r["d"])} {r["d"].year}</time> <b>{esc(r["kind"])}</b></p>\n'
                f'<div class="corr-pair"><div><p class="corr-lbl">As published</p><p>{inline(r["original_wording"])}</p></div>'
                f'<div><p class="corr-lbl">Now</p><p>{inline(r["new_wording"])}</p></div></div>\n'
                f'<p class="corr-why"><b>Why:</b> {inline(r["cause"])}</p>\n'
                f'<p class="corr-links"><a href="../{esc(r["link"])}">Revision history</a>{src_link}</p>\n</li>\n'
            )
        n = len(groups[slug])
        inner += (f'<section class="corr-piece" id="{p.slug}" aria-labelledby="h-{p.slug}">\n'
                  f'<h2 id="h-{p.slug}"><a href="../{p.url}">{esc(p.m("short_title") or p.m("title"))}</a></h2>\n'
                  f'<p class="corr-n">{esc(p.kind)}, {n} {"change" if n == 1 else "changes"}</p>\n'
                  f'<ol class="corrs">\n{items}</ol>\n</section>\n')
    simple_page(out, "corrections/index.html", pieces, "Corrections log", "What this site got wrong",
                "Every figure, claim, test or statement of fact changed after publication, with the wording as first published and the reason it changed.",
                inner, "Corrections log: what this site got wrong | IDRS",
                "Every change to a published IDRS page, with the original wording kept, what replaced it and why.", "corrections")


# ---------------------------------------------------------------- track record

FORECASTS = os.path.join(ROOT, "ops", "forecasts.csv")
FC_KINDS = ["Disproof test", "Business scenario"]
FC_STATUS = {  # status: (label on the page, what it means)
    "pending": ("Pending", "not yet resolved"),
    "hit": ("Hit", "a disproof test the claim survived, or a business outcome inside the scenarios' low-to-high range"),
    "miss": ("Miss", "a disproof test that was met, so the claim failed, or a business outcome outside the scenarios' range"),
    "undecided": ("Undecided", "a reading inside a band the page said would settle nothing; resolved but not scored"),
    "replaced": ("Replaced", "a test replaced at a revision before it could resolve; kept as first published and not scored"),
}
FC_FIELDS = ("date_made", "piece", "call", "confidence_or_range")  # never edited once made


def load_forecasts():
    """ops/forecasts.csv: date_made, piece, call, confidence_or_range, resolution_date, outcome, status, note, kind, wording.
    One row per dated, checkable call; the first four fields never change after the row is made. wording is "page" when
    the call is the page's own words as first published, "summary" when it was written for this log on the day it was made."""
    if not os.path.exists(FORECASTS):
        return []
    with open(FORECASTS, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for i, r in enumerate(rows):
        r["made"], r["due"], r["n"] = parse_date(r["date_made"]), parse_date(r["resolution_date"]), i
    return rows


def forecasts_problems(rows, pieces):
    probs = []
    by_slug = {p.slug: p for p in pieces}
    for i, r in enumerate(rows, 2):
        where = f"ops/forecasts.csv line {i}"
        if r["piece"] not in by_slug or not by_slug[r["piece"]].is_published:
            probs.append(f"{where}: '{r['piece']}' is not a published piece")
        if r.get("kind") not in FC_KINDS:
            probs.append(f"{where}: kind '{r.get('kind')}' is not one of {FC_KINDS}")
        if r["status"] not in FC_STATUS:
            probs.append(f"{where}: status '{r['status']}' is not one of {sorted(FC_STATUS)}")
        if not r["made"] or not r["due"] or not r["call"].strip() or not r["confidence_or_range"].strip():
            probs.append(f"{where}: date made, resolution date, call and stated range are all required")
        if r.get("wording") not in ("page", "summary"):
            probs.append(f"{where}: wording must be 'page' or 'summary'")
        if r["status"] != "pending" and not r["outcome"].strip():
            probs.append(f"{where}: a {r['status']} call needs its outcome")
    # a call is never edited after it is made: every row committed at HEAD must still be there, word for word
    try:
        old = subprocess.run(["git", "-C", ROOT, "show", "HEAD:ops/forecasts.csv"], capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        old = ""
    now = {tuple(r[k] for k in FC_FIELDS) for r in rows}
    for r in csv.DictReader(old.splitlines()) if old else []:
        if tuple(r[k] for k in FC_FIELDS) not in now:
            probs.append(f"ops/forecasts.csv: the call of {r['date_made']} on {r['piece']} was edited or removed; calls are never changed after they are made")
    return probs


def forecasts_for(p, rows):
    return [r for r in rows if r["piece"] == p.slug]


def forecasts_note(p, rows, root):
    """A line under a piece's revision history heading pointing to its dated calls in the track record."""
    mine = forecasts_for(p, rows)
    if not mine:
        return ""
    n = len(mine)
    what = "dated test is" if n == 1 and mine[0]["kind"] == "Disproof test" else ("dated call is" if n == 1 else f"{n} dated tests and scenarios are")
    return (f"This page’s {what} listed in the [track record]({root}track-record/#{p.slug}), as first made, with the date "
            f"{'it resolves' if n == 1 else 'each resolves'} and, once {'it has' if n == 1 else 'they have'}, the outcome.")


def fc_id(r):
    return f'call-{r["piece"]}-{r["date_made"]}-{r["n"] + 1}'


def fc_month(d):
    return f"{d.strftime('%B')} {d.year}"


def fc_item(r, p, closed=False):
    lbl = FC_STATUS[r["status"]][0]
    title = esc(p.m("short_title") or p.m("title"))
    out = (f'<p class="corr-why"><b>Outcome:</b> {inline(r["outcome"])}</p>\n' if r["outcome"].strip() else "")
    links = (f'<p class="corr-links"><a href="../corrections/#{p.slug}">Why it was replaced (corrections log)</a></p>\n'
             if r["status"] == "replaced" else "")
    how = "as first published" if r.get("wording") == "page" else "as recorded"
    return (
        f'<li class="corr fc" id="{fc_id(r)}">\n'
        f'<p class="corr-h"><span class="fc-due">{"Was to resolve" if closed else "Resolves"} {fc_month(r["due"])}</span>'
        f'<b>{esc(r["kind"])}</b><span class="fc-st fc-{r["status"]}">{lbl}</span></p>\n'
        f'<p class="fc-piece"><a href="../{p.url}">{title}</a></p>\n'
        f'<div class="corr-pair"><div><p class="corr-lbl">{"The scenario" if r["kind"] == "Business scenario" else "The test"}, {how} '
        f'on <time datetime="{r["date_made"]}">{fmt_date_long(r["made"])} {r["made"].year}</time></p><p>{inline(r["call"])}</p></div>'
        f'<div><p class="corr-lbl">{"Range stated" if r["kind"] == "Business scenario" else "Stated line or range"}</p><p>{inline(r["confidence_or_range"])}</p></div></div>\n'
        f'{out}<p class="corr-why"><b>Note:</b> {inline(r["note"])}</p>\n{links}</li>\n')


def build_track_record(out, pieces, rows):
    by_slug = {p.slug: p for p in pieces if p.is_published}
    rows = [r for r in rows if r["piece"] in by_slug]
    pending = sorted((r for r in rows if r["status"] == "pending"), key=lambda r: (r["due"], r["made"], r["n"]))
    resolved = sorted((r for r in rows if r["status"] in ("hit", "miss", "undecided")), key=lambda r: (r["due"], r["n"]), reverse=True)
    replaced = sorted((r for r in rows if r["status"] == "replaced"), key=lambda r: (r["made"], r["n"]))
    n_pieces = len({r["piece"] for r in rows})
    kinds = {k: sum(r["kind"] == k for r in rows) for k in FC_KINDS}
    hits = sum(r["status"] == "hit" for r in resolved)
    scored = sum(r["status"] in ("hit", "miss") for r in resolved)
    undated = [p for p in by_slug.values() if not forecasts_for(p, rows)]
    status_li = "".join(f"<li><b>{esc(l)}</b>: {esc(m)}.</li>" for l, m in FC_STATUS.values())
    if pending:
        nxt = pending[0]
        same = [r for r in pending if r["due"] == nxt["due"]]
        nxt_txt = (f" The first to resolve, by {fc_month(nxt['due'])}, "
                   + ("is " if len(same) == 1 else f"are {len(same)}: ")
                   + ", ".join(f'<a href="#{fc_id(r)}">{esc(by_slug[r["piece"]].m("short_title") or by_slug[r["piece"]].m("title"))}</a>' for r in same) + ".")
    else:
        nxt_txt = ""
    tally = (f"<p>{len(rows)} calls from {n_pieces} pieces: {kinds['Disproof test']} disproof tests and {kinds['Business scenario']} business scenarios. "
             f"{len(pending)} pending, {len(resolved)} resolved, {len(replaced)} replaced before they could resolve.{nxt_txt}</p>")
    calib = ("<p>A chart of stated confidence against the hit rate is added once ten calls have resolved as a hit or a miss. "
             + (f"{scored} {'has' if scored == 1 else 'have'} so far ({hits} {'hit' if hits == 1 else 'hits'})." if scored else "None has yet.") + "</p>")
    und = ""
    if undated:
        names = ", ".join(f'<a href="../{p.url}">{esc(p.m("short_title") or p.m("title"))}</a>' for p in sorted(undated, key=lambda p: p.m("title")))
        und = (f"<p>Not listed, because {'its test has' if len(undated) == 1 else 'their tests have'} no fixed date: {names}. "
               f"{'Its disproof test waits' if len(undated) == 1 else 'Their disproof tests wait'} for events whose timing is unknown, and {'is' if len(undated) == 1 else 'are'} added here when {'it resolves' if len(undated) == 1 else 'they resolve'}.</p>")
    inner = (
        '<div class="prose first">\n'
        "<p>Every published piece ends its argument with a test that would prove it wrong. Where that test has a date, it is listed here "
        "with the date it was made and the date it resolves, in the words of the page when it was first published. Company deep dives also "
        "carry low, central and high business scenarios; those are listed too, summarised with their ranges on the day they were made. They are scenarios built from stated "
        "assumptions, not forecasts to act on, and they never cover a share price.</p>\n"
        "<p>A call is never edited after it is made. When a reading arrives, the outcome is added beside the call and the call stays as it was. "
        "A test replaced at a revision stays listed, as first published, marked replaced and not scored; the reason is in the "
        '<a href="../corrections/">corrections log</a>. A test with an undecided band is marked undecided, not scored, if the reading lands in it.</p>\n'
        f"{tally}\n<ul>{status_li}</ul>\n{calib}\n{und}\n</div>\n")
    def section(sid, h, items, empty, closed=False):
        body = (f'<ol class="corrs">\n' + "".join(fc_item(r, by_slug[r["piece"]], closed) for r in items) + "</ol>\n") if items else f'<p class="corr-n">{empty}</p>\n'
        return f'<section class="corr-piece" id="{sid}" aria-labelledby="h-{sid}">\n<h2 id="h-{sid}">{h}</h2>\n{body}</section>\n'
    first_due = fc_month(pending[0]["due"]) if pending else ""
    inner += section("pending", "Pending, soonest first", pending, "Nothing is pending.")
    inner += section("resolved", "Resolved", resolved, f"None yet. The first call resolves by {first_due}." if first_due else "None yet.", closed=True)
    inner += section("replaced", "Replaced before they could resolve", replaced, "No test has been replaced.", closed=True)
    # by piece: each piece's own anchor, so a page can link to its calls
    idx = ""
    for p in sorted({by_slug[r["piece"]] for r in rows}, key=lambda p: (p.section, p.m("title"))):
        mine = sorted(forecasts_for(p, rows), key=lambda r: (r["made"], r["n"]))
        lis = "".join(f'<li><a href="#{fc_id(r)}">{esc(r["kind"])} of {fmt_date_long(r["made"])} {r["made"].year}</a>: {FC_STATUS[r["status"]][0].lower()}, '
                      f'{"due" if r["status"] == "pending" else "was due"} {fc_month(r["due"])}</li>' for r in mine)
        idx += f'<li id="{p.slug}"><a href="../{p.url}">{esc(p.m("short_title") or p.m("title"))}</a><ul>{lis}</ul></li>\n'
    inner += (f'<section class="corr-piece" id="by-piece" aria-labelledby="h-by-piece">\n<h2 id="h-by-piece">By piece</h2>\n'
              f'<div class="prose"><ul class="fc-idx">\n{idx}</ul></div>\n</section>\n')
    simple_page(out, "track-record/index.html", pieces, "Track record", "Every dated call, and how it turned out",
                "Each test that could prove a published claim wrong, and each company scenario, with the date it was made and the date it resolves.",
                inner, "Track record: every dated call | IDRS",
                "Every dated, checkable call on IDRS: disproof tests and company scenarios as first published, when they resolve, and the outcome.", "track-record")


# ---------------------------------------------------------------- checks

BAD_WORDS = ["illustrative", "placeholder", "lorem", "TODO", "TBD"]
# Public pages name no AI tools, runs, review rounds, panels or scores (owner's instruction, 24 December 2026).
PROCESS_WORDS = [r"\bAI\b", r"\b[Rr]uns? \d+\b", r"\breviewers?\b", r"\b[Rr]eview rounds?\b", r"\bpanel of (?:five|AI|reviewers)\b", r"\bfive AI\b",
                 r"eight-round", r"20-round", r"\bowner[’']s (?:rule|note|bar)", r"\bmodels? like\b", r"\bClaude\b", r"\bLLM\b"]
# AI as an economic subject is fine: chips, demand, the Xiaomi segment, AI costs
PROCESS_OK = [r"Cars, AI", r"cars, AI", r"AI[- ](?:boom|demand|chips?|costs?|work|related|spread|servers?|build)", r"its AI work", r"AI and other",
              r"higher AI", r"for AI", r"to AI\b", r"AI spread", r"[Tt]he AI boom"]
STRIP_WORDS = 150   # the four-part argument strip, all columns together (the approved design shows about 75)
PARA_WORDS = 120    # one paragraph of body text


def length_notes(pieces):
    """Word budgets asked for by the review panels (ops/site-feedback.md). Notes, not failures: a published
    piece is brought within them at its next revision, a draft before its first review round."""
    notes = []
    for p in pieces:
        strip = sum(len(plain(p.m(k)).split()) for k in ("claim", "evidence", "objection", "reply", "disproof"))
        if strip > STRIP_WORDS:
            notes.append(f"{p.slug}: argument strip is {strip} words (budget {STRIP_WORDS})")
        body = p.fill(p.body).split("## Sources")[0]
        long = [n for n in (len(plain(b).split()) for b in re.split(r"\n\s*\n", body)
                            if b.strip() and not b.lstrip().startswith(("#", "|", "{{", "-", "1."))) if n > PARA_WORDS]
        if long:
            notes.append(f"{p.slug}: {len(long)} paragraph(s) over {PARA_WORDS} words ({', '.join(map(str, long))})")
    return notes


def check(out, pieces):
    problems = []
    for p in pieces:
        if p.is_published:
            problems += findings_problems(p)
    for dirpath, _, files in os.walk(out):
        for name in files:
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, out)
            if name.endswith((".html", ".json", ".xml", ".md", ".csv", ".js", ".css")):
                text = read(path)
                scan = re.sub(r'placeholder="[^"]*"|::placeholder', "", text) if name.endswith((".html", ".css")) else text
                for w in BAD_WORDS:
                    if re.search(r"\b" + re.escape(w) + r"\b", scan, flags=re.I):
                        problems.append(f"{rel}: contains '{w}'")
                if "{{" in text and name.endswith(".html"):
                    problems.append(f"{rel}: unresolved template token")
            if not name.endswith(".html"):
                continue
            doc = read(path)
            if not re.search(r"<title>[^<]+</title>", doc) or not re.search(r'<meta name="description" content="[^"]+', doc):
                problems.append(f"{rel}: missing title or description")
            # the owner asked on 24 December 2026 that public pages carry no reference to AI or to how runs work
            txt = re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)\b.*?</\1>", "", doc, flags=re.S))
            for w in PROCESS_WORDS:
                for m in re.finditer(w, txt):
                    ctx = txt[max(0, m.start() - 40):m.end() + 40]
                    if not any(re.search(ok, ctx) for ok in PROCESS_OK):
                        problems.append(f"{rel}: process wording '{m.group(0)}' in “{' '.join(ctx.split())}”")
            for m in re.finditer(r'(?:href|src)="([^"]+)"', doc):
                u = m.group(1)
                if u.startswith(("http://", "https://", "mailto:", "#", "data:")):
                    continue
                u = u.split("#")[0].split("?")[0]
                if u.startswith(SITE["base_path"]):
                    target = os.path.join(out, u[len(SITE["base_path"]):])
                else:
                    target = os.path.normpath(os.path.join(dirpath, u))
                if os.path.isdir(target):
                    target = os.path.join(target, "index.html")
                if not os.path.exists(target):
                    problems.append(f"{rel}: broken link {m.group(1)}")
    for p in pieces:
        src_path = os.path.join(DATA_DIR, p.slug, "SOURCES.md")
        src = read(src_path) if os.path.exists(src_path) else ""
        if not src:
            problems.append(f"{p.slug}: docs/data/{p.slug}/SOURCES.md is missing")
        files = {c["file"] for c in p.charts.get("charts", [])} | {d["file"] for d in p.charts.get("datasets", [])}
        if p.charts.get("spark"):
            files.add(p.charts["spark"]["file"])
        for f in sorted(files):
            if not os.path.exists(os.path.join(DATA_DIR, p.slug, f)):
                problems.append(f"{p.slug}: data file {f} is missing")
            if f not in src:
                problems.append(f"{p.slug}: {f} has no entry in SOURCES.md")
        for c in p.charts.get("charts", []):
            dec = (c.get("yfmt") or {}).get("dec", 1)
            rows = load_csv(p.slug, c["file"]) if os.path.exists(os.path.join(DATA_DIR, p.slug, c["file"])) else []
            for sr in c["series"]:
                dec = (sr.get("fmt") or c.get("yfmt") or {}).get("dec", 1)
                vals = [(r[c["x"]], (r.get(sr["col"]) or "").strip()) for r in rows]
                vals = [(x, t) for x, t in vals if num(t) is not None]
                if not vals:
                    continue
                if c.get("type", "line") == "bar":
                    shown = vals
                else:  # a line chart prints its first and last values, and the description its lowest and highest
                    shown = [vals[0], vals[-1], min(vals, key=lambda q: num(q[1])), max(vals, key=lambda q: num(q[1]))]
                for x, t in shown:
                    frac = t.split(".")[1] if "." in t else ""
                    if len(frac) > dec and frac[dec:].rstrip("0") == "5":
                        problems.append(f"{p.slug}: {c['file']} {sr['col']} at {x} is {t}, a half at the label's precision "
                                        f"({dec} decimals): store more decimals so it is rounded once")
        if not p.charts.get("charts"):
            problems.append(f"{p.slug}: no charts")
        if not os.path.isdir(os.path.join(ROOT, "analysis", p.slug)):
            problems.append(f"{p.slug}: analysis/{p.slug}/ script folder is missing")
    return problems


# ---------------------------------------------------------------- main

def main(argv):
    if "--help" in argv or "-h" in argv:  # print usage and stop; never build (run 64 and 65 built docs/ by accident)
        print(__doc__)
        return 0
    drafts = "--drafts" in argv
    if "--draft" in argv:  # one draft only (others' data files may not be on this clone)
        drafts = argv[argv.index("--draft") + 1]
    out = os.path.join(ROOT, "docs")
    if "--out" in argv:
        out = os.path.join(ROOT, argv[argv.index("--out") + 1])
    pieces = load_pieces(drafts)
    is_docs = os.path.abspath(out) == os.path.join(ROOT, "docs")
    if is_docs and drafts:
        raise SystemExit("Refusing to build drafts into docs/. Use --out _preview.")
    if is_docs and not any(p.is_published for p in pieces):
        print("No published piece yet: docs/ left untouched (holding page stays). Use --drafts --out _preview to preview.")
        return 0
    copy_assets(out)
    for p in pieces:
        build_piece(out, p, pieces)
    build_home(out, pieces)
    build_lists(out, pieces)
    build_data(out, pieces)
    build_about(out, pieces)
    build_404(out, pieces)
    corrections = load_corrections()
    build_corrections(out, pieces, corrections)
    forecasts = load_forecasts()
    build_track_record(out, pieces, forecasts)
    build_index(out, pieces)
    build_sitemap(out, pieces)
    print(f"Built {len(pieces)} piece(s) into {os.path.relpath(out, ROOT)}/")
    if "--check" in argv:
        problems = check(out, pieces) + corrections_problems(corrections, pieces) + forecasts_problems(forecasts, pieces)
        for pr in problems:
            print("CHECK FAILED:", pr)
        for note in length_notes(pieces):
            print("NOTE:", note)
        if problems:
            return 1
        print("Checks passed: links, assets, data files, sources, leftover text, titles, process wording, the corrections log and the track record.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

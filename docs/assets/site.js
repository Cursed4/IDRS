/* IDRS shared script: charts and the ask box. Source of truth: templates/assets/site.js. No dependencies. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  var INK = "#14213D", OX = "#7A1F2B", SLATE = "#55636B", RULE = "#C8CEC6", BAND = "#E4E8E1", THIRD = "#8E5560", BAR2 = "#7A869F";
  var STYLES = [
    { color: INK, dash: null, marker: "square", w: 2.5 },
    { color: OX, dash: null, marker: "circle", w: 2.5 },
    { color: THIRD, dash: "6 4", marker: "diamond", w: 2 },
    /* a fourth style for a series that must not read as a second red: slate-blue dashed line, its labels in slate text for contrast */
    { color: BAR2, dash: "6 4", marker: "triangle", w: 2, text: SLATE }
  ];

  function el(n, a, t) {
    var e = document.createElementNS(NS, n);
    for (var k in a) if (a[k] != null) e.setAttribute(k, a[k]);
    if (t != null) e.textContent = t;
    return e;
  }
  function fmt(v, f) {
    f = f || {};
    var d = f.dec == null ? 1 : f.dec;
    var s = Math.abs(v).toFixed(d);
    if (f.thousands) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    var z = +s.replace(/,/g, "") === 0;   /* a value that rounds to zero carries no sign ("0", not "−0") */
    return (v < 0 && !z ? "−" : (f.plus && v > 0 && !z ? "+" : "")) + (f.prefix || "") + s + (f.suffix || "");
  }
  /* "2018", "2018-03", "2018-03-15", "2018-Q2" -> decimal year; otherwise null */
  function tnum(s) {
    s = String(s);
    var m = /^(\d{4})(?:-(?:Q([1-4])|(\d{2})(?:-(\d{2}))?))?$/.exec(s);
    if (!m) return null;
    var y = +m[1];
    if (m[2]) return y + (m[2] - 1) / 4;
    if (m[3]) return y + (m[3] - 1) / 12 + (m[4] ? (m[4] - 1) / 365 : 0);
    return y;
  }
  var MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(" ");
  /* the name of a series' last period for the axis: "2025", "Oct 2026", "Q3 2026" */
  function xEnd(s) {
    var m = /^(\d{4})(?:-(?:Q([1-4])|(\d{2})))?/.exec(String(s));
    if (!m) return String(s);
    if (m[2]) return "Q" + m[2] + " " + m[1];
    if (m[3]) return MON[+m[3] - 1] + " " + m[1];
    return m[1];
  }
  function niceStep(span, target) {
    var raw = span / target, p = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10)), r = raw / p;
    return (r <= 1 ? 1 : r <= 2 ? 2 : r <= 2.5 ? 2.5 : r <= 5 ? 5 : 10) * p;
  }
  /* decimals needed to print every multiple of an axis step exactly: 25 -> 0, 2.5 -> 1, 0.2 -> 1, 0.25 -> 2 */
  function stepDec(step) {
    for (var d = 0; d < 4; d++) if (Math.abs(step * Math.pow(10, d) - Math.round(step * Math.pow(10, d))) < 1e-9) return d;
    return 4;
  }
  function marker(kind, x, y, c, small) {
    var r = small ? 3 : 4, q = small ? 4.2 : 5.5;
    if (kind === "square") return el("rect", { x: x - r, y: y - r, width: 2 * r, height: 2 * r, fill: c });
    if (kind === "triangle") return el("path", { d: "M" + x + " " + (y - q) + "L" + (x + q) + " " + (y + q * 0.8) + "L" + (x - q) + " " + (y + q * 0.8) + "Z", fill: c });
    if (kind === "diamond") return el("path", { d: "M" + x + " " + (y - q) + "L" + (x + q) + " " + y + "L" + x + " " + (y + q) + "L" + (x - q) + " " + y + "Z", fill: c });
    return el("circle", { cx: x, cy: y, r: r, fill: c });
  }
  /* width of a label as the browser will set it (falls back to an estimate where it cannot be measured) */
  function textW(svg, s, style) {
    var t = el("text", { style: style || null }, s), w = 0;
    svg.appendChild(t);
    try { w = t.getComputedTextLength(); } catch (e) { w = 0; }
    svg.removeChild(t);
    return w || String(s).length * 7.6;
  }
  /* width of the widest axis label, so the left margin always holds it */
  function tickW(svg, lo, hi, step, tf) {
    var w = 0;
    for (var v = lo; v <= hi + step / 2; v += step) w = Math.max(w, textW(svg, fmt(v, tf)));
    return w;
  }
  /* a reference line ("refs": [{"y": 0.1, "label": "…"}]) is drawn the same way on every chart: slate, dashed,
     its label just above it at the left of the plot, on a paper-coloured halo so a bar or line under it stays legible */
  function refsRange(spec, lo, hi) {
    (spec.refs || []).forEach(function (r) { if (r.y < lo) lo = r.y; if (r.y > hi) hi = r.y; });
    return [lo, hi];
  }
  function drawRefsH(svg, spec, x0, x1, Y, under) {
    if (!(spec.refs || []).length) return;
    /* what the label must not touch: every text and bar already drawn, and points along every drawn series */
    var obs = [];
    Array.prototype.forEach.call(svg.querySelectorAll("text, rect"), function (e) {
      if (e.getAttribute("fill") === BAND) return;
      try { var b = e.getBBox(); obs.push([b.x, b.y, b.x + b.width, b.y + b.height]); } catch (err) { }
    });
    Array.prototype.forEach.call(svg.querySelectorAll("path, polyline"), function (e) {
      if (!(parseFloat(e.getAttribute("stroke-width")) >= 1.5) || !e.getTotalLength) return;
      var len = e.getTotalLength();
      for (var d = 0; d <= len; d += 3) { var q = e.getPointAtLength(d); obs.push([q.x - 2, q.y - 2, q.x + 2, q.y + 2]); }
    });
    spec.refs.forEach(function (r) {
      var y = Y(r.y);
      /* on a line chart the dashed line runs under the series; on a bar chart over the bars */
      var ln = el("line", { x1: x0, x2: x1, y1: y, y2: y, stroke: SLATE, "stroke-width": 1.25, "stroke-dasharray": "5 4" }), first = under && svg.querySelector("path[fill='none']");
      if (first) svg.insertBefore(ln, first); else svg.appendChild(ln);
      if (!r.label) return;
      /* left to right, above the line first, then below it; the first spot that touches nothing wins. If the full
         label touches something everywhere, the value alone is tried; failing that, the spot that touches least */
      var best = null;
      [r.label, fmt(r.y, Object.assign({}, spec.yfmt, { plus: false }))].some(function (txt) {
        var w = textW(svg, txt, "font-weight:500");
        [[-6, y - 19, y - 3], [15, y + 3, y + 19]].some(function (pos) {
          for (var x = x0 + 6; x + w <= x1 - 2; x += 6) {
            var hits = 0;
            obs.forEach(function (o) { if (o[0] < x + w + 3 && o[2] > x - 3 && o[1] < pos[2] && o[3] > pos[1]) hits++; });
            if (!best || hits < best.hits) best = { x: x, dy: pos[0], hits: hits, t: txt };
            if (!hits) return true;
          }
          return false;
        });
        return best && !best.hits;
      });
      if (best) svg.appendChild(el("text", { x: best.x, y: y + best.dy, "text-anchor": "start", style: "fill:" + SLATE + ";font-weight:500;paint-order:stroke;stroke:#FBFCF9;stroke-width:4px;stroke-linejoin:round" }, best.t));
    });
  }
  function clear(svg) {
    while (svg.lastChild && svg.lastChild.nodeName !== "desc" && svg.lastChild.nodeName !== "title") svg.removeChild(svg.lastChild);
  }
  function lastIdx(a) { for (var i = a.length - 1; i >= 0; i--) if (a[i] != null) return i; return -1; }

  function drawLine(svg, spec, key, W) {
    var m = W < 560;
    var H = m ? 270 : Math.round(Math.min(320, Math.max(240, W * 0.41)));
    var L = 44, R = m ? 18 : 150, T = 14, B = 28;
    /* on wider screens the right margin holds the end labels: it widens for a long series name */
    /* a series that stops a point or three before the axis ends (producer prices a month behind consumer prices)
       says so in its end label: "Producer prices (Oct 2026)" */
    var endName = function (s) {
      var k = lastIdx(s.values), n0 = spec.x.length;
      return k >= 0 && k < n0 - 1 && k >= n0 - 4 && /^\d{4}-/.test(String(spec.x[k])) ? s.name + " (" + xEnd(spec.x[k]) + ")" : s.name;
    };
    if (!m) spec.series.forEach(function (s) { R = Math.max(R, Math.ceil(textW(svg, endName(s), "font-weight:500;font-size:14px")) + 22); });
    /* band notes are laid out before the plot: every band keeps its figure and its label at every width.
       A line too wide for the chart wraps at spaces (phones use "figShort" and "labelShort" first when given);
       notes of bands that would touch sideways are stacked one above the other. The plot keeps its height on phones. */
    var FIG = m ? 17 : 22, notes = (spec.bands || []).map(function (b) {
      var lines = [], room = W - 8;
      var wrap = function (text, style) {
        var out = [], cur = "";
        String(text).split(" ").forEach(function (w) { var t = cur ? cur + " " + w : w; if (cur && textW(svg, t, style) > room) { out.push(cur); cur = w; } else cur = t; });
        if (cur) out.push(cur);
        return out;
      };
      if (b.fig) {
        var fl = (m && b.figShort) ? b.figShort : (b.figLabel || ""), fw = textW(svg, b.fig, "font-size:" + FIG + "px");
        if (fl && textW(svg, fl) + 5 + fw > room) { if (b.figShort && fl !== b.figShort) fl = b.figShort; }
        if (fl && textW(svg, fl) + 5 + fw > room) { wrap(fl).forEach(function (t) { lines.push({ t: t }); }); fl = ""; }
        lines.push({ t: fl, fig: b.fig, w: (fl ? textW(svg, fl) + 5 : 0) + fw });
      }
      var bl = (m && b.labelShort) ? b.labelShort : b.label;
      if (bl) wrap(bl).forEach(function (t) { lines.push({ t: t }); });
      lines.forEach(function (ln) { if (ln.w == null) ln.w = textW(svg, ln.t); });
      var h = 0; lines.forEach(function (ln, i) { h += i ? 18 : (ln.fig ? FIG + 4 : 15); });
      return { b: b, lines: lines, h: h, w: Math.max.apply(null, lines.map(function (ln) { return ln.w; }).concat([0])) };
    });
    var noteTop = 0;   /* filled in below, once the x scale is known */
    if (notes.some(function (nb) { return nb.lines.length; })) T = m ? 30 : 54;
    var xs = spec.x.map(tnum), n = xs.length, x0 = xs[0], x1 = xs[n - 1];
    /* a dozen points or fewer (years, half-years, quarters): every point is marked, and with a label column
       ("xl") every point is named on the axis: "H1 2024" prints H1 under each point and the year once below */
    var pm = n <= 12 || !!spec.marks, xl = n <= 12 && spec.xl ? spec.xl.map(function (s) { var t = String(s), k = t.indexOf(" "); return k < 0 ? [t, ""] : [t.slice(0, k), t.slice(k + 1)]; }) : null;
    var two = xl && xl.some(function (p) { return p[1]; });
    if (two) { B += 16; H += 16; }
    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.style.height = H + "px";
    var lo = Infinity, hi = -Infinity;
    spec.series.forEach(function (s) { s.values.forEach(function (v) { if (v != null) { if (v < lo) lo = v; if (v > hi) hi = v; } }); });
    if (spec.ybase != null) { lo = Math.min(lo, spec.ybase); hi = Math.max(hi, spec.ybase); }
    var rr = refsRange(spec, lo, hi); lo = rr[0]; hi = rr[1];
    var step = niceStep(hi - lo || 1, m ? 4 : 5);
    lo = spec.ymin != null ? spec.ymin : Math.floor(lo / step) * step;
    hi = spec.ymax != null ? spec.ymax : Math.ceil(hi / step) * step;
    var tf = { dec: stepDec(step), prefix: (spec.yfmt || {}).prefix, suffix: (spec.yfmt || {}).suffix, thousands: true };
    L = Math.max(L, Math.ceil(tickW(svg, lo, hi, step, tf)) + 9);
    var X = function (t) { return L + (t - x0) * (W - L - R) / (x1 - x0 || 1); };
    var Y = function (v) { return T + (hi - v) * (H - T - B) / (hi - lo || 1); };

    /* place the band notes: each sits over the middle of its band, moved in so it never passes the chart's edge;
       a note that would touch an earlier one goes on a row above it */
    var rows = [];
    notes.forEach(function (nb) {
      if (!nb.lines.length) return;
      var cx = (X(tnum(nb.b.from)) + X(tnum(nb.b.to))) / 2;
      nb.cx = Math.max(4 + nb.w / 2, Math.min(W - 4 - nb.w / 2, cx));
      var lift = 0;
      rows.forEach(function (r) { if (nb.cx - nb.w / 2 < r.cx + r.w / 2 + 12 && nb.cx + nb.w / 2 > r.cx - r.w / 2 - 12) lift = Math.max(lift, r.lift + r.h + 6); });
      nb.lift = lift; rows.push(nb);
      noteTop = Math.max(noteTop, lift + nb.h);
    });
    var grow = Math.max(0, noteTop + (m ? 18 : 16) - T);
    if (grow) T += grow;
    /* the plot keeps a usable height at every width: notes above it and a second axis line make the chart taller,
       never the plot shorter (beside the rail at 768-1024px it had fallen to about 110px) */
    var minPlot = m ? 190 : 200;
    if (H - T - B < minPlot) H = T + B + minPlot;
    svg.setAttribute("viewBox", "0 0 " + W + " " + H); svg.style.height = H + "px";
    /* a band that starts at the point after another band ends meets it halfway between the two points,
       so two shaded periods next to each other leave no white strip between them */
    var bandX = function (b, side) {
      var t = tnum(side ? b.to : b.from), q = X(t), j = spec.x.indexOf(side ? b.to : b.from);
      (spec.bands || []).forEach(function (o) {
        if (o === b || j < 0) return;
        if (side && spec.x.indexOf(o.from) === j + 1) q = (X(t) + X(xs[j + 1])) / 2;
        if (!side && spec.x.indexOf(o.to) === j - 1) q = (X(t) + X(xs[j - 1])) / 2;
      });
      return q;
    };
    (spec.bands || []).forEach(function (b) {
      var a = bandX(b, 0), z = bandX(b, 1);
      svg.appendChild(el("rect", { x: a, y: T, width: Math.max(1, z - a), height: H - T - B, fill: BAND }));
      [a, z].forEach(function (q) { svg.appendChild(el("line", { x1: q, x2: q, y1: T, y2: H - B, stroke: SLATE, "stroke-width": 0.75 })); });
    });
    notes.forEach(function (nb) {
      if (!nb.lines.length) return;
      /* the band's figure takes the colour of the series it describes: "figS" names it by index; otherwise a series
         whose name contains the figure's label ("grocery prices" in "US grocery prices"); "figInk" is the older form */
      var fs = nb.b.figS, fl = String(nb.b.figLabel || "").toLowerCase();
      if (fs == null && fl) spec.series.forEach(function (s, i) { if (fs == null && s.name.toLowerCase().indexOf(fl) >= 0) fs = i; });
      var fst = fs != null && spec.series[fs] ? STYLES[spec.series[fs].style != null ? spec.series[fs].style : fs % STYLES.length] : null;
      var fc = fst ? (fst.text || fst.color) : (nb.b.figInk ? INK : OX);
      var y = T - 14 - nb.lift;   /* clear of the top axis label */
      for (var i = nb.lines.length - 1; i >= 0; i--) {
        var ln = nb.lines[i], t = el("text", { x: nb.cx, y: y, "text-anchor": "middle" });
        if (ln.fig) {
          if (ln.t) t.appendChild(el("tspan", { style: "fill:" + fc }, ln.t));
          t.appendChild(el("tspan", { dx: ln.t ? 5 : null, "class": "fig", style: "font-size:" + FIG + "px;fill:" + fc }, ln.fig));
        } else t.textContent = ln.t;
        svg.appendChild(t);
        y -= 18;
      }
    });
    for (var v = lo; v <= hi + step / 2; v += step) {
      var base = spec.ybase != null && Math.abs(v - spec.ybase) < step / 1e6;
      svg.appendChild(el("line", { x1: L, x2: W - R, y1: Y(v), y2: Y(v), stroke: base ? SLATE : RULE, "stroke-width": base ? 1 : 0.75 }));
      svg.appendChild(el("text", { x: L - 7, y: Y(v) + 4, "text-anchor": "end" }, fmt(v, tf)));
    }
    /* an emphasised line that falls between ticks is drawn dashed, with its value just above it inside the plot */
    if (spec.ybase != null && spec.ybase > lo && spec.ybase < hi && Math.abs((spec.ybase - lo) / step - Math.round((spec.ybase - lo) / step)) > 1e-6) {
      svg.appendChild(el("line", { x1: L, x2: W - R, y1: Y(spec.ybase), y2: Y(spec.ybase), stroke: SLATE, "stroke-width": 1, "stroke-dasharray": "5 4" }));
      svg.appendChild(el("text", { x: L + 6, y: Y(spec.ybase) - 5, "text-anchor": "start", fill: SLATE }, fmt(spec.ybase, tf)));
    }
    var ys = Math.ceil(x0), ye = Math.floor(x1), span = ye - ys, maxT = Math.max(2, Math.floor((W - L - R) / 62));
    var ystep = [1, 2, 5, 10, 20, 25, 50].filter(function (s) { return span / s <= maxT; })[0] || 50;
    if (xl) {
      var widest = 0; xl.forEach(function (p) { widest = Math.max(widest, textW(svg, p[0])); });
      var skip = Math.max(1, Math.ceil((widest + 8) / ((W - L - R) / Math.max(1, n - 1)))), prev = null, edge = -1e9;
      xl.forEach(function (p, j) {
        if (j % skip === 0) svg.appendChild(el("text", { x: X(xs[j]), y: H - B + 20, "text-anchor": "middle" }, p[0]));
        if (p[1] && p[1] !== prev) {   /* the second line (the year) is printed once per change, moved right if it would touch the one before */
          var w2 = textW(svg, p[1]), left = j === 0 ? X(xs[j]) - 8 : Math.max(X(xs[j]) - w2 / 2, edge + 6);
          svg.appendChild(el("text", { x: left, y: H - B + 36, "text-anchor": "start" }, p[1]));
          edge = left + w2;
        }
        prev = p[1];
      });
    } else {
      /* regular ticks are evenly spaced, every gap the same: on round years when the first year is one
         (2000, 2005, 2010), otherwise counted from the first year (2003, 2008, 2013). The end of the series is not
         a regular tick: it is named at the last point, in ink, with its month or quarter ("Oct 2026", "Q3 2026"),
         and a short tick marks it, so an end that does not fall on the step does not read as an uneven gap.
         Regular ticks that would touch the end label are left out. On phones, band edges that fall on whole years
         are named when there is room (readers asked where the shaded periods begin and end). */
      var gapX = textW(svg, "2000") + 10, endT = xEnd(spec.x[n - 1]), endW = textW(svg, endT, "font-weight:500");
      var endX = Math.min(X(x1), W - endW / 2 - 1);   /* never past the chart's right edge */
      var room = function (xv, w) { return endX - endW / 2 - (xv + w / 2) >= 10; };
      var yrs = [];
      for (var yv = ys; yv <= ye; yv += ystep) if (room(X(yv), gapX - 10) && (yv === ys || X(yv) - X(ys) >= gapX)) yrs.push(yv);
      if (m) (spec.bands || []).forEach(function (b) {
        [b.from, b.to].forEach(function (e) {
          var t = tnum(e); if (t == null || t !== Math.round(t) || t <= x0 || t >= x1 || yrs.indexOf(t) >= 0) return;
          if (room(X(t), gapX - 10) && yrs.every(function (q) { return Math.abs(X(q) - X(t)) >= gapX; })) yrs.push(t);
        });
      });
      yrs.forEach(function (yv) { svg.appendChild(el("text", { x: X(yv), y: H - 8, "text-anchor": "middle" }, yv)); });
      if (n > 1) {
        svg.appendChild(el("line", { x1: X(x1), x2: X(x1), y1: H - B, y2: H - B + 5, stroke: INK, "stroke-width": 1 }));
        svg.appendChild(el("text", { x: endX, y: H - 8, "text-anchor": "middle", style: "fill:" + INK + ";font-weight:500" }, endT));
      }
    }

    var ends = [];
    spec.series.forEach(function (s, i) {
      var st = STYLES[s.style != null ? s.style : i % STYLES.length], d = "", pen = false;
      s.values.forEach(function (val, j) {
        if (val == null) { pen = false; return; }
        if (pen && s.step && s.values[j - 1] != null) d += "L" + X(xs[j]).toFixed(1) + " " + Y(s.values[j - 1]).toFixed(1) + " ";
        d += (pen ? "L" : "M") + X(xs[j]).toFixed(1) + " " + Y(val).toFixed(1) + " "; pen = true;
      });
      var p = { d: d, fill: "none", stroke: st.color, "stroke-width": st.w, "stroke-linejoin": "round" };
      if (st.dash) p["stroke-dasharray"] = st.dash;
      svg.appendChild(el("path", p));
      var k = lastIdx(s.values);
      if (k < 0) return;
      if (pm) s.values.forEach(function (val, j) { if (val != null && j !== k) svg.appendChild(marker(st.marker, X(xs[j]), Y(val), st.color, true)); });
      svg.appendChild(marker(st.marker, X(xs[k]), Y(s.values[k]), st.color));
      if (!s.noEnd) ends.push({ y: Y(s.values[k]), x: X(xs[k]), name: endName(s), val: fmt(s.values[k], s.fmt ? Object.assign({}, spec.yfmt, s.fmt) : spec.yfmt), color: st.text || st.color });
    });
    /* chosen points may carry their value ("labels": [{"x": "2024-Q4", "s": 1}]), so that a number in the title can be found on the chart */
    (spec.labels || []).forEach(function (l) {
      var j = spec.x.indexOf(l.x), sr = spec.series[l.s || 0];
      if (j < 0 || !sr || sr.values[j] == null) return;
      var st = STYLES[sr.style != null ? sr.style : (l.s || 0) % STYLES.length];
      /* the first point sits on the axis: its label goes to the right of the marker, clear of the axis labels ("above" or "below" moves it off the line) */
      /* "dx"/"dy" shift a label by pixels and "anchor" sets its alignment, for labels that would sit on another line */
      var first = j === 0, a = { x: X(xs[j]) + (first ? 9 : 0) + (l.dx || 0), y: Y(sr.values[j]) + (l.below ? 19 : (first && !l.above ? 4 : -9)) + (l.dy || 0), "text-anchor": l.anchor || (first ? "start" : "middle"), style: "fill:" + (st.text || st.color) + ";font-weight:500" };
      svg.appendChild(el("text", a, l.text || fmt(sr.values[j], sr.fmt ? Object.assign({}, spec.yfmt, sr.fmt) : spec.yfmt)));
    });
    if (!m) {
      ends.sort(function (a, b) { return a.y - b.y; });
      for (var i = 1; i < ends.length; i++) if (ends[i].y - ends[i - 1].y < 46) ends[i].y = ends[i - 1].y + 46;
      var over = ends.length ? ends[ends.length - 1].y + 17 - (H - 28) : 0;   /* the lowest value stays clear of the year labels */
      if (over > 0) ends.forEach(function (e) { e.y -= over; });
      ends.forEach(function (e) {
        svg.appendChild(el("text", { x: e.x + 12, y: e.y - 3, style: "fill:" + e.color + ";font-weight:500;font-size:14px" }, e.name));
        svg.appendChild(el("text", { x: e.x + 12, y: e.y + 17, style: "fill:" + e.color + ";font-size:17px;font-weight:500" }, e.val));
      });
    }
    drawRefsH(svg, spec, L, W - R, Y, true);
    if (key) {
      key.classList.toggle("on", m);
      /* on phones the legend lists the series in the order their lines end, top first */
      if (!key._orig) key._orig = Array.prototype.slice.call(key.children);
      var order = key._orig.slice();
      if (m && order.length === spec.series.length) {
        var endY = spec.series.map(function (s) { var k = lastIdx(s.values); return k < 0 ? 1e9 : Y(s.values[k]); });
        order = order.map(function (c, i) { return [c, endY[i], i]; }).sort(function (a, b) { return a[1] - b[1] || a[2] - b[2]; }).map(function (q) { return q[0]; });
      }
      order.forEach(function (c) { key.appendChild(c); });
    }
  }

  function drawBar(svg, spec, key, W) {
    var m = W < 560, n = spec.x.length, S = spec.series.length;
    var H = m ? 270 : Math.round(Math.min(320, Math.max(240, W * 0.41)));
    var L = 44, R = 10, T = 26, B = 30;
    /* the scale comes first: the left margin is sized to the widest axis label */
    var lo = 0, hi = 0;
    spec.series.forEach(function (s) { s.values.forEach(function (v) { if (v != null) { if (v < lo) lo = v; if (v > hi) hi = v; } }); });
    var rr = refsRange(spec, lo, hi); lo = rr[0]; hi = rr[1];
    var step = niceStep(hi - lo || 1, 4);
    lo = spec.ymin != null ? spec.ymin : Math.floor(lo / step) * step; hi = spec.ymax != null ? spec.ymax : Math.ceil(hi / step) * step;
    var tf = { dec: stepDec(step), prefix: (spec.yfmt || {}).prefix, suffix: (spec.yfmt || {}).suffix, thousands: true };
    L = Math.max(L, Math.ceil(tickW(svg, lo, hi, step, tf)) + 9);
    /* category labels (not years) are wrapped to the width of their slot, and every one is shown */
    var labs = (m && spec.xm) ? spec.xm : spec.x, stagger = 0;
    var words = labs.some(function (x) { return /[A-Za-z]{2}/.test(String(x)); });
    var cpl = Math.max(6, Math.floor(((W - L - R) / n - 4) / 6.7)), wrapped = null, maxLines = 1;
    if (words) {
      /* a label may carry a second fact after "|": it starts on a new line, is set darker, and sits on the same
         line under every bar; it is wrapped only if it cannot fit its slot */
      var wrapText = function (text, limit) {
        var out = [], cur = "";
        String(text).split(" ").forEach(function (w) {
          if (cur && (cur + " " + w).length > limit) { out.push(cur); cur = w; } else cur = cur ? cur + " " + w : w;
        });
        if (cur) out.push(cur);
        return out;
      };
      var slotW = (W - L - R) / n;
      var parts = labs.map(function (lab) {
        var p = String(lab).split("|"), second = p.length > 1 ? p.slice(1).join(" ") : null;
        return { first: wrapText(p[0], cpl), second: second == null ? [] : (textW(svg, second, "font-weight:500") > slotW - 14 ? wrapText(second, cpl) : [second]) };
      });
      var maxFirst = 1; parts.forEach(function (p) { if (p.first.length > maxFirst) maxFirst = p.first.length; });
      wrapped = parts.map(function (p) {
        var out = p.first.slice();
        if (p.second.length) { while (out.length < maxFirst) out.push(""); out.firstPart = out.length; out = out.concat(p.second); out.firstPart = maxFirst; }
        if (out.length > maxLines) maxLines = out.length;
        return out;
      });
      B = 14 + 16 * maxLines; H += 16 * (maxLines - 1);
      /* on a phone, labels too wide for their slot are staggered: every second one moves down a row */
      if (m && wrapped.some(function (ls) { return ls.some(function (ln) { return textW(svg, ln) > slotW - 4; }); })) {
        stagger = 16 * maxLines; B += stagger; H += stagger;
      }
    }
    /* short labels (years, codes) that would touch on a phone are set on two rows, alternately */
    var every = (m && spec.xm) ? 1 : Math.ceil(n / Math.max(1, Math.floor((W - L - R) / 58))), stag2 = false;
    if (!words && m && labs.some(function (x) { return textW(svg, String(x)) > (W - L - R) / n * every - 6; })) {
      /* short phone labels ("xm") that would still touch on two rows (25 or more yearly bars) are thinned instead:
         one row, every k-th label, with k the fewest that leaves a gap, and the last bar always named */
      var wx = 0; labs.forEach(function (x) { wx = Math.max(wx, textW(svg, String(x))); });
      if (spec.xm && wx > (W - L - R) / n * 2 - 6) every = Math.ceil((wx + 8) / ((W - L - R) / n));
      else { stag2 = true; B += 16; H += 16; }
    }
    /* groups ("groups": [{"start": 0, "label": "…"}]): a thin rule between groups and each group's name above
       its bars, wrapped to the group's width */
    var groups = (spec.groups || []).map(function (g, i, a) { return { start: g.start, end: i + 1 < a.length ? a[i + 1].start : n, label: g.label }; });
    var gLines = 0;
    groups.forEach(function (g) {
      var room = (W - L - R) / n * (g.end - g.start) - 8, out = [], cur = "";
      String(g.label).split(" ").forEach(function (w) { var t = cur ? cur + " " + w : w; if (cur && textW(svg, t, "font-weight:500") > room) { out.push(cur); cur = w; } else cur = t; });
      if (cur) out.push(cur);
      g.lines = out; gLines = Math.max(gLines, out.length);
    });
    if (gLines) { T += 4 + 16 * gLines; H += 4 + 16 * gLines; }
    var PH = H - T - B;   /* height of the plot; H may still grow to make room under negative bars */
    var Y = function (v) { return T + (hi - v) * PH / (hi - lo || 1); };
    for (var v = Math.ceil(lo / step - 1e-9) * step; v <= hi + step / 1e6; v += step) {
      var z = Math.abs(v) < step / 1e6;
      svg.appendChild(el("line", { x1: L, x2: W - R, y1: Y(v), y2: Y(v), stroke: z ? INK : RULE, "stroke-width": z ? 1 : 0.75 }));
      svg.appendChild(el("text", { x: L - 7, y: Y(v) + 4, "text-anchor": "end" }, fmt(v, tf)));
    }
    var slot = (W - L - R) / n, gw = Math.min(slot * (S > 1 ? (m ? 0.9 : 0.84) : 0.72), 90 * S), bw = gw / S;
    /* value labels are measured as the browser sets them. One series: a label may be as wide as its slot; if the
       full label (with unit) would touch its neighbours, drop the unit and keep the decimals (the line under the
       title gives the unit). Several series: each label must sit within its own bar with a gap to the next;
       try the full label, then no unit, then whole numbers, and only then leave the labels out */
    var lf = spec.yfmt || {}, widest = function (f) {
      var mx = 0;
      spec.series.forEach(function (s) { s.values.forEach(function (v) { if (v != null) mx = Math.max(mx, textW(svg, fmt(v, f), "font-weight:500")); }); });
      return mx;
    };
    var bare = { dec: lf.dec, plus: lf.plus, thousands: lf.thousands }, labelVals = true;
    if (S === 1) {
      if (widest(lf) > slot - 8) lf = bare;
      if (widest(lf) > slot - 4) labelVals = false;
    } else if (widest(lf) > bw - 4) {
      if (widest(bare) <= bw - 4) lf = bare;
      /* whole numbers only when no value is below 10 in size: 0.63 must never be printed as 1 */
      else if (spec.series.every(function (s) { return s.values.every(function (v) { return v == null || v === 0 || Math.abs(v) >= 10; }); }) && widest({ dec: 0, thousands: true }) <= bw - 1) lf = { dec: 0, thousands: true };
      else labelVals = false;
    }
    /* a label under a negative bar must not run into the category labels: add the room it needs */
    var pad = 0, minV = 0;
    spec.series.forEach(function (s) { s.values.forEach(function (v) { if (v != null && v < minV) minV = v; }); });
    /* "labelBars": [indices] labels those bars even when the others are too narrow for labels */
    /* when the other labels are left out, the highlighted bar keeps its value (readers on phones could not find
       the number a title quotes); "labelBars" chooses other bars instead */
    var hlOne = spec.highlight == null || typeof spec.highlight === "number" || spec.highlight.length === 1;   /* one bar singled out, not a class of bars */
    var lb = spec.labelBars || [], onlyLb = !labelVals && (lb.length > 0 || (S === 1 && hlOne));
    if ((labelVals || onlyLb) && minV < 0) pad = Math.max(0, Math.ceil(Y(minV) + 22 - (T + PH)));
    H += pad;
    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.style.height = H + "px";
    spec.x.forEach(function (lab, j) {
      var gx = L + slot * j + (slot - gw) / 2;
      spec.series.forEach(function (s, i) {
        var val = s.values[j]; if (val == null) return;
        var hl = S === 1 ? (spec.highlight == null ? j === n - 1 : (spec.highlight === j || (spec.highlight.indexOf && spec.highlight.indexOf(j) >= 0))) : i === 0;
        var a = { x: gx + bw * i + (S > 1 ? 1 : 0), y: Math.min(Y(val), Y(0)), width: Math.max(1, bw - (S > 1 ? 2 : 0)), height: Math.max(1, Math.abs(Y(val) - Y(0))), fill: hl ? INK : BAR2 };
        svg.appendChild(el("rect", a));
        if (labelVals || (onlyLb && (lb.length ? lb.indexOf(j) >= 0 : hl))) {
          /* a label wider than its slot is moved in so it never passes the chart's left or right edge */
          var vt = fmt(val, lf), vw = textW(svg, vt, "font-weight:500"), vx = Math.max(L + vw / 2 + 1, Math.min(W - vw / 2 - 1, gx + bw * i + bw / 2));
          svg.appendChild(el("text", { x: vx, y: val >= 0 ? Y(val) - 6 : Y(val) + 16, "text-anchor": "middle", style: "fill:" + INK + ";font-weight:500" }, vt));
        }
      });
      if (wrapped) {
        wrapped[j].forEach(function (ln, k) {
          var second = wrapped[j].firstPart != null && k >= wrapped[j].firstPart;
          svg.appendChild(el("text", { x: L + slot * j + slot / 2, y: T + PH + pad + 20 + 16 * k + (j % 2 ? stagger : 0), "text-anchor": "middle", style: second ? "fill:" + INK + ";font-weight:500" : null }, ln));
        });
      } else if ((j % every === 0 && (n - 1 - j >= every * 0.6 || j === n - 1)) || j === n - 1) svg.appendChild(el("text", { x: L + slot * j + slot / 2, y: H - 8 - (stag2 && Math.round(j / every) % 2 === 0 ? 16 : 0), "text-anchor": "middle" }, labs[j]));
    });
    groups.forEach(function (g, i) {
      var gx = L + slot * g.start;
      if (i > 0) svg.appendChild(el("line", { x1: gx, x2: gx, y1: T - 34 - 16 * (gLines - 1), y2: T + PH + pad, stroke: SLATE, "stroke-width": 0.75 }));
      g.lines.forEach(function (ln, k) { svg.appendChild(el("text", { x: gx + (i > 0 ? 6 : 0), y: T - 22 - 16 * (gLines - 1 - k), "text-anchor": "start", style: "fill:" + SLATE + ";font-weight:500" }, ln)); });
    });
    drawRefsH(svg, spec, L, W - R, Y);
    if (key) key.classList.toggle("on", S > 1);
  }

  /* bar charts of named categories on phones (under 560px) are drawn as horizontal bars: the full category name
     on its own line, the bar under it from a zero line, the value at the bar's end. A second series is drawn
     thinner as well as lighter, so the two differ by more than colour. Years and other short labels keep
     vertical bars */
  function drawHBar(svg, spec, key, W) {
    var n = spec.x.length, S = spec.series.length, lf = spec.yfmt || {};
    var lo = 0, hi = 0;
    spec.series.forEach(function (s) { s.values.forEach(function (v) { if (v != null) { if (v < lo) lo = v; if (v > hi) hi = v; } }); });
    var rr = refsRange(spec, lo, hi); lo = rr[0]; hi = rr[1];
    var negW = 0, posW = 0, VS = "font-weight:500";
    spec.series.forEach(function (s) { s.values.forEach(function (v) { if (v == null) return; var w = textW(svg, fmt(v, lf), VS); if (v < 0) negW = Math.max(negW, w); else posW = Math.max(posW, w); }); });
    var P0 = lo < 0 ? Math.ceil(negW) + 8 : 0, P1 = W - Math.ceil(posW) - 8;
    var X = function (v) { return P0 + (v - lo) * (P1 - P0) / (hi - lo || 1); };
    var fit = function (text, style) {
      var out = [], cur = "";
      String(text).split(" ").forEach(function (w) {
        var t = cur ? cur + " " + w : w;
        if (cur && textW(svg, t, style) > W) { out.push(cur); cur = w; } else cur = t;
      });
      if (cur) out.push(cur);
      return out;
    };
    var y = (spec.refs || []).length ? 20 : 0, items = [], gstart = {};
    (spec.groups || []).forEach(function (g) { gstart[g.start] = g.label; });
    spec.x.forEach(function (lab, j) {
      /* a group's name opens its rows, under a rule that separates it from the group before */
      if (gstart[j] != null) {
        if (j > 0) { y += 6; items.push(["grule", y]); y += 4; }
        fit(gstart[j], VS).forEach(function (t) { y += 17; items.push(["group", t, y]); });
        y += 2;
      }
      var p = String(lab).split("|"), first = p[0], second = p.length > 1 ? p.slice(1).join(" ") : null;
      var lines = fit(first, null).map(function (t) { return { t: t }; });
      if (second) {
        var last = lines[lines.length - 1], joined = last.t + " · " + second;
        if (textW(svg, joined, VS) <= W) { last.second = second; } else fit(second, VS).forEach(function (t) { lines.push({ t: t, dark: true }); });
      }
      lines.forEach(function (ln) { y += 17; items.push(["label", ln, y]); });
      y += 5;
      var top = y - 2;
      spec.series.forEach(function (s, i) {
        var val = s.values[j], bh = S > 1 ? (i === 0 ? 14 : 9) : 16;
        if (val != null) items.push(["bar", val, y, bh, i, j]);
        y += bh + 4;
      });
      items.push(["zero", top, y - 1]);   /* the zero line runs beside each row's bars only, never through a label */
      y += 9;
    });
    var H = Math.ceil(y);
    svg.setAttribute("viewBox", "0 0 " + W + " " + H);
    svg.style.height = H + "px";
    /* reference lines run down the whole chart at their value, named at the top */
    (spec.refs || []).forEach(function (r) {
      var rx = X(r.y);
      svg.appendChild(el("line", { x1: rx, x2: rx, y1: 16, y2: H, stroke: SLATE, "stroke-width": 1.25, "stroke-dasharray": "5 4" }));
      if (r.label) {
        var right = rx + 4 + textW(svg, r.label, VS) <= W;
        svg.appendChild(el("text", { x: right ? rx + 4 : rx - 4, y: 12, "text-anchor": right ? "start" : "end", style: "fill:" + SLATE + ";" + VS }, r.label));
      }
    });
    items.forEach(function (it) {
      if (it[0] === "grule") { svg.appendChild(el("line", { x1: 0, x2: W, y1: it[1], y2: it[1], stroke: SLATE, "stroke-width": 0.75 })); return; }
      if (it[0] === "group") { svg.appendChild(el("text", { x: 0, y: it[2], style: "fill:" + SLATE + ";" + VS + ";text-transform:none" }, it[1])); return; }
      if (it[0] === "zero") { svg.appendChild(el("line", { x1: X(0), x2: X(0), y1: it[1], y2: it[2], stroke: INK, "stroke-width": 1 })); return; }
      if (it[0] === "label") {
        var t = el("text", { x: 0, y: it[2], style: it[1].dark ? "fill:" + INK + ";" + VS : null }, it[1].t);
        if (it[1].second) { t.appendChild(el("tspan", { style: "fill:" + INK + ";" + VS }, " · " + it[1].second)); }
        svg.appendChild(t);
        return;
      }
      var val = it[1], by = it[2], bh = it[3], i = it[4], j = it[5];
      var hl = S === 1 ? (spec.highlight == null ? j === n - 1 : (spec.highlight === j || (spec.highlight.indexOf && spec.highlight.indexOf(j) >= 0))) : i === 0;
      var x0 = Math.min(X(val), X(0)), w = Math.max(1, Math.abs(X(val) - X(0)));
      svg.appendChild(el("rect", { x: x0, y: by, width: w, height: bh, fill: hl ? INK : BAR2 }));
      svg.appendChild(el("text", { x: val < 0 ? X(val) - 5 : X(val) + 5, y: by + bh / 2 + 4.5, "text-anchor": val < 0 ? "end" : "start", style: "fill:" + INK + ";" + VS }, fmt(val, lf)));
    });
    if (key) key.classList.toggle("on", S > 1);
  }

  function initCharts() {
    var figs = document.querySelectorAll("figure.chart[data-chart]"), all = [];
    Array.prototype.forEach.call(figs, function (fig) {
      var src = fig.querySelector("script[type='application/json']"), svg = fig.querySelector(":scope > svg"), key = fig.querySelector(".key");
      if (!src || !svg) return;
      var spec;
      try { spec = JSON.parse(src.textContent); } catch (e) { return; }
      var lastW = 0;
      function draw(force) {
        var W = Math.round(svg.clientWidth);
        if (!W || (W === lastW && force !== true)) return;
        lastW = W; clear(svg);
        var named = spec.type === "bar" && spec.x.some(function (x) { return /[A-Za-z]{2}/.test(String(x)); });
        /* named bars turn horizontal on phones, at any width when a word or year range cannot fit under its bar,
           and always when the chart sets "horizontal": true */
        var crowded = named && spec.x.some(function (x) { return String(x).split(/[ |]/).some(function (w) { return textW(svg, w) > (W - 54) / spec.x.length - 6; }); });
        (spec.type === "bar" ? ((W < 560 || crowded || spec.horizontal) && named ? drawHBar : drawBar) : drawLine)(svg, spec, key, W);
      }
      draw(); all.push(draw);
      if (window.ResizeObserver) new ResizeObserver(function () { draw(); }).observe(svg); else window.addEventListener("resize", function () { draw(); });
    });
    /* labels are measured, so draw again when the web fonts have arrived */
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { all.forEach(function (d) { d(true); }); });
  }

  /* ---------- ask box ---------- */
  var STOP = "a an and are as at be but by do does did for from has have how in into is it its of on or that the their this to was were what when which who why will with would than then so if not no can could should about over under after before more most much many very any all each".split(" ");
  function toks(s) {
    return (String(s).toLowerCase().match(/[a-z0-9À-ɏ]+/g) || []).filter(function (w) { return w.length > 1 && STOP.indexOf(w) < 0; })
      .map(function (w) { return w.length > 4 ? w.replace(/(ies|es|s|ing|ed)$/, "") : w; });
  }
  function rank(index, q, k) {
    var qt = toks(q), out = [];
    if (!qt.length) return out;
    (index.passages || []).forEach(function (p) {
      var body = toks(p.text), head = toks(p.title + " " + p.section), score = 0;
      qt.forEach(function (w) {
        var c = 0; body.forEach(function (b) { if (b === w) c++; });
        if (c) score += 1 + Math.log(c);
        if (head.indexOf(w) >= 0) score += 2;
      });
      if (score > 0) out.push({ p: p, score: score / Math.sqrt(8 + body.length / 40) });
    });
    out.sort(function (a, b) { return b.score - a.score; });
    return out.slice(0, k).map(function (o) { return o.p; });
  }
  function snippet(text, q) {
    var qt = toks(q), sents = String(text).split(/(?<=[.?!])\s+/), best = sents[0] || "", bs = -1;
    sents.forEach(function (s) { var t = toks(s), c = 0; qt.forEach(function (w) { if (t.indexOf(w) >= 0) c++; }); if (c > bs) { bs = c; best = s; } });
    return best.length > 220 ? best.slice(0, 217).replace(/\s+\S*$/, "") + "…" : best;
  }
  function initAsk() {
    var f = document.getElementById("askf"), q = document.getElementById("askq"), th = document.getElementById("thread");
    if (!f || !q || !th) return;
    var root = document.body.getAttribute("data-root") || "", tq = document.getElementById("tq"), ta = document.getElementById("ta"), tl = document.getElementById("tl");
    var indexP = null;
    function index() {
      if (!indexP) indexP = fetch(root + "search-index.json").then(function (r) { if (!r.ok) throw new Error("index"); return r.json(); });
      return indexP;
    }
    function links(items, question) {
      while (tl.firstChild) tl.removeChild(tl.firstChild);
      items.forEach(function (p) {
        var li = document.createElement("li"), a = document.createElement("a"), s = document.createElement("span");
        a.href = root + p.url; a.textContent = p.title + (p.section ? ": " + p.section : "");
        li.appendChild(a);
        if (p.text) { s.textContent = snippet(p.text, question); li.appendChild(s); }
        tl.appendChild(li);
      });
    }
    function local(text) {
      return index().then(function (ix) {
        var hits = rank(ix, text, 3);
        if (!hits.length) { ta.textContent = (ix.passages || []).length ? "Nothing on this site matches that question yet. Try the names of countries, companies or indicators." : "No research has been published yet, so there is nothing to search."; links([], text); return; }
        ta.textContent = "The closest passages in the research:"; links(hits, text);
      }).catch(function () { ta.textContent = "The search index could not be loaded. Please use the Analyses and Companies pages."; links([], text); });
    }
    function go(text) {
      text = String(text).trim().slice(0, 300);
      th.classList.add("on");
      if (!text) { tq.textContent = ""; ta.textContent = "Type a question first."; links([], ""); q.focus(); return; }
      tq.textContent = text; q.value = ""; ta.textContent = "Looking…"; links([], text);
      var ep = (window.CHAT_ENDPOINT || "").trim();
      if (!ep) return local(text);
      fetch(ep, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify({ question: text }) })
        .then(function (r) { return r.json().then(function (j) { if (!r.ok || !j.answer) throw new Error(j.error || "chat"); return j; }); })
        .then(function (j) { ta.textContent = j.answer; links((j.sources || []).map(function (s) { return { title: s.title, section: s.section, url: s.url }; }), text); })
        .catch(function () { return local(text); });
    }
    f.addEventListener("submit", function (e) { e.preventDefault(); go(q.value); });
    Array.prototype.forEach.call(document.querySelectorAll(".try button"), function (b) { b.addEventListener("click", function () { go(b.textContent); }); });
  }

  /* a table wider than its box scrolls sideways; say so under it */
  function initTables() {
    var boxes = document.querySelectorAll(".tbl");
    function mark() {
      Array.prototype.forEach.call(boxes, function (b) {
        var more = b.scrollWidth > b.clientWidth + 1, pin = false, hr = b.querySelector("thead tr");
        b.classList.toggle("more", more);
        /* with five or more columns on a phone, a pinned last column hides the one before it: only the first stays */
        if (more && hr && hr.cells.length >= 3 && (hr.cells.length <= 4 || b.clientWidth >= 560)) pin = hr.cells[0].getBoundingClientRect().width + hr.cells[hr.cells.length - 1].getBoundingClientRect().width <= b.clientWidth * 0.6;
        b.classList.toggle("pin", pin);
      });
    }
    mark(); window.addEventListener("resize", mark);
  }

  function start() { initCharts(); initTables(); initAsk(); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();

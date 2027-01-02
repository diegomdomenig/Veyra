"use strict";
// Chart and table helpers of the Intraday pages. Uses app.js (h, s, svgText, $, fmt, tip, tipRow, niceTicks, barPath, diverging, C).

// series colours in fixed order; green is kept for one meaning only: the time since an alpha or a strategy is tracked in paper
const SER = ["#338ced", "#e76624", "#e6c229"];
const TRACK = "#00a888";
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
// axis labels with only the decimals a tick needs (2.5%, not "3%")
const dec = (v) => (Math.abs(v - Math.round(v)) < 1e-9 ? 0 : Math.abs(v * 10 - Math.round(v * 10)) < 1e-9 ? 1
  : Math.abs(v * 100 - Math.round(v * 100)) < 1e-9 ? 2 : 3);
const numAxis = (v) => fmt.n(v, dec(v));
const pctAxis = (v) => fmt.pct(v, dec(v * 100));
const money = (v) => {
  if (v == null || !isFinite(v)) return "–";
  const a = Math.abs(v);
  const t = a >= 1e6 ? fmt.n(a / 1e6, Math.min(2, dec(a / 1e6))) + "M" : a >= 1e4 ? fmt.int(a / 1e3) + "k"
    : a >= 1e3 ? fmt.n(a / 1e3, 1) + "k" : fmt.int(a);
  return (v < 0 && t !== "0" ? "−$" : "$") + t;
};
const moneyAxis = (v) => {
  const a = Math.abs(v), k = a >= 1e6 ? [1e6, "M"] : a >= 1e3 ? [1e3, "k"] : [1, ""];
  return (v < 0 ? "−$" : "$") + fmt.n(a / k[0], dec(a / k[0])) + k[1];
};
const cents = (v) => (v == null || !isFinite(v) ? "–" : (v < 0 ? "−$" : "$") + Math.abs(v).toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 }));
const neg = (v) => (v != null && v < 0 ? "neg" : "");

// --------------------------------------------------------------------------- series
const cum = (a) => { let c = 0; return a.map((v) => (c += v ?? 0)); };
function trailing(a, k) {
  if (k <= 1) return a.slice();
  const out = new Array(a.length).fill(null);
  let sum = 0;
  for (let i = 0; i < a.length; i++) {
    sum += a[i] ?? 0;
    if (i >= k) sum -= a[i - k] ?? 0;
    out[i] = sum / Math.min(i + 1, k);
  }
  return out;
}
function rollingSharpe(a, k = 252) {
  const out = new Array(a.length).fill(null);
  let s1 = 0, s2 = 0;
  for (let i = 0; i < a.length; i++) {
    const v = a[i] ?? 0;
    s1 += v; s2 += v * v;
    if (i >= k) { const u = a[i - k] ?? 0; s1 -= u; s2 -= u * u; }
    if (i >= k - 1) {
      const m = s1 / k, sd = Math.sqrt(Math.max(0, (s2 - k * m * m) / (k - 1)));
      out[i] = sd > 0 ? (m / sd) * Math.sqrt(252) : null;
    }
  }
  return out;
}
function drawdown(a) {
  let c = 0, peak = 0;
  return a.map((v) => { c += v ?? 0; peak = Math.max(peak, c); return c - peak; });
}

// --------------------------------------------------------------------------- charts
const swatch = (color, name) => h("span", {}, h("i", { style: `background:${color}` }), name);
const legend = (series, tracked = false) => h("div", { class: "legend" }, series.flatMap((x) =>
  (tracked && x.track ? [swatch(x.color, x.name + ", backtest"), swatch(TRACK, x.name + ", tracked in paper")] : [swatch(x.color, x.name)])));

// where the time axis gets its labels: years, months or days, by how long it is
function timeTicks(dates, pw) {
  const span = dates.length;
  const key = span > 420 ? (d) => d.slice(0, 4) : span > 45 ? (d) => d.slice(0, 7) : (d) => d;
  const label = span > 420 ? (d) => d.slice(0, 4) : span > 45 ? (d) => `${MONTHS[+d.slice(5, 7) - 1]} ’${d.slice(2, 4)}` : (d) => `${+d.slice(8)} ${MONTHS[+d.slice(5, 7) - 1]}`;
  const at = [];
  dates.forEach((d, i) => { if (!i || key(d) !== key(dates[i - 1])) at.push(i); });
  const every = Math.max(1, Math.ceil(at.length / Math.max(1, pw / 54)));
  const kept = at.filter((_, k) => k % every === 0), room = (i, j) => ((j - i) / Math.max(1, span - 1)) * pw >= 46;
  if (span <= 45 && !kept.includes(span - 1)) kept.push(span - 1); // the newest day
  return kept.filter((i, k) => k === kept.length - 1 || room(i, kept[k + 1])).map((i) => [i, label(dates[i])]); // a label too near the next one gives way
}

// time series on one axis, crosshair and tooltip on every series. o.since: the first tracked day; from there a series with ``track`` is green
function lines(host, dates, series, o = {}) {
  const { height = 230, yfmt = pctAxis, tfmt = null, area = false, zero = true, since = null } = o;
  const tf = tfmt || yfmt, n = dates.length;
  if (!n) { host.replaceChildren(h("p", { class: "empty" }, "No sessions in this range.")); return; }
  const all = series.flatMap((x) => x.values).filter((v) => v != null && isFinite(v));
  if (!all.length) { host.replaceChildren(h("p", { class: "empty" }, "Too few sessions in this range.")); return; }
  const W = Math.max(300, host.clientWidth), H = height, m = { l: 54, r: 14, t: 20, b: 26 };
  let lo = Math.min(...all), hi = Math.max(...all);
  if (zero) { lo = Math.min(0, lo); hi = Math.max(0, hi); }
  const pad = (hi - lo) * 0.06 || Math.abs(hi) * 0.1 || 0.01; lo -= pad; hi += pad;
  const pw = W - m.l - m.r;
  const X = (i) => m.l + (n > 1 ? (i / (n - 1)) * pw : pw / 2), Y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * (H - m.t - m.b);
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": series.map((x) => x.name).join(", ") + " by session" });
  const g = s("g", { class: "grid" });
  for (const v of niceTicks(lo, hi, 5)) {
    g.append(s("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v) }));
    svg.append(svgText(m.l - 8, Y(v) + 4, yfmt(v), { "text-anchor": "end" }));
  }
  svg.prepend(g);
  let cut = since ? dates.findIndex((d) => d >= since) : -1;
  if (cut < 0) cut = n;
  if (cut > 0 && cut < n) {
    const x0 = X(cut - 1), room = W - m.r - x0 > 110;
    svg.append(s("rect", { x: x0, y: m.t, width: W - m.r - x0, height: H - m.t - m.b, fill: "rgba(0,168,136,0.09)" }));
    svg.append(s("line", { x1: x0, x2: x0, y1: m.t - 14, y2: H - m.b, stroke: TRACK, "stroke-dasharray": "3 3" }));
    svg.append(svgText(room ? x0 + 6 : x0 - 6, m.t - 6, "Tracked in paper", { "font-size": "10.5px", "text-anchor": room ? "start" : "end" }));
  }
  if (lo < 0 && hi > 0) svg.append(s("line", { class: "axis", x1: m.l, x2: W - m.r, y1: Y(0), y2: Y(0) }));
  for (const [i, t] of timeTicks(dates, pw)) {
    const end = i === n - 1 && n > 2 && n <= 45;
    if (X(i) <= W - m.r - 14 || n < 3 || end) svg.append(svgText(end ? W - 2 : Math.max(m.l + 12, X(i)), H - 8, t, { "text-anchor": end ? "end" : "middle" }));
  }
  const stroke = (ser, a, b, color) => { // the sessions a to b
    let d = "", pen = false;
    for (let i = a; i <= b; i++) {
      const v = ser.values[i];
      if (v == null || !isFinite(v)) { pen = false; continue; }
      d += (pen ? "L" : "M") + X(i).toFixed(1) + "," + Y(v).toFixed(1); pen = true;
    }
    if (!d) return;
    if (area) svg.append(s("path", { d: d + `L${X(b).toFixed(1)},${Y(0).toFixed(1)}L${X(a).toFixed(1)},${Y(0).toFixed(1)}Z`, fill: color, opacity: 0.16 }));
    svg.append(s("path", { d, fill: "none", stroke: color, "stroke-width": ser.width || 2, "stroke-linejoin": "round", "stroke-linecap": "round",
      "stroke-dasharray": ser.dash || null }));
    if (n < 3 && a === b) svg.append(s("circle", { cx: X(a), cy: Y(ser.values[a]), r: 4, fill: color }));
  };
  for (const ser of series) {
    if (ser.track && cut < n) {
      if (cut > 0) stroke(ser, 0, cut - 1, ser.color);
      stroke(ser, Math.max(0, cut - 1), n - 1, TRACK);
    } else stroke(ser, 0, n - 1, ser.color);
  }
  const colorAt = (ser, i) => (ser.track && i >= cut ? TRACK : ser.color);
  const cross = s("line", { x1: 0, x2: 0, y1: m.t, y2: H - m.b, stroke: C.axis, opacity: 0 });
  const dots = series.map(() => s("circle", { r: 4.5, stroke: C.surface, "stroke-width": 2, opacity: 0 }));
  svg.append(cross, ...dots);
  const hit = s("rect", { x: m.l, y: m.t, width: pw, height: H - m.t - m.b, fill: "transparent" });
  hit.addEventListener("mousemove", (e) => {
    const r = svg.getBoundingClientRect();
    const i = Math.max(0, Math.min(n - 1, Math.round(((e.clientX - r.left - m.l) / pw) * (n - 1))));
    cross.setAttribute("x1", X(i)); cross.setAttribute("x2", X(i)); cross.setAttribute("opacity", 1);
    series.forEach((ser, k) => {
      const v = ser.values[i];
      dots[k].setAttribute("opacity", v == null ? 0 : 1);
      if (v != null) { dots[k].setAttribute("cx", X(i)); dots[k].setAttribute("cy", Y(v)); dots[k].setAttribute("fill", colorAt(ser, i)); }
    });
    tip.show(e, `<div class="t">${fmt.date(dates[i])}${since && i >= cut ? " · tracked in paper" : ""}</div>` +
      series.map((ser) => tipRow(ser.name, ser.values[i] == null ? "–" : tf(ser.values[i]), colorAt(ser, i))).join("") + (o.extra ? o.extra(i) : ""));
  });
  hit.addEventListener("mouseleave", () => { cross.setAttribute("opacity", 0); dots.forEach((d) => d.setAttribute("opacity", 0)); tip.hide(); });
  svg.append(hit);
  host.replaceChildren(svg);
}

// grouped bars by category: one axis, hover per group. o.color(category, value) overrides a single series' colour
function bars(host, cats, series, { height = 210, yfmt = numAxis, tfmt = (v) => fmt.n(v), tick = (c) => "’" + String(c).slice(2), title = (c) => c, color = null, every = 1 } = {}) {
  const W = Math.max(280, host.clientWidth), H = height, m = { l: 48, r: 10, t: 12, b: 24 };
  const vals = series.flatMap((x) => x.values).filter((v) => v != null);
  let lo = Math.min(0, ...vals), hi = Math.max(0, ...vals);
  const pad = (hi - lo) * 0.08 || 0.5; if (lo < 0) lo -= pad; hi += pad;
  const Y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * (H - m.t - m.b);
  const gw = (W - m.l - m.r) / cats.length, k = series.length, gap = Math.min(10, gw * 0.2);
  const bw = Math.max(2, Math.min(22, (gw - gap - 2 * (k - 1)) / k));
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": series.map((x) => x.name).join(" and ") });
  const g = s("g", { class: "grid" });
  for (const v of niceTicks(lo, hi, 4)) {
    g.append(s("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v) }));
    svg.append(svgText(m.l - 6, Y(v) + 4, yfmt(v), { "text-anchor": "end" }));
  }
  svg.append(g);
  cats.forEach((c, i) => {
    const x0 = m.l + i * gw, left = x0 + (gw - (k * bw + 2 * (k - 1))) / 2;
    series.forEach((ser, j) => {
      const v = ser.values[i];
      if (v != null) svg.append(s("path", { d: barPath(left + j * (bw + 2), Y(0), Y(v), bw, 3), fill: color ? color(c, v) : ser.color }));
    });
    if (i % every === 0) svg.append(svgText(x0 + gw / 2, H - 7, tick(c), { "text-anchor": "middle" }));
    const hit = s("rect", { x: x0, y: m.t, width: gw, height: H - m.t - m.b, fill: "transparent" });
    hit.addEventListener("mousemove", (e) => tip.show(e, `<div class="t">${title(c)}</div>` +
      series.map((ser) => tipRow(ser.name, tfmt(ser.values[i]), color ? null : ser.color)).join("")));
    hit.addEventListener("mouseleave", () => tip.hide());
    svg.append(hit);
  });
  svg.append(s("line", { class: "axis", x1: m.l, x2: W - m.r, y1: Y(0), y2: Y(0) }));
  host.replaceChildren(svg);
}

// a net profit line without axes, for a table row: blue, and green since it is tracked
function sparkLine({ v, from }) {
  if (!v.length) return "–";
  const W = 96, H = 28, n = v.length, lo = Math.min(0, ...v), hi = Math.max(0, ...v);
  const X = (i) => (i / Math.max(1, n - 1)) * W, Y = (q) => 2 + (1 - (q - lo) / (hi - lo || 1)) * (H - 4);
  const path = (a, b, color) => s("path", { fill: "none", stroke: color, "stroke-width": 1.5,
    d: v.slice(a, b + 1).map((q, i) => (i ? "L" : "M") + X(a + i).toFixed(1) + "," + Y(q).toFixed(1)).join("") });
  return s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, "aria-hidden": "true", style: "display:block" },
    s("line", { x1: 0, x2: W, y1: Y(0), y2: Y(0), stroke: C.axis }),
    from > 0 ? path(0, Math.min(from, n) - 1, SER[0]) : null, from < n ? path(Math.max(0, from - 1), n - 1, TRACK) : null);
}

// a month table: sums of ``values`` by month, coloured by size. f: how a cell is written, tf: the tooltip
function monthly(dates, values, { f, tf, since, sub }) {
  const by = {};
  dates.forEach((d, i) => { const k = d.slice(0, 7); by[k] = (by[k] || 0) + (values[i] ?? 0); });
  const years = [...new Set(Object.keys(by).map((k) => k.slice(0, 4)))].sort(), now = since ? since.slice(0, 7) : "9999";
  const scale = Math.max(1e-9, ...Object.values(by).map(Math.abs)), key = (y, i) => `${y}-${String(i + 1).padStart(2, "0")}`;
  const cell = (k, label) => {
    const v = by[k];
    if (v == null) return h("td", { style: "cursor:default" }, "");
    const td = h("td", { style: `cursor:default;background:${diverging(v / scale)};color:${Math.abs(v / scale) > 0.55 ? "#fff" : C.text}` +
      (k >= now ? `;box-shadow:inset 0 0 0 1.5px ${TRACK}` : "") }, f(v));
    td.addEventListener("mousemove", (e) => tip.show(e, `<div class="t">${label}${k > now ? " · tracked in paper" : k === now ? " · tracking began" : ""}</div>` + tipRow("Net", tf(v))));
    td.addEventListener("mouseleave", () => tip.hide());
    return td;
  };
  return h("div", { class: "card" }, h("h2", {}, "Net profit by month"), h("p", { class: "sub" }, sub + " Blue gains, red losses" + (since ? "; a green frame marks the months since tracking began." : ".")),
    h("div", { style: "overflow-x:auto" }, h("table", { class: "matrix" },
      h("thead", {}, h("tr", {}, h("th", {}, ""), MONTHS.map((m) => h("th", {}, m)), h("th", {}, "Year"))),
      h("tbody", {}, years.map((y) => {
        const tot = MONTHS.reduce((a, _, i) => a + (by[key(y, i)] ?? 0), 0);
        return h("tr", {}, h("th", { class: "left" }, y), MONTHS.map((m, i) => cell(key(y, i), `${m} ${y}`)),
          h("td", { style: "cursor:default;font-weight:600", class: neg(tot) }, f(tot)));
      })))));
}

// a plain table: cols [[title, get, format, tooltip, left?]], rows; o.on marks a row, o.click makes rows buttons, o.sort the headings (not one whose get is ``fixed``)
function grid(cols, rows, { cls = "", on = () => false, click = null, strong = () => false, sort = null, by = null } = {}) {
  return h("div", { style: "overflow-x:auto" }, h("table", { class: "list plain " + cls },
    h("thead", {}, h("tr", {}, cols.map(([t, get, , title, left], j) => {
      const text = t + (by && by.j === j ? (by.desc ? " ↓" : " ↑") : "");
      return h("th", { title: title || null, class: (left ? "left " : "") + (by && by.j === j ? "sorted" : ""), "aria-sort": by && by.j === j ? (by.desc ? "descending" : "ascending") : null },
        sort && !get.fixed ? h("button", { class: "sort", "data-focus": `sort|${j}`, onclick: () => sort(j) }, text) : text);
    }))),
    h("tbody", {}, rows.map((r) => h("tr", { class: on(r) ? "on" : "", style: (click ? "" : "cursor:default") + (strong(r) ? ";font-weight:600" : ""), tabindex: click ? 0 : null,
      onclick: click ? () => click(r) : null, onkeydown: click ? (e) => { if (e.key === "Enter") click(r); } : null },
      cols.map(([, get, f, , left]) => { const v = get(r); return h("td", { class: (left ? "left " : "") + (typeof v === "number" ? neg(v) : "") }, v == null ? "–" : f ? f(v) : v); }))))));
}
const segmented = (items, cur, set, label = null) => h("div", { class: "segmented", role: "group", "aria-label": label },
  items.map(([k, t]) => h("button", { class: cur === k ? "on" : "", "data-focus": `${label}|${k}`, "aria-pressed": String(cur === k), onclick: () => set(k) }, t)));
const card = (title, sub, id, extra = null) => h("div", { class: "card" },
  h("div", { class: "card-head" }, h("div", {}, h("h2", {}, title), sub ? h("p", { class: "sub" }, sub) : null), extra),
  h("div", { id: "leg-" + id }), h("div", { id }));
const pair = (...cards) => h("div", { class: "two-even" }, ...cards);

"use strict";

// --------------------------------------------------------------------------- state
const S = {
  snap: null,
  tab: "data",
  showAll: false,
  selected: null,
  sort: { key: "gross_headline", dir: -1 },
};

const FAMILIES = {
  A: "Reversal", B: "Lead-lag", C: "Momentum", D: "Fundamental", E: "Events",
  F: "News and text", G: "Volatility and liquidity", H: "Low risk", I: "Machine learning",
  J: "Intraday",
};
const STYLE_NAMES = {
  mkt: "Market", beta: "Beta", vol: "Volatility", size: "Size", mom: "Momentum",
  rev: "Short-term reversal", resvol: "Residual volatility", nlsize: "Non-linear size",
  ltrev: "Long-term reversal", liqtrend: "Liquidity trend", divyld: "Dividend yield",
  liquidity: "Liquidity", btop: "Book to price", eyield: "Earnings yield",
  leverage: "Leverage", growth: "Growth",
};
const C = {
  s1: "#338ced", s2: "#e76624", neg: "#eb6263", mid: "#383838", grid: "#303030",
  axis: "#474747", surface: "#191919", text: "#efefef", text2: "#9c9c9c",
};

// --------------------------------------------------------------------------- helpers
const $ = (sel, root = document) => root.querySelector(sel);
const NS = "http://www.w3.org/2000/svg";

function h(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v == null || v === false) continue;
    if (k === "class") e.className = v;
    else if (k.startsWith("on")) e.addEventListener(k.slice(2), v);
    else if (k === "html") e.innerHTML = v;
    else e.setAttribute(k, v === true ? "" : v);
  }
  for (const k of kids.flat()) if (k != null && k !== false) e.append(k);
  return e;
}
function s(tag, attrs = {}, ...kids) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs)) if (v != null) e.setAttribute(k, v);
  for (const k of kids.flat()) if (k != null) e.append(k);
  return e;
}
const svgText = (x, y, str, attrs = {}) => s("text", { x, y, ...attrs }, str);

const fmt = {
  n(x, d = 2) { return x == null || !isFinite(x) ? "–" : x.toFixed(d).replace("-", "−"); },
  pct(x, d = 1) { return x == null || !isFinite(x) ? "–" : (100 * x).toFixed(d).replace("-", "−") + "%"; },
  int(x) { return x == null ? "–" : Math.round(x).toLocaleString("en-US"); },
  big(x) {
    if (x == null) return "–";
    const a = Math.abs(x);
    if (a >= 1e9) return (x / 1e9).toFixed(1) + "B";
    if (a >= 1e6) return (x / 1e6).toFixed(1) + "M";
    if (a >= 1e4) return (x / 1e3).toFixed(0) + "k";
    return Math.round(x).toLocaleString("en-US");
  },
  bytes(b) {
    if (!b) return "–";
    if (b >= 1e9) return (b / 1e9).toFixed(1) + " GB";
    if (b >= 1e6) return (b / 1e6).toFixed(0) + " MB";
    return (b / 1e3).toFixed(0) + " kB";
  },
  year(d) { return d ? d.slice(0, 4) : "–"; },
  date(d) {
    if (!d) return "–";
    const t = new Date(d + "T00:00:00");
    return t.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });
  },
};

function niceTicks(lo, hi, n = 5) {
  const span = hi - lo || 1;
  const step0 = span / n;
  const mag = Math.pow(10, Math.floor(Math.log10(step0)));
  const step = [1, 2, 2.5, 5, 10].map((m) => m * mag).find((x) => span / x <= n) || 10 * mag;
  const out = [];
  for (let v = Math.ceil(lo / step) * step; v <= hi + 1e-12; v += step) out.push(+v.toFixed(10));
  return out;
}

// bar with a 4px rounded data end; the baseline end stays square
function barPath(x, y0, y1, w, r = 4) {
  const up = y1 < y0;
  const hgt = Math.abs(y1 - y0);
  const rr = Math.min(r, hgt, w / 2);
  if (hgt < 0.5) return "";
  if (up) {
    return `M${x},${y0}V${y1 + rr}Q${x},${y1} ${x + rr},${y1}H${x + w - rr}Q${x + w},${y1} ${x + w},${y1 + rr}V${y0}Z`;
  }
  return `M${x},${y0}V${y1 - rr}Q${x},${y1} ${x + rr},${y1}H${x + w - rr}Q${x + w},${y1} ${x + w},${y1 - rr}V${y0}Z`;
}
function hbarPath(x0, x1, y, hgt, r = 4) {
  const right = x1 > x0;
  const w = Math.abs(x1 - x0);
  const rr = Math.min(r, w, hgt / 2);
  if (w < 0.5) return "";
  if (right) {
    return `M${x0},${y}H${x1 - rr}Q${x1},${y} ${x1},${y + rr}V${y + hgt - rr}Q${x1},${y + hgt} ${x1 - rr},${y + hgt}H${x0}Z`;
  }
  return `M${x0},${y}H${x1 + rr}Q${x1},${y} ${x1},${y + rr}V${y + hgt - rr}Q${x1},${y + hgt} ${x1 + rr},${y + hgt}H${x0}Z`;
}

// diverging colour: blue (positive) / grey midpoint / red (negative), mixed in OKLab
function toLin(c) { c /= 255; return c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); }
function toSrgb(c) { const v = c <= 0.0031308 ? 12.92 * c : 1.055 * Math.pow(c, 1 / 2.4) - 0.055; return Math.round(255 * Math.min(1, Math.max(0, v))); }
function hexToOklab(hex) {
  const n = parseInt(hex.slice(1), 16);
  const r = toLin((n >> 16) & 255), g = toLin((n >> 8) & 255), b = toLin(n & 255);
  const l = Math.cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b);
  const m = Math.cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b);
  const q = Math.cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b);
  return [0.2104542553 * l + 0.793617785 * m - 0.0040720468 * q,
    1.9779984951 * l - 2.428592205 * m + 0.4505937099 * q,
    0.0259040371 * l + 0.7827717662 * m - 0.808675766 * q];
}
function oklabToHex([L, a, b]) {
  const l = Math.pow(L + 0.3963377774 * a + 0.2158037573 * b, 3);
  const m = Math.pow(L - 0.1055613458 * a - 0.0638541728 * b, 3);
  const q = Math.pow(L - 0.0894841775 * a - 1.291485548 * b, 3);
  const r = toSrgb(4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * q);
  const g = toSrgb(-1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * q);
  const bb = toSrgb(-0.0041960863 * l - 0.7034186147 * m + 1.707614701 * q);
  return "#" + ((1 << 24) | (r << 16) | (g << 8) | bb).toString(16).slice(1);
}
const LAB = { pos: hexToOklab(C.s1), neg: hexToOklab(C.neg), mid: hexToOklab(C.mid) };
function diverging(v) { // v in [-1, 1]
  const t = Math.min(1, Math.abs(v));
  const pole = v >= 0 ? LAB.pos : LAB.neg;
  return oklabToHex(LAB.mid.map((m, i) => m + (pole[i] - m) * t));
}

// --------------------------------------------------------------------------- tooltip
const tip = {
  el: null,
  show(evt, html) { // html: a trusted markup string, or a DOM node built with textContent
    if (typeof html === "string") this.el.innerHTML = html; else this.el.replaceChildren(html);
    this.el.classList.add("on");
    const pad = 14, w = this.el.offsetWidth, hh = this.el.offsetHeight;
    let x = evt.clientX + pad, y = evt.clientY + pad;
    if (x + w > innerWidth - 8) x = evt.clientX - w - pad;
    if (y + hh > innerHeight - 8) y = evt.clientY - hh - pad;
    this.el.style.left = x + "px";
    this.el.style.top = y + "px";
  },
  hide() { this.el.classList.remove("on", "wide"); },
};
const tipRow = (label, value, color) =>
  `<div class="row"><span>${color ? `<i class="sw" style="background:${color}"></i>` : ""}${label}</span><b>${value}</b></div>`;

// --------------------------------------------------------------------------- charts
function lineChart(host, dates, series, { height = 300, yfmt = (v) => fmt.pct(v, 0) } = {}) {
  const W = Math.max(320, host.clientWidth), H = height;
  const m = { l: 48, r: 16, t: 12, b: 26 };
  const n = dates.length;
  const all = series.flatMap((x) => x.values);
  let lo = Math.min(0, ...all), hi = Math.max(0, ...all);
  const pad = (hi - lo) * 0.06 || 0.01; lo -= pad; hi += pad;
  const X = (i) => m.l + (i / Math.max(1, n - 1)) * (W - m.l - m.r);
  const Y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * (H - m.t - m.b);
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img",
    "aria-label": series.map((x) => x.name).join(" and ") + " over time" });
  const g = s("g", { class: "grid" });
  for (const v of niceTicks(lo, hi, 5)) {
    g.append(s("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v) }));
    svg.append(svgText(m.l - 8, Y(v) + 4, yfmt(v), { "text-anchor": "end" }));
  }
  svg.append(g);
  svg.append(s("line", { class: "axis", x1: m.l, x2: W - m.r, y1: Y(0), y2: Y(0) }));
  // year ticks
  let lastYear = null;
  dates.forEach((d, i) => {
    const y = d.slice(0, 4);
    if (y !== lastYear) {
      lastYear = y;
      svg.append(svgText(X(i), H - 8, y, { "text-anchor": "middle" }));
    }
  });
  for (const ser of series) {
    let d = "";
    ser.values.forEach((v, i) => { d += (i ? "L" : "M") + X(i).toFixed(1) + "," + Y(v).toFixed(1); });
    svg.append(s("path", { d, fill: "none", stroke: ser.color, "stroke-width": 2,
      "stroke-linejoin": "round", "stroke-linecap": "round" }));
  }
  // crosshair
  const cross = s("line", { x1: 0, x2: 0, y1: m.t, y2: H - m.b, stroke: C.axis, opacity: 0 });
  const dots = series.map((ser) => s("circle", { r: 4.5, fill: ser.color, stroke: C.surface,
    "stroke-width": 2, opacity: 0 }));
  svg.append(cross, ...dots);
  const hit = s("rect", { x: m.l, y: m.t, width: W - m.l - m.r, height: H - m.t - m.b,
    fill: "transparent" });
  hit.addEventListener("mousemove", (e) => {
    const r = svg.getBoundingClientRect();
    const i = Math.max(0, Math.min(n - 1, Math.round(((e.clientX - r.left - m.l) / (W - m.l - m.r)) * (n - 1))));
    cross.setAttribute("x1", X(i)); cross.setAttribute("x2", X(i)); cross.setAttribute("opacity", 1);
    series.forEach((ser, k) => {
      dots[k].setAttribute("cx", X(i)); dots[k].setAttribute("cy", Y(ser.values[i]));
      dots[k].setAttribute("opacity", 1);
    });
    tip.show(e, `<div class="t">${fmt.date(dates[i])}</div>` +
      series.map((ser) => tipRow(ser.name, yfmt(ser.values[i]), ser.color)).join(""));
  });
  hit.addEventListener("mouseleave", () => {
    cross.setAttribute("opacity", 0); dots.forEach((d) => d.setAttribute("opacity", 0)); tip.hide();
  });
  svg.append(hit);
  host.replaceChildren(svg);
}

function yearBars(host, rows) {
  const W = Math.max(260, host.clientWidth), H = 190;
  const m = { l: 34, r: 8, t: 10, b: 24 };
  const vals = rows.map((r) => r.sharpe ?? 0);
  let lo = Math.min(0, ...vals), hi = Math.max(0, ...vals);
  const pad = (hi - lo) * 0.08 || 0.5; lo -= pad; hi += pad;
  const Y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * (H - m.t - m.b);
  const bw = (W - m.l - m.r) / rows.length;
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img",
    "aria-label": "Net Sharpe by year" });
  const g = s("g", { class: "grid" });
  for (const v of niceTicks(lo, hi, 4)) {
    g.append(s("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v) }));
    svg.append(svgText(m.l - 6, Y(v) + 4, fmt.n(v, 0), { "text-anchor": "end" }));
  }
  svg.append(g);
  rows.forEach((r, i) => {
    const x = m.l + i * bw + 3, w = bw - 6, v = r.sharpe ?? 0;
    const p = s("path", { d: barPath(x, Y(0), Y(v), w), fill: v >= 0 ? C.s1 : C.neg });
    svg.append(p);
    svg.append(svgText(x + w / 2, H - 7, "’" + String(r.year).slice(2), { "text-anchor": "middle" }));
    const hit = s("rect", { x: m.l + i * bw, y: m.t, width: bw, height: H - m.t - m.b, fill: "transparent" });
    hit.addEventListener("mousemove", (e) => tip.show(e, `<div class="t">${r.year}</div>` +
      tipRow("Net Sharpe", fmt.n(r.sharpe)) + tipRow("Mean IC", r.ic == null ? "–" : (100 * r.ic).toFixed(2) + "%")));
    hit.addEventListener("mouseleave", () => tip.hide());
    svg.append(hit);
  });
  svg.append(s("line", { class: "axis", x1: m.l, x2: W - m.r, y1: Y(0), y2: Y(0) }));
  host.replaceChildren(svg);
}

// horizontal bars with labels on the left and values at the bar ends
function hbars(host, items, { colorBy = "sign", vfmt = (v) => fmt.n(v), domain = null } = {}) {
  const W = Math.max(260, host.clientWidth);
  const rowH = 28, m = { l: 128, r: 44, t: 4, b: 4 };
  const H = m.t + m.b + rowH * items.length;
  const vals = items.map((x) => x.value ?? 0);
  let lo = domain ? domain[0] : Math.min(0, ...vals), hi = domain ? domain[1] : Math.max(0, ...vals);
  if (hi - lo < 1e-9) hi = lo + 1;
  const X = (v) => m.l + ((v - lo) / (hi - lo)) * (W - m.l - m.r);
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img" });
  items.forEach((it, i) => {
    const y = m.t + i * rowH, v = it.value ?? 0;
    const color = colorBy === "sign" ? (v >= 0 ? C.s1 : C.neg) : C.s1;
    svg.append(svgText(m.l - 10, y + rowH / 2 + 4, it.label, { "text-anchor": "end" }));
    svg.append(s("path", { d: hbarPath(X(0), X(v), y + 7, rowH - 14), fill: color }));
    const tx = v >= 0 ? X(v) + 6 : X(v) - 6;
    svg.append(svgText(tx, y + rowH / 2 + 4, it.value == null ? "–" : vfmt(v),
      { "text-anchor": v >= 0 ? "start" : "end", class: "label-strong" }));
  });
  svg.append(s("line", { class: "axis", x1: X(0), x2: X(0), y1: m.t, y2: H - m.b }));
  host.replaceChildren(svg);
}

function heatmap(host, names, matrix) {
  const n = names.length;
  const lab = 104, W = Math.max(320, host.clientWidth);
  const cell = Math.max(14, Math.min(52, Math.floor((W - lab - 8) / n)));
  const H = lab + n * cell;
  const svg = s("svg", { width: lab + n * cell + 8, height: H + 4, role: "img",
    "aria-label": "Correlation of daily net P&L" });
  names.forEach((nm, i) => {
    svg.append(svgText(lab - 8, lab + i * cell + cell / 2 + 4, nm, { "text-anchor": "end" }));
    const tx = lab + i * cell + cell / 2;
    svg.append(svgText(0, 0, nm, { transform: `translate(${tx + 4},${lab - 8}) rotate(-50)`,
      "text-anchor": "start" }));
  });
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < n; j++) {
      const v = matrix[i][j];
      const x = lab + j * cell, y = lab + i * cell;
      const r = s("rect", { x: x + 1, y: y + 1, width: cell - 2, height: cell - 2, rx: 3,
        fill: i === j ? "#2a2a2a" : diverging(v) });
      r.addEventListener("mousemove", (e) => tip.show(e,
        `<div class="t">${names[i]} × ${names[j]}</div>` + tipRow("Correlation", fmt.n(v))));
      r.addEventListener("mouseleave", () => tip.hide());
      svg.append(r);
      if (n <= 14 && i !== j && cell >= 30) {
        const t = svgText(x + cell / 2, y + cell / 2 + 4, fmt.n(v, 2).replace("0.", "."), {
          "text-anchor": "middle", "pointer-events": "none",
        });
        t.style.fill = Math.abs(v) > 0.55 ? "#ffffff" : C.text2;
        t.style.fontSize = "10.5px";
        svg.append(t);
      }
    }
  }
  host.replaceChildren(svg);
}

function timeline(host, datasets, windows, groups) {
  const W = Math.max(600, host.clientWidth);
  const lab = 190, rowH = 22, groupH = 26, m = { r: 12, t: 26, b: 24 };
  const today = new Date();
  const d0 = new Date("2003-01-01"), d1 = today;
  const X = (d) => lab + ((d - d0) / (d1 - d0)) * (W - lab - m.r);
  const rows = [];
  for (const g of groups) {
    const ds = datasets.filter((x) => x.group === g && x.coverage && x.coverage.first);
    if (!ds.length) continue;
    rows.push({ group: g });
    for (const x of ds) rows.push({ ds: x });
  }
  const H = m.t + m.b + rows.reduce((a, r) => a + (r.group ? groupH : rowH), 0);
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img",
    "aria-label": "Dataset coverage by year" });
  // research windows
  const band = (a, b, fill, label) => {
    const xa = X(new Date(a)), xb = X(b ? new Date(b) : d1);
    svg.append(s("rect", { x: xa, y: m.t - 6, width: xb - xa, height: H - m.t - m.b + 6, fill }));
    svg.append(svgText((xa + xb) / 2, 14, label, { "text-anchor": "middle" }));
  };
  band(windows.in_sample[0], windows.in_sample[1], "rgba(51,140,237,0.08)", "In-sample");
  band(windows.holdout[0], null, "rgba(255,255,255,0.025)", "Holdout (sealed)");
  for (let y = 2004; y <= today.getFullYear(); y += 2) {
    const x = X(new Date(`${y}-01-01`));
    svg.append(s("line", { x1: x, x2: x, y1: m.t - 6, y2: H - m.b, stroke: C.grid, "stroke-dasharray": "2 4" }));
    svg.append(svgText(x, H - 7, String(y), { "text-anchor": "middle" }));
  }
  let y = m.t;
  for (const r of rows) {
    if (r.group) {
      svg.append(svgText(0, y + groupH - 8, r.group.toUpperCase(), { class: "label-strong",
        style: "font-size:10.5px;letter-spacing:0.6px;font-weight:600" }));
      y += groupH;
      continue;
    }
    const c = r.ds.coverage;
    const a = new Date(c.first_main || c.first), b = new Date(c.last);
    const xa = X(a < d0 ? d0 : a), xb = Math.max(xa + 3, X(b));
    svg.append(svgText(12, y + rowH / 2 + 4, r.ds.name));
    const bar = s("rect", { x: xa, y: y + 6, width: xb - xa, height: rowH - 12, rx: 4,
      fill: C.s1 });
    svg.append(bar);
    if (a < d0) svg.append(svgText(xa + 4, y + rowH / 2 + 3.5, "◂", { style: "fill:#0e0e0e;font-size:9px" }));
    const hit = s("rect", { x: 0, y, width: W, height: rowH, fill: "transparent" });
    hit.addEventListener("mousemove", (e) => tip.show(e,
      `<div class="t">${r.ds.name}</div>` +
      tipRow("From", fmt.date(c.first_main || c.first)) + tipRow("To", fmt.date(c.last)) +
      (c.ids != null ? tipRow(cap(r.ds.id_label), fmt.int(c.ids)) : "") +
      tipRow("Rows", fmt.big(c.rows))));
    hit.addEventListener("mouseleave", () => tip.hide());
    svg.append(hit);
    y += rowH;
  }
  host.replaceChildren(svg);
}

function sparkline(host, byYear, key) {
  const W = Math.max(200, host.clientWidth), H = 28;
  const years = byYear.map((r) => r.year), vals = byYear.map((r) => r[key] ?? r.rows);
  if (!years.length) return;
  const y0 = 2004, y1 = new Date().getFullYear();
  const bw = W / (y1 - y0 + 1), mx = Math.max(...vals) || 1;
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, class: "spark" });
  for (let yr = y0; yr <= y1; yr++) {
    const i = years.indexOf(yr);
    const v = i >= 0 ? vals[i] : 0;
    const x = (yr - y0) * bw + 1, hh = v ? Math.max(2, (v / mx) * (H - 2)) : 0;
    svg.append(s("rect", { x, y: H - Math.max(hh, 1.5), width: Math.max(1, bw - 2), height: Math.max(hh, 1.5),
      rx: 1.5, fill: v ? C.s1 : C.grid, opacity: v ? 0.85 : 1 }));
    const hit = s("rect", { x: x - 1, y: 0, width: bw, height: H, fill: "transparent" });
    hit.addEventListener("mousemove", (e) => tip.show(e, `<div class="t">${yr}</div>` +
      (i >= 0 ? tipRow(key === "ids" ? "Distinct ids" : "Rows", fmt.int(v)) : "No data")));
    hit.addEventListener("mouseleave", () => tip.hide());
    svg.append(hit);
  }
  host.replaceChildren(svg);
}

const cap = (x) => x.charAt(0).toUpperCase() + x.slice(1);
const WARN = `<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 1.8 15 14H1z" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/><path d="M8 6.2v3.6M8 11.6v.4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>`;

// --------------------------------------------------------------------------- data page
function renderData(main) {
  const ds = S.snap.datasets;
  const withCov = ds.filter((d) => d.coverage && d.coverage.first);
  const totalBytes = ds.reduce((a, d) => a + (d.bytes || 0), 0);
  const page = h("div", { class: "page" },
    h("div", { class: "page-head" },
      h("h1", {}, "Data"),
      h("p", {}, `${ds.length} datasets, ${fmt.bytes(totalBytes)} on disk (clean layer). ` +
        "Coverage is measured from the files at the last refresh."),
    ),
  );
  const tl = h("div", { class: "card" },
    h("h2", {}, "Coverage"),
    h("p", { class: "sub" }, "Years each dataset covers, against the research windows. Hover a row for details; ◂ means history starts before 2003."),
    h("div", { id: "timeline" }));
  page.append(tl);
  for (const g of S.snap.groups) {
    const items = ds.filter((d) => d.group === g);
    if (!items.length) continue;
    page.append(h("h2", { class: "section-title" }, g));
    const grid = h("div", { class: "grid" });
    for (const d of items) grid.append(datasetCard(d));
    page.append(grid);
  }
  main.replaceChildren(page);
  timeline($("#timeline"), withCov, S.snap.windows, S.snap.groups);
  for (const d of ds) {
    const host = document.getElementById("spark-" + d.key);
    if (host && d.coverage && d.coverage.by_year && d.per_year) sparkline(host, d.coverage.by_year, d.coverage.ids != null ? "ids" : "rows");
  }
}
function datasetCard(d) {
  const c = d.coverage || {};
  const start = c.first_main || c.first;
  const range = start ? `${fmt.year(start)} – ${fmt.year(c.last)}` : "not on disk";
  const typical = d.per_year && c.by_year && c.ids != null
    ? median(c.by_year.filter((r) => r.ids && r.year >= +fmt.year(start)).map((r) => r.ids)) : null;
  const facts = h("div", { class: "facts" },
    c.ids != null ? fact(fmt.int(c.ids), d.id_label, `Distinct ${d.id_label} over all years`) : null,
    typical ? fact(fmt.int(typical), "per year", `Median distinct ${d.id_label} a year`) : null,
    fact(fmt.big(c.rows), "rows"),
    fact(fmt.bytes(d.bytes), "on disk"),
  );
  const more = h("details", { class: "more" },
    h("summary", {}, "Details"),
    h("dl", {},
      h("dt", {}, "Source"), h("dd", {}, d.source),
      h("dt", {}, "Point in time"), h("dd", {}, d.known),
      h("dt", {}, "Exact range"), h("dd", {}, c.first ? `${fmt.date(c.first)} to ${fmt.date(c.last)}` +
        (c.first_main && c.first_main !== c.first ? ` (a few rows before ${fmt.year(c.first_main)})` : "") : "–"),
      d.licence ? [h("dt", {}, "Licence"), h("dd", {}, d.licence)] : null,
      d.notes.length ? [h("dt", {}, "Caveats"), h("dd", {}, d.notes.join(" "))] : null,
      h("dt", {}, "Module"), h("dd", {}, h("code", {}, d.module || "–")),
    ),
  );
  return h("div", { class: "card ds" },
    h("div", { class: "ds-head" }, h("h3", {}, d.name), h("span", { class: "ds-range" }, range)),
    h("p", {}, d.description),
    facts,
    c.by_year && d.per_year ? h("div", { id: "spark-" + d.key, title: "Per year, 2004 to today" }) : null,
    c.error ? h("p", { class: "error" }, "Could not measure: " + c.error) : null,
    d.licence ? h("span", { class: "badge", title: d.licence, html: WARN + `<span>${d.licence_short}</span>` }) : null,
    more,
  );
}
const fact = (v, k, title) => h("div", { class: "fact", title }, h("div", { class: "v" }, v), h("div", { class: "k" }, k));
function median(a) {
  if (!a.length) return null;
  const b = [...a].sort((x, y) => x - y), k = b.length >> 1;
  return b.length % 2 ? b[k] : (b[k - 1] + b[k]) / 2;
}

// --------------------------------------------------------------------------- alphas page
const COLS = [
  { key: "name", label: "Alpha", left: true, fmt: (a) => h("span", { class: "name" }, a.name) },
  { key: "family", label: "Type", left: true, fmt: (a) => h("span", { class: "fam" }, FAMILIES[a.family] || a.family) },
  { key: "horizon", label: "Horizon", left: true, fmt: (a) => h("span", { class: "muted" }, a.horizon || "–") },
  { key: "gross_headline", label: "Gross Sharpe", fmt: (a) => signed(a.gross_headline) },
  { key: "sharpe_gross_h0", label: "Gross, unsmoothed", fmt: (a) => fmt.n(a.sharpe_gross_h0) },
  { key: "mr_resid_sharpe", label: "Gross after mom/rev", fmt: (a) => fmt.n(a.mr_resid_sharpe) },
  { key: "sharpe_gross", label: "Gross, smoothed", fmt: (a) => fmt.n(a.sharpe_gross) },
  { key: "sharpe_net", label: "Net Sharpe", fmt: (a) => signed(a.sharpe_net) },
  { key: "turnover", label: "Turnover / day", fmt: (a) => fmt.pct(a.turnover) },
  { key: "ic_ir", label: "IR (IC)", fmt: (a) => fmt.n(a.ic_ir) },
  { key: "ir_per_sqrt_tvr", label: "IR / √TVR", fmt: (a) => fmt.n(a.ir_per_sqrt_tvr, 1) },
  { key: "dsr", label: "Deflated SR", fmt: (a) => fmt.n(a.dsr) },
];
const TITLES = {
  gross_headline: "Annualised Sharpe before costs at the smoothing half-life with the best gross Sharpe: the headline, since costs are handled when alphas are combined (unsmoothed for evaluations before 2026-12-17)",
  sharpe_gross_h0: "Annualised Sharpe before costs of the raw signal (no smoothing)",
  mr_resid_sharpe: "Gross Sharpe at the best-gross half-life after removing the P&L explained by momentum (12-1) and 5-day reversal factor books",
  sharpe_gross: "Annualised Sharpe before costs at the smoothing half-life picked on net",
  sharpe_net: "Annualised Sharpe after 5 bps a side and 50 bps a year borrow, best smoothing half-life",
  turnover: "Average daily trading as a share of gross capital",
  ic_ir: "Information ratio of the signal: mean daily rank IC over its standard deviation, annualised",
  ir_per_sqrt_tvr: "IR (IC) divided by the square root of daily turnover: signal quality per unit of trading",
  dsr: "Deflated Sharpe: probability the net Sharpe beats the best of all trials run so far by luck. The bar is 0.95",
};
function signed(v) { return h("span", { class: v != null && v < 0 ? "neg" : "" }, fmt.n(v)); }

function visibleAlphas() {
  const R = S.snap.research;
  const list = R.alphas.filter((a) => S.showAll || a.liked);
  const { key, dir } = S.sort;
  return [...list].sort((a, b) => {
    const x = a[key], y = b[key];
    if (typeof x === "string") return dir * x.localeCompare(y);
    return dir * ((x ?? -Infinity) - (y ?? -Infinity));
  });
}

function renderAlphas(main) {
  const R = S.snap.research;
  if (!R.alphas.length) {
    main.replaceChildren(h("div", { class: "page" }, h("div", { class: "empty" },
      "No alpha evaluations yet. Run `veyra alpha eval`, then refresh.")));
    return;
  }
  const liked = R.alphas.filter((a) => a.liked);
  const list = visibleAlphas();
  if (!S.selected || !list.find((a) => a.name === S.selected)) S.selected = list[0] && list[0].name;
  const best = Math.max(...R.alphas.map((a) => a.dsr ?? 0));
  const passing = R.alphas.filter((a) => (a.dsr ?? 0) > R.dsr_bar).length;

  const page = h("div", { class: "page" },
    h("div", { class: "page-head" },
      h("h1", {}, "Alphas"),
      h("p", {}, `In-sample ${fmt.date(R.window.start)} to ${fmt.date(R.window.end)}. ` +
        "Gross Sharpe is before costs, at the smoothing half-life with the best gross Sharpe " +
        "(unsmoothed for evaluations before 2026-12-17); net is after " +
        `${R.settings.cost_bps} bps a side and ${R.settings.borrow_bps} bps a year borrow; ` +
        "the holdout is not shown."),
    ),
    h("div", { class: "tiles" },
      tile("Liked alphas", `${liked.length}`, `of ${R.alphas.length}, gross Sharpe ≥ ${R.liked_min_sharpe}`),
      tile("Trials logged", fmt.int(R.trials), "every evaluation counts against the deflated Sharpe" +
        (R.trials_prior_u1000_is ? `; top-1000 research before the reset: ${fmt.int(R.trials_prior_u1000_is)} (not added)` : "")),
      tile("Best deflated Sharpe", fmt.n(best), `${passing} pass the ${R.dsr_bar} bar`),
      tile("Best gross Sharpe", fmt.n(Math.max(...R.alphas.map((a) => a.gross_headline ?? -9))),
        R.alphas[0] ? R.alphas[0].name : ""),
    ),
  );

  const seg = h("div", { class: "segmented", role: "group", "aria-label": "Which alphas" },
    h("button", { class: S.showAll ? "" : "on", onclick: () => { S.showAll = false; render(); } }, `Liked (${liked.length})`),
    h("button", { class: S.showAll ? "on" : "", onclick: () => { S.showAll = true; render(); } }, `All (${R.alphas.length})`),
  );
  const table = h("table", { class: "list" });
  const thead = h("tr", {}, COLS.map((c) => h("th", {
    class: (c.left ? "left " : "") + (S.sort.key === c.key ? "sorted" : ""), title: TITLES[c.key] || null,
    onclick: () => {
      S.sort = { key: c.key, dir: S.sort.key === c.key ? -S.sort.dir : (c.left ? 1 : -1) };
      render();
    },
  }, c.label + (S.sort.key === c.key ? (S.sort.dir > 0 ? " ↑" : " ↓") : ""))));
  const tbody = h("tbody");
  for (const a of list) {
    const tr = h("tr", {
      class: a.name === S.selected ? "sel" : "", tabindex: 0,
      onclick: () => select(a.name),
      onkeydown: (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); select(a.name); } },
    }, COLS.map((c) => h("td", { class: c.left ? "left" : "" }, c.fmt(a))));
    tbody.append(tr);
  }
  table.append(h("thead", {}, thead), tbody);
  page.append(h("div", { class: "card" },
    h("div", { class: "toolbar" }, seg, h("span", { class: "hint" }, "Click a row for details. Hover a column header for its definition.")),
    h("div", { style: "overflow-x:auto;margin-top:14px" }, table)));

  const a = R.alphas.find((x) => x.name === S.selected);
  if (a) page.append(...detail(a));

  if (list.length >= 2) {
    page.append(h("div", { class: "card" },
      h("h2", {}, "How the alphas overlap"),
      h("p", { class: "sub" }, "Correlation of daily net P&L, in-sample. Blue is positive, red negative; high values mean two alphas are largely the same bet."),
      h("div", { id: "heat", style: "overflow-x:auto" })));
  }
  main.replaceChildren(page);

  if (a) drawDetail(a);
  if (list.length >= 2) {
    const names = list.map((x) => x.name);
    const idx = names.map((n) => R.corr.names.indexOf(n));
    const M = idx.map((i) => idx.map((j) => (i < 0 || j < 0 ? 0 : R.corr.matrix[i][j])));
    heatmap($("#heat"), names, M);
  }
}

function select(name) {
  S.selected = name;
  history.replaceState(null, "", "#alphas/" + name);
  render();
  const d = document.getElementById("detail");
  if (d) d.scrollIntoView({ behavior: "smooth", block: "start" });
}

const tile = (label, value, note) => h("div", { class: "card tile" },
  h("div", { class: "label" }, label), h("div", { class: "value" }, value), h("div", { class: "note" }, note));
const kpi = (k, v, title) => h("div", { class: "kpi", title }, h("div", { class: "k" }, k), h("div", { class: "v" }, v));

function detail(a) {
  const head = h("div", { class: "card", id: "detail" },
    h("div", { class: "detail-head" },
      h("div", {},
        h("h2", {}, a.name),
        h("div", { class: "pills" },
          h("span", { class: "pill" }, FAMILIES[a.family] || a.family),
          h("span", { class: "pill" }, "Idea " + a.idea),
          a.horizon ? h("span", { class: "pill" }, "Horizon " + a.horizon) : null,
          h("span", { class: "pill" }, a.neutral.replace("+", " + ") + " neutral"),
          a.two_way && a.two_way.style_thesis ? h("span", { class: "pill" }, "Style thesis") : null,
          a.two_way ? h("span", { class: "pill", title: "The same alpha under its other neutralisation, reported beside the headline" },
            `${a.two_way.other_neutral.replace("+", " + ")}: gross SR ${fmt.n(a.two_way.other_sharpe_gross)}, ` +
            `net SR ${fmt.n(a.two_way.other_sharpe_net)}`) : null,
          h("span", { class: "pill" }, "Smoothing half-life " + (a.halflife ? a.halflife + "d" : "none")),
        ),
        h("p", { class: "desc" }, a.description),
      ),
    ),
    h("div", { class: "kpis" },
      kpi("Gross Sharpe", fmt.n(a.gross_headline) + (a.halflife_gross != null ? ` (h ${a.halflife_gross})` : ""), TITLES.gross_headline),
      kpi("Gross, unsmoothed", fmt.n(a.sharpe_gross_h0), TITLES.sharpe_gross_h0),
      kpi("Gross after mom/rev", fmt.n(a.mr_resid_sharpe), TITLES.mr_resid_sharpe),
      kpi("Gross, smoothed", fmt.n(a.sharpe_gross), TITLES.sharpe_gross),
      kpi("Net Sharpe", fmt.n(a.sharpe_net), TITLES.sharpe_net),
      kpi("Net return / yr", fmt.pct(a.ann_ret_net), "At gross exposure 1"),
      kpi("Turnover / day", fmt.pct(a.turnover), TITLES.turnover),
      kpi("Holding period", a.holding_days ? `${Math.round(a.holding_days)} days` : "–", "2 / daily turnover, for a gross-1 book"),
      kpi("IR (IC)", fmt.n(a.ic_ir), TITLES.ic_ir),
      kpi("IR / √TVR", fmt.n(a.ir_per_sqrt_tvr, 1), TITLES.ir_per_sqrt_tvr),
      kpi("Mean IC", a.ic_mean == null ? "–" : (100 * a.ic_mean).toFixed(2) + "%", "Mean daily rank IC; t-stat " + fmt.n(a.ic_t, 1)),
      kpi("IC > 0 years", fmt.pct(a.ic_pos_years, 0)),
      kpi("Max drawdown", fmt.pct(a.max_dd), "Of cumulative net return"),
      kpi("Deflated SR", fmt.n(a.dsr), TITLES.dsr),
    ),
  );
  const perf = h("div", { class: "card" },
    h("h2", {}, "In-sample performance"),
    h("p", { class: "sub" }, "Cumulative return at gross exposure 1 (sum of daily returns)."),
    h("div", { class: "legend" },
      h("span", {}, h("i", { style: `background:${C.s1}` }), "Net"),
      h("span", {}, h("i", { style: `background:${C.s2}` }), "Gross")),
    h("div", { id: "perf" }));
  const exp = Object.entries(a.exposures).filter(([, v]) => v != null)
    .sort((x, y) => Math.abs(y[1]) - Math.abs(x[1])).slice(0, 5);
  const three = h("div", { class: "three" },
    h("div", { class: "card" }, h("h2", {}, "Sharpe by year"),
      h("p", { class: "sub" }, "Net Sharpe each calendar year. Steady beats one great year."),
      h("div", { id: "years" })),
    h("div", { class: "card" }, h("h2", {}, "Cost sensitivity"),
      h("p", { class: "sub" }, "Net Sharpe at different trading costs a side (borrow always charged)."),
      h("div", { id: "costs" })),
    h("div", { class: "card" }, h("h2", {}, "Factor check"),
      h("p", { class: "sub" },
        `Style factors explain ${fmt.pct(a.style_r2, 0)} of daily P&L; ` +
        `what is left has a net Sharpe of ${fmt.n(a.sharpe_resid)}. Largest correlations:`),
      h("div", { id: "expo" }),
      exp.length ? null : h("p", { class: "muted" }, "No style correlations stored.")),
  );
  return [head, perf, three];
}

function drawDetail(a) {
  lineChart($("#perf"), a.pnl.dates, [
    { name: "Net", color: C.s1, values: a.pnl.net },
    { name: "Gross", color: C.s2, values: a.pnl.gross },
  ]);
  yearBars($("#years"), a.by_year);
  hbars($("#costs"), Object.entries(a.costs).map(([k, v]) => ({ label: k === "cost model" ? "Cost model" : k, value: v })));
  const exp = Object.entries(a.exposures).filter(([, v]) => v != null)
    .sort((x, y) => Math.abs(y[1]) - Math.abs(x[1])).slice(0, 5);
  if (exp.length) hbars($("#expo"), exp.map(([k, v]) => ({ label: STYLE_NAMES[k] || k, value: v })), { domain: [-1, 1] });
}

// --------------------------------------------------------------------------- shell
function render() {
  const main = $("#main");
  for (const n of document.querySelectorAll(".nav-item")) n.classList.toggle("active", n.dataset.tab === S.tab);
  if (S.tab === "map") renderMap(main); // has its own data; does not wait for the snapshot
  if (S.tab === "r2") renderR2(main); // likewise (r2.js)
  if (S.tab === "s1") renderS1(main); // likewise (s1.js)
  if (S.tab === "ib") renderIB(main); // likewise (ib.js)
  if (!S.snap) return;
  const R = S.snap.research;
  $("#count-data").textContent = S.snap.datasets.length;
  $("#count-alphas").textContent = R.alphas.filter((a) => a.liked).length;
  if (["r2", "s1", "ib"].includes(S.tab)) return; // these views show their own build time
  const t = new Date(S.snap.built);
  $("#built").textContent = "Snapshot " + t.toLocaleString("en-GB", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
  if (S.tab === "alphas") renderAlphas(main);
  else if (S.tab === "data") renderData(main);
}

function route() {
  const [tab, name, ...rest] = location.hash.replace(/^#/, "").split("/");
  S.tab = ["alphas", "map", "r2", "s1", "ib"].includes(tab) ? tab : "data";
  if (S.tab === "r2") r2Route([name, ...rest]);
  else if (S.tab === "s1") s1Route([name, ...rest]);
  else if (S.tab === "ib") ibRoute([name, ...rest]);
  else if (name) S.selected = decodeURIComponent(name);
  render();
}

async function load(refresh = false) {
  if (refresh && S.tab === "r2") return r2Load(true); // rebuilds the round-2 view only
  if (refresh && S.tab === "s1") return s1Load(); // re-reads the strategy files
  if (refresh && S.tab === "ib") return ibLoad(); // likewise
  const btn = $("#refresh");
  if (refresh) { btn.disabled = true; btn.classList.add("busy"); btn.lastElementChild.textContent = "Refreshing…"; }
  try {
    const r = await fetch(refresh ? "/api/refresh" : "/api/snapshot", { method: refresh ? "POST" : "GET" });
    const j = await r.json();
    if (!r.ok || j.error) throw new Error(j.error || r.statusText);
    S.snap = j;
    if (refresh) M.data = null; // the server rebuilt the alpha map too
    render();
  } catch (e) {
    $("#built").replaceChildren(h("span", { class: "error" }, "Refresh failed: " + String(e.message || e)));
  } finally {
    btn.disabled = false; btn.classList.remove("busy"); btn.lastElementChild.textContent = "Refresh";
  }
}

let resizeTimer;
addEventListener("resize", () => { clearTimeout(resizeTimer); resizeTimer = setTimeout(render, 150); });
addEventListener("hashchange", route);
addEventListener("DOMContentLoaded", () => {
  tip.el = $("#tooltip");
  $("#refresh").addEventListener("click", () => load(true));
  route();
  load();
});

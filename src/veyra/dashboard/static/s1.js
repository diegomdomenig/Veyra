"use strict";
// Strategy 1: the four frozen strategies' performance, costs, turnover and trades (2016-2026).
// Uses the helpers in app.js (h, s, svgText, $, fmt, tip, tipRow, niceTicks, barPath, diverging,
// heatmap, tile, C). Data: GET /api/s1/snapshot (veyra.dashboard.s1).

const S1 = {
  data: null, loading: false, error: null,
  key: "ew",            // ew | linear | xgb | lgbm
  range: "all",         // all | is | ho
  avg: 21,              // trade-count charts: 1 = daily, else a trailing mean over this many sessions
  smoothMetric: "sr_net",
};
// categorical slots in fixed order (dark steps, validated for the dashboard's surface)
const S1C = ["#338ced", "#e76624", "#00a888", "#d28e05"];
const S1_RANGES = [["all", "All 2016-26"], ["is", "In-sample 2016-23"], ["ho", "Holdout 2024-26"]];
const cntf = (v) => (v == null || !isFinite(v) ? "–" : Math.abs(v) < 10 ? fmt.n(v, 1) : fmt.int(v));
// axis labels with only the decimals a tick needs (2.5%, not "3%")
const dec = (v) => (Math.abs(v - Math.round(v)) < 1e-9 ? 0 : Math.abs(v * 10 - Math.round(v * 10)) < 1e-9 ? 1
  : Math.abs(v * 100 - Math.round(v * 100)) < 1e-9 ? 2 : 3);
const numAxis = (v) => fmt.n(v, dec(v));
const pctAxis = (v) => fmt.pct(v, dec(v * 100));
const usd = (v) => (v == null || !isFinite(v) ? "–" : "$" + fmt.big(v));
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

async function s1Load() {
  S1.loading = true;
  try {
    const r = await fetch("/api/s1/snapshot");
    const j = await r.json();
    if (!r.ok || j.error) throw new Error(j.error || r.statusText);
    S1.data = j; S1.error = null;
  } catch (e) {
    S1.error = String(e.message || e);
  } finally {
    S1.loading = false;
    if (S.tab === "s1") renderS1($("#main"));
  }
}
function s1Route(parts) {
  if (["ew", "linear", "xgb", "lgbm"].includes(parts[0])) S1.key = parts[0];
  if (["all", "is", "ho"].includes(parts[1])) S1.range = parts[1];
}
function s1Hash() { history.replaceState(null, "", `#s1/${S1.key}/${S1.range}`); }

// --------------------------------------------------------------------------- series helpers
const s1Strat = () => S1.data.strategies.find((x) => x.key === S1.key) || S1.data.strategies[0];
function s1Slice(st) {
  const d = st.daily, ho = S1.data.holdout;
  let a = 0, b = d.date.length;
  if (S1.range === "is") b = d.date.findIndex((x) => x >= ho);
  if (S1.range === "ho") a = d.date.findIndex((x) => x >= ho);
  if (b < 0) b = d.date.length;
  if (a < 0) a = d.date.length;
  const out = {};
  for (const [k, v] of Object.entries(d)) out[k] = v.slice(a, b);
  return out;
}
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
function s1Legend(series) {
  return h("div", { class: "legend" }, series.map((x) =>
    h("span", { title: x.title || null }, h("i", { style: `background:${x.color}` }), x.name)));
}

// time series: one y axis, the holdout shaded, crosshair and tooltip on every series
function s1Chart(host, dates, series, o = {}) {
  const { height = 230, yfmt = pctAxis, tfmt = null, area = false, zero = true } = o;
  const tf = tfmt || yfmt;
  const from = o.holdout || S1.data.holdout, mark = o.mark || "Holdout"; // the shaded years and their name
  const W = Math.max(320, host.clientWidth), H = height;
  const m = { l: 54, r: 14, t: 20, b: 26 };
  const n = dates.length;
  if (!n) { host.replaceChildren(h("p", { class: "empty" }, "No sessions in this range.")); return; }
  const all = series.flatMap((x) => x.values).filter((v) => v != null && isFinite(v));
  let lo = Math.min(...all), hi = Math.max(...all);
  if (zero) { lo = Math.min(0, lo); hi = Math.max(0, hi); }
  const pad = (hi - lo) * 0.06 || Math.abs(hi) * 0.1 || 0.01; lo -= pad; hi += pad;
  const pw = W - m.l - m.r;
  const X = (i) => m.l + (n > 1 ? (i / (n - 1)) * pw : pw / 2);
  const Y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * (H - m.t - m.b);
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img",
    "aria-label": series.map((x) => x.name).join(", ") + " by session" });
  const hoIdx = dates.findIndex((d) => d >= from);
  if (hoIdx > 0) { // shaded only when the view also shows in-sample sessions
    const x0 = X(hoIdx);
    svg.append(s("rect", { x: x0, y: m.t, width: W - m.r - x0, height: H - m.t - m.b, fill: "rgba(255,255,255,0.045)" }));
    svg.append(s("line", { x1: x0, x2: x0, y1: m.t - 14, y2: H - m.b, stroke: C.axis, "stroke-dasharray": "3 3" }));
    if (W - m.r - x0 > 60) svg.append(svgText(x0 + 6, m.t - 6, mark, { "font-size": "10.5px" }));
  }
  const g = s("g", { class: "grid" });
  for (const v of niceTicks(lo, hi, 5)) {
    g.append(s("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v) }));
    svg.append(svgText(m.l - 8, Y(v) + 4, yfmt(v), { "text-anchor": "end" }));
  }
  svg.prepend(g);
  if (lo < 0 && hi > 0) svg.append(s("line", { class: "axis", x1: m.l, x2: W - m.r, y1: Y(0), y2: Y(0) }));
  // year ticks, thinned to fit
  const starts = [];
  dates.forEach((d, i) => { if (!i || d.slice(0, 4) !== dates[i - 1].slice(0, 4)) starts.push(i); });
  const every = Math.max(1, Math.ceil(starts.length / Math.max(1, pw / 46)));
  starts.forEach((i, k) => {
    if (k % every) return;
    const x = X(i);
    if (x > W - m.r - 14) return;
    svg.append(svgText(Math.max(m.l + 12, x), H - 8, dates[i].slice(0, 4), { "text-anchor": "middle" }));
  });
  for (const ser of series) {
    let d = "", pen = false;
    ser.values.forEach((v, i) => {
      if (v == null || !isFinite(v)) { pen = false; return; }
      d += (pen ? "L" : "M") + X(i).toFixed(1) + "," + Y(v).toFixed(1); pen = true;
    });
    if (area && d) {
      const fill = d + `L${X(n - 1).toFixed(1)},${Y(0).toFixed(1)}L${X(0).toFixed(1)},${Y(0).toFixed(1)}Z`;
      svg.append(s("path", { d: fill, fill: ser.color, opacity: 0.16 }));
    }
    svg.append(s("path", { d, fill: "none", stroke: ser.color, "stroke-width": ser.width || 2,
      "stroke-linejoin": "round", "stroke-linecap": "round", opacity: ser.opacity ?? 1 }));
  }
  const cross = s("line", { x1: 0, x2: 0, y1: m.t, y2: H - m.b, stroke: C.axis, opacity: 0 });
  const dots = series.map((ser) => s("circle", { r: 4.5, fill: ser.color, stroke: C.surface, "stroke-width": 2, opacity: 0 }));
  svg.append(cross, ...dots);
  const hit = s("rect", { x: m.l, y: m.t, width: pw, height: H - m.t - m.b, fill: "transparent" });
  hit.addEventListener("mousemove", (e) => {
    const r = svg.getBoundingClientRect();
    const i = Math.max(0, Math.min(n - 1, Math.round(((e.clientX - r.left - m.l) / pw) * (n - 1))));
    cross.setAttribute("x1", X(i)); cross.setAttribute("x2", X(i)); cross.setAttribute("opacity", 1);
    series.forEach((ser, k) => {
      const v = ser.values[i];
      dots[k].setAttribute("opacity", v == null ? 0 : 1);
      if (v != null) { dots[k].setAttribute("cx", X(i)); dots[k].setAttribute("cy", Y(v)); }
    });
    tip.show(e, `<div class="t">${fmt.date(dates[i])}${dates[i] >= from && !o.mark ? " · holdout" : ""}</div>` +
      series.map((ser) => tipRow(ser.name, ser.values[i] == null ? "–" : tf(ser.values[i]), ser.color)).join("") +
      (o.extra ? o.extra(i) : ""));
  });
  hit.addEventListener("mouseleave", () => {
    cross.setAttribute("opacity", 0); dots.forEach((d) => d.setAttribute("opacity", 0)); tip.hide();
  });
  svg.append(hit);
  host.replaceChildren(svg);
}

// grouped bars by category (years): one y axis, hover per group
function s1Bars(host, cats, series, { height = 210, yfmt = numAxis, tfmt = (v) => fmt.n(v), shade = () => false, mark = " · holdout" } = {}) {
  const W = Math.max(300, host.clientWidth), H = height;
  const m = { l: 40, r: 10, t: 12, b: 24 };
  const vals = series.flatMap((x) => x.values).filter((v) => v != null);
  let lo = Math.min(0, ...vals), hi = Math.max(0, ...vals);
  const pad = (hi - lo) * 0.08 || 0.5; lo -= pad; hi += pad;
  const Y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * (H - m.t - m.b);
  const gw = (W - m.l - m.r) / cats.length, k = series.length;
  const bw = Math.max(3, Math.min(22, (gw - 10 - 2 * (k - 1)) / k));
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": series.map((x) => x.name).join(" and ") + " by year" });
  const g = s("g", { class: "grid" });
  for (const v of niceTicks(lo, hi, 4)) {
    g.append(s("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v) }));
    svg.append(svgText(m.l - 6, Y(v) + 4, yfmt(v), { "text-anchor": "end" }));
  }
  svg.append(g);
  cats.forEach((c, i) => {
    const x0 = m.l + i * gw;
    if (shade(c)) svg.append(s("rect", { x: x0, y: m.t, width: gw, height: H - m.t - m.b, fill: "rgba(255,255,255,0.045)" }));
    const left = x0 + (gw - (k * bw + 2 * (k - 1))) / 2;
    series.forEach((ser, j) => {
      const v = ser.values[i];
      if (v == null) return;
      svg.append(s("path", { d: barPath(left + j * (bw + 2), Y(0), Y(v), bw), fill: ser.color }));
    });
    svg.append(svgText(x0 + gw / 2, H - 7, "’" + String(c).slice(2), { "text-anchor": "middle" }));
    const hit = s("rect", { x: x0, y: m.t, width: gw, height: H - m.t - m.b, fill: "transparent" });
    hit.addEventListener("mousemove", (e) => tip.show(e, `<div class="t">${c}${shade(c) ? mark : ""}</div>` +
      series.map((ser) => tipRow(ser.name, tfmt(ser.values[i]), ser.color)).join("")));
    hit.addEventListener("mouseleave", () => tip.hide());
    svg.append(hit);
  });
  svg.append(s("line", { class: "axis", x1: m.l, x2: W - m.r, y1: Y(0), y2: Y(0) }));
  host.replaceChildren(svg);
}

// a metric against the smoothing half-life: one line per model, markers on every point
function s1HalfLife(host, rows, period, metric, yfmt, domain, tfmt = yfmt) {
  const W = Math.max(260, host.clientWidth), H = 210;
  const m = { l: 44, r: 14, t: 14, b: 30 };
  const hls = [...new Set(rows.map((r) => r.halflife))].sort((a, b) => a - b);
  const models = S1.data.strategies.map((x) => x.key);
  const X = (i) => m.l + (i / Math.max(1, hls.length - 1)) * (W - m.l - m.r);
  const [lo, hi] = domain;
  const Y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * (H - m.t - m.b);
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": `${metric} against half-life, ${period}` });
  const g = s("g", { class: "grid" });
  for (const v of niceTicks(lo, hi, 4)) {
    g.append(s("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v) }));
    svg.append(svgText(m.l - 6, Y(v) + 4, yfmt(v), { "text-anchor": "end" }));
  }
  svg.append(g);
  if (lo < 0 && hi > 0) svg.append(s("line", { class: "axis", x1: m.l, x2: W - m.r, y1: Y(0), y2: Y(0) }));
  hls.forEach((hl, i) => svg.append(svgText(X(i), H - 10, "h" + hl, { "text-anchor": "middle" })));
  models.forEach((mk, j) => {
    const pts = hls.map((hl) => { const r = rows.find((x) => x.model === mk && x.halflife === hl); return r && r[period] ? r[period][metric] : null; });
    let d = "";
    pts.forEach((v, i) => { if (v != null) d += (d ? "L" : "M") + X(i).toFixed(1) + "," + Y(v).toFixed(1); });
    const on = mk === S1.key;
    svg.append(s("path", { d, fill: "none", stroke: S1C[j], "stroke-width": on ? 2.5 : 1.75, opacity: on ? 1 : 0.75 }));
    pts.forEach((v, i) => {
      if (v == null) return;
      const c = s("circle", { cx: X(i), cy: Y(v), r: on ? 4.5 : 4, fill: S1C[j], stroke: C.surface, "stroke-width": 2 });
      const hit = s("circle", { cx: X(i), cy: Y(v), r: 10, fill: "transparent" });
      hit.addEventListener("mousemove", (e) => tip.show(e, `<div class="t">${S1.data.labels[mk]} · half-life ${hls[i]} · ${period === "is" ? "in-sample" : "holdout"}</div>` +
        tipRow("Value", tfmt(v)) + (hls[i] === 10 ? `<div class="t">h10 is the frozen book</div>` : "")));
      hit.addEventListener("mouseleave", () => tip.hide());
      svg.append(c, hit);
    });
  });
  host.replaceChildren(svg);
}

// --------------------------------------------------------------------------- page
function renderS1(main) {
  if (!S1.data) {
    main.replaceChildren(h("div", { class: "page" }, S1.error
      ? h("div", { class: "card" }, h("h2", {}, "Strategy 1"), h("p", { class: "error" }, "Could not load the strategy view: " + S1.error))
      : h("p", { class: "empty" }, "Loading strategy 1…")));
    if (!S1.loading && !S1.error) s1Load();
    return;
  }
  const D = S1.data, st = s1Strat(), x = s1Slice(st);
  const P = st.stats[S1.range] || {};
  $("#count-s1").textContent = D.strategies.length;
  $("#built").textContent = "Strategy 1 data to " + fmt.date(D.last);
  const scrollY = window.scrollY;
  const after = [];

  const head = h("div", { class: "page-head" },
    h("h1", {}, "Strategy 1"),
    h("p", {}, `A model on ${D.features.length} of the owner's round-2 alphas, frozen on ${fmt.date((D.frozen_utc || "").slice(0, 10))} before the holdout was opened. ` +
      `Pipeline test, not for trading. $${D.aum / 1e6}M, sessions ${fmt.date(D.first)} to ${fmt.date(D.last)}.`),
    h("p", { class: "r2-note", html:
      `<b>Book</b>: the forecast is ranked, made industry and style neutral, smoothed with an EWMA of half-life 10 sessions, gross exposure 1 (half long, half short). ` +
      `Decided at 15:30 and traded at the close. <b>Net</b> is after the cost model (half-spread plus square-root impact at $10M) and per-name borrow (0.5% a year, 4% for hard-to-borrow names), with no new shorts in threshold-list names. ` +
      `<b>In-sample</b> 2016-23 is the walk-forward's test years (refit each January). <b>Holdout</b> 2024-26 was looked at once (logged); the models were refit once at the first 2024 session and then fixed. ` +
      `In-sample figures are optimistic: the alphas were picked on 2012-23.` }));
  const seg = (items, cur, set) => h("div", { class: "segmented", role: "group" },
    ...items.map(([k, label]) => h("button", { class: cur === k ? "on" : "", onclick: () => { set(k); s1Hash(); renderS1(main); } }, label)));
  const bar = h("div", { class: "r2-views" },
    seg(D.strategies.map((t) => [t.key, t.label]), S1.key, (k) => { S1.key = k; }),
    seg(S1_RANGES, S1.range, (k) => { S1.range = k; }));

  const settings = st.model === "ew" ? "Mean of the feature z-scores (missing as 0); nothing fitted."
    : `${st.label}, target: mean return of the next ${st.horizon} sessions (industry-demeaned, z-scored). ` +
      Object.entries(st.params).map(([k, v]) => `${k.replace(/_/g, " ")} ${v}`).join(", ");
  const tiles = h("div", { class: "tiles" },
    tile("Net Sharpe", fmt.n(P.sr_net), `gross ${fmt.n(P.sr_gross)}`),
    tile("Net return a year", fmt.pct(P.ret_net), `volatility ${fmt.pct(P.vol)}, gross ${fmt.pct(P.ret_gross)}`),
    tile("Max drawdown", fmt.pct(P.mdd), `longest under water ${fmt.int(P.under)} sessions`),
    tile("Turnover a day", fmt.pct(P.turnover), `of gross; holding about ${fmt.n(P.holding, 0)} sessions`),
    tile("Stocks held", fmt.int(P.names), `${fmt.int(P.n_long)} long, ${fmt.int(P.n_short)} short; ${usd(P.position_usd)} a name`),
    tile("Stocks traded a day", fmt.int(P.traded), `any size; median trade ${usd(P.trade_p50)}, half the value in ${fmt.int(P.n50)} names`),
    tile("Trades of $1k or more a day", cntf(P.traded_1000), `$100+: ${cntf(P.traded_100)} · $500+: ${cntf(P.traded_500)} · $5k+: ${cntf(P.traded_5000)}`),
    tile("Costs a year", fmt.pct((P.cost_ann ?? 0) + (P.borrow_ann ?? 0)), `trading ${fmt.pct(P.cost_ann)}, borrow ${fmt.pct(P.borrow_ann, 2)}; ${fmt.n(P.cost_bps, 1)} bps per $ traded`),
    tile("Beta to the market", fmt.n(P.beta), `correlation ${fmt.n(P.corr_mkt)} (gross, equal-weighted universe)`));
  const rangeLabel = Object.fromEntries(S1_RANGES)[S1.range];
  const summary = h("div", { class: "card" },
    h("div", { class: "r2-chart-tools" },
      h("div", {}, h("h2", {}, `${st.label} · ${rangeLabel}`), h("p", { class: "sub", style: "margin:0" }, settings)),
      h("span", { class: "hint" }, `IS net ${fmt.n(st.stats.is?.sr_net)} · HO net ${fmt.n(st.stats.ho?.sr_net)}` +
        (st.frozen_is_net != null ? ` · IS net when frozen ${fmt.n(st.frozen_is_net)}` : ""))),
    tiles);

  const card = (title, sub, id, extra = null) => h("div", { class: "card" },
    h("div", { class: "r2-chart-tools" }, h("div", {}, h("h2", {}, title), sub ? h("p", { class: "sub", style: "margin:0" }, sub) : null), extra),
    h("div", { id: "leg-" + id }), h("div", { id }));
  const pair = (...cards) => h("div", { class: "two-even" }, ...cards);
  const avgSeg = h("div", { class: "segmented", role: "group", "aria-label": "Averaging" },
    ...[[1, "Daily"], [21, "21-day mean"], [63, "63-day mean"]].map(([k, label]) =>
      h("button", { class: S1.avg === k ? "on" : "", onclick: () => { S1.avg = k; renderS1(main); } }, label)));

  const page = h("div", { class: "page" }, head, bar, summary,
    card("Cumulative return", "Sum of daily returns on the $10M (not compounded). Costs are trading cost plus borrow, as paid.", "c-cum"),
    pair(card("Drawdown, net", "Fall of the cumulative net return from its running peak.", "c-dd"),
      card("Rolling 1-year Sharpe", "Trailing 252 sessions.", "c-roll")),
    card("Stocks traded each day", "Names in the book, names with any trade ($1 or more) at the close, and the fewest names that make half and 90% of that day's traded value. " +
      "The EWMA moves nearly every weight a little each day, so almost every held name gets a small trade.", "c-trades", avgSeg),
    pair(card("Trades by size", "Names traded at the close with a trade of at least each size, at $10M.", "c-sizes"),
      card("Trade size", "Median, mean and 90th percentile trade among the names traded, in dollars.", "c-size")),
    pair(card("Positions opened and closed", "Names entering or leaving the book at the close, and names switching between long and short.", "c-open"),
      card("Stocks held", "Long and short names held over each session (the averaging above applies).", "c-held")),
    pair(card("Turnover", "Value traded at the close as a share of gross exposure (buys plus sells).", "c-to"),
      card("Trading cost and borrow", "Paid each session, in basis points of capital.", "c-cost")),
    card("Long and short legs", "Cumulative gross return of the long names and of the short positions (each leg against cash; the market moves cancel in their sum, which is the gross return).", "c-legs"),
    pair(card("Concentration", "Largest single position and the 10 largest together, as a share of gross.", "c-conc"),
      card("Liquidity: trade over daily volume", "A trade over the name's 21-session mean dollar volume known at the trade: the largest of the day and the trade-weighted mean.", "c-part")),
    pair(card("Sharpe by year", "Gross and net; the holdout years shaded.", "c-years"),
      card("Return by year", "Gross and net return a year.", "c-yret")),
    s1YearTable(st),
    s1Monthly(x),
    s1Compare(D, after),
    s1Smoothing(D, after),
    s1Notes(D));
  main.replaceChildren(page);
  window.scrollTo(0, scrollY);

  // ---- charts (after layout, so hosts have widths)
  const dates = x.date;
  const pct2 = (v) => fmt.pct(v, 2);
  const leg = (id, ser) => $("#leg-" + id).replaceChildren(s1Legend(ser));
  const costs = x.cost.map((c, i) => (c ?? 0) + (x.borrow[i] ?? 0));
  let ser = [
    { name: "Net", values: cum(x.net), color: S1C[0] },
    { name: "Gross", values: cum(x.gross), color: S1C[1] },
    { name: "Costs paid", values: cum(costs), color: S1C[2] },
  ];
  leg("c-cum", ser); s1Chart($("#c-cum"), dates, ser, { height: 300, tfmt: pct2 });
  ser = [{ name: "Drawdown", values: drawdown(x.net), color: S1C[0] }];
  s1Chart($("#c-dd"), dates, ser, { area: true, tfmt: pct2 });
  ser = [{ name: "Net", values: rollingSharpe(x.net), color: S1C[0] }, { name: "Gross", values: rollingSharpe(x.gross), color: S1C[1] }];
  leg("c-roll", ser); s1Chart($("#c-roll"), dates, ser, { yfmt: numAxis, tfmt: (v) => fmt.n(v) });
  // operational charts leave out the first sessions of 2016, while the book is built from cash
  const w0 = S1.range === "ho" ? 0 : Math.min(D.warmup, dates.length);
  const y = Object.fromEntries(Object.entries(x).map(([k, v]) => [k, v.slice(w0)]));
  const dW = y.date;
  const A = (a) => trailing(a, S1.avg), cnt = (v) => fmt.int(v);
  const thin = S1.avg === 1 ? 1.25 : 2;
  ser = [
    { name: "Held", values: A(y.names), color: S1C[0], width: thin },
    { name: "Any trade", values: A(y.traded), color: S1C[1], width: thin },
    { name: "90% of traded value", values: A(y.n90), color: S1C[2], width: thin },
    { name: "50% of traded value", values: A(y.n50), color: S1C[3], width: thin },
  ];
  leg("c-trades", ser);
  s1Chart($("#c-trades"), dW, ser, { height: 300, yfmt: cnt, tfmt: cnt,
    extra: (i) => tipRow("Turnover", fmt.pct(y.turnover[i], 1)) + tipRow("Median trade", usd(y.trade_p50[i])) });
  ser = [
    { name: "$100+", values: A(y.traded_100), color: S1C[0], width: thin },
    { name: "$500+", values: A(y.traded_500), color: S1C[1], width: thin },
    { name: "$1k+", values: A(y.traded_1000), color: S1C[2], width: thin },
    { name: "$5k+", values: A(y.traded_5000), color: S1C[3], width: thin },
  ];
  leg("c-sizes", ser); s1Chart($("#c-sizes"), dW, ser, { yfmt: cnt, tfmt: cntf });
  const meanTrade = y.turnover.map((t, i) => (y.traded[i] > 0 ? (t * D.aum) / y.traded[i] : null));
  ser = [
    { name: "Median", values: A(y.trade_p50), color: S1C[0], width: thin },
    { name: "Mean", values: A(meanTrade), color: S1C[1], width: thin },
    { name: "90th percentile", values: A(y.trade_p90), color: S1C[2], width: thin },
  ];
  leg("c-size", ser); s1Chart($("#c-size"), dW, ser, { yfmt: usd, tfmt: usd });
  ser = [
    { name: "Opened", values: A(y.opened), color: S1C[0], width: thin },
    { name: "Closed", values: A(y.closed), color: S1C[1], width: thin },
    { name: "Flipped", values: A(y.flipped), color: S1C[2], width: thin },
  ];
  leg("c-open", ser); s1Chart($("#c-open"), dW, ser, { yfmt: cnt, tfmt: cntf });
  ser = [{ name: "Long", values: A(y.n_long), color: S1C[0], width: thin }, { name: "Short", values: A(y.n_short), color: S1C[1], width: thin }];
  leg("c-held", ser); s1Chart($("#c-held"), dW, ser, { yfmt: cnt, tfmt: cnt, zero: false });
  ser = [{ name: "Turnover", values: A(y.turnover), color: S1C[0], width: thin }];
  s1Chart($("#c-to"), dW, ser, { tfmt: (v) => fmt.pct(v, 1) });
  const bps = (v) => fmt.n(v * 1e4, 1);
  ser = [{ name: "Trading cost", values: A(y.cost), color: S1C[0], width: thin }, { name: "Borrow", values: A(y.borrow), color: S1C[1], width: thin }];
  leg("c-cost", ser); s1Chart($("#c-cost"), dW, ser, { yfmt: (v) => numAxis(v * 1e4), tfmt: (v) => bps(v) + " bps" });
  ser = [{ name: "Long leg", values: cum(x.pnl_long), color: S1C[0] }, { name: "Short leg", values: cum(x.pnl_short), color: S1C[1] }];
  leg("c-legs", ser); s1Chart($("#c-legs"), dates, ser, { tfmt: pct2 });
  ser = [{ name: "Largest position", values: A(y.max_pos), color: S1C[0], width: thin }, { name: "10 largest", values: A(y.top10), color: S1C[1], width: thin }];
  leg("c-conc", ser); s1Chart($("#c-conc"), dW, ser, { tfmt: (v) => fmt.pct(v, 2) });
  ser = [{ name: "Largest", values: A(y.part_max), color: S1C[0], width: thin }, { name: "Trade-weighted mean", values: A(y.part_w), color: S1C[1], width: thin }];
  leg("c-part", ser); s1Chart($("#c-part"), dW, ser, { tfmt: (v) => fmt.pct(v, 3) });
  const years = Object.keys(st.stats).filter((k) => /^\d{4}$/.test(k)).sort();
  const isHo = (y) => `${y}-01-01` >= D.holdout;
  ser = [{ name: "Net", values: years.map((y) => st.stats[y].sr_net), color: S1C[0] }, { name: "Gross", values: years.map((y) => st.stats[y].sr_gross), color: S1C[1] }];
  leg("c-years", ser); s1Bars($("#c-years"), years, ser, { shade: isHo });
  ser = [{ name: "Net", values: years.map((y) => st.stats[y].ret_net), color: S1C[0] }, { name: "Gross", values: years.map((y) => st.stats[y].ret_gross), color: S1C[1] }];
  leg("c-yret", ser); s1Bars($("#c-yret"), years, ser, { shade: isHo, yfmt: pctAxis, tfmt: (v) => fmt.pct(v, 1) });
  for (const f of after) f();
}

function s1YearTable(st) {
  const years = Object.keys(st.stats).filter((k) => /^\d{4}$/.test(k)).sort();
  const rows = [...years, "is", "ho", "all"];
  const label = { is: "In-sample 2016-23", ho: "Holdout 2024-26", all: "All" };
  const cols = [
    ["Gross SR", "sr_gross", (v) => fmt.n(v)], ["Net SR", "sr_net", (v) => fmt.n(v)],
    ["Net return", "ret_net", (v) => fmt.pct(v)], ["Volatility", "vol", (v) => fmt.pct(v)],
    ["Max DD", "mdd", (v) => fmt.pct(v)], ["Hit rate", "hit", (v) => fmt.pct(v, 0)],
    ["Turnover", "turnover", (v) => fmt.pct(v)], ["Held", "names", fmt.int],
    ["Traded", "traded", fmt.int], ["$1k+", "traded_1000", cntf], ["90% of value", "n90", fmt.int],
    ["Cost", "cost_ann", (v) => fmt.pct(v)], ["Borrow", "borrow_ann", (v) => fmt.pct(v, 2)],
    ["Long leg", "ret_long", (v) => fmt.pct(v)], ["Short leg", "ret_short", (v) => fmt.pct(v)],
    ["Beta", "beta", (v) => fmt.n(v)],
  ];
  return h("div", { class: "card" }, h("h2", {}, "By year"),
    h("p", { class: "sub" }, "Sharpe, returns and costs a year; turnover and counts are means per session. Legs are gross returns a year of the long and the short names."),
    h("div", { style: "overflow-x:auto" }, h("table", { class: "list r2" },
      h("thead", {}, h("tr", {}, h("th", {}, "Period"), cols.map(([t]) => h("th", {}, t)))),
      h("tbody", {}, rows.filter((r) => st.stats[r]).map((r) => {
        const sx = st.stats[r];
        const tr = h("tr", { class: r === S1.range ? "on" : "", style: "cursor:default" },
          h("td", { class: "left" }, label[r] || r),
          cols.map(([, k, f]) => h("td", { class: (sx[k] != null && sx[k] < 0 && k !== "mdd" ? "neg" : "") + (/^\d{4}$/.test(r) && `${r}-01-01` >= S1.data.holdout ? " cf" : "") }, f(sx[k]))));
        if (["is", "ho", "all"].includes(r)) tr.style.fontWeight = "600";
        return tr;
      })))));
}

function s1Monthly(x, ho = S1.data.holdout, mark = " · HO") {
  const byM = {};
  x.date.forEach((d, i) => { const k = d.slice(0, 7); byM[k] = (byM[k] || 0) + (x.net[i] ?? 0); });
  const years = [...new Set(Object.keys(byM).map((k) => k.slice(0, 4)))].sort();
  const vals = Object.values(byM);
  const scale = Math.max(1e-9, ...vals.map(Math.abs));
  const cell = (v, label) => {
    if (v == null) return h("td", { style: "cursor:default" }, "");
    const td = h("td", { style: `background:${diverging(v / scale)};color:${Math.abs(v / scale) > 0.55 ? "#fff" : C.text}` }, (100 * v).toFixed(1));
    td.addEventListener("mousemove", (e) => tip.show(e, `<div class="t">${label}</div>` + tipRow("Net return", fmt.pct(v, 2))));
    td.addEventListener("mouseleave", () => tip.hide());
    return td;
  };
  return h("div", { class: "card" }, h("h2", {}, "Net return by month"),
    h("p", { class: "sub" }, "Percent of capital; blue gains, red losses, colour scaled to the largest month shown. Year = sum of its months."),
    h("div", { style: "overflow-x:auto" }, h("table", { class: "matrix" },
      h("thead", {}, h("tr", {}, h("th", {}, ""), MONTHS.map((m) => h("th", {}, m)), h("th", {}, "Year"))),
      h("tbody", {}, years.map((y) => {
        const tot = MONTHS.reduce((a, _, i) => a + (byM[`${y}-${String(i + 1).padStart(2, "0")}`] ?? 0), 0);
        return h("tr", {}, h("th", { class: "left" }, y + (`${y}-01-01` >= ho ? mark : "")),
          MONTHS.map((m, i) => cell(byM[`${y}-${String(i + 1).padStart(2, "0")}`], `${m} ${y}`)),
          h("td", { style: "cursor:default;font-weight:600" + (tot < 0 ? ";color:var(--neg)" : "") }, (100 * tot).toFixed(1)));
      })))));
}

function s1Compare(D, after) {
  const cols = [
    ["IS gross", (t) => t.stats.is?.sr_gross, fmt.n], ["IS net", (t) => t.stats.is?.sr_net, fmt.n],
    ["HO gross", (t) => t.stats.ho?.sr_gross, fmt.n, true], ["HO net", (t) => t.stats.ho?.sr_net, fmt.n, true],
    ["HO return", (t) => t.stats.ho?.ret_net, (v) => fmt.pct(v), true], ["HO max DD", (t) => t.stats.ho?.mdd, (v) => fmt.pct(v), true],
    ["Turnover", (t) => t.stats.all?.turnover, (v) => fmt.pct(v)], ["Holding", (t) => t.stats.all?.holding, (v) => fmt.n(v, 0) + "d"],
    ["Trades $1k+", (t) => t.stats.all?.traded_1000, cntf], ["Cost", (t) => t.stats.all?.cost_ann, (v) => fmt.pct(v)],
    ["Beta", (t) => t.stats.all?.beta, fmt.n],
  ];
  const ids = ["corr-is", "corr-ho"];
  after.push(() => {
    const names = D.strategies.map((t) => t.label);
    heatmap($("#corr-is"), names, D.corr.is);
    heatmap($("#corr-ho"), names, D.corr.ho);
  });
  return h("div", { class: "card" }, h("h2", {}, "The four strategies"),
    h("p", { class: "sub" }, "All on the same book (half-life 10). Holdout columns shaded; turnover, holding, trades, cost and beta are over 2016-26. Click a row to show it above."),
    h("div", { style: "overflow-x:auto" }, h("table", { class: "list r2" },
      h("thead", {}, h("tr", {}, h("th", {}, "Strategy"), cols.map(([t, , , ho]) => h("th", { class: ho ? "cf" : "" }, t)))),
      h("tbody", {}, D.strategies.map((t) => h("tr", { class: t.key === S1.key ? "on" : "",
        onclick: () => { S1.key = t.key; s1Hash(); renderS1($("#main")); window.scrollTo({ top: 0, behavior: "smooth" }); } },
        h("td", { class: "left name" }, t.label),
        cols.map(([, get, f, ho]) => { const v = get(t); return h("td", { class: (ho ? "cf " : "") + (v != null && v < 0 ? "neg" : "") }, v == null ? "–" : f(v)); })))))),
    h("div", { class: "two-even", style: "margin-top:18px" },
      h("div", {}, h("div", { class: "rel-h" }, "Correlation of daily net, in-sample"), h("div", { id: ids[0] })),
      h("div", {}, h("div", { class: "rel-h" }, "Correlation of daily net, holdout"), h("div", { id: ids[1] }))));
}

function s1Smoothing(D, after) {
  const metrics = [["sr_net", "Net Sharpe", numAxis, (v) => fmt.n(v)], ["sr_gross", "Gross Sharpe", numAxis, (v) => fmt.n(v)],
    ["cost_ann", "Trading cost a year", pctAxis, (v) => fmt.pct(v, 2)], ["turnover", "Turnover a day", pctAxis, (v) => fmt.pct(v, 1)]];
  const cur = metrics.find((m) => m[0] === S1.smoothMetric) || metrics[0];
  const seg = h("div", { class: "segmented", role: "group" }, metrics.map(([k, label]) =>
    h("button", { class: k === cur[0] ? "on" : "", onclick: () => { S1.smoothMetric = k; renderS1($("#main")); } }, label)));
  after.push(() => {
    const vals = D.smoothing.flatMap((r) => ["is", "ho"].map((p) => r[p] && r[p][cur[0]])).filter((v) => v != null);
    let lo = Math.min(0, ...vals), hi = Math.max(0, ...vals);
    const pad = (hi - lo) * 0.08 || 0.1;
    s1HalfLife($("#hl-is"), D.smoothing, "is", cur[0], cur[2], [lo - pad, hi + pad], cur[3]);
    s1HalfLife($("#hl-ho"), D.smoothing, "ho", cur[0], cur[2], [lo - pad, hi + pad], cur[3]);
  });
  const seeds = D.seeds.length ? h("p", { class: "sub", style: "margin-top:12px" },
    "XGBoost seeds at h10 (net Sharpe, in-sample / holdout): " + D.seeds.map((r) => `seed ${r.seed} ${fmt.n(r.is?.sr_net)} / ${fmt.n(r.ho?.sr_net)}`).join("; ") +
    ". Seed 0 is the frozen one.") : null;
  return h("div", { class: "card" },
    h("div", { class: "r2-chart-tools" }, h("div", {}, h("h2", {}, "Smoothing against cost"),
      h("p", { class: "sub", style: "margin:0" }, "Each model's book at EWMA half-lives 0 (unsmoothed) to 20 sessions; h10 is the frozen choice. Same y scale in both panels.")), seg),
    s1Legend(D.strategies.map((t, j) => ({ name: t.label, color: S1C[j] }))),
    h("div", { class: "two-even" },
      h("div", {}, h("div", { class: "rel-h" }, "In-sample 2016-23"), h("div", { id: "hl-is" })),
      h("div", {}, h("div", { class: "rel-h" }, "Holdout 2024-26"), h("div", { id: "hl-ho" }))),
    seeds);
}

function s1Notes(D) {
  return h("div", { class: "card" }, h("h2", {}, "Definitions and notes"),
    h("ul", { class: "r2-note", style: "display:flex;flex-direction:column;gap:6px;padding-left:18px" },
      h("li", { html: "<b>Timing.</b> Each session's return is earned by the book bought at the previous close; that session's turnover, cost and trade counts are the trades made at that close." }),
      h("li", { html: "<b>Traded.</b> A trade is the target weight less the previous book grown by the session's return, at $10M. <b>Holding</b> ≈ 2 / daily turnover (a position is bought and later sold)." }),
      h("li", { html: "<b>Opened / closed / flipped.</b> A name counts as held above a weight of 1e-6 of gross ($10)." }),
      h("li", { html: `<b>Warm-up.</b> The book starts from cash on ${fmt.date(D.first)}; the trading, cost, size and concentration charts and the trade counts and sizes in the tiles and tables leave out its first ${D.warmup} sessions (the build-up trades). Returns, costs and turnover keep them: those trades were paid for.` }),
      h("li", { html: "<b>Legs.</b> Long leg: return of the long names; short leg: return of the short positions (positive when the shorted names fall). Their sum is the gross return." }),
      h("li", { html: "<b>Beta.</b> Of daily gross return on the equal-weighted return of the universe (about 2,000 names)." }),
      h("li", { html: `<b>Features.</b> ${D.features.length} alphas: the owner's 35 less XS110 (its 2026 data breaks down). OW23 is empty from 2026-10 and IN1 from 2026-12 (their source data ends).` }),
      h("li", { html: "<b>LightGBM in-sample</b> here is 0.17 net against −0.01 when frozen: its training sample is drawn over the opened data's layout. The holdout result stands as run." }),
      h("li", { html: "<b>Source.</b> <code>reports/holdout/strategy1_profile_daily.parquet</code> (<code>strategy_ml profile</code>, checked equal to the holdout run) and <code>strategy1_holdout_daily.parquet</code>; write-up in <code>docs/alpha_research/strategy1_holdout_result.md</code>." })));
}

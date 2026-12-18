"use strict";
// Round 2 alphas: every round-2 thesis and expression, ex (2012-21) and cf (2022-23).
// Uses the helpers in app.js (h, s, $, fmt, tip, tipRow, diverging, niceTicks, kpi, tile, C).
// Data: GET /api/r2/snapshot, GET /api/r2/pnl?name=..., GET /api/r2/report?id=...

const R2 = {
  data: null, loading: false, error: null,
  view: "overview",            // overview | theses | alphas | corr
  fam: null, q: "", role: "all", cfOnly: false, page: 0,
  tsort: { key: "g0s", dir: -1 }, asort: { key: "g0s", dir: -1 }, esort: { key: "g0s", dir: -1 },
  focus: null, overlay: [],    // detail: the alpha, and up to 3 more to compare
  series: { gross_h0: true, plain_gross: false, net_h0: false, net_best_ex: false },
  cache: {}, pending: {},      // name -> /api/r2/pnl payload
  corrSet: "mains",            // mains | all
  hiFam: null,                 // family highlighted on the scatter
};
const PAGE = 100;
const MAX_LINES = 4;
// categorical slots in fixed order (dark steps; validated for adjacent forms up to 4)
const SLOTS = ["#338ced", "#e76624", "#00a888", "#d28e05"];
const SERIES = [
  { key: "gross_h0", label: "Gross h0, styled", title: "Before costs, unsmoothed, industry + style neutral: the headline (decision 14)" },
  { key: "plain_gross", label: "Gross, plain", title: "Before costs, industry-only neutral. The P&L files keep plain at its best-net half-life only (chosen in each window), not at h0" },
  { key: "net_h0", label: "Net h0", title: "After 5 bps a side and borrow, unsmoothed, styled" },
  { key: "net_best_ex", label: "Net, best-net h", title: "After costs at the half-life with the best ex net Sharpe (same half-life in cf), styled" },
];
const ROLE_ORDER = ["main", "runner-up", "other", "control", "not tradable"];

// --------------------------------------------------------------------------- data
function r2Prep(d) {
  const cols = d.alphas.cols;
  d.list = d.alphas.rows.map((r) => Object.fromEntries(cols.map((c, i) => [c, r[i]])));
  d.byName = Object.fromEntries(d.list.map((a) => [a.name, a]));
  d.byThesis = {};
  for (const a of d.list) (d.byThesis[a.thesis] ||= []).push(a);
  for (const t of d.theses) {
    const m = d.byName[t.main] || {};
    for (const k of ["g0s", "g0p", "gb", "gbh", "n0", "nb", "nbh", "to", "ict", "cf_g0s", "cf_g0p", "cf_n0", "cf_to"]) t[k] = m[k];
    t.hay = [t.id, t.family, t.cluster, t.title, t.main].join(" ").toLowerCase();
  }
  d.thesisOf = Object.fromEntries(d.theses.map((t) => [t.id, t]));
  for (const a of d.list) a.hay = (a.name + " " + a.thesis).toLowerCase();
  const c = d.corr;
  c.n = c.names.length;
  c.idx = Object.fromEntries(c.names.map((nm, i) => [nm, i]));
  return d;
}
const famLabel = (f) => {
  const c = R2.data.families[f];
  return c ? `${f} · ${c.replace(/_/g, " ")}` : f;
};
const shortName = (a) => a.replace(/^r2_[a-z]+\d+_/, "");
const sr = (v) => h("span", { class: v != null && v < 0 ? "neg" : "" }, fmt.n(v));
const withHl = (v, hl) => v == null ? "–" : `${fmt.n(v)} (h${hl ?? "?"})`;
const med = (a) => median(a.filter((x) => x != null && isFinite(x)));
function cmp(key, dir) {
  return (a, b) => {
    const x = a[key], y = b[key];
    if (x == null && y == null) return 0;
    if (x == null) return 1;
    if (y == null) return -1;
    if (typeof x === "string") return dir * x.localeCompare(y);
    return dir * (x - y);
  };
}

async function r2Load(refresh = false) {
  R2.loading = true;
  const btn = $("#refresh");
  if (refresh) { btn.disabled = true; btn.classList.add("busy"); btn.lastElementChild.textContent = "Refreshing…"; }
  try {
    const r = await fetch(refresh ? "/api/r2/refresh" : "/api/r2/snapshot", { method: refresh ? "POST" : "GET" });
    const j = await r.json();
    if (!r.ok || j.error) throw new Error(j.error || r.statusText);
    R2.data = r2Prep(j); R2.error = null; R2.cache = {};
  } catch (e) {
    R2.error = String(e.message || e);
  } finally {
    R2.loading = false;
    if (refresh) { btn.disabled = false; btn.classList.remove("busy"); btn.lastElementChild.textContent = "Refresh"; }
    if (S.tab === "r2") renderR2($("#main"));
  }
}

function r2Fetch(name) {
  if (R2.cache[name] || R2.pending[name]) return;
  R2.pending[name] = true;
  fetch("/api/r2/pnl?name=" + encodeURIComponent(name))
    .then((r) => r.json().then((j) => { if (!r.ok || j.error) throw new Error(j.error || r.statusText); return j; }))
    .then((j) => { R2.cache[name] = j; })
    .catch((e) => { R2.cache[name] = { error: String(e.message || e) }; })
    .finally(() => { delete R2.pending[name]; if (S.tab === "r2") renderR2($("#main")); });
}

const R2_VIEWS = ["overview", "theses", "alphas", "corr"];
// #r2/<view>[/<alpha>]: reloading keeps the view and the open alpha
function r2Hash() {
  history.replaceState(null, "", `#r2/${R2.view}` + (R2.focus ? "/" + encodeURIComponent(R2.focus) : ""));
}
function r2Route(parts) {
  if (R2_VIEWS.includes(parts[0])) { R2.view = parts[0]; parts = parts.slice(1); }
  if (parts[0]) R2.focus = decodeURIComponent(parts[0]);
}
function r2Focus(name, overlay = []) {
  R2.focus = name;
  R2.overlay = overlay.filter((x) => x !== name).slice(0, MAX_LINES - 1);
  r2Hash();
  renderR2($("#main"));
  const d = document.getElementById("r2-detail");
  if (d) d.scrollIntoView({ behavior: "smooth", block: "start" });
}
function r2ToggleOverlay(name) {
  if (!R2.focus) return r2Focus(name);
  if (name === R2.focus) return;
  const i = R2.overlay.indexOf(name);
  if (i >= 0) R2.overlay.splice(i, 1);
  else if (R2.overlay.length < MAX_LINES - 1) R2.overlay.push(name);
  else R2.overlay = [...R2.overlay.slice(1), name];
  renderR2($("#main"));
}

// --------------------------------------------------------------------------- page
function renderR2(main) {
  if (!R2.data) {
    main.replaceChildren(h("div", { class: "page" }, R2.error
      ? h("p", { class: "error" }, "Could not load the round-2 view: " + R2.error)
      : h("p", { class: "empty" }, "Loading round 2 (built on first use, a few seconds)…")));
    if (!R2.loading && !R2.error) r2Load();
    return;
  }
  const d = R2.data;
  $("#count-r2").textContent = d.theses.length;
  const t = new Date(d.built);
  $("#built").textContent = "Round 2 built " + t.toLocaleString("en-GB", { day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
  const scrollY = window.scrollY;
  const cost = d.settings ? `${d.settings.cost_bps} bps a side and ${d.settings.borrow_bps} bps a year borrow` : "5 bps a side and borrow";
  const head = h("div", { class: "page-head" },
    h("h1", {}, "Round 2 alphas"),
    h("p", {}, `${d.theses.length} theses, ${fmt.int(d.list.length)} expressions evaluated on exploration (ex, 2012-2021); ` +
      `${d.list.filter((a) => a.cf_g0s != null).length} also on confirmation (cf, 2022-2023). The holdout (2024 on) is not read.`),
    h("p", { class: "r2-note", html:
      `<b>Gross</b> Sharpe is before any trading cost (no slippage, no borrow); <b>h0</b> is the raw, unsmoothed signal: alphas are judged on gross h0 (decision 14), ` +
      `smoothing and costs belong to the strategy that combines them. <b>Net</b> is after ${cost}. <b>Styled</b> = industry + style neutral (the headline); ` +
      `<b>plain</b> = industry only. Columns and areas shaded grey are <b>confirmation 2022-23</b>.` }));
  const seg = h("div", { class: "segmented", role: "group", "aria-label": "View" },
    ...[["overview", "Overview"], ["theses", `Theses (${d.theses.length})`], ["alphas", `All expressions (${fmt.int(d.list.length)})`], ["corr", "Correlations"]]
      .map(([k, label]) => h("button", { class: R2.view === k ? "on" : "", onclick: () => { R2.view = k; r2Hash(); renderR2(main); } }, label)));
  const bar = h("div", { class: "r2-views" }, seg,
    h("span", { class: "hint" }, `Built ${fmt.date(d.built.slice(0, 10))} in ${d.build_seconds}s from the trial registry. The sidebar Refresh rebuilds it.`));
  const views = { overview: r2Overview, theses: r2Theses, alphas: r2Alphas, corr: r2Corr };
  const page = h("div", { class: "page" }, head, bar);
  if (R2.focus) page.append(...r2Detail());
  const after = [];
  page.append(views[R2.view](after));
  if (d.notes.length || d.missing_pnl.ex.length || d.missing_pnl.cf.length) {
    page.append(h("div", { class: "card" }, h("h2", {}, "Data notes"),
      h("ul", { class: "r2-note" },
        d.notes.map((n) => h("li", {}, n)),
        d.missing_pnl.ex.length ? h("li", {}, "No ex P&L file: " + d.missing_pnl.ex.join(", ")) : null,
        d.missing_pnl.cf.length ? h("li", {}, "No cf P&L file: " + d.missing_pnl.cf.join(", ")) : null)));
  }
  main.replaceChildren(page);
  for (const f of after) f();
  if (R2.focus) r2DrawDetail();
  window.scrollTo(0, scrollY);
}

// --------------------------------------------------------------------------- overview
function r2Overview(after) {
  const d = R2.data;
  const withCf = d.theses.filter((t) => t.cf_g0s != null);
  const page = h("div", { style: "display:flex;flex-direction:column;gap:24px" });
  page.append(h("div", { class: "tiles" },
    tile("Theses", String(d.theses.length), `${d.theses.filter((t) => t.has_report).length} with a report; ${d.theses.filter((t) => t.inferred).length} mains inferred`),
    tile("Mains run on cf", String(withCf.length), "the rest are pilot theses or still in progress"),
    tile("Median main, ex", fmt.n(med(withCf.map((t) => t.g0s))), "gross h0 styled, mains with a cf run"),
    tile("Median main, cf", fmt.n(med(withCf.map((t) => t.cf_g0s))), `${withCf.filter((t) => t.cf_g0s > 0).length} of ${withCf.length} positive, ${withCf.filter((t) => t.cf_g0s > 0.5).length} above 0.5`),
  ));

  // scatter
  const fams = Object.keys(d.families);
  const chips = h("div", { class: "filters" },
    h("button", { class: "fchip" + (R2.hiFam ? "" : " on"), onclick: () => { R2.hiFam = null; renderR2($("#main")); } }, "All"),
    fams.map((f) => h("button", { class: "fchip" + (R2.hiFam === f ? " on" : ""), title: famLabel(f),
      onclick: () => { R2.hiFam = R2.hiFam === f ? null : f; renderR2($("#main")); } },
      f, h("span", { class: "fchip-n" }, String(withCf.filter((t) => t.family === f).length)))));
  page.append(h("div", { class: "card r2-scatter" },
    h("h2", {}, "Exploration against confirmation, thesis mains"),
    h("p", { class: "sub" }, "Gross h0 styled Sharpe on ex (2012-21) across, cf (2022-23) up. The dashed line is cf = ex. " +
      "Pick a family to light it up; hover a point for the thesis, click it to open the main."),
    chips, h("div", { id: "r2-scatter", style: "margin-top:10px" })));
  after.push(() => r2Scatter($("#r2-scatter"), withCf));

  // family table
  const rows = fams.map((f) => {
    const ts = d.theses.filter((t) => t.family === f);
    const cf = ts.filter((t) => t.cf_g0s != null);
    return { f, n: ts.length, ncf: cf.length, ex: med(ts.map((t) => t.g0s)), cfm: med(cf.map((t) => t.cf_g0s)),
      exAtCf: med(cf.map((t) => t.g0s)), to: med(ts.map((t) => t.to)), pos: cf.filter((t) => t.cf_g0s > 0).length,
      good: cf.filter((t) => t.cf_g0s > 0.5).length };
  }).sort((a, b) => (b.cfm ?? -9) - (a.cfm ?? -9));
  const table = h("table", { class: "list r2" },
    h("thead", {}, h("tr", {},
      h("th", { class: "left" }, "Family"), h("th", {}, "Theses"), h("th", { title: "Median gross h0 styled of the mains, ex" }, "Median ex"),
      h("th", { title: "Median ex of the mains that also have a cf run (the same set as the cf median)" }, "Median ex, cf set"),
      h("th", { class: "cf", title: "Median gross h0 styled of the mains on cf" }, "Median cf"),
      h("th", { class: "cf" }, "cf > 0"), h("th", { class: "cf" }, "cf > 0.5"),
      h("th", { title: "Median daily turnover at h0 of the mains" }, "Median turnover"))),
    h("tbody", {}, rows.map((r) => h("tr", { tabindex: 0, onclick: () => { R2.fam = r.f; R2.view = "theses"; r2Hash(); renderR2($("#main")); } },
      h("td", { class: "left" }, h("span", { class: "name" }, r.f), h("span", { class: "muted" }, " " + (d.families[r.f] || "").replace(/_/g, " "))),
      h("td", {}, String(r.n)), h("td", {}, sr(r.ex)), h("td", {}, sr(r.exAtCf)),
      h("td", { class: "cf" }, sr(r.cfm)), h("td", { class: "cf" }, `${r.pos} / ${r.ncf}`), h("td", { class: "cf" }, `${r.good} / ${r.ncf}`),
      h("td", {}, fmt.pct(r.to))))));
  page.append(h("div", { class: "card" }, h("h2", {}, "By family"),
    h("p", { class: "sub" }, "Thesis mains per family, sorted by median cf. Click a family for its theses."),
    h("div", { style: "overflow-x:auto" }, table)));
  return page;
}

function r2Scatter(host, items) {
  const W = Math.max(360, Math.min(host.clientWidth, 900)), H = Math.round(Math.min(520, W * 0.62));
  const m = { l: 48, r: 16, t: 12, b: 36 };
  const xs = items.map((t) => t.g0s), ys = items.map((t) => t.cf_g0s);
  let lo = Math.min(-0.5, ...xs, ...ys), hi = Math.max(1, ...xs, ...ys);
  const pad = (hi - lo) * 0.04; lo -= pad; hi += pad;
  const X = (v) => m.l + ((v - lo) / (hi - lo)) * (W - m.l - m.r);
  const Y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * (H - m.t - m.b);
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": "Ex against cf gross Sharpe of thesis mains" });
  const g = s("g", { class: "grid" });
  for (const v of niceTicks(lo, hi, 6)) {
    g.append(s("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v) }), s("line", { x1: X(v), x2: X(v), y1: m.t, y2: H - m.b }));
    svg.append(svgText(m.l - 8, Y(v) + 4, fmt.n(v, 1), { "text-anchor": "end" }), svgText(X(v), H - m.b + 16, fmt.n(v, 1), { "text-anchor": "middle" }));
  }
  svg.append(g);
  svg.append(s("line", { class: "axis", x1: m.l, x2: W - m.r, y1: Y(0), y2: Y(0) }), s("line", { class: "axis", x1: X(0), x2: X(0), y1: m.t, y2: H - m.b }));
  svg.append(s("line", { x1: X(lo), y1: Y(lo), x2: X(hi), y2: Y(hi), stroke: C.axis, "stroke-dasharray": "4 4" }));
  svg.append(svgText(W - m.r, H - 4, "ex gross h0 →", { "text-anchor": "end" }), svgText(m.l + 6, m.t + 12, "↑ cf gross h0"));
  const pts = items.map((t) => ({ t, x: X(t.g0s), y: Y(t.cf_g0s), hi: !R2.hiFam || t.family === R2.hiFam }));
  for (const p of pts.filter((p) => !p.hi)) svg.append(s("circle", { cx: p.x, cy: p.y, r: 4.5, fill: C.axis, stroke: C.surface, "stroke-width": 2 }));
  for (const p of pts.filter((p) => p.hi)) {
    svg.append(s("circle", { cx: p.x, cy: p.y, r: 5, fill: C.s1, stroke: C.surface, "stroke-width": 2 }));
    if (R2.hiFam) svg.append(svgText(p.x + 8, p.y - 6, p.t.id, { class: "label-strong" }));
  }
  const ring = s("circle", { r: 8, fill: "none", stroke: C.text, "stroke-width": 1.5, opacity: 0 });
  svg.append(ring);
  const near = (e) => {
    const r = svg.getBoundingClientRect(), mx = e.clientX - r.left, my = e.clientY - r.top;
    let best = null, bd = 24 * 24;
    for (const p of pts) { const dd = (p.x - mx) ** 2 + (p.y - my) ** 2; if (dd < bd && (p.hi || !best)) { bd = dd; best = p; } }
    return best;
  };
  const hit = s("rect", { x: 0, y: 0, width: W, height: H, fill: "transparent", style: "cursor:pointer" });
  hit.addEventListener("mousemove", (e) => {
    const p = near(e);
    if (!p) { ring.setAttribute("opacity", 0); tip.hide(); return; }
    ring.setAttribute("cx", p.x); ring.setAttribute("cy", p.y); ring.setAttribute("opacity", 1);
    const t = p.t;
    tip.el.classList.add("wide");
    tip.show(e, `<div class="t">${t.id} · ${famLabel(t.family)}</div>` +
      `<div style="margin-bottom:4px">${escapeHtml(t.title || "")}</div>` +
      tipRow("Main", escapeHtml(shortName(t.main || "")) + (t.inferred ? " (inferred)" : "")) +
      tipRow("ex gross h0", fmt.n(t.g0s)) + tipRow("cf gross h0", fmt.n(t.cf_g0s)) +
      tipRow("ex / cf plain", `${fmt.n(t.g0p)} / ${fmt.n(t.cf_g0p)}`) + tipRow("Turnover", fmt.pct(t.to)));
  });
  hit.addEventListener("mouseleave", () => { ring.setAttribute("opacity", 0); tip.hide(); });
  hit.addEventListener("click", (e) => { const p = near(e); if (p) { tip.hide(); r2Focus(p.t.main); } });
  svg.append(hit);
  host.replaceChildren(svg);
}
function escapeHtml(x) { return String(x).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }

// --------------------------------------------------------------------------- tables
const METRIC_COLS = [
  { key: "g0s", label: "Gross h0", title: "ex gross Sharpe at h0, styled (the headline)", fmt: (a) => sr(a.g0s) },
  { key: "g0p", label: "Plain h0", title: "ex gross Sharpe at h0, industry-only", fmt: (a) => sr(a.g0p) },
  { key: "gb", label: "Best gross", title: "ex best gross Sharpe over the half-lives (h), styled", fmt: (a) => withHl(a.gb, a.gbh) },
  { key: "n0", label: "Net h0", title: "ex net Sharpe at h0, styled", fmt: (a) => sr(a.n0) },
  { key: "nb", label: "Best net", title: "ex best net Sharpe over the half-lives (h), styled", fmt: (a) => withHl(a.nb, a.nbh) },
  { key: "to", label: "Turnover", title: "ex average daily turnover at h0, share of gross", fmt: (a) => fmt.pct(a.to) },
  { key: "ict", label: "IC t", title: "Newey-West t-stat of the mean daily rank IC, ex", fmt: (a) => fmt.n(a.ict, 1) },
  { key: "cf_g0s", label: "cf gross h0", cf: true, title: "Confirmation 2022-23: gross Sharpe at h0, styled", fmt: (a) => sr(a.cf_g0s) },
  { key: "cf_g0p", label: "cf plain h0", cf: true, title: "Confirmation 2022-23: gross Sharpe at h0, industry-only", fmt: (a) => sr(a.cf_g0p) },
];
const CF_NET = { key: "cf_n0", label: "cf net h0", cf: true, title: "Confirmation 2022-23: net Sharpe at h0, styled", fmt: (a) => sr(a.cf_n0) };

function sortableTable(cols, items, sortState, { onRow, rowClass, onSort } = {}) {
  const thead = h("tr", {}, cols.map((c) => h("th", {
    class: [c.left ? "left" : "", c.cf ? "cf" : "", sortState.key === c.key ? "sorted" : ""].join(" "), title: c.title || null,
    onclick: c.nosort ? null : () => { const dir = sortState.key === c.key ? -sortState.dir : (c.left ? 1 : -1); sortState.key = c.key; sortState.dir = dir; (onSort || (() => renderR2($("#main"))))(); },
  }, c.label + (sortState.key === c.key ? (sortState.dir > 0 ? " ↑" : " ↓") : ""))));
  const tbody = h("tbody");
  for (const a of items) {
    tbody.append(h("tr", {
      class: rowClass ? rowClass(a) : "", tabindex: 0, onclick: () => onRow && onRow(a),
      onkeydown: (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); onRow && onRow(a); } },
    }, cols.map((c) => h("td", { class: [c.left ? "left" : "", c.cf ? "cf" : "", c.cls || ""].join(" ") }, c.fmt(a)))));
  }
  return h("table", { class: "list r2" }, h("thead", {}, thead), tbody);
}

function famChips(count) {
  const fams = Object.keys(R2.data.families);
  return h("div", { class: "filters" },
    h("button", { class: "fchip" + (R2.fam ? "" : " on"), onclick: () => { R2.fam = null; R2.page = 0; renderR2($("#main")); } }, "All families"),
    fams.map((f) => h("button", { class: "fchip" + (R2.fam === f ? " on" : ""), title: famLabel(f),
      onclick: () => { R2.fam = R2.fam === f ? null : f; R2.page = 0; renderR2($("#main")); } }, f, h("span", { class: "fchip-n" }, String(count(f))))));
}
function searchBox(placeholder) {
  const inp = h("input", { class: "search", type: "search", placeholder, value: R2.q, "aria-label": placeholder });
  inp.addEventListener("input", () => {
    R2.q = inp.value.toLowerCase().trim(); R2.page = 0;
    const pos = inp.selectionStart;
    renderR2($("#main"));
    const again = document.querySelector("input.search");
    if (again) { again.focus(); again.setSelectionRange(pos, pos); }
  });
  return inp;
}
const matchQ = (x) => !R2.q || R2.q.split(/\s+/).every((w) => x.hay.includes(w));

function spark(host, sp) {
  const W = 104, H = 24;
  if (!sp || !sp.v.length) return;
  const v = sp.v, n = v.length;
  const lo = Math.min(0, ...v), hi = Math.max(0, ...v);
  const X = (i) => 1 + (i / Math.max(1, n - 1)) * (W - 2), Y = (y) => 2 + (1 - (y - lo) / (hi - lo || 1)) * (H - 4);
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, "aria-hidden": "true" });
  if (n > sp.n_ex) svg.append(s("rect", { x: X(sp.n_ex - 0.5), y: 0, width: W - X(sp.n_ex - 0.5), height: H, fill: "rgba(255,255,255,0.06)" }));
  svg.append(s("line", { x1: 0, x2: W, y1: Y(0), y2: Y(0), stroke: C.grid }));
  const path = (a, b) => v.slice(a, b).map((y, k) => (k ? "L" : "M") + X(a + k).toFixed(1) + "," + Y(y).toFixed(1)).join("");
  svg.append(s("path", { d: path(0, sp.n_ex), fill: "none", stroke: C.s1, "stroke-width": 1.5 }));
  if (n > sp.n_ex) svg.append(s("path", { d: path(sp.n_ex - 1, n), fill: "none", stroke: C.text, "stroke-width": 1.5 }));
  host.replaceChildren(svg);
}

function r2Theses(after) {
  const d = R2.data;
  const items = d.theses.filter((t) => (!R2.fam || t.family === R2.fam) && matchQ(t)).sort(cmp(R2.tsort.key, R2.tsort.dir));
  const cols = [
    { key: "id", label: "Thesis", left: true, fmt: (t) => h("span", { class: "name" }, t.id) },
    { key: "family", label: "Family", left: true, fmt: (t) => h("span", { class: "fam" }, t.family) },
    { key: "title", label: "Title", left: true, cls: "title", fmt: (t) => h("span", { title: t.title }, t.title || "–") },
    { key: "main", label: "Main", left: true, cls: "nm", fmt: (t) => h("span", { title: t.main },
      shortName(t.main || "–"), t.inferred ? h("span", { class: "tag warn", title: t.has_report ? "The report names no main: the best ex gross h0 expression with a cf run" : "No report yet: the best ex gross h0 expression" }, "inferred") : null) },
    { key: "spark", label: "ex · cf", nosort: true, title: "Cumulative gross h0 styled P&L of the main, by month; the shaded tail is cf", fmt: (t) => h("span", { "data-spark": t.main }) },
    ...METRIC_COLS,
    { key: "n_ex", label: "Expr.", title: "Expressions evaluated on ex (registered / with a cf run in the tooltip)", fmt: (t) => h("span", { title: `${t.n_ex} evaluated, ${t.n_registered ?? "?"} registered, ${t.n_cf} with a cf run` }, String(t.n_ex)) },
  ];
  const table = sortableTable(cols, items, R2.tsort, {
    onRow: (t) => t.main && r2Focus(t.main),
    rowClass: (t) => (R2.focus && R2.data.byName[R2.focus] && R2.data.byName[R2.focus].thesis === t.id ? "sel" : ""),
  });
  after.push(() => { for (const el of document.querySelectorAll("[data-spark]")) spark(el, d.spark[el.dataset.spark]); });
  return h("div", { class: "card" },
    h("div", { class: "map-controls" },
      h("div", { class: "toolbar-l" }, searchBox("Search theses, titles, mains"), h("span", { class: "hint" }, `${items.length} theses. Click a row to open its main.`)),
      famChips((f) => d.theses.filter((t) => t.family === f).length)),
    h("div", { style: "overflow-x:auto;margin-top:14px" }, table));
}

function r2Alphas() {
  const d = R2.data;
  const items = d.list.filter((a) => (!R2.fam || a.family === R2.fam) && (R2.role === "all" || a.role === R2.role) &&
    (!R2.cfOnly || a.cf_g0s != null) && matchQ(a)).sort(cmp(R2.asort.key, R2.asort.dir));
  const pages = Math.max(1, Math.ceil(items.length / PAGE));
  R2.page = Math.min(R2.page, pages - 1);
  const shown = items.slice(R2.page * PAGE, (R2.page + 1) * PAGE);
  const cols = [
    { key: "name", label: "Expression", left: true, cls: "nm", fmt: (a) => h("span", { title: a.name }, a.name) },
    { key: "thesis", label: "Thesis", left: true, fmt: (a) => a.thesis },
    { key: "role", label: "Role", left: true, fmt: (a) => h("span", { class: "role" + (a.role === "main" ? " role-main" : "") }, a.role) },
    ...METRIC_COLS, CF_NET,
  ];
  const table = sortableTable(cols, shown, R2.asort, { onRow: (a) => r2Focus(a.name), rowClass: (a) => (a.name === R2.focus ? "sel" : "") });
  const roles = h("div", { class: "segmented", role: "group", "aria-label": "Role" },
    ["all", ...ROLE_ORDER].map((r) => h("button", { class: R2.role === r ? "on" : "", onclick: () => { R2.role = r; R2.page = 0; renderR2($("#main")); } },
      r === "all" ? "All" : `${r} (${d.list.filter((a) => a.role === r).length})`)));
  const pager = h("div", { class: "pager" },
    h("span", {}, `${fmt.int(items.length)} expressions · page ${R2.page + 1} of ${pages}`),
    h("button", { disabled: R2.page === 0, onclick: () => { R2.page--; renderR2($("#main")); } }, "‹ Previous"),
    h("button", { disabled: R2.page >= pages - 1, onclick: () => { R2.page++; renderR2($("#main")); } }, "Next ›"));
  return h("div", { class: "card" },
    h("div", { class: "map-controls" },
      h("div", { class: "toolbar-l" }, searchBox("Search expressions or thesis ids"), roles,
        h("button", { class: "toggle" + (R2.cfOnly ? " on" : ""), onclick: () => { R2.cfOnly = !R2.cfOnly; R2.page = 0; renderR2($("#main")); } }, "With a cf run only")),
      famChips((f) => d.list.filter((a) => a.family === f).length),
      h("p", { class: "hint" }, "Main: the thesis's chosen expression. Runner-up: another expression with a cf run. Control: a benchmark the thesis is tested against. " +
        "Not tradable: reads the future, kept for reference only.")),
    h("div", { style: "overflow-x:auto;margin-top:14px" }, table), pager);
}

// --------------------------------------------------------------------------- correlations
function corrAt(i, j) { const c = R2.data.corr; return c.values[i * c.n + j]; }

function r2Corr(after) {
  const d = R2.data, c = d.corr;
  const order = R2.corrSet === "mains" ? c.order_mains : c.order_all;
  const seg = h("div", { class: "segmented", role: "group", "aria-label": "Which alphas" },
    h("button", { class: R2.corrSet === "mains" ? "on" : "", onclick: () => { R2.corrSet = "mains"; renderR2($("#main")); } }, `Mains (${c.order_mains.length})`),
    h("button", { class: R2.corrSet === "all" ? "on" : "", onclick: () => { R2.corrSet = "all"; renderR2($("#main")); } }, `Mains and runners-up (${c.order_all.length})`));
  // most correlated pairs across theses
  const pairs = [];
  for (let a = 0; a < order.length; a++) for (let b = a + 1; b < order.length; b++) {
    const i = order[a], j = order[b], v = corrAt(i, j);
    if (v == null) continue;
    const ni = c.names[i], nj = c.names[j];
    if (d.byName[ni].thesis === d.byName[nj].thesis) continue;
    pairs.push({ i, j, v });
  }
  pairs.sort((x, y) => Math.abs(y.v) - Math.abs(x.v));
  const top = pairs.slice(0, 20);
  const pairTable = h("table", { class: "list r2" },
    h("thead", {}, h("tr", {}, h("th", { class: "left" }, "Alpha"), h("th", { class: "left" }, "Alpha"), h("th", {}, "Correlation"))),
    h("tbody", {}, top.map((p) => h("tr", { tabindex: 0, onclick: () => r2Focus(c.names[p.i], [c.names[p.j]]) },
      h("td", { class: "left nm" }, h("b", {}, d.byName[c.names[p.i]].thesis + " "), h("span", { class: "muted" }, shortName(c.names[p.i]))),
      h("td", { class: "left nm" }, h("b", {}, d.byName[c.names[p.j]].thesis + " "), h("span", { class: "muted" }, shortName(c.names[p.j]))),
      h("td", {}, sr(p.v / 100))))));
  after.push(() => r2Heat($("#r2-heat"), order));
  return h("div", { style: "display:flex;flex-direction:column;gap:24px" },
    h("div", { class: "card" },
      h("div", { class: "toolbar" }, h("h2", {}, "How the alphas overlap"), seg),
      h("p", { class: "sub" }, `Correlation of daily ex gross h0 styled P&L (2012-21), pairwise over shared days; blank where two alphas have fewer than ${c.min_overlap} days both active. ` +
        "Ordered by average-linkage clustering, so blocks of blue are alphas making the same bet. Hover a cell; click it to chart the pair. Controls and the two non-tradable alphas are left out."),
      h("div", { class: "heat-wrap", id: "r2-heat" })),
    h("div", { class: "card" }, h("h2", {}, "Most correlated pairs from different theses"),
      h("p", { class: "sub" }, "By absolute correlation, in the set shown above. Click a pair to chart both."),
      h("div", { style: "overflow-x:auto" }, pairTable)));
}

const HEAT_COLORS = Array.from({ length: 201 }, (_, k) => diverging((k - 100) / 100));
function r2Heat(host, order) {
  const d = R2.data, c = d.corr, n = order.length;
  const labels = R2.corrSet === "mains";
  const lab = labels ? 52 : 8;
  const avail = Math.max(320, host.clientWidth - lab - 8);
  const cell = Math.max(2, Math.min(14, Math.floor(avail / n)));
  const size = cell * n, dpr = window.devicePixelRatio || 1;
  const cv = h("canvas", { class: "heat", width: (lab + size) * dpr, height: (lab + size) * dpr,
    style: `width:${lab + size}px;height:${lab + size}px`, role: "img", "aria-label": "Correlation heatmap" });
  const g = cv.getContext("2d");
  g.scale(dpr, dpr);
  g.fillStyle = "#121212"; g.fillRect(lab, lab, size, size);
  for (let a = 0; a < n; a++) for (let b = 0; b < n; b++) {
    const v = a === b ? null : corrAt(order[a], order[b]);
    if (v == null && a !== b) continue;
    g.fillStyle = a === b ? "#2a2a2a" : HEAT_COLORS[v + 100];
    g.fillRect(lab + b * cell, lab + a * cell, cell - (cell > 4 ? 1 : 0), cell - (cell > 4 ? 1 : 0));
  }
  if (labels && cell >= 7) {
    g.fillStyle = C.text2; g.font = `${Math.min(10, cell)}px system-ui, sans-serif`; g.textBaseline = "middle"; g.textAlign = "right";
    order.forEach((i, a) => g.fillText(d.byName[c.names[i]].thesis, lab - 4, lab + a * cell + cell / 2));
    g.save();
    order.forEach((i, b) => { g.save(); g.translate(lab + b * cell + cell / 2, lab - 4); g.rotate(-Math.PI / 2); g.textAlign = "left"; g.fillText(d.byName[c.names[i]].thesis, 0, 0); g.restore(); });
    g.restore();
  }
  const at = (e) => {
    const r = cv.getBoundingClientRect();
    const b = Math.floor((e.clientX - r.left - lab) / cell), a = Math.floor((e.clientY - r.top - lab) / cell);
    return a >= 0 && b >= 0 && a < n && b < n ? [order[a], order[b]] : null;
  };
  cv.addEventListener("mousemove", (e) => {
    const p = at(e);
    if (!p) { tip.hide(); return; }
    const [i, j] = p, v = corrAt(i, j), ai = d.byName[c.names[i]], aj = d.byName[c.names[j]];
    tip.el.classList.add("wide");
    tip.show(e, `<div class="t">${ai.thesis} × ${aj.thesis}</div>` +
      `<div class="muted" style="font-size:11px">${escapeHtml(ai.name)}<br>${escapeHtml(aj.name)}</div>` +
      tipRow("Correlation", i === j ? "1" : v == null ? "too little overlap" : fmt.n(v / 100)) +
      tipRow("ex gross h0", `${fmt.n(ai.g0s)} / ${fmt.n(aj.g0s)}`) + tipRow("cf gross h0", `${fmt.n(ai.cf_g0s)} / ${fmt.n(aj.cf_g0s)}`));
  });
  cv.addEventListener("mouseleave", () => tip.hide());
  cv.addEventListener("click", (e) => { const p = at(e); if (p) { tip.hide(); r2Focus(c.names[p[0]], p[0] === p[1] ? [] : [c.names[p[1]]]); } });
  const legend = h("div", { class: "legend", style: "margin-top:10px" },
    h("span", {}, h("i", { style: `background:${diverging(-1)};height:10px;width:10px` }), "−1"),
    h("span", {}, h("i", { style: `background:${diverging(0)};height:10px;width:10px` }), "0"),
    h("span", {}, h("i", { style: `background:${diverging(1)};height:10px;width:10px` }), "+1"),
    h("span", {}, h("i", { style: "background:#121212;height:10px;width:10px;border:1px solid #303030" }), "too little overlap"));
  host.replaceChildren(h("div", {}, cv, legend));
}

// --------------------------------------------------------------------------- detail
function r2Detail() {
  const d = R2.data, a = d.byName[R2.focus];
  if (!a) { R2.focus = null; return []; }
  const t = d.thesisOf[a.thesis] || {};
  const p = R2.cache[a.name];
  r2Fetch(a.name);
  for (const o of R2.overlay) r2Fetch(o);
  const head = h("div", { class: "card", id: "r2-detail" },
    h("div", { class: "detail-head" },
      h("div", {},
        h("h2", {}, a.name),
        h("div", { class: "pills" },
          h("span", { class: "pill" }, `${a.thesis}${t.title ? " · " + t.title : ""}`),
          h("span", { class: "pill" }, famLabel(a.family)),
          h("span", { class: "pill" }, a.role + (a.role === "main" && t.inferred ? " (inferred)" : "")),
          p && p.horizon ? h("span", { class: "pill" }, "Horizon " + p.horizon) : null,
          t.has_report ? h("a", { class: "pill", href: "/api/r2/report?id=" + encodeURIComponent(a.thesis), target: "_blank", rel: "noopener", title: t.report }, "Report ↗") : null),
        h("p", { class: "desc" }, p ? (p.description || "No description registered.") : "Loading…")),
      h("button", { class: "close", "aria-label": "Close", onclick: () => { R2.focus = null; R2.overlay = []; r2Hash(); renderR2($("#main")); } }, "×")),
    h("div", { class: "kgroup" }, "Exploration 2012-21"),
    h("div", { class: "kpis", style: "margin-top:8px" },
      kpi("Gross h0, styled", fmt.n(a.g0s), METRIC_COLS[0].title), kpi("Gross h0, plain", fmt.n(a.g0p), METRIC_COLS[1].title),
      kpi("Best gross", withHl(a.gb, a.gbh), METRIC_COLS[2].title), kpi("Net h0", fmt.n(a.n0), METRIC_COLS[3].title),
      kpi("Best net", withHl(a.nb, a.nbh), METRIC_COLS[4].title), kpi("Turnover / day", fmt.pct(a.to), METRIC_COLS[5].title),
      kpi("Holding", a.to ? `${Math.round(2 / a.to)} days` : "–", "2 / daily turnover at h0"), kpi("IC t", fmt.n(a.ict, 1), METRIC_COLS[6].title)),
    a.cf_g0s != null
      ? [h("div", { class: "kgroup" }, "Confirmation 2022-23"),
        h("div", { class: "kpis", style: "margin-top:8px" },
          kpi("Gross h0, styled", fmt.n(a.cf_g0s)), kpi("Gross h0, plain", fmt.n(a.cf_g0p)),
          kpi("Best gross", withHl(a.cf_gb, a.cf_gbh), "Half-life picked on cf itself: for information"),
          kpi("Net h0", fmt.n(a.cf_n0)), kpi("Turnover / day", fmt.pct(a.cf_to)))]
      : h("p", { class: "hint", style: "margin-top:12px" }, "No confirmation (cf) run for this expression."));

  // chart
  const multi = R2.overlay.length > 0;
  const toggles = h("div", { class: "filters" }, SERIES.map((sv, k) => h("button", {
    class: "toggle" + (R2.series[sv.key] ? " on" : ""), title: sv.title,
    onclick: () => {
      if (multi) { for (const x of SERIES) R2.series[x.key] = x.key === sv.key; } else R2.series[sv.key] = !R2.series[sv.key];
      if (!SERIES.some((x) => R2.series[x.key])) R2.series.gross_h0 = true;
      renderR2($("#main"));
    } }, multi ? null : h("i", { style: `background:${SLOTS[k]}` }), sv.label)));
  const overl = multi ? h("div", { class: "filters" }, h("span", { class: "hint" }, "Comparing:"),
    [R2.focus, ...R2.overlay].map((nm, k) => h("button", { class: "toggle on", title: nm, onclick: k ? () => r2ToggleOverlay(nm) : null },
      h("i", { style: `background:${SLOTS[k]}` }), `${d.byName[nm] ? d.byName[nm].thesis : ""} ${shortName(nm)}`, k ? h("span", { class: "x" }, "×") : null))) : null;
  const chart = h("div", { class: "card" },
    h("h2", {}, "Cumulative P&L"),
    h("p", { class: "sub" }, "Sum of daily returns at gross exposure 1, sampled weekly; cf continues from the end of ex (two separate evaluations). " +
      (multi ? "Comparing alphas shows one measure: pick it below. " : "Toggle the measures. ") +
      `Click expressions below, or correlated alphas, to compare up to ${MAX_LINES}.`),
    h("div", { class: "r2-chart-tools" }, toggles, overl),
    h("div", { id: "r2-chart" }));

  // the thesis's expressions and the correlated alphas
  const exprs = (d.byThesis[a.thesis] || []).slice().sort(cmp(R2.esort.key, R2.esort.dir));
  const ecols = [
    { key: "name", label: "Expression", left: true, cls: "nm", fmt: (x) => h("span", { title: x.name }, shortName(x.name)) },
    { key: "role", label: "Role", left: true, fmt: (x) => h("span", { class: "role" + (x.role === "main" ? " role-main" : "") }, x.role) },
    ...METRIC_COLS, CF_NET,
    { key: "open", label: "", nosort: true, fmt: (x) => x.name === R2.focus ? h("span", { class: "muted" }, "shown")
      : h("button", { class: "btn small", title: "Open this expression", onclick: (e) => { e.stopPropagation(); r2Focus(x.name); } }, "Open") },
  ];
  const etable = sortableTable(ecols, exprs, R2.esort, {
    onRow: (x) => r2ToggleOverlay(x.name),
    rowClass: (x) => (x.name === R2.focus ? "sel" : R2.overlay.includes(x.name) ? "on" : ""),
  });
  const rel = p && p.related ? p.related : null;
  const relTable = (items) => h("table", { class: "rel" }, h("tbody", {}, items.map((r) => h("tr", {
    class: R2.overlay.includes(r.name) ? "on" : "", title: r.name + " (click to compare)", onclick: () => r2ToggleOverlay(r.name) },
    h("td", {}, h("b", {}, r.thesis + " "), h("span", { class: "muted" }, shortName(r.name))), h("td", { class: "v" }, sr(r.corr))))));
  const exprCard = h("div", { class: "card" }, h("h2", {}, `${a.thesis}: all ${exprs.length} expressions`),
    h("p", { class: "sub" }, "Click a row to add it to the chart; Open makes it the subject of this panel."),
    h("div", { style: "overflow-x:auto;max-height:520px;overflow-y:auto" }, etable));
  const relCard = h("div", { class: "card" }, h("h2", {}, "Correlated alphas"),
    h("p", { class: "sub" }, "Daily ex gross h0 styled P&L against the correlation set (mains and runners-up, 2012-21). Click to compare."),
    rel ? h("div", { class: "two-even" },
      h("div", {}, h("div", { class: "rel-h" }, "Most correlated"), relTable(rel.top)),
      h("div", {}, h("div", { class: "rel-h" }, "Least correlated"), relTable(rel.bottom)))
      : h("p", { class: "muted" }, p && p.error ? "Error: " + p.error : "Loading…"));
  return [head, chart, exprCard, relCard];
}

function r2DrawDetail() {
  const host = $("#r2-chart");
  if (!host) return;
  const names = [R2.focus, ...R2.overlay];
  if (!R2.cache[R2.focus]) { host.replaceChildren(h("p", { class: "muted" }, "Loading P&L…")); return; }
  if (R2.cache[R2.focus].error) { host.replaceChildren(h("p", { class: "error" }, R2.cache[R2.focus].error)); return; }
  const lines = [];
  const wins = (p) => ["ex", "cf"].filter((w) => p.windows[w]);
  if (R2.overlay.length) {
    const key = (SERIES.find((x) => R2.series[x.key]) || SERIES[0]).key;
    const label = SERIES.find((x) => x.key === key).label;
    names.forEach((nm, k) => {
      const p = R2.cache[nm];
      if (!p || p.error) return;
      const pts = wins(p).flatMap((w) => p.windows[w].dates.map((dt, i) => [dt, p.windows[w].series[key] ? p.windows[w].series[key][i] : null]));
      lines.push({ name: `${R2.data.byName[nm] ? R2.data.byName[nm].thesis : ""} ${shortName(nm)}`, sub: label, color: SLOTS[k], pts,
        sharpe: wins(p).map((w) => `${w} ${fmt.n(p.windows[w].sharpe[key])}`).join(", ") });
    });
  } else {
    const p = R2.cache[R2.focus];
    SERIES.forEach((sv, k) => {
      if (!R2.series[sv.key]) return;
      const pts = wins(p).flatMap((w) => p.windows[w].series[sv.key] ? p.windows[w].dates.map((dt, i) => [dt, p.windows[w].series[sv.key][i]]) : []);
      if (!pts.length) return;
      const label = sv.key === "net_best_ex" ? `Net h${p.nbh}` : sv.label;
      lines.push({ name: label, color: SLOTS[k], pts, sharpe: wins(p).map((w) => `${w} ${fmt.n(p.windows[w].sharpe[sv.key])}`).join(", ") });
    });
  }
  timeChart(host, lines);
}

// a time-axis line chart: ex and cf on one axis, cf shaded and labelled
function timeChart(host, lines) {
  const W = Math.max(360, host.clientWidth), H = 340;
  const m = { l: 52, r: 16, t: 22, b: 26 };
  const T = (dt) => Date.parse(dt + "T00:00:00Z");
  const all = lines.flatMap((l) => l.pts);
  if (!all.length) { host.replaceChildren(h("p", { class: "muted" }, "No P&L stored for this measure.")); return; }
  const t0 = Math.min(...all.map((p) => T(p[0]))), t1 = Math.max(...all.map((p) => T(p[0])));
  const vals = all.map((p) => p[1]).filter((v) => v != null);
  let lo = Math.min(0, ...vals), hi = Math.max(0, ...vals);
  const pad = (hi - lo) * 0.06 || 0.01; lo -= pad; hi += pad;
  const X = (t) => m.l + ((t - t0) / (t1 - t0 || 1)) * (W - m.l - m.r);
  const Y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * (H - m.t - m.b);
  const svg = s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, role: "img", "aria-label": "Cumulative P&L: " + lines.map((l) => l.name).join(", ") });
  const cf0 = T(R2.data.windows.cf[0]);
  if (t1 > cf0) {
    svg.append(s("rect", { x: X(Math.max(cf0, t0)), y: m.t - 18, width: X(t1) - X(Math.max(cf0, t0)) + m.r, height: H - m.b - m.t + 18, fill: "rgba(255,255,255,0.05)" }));
    svg.append(svgText(X(Math.max(cf0, t0)) + 6, m.t - 6, "confirmation 2022-23"));
  }
  if (t0 < cf0) svg.append(svgText(m.l + 4, m.t - 6, "exploration 2012-21"));
  const g = s("g", { class: "grid" });
  for (const v of niceTicks(lo, hi, 5)) {
    g.append(s("line", { x1: m.l, x2: W - m.r, y1: Y(v), y2: Y(v) }));
    svg.append(svgText(m.l - 8, Y(v) + 4, fmt.pct(v, 0), { "text-anchor": "end" }));
  }
  svg.append(g, s("line", { class: "axis", x1: m.l, x2: W - m.r, y1: Y(0), y2: Y(0) }));
  const y0 = new Date(t0).getUTCFullYear(), y1 = new Date(t1).getUTCFullYear();
  const stepY = (W - m.l - m.r) / Math.max(1, y1 - y0) < 44 ? 2 : 1;
  for (let y = y0 + 1; y <= y1; y += stepY) {
    const x = X(Date.UTC(y, 0, 1));
    svg.append(svgText(x, H - 8, String(y), { "text-anchor": "middle" }));
  }
  for (const l of lines) {
    let dd = "", pen = false;
    for (const [dt, v] of l.pts) {
      if (v == null) { pen = false; continue; }
      dd += (pen ? "L" : "M") + X(T(dt)).toFixed(1) + "," + Y(v).toFixed(1); pen = true;
    }
    svg.append(s("path", { d: dd, fill: "none", stroke: l.color, "stroke-width": 2, "stroke-linejoin": "round", "stroke-linecap": "round" }));
  }
  // legend above the chart, with each line's Sharpe per window
  const legend = h("div", { class: "legend", style: "flex-wrap:wrap" }, lines.map((l) =>
    h("span", { title: l.sub || "" }, h("i", { style: `background:${l.color}` }), `${l.name}`, h("span", { class: "muted" }, ` (Sharpe ${l.sharpe})`))));
  const cross = s("line", { x1: 0, x2: 0, y1: m.t, y2: H - m.b, stroke: C.axis, opacity: 0 });
  const dots = lines.map((l) => s("circle", { r: 4.5, fill: l.color, stroke: C.surface, "stroke-width": 2, opacity: 0 }));
  svg.append(cross, ...dots);
  const ts = lines.map((l) => l.pts.map((p) => T(p[0])));
  const nearest = (arr, t) => { let a = 0, b = arr.length - 1; while (b - a > 1) { const c = (a + b) >> 1; if (arr[c] < t) a = c; else b = c; } return Math.abs(arr[a] - t) <= Math.abs(arr[b] - t) ? a : b; };
  const hit = s("rect", { x: m.l, y: m.t, width: W - m.l - m.r, height: H - m.t - m.b, fill: "transparent" });
  hit.addEventListener("mousemove", (e) => {
    const r = svg.getBoundingClientRect();
    const t = t0 + ((e.clientX - r.left - m.l) / (W - m.l - m.r)) * (t1 - t0);
    let html = "", x = null;
    lines.forEach((l, k) => {
      if (!l.pts.length) return;
      const i = nearest(ts[k], t), [dt, v] = l.pts[i];
      if (x == null) { x = X(T(dt)); html = `<div class="t">Week of ${fmt.date(dt)}${T(dt) >= cf0 ? " · cf" : ""}</div>`; }
      if (v == null) { dots[k].setAttribute("opacity", 0); return; }
      dots[k].setAttribute("cx", X(T(dt))); dots[k].setAttribute("cy", Y(v)); dots[k].setAttribute("opacity", 1);
      html += tipRow(escapeHtml(l.name), fmt.pct(v, 1), l.color);
    });
    cross.setAttribute("x1", x); cross.setAttribute("x2", x); cross.setAttribute("opacity", 1);
    tip.el.classList.add("wide");
    tip.show(e, html);
  });
  hit.addEventListener("mouseleave", () => { cross.setAttribute("opacity", 0); dots.forEach((d) => d.setAttribute("opacity", 0)); tip.hide(); });
  svg.append(hit);
  host.replaceChildren(legend, svg);
}

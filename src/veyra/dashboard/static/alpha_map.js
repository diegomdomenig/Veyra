"use strict";
// Alpha map: every daily alpha idea, grouped by the data it is built on, with its thesis on hover.
// Uses the helpers in app.js (h, $, fmt, tip, hexToOklab, oklabToHex). Data: GET /api/alpha-map.

const M = {
  data: null, loading: false, error: null,
  view: "map",        // map | matrix | table
  colour: "none",     // none | sharpe
  focus: null,        // a data key: light up every idea that uses it
  q: "",              // search text
  pinned: null,       // idea name shown in the detail card
  sort: { key: "name", dir: 1 },
};

// Upper end of the stated holding horizon, in days, sorted into three bands.
const BANDS = [
  { key: "fast", label: "Fast", note: "up to 10 days", max: 10 },
  { key: "medium", label: "Medium", note: "two weeks to three months", max: 93 },
  { key: "slow", label: "Slow", note: "over three months", max: Infinity },
];
const UNIT_DAYS = { d: 1, w: 7, m: 31, y: 365 };
function horizonDays(hz) {
  const m = String(hz || "").replace(/\(.*?\)/g, "").trim().match(/(\d+(?:\.\d+)?)\s*([dwmy])$/i);
  return m ? Number(m[1]) * UNIT_DAYS[m[2].toLowerCase()] : null;
}
function band(hz) {
  const d = horizonDays(hz);
  return d == null ? null : BANDS.find((b) => d <= b.max).key;
}

// Old gross Sharpe (best variant) in five steps of the dashboard's diverging palette.
const SHARPE_BINS = [
  { max: -0.3, color: "#eb6263", label: "below −0.3" },
  { max: 0, color: "#933a3b", label: "−0.3 to 0" },
  { max: 0.3, color: "#383838", label: "0 to 0.3" },
  { max: 0.8, color: "#1d5fb5", label: "0.3 to 0.8" },
  { max: Infinity, color: "#6aabf1", label: "0.8 and above" },
];
const sharpeColour = (v) => (v == null ? null : SHARPE_BINS.find((b) => v < b.max || b.max === Infinity).color);

const short = (name) => name.replace(/^dx_/, "");
const dataLabel = (k) => (M.byKey[k] || { label: k }).label;

function prep(d) {
  M.byKey = Object.fromEntries(d.data.map((x) => [x.key, x]));
  for (const i of d.ideas) {
    i.band = band(i.horizon);
    i.hay = [i.name, i.title, i.thesis, i.description, i.idea, i.file].join(" ").toLowerCase();
  }
  return d;
}

function matches(i) {
  if (M.focus && !i.data.includes(M.focus)) return false;
  if (M.q && !M.q.split(/\s+/).every((w) => i.hay.includes(w))) return false;
  return true;
}

// --------------------------------------------------------------------------- tooltip
function ideaTip(i, full = false) {
  const box = h("div", { class: "atip" });
  box.append(h("div", { class: "atip-name" }, i.name));
  if (i.title) box.append(h("div", { class: "atip-title" }, i.title));
  let th = i.thesis || i.description || "";
  if (!full && th.length > 360) th = th.slice(0, 340).replace(/\s+\S*$/, "") + " …";
  if (th) box.append(h("p", { class: "atip-thesis" }, th));
  const dl = h("dl", { class: "atip-facts" });
  const row = (k, v) => v && dl.append(h("dt", {}, k), h("dd", {}, v));
  row("Data", i.data.map(dataLabel).join(", "));
  row("Horizon", i.horizon || "not stated");
  row("Variants", String(i.variants.length) + (i.in_strategy.length ? `, ${i.in_strategy.length} used in a strategy` : ""));
  if (i.old) row("Old result", `best gross Sharpe ${fmt.n(i.old.gross_best)}, median ${fmt.n(i.old.gross_median)}, best net ${fmt.n(i.old.net_best)}`);
  box.append(dl);
  if (i.old) box.append(h("div", { class: "atip-note" }, M.data.old_label));
  if (!full) box.append(h("div", { class: "atip-note" }, "Click for the full detail."));
  return box;
}
function bindTip(el, i) {
  el.addEventListener("mousemove", (e) => { tip.el.classList.add("wide"); tip.show(e, ideaTip(i)); });
  el.addEventListener("mouseleave", () => tip.hide());
  el.addEventListener("focus", () => {
    const r = el.getBoundingClientRect();
    tip.el.classList.add("wide");
    tip.show({ clientX: r.left, clientY: r.bottom }, ideaTip(i));
  });
  el.addEventListener("blur", () => tip.hide());
  el.addEventListener("click", () => { tip.hide(); M.pinned = M.pinned === i.name ? null : i.name; renderMap($("#main")); });
}

// --------------------------------------------------------------------------- pieces
function chip(i) {
  const on = matches(i);
  const sw = M.colour === "sharpe" ? sharpeColour(i.old && i.old.gross_best) : null;
  const el = h("button", {
    type: "button",
    class: "chip" + (on ? "" : " dim") + (M.pinned === i.name ? " pinned" : ""),
    "aria-label": `${i.name}: ${i.title || i.description || ""}`,
  },
  M.colour === "sharpe" ? h("i", { class: "chip-sw", style: `background:${sw || "transparent"}` }) : null,
  short(i.name),
  i.in_strategy.length ? h("span", { class: "chip-star", title: "used in a strategy" }, "★") : null);
  bindTip(el, i);
  return el;
}

function controls() {
  const seg = (opts, cur, set) => h("div", { class: "segmented", role: "group" },
    opts.map(([k, label]) => h("button", { type: "button", class: k === cur ? "on" : "", "aria-pressed": String(k === cur),
      onclick: () => { set(k); renderMap($("#main")); } }, label)));
  const search = h("input", {
    class: "search", type: "search", placeholder: "Search names and theses", value: M.q,
    "aria-label": "Search alphas",
  });
  search.addEventListener("input", () => {
    const pos = search.selectionStart;
    M.q = search.value.trim().toLowerCase();
    renderMap($("#main"));
    const again = $(".search"); again.focus(); again.setSelectionRange(pos, pos);
  });
  const counts = {};
  for (const i of M.data.ideas) for (const k of i.data) counts[k] = (counts[k] || 0) + 1;
  const filters = h("div", { class: "filters", role: "group", "aria-label": "Data source" },
    h("button", { type: "button", class: "fchip" + (M.focus ? "" : " on"), onclick: () => { M.focus = null; renderMap($("#main")); } }, "All data"),
    M.data.data.filter((d) => counts[d.key]).map((d) => {
      const b = h("button", { type: "button", class: "fchip" + (M.focus === d.key ? " on" : ""), "aria-pressed": String(M.focus === d.key),
        onclick: () => { M.focus = M.focus === d.key ? null : d.key; renderMap($("#main")); } },
      d.label, h("span", { class: "fchip-n" }, String(counts[d.key])));
      b.addEventListener("mousemove", (e) => tip.show(e, h("div", {}, d.about)));
      b.addEventListener("mouseleave", () => tip.hide());
      return b;
    }));
  const legend = M.colour === "sharpe"
    ? h("div", { class: "legend sharpe-legend" }, h("span", { class: "muted" }, "Best variant's gross Sharpe, " + M.data.old_label + ":"),
      SHARPE_BINS.map((b) => h("span", {}, h("i", { class: "sq", style: `background:${b.color}` }), b.label)),
      h("span", {}, h("i", { class: "sq", style: "background:transparent;border:1px dashed var(--axis)" }), "no result"))
    : null;
  return h("div", { class: "map-controls" },
    h("div", { class: "toolbar" },
      h("div", { class: "toolbar-l" },
        seg([["map", "Map"], ["matrix", "Matrix"], ["table", "Table"]], M.view, (k) => (M.view = k)),
        search),
      h("div", { class: "toolbar-l" }, h("span", { class: "hint" }, "Colour"),
        seg([["none", "None"], ["sharpe", "Old Sharpe"]], M.colour, (k) => (M.colour = k)))),
    filters, legend);
}

function detail() {
  const i = M.data.ideas.find((x) => x.name === M.pinned);
  if (!i) return null;
  const close = h("button", { type: "button", class: "close", "aria-label": "Close", onclick: () => { M.pinned = null; renderMap($("#main")); } }, "×");
  const pills = h("div", { class: "pills" },
    i.data.map((k) => h("span", { class: "pill" }, dataLabel(k))),
    h("span", { class: "pill" }, "Horizon " + (i.horizon || "not stated")),
    i.idea ? h("span", { class: "pill" }, "Idea " + i.idea) : null,
    i.in_strategy.length ? h("span", { class: "pill" }, "★ in a strategy") : null);
  const body = [h("div", { class: "detail-head" }, h("div", {},
    h("h2", {}, i.name), i.title ? h("div", { class: "muted" }, i.title) : null, pills), close)];
  if (i.thesis) body.push(h("h3", { class: "dh" }, "Thesis"), h("p", { class: "desc" }, i.thesis));
  if (i.description) body.push(h("h3", { class: "dh" }, "What it computes"), h("p", { class: "desc" }, i.description));
  if (i.old) {
    body.push(h("h3", { class: "dh" }, "Old result"), h("p", { class: "desc" },
      `Best gross Sharpe ${fmt.n(i.old.gross_best)} (${i.old.best_variant}), median over ${i.old.n} variants ${fmt.n(i.old.gross_median)}, ` +
      `best net ${fmt.n(i.old.net_best)}. Universe and window: ${M.data.old_label}. Not yet run on the top 2000.`));
  }
  const vars = h("details", { class: "more" }, h("summary", {}, `${i.variants.length} variants, defined in ${i.file || "?"}`),
    h("ul", { class: "vars" }, i.variants.map((v) => h("li", {}, v + (i.in_strategy.includes(v) ? "  ★" : "")))));
  body.push(vars);
  return h("div", { class: "card detail" }, body);
}

// --------------------------------------------------------------------------- views
function viewMap() {
  const groups = M.data.data.map((d) => ({ d, ideas: M.data.ideas.filter((i) => i.data[0] === d.key) }))
    .filter((g) => g.ideas.length);
  if (M.focus || M.q) { // groups with matches first, the filtered source's own group leading
    const score = (g) => (g.d.key === M.focus ? 1e6 : 0) + g.ideas.filter(matches).length;
    groups.sort((x, y) => score(y) - score(x));
  }
  return h("div", { class: "map-grid" }, groups.map(({ d, ideas }) => {
    const lit = ideas.filter(matches).length;
    const others = M.focus === d.key
      ? M.data.ideas.filter((i) => i.data[0] !== d.key && i.data.includes(d.key)).length : 0;
    const rows = [...BANDS, { key: null, label: "Unstated", note: "" }].map((b) => {
      const xs = ideas.filter((i) => i.band === b.key).sort((a, c) => a.name.localeCompare(c.name));
      if (!xs.length) return null;
      return h("div", { class: "band" },
        h("div", { class: "band-l" }, h("span", {}, b.label), h("span", { class: "muted" }, String(xs.length))),
        h("div", { class: "chips" }, xs.map(chip)));
    });
    return h("section", { class: "card map-card" + (lit ? "" : " faded") },
      h("div", { class: "ds-head" }, h("h3", {}, d.label),
        h("span", { class: "ds-range" }, (lit === ideas.length ? "" : `${lit} of `) + `${ideas.length} ideas`)),
      h("p", { class: "about" }, d.about),
      others ? h("p", { class: "hint" }, `${others} more ideas use this as a secondary input; they are lit in the other groups.`) : null,
      rows);
  }));
}

function viewMatrix() {
  const ideas = M.data.ideas.filter(matches); // with a data filter on: what that source is combined with
  const cols = [...BANDS.map((b) => ({ key: b.key, label: b.label, note: b.note })),
    { key: "main", label: "As main source", note: "ideas whose first input is this" },
    { key: "all", label: "Any use", note: "all horizons" }];
  const cell = (d, c) => ideas.filter((i) => i.data.includes(d.key) &&
    (c.key === "all" ? true : c.key === "main" ? i.data[0] === d.key : i.band === c.key));
  const max = Math.max(1, ...M.data.data.flatMap((d) => cols.slice(0, 3).map((c) => cell(d, c).length)));
  const lo = hexToOklab("#202020"), hi = hexToOklab("#6aabf1");
  const shade = (n, cap) => oklabToHex(lo.map((v, j) => v + (hi[j] - v) * Math.sqrt(n / cap)));
  const capAll = Math.max(1, ...M.data.data.map((d) => cell(d, cols[4]).length));
  const t = h("table", { class: "matrix" },
    h("thead", {}, h("tr", {}, h("th", { class: "left" }, "Data source"), cols.map((c) => h("th", { title: c.note }, c.label)))),
    h("tbody", {}, M.data.data.map((d) => {
      const tr = h("tr", {}, h("th", { class: "left", scope: "row" }, d.label));
      for (const c of cols) {
        const xs = cell(d, c);
        const cap = c.key === "all" || c.key === "main" ? capAll : max;
        const t01 = xs.length / cap;
        const td = h("td", { tabindex: xs.length ? "0" : null,
          style: xs.length ? `background:${shade(xs.length, cap)};color:${t01 > 0.45 ? "#191919" : "var(--text)"}` : "" },
        xs.length ? String(xs.length) : "");
        if (xs.length) {
          const show = (e) => {
            const names = xs.map((i) => short(i.name)).sort();
            tip.el.classList.add("wide");
            tip.show(e, h("div", {}, h("div", { class: "atip-name" }, `${xs.length} ideas · ${d.label} · ${c.label}`),
              h("p", { class: "atip-thesis" }, names.slice(0, 40).join(", ") + (names.length > 40 ? ` and ${names.length - 40} more` : "")),
              h("div", { class: "atip-note" }, "Click to see them on the map.")));
          };
          td.addEventListener("mousemove", show);
          td.addEventListener("mouseleave", () => tip.hide());
          td.addEventListener("focus", () => { const r = td.getBoundingClientRect(); show({ clientX: r.left, clientY: r.bottom }); });
          td.addEventListener("blur", () => tip.hide());
          td.addEventListener("click", () => { tip.hide(); M.focus = d.key; M.view = "map"; renderMap($("#main")); });
        }
        tr.append(td);
      }
      return tr;
    })));
  return h("div", { class: "card" }, h("h2", {}, "Ideas by data source and horizon"),
    h("p", { class: "sub" }, "Counts of ideas using each source. One idea can use several sources, so rows overlap. " +
      "Horizon columns share one shade scale; the last two share another." +
      (M.focus ? ` Filtered to ideas using ${dataLabel(M.focus)}: the other rows show what it is combined with.` : "")), t);
}

function viewTable() {
  const cols = [
    ["name", "Alpha", (i) => i.name, "left"],
    ["title", "What it tests", (i) => i.title || i.description || "", "left"],
    ["data", "Data", (i) => i.data.map(dataLabel).join(", "), "left"],
    ["horizon", "Horizon", (i) => horizonDays(i.horizon) ?? 1e9, ""],
    ["variants", "Variants", (i) => i.variants.length, ""],
    ["sharpe", "Old best gross", (i) => (i.old ? i.old.gross_best : -1e9), ""],
  ];
  const key = cols.find((c) => c[0] === M.sort.key) || cols[0];
  const rows = M.data.ideas.filter(matches).slice().sort((a, b) => {
    const x = key[2](a), y = key[2](b);
    return (typeof x === "number" ? x - y : String(x).localeCompare(String(y))) * M.sort.dir;
  });
  const th = (c) => h("th", { class: (c[3] || "") + (M.sort.key === c[0] ? " sorted" : ""),
    onclick: () => { M.sort = { key: c[0], dir: M.sort.key === c[0] ? -M.sort.dir : (c[0] === "sharpe" ? -1 : 1) }; renderMap($("#main")); } },
  c[1] + (M.sort.key === c[0] ? (M.sort.dir > 0 ? " ↑" : " ↓") : ""));
  const body = h("tbody", {}, rows.map((i) => {
    const tr = h("tr", { tabindex: "0", class: M.pinned === i.name ? "sel" : "" },
      h("td", { class: "left" }, h("span", { class: "name" }, short(i.name)), i.in_strategy.length ? " ★" : ""),
      h("td", { class: "left wrap" }, i.title || i.description || ""),
      h("td", { class: "left wrap muted" }, i.data.map(dataLabel).join(", ")),
      h("td", {}, i.horizon || "–"),
      h("td", {}, String(i.variants.length)),
      h("td", {}, i.old ? fmt.n(i.old.gross_best) : "–"));
    bindTip(tr, i);
    tr.addEventListener("keydown", (e) => { if (e.key === "Enter") tr.click(); });
    return tr;
  }));
  return h("div", { class: "card" },
    h("p", { class: "sub" }, `${rows.length} ideas. “Old best gross” is the best variant's gross Sharpe, ${M.data.old_label}.`),
    h("table", { class: "list amap-table" }, h("thead", {}, h("tr", {}, cols.map(th))), body));
}

// --------------------------------------------------------------------------- page
async function loadMap() {
  M.loading = true;
  try {
    const r = await fetch("/api/alpha-map");
    const j = await r.json();
    if (!r.ok || j.error) throw new Error(j.error || r.statusText);
    M.data = prep(j); M.error = null;
  } catch (e) {
    M.error = String(e.message || e);
  } finally {
    M.loading = false;
    if (S.tab === "map") renderMap($("#main"));
  }
}

function renderMap(main) {
  if (!M.data) {
    main.replaceChildren(h("div", { class: "page" }, M.error
      ? h("p", { class: "error" }, "Could not load the alpha map: " + M.error)
      : h("p", { class: "empty" }, "Loading the alpha map…")));
    if (!M.loading && !M.error) loadMap();
    return;
  }
  const d = M.data;
  $("#count-map").textContent = d.ideas.length;
  const nData = new Set(d.ideas.flatMap((i) => i.data)).size;
  const nStrat = d.ideas.filter((i) => i.in_strategy.length).length;
  const scrollY = window.scrollY;
  const head = h("div", { class: "page-head" }, h("h1", {}, "Alpha map"),
    h("p", {}, `${d.ideas.length} daily alpha ideas (${fmt.int(d.n_alphas)} variants) over ${nData} data sources, grouped by their main input ` +
      `and holding horizon. Hover an idea for its thesis; click it for the full detail. ★ marks ideas with a variant ${d.strategy_note}.`),
    h("p", { class: "hint" }, `${nStrat} ideas are in a strategy. Results on the top 2000 for 2012-2023 are not in yet; the only scores shown are the old ones (${d.old_label}).`));
  const views = { map: viewMap, matrix: viewMatrix, table: viewTable };
  main.replaceChildren(h("div", { class: "page" }, head, controls(), detail(), views[M.view]()));
  window.scrollTo(0, scrollY);
}

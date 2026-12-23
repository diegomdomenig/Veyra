"use strict";
// Intraday strategy: 15 trades in one $1M book, 2012-2026. Uses the helpers of app.js and s1.js.
// Data: GET /api/ib/snapshot (veyra.dashboard.ib).

const IB = {
  data: null, loading: false, error: null,
  key: "tilt",       // tilt | vol | equal
  range: "all",      // all | is | cf | ho
  avg: 21,           // activity charts: trailing mean over this many sessions
  alpha: "L-04", sort: "ret", desc: true,
};
const IB_RANGES = [["all", "All 2012-26"], ["is", "2012-21"], ["cf", "2022-23"], ["ho", "2024-26"]];
const IB_SPAN = { is: ["2012", "2022"], cf: ["2022", "2024"], ho: ["2024", "2100"], all: ["2012", "2100"] };
const IBO = { holdout: "2024-01-01", mark: "2024-26" }; // the shaded years of every chart

async function ibLoad() {
  IB.loading = true;
  try {
    const r = await fetch("/api/ib/snapshot");
    const j = await r.json();
    if (!r.ok || j.error) throw new Error(j.error || r.statusText);
    IB.data = j; IB.error = null;
  } catch (e) {
    IB.error = String(e.message || e);
  } finally {
    IB.loading = false;
    if (S.tab === "ib") renderIB($("#main"));
  }
}
function ibRoute(parts) {
  if (["tilt", "vol", "equal"].includes(parts[0])) IB.key = parts[0];
  if (IB_SPAN[parts[1]]) IB.range = parts[1];
  if (parts[2]) IB.alpha = decodeURIComponent(parts[2]);
}
function ibHash() { history.replaceState(null, "", `#ib/${IB.key}/${IB.range}/${encodeURIComponent(IB.alpha)}`); }

const ibMoney = (v) => (v == null || !isFinite(v) ? "–" : (v < 0 ? "−$" : "$") + (Math.abs(v) >= 1e6 ? fmt.n(Math.abs(v) / 1e6, dec(v / 1e6) > 2 ? 2 : dec(v / 1e6)) + "M"
  : Math.abs(v) >= 1e4 ? fmt.int(Math.abs(v) / 1e3) + "k" : Math.abs(v) >= 1e3 ? fmt.n(Math.abs(v) / 1e3, 1) + "k" : fmt.int(Math.abs(v))));
const ibBounds = (dates) => {
  const [a, b] = IB_SPAN[IB.range];
  const i = dates.findIndex((d) => d >= a), j = dates.findIndex((d) => d >= b);
  return [i < 0 ? dates.length : i, j < 0 ? dates.length : j];
};
const neg = (v) => (v != null && v < 0 ? "neg" : "");

function renderIB(main) {
  if (!IB.data) {
    main.replaceChildren(h("div", { class: "page" }, IB.error
      ? h("div", { class: "card" }, h("h2", {}, "Intraday strategy"), h("p", { class: "error" }, "Could not load the strategy: " + IB.error))
      : h("p", { class: "empty" }, "Loading the intraday strategy…")));
    if (!IB.loading && !IB.error) ibLoad();
    return;
  }
  const D = IB.data, K = D.capital;
  const st = D.strategies.find((x) => x.key === IB.key) || D.strategies[0];
  if (!st.alphas.some((r) => r.trade === IB.alpha)) IB.alpha = st.alphas[0].trade;
  const [i0, i1] = ibBounds(st.daily.date);
  const x = Object.fromEntries(Object.entries(st.daily).map(([k, v]) => [k, v.slice(i0, i1)]));
  const P = st.stats[IB.range] || {};
  const rangeLabel = Object.fromEntries(IB_RANGES)[IB.range];
  $("#count-ib").textContent = st.alphas.length;
  $("#built").textContent = "Strategy data to " + fmt.date(D.last);
  const scrollY = window.scrollY;

  const head = h("div", { class: "page-head" },
    h("h1", {}, "Intraday strategy"),
    h("p", {}, `${st.alphas.length} intraday alphas in one book of ${ibMoney(K)}. Backtest, ${fmt.date(D.first)} to ${fmt.date(D.last)}.`),
    h("p", { class: "r2-note", html:
      "<b>How it trades.</b> Each alpha waits for its own trigger, buys or shorts the stock, hedges with a sector fund and leaves by a fixed rule, mostly the same day. " +
      "A position is $25k, less in volatile stocks, times its alpha's weight: every quarter alphas that did better over the last two years get more, up to double. " +
      "Open stock positions never exceed the capital; when more is asked for, all orders of that minute shrink alike. <b>Net</b> is after modelled spread, price impact, borrow and hedge costs." }),
    h("p", { class: "r2-note", html:
      "<b>How far to trust it.</b> The alphas were found on 2012-21 and chosen on 2022-23. Seven of the first 22 were removed after looking at 2024-26, so no period here is an untouched test. " +
      "The insider alphas (EV110, EV111) have no data after 1 October 2026." }));
  const seg = (items, cur, set) => h("div", { class: "segmented", role: "group" },
    ...items.map(([k, label]) => h("button", { class: cur === k ? "on" : "", onclick: () => { set(k); ibHash(); renderIB(main); } }, label)));
  const bar = h("div", { class: "r2-views" },
    seg(IB_RANGES, IB.range, (k) => { IB.range = k; }),
    h("div", { class: "toolbar-l" }, h("span", { class: "hint" }, "Position size"),
      seg(D.strategies.map((t) => [t.key, t.label]), st.key, (k) => { IB.key = k; })));

  const tiles = h("div", { class: "tiles", style: "grid-template-columns:repeat(auto-fit,minmax(max(190px,22%),1fr))" },
    tile("Net Sharpe", fmt.n(P.sr_net), `gross ${fmt.n(P.sr_gross)}`),
    tile("Net return a year", fmt.pct(P.ret_net), `${ibMoney(P.ret_net * K)}; gross ${fmt.pct(P.ret_gross)}`),
    tile("Max drawdown", fmt.pct(P.mdd), `longest below a peak ${fmt.int(P.under)} sessions`),
    tile("Volatility a year", fmt.pct(P.vol), `best day ${fmt.pct(P.best)}, worst ${fmt.pct(P.worst)}`),
    tile("Days with a profit", fmt.pct(P.hit, 0), `of ${fmt.int(P.days)} sessions, net`),
    tile("Trades a day", fmt.int(P.trades), `${fmt.int(P.n_long)} long, ${fmt.int(P.n_short)} short; busiest day ${fmt.int(P.trades_max)}`),
    tile("Stocks traded a day", fmt.int(P.names), `from ${fmt.n(P.alphas, 1)} alphas; ${fmt.n(P.etfs, 1)} ETFs as hedges`),
    tile("Average order", ibMoney(P.order_mean), `${ibMoney(P.p50)} on the median day; smaller on busy days`),
    tile("Turnover a day", fmt.pct(P.turnover, 0), `of capital, buys plus sells; hedges ${fmt.pct(P.hedge_turnover, 0)} more`),
    tile("Capital in use", fmt.pct(P.peak, 0), `average of each day's highest; ${fmt.pct(P.overnight, 0)} entered to hold overnight`),
    tile("Costs a year", fmt.pct(P.cost_ann), `${fmt.n(P.bp_cost, 1)} bp per $ traded, of ${fmt.n(P.bp_gross, 1)} bp earned`),
    tile("Beta to the S&P 500", fmt.n(P.beta), `correlation ${fmt.n(P.corr_spy)}`));

  const card = (title, sub, id, extra = null) => h("div", { class: "card" },
    h("div", { class: "r2-chart-tools" }, h("div", {}, h("h2", {}, title), sub ? h("p", { class: "sub", style: "margin:0" }, sub) : null), extra),
    h("div", { id: "leg-" + id }), h("div", { id }));
  const pair = (...cards) => h("div", { class: "two-even" }, ...cards);
  const avgSeg = h("div", { class: "segmented", role: "group", "aria-label": "Averaging" },
    ...[[1, "Daily"], [21, "21-day mean"], [63, "63-day mean"]].map(([k, label]) =>
      h("button", { class: IB.avg === k ? "on" : "", onclick: () => { IB.avg = k; renderIB(main); } }, label)));

  main.replaceChildren(h("div", { class: "page" }, head, bar,
    h("div", { class: "section-title" }, `${st.label} · ${rangeLabel}`), tiles,
    card("Profit and loss", `Cumulative dollars on ${ibMoney(K)}, not compounded: $10k is 1% of capital.`, "ib-cum"),
    pair(card("Drawdown, net", "Fall of the cumulative net profit from its last peak, in percent of capital.", "ib-dd"),
      card("Rolling 1-year Sharpe", "Trailing 252 sessions.", "ib-roll")),
    ibAlphas(D, st, main, i0, i1),
    card("Stocks and trades a day", "Different stocks entered each session, and the long and short trades (orders of $100 or more).", "ib-names", avgSeg),
    pair(card("Turnover", "Stocks bought plus sold, and the ETF hedges, as a share of capital. The averaging above applies.", "ib-to"),
      card("Capital in use", "Highest share of capital in open positions during the day, and the part entered to be held overnight.", "ib-peak")),
    pair(card("Order size", "Median and 90th percentile order. $25k is the limit for one alpha in one stock.", "ib-size"),
      card("Concentration", "Largest single stock of the day and the 10 largest together, as a share of capital.", "ib-conc")),
    card("Long and short trades", "Cumulative gross profit, each trade after its hedge.", "ib-legs"),
    pair(card("Sharpe by year", "2024-26 shaded.", "ib-years"), card("Return by year", "Percent of capital, 2024-26 shaded.", "ib-yret")),
    ibYears(st), s1Monthly(x, IBO.holdout, ""), ibCosts(D, st),
    h("div", { class: "card" }, h("h2", {}, "How alike the alphas are"),
      h("p", { class: "sub" }, "Correlation of their daily net profit in the book, 2012-21. Near zero means they win and lose on different days."), h("div", { id: "ib-corr" })),
    ibNotes()));
  window.scrollTo(0, scrollY);

  // ---- charts (after layout, so hosts have widths)
  const dates = x.date, leg = (id, ser) => $("#leg-" + id).replaceChildren(s1Legend(ser));
  const draw = (id, ser, o = {}, legend = true) => { if (legend) leg(id, ser); s1Chart($("#" + id), dates, ser, { ...IBO, ...o }); };
  const usdCum = (a) => cum(a).map((v) => v * K);
  const share = (i) => tipRow("Net, % of capital", fmt.pct(cumNet[i], 1));
  const cumNet = cum(x.net);
  draw("ib-cum", [
    { name: "Net", values: usdCum(x.net), color: S1C[0] }, { name: "Gross", values: usdCum(x.gross), color: S1C[1] },
    { name: "Costs paid", values: usdCum(x.cost), color: S1C[2] }], { height: 320, yfmt: ibMoney, extra: share });
  draw("ib-dd", [{ name: "Drawdown", values: drawdown(x.net), color: S1C[0] }], { area: true, tfmt: (v) => fmt.pct(v, 2) }, false);
  draw("ib-roll", [{ name: "Net", values: rollingSharpe(x.net), color: S1C[0] }, { name: "Gross", values: rollingSharpe(x.gross), color: S1C[1] }],
    { yfmt: numAxis, tfmt: (v) => fmt.n(v) });
  const A = (a) => trailing(a, IB.avg), width = IB.avg === 1 ? 1.25 : 2, cnt = (v) => fmt.int(v), p0 = (v) => fmt.pct(v, 0);
  const line = (name, k, i) => ({ name, values: A(x[k]), color: S1C[i], width });
  draw("ib-names", [line("Stocks", "names", 0), line("Long trades", "n_long", 1), line("Short trades", "n_short", 2)],
    { height: 280, yfmt: cnt, tfmt: cnt, extra: (i) => tipRow("Alphas active that day", x.alphas[i]) });
  draw("ib-to", [line("Stocks", "turnover", 0), line("ETF hedges", "hedge_turnover", 1)], { yfmt: p0, tfmt: p0 });
  draw("ib-peak", [line("Highest of the day", "peak", 0), line("Held overnight", "overnight", 1)], { yfmt: p0, tfmt: p0 });
  draw("ib-size", [line("Median", "p50", 0), line("90th percentile", "p90", 1)], { yfmt: ibMoney });
  draw("ib-conc", [line("Largest stock", "max_pos", 0), line("10 largest", "top10", 1)], { tfmt: (v) => fmt.pct(v, 1) });
  draw("ib-legs", [{ name: "Long trades", values: usdCum(x.pnl_long), color: S1C[0] }, { name: "Short trades", values: usdCum(x.pnl_short), color: S1C[1] }],
    { yfmt: ibMoney });
  const years = Object.keys(st.stats).filter((k) => /^\d{4}$/.test(k)).sort(), late = (y) => `${y}` >= "2024";
  const by = (k, name, i) => ({ name, values: years.map((y) => st.stats[y][k]), color: S1C[i] });
  let ser = [by("sr_net", "Net", 0), by("sr_gross", "Gross", 1)];
  leg("ib-years", ser); s1Bars($("#ib-years"), years, ser, { shade: late, mark: "" });
  ser = [by("ret_net", "Net", 0), by("ret_gross", "Gross", 1)];
  leg("ib-yret", ser); s1Bars($("#ib-yret"), years, ser, { shade: late, mark: "", yfmt: pctAxis, tfmt: (v) => fmt.pct(v, 1) });
  const a = [{ name: "Net", values: usdCum(st.alpha_net[IB.alpha].slice(i0, i1)), color: S1C[0] },
    { name: "Gross", values: usdCum(st.alpha_gross[IB.alpha].slice(i0, i1)), color: S1C[1] }];
  draw("ib-one", a, { yfmt: ibMoney, height: 240 });
  heatmap($("#ib-corr"), st.alphas.map((r) => r.trade), st.corr.is);
}

// a net profit line without axes, for a table row
function ibSpark(v) {
  const W = 120, H = 26, c = cum(v), lo = Math.min(0, ...c), hi = Math.max(0, ...c), n = c.length, step = Math.max(1, Math.floor(n / 120));
  const Y = (q) => 2 + (1 - (q - lo) / (hi - lo || 1)) * (H - 4);
  let d = "";
  for (let i = 0; i < n; i += step) d += (d ? "L" : "M") + ((i / Math.max(1, n - 1)) * W).toFixed(1) + "," + Y(c[i]).toFixed(1);
  return s("svg", { width: W, height: H, viewBox: `0 0 ${W} ${H}`, "aria-hidden": "true", style: "display:block" },
    s("line", { x1: 0, x2: W, y1: Y(0), y2: Y(0), stroke: C.axis }),
    s("path", { d, fill: "none", stroke: c[n - 1] < 0 ? C.neg : C.s1, "stroke-width": 1.5 }));
}

function ibAlphas(D, st, main, i0, i1) {
  const R = IB.range, K = D.capital, tot = st.stats[R]?.ret_net;
  const bp = (p) => (r) => r[p]?.gross;
  const cols = [
    ["Trades a year", "a_year", (r) => r[R].a_year, fmt.int, "Trades of $100 or more in this book"],
    ["2012-21", "g_is", bp("is"), (v) => fmt.n(v, 1), "Gross edge, basis points per dollar traded, hedged"],
    ["2022-23", "g_cf", bp("cf"), (v) => fmt.n(v, 1), "Gross edge, basis points per dollar traded, hedged"],
    ["2024-26", "g_ho", bp("ho"), (v) => fmt.n(v, 1), "Gross edge, basis points per dollar traded, hedged"],
    ["t, 2024-26", "t_ho", (r) => r.ho.t, (v) => fmt.n(v, 1), "How sure the 2024-26 edge is; above 2 is unlikely to be luck"],
    ["Cost", "cost", (r) => r[R].cost, (v) => fmt.n(v, 1), "Modelled cost, basis points per dollar traded"],
    ["Win rate", "hit", (r) => r[R].hit, (v) => fmt.pct(v, 0), "Share of trades with a gross profit"],
    ...(st.alphas[0].weights ? [["Weight now", "weight", (r) => r.weights[r.weights.length - 1], (v) => fmt.n(v), "Multiplier on the position size this quarter; 1 is neutral, 0.5 to 2 is possible"]] : []),
    ["Order", "size", (r) => r[R].size, ibMoney, "Average dollars a trade in this book"],
    ["Net a year", "ret", (r) => (r[R].ret == null ? null : r[R].ret * K), ibMoney, "Net profit a year in this book"],
    ["Share", "share", (r) => (tot > 0 ? r[R].ret / tot : null), (v) => fmt.pct(v, 0), "Part of the strategy's net profit"],
    ["Net Sharpe", "sharpe", (r) => r[R].sharpe, (v) => fmt.n(v), "Of its daily net profit in this book"],
  ];
  const by = cols.find((c) => c[1] === IB.sort) || cols.find((c) => c[1] === "ret");
  const rows = [...st.alphas].sort((a, b) => ((by[2](b) ?? -1e9) - (by[2](a) ?? -1e9)) * (IB.desc ? 1 : -1));
  const one = st.alphas.find((r) => r.trade === IB.alpha);
  const pick = (r) => { IB.alpha = r.trade; ibHash(); renderIB(main); };
  return h("div", { class: "card" }, h("h2", {}, `The ${st.alphas.length} alphas`),
    h("p", { class: "sub" }, `Edges are in basis points per dollar traded, before costs, with every trade at full size. The other columns are for ${Object.fromEntries(IB_RANGES)[R]}. Click a row for its chart, a heading to sort.`),
    h("div", { style: "overflow-x:auto" }, h("table", { class: "list r2" },
      h("thead", {}, h("tr", {}, h("th", { class: "left", style: "cursor:default" }, "Alpha"), h("th", { class: "left", style: "cursor:default" }, "What it trades"),
        cols.map(([t, k, , , title]) => h("th", { title, class: k === by[1] ? "sorted" : "",
          onclick: () => { IB.desc = IB.sort === k ? !IB.desc : true; IB.sort = k; renderIB(main); } }, t + (k === by[1] ? (IB.desc ? " ↓" : " ↑") : ""))),
        h("th", { class: "left", style: "cursor:default" }, "Net profit"))),
      h("tbody", {}, rows.map((r) => h("tr", { class: r.trade === IB.alpha ? "on" : "", tabindex: 0, onclick: () => pick(r),
        onkeydown: (e) => { if (e.key === "Enter") pick(r); } },
        h("td", { class: "left name" }, r.trade), h("td", { class: "left muted", title: r.about, style: "white-space:normal;min-width:200px" }, r.title),
        cols.map(([, , get, f]) => { const v = get(r); return h("td", { class: neg(v) }, v == null ? "–" : f(v)); }),
        h("td", { class: "left" }, ibSpark(st.alpha_net[r.trade].slice(i0, i1)))))))),
    h("div", { style: "margin-top:22px" }, h("h2", {}, `${one.trade}: ${one.title.toLowerCase()}`),
      h("p", { class: "sub" }, `${one.about}. Cumulative profit in the book; long trades ${fmt.n(one[R].long, 1)} bp, short trades ${fmt.n(one[R].short, 1)} bp before costs; last trade ${fmt.date(one.last)}.`),
      h("div", { id: "leg-ib-one" }), h("div", { id: "ib-one" })));
}

function ibYears(st) {
  const years = Object.keys(st.stats).filter((k) => /^\d{4}$/.test(k)).sort();
  const label = { is: "2012-21", cf: "2022-23", ho: "2024-26", all: "All" };
  const cols = [
    ["Net SR", "sr_net", (v) => fmt.n(v)], ["Gross SR", "sr_gross", (v) => fmt.n(v)], ["Net return", "ret_net", (v) => fmt.pct(v)],
    ["Gross return", "ret_gross", (v) => fmt.pct(v)], ["Volatility", "vol", (v) => fmt.pct(v)], ["Max DD", "mdd", (v) => fmt.pct(v)],
    ["Days up", "hit", (v) => fmt.pct(v, 0)], ["Trades a day", "trades", fmt.int], ["Stocks a day", "names", fmt.int],
    ["Order", "order_mean", ibMoney], ["Turnover", "turnover", (v) => fmt.pct(v, 0)], ["Capital in use", "peak", (v) => fmt.pct(v, 0)],
    ["Gross bp", "bp_gross", (v) => fmt.n(v, 1)], ["Cost bp", "bp_cost", (v) => fmt.n(v, 1)],
    ["Long", "ret_long", (v) => fmt.pct(v)], ["Short", "ret_short", (v) => fmt.pct(v)],
  ];
  return h("div", { class: "card" }, h("h2", {}, "By year"),
    h("p", { class: "sub" }, "Returns a year in percent of capital; trades, stocks, turnover and capital in use are means a session; bp are per dollar of stock bought or shorted."),
    h("div", { style: "overflow-x:auto" }, h("table", { class: "list r2" },
      h("thead", {}, h("tr", {}, h("th", { style: "cursor:default" }, "Period"), cols.map(([t]) => h("th", { style: "cursor:default" }, t)))),
      h("tbody", {}, [...years, "is", "cf", "ho", "all"].filter((r) => st.stats[r]).map((r) =>
        h("tr", { class: r === IB.range ? "on" : "", style: "cursor:default" + (label[r] ? ";font-weight:600" : "") }, h("td", { class: "left" }, label[r] || r),
          cols.map(([, k, f]) => h("td", { class: k === "mdd" ? "" : neg(st.stats[r][k]) }, f(st.stats[r][k])))))))));
}

function ibCosts(D, st) {
  const cells = (q) => [fmt.pct(q?.ret_net), fmt.n(q?.sr_net), fmt.pct(q?.mdd)];
  const span = [["is", "2012-21"], ["cf", "2022-23"], ["ho", "2024-26"]];
  const rows = [
    ...D.strategies.map((t) => [`${t.label}, costs as modelled`, (p) => cells(t.stats[p]), t.key === st.key]),
    ...[5, 10].map((b) => [`${st.label}, ${b} bp more on every trade`, (p) => cells(st.stats[p]?.["plus" + b]), false]),
  ];
  return h("div", { class: "card" }, h("h2", {}, "Position size and higher costs"),
    h("p", { class: "sub" }, "Volatility: $25k, but less in stocks that move more than 2% a day, down to $5k. Alpha weights: that size times 0.5 to 2, never over $25k, set each quarter half way between 1 and the best mean-variance mix of the last two years. Equal dollars: $25k each. Most of the money enters in auctions, whose real cost only live orders can show."),
    h("div", { style: "overflow-x:auto" }, h("table", { class: "list r2" },
      h("thead", {}, h("tr", {}, h("th", { class: "grp" }, ""), span.map(([, t]) => h("th", { class: "grp", colspan: 3 }, t))),
        h("tr", {}, h("th", { style: "cursor:default" }, "Version"), span.flatMap(() => ["Net return", "Net Sharpe", "Max DD"].map((t) => h("th", { style: "cursor:default" }, t))))),
      h("tbody", {}, rows.map(([name, get, on]) => h("tr", { class: on ? "on" : "", style: "cursor:default" }, h("td", { class: "left" }, name),
        span.flatMap(([p]) => get(p).map((v) => h("td", { class: "" }, v)))))))));
}

function ibNotes() {
  return h("div", { class: "card" }, h("h2", {}, "Definitions"),
    h("ul", { class: "r2-note", style: "display:flex;flex-direction:column;gap:6px;padding-left:18px" },
      h("li", { html: "<b>Turnover.</b> Dollars of stock entered plus dollars closed that day, over the capital. 200% means the whole capital was put to work and taken out again." }),
      h("li", { html: "<b>Trades.</b> One alpha entering one stock. Two alphas in the same stock are two trades and one stock." }),
      h("li", { html: "<b>Long and short profit</b> is after each trade's own hedge, so the market's move is mostly out of both." }),
      h("li", { html: "<b>Edge of an alpha</b> counts every trade at full size. The book gives less when the capital is used up, so an alpha with an edge above its cost can still add little." }),
      h("li", { html: "<b>Alpha weights</b> were chosen after their 2024-26 result was known. Until 2014 there are not two years of history, so every weight is 1. The gain over plain volatility sizing is small and may be luck." }),
      h("li", { html: "<b>EV110</b> is one signal with two exits, at half size each. LL21 is skipped where LL25 already trades the same stock on the same side." }),
      h("li", { html: "<b>Removed on 23 December 2026:</b> EV122, CR-06, E-01 down, RT-02 and LL58 lost or did not earn their costs on 2024-26; EV12's edge went almost entirely to costs; E-01 up tied up capital for six nights that the others use better. Without the last two, return and Sharpe were higher in all three periods." }),
      h("li", { html: "<b>Source.</b> <code>veyra.research.intraday.strategy</code>; reports <code>docs/alpha_research/intraday6/book_2024_2026.md</code> and <code>check_2022_2023.md</code>." })));
}

"use strict";
// The Intraday tab: a list of the alphas we are willing to trade and one of the strategies built from them, with a page for each.
// Data: GET /api/intraday, /api/intraday/alpha?name=, /api/intraday/strategy?key= (veyra.dashboard.intraday).
// "Tracked in paper" starts the day an alpha joined the list: from there its line is green and it has statistics of its own.

const I = {
  view: "alphas", id: null,          // alphas | alpha | strategies | strategy, and which one
  got: {}, error: {}, loading: {},   // by address
  span: "before", sort: { j: 8, desc: true }, // the alpha list
  range: "all", srange: "all",       // the charts of an alpha, of a strategy
  sizing: "tilt", avg: 21, trades: "recent", srt: { j: 9, desc: true },
};
const ALL_SPANS = [["all", "All"], ["is", "2012-21"], ["cf", "2022-23"], ["ho", "2024-26"], ["y1", "Last 12 months"], ["tracked", "Tracked in paper"]];
const LIST_SPANS = [["before", "Whole backtest"], ["is", "2012-21"], ["cf", "2022-23"], ["ho", "2024-26"]];
const spanName = (k) => Object.fromEntries([...ALL_SPANS, ["before", "Whole backtest"]])[k];
const ENOUGH = 20; // sessions before a Sharpe ratio is shown

function intradayRoute([view, id]) {
  I.view = ["alpha", "strategy"].includes(view) && id ? view : view === "strategies" ? view : "alphas";
  I.id = id || null;
}
const alphaHref = (name) => `#intraday/alpha/${encodeURIComponent(name)}`;
const go = (href) => { location.hash = href; };

async function intradayGet(url) {
  if (I.loading[url]) return;
  I.loading[url] = true;
  delete I.error[url];
  try {
    const r = await fetch(url), j = await r.json();
    if (!r.ok || j.error) throw new Error(j.error || r.statusText);
    I.got[url] = j;
  } catch (e) {
    I.error[url] = String(e.message || e);
  } finally {
    I.loading[url] = false;
    if (S.tab === "intraday") render();
  }
}
function intradayReload() { I.got = {}; I.error = {}; render(); }

function renderIntraday(main) {
  const list = "/api/intraday", url = I.view === "alpha" ? `${list}/alpha?name=${encodeURIComponent(I.id)}` : I.view === "strategy" ? `${list}/strategy?key=${encodeURIComponent(I.id)}` : list;
  const D = I.got[url];
  if (!I.got[list] && !I.error[list] && url !== list) intradayGet(list); // the count beside the tab, and the lists for the way back
  if (!D) {
    main.replaceChildren(h("div", { class: "page" }, I.view === "alpha" || I.view === "strategy" ? crumbs(I.id) : null, I.error[url]
      ? h("div", { class: "card" }, h("h2", {}, "Could not load this page"), h("p", { class: "error" }, I.error[url]))
      : h("p", { class: "empty" }, "Loading…")));
    if (!I.error[url]) intradayGet(url);
    return;
  }
  if (I.got[list]) $("#count-intraday").textContent = I.got[list].alphas.length;
  $("#built").textContent = "Results to " + fmt.date(D.last);
  const y = scrollY;
  ({ alphas: alphaList, strategies: strategyList, alpha: alphaPage, strategy: strategyPage })[I.view](main, D);
  scrollTo(0, y);
}

const crumbs = (name) => h("nav", { class: "crumbs", "aria-label": "Path" },
  I.view === "alpha" ? h("a", { href: "#intraday/alphas" }, "Alphas") : h("a", { href: "#intraday/strategies" }, "Strategies"), h("span", { "aria-hidden": "true" }, "›"), h("span", {}, name));
const badge = (since) => h("span", { class: "pill tracked" }, "Tracked in paper since " + fmt.date(since));
const bp = (v) => fmt.n(v, 1);
const usdOr = (v) => (v == null ? "–" : money(v));

// --------------------------------------------------------------------------- the two lists
function listHead(D) {
  return [h("div", { class: "page-head" }, h("h1", {}, "Intraday"),
    h("p", {}, I.view === "alphas" ? "The alphas we are willing to trade. Click one for its page." : "Strategies built from the alphas. Click one for its page.")),
  segmented([["alphas", "Alphas"], ["strategies", "Strategies"]], I.view, (k) => go("#intraday/" + k), "Alphas or strategies")];
}
function trackNote(D) {
  const since = D.tracked_since, parts = [];
  parts.push(D.last < since ? `Our own results run to ${fmt.date(D.last)}, so nothing tracked is in them yet.` : `Our own results run to ${fmt.date(D.last)}.`);
  parts.push(D.paper_last ? `Paper account: ${fmt.date(D.paper_first)} to ${fmt.date(D.paper_last)}.` : "The paper account's results appear after its first day has closed.");
  return h("p", { class: "note" }, parts.join(" "));
}

function alphaList(main, D) {
  const P = I.span, bt = (k) => (a) => a.stats[P]?.[k], tr = (k) => (a) => a.stats.tracked?.[k] ?? null;
  const cols = [
    ["Alpha", (a) => a.name, (v) => { const a = D.alphas.find((x) => x.name === v); return h("div", {}, h("a", { class: "name", href: alphaHref(v), tabindex: -1 }, v), h("div", { class: "muted small", title: a.kind }, a.title)); }, "", true],
    ["Created", (a) => a.created, fmt.date, "The day the idea was written down"],
    ["Tracked since", (a) => a.tracked_since, fmt.date, "The day it joined this list; from then on it is tracked in paper"],
    ["Trades a year", bt("a_year"), fmt.int, "Trades a year in the chosen backtest years"],
    ["Gross", bt("gross"), bp, "Average profit of a trade after its hedge and before costs, in basis points (0.01%)"],
    ["Cost", bt("cost"), bp, "Modelled cost of a trade, in and out, in basis points"],
    ["Net", bt("net"), bp, "Gross less cost, in basis points"],
    ["t", bt("t"), bp, "How sure the gross profit is; above 2 is unlikely to be luck"],
    ["Win rate", bt("hit"), (v) => fmt.pct(v, 0), "Share of trades with a gross profit"],
    ["Net Sharpe", bt("sr_net"), (v) => fmt.n(v), "Of the daily net profit, every trade at up to $25k"],
    ["Net a year", bt("net_year"), money, "Net profit a year with every trade at up to $25k"],
    ["Trades", tr("n"), fmt.int, "Trades of our own system since then"],
    ["Net", tr("net"), bp, "Net profit of a trade since then, in basis points"],
    ["Net profit", (a) => (a.stats.tracked?.n ? a.stats.tracked.net_usd : null), money, "Net profit since then, every trade at up to $25k, at Massive's prices"],
    ["Paper", (a) => a.paper?.paper ?? null, cents, "What the paper account made with it"],
  ];
  const { j, desc } = I.sort, get = cols[j][1];
  const rows = [...D.alphas].sort((a, b) => {
    const x = get(a), y = get(b);
    if (x == null || y == null) return (x == null) - (y == null);
    return (typeof x === "string" ? x.localeCompare(y) : x - y) * (desc ? -1 : 1);
  });
  const table = grid([...cols, ["2012 to today", (a) => sparkLine(a.spark), null, "Cumulative net profit, blue; green since it is tracked in paper", true]], rows, {
    click: (a) => go(alphaHref(a.name)), by: I.sort, sort: (k) => { if (k < cols.length) { I.sort = { j: k, desc: I.sort.j === k ? !I.sort.desc : k > 0 }; render(); } } });
  table.querySelector("thead").prepend(h("tr", { class: "groups" }, h("th", { colspan: 3 }), h("th", { colspan: 8 }, P === "before" ? "Whole backtest" : `Backtest, ${spanName(P)}`), h("th", { colspan: 4, class: "trk" }, "Tracked in paper"), h("th", {})));
  main.replaceChildren(h("div", { class: "page wide" }, ...listHead(D),
    h("div", { class: "card" },
      h("div", { class: "card-head" }, h("div", {}, h("h2", {}, `${D.alphas.length} alphas`), h("p", { class: "sub" }, "Each alpha traded on its own. Click a heading to sort.")),
        segmented(LIST_SPANS, P, (k) => { I.span = k; render(); }, "Backtest years")),
      table, trackNote(D)),
    trustNote()));
}
const trustNote = () => h("p", { class: "note" }, "The alphas were found on 2012-21, chosen on 2022-23, and seven of the first 22 were dropped after seeing 2024-26. So every backtest year helped to pick them; only what is tracked in paper is new to them.");

function strategyList(main, D) {
  const st = (p, k) => (a) => a.stats[p]?.[k] ?? null;
  const cols = [
    ["Strategy", (a) => a.title, (v) => h("div", {}, h("span", { class: "name" }, v), h("div", { class: "muted small wrap" }, D.strategies.find((x) => x.title === v).about)), "", true],
    ["Alphas", (a) => a.alphas.length, fmt.int], ["Created", (a) => a.created, fmt.date],
    ["Net a year", st("before", "ret_net"), (v) => fmt.pct(v), "Whole backtest, percent of capital"], ["Net Sharpe", st("before", "sr_net"), (v) => fmt.n(v), "Whole backtest"],
    ["Net a year", st("ho", "ret_net"), (v) => fmt.pct(v), "2024-26, percent of capital"], ["Net Sharpe", st("ho", "sr_net"), (v) => fmt.n(v), "2024-26"], ["Max drawdown", st("ho", "mdd"), (v) => fmt.pct(v), "2024-26, percent of capital"],
    ["Since", (a) => a.tracked_since, fmt.date], ["Our system", st("tracked", "sum_net"), (v) => money(v * D.strategies[0].capital), "Net profit since then on $1M, at Massive's prices"],
    ["Paper", (a) => a.account?.paper ?? null, cents, "What the paper account made with its trades"],
    ["2012 to today", (a) => sparkLine(a.spark), null, "Cumulative net profit, blue; green since it is tracked in paper", true],
  ];
  const table = grid(cols, D.strategies, { click: (a) => go("#intraday/strategy/" + encodeURIComponent(a.key)) });
  table.querySelector("thead").prepend(h("tr", { class: "groups" }, h("th", { colspan: 3 }), h("th", { colspan: 2 }, "Whole backtest"), h("th", { colspan: 3 }, "2024-26"), h("th", { colspan: 3, class: "trk" }, "Tracked in paper"), h("th", {})));
  main.replaceChildren(h("div", { class: "page wide" }, ...listHead(D),
    h("div", { class: "card" }, h("div", { class: "card-head" }, h("h2", {}, D.strategies.length === 1 ? "1 strategy" : `${D.strategies.length} strategies`)), table, trackNote(D)), trustNote()));
}

// --------------------------------------------------------------------------- what both pages share: the time since tracking began
function cut(dates, span, since, last) { // first and last+1 session of a range
  if (span === "y1") { const d = new Date(last + "T00:00:00Z"); d.setUTCDate(d.getUTCDate() - 365); const i = dates.findIndex((x) => x >= d.toISOString().slice(0, 10)); return [i, dates.length]; }
  const [a, b] = { all: ["0", "9"], is: ["2012", "2022"], cf: ["2022", "2024"], ho: ["2024", since], tracked: [since, "9"] }[span];
  const i = dates.findIndex((d) => d >= a), j = dates.findIndex((d) => d >= b);
  return [i < 0 ? dates.length : i, j < 0 ? dates.length : j];
}
// the backtest's average and its spread, drawn on as if nothing had changed
function usual(mean, sd, n) {
  const i = Array.from({ length: n }, (_, k) => k + 1);
  return [{ name: "Usual range, top", values: i.map((k) => mean * k + 2 * sd * Math.sqrt(k)), color: C.text2, width: 1, dash: "4 4" },
    { name: "Usual range, bottom", values: i.map((k) => mean * k - 2 * sd * Math.sqrt(k)), color: C.text2, width: 1, dash: "4 4" }];
}
function usualText(mean, sd, n, got) {
  const lo = mean * n - 2 * sd * Math.sqrt(n), hi = mean * n + 2 * sd * Math.sqrt(n);
  const where = got < lo ? "It is below that range." : got > hi ? "It is above that range." : "It is inside that range.";
  return `If the backtest's average and swings go on, ${n} session${n === 1 ? "" : "s"} should end between ${money(lo)} and ${money(hi)} in 19 of 20 cases. ${where}`;
}
function accountBox(p) {
  if (!p || !p.n) return h("p", { class: "muted" }, "No trades of the paper account yet. They appear here after a trading day has closed.");
  const w = p.value || 0, b = (v) => (w ? `${bp(v / w * 1e4)} bp` : "");
  return h("div", {}, h("div", { class: "kpis" },
    kpi("Trades decided", fmt.int(p.n), "Orders the live program wanted to send"),
    kpi("Got at least some shares", `${fmt.int(p.filled)} of ${fmt.int(p.wanted)}`),
    kpi("Our system would have made", cents(p.model), "The same decisions at Massive's prices, before costs"), kpi("The paper account made", cents(p.paper)),
    kpi("Difference", cents(p.difference), b(p.difference)), kpi("from entry prices", cents(p.entry)), kpi("from exit prices", cents(p.exit)),
    kpi("from shares not filled", cents(p.shares)), kpi("from hedges", cents(p.hedge))),
  h("p", { class: "note" }, `Decisions from ${fmt.date(p.first)} to ${fmt.date(p.last)}, before costs.` + (p.open ? ` ${p.open} still open, at the last price.` : "") + (p.unknown ? ` ${p.unknown} without a price, left out.` : "")));
}

// --------------------------------------------------------------------------- one alpha
const minute = (t) => (t <= 0 ? "open" : t >= 390 ? "close" : `${Math.floor((570 + t) / 60)}:${String((570 + t) % 60).padStart(2, "0")}`);

function alphaPage(main, A) {
  const st = A.stats, T = st.tracked || {}, B = st.before, since = A.tracked_since, dates = A.daily.date;
  if (I.range === "tracked" && !T.days) I.range = "all";
  const R = I.range, P = st[R] || {}, [i0, i1] = cut(dates, R, since, A.last);
  const x = Object.fromEntries(Object.entries(A.daily).map(([k, v]) => [k, v.slice(i0, i1)]));
  const [t0] = cut(dates, "tracked", since, A.last);

  const head = h("div", { class: "page-head" }, h("h1", {}, `${A.name}: ${A.title}`),
    h("div", { class: "pills" }, badge(since), h("span", { class: "pill" }, "Created " + fmt.date(A.created)), h("span", { class: "pill" }, "Added to the list " + fmt.date(A.added)),
      h("span", { class: "pill" }, A.kind), h("span", { class: "pill" }, A.side)),
    h("p", { class: "desc" }, A.idea));
  const rules = h("div", { class: "card" }, h("h2", {}, "How it trades"),
    h("dl", { class: "rules" }, [["Signal", A.signal], ["Stocks", A.stocks], ["In", A.entry], ["Out", A.exit], ["Hedge", A.hedge], ["Data", A.data.join(", ")], ["Watch out", A.limits]]
      .flatMap(([k, v]) => [h("dt", {}, k), h("dd", {}, v)])),
    h("p", { class: "note" }, "These are the backtest's rules. In the paper account every order carries a price limit."));

  // since tracking began
  const cells = [
    ["", (r) => r[0], null, "", true], ["Sessions", (r) => r[1].days, fmt.int], ["Trades", (r) => r[1].n, fmt.int], ["Gross, bp", (r) => r[1].gross, bp], ["Cost, bp", (r) => r[1].cost, bp],
    ["Net, bp", (r) => r[1].net, bp], ["Win rate", (r) => r[1].hit, (v) => fmt.pct(v, 0), "Share of trades with a gross profit"], ["Average win, bp", (r) => r[1].win, bp, "Net"], ["Average loss, bp", (r) => r[1].loss, bp, "Net"],
    ["Net profit", (r) => (r[1].days ? r[1].net_usd : null), money], ["Net a session", (r) => (r[1].days ? r[1].net_usd / r[1].days : null), money],
    ["Net Sharpe", (r) => r[1].sr_net, (v) => fmt.n(v), `Shown from ${ENOUGH} sessions on`]];
  const sd = (B.vol || 0) / Math.sqrt(252), mean = (B.net_year || 0) / 252;
  const tracked = h("div", { class: "card trackcard" }, h("div", { class: "card-head" }, h("div", {}, h("h2", {}, "Since we started tracking it in paper"),
    h("p", { class: "sub" }, `From ${fmt.date(since)}. Our own system on the alpha alone, at Massive's prices, beside its backtest.`))),
    grid(cells, [["Backtest", B], ["Tracked in paper", T]], { on: (r) => r[1] === T }),
    T.days ? h("div", {}, h("div", { id: "leg-a-new", style: "margin-top:16px" }), h("div", { id: "a-new" }), h("p", { class: "note" }, usualText(mean, sd, T.days, T.net_usd) + (T.days < ENOUGH ? " Too few sessions to judge it yet." : "")))
      : h("p", { class: "note" }, `Our own results are computed up to ${fmt.date(A.last)}, so there is nothing to show yet.`),
    h("h3", { class: "sub-head" }, "In the paper account"), accountBox(A.paper),
    A.paper?.trades?.length ? paperTrades(A.paper.trades) : null);

  const tiles = h("div", { class: "tiles" },
    tile("Net a trade", bp(P.net) + " bp", `gross ${bp(P.gross)}, cost ${bp(P.cost)}; median gross ${bp(P.median)}`),
    tile("Net Sharpe", fmt.n(P.sr_net), `gross ${fmt.n(P.sr_gross)}`),
    tile("t of the gross edge", bp(P.t), "above 2 is unlikely to be luck"),
    tile("Net profit a year", money(P.net_year), `${money(P.net_usd)} in all; gross ${money(P.gross_year)} a year`),
    tile("Max drawdown", money(P.mdd), `longest below a peak ${fmt.int(P.under)} sessions`),
    tile("Win rate", fmt.pct(P.hit, 0), `${fmt.pct(P.hit_net, 0)} after costs`),
    tile("Average win and loss", `${fmt.int(P.win)} / ${fmt.n(P.loss, 0)} bp`, `net; won $${fmt.n(P.factor)} for every $1 lost`),
    tile("Trades a year", fmt.int(P.a_year), `${fmt.int(P.n)} in all, on ${fmt.int(P.traded_days)} days; busiest day ${fmt.int(P.busiest)}`),
    tile("Average order", money(P.size), `$25k, less in volatile stocks; ${fmt.int(P.stocks)} different stocks`),
    tile("Days with a profit", fmt.pct(P.days_up, 0), "of the days on which it traded, net"),
    tile("Best and worst day", `${money(P.best_day)} / ${money(P.worst_day)}`, "net"),
    P.n_long && P.n_short ? tile("Long and short", `${bp(P.gross_long)} / ${bp(P.gross_short)} bp`, `gross a trade; ${fmt.int(P.n_long)} long, ${fmt.int(P.n_short)} short`)
      : tile("Only " + (P.n_short ? "short" : "long"), fmt.int(P.n), "trades"));

  const years = Object.keys(st).filter((k) => /^\d{4}$/.test(k) && st[k].days).sort(), y0 = since.slice(0, 4);
  const table = grid([["Period", (r) => r[1], null, "", true], ["Trades", (r) => r[2].n, fmt.int], ["Gross, bp", (r) => r[2].gross, bp], ["Cost, bp", (r) => r[2].cost, bp], ["Net, bp", (r) => r[2].net, bp],
    ["t", (r) => r[2].t, bp], ["Win rate", (r) => r[2].hit, (v) => fmt.pct(v, 0)], ["Net profit", (r) => r[2].net_usd, money], ["Net Sharpe", (r) => r[2].sr_net, (v) => fmt.n(v)],
    ["Max drawdown", (r) => (r[2].mdd == null ? null : -Math.abs(r[2].mdd)), money], ["Average order", (r) => r[2].size, money], ["Long, bp", (r) => r[2].gross_long, bp, "Gross"], ["Short, bp", (r) => r[2].gross_short, bp, "Gross"]],
  [...years.map((y) => [y, y, st[y]]), ...["is", "cf", "ho", "tracked"].filter((k) => st[k]?.days).map((k) => [k, spanName(k), st[k]])], { on: (r) => r[0] === R, strong: (r) => r[0].length !== 4 });

  const kinds = { recent: ["Latest", A.recent], best: ["Largest gains", A.best], worst: ["Largest losses", A.worst] };
  const book = A.book;
  main.replaceChildren(h("div", { class: "page" }, crumbs(A.name), head, tracked, rules,
    h("div", { class: "card-head bar" }, h("h2", { class: "section-title" }, "Statistics"),
      segmented(ALL_SPANS.filter(([k]) => k !== "tracked" || T.days), R, (k) => { I.range = k; render(); }, "Years")),
    card("Profit and loss", "Cumulative dollars, every trade at up to $25k. Net is after modelled spread, price impact, fees, borrow and hedge costs.", "a-cum"),
    tiles,
    pair(card("Drawdown, net", "Fall of the cumulative net profit from its last peak.", "a-dd"), card("Rolling 1-year Sharpe, net", "Trailing 252 sessions.", "a-roll")),
    pair(card("Net profit by year", null, "a-years"), card("Net edge by year", "Basis points a trade, after costs.", "a-bps")),
    h("div", { class: "card" }, h("h2", {}, "By period"), table),
    pair(card("Results of the trades", "Number of trades by gross result, in basis points; the outer bars hold everything beyond.", "a-hist"),
      card("Trades a day", "Mean of the last 21 sessions.", "a-n")),
    A.stats.all.n_long && A.stats.all.n_short ? card("Long and short trades", "Cumulative net profit, each trade with its hedge.", "a-legs") : null,
    monthly(x.date, x.net, { f: (v) => (v < 0 ? "−" : "") + (Math.abs(v) >= 1e4 ? fmt.int(Math.abs(v) / 1e3) : fmt.n(Math.abs(v) / 1e3, 1)), tf: cents, since, sub: "Thousands of dollars." }),
    h("div", { class: "card" }, h("div", { class: "card-head" }, h("h2", {}, "Trades"), segmented(Object.entries(kinds).map(([k, v]) => [k, v[0]]), I.trades, (k) => { I.trades = k; render(); }, "Which trades")),
      tradeTable(kinds[I.trades][1], since), h("p", { class: "note" }, `Trades of the backtest and since; the last one is of ${fmt.date(A.last_trade)}.`)),
    pair(card("How alike the other alphas are", "Correlation of the daily net profit, all years. Near zero means they win and lose on different days.", "a-corr"),
      h("div", { class: "card" }, h("h2", {}, "In the strategies"),
        ...A.strategies.map((q) => h("div", {}, h("p", { class: "sub" }, "Part of ", h("a", { class: "link", href: "#intraday/strategy/" + encodeURIComponent(q.key) }, q.title), "."),
          book ? h("div", { class: "kpis" }, kpi("Weight now", fmt.n(book.weight), "Multiplier on the size of its positions, set every quarter; 1 is neutral"), kpi("Average order", money(book.size), "2024-26"),
            kpi("Trades a year", fmt.int(book.a_year), "2024-26"), kpi("Net profit a year", money(book.ret * 1e6), "On $1M, 2024-26"), kpi("Net Sharpe there", fmt.n(book.sharpe), "2024-26")) : null)),
        h("p", { class: "note" }, "In the strategy it gives way when the capital is used up, so it earns less there than on this page. Figures for 2024-26 on $1M.")))));

  const leg = (id, ser, trk = false) => $("#leg-" + id).replaceChildren(legend(ser, trk));
  const has = i1 > t0 && T.days > 0, opt = { since };
  let ser = [{ name: "Net", values: cum(x.net), color: SER[0], track: true }, { name: "Gross", values: cum(x.gross), color: SER[1] }];
  leg("a-cum", ser, has); lines($("#a-cum"), x.date, ser, { ...opt, height: 320, yfmt: moneyAxis, tfmt: money });
  lines($("#a-dd"), x.date, [{ name: "Drawdown", values: drawdown(x.net), color: SER[0], track: true }], { ...opt, area: true, yfmt: moneyAxis, tfmt: money });
  lines($("#a-roll"), x.date, [{ name: "Net Sharpe", values: rollingSharpe(A.daily.net).slice(i0, i1), color: SER[0], track: true }], { ...opt, yfmt: numAxis, tfmt: (v) => fmt.n(v) });
  const hue = (y) => (`${y}` > y0 ? TRACK : SER[0]), note = (y) => y + (`${y}` > y0 ? " · tracked in paper" : "");
  bars($("#a-years"), years, [{ name: "Net profit", values: years.map((y) => st[y].net_usd) }], { yfmt: moneyAxis, tfmt: money, color: hue, title: note });
  bars($("#a-bps"), years, [{ name: "Net, bp", values: years.map((y) => st[y].net ?? null) }], { tfmt: bp, color: hue, title: note });
  const c = A.hist.counts[R] || A.hist.counts.all, mid = A.hist.mid;
  bars($("#a-hist"), mid, [{ name: "Trades", values: c }], { yfmt: (v) => fmt.big(v), tfmt: fmt.int, color: (m) => (m < 0 ? C.neg : m > 0 ? SER[0] : C.text2), every: 5,
    tick: (m) => numAxis(m), title: (m) => (m === mid[0] ? `${numAxis(m)} bp or less` : m === mid[mid.length - 1] ? `${numAxis(m)} bp or more` : `${numAxis(m - A.hist.step / 2)} to ${numAxis(m + A.hist.step / 2)} bp`) });
  lines($("#a-n"), x.date, [{ name: "Trades a day", values: trailing(x.n, 21), color: SER[0], track: true }], { ...opt, yfmt: numAxis, tfmt: (v) => fmt.n(v, 1) });
  if ($("#a-legs")) {
    const lo = x.gross_long.map((v, i) => v - x.cost_long[i]), sh = x.net.map((v, i) => v - lo[i]);
    ser = [{ name: "Long", values: cum(lo), color: SER[0] }, { name: "Short", values: cum(sh), color: SER[1] }];
    leg("a-legs", ser); lines($("#a-legs"), x.date, ser, { ...opt, yfmt: moneyAxis, tfmt: money });
  }
  hbars($("#a-corr"), [...A.corr].sort((a, b) => b.v - a.v).map((r) => ({ label: r.name, value: r.v })), {});
  if (T.days) {
    const net = A.daily.net.slice(t0), g = A.daily.gross.slice(t0);
    ser = [{ name: "Net", values: cum(net), color: TRACK }, { name: "Gross", values: cum(g), color: SER[1] }];
    const range = usual(mean, sd, net.length);
    $("#leg-a-new").replaceChildren(legend([...ser, { name: "Usual range from the backtest", color: C.text2 }]));
    lines($("#a-new"), dates.slice(t0), [...ser, ...range], { yfmt: moneyAxis, tfmt: money, height: 240 });
  }
}

function tradeTable(rows, since) {
  if (!rows.length) return h("p", { class: "muted" }, "No trades.");
  return grid([["Stock", (r) => r.symbol, null, "", true], ["In", (r) => `${fmt.date(r.session)}, ${minute(r.t)}`, null, "", true], ["Out", (r) => `${fmt.date(r.exit)}, ${minute(r.x_t)}`, null, "", true],
    ["Side", (r) => (r.side > 0 ? "Long" : "Short"), null, "", true], ["Hedge", (r) => r.hedge, null, "", true], ["Size", (r) => r.usd, money],
    ["Gross, bp", (r) => r.gross, bp, "After the hedge"], ["Cost, bp", (r) => r.cost, bp], ["Net profit", (r) => r.net_usd, cents]], rows, { on: (r) => r.session >= since });
}
function paperTrades(rows) {
  const px = (v) => (v == null ? "–" : fmt.n(v, 2));
  return h("details", { class: "more", open: rows.length <= 12 }, h("summary", {}, `The ${rows.length} latest trades of the paper account`),
    grid([["Stock", (r) => r.symbol, null, "", true], ["Day", (r) => r.session, fmt.date, "", true], ["Side", (r) => (r.side > 0 ? "Long" : "Short"), null, "", true], ["Shares", (r) => `${r.filled} of ${r.wanted}`],
      ["In, ours", (r) => r.model_entry, px, "At Massive's prices"], ["In, paper", (r) => r.paper_entry, px], ["Out, ours", (r) => r.model_exit, px], ["Out, paper", (r) => r.paper_exit, px],
      ["Our system", (r) => r.model, cents], ["Paper", (r) => r.paper, cents], ["Difference", (r) => r.difference, cents], ["", (r) => (r.state === "open" ? "open" : r.why || ""), null, "", true]], rows));
}

// --------------------------------------------------------------------------- one strategy
function strategyPage(main, D) {
  const K = D.capital, st = D.sizings.find((x) => x.key === I.sizing) || D.sizings[0], since = D.tracked_since;
  const Tr = st.stats.tracked, B = st.stats.before, all = st.daily.date, [t0] = cut(all, "tracked", since, D.last), nT = all.length - t0;
  if (I.srange === "tracked" && !nT) I.srange = "all";
  const R = I.srange, [i0, i1] = cut(all, R, since, D.last), P = st.stats[R] || {};
  const x = Object.fromEntries(Object.entries(st.daily).map(([k, v]) => [k, v.slice(i0, i1)]));
  const head = h("div", { class: "page-head" }, h("h1", {}, D.title),
    h("div", { class: "pills" }, badge(since), h("span", { class: "pill" }, "Created " + fmt.date(D.created)), h("span", { class: "pill" }, `${D.alphas.length} alphas`), h("span", { class: "pill" }, `${money(K)} of capital`)),
    h("p", { class: "desc" }, "Each alpha waits for its own trigger, buys or shorts the stock, hedges with a sector fund and leaves by a fixed rule, mostly the same day. " +
      "A position is $25k, less in volatile stocks, times its alpha's weight: every quarter alphas that did better over the last two years get more, up to double. " +
      "Open stock positions never exceed the capital; when more is asked for, all orders of that minute shrink alike. Net is after modelled spread, price impact, borrow and hedge costs."));

  const net = st.daily.net.slice(t0), sum = net.reduce((a, v) => a + v, 0) * K, mean = B.ret_net / 252 * K, sd = B.vol / Math.sqrt(252) * K;
  const pr = (r, k) => (r[1] ? r[1][k] ?? null : null), pc = (v) => fmt.pct(v), first = { sum_net: nT ? sum / K : null, days: nT, ...(Tr || {}) };
  const tracked = h("div", { class: "card trackcard" }, h("h2", {}, "Since we started tracking it in paper"),
    h("p", { class: "sub" }, `From ${fmt.date(since)}. Our own system at Massive's prices, beside its backtest.`),
    grid([["", (r) => r[0], null, "", true], ["Sessions", (r) => pr(r, "days"), fmt.int], ["Trades a day", (r) => pr(r, "trades"), fmt.int], ["Gross, bp", (r) => pr(r, "bp_gross"), bp, "Per dollar bought or shorted"], ["Cost, bp", (r) => pr(r, "bp_cost"), bp],
      ["Net, bp", (r) => pr(r, "bp_net"), bp], ["Days up", (r) => pr(r, "hit"), (v) => fmt.pct(v, 0)], ["Net profit", (r) => (r[1].sum_net == null ? null : r[1].sum_net * K), money],
      ["Net a session", (r) => (r[1].days ? r[1].sum_net * K / r[1].days : null), money], ["Best day", (r) => pr(r, "best"), (v) => money(v * K)], ["Worst day", (r) => pr(r, "worst"), (v) => money(v * K)], ["Max drawdown", (r) => pr(r, "mdd"), pc],
      ["Net Sharpe", (r) => (r[1].days >= ENOUGH ? pr(r, "sr_net") : null), (v) => fmt.n(v), `Shown from ${ENOUGH} sessions on`]], [["Backtest", B], ["Tracked in paper", first]], { on: (r) => r[1] === first }),
    nT ? h("div", {}, h("div", { id: "leg-s-new", style: "margin-top:16px" }), h("div", { id: "s-new" }), h("p", { class: "note" }, usualText(mean, sd, nT, sum) + (nT < ENOUGH ? " Too few sessions to judge it yet." : "")))
      : h("p", { class: "note" }, `Our own results are computed up to ${fmt.date(D.last)}, so there is nothing to show yet.`),
    h("h3", { class: "sub-head" }, "In the paper account"), accountBox(D.account));

  const tiles = h("div", { class: "tiles" },
    tile("Net Sharpe", fmt.n(P.sr_net), `gross ${fmt.n(P.sr_gross)}`),
    tile("Net return a year", fmt.pct(P.ret_net), `${usdOr(P.ret_net == null ? null : P.ret_net * K)}; gross ${fmt.pct(P.ret_gross)}`),
    tile("Max drawdown", fmt.pct(P.mdd), `longest below a peak ${fmt.int(P.under)} sessions`),
    tile("Volatility a year", fmt.pct(P.vol), `best day ${fmt.pct(P.best)}, worst ${fmt.pct(P.worst)}`),
    tile("Days with a profit", fmt.pct(P.hit, 0), `of ${fmt.int(P.days)} sessions, net`),
    tile("Trades a day", fmt.int(P.trades), `${fmt.int(P.n_long)} long, ${fmt.int(P.n_short)} short; busiest day ${fmt.int(P.trades_max)}`),
    tile("Stocks traded a day", fmt.int(P.names), `from ${fmt.n(P.alphas, 1)} alphas; ${fmt.n(P.etfs, 1)} ETFs as hedges`),
    tile("Average order", money(P.order_mean), `${money(P.p50)} on the median day; smaller on busy days`),
    tile("Turnover a day", fmt.pct(P.turnover, 0), `of capital, buys plus sells; hedges ${fmt.pct(P.hedge_turnover, 0)} more`),
    tile("Capital in use", fmt.pct(P.peak, 0), `average of each day's highest; ${fmt.pct(P.overnight, 0)} entered to hold overnight`),
    tile("Costs a year", fmt.pct(P.cost_ann), `${bp(P.bp_cost)} bp per $ traded, of ${bp(P.bp_gross)} bp earned`),
    tile("Beta to the S&P 500", fmt.n(P.beta), `correlation ${fmt.n(P.corr_spy)}`));

  const years = Object.keys(st.stats).filter((k) => /^\d{4}$/.test(k)).sort();
  const avg = segmented([[1, "Daily"], [21, "21-day mean"], [63, "63-day mean"]], I.avg, (k) => { I.avg = k; render(); }, "Averaging");
  main.replaceChildren(h("div", { class: "page" }, crumbs(D.title), head, tracked,
    h("div", { class: "card-head bar" }, h("h2", { class: "section-title" }, "Statistics"),
      segmented(ALL_SPANS.filter(([k]) => k !== "tracked" || nT), R, (k) => { I.srange = k; render(); }, "Years"),
      h("div", { class: "sizer" }, h("span", { class: "hint" }, "Position size"), segmented(D.sizings.map((t) => [t.key, t.label]), st.key, (k) => { I.sizing = k; render(); }, "Position size"))),
    card("Profit and loss", `Cumulative dollars on ${money(K)}, not compounded: $10k is 1% of capital.`, "s-cum"),
    tiles,
    pair(card("Drawdown, net", "Fall of the cumulative net profit from its last peak, in percent of capital.", "s-dd"), card("Rolling 1-year Sharpe", "Trailing 252 sessions.", "s-roll")),
    strategyAlphas(D, st, R, P),
    pair(card("Sharpe by year", null, "s-years"), card("Return by year", "Percent of capital.", "s-yret")),
    strategyYears(st, years, R),
    monthly(x.date, x.net, { f: (v) => (100 * v).toFixed(1).replace("-", "−"), tf: (v) => fmt.pct(v, 2), since, sub: "Percent of capital." }),
    card("Stocks and trades a day", "Different stocks entered each session, and the long and short trades (orders of $100 or more).", "s-names", avg),
    pair(card("Turnover", "Stocks bought plus sold, and the ETF hedges, as a share of capital. The averaging above applies.", "s-to"), card("Capital in use", "Highest share of capital in open positions during the day, and the part entered to be held overnight.", "s-peak")),
    pair(card("Order size", "Median and 90th percentile order. $25k is the limit for one alpha in one stock.", "s-size"), card("Concentration", "Largest single stock of the day and the 10 largest together, as a share of capital.", "s-conc")),
    card("Long and short trades", "Cumulative gross profit, each trade after its hedge.", "s-legs"),
    strategyCosts(D, st),
    h("div", { class: "card" }, h("h2", {}, "How alike the alphas are"), h("p", { class: "sub" }, "Correlation of their daily net profit in the strategy, 2012-21. Near zero means they win and lose on different days."), h("div", { id: "s-corr", style: "overflow-x:auto" })),
    strategyNotes()));

  const dates = x.date, opt = { since }, has = nT > 0 && i1 > t0;
  const draw = (id, ser, o = {}, trk = false) => { if (ser.length > 1 || trk) $("#leg-" + id).replaceChildren(legend(ser, trk)); lines($("#" + id), dates, ser, { ...opt, ...o }); };
  const usdCum = (a) => cum(a).map((v) => v * K), share = cum(x.net);
  draw("s-cum", [{ name: "Net", values: usdCum(x.net), color: SER[0], track: true }, { name: "Gross", values: usdCum(x.gross), color: SER[1] }, { name: "Costs paid", values: usdCum(x.cost), color: SER[2] }],
    { height: 320, yfmt: moneyAxis, tfmt: money, extra: (i) => tipRow("Net, % of capital", fmt.pct(share[i], 1)) }, has);
  draw("s-dd", [{ name: "Drawdown", values: drawdown(x.net), color: SER[0], track: true }], { area: true, tfmt: (v) => fmt.pct(v, 2) });
  draw("s-roll", [{ name: "Net", values: rollingSharpe(st.daily.net).slice(i0, i1), color: SER[0], track: true }, { name: "Gross", values: rollingSharpe(st.daily.gross).slice(i0, i1), color: SER[1] }], { yfmt: numAxis, tfmt: (v) => fmt.n(v) }, has);
  const width = I.avg === 1 ? 1.25 : 2, line = (name, k, i) => ({ name, values: trailing(x[k], I.avg), color: SER[i], width }), p0 = (v) => fmt.pct(v, 0);
  draw("s-names", [line("Stocks", "names", 0), line("Long trades", "n_long", 1), line("Short trades", "n_short", 2)], { height: 280, yfmt: fmt.int, tfmt: fmt.int, extra: (i) => tipRow("Alphas active that day", x.alphas[i]) });
  draw("s-to", [line("Stocks", "turnover", 0), line("ETF hedges", "hedge_turnover", 1)], { yfmt: p0, tfmt: p0 });
  draw("s-peak", [line("Highest of the day", "peak", 0), line("Held overnight", "overnight", 1)], { yfmt: p0, tfmt: p0 });
  draw("s-size", [line("Median", "p50", 0), line("90th percentile", "p90", 1)], { yfmt: moneyAxis, tfmt: money });
  draw("s-conc", [line("Largest stock", "max_pos", 0), line("10 largest", "top10", 1)], { tfmt: (v) => fmt.pct(v, 1) });
  draw("s-legs", [{ name: "Long trades", values: usdCum(x.pnl_long), color: SER[0] }, { name: "Short trades", values: usdCum(x.pnl_short), color: SER[1] }], { yfmt: moneyAxis, tfmt: money });
  const by = (k, name, i) => ({ name, values: years.map((y) => st.stats[y][k]), color: SER[i] });
  let ser = [by("sr_net", "Net", 0), by("sr_gross", "Gross", 1)];
  $("#leg-s-years").replaceChildren(legend(ser)); bars($("#s-years"), years, ser);
  ser = [by("ret_net", "Net", 0), by("ret_gross", "Gross", 1)];
  $("#leg-s-yret").replaceChildren(legend(ser)); bars($("#s-yret"), years, ser, { yfmt: pctAxis, tfmt: (v) => fmt.pct(v, 1) });
  heatmap($("#s-corr"), st.alphas.map((r) => r.trade), st.corr);
  if (nT) {
    ser = [{ name: "Net", values: usdCum(net), color: TRACK }, { name: "Gross", values: usdCum(st.daily.gross.slice(t0)), color: SER[1] }];
    $("#leg-s-new").replaceChildren(legend([...ser, { name: "Usual range from the backtest", color: C.text2 }]));
    lines($("#s-new"), all.slice(t0), [...ser, ...usual(mean, sd, nT)], { yfmt: moneyAxis, tfmt: money, height: 240 });
  }
}

function strategyAlphas(D, st, R, P) {
  const K = D.capital, q = ["is", "cf", "ho"].includes(R) ? R : "all", tot = st.stats[q]?.ret_net;
  const cols = [
    ["Alpha", (r) => r.trade, (v) => h("a", { class: "name", href: alphaHref(v), tabindex: -1 }, v), "", true], ["What it trades", (r) => r.title, (v) => h("span", { class: "muted wrap" }, v), "", true],
    ["Trades a year", (r) => r[q].a_year, fmt.int, "Trades of $100 or more in this strategy"],
    ["2012-21", (r) => r.is?.gross, bp, "Gross edge, basis points per dollar traded, hedged"], ["2022-23", (r) => r.cf?.gross, bp, "Gross edge, basis points per dollar traded, hedged"], ["2024-26", (r) => r.ho?.gross, bp, "Gross edge, basis points per dollar traded, hedged"],
    ["Cost", (r) => r[q].cost, bp, "Modelled cost, basis points per dollar traded"], ["Weight now", (r) => (r.weights ? r.weights[r.weights.length - 1] : null), (v) => fmt.n(v), "Multiplier on the position size this quarter; 1 is neutral, 0.5 to 2 is possible"],
    ["Order", (r) => r[q].size, money, "Average dollars a trade in this strategy"], ["Net a year", (r) => (r[q].ret == null ? null : r[q].ret * K), money, "Net profit a year in this strategy"],
    ["Share", (r) => (tot > 0 ? r[q].ret / tot : null), (v) => fmt.pct(v, 0), "Part of the strategy's net profit"], ["Net Sharpe", (r) => r[q].sharpe, (v) => fmt.n(v), "Of its daily net profit in this strategy"],
    ["Tracked", (r) => (D.last >= D.tracked_since ? r.tracked * K : null), money, "Net profit in this strategy since tracking began"]];
  const { j, desc } = I.srt, rows = [...st.alphas].sort((a, b) => {
    const x = cols[j][1](a), y = cols[j][1](b);
    if (x == null || y == null) return (x == null) - (y == null);
    return (typeof x === "string" ? x.localeCompare(y) : x - y) * (desc ? -1 : 1);
  });
  return h("div", { class: "card" }, h("h2", {}, `Its ${st.alphas.length} alphas`),
    h("p", { class: "sub" }, `The three edges are before costs with every trade at full size; the other columns are what the alpha does in this strategy, ${q === "all" ? "all years" : spanName(q)}. Click a row for the alpha's page.`),
    grid(cols, rows, { click: (r) => go(alphaHref(r.trade)), by: I.srt, sort: (k) => { I.srt = { j: k, desc: I.srt.j === k ? !I.srt.desc : k > 1 }; render(); } }));
}

function strategyYears(st, years, R) {
  const g = (k) => (r) => r[2][k] ?? null, p1 = (v) => fmt.pct(v), p0 = (v) => fmt.pct(v, 0), n2 = (v) => fmt.n(v);
  return h("div", { class: "card" }, h("h2", {}, "By period"),
    h("p", { class: "sub" }, "Returns a year in percent of capital; trades, stocks, turnover and capital in use are means a session; bp are per dollar of stock bought or shorted."),
    grid([["Period", (r) => r[1], null, "", true], ["Net Sharpe", g("sr_net"), n2], ["Gross Sharpe", g("sr_gross"), n2], ["Net return", g("ret_net"), p1], ["Gross return", g("ret_gross"), p1], ["Volatility", g("vol"), p1], ["Max drawdown", g("mdd"), p1],
      ["Days up", g("hit"), p0], ["Trades a day", g("trades"), fmt.int], ["Stocks a day", g("names"), fmt.int], ["Order", g("order_mean"), money], ["Turnover", g("turnover"), p0], ["Capital in use", g("peak"), p0],
      ["Gross, bp", g("bp_gross"), bp], ["Cost, bp", g("bp_cost"), bp], ["Long", g("ret_long"), p1], ["Short", g("ret_short"), p1]],
    [...years.map((y) => [y, y, st.stats[y]]), ...["is", "cf", "ho", ...(st.stats.tracked?.days >= ENOUGH ? ["tracked"] : []), "all"].filter((k) => st.stats[k]).map((k) => [k, spanName(k), st.stats[k]])], { on: (r) => r[0] === R, strong: (r) => r[0].length !== 4 }));
}

function strategyCosts(D, st) {
  const span = [["is", "2012-21"], ["cf", "2022-23"], ["ho", "2024-26"]], cells = (q) => [fmt.pct(q?.ret_net), fmt.n(q?.sr_net), fmt.pct(q?.mdd)];
  const rows = [...D.sizings.map((t) => [`${t.label}, costs as modelled`, (p) => cells(t.stats[p]), t.key === st.key]), ...[5, 10].map((b) => [`${st.label}, ${b} bp more on every trade`, (p) => cells(st.stats[p]?.["plus" + b]), false])];
  const table = grid([["Version", (r) => r[0], null, "", true], ...span.flatMap(([p]) => ["Net return", "Net Sharpe", "Max drawdown"].map((t, i) => [t, (r) => r[1](p)[i]]))], rows, { on: (r) => r[2] });
  table.querySelector("thead").prepend(h("tr", { class: "groups" }, h("th", {}), span.map(([, t]) => h("th", { colspan: 3 }, t))));
  return h("div", { class: "card" }, h("h2", {}, "Position size and higher costs"),
    h("p", { class: "sub" }, "Volatility: $25k, but less in stocks that move more than 2% a day, down to $5k. Alpha weights: that size times 0.5 to 2, never over $25k, set each quarter half way between 1 and the best mean-variance mix of the last two years. Equal dollars: $25k each. Most of the money enters in auctions, whose real cost only live orders can show."), table);
}

function strategyNotes() {
  const li = (b, t) => h("li", {}, h("b", {}, b + " "), t);
  return h("div", { class: "card" }, h("h2", {}, "Definitions"), h("ul", { class: "defs" },
    li("How far to trust it.", "The alphas were found on 2012-21 and chosen on 2022-23. Seven of the first 22 were removed after looking at 2024-26, so no backtest year is an untouched test. The insider alphas (EV110, EV111) have no backtest data after 1 October 2026."),
    li("Turnover.", "Dollars of stock entered plus dollars closed that day, over the capital. 200% means the whole capital was put to work and taken out again."),
    li("Trades.", "One alpha entering one stock. Two alphas in the same stock are two trades and one stock."),
    li("Alpha weights", "were chosen after their 2024-26 result was known. Until 2014 there are not two years of history, so every weight is 1. The gain over plain volatility sizing is small and may be luck."),
    li("EV110", "is one signal with two exits, at half size each. LL21 is skipped where LL25 already trades the same stock on the same side."),
    li("Removed on 23 December 2026:", "EV122, CR-06, E-01 down, RT-02 and LL58 lost or did not earn their costs on 2024-26; EV12's edge went almost entirely to costs; E-01 up tied up capital for six nights that the others use better.")));
}

"use strict";
// The Daily tab: the good alphas of the daily research, with a page for each. Uses app.js, charts.js and the small helpers of intraday.js.
// Data: GET /api/daily, /api/daily/alpha?id= (veyra.dashboard.daily). Everything is 2012-2023: nothing here is tracked in paper yet.

const Y = { view: "alphas", id: null, got: {}, error: {}, loading: {}, at: {}, span: "all", auction: "both", sort: { j: 3, desc: true }, range: "all" };
const DAILY_SPANS = [["all", "2012-23"], ["early", "2012-17"], ["late", "2018-23"], ["recent", "2020-23"]];
const AUCTION = { close: "Closing auction", open: "Opening auction" };
const CHECK = { passed: "No look-ahead found", waiting: "Look-ahead check waiting", open: "Look-ahead check unclear", failed: "Look-ahead found" };
const dailyHref = (id) => `#daily/alpha/${id}`;
const pc = (v) => fmt.pct(v, 1), pc2 = (v) => fmt.pct(v, 2), sr = (v) => fmt.n(v);

function dailyRoute([view, id]) {
  Y.view = view === "alpha" && id ? view : view === "strategies" ? view : "alphas";
  Y.id = id || null;
  Y.opened = Date.now();
}
function dailyReload() { Y.got = {}; Y.error = {}; render(); }

async function dailyGet(url) {
  if (Y.loading[url]) return;
  Y.loading[url] = true;
  delete Y.error[url];
  try {
    const r = await fetch(url), j = await r.json();
    if (!r.ok || j.error) throw new Error(j.error || r.statusText);
    Y.got[url] = j;
  } catch (e) {
    Y.error[url] = String(e.message || e);
    delete Y.got[url];
  } finally {
    Y.at[url] = Date.now();
    Y.loading[url] = false;
    if (S.tab === "daily") render();
  }
}

function renderDaily(main) {
  const list = "/api/daily", url = Y.view === "alpha" ? `${list}/alpha?id=${encodeURIComponent(Y.id)}` : list, D = Y.got[url];
  if (url !== list && !Y.got[list] && !Y.error[list]) dailyGet(list); // the count beside the tab, and the list for the way back
  if (Y.got[list]) $("#count-daily").textContent = Y.got[list].alphas.length;
  if (!D) {
    main.replaceChildren(h("div", { class: "page" }, Y.view === "alpha" ? dailyCrumbs("Alpha") : null, Y.error[url]
      ? h("div", { class: "card" }, h("h2", {}, "Could not load this page"), h("p", { class: "error" }, Y.error[url]))
      : h("p", { class: "empty" }, "Loading…")));
    if (!Y.error[url] || Y.opened - Y.at[url] > FRESH) dailyGet(url);
    return;
  }
  if (Y.opened - Y.at[url] > FRESH) dailyGet(url); // shown as it was, and drawn again when the answer is there
  $("#built").textContent = D.last ? "Results to " + fmt.date(D.last) : "";
  const y = scrollY, was = document.activeElement?.dataset?.focus;
  ({ alphas: dailyList, strategies: dailyStrategies, alpha: dailyPage })[Y.view](main, D);
  if (was) [...main.querySelectorAll("[data-focus]")].find((e) => e.dataset.focus === was)?.focus({ preventScroll: true });
  scrollTo(0, y);
}

const dailyCrumbs = (name) => h("nav", { class: "crumbs", "aria-label": "Path" }, h("a", { href: "#daily/alphas" }, "Alphas"), h("span", { "aria-hidden": "true" }, "›"), h("span", {}, name));
const dailyNote = (more = "") => h("p", { class: "note" }, "All years here, 2012-23, were used to find these alphas, so expect less from them in the future. 2024-26 has not been looked at." + more);
function dailyHead() {
  return [h("div", { class: "page-head" }, h("h1", {}, "Daily"),
    h("p", {}, Y.view === "alphas" ? "The daily alphas that look good so far. Click one for its page." : "Strategies built from the daily alphas.")),
  segmented([["alphas", "Alphas"], ["strategies", "Strategies"]], Y.view, (k) => go("#daily/" + k), "Alphas or strategies")];
}
function dailyStrategies(main) {
  main.replaceChildren(h("div", { class: "page wide" }, ...dailyHead(),
    h("div", { class: "card blank" }, h("h2", {}, "No daily strategies yet"), h("p", {}, "The combined book is still being tested. It will appear here."))));
}

// --------------------------------------------------------------------------- the list
function dailyList(main, D) {
  const P = Y.span, st = (k) => (a) => a.stats[P]?.[k] ?? null, by = Object.fromEntries(D.alphas.map((a) => [a.id, a]));
  const flags = (a) => [a.missing ? h("span", { class: "error" }, " · not computed yet") : null, a.luck ? " · could be luck" : null, a.check === "passed" ? null : " · " + CHECK[a.check].toLowerCase()];
  const cols = [
    ["Alpha", Object.assign((a) => a.id, { text: (a) => a.title }), (v) => h("div", {}, h("a", { class: "name", href: dailyHref(v), tabindex: -1 }, by[v].title), h("div", { class: "muted small wrap" }, by[v].name.replace(/^lab_/, ""), flags(by[v]))), "", true],
    ["Trades at", (a) => (a.at === "close" ? "Close" : "Open"), null, "In the closing or the opening auction", true],
    ["Gross Sharpe", st("sr_gross"), sr, "Before costs"],
    ["Net Sharpe", st("sr_net"), sr, "After modelled costs and borrowing, for a $1M book"],
    ["Gross a year", st("ret_gross"), pc, "Percent of a $1M book without leverage"],
    ["Net a year", st("ret_net"), pc, "Percent of a $1M book without leverage"],
    ["Volatility", st("vol"), pc, "A year, percent of the book"],
    ["Max drawdown", st("mdd"), pc, "Largest fall from a peak, net"],
    ["Turnover a day", st("turnover"), (v) => fmt.pct(v, 0), "Stock bought and sold, percent of the book"],
    ["Net, bp", st("bp_net"), bp, "Net profit per dollar traded, in basis points (0.01%)"],
    ["2012 to 2023", fixed((a) => sparkLine(a.spark)), null, "Cumulative net profit", true],
  ];
  const shown = D.alphas.filter((a) => Y.auction === "both" || a.at === Y.auction), { j, desc } = Y.sort, n = (at) => D.alphas.filter((a) => a.at === at).length;
  const rows = sorted(shown, cols[j][1].text || cols[j][1], desc);
  const table = grid(cols, rows, { cls: "alphas daily", click: (a) => go(dailyHref(a.id)), by: Y.sort, sort: (k) => { Y.sort = { j: k, desc: Y.sort.j === k ? !Y.sort.desc : k > 1 }; render(); } });
  const waiting = D.alphas.filter((a) => a.check === "waiting").length, luck = D.alphas.filter((a) => a.luck).length;
  main.replaceChildren(h("div", { class: "page wide" }, ...dailyHead(),
    h("div", { class: "card" },
      h("div", { class: "card-head" }, h("div", {}, h("h2", {}, `${D.alphas.length} alphas`), h("p", { class: "sub" }, "Each alpha traded on its own with $1M: about $500k long and $500k short. Click a heading to sort.")),
        h("div", { style: "display:flex;gap:10px;flex-wrap:wrap" },
          segmented([["both", "Both"], ["close", `Close (${n("close")})`], ["open", `Open (${n("open")})`]], Y.auction, (k) => { Y.auction = k; render(); }, "Auction"),
          segmented(DAILY_SPANS, P, (k) => { Y.span = k; render(); }, "Years"))),
      table,
      h("p", { class: "note" }, `On the list: a net Sharpe above ${fmt.n(D.bar, 1)} over 2012-23, and clearly different from the better ones. From ${fmt.int(D.tested.close)} tests at the close and ${fmt.int(D.tested.open)} at the open, ${fmt.int(D.good)} were above ${fmt.n(D.bar, 1)}; ${fmt.int(D.good - D.out.length - D.alphas.length)} are close relatives, shown on the pages, and ${fmt.int(D.out.length)} were left out because of a known fault.`),
      luck ? h("p", { class: "note" }, `"Could be luck" (${luck}): after this many tries, the best alpha without any real edge would also reach a gross Sharpe of about ${fmt.n(D.luck)}. These are below that.`) : null,
      waiting ? h("p", { class: "note" }, `"Look-ahead check waiting" (${waiting}): the lab has not yet tested whether the signal uses anything it could not have known at the time.`) : null),
    dailyNote()));
}

// --------------------------------------------------------------------------- one alpha
const halfLife = (n) => (n ? `Yes, the position moves slowly towards the signal: half of the way in ${fmt.int(n)} session${n === 1 ? "" : "s"}. This left the most after costs.` : "No, the position follows the signal at once. This left the most after costs.");
function dailyCut(dates, span) {
  const [a, b] = { all: ["0", "9"], early: ["0", "2018"], late: ["2018", "9"], recent: ["2020", "9"] }[span];
  const i = dates.findIndex((d) => d >= a), j = dates.findIndex((d) => d >= b);
  return [i < 0 ? dates.length : i, j < 0 ? dates.length : j];
}

function dailyPage(main, A) {
  const L = A.lab, when = A.at === "close" ? ["15:45", "the closing auction of the same day"] : ["09:25", "the opening auction of the same day"];
  const head = h("div", { class: "page-head" }, h("h1", {}, A.title),
    h("div", { class: "pills" }, h("span", { class: "pill" }, AUCTION[A.at]), h("span", { class: "pill" }, CHECK[A.check]), A.luck ? h("span", { class: "pill" }, "Could be luck") : null,
      h("span", { class: "pill" }, "Long and short"), h("span", { class: "pill" }, "Tested " + fmt.date(A.created.slice(0, 10))), h("span", { class: "pill" }, `Test #${A.id}`)),
    h("p", { class: "desc" }, A.idea));
  if (A.missing) {
    main.replaceChildren(h("div", { class: "page" }, dailyCrumbs(A.title), head, h("div", { class: "card" }, h("h2", {}, "Not computed yet"), h("p", { class: "note" }, A.trouble || "Run `veyra lab pages`."))));
    return;
  }
  const R = Y.range, P = A.stats[R] || {}, [i0, i1] = dailyCut(A.daily.date, R), x = Object.fromEntries(Object.entries(A.daily).map(([k, v]) => [k, v.slice(i0, i1)]));
  const out = { "industry+style": "The market, the industry and the usual styles (size, momentum, volatility and others) are taken out.", industry: "The market and the industry are taken out.", market: "The market is taken out." };
  const rules = h("div", { class: "card" }, h("h2", {}, "How it trades"),
    h("dl", { class: "rules" }, [["Signal", A.signal], ["Stocks", `The 2,000 largest US stocks; ${fmt.int(A.held.positions)} positions on an average day, the largest about ${money(A.held.largest * A.capital)}`],
      ["Trades", `Decided at ${when[0]} on everything known by then, traded in ${when[1]}`], ["Smoothing", halfLife(L.net_halflife)],
      ["Neutral", out[L.neutral] || L.neutral], ["Data", A.data], ["Watch out", A.watch]].filter(([, v]) => v).flatMap(([k, v]) => [h("dt", {}, k), h("dd", {}, v)])));
  const tiles = h("div", { class: "tiles" },
    tile("Net Sharpe", sr(P.sr_net), `gross ${sr(P.sr_gross)}` + (L.net_halflife && R === "all" ? `; without smoothing ${sr(L.sharpe)}` : "")),
    tile("Net return a year", pc(P.ret_net), `${money(P.ret_net * A.capital)} on $1M; gross ${pc(P.ret_gross)}`),
    tile("Costs a year", pc(P.ret_cost + P.ret_borrow), `trading ${pc(P.ret_cost)}, borrowing ${pc(P.ret_borrow)}`),
    tile("Volatility", pc(P.vol), "a year, net"),
    tile("Max drawdown", pc(P.mdd), `longest below a peak ${fmt.int(P.under)} sessions`),
    tile("t of the gross profit", bp(P.t), "above 2 is unlikely to be luck for a single try; here there were hundreds"),
    tile("Turnover a day", fmt.pct(P.turnover, 0), `${money(P.turnover * A.capital)} bought and sold`),
    tile("Net per dollar traded", bp(P.bp_net) + " bp", `gross ${bp(P.bp_gross)}, cost ${bp(P.bp_cost)}`),
    tile("Days with a profit", fmt.pct(P.hit, 0), "net"),
    tile("Best and worst day", `${pc2(P.best)} / ${pc2(P.worst)}`, "net"),
    tile("Long and short", `${pc(P.ret_long)} / ${pc(P.ret_short)}`, `gross a year against the market; Sharpe ${sr(P.sr_long)} and ${sr(P.sr_short)}`),
    tile("Positions", fmt.int(P.names), "on an average day"));
  const years = Object.keys(A.stats).filter((k) => /^\d{4}$/.test(k)).sort();
  const table = grid([["Period", (r) => r[1], null, "", true], ["Gross Sharpe", (r) => r[2].sr_gross, sr], ["Net Sharpe", (r) => r[2].sr_net, sr], ["Gross", (r) => r[2].ret_gross, pc, "A year"], ["Costs", (r) => r[2].ret_cost + r[2].ret_borrow, pc, "A year, with borrowing"],
    ["Net", (r) => r[2].ret_net, pc, "A year"], ["Volatility", (r) => r[2].vol, pc], ["Max drawdown", (r) => r[2].mdd, pc], ["Turnover a day", (r) => r[2].turnover, (v) => fmt.pct(v, 0)], ["Long", (r) => r[2].ret_long, pc, "Gross a year"], ["Short", (r) => r[2].ret_short, pc, "Gross a year"]],
  [...years.map((y) => [y, y, A.stats[y]]), ...DAILY_SPANS.map(([k, t]) => [k, t, A.stats[k]])], { on: (r) => r[0] === R, strong: (r) => r[0].length !== 4 });
  const SIZE = { low: "Least traded third", mid: "Middle third", high: "Most traded third" };
  const size = grid([["Stocks", (r) => SIZE[r.bucket] || r.bucket, null, "", true], ["Gross Sharpe", (r) => r.sharpe, sr], ["Gross a year", (r) => r.ann, pc2], ["Share of the profit", (r) => r.share, (v) => fmt.pct(v, 0)], ["Share of the book", (r) => r.gross_exposure / A.held.exposure, (v) => fmt.pct(v, 0)]], A.held.size);
  const names = grid([["Stock", (r) => r.ticker || r.id.split("@")[0], null, "", true], ["Profit a year", (r) => r.pnl_ann * A.capital, money, "Gross, on $1M"], ["Share of the profit", (r) => r.share, (v) => fmt.pct(v, 1)], ["Days held", (r) => r.days_held, fmt.int]], A.held.names);
  main.replaceChildren(h("div", { class: "page" }, dailyCrumbs(A.title), head, rules,
    h("div", { class: "card-head bar" }, h("h2", { class: "section-title" }, "Statistics"), segmented(DAILY_SPANS, R, (k) => { Y.range = k; render(); }, "Years")),
    dailyNote(),
    card("Profit and loss", "Cumulative, in percent of a $1M book without leverage. Net is after modelled spread, price impact and borrowing.", "d-cum"),
    tiles,
    pair(card("Drawdown, net", "Fall of the cumulative net profit from its last peak.", "d-dd"), card("Rolling 1-year Sharpe, net", "Trailing 252 sessions.", "d-roll")),
    pair(card("Net return by year", null, "d-years"), card("Sharpe by year", null, "d-srs")),
    h("div", { class: "card" }, h("h2", {}, "By period"), table),
    card("Long and short side", "Cumulative gross profit of the stocks it owns and of those it has shorted, each against the market.", "d-legs"),
    monthly(x.date, x.net, { f: (v) => fmt.n(v * 100, 1), tf: pc2, sub: "Percent of the book." }),
    pair(h("div", { class: "card" }, h("h2", {}, "By how much the stocks trade"), h("p", { class: "sub" }, "Before costs, 2012-23."), size),
      h("div", { class: "card" }, h("h2", {}, "Stocks that mattered most"), h("p", { class: "sub" }, "Largest gains and losses in all, before costs, 2012-23."), names)),
    pair(card("Turnover a day", "Mean of the last 21 sessions, percent of the book.", "d-turn"), card("How alike the other alphas are", "Correlation of the daily net profit. Near zero means they win and lose on different days. The 12 most alike.", "d-corr")),
    h("div", { class: "card" }, h("h2", {}, "Close relatives"), h("p", { class: "sub" }, A.like.length ? "Other tests above the bar that make their money on the same days. Only this one is on the list." : "No other test above the bar is like it."),
      A.like.length ? grid([["Test", (r) => `${r.name.replace(/^lab_/, "")} (#${r.id})`, null, "", true], ["Gross Sharpe", (r) => r.gross, sr], ["Net Sharpe", (r) => r.net, sr], ["Correlation", (r) => r.corr, sr]], [...A.like].sort((a, b) => b.net - a.net)) : null),
    h("details", { class: "card more" }, h("summary", {}, "The researcher's own description"), h("p", { class: "note", style: "white-space:pre-line" }, `${A.name}\n\n${A.thesis}`))));

  const leg = (id, ser) => $("#leg-" + id).replaceChildren(legend(ser));
  let ser = [{ name: "Net", values: cum(x.net), color: SER[0] }, { name: "Gross", values: cum(x.gross), color: SER[1] }];
  leg("d-cum", ser); lines($("#d-cum"), x.date, ser, { height: 320, tfmt: pc });
  lines($("#d-dd"), x.date, [{ name: "Drawdown", values: drawdown(x.net), color: SER[0] }], { area: true, tfmt: pc2 });
  lines($("#d-roll"), x.date, [{ name: "Net Sharpe", values: rollingSharpe(A.daily.net).slice(i0, i1), color: SER[0] }], { yfmt: numAxis, tfmt: sr });
  bars($("#d-years"), years, [{ name: "Net return", values: years.map((y) => A.stats[y].ret_net ?? null), color: SER[0] }], { yfmt: pctAxis, tfmt: pc });
  ser = [{ name: "Net", values: years.map((y) => A.stats[y].sr_net ?? null), color: SER[0] }, { name: "Gross", values: years.map((y) => A.stats[y].sr_gross ?? null), color: SER[1] }];
  leg("d-srs", ser); bars($("#d-srs"), years, ser);
  ser = [{ name: "Long", values: cum(x.long), color: SER[0] }, { name: "Short", values: cum(x.short), color: SER[1] }];
  leg("d-legs", ser); lines($("#d-legs"), x.date, ser, { tfmt: pc });
  lines($("#d-turn"), x.date, [{ name: "Turnover", values: trailing(x.turnover, 21), color: SER[0] }], { tfmt: pc });
  hbars($("#d-corr"), [...A.corr].sort((a, b) => Math.abs(b.v) - Math.abs(a.v)).slice(0, 12).sort((a, b) => b.v - a.v).map((r) => ({ label: (r.title.length > 42 ? r.title.slice(0, 41).trimEnd() + "…" : r.title) + (r.at === "open" && !/open$/.test(r.title) ? " (open)" : ""), value: r.v })), { left: 290 });
}

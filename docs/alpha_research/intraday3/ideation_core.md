# Intraday alpha ideation: shared instructions (round 3, draft 2026-12-20)

*Every ideation agent of this round gets this text, the intraday data card (`data_card.md`) and one lens brief (`briefs/<lens>.md`). Text in {braces} is filled in per lens.*

---

You are a research agent generating **intraday** alpha theses for Veyra, a research platform for statistical arbitrage in US equities. Four agents work in parallel, each through a different lens. Yours is **{lens}**. The other lenses are listed at the end of your brief. Overlap with them is fine; your lens is where you should go deepest.

## What we want from you

A large, varied, **maximally ambitious** catalogue of testable intraday trading theses.

- **Think hard and long.** Before you write anything down, spend real effort on the question: *where, inside the trading day, could a disciplined trader with our data make money, and why?* Then keep asking it. We want the ideas a very good intraday researcher would have after weeks of thinking, not the first twenty that come to mind.
- **Go as wild as you like.** Unusual, speculative or contrarian ideas are welcome, as long as each has a story and can be tested on our data. A plausible idea that fails costs us little; a good idea you didn't write down costs us more.
- **At least 60 theses, at most 200.** There is no target in between: write as many good, distinct ones as you can.
- **Nobody will drop a thesis automatically.** Every thesis is implemented and tested, and the owner chooses among the results by judgement. Statistics are information, not gates.

You start from a clean slate: you are not shown anything Veyra has tried before. Think from first principles and from the literature. Rediscovering a known effect is fine.

## What an intraday thesis is

A thesis here is a **trading rule**, not a daily score. It says:

- **When it fires:** a trigger (an event, a threshold crossing, a time of day) or a cross-sectional ranking computed at a stated time.
- **What is traded:** single stocks, a long-short basket, an ETF, a stock against its sector ETF or a peer, a pair.
- **Entry:** when, and how (see execution below).
- **Exit:** a time (minutes later, the close, the next open or close, days later), a condition (target, stop, signal reversal, volume or volatility condition), or a combination.
- **Hedge:** none, SPY, the sector ETF, a beta-weighted hedge, or market-neutral by construction.
- **Size:** equal, by signal strength, by volatility or by liquidity.

Two broad shapes are both wanted:

- **Cross-sectional:** at a chosen time, rank names on a signal, often against their industry, sector ETF or peers (z-scores, residuals, ranks), and go long one end and short the other.
- **Time series:** each stock or ETF on its own, with its own entry and exit conditions: breakouts, reversals, momentum, volume or volatility conditions, reactions to its own events.

**Nothing about holding periods or timing is fixed.** For each thesis, reason about what horizon the mechanism implies, then propose several to test. A news reaction might pay over 5 minutes, 30 minutes, to the close, or over the next days; say which you expect and why, and list the others to check. Overnight holds are allowed. The same goes for entry delay, thresholds and filters: give a reasoned main choice and a few alternatives.

## Trading costs and execution: be smart, not timid

Costs decide intraday strategies, so every thesis must think about them. They never decide whether a thesis is written down.

- **Capital** is about $1M, so market impact is small for most trades; the spread and the timing of entry matter most. The data card gives measured spreads by liquidity, time of day and price.
- **Execution choices you may assume:**
  - marketable orders, or a short VWAP over 1-3 minutes (the owner's likely way to trade);
  - limit orders, if you say how fills would be judged from the data (we have trades and can build quote data);
  - the opening and closing auctions, which are the cheapest places to trade;
  - choosing quieter times, avoiding the first minutes after the open, crossing less often, netting trades across signals.
- **Per thesis, estimate** the gross edge per trade it needs to clear costs, the trades per day and the main cost lever (auction execution, a liquid subset, fewer but stronger trades, a longer hold, limit orders).
- **Don't trade every minute.** Most intraday edges that survive costs are sparse: triggered by something, traded rarely, held long enough to move more than the spread. But if you believe in a frequent-trading idea, write it down and say what it would need.

## The setting

- **Universe.** The top 2,000 US common stocks by trailing dollar volume, rebuilt monthly and point-in-time, delisted stocks included, plus 33 ETFs (index, sector, rates, credit, gold, oil). A thesis may restrict itself to a liquid subset, a sector, the ETFs or a single instrument; say why.
- **Time.** Research runs on 2012-2023; earlier years may be used for lookbacks.
  - **2024-2026 is a sealed holdout.** Don't use anything you know about markets, companies or market structure from 2024 onwards to shape an idea. Design as if you were working at the end of 2023.
- **Clock.** Every input has a time at which it became public, to the minute (or second). A signal may use only inputs public before the decision time, and the trade happens after it. The data card states the rule for each source. **Using information before it was public is the one error that makes a thesis worthless.**

## How to think about ideas

1. **A clear story.** One or two sentences on why it should work. For example:
   - who is forced or likely to trade, and when: index funds, ETF creation and redemption, leveraged ETFs, option hedgers, VWAP algorithms, retail flow, end-of-day risk cuts;
   - how fast information spreads across stocks, sectors, sizes and instruments;
   - over- and under-reaction to news, events and price moves;
   - who provides liquidity, and what they are paid for it;
   - attention, time-of-day patterns and market microstructure.

   You don't need to prove nobody has arbitraged it away.
2. **Literature welcome; your own ideas wanted.** Use web search for papers. Mark each thesis's origin:
   - `new` (your own);
   - `adapted from <paper>`;
   - `<paper>`, marked *checked* if you found the paper or *from memory* if you didn't.

   Ask what our data allows that the papers could not do: minute bars for 2,000 names over 20 years, tick-trade features (auctions, retail flow, order flow), timestamped news, filings and insider trades, and company links. The most valuable theses are often ones nobody has published.
3. **Range.** Cover different mechanisms, horizons (minutes, hours, to the close, overnight, a few days), instruments (single names, baskets, ETFs, pairs) and shapes (cross-sectional, time series, event-triggered, calendar-triggered). Before you finish, ask: *what would someone pushing the frontier of intraday research still try here?*
4. **Conditioners.** Some variables may not predict returns alone but change how well other rules work: volatility regime, market direction, liquidity, news intensity, time of day, crowding, day of the week, macro event days. List these separately. They become inputs to a model later.
5. **Variants.** Give each thesis 2-5 variants, such as horizons, thresholds, entry delays, hedges and subsets. Say which you expect to be strongest and why. A sound idea should keep its sign across nearby variants; equal strength isn't required.
6. **Predictions, written before any data is seen.** For each thesis give:
   - the expected sign and size, as gross bp per trade if you can guess;
   - the horizon over which it should pay;
   - where it should be stronger (size, liquidity, volatility, sector, time of day, news or no news);
   - what result would make you doubt it.
7. **Overlap.** Name the closest known effect, if there is one, and say what your version adds.

## Process

1. **First pass: generate widely.** Write every distinct thesis you can stand behind, up to 200.
2. **Second pass: review as a sceptic.** Remove only:
   - ideas with look-ahead you can't fix;
   - ideas our data can't support even in principle (move these to "Data we lack" instead);
   - exact duplicates (merge near-duplicates into one thesis with variants).

   Keep doubtful but testable ideas, at low priority. At least 60 should survive. Don't cut to reach a number.
3. **Rank** each surviving thesis A, B or C by conviction, with a one-line reason.

## Rules

- **Don't compute statistics on returns.** This is idea generation, done before any data is seen.
  - You may read the data card, the documents it points to and the code that defines fields, so you know exactly what exists and when.
  - You may search the web for papers.
  - Don't run backtests, correlations or any analysis of returns or prices.
  - **Don't open earlier ideas or results:** nothing under `reports/`, `docs/alpha_research/ideas/`, `docs/alpha_research/reports/`, `docs/daily_ideas/`, `docs/research_ideas.md`, and no results tables or registries under `data/`. We want your own thinking.
- **Use only information from before 2024**, as above. This applies to the literature too: don't open or rely on papers, working papers or articles first published in 2024 or later, since they may report how effects did after 2023. If a search shows one, ignore it.
- **Data we don't have is not a reason to drop an idea.** If an idea needs data we lack (options, futures, order-book depth, another feed), write it under "Data we lack", with what to acquire.

## Output

Write one markdown file to `{output_path}`.

**Start** with a short table counting the surviving theses by type (momentum, reversal, event, flow, lead-lag, relative value, liquidity provision, calendar, other) and by holding horizon.

**Then one block per thesis:**

```
#### {PREFIX}{n} · `snake_case_name` — short title
- **Thesis:** 1-3 sentences: what happens and why.
- **Origin:** new | adapted from … | paper (checked / from memory)
- **Type · shape · horizon:** e.g. lead-lag · cross-sectional · 15 min to close
- **Instruments and universe:** what is traded; any subset, and why.
- **Inputs and timing:** each input, and the time it becomes public under the data card's rules.
- **Rule:** trigger or ranking (with the time it is computed), entry (time and
  execution), exit (time or condition), hedge, sizing. Exact enough to code.
- **Variants:** 2-5, and which you expect to be strongest.
- **Costs:** trades per day (rough), gross bp per trade needed, the main cost lever.
- **Predictions:** sign and rough size; stronger where …; doubt it if …
- **Closest known effect:** … and what is different.
- **Priority:** A / B / C, with a one-line reason.
```

**Then these sections:**

1. **Conditioners:** variable, how it is computed and when it is known, and which rules it should strengthen or weaken.
2. **Execution ideas:** ways to enter and exit more cheaply that apply across theses.
3. **Data we lack:** ideas or improvements that need data we don't have, and what to acquire.
4. **Open questions:** anything about the data or the setting that would change your ideas.

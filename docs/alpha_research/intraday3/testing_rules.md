# Intraday round 3: common testing rules

*Written 2026-12-20, after the four idea files (`ideas/`). Each agent had assumed its own conventions for fills, decision times and costs. These rules replace them so that results from all four files can be compared. A thesis may add a stricter variant; it may not use a looser one as its main result.*

**Code.** Round 3 runs on its own engine, which applies these rules (2026-12-21):
- `veyra.research.intraday.r3`: fills, exits, costs, hedges, Rule 201, statistics and the ledger of every variant tried (`data/research/intraday/r3/runs.parquet`);
- `veyra.research.intraday.r3_data`: what a rule may read, grouped by when it is known, and `check_lookahead`, which replaces everything after a moment by noise and fails a rule whose earlier trades change;
- `veyra.research.intraday.rules`: one module per family; `r3_run` runs them.

It builds on:
- `veyra.research.intraday.events` and `minute_events`: the older event backtests. Their defaults reproduce earlier rounds and differ from these rules: the window runs to 2023, and overnight hedges leave out the ETF's dividends and splits unless `hedge_total_return=True`;
- `veyra.research.intraday.costs`: the cost model;
- `veyra.research.intraday.calendar`: auction cut-offs and index dates;
- `veyra.intraday.trade_buckets`: the new per-5-minute trade features.

## 1. Windows and universe

- **In-sample:** 2012-2023, split as for the daily alphas (owner's decision, 2026-12-21). 2011 may be used for look-backs only.
  - **Exploration, 2012-2021:** variants are compared and each thesis's main expression is chosen here.
  - **Confirmation, 2022-2023:** the chosen expression is run here once, after the choice is written down. Nothing is re-tuned on it.
- **Holdout:** 2024-2026 is sealed; nothing in this round reads it.
- **Opposite signs:** if a thesis works with its sign flipped, report that. The flipped version is a new trial with its own reasoning, chosen on 2012-2021 and checked once on 2022-2023 like any other.
- **Paid LLM reading:** theses that need it are skipped until the owner has approved a cost estimate.
- **Who trades on session d:** the members of session d in the daily panel, plus the 33 ETFs.
  - A thesis may restrict itself to a liquidity tier: rank by 21-day dollar volume through d−1, tiers 1-500, 501-1,000 and 1,001-2,000.
  - Every result is also reported by tier.
- **Early-close sessions (13:00)** are skipped unless the rule states how it shifts its clock.

## 2. What is known when

- **Minute bars:** a decision at T uses only bars whose start `ts` ≤ T − 1 minute (the bar is complete at T).
- **5-minute buckets:** bucket k (bars panel and `trade_buckets`) is known at 09:30 + 5(k + 1).
  - `trade_buckets` bucket −1 (pre-market) is known at 09:30.
  - Bucket 78 (after hours) is known the next session.
- **Per-session tick features** (`veyra.intraday.trades`): known the next session, except:
  - the columns in `trades_features.USABLE_SAME_DAY` (opening auction, first 30 minutes, the `_1530` snapshot), which are known on the day at the end of their window;
  - the closing-auction price and volume, which may be used on the day from 16:01, for after-hours or next-open entries only.
- **Benzinga:** an article is known at `published` + 1 minute. The table's `known` column is a session date for 15:30 daily decisions and is not used for intraday timing.
  - Articles whose `last_updated` is more than 30 minutes after `published` are dropped from triggers, because their content may have changed after the event.
  - "No news" means no article and no 8-K for the name from the previous 16:00 to T. Every no-news rule also runs with a 15-minute buffer, because Benzinga can lag the wire. (The buffer is not built yet.)
    - This is strict: a mention in a list of movers counts as news. The looser version, "no news of its own", ignores lists and analyst round-ups; the gap rules report both.
- **EDGAR:** a filing is known at `accepted` + 1 minute.
  - Variant: + 5 minutes before 2015, when public dissemination may have trailed the paid feed.
  - Filings accepted after 17:30 count at their acceptance time, not their filing date.
- **Earnings surprise** (`eps_sue`, `revenue_sue`): these come from the later 10-Q/10-K XBRL, so they are **not** known at the release minute.
  - A rule may use them only as a conditioner known the next session.
  - At the release minute it may use the price and volume reaction, the release time and text-based reads.
- **Daily data:** known through session d−1, plus session d's official open once it has printed. Many NYSE names open minutes late, above all after a big gap: before its auction prints, a name has no opening price.
- **Language models:** every model we can use has read about 2012-2023. To limit look-ahead:
  - a language-model read gets the text with company names, tickers and dates removed where the question allows it;
  - it never gets the price outcome;
  - each such thesis also reports a version without the model, where one exists.

## 3. Execution

### 3.1 Marketable orders in continuous trading

- **Default fill:** the VWAP of the W minutes that start at the first full minute after the decision, with W = 3 (the owner's 1-3 minute VWAP; W = 1 as a variant). Bar prices are `bars.minute_price`.
- **The cost model is paid on top:** half-spread + impact + fees, on entry and on exit (section 4).
- A window with no trades drops the trade; dropped trades are counted.
- On the 5-minute grid, `events.simulate`'s default is the same rule (entry at bucket k+1's VWAP).

### 3.2 Auctions

- **Market-on-open / market-on-close** fill at the auction price:
  - `open_auction_price` / `close_auction_price`;
  - the daily panel's open and close for older years.
- **Cost:** 1 bp a side plus fees (`CostModel.auction_bps`).
- **Closing-auction decisions** must be made strictly before the name's cut-off (`calendar.moc_cutoff`):
  - NYSE 15:45 until March 2019, 15:50 after;
  - Nasdaq 15:50/15:55/15:50 by date;
  - Arca 15:59.
  - Use `calendar.decision_minute`: the last bucket end before the cut-off, at most 15:45.
  - Late decisions exit in continuous trading at the 15:55-16:00 VWAP, the existing `close_exit="auto"`.
  - Variant: one decision time of 15:40 for every name and date.
- **Opening-auction decisions:** at 09:25, using pre-market bars to 09:24.
- **Opening-price fallbacks:** rows whose `open_auction_source` is `first_print` are excluded from rules that compare night and day returns, since a noisy open creates a false reversal. Other rules report both.
- **Limit-on-open / limit-on-close orders:**
  - fill only if the auction price is strictly better than the limit (a buy fills when the price is below the limit); a price equal to the limit does not fill;
  - the fill is at the auction price;
  - we assume our order does not move the auction price; the order is capped at 5% of the auction's printed volume, and anything above that is a partial fill;
  - the hedge follows once the fill is known: the minute after the stock's own auction printed, or for limit-on-close the next open.

### 3.3 Resting limit orders in continuous trading

- An order posted at decision time T is live from the next full minute.
- **A buy limit at L fills only when a later price-eligible trade prints strictly below L** (a trade-through).
  - On minute bars: a later minute's low < L.
  - On `trade_buckets`: the bucket `low` < L. Its prices exclude corrected, odd-lot and out-of-sequence trades, so prefer it for extreme-price rules.
  - The posting minute itself never fills.
  - An order the price has already passed before it is live fills at the market instead: that minute's VWAP, never worse than L, with the half-spread and impact of a market order. (Until 2026-12-22 the engine filled these at L, which made resting orders look worse than they are.)
- **Fill:** at L, for the whole order up to 10% of the volume of the filling minute; above that, a partial fill.
- **Costs:**
  - fees 0.2 bp;
  - no half-spread and no impact;
  - no exchange rebate (rebates are a variant: +0.2 bp in names under $10).
- **Unfilled orders** expire at the stated time at no cost.
- **Report the fill rate,** and returns measured from the fill. A rule that only works when it fills on the first trade-through is suspect: adverse selection is the main risk.
- Quote-based fills (at the bid when the bid is hit) are not available; see section 7.

### 3.4 Stops

- A sell stop at S triggers in the first minute whose low ≤ S.
- It fills as a marketable order at the next minute's VWAP (W = 1), plus the cost model.
- A gap through the stop fills the same way.

### 3.5 Short sales

- **Borrow:** short legs pay the borrow rate (`veyra.research.borrow`; crowded names `HTB_RATE` = 4% a year).
  - Results for theses that short small or crowded names are also shown without the top short-interest decile.
  - They are also shown as long-only against a hedge.
- **Rule 201:** once a stock trades 10% or more below the previous close, it is restricted for the rest of the session and the next session.
  - Marketable short entries (auctions included) are not allowed in that period; a short entry must then be a resting limit order (3.3).
  - We flag the restriction from the minute bars (low ≤ 0.9 × previous close), since the restriction state is not in our trade data.

### 3.6 Halts

- A bar with no trades is not a halt on its own.
- `trade_buckets.n_reopen` > 0 marks a reopening print (a halt or a pause ended).
- No fill is assumed during a gap in prints; the trade drops or waits for the next window with volume, as the rule states.

## 4. Costs and size

- **Cost model:** `costs.CostModel(spread_model="quote2")`, otherwise its defaults:
  - quote-calibrated half-spread (version 2), by liquidity group, half hour and price;
  - impact 0.5 σ √(notional / ADV);
  - fees 0.2 bp;
  - auctions 1 bp;
  - a participation cap of 10% of the entry window's dollar volume. The engine cuts the position to it, and averages, t-statistics and costs are per dollar traded.
- **Size:** about $1M of capital.
  - The default notional is **$25,000 a trade** (one side).
  - Costs are also reported at $100,000 a trade, which shows capacity.
  - A cross-sectional book states its gross exposure and its number of names.
- **Spread model version 2** (2026-12-20; `reports/intraday_spreads_u2000.md`):
  - It was fitted on NBBO effective half-spreads of the whole top 2,000: 144 sessions, one a month 2012-2023, in `data/clean/intraday/quote_spreads_u2000.parquet`.
  - It has six liquidity groups: ranks 0-100, 100-300, 300-600, 600-1,000, 1,000-1,500 and 1,500+.
  - Version 1 (`"quote"`, still the `CostModel` default, so earlier results reproduce) was fitted on the old top 1,000. It charges ranks 1,000-2,000 too little: its cost ratio (mean predicted over mean measured) is 0.80 for ranks 1,000-1,500 and 0.60 for 1,500+ in 2012-2019, and 0.72 and 0.54 in 2020-2023.
  - Version 2's cost ratio is 1.02-1.08 by group in 2012-2019 and 0.92-1.13 in 2020-2023 (0.94 overall).
  - Typical measured half-spreads (medians over member half hours, 2012-2023): about 1.1 bp for the top 100, 2 bp for ranks 300-600, 3 bp for 600-1,000, 4.3 bp for 1,000-1,500 and 7 bp for 1,500+. For ranks 1,000+ the first half hour costs about 2.5 times midday (about 13 bp against 5 bp) and the last half hour less (about 3.7 bp).
  - The fit has no year term. By year its cost ratio runs from 0.90 (2022, 2023) to 1.21 (2013), so a year's costs can be off by that much.
  - It overcharges the top 100 names in the first half hour (ratio 1.44). It is also off for some ETFs: XLV and XLY are charged about 1.75 times too much, XBI, OIH and IBB about 20% too little. The round-3 engine therefore charges each ETF its own measured half-spread (the year's median session, with the ETFs' common half-hour profile).
- **Hedges:**
  - a single-name time-series rule reports both unhedged and hedged results: SPY beta 1, or its sector ETF where the thesis says so (one ETF order per entry time for the batch's net exposure);
  - a cross-sectional book is dollar-neutral, within industry where the thesis ranks within industry.

## 5. What every thesis reports

The owner judges on **gross** results; nothing is dropped automatically, and costs are reported separately along with what could lower them. For each thesis and each variant tested:

- trades (total and per day), sessions with a trade, mean gross bp per trade, the t-stat clustered by session, and the hit rate;
- the same split by year, by liquidity tier, by long and short side, and by hedged and unhedged;
- cost bp per trade at $25k and $100k, and net bp;
- a daily P&L at the stated size and its gross and net Sharpe, where the thesis runs a book;
- for limit orders, the fill rate; for auctions, the share of trades on the fallback price;
- **the number of variants tried**: many variants of one idea will produce a good-looking one by chance, so the count is reported next to the best.

## 6. Hygiene

- Names flagged `suspect` in the daily panel on that session are dropped (as `events` does).
- Trades in names that split, halt or delist in the holding window are **kept** (changed 2026-12-21: dropping them uses the future). Splits and dividends are in the return; a name without a bar on the exit session leaves at the close of its next bar within 10 sessions; one that is gone leaves at its last close times its delisting return. Both are flagged.
- Overnight holds use total returns (splits and dividends), for the stock and for the hedge ETF.
- Every thesis records its exact decision time and its data sources; nothing after the decision enters the signal.
- Results are written under `reports/intraday3/`. The idea files are not edited; changes to a rule are logged in its result.

## 7. Open items

- **Quote-based fills and spreads around events:** an NBBO build for event windows only (T−30 to T+120 minutes) is possible, but has not been built.
- **Benzinga lag:** the lag against the wire is not yet measured. Benzinga `published` minus EDGAR `accepted` for 8-K-linked stories would measure it.
- **Missing calendars:** Treasury auctions, the EIA petroleum report, ISM releases and macro consensus forecasts are not in the calendar.
- **ETF data:** point-in-time ETF holdings and weights and leveraged-ETF assets are not available; theses that need them use proxies and say so.

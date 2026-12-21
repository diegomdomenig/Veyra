# Data card: intraday round 3 (draft 2026-12-20)

*Facts about the data for the intraday ideation agents. Field-level detail lives in the existing cards under `docs/alpha_research/cards/`; this card says what exists, at what time resolution, and when each input becomes public **within the day**.*

> **The 15:30 rule in the other cards is for daily alphas.** Those cards say when a record can be used by a strategy that decides once a day at 15:30. Intraday theses use the exact timestamps instead, with the rules in section 4 of this card.

## 1. Scope and calendar

- **Stocks:** the top 2,000 US common stocks by trailing dollar volume, rebuilt monthly, point in time, delisted stocks included (no ADRs, REITs, MLPs or funds; price at least $5). Ranks 1-1,000 are large and mid caps; ranks 1,001-2,000 are smaller, with median daily dollar volume of about $1-9M against $11-62M at rank 1,000.
- **ETFs (33, full history):** SPY, QQQ, IWM, DIA, MDY; the sector SPDRs XLB, XLC, XLE, XLF, XLI, XLK, XLP, XLRE, XLU, XLV, XLY; SMH, KRE, XBI, XHB, XRT, ITB, IYR, GDX, XOP, OIH, KBE, IBB; TLT, HYG, LQD, GLD, USO. Some start later (XLRE 2015, XLC 2018; several in 2005-2007). No other ETF has intraday data.
- **Research window:** 2012-2023, with earlier years for lookbacks. **2024-2026 is sealed.**
- **Session:** 09:30-16:00 New York time; early closes at 13:00 (day after Thanksgiving, some 3 July and 24 December). Pre-market trades from 04:00 and after-hours trades to 20:00 exist in the bars.
- **Industry:** SIC codes point in time (`clean/sec`), and a sector ETF can be mapped to each name.

## 2. Prices and trades

### Minute bars (all 2,000 names plus the ETFs, 2004-2026)

- Massive's minute aggregates of the consolidated tape: `open`, `high`, `low`, `close`, `volume`, `trades` per security and minute with at least one trade. A minute with no trade has **no bar**; don't read a missing minute as zero change.
- `ts` is the **start** of the minute: the 10:14 bar holds trades from 10:14:00 to 10:14:59, so it is complete at 10:15:00.
- **VWAP per bar** exists only for part of the data (ranks 1-1,000, 2012-2021); elsewhere use the volume-weighted (high + low + close)/3, an approximation.
- **Prices are as traded**, not adjusted for splits or dividends. Compare within a session; across sessions use the daily returns, which are adjusted.
- The **opening auction** print is in the first regular minute. The **NYSE closing auction is in no minute bar** (Nasdaq's closing cross is in the 16:00 bar); the official close is in the daily bars and the trade features below.
- A 5-minute panel (78 buckets a session) is built from these bars for the top 2,000 and the ETFs, 2011-2023; theses may also use 1-minute resolution.
- Detail: `cards/intraday.md` sections 1-2.

### Tick-trade features (all 2,000 names plus the ETFs, 2005-2026)

Every trade of every session was streamed from Massive's trade files and reduced to **one row per security and session** (`cards/intraday.md` section 3). Fields include:
- opening and closing auction price and volume, closing-auction share of volume;
- tick-rule order-flow imbalance for the whole session, 09:30-10:00, 09:30-15:30 and 15:00-15:30;
- trade-size mix: odd lots, blocks, mean trade size;
- off-exchange (TRF) share, and **retail** buys and sells identified by the sub-penny rule (Boehmer, Jones, Zhang and Zhang);
- the last half hour's VWAP and volume, and a 15:30 snapshot.

Whole-session fields are known the next session, with one exception: the closing-auction price and volume are public seconds after 16:00, so a rule may use them on the day from 16:01 (after-hours or next-open entries). The opening auction, the first half hour's flow and the 15:30 fields are known on the day, at the end of their window.

**Per-5-minute trade features are built** (top 2,000 plus the ETFs, 2011-2023; `cards/intraday.md` section 3b): per security, session and 5-minute bucket, tick-rule signed volume, odd lots, blocks, off-exchange and retail flow, intermarket sweeps, contingent trades, volume in the first seconds of the minute, maximum trade size, halt reopenings, and the bucket's prices. Bucket k is known at its end. Per-minute features would need another pass over the trade files.

### NBBO quotes (on demand)

- The full history of best bid and offer quotes is available in Massive's flat files: several terabytes for 2012-2023.
- Today only a **sample** is built: one session a month, 2012-2021 for ranks 1-1,000 and the ETFs, and 2012-2023 for the whole top 2,000 (144 sessions), reduced to quoted and effective half-spreads, depth and quote counts per 5-minute bucket. It calibrates trading costs (section 5).
- **Quote-based signals can be built** for a thesis that needs them (spread changes, quote imbalance, depth, quote updates around events), reduced to a stated resolution. Say exactly what you need; it costs a large streaming job, so it is worth it for strong ideas.

## 3. Daily data (usable as conditioners and slow inputs)

Everything in the daily library can feed an intraday rule, known by its daily rule (usually the previous session):
- daily bars and returns (adjusted), market cap, betas and style exposures, industries;
- fundamentals, earnings history and surprises (`cards/fundamentals.md`, `cards/earnings.md`);
- short volume (daily, next session), short interest (from 2018), fails-to-deliver, the Reg SHO threshold list (`cards/short_selling.md`);
- 13F institutional holdings (quarterly, with a lag) (`cards/institutional_holdings.md`);
- company links: industry peers, customers and suppliers from filings, competitors, news co-mentions, common ownership, return-correlation graphs (`cards/company_links.md`);
- macro series with release vintages, the FOMC calendar, VIX and other Cboe volatility indices and put/call ratios at daily frequency (`cards/macro_etf.md`);
- index events and the flow calendar: S&P 500 adds and deletes with announcement dates (S&P publishes after the close, about 17:15), an estimated S&P 500 membership, the Russell reconstitution calendar, option and quarterly expiries, month and quarter ends, MSCI rebalance days (`cards/filings_events.md` section 3). No S&P 400/600 or Nasdaq-100 changes.

## 4. Event timestamps within the day

| Source | Timestamp | Resolution | When public | Coverage |
|---|---|---|---|---|
| **Benzinga news** (`cards/news.md`) | `published` (UTC) | seconds | at `published` | 2009-2026, about 3M articles, all US tickers |
| **Benzinga analyst actions** (`cards/analyst_actions.md`) | publication time | seconds | at publication | upgrades, downgrades, initiations, price targets |
| **Earnings releases** (`cards/earnings.md`) | 8-K item 2.02 acceptance time; Benzinga calendar date and time | seconds (8-K) | see below | about 135k releases 2012-2023 |
| **SEC filings** (`cards/filings_events.md`) | EDGAR `accepted` (UTC) | seconds | see below | all forms: 8-K items, S-1/S-3/424B, 13D/G, NT 10-K, etc. |
| **Insider trades, Form 4** (`cards/insider_trades.md`) | EDGAR `accepted` | seconds | see below | 21% accepted during the session, 3% before the open |
| **Macro releases** (`cards/macro_etf.md`) | scheduled times (08:30, 09:15, 10:00, 14:00 FOMC) | minute | at the scheduled time | FRED/ALFRED vintages, FOMC table |
| **Massive news** (`cards/news.md` §3) | published, but loaded in **hourly batches** | hour | publication hour + 1 h 10 min | about 2021 on; not usable at minute precision |

Rules and caveats:
- **Benzinga is an editorial newsroom, not a wire.** Its stories can follow the original press release or wire story by minutes to hours; the original wire time is not in our data. Rows are each article's **latest version**: titles, channels and tickers may include later edits (rarely more than an hour later). The order of tickers on an article doesn't mark its main subject. Licence: never quote headlines or article text in any output.
- **EDGAR acceptance.** During the business day a filing is disseminated shortly after acceptance. Treat it as public at `accepted` plus a safety lag (we suggest at least one minute; a thesis may test longer lags). Filings accepted in the evening only matter from the next morning.
- **Earnings timing.** Item 2.02 8-Ks in 2012-2023: 38% accepted before 09:30, 7.5% during the session, 54% after 16:00. The 8-K often follows the press release by a few minutes; Benzinga's calendar time can be approximate. The consensus estimate is not point in time (only its latest version is stored), so pre-release positioning on the expected surprise can't be built; surprises relative to SEC first-reported numbers can.
- **LLM reading of text.** We can score article and filing text with a language model (direction, materiality, novelty, topic); an anonymised pipeline exists. It costs money per article, so say what you would ask the model and why. **In this round, LLM-based theses are allowed as normal theses** (the news card's section 4, which sends them to "data we lack", applied to the daily round).

## 5. Trading costs

Measured from NBBO quotes (sample above). **Effective half-spread** is the typical cost of crossing half the spread, in bp of the price.

**By liquidity rank** (rank of 21-day dollar volume within ranks 1-1,000), median, 2019 and 2021:

| rank | quoted half-spread, bp | effective half-spread, bp |
|---|---|---|
| top 100 | 1.2-1.5 | 1.0-1.2 |
| 100-300 | 1.9-2.6 | 1.4-1.9 |
| 300-600 | 2.5-3.3 | 1.9-2.4 |
| 600-1,000 | 3.9-5.1 | 2.8-3.5 |
| 1,000-1,500 | 6.3 (all 2012-2023) | 4.3 (all 2012-2023) |
| 1,500-2,000 | 10.6 (all 2012-2023) | 7.1 (all 2012-2023) |

For ranks 1,000-2,000 the first half hour costs about 13 bp, midday about 5 and the last half hour about 3.7. The cost model's version 2 (`spread_model="quote2"`) is fitted on the top-2,000 sample.

**By time of day** (effective half-spread, all ranks 1-1,000): 4.5 bp in 09:30-10:00, 2.7 in 10:00-10:30, about 2.0 at midday, 1.4 in 15:30-16:00.

**By price:** about 5.8 bp under $10, 3.1 at $10-20, 1.5-1.8 at $20-100, 2.2-3.3 above $100.

Other costs and constraints:
- **Auctions:** the opening and closing auctions trade at one price with no spread; we assume about 1 bp a side. Closing-auction orders must be in by the exchange cut-off (NYSE 15:45 until March 2019, 15:50 after; Nasdaq 15:50-15:55).
- **Impact:** small at $1M of capital; modelled as about 0.5 × daily volatility × sqrt(trade size / daily dollar volume).
- **Fees:** about 0.2 bp a side.
- **Shorting:** borrow about 0.5% a year for most names, more for hard-to-borrow ones (identifiable from short interest from 2018). The Reg SHO threshold list is known daily. The short-sale price test (SEC Rule 201: after a 10% fall from the previous close, shorts only above the best bid until the next day's close) can be derived from prices.
- **A round trip** in a liquid stock (ranks 1-300) crossing the spread twice in mid-session costs roughly 3-4 bp with fees; near the open, about twice that.

## 6. What we don't have

- **Options and futures:** no option prices, open interest, implied volatility or futures (ES, NQ). Expiry dates and index futures roll dates are known from the calendar. SPY, QQQ and IWM stand in for index futures.
- **Order book beyond the NBBO:** no depth of book, no order messages, no hidden orders.
- **Halts and LULD pauses:** no flags. They can be approximated from gaps in the minute bars together with large moves.
- **Real-time wires** (Business Wire, PR Newswire, GlobeNewswire) for 2012-2020; Massive's news feed starts about 2021 and is hourly.
- **Earnings call transcripts**, **intraday short-sale volume** (short volume is daily), **ETF creation and redemption flows or shares outstanding**, **dark-pool venue detail** beyond the TRF share.

If an idea needs one of these, write it under "Data we lack".

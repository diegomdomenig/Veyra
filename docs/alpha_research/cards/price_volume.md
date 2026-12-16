# Data card: daily prices and volume

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/clean/prices.py`, `src/veyra/research/panel.py`, `src/veyra/universe.py`) and the clean tables on 2026-12-16.*

## General rules

- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*.
  - Sessions before *t* use their full daily bars.
  - Day *t* itself is cut at 15:30: open, high, low, volume and VWAP over 09:30-15:30, the last trade before 15:30 as the price, and the return from the close of *t*−1 to 15:30. These come from the minute bars or the trade features, never from the daily bar of *t*. Definitions are on the [intraday card](intraday.md), section 5.
  - **The open of *t* is usable**, and so is the overnight return `r_on[t]` into it.
  - The close, VWAP, high, low and volume of the daily bar of *t* are not usable on *t*. A look-ahead test checks this: changing day *t*'s close or full-day bar must not change the score for *t*.
  - The old library decided and filled at the same close. Its one-day results (in the brief) were measured that way, so they are not comparable with 15:30 timing.
- **Evaluation ([decision 5](../decisions.md)).** Each day the score is ranked across universe members (or z-scored, for sparse scores), then neutralised. Every alpha is shown twice: industry plus beta, volatility and size (the default), and industry only. Style theses (low volatility, low beta and the like) are judged on the industry-only version. A stock that leaves the universe at the monthly rebalance gets a blank score and its position closes.
- **History:** bars run from 2004. Research is 2012-2023; earlier years may be used for lookbacks and warm-up. Nothing from 2024 on may be used.
- **Survivorship:** delisted stocks are included, with their final returns.

## 1. Daily bars

**Source:** `clean/bars/<year>/*.parquet`, one row per security × session, for every US-listed stock and ETF.

**Fields:**
- `open`, `high`, `low`, `close` (as traded, not split-adjusted). In 2019 the daily `open` matched the official opening price within 5 bps on 93.5% of rows; the daily high and low were outside the regular-session range on under 0.1% of rows.
- `close_clean`: the close, repaired. Use this one.
  - From 2010, a close more than 1% from the closing-auction print in the trade features is replaced by the auction price. The trade features cover only the old top 1,000 for now, so the new names lack this repair (see the [intraday card](intraday.md)).
  - Bad prints are fixed. The repair looks one bar ahead: a bad close is recognised because the next close reverts. This touches very few bars.
- `vwap` (daily bar): Massive's VWAP, which **weights extended-hours trades too**.
- `volume`: every volume-eligible trade of the **calendar day, extended hours included**. In 2019 it was a median 3.5% above regular-session volume with the closing auction, and it is about 17% above the sum of the minute bars, which miss the NYSE closing auction.
- `transactions` (number of trades, filled from 2004), `dollar_volume` (`vwap × volume`)
- `split_factor` (new shares per old share, taking effect this session), `dividend` (cash, going ex this session)
- `ret`: total return, split- and dividend-adjusted; `ret_price`: price return only
- `ret_suspect`: a move beyond 5x either way that no corporate action explains; leave it out of signals
- `gap_cal_days`: calendar days since the previous bar, which flags trading halts and gaps. It is in the clean bars only, not a panel array; on the panel, a gap shows as NaN rows.
- `tr_index`: total-return index

## 2. What the research panel gives an alpha

**Daily arrays (date × stock):**
- `ret`: total return
- `logp`: log total-return index
- `dv`: dollar volume
- `open`, `high`, `low`, `close`, `vwap`: as traded; compare them within a session only
  - `vwap` is the **regular-session VWAP from the tick-trade features** (09:30 to the close, closing auction included, price-eligible trades). Where a security-session has no trade-feature row, it falls back to the daily bar's VWAP, which includes extended hours. There is no flag in the panel: a session has the tick VWAP exactly when it has a row in `veyra.intraday.trades.scan()`. For ranks 1,001-2,000 that is only 2023-01 to 2023-04 until the trades download finishes.
- `volume`, `trades` (the daily bar's: calendar day, extended hours included)
- `split`, `div`
- **Return decomposition:**
  - `r_on`: overnight, previous close to open, with splits and dividends;
  - `r_id`: intraday, open to close;
  - `r_vwap`: VWAP to VWAP.

  `(1 + r_on)(1 + r_id) = 1 + ret` exactly.
- `member`: in the universe that month
- `primary`: the most liquid share class of its company
- `sic2`: 2-digit SIC industry as of the formation date
- `cik`: identifies two share classes of one company. It is the security's **latest** CIK, not point in time; a company that changed CIK or merged may be matched by today's identity.

**Also derivable:**
- market and sector returns, equal- or value-weighted over the universe;
- ETF returns from the same bars (SPY, sector SPDRs, size and style ETFs). ETFs are not panel columns: read them from the clean bars by `security_id` (see the macro card). Only 33 ETFs have 15:30 prices ([intraday card](intraday.md));
- rolling betas, residual returns and principal components.

**Intraday data** (minute bars, trade features, the 15:30 snapshot) is on the [intraday card](intraday.md).

**Point-in-time market cap** comes from EDGAR share counts. It is a fundamental input, but it may be used for size scaling and conditioning.

## 3. The universe

- The top 2,000 US common stocks by median daily dollar volume over the trailing 60 sessions.
- Formed on the last session of each month and effective the next month. A member stays while it ranks within 2,400 (a 1.2× buffer); the free seats go to the best-ranked non-members.
- No ADRs, REITs, MLPs or funds; price of at least $5; traded on at least 50 of the last 60 sessions and 240 of the last 252, so a new listing joins only after about a year; no `ret_suspect` bar in the last 60 sessions.
- Membership, entry and exit, and rank within the universe are all derivable (`data/universe/top2000.parquet`: `rank`, `member`, `new_member`, `adv`). Crossing rank 1,000 or 2,000 is an event in its own right.
- **Index membership** is not in the universe file. S&P 500 changes (from 2005, with announcement and effective dates), a point-in-time S&P 500 membership estimate and the Russell reconstitution dates are on the filings card, section "Index membership (S&P 500 and Russell)". Russell 1000/2000 membership must be estimated from our own market-cap ranking ([decision 6](../decisions.md)).
- **Size and liquidity:** median daily dollar volume is about $11-62M at rank 1,000 and about $1-9M at rank 2,000. The smaller half is likelier to be mispriced but costs more to trade. State which half a thesis should work in.

## 4. Caveats

- Prices are as traded. Across days, use `ret` or `logp`, never raw prices, because splits break them.
- Both share classes of a company may be in the universe. Use `primary` (or `cik`) when a thesis needs one line per company. Share-class pairs are themselves a relative-value opportunity.
- `vwap` comes from tick data. For the 1,000 new names, tick data is still being downloaded; until then their VWAP falls back to the daily bar, which includes extended hours. A VWAP-based thesis compares like with like only once the download is done.
- Trading halts and missing bars leave NaN. Don't forward-fill returns. A missing bar means Massive has no trade that day; the data can't tell a halt or suspension from a data gap.
- **Volatility products.** VXX and VIXY are in the daily bars (VXX is two securities, see the macro card), not in the intraday data.

## 5. Open questions

- **Point-in-time market cap for ranks 1,001-2,000.** Its coverage and lag for the new names are not yet measured, because the top-2,000 panel and fundamentals cache have not been built. See the fundamentals card.
- **Market base for industry-level theses.** The evaluator accepts a market-level base (demeaning across all members) instead of industry. Decision 5 names only the two standard versions; a thesis that is itself an industry bet should say if it needs the market base.

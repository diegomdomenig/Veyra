# Data card: daily prices and volume

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/clean/prices.py`, `src/veyra/research/panel.py`, `src/veyra/universe.py`) and the clean tables on 2026-12-16.*

## General rules

- **Timing:** a session's open, high, low, close, volume and VWAP are known at that session's close. Signals are computed at 15:30 and traded into the close, so a score for day *t* may use bars up to day *t*−1, plus anything genuinely known by 15:30 on day *t*.
  - The 15:30 version of the price is tested separately. Unless a thesis is specifically about the last half-hour, write it on bars to *t*−1, or on the close of *t* with a note.
- **History:** bars run from 2004. Research is 2012-2023; earlier years may be used for lookbacks and warm-up. Nothing from 2024 on may be used.
- **Survivorship:** delisted stocks are included, with their final returns.

## 1. Daily bars

**Source:** `clean/bars/<year>/*.parquet`, one row per security × session, for every US-listed stock and ETF.

**Fields:**
- `open`, `high`, `low`, `close` (as traded, not split-adjusted)
- `close_clean`: the close, repaired. A close more than 1% from the closing-auction print is replaced by the auction price, and bad prints are fixed. Use this one.
- `vwap`: the session's volume-weighted average price, from the tick summary, or from the daily bar if that is missing
- `volume`, `transactions` (number of trades), `dollar_volume`
- `split_factor`, `dividend` (cash, going ex this session)
- `ret`: total return, split- and dividend-adjusted; `ret_price`: price return only
- `ret_suspect`: a return we doubt; leave it out of signals
- `gap_cal_days`: calendar days since the previous bar, which flags trading halts and gaps
- `tr_index`: total-return index

## 2. What the research panel gives an alpha

**Daily arrays (date × stock):**
- `ret`: total return
- `logp`: log total-return index
- `dv`: dollar volume
- `open`, `high`, `low`, `close`, `vwap`: as traded; compare them within a session only
- `volume`, `trades`
- `split`, `div`
- **Return decomposition:**
  - `r_on`: overnight, previous close to open, with splits and dividends;
  - `r_id`: intraday, open to close;
  - `r_vwap`: VWAP to VWAP.

  `(1 + r_on)(1 + r_id) = 1 + ret` exactly.
- `member`: in the universe that month
- `primary`: the most liquid share class of its company
- `sic2`: 2-digit SIC industry as of the formation date
- `cik`: identifies two share classes of one company

**Also derivable:**
- market and sector returns, equal- or value-weighted over the universe;
- ETF returns from the same bars (SPY, sector SPDRs, size and style ETFs);
- rolling betas, residual returns and principal components.

**Point-in-time market cap** comes from EDGAR share counts. It is a fundamental input, but it may be used for size scaling and conditioning.

## 3. The universe

- The top 2,000 US common stocks by trailing dollar volume.
- Formed on the last session of each month and effective the next month.
- No ADRs, REITs, MLPs or funds; price of at least $5.
- Membership, entry and exit, and rank within the universe are all derivable. Crossing rank 1,000 or 2,000 is an event in its own right.
- **Size and liquidity:** median daily dollar volume is about $11-62M at rank 1,000 and about $1-9M at rank 2,000. The smaller half is likelier to be mispriced but costs more to trade. State which half a thesis should work in.

## 4. Caveats

- Prices are as traded. Across days, use `ret` or `logp`, never raw prices, because splits break them.
- Both share classes of a company may be in the universe. Use `primary` (or `cik`) when a thesis needs one line per company. Share-class pairs are themselves a relative-value opportunity.
- `vwap` comes from tick data. For the 1,000 new names, tick data is still being downloaded; until then their VWAP falls back to the daily bar.
- Trading halts and missing bars leave NaN. Don't forward-fill returns.

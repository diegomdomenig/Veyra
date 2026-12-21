# Data card: intraday bars, trade features and the 15:30 snapshot

*Facts about the data, for the implementing and ideation agents. Built from the code (`src/veyra/intraday/minute.py`, `flat.py`, `features.py`, `trades.py`, `trades_features.py`, `quotes.py`, `src/veyra/research/intraday/bars.py`, `calendar.py` and `src/veyra/research/exec1530.py`) and the data on disk on 2026-12-16.*

> **Coverage note (updated 2026-12-20).** Everything now covers the **top 2,000 plus the ETFs**: the minute bars from 2004, the tick-trade features from 2005 (about 2,030 securities a session; 2004 is thin), the daily features 2004-2026 and the 5-minute panel 2011-2023 (rebuilt 2026-12-19). Sections below that describe the old top 1,000 or a running download are history.

## General rules

- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. Day *t* is cut at 15:30: open, high, low, volume and VWAP over 09:30-15:30, the last trade before 15:30 as the price, and the return so far. Sessions before *t* keep their full daily bars. Section 5 defines each field.
- **Usable on day *t*:** anything computed only from trades or bars before 15:30 of *t*. That includes the open of *t* and the overnight return into it. Everything that uses the whole session (the close, the closing auction, 15:30-16:00 volume, full-day order flow) is known the next session.
- **Like with like.** Compare day *t*'s partial session with the same 09:30-15:30 window on earlier days, never with full-day bars. Daily volume covers the calendar day, extended hours included, so it doesn't mix with minute-bar sums (see section 1).
- **History.** Minute bars and trade features start in 2004. Research is 2012-2023; earlier years are for lookbacks. Nothing from 2024 on may be used.
- **Scope.** Both stores were downloaded for a fixed scope, not for the whole market:
  - every universe member over its membership periods, widened by 5 sessions on each side, under the ticker it had at the time (ticker reuse handled through the ticker map);
  - a fixed list of **33 ETFs** over their full history: SPY, QQQ, IWM, DIA, MDY; the sector SPDRs XLB, XLC, XLE, XLF, XLI, XLK, XLP, XLRE, XLU, XLV, XLY; SMH, KRE, XBI, XHB, XRT, ITB, IYR, GDX, XOP, OIH, KBE, IBB; TLT, HYG, LQD, GLD, USO.
  - A stock outside the universe (before it joins, after it leaves) has no intraday data beyond the 5-session margin.
- **Prices are as traded** (not split-adjusted). Compare them within a session only; across sessions use the daily panel's returns.

## 1. Minute bars

**Source:** Massive's minute aggregates of the consolidated tape (SIP), from two places:
- **REST** (`/v2/aggs`): `data/raw/minute/<year>/<security_id>.parquet`, one file per security-year. Downloaded for **2012-2021 and the old top 1,000 only** (about 1,100 securities a year) plus 31-33 ETFs. Carries Massive's **per-bar VWAP**.
- **Flat files** (`us_stocks_sip/minute_aggs_v1`): `data/raw/minute/flat/<year>/<YYYY-MM>.parquet`, one file per month. Covers **2004-2026 for the top 2,000** plus the ETFs: about 2,000-2,270 securities a month. Every month was refetched for the top 2,000 on 2026-12-16; the manifest shows no missing day. **No VWAP**: the flat files have no VWAP column, so `vwap` is null.
- On minutes both have, the two agree exactly on volume, trade count and close (checked on June 2019). The flat files hold about 0.4% more bars.
- `flat.month_bars(year, month)` merges them: for each security-session the REST bars win where they exist (they have VWAP), else the flat bars. A `source` column says which.

**Fields** (one row per security × minute with at least one trade):
- `security_id`, `ticker`
- `ts`: the **start** of the minute, New York time. The 15:29 bar holds trades from 15:29:00 to 15:29:59.
- `session_date`: the session the bar belongs to. Bars from 20:00 the evening before count towards the next session.
- `regular`: 09:30 ≤ time < 16:00 (13:00 on early closes) on the session date. About 95-98% of bars are regular; the rest are pre-market (from 04:00) and after hours (to 20:00).
- `open`, `high`, `low`, `close` (Float32), `volume` (Float64; fractional shares appear from late 2026), `vwap` (REST only), `trades`
- A minute with no trade has no bar. Don't read a missing minute as zero price change.

**What the minute bars miss:**
- **The NYSE closing auction is in no minute bar.** Nasdaq's closing cross prints at 16:00:00 and lands in the 16:00 bar (after hours). For the close, use the daily bar.
- The opening auction print is in the first regular minute.
- **Volume definition.** Daily volume (`clean/bars`) counts every volume-eligible trade of the calendar day, extended hours included: in 2019 it equalled the tick features' `volume_all` exactly (median ratio 1.00) and was 3.5% above regular-session volume with the closing auction. It is about 17% above the sum of the minute bars, mostly because of the NYSE closing auction ([decision 1](../decisions.md)).
- A median of **77% of regular-session minute volume trades by 15:30** (bars starting 09:30-15:29; June 2019 check, as in decision 1).

## 2. Research tables built from minute bars (top 2,000; rebuilt 2026-12-19)

**Daily features:** `data/clean/intraday/daily_features.parquet`, one row per security-session (`veyra.intraday.features`).
- Fields: regular-session `open`, `high`, `low`, `close`, `volume`, `vwap`, `trades`, `n_minutes`; `last_min_close` (the 15:59 bar); `close_auction` and `close_auction_volume` (the 16:00 bar: Nasdaq's cross, but for NYSE names the first after-hours trade or null); `vwap_last30`, `volume_last30`, `share_last30` (15:30-16:00); `ret_first30` (last close before 10:00 over the open); `pre_volume`, `post_volume`, `overnight_volume`; `vwap_method` (`bar` = exact REST VWAP, `hlc3` = volume-weighted (high + low + close) / 3 from flat bars, `mixed`); `vwap_hlc3`, `vwap_last30_hlc3`; `daily_*` copies of the daily bar, `last_min_vs_close_bp`, `unbarred_volume`.
- **Rebuilt 2026-12-19 for the top 2,000** (about 2,200-2,480 securities a year). The research file holds 2004-2023; 2024-2026 sit in `daily_features_holdout.parquet`.
- Most of the full-session columns are known only the next session.

**5-minute bar panel:** `data/research/intraday/bars5/<year>/` (`veyra.research.intraday.bars`), 78 buckets a session. Bucket *k* holds the minute bars that start in [09:30 + 5*k*, 09:30 + 5*k* + 5), so it is known at 09:30 + 5(*k* + 1): **bucket 71 ends at 15:30**. Fields: `open`, `high`, `low`, `close` (carried forward), `vwap` (REST VWAP where present, else hlc3), `volume`, `trades`, plus Abdi-Ranaldo spread inputs per half hour. Rebuilt 2026-12-19 for 2011-2023 on the current top-2,000 panel (v12) plus the ETFs; holdout years are built only in open mode.

## 3. Tick-trade features

**Source:** Massive's trades flat files (`us_stocks_sip/trades_v1`), every trade of the day. Each day is streamed, filtered to the scope above and reduced to one row per security-session. Nothing raw is kept.

**Table:** `data/clean/intraday/trades/parts/<year>/<YYYY-MM>.parquet` (to 2021) and `parts_holdout/<year>/` (2022 on; the folder name is historical). Read through `veyra.intraday.trades.scan()`, which returns 2004-2023 and never the holdout.

**Coverage (manifest, checked 2026-12-20): done.** Every session of 2005-2026 covers the top 2,000 plus the ETFs, about 2,010-2,040 securities a session (2004 is thin: a median of 20). The history of the download follows.

**Coverage (manifest, 2026-12-16 evening; history):**
- Every session of 2004-2026 is done for the **old top 1,000 plus the ETFs**: about 1,030 securities a session (2004 is thin: a median of 20).
- **The top-2,000 download is running.** It goes 2023 first, then back to 2012, then 2011-2004, then the holdout. Done so far: **2023-01-03 to 2023-04-28** (about 2,030-2,040 securities a session); May 2023 is in progress. Every other session still covers only the old top 1,000.
- Check `trades/_manifest.parquet` before relying on a year: `n_securities` above about 1,500 means the session covers the top 2,000.
- No session failed (`status` is `ok` everywhere).

**Which trades count** (from Massive's condition codes):
- Corrected and cancelled trades are dropped.
- **Volume-eligible:** every condition updates consolidated volume. Volumes and counts use these, odd lots included.
- **Price-eligible:** volume-eligible, updates the high and low, not out-of-sequence, not average-price. VWAPs, highs, lows, last prices and the tick rule use these. **Odd lots are not price-eligible**, and before 2013-12-09 odd lots were not on the tape at all, so odd-lot and volume measures break at that date.
- `ts` is the SIP timestamp: when the trade became public.

**Fields** (one row per security × session):
- Identity and session: `security_id`, `ticker`, `session_date`, `known`, `early_close`, `listing_exchange`, `listing_source`.
- **Opening auction** (usable on the day): `open_auction_price`, `open_auction_volume`, `open_auction_time`, `open_auction_source` (`print`, `official` or `first_print` fallback), `open_official`.
- **Closing auction** (next session): `close_auction_price`, `close_auction_volume`, `close_auction_time`, `close_auction_source`, `close_official`, `close_auction_share` (of regular volume). Auction-coded prints exist on more than 99.6% of rows in every year except 2016 (about 4% fall back).
- **Whole session** (next session): `volume` (regular hours plus the closing auction), `vwap` (price-eligible), `vwap_all` (all volume-eligible trades: Massive's bar VWAP definition), `high`, `low`, `last_regular`, `volume_all`, `volume_pre`, `volume_post`.
- **Last half hour** (next session): `vwap_last30`, `vwap_last30_all`, `volume_last30`, `vwap_last30_auction`, `volume_last30_auction` (15:30-16:00, with and without the closing auction).
- **Tick-rule order flow** (signed volume over price-eligible continuous volume): `ofi_tick` (session, next day); `ofi_tick_first30` (09:30-10:00), `ofi_tick_1530` (09:30-15:30) and `ofi_tick_1500_1530` (usable on the day); `ofi_tick_last30` (next day).
- **Trade sizes** (continuous, regular hours; next session): `n_trades`, `mean_trade_size`, `odd_lot_trade_share`, `odd_lot_volume_share` (odd lot: under 100 shares), `n_block`, `block_volume_share` (block: at least 10,000 shares or $200,000).
- **Off-exchange and retail:** `trf_volume_share` (share of regular volume reported to a FINRA TRF); retail buys and sells by the sub-penny rule (Boehmer, Jones, Zhang and Zhang: TRF prints with a fraction of a cent above 0.6 are buys, below 0.4 sells): `retail_buy_volume`, `retail_sell_volume`, `retail_buy_trades`, `retail_sell_trades`, `retail_oib`, `retail_oib_trades`, `retail_volume_share` (next session). The `_1530` versions (`trf_volume_share_1530`, `retail_*_1530`, `retail_oib_1530`) use trades before 15:30 and are usable on the day.
- **15:30 snapshot** (usable on the day): `last_1530`, `vwap_1530`, `volume_1530`, `high_1530`, `low_1530`, `n_trades_1530`. Defined in section 5.
- Data quality: `n_corrected`, `n_unknown_cond`, `n_records`.

**When usable.** `known` is the next session for the table as a whole. The columns in `trades_features.USABLE_SAME_DAY` use only trades public before 15:30 (12:30 on early closes) and may be used on `session_date` itself: the opening-auction fields, `ofi_tick_first30`, `ofi_tick_1530`, `ofi_tick_1500_1530`, the `_1530` retail and TRF fields, and the six snapshot fields.

## 3b. Per-5-minute trade features (`trade_buckets`, built 2026-12-20/21)

**Source and scope:** the same trade-file pass as section 3 (same condition rules), a second product: one row per security, session and 5-minute bucket that had a trade, for the top 2,000 plus the ETFs. Module `veyra.intraday.trade_buckets` (its docstring has every definition).

**Table:** `data/clean/intraday/trade_buckets/parts/<year>/` (to 2021) and `parts_holdout/<year>/` (2022 on; folder name historical). Read through `trade_buckets.scan(years)`, which returns 2011-2023 and never the holdout (2024-26 are built and sealed).

**Buckets:** `bucket` k = 0..77 holds trades public in [09:30+5k, 09:30+5(k+1)) and is **known at its end**; on early closes the last is 41. `bucket = -1` is everything before 09:30 (known at 09:30); `78` everything from the close on (known the next session). Auction prints are excluded (they are in section 3).

**Columns:** `n_trades`, `volume`, `dollar_volume`; `first`, `high`, `low`, `last`, `vwap` (price-eligible); tick-rule signed `buy_vol`, `sell_vol`; `max_size`; odd lots `odd_n`, `odd_vol`, `odd_buy_vol`, `odd_sell_vol`; blocks `block_n`, `block_buy_vol`, `block_sell_vol`, `block_trf_vol`; off-exchange `trf_n`, `trf_vol`; retail (sub-penny rule) `retail_buy_n`, `retail_sell_n`, `retail_buy_vol`, `retail_sell_vol`; intermarket sweeps `iso_buy_vol`, `iso_sell_vol`; contingent trades `qct_vol`; `sec01_vol`, `sec3031_vol` (volume in seconds 0-1 and 30-31 of each minute); `n_reopen` (reopening prints: a halt or pause ended in the bucket). Short-sale-restriction states are quote flags and are not here.

**Checked (2026-12-21):** every session of 2011-2023 is present and every top-2,000 member name-day has buckets. Against section 3, summed over buckets 0-77: trade counts, block counts and retail buy volume match exactly on every shared name-day; order-flow imbalance correlates 0.999-0.9999 by year. The two tables differ only at the edges of scope: about 2% of name-days are non-members kept from an older universe cut in section 3 and absent here, and about as many edge names are here and not there. Shares of volume (2019-03-05): sweeps 26%, retail 8%, seconds 0-1 4.2%, contingent 1.7%. About 1.3-2.1 GB a year.

## 4. Quoted spreads (sample only)

`data/clean/intraday/quote_spreads.parquet` (`veyra.intraday.quotes`): quoted and effective half-spreads, depth and quote counts from NBBO quotes, per security, session and 5-minute bucket. **One regular session per month of 2012-2021, old top 1,000 only.** It calibrates the cost model; it is too sparse for a signal. `data/clean/intraday/quote_spreads_u2000.parquet` (same columns): one session a month of 2012-2023 (144; the first 120 are the same days), every member of the top 2,000. It calibrates cost-model version 2 (`CostModel(spread_model="quote2")`, `reports/intraday_spreads_u2000.md`).

## 5. The 15:30 snapshot (decision 1)

For session *t*, cut at 15:30 ET (12:30 on early closes). Two sources give it.

**From the tick-trade features** (exact to the trade; top 2,000 from 2005):

| Field | Definition |
|---|---|
| `last_1530` | price of the last price-eligible trade from 09:30 up to and including 15:30:00, closing-auction prints excluded |
| `high_1530`, `low_1530` | highest and lowest price-eligible trade price in the same window |
| `vwap_1530` | VWAP of the price-eligible trades in the window (odd lots excluded) |
| `volume_1530` | shares of all volume-eligible trades in the window (odd lots included) |
| `n_trades_1530` | continuous (non-auction), volume-eligible regular-hours trades before 15:30 |
| open of *t* | `open_auction_price` (or `open_official`); the daily bar's `open` matched the official open within 5 bps on 93.5% of rows in 2019 |

- The window starts at 09:30, so it includes the opening auction print and excludes pre-market trades.
- `volume_1530` was a median 66-79% of the session's regular volume with the closing auction (79% in 2012, about 71% in 2019-2021, 66% in 2023), the share falling as the closing auction grew.

**From the minute bars** (all top 2,000, 2004-2026): use the regular bars that start 09:30-15:29 (buckets 0-71 of the 5-minute panel).
- Price: the close of the last bar with a trade. High and low: max and min over the bars. Volume: the sum.
- VWAP: exact only with REST bars (old top 1,000, 2012-2021). Elsewhere, use the volume-weighted (high + low + close) / 3 of each bar, an approximation; `features.vwap_approx_error` measures its error where both exist.
- Minute bars follow Massive's bar rules (all volume-eligible trades), so the price and VWAP can differ slightly from the trade features' price-eligible versions.

**Derived quantities:**
- **Return so far:** `(last_1530 × split_factor_t + dividend_t) / close_clean_{t−1} − 1`, the same form as the daily `ret`. A split or dividend going ex on *t* is known at the open.
- **Overnight return:** `r_on[t]` (previous close to open, with splits and dividends) is usable at 15:30.
- **Open to 15:30:** `last_1530 / open − 1`.
- **Partial-day volume and dollar volume:** compare `volume_1530` (or the minute-bar sum) with the same 09:30-15:30 window on earlier days, never with daily `volume`.
- **No trade by 15:30 → no snapshot that day.** `last_1530` was null on fewer than 0.004% of in-scope rows in 2012-2023, but a security-session with no trade at all has no row.

**How the existing 15:30 test builds its panel** (`exec1530.build_panels`), and how it differs from decision 1:
- It scales the close panel by `q = last_1530 / close` per security-session, so `close`, `logp` and the returns run **15:30 to 15:30 on every session**, not only on *t*. `high`, `low`, `vwap`, `volume` and `trades` are replaced by the `_1530` fields. Market cap is scaled by `q` too (`Ctx1530`).
- Where there is no 15:30 trade feature (before 2007, names outside the trades scope, or no trade before 15:30), **the close stands in** (`q = 1`).
- Decision 1 differs on both points: earlier sessions keep their full daily bars, and a stock with no trade by 15:30 has no snapshot. New alphas follow decision 1. A look-ahead test enforces it: changing day *t*'s close or full-day bar must not change the score for *t*.
- Alphas that need same-session data after 15:30 (closing auction, 15:30-16:00 features, other instruments' closes) are computed on the close panel and lagged one session (`exec1530.LAG_FROM_CLOSE`).

## 6. Timing caveats

- **Early closes** (13:00: the day after Thanksgiving, and 3 July and 24 December on a Monday to Thursday that is not a holiday): the cut is 12:30, and every 15:30 field uses 12:30.
- **Closing-auction order cut-offs** are after 15:30 on normal days (NYSE 15:45 until 2019-03-29, then 15:50; Nasdaq 15:50 or 15:55; Arca 15:59; `research.intraday.calendar.moc_cutoff`), so a 15:30 decision can always reach the close. They are three hours earlier on early closes.
- **ETF closes on day *t* are not known at 15:30.** The 33 ETFs above have `last_1530` on every session from their first trade (2004-01-02 for most; GLD 2004-11, KBE 2005-11, XBI, XHB, USO, ITB, GDX, XRT, KRE and XOP during 2006, HYG 2007-04, XLRE 2015-10, XLC 2018-06) to 2023. No other ETF has intraday data: IEF, UUP, EEM, EFA, the style ETFs and VXX have only daily bars.
- **SIP time, not exchange time.** `ts` is when the trade reached the consolidated tape, normally within milliseconds of execution.

## 7. Coverage gaps

- Tick-trade features for ranks 1,001-2,000: only 2023-01 to 2023-04 so far (section 3).
- Exact VWAP from minute bars: only REST bars (old top 1,000, 2012-2021). Elsewhere it is approximate, or comes from the trade features.
- Daily features and the 5-minute panel: rebuilt for the top 2,000 on 2026-12-19 (done).
- The intraday-derived event tables of the old library stop at 2019-12-31 and are rebuilt through 2023 ([decision 6](../decisions.md)).
- Quoted spreads: one session a month, 2012-2021, old top 1,000.
- `close_clean` in the daily bars is set to the closing-auction print when the daily close is more than 1% away from it, using the trade features, so for the new names it lacks that repair until their trades are in.

## Open questions

- **Which source is canonical for the snapshot when both exist?** Decision 1 names the minute bars; the trade features are exact to the trade and are what `exec1530` uses. Pick one per alpha, use it for day *t* and for the comparison window alike, and state it.
- **Minute-bar VWAP for ranks 1,001-2,000** is only the hlc3 approximation until their trades are in. Is that accurate enough for VWAP-based ideas, or should they wait for `vwap_1530`?
- **Odd lots in the price.** Minute-bar closes may include odd lots; `last_1530` doesn't. Not checked how often the two differ by more than a tick.

# Veyra

Statistical arbitrage research on US equities, using daily data from [Massive.com](https://massive.com)
(formerly Polygon.io), Stocks Advanced plan.

## Setup

```sh
uv sync
# .env at the project root must contain MASSIVE_API_KEY=...
```

## Data pipeline (Phase 1: raw layer)

All raw data is stored as received (unadjusted) in Parquet under `data/raw/`, which git ignores.
Re-running a command skips anything already on disk.

```sh
uv run veyra ingest grouped-daily      # daily bars, every US stock, 2004-01-02 → last complete session
uv run veyra ingest tickers-snapshots  # point-in-time ticker lists, last trading day of each month
uv run veyra ingest tickers-master     # all tickers today, active + inactive (delisting dates)
uv run veyra ingest corporate-actions  # splits, dividends
uv run veyra ingest financials         # income statements, balance sheets, cash flows (~2009+)
uv run veyra ingest filings            # SEC 10-K/10-Q index: original filing dates
uv run veyra ingest events             # ticker changes (e.g. FB → META), keyed by composite FIGI
uv run veyra ingest all                # everything, in dependency order
uv run veyra qa                        # writes reports/data_quality.md
```

`tickers-snapshots` needs grouped daily first (it uses the trading calendar), and `events`
needs the ticker snapshots and the ticker master.

| Path | Contents |
|---|---|
| `data/raw/grouped_daily/YYYY/YYYY-MM-DD.parquet` | One file per weekday. A zero-row file means the market was closed. |
| `data/raw/tickers_snapshots/YYYY-MM-DD.parquet` | Tickers listed on that month-end, all security types. |
| `data/raw/tickers_master/<fetch-date>/{active,inactive}.parquet` | Current full ticker list. |
| `data/raw/{splits,dividends}.parquet` | Corporate actions, full refresh. |
| `data/raw/{income_statements,balance_sheets,cash_flow_statements}.parquet` | Financial statements. |
| `data/raw/filings_index.parquet` | 10-K/10-Q/20-F/40-F filings and amendments since 2003. |
| `data/raw/ticker_events.parquet` | Ticker-change events per composite FIGI. |

## Clean layer (Phase 2)

```sh
uv run veyra build all        # identity (~25s) then prices (~90s); deterministic, reads only data/raw
uv run veyra validate         # compare against Massive's adjusted series -> reports/validation.md
uv run veyra qa               # report now includes clean-layer sections
```

| Path | Contents |
|---|---|
| `data/clean/security_master.parquet` | One row per security: `security_id` (e.g. `AAPL@2004-01-02`), current ticker, all tickers, CIK, FIGI, name, inferred `type` + `type_source`, first/last date, `active`. |
| `data/clean/ticker_map.parquet` | (security_id, ticker, start_date, end_date) segments, and why each segment starts (`break_reason`) or links to the previous one (`link_reason`). |
| `data/clean/bars/YYYY/part-N.parquet` | Daily bars keyed by `security_id`: raw OHLCV, `close_clean`, `dollar_volume`, `split_factor`, `dividend`, `ret` (total return), `ret_price`, `tr_index`, `split_cum`, flags. Read with `veyra.clean.prices.scan()`. |
| `data/clean/derived_adjustments.parquet` | Spinoff factors derived from ex-distribution lines. |
| `data/clean/price_events.parquet` | Every non-routine adjustment (bad closes, inferred/rejected splits, suspect returns) for review. |

**How a security is identified.** A ticker's history is cut where a different company takes over
the symbol: different FIGI/CIK with a dissimilar name across a trading gap, a 60+ day gap with
unknown ownership, or a 3x price jump across a gap. Segments are joined across ticker changes
from FIGI events, the same FIGI or CIK, the same name, or unambiguous price continuity on the
next day (RIMM→BBRY, YHOO→AABA). Spinoff parents continue where their ex-distribution line
continues (KFT→MDLZ via MDLZV), with the factor parent_close / ex_distribution_close.

**How returns are built.** `ret = (close_clean × split_factor + dividend) / prev_close_clean − 1`.
- `split_factor` combines Massive splits (spinoffs show up as fractional splits), derived
  spinoff factors, and inferred splits Massive is missing (a round ratio, no reversal, normal
  dollar volume; e.g. GOOG 2014-04-03).
- Split records the prices contradict are rejected (e.g. TOT scrip dividends recorded as 1→91.6).
- Bad closes are repaired: reverting spikes, or a close that is the outlier against both the
  previous close and VWAP (WB closed at $0.01 on 2008-09-29). VWAP includes after-hours trading,
  so it never overrides a close that agrees with the previous close (ITCI 2016-09-28).
- Dividends are USD cash per share on the ex-date bar; large ones the price contradicts are
  rejected.

**Validation (reports/validation.md):** 39 of 40 sampled liquid stocks match Massive's
`adjusted=true` series on every day (the 40th differs on one repaired bad close). Cumulative
dividend factors match Massive's `historical_adjustment_factor` to about 1e-7.

**Limitations the backtest must respect.**
- `ret_suspect`: moves beyond 5x either way that nothing explains. Some are real (LEH, biotech
  readouts, meme spikes). Others are unrecorded share exchanges (bankruptcy emergence: WLL 2020,
  WOLF 2025) or corporate actions missing from Massive (MIC's 2021 special dividend). Do not hold
  positions across them.
- No delisting returns: a security's last bar is its last regular-session close; OTC trading
  after delisting is not in the data (grouped daily excludes OTC).
- Some links can't be inferred (ticker change with a CIK change and a >8% overnight move), so
  such a company appears as two securities.
- Inferred types follow Massive's post-2016 labels, which have occasional errors (e.g. DHC, a
  REIT, is labelled FUND).

## Known data issues (verified against the API, 2026-12-09)

- **Historical `market_cap` from ticker details is wrong**: it multiplies an unadjusted
  historical price by today's share count. Compute market cap ourselves.
- **`filing_date` on financial statements is the latest filing that covers the period**, not
  the first one, and values may include restatements. Use `filings_index` or a lag.
- **Tickers get reused** (WM = Washington Mutual in 2008, Waste Management now). A ticker
  symbol is not a security ID.
- **`adjusted=true` on aggregates adjusts for splits only.** Total returns are built from the
  dividends endpoint.
- **Ratios** (`/stocks/financials/v1/ratios`) are current-only, so they can't be used in backtests.
- From **2026-12-07** a daily bar covers 21:00 ET the previous evening to 20:00 ET.
- **Security `type` is unreliable before 2016** in the point-in-time snapshots. About 25% of the
  1,000 most liquid tickers have `type = null` (including AAPL, MSFT, GOOG), ETFs are labelled
  `INDEX`, and ADRs are not labelled at all. Filtering on `type == "CS"` would drop Apple from
  the 2010 universe. Phase 2 must fill in types from later records (same CIK/FIGI) or names.
- **Snapshots miss some share classes** (e.g. GOOGL, LBTYA, DISCA in mid-2014). The bars are the
  source of truth for "was it trading"; snapshots add metadata only.
- **Bars are keyed by ticker only**, so a reused symbol joins two securities together (COIN
  shows $0.145 → $328 on its 2021 listing day). Phase 2 must split each ticker's history by
  security.
- **Bad prints exist even in liquid names** (WB 2008-09-29 closed at $0.01). Nasdaq test symbols
  (e.g. `AAZST`, `ZYSZZ`) and when-issued tickers (lower-case `w` suffix) appear in the bars.

## Decisions

- Universe: point-in-time **top 1000** by trailing dollar volume, recalculated monthly, with a
  buffer band.
- Prices from grouped daily via the REST API (not flat files).
- Total-return series built from splits plus dividends.

## Roadmap

1. **Raw layer**: download and run quality checks. (done)
2. **Security master + clean prices**: permanent security IDs, adjustment factors, total returns. (done)
3. **Point-in-time universe**: monthly top-1000 membership table.
4. **Research**: returns matrix, industry groups, PCA residual and pairs signals, vectorized
   backtester with costs.
5. Event-driven backtest, then paper trading.

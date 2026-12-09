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
  dollar volume, both prices above $0.10; e.g. GOOG 2014-04-03).
- A split or dividend dated inside a trading pause applies to the first bar after it (FNSR's
  2009 reverse split fell in a month without bars).
- Split records the prices contradict are rejected (e.g. TOT scrip dividends recorded as 1→91.6).
- Bad closes are repaired: reverting spikes (SIRI printed $25.55 for one day in 2007), or a
  close that is the outlier against both the previous close and VWAP (WB closed at $0.01 on
  2008-09-29). A spike that the day's VWAP followed is real and kept (meme squeezes, UPL
  2016-02-19). VWAP includes after-hours trading, so it never overrides a close that agrees
  with the previous close (ITCI 2016-09-28).
- Dividends are USD cash per share on the ex-date bar; large ones the price contradicts are
  rejected.

**Validation (reports/validation.md):** 38 of 40 sampled liquid stocks match Massive's
`adjusted=true` series on every day. The two others differ where ours is the better series:
SIRI's one-day bad print, and VSH's 2010 spinoff, which Massive's split-only adjustment
ignores. Cumulative dividend factors match Massive's `historical_adjustment_factor` to about
1e-7. Rebuilding twice gives bit-identical output.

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
  REIT, is labelled FUND). A name that says ADR/ADS overrides a CS label.

## Universe (Phase 3)

```sh
uv run veyra universe            # ~10s -> data/universe/top1000.parquet
uv run veyra universe --check    # also proves no month changes when future bars are removed
```

At the close of the last session of each month (the **formation date**), every eligible common
stock is ranked by its median daily dollar volume over the last 60 sessions. The chosen 1000
are the universe for **every session of the following month**: a signal computed on day d may
only trade names that are members on day d.

Eligible at formation:
- `type == "CS"` in the security master. ADRs, ETFs, funds, preferreds, units, warrants and
  rights are out. REITs, MLP units and US-listed foreign ordinary shares are CS and stay in.
- That day's ticker has no non-common suffix (lower-case `pA`/`w`, or `.U`/`.WS`/`.P`);
  share classes such as BRK.B and BF.B stay in.
- Traded on the formation date, with a close of at least $5.
- Traded on at least 50 of the last 60 sessions and 240 of the last 252 (about a year of
  history, so the first universe is formed on 2004-12-31).
- No `ret_suspect` bar in the last 60 sessions.

Members keep their seat while they rank within 1200; the remaining seats go to the best-ranked
newcomers, so the universe always has exactly 1000 names. About 11 names change per month.

```python
from veyra import universe
universe.load()                  # every candidate per formation date: stats, reason, rank, member
universe.members(date(2020, 3, 2))  # the 1000 tradable on that session
universe.daily()                 # (date, security_id, formation_date) for every member-session
```

Notes for research:
- A member can stop trading mid-month (about 40 a year: mergers, delistings). Its last bar is
  its last return; there is no delisting return.
- Both classes of one company can be members (GOOG/GOOGL, BRK.A/BRK.B); treat them as one
  company where that matters (pairs, sector neutrality).
- Point-in-time scope: the universe step uses only bars up to each formation date (`--check`).
  The clean layer it reads was built from full history in two harmless ways: security IDs and
  types are labels decided with hindsight, and a repaired bad close used the next day's close.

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

- Universe: point-in-time **top 1000 US common stocks** (no ADRs) by trailing dollar volume,
  recalculated monthly, with a buffer band (keep while ranked within 1200).
- Prices from grouped daily via the REST API (not flat files).
- Total-return series built from splits plus dividends.

## Roadmap

1. **Raw layer**: download and run quality checks. (done)
2. **Security master + clean prices**: permanent security IDs, adjustment factors, total returns. (done)
3. **Point-in-time universe**: monthly top-1000 membership table. (done)
4. **Research**: returns matrix, industry groups, PCA residual and pairs signals, vectorized
   backtester with costs.
5. Event-driven backtest, then paper trading.

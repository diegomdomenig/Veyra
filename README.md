# Veyra

Statistical arbitrage research on US equities, using daily, minute, trade and quote data from
[Massive.com](https://massive.com) (formerly Polygon.io), SEC EDGAR and other public sources.

- **What the project is and what it has found:** [docs/PROJECT_CONTEXT.md](docs/PROJECT_CONTEXT.md).
- **Daily alphas, round 2:** [docs/alpha_research/](docs/alpha_research/README.md).
- **Intraday alphas, round 3:** [testing rules](docs/alpha_research/intraday3/testing_rules.md).
- **The program that trades the strategy:** [live_trading/DESIGN.md](live_trading/DESIGN.md).
- **This file:** how each part of the code works and the known limits of the data.

## Setup

```sh
uv sync
# .env at the project root must contain MASSIVE_API_KEY=...
# and, for SEC EDGAR, SEC_USER_AGENT="<name> <email>" (the SEC asks automated clients for a
# contact; no account is needed); for minute bars from Massive's flat files,
# MASSIVE_S3_ACCESS_KEY_ID=... and MASSIVE_S3_SECRET_ACCESS_KEY=... (dashboard, Flat Files)
```

Other variables: `VEYRA_DATA_DIR` (another data folder), `VEYRA_HOLDOUT=open` (lets a run read
2024 onwards; every use is logged), `OPENROUTER_API_KEY` (only for the paid language-model runs).

```sh
uv run pytest                                                       # research, without the slow tests
UV_PROJECT_ENVIRONMENT=.venv-live uv sync --frozen                  # the trading program's own environment
.venv-live/Scripts/python -m pytest live_trading/tests -q           # the trading program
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
uv run veyra ingest ticker-details     # point-in-time SIC, list date, name, shares (~1h first run)
uv run veyra ingest ticker-details-candidates  # the same for universe candidates below the cut (after build prices)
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
uv run veyra build all        # identity (~25s), prices (~90s), delistings; deterministic. On a new
                              # machine: build identity, build prices, universe, sec facts, then delistings
uv run veyra build delistings # again after `veyra universe`, whose members it classifies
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
the symbol: different FIGI/CIK with a dissimilar name across a trading gap, a gap of 60+ trading
days that no FIGI or CIK bridges (the same name is not enough), or a 3x price jump across a gap.
Segments are joined across ticker changes from FIGI events, the same FIGI or CIK, the same name, or
unambiguous price continuity on the next day (RIMM→BBRY, YHOO→AABA). Spinoff parents continue where their ex-distribution line
continues (KFT→MDLZ via MDLZV), with the factor parent_close / ex_distribution_close.

**Spinoffs from ex-distribution lines.** A line (named "...EX-DISTRIBUTION", or an unnamed
ticker ending in V) is paired with its parent by CIK, name, or ticker (the parent's plus a
`V`/`w`/`VV`/`IV` suffix: DISw→DIS, ADPVV→ADP). The factor is applied only where the parent's
own price drops by about that much (within 0.15 in log terms), on the first bar after the line
ends; a factor of at least 1.2 may land up to 5 bars later (MIDD 2026). A bare ticker prefix
is not evidence: unnamed `...V` lines are often the spun-off company's when-issued shares
(LITEV, SNDKV), and pairing them with C, L, T or V invented returns of +80% to +340% on those
names. 81 spinoff factors pass; 72 candidate pairs are rejected.

**Ticker changes.** Massive's ticker events (by composite FIGI) are the strongest link evidence
(FB→META, ANTM→ELV, SQ→XYZ). Three more cases are handled:
- *Renamed and renamed back*: Fiserv traded as FI from 2023-06 to 2025-11, then as FISV again;
  Nasdaq's temporary fifth letters do the same for a few weeks (AGEN→AGEND after a reverse
  split→AGEN, ANSL→ANSLE as a late filer). The hole in the main ticker's history is cut and
  chained through the temporary ticker when both share a FIGI, or a CIK and a ticker prefix.
- *Corporate actions under the current ticker*: Massive files many historical splits and
  dividends under the company's present ticker (ArcBest's 2004-2013 dividends are under ARCB,
  though it traded as ABFS). Actions are matched through the security: the ticker's own
  segment, else the security that later carries the ticker, but only into a period with no
  records of its own (MCHB's 2012 dividends are the old Mechanics Bank's, not HomeStreet's).
- *Look-alike successors*: price continuity never links into a new listing, i.e. a segment
  whose `list_date` in Massive's ticker details is its first bar (Bankrate was taken private
  the day before Apellis listed at the same price). Massive's historical CIKs are too noisy
  to settle this on their own.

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
- From 2010, where the tick trades have the listing exchange's closing auction print, a daily
  close more than 1% away from it is replaced by the print (`close_from_auction`, 122 bars). Massive's
  daily close is occasionally another price, mostly on news days: HPQ 2010-08-06 shows an
  after-hours price, CVS 2015-08-24 90.21 against a 100.21 close, PCG 2019-01-24 9.98 against
  13.95. About 15 a year in 2010–2016 and none since 2020. Rebuild prices after the trades
  download (`uv run veyra build prices`).
- Dividends are USD cash per share on the ex-date bar; large ones the price contradicts are
  rejected.

**Validation (reports/validation.md):** 38 of 40 sampled liquid stocks match Massive's
`adjusted=true` series on every day. The two others differ where ours is the better series:
WDC's 2025 Sandisk spinoff, which Massive's split-only adjustment ignores, and BF.B, whose
splits we apply where the raw prices drop (2:1 on 2016-08-19: $99.65 → $50.40) while
Massive's adjusted BF.B series does not. (Earlier samples: SIRI's one-day bad print, VSH's
2010 spinoff.) Cumulative dividend factors match Massive's `historical_adjustment_factor` to about
1e-7. Rebuilding twice gives bit-identical output.

**Limitations the backtest must respect.**
- `ret_suspect`: moves beyond 5x either way that nothing explains. Some are real (LEH, biotech
  readouts, meme spikes). Others are unrecorded share exchanges (bankruptcy emergence: WLL 2020,
  WOLF 2025) or corporate actions missing from Massive (MIC's 2021 special dividend). Do not hold
  positions across them.
- No delisting returns: a security's last bar is its last regular-session close; OTC trading
  after delisting is not in the data (grouped daily excludes OTC).
- Unrecorded corporate actions below the 5x threshold are not flagged. Among universe members
  (5.5M member-days) 262 daily returns exceed ±50%; most are real (LEH, FNM, BSC, GME, AMC),
  but some are artifacts: spinoffs neither Massive nor an ex-distribution line records (ITT
  2011-11-01), a ticker that passed to a spun-off or merged company (ENR 2015, IR 2020, CZR
  2020, JNS→JHG 2017), and a missing split (HANS 2006). Check large moves before trusting them.
- Some links can't be inferred (ticker change with a CIK change and a >8% overnight move), so
  such a company appears as two securities. UTX→RTX (2020) is one on purpose: Carrier and
  Otis were spun off the same day and Massive has no adjustment for it, so linking would
  create a false -42% return. Mergers into a newly listed entity (WWE→TKO) also start a new
  security.
- Inferred types follow Massive's post-2016 labels, which have occasional errors (e.g. DHC, a
  REIT, is labelled FUND). A name that says ADR/ADS overrides a CS label.

## Universe (Phase 3)

```sh
uv run veyra universe            # ~10s -> data/universe/top2000.parquet
uv run veyra universe --check    # also proves no month changes when future bars are removed
```

At the close of the last session of each month (the **formation date**), every eligible common
stock is ranked by its median daily dollar volume over the last 60 sessions. The chosen 2000
(`config.UNIVERSE_SIZE`, set by `VEYRA_UNIVERSE_SIZE`; the research used the top 1000 until
2026-12-16, git tag `u1000-final`) are the universe for **every session of the following
month**: a signal computed on day d may only trade names that are members on day d.

Eligible at formation:
- `type == "CS"` in the security master, and, as of the formation date, not an ADR and not
  typed as anything other than a common stock in Massive's ticker details (funds and BDCs,
  ETFs, preferreds, notes and warrants are out; `UNIT` is tolerated because Massive still
  labels KKR & Co. Inc. a unit in 2018-2020). Massive only types ADRs from 2016-10-31, so
  earlier months use the name ("TEVA PHARMACEUTCL INDS ADR", "TOTAL S.A. ADS (REPTG ...)") and,
  for an ADR that was still listed in 2016-10 (AstraZeneca, "ASTRAZENECA PLC"), its first
  reliable type. That back-fill is the universe's one input from after the formation date: it
  corrects a gap in Massive's data, not a fact unknown at the time. ADRs that delisted before
  2016-10 and never said "ADR" in their name are missed. Companies that replaced their ADRs
  with ordinary shares enter from then (AngloGold Ashanti 2023-09, AstraZeneca 2026-02).
  US-listed foreign ordinary shares (Canadian and other direct listings) are CS and stay in.
- Not a REIT (SIC 6798) and not a publicly traded partnership or other pass-through vehicle
  (MLPs, LLC units, royalty trusts, Canadian income trusts; recognised by name), both as of
  the formation date from Massive's ticker details. A partnership stays one until a later name
  marks a corporation, since Massive drops the "L.P." for years at a time ("Enterprise
  Products Partners", 2016-2019). Companies that converted move with their status: Equinix
  counts as a REIT from 2015, American Tower from 2012, Blackstone, KKR, Ares and Apollo stop
  being partnerships when they became corporations (2018-2019).
- That day's ticker has no non-common suffix (lower-case `pA`/`w`, or `.U`/`.WS`/`.P`);
  share classes such as BRK.B and BF.B stay in.
- Traded on the formation date, with a close of at least $5.
- Traded on at least 50 of the last 60 sessions and 240 of the last 252 (about a year of
  history, so the first universe is formed on 2004-12-31).
- No `ret_suspect` bar in the last 60 sessions.

Members keep their seat while they rank within 1.2 times the size (2400); the remaining seats
go to the best-ranked newcomers, so the universe always has exactly 2000 names. About 21 names
change per month (11 for the top 1000).

```python
from veyra import universe
universe.load()                  # every candidate per formation date: stats, reason, rank, member
universe.members(date(2020, 3, 2))  # the members tradable on that session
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

## Research and backtests (Phase 4)

These are the first two textbook strategies, kept as benchmarks. Later strategies are in
`veyra.research.strategies`, `composites` and `strategy_ml`.

```sh
uv run veyra backtest                    # development period 2005-2023 -> reports/backtest_dev.md
uv run veyra backtest --only pca pairs   # selected configurations
uv run veyra backtest --holdout          # 2024+ holdout, headline strategies only (logged)
```

**Development and holdout.** Development runs never load data after 2023-12-31
(`config.SEALED_END`). 2024 onwards (`config.HOLDOUT_START`) is a holdout: `--holdout` runs only the headline strategies (`HEADLINE` in
`veyra/research/report.py`), writes `reports/backtest_holdout.md` and appends to
`reports/backtest_holdout_log.md`. Run it once, after the strategies are fixed; tuning after looking at
it makes it in-sample.

**Panel** (`veyra.research.panel`): dense session × security arrays of total returns, log
total-return index, dollar volume and membership for every security that was ever a member.
One line per company: where two classes are members (GOOG/GOOGL), only the better-ranked one
is traded. Industry is the 2-digit SIC as of the formation date.

**Strategies.**
- `pca` (`veyra.research.pca`): residual mean reversion after Avellaneda and Lee (2010). Each
  day: 15 principal components of the members' 252-session return correlations; each stock's
  last 60 returns regressed on them; the cumulative residual fitted as an Ornstein-Uhlenbeck
  process; trade the s-score (open at ±1.25, close at -0.5 / +0.75), only where the residual
  reverts within about 30 sessions. Equal weights, half long and half short. Variants hedge
  each position with the market factor or with all 15 factors, as in the paper.
- `pairs` (`veyra.research.pairs`): at each month-end, pairs within a 2-digit SIC industry
  with return correlation ≥ 0.5 and an Engle-Granger ADF statistic ≤ -3.34 on the log
  total-return indices, half-life 3-40 sessions; the best 100, each stock in at most two.
  Trade the spread's z-score the next month: open at ±2, close at 0.5, stop at 4. Two classes
  of one company are never paired.

**Backtest** (`veyra.research.backtest`): weights decided at close t trade at close t (the
default, chosen for this project) or at close t+1 (`lag=1`, reported alongside). Costs are
5 bps per side on traded value plus 50 bps a year on the short book; turnover is measured
against the book after the day's drift. Returns are on capital equal to gross exposure 1.

**Development results (top 1000, 2005-2021, reports/backtest_dev.md).** Before costs both strategies
have a small edge: Sharpe 0.71 for `pca` and 0.58 for `pairs` at 0 bps. They trade about
25% of the book a day (average holding about a week), so at 5 bps per side the net Sharpe is
-0.43 and -0.12; it breaks even near 3 bps. Hedging with the factors, as in the paper, makes it
worse (more turnover). Trading one close later lowers every Sharpe by about 0.3-0.4, so most
of the edge is in the first day. The two strategies correlate at 0.2; a 50/50 blend does not
rescue them. Volatility is low (3-4% a year at gross exposure 1) because the book is spread
over about 190 names a side. The holdout has not been run.

## Alpha library (Phase 5)

```sh
uv run veyra alpha list                       # registered alphas, by family
uv run veyra alpha eval                       # every alpha on 2012-2021 -> reports/alphas/ex/*.md
uv run veyra alpha eval rev_5d mom_12_1       # selected alphas
uv run veyra alpha report                     # reports/alpha_library_ex.md from the registry
uv run veyra alpha eval --variant vol         # volatility-scaled positions -> reports/alpha_library_vol_ex.md
uv run veyra alpha eval --variant plain       # industry-neutral only -> reports/alpha_library_plain_ex.md
uv run veyra alpha eval --variant barra       # neutral to every style factor -> reports/alpha_library_barra_ex.md
```

**Splits.** In-sample is 2012-2023 (earlier sessions are warm-up history only); models are
chosen by walk-forward validation inside it, and 2024 onwards stays sealed. The top-1000 work
used 2012-2019 in-sample and a 2020-2021 pseudo-holdout opened only for finalists (logged in
`reports/pseudo_holdout_log.md`); that window is retired and its code is kept at git tag
`u1000-final`.

**Writing an alpha** (`veyra/research/alphas/`): a function of the panel and a `Ctx` that
returns a session × security score, known at the close of that session, where higher means buy.
Operators (`veyra.research.ops`) are point-in-time: rolling windows only look back, and
cross-sectional ones only see the same session. `Ctx` caches shared inputs (log returns and
their overnight / intraday / VWAP parts, market and industry returns, beta, volatility).
The panel's `vwap` is the regular-session VWAP of price-eligible trades (closing auction
included) from the tick-trade summary. The daily bar's VWAP, which also weights after-hours
trades and so looks ahead at the close, is used only where the summary has no row (panel
cache v5, 2026-12-13).

```python
@alpha("rev_5d", "A", "A9", "Minus the 5-session return", horizon="1w")
def rev_5d(p, ctx):
    return -ops.ts_sum(ctx.lr, 5)
```

**Evaluation** (`veyra.research.evaluate`): the score is ranked within the universe,
neutralised by 2-digit SIC industry (or by the market), smoothed with EWMA half-lives 0, 2, 5,
10 and 20 sessions (the best by net Sharpe is reported; every half-life counts as a trial),
scaled to gross exposure 1 and backtested at same-close execution with 5 bps per side plus
borrow. Each run reports rank IC and its decay over 1-20 sessions (Newey-West t), net and gross
Sharpe, turnover, the one-day-late Sharpe, Sharpe under the size-dependent cost model at $100M
(`veyra.research.costs`), long and short legs, beta, and results by year and by liquidity
tercile. Every run is a trial in `data/research/registry/`, and the deflated Sharpe in
`reports/alpha_library.md` counts all of them. The library report also shows the correlation
of the alphas' returns and evaluates combinations of the signals.

**Style risk** (`veyra.research.risk`): Barra-style exposures known at each close, z-scored
across the universe: beta (252 sessions), total volatility (63), residual volatility
(orthogonal to beta and size), size (log market cap from EDGAR share counts, imputed from
dollar volume where unknown), non-linear size, liquidity (share turnover, orthogonal to
size), 12-1 momentum, 5-session reversal, long-term reversal (3 years to 1 year ago),
liquidity trend (21- over 252-session dollar volume), dividend yield (trailing year, rebased
for splits), and from EDGAR fundamentals book-to-price, earnings yield (earnings and cash
flow), leverage (liabilities / assets) and growth (one-year revenue growth). `dvsize` keeps
the old dollar-volume size proxy (`core_dv` is the core set with it). Factor returns come from daily
within-industry cross-sectional regressions; every evaluation reports how much of the alpha's
P&L the market and these factors explain (R²) and the net Sharpe of the rest.

**Neutralisation is a choice of factor set.** Since 2026-12-10 every alpha is neutral to
industry plus the `core` set (beta, volatility, size) by default; momentum and reversal are
left in, since many alphas are built on them. `--variant` evaluates every alpha another way,
as `<alpha>.<variant>`: `vol` (default neutralisation, but positions divided by each
name's 63-session volatility, floored at the 10th percentile, and neutralised again, so
names contribute similar risk; an alpha can ask for this with `scale="vol"`), `plain`
(industry or market only), `barra` (every style above except
total volatility), or a list such as `beta,size,divyld`. An alpha can also set its own, e.g.
`neutral="industry+style:barra"`. The `fund` set is the four fundamental styles. Eight alphas that turned out to be near-copies of momentum
stay in the library but are left out of combinations (`REDUNDANT_OF` in
`veyra/research/alphas/base.py`).

**Cost-aware combiner** (`veyra.research.combine`, `uv run veyra alpha combine`, report in
`reports/combiner.md`). It turns the stored scores of every alpha (except the near-copies)
into one book, in two walk-forward steps:

1. **Forecast.** Each session, a cross-sectional ridge regression of the next `horizon`
   sessions' industry-relative return on all alpha z-scores. An EWMA of the coefficients known
   by then (half-life 252 sessions) turns today's z-scores into an expected daily return per
   name. The alphas' weights are learned, not picked in-sample.
2. **Book.** At each close, starting from yesterday's book drifted by today's returns, the
   optimiser maximises expected return minus a risk penalty minus `kappa` times the cost model
   (half-spread plus square-root impact at $100M). Industry and beta/volatility/size
   neutrality are enforced by a penalty, and mean gross exposure is 1. The linear cost gives
   each name a no-trade band and the impact term makes trades partial. It is solved per
   session by accelerated proximal gradient with an exact closed-form cost step.

`kappa` (costs per session, below 1 because a position earns over its whole holding period)
and the forecast horizon are tuned in-sample, and every configuration is recorded as a trial.
The report compares the optimiser with two cost-unaware baselines: the same forecast through
the library pipeline, and the equal-weight average of the scores.

**Relationship alphas** (`veyra.research.relations`, family B, report in
`reports/relations.md` with one report per area in `reports/relations/`). `relations.py` is the
toolkit for alphas built on links between companies:

- **Point-in-time graphs:**
  - `from_links` builds them from the stored firm graph;
  - `from_edges` builds them from any edge table with `known` dates. By default each `period`
    is a full snapshot; with `per_source=True` each firm keeps the edges of its own latest
    filing;
  - `from_rows` rebuilds a graph every n sessions from data up to t;
  - `corr_graph` builds one from return correlations;
  - `knn_edges` (with `rank_features`) gives nearest neighbours in a feature space, for use
    inside `from_rows`.
- **Graph algebra:** `union`, `intersect`, `filter_graph`, `same_group` (keep or drop
  same-industry edges) and `topk_graph` (re-cut to each firm's k heaviest edges).
- **Peer aggregates:** `peer_mean`, `peer_spread` and `event_window` (a value summed over
  event sessions).
- **Transforms:** `hedged_residual`, `ts_zscore` and `ou_sscore`. `ops.ewm(..., max_gap=n)`
  stops carrying a mean through more than n rows without data (e.g. after a name loses its
  peers).
- **`screen`:** a fast in-sample read of a raw signal, taking about 15 s. It gives the rank IC
  at 1/5/21 sessions and the IC left after removing own reversal, momentum and industry
  momentum. It also reports `ind_share`, the share of the signal's variance that is between
  industries. Above 0.9 it warns: industry neutralisation would remove an industry-level
  signal, so screen those with `neutral="market"`.

The alphas live in `veyra/research/alphas/rx/`, one module per area (news, supply chain,
competitors, text similarity, common ownership, fundamental similarity, statistical,
event spillovers), with their graph builders in the `_*_build.py` modules. Every module
in the alpha package is imported automatically. A module in `rx/` that fails to import is
skipped with a warning instead of breaking the library. Quick reads are logged to
`data/research/screens.parquet`.

**Evaluation slots** (`veyra.research.slots`). The evaluation engine peaks at about 4 GB, and
an alpha that builds a large signal (the news alphas, for example) takes it to about 7 GB.
So `alpha eval` and `relations.session()` take one of `VEYRA_EVAL_SLOTS` (default 2)
machine-wide slots, held through OS file locks in `data/research/locks/`, and wait for a free
one. Registry writes are serialised by a lock, so parallel evaluations are safe.

**Derived-panel cache** (`veyra.research.derived`). Style exposures, factor returns, betas,
log market cap and the cost model take about 15 s to build. They are written once to
`data/research/derived/<signature>/` as read-only memory-mapped `.npy` files and shared by
every evaluation process. The signature hashes the panel's data, the fundamentals cache
and the source of the modules that compute these panels, so a change to any of them
starts a fresh directory; the two most recent are kept (about 1.5 GB each). Deleting the
folder is always safe.

**Evaluation speed.** One alpha takes about 13 s to evaluate, plus its own signal-building
time. Ranks come from `ops.RankIndex`: each panel is sorted once, and the forward returns are
ranked once per horizon. After that, the rank IC of any subset of names takes linear time.
Backtests run only on the in-sample window plus a 5-day margin. All of this is exact: the
results match the earlier full-sort code to within 2e-15.

## Intraday research (`veyra.research.intraday`)

Intraday alphas are **sparse and triggered**: a condition fires in one stock, we trade it,
and we exit on a rule. Every trade has to earn more than it costs. A cross-sectional book
rebalanced every few minutes cannot do that.

- **5-minute bar panel** (`bars`). `build_year(y)` writes `data/research/intraday/bars5/<year>/`:
  - one `(sessions, 78, names)` float32 memory map per field: open, high, low, close
    (carried forward within the session), VWAP, volume and trades;
  - the year's universe members followed by 31-33 ETFs (SPY, QQQ, IWM, sector SPDRs, ...).

  Bucket k holds the minute bars starting in [09:30 + 5k, 09:30 + 5k + 5). Its values are
  known at `bucket_end(k)`, so bucket 71 is complete at 15:30. Early closes (13:00) leave
  buckets 42+ empty. The closing auction is not in the bars; use the daily panel's `close`.
  Years 2011-2023 are built for the top 2,000, about 1.2 GB each. The holdout is refused.
- **Costs** (`costs`).
  - **Half-spread:** the Abdi-Ranaldo estimator on consecutive minute bars, from the
    previous 21 sessions only, times a time-of-day profile, with a floor of half a tick.
    `spread_model` then calibrates it to spreads measured from NBBO quotes: `"quote"` (the
    default, fitted on the top 1,000), `"quote2"` (fitted on the top 2,000, used by round 3) or
    `"bar"` (no calibration).
  - **Impact:** square-root, `impact_coef * sigma * sqrt(notional / ADV)`.
  - **Fees** per side, and `auction_bps` for trades at the opening or closing auction.
- **Event backtester** (`events`). `run(fn, Spec(...))`: `fn(bars, panel)` returns an int8
  `(sessions, 78, names)` array of +1 / -1 decisions taken at the end of a bucket.
  - **Entry:** in the next bucket, at its VWAP, first trade or last price.
  - **Exit:** after n buckets, at the closing auction, at the next open or at the next close.
  - **Hedge:** optional, with SPY or another ETF, sized on each entry batch's net exposure.

  It returns a trade log (gross, cost split, net) and a summary: trades per day, bp per trade,
  a day-clustered t-stat, hit rate, gross and net Sharpe, best-days concentration and a
  by-year table. Only members trade, and only inside the research window.
- **Minute-level event backtester** (`minute_events`): the same idea with the decision at any
  minute and the fill at the VWAP of the next few minutes.
- **Calendar** (`calendar`): closing-auction cut-offs by exchange and date, index rebalances and
  expiries.
- **Calibration** (`calibrate.run_all()`, report in `reports/intraday_calibration.md`) re-runs
  three published effects: end-of-day reversal, market intraday momentum, and news drift
  against no-news reversal.

**Quotes** (`veyra.intraday.quotes`). The full NBBO history is about 5.6 TB for 2012-2021 alone, so
only a sample is kept: one session a month, streamed and reduced to quoted and effective
half-spreads, depth and quote counts per stock and 5-minute bucket.

- `quote_spreads.parquet`: 2012-2021, old top 1,000 (`reports/intraday_spreads.md`).
- `quote_spreads_u2000.parquet`: 2012-2023, top 2,000 (`reports/intraday_spreads_u2000.md`).

Both are in `data/clean/intraday/`. They calibrate the cost model
(`veyra.intraday.quote_calibration`) and are too sparse for a signal.

## Research dashboard (`veyra.dashboard`)

```bash
uv run veyra dashboard            # serves http://127.0.0.1:8765/ and opens it
uv run veyra dashboard --build-only
```

A local, dark-themed overview with six tabs. It is served on 127.0.0.1 only.

- **Data:** a coverage timeline set against the research windows, and one card per dataset.
  Each card shows what the dataset is, its years, the number of securities (in total and per
  year), rows, size on disk, the point-in-time rule and licence notes.
- **Alphas:** the "liked" alphas, those with an in-sample **gross** Sharpe of at least 0.2,
  taken unsmoothed (change `LIKED_MIN_SHARPE` in `veyra/dashboard/build.py`), with a switch
  to show all of them. Single alphas are judged before costs because costs are handled when
  alphas are combined. Each
  alpha shows:
  - Sharpe, turnover and holding period;
  - IC IR and IR/√turnover;
  - deflated Sharpe;
  - cumulative P&L;
  - Sharpe by year;
  - cost sensitivity;
  - a style-factor check.

  A heatmap shows how correlated the visible alphas' P&Ls are.
- **Alpha map:** the alphas placed by how similar they are.
- **Round 2 alphas:** the top-2,000 round, exploration (2012-21) beside confirmation (2022-23).
- **Strategy 1:** performance, costs, turnover and stocks traded, including its one logged
  2024-2026 holdout run.
- **Intraday strategy:** the 15 intraday trades in one $1M book, 2012-2026: P&L, Sharpe, drawdown, turnover, stocks and
  trades a day, order sizes, costs, and every trade's own edge and profit. It reads what `python -m
  veyra.research.intraday.strategy tilt` (and `equal`) wrote in open mode.

The page reads a snapshot, `data/dashboard/snapshot.json`; the **Refresh** button rebuilds it
from disk in a few seconds. Apart from the Strategy 1 and Intraday strategy tabs, which show results already logged, it
reads only the in-sample (2012–2023) research results. For the data tab it reads only dates and
identifiers, so listing holdout coverage does not open the holdout. To add a dataset, add an entry to `veyra/dashboard/catalog.py`.

## Fundamentals from SEC EDGAR

```sh
uv run veyra sec all     # map securities to CIKs, download company facts, build fundamentals
uv run veyra sec facts   # CIK map + download only (skips files already on disk; --refresh: again)
uv run veyra sec build   # extract and build from what is on disk, lay items on the panel
```

**Source.** XBRL "company facts" (`data.sec.gov/api/xbrl/companyfacts`), one JSON per CIK,
holding every value a company filed in 10-K/10-Q filings since about 2009, with the filing
date of each. Raw documents are kept gzipped in `data/raw/sec/companyfacts/`.

**Point in time** (`veyra.sec.fundamentals`). Every value is taken as first reported: the
earliest filing of a period's value wins, so restatements never leak backwards, and it is
usable from the day after it was filed. Flows become 3-month quarters (reported directly,
from year-to-date differences, or the annual figure minus three quarters) and
trailing-twelve-month sums; gross profit is revenue minus cost of revenue where not tagged.
Standardised unexpected EPS and revenue (seasonal random walk over 8 quarters) are built from
the quarters. On the panel (`veyra.research.fund`, cached in `data/research/fund_v*`) each
session sees the latest period whose filing was available, until it is 500 days old.

**Earnings announcements** (`veyra.sec.filings`). Every filing of the companies we use is
listed from `data.sec.gov/submissions` (`data/clean/sec/filings.parquet`, also the base for
insider and 13F data). An 8-K reporting item 2.02 is an earnings release; it counts from its
acceptance day if accepted before 15:30 Eastern, else from the next session. Quarterly EPS,
revenue, net income and their surprises are available from the latest release between the
period end and the 10-Q/10-K (the latest, so a partial pre-announcement does not date the
full results), typically days to weeks before the 10-Q.

**Which CIK** (`veyra.sec.ciks`). Securities change CIK when the issuer reorganises under a
new holding company (Google into Alphabet, Cigna, BlackRock, Exxon), so each security's CIK
history is rebuilt from the monthly snapshots. Massive's CIKs are often wrong (XRAY carried
Danaher's for twelve years, L-3 JetBlue's, Stamps.com Renaissance Technologies'), so every CIK,
the master one included, is kept only if the security's name matches one of the CIK's EDGAR
names, current or former (`data.sec.gov/submissions`). A predecessor's filings count only
around the months it was the security's CIK. Lines of one company share their CIKs.

**Market cap** is a company figure: shares (cover-page count, else balance-sheet count, else
weighted-average shares, carried through splits) times the close. A count is used only if the
market cap it implies is plausible against the line's dollar volume (63-session mean turnover
between 0.002% and 50% a day): that catches counts tagged in thousands and counts in another
class's units. Multi-class companies take the figure of their most liquid credible line
(BRK.B gets Berkshire's from BRK.A).

**Coverage**, primary members 2012-2019: market cap 89-91%, equity 89-93%, TTM revenue
80-89%, gross profit about 60%. What is missing: Canadian and other foreign filers (40-F,
20-F; IFRS XBRL only from 2017), banks filing with the FDIC (FRC, SBNY), multi-class companies
that tag share counts only by class (V, STZ, DISH), securities whose CIK history Massive lost
(DIS before 2019) or got wrong with no right one to replace it (AET, RTN, BCR). The SEC's
quarterly Financial Statement Data Sets, which keep values by class, would recover the
multi-class cases.

### Extended fundamentals (`veyra.sec.fundamentals_ext`)

```sh
uv run veyra sec fundamentals-ext [--report]   # from the company facts on disk; about 1 minute
```

An additive table of 48 more accounting items for the FN and CA ideas in
`docs/daily_ideas/fundamental_alt.md` (taxes, stock compensation, buybacks, financing flows,
deferred revenue, payables, goodwill and write-downs, debt maturities, leases, pensions).
`facts_ext.parquet` keeps every filing of every value (4.8M rows, all vintages, for
restatement work); `fundamentals_ext.parquet` (3.0M observations, 2,398 CIKs, 15 MB) has the
layout of `fundamentals.parquet` (cik, item, end, value, filed, avail) and the same rules,
from the same functions: the first-reported value of a period wins whichever tag carried it,
usable the day after filing; flows are `<item>_q` (3-month: direct, year-to-date difference,
or the year minus three quarters) and `<item>_ttm`; balance-sheet items are instants.
`fundamentals_ext.panel_arrays(p, items)` lays them on a panel through the CIK history like
`fundamentals.panel_arrays`; nothing is cached and the research fund cache is not touched.
No announcement dating: every item counts from its 10-Q/10-K.

Coverage, share of universe member-months with a value by the panel rule (flows `_q` / `_ttm`;
all years in `reports/fundamentals_ext.md`):

| item | kind | main tag (+ fallbacks) | 2012 | 2015 | 2019 |
|---|---|---|---|---|---|
| `payables` | stock | `AccountsPayableCurrent` +1 | 73 | 76 | 76 |
| `deferred_rev_cur` | stock | `ContractWithCustomerLiabilityCurrent` +2 | 28 | 32 | 46 |
| `deferred_rev_noncur` | stock | `ContractWithCustomerLiabilityNoncurrent` +2 | 15 | 17 | 26 |
| `deferred_rev` | stock | `ContractWithCustomerLiability` +2 | 8 | 9 | 35 |
| `rpo` | stock | `RevenueRemainingPerformanceObligation` | 0 | 0 | 26 |
| `allowance_doubtful` | stock | `AllowanceForDoubtfulAccountsReceivableCurrent` +1 | 62 | 64 | 65 |
| `warranty` | stock | `ProductWarrantyAccrual` +2 | 18 | 18 | 17 |
| `inv_raw`, `inv_wip`, `inv_fg` | stock | `InventoryRawMaterials` ... (+ net-of-reserve tags) | 29-37 | 28-37 | 27-35 |
| `tax_expense` | flow | `IncomeTaxExpenseBenefit` +1 | 88 / 87 | 90 / 90 | 91 / 92 |
| `pretax_income` | flow | `IncomeLossFromContinuingOperationsBeforeIncomeTaxes...` (2) | 80 / 78 | 86 / 86 | 88 / 89 |
| `tax_current` | flow | `CurrentIncomeTaxExpenseBenefit` (annual) | 5 / 65 | 5 / 73 | 3 / 75 |
| `tax_deferred` | flow | `DeferredIncomeTaxExpenseBenefit` | 56 / 81 | 52 / 85 | 51 / 85 |
| `taxes_paid` | flow | `IncomeTaxesPaidNet` +1 | 44 / 83 | 46 / 87 | 47 / 87 |
| `tax_payable` | stock | `AccruedIncomeTaxesCurrent` +1 | 52 | 52 | 49 |
| `dta_gross` | stock | `DeferredTaxAssetsGross` (annual) | 57 | 67 | 72 |
| `dta_valuation_allowance` | stock | `DeferredTaxAssetsValuationAllowance` (annual) | 57 | 75 | 80 |
| `unrecognized_tax_benefits` | stock | `UnrecognizedTaxBenefits` (annual) | 77 | 83 | 83 |
| `sbc` | flow | `ShareBasedCompensation` (cash-flow add-back) | 70 / 72 | 73 / 77 | 75 / 78 |
| `sbc_expense` | flow | `AllocatedShareBasedCompensationExpense` (note) | 32 / 41 | 38 / 53 | 39 / 57 |
| `buyback` | flow | `PaymentsForRepurchaseOfCommonStock` +1 | 61 / 61 | 66 / 67 | 67 / 69 |
| `buyback_shares` | flow | `TreasuryStockSharesAcquired` +2 (shares) | 31 / 33 | 33 / 37 | 33 / 36 |
| `buyback_auth_left` | point | `StockRepurchaseProgramRemainingAuthorizedRepurchaseAmount1` +1 | 17 | 23 | 23 |
| `equity_issued` | flow | `ProceedsFromIssuanceOfCommonStock` | 27 / 28 | 27 / 27 | 24 / 26 |
| `option_proceeds` | flow | `ProceedsFromStockOptionsExercised` +3 | 50 / 54 | 51 / 56 | 47 / 56 |
| `debt_issued` | flow | `ProceedsFromIssuanceOfLongTermDebt` +2 | 41 / 43 | 49 / 53 | 46 / 51 |
| `debt_repaid` | flow | `RepaymentsOfLongTermDebt` +1 | 42 / 42 | 46 / 47 | 46 / 47 |
| `acquisitions` | flow | `PaymentsToAcquireBusinessesNetOfCashAcquired` +1 | 46 / 48 | 52 / 56 | 52 / 57 |
| `goodwill` | stock | `Goodwill` | 75 | 78 | 81 |
| `intangibles` | stock | `IntangibleAssetsNetExcludingGoodwill` +1 | 65 | 71 | 75 |
| `goodwill_impairment` | flow | `GoodwillImpairmentLoss` | 9 / 19 | 12 / 27 | 15 / 34 |
| `asset_impairment` | flow | `AssetImpairmentCharges` +1 | 18 / 24 | 19 / 28 | 22 / 32 |
| `restructuring` | flow | `RestructuringCharges` | 22 / 21 | 27 / 26 | 27 / 28 |
| `dna` | flow | `DepreciationDepletionAndAmortization` +2 | 70 / 71 | 74 / 78 | 74 / 79 |
| `st_investments` | stock | `ShortTermInvestments` +2 | 32 | 31 | 30 |
| `debt_current` | stock | `DebtCurrent` +2 | 57 | 61 | 59 |
| `debt_due_1y` ... `_5y`, `_after5y` | stock | `LongTermDebtMaturitiesRepaymentsOfPrincipalInNextTwelveMonths` ... +1 each | 37-49 | 46-57 | 47-56 |
| `interest_expense` | flow | `InterestExpense` +2 | 70 / 73 | 70 / 75 | 70 / 74 |
| `interest_paid` | flow | `InterestPaidNet` +1 | 42 / 78 | 45 / 84 | 47 / 84 |
| `lease_commitments` | stock | `OperatingLeasesFutureMinimumPaymentsDue` +1 | 59 | 69 | 83 |
| `op_lease_liab` | stock | `OperatingLeaseLiability` (ASC 842) | 0 | 0 | 51 |
| `pension_liab` | stock | `PensionAndOtherPostretirementDefinedBenefitPlansLiabilitiesNoncurrent` +2 | 30 | 31 | 29 |

For comparison, `assets` is at 89-92% and `revenue_q` 81-90% on the same measure. Caveats:
- *Missing is not zero.* Event items (impairments, restructuring, acquisitions, equity
  issuance) are mostly tagged only when non-zero; payment items are often tagged only when
  the firm paid.
- *Annual-only items.* Tax footnotes, maturity tables, current tax and (for about half the
  firms) taxes and interest paid come once a year with the 10-K, so a `_q` exists only where
  the firm reports the item quarterly; use `_ttm` (the fiscal-year figure) for those.
- *Tag changes.* ASC 606 (2018) renamed deferred revenue to contract liabilities and changed
  balances on adoption, and `rpo` exists only from 2018; ASC 842 (2019) moved operating
  leases onto the balance sheet (`op_lease_liab` from 2019; `lease_commitments` switches from
  the ASC 840 to the ASC 842 maturity table, not quite the same quantity). The 2017 tax act
  distorts tax items in late 2017 and 2018. Fallback chains mix close but not identical
  concepts in a few items (`debt_current`: total current debt, else current maturities;
  `intangibles`: total, else finite-lived; `tax_payable`; inventory gross or net of
  reserves): within a company the winning tag changes between consecutive periods in under
  4% of cases for most items, 6-8% for `dna`, `interest_paid`, `asset_impairment`,
  `buyback_shares` and `lease_commitments` (at the 2019 switch).
- *Stock compensation* is two items: the cash-flow add-back is year-to-date and the note is
  often 3-month, so one fallback chain alternated tags in 31% of quarters.
- *Restatements* never replace the first report in the built table (the vintages are in
  `facts_ext.parquet`). A derived quarter is dated by the later of its two filings.
- Flows derived from year-to-date differences can be slightly negative when a year-to-date
  figure was reclassified (1-7% of quarters for payment and charge items; tax refunds make
  `taxes_paid` negative legitimately).
- 2010-2011 are thin: detailed tagging of the notes started in each filer's second XBRL year.
- Left out for sparse or dimension-only tagging: pension funded status, revolver headroom,
  short-term debt flows; employee counts are not tagged before 2020. Shares outstanding,
  dividends paid, capex, R&D and SG&A are already in `fundamentals.parquet`.

**Insider transactions** (`veyra.sec.insider`, `uv run veyra sec insider`, after `sec
facts`). The SEC's quarterly Insider Transactions Data Sets (Forms 3, 4, 5 and amendments, every
issuer, 2006 onward; zips in `data/raw/sec/insider/`) become three tables in `data/clean/sec/`:
`insider_trades.parquet`, one row per transaction line (about 10M: issuer, first reporting
owner with director / officer and title / 10% owner flags, transaction date and code P, S, A,
M, F, G..., acquired or disposed, shares, price, shares owned after, direct or indirect,
derivative terms, and two Rule 10b5-1 indicators: the checkbox from April 2023 and a footnote
text match before it, which also fires on "not pursuant to a plan"); `insider_holdings.parquet`
(mostly Form 3); and `insider_owners.parquet`, every owner of a joint filing. A filing counts
from its EDGAR acceptance (same day before 15:30 Eastern, else the next day), or from the filing
date plus one day where `filings.parquet` has no acceptance time (2006-2007 and issuers outside
the universe), never before the filing date. Amendments are separate rows: most re-report the
whole form, so filter on `amendment` before summing. `insider.with_security` maps issuers to
securities through the CIK history. The median Form 4 arrives two business days after the
trade and three quarters arrive after 15:30. Foreign private issuers file nothing; there is no
data before 2006, and the data sets trail EDGAR by up to a quarter.

**Institutional holdings, Form 13F** (`veyra.sec.holdings13f`, `uv run veyra sec 13f`). From
the SEC's Form 13F data sets (XML filings, 2013-Q2 on; zips in `data/raw/sec/13f/`, 3 GB).
`holdings_13f.parquet` (71M rows) has one row per position in a security we map, with filer,
report period, filing date and `known`, the first session after the filing date (the data sets
carry no acceptance time). Every 13F-HR and 13F-HR/A is its own record: `effective_filings` and
`holdings_asof(date)` give what was public on a date, where a restatement replaces the report
and a NEW HOLDINGS amendment (often positions released from confidential treatment months later)
adds to it, each from its own date. Values are dollars. The unit ($000 before 2023-01-03,
dollars after) is decided per filing from prices, because about 12,000 filings got it wrong.
Leave `suspect` rows (implausible price or filing total) and option rows (`put_call`) out of
ownership measures.

13F has CUSIPs, not tickers, and we have no CUSIP master, so CUSIPs are mapped by price: each
quarter, the median across filers of value / shares must match the security's close within 1%
over a run of quarters, confirmed by a shared name word or by OpenFIGI (which knows live CUSIPs
only; answers cached in `openfigi.jsonl`), and OpenFIGI separates share classes
(`cusip_map.parquet`). The map is fitted on the whole history, so it identifies securities with
hindsight; holdings and dates are point in time. 99.7% of universe member-quarters have holdings.
Filings are due 45 days after the quarter (median 41). Before 2013-Q2, see the text filings
below. `data/clean/sec/13f_stage/` (2 GB) is an intermediate and can be deleted.

**13F before the data sets** (`veyra.sec.holdings13f_text`, `uv run veyra sec 13f-text`).
13F-HR and 13F-HR/A filings 2004-Q1 to 2013-Q2, listed from EDGAR's full index and fetched
largest filers first (resumable; `--steps 1,2` is the top 1,500 filers). The text or HTML
information table is parsed for check-digit-valid CUSIPs, value, shares and put/call.
`holdings_13f_text.parquet` and `filings_13f_text.parquet` follow the XML-era layout plus
`source`, so the two eras concatenate. `known` uses the EDGAR acceptance time (the same session
if accepted before 15:30 ET, else the next), never before the filing date. The report period is
always a quarter end before filing (`period_source` says how it was found, because some filers
type the signing date into the header). Each filing's `parse_quality` compares the parsed total
with the cover page total; about 92% of value is within 5% or off by exactly 1000×. CUSIPs map
by the same price fingerprint, confirmed by the XML-era map. Leave out `suspect` rows, option
rows and filings whose `parse_quality` is `partial` or `excess`. Until the fetch covers all
filers, breadth and crowding measures lean toward large managers.

**5% stakes, Schedule 13D/13G** (`veyra.sec.stakes`, `uv run veyra sec stakes`). The 13D and
13G filings whose subject is a universe company, fetched most important first: 13D 2008–2021,
then 13G originals, then 13G amendments, then other years. Each filing is parsed from text,
HTML or the XML forms used since December 2024. `stakes_filings.parquet` has the filer, the
type of reporting person, percent and shares from the cover pages, the 13D/13G form and
amendment number, the Item 4 purpose text, and activist-intent flags (board, sale, strategic
alternatives, buyback, management, engagement). It also marks 13G→13D and 13D→13G switches and
drops below 5%. `known` follows the 15:30-ET acceptance rule. `stakes.holders_asof(date)` gives
the 5%+ holders public on a date. Items-only amendments have no percent, so use `percent_last`.
Exclude merger and voting-agreement 13Ds (`flag_deal`). Cover pages leave out swaps. The
`KNOWN_ACTIVISTS` list is hindsight: use it for labels, not signals. `--build-only` also counts
the filings of today's companies that are not on disk (companies added since the last fetch).

**Fund holdings, Form N-PORT** (`veyra.sec.nport`, `uv run veyra sec nport`). From the SEC's
quarterly N-PORT data sets (late 2019 on): equity positions in shares, mapped by CUSIP or ISIN
(`nport_holdings/<quarter>.parquet`), monthly fund assets and flows (`nport_flows.parquet`), and
Lou (2012) flow-induced trading per security and month (`nport_fit.parquet`). Only the
quarter-end report is public on filing and the data sets carry no acceptance time, so `known`
is the session after the filing date, about 56 days after the report date.

**Corporate events** (`veyra.sec.events`, `veyra.sec.index_changes`, `uv run veyra sec
events`). `events.parquet` holds about 1M dated EDGAR events for our securities: 8-K items,
13D/13G and their amendments, tender offers and merger proxies (with `role`: subject, filer or
party, from the filing header), registrations, shelf and note programmes, IPOs and lock-up
expiries. `known` follows the 15:30-ET acceptance rule. IPO rows are known on the first trading
day. A lock-up expiry is estimated at 180 days (`estimated`) where the final prospectus gives no
term; where it does, the row is known only once that prospectus is public. `events_sp500.parquet`
has S&P 500 adds and drops with announcement, `known` and effective dates. `build_russell()`
gives the Russell reconstitution calendar. `--headers N` fetches more filing headers per run, at
one request a second, to resolve roles.

**Filing text** (`veyra.sec.text`, `uv run veyra sec text --priority 1..4`). 10-K and 10-Q
primary documents and the EX-99 earnings releases of item-2.02 8-Ks, for every security CIK
from 2004. Priority 1 is 10-Ks; 2 adds 8-K releases 2012–2019; 3 adds 10-Qs 2012–2019; 4 is
everything. The download is resumable from a manifest. Raw files are stored as cleaned text
lines in `data/raw/sec/text/filings/` and can be deleted once built. `sections/year=Y/<form>.parquet`
has one row per section: 10-K Items 1, 1A, 3, 7 and 7A; 10-Q MD&A and risk factors; 8-K EX-99.
The longest span wins, so the table of contents is skipped. An EX-13 pass recovers MD&A
incorporated by reference. `split_status` says per filing whether each section was found,
short, by reference or missing. `features.parquet` has Loughran–McDonald word counts and
cosine and Jaccard similarity to the same company's previous section ("Lazy Prices"; content
words only; the signal sits in the low tail). It also has changes in length and risk-factor
count; winsorise the count, since some filers bold whole paragraphs. `major_customers.parquet`
holds 10%-customer mentions with the raw sentence; names are not normalised. `known` follows
the 15:30-ET acceptance rule. The LM dictionary is a single later version, which is a mild
look-ahead.

**Share classes and segments** (`veyra.sec.fsds`, `uv run veyra sec fsds`). From the SEC's
Financial Statement and Notes data sets: every XBRL fact with its dimensions, 2009 on. Zips are
streamed, filtered to our CIKs into `data/raw/sec/fsds/extract/`, then deleted. A company added
to our list later is missing from them: the build warns, and `--refresh` fetches the data sets again.
`class_shares.parquet` has cover-page and balance-sheet share counts by class.
`class_map.parquet` maps each class to the line trading it (by TradingSymbol, Massive snapshot
count or class letter) and checks it against dollar volume. `segments.parquet` has revenue,
operating income and other items by business segment, geography, product and major customer.
`known` follows the 15:30-ET acceptance rule; period ends are rounded to month ends by the SEC.
Values match company facts 99.99% of the time where both exist. `fundamentals.market_cap`
fills its gaps with `class_market_cap`, the sum over classes, which adds about 1–2 points of
primary-member coverage (V, STZ, BRK, …). Unlisted classes are valued one-for-one, so Visa is
about 10% low.

## Earnings calendar and news from Benzinga (Massive add-ons)

`uv run veyra benzinga all` (`veyra.benzinga`). Raw pages are kept gzipped in
`data/raw/benzinga/`. The licence is for individual use only: the data stays local and is never
committed.

**Earnings** (`data/clean/benzinga/earnings.parquet`, about 300k releases, dense from 2012,
with consensus, actuals and surprises for EPS and revenue). `date` and `time` are New York
wall-clock times: the docs say "EST", but the gap to 8-K acceptance is the same in summer and
winter. Use `known_best`, the session a 15:30 decision can use: Benzinga's time from 2015; before
2015, or when Benzinga's time is unknown (stored as 00:00), the date of an 8-K item 2.02 filed
within a day. At any date, an 8-K item 2.02 filed from a day before to 7 days after Benzinga's
date overrides Benzinga's time when it is later, unless a Benzinga Earnings-channel article (at
most 2 tickers, published 0-60 minutes after Benzinga's time, before the 8-K) confirms it. Benzinga files old releases under the company's latest ticker (Meta's 2012 results
are under META), so securities are matched through the ticker's latest holder, its holder on the
release date and company names (96% mapped). EPS fields are restated for some later splits,
inconsistently. `*_eps_raw` are in the share basis of the release date: the factor is chosen
against SEC EPS where possible, else every split up to the record's `last_updated`, which is
right in 88% of the cases SEC can decide. Records are not point in time in their values: many
pre-2020 records were edited years later in bulk passes. From 2024 the stored consensus often
differs from the estimate in Benzinga's own release-time headlines (35-40% agree in 2025-2026,
95-98% in 2019-2023), so for recent years the headlines are the better consensus.

**News** (`news.parquet`, about 3M articles from April 2009; bodies as HTML in
`news_body/<year>.parquet`; ticker links in `news_tickers.parquet`). Tickers are as of
publication and are mapped to securities on the New York publication date (95% of links; the
rest are OTC, foreign and Benzinga pseudo-tickers). `published` is reliable from 2012: ids
follow publication order, and backdated inserts and late edits are a 2009-2011 artefact. Many
articles are headline-only (about half before 2018, 11-14% since 2023). Universe coverage: 86-92%
of member-months have an article in 2011-2019 and 92-96% since 2020.

**Massive news** (`veyra.news.massive_news`, `uv run veyra news download`, then `build`). The
`/v2/reference/news` archive (about 850k articles), month by month into `data/raw/news/massive/`
and cleaned into `data/clean/news/massive_articles.parquet` and `massive_article_tickers.parquet`
(tags mapped to securities on the publication date; 98.5% map). The usable history starts in
April 2021, not the documented 2016 (about 400 articles before). Massive loads news in hourly
batches, so `known` comes from `available_utc` (the publication hour plus 1h10m): in effect the
cutoff is 15:00, not 15:30. Per-ticker sentiment (`insights`, model-written) exists only from
2024-07-02, entirely inside the holdout. The publisher mix changes sharply (Zacks is missing from
2024-08 to 2026-08; MarketWatch and Seeking Alpha stop in 2024), and from 2024-2025 descriptions
are model-written summaries, so normalise counts by publisher and period. Benzinga's archive
above is the longer and denser news source; this one is a cross-check and adds the sentiment.

## Short selling and settlement data

`uv run veyra shorts all` (about 20 minutes the first time; reruns fetch only new files). Every
table has `known`, the first session a 15:30 decision can use the row, and `security_id`, mapped
on the record's date with share-class separators normalised (`BRK/B`, `BRKB` to `BRK.B`).

- **Daily short-sale volume** (`veyra.finra.short_volume`, `data/clean/finra/short_volume/`,
  from August 2009): FINRA's off-exchange (TRF/ADF) short and total volume per symbol and day,
  from the consolidated file from 2018-08-01 and the summed venue files before. Posted by 18:00,
  so usable the next session. It is off-exchange volume only and includes market-maker hedging:
  use changes and ranks, not the level as "share of volume sold short".
- **Short interest** (`veyra.finra.short_interest`, from 2017-12-29; earlier history is not free):
  twice-monthly positions for listed stocks, published on the 7th business day after settlement
  (checked against FINRA's and Nasdaq's calendars) and usable the session after. Recompute days
  to cover from our own volume; the source floors and caps it.
- **Weekly ATS and other off-exchange volume** (`veyra.finra.ats`, from December 2021 only):
  usable the session after FINRA's first publication, about 3 weeks after the week for Tier 1
  stocks and 5 for Tier 2.
- **Fails-to-deliver** (`veyra.sec.ftd`, `data/clean/sec/ftd.parquet`, from 2004): balances per
  settlement date. Each file is dated by its Last-Modified time from December 2020, else period
  end plus 24 days for half-month files and quarter end plus 4 months for the 2007-2009 quarterly
  archives (`publication_basis`). 2004 to mid-2007 was only published in 2010 (`backfill`), and
  before 2008-09-16 only balances of 10,000 shares or more were listed, so FTD signals start in
  late 2008.

FINRA files are current versions (some short-interest rows are revised), not strictly as first
published.

## Minute bars (`veyra.intraday`)

Minute bars for every universe member over its membership (plus 5 sessions of margin), under
the ticker it had at the time, and 33 ETFs (SPY, QQQ, IWM, DIA, MDY, the sector SPDRs, rate,
credit and commodity ETFs), from 2004. They come from two sources:

- Massive's S3 flat files (`uv run veyra intraday flat download`, needs the `MASSIVE_S3_*` keys;
  about 35 minutes for everything, 2.1 billion bars, 24 GB at 11 bytes a bar in
  `data/raw/minute/flat/<year>/<YYYY-MM>.parquet`). The raw day files are streamed and never
  kept.
- For 2012-2021, also the REST API (`uv run veyra intraday rest download --years 2012-2021`,
  15 GB in `data/raw/minute/<year>/`), which adds Massive's per-bar VWAP. Its bars are otherwise
  identical to the flat files'.

All bars are kept, including pre-market, after hours and overnight. `ts` is New York time,
`session_date` the session (bars from 20:00 belong to the next one), and `regular` marks
09:30-16:00 (13:00 on early closes, checked against the data for every year). Prices are raw
(not adjusted), stored as float32: fine for returns, but BRK.A is only accurate to about 6 cents.
`veyra.intraday.flat.month_bars(y, m)` merges the two sources, REST first.

`uv run veyra intraday features` writes `data/clean/intraday/daily_features.parquet` (2004-2023)
and `daily_features_holdout.parquet` (2024 on, sealed: research code reads only the first). Per
security and session:

- regular-session OHLC, volume, VWAP and trade count;
- the 15:30-16:00 VWAP and volume, the share of volume in that window and the first-30-minute
  return;
- the 15:59 close against the official close;
- pre-market, after-hours and overnight volume.

Where there is no per-bar VWAP, the VWAP is the volume-weighted (h+l+c)/3 (`vwap_method`): for
the 15:30-16:00 window it is within 0.34 bps of the true VWAP at the median and 4.5 bps at the
99th percentile. The closing auction is mostly missing from the minute bars (its volume is in
`unbarred_volume`, 10-12% of daily volume by 2019-2021), so the official close and auction
volume come from the daily bar, and the 15:30-16:00 window is continuous trading only.

**Tick trades** (`veyra.intraday.trades`, `uv run veyra intraday trades run [--max-minutes N]`).
Streams Massive's trade flat files (`trades_v1`: 4.2 TB for 2004–2026 at about 120 GB an hour;
about 12 hours for 2012–2021). It keeps one row per security and session for universe members
and the ETFs, in `data/clean/intraday/trades/parts/` (before 2022) or `parts_holdout/` (2022
on). Read it with `trades.scan()`, which returns 2022-2023 as research data and 2024 on (the
holdout) only when the holdout is open. Trades are filtered by Massive's condition rules; corrected,
out-of-sequence and average-price trades are excluded. Columns:

- **Auctions:** the listing exchange's opening and closing auction prints (price, volume, time,
  source) and the closing auction's share of volume.
- **Volume and VWAP:** session and 15:30–16:00 VWAP and volume, with and without the cross
  (`vwap_last30_all` matches Massive's bar VWAP exactly).
- **Order flow:** tick-rule signed volume for the session, the first 30 minutes, 15:00–15:30
  and the last 30 minutes.
- **Trade sizes:** trade size, and the odd-lot and block shares.
- **Off-exchange and retail:** the TRF share and the Boehmer–Jones–Zhang–Zhang retail
  imbalance.
- **15:30 snapshot:** last price, VWAP, volume, high and low.

`known` is the next session. The `*_1530`, `*_first30` and `open_auction_*` columns use only
trades public before 15:30, so they may be used the same day.

The closing auction print is identified on more than 99.6% of sessions from 2010 (18–69% in
2007–2009, when the closing condition codes were sparse). It equals the daily close on 96% of
sessions in 2010–2013, 99% in 2014–2015 and 99.9–100% from 2017. The largest differences are bad
daily closes, now repaired (see "How returns are built"). The **daily open is not the opening
auction** on 13–52% of sessions (2010: 52%, 2019: 13%): use `open_auction_price` for market-on-open logic.
The 15:30–16:00 VWAP matches the minute bars' to a median of 0.001 bp. Coverage: 2004 to 2026-12-08 complete
(5,770 sessions) with no failed sessions; the universe starts in 2005, so 2004 covers few securities.
Before 2013-12-09 the tape has no odd lots, which understates retail flow.

**Trades by 5-minute bucket** (`veyra.intraday.trade_buckets`, `uv run python -m
veyra.intraday.trade_buckets run | status`). A second product of the same pass, in
`data/clean/intraday/trade_buckets/`: per security, session and 5-minute bucket, signed volume,
odd lots, blocks, off-exchange and retail flow, intermarket sweeps and halt reopenings. It covers
2011-2023 for research (`trade_buckets.scan()`); 2024 on is sealed. Field definitions:
`docs/alpha_research/cards/intraday.md`, section 3b.

## Firm graph (`veyra.links`)

`uv run veyra links [steps] [--report]`. Edges between universe securities, one file per kind
in `data/clean/links/edges_<kind>.parquet` (src_id, dst_id, weight, period, known, rank, plus
extras), top 100 neighbours per stock per period:

- `sic`: SIC peers, monthly.
- `news_bz`, `news_massive`: news co-mentions (Benzinga from 2009, Massive from 2021-04), weight
  1/(n-1) per article tagging 2-5 securities, 12-month windows, monthly.
- `own13f`: 13F common ownership (Anton-Polk FCAP over filers with at most 500 positions),
  quarterly from 2004 (text-era filings to 2013-Q1, XML after), as public two sessions after
  the 45-day filing deadline. Where no XBRL market cap exists (before ~2010) a company's cap
  is its 13F value over the quarter's median ratio, or over 0.7 when no quarter ratio exists.
- `tnic3`, `fic`: Hoberg-Phillips text-based industry similarity (2003-2023) and FIC-300
  industries (to 2015), bridged gvkey to CIK through the `farr` link table, known from July 1 of
  the year after the fiscal year (their data is itself published a year or more late).
- `customer`: supplier to customer, from 10-K major-customer disclosures (built once
  `data/clean/sec/text/major_customers.parquet` exists).

`links.graph.neighbors(asof, kind, k)` gives each member's top-k neighbours as known at 15:30
on `asof`; `combined` blends kinds; `adjacency` gives a matrix for peer-return signals. In
2012-2019, linked pairs' market-adjusted daily returns correlate at 0.25 (TNIC), 0.21 (SIC),
0.13 (news) and 0.06 (13F), against about 0.005 for unlinked pairs, and the kinds overlap little
(top-10 Jaccard 0.02-0.17). Caveats: Hoberg-Phillips match Loews to Lowe's 10-K; FCAP is
dominated by size (use `cos` or residualise); identities (gvkey, CUSIP, names) are fitted with
hindsight, values are not. Validation in `data/clean/links/report.md`.

## FDA, clinical trials and patents (`veyra.alt`)

`uv run veyra health all` (about 10 minutes plus downloads; `--only fda|trials|patents`).
Tables in `data/clean/alt/{fda,trials,patents}/`:

- **FDA** (openFDA bulk files): every Drugs@FDA submission (`approvals`, `material` marks
  original NDA/BLA approvals and efficacy supplements), complete response letters (published
  by FDA only from 2025-07), Enforcement Report recalls (from 2012-06), device PMAs and 510(k)s,
  and FAERS adverse-event counts per brand and quarter.
- **Clinical trials** (ClinicalTrials.gov API v2): about 171k industry studies, kept as dated
  snapshots; events (registered, results posted, terminated, completed) for universe sponsors.
- **Patents** (PatentsView final release through 2024, from the USPTO's Zenodo deposit, plus
  the Kogan-Papanikolaou-Seru-Stoffman value data): weekly grants, claims, point-in-time
  forward citations and economic value per company. Grants from 2025 on need a USPTO Open Data
  Portal key.

Names map to securities through `veyra.alt.sponsors.Matcher`: about 400 dated aliases for
subsidiaries and acquisitions (Wyeth goes to PFE from 2009-10-15; Genentech counts as Roche,
outside the universe), plus name rules; 99% of patent name matches agree with the KPSS CRSP
match. `known`: the session after the action for material approvals and CRLs; after the posted
letter, or the action plus 7 days, for unannounced submissions; after the weekly report for
recalls; the grant Tuesday for patents; quarter end plus 120 days for FAERS; the session after
the posted date for trials. Trial status changes are bounded by the record's last update (the
record history cannot be scripted), so they can be late, never early. Drugs@FDA and
ClinicalTrials.gov carry today's sponsor names; big foreign pharma (Novartis, Roche, GSK,
AstraZeneca, Sanofi) is outside the universe.

## Wikipedia attention (`veyra.alt.wikipedia`)

`uv run veyra wikipedia {map,dumps,daily,redirects,build,all}`, with each step resumable. It
builds daily English Wikipedia page views per security from 2012 in
`data/clean/alt/wikipedia/pageviews.parquet` (columns: `views`, `views_desktop`,
`views_article`, `views_redirects`, `page_id`, `source`, `known`, `known_lag2`).

- **Map** (`article_map.parquet`, with validity dates). Securities are matched to Wikidata by
  CIK, then ISIN, then ticker, then name, and every match passes a name check. A security can
  change article (Google to Alphabet in 2015-10), so restart trailing windows when `page_id`
  changes. About 91–94% of member-days are mapped in 2012–2019. The map uses hindsight, like
  the 13F CUSIP map.
- **Views** come from Wikimedia's "pageview complete" dumps, not the API, which throttles
  anonymous clients. Only the blocks that can hold our titles are decompressed. An
  article's attention is its title plus its redirects (former names). A merged company's old
  article counts only from the day it became a redirect.
- **Point in time.** Day d (UTC) is `known` at the first session on or after d+1. Wikimedia
  posts at about 03:00 UTC, and about one day in thirty arrives late, so `known_lag2` (d+2)
  is there for robustness checks.
- **Breaks.** Before 2015-05 the counts are legacy pagecounts: desktop only, every agent
  counted, bot bursts, and whole-market level shifts in late 2014. From 2015-05 they count
  users only, across all access methods. Use `views_desktop` across the break, changes
  against a trailing window rather than levels, and divide by the day's cross-section. Seven
  days in 2013–2014 have no data anywhere.

## Government contracts, lobbying and congressional trades (`veyra.alt`)

`uv run veyra gov [names dod lobbying usaspending congress] [--build-only]`. Company names map to
`security_id` as of each date through `names.NameMatcher`. It uses universe and EDGAR names
bounded by when each CIK belonged to the security, plus about 90 dated aliases for contractor
acquisitions such as Sikorsky moving from UTX to LMT. It returns nothing when two companies
match. Tables are in `data/clean/alt/gov/`.

- **DoD contract awards** (`dod_contracts.parquet`, 2010–2021, about 50k awards). Parsed from
  the daily 5 p.m. announcements, read from Internet Archive copies because defense.gov blocks
  automated clients. `known` is the session after release. Multiple-award ceilings are split
  equally (`amount_share`); IDIQ ceilings inflate totals.
- **USAspending** (`usaspending_actions.parquet`). Federal contract actions of $1M or more, from
  bulk files that keep recipient and parent names as reported (the search API rewrites them to
  current names). `known` is the later of the action and report dates, plus 90 days for DoD (the
  FPDS release delay) or 5 days for civilian agencies. Dollar values are current, corrected
  figures, not as first published. `usaspending_quarterly()` gives obligations per security and
  quarter.
- **Lobbying** (`lobbying.parquet`, LD-2 reports 1999 on). House Clerk XML from 2013; before
  that, the archived Senate quarterly files. `known` is the session after filing.
  `lobbying.quarterly()` keeps the latest amendment per client, registrant and quarter.
- **Congressional trades** (`congress_trades.parquet`, from about 2014). Periodic transaction
  reports from Senate eFD (HTML) and House electronic PDFs; scanned and paper reports are not
  parsed. `known` is the session after the report was filed, never the trade date. The median
  lag is about 4 weeks. **Legal notice:** 5 U.S.C. app. 105(c) makes it unlawful to use these
  reports for any commercial purpose other than news. Here they are for private research only
  and need legal review before any commercial or fund use. eFD removes reports six years after
  a senator leaves office, so older Senate data has survivorship bias.

## Macro and regime data

`uv run veyra macro` (`veyra.macro`, needs `FRED_API_KEY` in `.env`; about 20 minutes the
first time, bound by FRED's 120 requests a minute) builds `data/clean/macro/`:

- **Every ALFRED vintage of 187 FRED series** (`vintages.parquet`; the list is in
  `veyra.macro.series`): inflation, inflation expectations (Michigan, Cleveland Fed,
  breakevens), Treasury and money-market rates, activity, labour, regional Fed surveys, credit,
  financial conditions, commodities, FX and volatility.
- **Calendars:** FRED release dates (`releases.parquet`) and FOMC meetings, statements, SEP and
  minutes from 1994 (`fomc.parquet`).
- **Cboe indexes:** VIX and its term structure, VVIX, SKEW and the other vol indexes
  (`cboe.parquet`); the free put/call ratios stop in October 2019.
- **Surveys:** Philadelphia Fed SPF, NY Fed SCE and Atlanta Fed GDPNow (`surveys.parquet`).

Each vintage row has `known`, the first session whose 15:30 decision could use it: releases
before 15:30 Eastern (CPI, jobs, GDP, claims, FOMC statements) count from their publication day;
later or unknown-time releases, and every daily close (yields, VIX, oil), from the next session.
A value is usable while `known <= t < known_end`, so revisions never leak backwards. Alphas read
it with `veyra.macro.asof.asof(series_id, dates)`, which gives the latest observation as
published by each date; `asof_change` takes both values from one vintage.

ALFRED's history often starts after 2004: Treasuries and FX from 2005-06, claims 2009, NFCI
2011, breakevens 2014. Earlier values were loaded when ALFRED began tracking the series and are
flagged `backfill`, with an estimated `known_est` (observation date plus the series' median
publication lag); for releases those values are revised ones. Not available free: ISM, the
Conference Board LEI, fed funds futures and OIS (proxies: bills minus the funds rate, the 2-year
yield on FOMC days). FRED now keeps the ICE BofA credit spreads only from December 2023; Moody's
Baa and Aaa yields are the long credit series. Checks and revision examples are in
`data/clean/macro/report.md`.

## Free data batch (2026-12)

Free, no-login sources added for the ideas in `docs/daily_ideas/`. Row counts, coverage and
match rates are in `reports/free_data_batch.md`. Each module's docstring has the details.

### Form ADV: adviser type of 13F filers (`veyra.sec.adv`)

`uv run veyra sec adv [--build-only]`. The SEC's Form ADV bulk data sets
(`data/raw/sec/adv/`, three zips, 2000-10 to 2024-12) plus the monthly registered-adviser
rosters from 2025-12 (`roster/`). Every filing of every adviser is classified:

- `hedge_fund`: half or more of its private-fund assets are hedge funds (Schedule D 7.B.1).
- `private_fund`: half or more of its assets are pooled vehicles, or it is an exempt reporting
  adviser with private funds.
- `mutual_fund`: half or more of its assets are investment companies.
- `other`.

`known` is the session after the filing date (for a roster, after its posting date).

13F filers are matched to a CRD by CIK (the ADV's own CIK field), else by a normalised name.
`filer_class_13f.parquet` takes, for each 13F filing, the adviser's latest ADV known by then.
About 60-65% of 13F filings are matched, but only 42-48% of 13F value. Unmatched filers are
mostly parent holding companies, banks, insurers and foreign institutions.

Caveats:

- Before 2011-11-05 the form had no hedge-fund question, so hedge funds fall under
  `private_fund`.
- Name matches use the adviser's later names, a mild hindsight.
- There are no rosters for 2025-01 to 2025-11.

### Reg SHO threshold lists (`veyra.finra.threshold`)

`uv run veyra shorts threshold` downloads the daily lists and builds
`data/clean/finra/threshold.parquet` (market, date, symbol, `security_id`, `run_days`,
`day13`). Sources:

- Nasdaq's nasdaqtrader.com files, 2010 on.
- The NYSE, NYSE American and NYSE Arca lists from nyse.com. Cloudflare throttles these
  hard (HTTP 429 with waits of up to an hour), so they download slowly and incrementally.

A list dated D is generated after the close (23:00 or 21:05 ET), so `known` is the next
session. Symbols map point in time through the ticker map.

### PatentsView classes and citations (`veyra.alt.patent_classes`)

`uv run veyra health all` (after the patents), or only these with `--only patent_classes`. The
CPC tables (current and at issue), CPC titles, WIPO fields and the full US citation table (146M
rows) are kept in `data/raw/alt/patents/patentsview/`, the zips compressed. They are converted
in chunks to `data/clean/alt/patents/`, by a default run only the first time.

Two tables join them to the firm patents of `veyra.alt.patents`:

- `firm_cpc.parquet`: the CPC classes of each firm patent.
- `firm_citation_links.parquet`: firm-to-firm citations, with `known` taken from the citing
  patent's grant.

Current CPC applies later reclassifications. CPC at issue exists only from 2013.

### Congressional votes and committees (`veyra.alt.congress_votes`)

`uv run veyra gov votes`. Sources:

- Voteview members, roll calls and individual votes for the 101st Congress on.
- The unitedstates/congress-legislators files: legislators, terms and committees.
- Committee membership snapshots rebuilt from that repository's git history, 2012-11 on.

These are linked to the congressional-trade filers through `congress_member_link.parquet`.
Roll calls are `known` the session after the vote. DW-NOMINATE scores are estimated over whole
careers, so they carry hindsight.

These are private research only, like the trades.

### BEA input-output tables (`veyra.alt.bea_io`)

`uv run veyra gov bea`. BEA's AllTablesIO and AllTablesSUP zips (`data/raw/alt/bea/`) give
the Use and Make tables:

- summary level for 1997-2023;
- detail level for 2007, 2012 and 2017.

They also give the NAICS concordance. `io_links.parquet` has supplier and customer shares for
each industry pair.

The tables are the current vintage, so older years carry later revisions. `known_est` is an
estimated release date:

- summary tables: January of year+2;
- detail tables: the benchmark release dates.

### FINRA margin statistics (`veyra.macro.margin`)

Part of `uv run veyra macro`. Monthly debit balances in margin accounts and free credit
balances, 1997 on, are in `data/clean/macro/finra_margin.parquet`. It uses the vintages layout
that `veyra.macro.asof` reads. `known` is an estimated release date:

- from 2011: the 21st of the next month;
- before 2011: the start of the second month after.

Only the current file is published, so revisions are not tracked.

AAII sentiment and ICI weekly flows were skipped: both sites refuse automated access (HTTP
403), and AAII requires a membership.

### Merger terms from 8-K text (`veyra.sec.merger_terms`)

`uv run veyra sec merger-terms --budget 5` covers 8-Ks with item 1.01 whose text is on disk
and that describe a merger agreement with per-share terms. For each one, an OpenRouter chat
model (`openai/gpt-4.1-mini`, JSON output) extracts:

- the target and the acquirer;
- the structure and the cash/stock/mixed split;
- cash per share, exchange ratio, headline price per share and stated premium;
- deal value, expected close, and the termination and reverse termination fees.

The input is only the public SEC text: the 8-K and its EX-99 press release. Replies are cached
in `data/raw/sec/merger_terms/responses.jsonl`, so reruns pay only for new filings. The table
is `data/clean/sec/merger_terms.parquet`.

Caveats:

- It only covers the 8-Ks the existing fetchers downloaded (universe securities, 2012-2021).
- Values are as stated in the filing and have not been checked one by one.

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
- **CIKs in snapshots and ticker details are often wrong** (another company's, an investment
  manager's), sometimes for over a decade. Check them against EDGAR names before use
  (`veyra.sec.ciks`).
- **Snapshots miss some share classes** (e.g. GOOGL, LBTYA, DISCA in mid-2014). The bars are the
  source of truth for "was it trading"; snapshots add metadata only.
- **Bars are keyed by ticker only**, so a reused symbol joins two securities together (COIN
  shows $0.145 → $328 on its 2021 listing day). Phase 2 must split each ticker's history by
  security.
- **Bad prints exist even in liquid names** (WB 2008-09-29 closed at $0.01). Nasdaq test symbols
  (e.g. `AAZST`, `ZYSZZ`) and when-issued tickers (lower-case `w` suffix) appear in the bars.

## Decisions

- Universe: point-in-time **top 2000 US common stocks** (top 1000 until 2026-12-16; no ADRs,
  funds, REITs or partnerships) by trailing dollar volume, recalculated monthly, with a buffer
  band (keep while ranked within 1.2 times the size).
- Prices from grouped daily via the REST API (not flat files).
- Total-return series built from splits plus dividends.

## Roadmap

1. **Raw layer**: download and run quality checks. (done)
2. **Security master + clean prices**: permanent security IDs, adjustment factors, total returns. (done)
3. **Point-in-time universe**: monthly top-N membership table (top 2000). (done)
4. **Research**: returns matrix, industry groups, PCA residual and pairs signals, vectorized
   backtester with costs. (framework done; the textbook signals do not survive 5 bps costs)
5. **Research platform and alpha library**: evaluation harness, risk and cost models, optimizer,
   feature store, then the idea catalogue in waves. See
   [docs/research_ideas.md](docs/research_ideas.md). (done; round 2 on the top 2,000 has a
   first wave of 157 theses, and a full re-run on the rebuilt data is pending)
6. **Strategies on the alphas**: walk-forward validation, then one frozen look at the holdout.
   (strategy 1 done as a pipeline test: net Sharpe 0.28-0.37 on 2024-2026)
7. **Intraday alphas, round 3**: 483 theses in 185 families, tested under common rules. (done;
   rounds 4 to 6 followed, results in docs/alpha_research/)
8. **Paper trading** of the intraday book: see [live_trading/DESIGN.md](live_trading/DESIGN.md).

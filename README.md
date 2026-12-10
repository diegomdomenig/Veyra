# Veyra

Statistical arbitrage research on US equities, using daily data from [Massive.com](https://massive.com)
(formerly Polygon.io), Stocks Advanced plan.

## Setup

```sh
uv sync
# .env at the project root must contain MASSIVE_API_KEY=...
# and, for SEC EDGAR, SEC_USER_AGENT="<name> <email>" (the SEC asks automated clients for a
# contact; no account is needed)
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
uv run veyra universe            # ~10s -> data/universe/top1000.parquet
uv run veyra universe --check    # also proves no month changes when future bars are removed
```

At the close of the last session of each month (the **formation date**), every eligible common
stock is ranked by its median daily dollar volume over the last 60 sessions. The chosen 1000
are the universe for **every session of the following month**: a signal computed on day d may
only trade names that are members on day d.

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

## Research and backtests (Phase 4)

```sh
uv run veyra backtest                    # development period 2005-2021 -> reports/backtest_dev.md
uv run veyra backtest --only pca pairs   # selected configurations
uv run veyra backtest --holdout          # 2022+ holdout, headline strategies only (logged)
```

**Development and holdout.** Development runs never load data after 2021-12-31. 2022 onwards
is a holdout: `--holdout` runs only the headline strategies (`HEADLINE` in
`veyra/research/report.py`), writes `reports/backtest_holdout.md` and appends to
`reports/holdout_log.md`. Run it once, after the strategies are fixed; tuning after looking at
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

**Development results (2005-2021, reports/backtest_dev.md).** Before costs both strategies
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
uv run veyra alpha eval                       # every alpha on 2012-2019 -> reports/alphas/*.md
uv run veyra alpha eval rev_5d mom_12_1       # selected alphas
uv run veyra alpha report                     # reports/alpha_library.md from the registry
uv run veyra alpha eval NAME --pseudo-holdout # 2020-2021, finalists only (logged)
uv run veyra alpha eval --variant plain       # industry-neutral only -> reports/alpha_library_plain.md
uv run veyra alpha eval --variant barra       # neutral to every style factor -> reports/alpha_library_barra.md
```

**Splits.** In-sample is 2012-2019 (earlier sessions are warm-up history only), the
pseudo-holdout is 2020-2021 and is opened only for finalists (each run is appended to
`reports/pseudo_holdout_log.md`), and 2022 onwards stays sealed.

**Writing an alpha** (`veyra/research/alphas/`): a function of the panel and a `Ctx` that
returns a session × security score, known at the close of that session, where higher means buy.
Operators (`veyra.research.ops`) are point-in-time: rolling windows only look back, and
cross-sectional ones only see the same session. `Ctx` caches shared inputs (log returns and
their overnight / intraday / VWAP parts, market and industry returns, beta, volatility).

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
as `<alpha>.<variant>`: `plain` (industry or market only), `barra` (every style above except
total volatility), or a list such as `beta,size,divyld`. An alpha can also set its own, e.g.
`neutral="industry+style:barra"`. The `fund` set is the four fundamental styles. Eight alphas that turned out to be near-copies of momentum
stay in the library but are left out of combinations (`REDUNDANT_OF` in
`veyra/research/alphas/base.py`).

## Fundamentals from SEC EDGAR

```sh
uv run veyra sec all     # map securities to CIKs, download company facts, build fundamentals
uv run veyra sec facts   # CIK map + download only (skips files already on disk)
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

- Universe: point-in-time **top 1000 US common stocks** (no ADRs, funds, REITs or
  partnerships) by trailing dollar volume, recalculated monthly, with a buffer band (keep
  while ranked within 1200).
- Prices from grouped daily via the REST API (not flat files).
- Total-return series built from splits plus dividends.

## Roadmap

1. **Raw layer**: download and run quality checks. (done)
2. **Security master + clean prices**: permanent security IDs, adjustment factors, total returns. (done)
3. **Point-in-time universe**: monthly top-1000 membership table. (done)
4. **Research**: returns matrix, industry groups, PCA residual and pairs signals, vectorized
   backtester with costs. (framework done; the textbook signals do not survive 5 bps costs)
5. **Research platform and alpha library**: evaluation harness, risk and cost models, optimizer,
   feature store, then the idea catalogue in waves. See
   [docs/research_ideas.md](docs/research_ideas.md).
6. Event-driven backtest, then paper trading.

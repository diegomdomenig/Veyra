# Data card: macro, rates and ETFs

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/macro/` — `series.py`, `fred.py`, `known.py`, `asof.py`, `calendar.py`, `cboe.py`, `surveys.py`, `margin.py` — plus `src/veyra/research/alphas/dx/fl_flow.py`, `fl_calendar.py` and `src/veyra/research/exec1530.py`) and the clean tables on 2026-12-16.*

## General rules

- **The decision is at 15:30 ET.** A value is *known* on the first NYSE session at whose 15:30 it had been published (`veyra.macro.known`):
  - **Releases published before 15:30** (CPI 08:30, payrolls 08:30, industrial production 09:15, UMich 10:00, Freddie Mac mortgage rates 12:00, FOMC statement 14:00): known on the publication day if it is a session, else the next session.
  - **Releases at or after 15:30, or at an unknown time** (Fed H.4.1 at 16:30, H.8 at 16:15, the weekly FX release H.10 at 16:15, St. Louis stress index, EIA gasoline 17:00): known the first session *after* the publication day.
  - **Daily market observations** (`kind = "close"`: Treasury yields, VIX, oil, credit yields, FX rates): a value for day *d* is never known before the session after *d*.
  - Every value is also floored at the first session after its observation date.
- **Same-day ETF closes are not known at 15:30.** A score for day *t* may use ETF bars up to *t*−1. See section 6 for the 15:30 ETF price.
- **Vintages: yes.** FRED values are revised, and we hold every **ALFRED vintage**: the first release and each revision, with the dates each value was the published one. Use `veyra.macro.asof.asof(series_id, dates)`; it returns, for each decision date, the latest observation in the vintage known that day, so a later revision never leaks back.
- **Backfill.** When ALFRED started tracking a series, it loaded the history with that first vintage. Those observations carry `backfill = True`: their `known` is the first vintage date (strict, no look-ahead), `known_est` is the observation date plus the series' usual publication lag, and their **values are revised ones**. `asof` uses `known_est` for `close` series (market closes are not revised) and strict `known` for releases, unless told otherwise.
- **Research window.** 2012-2023. Earlier data may be used for lookbacks and beta estimation. Nothing from 2024 on may be used.

## 1. FRED / ALFRED series with vintages

**Tables:**
- `clean/macro/vintages.parquet`: about 7.1M rows. One row per series × observation × real-time period.
- `clean/macro/series.parquet`: one row of metadata per series (187).

**Fields of `vintages`:**
- `series_id`, `date` (start of the observation period, FRED's convention), `value`
- `realtime_start`, `realtime_end`: when FRED published and replaced this value
- `known`, `known_end`: the first session whose 15:30 decision may use the row, and the session from which the next vintage replaced it (null while current)
- `backfill`, `known_est`: see the general rules

**Fields of `series`:** `theme`, `kind` (release or close), `frequency`, `units`, `seasonal_adjustment`, `release_name`, `release_et` (usual release time), `known_rule` (in words), `first_vintage`, `n_vintages`, `median_lag_days`, `n_backfill_obs`, `note`.

**What the 187 series cover** (curated list in `series.py`):

| Theme | Kind | Count | Examples |
|---|---|---|---|
| Rates | close | 32 | Treasury yields 1m-30y (`DGS*`), TIPS real yields (`DFII*`), bills, `T10Y2Y`, `T10Y3M`, fed funds and target range, SOFR (2018 on), prime, commercial paper |
| Rates | release | 5 | 30y and 15y mortgage rates (weekly), monthly averages |
| Inflation | release | 18 | CPI headline, core, energy, food, shelter, services; median and sticky CPI; PCE and core PCE; PPI; import prices; hourly earnings; ECI |
| Inflation expectations | close / release | 3 / 6 | breakevens `T5YIE`, `T10YIE`, 5y5y forward; UMich 1y; Cleveland Fed model (vintages only from 2021-10) |
| Activity | release | 37 | GDP, industrial production, capacity use, retail sales, durable and capital-goods orders, housing starts, permits, home sales, vehicle sales, UMich sentiment, CFNAI, WEI (2020 on), GDPNow, Sahm rule, recession probabilities, M2 |
| Labour | release | 15 | payrolls, unemployment (U3, U6), participation, weekly claims, JOLTS, ADP |
| Surveys | release | 12 | Philadelphia Fed, Empire State, Dallas Fed manufacturing: activity, new orders, future activity, prices paid |
| Credit | close / release | 8 / 5 | Moody's Baa and Aaa yields, `BAA10Y`, `AAA10Y`; loan-officer survey; C&I loans |
| Financial conditions | release | 12 | Chicago Fed NFCI and sub-indexes (weekly), St. Louis and Kansas City stress, Fed balance sheet, reserves, Treasury cash, reverse repo, daily economic policy uncertainty (`USEPUINDXD`) |
| Volatility | close | 7 | VIX, 3m VIX, Nasdaq-100 and Russell 2000 vol, oil, gold and euro vol |
| Commodities | close / release | 5 / 6 | WTI, Brent, Henry Hub gas, jet fuel, gasoline; IMF copper, wheat, all commodities |
| FX | close / release | 14 / 2 | broad, advanced and emerging dollar indexes; euro, yen, pound, CAD, CHF, CNY, MXN, KRW, BRL, AUD; BIS effective rates |

**Revisions.** Release series are revised, some heavily: NFCI-family values pass through about 300 vintages per observation, financial stress and recession-probability series 80-200, industrial production about 14. 24 of the 186 series in use show no revision in 2012-2023.

**Vintage coverage.** 124 series have vintages from before 2012. For the rest, values before the first vintage are backfilled. Ones that matter:

| Series | First vintage | Meaning for 2012-2023 |
|---|---|---|
| ICE BofA corporate spreads (HY, IG, BBB, CCC OAS) | 2023-12 | **Unusable**: FRED keeps only about three years. Use `DBAA`, `BAA10Y` or credit ETFs. |
| `DTWEXBGS` and the other broad dollar indexes | 2019-02 | Backfilled before; closes are not revised, so values are fine with `known_est`. |
| Breakevens, `T10Y2Y`, `T10Y3M`, `BAA10Y` | 2014-01 | Same: backfilled market closes. |
| GDPNow and PCENow (FRED copies) | 2016-05 | The fuller GDPNow history is in `surveys.parquet` (section 4). |
| Philadelphia, Empire, Dallas surveys | 2015-04, 2014-03, 2016-01 | Earlier values are backfilled and revised. |
| Cleveland Fed expected inflation `EXPINF*` | 2021-10 | Mostly backfilled in the window. |
| WEI, Sahm rule | 2020-04, 2019-09 | Mostly backfilled. |
| `USREC` (NBER recession dummy) | | Dated long after the fact. Use only as known. |

**Other notes:**
- `TEDRATE` stops in 2022-01; `USSLIND` stops in 2020-02; the OECD leading indicator copy stops in 2024-01.
- **H.10 FX is weekly.** The daily FX and dollar-index values are published on Mondays at 16:15 for the previous week, so they are known on Tuesday and can be up to about a week stale. For daily currency moves, use currency ETFs (section 6).
- `DFF` (effective fed funds) is published the next morning.

## 2. Release calendar and FOMC

**`clean/macro/releases.parquet`** (about 60k rows): one row per release publication. Fields: `release_id`, `release` (name), `date`, `time_et`, `source` (FRED or federalreserve.gov), `known`.

Approximate counts in 2012-2023:

| Release | Time ET | Rows |
|---|---|---|
| Employment Situation | 08:30 | 147 |
| Consumer Price Index | 08:30 | 154 |
| Producer Price Index | 08:30 | 152 |
| GDP (several estimates per quarter) | 08:30 | 168 |
| Retail sales, personal income, import prices, CFNAI, JOLTS, durable goods, housing | 08:30-10:00 | about 12 a year each |
| Weekly claims, mortgage rates, NFCI, H.4.1 | weekly | about 630 each |
| FOMC statement (meeting) | 14:00 (14:15 or 12:30 in 2012) | 97 |
| FOMC minutes | 14:00 | 98 |

FRED records every date it published a release, so a monthly release can have an extra row (e.g. 2019 has a CPI row on 2019-02-11 as well as the 2019-02-13 report). For "release day" ideas, check which dates were the headline reports.

**`clean/macro/fomc.parquet`** (315 rows, 1994 to scheduled 2027 meetings): `meeting_start`, `meeting_end`, `type` (meeting, call, notation vote), `statement_date`, `statement_et`, `sep` (Summary of Economic Projections released), `minutes_released`.

**Caveats:**
- **Dates are actual publication dates.** Scheduled releases were public weeks ahead. Unscheduled actions were not, e.g. the 2020-03-03 (10:00) and 2020-03-15 (Sunday, 17:00) statements. The table has no scheduled/unscheduled flag; meetings without a statement have a null `statement_date`.
- The FRED release named "FOMC Press Release" (thousands of rows, daily) is FRED's feed for the target-rate series, not the statements. Use `fomc.parquet` or the "FOMC statement" rows.
- **There are no consensus forecasts.** Nothing here says what the market expected a release to show. A surprise must be built: first print against the previous value or trend, against SPF or GDPNow (section 4), or from the market's reaction (e.g. the move of a rate ETF on the release day, known the next session).

## 3. Cboe volatility indexes and put/call ratios

**`clean/macro/cboe.parquet`** (about 65k rows): `index`, `date`, `open`, `high`, `low`, `close`, `known`.

| Index | From |
|---|---|
| VIX, SKEW | 1990 |
| VVIX | 2006-03 |
| VIX1Y, VIX6M | 2007-01, 2008-01 |
| VIX3M, VXN (Nasdaq-100), RVX (Russell 2000), VXD (Dow), OVX (oil), GVZ (gold) | 2009-09 |
| VIX9D | 2011-01 |
| VIX1D | 2022-05 (too short) |

**`clean/macro/cboe_putcall.parquet`**: daily equity, index and total put/call volumes and ratios, 2003-10 to **2019-10-04 only**. Cboe stopped the free files; nothing after.

**Timing:** values describe day *d*'s close (VIX settles around 16:15), so they are known the session after *d*.

## 4. Surveys and nowcasts

**`clean/macro/surveys.parquet`** (about 126k rows): `source`, `series`, `period` (survey quarter/month, or the quarter being forecast), `value`, `released`, `time_et`, `release_estimated`, `known`.

| Source | What | Point in time |
|---|---|---|
| SPF (Philadelphia Fed Survey of Professional Forecasters) | median forecasts of 371 variable × horizon series, quarterly | Never revised after publication; release dates known (10:00) |
| GDPNow (Atlanta Fed) | every nowcast of 37 series (GDP and its components), with forecast date | Public from 2014-07-31; earlier "deep archive" rows were produced later and are not usable before then. Known the session after the forecast date. |
| SCE (NY Fed Survey of Consumer Expectations) | 70 monthly household expectation series | Release dates estimated (15th of the next month); history revised by the NY Fed (current vintage); nothing usable before the 2014 public launch |

## 5. FINRA margin statistics

**`clean/macro/finra_margin.parquet`**: monthly customer margin debt and free credit balances (cash and margin accounts), 1997 on (free credit in margin accounts from 2010). Same layout as `vintages`, so `asof(..., vintages=margin.load())` works.

**Timing:** release days are not archived; a month is known on the first session after the 21st of the following month (estimated). **Only one vintage** (downloaded 2026-12): values include later revisions.

## 6. ETFs from the daily bars

ETFs are in the same daily bars as stocks (`clean/bars/<year>/*.parquet`, see the price card). Fields, total returns and timing are the same. The security master types them `ETF` (about 7,700 securities), but commodity and currency trusts are `ETV` (GLD, USO, UUP, FXE) and some notes are `ETN` (the original VXX).

**Commonly used ETFs and their first bar** (2004-01 unless shown). All cover 2012-2023 except where noted.

| Group | ETFs |
|---|---|
| Market and size | SPY, QQQ, IWM, MDY, IJR |
| Sector SPDRs | XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY; XLRE from 2015-10; XLC from 2018-06 |
| Industries | SMH, IBB, OIH; KBE, KRE, XHB, ITB, XRT, XBI, XOP (2005-11 to 2006-06); GDX (2006-05) |
| Style | IWF, IWD; SPLV (2011-05), USMV (2011-10), MTUM and VLUE (2013-04), QUAL (2013-07) |
| Rates | SHY, IEF, TLT, TIP, AGG; MBB, BND (2007) |
| Credit | LQD; HYG (2007-04); JNK, EMB (2007-12) |
| Dollar and currencies | UUP (2007-02), FXE (2005-12), FXY (2007-02) |
| Commodities | GLD (2004-11), SLV, USO, DBC (2006), UNG (2007-04) |
| Countries and regions | EEM, EFA, EWJ, EWZ, EWG; FXI (2004-10) |
| Volatility | VXX (two securities, see below), VIXY (2011-01) |

**How the old library used them** (`fl_flow.etf_returns`): five macro factors from daily ETF total returns — TLT for rates, USO for oil, HYG minus IEF for credit, UUP for the dollar, GLD for gold — and each stock's rolling beta on them. Sector ETFs were mapped to stocks by return correlation (`_px_bars.py`), not by holdings.

**Caveats:**
- **Select ETFs by `security_id`, not ticker.** Tickers change and are reused:
  - QQQ traded as QQQQ until 2011, so a ticker filter loses years;
  - the tickers GDX and HYG belonged to other securities in 2004;
  - VXX is two securities: the original ETN ended 2019-01-29; the current one started as VXXB in 2018.
- **Timing.** An ETF's close on day *t* is not known at 15:30 on *t*. Old alphas that used it are now lagged a session in the 15:30 test (`exec1530.LAG_FROM_CLOSE`).
- **15:30 ETF prices.** The intraday trade summaries (`last_1530`, see the intraday card) have 15:30 prices for some major ETFs: SPY, TLT, HYG, GLD, USO and XLE were checked. Not every ETF is there; UUP and EWJ are not. A thesis that needs the day's ETF move before the close must use this and say so.
- **No ETF holdings, flows or share counts on this card.** Stock-to-ETF links must come from return regressions, SIC codes or another card. N-PORT fund holdings (2019 on) are on the institutional-holdings card.

## 7. Also available to this cluster

From the price card:
- daily stock returns, prices and dollar volume;
- 2-digit SIC industry;
- market and sector returns;
- point-in-time market cap, for size scaling.

These are the other side of every macro beta. A signal that is mainly a stock's own price pattern belongs in the price cluster. Firm characteristics that set a macro exposure (leverage, floating-rate debt, foreign sales, inventories) come from fundamentals and go under cross-source ideas.

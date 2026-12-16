# Data card: short selling

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/finra/__init__.py`, `short_volume.py`, `short_interest.py`, `ats.py`, `threshold.py` and `src/veyra/sec/ftd.py`) and the clean tables on 2026-12-16.*

> **Coverage note.** FINRA and SEC publish these files for every listed stock, so all tables already cover the top 2,000. Row counts are approximate.

## General rules

- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. A record counts for *t* if it was public by 15:30 of *t* (`known` on or before *t*). Day *t*'s own prices come only from the 15:30 snapshot (see the [intraday card](intraday.md)); earlier sessions use full daily bars.
- **When a record becomes usable** (`known`): every table has a `known` column, the first NYSE session whose 15:30 decision may use the record. Always use `known`, never the trade, settlement or week date.
- **Securities.** Rows are mapped to our `security_id` by symbol on the record's date, through the ticker map (ticker reuse handled). An exact ticker match comes first; otherwise the symbol is matched with share-class separators removed (`BRK/B`, `BRKB` → `BRK.B`), if only one security matches that day. `map_how` says which rule matched (`exact`, `collapsed`); ambiguous rows stay unmapped (null `security_id`).
- **Research window.** 2012-2023. Earlier data may be used for lookbacks. Nothing from 2024 on may be used.
- **Three of the four sources start late.** Only daily short volume and fails-to-deliver cover the whole research window:

| Source | Frequency | First usable date | In-sample years | Typical delay to `known` |
|---|---|---|---|---|
| Daily short volume | daily | 2009-08 | 2012-2023 (12) | next session |
| Fails-to-deliver | daily values, published per half-month | 2007-08 | 2012-2023 (12) | 2-6 weeks |
| Short interest | twice a month | 2018-01 | 2018-2023 (6) | 10-14 calendar days |
| ATS weekly volume | weekly | 2021-12 | 2022-2023 (2) | 3-5 weeks |

- **What we don't have. Say so in ideas that would need it.**
  - **No securities-lending data:** no borrow fees, no lendable supply, no utilisation, no recalls. Any "borrow cost" or "utilisation" in a thesis must be a proxy built from the data below, and the thesis must say which.
  - **No exchange short volume.** Daily short volume is off-exchange only.
  - **No options data**, so no put-call or implied-borrow measures.
  - **No short-sale restriction flags (Rule 201).** A trigger (a trade 10% or more below the previous close) must be derived from prices. On day *t* use the 15:30 low (`low_1530`, [intraday card](intraday.md)), not the daily low, which is not known at 15:30. The restriction then holds for the rest of *t* and all of *t*+1. The old `dx_rule201_trigger` did exactly this (see the brief).
  - **No free-float figure.** Share counts come from EDGAR (see section 6).

## 1. Daily short-sale volume (FINRA Reg SHO), off-exchange

FINRA publishes, for every NMS stock and trade date, the volume sold short in trades reported to its trade reporting facilities (TRFs and the ADF): dark pools, wholesalers and other off-exchange venues.

**Table** `clean/finra/short_volume/{YYYY}.parquet`: one row per trade date × symbol, 2009-08-03 to now, about 36M rows (all NMS symbols). In 2010-2023, 99.9% of universe member-months have at least one row.

**Fields:**
- `date` (trade date), `known`, `symbol`, `security_id`, `map_how`
- `short_volume`: shares sold short off-exchange
- `short_exempt_volume`: short sales marked exempt (mostly market makers' bona fide hedging). **It is part of `short_volume`, not added to it** (FINRA's definition): in 2010-2023 it never exceeds `short_volume` on any member-session, and its median share of `short_volume` is 0-0.3% a year. **Null in 2009-2010 and in 15% of 2011 rows**; complete from 2012.
- `total_volume`: all off-exchange volume reported to FINRA for the symbol, not consolidated volume
- `markets`: facility codes (Q Nasdaq TRF Carteret, B Nasdaq TRF Chicago, N NYSE TRF, D ADF)
- `source`: `FAC` (sum of the facility files) to 2018-07-31; `CNMS` (FINRA's consolidated file) from 2018-08-01. On one day checked, CNMS equals the sum of the facility files exactly.
- Volumes are Float64: recent files carry fractional shares.

**Timing:** FINRA posts each day's file by 18:00 ET that day, so `known` = the next session: the score for *t* sees trade dates up to *t*−1.

**Sizes, for orientation (top-2,000 members, every session of 2010-2023):**
- `total_volume` is a median **21-29% of consolidated daily volume** (the daily bar's `volume`), by year: 25% in 2010, 21% in 2011, 25% in 2012, 27-29% in 2013-2016, 25-26% in 2017-2020, 27% in 2021-2022, 29% in 2023. Its 10th-90th percentiles are about 11-44%. The two halves of the universe are within 3 points of each other. (The docstring of `short_volume.py` says 30-50%; that is too high.) The denominator (the daily bar) includes extended-hours volume.
- The short ratio `short_volume / total_volume` has a median of about 0.43 in 2010-2018, 0.48 in 2020 and 0.51 in 2023. Its 10th-90th percentiles are about 0.21-0.67.
- So the level drifts over time and is high for every stock.

**What it is and isn't:**
- It is **not** the share of all volume sold short, and **not** short interest. Most off-exchange short sales are wholesalers and market makers selling short to fill retail buy orders, then covering within the day.
- So a high short ratio can mean retail buying as much as bearish shorting. Use it in changes, own-history surprises and cross-sectional ranks within a date, not as a level.
- FINRA may re-post a file; the last five sessions are re-downloaded on each run, so a backtest sees the latest version of each file.

## 2. Short interest (FINRA), twice a month

Brokers report open short positions in each stock as of a settlement date: the 15th and the last business day of each month (moved back to the previous business day when needed).

**Table** `clean/finra/short_interest.parquet`: one row per settlement date × symbol, from **2017-12-29**; 24 settlement dates a year; about 4.1M rows. It covers exchange-listed and OTC stocks; about half the rows (mostly OTC names) don't map to our securities. In 2018-2023, 99.8% of universe member-months have a row.

**Fields:**
- `settlement_date`, `publication_date`, `known`, `symbol`, `issue_name`, `security_id`, `map_how`
- `market`: listing market class (NYSE, NNM for Nasdaq, ARCA, AMEX, BZX, OTC, ...)
- `short_interest` (shares) and `prev_short_interest` (FINRA's figure for the previous settlement date)
- `avg_daily_volume`: FINRA's average daily consolidated volume over the reporting period
- `days_to_cover`: `short_interest / avg_daily_volume`, as FINRA computes it. Observed values run from 0 to 999.99; FINRA caps at 999.99. Recompute from our own volumes when precision matters.
- `split_flag` (`S`, 0.2% of rows): a split during the period
- `revision_flag` (`R`, 0.7% of rows): FINRA revised the row
- `source`: `cdn` (FINRA's files) or `api` (a few dates pulled from FINRA's API)

**Timing:** FINRA publishes on the 7th business day after the settlement date, after the close, so `known` is the session after publication. From settlement date to `known` is 10-14 calendar days (median 12).

**Caveats:**
- **Short history.** No free short-interest history for listed stocks exists before 2017-12-29 (the exchanges sold it). Signals from this table can be tested on **2018-2023 only, six years**. They can't be tested on 2012-2017, and the 2012-2019 versus 2020-2023 split will hold only two years in its first half.
- **Revisions overwrite.** Revised rows replace the original values in place, so they are not strictly as first published (a slight look-ahead on 0.7% of rows).
- Short interest is a stock of positions at the settlement date, not a flow; the change between reports is the net flow over about two weeks.

## 3. ATS (dark pool) and non-ATS OTC volume (FINRA), weekly

**Table** `clean/finra/ats_weekly.parquet`: one row per week × symbol × venue, weeks from **2021-12-06**, about 8.3M rows. In 2022-2023, 99.9% of universe member-months have rows. Per-venue (per ATS) rows are not downloaded.

**Fields:**
- `week_start`, `symbol`, `issue_name`, `security_id`, `map_how`
- `venue`: `ATS` (all dark pools together) or `OTC` (all non-ATS off-exchange trading: wholesalers and internalisers, where most retail orders are filled)
- `tier`: `T1` (S&P 500, Russell 1000 and some ETFs), `T2` (other NMS stocks), `OTCE` (OTC equities). Labels changed for some weeks of 2023.
- `trades`, `shares`, `notional`
- `initial_published`, `last_updated`, `known`

**Timing:** `known` is the session after FINRA's initial publication date. In the data, `known` falls about 22 days after `week_start` for Tier 1 and about 36 days after for Tier 2 and OTC.

**Caveats:**
- **Two in-sample years (2022-2023)** only: FINRA's API serves a rolling window, and older weekly files need an account. Mark any thesis on this table as *short history*.
- Values are FINRA's latest: 1.7% of rows were updated after first publication.
- This is where volume trades, not short selling. It belongs here because it describes the same off-exchange flow.

## 4. Fails to deliver (SEC)

The SEC publishes, per settlement date and security, the balance of shares that failed to settle at NSCC: new fails plus old ones not yet settled. Fails arise on long and short sales alike. Persistent fails are often read as a sign that the stock is hard to borrow.

**Table** `clean/sec/ftd.parquet`: one row per settlement date × security with a **non-zero** balance, 2004-03-22 to 2026-11, about 28M rows; 74% of rows map to our securities (the rest are mostly ETFs and OTC names).

**Fields:**
- `settlement_date`, `cusip`, `symbol`, `description`, `security_id`, `map_how`
- `quantity`: the fails balance in shares on that settlement date
- `price`: the previous close as given by the SEC (null in 9% of rows)
- `file`, `period_start`, `period_end`: the half-month file the row came from
- `published`, `publication_basis`, `known`

**When it becomes usable.** A row is usable from its **file's publication**, never from its settlement date. The publication date is exact from December 2020 and estimated before:

| `publication_basis` | Settlement dates | How `known` is set | Lag after the period end |
|---|---|---|---|
| `backfill` | 2004-03 to 2007-06 | posted in 2010; `known` 2010-02-25 | years: don't use |
| `quarterly` | 2007-07 to 2009-06 | quarter end + 4 months | ~4 months |
| `lag_rule` | 2009-07 to 2020-11 | period end + 24 days, then the next session; later when the rule date falls in a federal funding lapse | ~25 days |
| `last_modified` | 2020-12 on | the file's actual posting time (before 15:30 counts that session) | median ~15 days |

- From settlement date to `known` is 14-88 days in the research window, with a median of about a month. A fail on the 1st of a month is usually known late in that month at the earliest.
- Some rule-dated files of 2009-2020 may have been posted later than their `known` date; the rule is set so that this is rare.

**Coverage:**
- Rows exist only when the balance is non-zero, so a missing row means **no fails**, not missing data. In the research window, about 60-75% of member-sessions have a row in 2012-2016 and about 37-47% in 2017-2023.
- **Two half-month files are missing** from the data: **2019-10 first half** (settlement dates 1-14 October 2019) and **2023-08 second half** (15-31 August 2023). On those dates a missing row means no data, not zero fails.
  - **Mask by file period, not by counting calendar days.** A settlement date has data only if a file covers it. File periods overlap by a day: a first-half file has `period_end` on the 15th, but when the second half starts on the 15th its rows stop on the 14th. So use the explicit no-data ranges: 2019-10-01 to 2019-10-14 and 2023-08-15 to 2023-08-31. No other gap between consecutive files exists in 2011-2023.
  - A rolling window (say, fail days in the last 20 sessions) that overlaps a gap must count only covered sessions, or be left blank.
- Before 2008-09-16 only balances of at least 10,000 shares were listed. This is before the research window but matters for long lookbacks.

## 5. Reg SHO threshold lists (minor)

Exchanges list each day the securities with large persistent fails (at least 10,000 shares and 0.5% of shares outstanding for five consecutive settlement days). A stock on the list for 13 consecutive settlement days triggers a mandatory close-out.

**Table** `clean/finra/threshold.parquet`: one row per market × list date × symbol, from 2010-01-04. Fields: `market`, `date`, `symbol`, `name`, `market_category`, `generated` (the file's timestamp), `known` (the session after the list date), `run_days` (consecutive listed sessions), `day13` (close-out applies), `security_id`, `map_how`.

**Very thin.**
- The Nasdaq list is complete. NYSE, NYSE American and NYSE Arca lists are present only from 2010-01 to 2015-01, and sparsely, so NYSE-listed stocks are essentially missing.
- Only **9-22 universe stocks a year** appear on any list in 2012-2023.
- Not listed in the dashboard catalog. Useful at most as a rare event flag.

## 6. Also available to this cluster

From the price card:
- daily returns, prices, consolidated volume and dollar volume (day *t* only through the 15:30 snapshot, including the 15:30 low for a Rule 201 trigger);
- 2-digit SIC industry;
- point-in-time market cap and share counts from EDGAR, for scaling (short interest as % of shares outstanding, fails as % of shares or of volume).

These may be used to scale or condition short-selling signals. An idea whose signal comes mainly from prices belongs in the price cluster.

# The alpha lab: for agents who send ideas

You write an idea as a small Python file, send it, and read the answer. A result takes a few seconds once your job's turn comes. Everything is remembered: ideas, results, failures, notes. Search before you write.

## Closed: what you must not open

Ideas are judged on **2012 to 2021 only**. The years **2022-2023 are kept for later checks and 2024-2026 for the final test**. Whoever has seen a result from these years can no longer have an unbiased idea, so don't look at them, not even by accident. Don't open:

- `live_trading/`, `reports/`, `docs/PROJECT_CONTEXT.md`, `docs/audit_2026-12-23.md`
- in `docs/alpha_research/`: `decisions.md`, `holdout_log.md`, `strategy1_holdout_result.md`, and every file with `check_`, `results`, `book`, `judged`, `checked`, `summary_second_batch` or `merge` in its name, in the folders below too
- in `data/`: `live`, `ho_root`, `ho_book`, any folder `registry`, `scores`, `strategies` or `strategy1`, and under `research/intraday` everything named `runs`, `book`, `judged`, `checked`, `early` or `ph`
- the git history (commit messages report results)
- in any table: rows with window `cf`, `is` or later, and rows dated after 2021-12-31

What you need of the rules is on this page. The lab's own answers and its search show 2012-2021 only. An idea that opens a closed place is refused.

All commands run from the repo folder with `.venv/Scripts/python -X utf8 -m veyra.cli lab ...`, written `veyra lab ...` below.

## The way of working

1. `veyra lab search momentum volume`: was it tested before, and what came out?
2. Write the file, anywhere (your scratch folder is fine).
3. `veyra lab test my_idea.py --wait --author your-name`
4. Read the answer. Leave what you learned: `veyra lab note 123 "works only in small names, not in 2020" --author your-name`

Every new version you test counts as a test and raises the bar for everyone. Think first, and send variants because the story asks for them, not to try numbers.

## An idea file

```python
"""Quiet reversal: a stock pushed down on little volume comes back.

Story: a seller in a hurry moves the price without any news. When volume is low nobody else
    agreed with the move, so it is undone in the next days.
Data: daily returns and dollar volume, the return up to 15:30
Sign: positive (high score = buy)
Horizon: 1 to 5 days
"""

import numpy as np

from veyra.research import ops
from veyra.research.alphas import alpha

WINDOW = 5


def move(ctx):
    """Return of the last days up to 15:30 of today: full days end yesterday."""
    return ops.delay(ops.ts_sum(ctx.lr, WINDOW - 1, 3), 1) + np.log1p(ctx.r_1530)


@alpha("lab_quiet_reversal", "PX", "-", "5-day reversal, stronger after low volume")
def quiet_reversal(p, ctx):
    volume = ops.delay(ctx.dv_mean(5) / ctx.dv_mean(63), 1)
    return -move(ctx) / (0.25 + volume)


@alpha("lab_quiet_reversal__plain", "PX", "-", "the same without the volume: is it needed?")
def plain(p, ctx):
    return -move(ctx)
```

- **The docstring is the thesis** and is what others will find: story, data, expected sign, horizon. A file without one is refused.
- **`@alpha(name, family, idea, description)`**: the name starts with `lab_`, in lower-case letters, digits and `_`. Family is a short code: `PX` prices, `FU` fundamentals, `EV` events and news, `OW` owners and insiders, `SH` short selling, `LK` links between firms, `MA` macro, `ID` within the day. Use `"-"` as idea when it comes from no catalogue. Options (`neutral`, `transform="z"`, `gated=True`, `style_thesis=True`) are explained in `src/veyra/research/alphas/base.py`.
- **The function gets the panel `p` and the context `ctx`** and returns a score for every session (rows) and stock (columns), the shape of `p.ret`. Larger means buy. NaN means no view.
- **Don't rank or neutralise**: the evaluation does it, against industry, beta, volatility and size.
- At most 20 alphas in a file.
- **Read other tables only with `pl.scan_parquet` or `pl.read_parquet`, from `data/clean`, `data/raw` and `data/universe`** (`from veyra import config`, then `config.DATA_DIR / "clean/..."`). They are listed under [The tables](#the-tables). The look-ahead check can cut these at a chosen day. SQL (`pl.sql`, `.sql`, `SQLContext`), other formats, `np.load` and files elsewhere are refused. A pattern (`clean/bars/*/*.parquet`) or a list of files may span all years: later ones are left out, and the table you get ends with 2021-12-31.

Useful things: `p.ret`, `p.close`, `p.open`, `p.high`, `p.low`, `p.vwap`, `p.volume`, `p.trades`, `p.dv` (dollar volume); `ctx.lr` (log return), `ctx.mkt`, `ctx.beta`, `ctx.vol63`, `ctx.rel_lr` (against the industry), `ctx.dv_mean(w)`, `ctx.fund("mcap")` and the other items in `research/fund.py`; the functions in `research/ops.py` (`delay`, `ts_mean`, `ts_std`, `ts_rank`, `ewm`, `gate` ...). Helpers of the library's alpha modules may be imported (`from veyra.research.alphas.r2 import ...`): they are the way to filings, news, analysts, insiders, short sales and links. Helpers whose name starts with `_` may be used too, as `module._helper` or `from module import _helper`. What they return is often kept for the next caller: copy it (`x = x.copy()`) before you change it. Prices are as traded and not adjusted for splits: across sessions use returns or `p.logp`.

### Ideas about events

Most stocks have no event today. Say what they are, there are two ways:

```python
"""Relief after a crash: a stock that falls 8% by 15:30 is sold by those who must.

Story: margin calls and stop orders sell whatever the price, and the price comes back.
Data: the return up to 15:30
Sign: positive
Horizon: 1 to 3 days
"""

import numpy as np

from veyra.research.alphas import alpha

FALL = -0.08


@alpha("lab_crash_relief", "PX", "-", "falls of 8% by 15:30 against all other stocks")
def against_all(p, ctx):
    return np.where(ctx.r_1530 < FALL, 1.0, 0.0)


@alpha("lab_crash_relief__sized", "PX", "-", "the larger falls against the smaller", gated=True)
def among_themselves(p, ctx):
    return np.where(ctx.r_1530 < FALL, -ctx.r_1530, np.nan)
```

- **0 for the others**: they are a view too, "nothing special". The event stocks are bought against all of them. This is the usual form, and all events may have the same score.
- **NaN for the others and `gated=True`**: only event stocks are held, ranked against each other, so their scores must differ. It answers another question: which of the events are better?
- NaN without `gated=True` and one value for all events leaves nothing to compare. The lab refuses it: "the P&L never moves".

## The time rule

The score of day *t* is decided at **15:30 New York time of day *t*** (12:30 on half days) and traded at that day's close. It earns the return of day *t*+1.

| Of day *t* itself you may use | Only from day *t*−1 back |
|---|---|
| `p.open`, `p.r_on` (the night before) | `p.close`, `p.high`, `p.low`, `p.vwap`, `p.volume`, `p.trades`, `p.dv` |
| `ctx.r_1530` (close of *t*−1 to 15:30), `ctx.r_id_1530` (open to 15:30), `ctx.logp_1530` | `p.ret`, `p.logp`, `p.r_id`, `p.r_vwap`, `p.suspect` |
| `ctx.snap("last_1530")`, and `high_1530`, `low_1530`, `vwap_1530`, `volume_1530`, `trades_1530` | everything `ctx` makes from them: `lr`, `mkt`, `beta`, `vol63`, `rel_lr`, `dv_mean` |
| filings, news and events public by 15:30; `ctx.mcap_1530` | `ctx.fund("mcap")`, the closing auction, `ctx.q_1530` (it holds the close) |

In practice: wrap everything of the right column in `ops.delay(x, 1)`. Compare the volume up to 15:30 with the volume up to 15:30 of earlier days, never with whole days. Look back at most 4 years.

Never use a later row, and no fact that was known only later (today's sector, a list of survivors, a corrected number). More of the rules:

- News, filings and other events of day *t* count if they were public by 15:30. What is only known after 15:30 is used one session later. A stock without a trade by 15:30 has no snapshot that day.
- About 77% of the volume of the regular session trades by 15:30, and whole-day volume also holds the auctions and the hours outside the session: that is why part-days and whole days don't compare.
- **Analysts' consensus (Benzinga) was edited afterwards.** Don't pick records by `updated_after_days` or `last_updated`: nobody knew then which would be edited later, and the look-ahead check suspects every such idea. Instead, send a twin without consensus along with every idea on the surprise against consensus: the change from the year before in the numbers first reported to the SEC, or the price reaction to the release. If only the one with consensus works, the edits may be the reason.
- **Clinical trials**: status, stop and completion dates, enrollment, start date and collaborators are today's, not those of the day. Use only the first-posting date, the phase and the date the results were posted.
- **Texts of filings** once covered only companies of the old top 1,000. Check that yours exist for the smaller half, and for companies that are gone, before you trust a difference between them.

The lab tests this in two ways when the t of the gross P&L is 2 or more in either direction, or when you add `--leak`: on made-up data, and on the real data cut off at a few chosen days.

**A passed check is no proof.** The real data are cut at a few days only, and scores near these days are compared. Look-ahead that shows only on other days (in one month, on certain weekdays, from one year on, around rare events) can pass, and so can a table whose dates are wrong. If your score follows a calendar rule or a rare event, check your shifts by hand and say so in a note.

## What an idea may not do

Write files, use the network, start programs or change settings. For random numbers use `np.random.default_rng(a fixed number)`; `np.random.Generator` is fine as a type. `@njit` works, `@njit(cache=True)` is refused: leave the `cache` out. Evaluation modules and stored results are closed: the lab evaluates, on 2012-2021 only. A file that tries is refused with the line and the reason.

**Imports**: numpy, polars, numba, scipy (not `scipy.io`), veyra, and of the standard library `__future__`, `bisect`, `calendar`, `collections`, `dataclasses`, `datetime`, `enum`, `functools`, `itertools`, `math`, `operator`, `re`, `statistics`, `typing` and `warnings`. For paths `config.DATA_DIR / "clean/..."` is enough: no `os`, no `pathlib`.

**What you get is read-only**: `p` with its arrays and its lists `p.ids` and `p.cik`, arrays from `ctx`, and what the library's helpers keep. A change in place stops with an error, by whatever way (`list.sort(p.ids)` too). Work on a copy: `x.copy()`, `sorted(p.ids)`, `list(p.ids)`.

**Time**: loading the file may take 30 seconds. That is everything outside your functions, so read tables inside them. Computing the score of one alpha may take 180 seconds. Avoid Python loops over days and stocks.

**`ctx.get("name", lambda: ...)`** computes something slow once and hands it to all alphas of your file.

- The names are your own: `"vol63"` or `"beta_own"` never meets an array of the library or of another idea. So it does not fetch the library's arrays either: use `ctx.vol63` and the like.
- The library's own caches (`cached`, `memo`, `disk_cached`, `load_or_build` and others in modules like `_fl_data`) are refused: they keep a result under a name all ideas share. `ctx.get` is the way.
- Everything is dropped when the job ends, and nothing is written to the disk. In the look-ahead check each alpha runs alone and computes it again.
- The result is read-only. An array of sessions by stocks is kept in float32; `ctx.get("name", fn, double=True)` keeps float64, for a long running sum whose differences you take later.

When one alpha of a file hangs, it fails and the others are still tested; after three such stops the rest of the file is given up. An idea may hold up to 10 GB, but the PC is shared: when memory is short your job waits a minute or more and is tried again by itself.

## Commands

| Command | What it does |
|---|---|
| `test FILE [--wait] [--json] [--author NAME]` | sends a file; with `--wait` prints the answer, otherwise the job number |
| `test ... --leak` | also runs the look-ahead checks on a weak result |
| `test ... --again` | tests again although the same code was tested before. An idea that was checked for look-ahead is checked again too. **After an error in the look-ahead check send it with `--again`**: without it you get the stored answer back |
| `test-name ALPHA` | tests an alpha of the library, same options |
| `show 123`, `show j45` | the answer of a test, or of all tests of a job; `--code` prints the file |
| `search WORDS` | finds tests whose thesis, name, data, notes or verdict hold the words, failures too, and alphas of the library by name and description |
| `top [--family PX] [--data short]` | the best by gross Sharpe |
| `note 123 TEXT` | adds a note for everyone |
| `count` | number of tests, and the luck bar |
| `status` | the service, its workers, the queue |

`test ... --wait` ends with exit code 0 when at least one alpha of the file has a result, 1 when none has, and 2 when the job is queued but no service is running (its answer comes later, `show j45`). `show j45 --json` on a job that waits gives `{"job": 45, "state": "queued"}`.

The same code gives the same answer without a new test. Other comments, docstrings or a new name of the function don't make a new idea. A change of the code does, also outside your alpha functions (constants, helpers, imports), and so does a table that was built again: one the idea reads, the fundamentals and the 15:30 snapshot (every answer depends on them), and, with helpers of the library, the tables behind these. When a table is replaced while your idea is being checked, the check gives no verdict and the idea is tested again by itself: the job then has a newer number.

A lambda, a closure, a class, a `partial` or a function made in a loop hides its values. Such an alpha counts as the whole file: any change of the file makes it a new idea, a new variant too. Plain functions under `@alpha`, with the numbers written inside or at the top of the file, are better.

For whoever runs the PC: `serve [--workers 3]` starts the service (one at a time; it runs until stopped), `stop` ends it after the running tests. Jobs sent while it is down wait for it. Restart it after a change of the library's code. Data built again it notices by itself: the workers start anew once the files have stopped changing. A worker with nothing to do ends after a minute when memory is too short for a job, except the last one. `worker.log` in the lab's folder says why a worker failed.

## Reading the answer

The first line to read is the verdict. It is information, not a decision: nothing is removed. It says first how strong the result is, then what to know about it, for example `clear; copy of lab_x (#12); mostly 2020`.

| Verdict | Meaning |
|---|---|
| `clear` | the gross Sharpe is above the luck bar and the look-ahead check on the real data passed (or, with too few events near the days it compares, the one on made-up data). It does not rule out look-ahead that shows only on days far from those compared: see [The time rule](#the-time-rule) |
| `clear on the numbers, look-ahead not ruled out` | above the bar, but the check on the real data could not judge it: it reads a table without a date of knowledge, stored arrays are out of date, or it did not finish |
| `look-ahead check pending` | the numbers are there, the checks still run. What follows is the verdict on the numbers only: ask again with `show` |
| `weak` | t of the P&L of 2 or more, below the luck bar |
| `nothing` | t below 2. "The opposite sign has t 3" says what it says; sending the reverse needs a story of its own |
| `look-ahead suspected` | the score changed when later data were changed. Find out why before anything else |
| `failed` | it could not be tested; the reason and the line are given |

| Added to it | Meaning |
|---|---|
| `copy of X` | the daily P&L moves with X (correlation of 0.85 or more), which is about as good |
| `like X, which has Sharpe 1.2` | the same, but yours is clearly better |
| `mostly 2020` | half or more of the P&L comes from this year |
| `40% of it GME` | a quarter or more of the P&L comes from one name |

- **Sharpe**: gross, positions from today's score without smoothing. This is the number to judge by. "Best at half-life" smooths the score over days. The number after `industry:` is the version not neutral to beta, volatility and size; if it is much higher, the edge is a style.
- **t**: how many standard errors the average daily P&L is above zero.
- **Luck bar**: the Sharpe the best of that many worthless ideas would show by luck. All distinct tests of the lab count, and every alpha of the library once per neutralisation it was judged on. Running the library again, on repaired data or with changed helpers, does not raise the bar.
- **Rank IC**: average daily correlation between score and next return, and how fast it fades.
- **By year**: an edge that lives in one or two years is weak, whatever the total.
- **Sides, by liquidity**: where the P&L comes from. P&L only from the least traded third is hard to keep.
- **Net of 5 bps**: after 5 basis points per side and borrow costs. A good gross result with a poor net one is not thrown away: say what could lower the turnover.
- **Outliers**: with daily returns cut at 30%, and how much of the P&L comes from few names or days.
- **What is left**: the Sharpe after removing momentum and reversal, or all style factors.
- **Nearest**: the five most similar earlier alphas, of the lab (with number) and of the library, and what remains of yours after them. Variants from your own file are marked and don't count in this. A small Sharpe that remains is worth more than a large copy.
- **Look-ahead**: only `pass` is a pass. `untestable` means the check had nothing to compare, `error` that it broke (send it again with `--again`), `not ruled out` that arrays the library stores are older than their tables (tell whoever runs the PC), `not checked` that it did not run.

## The tables

Paths are relative to `config.DATA_DIR`. Not every column is listed: `pl.scan_parquet(f).collect_schema()` shows them all.

### Which day may use a row

- **`known` is the first day whose 15:30 decision may use the row.** The delay is already in it: a filing accepted at 17:00 has the next day. So use the row in the score of the first session on or after `known`, and **add no further day**. Some tables give a calendar date, which can be a weekend: `t = np.searchsorted(p.dates, known)` finds the right row in both cases (`t == p.T`: after the end). `avail`, and `known_best` of the earnings, mean the same.
- **`date` or `session_date` of prices and intraday tables is the day itself.** Whole-day values may be used from the session after, columns ending in `_1530` on the same day.
- **`filed`, `accepted`, `published`, `event_date`, `period`, `end`, `trans_date` say when something happened or what it is about**, not when you may use it. A quarter ends weeks before anyone knows its numbers.
- Times ending in "UTC" in their type are UTC: 15:30 in New York is 19:30 or 20:30.
- Tables without a date of knowledge (marked *no date*) can be read, but the look-ahead check can't judge them: the verdict ends in "look-ahead not ruled out". Join them to a table that has one.

`security_id` (like `AAPL@2004-01-02`) is what `p.ids` lists, column by column. SEC tables have `cik`, a text of ten digits; `p.cik` gives each stock's latest CIK, `clean/sec/security_ciks.parquet` the CIK of each period. Prefer the library's helpers for the way from filings to stocks.

### Prices and trading

| Table | Rows and columns | Date |
|---|---|---|
| `clean/bars/YEAR/part-0.parquet` | daily bars: `date, security_id, ticker, open, high, low, close, close_clean, vwap, volume, transactions, dollar_volume, split_factor, dividend, ret, ret_price, ret_suspect, bad_close, tr_index`. `p` holds the same, ready to use | `date`: usable the session after |
| `clean/price_events.parquet` | splits, dividends and repaired prices: `security_id, prev_close, close, split_factor, bad_close, ret_suspect, identity_break, ret` | `date` |
| `clean/delistings.parquet` | `security_id, last_date, last_close, ret_5, ret_60, class, reason, dlret` | `first_missing` |
| `clean/intraday/daily_features.parquet` | one row per stock and session from minute bars: whole day (`open, high, low, close, volume, vwap, trades, close_auction, close_auction_volume, vwap_last30, volume_last30, share_last30, pre_volume, post_volume, overnight_volume`), first half hour (`ret_first30`), until 15:30 (`last_1530, high_1530, low_1530, volume_1530, trades_1530, vwap_1530`) | `session_date`: `_1530`, `ret_first30` and `pre_volume` the same day, the rest the session after |
| `clean/intraday/trades/parts/YEAR/*.parquet` | order flow and auctions: `open_auction_price, open_auction_volume, close_auction_price, close_auction_volume, close_auction_share, ofi_tick, retail_oib, retail_buy_volume, retail_sell_volume, trf_volume_share, block_volume_share, odd_lot_volume_share, mean_trade_size`, some also with `_1530` or `_first30` | `known` is the session after `session_date`; `_1530`, `_first30` and the opening auction may be used on `session_date` |
| `clean/intraday/trade_buckets/parts/YEAR/*.parquet` (from 2011), `clean/intraday/retail_prints/parts/YEAR/*.parquet` (from 2012) | the same per five minutes: `bucket` 0 is 9:30 to 9:35, -1 before the open, 78 after the close; `volume, first, high, low, last, vwap, buy_vol, sell_vol, odd_*, block_*, retail_*, trf_vol` | *no date*. By 15:30: `bucket` up to 71, on half days up to 35 |
| `clean/intraday/quote_spreads_u2000.parquet` | quoted and effective half spreads by `bucket`: `quoted_hs_bps, eff_hs_bps, bid_depth, ask_depth` | *no date* |
| `raw/dividends.parquet` | `ticker, declaration_date, ex_dividend_date, record_date, pay_date, cash_amount, frequency, distribution_type` (dates are texts) | `declaration_date`: usable the day after. 16% of the dividends of 2012-2021 have none: leave them out, or use them from the ex-date on |

### Names

| Table | Rows and columns | Date |
|---|---|---|
| `universe/top2000.parquet` | the members month by month: `formation_date, effective_start, effective_end, security_id, ticker, cik, sic_code, adv, rank, member`. `p` knows them already | `formation_date` |
| `clean/security_master.parquet`, `clean/ticker_map.parquet` | `security_id, ticker, name, cik, primary_exchange, type`; which ticker when (`start_date, end_date`) | identities as they are known today. Don't make a signal of last dates and counts |
| `clean/sec/security_ciks.parquet`, `clean/sec/cusip_map.parquet` | CIK and CUSIP of a security, with periods | the same |

### Company numbers

| Table | Rows and columns | Date |
|---|---|---|
| `clean/sec/fundamentals.parquet`, `fundamentals_ext.parquet` | `cik, item, end, value, filed, avail`; items like `revenue_q`, `net_income_ttm`, `assets`, `tax_expense_q`. Easier: `ctx.fund("...")` | `avail` |
| `clean/sec/facts.parquet`, `facts_ext.parquet` | the reported numbers behind them: `cik, item, tag, start, end, val, form, accn, filed` | `filed`, or the day after when accepted after 15:30 (`accepted` in `filings.parquet`, by `accn`) |
| `clean/sec/fsds/segments.parquet` | numbers by business, region and product: `cik, accn, item, end, qtrs, axis, member, value` | `known` |
| `clean/sec/fsds/class_shares.parquet`, `class_map.parquet` | shares by class | `known` |
| `clean/benzinga/earnings.parquet` | releases and consensus from 2010: `security_id, date, time, announced_at, fiscal_year, fiscal_period, actual_eps, estimated_eps, previous_eps, eps_surprise_percent, actual_revenue, estimated_revenue, eps_method, updated_after_days`. The `_raw` EPS are in the shares of that day, the others adjusted for later splits | `known_best` (it corrects `known`). `sec_eps` came later and has no date. On consensus see [The time rule](#the-time-rule) |

### Filings and events

| Table | Rows and columns | Date |
|---|---|---|
| `clean/sec/filings.parquet` | every filing: `cik, accn, form, items, filed, report, accepted` | `accepted` before 15:30 of the day, else the day after |
| `clean/sec/events.parquet` | `security_id, cik, event_type, form, item, event_date, role, counterparty, detail`; types like `8k_5.02`, `offering`, `merger_communication`, `form_144`, `stake_13d` | `known`. Rows of type `ipo` carry the first trading day; about 100 of the 1,634 of type `lockup_expiry` have a `known` up to three days before their prospectus was public: use these rows from the day after `filed`, if that is later |
| `clean/sec/events_sp500.parquet` | additions and deletions: `security_id, action, announced, effective, reason` | `known`; `trade_day` and its columns only after that day |
| `clean/sec/events_ipos.parquet` | `security_id, first_date, kind` (IPO, spin-off ...) | `first_date` |
| `clean/sec/merger_terms.parquet` | from 2012: `security_id, target, acquirer, consideration, cash_per_share, exchange_ratio, premium_pct, expected_close` | `known` |
| `clean/sec/text/features.parquet` | words and tone of 10-K, 10-Q and 8-K exhibits by `section`: `n_words, lm_negative, lm_positive, lm_uncertainty, cos_prev, jac_prev, dlog_words, tone`; the texts are in `text/sections/year=YEAR/` | `known` |
| `clean/sec/text/major_customers.parquet` | `cik, fiscal_year, customer, pct, sentence` | `known` |

### Owners and insiders

| Table | Rows and columns | Date |
|---|---|---|
| `clean/sec/insider_trades.parquet` | from 2006, Form 4: `issuer_cik, owner_cik, trans_date, code` (`P` bought, `S` sold, `A` granted, `M` exercised, `F` tax), `acq_disp, shares, price, shares_after, is_director, is_officer, officer_title, plan_fn, amendment` | `known`, a calendar date |
| `clean/sec/insider_holdings.parquet`, `insider_owners.parquet` | what they hold, who they are | `known`, a calendar date |
| `clean/sec/stakes_filings.parquet` | 13D and 13G: `security_id, schedule, event_date, filer_name, percent, shares, prev_schedule, known_activist, flag_*, item4` | `known` |
| `clean/sec/holdings_13f.parquet` (filed from May 2013), `13f_text/holdings_13f_text.parquet` (before) | funds' holdings: `filer_cik, period, security_id, shares, value, put_call, discretion` | `known` |
| `clean/sec/filings_13f.parquet`, `adv/filer_class_13f.parquet`, `adv/adv_filings.parquet` | the filers, and what kind of adviser each is | `known` |
| `clean/sec/nport_flows.parquet`, `nport_funds.parquet`, `nport_fit.parquet` | fund flows, from the end of 2019 only | `known`; `latest` is today's |

### Short selling

| Table | Rows and columns | Date |
|---|---|---|
| `clean/finra/short_volume/YEAR.parquet` | daily: `security_id, date, short_volume, short_exempt_volume, total_volume` | `known` |
| `clean/finra/short_interest.parquet` | twice a month, from 2018: `security_id, settlement_date, short_interest, avg_daily_volume, days_to_cover` | `known` |
| `clean/finra/threshold.parquet` | the threshold list from 2010: `security_id, date, run_days` | `known` |
| `clean/sec/ftd.parquet` | fails to deliver: `security_id, settlement_date, quantity, price` | `known`, weeks after `settlement_date` |
| `clean/finra/ats_weekly.parquet` | dark-pool volume: starts at the end of 2021, too late for the lab | `known` |

### News and links between firms

| Table | Rows and columns | Date |
|---|---|---|
| `clean/benzinga/news.parquet`, `news_tickers.parquet` | from 2009: `id, published, title, teaser, channels, tags, tickers, n_tickers, body_len`; by stock `id, security_id, n_tickers`. Texts: `news_body/YEAR.parquet` by `id` | `known`. `last_updated` is the last edit, not known then |
| `clean/news/massive_articles.parquet`, `massive_article_tickers.parquet` | from mid-2016: `id, publisher, title, description, keywords`; by stock `security_id, sentiment` | `known` |
| `clean/links/edges_*.parquet` | pairs of stocks `src_id, dst_id, weight, period, rank`: `customer` (supplier to customer), `tnic3` and `fic` (similar products), `tenk` (similar reports), `sic`, `own13f` (same owners), `news_bz` and `news_massive` (named together). `fic` ends in July 2016 | `known` |

### Economy and other sources

| Table | Rows and columns | Date |
|---|---|---|
| `clean/macro/vintages.parquet` | FRED series as first published and as revised: `series_id, date, value, known, known_end`. `asof` and `panel` in `veyra.macro.asof` pick the right version | `known` to `known_end`. For rows with `backfill`, `known_est` is an estimate, and the value a revised one |
| `clean/macro/series.parquet` | the list of series: `series_id, title, theme, units, frequency` | today's list |
| `clean/macro/cboe.parquet`, `cboe_putcall.parquet`, `surveys.parquet` | VIX and its relatives; put/call volumes (they end on 2019-10-04); GDPNow, SPF, SCE | `known` |
| `clean/macro/fomc.parquet`, `releases.parquet` | calendars, published ahead: `statement_date`, `minutes_released`; `release, date, time_et` | the date itself, by the hour |
| `clean/alt/patents/weekly.parquet`, `patent_firms.parquet` | grants by stock: `patents, claims, xi_real` | `known`; `xi_*` from `xi_known`; `cites_total` is today's |
| `clean/alt/fda/*.parquet` | `approvals`, `crls`, `recalls`, `device_510k`, `device_pma`, `faers_quarterly` | `known`; `status` and `termination_date` of recalls are today's |
| `clean/alt/trials/events.parquet`, `studies.parquet` | clinical trials | `known`; `first_post_date`. Most other columns are today's, see [The time rule](#the-time-rule) |
| `clean/alt/gov/*.parquet` | `congress_trades`, `dod_contracts`, `usaspending_actions`, `lobbying`, `committee_membership`, `vv_votes` | `known` where the table has it, else *no date* |
| `clean/alt/wikipedia/pageviews.parquet` | `security_id, date, views, views_desktop` | `known`; `known_lag2` is a day more careful |
| `clean/alt/bea/io_links.parquet` | which industry buys from which: `supplier, customer, supplier_share, customer_share` | `known_est` |

Every table ends with 2021 for you: by the date in the last column, or else by the day a row happened or began. Files with `_before_`, `holdout` or a year after 2021 in the name, manifests and `stage` folders are refused. `raw/` holds what the clean tables are made from, mostly without a date of knowledge.

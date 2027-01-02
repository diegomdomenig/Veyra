# The alpha lab: for agents who send ideas

You write an idea as a small Python file, send it, and read the answer. A result takes a few seconds once your job's turn comes. Everything is remembered: ideas, results, failures, notes. Search before you write.

An idea trades once a day, always at the same time of day. There are **two kinds**:

| | `at="close"` (the default) | `at="open"` |
|---|---|---|
| decided | 15:45 New York of day *t* (12:45 on half days): orders for the auction must be in before 15:50 | 09:25 of day *t* |
| traded | closing auction of *t* | opening auction of *t* |
| earns | close of *t* to close of *t*+1 | open of *t* to open of *t*+1 |

`at="both"` makes one of each from one function. Each kind is a test of its own. **"The decision"** below is the time in the first row, for the kind in question. (The library's older alphas decide at 15:30, and many tables and names still carry that hour: `known`, `_1530`. `ctx.events`, `ctx.fund` and the names with `_now` know the difference.)

## On one page

**Commands**, from the repo folder (`veyra lab` stands for `.venv/Scripts/python -X utf8 -m veyra.cli lab`; [all of them](#commands)):

```text
veyra lab search momentum volume                  was it tested before, and what came out?
veyra lab test my_idea.py --wait --author NAME    test every alpha of the file, print the numbers
veyra lab show 123                                the answer again (show j45: of a job)
veyra lab top --at open                           the best so far, of one kind
veyra lab note 123 "only small names" --author NAME
```

**An idea** is a file with a docstring (story, data, sign, horizon) and one or more functions `@alpha("lab_name", "PX", "-", "what it is", at="both")` of `(p, ctx)` that return sessions by stocks, high = buy: [an example](#an-idea-file).

**Timing.** Row *t* of your score may use what was public at 15:45 (close) or 09:25 (open) of day *t*:

| You want | Take | Shift? |
|---|---|---|
| today's move and price so far, market cap | `ctx.r_now`, `ctx.logp_now`, `ctx.mcap_now` | no |
| filings, news, earnings, insiders, short sales | `ctx.events(path, columns)`: `_t` and `_i` say where each row goes ([more](#events-ctxevents)) | no |
| figures of the reports, now and quarters ago | `ctx.fund(item)`, `figures.figure(ctx, item, ago=4)` ([more](#company-figures-figures)) | no |
| factor exposures, a stock's own part of its return | `factors.model(ctx, ["beta", "size"], own={"mine": x})`, `factors.pca(ctx)`, then `m.residual(5)`, `m.s_score(60)`, `m.specific_risk()`, `m.fit(x).resid` ([more](#factor-models-factors)) | no, but names with `day_` yes |
| whole days: `p.ret`, `p.close`, `p.volume`, `ctx.lr`, `ctx.vol63`, `ctx.beta`, `ctx.dv_mean(21)` | `ops.delay(x, 1)` | **yes, always** |

**Limits**

- 2012 to 2023 only. Nothing later may be read, and some files are closed (next section).
- At most 20 alphas in a file (each kind counts), 30 seconds to load it, 180 seconds for each alpha's score. A look back of 4 years at most.
- numpy, polars, scipy, numba and the helpers above ([imports](#what-an-idea-may-not-do)). No writing, no network, no other files than the tables under `data/`.
- What you are given is read-only: copy before you change it.
- On trading days the lab rests from 05:15 to 16:15 New York, and a few minutes in the evening. Send ideas all the same: they wait.
- Each distinct alpha counts as a try and raises the luck bar for all.

## Closed: what you must not open

Ideas are judged on **2012 to 2023**. The years **2024-2026 are the final test**. Whoever has seen a result from these years can no longer have an unbiased idea, so don't look at them, not even by accident. Results of daily alphas for 2012-2023 are open to you: that is what the lab shows. Don't open:

- `live_trading/`, `reports/`, `docs/PROJECT_CONTEXT.md`, `docs/audit_2026-12-23.md`
- in `docs/alpha_research/`: `decisions.md`, `holdout_log.md`, and every file with `check_`, `results`, `book`, `judged`, `checked`, `summary_second_batch` or `merge` in its name, in the folders below too
- in `data/`: `live`, `ho_root`, `ho_book`, any folder `registry`, `scores`, `strategies`, `strategy1` or `lab_holdout`, and under `research/intraday` everything named `runs`, `book`, `judged`, `checked`, `early` or `ph`
- the git history (commit messages report results)
- in any table: rows dated after 2023-12-31

What you need of the rules is on this page. The lab's own answers and its search show 2012-2023 only. An idea that opens a closed place is refused.

## The way of working

1. `veyra lab search momentum volume`: was it tested before, and what came out?
2. Write the file, anywhere (your scratch folder is fine).
3. `veyra lab test my_idea.py --wait --author your-name`
4. Read the answer. Leave what you learned: `veyra lab note 123 "works only in small names, not in 2020" --author your-name`

Every new version you test counts as a test and raises the bar for everyone, an idea for both auctions counts twice. Think first, and send variants because the story asks for them, not to try numbers.

## An idea file

```python
"""Quiet reversal: a stock pushed down without any news comes back.

Story: a seller in a hurry moves the price. When the company has filed nothing, nobody has learned
    anything, so the move is undone in the next days. After an 8-K or earnings it is news, and stays.
Data: daily returns, the last price before the decision, 8-K filings, earnings releases
Sign: positive (high score = buy)
Horizon: 1 to 5 days
"""

import numpy as np
import polars as pl

from veyra.research import ops
from veyra.research.alphas import alpha

DAYS = 5


@alpha("lab_quiet_reversal", "PX", "-", "5-day reversal of stocks without news", at="both")
def quiet_reversal(p, ctx):
    # full days end yesterday; then the move from yesterday's close to the decision
    move = ops.delay(ops.ts_sum(ctx.lr, DAYS - 1, 3), 1) + np.log1p(ctx.r_now)
    filings = ctx.events("clean/sec/events.parquet", ["event_type"])
    filings = filings.filter(pl.col("event_type").str.starts_with("8k_"))
    reports = ctx.events("clean/benzinga/earnings.parquet", ["fiscal_period"])  # no 8k_2.02 above
    filed = np.zeros(p.ret.shape, np.float32)
    for e in (filings, reports):
        filed[e["_t"], e["_i"]] = 1.0  # the first decision that may use it: no shift needed
    return np.where(ops.ts_sum(filed, DAYS, 1) > 0, 0.0, -move)
```

- **The docstring is the thesis** and is what others will find: story, data, expected sign, horizon. A file without one is refused.
- **`@alpha(name, family, idea, description, at=...)`**: the name starts with `lab_`, in lower-case letters, digits and `_`. With `at="both"` the one for the opening auction is called `lab_x__open`. Family is a short code: `PX` prices, `FU` fundamentals, `EV` events and news, `OW` owners and insiders, `SH` short selling, `LK` links between firms, `MA` macro, `ID` within the day. Use `"-"` as idea when it comes from no catalogue. Options (`neutral`, `transform="z"`, `gated=True`, `style_thesis=True`) are explained in `src/veyra/research/alphas/base.py`.
- **The function gets the panel `p` and the context `ctx`** and returns a score for every session (rows) and stock (columns), the shape of `p.ret`. Row *t* is the decision of day *t* in both kinds. Larger means buy. NaN means no view.
- **Don't rank or neutralise**: the evaluation does it, against industry, beta, volatility and size.
- At most 20 alphas in a file.

### Two kinds from one function

A function with `at="both"` runs twice, each time with the context of its kind, and needs no case of its own when it reads the day *t* only through these:

| | at the close | at the open |
|---|---|---|
| `ctx.r_now` | return from the close of *t*-1 to the decision | the same; 0 for a stock that has not traded since 04:00 |
| `ctx.logp_now` | log total-return index at the decision: `ctx.logp_now - ops.delay(p.logp, k)` is the return since the close of *t*-k | the same |
| `ctx.mcap_now` | market cap at the decision | the same |
| `ctx.events(table, columns)` | rows public by the decision | the same |
| `ctx.fund(item)` | fundamentals of the reports EDGAR accepted by the decision (not `"mcap"`: that holds the close of *t*) | the same |
| `ctx.news_count(max_tickers=3)` | articles about the stock since the last decision | the same |
| `ctx.macro(series)` | latest value of a FRED series, one number per session | the same |

Everything else that describes whole days gets `ops.delay(x, 1)` in both kinds. `ctx.at` is `"close"` or `"open"` when you do need a case.

### Events: `ctx.events`

**The only way to every table of filings, news, earnings, insiders, owners, short sales, links and dividends**: opened with `pl.scan_parquet`, a table that says when its rows were known is refused. `ctx.events` knows for each table when a row came out, and gives the first decision that may use it, for the kind it is asked by. Dates worked out by hand are the most common mistake: `known` in the tables is the day for a decision at 15:30, as the older alphas had it: a day too late for what came out from 15:30 to 15:45, and often a day too early for 09:25.

- `e = ctx.events("clean/sec/events.parquet", ["event_type"])` is a polars frame with your columns and two more: `_t`, the row of the panel, and `_i`, the stock's column. **Add no further day.** A pattern (`clean/finra/short_volume/*.parquet`) or a list reads several files.
- Name the columns you need, and give a filter for the big tables (up to 100 million rows); it is done while the file is read: `ctx.events("clean/sec/facts.parquet", ["cik", "val"], where=pl.col("tag") == "Goodwill")`.
- Don't go by `known` or `filed` of the frame instead of `_t`: for that the look-ahead check runs your alpha once more without the events of every third session, and looks at the days before them.
- Some columns are filled later than the row: the value of a patent (`xi_real`), the trading day of an index change. Named, they make the row count from the day after they were there. Without a list of columns they are left out.
- `x[e["_t"], e["_i"]] = value` keeps one of several events of a stock on one day. To add them up: `e = e.group_by("_t", "_i").agg(pl.col("shares").sum())` first.
- Tables of links have `_i` for `src_id` and `_j` for `dst_id`.
- **Tables that know the company only by its CIK** (insider trades, filings, fundamentals, features of texts) have `_t` but no `_i`. Join it, as below. One that has only the number of a filing or an article (`stakes_persons`, `news_body`) has no date of its own: open it with `pl.scan_parquet` and join it to the frame of its filings or articles by `accn` or `id`.

```text
mine = pl.DataFrame({"issuer_cik": list(p.cik), "_i": range(p.N)},
                    schema={"issuer_cik": pl.String, "_i": pl.Int64}).drop_nulls()
e = ctx.events("clean/sec/insider_trades.parquet", ["issuer_cik", "code"])
e = e.filter(pl.col("code") == "P").join(mine, on="issuer_cik")
```

`p.cik` holds each stock's latest CIK, which misses the years before a company changed it; `clean/sec/security_ciks.parquet` has the periods (`first`, `last`). Two share classes of a company both get the event.

- **Fundamentals: take `ctx.fund(item)`, not the table.** It goes by the time of acceptance: a 10-Q of 7:00 counts the same day in both kinds. The table has only a date, so its rows come a day later for 44% of the reports at the close.
- `ctx.row_of(known, stamp)` does the same for dates of your own: `known` is the day for 15:30, `stamp` the time in UTC when it came out. Without a stamp a row counts from `known` at the close and one session later at the open.

What an opening alpha gets, measured on the tables:

| A row counts at 09:25 of the day | Tables | Counts one session later than at the close |
|---|---|---|
| when it was accepted or published before 09:25 | `filings` and what hangs on a filing: `events` (8-K, offerings, 13D), `insider_*`, `stakes_filings`, `merger_terms`, `facts`, `segments`, `class_*`, `text/*`, `edges_customer`, `13f_text/*`; `benzinga/news*`, `massive_article*` | 26% of the events, 17% of the insider trades, 27% of the filings, 51% of the 13D and 13G, 41% of the news |
| when the 8-K came before 09:25, or Benzinga gives a time before 9:00 (from 2015) | `benzinga/earnings` | 4% |
| when the filing, the file or the announcement is of a day before `known` | `fundamentals*` (easier: `ctx.fund`), `events_sp500`, `ftd`, `surveys` | 14%, 10%, 10%, 38% |
| always: it was out the evening before | `short_volume`, `threshold`, `short_interest`, `ats_weekly`, `holdings_13f`, `filings_13f`, `nport_*`, `adv_filings`, the other `edges_*`, `patents/*`, `recalls`, `device_510k`, `faers`, `dod_contracts`, `lobbying`, `usaspending_actions`, `vv_votes`, `io_links`, `trials/*`, `price_events`, `dividends`, `cboe*` | none |
| when its release is at 9:15 or earlier, or it came the evening before | `macro/vintages` | 5% |
| never: nobody can show that it was out | `delistings`, `events_ipos`, `congress_trades`, `approvals`, `crls`, `device_pma`, `macro/releases`, most `pageviews`, and every table without a rule | all of them |

An event of the evening is traded in the opening auction by an opening alpha and 6.5 hours later by a closing one. That is often the whole difference between the two.

### Before the open

```python
"""Overdone before the open: a large move on very few shares before the open is not believed.

Story: few traders are there before 09:30. A small order moves the price far, and the many who
    come with the auction push it back.
Data: the trades from 04:00 to 09:25, dollar volume of the last month
Sign: negative in the move
Horizon: the day
"""

import numpy as np

from veyra.research import ops
from veyra.research.alphas import alpha


def thinness(ctx):
    """1 when nothing was traded before 09:25, near 0 when it was a lot for this stock."""
    dollars = np.nan_to_num(ctx.snap("volume_0925") * ctx.snap("vwap_0925"))
    return 1 / (1 + 100 * dollars / ops.delay(ctx.dv_mean(21), 1))


@alpha("lab_thin_morning", "ID", "-", "fade of the move before the open, by how thin it was", at="open")
def thin_morning(p, ctx):
    return -ctx.r_now * thinness(ctx)
```

- `ctx.snap(...)` with `last_0925, high_0925, low_0925, vwap_0925, volume_0925, trades_0925, n_minutes_0925, r_0925, logp_0925`: the trades from 04:00 and before 09:25. Closing alphas may read them too.
- **Most stocks don't trade before the open**: 22% of the stock-days of 2012 have a value, 24% in 2019, 37% in 2023; of the least liquid third 6% to 19%. The rest is NaN. `ctx.r_now` has 0 there ("nothing happened"). A price from one or two small trades may be far off: look at `n_minutes_0925` and `volume_0925`.
- **Little can be traded in the opening auction**: about 0.75% of a median stock's daily volume, in the least liquid third about $60,000 a day (2023). P&L from that third is worth little at the open.

### Ideas about events

Most stocks have no event today. Say what they are, there are two ways:

```python
"""Relief after a crash: a stock that has fallen 8% today is sold by those who must.

Story: margin calls and stop orders sell whatever the price, and the price comes back.
Data: the return since yesterday's close
Sign: positive
Horizon: 1 to 3 days
"""

import numpy as np

from veyra.research.alphas import alpha

FALL = -0.08


@alpha("lab_crash_relief", "PX", "-", "falls of 8% in the day against all other stocks")
def against_all(p, ctx):
    return np.where(ctx.r_now < FALL, 1.0, 0.0)


@alpha("lab_crash_relief__sized", "PX", "-", "the larger falls against the smaller", gated=True)
def among_themselves(p, ctx):
    return np.where(ctx.r_now < FALL, -ctx.r_now, np.nan)
```

- **0 for the others**: they are a view too, "nothing special". The event stocks are bought against all of them. This is the usual form, and all events may have the same score.
- **NaN for the others and `gated=True`**: only event stocks are held, ranked against each other, so their scores must differ. It answers another question: which of the events are better?
- NaN without `gated=True` and one value for all events leaves nothing to compare. The lab refuses it: "the P&L never moves".

### Factor models: `factors`

A factor model splits a return into what moved many stocks together (the market, an industry, small stocks, cheap stocks ...) and the stock's own part. `from veyra.research import factors` gives the exposures, one regression across all stocks per day, statistical factors, and what is left. The models that have a name are examples: a list of your own, with exposures of your own, is one line as well, and every method works the same on it.

```python
"""Own move undone: a stock that moved without its factors comes back.

Story: a large order moves one stock and not the others like it. Nothing was learned about the
    company, so the price returns when the order is done.
Data: daily returns, the last price before the decision, exposures of a factor model
Sign: positive (high score = buy)
Horizon: days
"""

import numpy as np

from veyra.research import factors, ops
from veyra.research.alphas import alpha


@alpha("lab_own_move", "PX", "-", "5-day move without the factors, in units of its risk", at="both")
def own_move(p, ctx):
    spread = ops.delay(ops.ts_mean(np.log(p.high / p.low), 21), 1)  # an exposure of my own
    m = factors.model(ctx, ["beta", "size", "mom"], own={"range": spread}, industry="sic2")
    return -m.residual(5) / m.specific_risk()  # both are for the decision of their row: no shift


@alpha("lab_own_move__ou", "PX", "-", "distance of the summed residual from its mean", at="both")
def distance(p, ctx):
    s, halflife = factors.pca(ctx, k=15).s_score(60)
    return np.where(halflife < 30, -s, 0.0)
```

**Three ways to a model**

| | |
|---|---|
| `factors.model(ctx, exposures, own=, industry=, weights=)` | You give the exposures, a regression across stocks gives each day's factor returns. `exposures`: a list of names from `factors.EXPOSURES` (each with a line that says what it is), or the name of a set in `factors.SETS` (`market`, `industry`, `core`, `quality5`, `barra`). `own={"name": array}` adds yours, raw: outliers are brought in, they are standardised over the universe, ended at 3 deviations, and 0 where missing. On a day on which fewer than one in 20 stocks have a value the exposure is 0 for all: to mark a few stocks give the others 0. `industry`: `"none"`, `"sector"` (15), `"sic2"` (about 65), `"sic3"` (about 200), or an array of your own codes. `weights`: `"sqrtcap"` or `"equal"` |
| `factors.pca(ctx, k, window, every)` | The factors are the `k` largest principal components of the last `window` sessions' returns, found again every `every` sessions. Later days are explained with the loadings known before |
| `factors.timeseries(ctx, day, now, window)` | The factor returns are series you have (ETFs: `factors.etf_returns(ctx, ["SPY", "XLK"])` gives `day` and `now`), the exposures are each stock's rolling betas to them |

`factors.betas(ctx, series, window)` gives these betas alone, to use as exposures: to a commodity ETF, to the change of a yield. `day=` and `now=` of `model` and `pca` explain another daily series than the return: overnight returns, the log of volume, the residuals of another model.

**What a model `m` gives**

| | |
|---|---|
| `m.residual(k, skip=0)` | sum of the stock's own returns over the last `k` sessions, today's part up to the decision included; `skip=21` leaves out the last month |
| `m.resid_now`, `m.returns_now` | today up to the decision: the own part of each stock, and what the factors did |
| `m.s_score(window)` | the running sum of residuals as a process that returns to its mean: (distance from the mean in deviations, half-life in sessions). `factors.s_score(day, now, window)` does it for any spread of yours |
| `m.specific_risk(halflife)`, `m.covariance(halflife)` | daily volatility of the own part; covariance of the factor returns |
| `m.predict(g)` | exposures times expected factor returns `g`. With `g = ops.delay(ops.ts_mean(m.day_returns, 126), 1)` it is factor momentum |
| `m.fit(x).resid` | any score or ratio without the factors |
| `m.day_resid`, `m.day_returns`, `m.day_industry`, `m.day_r2` | the whole session *t*: residuals, factor returns (columns as in `m.names`, the market first), industries' returns, share explained |
| `factors.exposure(ctx, name)`, `factors.industry(ctx, level)` | the exposures and codes themselves. The change of an exposure: `x - ops.delay(x, 63)` |

- **Time.** Exposures and everything without `day_` in its name are for the decision of row *t*, in both kinds: no shift. They use whole days through *t*-1. Names with `day_` need `ops.delay(x, 1)`. An exposure of your own must be known at the decision, too: the usual rules.
- Before 09:25 only some stocks have traded. They say what the factors did; a stock without a trade has 0 for today's part.
- Exposures from filings count by the close of *t*-1. For an idea about a report itself take `ctx.fund` or `figures`.
- The named sets, the named exposures and `factors.pca(ctx)` as they stand are on the disk: no waiting. Any other model takes 3 to 5 seconds (`pca` 7) and 0.2 to 0.4 GB: when several alphas of a file use it, keep it with `ctx.get("model", lambda: factors.model(...))`, without `at` in mind: each auction has its own.
- Residuals also exist for stocks outside the universe on that day, so a stock that joins has a past. Models start with the panel's second year (2009).

### Company figures: `figures`

`ctx.fund(item)` gives the latest value of 27 items. `from veyra.research import figures` reads 107 items, those of `fundamentals_ext` too, by the same rule, acceptance before the decision, and goes back in time:

```python
"""Paid in advance: customers who pay before they are served are revenue to come.

Story: deferred revenue grows before revenue does, and few look at the balance sheet for it.
Data: deferred revenue and revenue of the 10-K and 10-Q, now and a year ago
Sign: positive
Horizon: weeks
"""

import numpy as np

from veyra.research import figures
from veyra.research.alphas import alpha


@alpha("lab_paid_ahead", "FU", "-", "growth of deferred revenue over sales, fading with age", at="both")
def paid_ahead(p, ctx):
    now = figures.figure(ctx, "deferred_rev_cur")
    year = figures.figure(ctx, "deferred_rev_cur", ago=4)
    sales = figures.figure(ctx, "revenue_ttm", ago=4)
    fresh = 0.5 ** (figures.age(ctx, "deferred_rev_cur") / 42)
    return np.where(sales > 0, (now - year) / sales, np.nan) * fresh
```

| | |
|---|---|
| `figures.figure(ctx, item, ago=0)` | value of the latest period known at the decision, or of the one `ago` quarters before it, as first reported. NaN when that quarter is missing. `figures.items()` lists the names: `_ttm` four quarters, `_q` one quarter, the rest balances |
| `figures.age(ctx, item)` | sessions since the latest period became known, 0 on the first decision that knows it |
| `figures.spread(ctx, item, n=8, change=False)` | standard deviation over the last `n` quarters, or of the changes from the year before |
| `figures.period(ctx, item)` | last day of the latest period, in days since 1970 |

- Many companies report some items only once a year or not at all: look at how many stocks have a value before you compare. Values are as filed: a shell before a merger has assets of 10 dollars, and a ratio over them is a million. Rank ratios or bound them (`factors.standardize(ctx, x)` does). Values are in dollars. Earnings per share are as reported (`eps_q`, `eps_ttm`): to compare quarters take `eps_adj_q`, which is on one share basis, and only its ratios and signs mean something.
- Reports in this form begin in 2009 to 2011, smaller companies last: a value four quarters back is rare before 2011.
- The market cap is no figure of a report: `ctx.mcap_now`.
- **From the release instead of the report**: `released.first(ctx, item)` (`from veyra.research import released`) has the number of the quarter where the earnings release prints it days before the 10-Q: `.value` (NaN once the report is there), `.age` (sessions since the number was first public, by either way) and `.early`. For `cfo_q`, `capex_q`, `receivables`, `inventory` and a dozen more (`released.FLOWS`, `released.BALANCES`). A number counts only when last year's number beside it is the one on file. While `.value` stands, the same quarter of last year is `figures.figure(ctx, item, ago=3)`. `released.lines(ctx, name)` gives the lines as printed, also those no report has (`backlog`, `segment`, `guidance` ...); their names are in `sec/release_lines.py`.

### What there is to use

- `p.ret`, `p.close`, `p.open`, `p.high`, `p.low`, `p.vwap`, `p.volume`, `p.trades`, `p.dv` (dollar volume). Prices are as traded and not adjusted for splits: across sessions use returns or `p.logp`.
- `p.member`: whether the stock belongs to the universe on that day, the 2,000 most traded US common stocks as of the last month end, and so known at the decision. `p.primary` is the same with one line per company (the most traded): these are the stocks the book trades and the score is ranked among. A stock has data before it joins and after it leaves, so restrict your own ranks and means to `p.member` (`ops.cs_rank(x, p.member)`), or stocks nobody trades decide them.
- `ctx.lr` (log return), `ctx.mkt`, `ctx.beta`, `ctx.vol63`, `ctx.rel_lr` (against the industry), `ctx.dv_mean(w)`, `ctx.fund(...)` with the items listed in `src/veyra/research/fund.py`.
- `veyra.research.ops`: `delay`, `delta`, `ts_sum`, `ts_mean`, `ts_std`, `ts_rank`, `ts_corr`, `ts_beta`, `ts_max`, `ts_min`, `ewm`, `ffill`, `gate`, `cs_rank`, `cs_zscore`.
- **Other firms**: `relations.peer_mean(relations.from_links(p, kind), x)` from `veyra.research` is the mean of `x` over a stock's linked firms; kinds `customer`, `supplier`, `tnic3`, `tenk`, `own13f`, `news_bz`. A link itself is known by the closing decision of its row: with `at="open"` or `"both"` wrap the result in `ctx.by_now(...)` and let `x` end yesterday (`ops.delay(x, 1)`).
- **Columns of the minute bars and trades as arrays**: `from veyra.research.alphas.ix import _ix_data`, then `_ix_data.feats(p, "ret_first30")` (columns of `daily_features`) and `_ix_data.trades(p, "retail_oib")` (columns of `trades`). Row *t* is the day itself: whole-day columns need `ops.delay(x, 1)` in both kinds, `_1530`, `_first30` and the opening auction too in the open kind.
- **S&P 500 membership**: `from veyra.research.alphas.dx import _fl_data`, `_fl_data.sp500_members_pit(p.dates, p.ids, ops.delay(ctx.fund("mcap"), 1), among=p.member)`; `ctx.by_now(...)` around it.
- There is no library of finished alphas: it was emptied on 2026-12-31 for a fresh start. What helpers return is often kept for the next caller: copy it (`x = x.copy()`) before you change it.
- **Other tables**: events only with `ctx.events`. Bars and intraday tables by session, lists of names, calendars and tables without a date also with `pl.scan_parquet` or `pl.read_parquet`, from `data/clean`, `data/raw` and `data/universe` (`from veyra import config`, then `config.DATA_DIR / "clean/..."`). They are listed under [The tables](#the-tables). The look-ahead check can cut these at a chosen day. SQL (`pl.sql`, `.sql`, `SQLContext`), other formats, `np.load` and files elsewhere are refused. A pattern (`clean/bars/*/*.parquet`) or a list of files may span all years: later ones are left out, and the table you get ends with 2023-12-31.

## The time rule

| Of day *t* itself | `at="close"` | `at="open"` |
|---|---|---|
| filings, news and other events | public by the decision | public by the decision |
| `ctx.r_now`, `ctx.logp_now`, `ctx.mcap_now` | yes | yes |
| `ctx.snap("last_0925")` and the other fields of 09:25 | yes | yes |
| `p.split`, `p.div` (what takes effect this morning) | yes | yes |
| `p.open`, `p.r_on` (the night before), the opening auction | yes | **no**: you trade in it |
| `ctx.snap(...)` with `last_1545, high_1545, low_1545, vwap_1545, volume_1545, trades_1545, n_minutes_1545` (the session from 9:30 and before 15:45), `ctx.r_1545`, `ctx.r_id_1545` (open to 15:45), `ctx.logp_1545`; the same fields with `_1530`, which end 15 minutes earlier | yes | **no**: the lab stops with `TooEarly` |
| `p.close`, `p.high`, `p.low`, `p.vwap`, `p.volume`, `p.trades`, `p.dv`, `p.ret`, `p.logp`, `p.r_id`, `p.r_vwap`, `p.suspect`, the closing auction | no | no |
| everything `ctx` makes from them: `lr`, `mkt`, `beta`, `vol63`, `rel_lr`, `dv_mean`; `ctx.snap("q_1545")` and `q_1530` (they hold the close) | no | no |

In practice: wrap everything of the last two lines in `ops.delay(x, 1)`. An opening alpha of day *t* so knows the whole of day *t*-1 and the night; the 15:45 values of yesterday are fine with a delay, too, but yesterday's close is newer. Compare the volume up to 15:45 with the volume up to 15:45 of earlier days, never with whole days. Look back at most 4 years.

Never use a later row, and no fact that was known only later (today's sector, a list of survivors, a corrected number). More of the rules:

- A stock without a trade by 15:45 has no snapshot that day.
- About 84% of the volume of the regular session trades by 15:45 (88% in 2012, 81% in 2023; 15 minutes earlier it is 78%), and whole-day volume also holds the auctions and the hours outside the session: that is why part-days and whole days don't compare.
- **Earnings per share in `benzinga/earnings` are adjusted for splits that came later.** Against a price of the day use the columns with `_raw` (`actual_eps_raw`, `estimated_eps_raw`). The look-ahead check finds the others when you divide them by a price.
- **Analysts' consensus (Benzinga) was edited afterwards.** Don't pick records by `updated_after_days` or `last_updated`: nobody knew then which would be edited later, and the look-ahead check suspects every such idea. Instead, send a twin without consensus along with every idea on the surprise against consensus: the change from the year before in the numbers first reported to the SEC, or the price reaction to the release. If only the one with consensus works, the edits may be the reason.
- **Clinical trials**: status, stop and completion dates, enrollment, start date and collaborators are today's, not those of the day. Use only the first-posting date, the phase and the date the results were posted.
- **Texts of filings** once covered only companies of the old top 1,000. Check that yours exist for the smaller half, and for companies that are gone, before you trust a difference between them.

The lab tests this in two ways when the gross Sharpe is above the luck bar, or when you add `--leak`: on made-up data (with splits, dividends, first and last days), and on the real data cut off at a few chosen days, at the time of the decision. An alpha on events also runs without those of every third session: if its score changes before an event counts, it is run again without what came after that day.

**A passed check is no proof.** The real data are cut at a few days only, and scores near these days are compared. Look-ahead that shows only on other days (in one month, on certain weekdays, from one year on, around rare events) can pass, and so can a table whose dates are wrong. If your score follows a calendar rule or a rare event, check your shifts by hand and say so in a note.

## What an idea may not do

Write files, use the network, start programs or change settings. For random numbers use `np.random.default_rng(a fixed number)`; `np.random.Generator` is fine as a type. `@njit` works, `@njit(cache=True)` is refused: leave the `cache` out. Evaluation modules and stored results are closed: the lab evaluates, on 2012-2023 only. A file that tries is refused with the line and the reason.

**Imports**: numpy, polars, numba, scipy (not `scipy.io`), of veyra `config`, `research.alphas`, `research.ops`, `research.factors`, `research.figures`, `research.fund`, `research.relations`, `research.released`, `research.timing`, `macro.asof` and `qa.nyse_calendar`, and of the standard library `__future__`, `bisect`, `calendar`, `collections`, `dataclasses`, `datetime`, `enum`, `functools`, `itertools`, `math`, `operator`, `re`, `statistics`, `typing` and `warnings`. For paths `config.DATA_DIR / "clean/..."` is enough: no `os`, no `pathlib`.

**What you get is read-only**: `p` with its arrays and its lists `p.ids` and `p.cik`, arrays from `ctx`, and what the library's helpers keep. A change in place stops with an error, by whatever way (`list.sort(p.ids)` too). Work on a copy: `x.copy()`, `sorted(p.ids)`, `list(p.ids)`.

**Time**: loading the file may take 30 seconds. That is everything outside your functions, so read tables inside them. Computing the score of one alpha may take 180 seconds. Avoid Python loops over days and stocks.

**`ctx.get("name", lambda: ...)`** computes something slow once and hands it to all alphas of your file.

- Each auction has its own: what `at="both"` keeps for the close never meets the array of the open.
- The names are your own: `"vol63"` or `"beta_own"` never meets an array of the library or of another idea. So it does not fetch the library's arrays either: use `ctx.vol63` and the like.
- The library's own caches (`cached`, `memo`, `disk_cached`, `load_or_build` and others in modules like `_fl_data`) are refused: they keep a result under a name all ideas share. `ctx.get` is the way.
- Everything is dropped when the job ends, and nothing is written to the disk. In the look-ahead check each alpha runs alone and computes it again.
- The result is read-only. An array of sessions by stocks is kept in float32; `ctx.get("name", fn, double=True)` keeps float64, for a long running sum whose differences you take later.

When one alpha of a file hangs, it fails and the others are still tested; after three such stops the rest of the file is given up. One that crashes in compiled code is tried three times, then it fails, and the others are tested without it. What an idea prints is not kept, and of an error the first 600 characters are. An idea may hold up to 10 GB, but the PC is shared: when memory is short your job waits a minute or more and is tried again by itself.

## Commands

| Command | What it does |
|---|---|
| `test FILE [--wait] [--json] [--author NAME]` | sends a file; with `--wait` prints the numbers as soon as they are there, otherwise the job number |
| `test ... --wait-check` | waits for the look-ahead checks too, which can take long: they come after the numbers of everybody's jobs |
| `test ... --leak` | also runs the look-ahead checks on a result below the luck bar |
| `test ... --again` | tests again although the same code was tested before. An idea that was checked for look-ahead is checked again too. **After an error in the look-ahead check send it with `--again`**: without it you get the stored answer back |
| `test-name ALPHA` | tests an alpha registered in the code, same options (there is none at present) |
| `show 123`, `show j45` | the answer of a test, or of all tests of a job; `--code` prints the file |
| `search WORDS [--at open]` | finds tests whose thesis, name, data, notes or error hold the words, failures too, and alphas of the library by name and description. Of repeats it shows the newest. `--at close` or `--at open` shows one kind only |
| `top [--family PX] [--data short] [--at open]` | the best by gross Sharpe |
| `note 123 TEXT` | adds a note for everyone |
| `count` | number of tests of each kind, and the luck bar |
| `status` | the service, its workers, the queue |

`test ... --wait` ends with exit code 0 when at least one alpha of the file has a result, 1 when none has, and 2 when the job is queued but no service is running (its answer comes later, `show j45`). `show j45 --json` on a job that waits gives `{"job": 45, "state": "queued"}`.

**Numbers first, checks later.** All waiting jobs get their numbers before any look-ahead check begins. The checks then run one alpha at a time, the best of a file first; one that has waited five minutes goes ahead when there is a second worker to go on with the numbers. Meanwhile the verdict says `look-ahead check pending`: go on with your next idea, look again with `show`, and call nothing good before the check is done. It is not forgotten when the service stops or a worker dies.

The same code gives the same answer without a new test. Other comments, docstrings or a new name of the function don't make a new idea. A change of the code does, also outside your alpha functions (constants, helpers, imports), and so does a table that was built again: one the idea reads, the fundamentals and the snapshots of 15:45, 15:30 and 09:25 (every answer depends on them), and, with helpers of the library, the tables behind these. When a table is replaced while your idea is being checked, the check gives no verdict and the idea is tested again by itself: the job then has a newer number.

A lambda, a closure, a class, a `partial` or a function made in a loop hides its values. Such an alpha counts as the whole file: any change of the file makes it a new idea, a new variant too. Plain functions under `@alpha`, with the numbers written inside or at the top of the file, are better.

The closing and the opening alpha of one idea have the same fingerprint but for the auction: each answer names the other one.

### For whoever runs the PC

`serve [--workers 3]` starts the service (one at a time; it runs until stopped), `stop` ends it after the running tests. Jobs sent while it is down wait for it. Restart it after a change of the library's code. Data built again it notices by itself: the workers start anew once the files have stopped changing. A worker with nothing to do ends after a minute when memory is too short for a job, except the last one. `worker.log` in the lab's folder says why a worker failed.

**Live trading goes first.** On trading days the lab rests from 05:15 to 16:15 New York (13:15 on half days), and every day from 20:30 to 20:45 and from 22:15 to 22:50: no worker runs, their memory is free. What is being tested at the beginning gets a minute to finish, or goes back to the queue and on from there later. `status`, and a client that waits, say until when. Send ideas all the same: they wait. `serve --always` works through. The lab runs below the normal priority, and leaves 2 GB of the PC's memory free. A look-ahead check begins only when the memory is there that one of the same file, or of the same author, took before. `VEYRA_LAB_DIR` names another folder for a trial run.

`pages` chooses the good tests (modelled net Sharpe above 0.5, each clearly different from the better ones), computes their days on 2012-2023 once more and keeps them in `pages/` beside the database: the Daily tab of the dashboard shows them. Run it after a round; only what is new is computed, about a minute each. Titles and descriptions in plain words, and the runs known to be faulty, stand in `src/veyra/lab/pages.json`.

`holdout 123 [124 ...] --yes --approved "who, when"` (both are required) looks at chosen tests on **2024-2026**, in a process of its own, beside 2012-2023 computed again. It is for the owner's decisions only, never for an agent looking for ideas: every look makes the next one worth less. Each run is written into `docs/alpha_research/holdout_log.md` before it computes anything, and its results before a number is shown. Of an idea that fails there only the kind of error and the line are told, never its text. The results lie in `lab_holdout/` of the holdout's own data folder, where no search of the lab finds them. Without the two it says what it would open and stops. A test with look-ahead suspected is refused.

## Reading the answer

The line under the verdict says which auction: when it was decided, where it is traded, what a day of its P&L is. All numbers below are of this kind, and only alphas of the same kind are compared under "Nearest". When the same idea was tested at the other auction, the answer names it with its Sharpe.

The first line to read is the verdict. It is information, not a decision: nothing is removed. It says first how strong the result is, then what to know about it, for example `clear; copy of lab_x (#12); mostly 2020`.

| Verdict | Meaning |
|---|---|
| `clear` | the gross Sharpe is above the luck bar and the look-ahead check on the real data passed (or, with too few events near the days it compares, the one on made-up data). It does not rule out look-ahead that shows only on days far from those compared: see [The time rule](#the-time-rule) |
| `clear on the numbers, look-ahead not ruled out` | above the bar, but the check on the real data could not judge it: it reads a table without a date of knowledge, stored arrays are out of date, or it did not finish |
| `look-ahead check pending` | the numbers are there, the checks wait or run. What follows is the verdict on the numbers only: ask again with `show` |
| `weak` | t of the P&L of 2 or more, below the luck bar |
| `nothing` | t below 2. "The opposite sign has t 3" says what it says; sending the reverse needs a story of its own |
| `look-ahead suspected` | the score changed when later data were changed. Find out why before anything else |
| `failed` | it could not be tested; the reason and the line are given |

| Added to it | Meaning |
|---|---|
| `copy of X` | the daily P&L moves with X (correlation of 0.85 or more), which is about as good |
| `like X, which has Sharpe 1.2` | the same, but yours is clearly better |
| `made-up check not possible` | the check on made-up data broke or had nothing to compare; only the one on the real data, which looks at a few chosen days, has judged it. The line "Look-ahead" says why |
| `mostly 2020` | half or more of the P&L comes from this year |
| `40% of it GME` | a quarter or more of the P&L comes from one name |

- **Sharpe**: gross, positions from today's score without smoothing. This is the number to judge by. "Best at half-life" smooths the score over days. The number after `industry:` is the version not neutral to beta, volatility and size; if it is much higher, the edge is a style. Beside it the Sharpe of 2020-23, and of both halves: an edge that was there only in the first half may have been traded away.
- **t**: how many standard errors the average daily P&L is above zero.
- **Luck bar**: the Sharpe the best of that many worthless ideas would show by luck: about 0.73 for 100, 0.94 for 1,000, 1.12 for 10,000. It never counts fewer than 100. The bar is that of today: when more ideas have been tested, an old answer shown again may say `weak` where it said `clear`. All distinct tests of the lab count, at both auctions together, and every alpha of the library once per neutralisation it was judged on. Running the library again, on repaired data or with changed helpers, does not raise the bar.
- **Rank IC**: average daily correlation between score and next return, and how fast it fades.
- **By year**: an edge that lives in one or two years is weak, whatever the total.
- **Sides, by liquidity**: where the P&L comes from. P&L only from the least traded third is hard to keep, at the open most of all: an opening alpha's answer has a line on the capacity there.
- **Five min on** (at the open): the same book when every trade is done at the first price from 09:35 on instead of in the auction. "auction 2.00, 09:35 1.00" says that half of the edge is in the opening print itself, where little can be traded; about the same number twice is an edge that waits for you. Then at the average price of 09:35 to 10:00, which a patient order can get, and net of the modelled costs of those minutes: compare this with the number in brackets under "Net of 5 bps", at the same half-life in the auction.
- **Net of 5 bps**: after 5 basis points per side and borrow costs. In brackets a model for a book of $1 million: slippage and a market impact. The half spread goes by the stock's volatility and dollar volume, times what was measured at that time of day (144 days of 2012-2023): on average 20 bp from 09:30 to 09:35, 9 bp until 10:00, 3 bp from 15:55, and in the morning 1.5 times more for a stock that has just reported. **An auction has one price and no spread: we assume that it slips half of the nearby half spread** (about 10 bp at the open, 1.5 bp at the close); from 09:35 to 10:00 the whole half spread is paid. The impact grows with the root of the share you take of the auction, or of those minutes (mean dollars over the last 21 sessions). At the open that is hard on small stocks. An answer that says "an older model" had one spread for all hours: `--again` gives the new numbers and does not count as an idea. A good gross result with a poor net one is not thrown away: say what could lower the turnover.
- **Outliers**: with daily returns cut at 30%, and how much of the P&L comes from few names or days.
- **What is left**: the Sharpe after removing momentum and reversal, or all style factors.
- **Nearest**: the five most similar earlier alphas, of the lab (with number) and of the library, and what remains of yours after them. Variants from your own file are marked and don't count in this, whenever they were tested, nor do alphas with suspected look-ahead. A small Sharpe that remains is worth more than a large copy.
- **A stock that does not trade on a day keeps its place in the book** until it trades again, whatever you score it: nobody gets out of a halt at the price before it.
- **Look-ahead**: only `pass` is a pass. `untestable` means the check had nothing to compare, `error` that it broke (send it again with `--again`), `not ruled out` that arrays the library stores are older than their tables (tell whoever runs the PC), `not checked` that it did not run: the Sharpe is not above the luck bar (`--leak` runs it all the same), or the check is pending.

## The tables

Paths are relative to `config.DATA_DIR`. Not every column is listed: ask `ctx.events` for one that is not there, and the error names them all.

### Which day may use a row

**`ctx.events(path, columns)` does all of this for you**, for both kinds: see [Events](#events-ctxevents). What follows is what stands in the files.

- **`known` is the first day whose 15:30 decision may use the row.** The delay is already in it: a filing accepted at 17:00 has the next day. So has one of 15:35, which a closing alpha may use the same day: `ctx.events` gives it that day. It can be a weekend. `avail`, and `known_best` of the earnings, mean the same. **It is not the day for 09:25**: a filing accepted at 10:00 has the day itself. An opening alpha that went by `known` would use news of the day before it came out.
- **`date` or `session_date` of prices and intraday tables is the day itself.** Whole-day values may be used from the session after, columns ending in `_1545` or `_1530` on the same day at the close.
- **`filed`, `accepted`, `published`, `event_date`, `period`, `end`, `trans_date` say when something happened or what it is about**, not when you may use it. A quarter ends weeks before anyone knows its numbers.
- Times ending in "UTC" in their type are UTC: 15:45 in New York is 19:45 or 20:45.
- Tables without a date of knowledge (marked *no date*) can be read, but not with `ctx.events`, and the look-ahead check can't judge them: the verdict ends in "look-ahead not ruled out". Join them to a table that has one.

`security_id` (like `AAPL@2004-01-02`) is what `p.ids` lists, column by column. SEC tables have `cik`, a text of ten digits; `p.cik` gives each stock's latest CIK, `clean/sec/security_ciks.parquet` the CIK of each period. `ctx.events` gives the stock's column where the table has a `security_id`.

### Prices and trading

| Table | Rows and columns | Date |
|---|---|---|
| `clean/bars/YEAR/part-0.parquet` | daily bars: `date, security_id, ticker, open, high, low, close, close_clean, vwap, volume, transactions, dollar_volume, split_factor, dividend, ret, ret_price, ret_suspect, bad_close, tr_index`. `p` holds the same, ready to use | `date`: usable the session after |
| `clean/price_events.parquet` | splits, dividends and repaired prices: `security_id, prev_close, close, split_factor, bad_close, ret_suspect, identity_break, ret` | `date`: usable the session after |
| `clean/delistings.parquet` | `security_id, last_date, last_close, ret_5, ret_60, class, reason, dlret` | `first_missing` |
| `clean/intraday/daily_features.parquet` | one row per stock and session from minute bars: whole day (`open, high, low, close, volume, vwap, trades, close_auction, close_auction_volume, vwap_last30, volume_last30, share_last30, pre_volume, post_volume, overnight_volume`), first half hour (`ret_first30`), until 15:30 (`last_1530, high_1530, low_1530, volume_1530, trades_1530, vwap_1530`) | `session_date`: `_1530`, `ret_first30` and `pre_volume` the same day, the rest the session after |
| `clean/intraday/premarket/YEAR.parquet` | the trades from 04:00 and before 09:25: `last_0925, high_0925, low_0925, vwap_0925, volume_0925, trades_0925, n_minutes_0925`. Easier: `ctx.snap("last_0925")` | `session_date`, the same day in both kinds |
| `clean/intraday/preclose/YEAR.parquet` | the session from 9:30 and before 15:45 (12:45 on half days): `last_1545, high_1545, low_1545, vwap_1545, volume_1545, trades_1545, n_minutes_1545`. Easier: `ctx.snap("last_1545")` | `session_date`, the same day at the close |
| `clean/intraday/trades/parts*/*/*.parquet` | order flow and auctions: `open_auction_price, open_auction_volume, close_auction_price, close_auction_volume, close_auction_share, ofi_tick, retail_oib, retail_buy_volume, retail_sell_volume, trf_volume_share, block_volume_share, odd_lot_volume_share, mean_trade_size`, some also with `_1530` or `_first30` | `known` is the session after `session_date`; `_1530`, `_first30` and the opening auction may be used on `session_date` |
| `clean/intraday/trade_buckets/parts*/YEAR/*.parquet` (from 2011), `clean/intraday/retail_prints/parts*/YEAR/*.parquet` (from 2012) | the same per five minutes: `bucket` 0 is 9:30 to 9:35, -1 before the open, 78 after the close; `volume, first, high, low, last, vwap, buy_vol, sell_vol, odd_*, block_*, retail_*, trf_vol` | `session_date`: `ctx.events` gives the session after. By 15:45 of the day itself: `bucket` up to 74, on half days up to 38, read by hand |
| `clean/intraday/quote_spreads_u2000.parquet` | quoted and effective half spreads by `bucket`: `quoted_hs_bps, eff_hs_bps, bid_depth, ask_depth`; ends on 2023-12-13 | `session_date`: the session after |
| `raw/dividends.parquet` | `ticker, declaration_date, ex_dividend_date, record_date, pay_date, cash_amount, frequency, distribution_type` (dates are texts) | `declaration_date`: usable the day after. 16% of the dividends of 2012-2021 have none: leave them out, or use them from the ex-date on |

### Names

| Table | Rows and columns | Date |
|---|---|---|
| `universe/top2000.parquet` | the members month by month: `formation_date, effective_start, effective_end, security_id, ticker, cik, sic_code, adv, rank, member`. `p` knows them already | `formation_date` |
| `clean/security_master.parquet`, `clean/ticker_map.parquet` | `security_id, ticker, name, cik, primary_exchange, type`; which ticker when (`start_date, end_date`) | identities as they are known today. Don't make a signal of last dates and counts |
| `clean/sec/security_ciks.parquet`, `clean/sec/cusip_map.parquet` | CIK and CUSIP of a security, with periods (`first`, `last`) | the same. `filer_since` is hindsight: the first filing under a CIK as the list of today has it. Don't use it |

### Company numbers

| Table | Rows and columns | Date |
|---|---|---|
| `clean/sec/fundamentals.parquet`, `fundamentals_ext.parquet` | `cik, item, end, value, filed, avail`; items like `revenue_q`, `net_income_ttm`, `assets`, `tax_expense_q`. Easier: `ctx.fund("...")` | `avail` |
| `clean/sec/facts.parquet`, `facts_ext.parquet` | the reported numbers behind them: `cik, item, tag, start, end, val, form, accn, filed` | `filed`, or the day after when accepted from 15:45 on (`accepted` in `filings.parquet`, by `accn`) |
| `clean/sec/fsds/segments.parquet` | numbers by business, region and product: `cik, accn, item, end, qtrs, axis, member, value` | `known` |
| `clean/sec/fsds/class_shares.parquet`, `class_map.parquet` | shares by class | `known` |
| `clean/benzinga/earnings.parquet` | releases and consensus from 2010: `security_id, date, time, announced_at, fiscal_year, fiscal_period, actual_eps, estimated_eps, previous_eps, eps_surprise_percent, actual_revenue, estimated_revenue, eps_method, updated_after_days`. The `_raw` EPS are in the shares of that day, the others adjusted for later splits | `known_best` (it corrects `known`). `sec_eps` came later and has no date. On consensus see [The time rule](#the-time-rule) |

### Filings and events

| Table | Rows and columns | Date |
|---|---|---|
| `clean/sec/filings.parquet` | every filing: `cik, accn, form, items, filed, report, accepted` | `accepted` before 15:45 of the day, else the day after |
| `clean/sec/events.parquet` | `security_id, cik, event_type, form, item, event_date, role, counterparty, detail`; the types are [below](#the-types-in-eventsparquet) | `known`. Rows of type `ipo` carry the first trading day; about 100 of the 1,634 of type `lockup_expiry` have a `known` up to three days before their prospectus was public: use these rows from the day after `filed`, if that is later |
| `clean/sec/events_sp500.parquet` | additions and deletions: `security_id, action, announced, effective, reason` | `known`; `trade_day` and its columns only after that day |
| `clean/sec/events_ipos.parquet` | `security_id, first_date, kind` (IPO, spin-off ...); ends in December 2022. **Made with hindsight:** only companies that joined our universe at some time, so don't test new listings, lock-up ends or spin-offs on it | `first_date` |
| `clean/sec/merger_terms.parquet` | from 2012, ends in December 2021: `security_id, target, acquirer, consideration, cash_per_share, exchange_ratio, premium_pct, expected_close` | `known` |
| `clean/sec/text/features.parquet` | words and tone of 10-K, 10-Q and 8-K exhibits by `section`: `n_words, lm_negative, lm_positive, lm_uncertainty, cos_prev, jac_prev, dlog_words, tone`; the texts are in `text/sections/year=YEAR/` | `known` |
| `clean/sec/text/release_lines/YEAR.parquet` | lines of the tables in earnings releases as printed, two numbers a row: `cik, item, table, label, value, prior, unit, quarters, period, prior_period, checked`; read them with `released` | `known` |
| `clean/sec/text/major_customers.parquet` | `cik, fiscal_year, customer, pct, sentence` | `known` |

#### The types in `events.parquet`

- **8-K by item**: `8k_1.01` agreement signed, `1.02` ended, `1.03` bankruptcy, `1.04` mine safety, `1.05` cyber incident, `2.01` purchase or sale done, `2.03` new debt, `2.04` debt due early, `2.05` restructuring, `2.06` impairment, `3.01` listing at risk, `3.02` shares sold privately, `3.03` rights of holders changed, `4.01` auditor changed, `4.02` old accounts not to be trusted, `5.01` new control, `5.02` directors and officers, `5.03` bylaws, `5.04` blackout of a pension plan, `5.05` code of ethics, `5.06` shell company, `5.07` votes, `5.08` nominations, `7.01` and `8.01` other news.
- **There is no `8k_2.02` (results of the quarter) and no `8k_9.01` (exhibits)** in it. A release that came with item 2.02 alone has no row, so "no 8-K" still holds most stocks that have just reported. Take the releases from `clean/benzinga/earnings.parquet`, or the items themselves from `filings.parquet` (`form` `8-K`, column `items`).
- **Selling shares**: `registration`, `shelf_registration`, `offering`, `resale_offering`, `form_144`. **New companies**: `ipo_registration`, `ipo`, `lockup_expiry`, `spinoff_registration`, `spinoff_listing`. **Takeovers and votes**: `merger_communication`, `merger_registration`, `merger_proxy`, `tender_offer_third_party`, `tender_offer_response`, `tender_offer_issuer` (a company for its own shares), `going_private`, `proxy_fight`. **Holders**: `stake_13d`, `stake_13g`. **Trouble**: `late_filing`, `periodic_amendment`, `delisting`, `deregistration`.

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
| `clean/finra/ats_weekly.parquet` | dark-pool volume, from the end of 2021: two years are little for a test | `known` |

### News and links between firms

| Table | Rows and columns | Date |
|---|---|---|
| `clean/benzinga/news.parquet`, `news_tickers.parquet` | from 2009: `id, published, title, teaser, channels, tags, tickers, n_tickers, body_len`; by stock `id, security_id, n_tickers`. Texts: `news_body/YEAR.parquet` by `id` | `known`. `last_updated` is the last edit, not known then |
| `clean/news/massive_articles.parquet`, `massive_article_tickers.parquet` | from mid-2016: `id, publisher, title, description, keywords`; by stock `security_id, sentiment` | `known` |
| `clean/links/edges_*.parquet` | pairs of stocks `src_id, dst_id, weight, period, rank`: `customer` (supplier to customer), `tnic3` and `fic` (similar products), `tenk` (similar reports), `sic`, `own13f` (same owners), `news_bz` and `news_massive` (named together). `fic` ends in July 2016, `tnic3` has its last links in July 2023 | `known` |

### Economy and other sources

| Table | Rows and columns | Date |
|---|---|---|
| `clean/macro/vintages.parquet` | FRED series as first published and as revised: `series_id, date, value, known, known_end`. `ctx.macro(series_id)` picks the right version for your kind | `known` to `known_end`. For rows with `backfill`, `known_est` is an estimate, and the value a revised one |
| `clean/macro/series.parquet` | the list of series: `series_id, title, theme, units, frequency` | today's list |
| `clean/macro/cboe.parquet`, `cboe_putcall.parquet`, `surveys.parquet` | VIX and its relatives; put/call volumes (they end on 2019-10-04); GDPNow, SPF, SCE | `known` |
| `clean/macro/fomc.parquet`, `releases.parquet` | calendars, published ahead: `statement_date`, `minutes_released`; `release, date, time_et` | the date is known weeks before; what is decided or released at 14:00 is not known at 09:25 |
| `clean/alt/patents/weekly.parquet`, `patent_firms.parquet` | grants by stock: `patents, claims, xi_real` | `known`; `xi_*` the session after `xi_known`; `cites_total` is today's |
| `clean/alt/fda/*.parquet` | `approvals`, `crls`, `recalls`, `device_510k`, `device_pma`, `faers_quarterly` | `known`; `status` and `termination_date` of recalls are today's |
| `clean/alt/trials/events.parquet`, `studies.parquet` | clinical trials | `known`; the day after `first_post_date`. Most other columns are today's, see [The time rule](#the-time-rule) |
| `clean/alt/gov/*.parquet` | `congress_trades` (from 2014), `dod_contracts` (ends in December 2021), `usaspending_actions` (ends in early 2022), `lobbying`, `committee_membership`, `vv_votes` | `known` where the table has it, else *no date* |
| `clean/alt/wikipedia/pageviews.parquet` | `security_id, date, views, views_desktop` | `known`; `known_lag2` is a day more careful |
| `clean/alt/bea/io_links.parquet` | which industry buys from which: `supplier, customer, supplier_share, customer_share` | `known_est` |

Every table ends with 2023 for you: by the date in the last column, or else by the day a row happened or began. What a table says about the time after is emptied (the end of a period that was still open, today's status). Files with `_before_`, `holdout` (but for `parts_holdout`, whose years 2022 and 2023 you may read) or a year after 2023 in the name, manifests and `stage` folders are refused. `raw/` holds what the clean tables are made from, mostly without a date of knowledge; `raw/minute` has 2012-2021 only.

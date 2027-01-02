# Two kinds of daily alphas: closing auction and opening auction

Owner's wish (2027-01-01): daily alphas are searched on **2012-2023** and held against
**2024-2026** afterwards. There are two kinds. One trades every closing auction, the other every
opening auction. Each has one series per day, always at the same time of day.

| | `at="close"` | `at="open"` |
|---|---|---|
| decided | 15:45 of day t (12:45 on half days) | 09:25 of day t |
| traded | closing auction of t | opening auction of t |
| earns | close t to close t+1 | open t to open t+1 |
| may use of day t | 15:45 snapshot, open, `r_on`, what was public by 15:45 | 09:25 snapshot, what was public by 09:25 |
| full days | through t-1 | through t-1 |

**Why 15:45.** Orders for the closing auction must be in before 15:50; five minutes are left to calculate
and send. Until 2027 everything decided at 15:30, and everything outside the lab still does: the
`known` columns of the tables (`nyse_calendar`), `research/snapshot.py`, the evaluator's own exposures, the
intraday project and live trading. In the quarter of an hour (2012-2023) come 0.8% of the articles, 0.6%
of the 8-Ks, 0.2% of the earnings releases and 1.6% of the 10-Ks and 10-Qs, and 6% of the session's
volume; the price of 15:45 is 17 bp from the close (median), that of 15:30 22 bp.

## Words used in the code

- `Alpha.at` is `"close"` (default) or `"open"`. `@alpha(..., at="both")` makes two alphas from one
  function: `lab_x` (close) and `lab_x__open`. The function sees `ctx.at`.
- **Row t of a score is the decision of day t in both kinds**, and the weights of row t earn
  `ret[t+1]` of the *trading panel*. For `close` that is the panel itself. For `open` it is
  `opening.trading_panel(p)`: same dates, ids, members and prices, but `ret` is open to open.
- What an idea reads is always the ordinary panel `p`; only the evaluation uses the trading panel.

## Parts and their interface

**A. `veyra.research.opening`** (data)
- `trading_panel(p) -> Panel`: `ret[t]` = total return from the opening auction of t-1 to that of t.
  Built from a total-return index at the open, `log O[t] = logp[t] + log(oa[t] / close[t])`. `oa` is the
  listing exchange's opening auction price (`open_auction_price` of the trade tables), else the
  daily open. Dead and delisted stocks end as in `p.ret` (no delisting return is lost or counted
  twice), a day without a trade carries the last index on.
- `snapshot_arrays(p) -> Mapping[str, (T, N)]`: `last_0925, high_0925, low_0925, vwap_0925, volume_0925,
  trades_0925, n_minutes_0925` from the minute bars that start from 04:00 and before 09:25, and
  `r_0925` (close t-1 to 09:25 of t, with splits and dividends), `logp_0925`. NaN without a trade.
  `etf_series(name, ticker)` as in `snapshot`.
- `engine(p, ctx, cost_model, window, threads)`: the `fast_eval.Engine` of open alphas; must equal
  the slow `evaluate` on the trading panel. Style and volatility exposures come from the ordinary
  panel through t-1.

**B. `alphas/base.py`, `leak.py`, `real_leak.py`, `timing.py`** (what is known when)
- **The hour.** `timing` knows three decisions: `"open"` (09:25), `"close"` (15:45, from `preclose.BEFORE_CLOSE`) and
  `"close_1530"`. `Ctx.decides` says which one a context is for: the lab's has `on_time = True` and decides at
  15:45, any other at 15:30 as ever. `real_leak` goes by the context it is given.
- `Ctx.at`; `ctx.view(at)` gives the same context (same cache, no copy of arrays) for the other kind.
- `ctx.snap("last_1545")` and the like (`research/closing.py`, from `intraday/preclose.py`); those of 15:30 stay.
- In the open kind `ctx.r_1530, last_1530, q_1530, logp_1530, r_id_1530, mcap_1530, snap("..1530")`, `snap("..1545")`
  raise an error that says why. `ctx.snap("last_0925")` etc. work in both kinds.
- For ideas written once for both: `ctx.r_now`, `ctx.logp_now`, `ctx.mcap_now` (15:45 or 09:25; at
  09:25 a stock without a trade before the open counts as unchanged: `r_now` = 0 except for what
  a split or dividend does).
- `ctx.row_of(known, stamp=None)`: the first row whose decision may use an event. `close`: the first
  session on or after `known`, or the day of `stamp` when it came out between 15:30 and 15:45. `open`: that session when `stamp` (UTC) is before its 09:25, else the
  next one. `timing` holds, per table, which column is the stamp, and which tables are out the evening
  before, so `ctx.events(path)` can give a frame with the row in `_t`.
- `leak.check_alpha(run, same_day=...)` and `real_leak.check` take the kind from `alpha.at`. At
  `open`, row c of every full-day field is moved, `open` and `r_on` too, and the tables are cut at 09:25.

**C. `veyra.lab`** (the service)
- Window `is` (2012-01-03 to 2023-12-31); `LAST` = 2023-12-31; 2024-2026 stays shut.
- Every test has its `at`; search, top, count, show and the nearest alphas know it. Nearest compares
  within a kind and names the other kind's twin. One luck bar over all tests.
- `veyra lab holdout TEST...`: the run on 2024-2026 for chosen tests, only by whoever runs the
  PC, never inside the service; each is written in `docs/alpha_research/holdout_log.md`.

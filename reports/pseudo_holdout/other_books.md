# Books that need no auction dataset on the pseudo-holdout (2020-2021)

**Books:** L1 + L2 (C2' / C1' liquidity fades, with C2 / C1 for reference), A6 (big-day SPY momentum) + A7 (close seasonality), N5 (J-C confirmed, held to the close, with all J-C to the close), N6 (earnings open book, to the next close).

**One frozen run each, 2026-12-14 02:10-02:23 UTC.** Every run is logged once in [`reports/pseudo_holdout_log.md`](../pseudo_holdout_log.md) (`L1_L2_liq_fades`, `A6_A7_spy_momentum_close_seasonality`, `N5_jc_confirmed_moc`, `N6_earnings_open_book`). The engine runs are logged with `window="ph"` in `data/research/intraday/ph/runs.parquet`, apart from the in-sample trials.

**Code identity.** All four runs logged `8a9eeae+dirty:617c9723`. The exact source of each run (the `git diff HEAD -- src` plus the full text of the untracked files under `src`) is in [`code/<book>.diff`](code/). Note: `ph.commit()` hashes the tracked diff and the *names* of untracked files, not their contents. Other agents' untracked modules changed between runs under the same tag, so the `.diff` files are the authoritative record.

**Code.**
- New module `src/veyra/research/intraday/ph_other_books.py`: one function per book, each with a `window` argument (`"is"` by default; `"ph"` needs `allow_ph=True`). The archived drivers it replaces are named in its docstring.
- Additive `window` arguments in three shared modules:
  - `r2_sharpen._year_items` / `overextension_r2`: the news filter reads items to the window end, not 2019;
  - `r2_sharpen.jc_events`: a window and an explicit PH log path;
  - `r2_sharpen.minute_close_trades`: window-bounded; in the PH, SPY's close comes from `minute_events.official_prints` (trade summary) instead of the auction dataset;
  - `news.backtest`: `window` / `allow_ph`, PH trade logs under the PH root, PH runs logged as PH;
  - `news.build`: refuses 2022 and refuses to write PH years into the in-sample cache;
  - `eod._vix_prev`: never loads VIX rows from 2022 on.
- In-sample defaults are unchanged; the in-sample checks below were run with the ported code.
- Tests: `tests/test_ph_other_books.py`.

**Reading rule (fixed in advance, same as the ix run).**
- Gross bp per trade on the PH ≥ ½ of in-sample: **held up**.
- Positive but below that: **faded**.
- ≤ 0: **flipped**.

Gross comes first. Net uses the quote cost model (the in-sample default). Positions are $25k a trade. t is the engine's day-clustered t, computed from per-session mean gross. Nothing was re-tuned and no variant was added after the results were seen.

## In-sample reproduction (ported code, window="is")

| book | finalists.md | ported code, IS | verdict |
|---|---|---|---|
| L1 C2' | 35.7 (7.4), net 26.7, 2.71/day | **35.64 (7.43)**, net 26.55, 2.71/day, 5,461 trades | see note 1 |
| L2 C1' | 18.3 (8.0), net 11.5, 8.12/day | **18.30 (7.97)**, net 11.44, 8.12/day, 16,333 trades | see note 1 |
| ref C2 | 34.1 / 25.0 | 34.03 (6.25), net 24.90, 4,929 trades | see note 1 |
| ref C1 | 17.4 / 10.6 (`summary.md`) | 17.41 (6.87), net 10.53, 15,178 trades | see note 1 |
| A6 SPY momentum | 6.3 (3.9), net 4.7, 0.16/day | **6.24 (3.87)**, net 4.65, 316 trades | see note 2 |
| A7 close seasonality | 5.7 (15.0), net 0.0, 6.1/day | **5.72 (15.02)**, net 0.02, 12,324 trades | exact (`recost.py`: 5.72 / 0.02, 12,324) |
| N5 J-C confirmed to MOC | 32.2 (3.5), net 25.2, 0.73/day | **32.16 (3.50)**, net 25.20, 1,477 trades | exact |
| N5 variant: all J-C to MOC | 13.4 (5.48), net 6.5 | **13.37 (5.48)**, net 6.48, 9,095 trades | exact |
| N6 earnings open book, next close | 28.1 (4.0), net 19.1, 5.3/day | **28.09 (3.98)**, net 19.08, 10,572 trades | exact (`recost.py`) |

**1. L1/L2: exact once the MOC cut-off default is matched.**
- The C1'/C2' rows in `finalists.md` come from `r2_sharpen.md`, run before `close_exit="auto"` became the default. `r2_sharpen.md` says so: the rows "inherit the liq books' exposure (about 0.5% of trades late)".
- With `close_exit="moc"`, the ported C1' matches the archived trade log (`r2_sharpen/i4_e2e.pkl`) trade for trade: 16,333 trades, gross identical, cost within 3e-17. That gives 18.32 (7.98), net 11.48.
- C2' with `"moc"` gives 35.69 (7.43), cost 9.06, net 26.63. `r2_sharpen.md` prints cost 9.0 and net 26.7. Gross minus that cost would be 26.69, so the printed cost was probably rounded before the subtraction. The gross, t, count and by-year figures all match.
- The PH uses the current default `"auto"`. That is what `finalists.md` says its numbers include, and the PH was run with it. The in-sample reference for the reading is therefore the `"auto"` row above. It differs from `"moc"` by ≤ 0.05 bp gross.

**2. A6: same trades; the gap is a data rebuild.**
- A6 was run (2026-12-13 02:15 UTC) before bars5 v2 was rebuilt (22:47 the same evening, New York time). v2 builds bucket VWAPs from `bars.minute_price()`.
- The ported code selects the same 316 days, with identical costs. 83 days have a slightly different 15:30-15:35 SPY VWAP, worth +0.026 bp a trade on average. The rest of the 6.27 vs 6.24 gap is rounding.
- A7 was re-run on v2 bars (`recost.py`) and matches exactly.
- I treated the A6 gap as a stale in-sample number, not a code discrepancy. I ran the PH on v2 bars, and the reading uses 6.24 as the in-sample reference. If the owner wants strict digit-for-digit reproduction, A6 is the one book where that did not hold (6.24 shows as 6.2, not 6.3).

**Slice test of the PH J-C event rebuild.**
- On March 2016, `jev_events` + `minute_events.run(MSpec(1, 3, 60))` reproduce the archived `jev_news/trades_d1_w3_h60.parquet`: the same (article, security) set and identical gross.
- This is pinned in `test_jc_event_rebuild_reproduces_the_in_sample_log_on_a_month`.

## Gross (first)

| book | IS gross bp (t) | IS trades/day | **PH gross bp (t)** | PH trades | PH trades/day | PH 2020 gross (t), n | PH 2021 gross (t), n | PH / IS | reading |
|---|---|---|---|---|---|---|---|---|---|
| **L1 C2'** | 35.64 (7.43) | 2.71 | **35.23 (1.22)** | 3,610 | 7.15 | 24.64 (2.03), 2,519 | 59.69 (−0.21), 1,091 | 0.99 | held up |
| **L2 C1'** | 18.30 (7.97) | 8.12 | **22.46 (1.61)** | 6,123 | 12.12 | 12.73 (2.39), 4,072 | 41.78 (0.01), 2,051 | 1.23 | held up |
| ref C2 | 34.03 (6.25) | 2.45 | 35.75 (1.09) | 2,967 | 5.88 | 20.05 (0.73), 2,106 | 74.17 (0.81), 861 | 1.05 | held up |
| ref C1 | 17.41 (6.87) | 7.54 | 22.04 (1.58) | 5,248 | 10.39 | 9.00 (1.26), 3,514 | 48.45 (0.96), 1,734 | 1.27 | held up |
| **A6** SPY momentum | 6.24 (3.87) | 0.16 | **−0.51 (−0.08)** | 151 | 0.30 | 3.88 (0.41), 101 | −9.37 (−2.60), 50 | < 0 | **flipped** |
| **A7** close seasonality | 5.72 (15.02) | 6.13 | **6.97 (6.12)** | 2,846 | 5.64 | 6.65 (3.78), 1,194 | 7.19 (5.81), 1,652 | 1.22 | held up |
| **N5** J-C confirmed to MOC | 32.16 (3.50) | 0.73 | **16.54 (1.52)** | 216 | 0.43 | −17.35 (0.17), 118 | 57.35 (2.05), 98 | 0.51 | held up (at the line) |
| N5 variant: all J-C to MOC | 13.37 (5.48) | 4.52 | 17.08 (2.39) | 1,787 | 3.54 | 19.24 (1.75), 986 | 14.42 (1.64), 801 | 1.28 | held up |
| **N6** earnings open book | 28.09 (3.98) | 5.25 | **27.79 (1.81)** | 2,525 | 5.00 | 48.77 (1.73), 1,268 | 6.63 (0.86), 1,257 | 0.99 | held up |

## Net (quote cost model), costs and Sharpe

| book | IS cost / net bp | **PH cost / net bp** | PH 2020 net | PH 2021 net | IS Sharpe gross / net | PH Sharpe gross / net |
|---|---|---|---|---|---|---|
| L1 C2' | 9.09 / 26.55 | 9.97 / **25.26** | 14.30 | 50.57 | 1.51 / 1.13 | 0.66 / 0.48 |
| L2 C1' | 6.86 / 11.44 | 8.45 / **14.01** | 3.83 | 34.23 | 1.91 / 1.20 | 0.64 / 0.41 |
| ref C2 | 9.13 / 24.90 | 10.13 / 25.62 | 9.56 | 64.92 | 1.40 / 1.04 | 0.63 / 0.46 |
| ref C1 | 6.88 / 10.53 | 8.52 / 13.51 | 0.02 | 40.87 | 1.81 / 1.10 | 0.61 / 0.38 |
| A6 | 1.59 / 4.65 | 1.59 / **−2.10** | 2.16 | −10.71 | 1.35 / 1.01 | −0.06 / −0.23 |
| A7 | 5.70 / 0.02 | 6.74 / **0.23** | −1.11 | 1.19 | 6.57 / 0.02 | 4.43 / 0.14 |
| N5 confirmed | 6.96 / 25.20 | 6.90 / **9.64** | −24.62 | 50.89 | 1.25 / 0.98 | 0.54 / 0.31 |
| N5 all J-C | 6.89 / 6.48 | 7.51 / 9.57 | 10.99 | 7.83 | 1.98 / 0.96 | 1.56 / 0.88 |
| N6 | 9.01 / 19.08 | 11.92 / **15.88** | 35.96 | −4.39 | 2.33 / 1.61 | 1.91 / 1.12 |

**A6 + A7 as one book.** This is the daily sum of the two books' P&L over every session, as `ph_plan.md` describes.
- In-sample: Sharpe gross 6.70, net 0.16.
- PH: Sharpe gross 4.15, net 0.07 (2020: 3.06 / −0.40; 2021: 5.77 / 0.73).
- A7 carries it: it has about 19 times A6's trades.

## Reading (neutral; nothing re-tuned)

**L1/L2 (C2', C1'): held up on gross per trade, but the P&L sits on a handful of stress days.**
- Gross per trade matched or beat in-sample: C2' 35.2 vs 35.6 bp, C1' 22.5 vs 18.3. The 2018-19 decay did not continue.
- Net is 25.3 and 14.0 bp, although costs rose by 0.9-1.6 bp.
- **The evidence is much weaker than the per-trade numbers suggest.**
  - The t-stats are 1.2 and 1.6.
  - The ten best sessions make 189% (C2') and 199% (C1') of total gross, so the remaining sessions lose in aggregate.
  - 2020-03-12 alone has 666 C2' trades (726 for C1'). Other big days: 2020-03-19, 2020-02-27, 2021-01-27, 2021-02-23 and 2021-03-05.
  - In 2021, C2' makes +59.7 bp per trade but −3.6 bp per session on a day-weighted basis (t −0.21): the engine flags the sign disagreement. C1' 2021 is +41.8 per trade and +0.1 day-weighted.
  - Trade counts ran at 2.6× (C2') and 1.5× (C1') the in-sample rate. The σ ≥ 1.8% filter admits much of the universe in a high-volatility year.
- C1' and C2' beat their plain parents (C1 and C2) less clearly than in-sample:
  - C1' vs C1: 22.5 vs 22.0;
  - C2' vs C2: 35.2 vs 35.8.

**A6 SPY momentum: flipped.**
- −0.5 bp per trade (t −0.1), 151 trade days (40% of 2020 sessions met the 1% threshold, against 16% in-sample).
- It made money only in March 2020: 21 days at +39.9 bp.
- Every other month is mostly negative, and 2021 is −9.4 bp (t −2.6).
- In-sample, 2019 was already −1.7.

**A7 close seasonality: held up.**
- 6.97 bp per trade (t 6.1) against 5.72, positive in both years (6.7 and 7.2).
- Net is about zero, as in-sample (0.23 vs 0.02). Cost rose from 5.70 to 6.74 bp.
- This is the cleanest result of the group: many trades, both years, the same sign, a gross at least as large as in-sample.
- The execution question (passive entry at 15:30) is unchanged.

**N5 J-C confirmed: held up, just at the line.**
- 16.5 bp per trade against 32.2 (ratio 0.51), t 1.5, only 216 trades.
- 2020 is negative per trade (−17.4) and 2021 strongly positive (+57.3, t 2.0). The engine flags 2020's per-trade and day-weighted gross as disagreeing in sign (day-weighted +5.4).
- The variant, all J-C held to MOC, did better relative to in-sample: 17.1 bp (t 2.4) against 13.4, positive in both years (19.2 and 14.4), net 9.6.
- On this evidence, the "confirmed" filter did not add to the parent on the PH: 16.5 against 17.1 for all J-C.

**N6 earnings open book: held up on the two-year average, decayed in 2021.**
- 27.8 bp per trade (t 1.8) against 28.1, net 15.9.
- The year split is uneven: 2020 48.8 (t 1.7), 2021 6.6 (t 0.9), net −4.4 in 2021.
- In-sample it decayed: 28-45 bp a year in 2012-17 (except 15 in 2014), then 11 and 17 in 2018-19. 2021 continues that path.
- The ten best sessions make 68% of gross.
- Cost rose from 9.0 to 11.9 bp a trade.

## Caveats

- **March 2020 costs.** The quote cost model is calibrated on 2012-19 NBBO (`costs.py`: cost ratio 0.95 on 2020-21 overall). Circuit-breaker days such as 2020-03-12 (666 C2' trades) carry many L1/L2 trades whose real spreads were likely wider than modelled. Gross is unaffected; net in 2020 is probably optimistic.
- **Jev soft look-ahead.**
  - L1/L2 define "no news" with Jev's article categories and materiality (`typesafe/jev-1.14`). N5's events and trade direction are Jev's.
  - The model was trained after 2021, so it may know 2020-21 outcomes. The anonymised text mitigates this but does not remove it. N5 is the most exposed, since Jev's direction is the signal.
  - N6 does not use Jev: its earnings events come from Benzinga's calendar and its signal from prices.
  - Coverage was checked before both Jev runs: 167,387 units in 2020-21, 0 unscored. An unscored article would count as "informative" and silently thin the L1/L2 filter.
- **N5 PH inputs.**
  - The J-C event log was rebuilt for 2020-21 under the PH root (`data/research/intraday/ph/jev_news/trades_d1_w3_h60.parquet`). Its h60 cost columns use today's default quote model; the in-sample log used bar costs. Only event selection matters for N5, and selection does not depend on cost.
  - In the PH, `minute_close_trades` takes SPY's close from the trade summary, not the auction dataset (which stops in 2019). That only affects its own gross column, not `m_z` or the final N5 numbers, which come from `minute_events.run_many`.
- **N6 PH inputs.**
  - `ix_news` was built for 2020-21 under `data/research/intraday/ph/ix_news/`. Earnings releases run 2019-12-01 to 2021-12-31, with reaction sessions capped before 2022.
  - The PH trade log is `ph/ix_news/trades/A__next_close.parquet`.
  - Trades on 2021-12-31 have no next close inside the window, so they are dropped (the last PH trade is 2021-12-21).
- **Boundary.**
  - A6 and A7 load 2019 bars only for warm-up: the previous close, and 40/60-session trailing means.
  - L1/L2 profiles use 2019 for warm-up.
  - Nothing dated 2022 or later was read: `ph.guard` / `ph.clip` apply on every path, and `bars.load_year` / `trades.scan` refuse 2022.
- **Not run.** The other SPY variants in `ix_eod/s_spy.py`, which call `.quantile()` over the loaded frame, were not run, per `ph_plan.md`.

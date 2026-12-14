# Pseudo-holdout: auction books (A1-A4, N7 + N8)

One frozen run each on the pseudo-holdout, 2020-01-02 .. 2021-12-31, on 2026-12-14 (UTC). The runs are logged in `reports/pseudo_holdout_log.md`.

- **Code:** `src/veyra/research/intraday/ph_auction_books.py`, with one function per book and one `window` argument.
- **Commit:** every run logged `8a9eeae+dirty:617c9723`. The code of each run is saved in `reports/pseudo_holdout/code/<book>.diff`: `git diff HEAD -- src` plus the untracked files under `src`, written just before the run.
- **2022+:** nothing dated 2022 or later was read.
- **Definitions:** every definition, threshold and cost model is the in-sample one. Nothing was estimated on 2020-21, and nothing was changed after the runs.

## Reading rule (fixed in advance)

- Gross comes first. Net uses the books' in-sample cost models:
  - 1 bp per auction side plus the SPY hedge;
  - for A2 and A4's VWAP exit, the quote-calibrated cost model.
- t is the day-clustered t of gross (per-session mean gross).
- **Held up:** PH gross per trade is at least ½ of in-sample.
- **Faded:** PH gross per trade is above 0 but below ½ of in-sample.
- **Flipped:** PH gross per trade is ≤ 0.

## Results

Cells are gross bp per trade (t), then net bp.

| book / variant | status | in-sample 2012-19 | trades/day IS | PH 2020-21 | trades (per day) PH | PH 2020 | PH 2021 | PH / IS gross | reading |
|---|---|---|---|---|---|---|---|---|---|
| **A3 auction composite B** (headline) | pre | 8.4 (8.1) / 6.4 | 38.0 | **4.8 (1.3) / 2.8** | 19,320 (38.3) | 1.8 (0.5) / -0.2, n 9,651 | 7.8 (1.2) / 5.8, n 9,669 | 0.57 | held up |
| A3 variant: tug of war A | pre | 7.2 (6.6) / 5.2 | 39.7 | **-3.8 (-0.9) / -5.8** | 20,079 (39.8) | -9.9 (-1.9) / -12.0, n 9,999 | 2.3 (0.3) / 0.3, n 10,080 | -0.53 | flipped |
| **A1 dividend pay date** (MOC eve -> pay-date MOO) | pre | 12.5 (8.2) / 8.5 | 1.71 | **11.7 (2.9) / 7.7** | 767 (1.52) | 7.6 (1.5) / 3.6, n 422 | 16.7 (3.5) / 12.7, n 345 | 0.93 | held up |
| **A2 S&P 500 deletions**, 15:30 -> MOC | pre | 40.7 (3.7) / 33.5 | 0.04 (77 trades) | **101.5 (0.1) / 92.9** | 18 (0.04) | -54.3 (-0.9) / -64.5, n 9 | 257.2 (4.4) / 250.2, n 9 | 2.49 | held up (see notes: 10 event days, no evidence either way) |
| **A4 LOO ladder** k = 2, exit 10:00-10:05 VWAP | pre | 11.3 (4.4) / 5.2 | 2.65 | **5.7 (0.3) / -1.6** | 4,368 (8.65) | 11.4 (-0.1) / 3.6, n 1,957 | 1.2 (0.5) / -5.7, n 2,411 | 0.51 | held up (at the threshold) |
| **N7 earnings gap \|z\| > 4**, MOO -> MOC (parent) | pre | 23.8 (3.8) / 21.2 | 4.20 | **23.9 (1.4) / 21.2** | 1,610 (3.19) | 17.6 (1.6) / 14.8, n 667 | 28.4 (0.2) / 25.7, n 943 | 1.00 | held up |
| **N8** = N7 with ≥ 30 pre-open trades | post hoc | 45.1 (5.8) / 42.3 | 2.49 | **24.4 (1.2) / 21.6** | 1,067 (2.11) | 26.4 (1.6) / 23.6, n 429 | 23.0 (0.1) / 20.2, n 638 | 0.54 | held up (at the threshold; no uplift over N7) |

Costs in the PH were 2.0 bp per trade for A3, 4.0 bp for A1 (overnight hold, SPY hedge), 8.6 bp for A2, 7.3 bp for A4 (6.1 bp in-sample), 2.7 bp for N7 and 2.8 bp for N8.

**Other PH statistics:**
- Gross and net Sharpe of the daily sum:

  | book | gross | net |
  |---|---|---|
  | A3 | 0.92 | 0.53 |
  | tug of war | -0.63 | -0.96 |
  | A1 | 1.76 | 1.16 |
  | A2 | 0.75 | 0.69 |
  | A4 | 0.75 | -0.21 |
  | N7 | 1.47 | 1.31 |
  | N8 | 1.11 | 0.98 |

- Hit rates: A3 0.53, A1 0.54, A2 0.72, A4 0.52, N7 0.53, N8 0.53.
- Share of trades above the participation cap: A3 14%, A1 1.4%, A2 0, A4 0.9%, N7 0.5%, N8 0.

## Reading

- **A3 composite B held up**, at 57% of its in-sample gross.
  - It earned little in 2020 (1.8 bp) and 7.8 bp in 2021.
  - The t is low (1.3) for a book of about 38 trades a day.
  - From the per-leg engine runs: the overnight leg made 6.0 bp (t 2.1) and the intraday leg 3.7 bp (t 0.5).
- **Tug of war A flipped** (-3.8 bp).
  - Its intraday leg lost 12.8 bp (t -1.8); its overnight leg made 5.2 bp.
  - The book's loss is in 2020 (-9.9 bp); 2021 was +2.3 bp.
- **A1 held up** at 93% of in-sample (t 2.9), with 2021 stronger than 2020.
  - In-sample, its gross had fallen every year to 3.5 bp in 2019, so the PH level is above the late in-sample years.
- **A2 meets the "held up" rule, but the sample is no evidence either way.**
  - There are 18 trades on 10 event days.
  - The trade-weighted mean (101 bp) comes from a few 2021 days. 2020 was negative (-54 bp, 9 trades).
  - The day-weighted mean is 7.4 bp, with t 0.07.
- **A4 is at the threshold** (5.7 against 11.3 in-sample, ratio 0.51).
  - The day-weighted gross is 1.5 bp and t is 0.3.
  - Net is negative (-1.6 bp).
  - It traded 3.3 times as often as in-sample (8.7 against 2.7 a day). That fits the heavier 2020-21 pre-market activity (the 500-share 09:20-09:26 condition), but this was not checked.
  - 2021 gross was 1.2 bp.
- **N7 held up** at its in-sample level (23.9 bp), but with t 1.4 (3.8 in-sample).
- **N8 (post hoc filter) is at the threshold.**
  - Its 24.4 bp is 54% of in-sample and about equal to its parent N7.
  - The in-sample uplift from requiring an active pre-open tape (45 against 24 bp) did not recur.
- **Overall:**
  - By the fixed rule, all books held up except tug of war A, which flipped.
  - A4 and N8 are within a few percent of the ½ line.
  - Every PH t is below 3 except A1's 2.9.

## Notes and anything unusual

- **March 2020.** This is a descriptive split of the same runs, not a cut.
  - In February-April 2020, N7 made -26 bp gross (231 trades) and N8 -17 bp (131 trades). Outside those months they made +32 and +30 bp.
  - A4's costs were 8.1 bp per trade in those months against 7.3 bp overall. The quote-calibrated half-spreads come from the 2012-19 calibration and do not model the March 2020 spreads (the ratio is 0.95 on 2020-21 per `costs.py`).
  - Auction legs are charged a flat 1 bp a side.
- **Boundary night (as planned, not changed).**
  - A3's overnight leg books MOC 2019-12-31 -> MOO 2020-01-02 to the PH: `trade_log` labels a trade by its exit session.
  - A1's `hold_log` labels by the entry session, so its 2019-12-31 entries are in neither window.
- **A2's `continues` flag** uses a close 5 sessions after the trade day, clipped at 2021-12-31. This is hindsight in form, as in-sample. The S&P change list is the 2026 Wikipedia snapshot, as in-sample.
- **No Jev or LLM inputs in these books**, so there is no LLM look-ahead.
- **Commit identity.** `ph.commit()` hashes `git diff HEAD -- src` plus the *names* of untracked files under `src`. The diff files therefore contain the full untracked sources.
  - The diffs include other agents' uncommitted edits in shared modules, made in parallel: `news.py`, `r2_edgar.py`, `r2_sharpen.py`, `eod.py`, `ph_news.py`, `ph_other_books.py`.
  - All five runs logged the same hash because no file under `src` changed between them.
  - After the runs, only one test mock changed (`tests/test_ix_auction.py`: the mock `log_run` accepts the new `window` keyword). No source file changed.

## In-sample reproduction (ported code, `window="is"`)

Every book reproduced `finalists.md` to the precision shown, before its PH run. Values are gross bp (t), then net bp.

| book | finalists.md | ported code |
|---|---|---|
| A3 composite B | 8.4 (8.1) / 6.4, 38/day | 8.418 (8.05) / 6.40, 38.0/day, 8/8 years + |
| tug of war A | 7.2 / 5.2 | 7.218 (6.56) / 5.20 |
| A1 | 12.5 (8.2) / 8.5, 2.8 per event day | 12.53 (8.16) / 8.53; 3,440 trades on about 153 event days a year |
| A2 | 40.7 (3.7) / 33.5, 6/8 | 40.72 (3.67) / 33.51, 77 trades, 6/8 |
| A4 | 11.3 (4.4) / 5.2, 2.7/day, 7/8 | 11.34 (4.41) / 5.22, 2.65/day, 7/8 |
| N7 | 23.8 (3.8) / 21.2, 4.2/day | 23.81 (3.83) / 21.18, 4.20/day |
| N8 | 45.1 (5.8) / 42.3, 2.49/day | 45.12 (5.85) / 42.31, 2.49/day |

Builder checks before the PH runs:

- **The PH builders' code paths reproduce the in-sample caches exactly on a slice.**
  - A4's `build_b5` rebuilt for 2018-19: every `b5_*` array is identical for 2019.
  - A4's monthly reductions: the PH 2019-07..12 months equal the in-sample months on every common security-session. That is 13.5 M cells with no mismatch.
  - N8's path builder for 2019 events, fed the in-memory `news.earnings_releases` frame: `p_n`, `p_px`, `h_px`, `c_px`, `t_r`, SPY points and `cv_dv` are identical for all 17,761 events. That frame equals the cached in-sample `earnings.parquet` (113,106 rows) on the columns used.
- **N8's path table with an empty open book** (as in the PH) gives the identical in-sample `c_tape30` set (5,005 trades).

## The PH auction dataset

**Build:**
- Location: `data/research/intraday/ph/auction/v2` (`_auction_data.root_for("ph")`).
- Built by `_auction_data.build_ph()` in 20 s.
- The marker `_READY` in that folder holds the build summary.

**Shape:**
- Rows: 1,008 sessions, 2018-01-02 .. 2021-12-31.
  - 503 rows come before 2020-01-02. That covers the 252-session look-backs, as 2010-11 do for the 2012 in-sample start.
  - No date is ≥ 2022.
- Columns: 1,297 securities that were universe members at any session in 2019-01-01 .. 2021-12-31.
  - That is the in-sample rule: members from Jan 1 of the year after the first row.
  - The brief said 2019-07. 2019-01 was used so that A1's 252-session trailing event pool for early 2020 contains every 2019 member's events.
  - The column set is a superset of the brief's range, and every 2020-21 member is a column (1,000 a session).
- Fields: the same 61 fields as the in-sample v2.

**Check against the in-sample dataset** on the 2018-19 overlap (503 sessions × 1,124 common securities):
- Every field and the SPY arrays are identical, with two exceptions:
  - `nw_on` row 0, which gathers the 15 days before the first row;
  - two DWDP cells (2019-04-02 and 2019-06-03) in `split`, `ret`, `r_on`, `r_on_a` and `pm_gap`. These come from the panel v6 spin-off fix, made after the in-sample dataset was built from panel v5.

**Guards (`_auction_data`):**
- `load(build_missing=True)` builds only the in-sample dataset and only into the in-sample root. A missing PH or other root raises.
- `build()` refuses:
  - non-in-sample parameters at the in-sample root;
  - any build reaching 2020 outside `data/research/intraday/ph`;
  - an in-sample build into the PH root;
  - anything reaching 2022.
- `load()` refuses a dataset whose meta or dates reach 2022.
- `load_window("ph", allow_ph=True)` requires the PH build to end 2021-12-31 and to have at least 253 sessions before 2020.

**Other PH inputs**, all under `data/research/intraday/ph/`:
- `r2_auction_orders/`: months 2019-07..2021-12, the arrays aligned to the PH dataset, and the `b5_*` arrays for 2019-2021.
- `r2_earnings/paths.parquet`: 37,798 bmo/amc events, reaction sessions 2020-01-02..2021-12-31, from `news.earnings_releases(2019-12-01, 2021-12-31)`.
- `runs.parquet`: the PH engine logs, `window="ph"`.

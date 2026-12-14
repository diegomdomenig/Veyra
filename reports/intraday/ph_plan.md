# Pseudo-holdout (2020-01-02 .. 2021-12-31) run plan for the finalists

Status: read-only mapping, 2026-12-13. Nothing was run or modified, and no 2020+ data file was opened. Coverage was checked only from code constants and directory/file names. The one exception is the Jev scoring log's per-year progress lines (`scratchpad/jev/full.log`).

Source: `reports/intraday/finalists.md`, which lists 14 books plus the 13 daily ix alphas. Line references are to the working tree at f2d1478 plus uncommitted changes.

## 0. Headline findings

1. **The in-sample entry points are not in the repo.**
   - Every intraday IS number came from scratch drivers in the session scratchpad: `C:\Users\diego\AppData\Local\Temp\claude\s\788439766341\scratchpad\{r2_edgar, r2_earnings, bundle_auction, r2_sharpen, bundle_events, jev, r2_flows, r2_auction_orders, ix_eod}\` and `recost.py`.
   - No alpha module has a `__main__` or a CLI hook.
   - A reboot or cleanup of the temp folder loses the exact reproduction recipes.
   - **Step 0 is to copy them into the repo** (e.g. `src/veyra/research/intraday/ph/drivers/`) and turn them into one function per finalist.
2. **Nothing in any finalist is a pooled fit over the run window.**
   - Thresholds are code constants: z = 2/3/4, σ ≥ 1.8%, ≥ 30 pre-open trades, k = 2, |SPY| ≥ 1%, `min_cons`/`min_amu`, conf ≥ 0.8.
   - Tails and quantiles are per-day cross-sections or trailing windows: A3 1% tails; A1 `pit_top` is a trailing 252-session quantile.
   - Scales are trailing (63-, 60- and 21-session) and lagged.
   - So a 2020-21 run does not silently refit, **provided only the registered rule is run**. The other SPY variants in `ix_eod/s_spy.py` are the exception: they call `.quantile()` over the loaded frame (see section 4).
   - The fitted cost model (`intraday/costs.py:126-141`, quote calibration on 2012-19 NBBO) is hard-coded constants, so it is frozen.
3. **There are two real look-ahead traps in the shared plumbing, both in the daily ix path:**
   - `library.run(window="ph")` picks the best EWMA half-life on the PH window itself (`evaluate.py:266`), and `_log_ph` logs that number.
   - `write_tearsheet` overwrites the in-sample `reports/alphas/<name>.md` (`library.py:182`, `ALPHA_REPORTS`).
4. **The main blocker is data plumbing, not data.**
   - The auction dataset is hard-wired to 2010-2019 (`_auction_data.py:71`), with columns = 2011-19 members.
   - `auction.evaluate` raises for window != "is" (`auction.py:279-280`).
   - Many helpers hard-code `"is"` or `LAST/IS_END = 2019-12-31`.
   - Raw inputs for 2020-21 already exist:
     - bars5 `2011..2021`;
     - `raw/minute/2020-21` and `flat/2020-21`;
     - trades `parts/2020-21`;
     - `panel_v6_2021-12-31`;
     - `fund_v2_2021-12-31_2529`;
     - Jev v1 anon (2020 and 2021 scored, `full.log:271,310`; "done" at 358);
     - leadlag text and competitor graphs (to 2021-12);
     - Form 4 parquet (filtered to 2009-2021, `r2_edgar.py:547`);
     - 424B heads (2012-2021).
   - Missing raw data: only the **overnight 8-K bodies for 2020-21** (`data/raw/sec/eightk_overnight/8k/` has 2012-2019), needed by N10.
5. **Several silent-wrong failures happen if "ph" is just passed in.** They give empty or unfiltered books rather than errors; see section 4 (traps 1-8).

## 1. Summary table

Effort is engineer-hours after the shared changes (section 2), excluding build wall time. "Dataset" means the PH auction dataset (build B1).

| finalist (+ variants run alongside) | IS entry point (scratch driver -> module calls) | where IS is set | inputs missing for 2020-21 | frozen params (keep as constants, log them) | code change | effort |
|---|---|---|---|---|---|---|
| **N1** insider purchase, Form 4 overnight, MOO->MOC; variants: all / first2y / drop2s, k=0,1,3 (k=3 = "to d+3") | `r2_edgar/i11_build.py` (`Ctx()` -> `insider_buys()` -> `cx.place` -> `second_insider`, `drop_z` -> `OUT/i11_events.parquet`), then `i11_on.py`: `X.eval_overnight(cx, cx.to_signal(on), name, idea, {"variant":nm}, k)`. **k=0 must be added back to the loop** (the current script only has 1 and 3). | `IS_END` r2_edgar.py:57; `_sessions` uses `P.WINDOWS["is"]` (:154-156); `hold_log` -> `AU.trade_log` default "is" (:164); `Ctx` -> `AD.load()` v2; `panel_is()` (:230-266); `_run_logs` `_window_years("is")` (:293); `report_row` `n/8` (:509) | dataset only (Form 4 parquet covers it; `filed` year filter <= 2021 at :547 must stay) | `min_value=250k`, `min_cxo=100k`, CxO regex, 10b5-1 flag, 10%-owner fund drop (:531-575); first2y = 730 d; `second_insider` 7 d; `drop_z` w=5, < -2 on trailing `sig_cc`; `PRE_OPEN` 09:20, `MOC_LEAD` 10, `LAST_ENTRY` 30; `CM1` | `Ctx(window)` loads the PH dataset; thread `window` through `_sessions`, `hold_log`, `eval_overnight`, `_run_logs`, `report_row`; `panel_for(window)` replaces `panel_is()` | 3 h (with N2) |
| **N2** insider purchase in session, +1 min -> close; variants: first2y; +5 / +15 min decay | `r2_edgar/insess_1.py` (`run_to_close(I11+I12, log_run=False)` -> `X.subset(src=="i11" [& first2y])`); `i11_delay.py` (`delay=5, 15`, `pre=()`) | as N1, plus `_run_logs` years | none beyond the dataset (bars5 2020-21 exist) | as N1, plus `delay` | as N1, plus `run_to_close`/`pre_minutes` take `window` | (in N1) |
| **N3** J-B at the auctions, z2 and z3; plus round 1's 09:35 J-B (reference) | `r2_sharpen/i1.py`: `v=AU.View(); arrs=R.load_arrays(); a=R.overnight_articles(...); nd=R.name_days(a[2012..2019]); R.i1_signal(v, nd, arrs, z, sigma="cc")` -> `R.auction_trades(v, sig, "close")` -> `R.summarise(name, tl, R.in_sessions(v))`. 09:35: `scratchpad/jev/jev_recost.py` (`ME.run_many(a, [MSpec(5,3,360,quote)])` + gap z > 2, conf ≥ 0.8, not earnings) | `LAST` r2_sharpen.py:60 (via `jev_scores` :243); driver year filter; `auction_trades` `WINDOWS["is"]` (:357); `in_sessions` (:389); `build_premarket` raises > 2019 (:143,156) | dataset; pre-market arrays `r2_sharpen/pm_*.npy` (2011-19) | Jev conf 0.8, p_max 0.5; z = 2/3; `min_late_vol` 2000; 09:20/09:25 cuts; σ = trailing 63-d `sig_cc` | window in `jev_scores`, `overnight_articles`, `auction_trades`, `in_sessions`; `build_premarket(ad=, root=)` for the PH root; **do not reuse `jb_book`** (reads the IS cache `trades_open_d5_h360.parquet`). Port `jev_recost` with "ph". | 2.5 h |
| **N4** earnings-call reversal | `t = read(R.ROOT/"path_table.parquet")`; `R.evaluate_set(v, R.earnings_sets(t)["i16_call"], ..., R.CM1)`; `i16_call = call_disagree(t, 0.5, 1.0, 0.002)` (r2_earnings.py:382-392, 423-424). Builders: `build_paths()` (:222-257), `path_table(v)` + `path_class` (`scratch explore_path.py`) | `YEARS = range(2012,2020)` (:52, :200); `IX_NEWS` root (:199); `open_book_cells(news.IS_YEARS)` (:295-302); `evaluate_set` has no window (:400) | dataset; `ix_news/earnings.parquet` for 2020-21; `paths.parquet` 2020-21 (from raw minute, which exists) | windows: headline [t_r+5, t_r+30), call [t_r+90, t_r+120), pre-open [08:55, 09:25) (:55-57; the docstring at :12-14 is stale, so use the code); `frac 0.5`, `min_c 1`, `min_vol 0.002`; 8-K anchor -180..+30 / +30..+180; `t_r` clipped to 09:10 | `evaluate_set(window)`; `earnings_events(years, ix_root)`; `build_paths(years, root)`; `path_table(book=empty)` | 2.5 h (with N8 and N9) |
| **N7** earnings gap \|z\| > 4 MOO->MOC + **N8** with ≥ 30 pre-open trades | N7: `A.run_candidate(A.View(), "earnings_gap_z4")` (auction.py:641, 647-655 -> `cand_earnings_gap(v, z=4)`). N8: `R.evaluate_set(v, R.earnings_sets(t)["c_tape30"], "c_tape30", ..., R.CM1)` (r2_earnings.py:395-403, 430; `bundle_auction/baseline.py:75-77`) | `auction.evaluate` raises != "is" (:279-280); dataset dates; r2_earnings `YEARS` | dataset; N8 also `paths` (`p_n`) 2020-21 + `ix_news/earnings` PH | z = 4; σ = trailing 63-session `r_on_a`; `pm_gap` per-day median demean; `min_trades=30` (post hoc, frozen), `MIN_TRADES=3` | unlock `evaluate` for "ph" (guarded); `run_candidate(window)`; r2_earnings as N4. Keep the N8 definition as reported: C restricted to bmo/amc path events (:416, :430), not the dataset `po_n` alternative. | 1 h + (N4) |
| **N9** peer read-through, top-5 text peers + comp peers | `driver_sources.parquet = R.driver_sources(v, R.jev_scores(2011-12-01, 2019-12-31), z=4)`; `peers.pkl = R.peer_lists(v)`; `R.readthrough_trades(v, src, peers)[kind=="untyped"]` -> `evaluate_set` (`run_i18.py:16-30`) | hard-coded dates in the driver; `YEARS`; `peers.pkl` indexed to IS rows | dataset; nothing else (Jev v1 2020-21 scored; `graph_txt10.pkl` / `graph_comp.pkl` cover to 2021-12 point-in-time) | z = 4; `k_txt=5` + all comp; `beta=0.25`; `max_follow=0.5`; per-day median demean; own-release exclusion via `earn` | `jev_scores(2019-12-01, 2021-12-31)`; recompute `peer_lists(v_ph)`. **Fix the off-by-one**: last graph segment `row1` -> `len(v.dates)` (:940-941), otherwise 2021-12-31 is lost. | (in N4) |
| **N10** convertible day-0 short; variants: size ≥ 3% no buyback; killed reversal (k=5, start=close) | `r2_edgar/i14.py:5-35`: `offer_events.parquet[security=="convertible"]` ∪ Jev-typed 8-K units (`jev_cached("typed")`) -> `cx.place` -> first per CIK within 5 d -> `one_per_company` overnight -> `eval_overnight(...)` | as N1; `eightk_units(years=(2012,2019))` (:852); typed scoring on IS units only | **overnight 8-K bodies 2020-21** (not fetched); typed Jev scores 2020-21; in-session typed units 2020-21; dataset; `offer_events` (rebuild to be sure) | `_RX` cover regexes, 2,500-char window (:780-817); `typed_prefilter` (:1010-1022); 5-day dedup; size ≥ 0.03; buyback regex; Jev model pin `typesafe/jev-1.14` (jev.py:58) + `TYPED_QUESTIONS` (:963-994) | as N1; `eightk_units(years, cx)`; `market_cap_at` must use the dev panel (else every PH event gets the 2019-12-31 mcap, :1056-1065); Jev source `typed_ph` (do not append to `typed/anon`) | 3 h + fetch |
| **N5** J-C confirmed by > 2σ pre-move, +1 min -> MOC; variant: all J-C to MOC | `bundle_events/moc_rerun.py`: `ME.run_many(ev, [MSpec(1,3,exit="close",cost=quote,close_exit="auto")], "is")` -> `ME.subset(cell=="confirmed")`, events from `R.jc_events()` (`jev_news/trades_d1_w3_h60.parquet`), cell from `R.i3_cell()` (m_z > 2, :754) | `jc_events` LAST (:612); `minute_close_trades` LAST (:667) and SPY close from the dataset (:663) | PH J-C event set (`trades_d1_w3_h60` is IS-only); SPY close | conf 0.8; `JC_EXCLUDE`; m_z > 2; `_tod_sigma30` trailing 60-session RMS | rebuild the J-C events with `ME.run(..., MSpec(1,3,60), window="ph")` into the PH root; `jc_events(path, window)`; `minute_close_trades` window-bounded, with the SPY close from `ME.official_prints(b,"SPY")` | 1.5 h |
| **N6** earnings open book to next close | `scratchpad/recost.py`: `N.backtest({"A": N.earnings_open_book(N.opens_with_context())}, exits=("close","next_close"), log_runs=False, save=False, cost=CostModel("quote"))` | `news.IS_YEARS = range(2012,2020)` (news.py:75); `backtest` `_window_years("is")` (:914) | `ix_news/{opens,jumps,news}_2020/21`, `earnings.parquet` PH | big 8 / vol 6 / small 4; trailing 60-d median `zg`, 20-d `vs_open` | `backtest(window)`; trades dir as a parameter (IS logs feed `r2_sharpen.reference_books`); `news.build([2020,2021], root=PH)` | 1.5 h |
| **L1** C2' (σ ≥ 1.8%) + **L2** C1'; references C1, C2 | `r2_sharpen/i4_e2e.py`: `E.run(R.overextension_r2(2.0, 0.018 or None, "jev_wide", True), E.Spec(exit="close", cost=quote), p=P.cached())`; refs `liq.overextension(2.0[, min_sd=0.018])` | `E.run` default "is"; `_year_items` `hi = min(b.dates[-1], LAST)` (r2_sharpen.py:888) | none (bars5, Benzinga, Jev, `filings.parquet` all cover it) | z 2.0, σ ≥ 0.018, "jev_wide + no 8-K"; trailing `_risk`, 60-session slot profile | **fix `_year_items` LAST** (otherwise the no-news filter is empty and C1'/C2' silently become unfiltered); `E.run(window="ph")` | 0.5 h |
| **A1** dividend pay date (MOC eve -> pay-date MOO) | `r2_flows/m13.py:41` (`M13A_retail_q5_moc_moo_payday`) = `s = R.paydate_events(v).filter("top")` -> `R.hold_log(v, s["dec"], s["r_pay"], s["col"], 1, "close", "open")` -> `R.summarise(name, tl, R.is_sessions(v.dates), "M13", params)` | r2_flows `LAST` (:63, :536-538, :569); `is_sessions` (:86-88); `auction.hold_log` `WINDOWS["is"]` (auction.py:346) | dataset (≥ 252 sessions before 2020 for `pit_top`); `dividends.parquet` is a bulk file with no date filter, so it has the dates (and later years: keep the filter) | `pit_top` q = 0.8, window 252, min_n 200, retail = True (chosen IS: 12.5 vs 11.7); `max_abs 0.25` | `hold_log(window)`; `window_sessions`; `LAST` -> window end in `dividend_events` and `retail_share` | 1.5 h |
| **A2** S&P 500 deletions, 15:30 -> MOC | `r2_flows/m9a.py`: `R.sp500_events(v)` filtered `pit`, 2012-19, `add\|continues` -> `R.run_bucket(tbl, 71, ...)` (`E.run(..., "is")` hard-coded, r2_flows.py:155) -> `R.subset_result(base, deletes, "M9a_delete_1530_moc")` | driver years; `trade_day <= LAST` (:184); `run_bucket` "is" | dataset (row map, `continues`); `events_sp500.parquet` (Wikipedia snapshot 2026-12-10, runs to 2026: keep the cut) | deletions only; bucket 71; `continues` = close exists at r_td + 5 (hindsight in form, r2_flows.md:151) | `run_bucket(window)`; window cut instead of `LAST`; driver years 2020-21 | 1 h |
| **A3** auction composite B (1% tails) + tug of war A | `A.run_candidate(A.View(), "composite_1pct")` (`cut="safe"` default, auction.py:607); `run_candidate(v, "tug_of_war_1pct")` (:637) | `evaluate` raise (:279); `combine` "is" (:505); dataset dates | dataset | per-day 1% tails (`tails`, `min_names=50`, :97-111); ±1 weights, `min_parts` 3/2 (:617-619); `t_on` 252 lag 1, `mom` 231 lag 22, `sig_cc` 63 (all trailing) | `evaluate`/`combine`/`run_candidate(window)`; dataset must start ≥ 253 sessions before 2020 | 1 h |
| **A4** LOO ladder k = 2, exit 10:00-10:05 VWAP | `r2_auction_orders/s_m2.py:21`: `R.run_loo(R.Ctx(), 2.0, "vwap6")` (r2_auction_orders.py:899-935) | `FIRST, LAST = 2011-07-01, 2019-12-31` (:75); `build()` raises ≥ 2020 (:240; a test checks this); `_assemble_trades` (:312-315); `build_b5` `range(2011,2020)` (:636); `book`/`resummarise` `WINDOWS["is"]` (:691, :738) | dataset; `r2_auction_orders` monthly pre-market reductions 2019-07..2021-12; `b5_*` exit arrays (bars5 exists) | k = 2; robust scale d-60..d-1 (min 20); `pm_vol ≥ 500`; quote costs | `build(first, last, root)`, allowing ≥ 2020 only when root != ROOT (keeps the test); `build_b5` years from `ctx.dates`; `Ctx(window, root)` | 3 h + build |
| **A6** big-day SPY momentum + **A7** close seasonality | A6: `ix_eod/s_spy2.py:6`, `go("absrod_ge1pct", \|rod\| >= 0.01)` -> `eod.spy_timing(d, sign(rod), name, all_sessions)` on `sd = eod.spy_days(range(2012,2020))`. A7: `ix_eod/run_final.py cs_full`: `E.run(eod.close_seasonal_signal(), E.Spec(exit="close", hedge="SPY"), name="cs_full", p=P.cached())` | the years list; `E.run` default "is" | none (bars5, trade-summary closing prints, panel) | A6: absolute 1% (chosen among about 30 variants; run only this one). A7: `min_cons 0.2`, `min_amu 0.057` (IS whole-sample quantiles, hard-coded at eod.py:720, so frozen), per-day `frac 0.05`, trailing 40/5-session means, `LIQ_EDGES` | driver only: `spy_days([2019, 2020, 2021])` filtered to PH sessions; `E.run(window="ph")`; sum the two daily P&L frames | 1 h |
| **ix set** (13 daily: `ix_retail_oib_1530_{1,5,20}`, `ix_range_shock_e`, `ix_trf_chg1_1530`, `ix_rkurt_e_21`, `ix_rskew_e_21`, `ix_ofi_1530_1`, `ix_rev_pre_cut`, `ix_pre_vol_shock5`, `ix_vs_pre_cut_shock`, `ix_rv_e_21`, `ix_oddlot_lvl`) | `library.run(names, window="ph", allow_ph=True)` (library.py:116-153); IS: `window="is"` | `P.WINDOWS`; `evaluate.evaluate` cuts forward returns at the window end | none: `_ix_data` covers 2011-2021 (bars, trade summary, minute features), panel to 2021-12-31 | signal constants in `_ix_sig.SIGNALS`; **half-life must be frozen** to each alpha's IS headline half-life (`summary_is.parquet`), plus h0 gross (the owner's rule) | `_log_ph` logs the IS-chosen half-life row and h0, not PH-best; `write_tearsheet` writes PH to `reports/alphas/ph/<name>.md`; `evaluate.record` already separates `pnl/ph` and `summary_ph` | 1 h |

Total: about 22-26 h of code, plus about 6-8 h for step 0 (porting drivers and IS regression checks) and the shared mechanism. About 30-35 h overall, plus about 3-4 h of build and fetch wall time.

## 2. Shared changes: one window/guard mechanism

Add a new module `src/veyra/research/ph.py`. It is small and every module imports it.

```python
HARD_STOP = date(2022, 1, 1)          # nothing on or after this is ever read
def bounds(window) -> (d0, d1)        # P.WINDOWS[window]; asserts d1 < HARD_STOP
def guard(x)                          # date | datetime64 | array | pl.Series | year int: PermissionError if any >= HARD_STOP
def require(window, allow_ph)         # "ph" only with allow_ph=True (same contract as library.run)
def years(window) -> list[int]        # replaces range(2012, 2020) / IS_YEARS / YEARS constants
def root(base: Path, window) -> Path  # "is" -> base unchanged; "ph" -> DATA/research/intraday/ph/<base.name>
def tag(params, window) -> dict       # params | {"window": window}
def log(name, family, summary, params, frozen: dict)  # one line in reports/pseudo_holdout_log.md; refuses a 2nd PH run of the same name unless force=True
```

Wire it in at these points. The IS default stays "is" everywhere, so IS code paths and results are unchanged.

1. **`events.run` / `minute_events.run_many`**
   - Call `ph.require(window, allow_ph)` and `ph.guard(d1)`.
   - Add an `allow_ph: bool = False` keyword.
   - Bars loading is already capped (`bars.LAST_YEAR = 2021`; next-year bars load only if y+1 is in the window; `simulate` drops next-session exits past d1, events.py:237-240).
2. **`events.log_run`**
   - Add a `window` column.
   - Write PH rows to `runs_ph.parquet`, or keep them in `runs.parquet` and filter `window == "is"` in every trial count, so that PH runs never inflate the IS deflation count.
   - Every PH driver also calls `ph.log`.
3. **`_auction_data`**
   - `build(root, first, last, members=(a, b))`: replace `FIRST`/`LAST` everywhere (:312-314, :320, :340, :379, :391, :411) and the hard-coded `date(2009,12,20)` in `_news` (:237) with `first - 15 d`.
   - `ph.guard(last)`.
   - `ROOT_PH = DATA/research/intraday/auction/v2_ph`.
   - `load(root, window)` asserts `meta["first"] <= window warm-up start` and `meta["last"] == window end`.
   - **`build_missing` is allowed only for the IS root.** Today a missing or other-version root silently builds the IS 2010-2019 dataset into it (:114-124).
4. **`auction.View(ad=None, window="is")`**
   - Picks the root.
   - `evaluate` replaces the `window != "is"` raise (:279) with `ph.require`.
   - `combine` (:505), `hold_log` (:346) and `run_candidate` take `window`.
5. **Module constants become a window argument** (default "is"):
   - `r2_edgar.IS_END`, `_sessions`, `panel_is`, `report_row n/8`;
   - `r2_sharpen.LAST` (:60, :243, :357, :389, :612, :663-667, :888) and `build_premarket` (:143, :156);
   - `r2_earnings.YEARS` / `IX_NEWS`;
   - `news.IS_YEARS` / `backtest` (:914, :945);
   - `r2_flows.LAST` / `is_sessions` / `run_bucket` (:155);
   - `r2_auction_orders.FIRST/LAST`, `build_b5`, `book`, `resummarise`.
   - In all cases the cache root goes through `ph.root()`.
6. **Daily ix path**
   - `library._log_ph` records the IS headline half-life row (looked up in `summary_is.parquet`) and h0, next to the PH-best half-life clearly labelled as diagnostic.
   - `write_tearsheet` writes to `reports/alphas/ph/` when `ev.window == "ph"`.
7. **Tests**
   - (a) `ph.guard` rejects 2022-01-03 dates, years 2022+, and a dataset whose meta `last` > 2021-12-31.
   - (b) Every changed function with window="is" gives byte-identical trade logs to the ported IS drivers.
   - (c) `test_r2_auction_orders.py:251-253` still raises for ≥ 2020 on the IS root.

## 3. Data builds, in dependency order

All PH outputs go under `data/research/intraday/ph/` (and `auction/v2_ph`). Never write to an IS root.

| # | build | function | inputs (exist?) | runtime / size (from code and docs) | needed by |
|---|---|---|---|---|---|
| B0 | none: verify only | | bars5 2020-21 ✓, panel_v6_2021-12-31 ✓, fund_v2_2021-12-31 ✓, trades parts 2020-21 ✓, raw/minute + flat 2020-21 ✓, Jev v1 anon 2020-21 ✓ (full.log), leadlag graphs to 2021-12 ✓, insider_trades.parquet ✓ (filter ≤ 2021), 424B heads 2012-21 ✓ | | all |
| B1 | **PH auction dataset** `auction/v2_ph` | `_auction_data.build(root=ROOT_PH, first=2018-01-02, last=2021-12-31, members=(2019-07-01, 2021-12-31))` after parametrisation | panel, fund mcap, trades, minute (pre-market and pre-open), bars5, Benzinga news and earnings (date-filtered), cover-page shares | the docstring says about 10 min for 10 years and that it needs an evaluation slot (`slots.acquire_slot`). 4 years is about 4-5 min. The IS v2 is 2516 × 1783 float32 = 17.9 MB a field (about 75 fields). PH is about 1000 × ≤ 1800, so about 7 MB a field and about 0.5 GB in total. | N1, N2, N3, N4, N7-N10, A1-A4 |
| B2 | PH pre-market arrays `ph/r2_sharpen/pm_*.npy` | `r2_sharpen.build_premarket(years=2019-2021, ad=v2_ph, root=PH)` | flat minute 2019-21 ✓ | 24-36 months read month by month; minutes | N3 |
| B3 | PH `ix_news` (`opens/jumps/news_2020,2021`, `earnings.parquet` from `news.earnings_releases(2019-12-01, 2021-12-31)`) | `news.build([2020, 2021], root=ph/ix_news)` | bars5, Benzinga ✓ | per year `jump_panel` + `open_moves`; needs a slot; about 1 h | N6, N4, N8 |
| B4 | PH `r2_earnings` (`paths`, `path_table`, `driver_sources`, `peers.pkl`) | `build_paths([2020, 2021], root=ph/r2_earnings)` -> `path_table(v_ph, book=empty)` -> `driver_sources(v_ph, jev_scores(2019-12-01, 2021-12-31), z=4)` -> `peer_lists(v_ph)` | B1, B3, raw minute ✓, Jev ✓, graphs ✓ | minutes | N4, N8, N9 |
| B5 | PH J-C events `ph/jev_news/trades_d1_w3_h60.parquet` | Jev 2020-21 overnight events -> `ME.run(ev, MSpec(delay=1, width=3, hold=60), window="ph", allow_ph=True)` (as `scratchpad/jev/sweep.py`) | Jev ✓, bars5 ✓ | one pass over 24 months of bars; minutes | N5 |
| B6 | PH `r2_auction_orders` months 2019-07..2021-12 + arrays + `b5_*` | `r2_auction_orders.build(first=2019-07-01, last=2021-12-31, root=ph/r2_auction_orders)` | raw/flat minute ✓, B1, bars5 ✓ | 30 monthly reductions, about 0.5-1.5 h | A4 |
| B7 | EDGAR for N10 | (a) `python -m veyra.sec.r2_overnight download 8k`: only 2020-21 targets remain. About 15k requests at ≤ 6/s, about 45-60 min, about 3 GB (extrapolated from 60,791 filings and 11.6 GB for 8 years). (b) `eightk_units(years=(2019,2021), cx=Ctx("ph"))` + `EK.units((2019,2021))` -> `typed_prefilter`. (c) `jev_custom(..., TYPED_QUESTIONS, source="typed_ph", budget≈0.3)`; IS cost $0.47 for 8,599 units. (d) `offering_events()` written to the PH root. | SEC User-Agent from `.env` | about 1.5 h wall | N10 |

B2 to B6 need B1 (B3 does not). B7 is independent. Each build calls `ph.guard(last)`.

## 4. Risks and look-ahead traps

**Silent-wrong traps if "ph" is passed without the fixes:**
1. **`r2_sharpen._year_items`** caps the articles at `LAST` = 2019 (:888). The no-news filter becomes empty in 2020-21, so C1'/C2' silently turn into plain C1/C2.
2. **`r2_sharpen.minute_close_trades`** drops sessions after 2019 (:667), and its SPY close comes from the dataset (:663). The result is an empty N5 log, not an error.
3. **Jev coverage.** If any 2020-21 article is unscored, `article_flags` counts it as informative (:786 ff). The log shows 2020 and 2021 scored completely; assert coverage anyway before the run.
4. **`AD.load(build_missing=True)`** on a missing or wrong-version root builds the IS 2010-2019 dataset there. It could also rebuild `auction/v2` itself.
5. **Dataset columns.** PH columns must be 2020-21 members. Otherwise new names map to col -1 and are dropped silently (`r2_edgar.py:120-123`, `sp500_events`).
6. **r2_edgar:**
   - `_sessions` stays on "is", so trades/day, Sharpe and by-year are wrong;
   - `market_cap_at` uses the 2019-cut panel, so every PH event gets the 2019-12-31 mcap;
   - `report_row` divides by 8 years.
7. **`peer_lists`** maps the last segment's `row1` to 2021-12-31, which excludes that session (r2_earnings.py:940-941).
8. **Warm-up.** The PH dataset must start ≥ 253 sessions before 2020-01-02 (A3 `t_on`/`mom`; A1 `pit_top` 252). Otherwise early 2020 silently has no trades. Hence first = 2018-01-02.

**Look-ahead and refit:**
9. **ix half-life**: chosen on the PH window by `evaluate` (:266). Freeze it to the IS choice (section 2.6).
10. **A6.** Only the absolute-1% rule is a finalist. The other `s_spy.py` variants call `.quantile()` over the loaded frame, which would refit on 2020-21. Do not run them. If `q80_past` is reported, prepend 2019 to its trailing window.
11. **Selection-only freezes.** These must be passed as constants, not re-derived: A7 `min_cons`/`min_amu` (eod.py:720) are IS whole-sample quantiles already hard-coded; the N8 `≥ 30` cut is post hoc.
12. **A1 `pit_top`** is a trailing 252-session quantile of past events: that is the registered rule, not a refit. Do not add a frozen-threshold variant (no new tuning).
13. **A2 `continues`** uses the close 5 sessions after the trade day (hindsight in form, as in IS). Near 2021-12-31 it is clipped at T-1 (r2_flows.py:196), so nothing past 2021 is read.
14. **Jev (`typesafe/jev-1.14`)** is an LLM trained after 2021. It may know 2020-21 outcomes, which is a soft look-ahead for N3, N5, N9, N10 and L1/L2. Anonymisation mitigates it. State it in the log.
15. **Single files that extend past 2021**: Benzinga `news`/`news_tickers`/`earnings`, flat minute 2022-26, `insider_trades.parquet` to 2026q3, `events_sp500.parquet` (2026 snapshot), `dividends.parquet`, `filings.parquet`.
    - Every current reader keeps a date filter (`_auction_data.py:237,264`, `news.py:424`, `r2_edgar.py:547`, `r2_flows.py:184`).
    - Route these filters through `ph.guard`.
    - `sp500_members` and `calendar` read the S&P file uncut. This is calendar or membership only and A2 does not use it, but guard it.

**Reads past 2021-12-31:** none, once the PH dataset ends exactly 2021-12-31.
- `events.simulate` drops `next_open`/`next_close` exits past d1 (:237-240), which covers N6 to next close.
- `hold_log` drops d + k ≥ T, which covers N1 at k = 1 and 3 and A1's pay-date MOO.
- `trade_session` maps a Form 4 filed on 2021-12-31 after hours to NONE.
- A3, N7 and N9 are id or on legs.
- `bars.load_year` refuses > 2021, and `trades.scan` refuses holdout years.

**Overwrite and bookkeeping risks:**
- IS caches written by fixed names: `r2_edgar/*`, `r2_sharpen/pm_*.npy` and `i3_jc_close.parquet`, `r2_earnings/*`, `ix_news/*`, `jev_news/*`, `news_jev/r2_edgar/typed/anon`, `r2_auction_orders/*`, the scratch `*_rows.json`, and `reports/alphas/<ix>.md`. All PH writes go through `ph.root`.
- `log_run` has no window column (events.py:477-496).

**Minor:**
- **Boundary night.** The 2019-12-31 -> 2020-01-02 overnight trade: `auction.trade_log` assigns on-legs to the exit session, so it counts in PH, while A1's `hold_log` assigns by entry, so it is in neither window. Document it; do not change it.
- **Daily cost model.** `costs.model` fills unknown names with a whole-panel `nanmedian` (costs.py:80). This affects only the secondary "model" Sharpe.
- **COVID.** The March 2020 regime (circuit breakers, wide spreads) is not modelled by the 2012-19 quote calibration (cost ratio 0.95 on 2020-21 per costs.py:14). Report gross first (owner's rule).

## 5. Proposed run order

0. **Port and pin.**
   - Copy the scratch drivers into the repo.
   - Implement `ph.py` and the window threading.
   - Run the IS regression: each finalist with window="is" must reproduce its `finalists.md` number exactly.
   - Commit, and record the commit hash. Only then touch PH.
1. **ix set.** No builds. `library.run(the 13, "ph", allow_ph=True)` after the half-life and tearsheet fixes. Log the frozen half-life and h0.
2. **Books with no PH dataset:**
   - L1/L2 (+ C1/C2);
   - A6 + A7;
   - J-B 09:35 reference;
   - N5 (after B5);
   - N6 (after B3).
3. **Build B1**, then the auction books:
   - N7 + N8 (B3, B4), N4, N9 (B4);
   - A3 + tug A;
   - N3 (B2);
   - A1, A2;
   - N1 + N2 (all variants, k = 0/1/3, delays 1/5/15).
4. **A4** (after B6).
5. **N10** last (B7: EDGAR fetch and Jev spend).
6. **Log each book exactly once** in `reports/pseudo_holdout_log.md`, with the commit hash, frozen params, variants side by side, gross first, and by year (2020 and 2021 separately). No re-tuning afterwards.

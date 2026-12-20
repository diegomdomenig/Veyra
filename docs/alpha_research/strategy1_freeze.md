# Strategy 1: frozen before the holdout (2026-12-20)

Strategy 1 is a pipeline test, not for trading (owner, 2026-12-19). These settings were frozen
before any 2024-2026 return was seen. The frozen file is
`docs/alpha_research/strategy1_frozen.json`: features, target, model, settings, seed, book and
refit for each entry, plus its in-sample net. The holdout is run once with
`strategy_ml holdout --frozen docs/alpha_research/strategy1_frozen.json --allow-ho`, in open
mode (decision 17 and the owner's overnight approvals of 2026-12-19).

## Features: the owner's 35 minus XS110 (34)

The owner's 35 alphas are listed in `strategy1_features.md`. One is dropped under approval (2),
"drop an alpha whose 2024-26 coverage breaks down", judged on coverage only (names per month,
no returns):

- **XS110** `r2_xs110_hf_pressure_in_funding_stress__main_vix` is dropped. In 2026 it has
  non-zero raw scores on about 370 names, against about 1,850 in 2022-2025. It is empty from
  2026-06 on. The cause is the ADV data: hedge-fund adviser types in the ADV-to-13F table
  collapse in 2026 (599 rows, against about 4,300 a year), and the table ends with 13Fs known by
  2026-09-01.
- **Kept, with notes:** OW23 is empty from 2026-10 to 2026-12, because the 13F/ADV data ends.
  IN1 is half-covered in 2026-11 and empty in 2026-12, because the Form 4 files end at
  2026-Q3. FL34 has about half its usual NT 10-K/10-Q notices in 2026; the filings index
  itself is complete. NW4's empty months in summer 2025 and 2025-11 match its own 2022-23
  months. FS90 has fewer events in 2025, which follows the fiscal calendar. Every other
  alpha's coverage is flat against 2022-23.

Coverage reports: `reports/holdout/strategy1_coverage_ho.md` (names with a prepared score, by
month) and `reports/holdout/strategy1_raw_coverage_ho.parquet` (raw non-zero names by month).

**Open-mode reproduction check.** The open-mode scores were compared with the sealed scores on
rows 2012 to 2023-12-29. 31 of the 35 match exactly.

- OW23 and XS110 differ in-sample, because the open panel holds 381 more securities (later
  universe members). These alphas sum each filer's holdings over the panel's columns.
- The effect on the in-sample gross Sharpe is +0.005 for OW23 and +0.04 for XS110. The median
  per-session score correlation between modes is 1.00 and 0.997.
- FC12 has no open-mode score on the last sealed session, and FS90 none on the last five; the
  sealed scores exist there.

Nothing else differs.

## Target, timing, walk-forward

- **Timing and target.** The forecast is decided at 15:30 of t and filled at the close. The
  target is the mean of ret[t+1..t+H], industry-demeaned, clipped, then z-scored per session
  and clipped at ±3.
- **Walk-forward.** Models train from 2012 and refit each January of 2016-2023. The training
  purge is H+1 sessions.
- **Refit "once".** This follows the owner's words, "fit on 2012-2023, evaluate on 2024-26":
  the models refit at the first 2024 session on all in-sample rows, then stay fixed. A yearly
  refit would be a second look.

## The four primary strategies (all at the library book, half-life 10)

| name | model | H | settings | IS 2016-23 gross / net |
|---|---|---|---|---|
| s1_ew_h10 | equal-weight mean of z-scores | (none) | (none) | 1.96 / 1.23 |
| s1_linear_h10 | pooled ridge (0.1) | 5 | (none) | 1.57 / 0.80 |
| s1_xgb_h10 | XGBoost | 5 | depth 2, 300 trees, lr 0.05, min_child_weight 16000, subsample 0.7, colsample 0.7, lambda 10, seed 0 | 1.30 / 0.43 |
| s1_lgbm_h10 | LightGBM (library defaults) | 5 | `strategies.GBM_PARAMS` | 1.19 / -0.01 |

Book: ranked, industry and style neutral, EWMA half-life 10, gross 1, $10M. It is net of
`combine`'s cost model, per-name borrow (0.5% a year, or 4% for hard-to-borrow names) and no
new shorts on Reg SHO threshold-list names.

## Why these settings (judgement, not a rule; decision 17)

**XGBoost.** The search covered 70 settings (`reports/strategies/strategy1_search.md`): a coarse
grid of depth × trees × min_child_weight at H 1 and 5, plus one-at-a-time moves of the rest.
Then 10 follow-ups were run: the min_child_weight 64000 edge check, seeds 1 and 2 on three
candidates, and the chosen setting on 34 features.

- H5 beats H1 for the trees. The H1 optimum sits on the grid's low-capacity edge.
- At H5, gross at half-life 0 is a broad plateau of 1.85 to 2.08 over depth 2-6 and 100-300
  trees, at every min_child_weight. Only 900 trees with depth 6 falls off.
- min_child_weight 16000 is the best column on net and IC t. 64000 is about the same, so the
  plateau continues past the edge.
- The seed spread (about ±0.15 on gross and net) is larger than the differences between the
  candidates. Seed means on 35 features: depth 2 / 300 trees, gross 1.89, net(h20) 0.54;
  depth 4 / 100 trees, 1.82 / 0.50; depth 4 / 300 trees, 1.91 / 0.45.
- Depth 2 / 300 trees is interior in tree count and has the best seed mean, so it was taken.
  On 34 features its seeds give gross h0 1.69 / 1.73 / 1.59.

**Book.** The library books' net is flat over half-lives 5-20 for equal-weight (1.18, 1.23,
1.22) and for linear (0.76, 0.80, 0.84). The trees still gain at 20, the edge. The optimiser
nets more for equal-weight at κ = 0.1 (1.41), but κ = 0.1 is the edge of the κ grid and net
falls steeply with κ (1.41, 1.25, 0.85). It is worse than the library book for every other
model. So every strategy takes the library book at h = 10, the middle of the plateau: one
smoothing level for all four, so they compare like for like.

**Equal-weight and linear** have no settings to tune. H5 is taken for linear (net at h10 0.80 against
0.66 at H1). LightGBM keeps its library defaults; it runs alongside XGBoost (approval 1).

**In-sample verdict.** Equal-weight is the strongest in-sample. XGBoost and LightGBM fall
short of it at every setting.

## Declared diagnostics (in the same single run, every one reported)

- **Smoothing curve:** each primary forecast at half-lives 0, 2, 5 and 20 (`diag_<model>_h<h>`),
  for the smoothing-versus-cost question.
- **XGBoost seeds 1 and 2** at h = 10 (`diag_xgb_seed<s>_h10`).
- **Slice:** each primary strategy also through 2026-09-30, the last month before the OW23 and
  IN1 data ends. It is computed from the run's saved daily P&L.

None of these may replace a primary strategy after the look.

## Trial count

There are 109 strategy-1 in-sample trials in the registry (599 in the `is` window, every
evaluation counted). The holdout was viewed once before, by the old top-1000 strategies on
2026-12-14, on another universe. This is the first look of the u2000 work.

## Not frozen, and changed only after the look with the owner

- A yearly refit.
- Optimiser books.
- Seed ensembles.
- Longer half-lives.
- Any other feature set.

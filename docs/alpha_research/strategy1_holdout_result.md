# Strategy 1 on the 2024-2026 holdout (run once, 2026-12-20)

**Setup.** The strategies were frozen in `strategy1_freeze.md` / `strategy1_frozen.json` (commit
64dbb4b) before the run, and run once in open mode. Data runs to 2026-12-08. The book is gross
1 at $10M, net of the cost model, per-name borrow and no new shorts on threshold-list names.
"IS" is 2016-2023, recomputed in the same run. The raw output is in
`reports/holdout/strategy1_holdout.md`, `.parquet` and `_daily.parquet`; there is one log line
per entry in `reports/holdout/holdout_log_2024_u2000.md`.

## Primary strategies (library book, half-life 10)

| strategy | IS gross | IS net | **HO gross** | **HO net** | 2024 net | 2025 net | 2026 net | HO net to 2026-09 | turnover/day | cost/yr | borrow/yr |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Equal weight (34 alphas) | 1.97 | 1.23 | 0.93 | **0.37** | 0.76 | 0.20 | 0.29 | 0.40 | 4.1% | 0.9% | 0.5% |
| Linear (pooled ridge, H5) | 1.57 | 0.80 | 0.86 | **0.29** | 0.68 | 0.15 | 0.20 | 0.35 | 4.5% | 1.0% | 0.6% |
| XGBoost (H5, depth 2, 300 trees) | 1.30 | 0.44 | 0.91 | **0.28** | 1.09 | -0.01 | 0.04 | 0.29 | 4.8% | 1.1% | 0.6% |
| LightGBM (H5, defaults) | 1.35 | 0.17 | 1.16 | **0.35** | 1.02 | -0.05 | 0.33 | 0.32 | 6.1% | 1.4% | 0.5% |

Equal weight returned about 1.0% a year net at 2.4% volatility (gross-1 book) through
2026-09. Over about 2.9 years, a net Sharpe of 0.3-0.4 has a t-statistic of about 0.5-0.6: no
strategy is distinguishable from zero, and the four are not distinguishable from each other.

**Reproduction.** Equal weight and linear reproduce their frozen in-sample net exactly (1.23
and 0.80). XGBoost is close (0.44 against 0.43). LightGBM gives 0.17 against the frozen -0.01:
the tree models draw their 25% training sample over the open cube's packed layout, so the
draw differs from the sealed run's, and the trees' seed spread is about ±0.15. OW23 also
differs slightly in-sample on the open panel (see the freeze note).

## Declared diagnostics

**Smoothing against cost: holdout net, with IS net in brackets.**

| half-life | 0 | 2 | 5 | 10 | 20 |
|---|---|---|---|---|---|
| Equal weight | -0.39 (0.15) | 0.21 (1.03) | 0.31 (1.18) | 0.37 (1.23) | 0.42 (1.23) |
| Linear | -0.35 (-0.19) | 0.24 (0.62) | 0.30 (0.75) | 0.29 (0.80) | 0.29 (0.84) |
| XGBoost | -0.92 (-1.49) | 0.08 (0.00) | 0.23 (0.31) | 0.28 (0.44) | 0.28 (0.52) |
| LightGBM | -2.93 (-4.63) | -0.25 (-0.81) | 0.22 (-0.09) | 0.35 (0.17) | 0.38 (0.33) |

Holdout gross at half-life 0 is about 1.2 for every model (EW 1.22, linear 1.21, XGBoost 1.17,
LightGBM 1.42). Going to h10 gives up 0.26-0.35 of that gross and saves 2.7-3.6 points of
cost a year (7.5 for LightGBM). At h10, costs still take 0.56-0.63 of Sharpe (0.81 for
LightGBM). Turnover and cost by
half-life are in the parquet.

**XGBoost seeds.** Holdout net at h10 for seeds 0, 1 and 2: 0.28, 0.18 and 0.14 (IS 0.44,
0.54, 0.36).

## What this says

- **The edge is out of sample but small.** At h10, gross Sharpe roughly halves for equal
  weight and linear (1.97 to 0.93, 1.57 to 0.86) and falls less for the trees. Costs then take
  0.56-0.81 of Sharpe. 2024 was the best year for all
  four; 2025 was weakest.
- **The models add nothing over equal weight here.** In-sample, equal weight beat every tree
  setting; on the holdout the four are within noise of each other. The trees' in-sample
  deficit shrank on the holdout, partly because equal weight decayed most. A reading for the
  owner, not a conclusion: the alphas' signs are known a priori (each was selected for a
  positive in-sample Sharpe), which equal weight uses and a tree must learn from a very noisy
  target.
- **The pipeline works end to end:** features from the library scores, walk-forward fits with
  a purge, books with costs, borrow and short limits, a frozen spec, and one logged look.

## Caveats

- 2024-26 was seen once before at strategy level, by the top-1000 strategies (2026-12-14) on
  another universe and alpha set.
- XS110 was dropped on coverage. OW23 and IN1 are empty in Q4 2026, the data end (the slice
  to 2026-09 barely changes the result).
- About 14 delisting stops in 2024-26 are unclassified and booked at 0.
- Strategy 1 is a pipeline test (owner): don't read it as the library's ceiling.

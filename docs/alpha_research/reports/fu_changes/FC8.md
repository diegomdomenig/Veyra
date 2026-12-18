# FC8 · `profit_trend`: the slope of profitability over eight quarters

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2008 start, float32). Code: `src/veyra/research/alphas/r2/fu_changes.py` (FC8 section, appended after FC6; FC1, FC3 and FC6 code unchanged). 28 expressions, all registered and evaluated on `ex`: 17 readings of the thesis, 2 controls and 9 diagnostics. Three were run once on `cf`. Following the user's rule of 2026-12-18, the main was chosen on h0 gross (unsmoothed); the best-gross half-life is shown as a secondary number. No FC8 score smooths, holds or decays: every one is a state signal that changes only when a new quarter is filed.*

## 1. Mechanism

The trend of profitability over two years predicts returns beyond its level and beyond the latest surprise (Akbas, Jiang and Koch 2017). The market prices the level and the latest quarter, not the direction the firm has been moving.

**Catalogue form (FC8 a).**
- `y = gross_profit_q / assets[1]` for each of the last 8 quarters (all 8 required).
- Score = the slope of `y` on a time index 1…8, with quarter-of-year intercepts.
- Dated at the 10-Q. A state signal.

**What the seasonal slope is.** With 8 consecutive quarters and quarter-of-year intercepts, the OLS slope is exactly `mean_j(y[j] − y[j+4]) / 4`, the mean of the four latest year-on-year changes. That is the change of the trailing-four-quarter sum over a year, divided by 16. I checked this numerically. The 12-quarter version is `mean_j(y[j] − y[j+8]) / 8`. So the catalogue's "fitted two-year slope" is not much more than a one-year change in TTM gross profitability. This drove the whole diagnosis.

**The plain slope (`__ols8`, no intercepts)** is `(32 × s8d + 42 × seq) / 42`, where:
- `seq = Σ b_j (y[j] + y[j+4]) / 42`;
- `b = (1.5, 0.5, −0.5, −1.5)`, counted from the latest quarter.

`seq` in turn splits into `2 × seas + dtr`:
- `seas` = last year's seasonal shape, `Σ b_j y[j+4] / 42`;
- `dtr` = the trend of the year-on-year changes, `Σ b_j d_j / 42`.

**Timing (decision 1):**
- Every quantity is dated by the latest `avail` of every input it reads: each quarter's line value and its scaler, the latest quarter included. This is FC3's lesson: a composite takes the latest availability of all its inputs.
  - `gross_profit_q`, `cfo_q` and `op_income_q` wait for the 10-Q/10-K.
  - NI-based lines can be dated by the release.
- Of the gross-profit rows before 2021-07, 0.6% (354 of 54,846) are dated later than the latest quarter's own value, because an older quarter was first tagged in a later filing (median delay 185 days). They are never used early.
- **Mis-tagged rows dropped:** input rows whose period end is on or after their own availability. That is 45 of 723,106 rows (items used, before 2021-07).
- **Rows exist only where the quantity exists.** So whether a row exists never depends on later data (FC6's lesson).
- Laid with `dx._fn_data.lay`.

**Two frame fixes found by the truncation check, before any evaluation:**
1. **Stray period ends.** The previous quarter's assets were first matched among all of the firm's period ends. A period end tagged for another item only (CVM: a stray 2020-10-01, published later) was the nearest match, so it hid the real 2020-09-30 assets. The scaler is now matched only among periods that report it.
2. **Near-duplicate period ends.** `lag_join`'s nearest match could pick a period published later where two period ends fall within 20 days. Examples: ITT's switch to a 52/53-week calendar left both 2021-03-31 and 2021-04-03, the second first published in 2022; SCON had both 2020-09-26 and 2020-09-30. That dated a row a year late and hid the right one.
   - `_fc8_dedup` now keeps only the first-published of such ends, before the lags are taken.
   - This drops 346 gross-profit, 224 op-income and 453 net-income rows (before 2021-07).
   - It closes the gap FC6 reported, for FC8.

**Look-back (decision 12):**
- The 8-quarter quantities read 9 quarters: the oldest quarter's scaler is the assets of q−8. With the 500-day panel rule, the oldest period end read is under 3.7 years back.
- The 12-quarter ones (`__q12`, `__t12`) read 13 quarters. They are blanked once the shown period end is more than 1,461 − (13 × 91.31 + 20) days old, so they never read past 4 years. The 500-day rule alone would allow 4.6 years.

**Leak checks:**
- `leak.check_alpha` reports every FC8 alpha "untestable": the scores come from CIK-keyed tables.
- **Seeded checks.** Every laid input was seeded as a synthetic quarterly step: `ctx.get` keys `r2fc8_v_<line>_<q>` and `r2fc8_age_…` for 5 lines × 13 quantities, plus FC6's `r2fc6_v_e_frac12`. The same-day, future-rows and 4-year look-back checks pass for all 28, as does the dense check that freezes every laid value after row t (28 values of t).
- **Real-data truncation check (frame side).** I rebuilt every FC8 frame from fundamentals rows with `avail` before a cutoff (2013-05, 2015-11, 2018-02, 2020-08 and 2021-11), laid it, and compared it with the full-data arrays on rows before the cutoff. This covers 13 gross-profit quantities and the op, CFO, NI and ROE slopes and twin terms.
  - The first build had 62-1,158 mismatched cells per quantity and cutoff (the two fixes above).
  - The final code has **0 value and 0 age mismatches** in every quantity at every cutoff.
- `tests/test_alpha_lookback_static.py` passes (14 tests). FC8 adds no grid parameters.
- Scripts in the scratch folder: `leakcheck.py`, `truncation.py`, `trdiag*.py`.

**Holdout:** nothing from 2024+ was printed or summarised. Frame diagnostics were filtered to period end and availability before 2021-07, or before 2022 for the truncation output and the next-quarter surprise test.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_fc8_profit_trend`. Each cell shows, in order:
- gross Sharpe at the best-gross half-life (h);
- **gross Sharpe at h0 (the ranking column)**;
- residual Sharpe after momentum and reversal (best-gross h);
- IC t (Newey-West);
- daily turnover at the best-gross h;
- net Sharpe at the best-net h.

**Styled** (industry + beta, volatility and size) is the headline; FC8 is not a style thesis. **Plain** is industry only.

| Suffix | What is different · why | Styled | Plain |
|---|---|---|---|
| **Batch 1: the catalogue's variants, readings, controls (planned together)** | | | |
| (main of the catalogue) | (a) seasonal slope of GP / assets[1], 8 quarters | 0.53 (h60) · **0.44** · 0.46 · 3.6 · 0.023 · 0.22 | 0.23 (h10) · 0.19 · 0.27 · 3.6 · 0.023 · −0.04 |
| `__op` | (b) the same on operating income (more firms) | 0.08 (h60) · **0.02** · −0.12 · 3.8 · 0.025 · −0.22 | −0.17 (h60) · −0.20 · −0.26 · 3.4 · 0.023 · −0.41 |
| `__cmb` | (c) GP slope where tagged, else OP slope, ranked within group | 0.38 (h0) · **0.38** · 0.25 · 3.6 · 0.032 · 0.03 | 0.12 (h0) · 0.12 · 0.13 · 3.6 · 0.030 · −0.20 |
| `__q12` | (d) 12 quarters, seasonal | 0.39 (h60) · **0.28** · 0.30 · 2.1 · 0.027 · 0.13 | 0.20 (h60) · 0.08 · 0.14 · 2.2 · 0.022 · −0.02 |
| `__twin` | (e) twin momentum: ROE, ROA, CFO/A, OP/A, last 2 minus last 8, rank mean | 0.56 (h0) · **0.56** · 0.40 · 7.1 · 0.042 · 0.12 | 0.35 (h0) · 0.35 · 0.40 · 6.6 · 0.040 · −0.01 |
| `__ols8` | plain slope, no seasonal intercepts | 0.70 (h20) · **0.51** · 0.64 · 3.4 · 0.025 · 0.39 | 0.42 (h20) · 0.27 · 0.48 · 3.5 · 0.024 · 0.15 |
| `__t8` | t statistic of the main slope (a reliable trend) | 0.60 (h60) · **0.54** · 0.48 · 4.0 · 0.022 · 0.27 | 0.36 (h10) · 0.32 · 0.40 · 3.7 · 0.022 · 0.10 |
| `__t12` | t statistic, 12 quarters | 0.45 (h0) · **0.45** · 0.30 · 2.5 · 0.035 · 0.18 | 0.21 (h60) · 0.18 · 0.10 · 2.2 · 0.021 · −0.01 |
| `__cfo` | seasonal slope of CFO / assets[1] | 0.26 (h0) · **0.26** · 0.11 · 5.5 · 0.035 · −0.19 | 0.06 (h0) · 0.06 · 0.02 · 5.3 · 0.033 · −0.34 |
| `__ni` | seasonal slope of NI / assets[1] (ROA trend) | 0.16 (h0) · **0.16** · −0.16 · 4.5 · 0.033 · −0.23 | −0.07 (h0) · −0.07 · −0.21 · 4.1 · 0.031 · −0.38 |
| `__ctrl_gpa` | **control**: GP/A level (mean of 4 quarters), main's rows and dating | 0.76 (h20) · **0.74** · 0.76 · 4.6 · 0.021 · 0.55 | 0.38 (h0) · 0.38 · 0.52 · 3.7 · 0.021 · 0.22 |
| `__ctrl_yoy` | **control**: latest YoY change of GP/A, main's rows and dating | 0.59 (h60) · **0.52** · 0.50 · 5.3 · 0.025 · 0.29 | 0.39 (h0) · 0.39 · 0.54 · 5.2 · 0.035 · 0.12 |
| `__xctrl` | diagnostic, **mis-specified** (raw slope on ranks): main ⟂ FC6 frac12, ROA, YoY | −0.53 (h60) · **−0.84** · −0.42 · −5.0 · 0.027 · −0.84 | −0.40 (h60) · −0.74 · −0.46 · −4.4 · 0.025 · −0.64 |
| `__xyoy` | diagnostic, **mis-specified**: main ⟂ YoY | −0.58 (h20) · **−0.66** · −0.48 · −4.3 · 0.032 · −0.92 | −0.67 (h60) · −0.87 · −0.71 · −4.6 · 0.026 · −0.96 |
| `__vs` | main, inverse-vol sizing | 0.43 (h60) · **0.35** · 0.36 · 3.6 · 0.027 · 0.02 | 0.13 (h5) · 0.10 · 0.17 · 3.6 · 0.029 · −0.22 |
| `__small` | main in the less liquid half (gated) · catalogue: stronger there | 0.71 (h60) · **0.48** · 0.67 · 2.7 · 0.028 · 0.56 | 0.25 (h5) · 0.24 · 0.26 · 2.4 · 0.029 · 0.11 |
| **Batch 2: split the slope, the plain slope's extra part, the level** | | | |
| `__old` | diagnostic: mean of the 3 YoY changes before the latest | 0.48 (h60) · **0.40** · 0.43 · 2.7 · 0.023 · 0.16 | 0.17 (h60) · 0.13 · 0.15 · 2.7 · 0.022 · −0.10 |
| `__acc` | GP/A acceleration: latest YoY change − mean of the 3 before | 0.23 (h0) · **0.23** · 0.16 · 4.2 · 0.041 · −0.14 | 0.33 (h0) · 0.33 · 0.39 · 4.1 · 0.038 · −0.01 |
| `__seq` | the part of `__ols8` the seasonal slope lacks | 0.78 (h40) · **0.47** · 0.69 · 2.8 · 0.029 · 0.42 | 0.61 (h20) · 0.38 · 0.63 · 3.0 · 0.030 · 0.27 |
| `__lvl_tr` | mean rank of GP/A level and the seasonal slope | 0.91 (h60) · **0.83** · 0.90 · 5.2 · 0.022 · 0.65 | 0.39 (h10) · 0.38 · 0.57 · 4.4 · 0.022 · 0.20 |
| `__xlvl` | diagnostic, **mis-specified**: main ⟂ level | 0.12 (h10) · **−0.07** · 0.14 · −1.3 · 0.035 · −0.22 | −0.10 (h10) · −0.30 · −0.10 · −1.2 · 0.033 · −0.37 |
| `__ols8_small` | `__ols8` in the less liquid half (gated) | 0.60 (h60) · **0.30** · 0.53 · 2.7 · 0.028 · 0.39 | 0.28 (h20) · 0.09 · 0.27 · 2.8 · 0.026 · 0.11 |
| **Batch 3: residuals done rank on rank, `__seq` split, level + plain slope** | | | |
| `__xctrl_r` | diagnostic: rank(main) ⟂ FC6 frac12, ROA, YoY | 0.17 (h60) · **0.04** · 0.17 · −0.4 · 0.023 · −0.18 | −0.08 (h60) · −0.19 · −0.14 · −1.1 · 0.022 · −0.38 |
| `__xyoy_r` | diagnostic: rank(main) ⟂ YoY | 0.27 (h60) · **0.19** · 0.27 · 1.1 · 0.023 · −0.06 | 0.02 (h60) · −0.04 · −0.00 · 1.0 · 0.022 · −0.28 |
| `__xlvl_r` | diagnostic: rank(main) ⟂ GP/A level | 0.50 (h60) · **0.42** · 0.43 · 3.4 · 0.023 · 0.19 | 0.16 (h10) · 0.14 · 0.19 · 3.3 · 0.023 · −0.10 |
| `__seas` | diagnostic: last year's seasonal shape | 0.61 (h40) · **0.18** · 0.58 · 0.0 · 0.028 · 0.25 | 0.50 (h60) · 0.08 · 0.44 · 0.3 · 0.026 · 0.18 |
| `__dtr` | diagnostic: trend of the YoY changes | 0.20 (h0) · **0.20** · 0.12 · 3.9 · 0.037 · −0.19 | 0.23 (h0) · 0.23 · 0.29 · 3.8 · 0.035 · −0.10 |
| **`__lvl_ols`** | **mean rank of GP/A level and the plain 8-quarter slope** | **1.02 (h40) · 0.88 · 1.04 · 5.3 · 0.023 · 0.76** | 0.49 (h20) · 0.43 · 0.70 · 4.5 · 0.022 · 0.30 |

**h0 ranking (styled), trading readings only:**

| Rank | Expression | h0 |
|---|---|---|
| 1 | `__lvl_ols` | 0.88 |
| 2 | `__lvl_tr` | 0.83 |
| 3 | `__twin` | 0.56 |
| 4 | `__t8` | 0.54 |
| 5 | `__ols8` | 0.51 |
| 6 | `__small` | 0.48 |
| 7 | `__seq` | 0.47 |
| 8 | `__t12` | 0.45 |
| 9 | (catalogue main) | 0.44 |
| 10 | `__cmb` | 0.38 |
| 11 | `__vs` | 0.35 |
| 12 | `__ols8_small` | 0.30 |
| 13 | `__q12` | 0.28 |
| 14 | `__cfo` | 0.26 |
| 15 | `__acc` | 0.23 |
| 16 | `__ni` | 0.16 |
| 17 | `__op` | 0.02 |

The controls, for reference: GP/A level 0.74, latest YoY change 0.52.

## 3. What I learned

1. **The catalogue's slope is the latest year-on-year change, diluted.**
   - The seasonal slope is the mean of the four latest YoY changes (section 1). Its rank correlates 0.63 with the latest change.
   - Its P&L is 0.69 (h0) / 0.73 (h60) correlated with `__ctrl_yoy`, which earns more on its own (0.52 vs 0.44 at h0, IC t 5.3 vs 3.6).
   - Beyond the latest change little is left: `__xyoy_r` 0.19 at h0, IC t 1.1. Beyond FC6's track record, ROA and the change: `__xctrl_r` 0.04 at h0, IC t −0.4.
   - A P&L regression on four control books (GP/A level, latest YoY, FC6 `__frac12_state`, ROA) leaves the catalogue main a residual Sharpe of 0.02 at h0.
   - The catalogue's doubt ("nothing left after the level and FC3") holds for the latest-change half of it. Against the level alone the slope survives: `__xlvl_r` 0.42 at h0, and P&L correlation with the level is only 0.21 / 0.12.
2. **It also predicts the next surprise, but less than the latest change.**
   - Spearman with next quarter's EPS SUE (quarters before 2021-07): slope 0.13, latest YoY 0.23, latest SUE 0.32, level 0.04.
   - After the latest YoY, the SUE and the level, the slope's partial correlation with the next SUE is −0.03. The catalogue's "predicts the next surprises" is the latest change, not the trend.
3. **A residual pitfall (my bug, kept as a record).** `__xctrl`, `__xyoy` and `__xlvl` regress the raw slope on centred ranks (FC3's `_fc3_xs`, fine for FC6's bounded scores).
   - The raw slope is heavy-tailed. For most names the residual is just minus the fitted rank term, so those books mostly short the regressor: `__xctrl` is −0.43 / −0.38 (h0 / h60) P&L-correlated with `__ctrl_yoy`, and `__xyoy` earns −0.58. (The batch-3 comment in the module quotes −0.38 for `__xyoy`; that figure is `__xctrl`'s h60 correlation.)
   - Redone rank on rank (`_r` versions): 0.04-0.42 at h0, never strongly negative.
   - The three mis-specified ones are kept in the registry but should not be read as findings.
4. **The other lines are weaker than gross profit.**
   - Operating income 0.02, net income 0.16 and CFO 0.26 at h0, against GP 0.44. Yet their IC t is as high or higher (3.8-5.5).
   - Their books carry more momentum (OP: momentum beta 0.21, residual −0.12) and lose in 2015-19 (OP −0.40 at h0).
   - The GP/OP split by group (`__cmb`) only dilutes GP (0.38).
5. **The twin-momentum composite (e) is the earnings surprise.**
   - `__twin` earns 0.56 at h0 with IC t 7.1, but its P&L is 0.71 correlated with FC6's latest-SUE control.
   - It is a fast release-day book (best at h0, h-decay after); the residual after the four control books is 0.02.
   - On `cf` it lost (−0.14).
6. **The plain slope beats the seasonal one through its sequential part.**
   - `__ols8` earns 0.51 at h0 (0.70 at h20). Its extra part `__seq` earns 0.47 at h0 alone.
   - Split further, last year's seasonal shape (`__seas`) has IC t 0.0 and 0.18 at h0. It reaches 0.61 only at h40, so it is a smoothing artefact of a score whose sign rotates with the fiscal quarter.
   - The trend of the YoY changes (`__dtr`) earns 0.20 at h0, and the acceleration `__acc` 0.23.
   - So at h0 the plain slope's gain over the seasonal one is modest (0.51 vs 0.44) and not a clean mechanism.
7. **Level plus trend is the strongest reading.**
   - The GP/A level (Novy-Marx gross profitability) earns 0.74 at h0. It is only 0.20 / 0.21 P&L-correlated with the two slopes.
   - The eras are complementary. The level loses in 2012-14 (−0.58) and earns 0.84 / 1.67 in 2015-19 / 2020-21. The slope earns 1.54 in 2012-14 and ~0 after.
   - A mean rank of the level and the trend: `__lvl_tr` 0.83 and `__lvl_ols` 0.88 at h0.
   - This is the paper's claim in the form "profitable and improving", not "improving" alone.
8. **Levers that did not help:**
   - inverse-vol sizing (0.35 vs 0.44 at h0);
   - 12 quarters (0.28; with intercepts it compares only the first and last year);
   - the t statistic (0.54, slightly better than the slope);
   - the small half: 0.48 vs 0.44 at h0. The catalogue predicted "stronger in the smaller half"; that shows only at h60 (0.71), not at h0.

## 4. Robustness of the main (`__lvl_ols`)

- **Parameters:** level + seasonal slope 0.83 at h0 against level + plain slope 0.88. Both blends beat either part alone (level 0.74; slopes 0.44 / 0.51).
- **Half-lives** (styled): 0.88 / 0.89 / 0.93 / 0.97 / 1.01 / 1.02 / 1.02 for h0 … h60. Flat; turnover 3.2% a day at h0.
- **Eras** (styled h0): 0.96 (2012-14) / 0.65 (2015-19) / 1.30 (2020-21).
- **Years** (h0): 7 of 10 positive. The losses are 2016 (−0.89) and 2019 (−0.59); 2012 0.18, 2020 0.05.
- **Neutralisation:** plain 0.43 at h0, residual 0.64; styled-plain P&L correlation 0.86. The gap is a style tilt (gross profitability tilts toward low beta and volatility), which the styled version removes.
- **Sides:** long side only (h0 long Sharpe 0.97, short −0.01).
- **Size** (h0, liquidity terciles): low 0.57, mid 0.82, high 0.44; all positive.
- **Concentration:**
  - Top 1% of name-days give about 12% of absolute P&L.
  - Clipped at ±30%: 0.89 (h0).
  - Largest name-days: STRP +151% on 2017-04-10 (takeover, short side, a loss); IN −28% 2012-04-18; GTAT −93% on 2014-10-06 (bankruptcy, short side, flagged `suspect` but a real event); ESIO +91% 2018-10-30 (takeover).
- **Factors:** momentum beta 0.28 at h0 (residual Sharpe after momentum and reversal 0.90). Coverage 54% of member-days (gross profit tagged). No returns are read, so no 21-day reversal control was needed.
- **P&L correlation** (`ex`, gross h0):

  | With | Correlation |
  |---|---|
  | GP/A level control | 0.81 |
  | `__ols8` | 0.72 |
  | `__twin` | 0.62 |
  | latest YoY control | 0.60 |
  | FC6 latest SUE | 0.57 |
  | FC6 `__frac12_state` | 0.42 |
  | FC6 `__frac12_state_vs` (FC6's main) | 0.42 |
  | FC1 `__acc2_gp` | 0.29 |
  | FC3 ROA control | 0.11 |

- **Residual after the controls:** regressing the main's h0 P&L on the four control books leaves a Sharpe of **0.28**. The book is mostly the level (beta 0.56) and the latest change (0.41). `__ols8` keeps 0.14.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

The main and runners-up were fixed on `ex` before this run.

| Expression | Styled: gross (h) · h0 · residual · IC t · net | Plain: gross (h) · h0 · residual · net | By year (styled, best-gross h; h0) | Half-lives (styled, h0 → h60) |
|---|---|---|---|---|
| `__lvl_ols` (main) | 0.44 (h60) · **0.44** · 0.37 · 2.2 · 0.24 | 0.38 (h0) · 0.38 · 0.14 · 0.18 | 2022 −0.14 / 0.07; 2023 1.16 / 0.88 | 0.44 / 0.39 / 0.36 / 0.30 / 0.31 / 0.37 / 0.44 |
| `__ols8` | 0.66 (h60) · **0.57** · 0.63 · 2.2 · 0.46 | 0.64 (h60) · 0.47 · 0.38 · 0.45 | 2022 0.51 / 0.66; 2023 0.88 / 0.45 | 0.57 … 0.66 |
| `__twin` | −0.14 (h0) · **−0.14** · −0.46 · 2.1 · −0.48 | −0.30 (h0) · −0.30 · −0.86 · −0.58 | 2022 −0.11; 2023 −0.17 | −0.14 … −0.44 |

- The main stays positive, but at half its `ex` level (0.44 vs 0.88 at h0), flat in 2022 and positive in 2023.
- The runner-up `__ols8` does better on `cf` (0.57 at h0, both years positive, plain 0.47). Per the rule it is not promoted.
- The twin composite loses in both years. This fits the release-day surprise drift going flat in 2022-23 (EA1, FC6).

## 6. Recommendation

**Main: `r2_fc8_profit_trend__lvl_ols`** (chosen on h0 gross).
- Score: the mean of the centred cross-sectional ranks of:
  1. the gross-profitability level, the mean of the last 4 quarters' `gross_profit_q / assets[1]`;
  2. the plain OLS slope of that ratio over the last 8 quarters (all required).
- Dated by the latest input. A state signal, ranked, styled neutralisation, no smoothing in the score.
- `ex`: h0 0.88 (best 1.02 at h40); residual 0.90 (h0); IC t 5.3; net 0.76. Plain 0.43.
- `cf`: 0.44 at h0.

**Runners-up (run on `cf`):**
- `__ols8`, the plain 8-quarter slope alone: `ex` h0 0.51, best 0.70 at h20, residual 0.64; `cf` 0.57.
- `__twin`, the catalogue's twin-momentum composite (e): `ex` h0 0.56, IC t 7.1; `cf` −0.14.

**The catalogue's own expression** (`r2_fc8_profit_trend`, 0.44 at h0) is kept as the reference. It is the mean of the four latest YoY changes of GP/A. It earns less than the latest change alone, with nothing left beyond it (`__xyoy_r` 0.19, `__xctrl_r` 0.04 at h0).

**Expressions tried:** 28, all kept in the registry.
- Controls: `__ctrl_gpa`, `__ctrl_yoy`.
- Diagnostics: `__xctrl`, `__xyoy`, `__xlvl` (the three mis-specified residuals: do not use), `__xctrl_r`, `__xyoy_r`, `__xlvl_r`, `__old`, `__seas`, `__dtr`.
- FC6's track record and FC3's ROA control were not re-registered: their existing evaluations on the same panel were used for the P&L correlations, and their laid values inside `__xctrl_r`.

**For the user to judge:**
- **Thesis or factor.** The main's P&L is 0.81 correlated with the plain GP/A level (Novy-Marx gross profitability, a known factor). After the level, the latest change, FC6's track record and ROA, its residual Sharpe is 0.28. The trend adds diversification to the level (the two eras are complementary) more than an independent edge.
- **The slope itself has little left after the latest change.** On `cf` the plain slope (`__ols8`) held better than the main. As features in a combined model, the level, the latest YoY change and `__ols8` may be more useful separately than blended.

## 7. Harness gaps or data problems

- **The leak gate cannot test CIK-keyed alphas** (as for FC1, FC3, FC6). The frame truncation check was again the one that found real problems: the two dating fixes in section 1. A shared helper that runs it for any `dx._fn_data` frame builder would make it routine.
- **`dx._fn_data.lag_join` is not point in time where two period ends of a firm fall within the 20-day tolerance**, and a period end tagged for another item alone can hide the real one. `_fc8_dedup` and the scaler-only match fix this for FC8 only; other theses using `lag_join` (FC1, FC3, FC6, the dx builders) may have the same few hundred cells. A first-published dedup inside `wide`/`lag_join` would fix it for all.
- **`_fc3_xs` regresses the raw score on ranks.** That is fine for bounded scores, wrong for heavy-tailed ones. A note in the helper, or a rank of y by default, would prevent my `__xctrl` mistake.
- **Line endings:** `fu_changes.py` is CRLF. I appended through Python with CRLF and edited with the Edit tool. `ruff format` touched only FC8 lines (git shows insertions only).

# FC1 · `growth_accel_sur`: acceleration of growth

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: `src/veyra/research/alphas/r2/fu_changes.py`. All 41 expressions are registered (names `r2_fc1_growth_accel_sur[__variant]`).*

## 1. Mechanism

Investors anchor on how fast a company has been growing. A change in that growth rate is absorbed slowly, so revenue (or profit) that accelerates should be followed by drift over 1-3 months.

**Catalogue form.** Acceleration = this quarter's year-on-year growth minus last quarter's: `acc = G4(rev) − G4(rev)[1]`, where `G4 = ln(x / x[4])`. It is divided by the standard deviation of the firm's own last 8 accelerations (floored, clipped ±6) and held 60 sessions from the release.

**Timing (decision 1):**
- Every quantity is built per company × period end and dated by the latest `avail` of every input, lagged quarters included.
- `revenue_q` and `net_income_q` count from the 8-K release when one came first. The release counts from its acceptance day if accepted before 15:30, else from the next session.
- Gross profit, operating income, cash flow and assets count from the 10-Q/10-K filing date + 1.
- Values are laid on the panel with `dx._fn_data.lay`. A quarter whose score cannot be computed hides older quarters rather than letting a stale score show.

**Checks:**
- In the frames, no score is ever dated before its own quarter's value.
- `leak.check_alpha` reports every FC1 expression "untestable": the scores come from disk and the synthetic panel has no CIKs.
- I also ran the same-day, future-rows and look-back tests with every laid input seeded as a synthetic array (`ctx.get` keys `r2fc1_v_*` and `r2fc1_age_*`). This covers the panel-level logic: hold, gating, residualisation, scaling. All 41 pass.
- `tests/test_alpha_lookback_static.py` passes.

**Look-back (decision 12):**
- At most 16 quarters: the seasonal variant reads exactly 16.
- The 3-year norm of FC1(f) would have read 21 quarters, so it runs as a 2-year norm (`__seas`).

## 2. Expressions tried (`ex`, 2012-2021)

Each cell shows, in order:
- gross Sharpe at the best-gross half-life (that half-life in brackets);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal, at the best-gross half-life (equal to the h0 one wherever h = 0);
- IC t (Newey-West);
- daily turnover at the best-gross half-life;
- net Sharpe at the best-net half-life.

**Styled** = industry + beta, volatility and size; it is the headline (FC1 is not a style thesis). **Plain** = industry only.

| Name | Styled | Plain |
|---|---|---|
| **Batch 1: the catalogue's variants and controls** | | |
| `(main)`: revenue acc / own sd, hold 60 (FC1 a) | 0.55 (h0) · 0.55 · 0.48 · 4.3 · 0.077 · 0.15 | 0.35 (h0) · 0.35 · 0.39 · 4.1 · 0.074 · −0.01 |
| `__gp`: gross profit, `g = SD4/assets[4]` (b) | 0.49 (h60) · −0.10 · 0.34 · 2.5 · 0.033 · 0.16 | 0.30 (h60) · −0.15 · 0.34 · 2.5 · 0.031 · 0.03 |
| `__op`: operating income (c) | −0.02 (h10) · −0.19 · −0.18 · 1.8 · 0.044 · −0.43 | 0.13 (h20) · −0.10 · 0.06 · 2.1 · 0.039 · −0.22 |
| `__cfo`: operating cash flow (e) | 0.57 (h60) · 0.19 · 0.51 · 3.7 · 0.038 · 0.03 | 0.41 (h60) · 0.25 · 0.42 · 3.8 · 0.038 · −0.08 |
| `__comp`: mean rank of a-c (d) | 0.42 (h40) · 0.39 · 0.24 · 4.1 · 0.034 · 0.06 | 0.31 (h40) · 0.28 · 0.32 · 4.0 · 0.033 · 0.02 |
| `__seas`: sequential growth against the 2-year seasonal norm (f, capped) | 0.38 (h60) · 0.36 · 0.15 · 3.4 · 0.031 · 0.05 | 0.22 (h0) · 0.22 · 0.22 · 3.5 · 0.075 · −0.08 |
| `__raw`: acc unscaled | 0.69 (h0) · 0.69 · 0.62 · 4.8 · 0.077 · 0.17 | 0.63 (h0) · 0.63 · 0.70 · 4.6 · 0.075 · 0.01 |
| `__ni`: net income (the old `fund_accel` line) | −0.06 (h40) · −0.06 · −0.22 · 2.5 · 0.038 · −0.57 | 0.05 (h40) · 0.03 · 0.03 · 2.6 · 0.037 · −0.40 |
| `__ctrl_sue`: control, revenue SUE held 60 | 0.55 (h0) · 0.55 · 0.34 · 6.2 · 0.072 · 0.31 | 0.37 (h0) · 0.37 · 0.39 · 5.7 · 0.069 · 0.19 |
| `__ctrl_esue`: control, EPS SUE held 60 (PEAD) | 0.40 (h0) · 0.40 · 0.20 · 7.1 · 0.073 · −0.17 | 0.31 (h0) · 0.31 · 0.43 · 6.8 · 0.070 · −0.21 |
| **Batch 2: the catalogue's predictions and two questions (planned with batch 1)** | | |
| `__fresh20`: first 20 sessions only (gated) | 0.44 (h60) · 0.29 · 0.28 · 2.9 · 0.036 · 0.06 | 0.19 (h0) · 0.19 · 0.20 · 2.8 · 0.270 · −0.11 |
| `__posg`: growth > 0 in both quarters (gated) | 0.59 (h0) · 0.59 · 0.54 · 4.0 · 0.079 · 0.06 | 0.34 (h0) · 0.34 · 0.40 · 4.0 · 0.076 · −0.08 |
| `__small`: less liquid half (gated) | 0.71 (h0) · 0.71 · 0.73 · 3.2 · 0.095 · 0.16 | 0.54 (h0) · 0.54 · 0.63 · 3.4 · 0.091 · 0.06 |
| `__xsue`: main ⟂ revenue SUE | 0.25 (h0) · 0.25 · 0.31 · 1.3 · 0.079 · −0.32 | 0.10 (h0) · 0.10 · 0.17 · 1.3 · 0.076 · −0.37 |
| `__xlev`: main ⟂ growth level G4 | 0.44 (h60) · 0.29 · 0.39 · 2.3 · 0.030 · 0.05 | 0.30 (h60) · 0.17 · 0.38 · 2.5 · 0.029 · 0.02 |
| `__xbase`: main ⟂ last quarter's growth G4[1] | 0.65 (h0) · 0.65 · 0.57 · 5.3 · 0.077 · 0.22 | 0.40 (h0) · 0.40 · 0.42 · 4.8 · 0.075 · 0.02 |
| `__state`: no 60-session hold | 0.59 (h0) · 0.59 · 0.53 · 4.6 · 0.052 · 0.11 | 0.43 (h0) · 0.43 · 0.49 · 4.5 · 0.050 · −0.04 |
| `__z`: z transform | 0.57 (h60) · 0.54 · 0.43 · 3.9 · 0.031 · 0.26 | 0.37 (h0) · 0.37 · 0.39 · 3.8 · 0.077 · 0.08 |
| `__vs`: inverse-vol sizing | 0.71 (h0) · 0.71 · 0.67 · 4.3 · 0.081 · 0.15 | 0.47 (h0) · 0.47 · 0.51 · 4.1 · 0.079 · −0.00 |
| **Batch 3: after diagnosis 1** | | |
| `__raw_xbase`: unscaled ⟂ G4[1] | 0.52 (h0) · 0.52 · 0.32 · 5.5 · 0.079 · 0.27 | 0.44 (h0) · 0.44 · 0.44 · 4.9 · 0.076 · 0.16 |
| `__shrink`: acc / (own sd + cross-sectional median sd) | 0.56 (h0) · 0.56 · 0.49 · 4.4 · 0.077 · 0.15 | 0.47 (h0) · 0.47 · 0.52 · 4.3 · 0.075 · 0.00 |
| `__blend_sue`: mean rank of unscaled acc and revenue SUE | 0.73 (h0) · 0.73 · 0.66 · 6.8 · 0.076 · 0.35 | 0.58 (h0) · 0.58 · 0.76 · 6.5 · 0.074 · 0.22 |
| `__ni_mcap`: NI acceleration in dollars / market cap (the old `fund_accel` form) | 0.11 (h0) · 0.11 · 0.04 · 2.9 · 0.078 · −0.74 | 0.26 (h0) · 0.26 · 0.25 · 3.1 · 0.077 · −0.47 |
| `__op_mcap`: the same for operating income | 0.05 (h10) · −0.19 · −0.06 · 1.8 · 0.045 · −0.46 | 0.25 (h10) · −0.01 · 0.24 · 2.1 · 0.045 · −0.17 |
| **`__acc2`: two-quarter acceleration G4 − G4[2], unscaled** | **0.82 (h0) · 0.82 · 0.81 · 6.1 · 0.074 · 0.43** | 0.57 (h0) · 0.57 · 0.74 · 5.4 · 0.072 · 0.13 |
| `__decay`: unscaled acc, linear decay over 60 sessions | 0.77 (h0) · 0.77 · 0.71 · 5.1 · 0.081 · 0.15 | 0.71 (h0) · 0.71 · 0.78 · 5.0 · 0.079 · −0.00 |
| `__rev_cfo`: mean rank of unscaled revenue acc and the cash-flow acc | 0.64 (h0) · 0.64 · 0.59 · 5.3 · 0.089 · 0.14 | 0.63 (h0) · 0.63 · 0.71 · 5.2 · 0.088 · 0.00 |
| `__raw_vs`: unscaled, inverse-vol sizing | 0.83 (h0) · 0.83 · 0.79 · 4.8 · 0.081 · 0.13 | 0.74 (h0) · 0.74 · 0.82 · 4.6 · 0.079 · −0.01 |
| `__raw_small`: unscaled, less liquid half (gated) | 0.68 (h0) · 0.68 · 0.69 · 3.4 · 0.094 · 0.16 | 0.60 (h0) · 0.60 · 0.67 · 3.7 · 0.090 · 0.05 |
| **Batch 4: around `__acc2`** | | |
| `__acc3`: G4 − G4[3] | 0.86 (h0) · 0.86 · 0.85 · 5.4 · 0.073 · 0.42 | 0.51 (h0) · 0.51 · 0.64 · 4.6 · 0.071 · 0.11 |
| `__accm4`: G4 − mean(G4[1..4]) | 0.68 (h0) · 0.68 · 0.61 · 5.1 · 0.074 · 0.20 | 0.46 (h0) · 0.46 · 0.60 · 4.7 · 0.072 · 0.00 |
| `__acc2_sur`: `__acc2` / its own 8-quarter sd | 0.75 (h0) · 0.75 · 0.73 · 5.7 · 0.074 · 0.39 | 0.49 (h0) · 0.49 · 0.62 · 5.2 · 0.072 · 0.15 |
| `__acc2_xsue`: `__acc2` ⟂ revenue SUE | 0.48 (h0) · 0.48 · 0.54 · 1.7 · 0.078 · −0.06 | 0.34 (h0) · 0.34 · 0.41 · 1.7 · 0.075 · −0.22 |
| `__acc2_vs`: inverse-vol sizing | 0.90 (h0) · 0.90 · 0.94 · 6.1 · 0.078 · 0.42 | 0.61 (h0) · 0.61 · 0.81 · 5.4 · 0.076 · 0.10 |
| `__acc2_decay`: linear decay over 60 sessions | 0.81 (h0) · 0.81 · 0.80 · 6.2 · 0.080 · 0.45 | 0.54 (h0) · 0.54 · 0.70 · 5.5 · 0.078 · 0.14 |
| `__acc2_small`: less liquid half (gated) | 0.67 (h0) · 0.67 · 0.63 · 4.2 · 0.091 · 0.24 | 0.52 (h0) · 0.52 · 0.61 · 4.1 · 0.087 · 0.08 |
| `__acc2_gp`: gross profit, `g − g[2]` | 0.44 (h40) · 0.38 · 0.31 · 5.1 · 0.030 · 0.13 | 0.34 (h0) · 0.34 · 0.39 · 4.9 · 0.076 · −0.02 |
| `__acc2_cfo`: cash flow, `g − g[2]` | 0.59 (h0) · 0.59 · 0.51 · 6.1 · 0.080 · 0.03 | 0.47 (h0) · 0.47 · 0.45 · 5.9 · 0.079 · −0.09 |
| `__acc2_op`: operating income, `g − g[2]` | 0.49 (h0) · 0.49 · 0.39 · 4.9 · 0.082 · −0.19 | 0.63 (h0) · 0.63 · 0.69 · 5.2 · 0.080 · 0.00 |
| **Batch 5: breadth** | | |
| `__acc2_comp`: mean rank of `g − g[2]` for revenue, gross profit, operating income and cash flow | 0.88 (h0) · 0.88 · 0.89 · 7.1 · 0.080 · 0.31 | 0.71 (h0) · 0.71 · 0.92 · 6.6 · 0.078 · 0.12 |
| `__acc2_blend_sue`: mean rank of `__acc2` and revenue SUE | 0.80 (h0) · 0.80 · 0.83 · 7.3 · 0.073 · 0.49 | 0.56 (h0) · 0.56 · 0.79 · 6.8 · 0.071 · 0.28 |

## 3. What I learned

1. **The catalogue's form works, but its own-history scaling hurts.**
   - Main: styled 0.55, IC t 4.3, residual Sharpe 0.48.
   - The same acceleration unscaled (`__raw`) scores 0.69 (plain 0.35 → 0.63).
   - Diagnosis: the sd of 8 past accelerations is a noisy denominator. For firms with steady growth it blows small accelerations up to the clip.
   - Shrinking the scale toward the cross-sectional median (`__shrink`, 0.56) did not recover the loss.
   - The same holds for the two-quarter change: `__acc2_sur` 0.75 vs `__acc2` 0.82.
2. **One-quarter acceleration is mostly the revenue surprise plus a base effect.**
   - In the frames, `acc` correlates (rank) 0.30 with revenue SUE and −0.35 with last quarter's growth. A strong quarter a year ago mechanically produces a deceleration.
   - Removing the base effect helps (`__xbase` 0.65), and that version's P&L is 0.80 correlated with revenue SUE.
   - Removing the revenue SUE leaves little (`__xsue` 0.25, IC t 1.3).
   - The revenue SUE alone (`__ctrl_sue`) earns as much as the main score (0.55), with a higher IC t (6.2).
   - So "acceleration as new information" barely survives the one-quarter form.
3. **The two-quarter change carries the thesis** (`__acc2`, `g − g[2]`). This was the turning point:
   - gross 0.82 at h0, 0.61-0.74 at every half-life, residual 0.81, IC t 6.1, net 0.43 at h40;
   - only 0.56 P&L-correlated with the one-quarter version (h0 P&L);
   - nearly twice as much left after removing the SUE (`__acc2_xsue` 0.48 vs 0.25), though its IC t is only 1.7.
   - Reading: a growth change sustained over two quarters is less contaminated by one-quarter base noise. It is closer to "the growth rate has changed", which is the thesis.
   - It is a plateau, not a spike: `__acc3` 0.86, `__accm4` 0.68, `__acc2_decay` 0.81, `__acc2_vs` 0.90.
4. **Two-quarter acceleration works on every line; one-quarter acceleration did not:**

   | Line | One-quarter, best (h0) | Two-quarter, best (h0) |
   |---|---|---|
   | Gross profit | 0.49 (−0.10) | 0.44 (0.38) |
   | Operating income | −0.02 (−0.19) | 0.49 (0.49); plain 0.63 |
   | Cash flow | 0.57 (0.19) | 0.59 (0.59), IC t 6.1 |

   - The breadth composite `__acc2_comp` is the strongest reading: 0.88, residual 0.89, IC t 7.1, plain 0.71. It is 0.86 correlated with `__acc2`.
   - Cash-flow acceleration is the most different line (P&L correlation 0.33 with `__acc2`).
5. **Price-scaled profit acceleration (the old `dx_fund_accel` form) is dead on this panel.**
   - `__ni_mcap` 0.11, `__op_mcap` 0.05; net-income acceleration over assets is −0.06.
   - The old 0.74 (top 1,000, 2012-2019) does not carry over. The revenue line is the useful one.
6. **The catalogue's predictions:**

   | Prediction | Result |
   |---|---|
   | Stronger in the smaller half | Partly. The P&L of the main score comes from the low and mid liquidity terciles (styled Sharpe 0.60 / 0.41 / 0.04). Gating to the less liquid half lifts the one-quarter score (0.55 → 0.71) but not `__acc2` (0.67 < 0.82). `__acc2`'s IC is higher among liquid names (0.0035 / 0.0053 / 0.0059 by tercile), and its P&L is spread (0.49 / 0.70 / 0.49). |
   | Stronger in the first 20 sessions | No as a gated book (`__fresh20` 0.29 at h0): a book of recent reporters only is seasonal and concentrated. But the half-life profile says the first days matter (point 7), and linear decay helps the one-quarter score (`__decay` 0.77 vs `__raw` 0.69). |
   | Stronger when growth is positive in both quarters | Barely (`__posg` 0.59 vs 0.55). |
   | Doubt it if the revenue and operating-income variants differ in sign | One-quarter: operating income is flat while revenue works. Two-quarter: same sign. |

7. **The one-quarter scores are U-shaped across half-lives.**
   - Main: h0 0.55, h5 0.20, h60 0.48. The two-quarter scores and the SUE control are much flatter.
   - Smoothing delays entry after a release, and the first days after a release carry part of the edge.
   - Inverse-vol sizing adds a little everywhere (`__vs`, `__raw_vs`, `__acc2_vs`).
8. **The long side earns most of it.**
   - `__acc2` styled: long-side Sharpe 0.86, short side 0.27.
   - Main: long 0.99, short −0.24.
   - Accelerating firms outperform more than decelerating ones underperform.
9. **Not concentrated.**
   - `__acc2`: top-10 names give 6% of P&L, top 1% of name-days 12% (absolute).
   - Returns clipped at ±30% give 0.87 vs 0.82.
   - The largest name-days are biotech jumps (MGNX +231% on 2020-05-06, ZGNX, ITMN), none flagged suspect.
   - Momentum beta 0.22, R² 0.33 against momentum and reversal, residual Sharpe 0.81. The score does not use returns, so no 21-day reversal control was needed.

## 4. Robustness of the chosen ones

**`__acc2`:**
- **Parameters:** a plateau over the reach of the change (`g[2]` 0.82, `g[3]` 0.86, mean of `g[1..4]` 0.68), with or without the own-history scale (0.75), decay (0.81) and sizing (0.90).
- **Half-lives:** 0.61-0.82 at every half-life.
- **Neutralisation:** plain 0.57; styled-plain P&L correlation 0.91.
- **Size:** positive in all three liquidity terciles.
- **Years:** positive in 8 of 10 (2016 −0.4, 2020 −0.2).
- **Eras: a clear decline.** Styled gross Sharpe at h0 2.15 (2012-14), 0.96 (2015-19), 0.13 (2020-21); at h40 2.13 / 0.39 / 0.44.
  - The one-quarter main shows the same: 0.60 / 0.89 / 0.14.
  - So does `__acc2_comp`: 1.90 / 1.18 / 0.16.
  - The revenue-SUE control is steadier: 0.42 / 0.74 / 0.53.
  - 2020-21 had huge COVID base effects, which this construction (year-on-year against year-on-year) reads as acceleration.

**`__decay`** (one-quarter, unscaled, decayed):
- Eras 1.46 / 0.82 / 0.28 at h0.
- 9 of 10 years positive.
- Plain 0.71 is higher than in the `__acc2` family.

**`__acc2_cfo`:**
- IC t 6.1, but unstable across half-lives (h0 0.59, h2 0.25, h60 0.46).
- By year: 2017 3.3, 2020 −1.7.
- By era 0.35 / 1.39 / −0.31: unlike revenue, it worked in 2015-19.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · residual · IC t · net | Plain: gross · h0 · residual · net | By year (styled, best-gross h) | Half-lives (styled) |
|---|---|---|---|---|
| `__acc2` (main) | 1.19 (h0) · 1.19 · 1.23 · 2.3 · 0.50 | 1.06 · 1.06 · 1.32 · 0.58 | 2022 3.6, 2023 −1.5 | 1.19 / 0.64 / 0.40 / 0.40 / 0.33 / 0.20 / 0.08 |
| `__decay` | 1.06 (h0) · 1.06 · 1.08 · 2.5 · 0.19 | 1.24 · 1.24 · 1.54 · 0.62 | 2022 3.2, 2023 −1.1 | 1.06 / 0.45 / 0.16 / −0.19 / … |
| `__acc2_cfo` | 1.62 (h2) · 1.32 · 1.71 · 2.0 · 0.98 | 1.70 · 1.20 · 2.01 · 1.02 | 2022 0.8, 2023 2.7 | 1.32 / 1.62 / 1.49 / 1.43 / 1.36 / 1.40 / 1.13 |

- All three keep their sign and are stronger than on `ex`. Two years is short.
- The two revenue expressions earn everything in 2022 and lose in 2023.
- Their `cf` edge is fast: `__acc2` falls from 1.19 at h0 to 0.08 at h60, whereas on `ex` it held 0.6-0.7 at every half-life.
- The cash-flow acceleration is positive in both years and at every half-life.

## 6. Recommendation

**Main: `r2_fc1_growth_accel_sur__acc2`.**
- Score: the change in year-on-year revenue growth over two quarters, `ln(rev/rev[4]) − ln(rev[2]/rev[6])`, unscaled. Dated by the earnings release, held 60 sessions, ranked, styled neutralisation, traded unsmoothed.
- `ex`: gross 0.82 at h0 (0.72 at h60), residual Sharpe 0.81, IC t 6.1, net 0.43.
- `cf`: gross 1.19, net 0.50.

**Runners-up (run on `cf`):**
- `__decay`: the catalogue's one-quarter acceleration, unscaled and decayed linearly over the hold. `ex` 0.77; `cf` 1.06. Its P&L is 0.55 correlated with the main's.
- `__acc2_cfo`: two-quarter cash-flow acceleration. `ex` 0.59; `cf` 1.62. Its P&L is 0.33 correlated with the main's, and it is the most diversifying line.

**Also worth the user's look (not run on `cf`):**
- `__acc2_comp`: the breadth composite of the four lines. Best on `ex` (0.88, residual 0.89, IC t 7.1, plain 0.71), but 0.86 correlated with the main.
- `__acc2_blend_sue`: best net on `ex` (0.49).
- `__acc2_vs`: inverse-vol sizing of the main (0.90).

**The catalogue's own expression** (`r2_fc1_growth_accel_sur`) is kept as the reference: 0.55 gross, residual 0.48.

**Expressions tried:** 41 (39 FC1 readings and 2 controls), all kept in the registry.

**For the user to judge:**
- **The era decline** on `ex` (2012-14 strong, 2020-21 near zero), set against a strong 2022 on `cf`. Whether the signal decays or is just hurt by COVID base effects is open.
- **Overlap with the earnings surprise.** The one-quarter form is largely the revenue surprise. The two-quarter form adds something beyond it (`__acc2_xsue` 0.48), but with a weak IC (t 1.7). In a combined model, FC1 will share much of its P&L with SUE-type alphas: `__acc2` P&L correlation 0.53 with revenue SUE and 0.58 with EPS SUE.
- **Levers if costs matter.** Turnover is about 7.5% a day at h0, mostly churn at releases.
  - Net is positive only at h40 (`__acc2` 0.43), where `ex` gross holds but `cf` gross falls.
  - Trading only on the release day and holding (no daily re-rank) would cut turnover.

## 7. Harness gaps or data problems

- **The leak harness cannot test fundamental alphas.** `check_alpha` reports them "untestable": the synthetic panel's ids map to no CIKs. I seeded every laid array through `ctx.get` keys myself (scratch `leakcheck.py`). A standard hook for seeding the `lay` output of `dx._fn_data` would let the gate test these.
- **`lag_join` collisions.** It drops nothing and always writes `end_l`, so several lags of one frame collide. I wrapped it (`_lag`) to rename and drop.
- **The registry hash covers the whole module source.** I edited the module (appended batches) while earlier batches were queued or recorded, so each batch's rows carry a different module hash. Re-running an old name in a fresh process gives another hash (expected, but it means "the same alpha" is not one hash).
- **The slot wait was about 37 minutes** before the first batch started. Each two-way evaluation then took about 12-50 s, much less than the 40-110 s in the brief.
- **Process slip.** One diagnostic print of a frame (Apple's last 6 quarters, to check the construction) showed fundamentals for 2025-2026 periods (revenue and dates only, no returns or results). Afterwards I filtered every frame diagnostic to period ends before 2022. No score or evaluation used 2024+.

## Point-in-time fix (2026-12-18)

**What was wrong.** Every quantity was dated by the latest `avail` of all its inputs, lagged quarters included (`_standardise`, the `acc__av` / `acc2__av` dating in `_growth`, `_seas_frame`). When a lagged value (last year's revenue or assets, an earlier quarter's growth, a value in the standardisation history) was first published after the quarter's own value, the full data moved the row later. A real-time build (only filings public by then) showed the quarter at its own date instead, from fewer lags, or as NaN hiding older quarters. So what the panel showed on a date depended on a later filing.
- The audit (real-data truncation at 5 cutoffs) found 0 differing universe name-sessions for the main `__acc2` and the h0 pick `__acc2_vs`, but value/age mismatches of up to about 1,500 cells per quantity and cutoff in the `acc_sur`-type, `acc3`, `accm4` and seasonal quantities.

**The fix** (FC10's rule):
- Every quantity of a quarter is dated at the quarter's own value's availability (`y__av`: the release for revenue and net income, the 10-Q for the other lines). Rows never move later.
- A lagged input (`x[4]`, `assets[4]`, `g[1..4]`, the 8 (7 for the seasonal score) values of the standardisation history, the seasonal lags) counts only if it was public by then; otherwise it is missing.
- `_standardise` is used only by FC1, so it was changed in place (signature unchanged). Alpha names, descriptions and the main are unchanged.

**Truncation check after the fix.** Frames rebuilt from fundamentals rows with `avail` before each cutoff (2013-05-06, 2015-11-02, 2018-02-20, 2020-08-10, 2021-11-15) and compared with the full data:
- Frame side: 0 moved, 0 missing, 0 date and 0 value mismatches for all 8 quantities (`g`, `acc`, `acc2`, `acc_sur`, `acc2_sur`, `acc_sd`, `acc3`, `accm4`) of all 7 lines, and for the seasonal score, at every cutoff.
- Panel side (laid values and ages of up to 18 quantities across the lines and the seasonal score): 0 mismatches at every cutoff. `__acc2` held 60 sessions: 0 differing universe name-sessions. The last cutoff was checked on its 500 preceding sessions, the other four on every session before the cutoff.
- The seeded leak checks (scratch `FC1/leakcheck.py`: same-day, future rows, 4-year look-back) pass for all 41; `tests/test_alpha_lookback_static.py` and `tests/test_dx_fn.py` pass. Scripts: scratch `FCfix/frames.py`, `laid.py`, `laid_lean.py`.

**Re-run.** All 41 FC1 expressions re-run on `ex`. Gross Sharpe, before → after ("before" = the latest stored `ex` run on the current panel):

| Expression | Styled h0 | Styled best (h) | Plain h0 | Plain best (h) |
|---|---|---|---|---|
| `__acc2` (main) | 0.81 → 0.81 | 0.81 (0) → 0.81 (0) | 0.56 → 0.55 | 0.56 (0) → 0.55 (0) |
| `__decay` (runner-up) | 0.77 → 0.77 | 0.77 (0) → 0.77 (0) | 0.71 → 0.71 | 0.71 (0) → 0.71 (0) |
| `__acc2_cfo` (runner-up) | 0.59 → 0.60 | 0.59 (0) → 0.60 (0) | 0.48 → 0.49 | 0.48 (0) → 0.49 (0) |
| `__acc2_vs` (h0 pick) | 0.89 → 0.88 | 0.89 (0) → 0.88 (0) | 0.60 → 0.59 | 0.60 (0) → 0.59 (0) |
| `(catalogue)` | 0.55 → 0.59 | 0.55 (0) → 0.59 (0) | 0.35 → 0.38 | 0.35 (0) → 0.38 (0) |
| `__seas` | 0.36 → 0.31 | 0.37 (60) → 0.31 (0) | 0.21 → 0.34 | 0.21 (0) → 0.34 (0) |

- Mean change of the styled h0 over the 41: +0.00 (mean absolute 0.02). Only `__seas` moved by more than 0.1 (plain +0.13, styled −0.05).
- The main and the picks are unchanged to 0.01, as the audit predicted. The main stays `__acc2`; its `cf` result (section 5) stands, and no new `cf` run was made.

## Point-in-time fix 2 (2026-12-19)

**What was wrong.** In `_growth` the rows without the line's own value were dropped before last year's quarter and assets were matched. For the assets-scaled lines, a year-ago quarter whose assets were public but whose line value was first published later could be matched only once that value appeared. So `g` (and rarely `acc3`) was missing in real time but present in the full data. A 33-cutoff sweep found 1-2 rows at 2 cutoffs (net income).

**The fix:** the lags are matched before that filter, over every period end (inputs public after the quarter's own value still do not count). In the assets-scaled lines (net income, CFO, gross profit, operating income, inventory) 1-92 values change per quantity; the revenue frame (the main `__acc2`) and the market-cap-scaled lines are unchanged. 0 truncation differences at 33 cutoffs. 10 expressions change: `__acc2_cfo`, `__acc2_comp`, `__acc2_gp`, `__acc2_op`, `__cfo`, `__comp`, `__gp`, `__ni`, `__op`, `__rev_cfo`.

**Re-run:** pending, on `ex` after the panel rebuild (coordinator; list in scratch `fixes/fq_rerun.md`). The `cf` result above predates the fix.

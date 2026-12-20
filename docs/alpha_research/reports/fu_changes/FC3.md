# FC3 · `fund_breadth`: how many line items improve together

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: `src/veyra/research/alphas/r2/fu_changes.py` (FC3 section, after FC1). All 49 expressions are registered (names `r2_fc3_fund_breadth[__variant]`).*

## 1. Mechanism

Improvement across many independent lines of the statements (growth, margins, cash flow, asset use, working capital) is harder to manufacture than a big move in one line, and should persist longer. The market reacts mostly to the headline (EPS, revenue), so the breadth behind it is priced slowly.

**Catalogue form.** Ten yes/no signals per quarter, each 1 if the line improved on the same quarter a year earlier:
1. revenue growth `G4(rev) > 0`;
2. gross margin up;
3. operating margin up;
4. net income up;
5. operating cash flow up;
6. asset turnover `rev / assets[1]` up;
7. SG&A / revenue down;
8. receivables growing slower than revenue;
9. inventory growing slower than revenue;
10. `cfo > net income`.

Score = share of available signals equal to 1, minus 0.5; at least 6 of 10 available; dated at the 10-Q/10-K (`t_Q`); a state signal (kept until the next quarter replaces it, NaN after 500 days by the panel rule).

**Implementation choices:**
- Asset turnover uses `AX = assets − op_lease_liab` (D5), so the ASC 842 step in 2019 does not read as a turnover fall.
- Signals 4 and 5 are signs of `SD4`, so they need no scaler. Their magnitudes (used in the composites) are `SD4 / assets[4]`. Signal 10's magnitude is `(cfo − ni) / AX[1]`.
- Every signal also has a magnitude `m1..m10`, oriented so that > 0 is an improvement. It agrees with the yes/no signal on every row.

**Timing (decision 1):**
- One row per company × period end, for quarters with a `revenue_q`.
- The row is dated `t_Q`: the latest of the quarter's own `assets`, `cfo_q` and `revenue_q` availability (the filing date + 1 day).
- **A signal counts only if every input it reads, current and lagged, was public by `t_Q`.**
  - A first version dated the row by the latest input instead.
  - 8.5% of quarters (2011-2021) then had an input first reported in a later filing, mostly `gross_profit_q` (7,067 of 9,543 rows) and `op_income_q`/`sga_q`. That pushed the score as much as a year past the filing (99th percentile 424 days after period end).
  - Now such a signal is missing at `t_Q` and the score is dated at the filing (99th percentile 312 days, the late filers themselves).
- Laid on the panel with `dx._fn_data.lay`. A quarter whose score cannot be computed hides older quarters.
- Checked in the frame: no row is dated before its own quarter's revenue or assets availability (0 of 112,493 rows, 2011-2021).

**Leak checks:**
- `leak.check_alpha` reports every FC3 expression "untestable" (the synthetic ids map to no CIK), except the ROA control, which passes.
- I ran the same-day, future-rows and 4-year look-back tests (`assert_no_same_day_leak`, `assert_no_future_rows`, `assert_lookback_cap`) with every laid quantity seeded through `ctx.get` as a synthetic quarterly step:
  - keys `r2fc3_v_<q>` and `r2fc3_age_<q>` for the scores `brd`, `brd_chg`, `brd_inc`, `brd_m4`, `brd_db`, `brd_grp`, `brd_nohead`, `brd_cash`, `brd_tenq` and the magnitudes `m1..m10`;
  - a new value every 63 sessions, staggered by name, 5% NaN;
  - this is FQ2's method.
- All 49 pass. This covers the panel-side code: holds, decay, gates, residuals on the SUE and ROA panels, rank composites and sizing. The frame side is dated by construction (above).
- Script: scratch `FC3/leakcheck.py`.
- `tests/test_alpha_lookback_static.py` passes; FC3 adds no grid parameters.

**Look-back (decision 12):**
- The signals read 5 quarters back (last year's turnover divides by `AX[5]`).
- The change reads 6 quarters, the four-quarter mean 8.
- With the 500-day panel rule the oldest period end read is under 3.5 years before the score date.

## 2. Expressions tried (`ex`, 2012-2021)

Each cell shows, in order:
- gross Sharpe at the best-gross half-life (that half-life in brackets);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal, at the best-gross half-life;
- IC t (Newey-West);
- daily turnover at the best-gross half-life;
- net Sharpe at the best-net half-life.

**Styled** = industry + beta, volatility and size; it is the headline (FC3 is not a style thesis). **Plain** = industry only.

| Name | What is different | Styled | Plain |
|---|---|---|---|
| **Batch 1: the catalogue's variants, controls, and predictions (planned together)** | | | |
| `(main)` | share of 10 signals − 0.5 (FC3 a) | 0.53 (h0) · 0.53 · 0.36 · 6.9 · 0.043 · 0.17 | 0.44 (h0) · 0.44 · 0.57 · 6.7 · 0.040 · 0.16 |
| `__chg` | change from last quarter (b) | 0.15 (h0) · 0.15 · 0.07 · 3.8 · 0.056 · −0.31 | 0.22 (h0) · 0.22 · 0.20 · 4.0 · 0.053 · −0.21 |
| `__inc` | income-statement signals 1-4, 7 (c) | 0.37 (h0) · 0.37 · 0.11 · 6.3 · 0.041 · 0.01 | 0.29 (h0) · 0.29 · 0.36 · 6.3 · 0.038 · 0.01 |
| `__m4` | mean of the last 4 quarters (d) | 0.39 (h60) · 0.36 · 0.15 · 5.6 · 0.022 · 0.12 | 0.25 (h60) · 0.23 · 0.25 · 5.4 · 0.020 · 0.04 |
| `__db` | ternary with dead bands (+1 / 0 / −1) | 0.54 (h0) · 0.54 · 0.38 · 7.0 · 0.043 · 0.20 | 0.44 (h0) · 0.44 · 0.58 · 6.8 · 0.040 · 0.17 |
| `__grp` | mean of 4 group shares (correlated lines count once) | 0.48 (h0) · 0.48 · 0.27 · 6.5 · 0.042 · 0.15 | 0.38 (h0) · 0.38 · 0.48 · 6.3 · 0.039 · 0.12 |
| `__mag` | control: mean rank of the 10 magnitudes | 0.52 (h0) · 0.52 · 0.36 · 6.9 · 0.043 · 0.23 | 0.41 (h0) · 0.41 · 0.49 · 6.4 · 0.041 · 0.14 |
| `__h60` | held 60 sessions, then no position | 0.53 (h0) · 0.53 · 0.36 · 6.9 · 0.078 · 0.13 | 0.41 (h0) · 0.41 · 0.52 · 6.7 · 0.076 · 0.10 |
| `__xprof` | ⟂ ROA level (NI ttm / assets) | 0.48 (h0) · 0.48 · 0.27 · 6.5 · 0.043 · 0.12 | 0.45 (h0) · 0.45 · 0.57 · 6.4 · 0.041 · 0.15 |
| `__xctrl` | ⟂ EPS SUE, revenue SUE, ROA | 0.46 (h0) · 0.46 · 0.39 · 4.9 · 0.057 · −0.20 | 0.51 (h0) · 0.51 · 0.57 · 5.3 · 0.056 · −0.05 |
| `__small` | less liquid half (gated) | 0.64 (h0) · 0.64 · 0.47 · 6.5 · 0.055 · 0.27 | 0.57 (h0) · 0.57 · 0.63 · 6.8 · 0.051 · 0.26 |
| `__vs` | inverse-vol sizing | 0.63 (h0) · 0.63 · 0.50 · 6.9 · 0.047 · 0.19 | 0.52 (h0) · 0.52 · 0.70 · 6.7 · 0.045 · 0.17 |
| `__tails` | share ≥ 0.8 or ≤ 0.2 only (gated) | 0.29 (h0) · 0.29 · 0.05 · 4.8 · 0.062 · 0.02 | 0.26 (h60) · 0.25 · 0.28 · 4.6 · 0.026 · 0.07 |
| `__ctrl_roa` | control: ROA level | 0.25 (h0) · 0.25 · 0.32 · 5.6 · 0.031 · −0.02 | −0.05 (h0) · −0.05 · 0.14 · 4.8 · 0.024 · −0.18 |
| **Batch 2: after diagnosis 1 (the headline, the non-headline lines, persistence)** | | | |
| `__xesue` | ⟂ EPS SUE only | 0.64 (h0) · 0.64 · 0.48 · 6.0 · 0.054 · 0.17 | 0.55 (h0) · 0.55 · 0.61 · 5.8 · 0.052 · 0.23 |
| `__xsue2` | ⟂ EPS SUE and revenue SUE | 0.45 (h0) · 0.45 · 0.37 · 4.5 · 0.057 · −0.18 | 0.52 (h0) · 0.52 · 0.55 · 4.8 · 0.055 · −0.01 |
| `__nohead` | 8 signals without revenue growth and NI change | 0.58 (h0) · 0.58 · 0.45 · 6.8 · 0.043 · 0.20 | 0.51 (h0) · 0.51 · 0.64 · 6.7 · 0.041 · 0.18 |
| `__cash` | cash and working capital: signals 5, 8, 9, 10 | 0.63 (h60) · 0.61 · 0.49 · 6.5 · 0.026 · 0.28 | 0.55 (h60) · 0.49 · 0.59 · 6.4 · 0.026 · 0.24 |
| `__late` | only from 60 sessions after `t_Q` (gated) | 0.21 (h60) · −0.21 · 0.01 · 1.0 · 0.036 · −0.10 | 0.06 (h60) · −0.28 · 0.04 · 1.3 · 0.033 · −0.18 |
| `__disagree` | breadth where its sign disagrees with EPS SUE (gated) | 0.51 (h60) · 0.38 · 0.38 · 2.1 · 0.029 · 0.25 | 0.54 (h5) · 0.42 · 0.53 · 1.7 · 0.054 · 0.32 |
| `__xctrl_vs` | `__xctrl`, inverse-vol | 0.41 (h0) · 0.41 · 0.32 · 4.9 · 0.062 · −0.28 | 0.50 (h0) · 0.50 · 0.55 · 5.3 · 0.060 · −0.10 |
| `__nohead_xsue` | `__nohead` ⟂ EPS and revenue SUE | 0.48 (h0) · 0.48 · 0.40 · 4.7 · 0.052 · −0.05 | 0.54 (h0) · 0.54 · 0.56 · 4.9 · 0.050 · 0.10 |
| **Batch 3: after diagnosis 2 (count vs size, which lines)** | | | |
| `__nohead_xesue` | `__nohead` ⟂ EPS SUE | 0.64 (h0) · 0.64 · 0.51 · 5.9 · 0.051 · 0.20 | 0.59 (h0) · 0.59 · 0.65 · 5.8 · 0.049 · 0.26 |
| `__xesue_vs` | `__xesue`, inverse-vol | 0.67 (h0) · 0.67 · 0.51 · 6.0 · 0.059 · 0.18 | 0.59 (h0) · 0.59 · 0.65 · 5.8 · 0.057 · 0.24 |
| `__xesue_small` | `__xesue`, less liquid half (gated) | 0.66 (h0) · 0.66 · 0.49 · 5.2 · 0.067 · 0.16 | 0.61 (h0) · 0.61 · 0.60 · 5.2 · 0.063 · 0.18 |
| `__cash_xesue` | `__cash` ⟂ EPS SUE | 0.66 (h60) · 0.64 · 0.52 · 5.8 · 0.027 · 0.27 | 0.65 (h60) · 0.53 · 0.65 · 5.7 · 0.026 · 0.29 |
| `__cash_vs` | `__cash`, inverse-vol | 0.66 (h60) · 0.65 · 0.52 · 6.5 · 0.030 · 0.22 | 0.57 (h60) · 0.54 · 0.62 · 6.4 · 0.030 · 0.18 |
| `__xmag` | main ⟂ `__mag`: the count beyond the size | 0.05 (h0) · 0.05 · −0.00 · 2.1 · 0.050 · −0.59 | 0.16 (h5) · 0.16 · 0.29 · 3.2 · 0.036 · −0.11 |
| `__decay` | main decayed linearly over 60 sessions | 0.59 (h0) · 0.59 · 0.45 · 6.7 · 0.086 · 0.13 | 0.47 (h0) · 0.47 · 0.60 · 6.5 · 0.083 · 0.10 |
| `__line1` | diagnostic: revenue growth G4 alone | 0.41 (h0) · 0.41 · 0.13 · 5.0 · 0.037 · 0.17 | 0.22 (h0) · 0.22 · 0.09 · 4.1 · 0.033 · 0.04 |
| `__line2` | gross margin change alone | 0.31 (h0) · 0.31 · 0.12 · 5.7 · 0.040 · −0.09 | 0.24 (h0) · 0.24 · 0.28 · 5.7 · 0.037 · −0.11 |
| `__line3` | operating margin change alone | 0.09 (h0) · 0.09 · −0.21 · 4.8 · 0.042 · −0.29 | 0.07 (h0) · 0.07 · −0.00 · 4.8 · 0.040 · −0.25 |
| `__line4` | NI change / assets[4] alone | 0.13 (h0) · 0.13 · −0.09 · 6.2 · 0.044 · −0.27 | 0.08 (h0) · 0.08 · 0.13 · 6.0 · 0.042 · −0.26 |
| `__line5` | **CFO change / assets[4] alone** | **0.93 (h0) · 0.93 · 0.84 · 9.4 · 0.047 · 0.52** | 0.75 (h0) · 0.75 · 0.84 · 8.8 · 0.045 · 0.33 |
| `__line6` | asset turnover change alone | 0.47 (h60) · 0.46 · 0.36 · 4.7 · 0.024 · 0.15 | 0.35 (h0) · 0.35 · 0.41 · 4.4 · 0.037 · 0.03 |
| `__line7` | SG&A ratio fall alone | 0.22 (h0) · 0.22 · 0.00 · 3.1 · 0.042 · −0.16 | 0.19 (h0) · 0.19 · 0.11 · 3.2 · 0.040 · −0.17 |
| `__line8` | G4(rev) − G4(receivables) alone | 0.46 (h0) · 0.46 · 0.40 · 3.6 · 0.042 · −0.07 | 0.44 (h0) · 0.44 · 0.43 · 3.8 · 0.040 · 0.03 |
| `__line9` | G4(rev) − G4(inventory) alone | 0.45 (h0) · 0.45 · 0.26 · 5.0 · 0.040 · 0.08 | 0.36 (h0) · 0.36 · 0.33 · 5.0 · 0.038 · 0.04 |
| `__line10` | (CFO − NI) / AX[1] alone | 0.74 (h40) · 0.63 · 0.64 · 3.1 · 0.030 · 0.40 | 0.57 (h40) · 0.55 · 0.45 · 1.4 · 0.029 · 0.30 |
| **Batch 4: the lines only the 10-Q shows** | | | |
| `__tenq` | breadth over signals 5, 6, 8, 9, 10 (≥ 3) | 0.66 (h0) · 0.66 · 0.54 · 6.8 · 0.044 · 0.30 | 0.57 (h0) · 0.57 · 0.63 · 6.7 · 0.042 · 0.25 |
| `__tenq_vs` | `__tenq`, inverse-vol | 0.74 (h0) · 0.74 · 0.62 · 6.8 · 0.048 · 0.22 | 0.64 (h0) · 0.64 · 0.71 · 6.7 · 0.046 · 0.18 |
| `__tenq_mag` | mean rank of the five 10-Q magnitudes | 0.83 (h0) · 0.83 · 0.77 · 7.4 · 0.045 · 0.50 | 0.70 (h0) · 0.70 · 0.76 · 6.9 · 0.044 · 0.36 |
| `__blend5` | mean rank of breadth and the CFO change | 0.84 (h0) · 0.84 · 0.78 · 8.8 · 0.045 · 0.42 | 0.68 (h0) · 0.68 · 0.87 · 8.4 · 0.043 · 0.34 |
| `__x5` | main ⟂ the CFO change | 0.27 (h0) · 0.27 · −0.01 · 4.7 · 0.044 · −0.15 | 0.27 (h0) · 0.27 · 0.32 · 5.0 · 0.041 · −0.06 |
| **Batch 5: around the 10-Q composite** | | | |
| **`__tenq_mag_vs`** | **`__tenq_mag`, inverse-vol** | **0.89 (h0) · 0.89 · 0.84 · 7.4 · 0.049 · 0.42** | 0.75 (h0) · 0.75 · 0.81 · 6.9 · 0.048 · 0.25 |
| `__blend5_vs` | `__blend5`, inverse-vol | 0.96 (h0) · 0.96 · 0.96 · 8.8 · 0.049 · 0.44 | 0.77 (h0) · 0.77 · 1.02 · 8.4 · 0.048 · 0.33 |
| `__tenq_x5` | the other four 10-Q lines (mean rank) ⟂ the CFO change | 0.64 (h0) · 0.64 · 0.55 · 3.8 · 0.044 · 0.25 | 0.60 (h0) · 0.60 · 0.55 · 3.2 · 0.042 · 0.22 |
| `__tenq_xesue` | `__tenq` ⟂ EPS SUE | 0.72 (h0) · 0.72 · 0.60 · 6.3 · 0.047 · 0.31 | 0.66 (h60) · 0.65 · 0.66 · 6.1 · 0.025 · 0.33 |
| `__tenq_n4` | `__tenq` with ≥ 4 of 5 available | 0.59 (h0) · 0.59 · 0.44 · 6.3 · 0.044 · 0.25 | 0.51 (h0) · 0.51 · 0.57 · 6.2 · 0.042 · 0.20 |

## 3. What I learned

1. **The catalogue's form works, mostly as post-earnings drift and momentum.**
   - Main: styled 0.53, IC t 6.9, positive in 7 of 10 years.
   - Its P&L is 0.77 correlated with revenue SUE and 0.79 with EPS SUE (FC1's controls, held 60 sessions).
   - Momentum beta 0.37, R² 0.58 against momentum and reversal, so the residual Sharpe is only 0.36.
   - The factor P&L correlations are growth 0.40 and book-to-price −0.28.
   - It is not the profitability level: P&L correlation 0.00 with ROA, and removing ROA costs little (`__xprof` 0.48).
2. **Of the catalogue's variants, (a) is best, as expected.**
   - The four-quarter mean (d) is 0.39.
   - The income-statement subset (c) is 0.37.
   - The change in the score (b) is 0.15.
   - Dead bands, grouping correlated lines and a 60-session hold change nothing (0.48-0.54).
3. **The count is worth nothing beyond the size of the same changes.**
   - The magnitude composite of the ten changes (`__mag`) earns the same (0.52) with P&L correlation 0.98.
   - Breadth residualised on it (`__xmag`) earns 0.05.
   - So "many lines improving" carries no information beyond "the lines improved by a lot on average". The thesis's core claim, breadth beating a large change in one line, is not supported in its literal form.
4. **The headline lines dilute it.**
   - Taking out the EPS surprise raises the score (`__xesue` 0.64 vs 0.53). Breadth the headline does not show earns more than breadth that comes with it. This fits the thesis's "the market reacts mostly to headline EPS".
   - Taking out the revenue SUE as well leaves 0.45 (`__xsue2`). Its P&L is only 0.22 correlated with the revenue SUE, so there is a part independent of both surprises.
5. **One line at a time, the 10-Q lines carry it** (batch 3 diagnostics):
   - Strong: the CFO change 0.93 (IC t 9.4, residual 0.84); `cfo − ni` 0.74 (h40).
   - Middling: turnover, receivables and inventory 0.45-0.47.
   - Weak: the income-statement lines the release already showed, that is margins, NI change and SG&A (0.09-0.31), and revenue growth (0.41, residual 0.13: mostly momentum).
   - Reading: lines already public at the release are priced by the time the 10-Q dates the score. The cash-flow statement and the balance sheet are new on the filing day.
6. **Breadth over the 10-Q lines is the better breadth.**
   - `__tenq` 0.66 against the main's 0.53; inverse-vol 0.74. Its magnitude form (`__tenq_mag`) earns 0.83 and 0.89 inverse-vol.
   - These lines are nearly independent: pairwise signal correlations −0.01 to 0.27.
   - The four 10-Q lines other than the CFO change keep 0.64 after removing it (`__tenq_x5`, residual 0.55). Their P&L is 0.40 correlated with the CFO line alone. So combining independent 10-Q lines works, which is the thesis's "independent lines" in magnitude form.
   - Breadth over all ten lines adds nothing beyond the CFO change (`__x5` 0.27, residual −0.01): its other lines are mostly the priced income statement.
7. **It does not last longer** (prediction: 1-6 months).
   - From 60 sessions after the filing, the score earns nothing at h0 (`__late` −0.21; 0.21 at h60 only through smoothing that carries fresh positions).
   - Every version is best at h0, with a dip at h2-h10 (main 0.53 / 0.40 / 0.34 / 0.32). The first sessions after the filing carry part of the edge, and smoothing delays entry.
   - The IC decays slowly over 12 days (0.0079 to 0.0065), so turnover is mostly the daily re-rank at filings.
   - Linear decay helps a little (`__decay` 0.59).
8. **The smaller half** (prediction: stronger there):
   - Gating to it lifts the main a little (0.64).
   - By liquidity tercile the main's P&L is low 0.28 / mid 0.62 / high 0.25.
   - The IC rises with liquidity (0.0069 / 0.0080 / 0.0091), so no clear size effect.
   - Inverse-vol sizing helps every version (+0.06 to +0.12).
9. **Breadth against the headline** (`__disagree`: good breadth behind a weak EPS surprise, and the reverse):
   - 0.51 at h60, plain 0.54. P&L correlation 0.11 with the EPS SUE control.
   - Weak IC (t 2.1), but a different era profile (2012-14 / 2015-19 / 2020-21 at h0: 0.00 / 0.39 / 0.67), the reverse of everything else here.
10. **Concentration and bad bars.**
    - Main: top 1% of name-days give 12% of absolute P&L, top 10 names 9%; clipped at ±30%, 0.57.
    - The largest name-days are biotech and takeover jumps (ZGNX, MGNX, GME, PTLA, ONCE). GTAT on 2014-10-06 (−93%) is flagged suspect, but it is the real bankruptcy filing.
    - For `__tenq_mag_vs`, 11% / −8% and clipped 0.91. Nothing looks like a bad bar.

## 4. Robustness of the chosen ones

**`__tenq_mag_vs`** (main):
- **Parameters, a plateau over the 10-Q construction:**
  - count 0.66 and inverse-vol 0.74;
  - magnitude 0.83 and inverse-vol 0.89;
  - beyond the EPS SUE 0.72;
  - stricter coverage rule (`__tenq_n4`) 0.59;
  - blend with the CFO change 0.84 / 0.96.
- **Half-lives:** 0.60-0.89 at every half-life (h0 0.89, h5 0.60, h60 0.80).
- **Neutralisation:** plain 0.75 (residual 0.81); styled-plain P&L correlation 0.94.
- **Size:** positive in all three liquidity terciles (0.24 / 1.01 / 0.66).
- **Sides:** long 0.66, short 0.29.
- **Years:** positive in 7 of 10 (2016 −0.7, 2019 −0.5, 2020 −1.0).
- **Eras: a decline**, as in FC1. Styled h0 Sharpe 1.95 (2012-14), 1.09 (2015-19), 0.21 (2020-21).
- **Styles:** momentum beta 0.21, R² 0.39, residual 0.84. Factor P&L correlations: momentum 0.56, growth 0.40, book-to-price −0.29.
- **Overlap:**
  - P&L correlation 0.83 with the CFO change alone;
  - 0.56 with FC1 `__acc2`, 0.50 with FC1 `__acc2_cfo`;
  - 0.49 with FQ2's `__cfo_vs` (cash profitability level);
  - 0.64 with each of the EPS and revenue SUE controls.

**`__blend5_vs`:**
- 0.96, residual 0.96, IC t 8.8, plain 0.77.
- Eras 1.60 / 1.31 / 0.34: the steadiest of the strong ones.
- 0.92 P&L-correlated with the CFO change alone, so it is mostly that line confirmed by breadth.

**`__xesue_vs`** (breadth of all ten lines beyond the headline):
- 0.67, residual 0.51.
- Half-lives 0.50-0.67.
- Eras 1.36 / 0.69 / 0.26.
- P&L correlation 0.59 with the EPS SUE control (the main's is 0.79).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · residual · IC t · net | Plain: gross · h0 · residual · net | By year (styled, best-gross h) | Half-lives (styled, h0 … h60) |
|---|---|---|---|---|
| `__tenq_mag_vs` (main) | 1.40 (h0) · 1.40 · 1.83 · 3.5 · 0.95 | 1.34 · 1.34 · 1.32 · 0.88 | 2022 2.0, 2023 0.7 | 1.40 / 1.26 / 1.20 / 1.15 / 1.07 / 0.99 / 0.98 |
| `__blend5_vs` | 1.00 (h0) · 1.00 · 1.32 · 3.8 · 0.59 | 0.87 · 0.87 · 0.94 · 0.56 | 2022 1.6, 2023 0.3 | 1.00 / 0.92 / 0.92 / 0.90 / 0.85 / 0.85 / 0.80 |
| `__xesue_vs` | 1.10 (h0) · 1.10 · 1.30 · 3.6 · 0.71 | 1.10 (h60) · 0.96 · 0.94 · 0.77 | 2022 1.9, 2023 0.1 | 1.10 / 1.05 / 1.03 / 1.05 / 1.02 / 1.04 / 1.05 |

- All three keep their sign, both versions, at every half-life, and are stronger than on `ex`. Net Sharpe is positive for all.
- The main is positive in both years.
- Long and short sides both earn (0.73 / 0.75).
- All three are strongest in the least liquid tercile (1.66 / 0.93 / 0.68 for the main).
- Two years is short. Read it as "the 2020-21 weakness on `ex` did not continue", not as a level.

## 6. Recommendation

**Main: `r2_fc3_fund_breadth__tenq_mag_vs`.**
- **Score:** the mean of the cross-sectional ranks of the five changes only the 10-Q shows, at least 3 available. They are:
  - the CFO change / assets a year ago;
  - the asset-turnover change;
  - revenue growth minus receivables growth;
  - revenue growth minus inventory growth;
  - (CFO − NI) / assets.
- Dated at the filing, a state signal, sized by inverse volatility, styled neutralisation, traded unsmoothed.
- `ex`: gross 0.89 at h0, residual 0.84, IC t 7.4, net 0.42.
- `cf`: gross 1.40, net 0.95.
- This is the thesis's "improvement across many independent lines", built from the lines the headline does not show, in magnitude rather than count form.

**Runners-up (run on `cf`):**
- `__blend5_vs`: breadth of all ten lines blended with the CFO change. Best `ex` (0.96, residual 0.96, IC t 8.8) and steadiest eras; `cf` 1.00. Mostly the CFO line.
- `__xesue_vs`: the catalogue's breadth of ten yes/no signals minus its fit on the EPS surprise, inverse-vol. `ex` 0.67, `cf` 1.10. The closest to the catalogue's own count form that adds clearly beyond the headline.

**The catalogue's own expression** (`r2_fc3_fund_breadth`) is kept as the reference: `ex` 0.53, residual 0.36. Its count form `__tenq` (`ex` 0.66, net 0.30) is the literal-breadth version of the main.

**Expressions tried:** 49, all kept in the registry:
- 37 FC3 readings;
- 10 single-line diagnostics (`__line1`-`__line10`);
- the ROA control and the magnitude control `__mag`.

**For the user to judge:**
- **The CFO-change line.** Alone it earns 0.93 (IC t 9.4, residual 0.84, net 0.52), more than any breadth score of all ten lines. It is 0.57 correlated with FC1 `__acc2_cfo` and 0.50 with FQ2 `__cfo_vs`.
  - It belongs as much to the cash-flow theses (FC10, FC31) as to FC3. Whoever implements those should compare against `__line5`.
  - The FC3 main is 0.83 correlated with it, so in a combination the two overlap.
- **Breadth as a count** is not supported beyond magnitude (`__xmag` 0.05). Combining independent lines is: the four non-CFO 10-Q lines add 0.64 beyond the CFO change.
- **The era decline** on `ex` (2012-14 strong, 2020-21 weak), against a strong `cf`. FC1 shows the same pattern.
- **Style tilt:** growth +0.40 and book-to-price −0.29 (P&L correlations). Only momentum and reversal are removed by the residual.
- **Levers if costs matter.** Turnover is about 4.5-5% a day at h0, mostly the re-rank around filings.
  - Net is 0.42 at h60 for the main, where gross is still 0.80.
  - Trading only on filing days and holding would cut turnover further.

## 7. Harness gaps or data problems

- **The leak gate cannot test fundamental-frame alphas** (as for FC1 and FQ2). I seeded every laid array through `ctx.get` keys myself. A hook that seeds `dx._fn_data.lay` outputs, or a small synthetic XBRL frame in `leak.synthetic()`, would let the gate test these.
- **Late first reports.** About 8.5% of quarters have an input, mostly `gross_profit_q`, whose first report came in a later filing.
  - A thesis that dates a composite by the latest input of the whole row (the D1 rule taken literally) silently shifts those quarters by months.
  - Dating each signal and dropping the late ones is the fix used here; other composite theses (FC18, FC34, FC41) will meet the same issue.
- **`lag_join` collisions:** always writes `end_l`; I reused FC1's `_lag` wrapper.
- **Process slip:**
  - I first registered the line diagnostics as `__m1..__m10`, which collided with the existing `__m4` (four-quarter mean).
  - For about a minute the module raised on import (`registered twice`), which would have broken any other agent's run that imported the alpha registry then.
  - Fixed by renaming them `__line1..__line10`.
- Evaluations waited little for a slot tonight. Each two-way evaluation took 11-20 s; the first batch of 14 ran in about 9 minutes.
- No frame diagnostic printed anything from 2022 on: every frame was filtered to period end, availability and filing before 2022 first.

## Point-in-time fix (2026-12-18)

**What was wrong.**
- **The quarter's date.** `t_Q` was the latest of the quarter's `assets`, `cfo_q` and `revenue_q` availability, ignoring missing ones. In real time, before the 10-Q, only the release's `revenue_q` existed. The quarter then appeared at the release with the 10-Q lines NaN, hiding the previous quarter. The full data dated it at the 10-Q and kept showing the previous quarter until then.
  - The audit's real-data truncation check found the main `__tenq_mag_vs` cross-section 0.83-0.98 rank-correlated, full against real time, on the session before each cutoff.
- **The score's history.** `brd_chg` and `brd_m4` were dated by the latest availability of the lagged scores (`av_hist`), which moves a row later when a lag is published late.
- **Late inputs.** A lagged input published after `t_Q` blanked the whole signal where the full data had it, but not in real time (for example `assets[4]` in revenue growth G4, which needs it only as a fallback scaler). Likewise, a lease liability published after the assets changed `AX`.

**The fix:**
- `t_Q` = the first of the quarter's `assets` and `cfo_q` availability (both come only from the 10-Q/10-K), and not before its `revenue_q`. A quarter has no row until then, so real time and the full data both show the previous quarter until the 10-Q.
  - In period ends of 2011-mid 2021: 85.5% of quarters have both items on the same date.
  - 5.0% have `cfo_q` first published after the assets. Those are now dated at the assets, with the cash-flow signals missing.
  - 3% have neither item and now have no row; before, they sat at the release with the score NaN.
- Every input (value and date) first public after `t_Q` is treated as missing before the signals are computed (FC10's rule).
- `AX` is dated at the assets. A lease liability published later counts as 0, as it did in real time.
- `brd_chg` and `brd_m4` are dated at `t_Q`, and a previous quarter's score counts only if it was public by then.
- Names, descriptions and the main are unchanged.

**Truncation check after the fix** (cutoffs 2013-05-06, 2015-11-02, 2018-02-20, 2020-08-10, 2021-11-15):
- **Frame side:** 0 moved, 0 missing, 0 date and 0 value mismatches at every cutoff, for all 19 quantities (`brd`, `brd_chg`, `brd_m4`, the 6 other breadth scores, `m1`-`m10`).
- **Panel side:** 0 value and 0 age mismatches in the laid `m5`, `m6`, `m8`, `m9`, `m10`, `brd`, `brd_chg`, `brd_m4` and `brd_tenq`.
  - 0 differing universe name-sessions for the main's `__tenq_mag` score and for `__blend5` (before vol sizing, which scales both sides by the same number).
  - The last cutoff was checked on its 500 preceding sessions; the other four on every session before the cutoff.
- **Other checks:** the seeded leak checks (scratch `FC3/leakcheck.py`) pass for all 49. `tests/test_alpha_lookback_static.py` and `tests/test_dx_fn.py` pass.

**Re-run on `ex`.** All 49 FC3 expressions were re-run. The table gives gross Sharpe, before → after; "before" is the latest stored `ex` run on the current panel.

| Expression | Styled h0 | Styled best (h) | Plain h0 | Plain best (h) |
|---|---|---|---|---|
| `__tenq_mag_vs` (main) | 0.89 → 0.89 | 0.89 (0) → 0.89 (0) | 0.75 → 0.75 | 0.75 (0) → 0.75 (0) |
| `__blend5_vs` (runner-up, h0 pick) | 0.95 → 0.98 | 0.95 (0) → 0.98 (0) | 0.77 → 0.79 | 0.77 (0) → 0.79 (0) |
| `__xesue_vs` (runner-up) | 0.66 → 0.69 | 0.66 (0) → 0.69 (0) | 0.58 → 0.61 | 0.58 (0) → 0.61 (0) |
| `(catalogue)` | 0.52 → 0.54 | 0.52 (0) → 0.54 (0) | 0.44 → 0.45 | 0.44 (0) → 0.45 (0) |
| `__late` | −0.20 → −0.08 | 0.22 (60) → 0.28 (60) | −0.28 → −0.08 | 0.07 → 0.14 |

- The styled h0 rose by 0.01 on average over the 49 (mean absolute change 0.02).
- Only `__late` moved by more than 0.1. It trades the score from 60 sessions after `t_Q`, so it depends most on when a quarter replaces the previous one.

**`cf` re-run of the main** (one logged view, as approved):

| `__tenq_mag_vs` on `cf` | Styled h0 · residual · IC t · net | Styled by year (h0) | Plain h0 · net | Plain by year (h0) | Half-lives (styled, h0 … h60) |
|---|---|---|---|---|---|
| Before | 1.40 · 1.83 · 3.5 · 0.95 | 2022 2.01, 2023 0.68 | 1.34 · 0.88 | 2022 1.80, 2023 0.80 | 1.40 / 1.26 / 1.20 / 1.15 / 1.07 / 0.99 / 0.98 |
| After | 1.38 · 1.80 · 3.5 · 0.93 | 2022 2.00, 2023 0.66 | 1.31 · 0.85 | 2022 1.79, 2023 0.76 | 1.38 / 1.24 / 1.18 / 1.14 / 1.05 / 1.00 / 0.98 |

- The main and its conclusions stand. The runners-up were not re-run on `cf`; their `ex` results moved by 0.03 or less.

## Point-in-time fix 2 (2026-12-19)

**What was wrong.** The frame kept only period ends with revenue or assets before the lags were matched. A year-ago quarter whose net income and CFO were public but whose revenue was first published later (a new filer's restated history) was matchable only once that revenue appeared. So b4 / b5 (and rarely m8, m9) were missing in real time but present in the full data. This gave 3-12 value differences at 2 of 5 cutoffs.

**The fix:** every period end is kept for the lags (each column is matched over the rows where it is present; inputs public after t_Q still do not count). 429 `b4` and 224 `b5` signals are filled in, and a few dozen composite values change (`brd` 6, `brd_m4` 24 of 143,009 rows). `m1`-`m3`, `m5`-`m7` and `m10` are unchanged. 0 truncation differences at 33 cutoffs.

**Re-run:** pending, on `ex` after the panel rebuild (coordinator; list in scratch `fixes/fq_rerun.md`). The `cf` result above predates the fix.

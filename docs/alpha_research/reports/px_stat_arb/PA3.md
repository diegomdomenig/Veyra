# PA3 · `voltime_resid_s`: residuals measured in trading time

*Round-2 implementation, 2026-12-17, on the fixed data. Code: `src/veyra/research/alphas/r2/px_stat_arb.py` (PA3 section, after PA1's alphas, which are unchanged). Every expression is registered and passed `leak.assert_no_same_day_leak` and `leak.assert_no_future_rows` on `leak.synthetic` (with PA1's ETF arrays seeded, for the four ETF expressions). No expression uses VWAP, so none needs a re-run after the panel rebuild.*

## 1. Mechanism

A residual move made on heavy volume is more likely information; the same move on light volume is more likely pressure from a small imbalance. Measuring residual returns in "trading time" (shrinking heavy-volume days, stretching light ones) should sharpen the part of the residual that reverts (Avellaneda & Lee 2010, volume-adjusted returns). PS3 found the opposite at the one-day horizon (high-volume gaps revert more, as in Campbell, Grossman & Wang), so the direction of the adjustment was an open question from the start, and the main test here is which way, and how strongly, volume should bend the clock.

**Construction (catalogue).**
- `x = ln(1 + ret)`, NaN on `ret_suspect`; `xw` = x clipped daily to the median ± 5 × 1.4826 × MAD (PA1's helpers).
- Volume ratio `r = dv_d / V̄`, with `V̄` the mean dollar volume of the 10 sessions ending d−1. Trading-time weight `w = min(V̄ / dv, 3) = min(1/r, 3)`; modified return `x̃ = x · w`.
- **Engine.** Every 21 sessions, the top 15 eigenportfolios of the 252-session correlation matrix of `xw` (as `pca.scores`, which `pca_s` rebuilds every session; frozen here between rebuilds, which is the catalogue's own `e^pca` rule). Each score row t regresses the stock's last 60 weighted returns `x̃` (through d = t−1) on (1, factor returns of `xw`), and fits the OU model to the cumulative residual exactly as `pca.scores` (valid when 0 < b < 1 and κ > 252/30, m centred across valid names). Score = −s, then PA1's guards (STALE, YOUNG, PIN), cross-sectional demeaning and ±3 robust-sd winsorising (`_finish`).
- All weightings share one engine pass (about 5 minutes for the panel, against about 20 for the per-session SVD of `pca_s`).

**Timing (decision 1):** the score for session t uses daily bars (returns and dollar volume) through t−1 only. No 15:30 field is used: PA1 found the partial day adds same-day reversal and turnover rather than Sharpe.

## 2. Expressions tried (`ex`, 2012-2021)

Each cell: gross Sharpe at the best-gross half-life (h) · gross at h0 · residual Sharpe after momentum and reversal, best-gross h / h0 · mean rank IC in % (Newey-West t) · daily turnover at the best-net half-life · net Sharpe at the best-net half-life. **Styled** = industry + beta, volatility, size (the headline; PA3 is not a style thesis). **Plain** = industry only. Names start with `r2_pa3_voltime_resid_s`. "Weight" is the multiplier on day d's return before the regression; r = dv / V̄10.

**First batch (planned before any result).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| (main) | catalogue: weight min(1/r, 3), OU s-score | the catalogue's form | 1.38 (h2) · 1.17 · 1.19 / 0.91 · 0.09 (1.2) · 0.111 · 0.22 | 1.15 (h5) · 0.94 · 1.07 / 0.80 · 0.11 (1.2) · 0.091 · 0.34 |
| `__pca0` | no weight (control) | like-for-like engine without volume | 1.32 (h5) · 1.18 · 1.10 / 0.89 · 0.11 (1.3) · 0.078 · 0.42 | 1.28 (h5) · 1.11 · 1.14 / 0.91 · 0.11 (1.3) · 0.078 · 0.47 |
| `__cap2` | cap 2 | catalogue variant | 1.40 (h2) · 1.20 · 1.21 / 0.94 · 0.10 (1.2) · 0.111 · 0.25 | 1.16 (h5) · 0.95 · 1.07 / 0.80 · 0.10 (1.2) · 0.091 · 0.35 |
| `__cap5` | cap 5 | catalogue variant | 1.38 (h2) · 1.17 · 1.19 / 0.91 · 0.09 (1.2) · 0.111 · 0.22 | 1.16 (h2) · 0.96 · 1.05 / 0.82 · 0.11 (1.3) · 0.090 · 0.35 |
| `__v21` | V̄ over 21 sessions | catalogue variant | 1.40 (h2) · 1.22 · 1.21 / 0.97 · 0.10 (1.3) · 0.111 · 0.19 | 1.25 (h2) · 1.07 · 1.15 / 0.95 · 0.13 (1.5) · 0.111 · 0.34 |
| `__inv` | weight min(r, 3): heavy days count more | the mirror (PS3's direction) | 1.11 (h20) · 0.90 · 0.94 / 0.58 · 0.07 (0.9) · 0.067 · 0.26 | 0.88 (h20) · 0.75 · 0.73 / 0.50 · 0.06 (0.7) · 0.067 · 0.23 |
| `__sqrt` | weight r^−0.5, clipped to [1/3, 3] | half-strength trading time | 1.44 (h2) · 1.25 · 1.24 / 1.00 · 0.12 (1.5) · 0.092 · 0.39 | 1.33 (h5) · 1.12 · 1.23 / 0.95 · 0.13 (1.5) · 0.091 · 0.49 |
| `__isqrt` | weight r^0.5, clipped | half-strength mirror | 1.19 (h20) · 1.04 · 1.02 / 0.72 · 0.09 (1.1) · 0.077 · 0.36 | 1.04 (h20) · 0.91 · 0.90 / 0.67 · 0.08 (0.9) · 0.067 · 0.34 |
| `__tri` | catalogue weight, linear kernel (newest 1, oldest 1/60) of the in-window residual / sd, no OU | PA1: the s-score is this kernel | 1.46 (h2) · 1.31 · 1.29 / 1.09 · 0.11 (1.4) · 0.108 · 0.31 | 1.16 (h2) · 1.00 · 1.01 / 0.83 · 0.09 (1.1) · 0.089 · 0.32 |
| `__tri0` | linear kernel, no weight (control) | like-for-like for the kernel | 1.36 (h5) · 1.22 · 1.16 / 0.95 · 0.11 (1.3) · 0.078 · 0.49 | 1.37 (h5) · 1.19 · 1.25 / 1.01 · 0.12 (1.4) · 0.077 · 0.56 |
| `__tri_inv` | linear kernel, mirror weight | direction test on the kernel | 1.10 (h20) · 0.89 · 0.92 / 0.57 · 0.07 (0.9) · 0.067 · 0.28 | 1.14 (h20) · 0.97 · 1.06 / 0.78 · 0.10 (1.2) · 0.067 · 0.38 |
| `__tri_hi` | centred linear kernel of the plain residual over heavy days only (r > 1) | do heavy-volume moves revert? | 1.14 (h2) · 1.13 · 0.87 / 0.82 · 0.12 (1.6) · 0.076 · 0.13 | 0.96 (h0) · 0.96 · 0.72 / 0.72 · 0.11 (1.4) · 0.076 · 0.13 |
| `__tri_lo` | the same over light days only (r ≤ 1) | do light-volume moves revert? | 1.08 (h5) · 1.00 · 0.94 / 0.80 · 0.02 (0.3) · 0.060 · 0.17 | 1.25 (h5) · 1.09 · 1.24 / 1.02 · 0.04 (0.6) · 0.065 · 0.29 |
| `__sum5` | last 5 trading-time residuals / (sd √5) | catalogue variant: 5-session sum, no OU | 1.13 (h10) · 0.72 · 0.84 / 0.20 · −0.14 (−1.6) · 0.128 · 0.09 | 0.92 (h20) · 0.56 · 0.72 / 0.19 · −0.15 (−1.6) · 0.127 · 0.14 |
| `__vclock` | EWMA of the daily residual whose clock runs in volume: decay 0.5^(r/10) per session, r clipped to [1/3, 3] | trading time as the clock of the memory (heavy trading absorbs pressure faster), not the size of the move | 1.32 (h10) · 1.17 · 1.07 / 0.88 · 0.15 (1.4) · 0.072 · 0.61 | 1.24 (h20) · 1.02 · 1.11 / 0.79 · 0.15 (1.4) · 0.071 · 0.68 |
| `__cal` | the same EWMA on a calendar clock (half-life 10) | control for `__vclock` | 1.30 (h10) · 1.15 · 1.06 / 0.85 · 0.14 (1.3) · 0.072 · 0.60 | 1.25 (h20) · 1.00 · 1.14 / 0.78 · 0.14 (1.4) · 0.072 · 0.70 |
| `__etf_tri0` | centred linear 60-session kernel of PA1's out-of-sample ETF residual (control) | the cheaper ETF residual | 0.95 (h2) · 0.88 · 0.58 / 0.44 · 0.14 (1.4) · 0.098 · 0.18 | 0.68 (h5) · 0.66 · 0.40 / 0.29 · 0.16 (1.4) · 0.073 · 0.22 |
| `__etf_tri` | the same, residual × min(1/r, 3) | trading time on the ETF residual | 0.92 (h2) · 0.81 · 0.55 / 0.37 · 0.09 (1.0) · 0.096 · 0.14 | 0.66 (h2) · 0.60 · 0.34 / 0.23 · 0.10 (1.0) · 0.096 · 0.11 |
| `__etf_tri_inv` | the same, residual × min(r, 3) | mirror on the ETF residual | 0.89 (h2) · 0.87 · 0.51 / 0.41 · 0.13 (1.4) · 0.071 · 0.18 | 0.75 (h40) · 0.68 · 0.56 / 0.31 · 0.16 (1.5) · 0.070 · 0.25 |
| `__etf_s` | OU s-score of the trading-time ETF residual | PA1 `__oos` in trading time | 0.80 (h5) · 0.68 · 0.42 / 0.15 · −0.01 (−0.1) · 0.050 · −0.11 | 0.69 (h5) · 0.58 · 0.41 / 0.20 · 0.00 (0.0) · 0.049 · 0.07 |

**Second batch (driven by the first; see section 3).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__p25` | weight r^−0.25, clipped | exponent plateau | 1.39 (h2) · 1.21 · 1.18 / 0.94 · 0.12 (1.4) · 0.092 · 0.41 | 1.34 (h5) · 1.14 · 1.22 / 0.95 · 0.13 (1.5) · 0.092 · 0.49 |
| `__p75` | weight r^−0.75, clipped | exponent plateau | 1.42 (h2) · 1.23 · 1.23 / 0.97 · 0.11 (1.4) · 0.091 · 0.33 | 1.27 (h5) · 1.06 · 1.18 / 0.90 · 0.13 (1.4) · 0.091 · 0.45 |
| `__tri_sqrt` | linear kernel, weight r^−0.5 | the best weight with the best kernel | **1.49 (h2) · 1.32 · 1.30 / 1.09** · 0.13 (1.5) · 0.090 · 0.46 | **1.33 (h5) · 1.15 · 1.22 / 0.98** · 0.12 (1.4) · 0.078 · 0.50 |
| `__sqrt_idio` | `__sqrt` with r divided by its cross-sectional median that day | strip market-wide volume days (holidays, rebalances) | 1.42 (h2) · 1.25 · 1.22 / 0.99 · 0.11 (1.3) · 0.092 · 0.39 | 1.33 (h5) · 1.15 · 1.22 / 0.97 · 0.12 (1.4) · 0.078 · 0.46 |
| `__sqrt_rs` | plain residual first, then × r^−0.5, then OU | the thesis's words: the *residual* in trading time | 0.91 (h5) · 0.78 · 0.58 / 0.40 · −0.01 (−0.1) · 0.052 · 0.11 | 0.93 (h5) · 0.82 · 0.84 / 0.66 · 0.16 (1.9) · 0.049 · 0.19 |
| `__rs` | plain residual, then × min(1/r, 3), then OU | the same at the catalogue's weight | 0.62 (h5) · 0.47 · 0.28 / 0.09 · −0.07 (−1.0) · 0.047 · −0.19 | 0.61 (h2) · 0.53 · 0.59 / 0.49 · 0.21 (2.2) · 0.042 · 0.03 |
| `__sqrt_exj` | `__sqrt`, no position 5 sessions after a JUMP (gated) | [exJ] | 1.43 (h2) · 1.28 · 1.22 / 1.02 · 0.11 (1.4) · 0.079 · 0.36 | 1.32 (h5) · 1.14 · 1.21 / 0.97 · 0.13 (1.5) · 0.094 · 0.47 |
| `__sqrt_disp` | `__sqrt` only after above-norm residual dispersion (PA83, gated) | PA1's best lever | 1.36 (h2) · 1.16 · 1.15 / 0.91 · 0.18 (1.5) · 0.075 · 0.43 | 1.25 (h2) · 1.10 · 1.12 / 0.95 · 0.21 (1.6) · 0.074 · 0.51 |
| `__sqrt_vs` | `__sqrt`, `scale="vol"` | risk sizing (helped PS3) | 1.29 (h2) · 1.16 · 1.06 / 0.88 · 0.12 (1.5) · 0.080 · 0.06 | 1.18 (h2) · 1.04 · 1.04 / 0.86 · 0.13 (1.5) · 0.080 · 0.21 |
| `__cal_sqrt` | `__cal` with each day's residual × r^−0.5 | trading time in the low-turnover EWMA form | 1.21 (h10) · 1.02 · 0.89 / 0.60 · 0.04 (0.4) · 0.055 · 0.56 | 1.19 (h20) · 0.91 · 1.01 / 0.63 · 0.04 (0.4) · 0.055 · 0.67 |
| `__dflip` | trading time (cap 3) after calm sessions, the mirror after high dispersion (PA83) | the years trading time wins are the calm ones | 1.16 (h2) · 1.08 · 0.91 / 0.79 · 0.09 (1.1) · 0.068 · 0.23 | 0.78 (h2) · 0.76 · 0.56 / 0.52 · 0.05 (0.5) · 0.062 · 0.11 |
| `__dflip_sqrt` | the same at half strength | | 1.28 (h5) · 1.17 · 1.06 / 0.89 · 0.11 (1.4) · 0.069 · 0.38 | 1.03 (h5) · 0.95 · 0.84 / 0.72 · 0.08 (1.0) · 0.068 · 0.30 |
| `__dflip_rev` | the opposite assignment (control) | | 1.31 (h2) · 1.00 · 1.10 / 0.71 · 0.08 (1.0) · 0.097 · 0.25 | 1.29 (h5) · 0.94 · 1.21 / 0.78 · 0.12 (1.4) · 0.096 · 0.49 |
| `__sflip` | trading time in the less liquid half, mirror in the more liquid half | `__tri_hi` pays in liquid names, `__tri_lo` in illiquid ones | 1.17 (h2) · 1.07 · 0.90 / 0.76 · 0.02 (0.3) · 0.063 · 0.24 | 1.03 (h5) · 0.95 · 0.84 / 0.73 · 0.01 (0.1) · 0.067 · 0.27 |
| `__sflip_rev` | the opposite assignment (control) | | 1.29 (h5) · 1.09 · 1.12 / 0.82 · 0.14 (2.0) · 0.090 · 0.19 | 1.29 (h5) · 1.05 · 1.21 / 0.87 · 0.16 (2.1) · 0.090 · 0.31 |

**Loaded, not re-run:** `r2_pa1_pca_s_ctrl` (`pca_s` engine, per-session SVD, same timing and guards): 1.21 (h5) · 1.04 · 1.02 / 0.78 styled; 1.23 (h5) · 1.00 · 1.12 / 0.82 plain.

35 expressions in total (20 + 15), all registered, none dropped.

## 3. What I learned

1. **The catalogue's direction is right on the PCA residual, but at half strength.** The weight exponent γ (weight = r^−γ, so γ = 1 is the catalogue's trading time and γ = −1 the mirror) gives a smooth curve in gross Sharpe, styled, best-gross h / h0:
   - γ = −1 (`__inv`) 1.11 / 0.90; −0.5 (`__isqrt`) 1.19 / 1.04; 0 (`__pca0`) 1.32 / 1.18; 0.25 1.39 / 1.21; **0.5 (`__sqrt`) 1.44 / 1.25**; 0.75 1.42 / 1.23; 1 (catalogue, cap 3) 1.38 / 1.17.
   - So shrinking heavy-volume days helps and stretching them hurts, the opposite of PS3's one-day finding. Plain shows the same order but a narrower peak: the catalogue's full-strength form *loses* to no weighting in the plain version (1.15 vs 1.28), while γ = 0.5 still wins (1.33 vs 1.28). The cap (2, 3, 5) and the V̄ lookback (10 vs 21) barely matter; the exponent does. Removing market-wide volume days (`__sqrt_idio`) changes nothing (1.42).
   - The catalogue's doubt ("gain disappears once `rev_volume_5d` is controlled for") does not apply in the obvious way: `rev_volume_5d` *upweights* heavy volume, the direction that loses here. Its round-2-timed P&L was not built (see section 7).
2. **The weight must act before the factor regression, not after.** Weighting the plain residual after the fit (`__sqrt_rs` 0.91 / 0.78, `__rs` 0.62 / 0.47) is much worse than weighting the return before it (1.44, 1.38). Diagnosis: the fit's intercept makes the in-window residuals sum to zero, which is what turns the s-score into a recent-minus-average contrast (PA1, point 2). Reweighting after the fit breaks that: the weighted residuals no longer sum to zero, and the score picks up an equal-weight 60-session drift (slow, with low turnover 0.05 and no IC). In the catalogue's construction the regression itself runs in trading time, so beta, intercept and residual are all measured on the same clock. The same applies to the low-turnover EWMA form: `__cal_sqrt` (weighted after the fit) is worse than `__cal` (1.21 vs 1.30).
3. **PA1's kernel result carries over.** The linear kernel without the OU fit is at least as good as the s-score on every weighting (`__tri0` 1.36 vs `__pca0` 1.32; `__tri` 1.46 vs main 1.38; `__tri_sqrt` 1.49 vs `__sqrt` 1.44), with no invalid fits. The 5-session sum (`__sum5`) is again a different and weaker signal: negative IC, mostly the 5-day reversal factor (residual h0 0.20).
4. **The frozen-eigenportfolio engine is itself better than the library's `pca_s`.** At the same timing and guards, `__pca0` gives 1.32 / 1.18 against `r2_pa1_pca_s_ctrl` 1.21 / 1.04 (P&L correlation 0.89), at a quarter of the run time. Differences: eigenportfolios rebuilt every 21 sessions instead of every session, and estimated (and factor returns computed) on winsorised `xw` rather than raw returns. I did not separate the two causes.
5. **Volume-clock decay adds nothing.** Letting the memory of past residuals decay with traded volume (`__vclock` 1.32) is the same as a calendar clock (`__cal` 1.30; daily h0 P&L correlation 1.00). Heavy trading after a move does not "use up" the pressure faster in any way the P&L can see. The EWMA form itself is worth noting: the best net Sharpe of the thesis (0.60-0.70) at turnover 0.07, and it is much closer to 1-month reversal (P&L correlation 0.76 with the 21-session reversal control) and to PA1's `__tri` (0.88).
6. **Heavy and light days both revert, and which pays more moves with the regime and with size.**
   - Split of the plain residual's kernel: heavy days (`__tri_hi`) 1.14 / 1.13, IC t 1.6; light days (`__tri_lo`) 1.08 / 1.00, IC t 0.3. Their P&Ls correlate only 0.41.
   - By year, the trading-time forms win 2013-2015 (main 1.32 / 1.23 / 1.89 against `__pca0` 0.44 / 0.06 / 0.42), the calm years in which PA1 lost; the mirror wins 2012 and 2019-2020 (`__inv` 2.36 in 2012, 1.75 in 2019). By liquidity, heavy days pay in the most liquid tercile (`__tri_hi` 1.00 vs `__tri_lo` 0.16) and light days in the least liquid (1.00 vs 0.66).
   - Neither split could be traded. Choosing the direction by residual dispersion (`__dflip` 1.16) does worse than the opposite assignment (`__dflip_rev` 1.31), and both lose to a single γ = 0.5 weight. Choosing it by liquidity half (`__sflip` 1.17 vs `__sflip_rev` 1.29) fails the same way. Per-year wins are not predictable from the dispersion conditioner at t, and the size pattern of the kernel split does not survive the reweighting inside the regression. A uniform half-strength clock is the robust choice.
7. **The ETF residual does not benefit.** On PA1's out-of-sample ETF residual the kernel scores 0.95 / 0.88 without weighting, 0.92 / 0.81 in trading time and 0.89 / 0.87 with the mirror: flat. The weight there acts after PA1's fit (the cheap path), which point 2 shows is the wrong place. The A&L form on the ETF engine (weighted returns in the ETF regression) needs a PA1 engine pass per weighting (about 2 minutes each) and was not built; it is the natural next test if PA1 is kept.
8. **What the volume clock adds.** `__tri_sqrt` against its own no-volume control `__tri0`: daily h0 P&L correlation 0.96, beta 0.96, and a residual Sharpe of 0.55 at h0 (0.67 at h2). Against the library PCA control: residual 0.83 / 0.96. Against 1-month reversal (PR2's `__rev21_ctrl`): beta 0.27, residual 1.06 / 1.27. So the clock is a modest but distinct improvement on a strong base, not a new signal.
9. **Conditioning and sizing levers don't help gross here.** [exJ] is neutral (1.43 vs 1.44), the dispersion gate keeps the gross but no longer raises the net much (0.43 vs 0.39, against PA1's 0.38 → 0.58), and risk sizing loses (1.29).

## 4. Robustness of the chosen ones (`ex`)

**`__tri_sqrt` (main).**
- Half-lives, styled: 1.32 / 1.49 / 1.44 / 1.31 / 1.15 / 0.96 / 0.83 at h0 / 2 / 5 / 10 / 20 / 40 / 60; plain 1.15 / 1.32 / 1.33 / 1.25 / 1.12 / 0.94 / 0.82. A broad peak at h2-h5.
- Years (styled, best-gross h): 1.33, 1.08, 1.32, 1.75, 0.64, 2.26, 2.04, 0.10, 1.74, 3.14 for 2012-2021: positive in all ten, weakest 2019. At h0, 2019 is −0.46 (the only negative year). Unlike PA1, 2013-2015 are positive.
- Neighbours: the exponent curve in point 1 (1.39-1.44 for γ 0.25-0.75), the s-score version `__sqrt` (1.44, P&L correlation 0.99), caps and V̄ lookbacks all within 0.02.
- Neutralisations: plain 1.33 / 1.15, 0.16 below styled; the residual after momentum and reversal is 1.30 / 1.09 styled and 1.22 / 0.98 plain (`mr_beta_rev` 0.23, R² 0.30).
- Size: positive in every liquidity tercile (Sharpe 0.90 / 1.19 / 0.83, low / mid / high). The catalogue's prediction of a gain concentrated in tier S is not borne out: the gain over `__tri0` is in the mid and high terciles (`__tri0`: 1.00 / 0.99 / 0.64).
- Sides and concentration: long 1.16% and short 1.25% a year against the market (Sharpe 1.33 / 1.44). The top 1% of name-days carry 12% of the absolute P&L; clipping returns at ±30% raises the Sharpe to 1.57. The largest name-days are real biotech jumps (ICPT +281% on 2014-01-09, IDIX, STRP, AIMT, TRIL), none flagged suspect.
- P&L correlations at h0: 0.84 with the library PCA control, 0.69 with PA1's main (`__exj`), 0.59 with the 21-session reversal control.

**`r2_pa3_voltime_resid_s` (the catalogue's form).** Cap 2, 3, 5 and V̄ 10 or 21 agree to 0.02 (1.38-1.40). Years positive in all ten at the best-gross h. Weak point: plain (1.15) is below its own no-volume control (1.28).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Chosen on `ex` before this run: the main (`__tri_sqrt`), the catalogue's own form (to judge the thesis as written), and the like-for-like no-volume control `__tri0` (spent as the third run so that `cf` can say whether the volume clock adds anything; a second "runner-up" from the same family would have told less). Same cell format as section 2.

| Expression | Styled | Plain | By year, styled (gross at best-gross h / at h0) |
|---|---|---|---|
| `__tri_sqrt` (main) | 0.58 (h60) · 0.36 · 0.87 / 0.38 · −0.32 (−1.6) · 0.065 · 0.16 | 0.42 (h60) · 0.25 · 0.52 / −0.16 · −0.37 (−1.8) · 0.065 · 0.07 | 2022 0.55 / −0.48; 2023 0.61 / 1.54 |
| (catalogue form) | 0.71 (h60) · 0.66 · 1.06 / 0.75 · −0.24 (−1.3) · 0.064 · 0.27 | 0.73 (h0) · 0.73 · 0.53 / 0.53 · −0.23 (−1.0) · 0.064 · 0.14 | 2022 0.57 / −0.08; 2023 0.88 / 1.65 |
| `__tri0` (no-volume control) | 0.26 (h60) · −0.04 · 0.40 / −0.15 · −0.38 (−2.0) · 0.066 · −0.18 | 0.20 (h60) · −0.06 · 0.29 / −0.53 · −0.42 (−2.2) · 0.065 · −0.17 | 2022 0.28 / −0.93; 2023 0.23 / 1.18 |

- **The residual-reversal base fails on `cf`, as PA1's did.** The no-volume control is flat (h0 −0.04, IC t −2.0); 2022 is the bad year again (h0 −0.93) and 2023 is positive.
- **The volume clock is what survives.** Both trading-time forms beat their control by much more than on `ex`: h0 0.36 (main) and 0.66 (catalogue) against −0.04. Regressing each one's daily h0 P&L on the control's leaves a residual Sharpe of **1.51** (main) and **1.40** (catalogue form) on `cf`, against 0.55 and 0.26 on `ex`. Whatever the clock adds, it held up out of sample while the base did not.
- **The full-strength catalogue form did better than the half-strength main** on `cf` (0.71 / 0.66 against 0.58 / 0.36; plain 0.73 at h0 against 0.25), the reverse of the `ex` ranking. With two years I don't read this as evidence for γ = 1 over γ = 0.5: the `ex` plateau (point 1 of section 3) is flat between them styled.
- **Same shape as PA1 on `cf`:** the best half-life moves to h60, the short side carries it (main: long −0.05%, short +1.56% a year against the market), the mean IC is negative, and the P&L sits in the mid liquidity tercile (Sharpe 1.19, against −0.16 low and 0.17 high).
- Net Sharpe is 0.16-0.27 for the trading-time forms, −0.18 for the control.

## 6. Recommendation

- **Main: `r2_pa3_voltime_resid_s__tri_sqrt`.** Returns weighted by (V̄10 / dv)^0.5 (clipped to [1/3, 3]) before a 60-session regression on 15 frozen PCA eigenportfolios; score = minus the linearly weighted in-window residual over its sd; bars to t−1. Styled, held at a 2-5 session half-life.
  - `ex`: gross 1.49 (h2), 1.32 at h0; 1.30 / 1.09 after momentum and reversal; plain 1.33 / 1.15; positive in all ten years at the best-gross h.
  - `cf`: 0.58 (h60), 0.36 at h0, IC slightly negative; but 1.51 residual Sharpe over its no-volume control.
- **Runners-up:**
  - `r2_pa3_voltime_resid_s`, the catalogue's form (cap 3, OU s-score): `ex` 1.38 / 1.17, plain only 1.15 / 0.94 (below its no-volume control); `cf` the best of the three, 0.71 / 0.66, plain 0.73 at h0.
  - `__cal` (not run on `cf`): the 10-session EWMA of the daily PCA residual, 1.30 / 1.15 with the thesis's best net Sharpe (0.60 styled, 0.70 plain) at turnover 0.07. It does not use volume (the volume clock adds nothing to it), so it belongs with PA1 / 1-month reversal rather than with PA3.
- **Expressions tried:** 35 (20 planned up front, 15 from the diagnosis), all registered, none dropped. Controls: `__pca0`, `__tri0`, `__cal`, `__etf_tri0`, `__dflip_rev`, `__sflip_rev`, plus the loaded `r2_pa1_pca_s_ctrl`.
- **For the user to judge:**
  - **Direction:** the catalogue is right that heavy-volume days should count less in a multi-week residual reversal, opposite to PS3's one-day finding; half strength is best on `ex`, full strength on `cf`. The incremental P&L of the clock (the trading-time form minus its control) is the part that confirmed, at a residual Sharpe of about 1.4-1.5 on `cf`. That increment, rather than either full score, may be the thing worth carrying to the model (for example `__tri_sqrt` projected off `__tri0`, not built).
  - **The base engine.** The frozen-eigenportfolio PCA residual (`__pca0`, `__tri0`) beats the library `pca_s` on `ex` at a quarter of the cost but fails on `cf` like PA1. Residual reversal at weeks looks like a 2012-2021 effect that 2022 broke; this is now two theses saying so.
  - **Levers if kept** (net is 0.3-0.5 on `ex`): h5-h10 smoothing (gross 1.44 / 1.31), the EWMA form's turnover (0.055-0.07), and the dispersion gate (turnover 0.075 at the same gross).
- **VWAP:** no PA3 expression uses VWAP.

## 7. Harness gaps and data problems

- **No round-2 `rev_volume_5d` control.** The catalogue's doubt test names it, but the library version trades on the same close; building a delayed control would have been one more alpha. The direction result (heavy volume should count *less*) makes it a weak test anyway.
- **`pca_s` is slow and the frozen engine is better.** A shared frozen-eigenportfolio engine (rebuild every 21 sessions, factor returns on winsorised returns, in-window OU fit for several return weightings in one pass) took about 5 minutes for the whole panel and beat the per-session SVD at the same timing. Worth promoting to a shared helper for other residual theses (PA4, PA5, PA15).
- **Engine outputs are big.** 21 float32 (T, N) arrays cached in one context; peak memory stayed under the limits, but a thesis with more weightings would want them on disk.
- **Waiting for the evaluation slot** took about 25 minutes over the session, and killing a waiting run to add expressions was the only way to keep each batch on one module version.

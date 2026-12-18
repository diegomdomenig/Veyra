# PA7 · `resid_on_id_split`: fade the intraday residual, follow the overnight residual

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: `src/veyra/research/alphas/r2/px_stat_arb.py`, PA7 section (after PA5; PA1, PA3 and PA5 are unchanged). All 42 expressions are registered and passed `leak.check_alpha` (same-day, future rows, 4-year look-back). The standard synthetic panel is a real test here: the PCA engine scores it (finite, non-constant scores on rows 292-399 of the 400-row panel, cross-sectional sd about 1), so no hand check was needed. No expression uses VWAP.*

## 1. Mechanism

Intraday residual moves are mostly liquidity and revert. Overnight residual moves are mostly news and continue (the old `rev_on_5d` was negative). Scoring the two legs with opposite signs should use both facts (Barardehi, Bogousslavsky & Muravyev; Lou, Polk & Skouras 2019). The catalogue's doubt test: if the overnight leg's IC is zero or negative in both tiers, the overnight half of the idea fails.

**Construction.**
- Loadings: PA5's frozen engine (`_pa5_rebuilds`, default size; its clusters are not used). Every 21 sessions (absolute rows r = 251 + 21k), the top 15 principal components of the 252-session correlation matrix of `xw` over universe names with at least 200 returns; loadings B in return units. Rebuild r serves rows r+1 … r+21, so each row uses loadings estimated through the previous session.
- Each row s: regress the cross-section of `x_on = ln(1 + r_on)` on [1, B]; the residual is `e_on`. The same for `x_id = ln(1 + r_id)` gives `e_id`. Full sessions are NaN on `ret_suspect`.
- Same-day terms of session t: `r_on[t]` (close of t−1 to the open of t, known at 09:30) and `r_id_1530[t]` (open to 15:30), residualised on the same loadings. They are NaN beyond |ln 5| instead of using the suspect flag of t, which reads the close of t.
- Score of t: `−Σn e_id / (sd63(e_id)·√n) + λ·Σn e_on / (sd63(e_on)·√n)`, sums over rows t−n … t−1, sd over rows t−63 … t−1. λ = 0.5, n = 5 in the catalogue form.
- `ont` forms: the overnight sum uses the last n−1 full sessions plus `r_on[t]`. `1530` forms: the intraday sum also ends at 15:30 of t.
- Kernel forms (`__tri*`): PA3's centred linear kernel (`_ctri`, newest weight +1/2, oldest −1/2, over the series' own sd) of the daily `e_id` over 60 sessions through t−1. `__tri_1530` uses the open → 15:30 residual of t as the newest day (PA5's `_pa5_ctri_snap`).
- Then PA1's guards (STALE, YOUNG, PIN), demeaning and ±3 robust-sd winsorising (`_pa5_fin`).
- Liquidity thirds: the 63-session mean dollar volume rank through t−1 (`c.liq_rank(63)`), bottom and top thirds of the universe.

**Timing (decision 1):** bars to t−1, plus `r_on[t]` and the open → 15:30 return of t where named. Never the close of t.

## 2. Expressions tried (`ex`, 2012-2021)

Each cell gives:
- gross Sharpe at the best-gross half-life (h), then at h0;
- the residual Sharpe after momentum and reversal, best-gross h / h0;
- the mean rank IC in %, with its Newey-West t;
- daily turnover at the best-net half-life;
- the net Sharpe at the best-net half-life.

**Styled** = industry + beta, volatility, size (the headline; PA7 is not a style thesis). **Plain** = industry only. Names start with `r2_pa7_resid_on_id_split`.

**Batch 1 (planned before any result).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `(main)` | catalogue: −z_id + 0.5 z_on, 5-session sums, bars to t−1 | the catalogue's form | 1.20 (h5) · 1.03 · 0.96 / 0.66 · -0.03 (-0.3) · 0.121 · 0.03 | 0.97 (h5) · 0.93 · 0.73 / 0.66 · -0.02 (-0.2) · 0.121 · 0.12 |
| `__l0` | λ 0: intraday leg alone | what the overnight leg adds | 1.20 (h5) · 1.06 · 1.04 / 0.78 · -0.03 (-0.2) · 0.173 · 0.19 | 1.00 (h2) · 0.98 · 0.80 / 0.80 · -0.01 (-0.0) · 0.128 · 0.24 |
| `__l1` | λ 1 | catalogue variant | 1.15 (h5) · 0.97 · 0.85 / 0.56 · -0.03 (-0.4) · 0.117 · -0.19 | 0.98 (h10) · 0.86 · 0.74 / 0.56 · -0.01 (-0.2) · 0.117 · -0.06 |
| `__on` | overnight leg alone (follow), 5 sessions | the prediction: positive IC alone | 0.03 (h5) · -0.11 · 0.14 / 0.17 · -0.01 (-0.1) · 0.069 · -0.80 | -0.00 (h10) · -0.24 · 0.17 / 0.04 · 0.00 (0.0) · 0.068 · -0.66 |
| `__n10` | 10-session sums | catalogue variant | 1.19 (h5) · 1.00 · 0.97 / 0.63 · 0.00 (0.0) · 0.114 · 0.19 | 0.95 (h5) · 0.77 · 0.71 / 0.43 · -0.02 (-0.2) · 0.114 · 0.22 |
| `__n21` | 21-session sums | catalogue variant | 1.18 (h2) · 1.18 · 0.95 / 0.91 · 0.14 (1.5) · 0.094 · 0.25 | 0.93 (h2) · 0.92 · 0.69 / 0.67 · 0.11 (1.1) · 0.094 · 0.25 |
| `__ont` | overnight leg includes r_on of t (ON-t) | the catalogue's expected best | 1.20 (h5) · 0.96 · 0.96 / 0.53 · -0.10 (-1.0) · 0.121 · -0.00 | 0.97 (h5) · 0.88 · 0.73 / 0.59 · -0.08 (-0.8) · 0.121 · 0.09 |
| `__1530` | ON-t, and the intraday leg ends at 15:30 of t | decision-1 timing on both legs | 1.25 (h5) · 1.17 · 1.04 / 0.86 · 0.14 (1.3) · 0.122 · 0.12 | 1.02 (h2) · 1.01 · 0.80 / 0.79 · 0.14 (1.2) · 0.122 · 0.19 |
| `__on_t` | overnight leg alone with ON-t | does today's gap continue? | -0.08 (h10) · -0.41 · -0.02 / -0.19 · -0.20 (-3.2) · 0.069 · -0.84 | -0.07 (h20) · -0.47 · 0.04 / -0.26 · -0.21 (-3.0) · 0.068 · -0.69 |
| `__mkt` | control: market-demeaned legs, no PCA | what the residual engine adds | 0.95 (h2) · 0.84 · 0.49 / 0.25 · -0.00 (-0.0) · 0.165 · -0.10 | 0.66 (h2) · 0.51 · 0.24 / -0.02 · -0.03 (-0.2) · 0.121 · 0.02 |
| `__exj` | main, no position 5 sessions after a JUMP (gated) | [exJ] | 1.29 (h5) · 1.12 · 1.09 / 0.83 · -0.02 (-0.2) · 0.118 · 0.10 | 1.06 (h2) · 1.01 · 0.86 / 0.81 · 0.00 (0.0) · 0.118 · 0.18 |
| `__on63` | intraday leg 5 sessions + 0.5 × overnight leg over 63 | overnight momentum at a quarter (Lou-Polk-Skouras) | 1.05 (h2) · 1.02 · 0.61 / 0.57 · 0.12 (1.2) · 0.100 · 0.04 | 0.90 (h0) · 0.90 · 0.61 / 0.61 · 0.13 (1.2) · 0.100 · 0.07 |

**Batch 2 (the overnight leg is flat over 5 full sessions and today's gap reverts; tiers, fading, the partial day, the kernel form).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__lneg` | λ −0.5: fade the overnight leg too | batch 1: the overnight leg is flat to negative | 1.11 (h5) · 1.00 · 0.94 / 0.67 · -0.01 (-0.1) · 0.132 · 0.20 | 0.96 (h2) · 0.94 · 0.75 / 0.74 · 0.02 (0.1) · 0.131 · 0.23 |
| `__1530_l0` | intraday leg alone, last 4 sessions + open → 15:30 of t | the partial day without the overnight leg | 1.28 (h5) · 1.28 · 1.20 / 1.09 · 0.25 (2.0) · 0.174 · 0.34 | 1.12 (h0) · 1.12 · 1.01 / 1.01 · 0.26 (1.9) · 0.129 · 0.33 |
| `__1530_lneg` | `__1530` with λ −0.5 | fade both legs to 15:30 | 1.26 (h0) · 1.26 · 1.08 / 1.08 · 0.34 (2.5) · 0.178 · 0.34 | 1.12 (h0) · 1.12 · 1.01 / 1.01 · 0.35 (2.4) · 0.132 · 0.32 |
| `__1530_gap` | intraday leg to 15:30 − 0.5 × today's gap residual (r_on of t) / sd | batch 1: today's gap reverts (`__on_t` IC t −3.2) | 1.29 (h0) · 1.29 · 1.11 / 1.11 · 0.35 (2.7) · 0.193 · 0.32 | 1.14 (h0) · 1.14 · 1.01 / 1.01 · 0.35 (2.6) · 0.142 · 0.31 |
| `__1530_gap1` | same, gap weight 1 | weight plateau | 1.27 (h2) · 1.27 · 1.22 / 1.04 · 0.38 (3.2) · 0.162 · 0.21 | 1.12 (h0) · 1.12 · 0.95 / 0.95 · 0.40 (3.2) · 0.162 · 0.23 |
| `__tier` | λ 0.5 in the least liquid third, 0 elsewhere | batch 1: the overnight leg follows in the least liquid tercile | 1.22 (h5) · 1.03 · 1.05 / 0.70 · -0.03 (-0.3) · 0.170 · 0.15 | 1.00 (h2) · 0.96 · 0.79 / 0.74 · -0.01 (-0.1) · 0.125 · 0.19 |
| `__tier2` | λ 0.5 least liquid, −0.5 most liquid third | same, fade where it reverts | 1.19 (h5) · 1.02 · 1.02 / 0.68 · -0.03 (-0.2) · 0.126 · 0.15 | 0.98 (h2) · 0.95 · 0.77 / 0.75 · -0.01 (-0.1) · 0.125 · 0.17 |
| `__on_s` | overnight leg alone, least liquid third (gated) | the catalogue's tier prediction (S) | 0.22 (h5) · -0.26 · 0.22 / -0.17 · -0.00 (-0.0) · 0.074 · -0.64 | 0.24 (h5) · -0.14 · 0.24 / -0.09 · -0.01 (-0.2) · 0.073 · -0.55 |
| `__on_l` | overnight leg alone, most liquid third (gated) | same (L) | 0.03 (h10) · -0.08 · 0.04 / 0.16 · 0.03 (0.5) · 0.064 · -0.48 | 0.06 (h20) · -0.36 · 0.20 / -0.10 · 0.01 (0.2) · 0.063 · -0.37 |
| `__tri_l0` | −(centred linear 60-session kernel of e_id), bars to t−1 | PA3/PA5's best form on the intraday leg | 1.40 (h2) · 1.33 · 1.12 / 1.05 · 0.24 (2.5) · 0.101 · 0.58 | 0.88 (h0) · 0.88 · 0.58 / 0.58 · 0.23 (2.2) · 0.068 · 0.32 |
| `__on63a` | overnight leg alone over 63 sessions (follow) | the overnight-momentum horizon alone | 0.07 (h0) · 0.07 · -0.08 / -0.08 · 0.26 (3.4) · 0.029 · -0.44 | -0.02 (h0) · -0.02 · -0.00 / -0.00 · 0.27 (3.2) · 0.029 · -0.39 |

**Batch 3 (the kernel of the intraday residual is the best form; the overnight leg at the kernel horizon, length, agreement of the legs).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__tri_1530` | `__tri_l0` with open → 15:30 of t as the newest day | combine the kernel and the partial day | 1.41 (h5) · 1.33 · 1.14 / 1.05 · 0.33 (3.2) · 0.101 · 0.68 | 0.92 (h0) · 0.92 · 0.63 / 0.63 · 0.33 (2.9) · 0.086 · 0.37 |
| `__tri_l0_w30` | kernel of 30 sessions | length plateau | 1.13 (h40) · 0.76 · 0.80 / 0.15 · 0.06 (0.7) · 0.118 · 0.35 | 0.86 (h60) · 0.54 · 0.61 / 0.08 · 0.05 (0.5) · 0.118 · 0.27 |
| `__tri_l0_w120` | kernel of 120 sessions | length plateau | 1.25 (h0) · 1.25 · 0.94 / 0.94 · 0.32 (3.4) · 0.067 · 0.59 | 0.97 (h0) · 0.97 · 0.71 / 0.71 · 0.35 (3.4) · 0.067 · 0.48 |
| `__tri` | −kernel(e_id) + 0.5 × kernel(e_on) | the catalogue's signs at the kernel horizon | 1.31 (h2) · 1.25 · 1.01 / 0.94 · 0.17 (2.3) · 0.099 · 0.32 | 0.91 (h5) · 0.90 · 0.66 / 0.61 · 0.18 (2.1) · 0.070 · 0.22 |
| `__tri_lneg` | −kernel(e_id) − 0.5 × kernel(e_on) | fade both at the kernel horizon | 1.32 (h2) · 1.26 · 1.02 / 0.95 · 0.24 (2.4) · 0.102 · 0.54 | 0.80 (h0) · 0.80 · 0.47 / 0.47 · 0.23 (2.0) · 0.068 · 0.28 |
| `__tri_on` | kernel(e_on) alone (follow) | the overnight leg at the kernel horizon | -0.07 (h40) · -0.43 · 0.01 / -0.19 · -0.05 (-0.8) · 0.065 · -0.88 | 0.01 (h10) · -0.28 · 0.23 / -0.02 · -0.03 (-0.5) · 0.065 · -0.76 |
| `__tri_mkt` | control: kernel of market-demeaned intraday returns | what the PCA adds to the kernel | 1.12 (h5) · 1.05 · 0.78 / 0.61 · 0.27 (2.2) · 0.102 · 0.48 | 0.55 (h0) · 0.55 · 0.10 / 0.10 · 0.27 (1.6) · 0.068 · 0.23 |
| `__tri_l0_exj` | `__tri_l0` with [exJ] (gated) | [exJ] | 1.43 (h2) · 1.36 · 1.16 / 1.08 · 0.23 (2.5) · 0.104 · 0.58 | 0.91 (h0) · 0.91 · 0.63 / 0.63 · 0.22 (2.2) · 0.066 · 0.35 |
| `__agree` | intraday leg (5) only where Σ5 e_id and Σ5 e_on share a sign (gated) | does an intraday move with the news revert less? | 0.99 (h5) · 0.87 · 0.78 / 0.40 · -0.03 (-0.3) · 0.116 · 0.10 | 0.85 (h2) · 0.81 · 0.58 / 0.49 · -0.03 (-0.3) · 0.115 · 0.12 |
| `__disagree` | intraday leg (5) only where the signs differ (gated) | same | 1.14 (h5) · 0.96 · 0.85 / 0.55 · -0.00 (-0.1) · 0.109 · -0.05 | 0.96 (h5) · 0.93 · 0.71 / 0.65 · 0.01 (0.1) · 0.109 · 0.06 |

**Batch 4 (length plateau, today's gap with the kernel, [exJ], a blend).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__tri_l0_w45` | kernel of 45 sessions | length plateau | 1.31 (h10) · 1.19 · 1.02 / 0.84 · 0.20 (2.2) · 0.089 · 0.55 | 0.95 (h60) · 0.81 · 0.74 / 0.48 · 0.18 (1.8) · 0.086 · 0.45 |
| `__tri_l0_w90` | kernel of 90 sessions | length plateau | 0.98 (h0) · 0.98 · 0.55 / 0.55 · 0.20 (2.2) · 0.079 · 0.26 | 0.70 (h0) · 0.70 · 0.35 / 0.35 · 0.20 (2.0) · 0.057 · 0.25 |
| `__tri_1530_gap` | `__tri_1530` − 0.5 × today's gap z | add the gap reversal to the kernel | 1.38 (h5) · 1.34 · 1.11 / 1.06 · 0.39 (3.8) · 0.098 · 0.60 | 0.93 (h0) · 0.93 · 0.64 / 0.64 · 0.39 (3.5) · 0.084 · 0.35 |
| `__tri_1530_exj` | `__tri_1530` with [exJ] (gated) | [exJ] | 1.44 (h5) · 1.35 · 1.18 / 1.07 · 0.31 (3.2) · 0.104 · 0.68 | 0.94 (h0) · 0.94 · 0.66 / 0.66 · 0.31 (2.9) · 0.066 · 0.39 |
| `__blend` | equal blend of finished `__tri_1530` and `__1530_gap` | kernel peaks at h5, the 5-session form at h0 | 1.42 (h5) · 1.39 · 1.26 / 1.24 · 0.38 (3.0) · 0.116 · 0.66 | 1.09 (h0) · 1.09 · 0.91 / 0.91 · 0.38 (2.8) · 0.116 · 0.43 |

**Batch 5 (robustness of the chosen forms).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__tri_1530_w45` | `__tri_1530`, 45-session kernel | length plateau with the partial day | 1.37 (h10) · 1.13 · 1.08 / 0.74 · 0.30 (2.9) · 0.089 · 0.63 | 0.98 (h60) · 0.82 · 0.76 / 0.49 · 0.28 (2.5) · 0.085 · 0.50 |
| `__tri_1530_w120` | `__tri_1530`, 120-session kernel | same | 1.26 (h0) · 1.26 · 0.95 / 0.95 · 0.40 (4.0) · 0.067 · 0.63 | 0.98 (h0) · 0.98 · 0.72 / 0.72 · 0.42 (3.9) · 0.067 · 0.51 |
| `__1530_gap_n3` | `__1530_gap`, 3-session intraday leg | window plateau | 1.36 (h2) · 1.18 · 1.35 / 0.89 · 0.37 (2.8) · 0.183 · 0.25 | 1.18 (h2) · 1.02 · 1.14 / 0.79 · 0.39 (2.9) · 0.182 · 0.27 |
| `__1530_gap_n10` | `__1530_gap`, 10-session intraday leg | window plateau | 1.23 (h0) · 1.23 · 1.04 / 1.04 · 0.31 (2.4) · 0.134 · 0.40 | 1.01 (h0) · 1.01 · 0.81 / 0.81 · 0.30 (2.1) · 0.134 · 0.34 |

**Controls loaded, not re-run (current panel):**
- `r2_pa5_two_level_resid__e5` (−Σ5 of the whole close-to-close PCA residual on the same engine): 1.09 (h5) · 1.01 styled.
- `r2_pa5_two_level_resid__1530_e` (the same with the partial day): 1.26 (h0) · 1.26.
- `r2_pa5_two_level_resid__tri_e` (the 60-session kernel of the whole residual): 1.28 (h5) · 1.22; `__tri_e_1530` 1.30 (h5) · 1.21.
- `r2_pa1_pca_s_ctrl`: 1.16 (h5) · 1.04. `r2_pr2_lowrisk_short_leg_kink__rev21_ctrl` (1-month reversal): 0.81 (h2) · 0.80.

42 expressions in total (12 + 11 + 10 + 5 + 4), all registered, none dropped.

## 3. What I learned

1. **The overnight half of the thesis fails; the catalogue's doubt test fires.**
   - The overnight leg alone (follow) is flat at every horizon tried: 5 sessions h0 −0.11 (IC t −0.1); the 60-session kernel −0.43 at h0; 63 sessions 0.07 (its rank IC t is 3.4, but there is no neutralised P&L).
   - By liquidity, ungated `__on` was +0.46 at h0 in the least liquid tercile and −0.56 in the most liquid, which looked like the catalogue's tier prediction. Gated to each third and re-ranked inside it, both are flat (`__on_s` −0.26 at h0, 0.22 at h5; `__on_l` −0.08). So the tier split does not hold up.
   - λ barely matters at bars to t−1: λ −0.5 / 0 / 0.5 / 1 give 1.11 / 1.20 / 1.20 / 1.15 at the best-gross half-life (1.00 / 1.06 / 1.03 / 0.97 at h0). The catalogue form regressed on λ 0 leaves a residual Sharpe of 0.00. Tier-dependent λ (`__tier`, `__tier2`) and both kernel signs (`__tri`, `__tri_lneg`) change nothing either.
   - Agreement of the legs: the intraday reversal is a little stronger where the 5-session intraday and overnight sums disagree (`__disagree` 1.14 against `__agree` 0.99). Neither beats the ungated leg.
2. **Today's gap reverts.** With `r_on[t]` in it, the overnight leg loses: `__on_t` −0.41 at h0, IC t −3.2. The gap of t partly reverses after the close of t. That is why ON-t (the catalogue's expected best) lowers the h0 Sharpe of the catalogue form (1.03 → 0.96). Fading the gap instead (`__1530_gap`) adds a little at h0 (1.29 against 1.28 for the intraday leg to 15:30 alone).
3. **The intraday leg carries the thesis, and its gain over the whole residual comes from leaving the overnight part out.**
   - 5-session sums: `__l0` 1.20 / 1.06 against the whole-residual control `__e5` 1.09 / 1.01. The daily P&L correlation is 0.97, with a residual Sharpe of 0.33 on `__e5`.
   - The 60-session kernel is the best form: `__tri_l0` 1.40 (h2) / 1.33 against the kernel of the whole residual (PA5's `__tri_e`) 1.28 / 1.22. Correlation 0.97, but a **residual Sharpe of 0.60** on `__tri_e`.
   - So fading only the intraday part of the factor residual is a modest but real improvement over fading all of it. Overnight residuals revert less than intraday ones, though they don't continue.
4. **The residual engine matters.** On market-demeaned returns the same forms lose 0.25-0.3: `__mkt` 0.95 / 0.84 against 1.20 / 1.03, and `__tri_mkt` 1.12 / 1.05 against 1.40 / 1.33.
5. **The partial day.** It adds about 0.1-0.2 at h0 to the 5-session forms (`__1530_l0` 1.28 / 1.28 against `__l0` 1.20 / 1.06). It adds nothing to the kernel (`__tri_1530` 1.41 / 1.33 against `__tri_l0` 1.40 / 1.33), where one day of 60 weighs little. At 15:30 the split ties the whole-residual control: `__1530_gap` on PA5's `__1530_e` has a correlation of 0.98 and a residual Sharpe of 0.30.
6. **Kernel length is not a smooth plateau.** Bars to t−1, by length 30 / 45 / 60 / 90 / 120: 1.13 / 1.31 / 1.40 / 0.98 / 1.25 at the best-gross half-life, and 0.76 / 1.19 / 1.33 / 0.98 / 1.25 at h0. With the partial day, 45 / 60 / 120: 1.37 / 1.41 / 1.26. The 90-session dip is real at every half-life (0.62-0.98). 45-60 is the good region, and 60 is its top.
7. **Conditioning.** [exJ] adds a little everywhere (`__exj` 1.29 against 1.20; `__tri_1530_exj` 1.44 against 1.41). Blending the kernel (peaks at h5) with the 5-session form to 15:30 (peaks at h0) gives the best h0 and the best residual after momentum and reversal (`__blend` 1.42 / 1.39, residual 1.26 / 1.24).
8. **What the main form adds over known signals** (daily gross P&L at h0, `ex`). `__tri_1530` regressed on:
   - PA5's `__tri_e_1530` (the same kernel on the whole residual): correlation 0.97, residual Sharpe 0.62;
   - PA5's `__1530_e`: correlation 0.83, residual 0.51;
   - 1-month reversal (`rev21_ctrl`): correlation 0.71, residual 1.07;
   - `pca_s_ctrl`: correlation 0.58, residual 0.89;
   - PA5's main `__1530_c4`: correlation 0.72, residual 0.19.
   - The catalogue form on 1-month reversal: correlation 0.68, residual 0.66. `__1530_gap` on it: correlation 0.66, residual 1.02.

## 4. Robustness of the chosen ones (`ex`)

**`__tri_1530` (main).**
- Half-lives, styled: 1.33 / 1.39 / 1.41 / 1.33 / 1.19 / 1.02 / 0.96 at h0 / 2 / 5 / 10 / 20 / 40 / 60. Plain: 0.92 / 0.88 / 0.87 / 0.85 / 0.82 / 0.78 / 0.76.
- Years, styled, at the best-gross h, 2012-2021: 1.90, 1.72, 0.15, 1.01, 1.45, 1.53, 2.27, 0.40, 2.16, 2.64, all positive. At h0 only 2019 is negative (−0.29). Plain is negative only in 2019 (−0.34).
- Neighbours: kernel length 45 / 60 / 120 gives 1.37 / 1.41 / 1.26. Bars to t−1 gives 1.40. Adding today's gap gives 1.38, [exJ] 1.44.
- Neutralisations: plain 0.92 / 0.92, about 0.4 below styled. As in PA5, over 60 sessions the residual carries a style tilt that the styled version removes. Residual after momentum and reversal: 1.14 / 1.05 styled (`mr_beta_rev` 0.33, momentum 0.04, R² 0.37).
- Size, h0: positive in every liquidity tercile (1.21 / 1.03 / 1.05, low / mid / high).
- Sides: long 1.9% and short 1.6% a year against the market (Sharpe 1.40 / 1.17).
- Concentration: the top 1% of name-days carry 11% of the absolute P&L, and the top 10 names 4%. Clipping returns at ±30% leaves 1.39 at h0. The largest name-days are real moves (ITMN 2014, GME 2021-02, STRP, INSM, GEVA, ITCI), none flagged suspect.
- Costs: turnover 0.101, net 0.68 at the best-net half-life.

**`__1530_gap` (runner-up, the fast form).**
- 1.29 at h0 (its best), residual 1.11; plain 1.14.
- Window 3 / 5 / 10: 1.36 (h2) / 1.29 / 1.23. Gap weight 0.5 / 1: 1.29 / 1.27.
- Years at h0: only 2019 negative (−0.13). Turnover 0.19, net 0.32.

**The catalogue form (runner-up, judges the thesis as written).**
- 1.20 (h5) / 1.03, residual 0.96 / 0.66.
- Years at h0: two negative (2016 −0.06, 2019 −1.61) and 2018 flat (0.01).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Chosen on `ex` before this run:
- the main (`__tri_1530`);
- `__1530_gap`, the 5-session form to 15:30, which peaks at h0;
- the catalogue's own form (λ 0.5, 5 sessions, bars to t−1), which judges the thesis as written.

| Expression | Styled | Plain | By year, styled (h0) |
|---|---|---|---|
| `__tri_1530` | 0.41 (h0) · 0.41 · 0.34 / 0.34 · 0.01 (0.1) · 0.070 · -0.51 | 0.68 (h0) · 0.68 · 0.21 / 0.21 · 0.14 (0.5) · 0.069 · -0.39 | 2022 0.18; 2023 0.76 |
| `__1530_gap` | 0.72 (h0) · 0.72 · 0.90 / 0.90 · 0.15 (0.5) · 0.094 · 0.10 | 0.85 (h0) · 0.85 · 0.32 / 0.32 · 0.19 (0.7) · 0.093 · 0.08 | 2022 0.71; 2023 0.75 |
| (catalogue form) | 1.21 (h0) · 1.21 · 1.69 / 1.69 · -0.18 (-0.9) · 0.079 · -0.31 | 1.51 (h0) · 1.51 · 1.25 / 1.25 · -0.06 (-0.3) · 0.078 · -0.24 | 2022 1.29; 2023 1.13 |

- **The `ex` ordering reversed on `cf`.** All three peak at h0 on `cf`, and both years are positive for all three.
  - The catalogue form is the best: 1.21 at h0, residual after momentum and reversal 1.69, plain 1.51.
  - The 15:30 forms are weaker: `__1530_gap` 0.72 (residual 0.90), the main 0.41.
  - The kernel main falls away beyond h0 (−0.18 to −0.32 at h5-h20). On `ex` it was best at h5.
- The main's `cf` P&L comes from the middle liquidity tercile only (low / mid / high: −0.39 / 1.47 / −0.26 at h0).
- I can't tell from these three runs whether the catalogue form held because of its overnight leg or its timing (bars to t−1 against the partial day). Its λ 0 twin and the ON-t form were not run on `cf`. On `ex` the overnight leg added nothing (residual 0.00 on λ 0).
- The partial day also lost ground on `cf`. That differs from PA5, where it still added at h0.
- Net is negative or about 0 on `cf` at the evaluated half-lives (−0.51 / 0.10 / −0.31).

## 6. Recommendation

- **The thesis as written (opposite-signed legs) fails its own doubt test on `ex`.** The overnight residual leg has no edge to follow, in either liquidity tier or at any horizon (5 sessions to a quarter). Today's overnight gap reverts. What survives is the other half: **fade only the intraday part of the factor residual**. That beats fading the whole residual on the same engine (residual Sharpe 0.33 at 5 sessions, 0.60 for the 60-session kernel).
- **Main: `r2_pa7_resid_on_id_split__tri_1530`**, minus the centred linear 60-session kernel of the intraday PCA residual, with the open → 15:30 residual of t as the newest day.
  - `ex`: 1.41 (h5) / 1.33, residual 1.14 / 1.05, all ten years positive at the best-gross half-life, all terciles positive, net 0.68.
  - `cf`: 0.41 at h0, negative from h5 on.
- **Runners-up:**
  - `__1530_gap`: `ex` 1.29 at h0, residual 1.11; `cf` 0.72 at h0, residual 0.90.
  - The catalogue form `r2_pa7_resid_on_id_split`: `ex` 1.20 (h5) / 1.03; `cf` 1.21 at h0, residual 1.69. It is the most robust across the two windows.
  - Not run on `cf`: `__blend` (`ex` 1.42 / 1.39, residual 1.26 / 1.24, the best h0 on `ex`) and the [exJ] forms (`__tri_1530_exj` 1.44 / 1.35).
- **Expressions tried:** 42 (12 planned up front, 30 from the diagnosis), all registered, none dropped.
- **For the user to judge:**
  - Which window to believe. `ex` prefers the 60-session kernel; `cf` prefers the plain 5-session form at bars to t−1, at h0.
  - The kernel's length response is not smooth (90 sessions dips to 0.98 between 1.40 at 60 and 1.25 at 120).
  - The kernel forms are about 0.4 weaker in the plain version.
  - **Overlap:** PA7's surviving part is close to the whole-residual reversal of PA5 and PA3 (correlations 0.9-0.97 with their no-split controls). It is an increment on them (residual Sharpe 0.3-0.6 on `ex`), not a separate signal.
  - The 63-session overnight leg has a rank IC t of 3.4 with no neutralised P&L. That may be worth a look as a conditioner, not an alpha.

## 7. Harness gaps, data problems and process notes

- **Leak checks:** the standard synthetic panel scores every PA7 expression (PCA on independent returns still gives loadings), so `check_alpha` ran real same-day, future-row and look-back tests. I confirmed the scores are finite and vary across names on the tested rows.
  - The same-day terms avoid the suspect flag of t: the harness flips it with the close, so masking `r_on[t]` with it would leak. They use an |ln 5| bound instead.
- **No 2022+ rows were viewed** outside the three logged `cf` evaluations. All diagnostics read the `ex` evaluation records only. No panel-level diagnostic was needed.
- **Engine reuse:** `_pa5_rebuilds` (about 60 s per process) supplies the loadings. Each return source then costs a few seconds of cross-sectional OLS.
- **Slot waits:** batch 1 waited about 4 minutes and batch 2 about 2 minutes for an evaluation slot.
- The coordinator's NaN-on-empty-days rule doesn't apply: every PA7 score is dense. The gated subsets (thirds, [exJ], sign agreement) are never empty on a session.

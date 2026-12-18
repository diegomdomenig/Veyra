# PA5 · `two_level_resid`: local factor continues, specific part reverts

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: `src/veyra/research/alphas/r2/px_stat_arb.py`, PA5 section (after PA3; PA1 and PA3 are unchanged). All 51 expressions are registered and passed `leak.check_alpha`. Where the standard synthetic panel could not score an expression (independent returns give gamma 0, or a warm-up past its 400 rows), the same checks were run by hand on synthetic panels with a planted cluster structure (T = 400 and 800 for same-day and future rows, T = 1,300 for the look-back cap); see section 7. No expression uses VWAP.*

## 1. Mechanism

Between the broad factors and pure stock noise sit local factors: small groups of stocks traded as a theme. The thesis: theme moves come from slower flows and persist for days, while the stock-specific remainder reverts. Plain residual reversal fades both, so splitting them should raise the hit rate. The catalogue's own doubt test: if the local leg's IC is negative, themes revert, the sign flips, and the idea reduces to PA25.

**Construction (catalogue, shared definitions).**
- `x = ln(1 + ret)`, NaN on `ret_suspect`. `xw` is x clipped daily to the median ± 5 × 1.4826 × MAD, used only for estimation (PA1's helpers).
- **Rebuilds** every 21 sessions, at absolute rows r = 251 + 21k, on the 252 sessions of `xw` ending r. Names: universe members with at least 200 returns, about 1,985 a rebuild.
  - The top 15 principal components of the correlation matrix give the loadings B, in return units.
  - Projecting the 15 components out of the standardised returns gives the residual correlation matrix. It is shrunk 20% towards zero and clustered by average linkage on sqrt(2(1 − ρ)), cut to about n/12 clusters. Any cluster above 40 names is split again; clusters under 4 names are unassigned.
  - Typical result: about 165 clusters, median size 10-11, 97-100% of names assigned. 95-100% of the clusters span more than one sic2 code.
- Rebuild r serves rows r+1 … r+21, so every row uses loadings and clusters estimated through the previous session.
- **Daily, each row s:**
  - `e^pca`: the residual of the cross-sectional OLS of x_s on [1, B].
  - `local`: the leave-one-out mean of `e^pca` over the stock's cluster, with at least 3 others.
  - `γ`: the 126-session OLS slope of `e^pca` on `local`, clipped to [0, 2]. Its median is 0.24; 23% of the values are 0. The median 126-session correlation of `e^pca` with `local` is 0.11.
  - `spec = e − γ·local`.
- **Score of session t:**
  `−Σn spec / (sd63(spec)·√n) + λ · γ_{t−1}·Σn local / (sd63(γ·local)·√n)`
  - Sums over rows t−n … t−1.
  - The `__1530` forms use the last n−1 full sessions plus the partial day t: the 15:30 return's residual on the same loadings, and its leave-one-out cluster mean.
  - After that, PA1's guards (STALE, YOUNG, PIN), cross-sectional demeaning and ±3 robust-sd winsorising (`_finish`).
- Cluster size is a parameter of the engine (`size`, default 12): clusters are cut to about n/size and split above 40·size/12. It is the variable that mattered most (section 3).

**Timing (decision 1):** bars to t−1. The `__1530` forms add day t only through the 15:30 snapshot (`r_1530`), with loadings, clusters and γ from bars to t−1.

## 2. Expressions tried (`ex`, 2012-2021)

Each cell gives:
- gross Sharpe at the best-gross half-life (h), then at h0;
- the residual Sharpe after momentum and reversal, best-gross h / h0;
- the mean rank IC in %, with its Newey-West t;
- daily turnover at the best-net half-life;
- the net Sharpe at the best-net half-life.

**Styled** = industry + beta, volatility, size (the headline; PA5 is not a style thesis). **Plain** = industry only. Names start with `r2_pa5_two_level_resid`.

**Batch 1 (planned before any result).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `(main)` | catalogue: λ 0.5, 5-session sums, clusters of ~12 | the catalogue's form | 1.16 (h5) · 0.90 · 1.01 / 0.47 · -0.12 (-1.3) · 0.132 · 0.07 | 0.91 (h5) · 0.80 · 0.71 / 0.47 · -0.12 (-1.1) · 0.132 · 0.11 |
| `__l0` | λ 0: specific leg alone | does fading only the specific part beat fading all? | 1.15 (h5) · 0.99 · 1.02 / 0.65 · -0.04 (-0.4) · 0.132 · 0.26 | 0.92 (h2) · 0.90 · 0.69 / 0.65 · -0.03 (-0.2) · 0.132 · 0.26 |
| `__l1` | λ 1 | catalogue variant | 1.03 (h5) · 0.70 · 0.85 / 0.24 · -0.17 (-2.1) · 0.086 · -0.21 | 0.84 (h5) · 0.62 · 0.64 / 0.25 · -0.18 (-2.1) · 0.099 · -0.18 |
| `__loc` | local leg alone (follow the theme), 5 sessions | the prediction: each leg has positive IC alone | -0.12 (h60) · -0.70 · -0.14 / -0.33 · -0.21 (-2.9) · 0.094 · -0.98 | -0.19 (h60) · -0.84 · -0.05 / -0.55 · -0.25 (-3.1) · 0.092 · -0.93 |
| `__e5` | control: −Σ5 e^pca / sd, no split | what the split adds | 1.09 (h5) · 1.01 · 0.92 / 0.71 · 0.01 (0.0) · 0.133 · 0.21 | 0.94 (h0) · 0.94 · 0.75 / 0.75 · 0.03 (0.2) · 0.132 · 0.24 |
| `__n3` | 3-session sums | catalogue variant | 1.19 (h5) · 0.94 · 1.05 / 0.54 · -0.06 (-0.7) · 0.127 · -0.03 | 0.96 (h5) · 0.79 · 0.76 / 0.46 · -0.07 (-0.7) · 0.127 · 0.03 |
| `__n10` | 10-session sums | catalogue variant | 1.13 (h5) · 0.96 · 1.04 / 0.65 · -0.08 (-0.8) · 0.122 · 0.15 | 0.85 (h5) · 0.73 · 0.66 / 0.41 · -0.11 (-1.0) · 0.092 · 0.14 |
| `__pc1` | local = PC1-weighted leave-one-out cluster mean | catalogue variant | 1.15 (h5) · 0.90 · 1.01 / 0.48 · -0.13 (-1.4) · 0.132 · 0.09 | 0.89 (h5) · 0.79 · 0.68 / 0.46 · -0.13 (-1.3) · 0.132 · 0.11 |
| `__xsic` | local from cluster members outside the stock's sic2 | the prediction: cross-industry themes survive neutralisation | 1.22 (h5) · 1.04 · 1.13 / 0.73 · -0.04 (-0.4) · 0.131 · 0.11 | 1.00 (h2) · 0.93 · 0.82 / 0.71 · -0.04 (-0.3) · 0.130 · 0.13 |
| `__tri` | specific leg as the centred linear 60-session kernel (PA3's best form) + 0.5 × local leg | the 5-session sum is mostly 5-day reversal in PA3 | 1.31 (h5) · 1.13 · 1.04 / 0.78 · 0.09 (1.1) · 0.097 · 0.24 | 0.73 (h5) · 0.63 · 0.46 / 0.30 · 0.07 (0.7) · 0.070 · 0.14 |
| `__tri_e` | control: the same kernel on the whole residual | like-for-like for `__tri` | 1.28 (h5) · 1.22 · 0.99 / 0.89 · 0.23 (2.2) · 0.102 · 0.55 | 0.77 (h0) · 0.77 · 0.43 / 0.43 · 0.22 (1.9) · 0.068 · 0.37 |
| `__loc21` | local leg alone over 21 sessions | theme momentum at a month (PA71's sign question) | -0.38 (h60) · -0.42 · -0.51 / -0.11 · -0.08 (-1.1) · 0.050 · -0.96 | -0.41 (h0) · -0.41 · -0.11 / -0.11 · -0.08 (-1.0) · 0.049 · -0.93 |
| `__tight` | main only where corr(e, local) over 126 sessions is above the day's median (gated) | PA94: tight clusters should strengthen it | 1.20 (h5) · 0.76 · 1.05 / 0.33 · -0.05 (-0.9) · 0.071 · 0.11 | 0.99 (h5) · 0.69 · 0.83 / 0.36 · -0.08 (-1.1) · 0.070 · 0.15 |
| `__exj` | main, no position 5 sessions after a JUMP (gated) | [exJ] | 1.20 (h5) · 0.96 · 1.05 / 0.57 · -0.12 (-1.4) · 0.130 · 0.05 | 0.98 (h5) · 0.87 · 0.79 / 0.58 · -0.12 (-1.2) · 0.130 · 0.11 |
| `__1530` | main with the partial day t to 15:30 in the sums | decision-1 timing | 1.25 (h5) · 1.22 · 1.14 / 0.97 · 0.18 (1.7) · 0.133 · 0.21 | 1.05 (h0) · 1.05 · 0.86 / 0.86 · 0.17 (1.5) · 0.133 · 0.22 |
| `__loc_1530` | local leg alone with the partial day t | does the theme continue at the shortest horizon? | -0.21 (h60) · -0.45 · -0.22 / -0.11 · -0.14 (-1.8) · 0.094 · -1.07 | -0.23 (h60) · -0.54 · -0.09 / -0.23 · -0.17 (-2.1) · 0.093 · -0.97 |

**Batch 2 (the local leg reverts; fade it, fix gamma at 1, combine the best timings, vary the cluster size).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__lneg` | λ −0.5: fade the local part too, with its own weight | batch 1: the local leg reverts | 1.11 (h5) · 1.04 · 0.93 / 0.74 · 0.05 (0.4) · 0.133 · 0.26 | 0.96 (h0) · 0.96 · 0.78 / 0.78 · 0.07 (0.5) · 0.133 · 0.26 |
| `__lneg1` | λ −1 | same | 1.07 (h2) · 1.04 · 0.79 / 0.73 · 0.10 (0.9) · 0.134 · 0.19 | 0.99 (h0) · 0.99 · 0.82 / 0.82 · 0.13 (1.1) · 0.133 · 0.22 |
| `__gap` | −Σ5 (e − local) / sd: gamma fixed at 1 | is fitting gamma worth it? | 1.12 (h5) · 0.95 · 0.97 / 0.57 · -0.05 (-0.5) · 0.133 · 0.12 | 0.91 (h2) · 0.87 · 0.67 / 0.60 · -0.04 (-0.4) · 0.133 · 0.17 |
| `__tri_l0` | 60-session kernel of spec alone | the kernel without the local leg | 1.29 (h5) · 1.19 · 1.00 / 0.85 · 0.21 (2.1) · 0.101 · 0.51 | 0.75 (h0) · 0.75 · 0.40 / 0.40 · 0.19 (1.8) · 0.070 · 0.32 |
| `__tri_lneg` | kernel of spec − 0.5 × kernel of γ·local | fade both legs over 60 sessions | 1.25 (h5) · 1.17 · 0.96 / 0.81 · 0.24 (2.4) · 0.070 · 0.54 | 0.82 (h40) · 0.74 · 0.62 / 0.39 · 0.23 (2.1) · 0.067 · 0.42 |
| `__1530_l0` | `__1530` with λ 0 | the best timing, no local leg | 1.29 (h0) · 1.29 · 1.13 / 1.13 · 0.30 (2.3) · 0.133 · 0.39 | 1.12 (h0) · 1.12 · 1.01 / 1.01 · 0.30 (2.1) · 0.132 · 0.36 |
| `__1530_lneg` | `__1530` with λ −0.5 | the best timing, fade local | 1.29 (h0) · 1.29 · 1.13 / 1.13 · 0.36 (2.7) · 0.133 · 0.39 | 1.13 (h0) · 1.13 · 1.04 / 1.04 · 0.37 (2.6) · 0.133 · 0.36 |
| `__lneg_xsic` | `__lneg` with the cross-sic local | combine two batch-1 leads | 1.07 (h10) · 1.03 · 0.98 / 0.72 · 0.05 (0.5) · 0.132 · 0.23 | 0.97 (h0) · 0.97 · 0.79 / 0.79 · 0.09 (0.6) · 0.132 · 0.26 |
| `__loc_c24` | local leg alone, clusters of ~24 | does the sign depend on granularity? | -0.21 (h60) · -0.74 · -0.19 / -0.38 · -0.22 (-3.2) · 0.093 · -1.06 | -0.30 (h60) · -0.86 · -0.18 / -0.58 · -0.27 (-3.4) · 0.092 · -1.07 |
| `__loc_c6` | local leg alone, clusters of ~6 | same | 0.01 (h2) · -0.03 · 0.45 / 0.49 · -0.09 (-1.2) · 0.088 · -0.91 | -0.16 (h60) · -0.30 · -0.06 / 0.12 · -0.14 (-1.6) · 0.087 · -0.87 |
| `__l0_c24` | λ 0, clusters of ~24 | cluster-size plateau | 1.14 (h5) · 1.00 · 1.01 / 0.67 · -0.04 (-0.3) · 0.133 · 0.26 | 0.92 (h2) · 0.91 · 0.69 / 0.69 · -0.02 (-0.2) · 0.132 · 0.26 |
| `__l0_c6` | λ 0, clusters of ~6 | cluster-size plateau | 1.25 (h5) · 1.11 · 1.16 / 0.88 · -0.01 (-0.1) · 0.127 · 0.20 | 1.00 (h2) · 0.97 · 0.82 / 0.78 · 0.00 (0.0) · 0.127 · 0.25 |

**Batch 3 (the 60-session kernel with the partial day; plateaus of the kernel length and the gamma window).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__tri_1530` | 60-session kernel of spec with the partial day t as newest day | combine the two best forms | 1.29 (h5) · 1.22 · 1.00 / 0.90 · 0.31 (2.9) · 0.101 · 0.58 | 0.81 (h0) · 0.81 · 0.49 / 0.49 · 0.29 (2.5) · 0.067 · 0.36 |
| `__tri_e_1530` | control: the same on the whole residual | like-for-like | 1.30 (h5) · 1.21 · 1.00 / 0.89 · 0.33 (2.9) · 0.101 · 0.63 | 0.80 (h0) · 0.80 · 0.47 / 0.47 · 0.32 (2.6) · 0.068 · 0.40 |
| `__tri_l0_w30` | `__tri_l0` with a 30-session kernel | kernel-length plateau | 1.23 (h40) · 0.80 · 0.94 / 0.22 · 0.11 (1.1) · 0.117 · 0.41 | 0.89 (h60) · 0.56 · 0.64 / 0.12 · 0.09 (0.9) · 0.116 · 0.31 |
| `__tri_l0_w120` | `__tri_l0` with a 120-session kernel | kernel-length plateau | 1.18 (h0) · 1.18 · 0.87 / 0.87 · 0.32 (3.3) · 0.067 · 0.53 | 0.89 (h0) · 0.89 · 0.62 / 0.62 · 0.34 (3.3) · 0.067 · 0.44 |
| `__l0_g63` | `__l0` with gamma over 63 sessions | gamma-window plateau | 1.14 (h5) · 1.01 · 1.01 / 0.70 · -0.04 (-0.4) · 0.132 · 0.20 | 0.92 (h2) · 0.92 · 0.70 / 0.69 · -0.03 (-0.2) · 0.132 · 0.21 |
| `__l0_g252` | `__l0` with gamma over 252 sessions | gamma-window plateau | 1.12 (h5) · 0.98 · 0.96 / 0.64 · -0.02 (-0.2) · 0.132 · 0.26 | 0.89 (h2) · 0.89 · 0.65 / 0.64 · -0.01 (-0.1) · 0.132 · 0.26 |

**Batch 4 (tight clusters: the split starts to pay).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__l0_c4` | λ 0, clusters of ~4 | batch 2: tighter clusters help | 1.39 (h10) · 1.17 · 1.36 / 0.89 · 0.13 (1.1) · 0.128 · 0.40 | 1.06 (h10) · 0.95 · 0.94 / 0.70 · 0.12 (0.9) · 0.128 · 0.39 |
| `__l0_c8` | λ 0, clusters of ~8 | size plateau | 1.13 (h5) · 1.05 · 1.00 / 0.77 · -0.02 (-0.2) · 0.130 · 0.21 | 0.94 (h0) · 0.94 · 0.73 / 0.73 · -0.01 (-0.1) · 0.130 · 0.24 |
| `__loc_c4` | local leg alone, clusters of ~4 | sign at the tightest size | 0.21 (h20) · -0.12 · 0.35 / 0.37 · -0.12 (-1.1) · 0.083 · -0.62 | -0.00 (h20) · -0.27 · 0.18 / 0.14 · -0.15 (-1.3) · 0.081 · -0.75 |
| `__c6` | λ 0.5, clusters of ~6 | the catalogue's λ with tight clusters | 1.30 (h5) · 1.20 · 1.22 / 0.98 · -0.05 (-0.5) · 0.127 · -0.01 | 1.05 (h2) · 1.01 · 0.87 / 0.81 · -0.06 (-0.5) · 0.127 · 0.05 |
| `__l1_c6` | λ 1, clusters of ~6 | same | 1.28 (h2) · 1.21 · 1.11 / 0.97 · -0.07 (-0.9) · 0.080 · -0.31 | 1.04 (h2) · 1.00 · 0.86 / 0.77 · -0.09 (-1.1) · 0.080 · -0.23 |
| `__1530_e` | control: −(Σ4 e + e of day t to 15:30) / sd, no split | like-for-like for the partial-day forms | 1.26 (h0) · 1.26 · 1.09 / 1.09 · 0.34 (2.5) · 0.180 · 0.36 | 1.11 (h0) · 1.11 · 1.00 / 1.00 · 0.35 (2.4) · 0.133 · 0.33 |
| `__1530_l0_c6` | partial day, λ 0, clusters of ~6 | combine timing and size | 1.41 (h0) · 1.41 · 1.32 / 1.32 · 0.33 (2.5) · 0.127 · 0.34 | 1.21 (h0) · 1.21 · 1.13 / 1.13 · 0.33 (2.4) · 0.127 · 0.36 |
| `__tri_l0_c6` | 60-session kernel of spec, clusters of ~6 | kernel form at size 6 | 1.30 (h2) · 1.26 · 1.02 / 0.96 · 0.20 (2.1) · 0.106 · 0.43 | 0.84 (h60) · 0.75 · 0.71 / 0.41 · 0.17 (1.6) · 0.058 · 0.40 |
| `__tri_1530_c6` | kernel with partial day, clusters of ~6 | same | 1.25 (h5) · 1.21 · 0.95 / 0.88 · 0.30 (2.8) · 0.107 · 0.49 | 0.81 (h60) · 0.78 · 0.68 / 0.45 · 0.28 (2.4) · 0.057 · 0.38 |

**Batches 5-6 (partial day × tight clusters × λ).**

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| `__1530_l0_c4` | partial day, λ 0, clusters of ~4 | size plateau with the partial day | 1.45 (h0) · 1.45 · 1.30 / 1.30 · 0.43 (3.3) · 0.127 · 0.45 | 1.21 (h0) · 1.21 · 1.09 / 1.09 · 0.42 (3.0) · 0.126 · 0.42 |
| `__1530_l0_c8` | partial day, λ 0, clusters of ~8 | same | 1.34 (h0) · 1.34 · 1.22 / 1.22 · 0.32 (2.4) · 0.182 · 0.34 | 1.16 (h0) · 1.16 · 1.07 / 1.07 · 0.32 (2.3) · 0.130 · 0.34 |
| `__1530_c6` | partial day, λ 0.5, clusters of ~6 | the catalogue's λ, tight clusters, partial day | 1.53 (h0) · 1.53 · 1.44 / 1.44 · 0.26 (2.4) · 0.128 · 0.17 | 1.29 (h0) · 1.29 · 1.20 / 1.20 · 0.24 (2.2) · 0.127 · 0.20 |
| `__1530_c4` | partial day, λ 0.5, clusters of ~4 | same, tightest | 1.65 (h0) · 1.65 · 1.50 / 1.50 · 0.35 (3.2) · 0.127 · 0.44 | 1.39 (h0) · 1.39 · 1.28 / 1.28 · 0.32 (2.9) · 0.126 · 0.40 |
| `__c4` | bars to t−1, λ 0.5, clusters of ~4 | the catalogue's timing at the tightest size | 1.46 (h10) · 1.21 · 1.40 / 0.93 · 0.04 (0.4) · 0.128 · 0.27 | 1.11 (h10) · 0.96 · 0.99 / 0.71 · 0.01 (0.1) · 0.128 · 0.27 |
| `__1530_l1_c4` | partial day, λ 1, clusters of ~4 | λ plateau at size 4 | 1.67 (h0) · 1.67 · 1.46 / 1.46 · 0.25 (2.7) · 0.127 · 0.25 | 1.43 (h0) · 1.43 · 1.27 / 1.27 · 0.22 (2.3) · 0.127 · 0.19 |
| `__loc_1530_c4` | local leg alone, partial day, clusters of ~4 | sign of the local leg at size 4 | 0.42 (h20) · 0.24 · 0.63 / 0.71 · -0.05 (-0.5) · 0.083 · -0.48 | 0.19 (h20) · 0.10 · 0.42 / 0.51 · -0.08 (-0.7) · 0.081 · -0.62 |
| `__1530_c4_exj` | `__1530_c4`, no position 5 sessions after a JUMP (gated) | [exJ] | 1.71 (h10) · 1.67 · 1.71 / 1.52 · 0.21 (3.4) · 0.072 · 0.68 | 1.44 (h0) · 1.44 · 1.34 / 1.34 · 0.22 (3.3) · 0.071 · 0.67 |

**Controls loaded, not re-run (current panel):**
- `r2_pa1_pca_s_ctrl`: 1.16 (h5) · 1.04 · 0.96 / 0.76 styled; 1.18 (h5) · 1.01 plain.
- `r2_pr2_lowrisk_short_leg_kink__rev21_ctrl` (1-month reversal): 0.81 (h2) · 0.80 styled.
- PA3's alphas were not yet re-evaluated on the new panel when this ran, so they are not compared here.

51 expressions in total (16 + 12 + 6 + 9 + 5 + 3), all registered, none dropped.

## 3. What I learned

1. **The catalogue's form at its own cluster size: the local leg reverts, and the doubt test fires.**
   - The local leg alone has a negative IC at every horizon tried:
     - `__loc` (5 sessions): h0 −0.70, IC t −2.9;
     - `__loc21` (21 sessions): −0.42;
     - `__loc_1530` (with the partial day): −0.45.
   - So adding it hurts: λ = 0 / 0.5 / 1 give 0.99 / 0.90 / 0.70 at h0.
   - Fading it instead (`__lneg`, `__lneg1`, h0 1.04) helps only a little.
   - By year, the local leg continued only in 2012 (2.37 at the best-gross h) and reverted in most later years.
   - At about 12 names, a "theme" is a small portfolio whose short-term moves revert, like the old 1-month industry reversal.
2. **At that size the split itself is worth nothing.**
   - `__l0` and the no-split control `__e5` have a daily P&L correlation of 0.99 (1.15 / 0.99 against 1.09 / 1.01).
   - The reason: the cluster explains little of a stock's residual (median correlation 0.11, median γ 0.24), so spec ≈ e.
   - Neither γ's window (63 / 126 / 252: 1.14 / 1.15 / 1.12) nor fixing γ at 1 (`__gap` 1.12) changes this.
   - Neither do the PC1-weighted local (`__pc1`, identical to main) or the cross-sic local (`__xsic` 1.22 / 1.04, the best of batch 1's λ = 0.5 forms, but within noise).
3. **Cluster size is the lever, and it turns the thesis around.**
   - The local leg alone, h0, styled, by cluster size: about 24 names −0.74 (IC t −3.2); 12: −0.70; 6: −0.03 (0.49 after momentum and reversal); 4: −0.12 (0.37 after them, best-gross h20 +0.21).
   - With the partial day, at size 4 (`__loc_1530_c4`): +0.24 at h0 and +0.42 at h20, with residual 0.63 / 0.71.
   - So broad clusters revert, and the tightest groups don't. Those are close substitutes: same-business pairs and triples, share-class-like twins.
   - The specific leg improves as clusters tighten (λ 0, bars to t−1, best-gross / h0):
     - size 24: 1.14 / 1.00;
     - size 12: 1.15 / 0.99;
     - size 8: 1.13 / 1.05;
     - size 6: 1.25 / 1.11;
     - size 4: 1.39 / 1.17.
     - The no-split control `__e5` gives 1.09 / 1.01.
   - With tight clusters the catalogue's λ > 0 now beats λ = 0:
     - size 6: λ 0 / 0.5 / 1 give 1.25 / 1.30 / 1.28;
     - size 4 with the partial day: 1.45 / 1.65 / 1.67 at h0.
   - So the thesis holds where "local" means a few close substitutes: the stock's own deviation from them reverts, and their joint move is not faded.
4. **The partial day t adds the most at h0.**
   - The 15:30 forms peak at h0, and the residual after momentum and reversal stays high: `__1530_c4` 1.65 at h0, residual 1.50.
   - The partial day lifts the catalogue's form from 0.90 to 1.22 at h0 (size 12) and the tight forms by 0.2-0.4.
   - Unlike PA1, the 15:30 residual here is computed on the same frozen loadings and clusters, so day t's move enters as a residual, not a raw return.
   - The no-split control with the partial day (`__1530_e`) is 1.26 / 1.26. Its gain over the 5-session control `__e5` (1.09 / 1.01) is pure timing. The split adds to it only with tight clusters: 1.41 at size 6, 1.45 at size 4 (λ 0), 1.65 at size 4 (λ 0.5).
5. **The 60-session kernel (PA3's best form) gains little from the split.**
   - `__tri` 1.31 / 1.13 against its control `__tri_e` 1.28 / 1.22.
   - `__tri_1530` 1.29 / 1.22 against `__tri_e_1530` 1.30 / 1.21.
   - At size 6, `__tri_l0_c6` 1.30 / 1.26.
   - Kernel length is a plateau: 30 / 60 / 120 give 1.23 / 1.29 / 1.18.
   - The kernel forms are much weaker in the plain version (0.73-0.84). Over 60 sessions the specific residual carries a style tilt that the styled version removes.
   - The split matters at the fast (1-5 session) horizon, where the theme moves are.
6. **Conditioning:**
   - Tightness gating (`__tight`, PA94: 1.20 / 0.76) keeps the best-gross Sharpe, halves turnover and loses at h0. Tight clusters (point 3) do the same job better.
   - [exJ] is neutral to mildly positive. On the main expression, `__1530_c4_exj` gives 1.71 (h10) / 1.67, residual 1.71 / 1.52, with turnover 0.072 and net 0.68, against 0.44 without the gate: excluding post-jump names lets the score be held longer.
7. **What PA5's best form adds over known signals** (daily gross P&L at h0, `ex`). `__1530_c4` regressed on:
   - its own no-split control `__1530_e`: correlation 0.80, beta 0.57, **residual Sharpe 1.08**;
   - its λ 0 twin `__1530_l0_c4`: correlation 0.94, residual 0.84 (what following the local leg adds);
   - 1-month reversal (`rev21_ctrl`): correlation 0.58, residual 1.46;
   - the library `pca_s` control: correlation 0.36, residual 1.37.
   - Bars-to-t−1 `__c4` on `__e5`: residual 0.68; on rev21: residual 0.91.

## 4. Robustness of the chosen ones (`ex`)

**`__1530_c4` (main).**
- Half-lives, styled: 1.65 / 1.40 / 1.51 / 1.51 / 1.42 / 1.06 / 0.89 at h0 / 2 / 5 / 10 / 20 / 40 / 60; plain 1.39 / 1.09 / 1.12 / 1.17 / 1.20 / 0.94 / 0.80.
- Years, styled, h0, 2012-2021: 3.05, 2.37, 0.51, 2.49, 1.08, 3.06, 0.60, 1.38, 2.43, 1.98. Positive in all ten; 2019, the weak year of the other residual theses, is 1.38. Plain is positive in all ten (lowest 0.35 in 2014).
- Neighbours:
  - λ 0 / 0.5 / 1: 1.45 / 1.65 / 1.67.
  - Size 4 / 6 / 12: 1.65 / 1.53 / 1.25. The same direction holds for λ 0 (1.45 / 1.41 / 1.29, size 8 1.34). Size 4 is the floor, since a cluster needs 4 names.
  - Bars to t−1 at size 4 (`__c4`): 1.46 (h10).
  - The size pattern is monotone, not a plateau: tighter is better down to the minimum cluster size.
- Neutralisations: plain 1.39 / 1.39, 0.26 below styled. Residual after momentum and reversal: 1.50 styled, 1.28 plain (`mr_beta_rev` 0.38, R² 0.44).
- Size: positive in every liquidity tercile (1.38 / 1.05 / 1.03, low / mid / high).
- Sides: long 1.80% and short 1.74% a year against the market (Sharpe 0.94 / 1.00).
- Concentration: the top 1% of name-days carry 11% of the absolute P&L, and clipping returns at ±30% raises the Sharpe to 1.70. The largest name-days are real moves (MMR, KCG 2012, SGMO, RJET, GTAT), none flagged suspect.
- Costs: turnover 0.127 at h0. Net is 0.44 at the best-net half-life; the [exJ] version is 0.68.

**`__c4` (runner-up, the catalogue's timing).**
- `ex` 1.46 (h10) / 1.21, residual 1.40 / 0.93; plain 1.11 / 0.96.
- Years at the best-gross h: all ten positive (0.14 in 2014, 0.18 in 2015). At h0, three negative years (2014 −1.63, 2016 −0.06, 2018 −0.54).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Chosen on `ex` before this run:
- the main (`__1530_c4`);
- `__c4`: the same at the catalogue's timing (bars to t−1), which isolates the partial day;
- the catalogue's own form (size 12, bars to t−1), which judges the thesis as written and tests the cluster-size finding against `__c4`.

| Expression | Styled | Plain | By year, styled (best-gross h / h0) |
|---|---|---|---|
| `__1530_c4` (main) | 1.04 (h20) · 0.48 · 1.27 / 0.49 · −0.19 (−0.9) · 0.131 · 0.07 | 0.85 (h20) · 0.29 · 0.99 / −0.01 · −0.22 (−1.0) · 0.130 · −0.02 | 2022 1.73 / 0.86; 2023 0.29 / 0.06 |
| `__c4` | 1.21 (h10) · 0.15 · 1.38 / 0.14 · −0.40 (−1.6) · 0.132 · 0.11 | 1.07 (h10) · 0.02 · 1.04 / −0.27 · −0.43 (−1.8) · 0.131 · 0.05 | 2022 1.63 / 0.14; 2023 0.76 / 0.18 |
| (catalogue form) | 0.55 (h60) · 0.20 · 1.08 / 0.15 · −0.46 (−2.3) · 0.087 · 0.13 | 0.44 (h60) · 0.20 · 0.93 / −0.31 · −0.45 (−2.1) · 0.086 · 0.06 | 2022 0.93 / 0.02; 2023 0.09 / 0.42 |

- **Tight clusters held up.** At the best-gross half-life the size-4 forms (1.04-1.21) are about double the catalogue's size-12 form (0.55), the `ex` ordering again. Both years are positive for all three.
- **h0 weakened, as for PA1 and PA3 on `cf`.**
  - The best half-life moves out (h10-h60) and the mean IC turns negative.
  - The partial day still adds at h0: the main 0.48 against `__c4` 0.15. Regressed on `__c4`, the main leaves a residual Sharpe of 0.58 on `cf`; regressed on the catalogue form, 0.46.
  - Unlike PA1 and PA3, 2022 is the better year here (1.63-1.73 at the best-gross h).
- **The main's residual after momentum and reversal stays high** (1.27 at h20), so the `cf` P&L is not just the reversal factors.
- **Sides and size, main at h0:** long +2.9% a year, short −2.0% against the market (the short side lost). By liquidity tercile −0.67 / 0.74 / 0.57: the least liquid tercile lost on `cf`, though it was the best on `ex`.
- Net is about 0 on `cf` at the evaluated half-lives.

## 6. Recommendation

- **Main: `r2_pa5_two_level_resid__1530_c4`**, the catalogue's score (λ = 0.5, 5-session sums) with two changes:
  - clusters of about 4 names (residual-correlation clusters cut to n/4, split above 13) instead of 12;
  - the partial day t to 15:30 as the newest of the 5 days.
  - `ex`: 1.65 at h0 (its best), residual 1.50; plain 1.39. Positive in all ten years and all three liquidity terciles.
  - `cf`: 1.04 (h20) / 0.48 at h0, residual 1.27 / 0.49.
- **Runners-up:**
  - `__c4`, the same at bars to t−1: `ex` 1.46 (h10) / 1.21; `cf` 1.21 (h10) / 0.15.
  - `__1530_c4_exj` (not run on `cf`; the same signal with the [exJ] gate): `ex` 1.71 (h10) / 1.67, residual 1.71, turnover 0.072, net 0.68. It is the best net and best-gross expression, and the obvious first lever if the main is kept.
  - `__1530_l0_c6` (λ 0, size 6, partial day), for a version without the local leg: 1.41 / 1.41, residual 1.32.
- **Expressions tried:** 51 (16 planned up front, 35 from the diagnosis), all registered, none dropped.
- **Controls:**
  - no split: `__e5`, `__tri_e`, `__tri_e_1530`, `__1530_e`;
  - loaded: `r2_pa1_pca_s_ctrl` and the 1-month reversal control.
- **For the user to judge:**
  - **The thesis as written fails, and the size-dependent version works.** At the catalogue's cluster size (about 12) themes revert: the local leg's IC is negative, the catalogue's own doubt condition. With clusters of 4-6 near-substitutes the local leg is about flat to positive, and the split plus a following local leg adds a residual Sharpe of about 1.1 over the no-split residual reversal on `ex`. That increment held on `cf` only at the best-gross half-life.
  - **The size result is monotone down to the floor** (4 names, the minimum cluster). I did not try smaller groups (pairs or triples would need a different minimum and overlap with PA23-PA36). That is the natural next test, and a reason for caution: the best value sits at the edge of the grid.
  - **h0 vs slower holding.** `ex` peaks at h0, `cf` at h10-h20. The h10 [exJ] form (net 0.68 on `ex`) may be the safer trading form.
  - **Overlap with PA25** (cluster reversion) and the pairs theses: the size-12 local-leg reversal is PA25's mechanism.

## 7. Harness gaps, data problems and process notes

- **2022-2023 seen before the `cf` runs (to log).**
  - Early on, I ran an engine diagnostic on the panel loaded by `panel.cached()`, which runs to the end of 2023. It printed cluster statistics for rebuild dates through 2023-10. It also printed one pooled rank IC of each leg over 2012-2023 (spec 0.61%, local −0.31%).
  - The IC was also wrongly specified: same-row return, not the next session's.
  - It did not inform the expression choices (the `ex` evaluations did), but it is a view of 2022-2023 outside the `cf` log.
  - No 2024+ row was printed or seen at any point.
- **Synthetic leak data cannot score cluster alphas.**
  - The standard synthetic panel has independent returns, so γ is 0 almost everywhere. A score that is 0 for most names has a winsorising MAD of 0, so the row is dropped and the check is "untestable". So were warm-ups past 400 rows (60-session kernel, γ over 252).
  - I added structured synthetic panels with planted groups (scratch `leak2.py`, `leak3.py`). All PA5 expressions pass same-day, future rows and the look-back cap there, with one exception below.
- **Look-back check and cumulative-sum rounding.**
  - On a 160-name structured panel, the size-24 local leg failed `assert_lookback_cap` by about 1e-6.
  - I traced it: e, local, γ and the specific leg are identical to 1e-14. The difference comes from `ops.ts_std` (cumulative-sum differences) of γ·local where γ is near 0, so the window variance is near the rounding floor.
  - It is not a real look-back (the windows reach about 460 sessions), but the harness cannot tell the two apart. A windowed, non-cumulative sd for near-zero series would avoid it.
- **Shared engine cost:** about 60 s per cluster size for the 171 rebuilds (SVD and average linkage on about 2,000 names) plus a few seconds for the daily residuals, against about 20 minutes for `pca_s`. Each size adds four (T, N) float32 arrays.
- **Slot waits:** batch 2 waited about 20 minutes behind the coordinator's re-evaluation. I stopped my own waiting run to merge batches 2 and 3 into one queue entry, as PA3 did.

# PM2 `resid_mom_pca`: momentum of the out-of-sample PCA residual

*Round-2 implementation, 2026-12-17, on the fixed data. Code: `src/veyra/research/alphas/r2/px_momentum.py`, section PM2, appended after PM1. PM10 and PM1 are untouched apart from one `import warnings` line added to the module header. 23 expressions registered, all evaluated on `ex`; 3 run once on `cf`. PM1's alphas and benchmarks were loaded from the registry, not re-run.*

## 1. Mechanism

Statistical factors pick up themes that SIC codes and a single beta miss: rates sensitivity, growth against value, crowded trades. The return left after removing them should be closer to pure firm news, and firm news is the part that drifts. PM1 found that under the styled neutraliser, beta-and-industry residual momentum is the raw 12-1 book (P&L correlation 0.99). The question for PM2 is whether a richer, statistical residual gets out of that trap.

**Construction (catalogue main):**
- **Refit:** every 21 sessions, at refit row r:
  - take the members (one line per company) with at least 240 of the last 252 log returns (suspect bars removed);
  - standardise each stock by its own mean and standard deviation;
  - take the top K = 15 eigenvectors of the correlation matrix. They come from the 252 × 252 Gram matrix, so the cost is one small eigh per refit;
  - eigenportfolio k holds v_k[i] / sd[i], and its return is factor k.
- **Loadings:** OLS of every stock with at least 200 returns on a constant and the K factor returns, over the same 252 sessions. Non-members are included, so that new members have a history.
- **Residual:** for rows r+1 … r+21, `e_pca[s] = lr[s] − Σ_k loading_k · f_k[s]`, with the weights and loadings fixed at r, so it is out of sample. The intercept is kept as the stock's own drift. These out-of-sample residuals are stitched into one daily series.
- **Score:** `T_e(252, 21)` at u = t−1, then `z()`. This reuses PM1's `_pm1_window`.
- **Factor side:** `common = lr − e_pca`, the part of each day's return explained out of sample by the stock's PCA loadings. The `__common*` expressions take its 12-1 T-stat. This is the other half of the same split.

**Timing:**
- Row s uses data of s and a fit through r ≤ s−1. Every window ends at t−22, or at t−1 for `__common_m1`. Nothing of day t is read.
- All 23 expressions pass `leak.assert_no_same_day_leak` on `leak.synthetic`.

**Cost:** about 250 refits over the panel, a few seconds in total; each alpha took 45-65 s per version. **VWAP:** no expression uses VWAP.

## 2. Expressions tried (`ex`, 2012-2021)

Names start with `r2_pm2_resid_mom_pca`. **Styled** = industry + beta, volatility and size (the headline). **Plain** = industry only.

Each cell reads, in order:
- gross Sharpe at the best-gross half-life (that half-life in brackets);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal (`mr_resid_sharpe`, at the best-gross half-life);
- IC in % (Newey-West t in brackets);
- turnover;
- net Sharpe (best-net half-life).

Reference rows from PM1 (loaded, not re-run):
- `r2_pm1_resid_mom_beta`: styled 0.41 (h60) · 0.40 · 0.15 · 0.90 (4.6) · 0.024 · 0.28; plain 0.13 (h60) · 0.12 · 0.16 · 1.01 (4.0) · 0.022 · 0.04.
- `__bench_raw` (raw 12-1 T-stat): styled 0.36 (h2) · 0.36 · −0.07 · 0.92 (4.5) · 0.024 · 0.24; plain 0.18 (h60) · 0.17 · 0.31 · 1.16 (4.3) · 0.022 · 0.09.

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| (main) | T of the OOS PCA residual, K = 15, 12-1, z | catalogue main | 0.29 (h60) · 0.25 · −0.19 · 0.70 (4.3) · 0.023 · 0.13 | 0.04 (h60) · −0.02 · −0.15 · 0.76 (3.7) · 0.022 · −0.08 |
| `__k5` | K = 5 | catalogue variant; results should not swing with K | 0.30 (h60) · 0.26 · −0.16 · 0.75 (4.4) · 0.023 · 0.15 | 0.04 (h60) · −0.02 · −0.14 · 0.81 (3.8) · 0.022 · −0.07 |
| `__k30` | K = 30 | catalogue variant: does firm news get absorbed? | 0.25 (h60) · 0.23 · −0.29 · 0.67 (4.2) · 0.023 · 0.09 | 0.03 (h60) · −0.02 · −0.19 · 0.72 (3.6) · 0.022 · −0.09 |
| `__w126` | 6-1 months | catalogue variant | 0.34 (h60) · 0.23 · −0.06 · 0.59 (4.0) · 0.027 · 0.18 | 0.17 (h60) · 0.03 · 0.15 · 0.65 (3.8) · 0.026 · 0.04 |
| `__ind` | residual minus its SIC2 mean | catalogue variant | 0.30 (h60) · 0.26 · −0.17 · 0.70 (4.3) · 0.023 · 0.14 | 0.05 (h60) · −0.00 · −0.11 · 0.76 (3.8) · 0.022 · −0.06 |
| `__sum` | unscaled residual sum | does the volatility scaling matter? | 0.28 (h60) · 0.28 · −0.15 · 0.69 (4.3) · 0.027 · 0.14 | 0.07 (h60) · 0.05 · −0.09 · 0.73 (3.7) · 0.025 · −0.03 |
| `__common` | T of the factor part lr − e_pca, 12-1 | the other side of the split: where does the momentum live? | 0.56 (h5) · 0.55 · 0.46 · 0.46 (3.2) · 0.029 · 0.36 | 0.41 (h0) · 0.41 · 0.63 · 0.83 (3.7) · 0.031 · 0.25 |
| `__xraw` | main with the raw 12-1 T-stat regressed out each day | PM1's trick: isolate what the PCA residual adds | −0.18 (h40) · −0.34 · −0.22 · −0.01 (−0.1) · 0.023 · −0.42 | −0.24 (h60) · −0.50 · −0.39 · −0.39 (−2.7) · 0.021 · −0.39 |
| `__xpm1` | main with the PM1 main score regressed out | the direct PM1 comparison | −0.52 (h40) · −0.58 · −0.51 · −0.14 (−1.4) · 0.023 · −0.74 | −0.29 (h60) · −0.43 · −0.43 · −0.35 (−2.5) · 0.021 · −0.44 |
| `__small` | gated: less liquid half | catalogue: stronger in the bottom half | 0.13 (h60) · 0.08 · −0.36 · 0.34 (3.4) · 0.025 · −0.06 | −0.01 (h60) · −0.06 · −0.15 · 0.45 (3.7) · 0.023 · −0.15 |
| `__large` | gated: more liquid half | mirror | 0.41 (h0) · 0.41 · 0.15 · 0.53 (4.6) · 0.031 · 0.22 | 0.06 (h40) · 0.04 · −0.14 · 0.47 (3.3) · 0.022 · −0.04 |
| `__k1` | K = 1 | after batch 1: residual momentum falls as K rises; bridge to PM1 | 0.40 (h60) · 0.37 · 0.13 · 0.88 (4.4) · 0.024 · 0.27 | 0.10 (h60) · 0.09 · 0.10 · 1.01 (3.8) · 0.022 · 0.01 |
| `__common_k5` | factor part, K = 5 | factor-side plateau over K | **0.69** (h2) · **0.68** · **0.62** · 0.41 (2.7) · 0.034 · 0.49 | 0.52 (h0) · 0.52 · 0.78 · 0.79 (3.3) · 0.041 · 0.35 |
| `__common_k10` | factor part, K = 10 | plateau | 0.63 (h2) · 0.62 · 0.51 · 0.47 (3.3) · 0.034 · 0.42 | 0.44 (h0) · 0.44 · 0.66 · 0.83 (3.6) · 0.042 · 0.28 |
| `__common_k30` | factor part, K = 30 | plateau | 0.59 (h2) · 0.58 · 0.47 · 0.51 (3.6) · 0.024 · 0.40 | 0.41 (h0) · 0.41 · 0.64 · 0.89 (4.0) · 0.032 · 0.25 |
| `__common_w126` | factor part, 6-1 | lookback | 0.56 (h2) · 0.50 · 0.45 · 0.42 (2.9) · 0.046 · 0.30 | 0.36 (h2) · 0.36 · 0.51 · 0.73 (3.3) · 0.061 · 0.15 |
| `__common_m1` | factor part, last month (t−21..t−1) | factor momentum is said to be strongest at one month | 0.48 (h60) · −0.03 · 0.39 · −0.00 (−0.0) · 0.043 · 0.26 | 0.28 (h60) · −0.12 · 0.47 · 0.14 (0.6) · 0.039 · 0.14 |
| `__fmom` | loadings at the last refit × in-window factor returns, 12-1 T-stat, held 21 sessions | the textbook factor-momentum reading: today's exposures × the factors' past | 0.53 (h60) · 0.48 · 0.37 · 0.83 (4.2) · 0.025 · 0.41 | 0.18 (h5) · 0.16 · 0.32 · 1.01 (3.6) · 0.022 · 0.09 |
| `__common_xraw` | factor part (K = 15) with the raw 12-1 T-stat regressed out | is the factor side more than stock momentum? | 0.40 (h0) · 0.40 · 0.36 · 0.06 (0.6) · 0.029 · 0.15 | 0.36 (h0) · 0.36 · 0.53 · 0.33 (2.2) · 0.033 · 0.15 |
| `__common_k5_sum` | factor part, K = 5, unscaled sum | form | **0.77** (h0) · **0.77** · **0.71** · 0.46 (3.0) · 0.035 · **0.56** | 0.52 (h0) · 0.52 · 0.73 · 0.55 (2.4) · 0.043 · 0.36 |
| `__blend_k5` | z(residual side) + z(factor side), K = 5 | blend of the two halves (P&L correlation 0.3) | 0.46 (h0) · 0.46 · 0.32 · 0.91 (4.2) · 0.036 · 0.30 | 0.23 (h0) · 0.23 · 0.55 · 1.17 (4.0) · 0.034 · 0.11 |
| `__common_k5_small` | gated: factor part, less liquid half | size | 0.72 (h5) · 0.69 · 0.70 · 0.19 (2.0) · 0.033 · 0.53 | 0.61 (h0) · 0.61 · 0.87 · 0.39 (3.0) · 0.035 · 0.45 |
| `__common_k5_large` | gated: factor part, more liquid half | size | 0.67 (h0) · 0.67 · 0.55 · 0.33 (3.0) · 0.036 · 0.45 | 0.50 (h0) · 0.50 · 0.71 · 0.55 (3.3) · 0.043 · 0.33 |

Gated rows: the IC column is the all-names IC.

## 3. What I learned

1. **PCA residuals do not escape PM1's trap: they fall further into it.**
   - **Score:** the main score's daily rank correlation with PM1's main is 0.91, and 0.89 with raw 12-1. The catalogue's "doubt it if the correlation with PM1 is above 0.9" is met.
   - **P&L:** the styled P&L correlation is 0.95 with PM1 and with raw momentum. The book is still mostly the momentum factor: its correlation with the `mom` style is 0.89 (PM1 0.92), and its momentum beta is 0.70.
   - It is **worse** than both:
     - styled gross 0.29 against 0.41 (PM1) and 0.36 (raw);
     - residual Sharpe −0.19;
     - plain 0.04.
   - It loses to PM1 in every sub-period (gross Sharpe, styled best half-life):

     | Period | PM2 main | PM1 |
     |---|---|---|
     | 2012-14 | 0.24 | 0.60 |
     | 2015-19 | 0.15 | 0.20 |
     | 2020-21 | 0.59 | 0.70 |

   - The only things it does better: smaller losses in 2016 Q1 (−2.9% against −4.8%) and a gain in Jan-Feb 2021 (+1.6% against −0.9%).
2. **Residual momentum gets worse the more factors are removed.**
   - Styled gross by K:

     | K | 1 | 5 | 15 | 30 |
     |---|---|---|---|---|
     | Gross | 0.40 | 0.30 | 0.29 | 0.25 |
     | IC t | 4.4 | 4.4 | 4.3 | 4.2 |

   - K = 1 is PM1 again (P&L correlation 0.99).
   - What the PCA residual adds beyond raw momentum (`__xraw`) or beyond PM1 (`__xpm1`) has a **negative** return: styled −0.18 and −0.52, plain IC t −2.7 and −2.5.
   - So the part of the past return that the statistical factors take out is the part that continues.
   - The industry demeaning, the unscaled sum and the 6-1 window change nothing (P&L correlation 0.96-1.0 with main).
3. **The momentum lives on the factor side: the catalogue's premise, inverted.**
   - `__common` is the 12-1 T-stat of the return the stock earned through its PCA loadings, out of sample. It has:
     - styled gross 0.56 (h0 0.55);
     - residual Sharpe after momentum and reversal 0.46;
     - momentum beta 0.42;
     - plain gross 0.41, residual 0.63.
   - Its score is nearly orthogonal to the stock-momentum scores: daily rank correlation 0.08 with PM1, 0.14 with raw, −0.20 with PM2 main.
   - Its P&L correlation is 0.57 with PM1 and 0.37 with PM2 main. Its `mom` style correlation is 0.50, against 0.89-0.92.
   - This is factor momentum in the sense of Ehsani & Linnainmaa (2022): stocks whose statistical themes rallied keep earning through those themes. It holds within industry and after the beta, volatility and size hedge.
   - **Plateau over K:** styled gross 0.69 / 0.63 / 0.56 / 0.59 at K = 5 / 10 / 15 / 30. **Over lookback:** 6-1 gives 0.56.
   - **The best form is the unscaled sum** (`__common_k5_sum`): 0.77 at h0, residual 0.71, net 0.56.
   - **The last month alone (`__common_m1`) has no IC** (h0 −0.03). Its h60 0.48 is a smoothed long window, not one-month factor momentum.
   - **It is not stock momentum in disguise:** with raw 12-1 regressed out each day (`__common_xraw`), it keeps a styled gross of 0.40 and a residual of 0.36, with a momentum beta of 0.05.
4. **Out-of-sample stitching is what makes the factor side distinct.**
   - `__fmom` multiplies the loadings at the last refit by the factors' in-window 12-1 return. That is the textbook factor-momentum score.
   - It falls back to raw momentum: P&L correlation 0.90 with PM1, momentum beta 0.81, plain 0.18.
   - **Why:** in sample, the K eigenportfolios are built from the same stocks over the same days. A stock's fitted factor part therefore absorbs much of its own idiosyncratic path, and the score ranks like its own past return.
   - Only the out-of-sample factor part, built from loadings estimated *before* each month, separates theme momentum from the stock's own momentum.
5. **The two halves are complementary in time, but the blend is not better.**
   - The factor side loses when factor leadership turns, as in the 2021 junk rally:
     - Jan-Feb 2021: −4.3% for `__common_k5` against +1.6% for the residual side;
     - 2017 and 2021 are its negative years.
   - The residual side loses in 2016 and 2019.
   - Their styled P&L correlation is 0.30, yet the equal blend of z-scores (`__blend_k5`, 0.46) is worse than the factor side alone: the residual half is the weaker edge, and it brings the momentum beta back to 0.99.
6. **Size.**
   - **PCA residual momentum:** only the more liquid half earns (0.41 against 0.13), against the catalogue's bottom-half prediction, as PM1 found.
   - **Factor side:** both halves earn. The less liquid half is 0.72 (residual 0.70) and the more liquid half 0.67. By liquidity tercile (styled, `__common_k5`) the P&L Sharpe is 0.40 / 0.54 / 0.70.
7. **Data:**
   - No suspect bar drives any result. Clipping daily returns at ±30% leaves the Sharpe unchanged (`__common_k5` 0.69, main 0.29).
   - `__common_k5`'s largest name-days are real news moves: PBYI +295% on 2014-07-23 (short), ITCI, AXSM and DERM biotech jumps.
   - One id to check: `UCO@2004-01-02` with ticker AROC, +66% on 2020-03-19 and −44% on 2020-03-18, unflagged. The March 2020 swings look plausible for AROC, but the id is an ETF ticker carried onto an operating company.

## 4. Robustness (`ex`)

**`__common_k5` (main):**
- **Half-lives:** gross 0.68 / 0.69 / 0.68 / 0.63 / 0.55 / 0.48 / 0.47 at h0 / 2 / 5 / 10 / 20 / 40 / 60. It is a fast-ish signal; net peaks at h5 (0.49).
- **Years (styled, best half-life):** positive in 8 of 10. The negative years are 2017 (−0.67) and 2021 (−0.47).
  - 2012-14 0.76, 2015-19 0.77, 2020-21 0.56;
  - 2012-16 1.00, 2017-21 0.42.
- **Parameters:** K 5-30 and 6-12 months all lie between 0.56 and 0.69. The sum form gives 0.77.
- **Neutralisations:** styled 0.69, plain 0.52. The plain version is short beta: its correlation with the beta style is −0.52, and the styled book hedges that away.
- **Size:** both halves earn (section 3.6).
- **Concentration:**
  - the top 10 names hold 7% of the P&L;
  - the top 1% of name-days hold 15% of the absolute P&L;
  - the clipped Sharpe is unchanged.
- **Sides:** the short side carries more: +1.6%/yr against +0.8%/yr long, measured against the market.

**`__common_xraw`:**
- Positive in 2012-14, 2015-19 and 2020-21 (0.33 / 0.76 / 0.07).
- Weak in 2017-21 (0.02), and it carries the same Jan-Feb 2021 loss (−5.6%).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Cells as in section 2.

| Expression | Styled | Plain | Styled gross 2022 / 2023 (best h) | Momentum beta (styled) |
|---|---|---|---|---|
| `__common_k5` (main pick) | 0.35 (h60) · −0.05 · 0.30 · 0.48 (1.2) · 0.029 · 0.22 | 0.35 (h60) · 0.27 · 0.47 · 1.34 (1.8) · 0.026 · 0.29 | 1.45 / −1.15 | 0.20 |
| (catalogue main) | −0.08 (h0) · −0.08 · −0.76 · 0.41 (1.0) · 0.032 · −0.28 | −0.00 (h0) · −0.00 · −0.60 · 0.69 (1.5) · 0.048 · −0.20 | −0.24 / 0.02 | 0.78 |
| `__common_xraw` | **1.06** (h60) · 0.56 · **1.09** · 0.45 (1.2) · 0.028 · **0.89** | 0.61 (h60) · 0.49 · 0.90 · 1.24 (2.2) · 0.026 · 0.54 | 1.21 / 0.87 | −0.08 |

PM1 on `cf`, for comparison: main 0.23 (h20), residual 0.06; `__xraw` 0.16.

- **The catalogue main fails on `cf`:** gross −0.08, residual Sharpe −0.76. It is below PM1 (0.23) again, so the `ex` ordering holds.
- **`__common_k5` is mixed.**
  - It made money in 2022 (1.45) and lost in 2023 (−1.15).
  - Its h0 is −0.05; only the slow half-lives are positive (h60 0.35, residual 0.30).
  - The short side carried it (+1.8%/yr; long −0.3%/yr).
  - 2023 was a factor-leadership reversal year, like 2017 and 2021 on `ex`, where this expression also lost.
- **`__common_xraw` holds up best.**
  - Styled 1.06 at h60, residual Sharpe after momentum and reversal 1.09, net 0.89.
  - Positive in both years at the best half-life (1.21 / 0.87), with a momentum beta near zero.
  - Its h0 (0.56) is lower than the smoothed version; it was h0-best on `ex`, so the half-life choice flipped.
  - Its P&L correlation with PM1 on `cf` is −0.08.
  - This is the factor-momentum component with stock momentum removed, and it is the one PM2 expression whose `cf` result is better than its `ex` result.

## 6. Recommendation

- **PM2 as written (`r2_pm2_resid_mom_pca`) is not a better momentum.**
  - It is a 0.95-correlated, weaker copy of PM1 and raw momentum, on `ex` (0.29 against 0.41) and on `cf` (−0.08).
  - Removing statistical factors removes the part of the past return that continues.
- **Main (chosen on `ex`): `r2_pm2_resid_mom_pca__common_k5`**, momentum of the out-of-sample PCA factor part.
  - `ex` styled: gross 0.69 (h2) / 0.68 (h0), residual Sharpe 0.62, net 0.49. Plain 0.52 / 0.52, residual 0.78.
  - P&L correlation 0.49 with PM1. The factor-side score is nearly orthogonal to PM1's (daily rank correlation 0.08, measured on the K = 15 version).
  - **`cf` is mixed:** 0.35 at h60, h0 −0.05, with 2022 positive and 2023 negative.
- **Runners-up:**
  - `__common_xraw`: the factor side with raw momentum regressed out.
    - `ex`: 0.40 / 0.40, residual 0.36.
    - `cf`: 1.06 (h60), residual 1.09, net 0.89, both years positive.
    - It is the cleanest new edge in this thesis and the one I would carry forward, but it was not the `ex` pick.
  - The catalogue main, kept as the record of the thesis as written. It failed on `cf`.
  - Not run on `cf`, but worth the user's look: `__common_k5_sum` (`ex` best, 0.77 at h0, residual 0.71).
- **Expressions tried:** 23, all registered.
- **For the user to judge:**
  - **Where this belongs.** The edge here is factor momentum through PCA themes, not residual momentum. It overlaps the old `dx_latent_factor_mom` (style-factor momentum) and catalogue section E (groups and factors). It should be compared with PM4 (the risk model's specific-return momentum, which keeps the style factors' part) when that is built.
  - **The fragile years.** Every factor-side expression loses when factor leadership flips: 2017, Jan-Feb 2021 and 2023. The catalogue's momentum-state conditioners (C1 `bear_state`, C3 `rebound_flag`, C8 `wml_realised_vol`) are the natural next test for it.
  - **The half-life.** The h0-best on `ex` became h60-best on `cf` for both `cf` factor-side runs. Something between h20 and h60 may be the robust choice.
  - **Costs.** Turnover is 0.03-0.035 a day at the best half-lives; net stays above half of gross (`__common_k5` net 0.49, `__common_k5_sum` 0.56). Monthly refits with a slower rebalance are the lever.

## 7. Harness gaps and data problems

- **The config hash covers the whole module.**
  - My three appends (batches 2 and 3) and the `import warnings` header line changed the source hash of every px_momentum alpha after their records were written: PM10, PM1 and my batch-1 alphas.
  - No logic of the earlier alphas changed.
  - Hashing only each alpha's own function source would fix this.
- **No shared PCA engine on `Ctx`.** `research/pca.py` refits per session for the s-score. PM2 needed a monthly out-of-sample residual with the factor part kept, so `_pm2_fits` is written inline. PA-family and links theses could share it, as a cached `Ctx` accessor for the stitched residual and factor part.
- **The momentum factor book is a raw-sum rank** (as PM1 noted), so T-stat momentum scores keep a small spurious residual. Here the differences are large enough not to matter.
- **Half-lives stop at 60.** Several `cf` results peak at h60.
- **Wall time:** about 3.5 hours, of which about 2 hours was waiting for the single evaluation slot (batch 1 waited 50 minutes, batch 2 36 minutes, `cf` 18 minutes). Evaluation itself was about 1 minute per version.

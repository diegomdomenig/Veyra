# PA1 · `etf_resid_s`: s-score against the stock's own sector ETF

*Round-2 implementation, 2026-12-17, on the fixed data (after the overnight audit fixes). Code: `src/veyra/research/alphas/r2/px_stat_arb.py`. All expressions are registered and passed `leak.assert_no_same_day_leak` and `leak.assert_no_future_rows` on `leak.synthetic`, with the ETF arrays seeded (full-day ETF returns, dollar volume and VWAP returns perturbed as post-cutoff data; the ETF 15:30 returns held fixed).*

## 1. Mechanism

Sector and industry ETFs are what market makers and arbitrageurs actually hedge with. The residual of a stock against SPY and its best-fitting sector/industry ETF is the P&L of a hedged liquidity provider, and should revert as the price pressure that created it fades (Avellaneda & Lee 2010, ETF variant). The question the catalogue asks is whether a tradable hedge gives a cleaner residual than the library's PCA factors (`pca_s`).

**Construction (catalogue (a)):**
- `x = ln(1 + ret)`, NaN on `ret_suspect`; `xw` = `x` clipped daily to the universe median ± 5 × 1.4826 × MAD (used only to estimate coefficients).
- ETFs by `security_id` (`snapshot.etf_ids`, `etf_series`, clean bars): SPY plus 24 candidates (9 sector SPDRs, XLRE, XLC, and XBI, IBB, SMH, KRE, KBE, XOP, OIH, XHB, ITB, XRT, IYT, XME, GDX). An ETF qualifies on a rebuild date once it has 252 sessions of bars and a 63-session median dollar volume above $5M.
- Every 21 sessions each stock gets `e*`: the candidate with the highest R² of `xw` on (SPY, ETF) over 126 sessions (all candidates in one masked matrix product per rebuild). Median best R² across the universe is 0.25-0.7 depending on the year. KRE/KBE (banks), XRT, XBI and SMH take the most names.
- Daily: OLS of `xw` on (1, SPY, `e*`) over the last 60 sessions. Then residual `e = x − fit` (in-window), `X = cumsum(e)`, AR(1) on `X` → `m`, `σ_eq`, half-life. `s = (X_last − m) / σ_eq`, demeaned over the valid universe, winsorised at ±3 robust sd; score = `−s`; NaN if the fit is invalid or the half-life exceeds 30.
- Guards (shared definitions): STALE (a missing bar in the last 5 sessions), YOUNG (< 200 valid returns in 252), PIN (price-only pending-deal flag, 33-55 names a day; the dollar-volume test uses the 63-session mean before the day instead of the median).

**Timing (decision 1):** the score of session t uses stock and ETF daily bars through t−1 only. The `__1530` variants add the partial day t: the stock's `r_1530` and the ETF's 15:30 return (`snapshot.etf_series`); those variants choose `e*` among the ETFs that have a 15:30 price (IYT and XME have none). The engine runs about 110 s per pass on the top-2000 panel.

## 2. Expressions tried (`ex`, 2012-2021)

Each cell: gross Sharpe at the best-gross half-life (h) · gross at h0 · residual Sharpe after momentum and reversal, best-gross h / h0 · mean rank IC in % (Newey-West t) · daily turnover at the best-net half-life · net Sharpe at the best-net half-life. **Styled** = industry + beta, volatility, size (the headline; PA1 is not a style thesis). **Plain** = industry only. Names start with `r2_pa1_etf_resid_s` unless shown in full.

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| (main) | catalogue (a): best-fit ETF, 60-session OU, half-life ≤ 30 | the catalogue's form | 1.14 (h5) · 0.98 · 0.86 / 0.59 · 0.19 (1.7) · 0.086 · 0.38 | 0.93 (h5) · 0.84 · 0.69 / 0.53 · 0.24 (2.0) · 0.074 · 0.39 |
| `__hl10` | (b) half-life ≤ 10 | fast reverters only | 1.20 (h5) · 0.95 · 0.93 / 0.53 · 0.17 (1.6) · 0.072 · 0.36 | 0.99 (h10) · 0.78 · 0.80 / 0.44 · 0.22 (1.9) · 0.072 · 0.39 |
| `__sic` | (c) sector SPDR from a fixed SIC map | control: does the best fit matter? | 1.09 (h5) · 0.97 · 0.79 / 0.56 · 0.22 (1.8) · 0.086 · 0.41 | 0.70 (h5) · 0.66 · 0.41 / 0.27 · 0.23 (1.6) · 0.065 · 0.29 |
| `__sum5` | (d) −Σ5 in-window residuals / (sd √5), no OU | the catalogue's simple form | 0.94 (h10) · 0.64 · 0.50 / −0.20 · 0.01 (0.0) · 0.155 · 0.06 | 0.75 (h20) · 0.56 · 0.44 / −0.03 · 0.01 (0.1) · 0.133 · 0.12 |
| `__vw` | (e) VWAP-to-VWAP returns, stocks and ETFs | is it bid-ask bounce? | 1.21 (h5) · 1.02 · 0.95 / 0.66 · 0.19 (1.7) · 0.086 · 0.44 | 0.99 (h10) · 0.86 · 0.80 / 0.56 · 0.23 (1.9) · 0.074 · 0.46 |
| `__1530` | partial day t added to X (15:30 stock and ETF returns) | the freshest dislocation, tradable at the close | 1.08 (h5) · 0.76 · 0.75 / 0.25 · 0.29 (2.4) · 0.091 · 0.41 | 0.88 (h10) · 0.64 · 0.64 / 0.24 · 0.32 (2.4) · 0.077 · 0.39 |
| `__sum5_1530` | 4 full days + partial day, / (sd √5) | fast form with the 15:30 day | 0.95 (h10) · 0.69 · 0.51 / 0.07 · 0.25 (1.9) · 0.133 · 0.17 | 0.77 (h20) · 0.58 · 0.44 / 0.10 · 0.26 (1.8) · 0.123 · 0.20 |
| `__exj` | main, no position for 5 sessions after a JUMP (gated) | [exJ]: don't fade news | 1.18 (h5) · 1.03 · 0.91 / 0.67 · 0.18 (1.7) · 0.088 · 0.39 | 0.97 (h5) · 0.89 · 0.75 / 0.61 · 0.23 (2.0) · 0.076 · 0.41 |
| `__r2hi` | main only where best-fit R² > 0.4 (gated) | catalogue: hedgeable names revert more | 0.92 (h5) · 0.77 · 0.64 / 0.31 · 0.13 (1.6) · 0.061 · 0.18 | 0.92 (h5) · 0.82 · 0.70 / 0.52 · 0.18 (2.1) · 0.060 · 0.29 |
| `__tails` | Avellaneda-Lee bands: in at \|s\| > 1.25, out at \|s\| < 0.5 (gated) | the paper's own trading rule | 1.08 (h5) · 0.88 · 0.79 / 0.44 · 0.18 (1.9) · 0.073 · 0.35 | 0.88 (h5) · 0.71 · 0.63 / 0.35 · 0.21 (2.1) · 0.072 · 0.37 |
| `__oos` | OU s-score (`relations.ou_sscore`) of the out-of-sample residual: each day under the coefficients fitted the day before | the hedged LP's real P&L, no in-sample fit | 0.99 (h2) · 0.86 · 0.58 / 0.36 · 0.13 (1.4) · 0.053 · 0.24 | 0.81 (h60) · 0.66 · 0.69 / 0.27 · 0.14 (1.5) · 0.053 · 0.28 |
| `__oos_sum5` | −Σ5 out-of-sample residuals / (63-session sd √5) | `rev_resid_5d` with an ETF hedge | 0.97 (h10) · 0.73 · 0.54 / 0.01 · 0.04 (0.3) · 0.123 · 0.18 | 0.89 (h60) · 0.65 · 0.67 / 0.15 · 0.06 (0.4) · 0.122 · 0.32 |
| `__tri` | −(linearly weighted 60-session residual sum, newest weight 1) / sd, no OU | diagnosis: the kernel the in-sample s-score implies (section 3, point 2) | 1.13 (h5) · 1.00 · 0.92 / 0.66 · 0.21 (1.9) · 0.096 · 0.43 | 0.92 (h5) · 0.84 · 0.72 / 0.56 · 0.25 (2.0) · 0.096 · 0.39 |
| `__tri_1530` | `__tri` with the window ending at 15:30 of t | same, with the partial day | 1.08 (h5) · 0.78 · 0.81 / 0.31 · 0.29 (2.4) · 0.105 · 0.43 | 0.87 (h5) · 0.65 · 0.63 / 0.27 · 0.32 (2.4) · 0.085 · 0.39 |
| `__w30` | 30-session fit and OU window | plateau check | 0.74 (h20) · 0.60 · 0.38 / −0.11 · 0.12 (1.1) · 0.123 · −0.12 | 0.59 (h20) · 0.51 · 0.28 / 0.00 · 0.13 (1.1) · 0.123 · −0.06 |
| `__w120` | 120-session fit and OU window | plateau check | 1.02 (h2) · 1.02 · 0.78 / 0.72 · 0.19 (1.8) · 0.074 · 0.39 | 0.93 (h2) · 0.92 · 0.74 / 0.69 · 0.22 (1.9) · 0.073 · 0.43 |
| `__broad` | IWM, MDY, QQQ also allowed as `e*` | size/growth hedges for small caps | 1.14 (h5) · 0.99 · 0.86 / 0.61 · 0.19 (1.7) · 0.086 · 0.38 | 0.93 (h5) · 0.84 · 0.69 / 0.54 · 0.22 (1.9) · 0.086 · 0.37 |
| `__disp` | main only on sessions when residual dispersion (PA83, `e^mkt` variant: EWMA 5 over its 252-session median) is above its norm; flat otherwise (gated) | diagnosis: the P&L sits in high-dispersion days (section 3, point 5) | 1.14 (h5) · 0.91 · 0.86 / 0.51 · 0.28 (1.7) · 0.045 · **0.58** | 0.94 (h5) · 0.78 · 0.71 / 0.46 · 0.32 (1.7) · 0.044 · **0.59** |
| `r2_pa1_pca_s_ctrl` | control: the library's `pca_s` engine on bars to t−1, same guards | the catalogue's "doubt it if it adds nothing to `pca_s`" | 1.21 (h5) · 1.04 · 1.02 / 0.78 · 0.04 (0.5) · 0.078 · 0.20 | 1.23 (h5) · 1.00 · 1.12 / 0.82 · 0.05 (0.6) · 0.078 · 0.35 |
| `__xpca` | main minus its daily cross-sectional projection on the PCA control | what the ETF residual adds to `pca_s` | 0.78 (h5) · 0.63 · 0.43 / 0.08 · 0.25 (2.4) · 0.090 · −0.02 | 0.56 (h5) · 0.51 · 0.25 / 0.07 · 0.29 (2.4) · 0.090 · 0.03 |
| `__pcablend` | equal blend of the ranks of the main and the PCA control | the two engines' P&Ls correlate only 0.63 | **1.23** (h5) · **1.07** · 0.99 / 0.74 · 0.13 (1.3) · 0.089 · 0.35 | **1.09** (h5) · 0.96 · 0.91 / 0.72 · 0.16 (1.5) · 0.077 · 0.43 |

21 expressions, including the PCA control, all kept in the registry.

## 3. What I learned

1. **The catalogue's form works, and nearby forms agree.** The main has a gross Sharpe of 1.14 (h5) and 0.98 unsmoothed, and 0.86 / 0.59 after regressing on the momentum and reversal books (reversal beta 0.31, R² 0.33). Its IC is positive in 9 of 10 years. The P&L is spread out: the long and short sides each earn about 1.1% a year against the market, the top 1% of name-days carry 12% of the absolute P&L, and clipping returns at ±30% *raises* the Sharpe (1.19). The largest name-days are real biotech moves (ICPT +281% on 2014-01-09, ITCI, IDIX), none flagged suspect. Most variants of the same reading (`__hl10`, `__vw`, `__exj`, `__tri`) have daily P&L correlations of 0.97-0.99 with the main and gross Sharpes of 1.13-1.21: one signal, not several.
2. **The OU fit is not what carries it; the kernel is.** With an intercept in the 60-session regression the in-window residuals sum to zero, so `X_last ≈ 0` and `s ≈ −m/σ_eq`, with `m` close to the window's mean of `X`. That mean is a weighted sum of the residuals in which a day's weight rises linearly with its recency. `__tri` writes this kernel down directly, without the OU fit, and scores the same (1.13 / 1.00, P&L correlation 0.98). So the signal is a 60-session, linearly weighted residual reversal. The 5-session sum (`__sum5`) is a different and weaker signal: its IC is zero, its h0 Sharpe is 0.64, and it is almost all short-term reversal (residual h0 −0.20).
3. **The window, not the ETF choice, is the main lever.** Window plateau: 30 sessions 0.74 (pure reversal, residual h0 −0.11), 60 sessions 1.14, 120 sessions 1.02 with the best unsmoothed residual (h0 1.02, residual h0 0.72). Hedge choice: the crude SIC map (`__sic`) styled gives 1.09, nearly the main's 1.14. Only its industry-only version falls (0.70 vs 0.93), because the evaluator's style step removes part of what a poor hedge leaves in. Allowing IWM, MDY or QQQ as the hedge (`__broad`) changes nothing (P&L correlation 1.00 with the main): beside SPY they rarely give the best fit. The catalogue expected (c) to be clearly weakest; it is not, styled.
4. **The catalogue's other predictions mostly fail on `ex`:**
   - *Not bounce:* `[VW]` is slightly *better* (1.21 / 1.02), so the catalogue's doubt test is passed. VWAP for ranks 1,001-2,000 is still a daily-bar fallback, so this is a partial check in the lower half.
   - *High R² names are not better:* gating to best-fit R² > 0.4 lowers the gross to 0.92 and the h0 residual to 0.31. Well-hedged names are the large, sector-driven ones, and their residuals are smaller and noisier relative to costs.
   - *Tier:* the IC is highest in the most liquid tercile (0.26% vs 0.14% low, 0.10% mid), as predicted, but the P&L by liquidity tercile is mid > low > high (Sharpe 1.04 / 0.82 / 0.63 at h5). The edge is not concentrated in small names.
   - *Adding the partial day hurts* the P&L although it raises the IC (0.29% vs 0.19%, t 2.4): `__1530` h0 0.76 vs 0.98, `__tri_1530` 0.78 vs 1.00, and the residual after reversal falls to 0.25-0.31. The partial day mostly adds same-day reversal, which the reversal book already holds, and turns the score over faster. The bars-to-t−1 form is the better product here.
   - *The A&L bands* (`__tails`) lose a little (1.08 / 0.88) against the continuous score.
   - *[exJ]* helps a little and consistently (h0 1.03, residual h0 0.67 against 0.59), as the catalogue's note on masked reversals suggests.
5. **When it pays: high residual dispersion.** All expressions lose in 2013-2015 (main by year −1.03 / −0.67 / −0.33, styled at h5) and earn 1.5-2.2 in 2012, 2016 and 2019-2021. Splitting the main's daily P&L by the PA83 dispersion conditioner known at t (terciles over 2012-2021), the unsmoothed Sharpe is 1.73 in the high tercile, 0.34 mid and 0.15 low. Nearly all the money is made after dispersed days. `__disp` trades only when dispersion is above its own 252-session median. It is flat on 51% of sessions, keeps the gross Sharpe (1.14 / 0.91), halves the turnover (0.045) and has the best net Sharpe of the thesis (0.58 / 0.59). It turns 2014-2015 positive (0.37 / 0.85) but loses 2018 (−0.74). Note that the 2013 loss is not a low-dispersion effect.
6. **The ETF engine is not better than `pca_s`, but it is different.** The PCA control at the same timing and guards scores 1.21 / 1.04 with a higher residual (1.02 / 0.78), against the main's 1.14 / 0.98. The catalogue's doubt therefore applies to a stand-alone claim of superiority. However:
   - their daily h0 P&Ls correlate only 0.63;
   - the main with its PCA-explained part removed (`__xpca`) keeps a gross of 0.78 and the higher IC (t 2.4), although it is mostly reversal (residual h0 0.08);
   - an equal blend of the two ranks (`__pcablend`) is the best expression on `ex`: 1.23 / 1.07 styled and 1.09 / 0.96 plain, with 0.99 / 0.74 after momentum and reversal. The gain over the better engine alone is small styled (1.21) but clear in the industry-only version against the ETF engine (0.93). The two residual engines are worth combining rather than choosing between.
7. **Out-of-sample hedge residuals are weaker.** The "true LP P&L" reading (`__oos`, coefficients fixed the day before) gives 0.99 / 0.86 but less after reversal (0.58 / 0.36), and has the lowest turnover (0.053). Its daily P&L correlation with the main is 0.90 at h0. The in-sample kernel's smoother weighting seems to matter more than the purity of the hedge.

## 4. Robustness of the chosen ones

- **Parameters:** the half-life cap (30 vs 10: 1.14 vs 1.20) and the window (60 vs 120: 1.14 vs 1.02) form a plateau; only the 30-session window falls off (0.74). The best half-life is h5 nearly everywhere and the Sharpe is above 0.95 from h2 to h20 (main, styled: 0.98 / 1.11 / 1.14 / 1.08 / 0.96 at h0 / 2 / 5 / 10 / 20).
- **Neutralisations:** plain is about 0.2 lower than styled throughout (main 0.93 vs 1.14). The styled/plain P&L correlation is 0.89, so this is not a style bet.
- **Sub-periods:** IC positive in 9 of 10 years. P&L negative in 2013-2015 in every expression (section 3, point 5).
- **Size:** positive in all three liquidity terciles (section 3, point 4).
- **Concentration:** clipping returns at ±30% raises the Sharpe, the top-1% absolute share is 0.12, and no top name-day is a suspect bar.
- **Decay:** the IC is flat at about 0.002 from lag 1 to lag 6 and halves by lag 9-10, which matches the 5-10 session half-lives.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Same cell format as section 2.

| Expression | Styled | Plain | By year, styled (gross at best-gross h / at h0; IC %) |
|---|---|---|---|
| `__exj` (main) | 0.60 (h60) · 0.18 · 0.73 / 0.10 · −0.21 (−0.9) · 0.066 · 0.20 | 0.32 (h60) · 0.04 · 0.29 / −0.50 · −0.27 (−1.0) · 0.066 · 0.03 | 2022: 0.18 / −0.48; −0.55. 2023: 1.17 / 1.27; +0.12 |
| `__disp` | 0.97 (h60) · −0.08 · 1.16 / −0.22 · −0.38 (−1.0) · 0.044 · 0.64 | 0.55 (h40) · 0.02 · 0.59 / −0.45 · −0.40 (−0.9) · 0.045 · 0.28 | 2022: 0.92 / −0.35; −0.42. 2023: 1.09 / 0.61; −0.25 |
| `__oos` | −0.12 (h60) · −0.61 · −0.11 / −1.01 · −0.34 (−1.5) · 0.056 · −0.64 | −0.20 (h60) · −0.35 · −0.38 / −1.04 · −0.30 (−1.2) · 0.056 · −0.62 | 2022: −0.32 / −1.49; −0.71. 2023: 0.16 / 0.64; +0.03 |

- **The `ex` profile does not repeat on `cf`.** The unsmoothed edge is gone: h0 gross is 0.18 for `__exj`, −0.08 for `__disp` and −0.61 for `__oos`, and the mean IC is negative in all three (t −0.9 to −1.5). The first-day IC was the weak part on `ex` too (t 1.7).
- **What is left is slow and short-side.** The best-gross half-life moves from h5 on `ex` to h60 on `cf`. There `__exj` keeps 0.60 gross (0.73 after momentum and reversal) and `__disp` 0.97 (1.16 after them, net 0.64). Almost all of it is the short leg: for `__exj` the short side earns 1.4% a year and the long side 0.2%, against a balanced split on `ex`. The IC by liquidity tercile is negative in the mid and high terciles.
- **2022 is the bad year** (IC −0.4 to −0.7%), and 2023 is positive at h0 for the two in-sample expressions. With two years and a regime change in the best half-life, I read `cf` as **not confirming** the `ex` result for the daily-horizon reading of PA1. At most, a slow residual-reversal component survives, best expressed with the dispersion gate.
- **The out-of-sample hedge residual (`__oos`) fails outright.**

## 6. Recommendation

- **Main: `r2_pa1_etf_resid_s__exj`.** The catalogue's s-score against SPY and the best-fit sector/industry ETF, on bars to t−1, with no position for 5 sessions after a volume-confirmed jump. Styled neutralisation, held at a 5-session half-life.
  - `ex`: gross 1.18 (h5), 1.03 at h0, 0.91 / 0.67 after momentum and reversal, net 0.39.
  - `cf`: 0.60 at h60, 0.18 at h0, IC slightly negative. Not confirmed at the daily horizon.
- **Runners-up (run on `cf`):**
  - `__disp`, the same score traded only after high-dispersion sessions (PA83).
    - `ex`: the same gross with half the turnover, and the thesis's best net Sharpe (0.58).
    - `cf`: the best of the three (0.97 at h60, 1.16 after momentum and reversal, net 0.64), but negative at h0 and short-side only.
    - If any PA1 form goes to the model, this one, or the main with dispersion as an interaction.
  - `__oos`, the out-of-sample "true hedge P&L" residual: weaker on `ex`, fails on `cf`.
- **Also worth the user's eye (not run on `cf`):**
  - `__w120`: the most momentum/reversal-independent unsmoothed P&L on `ex` (h0 1.02, residual 0.72).
  - `__pcablend`: the best on `ex` (1.23 / 1.07; section 3, point 6). It was built after the `cf` choices, so it has no `cf` run.
  - `__tri`: the same signal as the main without the OU fit, so simpler and with no invalid fits.
- **Expressions tried:** 21, including the PCA control (all registered, none dropped).
- **For the user to judge:**
  - **Is PA1 worth a slot next to `pca_s`?** On `ex` the ETF engine is no better than the PCA engine at the same timing (1.14 vs 1.21) but is different from it (P&L correlation 0.63). Its strongest case is diversification, not superiority.
  - **How much weight to put on a `cf` that loses the h0 edge** while a slow, short-side residual reversal survives. One reading: in 2022, a high-dispersion bear market, the short leg of over-extended stocks kept reverting slowly, while the long leg (buying residual losers) did not bounce.
  - **Levers if kept** (judged on gross, net is about 0.4 on `ex`):
    - the dispersion gate (turnover 0.045);
    - h10-h20 smoothing (the gross barely falls: 1.08 / 0.96);
    - the 120-session window (lower turnover 0.074);
    - VWAP execution (`__vw` was slightly better).

## 7. Harness gaps and data problems

- **ETF arrays are not panel columns.** I loaded them through `Ctx.get` keys (`r2pa1_etf_x`, `_dv`, `_xvw`, `_x1530`) so that the leak test can seed them. A shared `Ctx.etf(field)` accessor would let every ETF thesis be leak-tested the same way.
- **Market-level conditioning has only one form,** gating the whole book on or off (`__disp`). With the rank transform there is no way to scale the book's size by a market-level conditioner (for example, gross exposure proportional to dispersion). That would be the natural expression of PA83 and of the high-tercile result in section 3, point 5.
- **The PCA control is slow:** `statarb._sscores` runs a 252 × 2,000 SVD every session, which took about 20 minutes inside the batch.
- **Panel cache warning:** every run printed "panel cache … built from another tick-trade summary: its session VWAP may be stale". `__vw` may therefore use a stale VWAP for some names; the conclusion (not bounce) does not depend on the second decimal.
- **Waiting for slots** took longer than the evaluations: the first batch waited about 25 minutes behind two other runs.
- PIN uses the 63-session mean dollar volume before the jump instead of the median (`ops` has no rolling median).

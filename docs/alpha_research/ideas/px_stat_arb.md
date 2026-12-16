# Alpha ideas: daily prices and volume, relative value and statistical arbitrage (PX-A)

*Ideation agent PX-A, prefix `PA`. Written 2026-12-16, before any data was seen, as if at the end of 2023. Inputs: the shared instructions, the price-and-volume data card and brief, and the research code for exact fields and for what the old stat-arb alphas did (`src/veyra/research/alphas/statarb.py`, `alphas/rx/stat.py`, `alphas/rx/_stat_build.py`, `pca.py`, `pairs.py`, `panel.py`). No returns were analysed and no results files were read. Old results quoted are from the price-and-volume brief, except four from the company-links brief (`dx_rev_material_mask`, `dx_rev_pending_mask`, `rx_own_press_*`, and the note on masked reversals), which I read to avoid overlap with the co-movement links agent.*

**First pass:** 130 theses. **Second pass:** 98 survive (82 alphas and 16 conditioners); 32 were removed or merged, listed with reasons in the last section.

**Paper references.** *Checked* means I found the paper's record or abstract by web search on 2026-12-16 (I did not read full texts). *Catalogue* means the paper is listed with a link in `docs/research_ideas.md` and I did not re-check it. *From memory* means neither.

## Counts of surviving theses

| Type | Days (1-5 sessions) | Weeks (1-4) | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Reversal (residual and flow) | 9 | 13 | 1 | 1 | 24 |
| Relative value (pairs, baskets, clusters, share classes) | 16 | 12 | 3 | 0 | 31 |
| Lead-lag | 9 | 4 | 0 | 0 | 13 |
| Momentum and drift | 1 | 1 | 4 | 1 | 7 |
| Event-driven | 1 | 1 | 1 | 0 | 3 |
| Risk premium | 0 | 0 | 0 | 2 | 2 |
| Seasonality | 1 | 0 | 1 | 0 | 2 |
| **Alphas** | **37** | **31** | **10** | **4** | **82** |
| Conditioners | 6 | 4 | 6 | 0 | 16 |
| **All** | **43** | **35** | **16** | **4** | **98** |

- **Priorities:** 22 A, 54 B, 22 C.
- **Horizons are short by nature here.** Relative value and lead-lag from daily prices live at days to weeks. The few slow theses are PA42, PA61, PA75 and PA79.
- **Sections:** A, residual reversion (PA1-PA22); B, pairs, baskets and clusters (PA23-PA49); C, share classes and near-identical securities (PA50-PA56); D, lead-lag (PA57-PA74); E, structure, flows and the calendar (PA75-PA82); conditioners (PA83-PA98).

## Shared definitions

Every block below uses these. They are written so that an implementer needs nothing else.

**Timing.**
- `d` is the last completed session when the score is computed. For a score computed at 15:30 on day *t* and traded into the close of *t*, `d = t−1`. All windows end at `d` unless a block says otherwise.
- Two same-day inputs are allowed where a block flags them:
  - **ON-t:** the open of day *t* and so the overnight return `r_on[t]` (previous close to open), known from 09:30 on *t*.
  - **15:30:** the return from the close of `d` to the 15:30 snapshot on *t*. The card says this version is tested separately; blocks name it as a variant.
- **One-day lead-lag signals depend on this timing more than any others.** The old one-day results (`rx_stat_lagbeta_*`, `rx_stat_pcpeer_rev1`) used the same close for signal and trade. On bars to `d` they skip a day. Each fast block therefore gives a plain version (bars to `d`), and an ON-t or 15:30 version.
- Regressions that produce a forecast are always fitted with the same lag structure they are used with ("matched lags"): if the score at 15:30 on *t* predicts the return from close *t* to close *t+1* from bars to *t−1*, the regression uses regressors lagged two sessions behind the predicted return.

**Returns.**
- `x = ln(1 + ret)`; NaN where the bar is missing or `ret_suspect`. Never forward-filled.
- `x_on`, `x_id`, `x_vw`: the same from `r_on`, `r_id`, `r_vwap`.
- `xw`: `x` clipped each day to the cross-sectional median ± 5 × 1.4826 × MAD. Used only to *estimate* betas, correlations, loadings and clusters. Signals accumulate unclipped `x`.
- `dv`: dollar volume. `trades`: number of transactions.

**Sets.**
- `U`: `primary & member` on `d` (one line per company). All cross-sectional operations run over `U` unless stated.
- Tier `L`: universe dollar-volume rank 1-1,000 at the last formation date. Tier `S`: rank 1,001-2,000.
- Share-class blocks (PA50-PA54) also use non-primary lines.

**Benchmarks and residuals.**
- `mkt`: equal-weighted mean of `x` over `U`. `mkt_on`: the same for `x_on`.
- `ind_i`: equal-weighted mean of `x` over the other `U` members of *i*'s `sic2` (needs at least 5 others; otherwise `mkt`).
- `β_i`: 252-session OLS slope of `xw_i` on `mkt` (at least 126 observations), shrunk as 0.7·β + 0.3.
- `e^mkt = x − β·mkt`.
- `e^ind`: residual of the 252-session regression of `x_i` on `mkt` and `ind_i − mkt`.
- `e^pca`: as `rx/_stat_build.pca_resid`. Every 21 sessions (a *rebuild date*), take the top K = 15 principal components of the 252-session correlation matrix of `xw` over `U` names with at least 200 observations; loadings `B` in return units. On each following day, regress that day's cross-section of `x` on `[1, B]`; the residual is `e^pca`. Names without loadings are NaN.
- `σ_e`: 63-session standard deviation of the residual in use (at least 40 observations). `σ_i`: the same for `x_i`.

**Peers and clusters** (rebuilt every 21 sessions from the trailing 252 sessions, frozen in between).
- `P_k(i)`: the *k* names with the highest correlation of `e^pca` with *i* (at least 200 common observations, both in `U`, different `cik`). Weights `w_ij` proportional to the correlation, summing to 1. "Raw-corr peers" are the same on `xw`.
- `C(i)`: *i*'s cluster. Agglomerative average-linkage clustering on distance `sqrt(2(1 − ρ_ij))`, where ρ is the `e^pca` correlation matrix shrunk 20% towards zero. Cut the tree to give about N/12 clusters; split any cluster above 40 names again; names in clusters of fewer than 4 are unassigned (score NaN).
- `cl_i(z)`: the leave-one-out equal-weighted mean of *z* over *i*'s cluster.

**OU s-score** of a daily series *e* (a residual return or a spread change), as in `pca.scores` and `relations.ou_sscore`:
- `X` = cumulative sum of *e* over the last 60 sessions.
- Fit `X[n+1] = a + b·X[n] + ζ`. Valid if `0 < b < 1`.
- Half-life `h = ln 2 / (−ln b)` sessions; `m = a / (1 − b)`; `σ_eq = sqrt(var(ζ) / (1 − b²))`.
- `s = (X_last − m) / σ_eq`, then demeaned across valid names.

**Guards against broken relationships** (applied to every relative-value score unless a block says otherwise).
- `STALE`: a missing bar in the last 5 sessions, or `gap_cal_days > 5` at `d`. Score NaN.
- `YOUNG`: fewer than 200 valid returns in the last 252 sessions. Score NaN (PA43 is the exception).
- `PIN` (looks like a pending deal): within the last 250 sessions the stock had a day with `x ≥ 0.095` and `dv` at least 3 times its 63-session median; its volatility over sessions 3-12 after that day was below 0.35 times its 126-session volatility before it; and its beta to `mkt` over those sessions was below 0.3 in absolute value. The flag stays until 10-session volatility exceeds 0.7 times the pre-jump volatility. Score NaN.
- `JUMP`: a day with `|e^mkt| > 4·σ_e` and `dv` above 2.5 times its 63-session median. Not masked by default. **Every reversal and pairs block should also be run with the variant `[exJ]`: NaN for 5 sessions after a JUMP day.** The old library's strongest reversal results were the ones that masked material events.
- **Pair and basket stop:** a spread with `|z| > 4` is dropped until the next rebuild, as in `pairs.py`.
- Pairs, peers and baskets never join two lines of one `cik` (except in PA50-PA54), and are re-formed every 21 sessions so that a changed business drops out within a month.

**Standard variants** (named in blocks by tag).
- `[VW]`: build the signal from `x_vw` (VWAP to VWAP), which removes bid-ask bounce. In tier `S` the VWAP falls back to the daily bar until tick data is loaded.
- `[ID]`: intraday returns only.
- `[exJ]`: as above.
- `[S/L]`: report by tier. Every block should be reported by tier; the tag marks where the prediction differs by tier.

**Output.** High score = expected to outperform. Unless stated, the final score is winsorised across `U` at ± 3 robust standard deviations; NaN means no position. The evaluation applies the neutralisation.

**Fixed vocabulary** for the "Type · horizon" line: types are *reversal*, *relative value*, *lead-lag*, *momentum*, *event-driven*, *risk premium*, *seasonality*, *conditioner*; horizons are *days* (1-5 sessions), *weeks* (1-4 weeks), *1-3 months*, *3-12 months*.

---

## A. Residual reversion: better residual engines and what part of a residual reverts

The old library has `pca_s` (1.09), `pca_s_id` (1.04), `pca_s_vwap` (0.89), `pca_s_fast` (0.87) and `rev_resid_5d` (0.81). The theses here change the factor model, the clock, or which part of the residual is faded.

#### PA1 · `etf_resid_s` — s-score against the stock's own sector ETF
- **Thesis:** Sector and industry ETFs are what market makers and arbitrageurs really hedge with. The residual against a stock's best-fitting ETF is the profit and loss of an actual hedged liquidity provider, so it should revert more cleanly than a residual against PCA factors nobody can trade.
- **Origin:** adapted from Avellaneda & Lee (2010), the ETF variant (catalogue).
- **Type · horizon:** reversal · weeks
- **Inputs:** `x` for stocks and for ETFs, from the daily bars to `d`.
- **Construction:**
  1. ETF set: SPY, IWM, MDY, QQQ; sector SPDRs XLB, XLE, XLF, XLI, XLK, XLP, XLU, XLV, XLY (XLRE and XLC once they qualify); industry ETFs XBI, IBB, SMH, KRE, KBE, XOP, OIH, XHB, ITB, XRT, IYT, XME, GDX. An ETF qualifies on a rebuild date once it has 252 sessions of bars and a 63-session median `dv` above $5M.
  2. Every 21 sessions, for each stock pick `e*(i)`: the sector or industry ETF with the highest R² in the 126-session regression of `xw_i` on SPY and that ETF. Hold it until the next rebuild.
  3. Daily: 60-session OLS `x_i = a + b1·SPY + b2·e* + ε`. Call the residual `e^etf`.
  4. OU s-score on `e^etf`. Score = `−s`. NaN if the fit is invalid or the half-life exceeds 30 sessions.
- **Variants:** (a) as above; (b) half-life at most 10; (c) SPY plus a sector SPDR assigned from `sic2` by a fixed map, instead of best fit; (d) `−Σ5 e^etf / (σ_e·√5)`, no OU fit; (e) `[VW]`. Expect (a) or (b) strongest and (c) weakest, since the SIC map is crude.
- **Predictions:** positive over 1-10 sessions. Stronger in tier `L`, where ETF hedging is real, and for names with regression R² above 0.4; stronger when volatility is high. Doubt it if it adds nothing to `pca_s` once the two are compared, or if it dies under `[VW]` (then it was bounce).
- **Closest known factor / old idea:** `pca_s`. Different factor set, a tradable hedge, and best-fit ETF assignment.
- **Priority:** A. The most direct untested upgrade of the library's residual engine.

#### PA2 · `multi_etf_ridge_resid` — residual against a ridge basket of ETFs
- **Thesis:** A stock is a mix of sector, industry, size and style exposures. A ridge regression on a broad panel of ETFs gives a steadier replicating portfolio than 15 PCs re-estimated monthly, so less of the residual is estimation churn and more of it is price pressure.
- **Origin:** new (factor set from Avellaneda & Lee).
- **Type · horizon:** reversal · days
- **Inputs:** `x` for stocks and ETFs to `d`.
- **Construction:**
  1. ETF panel: the PA1 set plus IWF, IWD, IWO, IWN, MTUM, USMV, SPLV, VLUE as each qualifies (same rule as PA1).
  2. Every 21 sessions, ridge regression of `xw_i` on the standardised ETF returns over 252 sessions. One penalty for all stocks, set so that the median stock's effective degrees of freedom are 6.
  3. Daily residual `ε` with the frozen coefficients.
  4. Score = `−Σ_{k<5} ε_{d−k} / (σ_ε·√5)`.
- **Variants:** sums over 3, 5, 10 sessions; elastic net keeping 3-5 ETFs; OU s-score on `ε`. Expect the 5-session sum.
- **Predictions:** positive. Lower turnover than `pca_s` at similar IC, because the hedge changes slowly. Stronger in `L`. Doubt it if its correlation with PA1 is above 0.9 and it has no higher IC.
- **Closest known factor / old idea:** `rev_resid_5d`, `pca_s`. A fixed, observable factor set with shrinkage.
- **Priority:** B. A robustness twin of PA1.

#### PA3 · `voltime_resid_s` — residuals measured in trading time
- **Thesis:** A residual move on heavy volume is more likely information; the same move on light volume is more likely pressure from a small imbalance. Measuring residuals in "trading time" (shrinking heavy-volume days, stretching light ones) sharpens the part that reverts.
- **Origin:** Avellaneda & Lee (2010), the volume-adjusted returns section (catalogue; details from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** `x`, `dv` to `d`.
- **Construction:**
  1. `V̄_i,d` = mean `dv` over the 10 sessions ending `d−1`.
  2. Modified return `x̃_i,d = x_i,d · min(V̄_i,d / dv_i,d, 3)`.
  3. Run the `pca_s` pipeline with loadings estimated on `xw` as usual, but the residual regression and the OU fit on `x̃`.
  4. Score = `−s`.
- **Variants:** cap at 2, 3, 5; `V̄` over 10 or 21 sessions; apply to `e^etf` (PA1); 5-session sum instead of OU. Expect cap 3 with 10 sessions.
- **Predictions:** positive, and better than `pca_s` where volume is spiky: tier `S` and around JUMP days. Doubt it if the gain disappears once `rev_volume_5d` is controlled for.
- **Closest known factor / old idea:** `pca_s`, `rev_volume_5d` (0.79). There volume gates the signal; here volume changes the clock inside the residual.
- **Priority:** A. In the source paper and never tried here.

#### PA4 · `pca_adaptive_k_s` — factor count set by the eigenvalue spectrum
- **Thesis:** The number of real common factors changes with the correlation regime. A fixed 15 strips too much in calm markets (it removes reverting local clusters) and too little in crises. Choosing the count from the spectrum keeps the meaning of "residual" constant through time.
- **Origin:** adapted from Avellaneda & Lee (2010), factors explaining a fixed share of variance (from memory), and random-matrix filtering, Laloux et al. (1999) (from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** `x` to `d`.
- **Construction:** as `pca_s`, but at each rebuild K is the number of eigenvalues of the 252-session correlation matrix above the Marchenko-Pastur upper edge `σ²(1 + √(N/T))²`, with `σ² = 1 − λ1/N` (variance outside the first eigenvalue), N the number of names and T = 252. Clip K to [3, 40]. Score = `−s`.
- **Variants:** (a) Marchenko-Pastur edge; (b) K explaining 55% of variance; (c) 45%; (d) fixed K = 5 and K = 30 as controls. Expect (b).
- **Predictions:** positive. The gain over `pca_s` should sit in high-correlation periods (2020, 2022) and in the calmest years. Doubt it if the K series barely moves, or if there is no gain in either sub-period.
- **Closest known factor / old idea:** `pca_s` (fixed K = 15).
- **Priority:** B. Cheap; tells us how much the fixed K costs.

#### PA5 · `two_level_resid` — local factor continues, specific part reverts
- **Thesis:** Between broad factors and pure stock noise sit local factors: small groups of stocks traded as a theme. Theme moves come from slower flows and persist for days; the stock-specific remainder reverts. Plain residual reversal fades both. Splitting them should raise the hit rate.
- **Origin:** new. The micro-cluster, daily form of Da, Liu & Schaumburg (2014) and Hameed & Mian (2015) (catalogue).
- **Type · horizon:** reversal · days
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `local_i,d = cl_i(e^pca)_d`.
  2. `γ_i` = 126-session OLS slope of `e^pca_i` on `local_i`, clipped to [0, 2].
  3. `spec = e^pca − γ·local`.
  4. Score = `−Σ5 spec / (σ_spec·√5) + λ·Σ5 (γ·local) / (σ_loc·√5)`, λ = 0.5.
- **Variants:** λ = 0, 0.5, 1; sums over 3, 5, 10 sessions; local factor = first principal component of the cluster's residuals. Expect λ = 0.5 over 5 sessions.
- **Predictions:** each leg has positive IC alone. The local leg is stronger for clusters that cross `sic2` lines, because industry neutralisation doesn't remove it. Doubt it if the local leg's IC is negative: then themes revert, the sign flips, and the idea reduces to PA25.
- **Closest known factor / old idea:** `rev_ind_hedged_21d` (0.70) and `dx_factor_daily_continuation` (2.04). The same logic, at the level of statistical micro-clusters the risk model doesn't see.
- **Priority:** A. Joins the library's two strongest short-horizon findings at a level not yet tested.

#### PA6 · `xs_style_specific_rev` — reversal of the specific return from a daily cross-sectional regression
- **Thesis:** A daily cross-sectional regression on industries and price-derived styles removes, each day, exactly the factor returns that tend to continue. The cumulative specific return is the cleanest proxy for stock-specific price pressure.
- **Origin:** adapted from Blitz, Huij, Lansdorp & Verbeek (2013) (catalogue).
- **Type · horizon:** reversal · days
- **Inputs:** `x`, `dv` to `d`; styles use data to `d−1` for the regression on day `d`.
- **Construction:**
  1. Each day regress `x` over `U` on `sic2` dummies and z-scored styles: `β`, log 63-session mean `dv`, 63-session volatility, 12-1 momentum, 21-session return. Weighted least squares, weights `√(63-session mean dv)`.
  2. Specific return `u`.
  3. Score = `−Σ_{k<5} u_{d−k} / (σ_u·√5)`.
- **Variants:** 5, 10, 21 sessions; without the 21-session-return style; equal weights. Expect 5 sessions.
- **Predictions:** positive; stronger in `S` and in volatile periods. Doubt it if it doesn't beat `rev_resid_5d` on IC.
- **Closest known factor / old idea:** `rev_resid_5d` (0.81), which uses time-series betas fixed at formation. Here: cross-sectional, daily, with momentum and reversal styles removed.
- **Priority:** B.

#### PA7 · `resid_on_id_split` — fade the intraday residual, follow the overnight residual
- **Thesis:** Intraday residual moves are mostly liquidity and revert. Overnight residual moves are mostly news and don't (the old `rev_on_5d` was negative). Scoring the two legs with opposite signs uses both facts.
- **Origin:** adapted from Barardehi, Bogousslavsky & Muravyev (catalogue A1) and Lou, Polk & Skouras (2019) (catalogue).
- **Type · horizon:** reversal · days
- **Inputs:** `x_on`, `x_id` to `d`; ON-t in one variant.
- **Construction:**
  1. Each day project the cross-section of `x_on` on `[1, B]` (the `e^pca` loadings) and keep the residual `e_on`. The same for `x_id` gives `e_id`.
  2. Score = `−Σ5 e_id / (σ_id·√5) + λ·Σ5 e_on / (σ_on·√5)`, λ = 0.5.
- **Variants:** λ = 0, 0.5, 1; 5, 10, 21 sessions; the overnight leg including `e_on[t]` (ON-t). Expect λ = 0.5, 5 sessions, with ON-t.
- **Predictions:** both legs positive. The overnight continuation leg is stronger in `S` (slow diffusion) than in `L`. Doubt it if the overnight leg's IC is zero or negative in both tiers.
- **Closest known factor / old idea:** `pca_s_id` (1.04), `rev_id_5d` (0.87), `rev_on_5d` (−0.16). Adds the signed overnight leg and residualises each leg.
- **Priority:** A.

#### PA8 · `resid_local_level` — fade only the transient part of the residual
- **Thesis:** A stock's fair value against its factors isn't constant: news shifts it for good. Modelling the cumulative residual as a random walk plus an AR(1) and fading only the AR(1) part avoids fighting real repricing, which is where OU s-scores lose.
- **Origin:** adapted from Clegg & Krauss (2018), partial cointegration (catalogue), applied to single-name factor residuals instead of pairs.
- **Type · horizon:** reversal · weeks
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `X` = cumulative `e^pca` over 252 sessions.
  2. State space: `X_t = M_t + R_t`, `M_t = ρ·M_{t−1} + ε_M`, `R_t = R_{t−1} + ε_R`.
  3. Fit `(ρ, σ_M, σ_R)` by maximum likelihood every 21 sessions on the trailing 252; run the Kalman filter daily for `M̂_d`.
  4. Share of mean reversion: `R²_MR = [2σ_M²/(1+ρ)] / [2σ_M²/(1+ρ) + σ_R²]`.
  5. Score = `−M̂_d / sd(M̂) · R²_MR`, for `ρ` in (0, 0.97); else NaN.
- **Variants:** hard floor on `R²_MR` at 0.3, 0.5, 0.7 instead of the weight; `ρ` shrunk to the cluster median. Expect the weighted version.
- **Predictions:** positive. The gain over `pca_s` is largest after JUMP days. Doubt it if `M̂` is just a fast average of the residual (IC equal to `rev_resid_5d`).
- **Closest known factor / old idea:** `pca_s`; old P7 proposed partial cointegration for baskets and it was not tested.
- **Priority:** B.

#### PA9 · `resid_worked_order` — fade smooth residual drifts, not jumps
- **Thesis:** A large institutional order worked over several days leaves a smooth, one-way residual drift on steady volume; when the order ends, the pressure decays. A one-day residual jump is more likely news. So fade smooth multi-day drifts and leave jumpy ones.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `x`, `dv` to `d`.
- **Construction:** over the last n = 10 sessions:
  1. `D = Σ e^pca`.
  2. `smooth = |D| / Σ|e^pca|` (in [0, 1]).
  3. `conc = max|e^pca| / Σ|e^pca|`.
  4. Score = `−D / (σ_e·√n) · rank_U(smooth·(1 − conc))`, rank scaled to [0, 1].
- **Variants:** n = 5, 10, 15; require mean `dv` over the window at least 1.2 times its 63-session mean (a participation footprint); `smooth` alone. Expect n = 10 with the volume condition.
- **Predictions:** positive. Strongest in the middle of the liquidity range (ranks about 500-1,500), where institutional orders are large relative to volume. Doubt it if smooth drifts continue; that would be "frog in the pan" at a short horizon, and the sign should then be flipped and reported.
- **Closest known factor / old idea:** `frog` (0.60; same path measure, months, momentum sign), `dx_ac_gated_rev`. Here: short horizon, residual, opposite sign.
- **Priority:** B.

#### PA10 · `resid_down_asym` — negative residuals revert more, most after market falls
- **Thesis:** Selling is more urgent than buying (redemptions, stops, margin) and liquidity supply shrinks when the market falls. So negative residuals overshoot and revert more than positive ones, most of all after market declines.
- **Origin:** adapted from Hameed, Kang & Viswanathan (2010) (checked) and Cheng, Hameed, Subrahmanyam & Titman (2017) (from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `s` = the `pca_s` s-score.
  2. `down = 1` if the 5-session `mkt` return is below −1 standard deviation (252-session standard deviation of 5-session `mkt` returns).
  3. Score = `−s · (1 + 1[s < 0]) · (1 + down)`.
- **Variants:** the four on/off cells of the two multipliers; long leg only, `−min(s, 0)`; market state over 21 sessions. Expect both multipliers on.
- **Predictions:** the IC of the negative-`s` half exceeds that of the positive-`s` half; the gap widens after market falls and in `S`. Doubt it if the positive-`s` (short) side carries as much or more.
- **Closest known factor / old idea:** `pca_s`; regime-scaled reversal (Nagel 2012). Adds asymmetry at stock and market level.
- **Priority:** B.

#### PA11 · `excess_comove_rev` — the part of a move that came from abnormal co-movement
- **Thesis:** When basket trading is heavy, stocks move with the basket more than their fundamentals justify. The part of a recent return that comes from an abnormally high realised beta to the basket is flow, and it reverts.
- **Origin:** adapted from Greenwood (2008) (checked) and Ben-David, Franzoni & Moussawi (2018) (from memory); old A17 proposed it and it was not tested.
- **Type · horizon:** reversal · days
- **Inputs:** `x` for stocks and ETFs to `d`.
- **Construction:**
  1. Basket `b(i) = e*(i)` from PA1.
  2. `β_long` = 252-session beta of `x_i` on `x_b`; `β_short` = 10-session beta.
  3. `XC = (β_short − β_long) · Σ5 x_b`.
  4. Score = `−XC / (σ_e·√5)`.
- **Variants:** short window 10 or 21; basket = SPY, sector ETF, or `cl_i(x)`; only when the ETF's volume is abnormally high (see PA77). Expect the sector ETF with 10 sessions.
- **Predictions:** positive and small. Stronger in `L`. Doubt it if the sign differs between the 10- and 21-session windows (then it is beta-estimation noise).
- **Closest known factor / old idea:** none tested; `dx_auction_horizon_rev` (0.81) is the nearest flow idea.
- **Priority:** B.

#### PA12 · `big_day_resid_rev` — residuals made on large market days revert faster
- **Thesis:** On large market days, index and futures trading pushes stocks roughly by index weight, not by beta, and liquidity is thinnest. Residuals made on those days are mostly dislocation and revert faster than residuals made on quiet days.
- **Origin:** new (related: Nagel 2012).
- **Type · horizon:** reversal · days
- **Inputs:** `x` to `d`.
- **Construction:**
  1. Day weight `w_d = min(|mkt_d| / σ_mkt, 3)`, with `σ_mkt` the 63-session standard deviation of `mkt`.
  2. Score = `−Σ_{k<5} w_{d−k}·e^mkt_{d−k} / (σ_e·sqrt(Σ w²))`.
- **Variants:** threshold form (only days with `|mkt| > 1.5·σ_mkt`); `e^pca` instead of `e^mkt`; split by `sign(e·mkt)` (overshoot against undershoot; both should revert, overshoot more); 3 or 5 sessions. Expect the threshold form on `e^mkt`.
- **Predictions:** positive, with a higher IC per unit of signal than the unweighted 5-session residual reversal; concentrated in volatile years (2015, 2018, 2020, 2022). Doubt it if the weights add nothing in pooled IC.
- **Closest known factor / old idea:** `rev_resid_5d`; `dx_aday_beta_gate` (macro days).
- **Priority:** B.

#### PA13 · `ipca_price_resid` — residual from loadings tied to characteristics
- **Thesis:** Loadings tied to slow-moving characteristics are steadier than rolling-window PCA loadings, so the residual carries less loading error and its reversion lasts longer.
- **Origin:** adapted from Kelly, Pruitt & Su (2019), IPCA (catalogue), restricted to price-derived characteristics.
- **Type · horizon:** reversal · weeks
- **Inputs:** `x`, `dv`, `x_on` to `d`; characteristics lagged one session.
- **Construction:**
  1. Characteristics `Z` (cross-sectional ranks in [−0.5, 0.5]): `β`, 63-session volatility, log 63-session `dv`, 12-1 momentum, 21-session return, 252-session maximum drawdown, `dv` trend (21-session over 252-session mean), idiosyncratic volatility of `e^mkt`, share of variance earned overnight, and the `sic2` mean of each.
  2. Managed-portfolio returns `Z'x / N` each day.
  3. Every 63 sessions: PCA of 504 sessions of managed-portfolio returns; keep K = 6; `Γ` maps characteristics to loadings.
  4. Daily: regress the cross-section of `x` on `ZΓ`; residual `e^ipca`.
  5. Score = `−Σ5 e^ipca / (σ·√5)`.
- **Variants:** K = 4, 6, 8; OU s-score instead of the sum. Expect K = 6 with the sum.
- **Predictions:** positive; lower turnover than `pca_s` at similar IC. Doubt it if its correlation with `pca_s` exceeds 0.9 with no IC gain.
- **Closest known factor / old idea:** `pca_s`; old A13(c), not tested.
- **Priority:** B.

#### PA14 · `rpca_sparse_dense` — separate sparse shocks from dense noise
- **Thesis:** Returns are a few factors, plus sparse large stock-specific shocks (news), plus dense small noise (liquidity). Robust PCA pulls the sparse shocks out. They carry information and should not be faded; the dense remainder is what reverts.
- **Origin:** new. Uses principal component pursuit, Candès, Li, Ma & Wright (2011) (from memory).
- **Type · horizon:** reversal · days
- **Inputs:** `x` to `d`.
- **Construction:**
  1. Every 21 sessions, on the standardised `xw` matrix (252 sessions × names with full data), solve stable principal component pursuit: minimise `‖L‖_* + λ‖S‖_1` with `M = L + S + N`, `λ = 1/√max(T, N)`.
  2. Between rebuilds: project each day's `x` on the row space of `L`; remainder `r`. Sparse part `sp = soft-threshold(r, 2.5·σ_dense,i)`; dense part `n = r − sp`.
  3. Score = `−Σ5 n / (σ_n·√5) + 0.5·Σ5 sp / σ_r`.
- **Variants:** sparse-leg weight 0, 0.5, 1; threshold 2, 2.5, 3; 3 or 5 sessions. Expect 0.5 at 2.5.
- **Predictions:** the dense leg has positive IC, higher per unit of turnover than `rev_resid_5d`. The sparse leg is positive (drift). Doubt the split if the sparse leg is negative in both tiers; then extreme moves revert too (see PA16).
- **Closest known factor / old idea:** `dx_jev_mat_reversal` (0.84 best) makes the same split with news. This is the price-only split.
- **Priority:** B.

#### PA15 · `ou_expected_drift` — rank by expected reversion, not by distance
- **Thesis:** The s-score says how far a residual is from equilibrium but ignores how fast that stock reverts. The expected five-day move from the fitted process, per unit of residual risk, ranks stocks by what is actually expected to be earned.
- **Origin:** new. Uses the fitted speed from Avellaneda & Lee; related to Yeo & Papanicolaou (2017) on the risk of mis-estimated reversion speed (checked).
- **Type · horizon:** reversal · weeks
- **Inputs:** `x` to `d`.
- **Construction:**
  1. From the 60-session OU fit on `e^pca`: `b_i`, `m_i`, `X_last`.
  2. Shrink: `b̃ = 0.5·b + 0.5·median of b over C(i)`.
  3. Expected h-session change: `(m − X_last)·(1 − b̃^h)`, h = 5.
  4. Score = that divided by `σ_e·√h`. NaN if `b̃` is outside (0, 1).
- **Variants:** h = 3, 5, 10; no shrinkage; shrink to the `sic2` median; multiply by the AR(1) fit's R². Expect h = 5 with shrinkage.
- **Predictions:** positive, with a better 5-session rank IC than `pca_s` and `pca_s_fast`. Doubt it if the speed estimates are too noisy to help: the unshrunk version beats the shrunk one, or there is no gain.
- **Closest known factor / old idea:** `pca_s_fast` (0.87), a hard gate at a 10-session half-life. This is the continuous, shrunk version in return units.
- **Priority:** A.

#### PA16 · `resid_s_shape` — moderate deviations revert, extreme ones don't
- **Thesis:** Small and moderate residual deviations are noise and revert. Extreme deviations are more often real news, and under-reaction makes them continue. The response to the s-score is S-shaped, and a linear score loses in the tails.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `s` = the `pca_s` s-score.
  2. `g(s) = −s` for `|s| ≤ 2`; linear from `−2·sign(s)` at `|s| = 2` to `+sign(s)` at `|s| = 3.5`; `+sign(s)` beyond.
  3. Score = `g(s)`.
- **Variants:** turning points (1.5, 3), (2, 3.5), (2.5, 4); tails set to zero instead of flipped; "extreme" defined as a single day with `|e^pca| > 4·σ_e` in the last 5 sessions. Expect tails-to-zero to be the safe version and flipped tails the best if the thesis is right.
- **Predictions:** the IC of `−s` is positive for `|s| < 2` and zero or negative for `|s| > 3`. Doubt it if the tail bucket reverts as strongly as the middle.
- **Closest known factor / old idea:** the stop at `|z| > 4` in `pairs.py`; `dx_jev_mat_reversal`. No old alpha tested the shape.
- **Priority:** B. Also tells the later machine-learning stage which non-linearity to expect.

#### PA17 · `resid_multiscale` — fade the fast component around a moving slow one
- **Thesis:** A residual price path mixes a slow drift (information absorbed over weeks) and a fast oscillation (liquidity). Fade the fast part measured around the slow part, not around a fixed mean.
- **Origin:** adapted from Guijarro-Ordonez, Pelger & Zanotti (2021), their Fourier benchmark (catalogue).
- **Type · horizon:** reversal · weeks
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `X` = cumulative `e^pca` (running, no window).
  2. `dev = EMA(X, half-life 2) − EMA(X, half-life 20)`.
  3. Score = `−dev / sd_63(dev)`.
- **Variants:** half-life pairs (1, 10), (2, 20), (3, 40); add a trend leg `+0.25·[EMA20_d − EMA20_{d−10}] / (σ_e·√10)`; low-pass by FFT on a 30-session window (trend = the 3 lowest frequencies). Expect (2, 20) without the trend leg.
- **Predictions:** positive, with lower turnover than `rev_resid_5d`. Doubt it if the trend leg is negative and the fast leg adds nothing to `rev_resid_5d`.
- **Closest known factor / old idea:** `rev_resid_5d`, `dx_ma_distance` (0.37, on raw prices, months).
- **Priority:** B.

#### PA18 · `price_factor_model` — a factor model of prices, not returns
- **Thesis:** The log prices of related stocks share a few common trends. Modelling prices keeps the long-memory information that differencing throws away, so a price's deviation from its factor-implied level reverts.
- **Origin:** Focardi, Fabozzi & Mitov (2016) (checked). Window lengths below are my choice, not the paper's.
- **Type · horizon:** reversal · weeks
- **Inputs:** `logp` to `d`.
- **Construction:**
  1. Every 5 sessions: `logp` over the trailing 252 sessions for `U` names with full data; demean and standardise each series.
  2. PCA on the price levels; keep K = 15 price factors `F` and loadings.
  3. Fitted level today `p̂_i,d` = loadings × `F_d`, mapped back to log-price units.
  4. Score = `(p̂_i,d − logp_i,d) / (σ_i·√5)`.
- **Variants:** K = 5 or 15; add a VAR(1) on `F` and use the 5-session-ahead forecast in place of today's fitted level; window 126 or 252. Expect the simple level gap with K = 15.
- **Predictions:** positive; correlated with `rev_21d` and `rx_stat_coint`. Doubt it if nothing remains after controlling for `rev_21d`.
- **Closest known factor / old idea:** `rx_stat_coint` (1.28), `rev_21d` (0.94).
- **Priority:** B.

#### PA19 · `resid_path_learned` — learn the mapping from residual path to reversal
- **Thesis:** The shape of the last month of residual returns holds more than an OU fit extracts: asymmetric trends, reversal after spikes, stalls. A flexible model trained strictly on the past can map shape to expected reversal.
- **Origin:** adapted from Guijarro-Ordonez, Pelger & Zanotti (2021) (catalogue).
- **Type · horizon:** reversal · days
- **Inputs:** `x` to `d`.
- **Construction:**
  1. Features per stock-day: the last 30 values of `e^pca / σ_e`, and their cumulative sums over 1, 2, 3, 5, 10, 20, 30 sessions.
  2. Target: the sum of `e^pca / σ_e` over the 5 sessions after the trade (close *t* to close *t+5*).
  3. Model: gradient-boosted trees (depth 3, 300 trees, learning rate 0.05). Expanding training window from 2006; refit each January on data to the previous 30 November.
  4. Score = the prediction.
- **Variants:** ridge on the raw path; nearest-neighbour analogues (the 50 most similar past paths within the stock's cluster); 1-session target. Expect trees with the 5-session target.
- **Predictions:** IC modestly above `pca_s`, with the gain in the tails (a learned S-shape, PA16). Doubt it if the out-of-sample IC is no better than `−Σ5 e`.
- **Closest known factor / old idea:** `pca_s`; old A19, not tested.
- **Priority:** C. Belongs with the later machine-learning stage; listed so the path features get built.

#### PA20 · `midspectrum_pc_flow` — continuation of mid-spectrum eigenportfolios
- **Thesis:** Eigenportfolios just below the main factors (ranks about 16-60) are transient baskets: themes, crowded books, rotations. Their flows take days to complete, so their returns continue for a few days, unlike single-stock residuals. The risk model does not neutralise them.
- **Origin:** new. Extends old X2 (`dx_factor_daily_continuation`) to statistical factors below the usual cut.
- **Type · horizon:** momentum · days
- **Inputs:** `x` to `d`; 15:30 variant.
- **Construction:**
  1. At each rebuild, loadings for PCs 1-60 from the 252-session PCA of `xw`.
  2. Daily factor returns `f_k,d` from the cross-sectional regression of `x` on `[1, B_1..60]`.
  3. Score_i = `Σ_{k=16..60} B_ik · (Σ_{j<n} f_k,d−j) / (sd_63(f_k)·√n)`, n = 2.
- **Variants:** n = 1, 2, 5; ranks 16-30 against 31-60; only factors whose n-session move exceeds 1.5 standard deviations; minus the stock's own specific return over the window; 15:30 version (factor returns from close `d` to 15:30). Expect n = 2 on ranks 16-30.
- **Predictions:** positive at 1-3 sessions, fading to zero or negative by 10. Stronger for ranks 16-30 than 31-60. Doubt it if the mid factors' own daily autocorrelation is zero or negative (one number per factor, checked first), or if nothing is left after the one-day skip.
- **Closest known factor / old idea:** `dx_factor_daily_continuation` (2.04), `dx_latent_factor_mom` (0.53, monthly).
- **Priority:** A. The old continuation idea was the strongest in the library; this takes it to factors the risk model misses.

#### PA21 · `emerging_theme_mom` — momentum in newly formed co-movement
- **Thesis:** A new theme shows first as a new direction of co-movement that last year's factor structure doesn't contain. Capital rotates into a theme over weeks to months, so stocks loading on an emerging factor with a positive recent return keep outperforming.
- **Origin:** new.
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `x` to `d`.
- **Construction:** every 21 sessions:
  1. PCA of the last 63 sessions of `e^pca` (residual correlation matrix). Keep up to 5 components whose eigenvalue exceeds the Marchenko-Pastur edge for (N, 63).
  2. Novelty filter: drop a component whose loading vector has a correlation above 0.5 in absolute value with any of the top 30 loadings of the 252-session PCA of `xw`.
  3. For each kept component *k*: factor return series over the 63 sessions; fix the sign so its cumulative return is positive; `τ_k` = cumulative return / (daily sd·√63).
  4. Score_i = `Σ_k v_ik·τ_k`, held until the next rebuild.
- **Variants:** short window 42, 63, 126; top 3 or 5 components; without the novelty filter; weight by the growth in `dv` of the names with the largest loadings. Expect 63 sessions with the novelty filter.
- **Predictions:** positive over 1-3 months; stronger when the theme's rise came with rising dollar volume. Doubt it if it adds nothing to `mom_resid`.
- **Closest known factor / old idea:** `mom_resid` (0.47), `dx_latent_factor_mom` (0.53). This detects a *new* direction of co-movement and bets on it.
- **Priority:** B.

#### PA22 · `principal_portfolios` — trade the cross-predictability matrix
- **Thesis:** Each group's recent return carries some information about every other group's next return: own reversal, lead-lag, substitution. Estimating the whole cross-predictability matrix and trading its leading components finds lead-lag structure that pair-by-pair screens miss.
- **Origin:** adapted from Kelly, Malamud & Pedersen (2023) (checked).
- **Type · horizon:** lead-lag · days
- **Inputs:** `x` to `d`.
- **Construction:**
  1. Reduce dimension: G cluster portfolios, the equal-weighted `e^mkt` of each `C` (about 150 clusters). To keep labels stable inside the estimation window, clusters are those of the current rebuild, with their return histories recomputed over the window.
  2. Signal vector `S_τ`: clusters' 1-session returns, z-scored across clusters. Target `R_τ+2`: clusters' return two sessions later (matched lags).
  3. Prediction matrix `Π` = mean over the trailing 504 sessions of `R_τ+2 S_τ'`.
  4. Antisymmetric part `Π_a = (Π − Π')/2`. Take its top 5 singular pairs. Cluster positions = `Σ_j σ_j·u_j·(v_j'S_d)` from that decomposition (the paper's principal alpha portfolios).
  5. Stock score = its cluster's position.
- **Variants:** signal 1 or 5 sessions; symmetric part only, antisymmetric only, both; G = 80 or 150; `sic2` industries instead of clusters (a control: industry neutralisation removes it). Expect the antisymmetric part with the 1-session signal.
- **Predictions:** the antisymmetric (pure lead-lag) component is positive out of sample; the symmetric part is dominated by own-cluster continuation or reversal. Doubt it if the leading components are unstable: out-of-sample returns indistinguishable from zero for all of them.
- **Closest known factor / old idea:** `rx_stat_ll_sic` (1.02). That is top-5 leaders per stock; this is the full matrix, low rank.
- **Priority:** B. Ambitious; the cluster reduction makes it feasible.

---

## B. Pairs, baskets and clusters

The old library has `rx_stat_coint` (Engle-Granger pairs within `sic2`, 1.28), `rx_stat_pcpeer_rev1` (one-day spread against residual-correlation peers, 1.27) and `rx_stat_pcpeer_ou` (0.94). The theses here change how partners are chosen, what the spread is, which divergences are faded, and which leg is expected to move.

#### PA23 · `distance_pairs` — the distance method
- **Thesis:** Two stocks whose normalised prices tracked each other for a year are close substitutes. A gap between them is more likely pressure on one leg than a change in relative value, and it closes over weeks.
- **Origin:** Gatev, Goetzmann & Rouwenhorst (2006); Do & Faff (2010) (both catalogue). Old A11 proposed it and it was not tested.
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `logp` to `d`.
- **Construction:** every 21 sessions, at formation date *f*:
  1. For `U` names with a full 252 sessions: `P_i,τ = logp_i,τ − logp_i,f−251`.
  2. For each stock keep the K = 5 partners in the same `sic2` (different `cik`) with the lowest `Σ(P_i − P_j)²`.
  3. `σ_ij` = standard deviation of `P_i − P_j` over the formation window.
  4. On each day until the next formation: `D_ij,d = P_i,d − P_j,d` (the same normalisation, extended); `z_ij = D_ij,d / σ_ij`.
  5. Score_i = `−mean_j clip(z_ij, −4, 4)`; a pair with `|z| > 4` is dropped for the rest of the period.
- **Variants:** K = 1, 5, 20; partners from all of `U` instead of the same `sic2`; threshold form (only `|z| > 2` contributes); formation 126 or 252 sessions. Expect K = 5, same `sic2`, no threshold.
- **Predictions:** positive at 2-6 weeks; stronger in volatile periods and in `S`. Doubt it if it is all `rev_21d`, or if it is negative across 2012-2019 as the published decline suggests.
- **Closest known factor / old idea:** `rx_stat_coint`. Distance selection instead of a cointegration test, and no hedge ratio.
- **Priority:** B. The textbook benchmark; needed to judge every other pairs idea.

#### PA24 · `corr_peer_retdiff` — return gap against the most correlated peers, 1-4 weeks
- **Thesis:** A stock that lagged its most correlated peers over the past weeks catches up, and one that ran ahead gives back. The two legs differ: the own-return leg is reversal, the peer leg is slow diffusion of information.
- **Origin:** Chen, Chen, Chen & Li (2019) (catalogue A10).
- **Type · horizon:** relative value · weeks
- **Inputs:** `x` to `d`.
- **Construction:**
  1. Peers: the top 50 raw-corr peers.
  2. `peer_n` = sum over n sessions of the correlation-weighted mean `x` of the peers; `own_n = Σ_n x_i`.
  3. `β_ip` = 252-session beta of `x_i` on the peer mean.
  4. Score = `(β_ip·peer_n − own_n) / (σ_i·√n)`, n = 21.
- **Variants:** n = 5, 10, 21; K = 10 or 50; the two legs separately (the peer leg residualised across stocks on the own return); peers from `e^pca` correlation. Expect n = 21 with K = 50; at n = 5 the own leg dominates.
- **Predictions:** positive; stronger in `S`. The peer leg survives industry neutralisation only if peers cross `sic2`, so report the share of cross-industry peers. Doubt it if nothing remains beyond `rev_21d` and industry momentum.
- **Closest known factor / old idea:** `rx_stat_pcpeer_rev1` (1 day, 1.27) and `rx_stat_peer_mom` (12-1 peers, 0.79). This is the 1-4 week horizon neither covered.
- **Priority:** B.

#### PA25 · `cluster_rel_rev` — reversion to the statistical cluster
- **Thesis:** Clusters built from residual correlations group true substitutes across SIC lines. A stock's move away from its cluster mean over a few days is mostly liquidity and reverts. A half-life gate removes the names whose gap isn't closing.
- **Origin:** adapted from Cartea, Cucuringu & Jin (2023) (checked) and Avellaneda & Lee (2010). Old A15 proposed it and it was not tested.
- **Type · horizon:** relative value · weeks
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `gap_d = e^mkt_i,d − cl_i(e^mkt)_d`.
  2. OU s-score on `gap` over 60 sessions.
  3. Score = `−s`, valid for half-life at most 15 sessions.
- **Variants:** (a) OU as above; (b) `−Σ5 gap / (σ_gap·√5)`; (c) clusters from signed spectral clustering (SPONGE, about N/12 clusters) instead of agglomerative; (d) version (b) plus `0.5·Σ5 cl_i(e^mkt) / σ` (a cluster-momentum hedge, as PA5); (e) version (b) weighted by the rank of the cluster's absolute 21-session move (laggards catching up inside a moving theme). Expect (b) with (d).
- **Predictions:** positive; stronger for tight clusters and for clusters that cross `sic2`. Doubt it if it equals reversal demeaned within `sic2`.
- **Closest known factor / old idea:** `rx_stat_pcpeer_rev1`, `rx_stat_pcpeer_ou` (top-10 peer lists). A cluster is a mutually consistent group; a peer list is not.
- **Priority:** A.

#### PA26 · `sparse_basket_coint` — a stock against a small cointegrated basket
- **Thesis:** One partner is a noisy hedge. A handful of partners chosen together replicate a stock's price path better, so the spread that remains is cleaner mispricing, and more stocks have a usable spread than have a single cointegrated partner.
- **Origin:** adapted from old P7 (`basket_partial_coint`, proposed, not tested) and d'Aspremont (2011) (checked).
- **Type · horizon:** relative value · weeks
- **Inputs:** `logp`, `x` to `d`.
- **Construction:** every 21 sessions, per stock:
  1. Candidates: the 30 top raw-corr peers.
  2. Elastic net (mixing 0.5, non-negative coefficients, penalty chosen so at most 5 are non-zero) of `logp_i` on the candidates' `logp` over 252 sessions, with intercept.
  3. Spread `sp = logp_i − fit`. Eligible if its ADF t-statistic (no lags) is at most −3.0 and its half-life is 2-25 sessions.
  4. Daily, with frozen coefficients: `z = sp_d / sd_252(sp)`.
  5. Score = `−clip(z, −4, 4)`; stopped at `|z| > 4`. Not eligible: NaN.
- **Variants:** at most 3 or 5 names; candidates restricted to `C(i)`; no ADF gate; plain OLS on the top 3. Expect at most 5, with the gate.
- **Predictions:** positive at 1-3 weeks; 2-4 times as many stocks covered as one-to-one pairs. Doubt it if the IC on eligible names is no better than `rx_stat_coint`'s.
- **Closest known factor / old idea:** `rx_stat_coint`. One-to-many, and candidates from all industries.
- **Priority:** A. Extends the library's best slow stat-arb idea.

#### PA27 · `pci_pairs` — partially cointegrated pairs
- **Thesis:** A pair spread has a permanent part. Splitting the spread into a random walk and an AR(1), and trading only the AR(1) state, keeps a pair useful after a real relative repricing instead of stopping it out.
- **Origin:** Clegg & Krauss (2018) (catalogue A12); proposed, not tested.
- **Type · horizon:** relative value · weeks
- **Inputs:** `logp`, `x` to `d`.
- **Construction:** every 21 sessions:
  1. Candidate pairs as in `pairs.form`: same `sic2`, different `cik`, 252-session return correlation at least 0.5.
  2. `W = logp_y − β·logp_x`, β from 252-session OLS (both directions; keep the one with the higher `R²_MR`).
  3. Fit the random-walk-plus-AR(1) model of PA8 to `W`.
  4. Keep pairs with `R²_MR ≥ 0.5` and an AR(1) half-life of 2-20 sessions; each stock keeps its 5 best by `R²_MR`.
  5. Daily: Kalman-filtered `M̂`; `z = M̂ / sd(M̂)`.
  6. Score_i = minus the mean over its pairs of the signed `z` (`+z` where *i* is y, `−z` where *i* is x).
- **Variants:** `R²_MR` floor 0.3, 0.5, 0.7; 3, 5, 10 pairs per stock; add a likelihood-ratio test against a pure random walk. Expect 0.5 with 5 pairs.
- **Predictions:** positive; more pairs qualify than under Engle-Granger; smaller losses when relative prices trend. Doubt it if the IC is no better than `rx_stat_coint`'s.
- **Closest known factor / old idea:** `rx_stat_coint`.
- **Priority:** A.

#### PA28 · `kalman_hedge_innov` — fade the surprise from a time-varying hedge
- **Thesis:** Hedge ratios drift as businesses and leverage change. A fixed ratio turns that drift into a false spread. With a Kalman-filtered ratio, the one-step forecast error is the unexpected relative move: the part a liquidity provider would fade.
- **Origin:** adapted from Elliott, van der Hoek & Malcolm (2005) and Triantafyllopoulos & Montana (2011) (both from memory).
- **Type · horizon:** relative value · days
- **Inputs:** `logp`, `x` to `d`.
- **Construction:**
  1. Cluster index `LC_i` = cumulative `cl_i(x)`.
  2. Observation: `logp_i,τ = α_τ + β_τ·LC_i,τ + ε_τ`. States `(α, β)` follow random walks. Use the discount-factor form with δ = 0.999 (state covariance inflated by 1/δ each step); observation variance = the 63-session residual variance.
  3. Innovation `ν_d` and its predicted standard deviation `√S_d`.
  4. Score = `−Σ_{k<3} ν_{d−k}/√S_{d−k} / √3`.
- **Variants:** δ = 0.99, 0.999, 0.9999; sums over 1, 3, 5 sessions; a pair version against the stock's best cointegrated partner. Expect 0.999 over 3 sessions.
- **Predictions:** positive; against a fixed-ratio spread, better in 2020-2023 than in 2012-2019 (more regime change). Doubt it if the innovations correlate above 0.95 with the plain cluster-relative return.
- **Closest known factor / old idea:** `rx_stat_pcpeer_ou` (126-session fixed beta).
- **Priority:** B.

#### PA29 · `boxtiao_baskets` — the most mean-reverting small portfolios in a cluster
- **Thesis:** Inside a tight cluster, some combination of 3-5 stocks reverts far more reliably than any pair. Searching directly for the least predictable-by-trend, most mean-reverting small portfolio targets what stat arb wants.
- **Origin:** d'Aspremont (2011) (checked); Box & Tiao (1977); the variance floor from Cuturi & d'Aspremont (2013) (from memory).
- **Type · horizon:** relative value · weeks
- **Inputs:** `logp` to `d`.
- **Construction:** every 21 sessions, for each cluster with 5-25 names:
  1. `P` = demeaned `logp` over 252 sessions. `Γ = cov(P)`, `A` = lag-1 autocovariance.
  2. Predictability of a portfolio `w`: `ν(w) = (w'AΓ⁻¹A'w) / (w'Γw)`.
  3. Greedy search: start from the pair with the lowest ν; add the name that lowers ν most; stop at 5 names or when ν stops falling by 5%. Solve the weights for each subset by the generalised eigenproblem.
  4. Variance floor: reject a basket whose daily standard deviation is below 0.3 times the median single-name daily volatility in the cluster.
  5. Keep up to 3 baskets per cluster, no two sharing more than 2 names.
  6. Daily `z_b = w'P_d / sd(w'P)`. Score_i = `−Σ_b (w_ib / Σ_j|w_jb|)·z_b`.
- **Variants:** at most 3 or 5 names; floor 0.2, 0.3, 0.5; Johansen's first eigenvector instead. Expect at most 4 names with floor 0.3.
- **Predictions:** positive at 1-2 weeks. Fitted half-lives will be too short (selection bias); compare them with the half-life realised after formation. Doubt it if the realised half-life is more than three times the fitted one.
- **Closest known factor / old idea:** `rx_stat_coint`.
- **Priority:** B.

#### PA30 · `copula_mispricing` — copula-based mispricing index
- **Thesis:** A linear spread assumes joint normality; pairs depend more strongly in the tails. A copula gives the conditional probability of each stock's move given its partner's, and flags relative mispricing a linear z-score misses.
- **Origin:** Rad, Low & Faff (2016) (catalogue A16).
- **Type · horizon:** relative value · weeks
- **Inputs:** `x` to `d`.
- **Construction:** every 21 sessions:
  1. Pairs: each stock's 5 top raw-corr partners in the same `sic2`.
  2. Marginals: empirical distribution of daily `x` over 252 sessions, giving `u`, `v`.
  3. Fit a Student-t copula by maximum likelihood.
  4. Daily: `h_i = P(U ≤ u | V = v)`, `h_j` likewise. `M_i = Σ_{k<5} (h_i − 0.5)`, `M_j` likewise.
  5. Pair score for *i*: `−(M_i − M_j)`. Stock score = mean over its pairs.
- **Variants:** sums over 3, 5, 10 sessions; cumulative since the last sign change, as in the paper; choose among Student-t, Clayton and Gumbel by AIC. Expect 5 sessions.
- **Predictions:** positive, weaker than distance or cointegration but steadier through time, as the paper found. Doubt it if its correlation with the 5-session PA24 is above 0.9.
- **Closest known factor / old idea:** `rx_stat_pcpeer_rev1`.
- **Priority:** C.

#### PA31 · `crossing_hurst_pairs` — pairs chosen by how they behaved, not by a test
- **Thesis:** Cointegration tests have little power in a year of data. Pairs whose spread crossed its mean often, or whose spread has a low Hurst exponent, are visibly being arbitraged. Selecting on that finds reliable pairs the ADF cut misses.
- **Origin:** adapted from Do & Faff (2010), zero crossings (catalogue), and Ramos-Requena, Trinidad-Segovia & Sánchez-Granero (2017), Hurst exponent (from memory).
- **Type · horizon:** relative value · weeks
- **Inputs:** `logp`, `x` to `d`.
- **Construction:** every 21 sessions:
  1. Candidates: each stock's 20 top raw-corr partners.
  2. Spread `logp_i − β·logp_j`, β by 252-session OLS, demeaned.
  3. `cross` = number of sign changes of the spread over 252 sessions. `H` = half the slope of `log var(spread_τ+k − spread_τ)` on `log k` for k = 1, 2, 4, 8, 16.
  4. Keep partners with `cross ≥ 12`; of those, the 5 best by `rank(cross) + rank(−H)`.
  5. `z = spread_d / sd_252`. Score = `−mean_j clip(z_ij, −4, 4)`.
- **Variants:** crossings only; Hurst only; same `sic2` only; 3, 5, 10 partners. Expect the combined rank.
- **Predictions:** positive; a lower stop-out rate after formation than Engle-Granger pairs. Doubt it if the crossing rate after formation is unrelated to the rate during formation.
- **Closest known factor / old idea:** `rx_stat_coint`.
- **Priority:** B.

#### PA32 · `fresh_divergence` — fade new gaps, leave old ones
- **Thesis:** Pair gaps that are going to close do so quickly. The longer a gap has stayed open, the more likely it reflects real news about one leg. Weighting spreads by freshness concentrates the bet on liquidity-driven gaps.
- **Origin:** Engelberg, Gao & Jagannathan (2009) (checked: closing pairs that hadn't converged in 10 days improved risk-adjusted returns); Jacobs & Weber (2015) (checked).
- **Type · horizon:** relative value · weeks
- **Inputs:** `logp`, `dv` to `d`.
- **Construction:**
  1. Pairs and `z_ij` from PA23 (K = 5).
  2. `age_ij` = sessions since `|z_ij|` last rose through 1.5.
  3. Score_i = `−mean_j z_ij·exp(−age_ij/5)·1[|z_ij| ≥ 1.5]`.
- **Variants:** decay 3, 5, 10 sessions; a hard cut at 10 sessions; weight by the speed of opening (`|Δz|` over the last 2 sessions); with `[exJ]` on either leg. Expect decay 5 with `[exJ]`.
- **Predictions:** a higher IC per unit of exposure than the unweighted spread; gaps older than 15 sessions have zero or negative IC. Doubt it if old gaps revert as well as fresh ones.
- **Closest known factor / old idea:** `rx_stat_coint`, which has no age term.
- **Priority:** A. Direct published evidence, and a simple change.

#### PA33 · `pair_breadth_vote` — rich against many partners at once
- **Thesis:** In one pair you can't tell which leg is wrong. A stock that is rich against most of its substitutes at once is the outlier. One that is rich against a single partner is probably the sound leg of that partner's problem.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** `x` to `d`.
- **Construction:**
  1. Partners `P_20(i)`; `β_ij` = 126-session beta of `e^pca_i` on `e^pca_j`.
  2. `z_ij = Σ10 (e^pca_i − β_ij·e^pca_j) / (sd_126 of the daily difference · √10)`.
  3. `vote_i = (#{j: z_ij > 1} − #{j: z_ij < −1}) / 20`.
  4. Score = `−(vote_i − mean_j vote_j)` (the stock's vote net of its partners' own votes).
- **Variants:** threshold 0.75, 1, 1.5; window 5, 10, 21; weighted by correlation; without netting the partners' votes. Expect 10 sessions, threshold 1, netted.
- **Predictions:** positive, with thinner tails than a mean z-score. Doubt it if its rank correlation with `−Σ10 e^pca_i` exceeds 0.95.
- **Closest known factor / old idea:** `rx_stat_coint` (mean z over up to 3 pairs), `rev_resid_5d`.
- **Priority:** B.

#### PA34 · `pair_attention_leg` — the leg that drew attention is the one that corrects
- **Thesis:** When a stock and its peers diverge, the side trading far above its own normal activity is the one that over-reacted and will correct; the quiet side is the better anchor. The old one-day evidence (`rx_stat_attn_rev1`) and dual-class evidence point the same way.
- **Origin:** adapted from old `rx_stat_attn_rev1`; Schultz & Shive (2010) (checked: the more liquid class is usually responsible for dual-class mispricing).
- **Type · horizon:** relative value · weeks
- **Inputs:** `x`, `trades`, `dv` to `d`.
- **Construction:**
  1. Peers `P_10`. `gap = Σ5 (e^pca_i − peer mean of e^pca)`.
  2. `attn_i = ln(mean trades over 5 sessions / mean trades over 63)`; `A = attn_i − peer mean of attn`, z-scored across `U`.
  3. Score = `−gap / (σ_gap·√5) · (1 + 0.75·tanh(A))`.
- **Variants:** `dv` instead of `trades`; 3, 5, 10 sessions; the pure interaction `−gap·tanh(A)`. Expect `trades` over 5 sessions.
- **Predictions:** the interaction is positive (fading works better when the stock's own activity is abnormal); stronger in `S`. Doubt it if the interaction is zero or negative. That would support the opposite view, that heavy-volume moves are information (PA3); the two theses test the same question from both sides.
- **Closest known factor / old idea:** `rx_stat_attn_rev1` (0.95, one day, level of trade count). Here: the *abnormal* activity over a week.
- **Priority:** B.

#### PA35 · `cross_industry_stat_peers` — reversion against statistical peers in other industries
- **Thesis:** Strong residual correlation between stocks in different industries usually reflects shared holders, style or theme, not shared cash flows. A gap between such peers has no fundamental cause and reverts. Because the peers sit outside the SIC group, the signal survives industry neutralisation.
- **Origin:** new. Motivated by Antón & Polk (2014) (catalogue) and Barberis, Shleifer & Wurgler (2005) (from memory).
- **Type · horizon:** relative value · days
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `X_10(i)`: the 10 names with the highest `e^pca` correlation with *i* among names with a different `sic2`, correlation at least 0.15.
  2. `gap_n = Σ_n (e^pca_i − weighted mean of the peers' e^pca)`.
  3. Score = `−gap_5 / (σ·√5)`.
- **Variants:** n = 1, 5, 10; same-`sic2` peers as a control; require a different one-digit SIC. Expect n = 5.
- **Predictions:** positive; after neutralisation, as strong as the same-industry version or stronger. Doubt it if the cross-industry peer leg adds nothing to own-residual reversal.
- **Closest known factor / old idea:** `rx_stat_pcpeer_rev1` (peers from anywhere, one day).
- **Priority:** B.

#### PA36 · `slow_twins` — pairs that agree weekly but not daily
- **Thesis:** Some pairs share fundamentals (their weekly returns correlate highly) but at least one adjusts slowly (their daily returns correlate much less). In these pairs a daily gap is unfinished price discovery, so it closes.
- **Origin:** new. Uses the fall of measured correlation at short intervals (the Epps effect).
- **Type · horizon:** relative value · days
- **Inputs:** `x` to `d`.
- **Construction:** every 21 sessions:
  1. `ρ_w` = correlation of non-overlapping 5-session sums of `e^mkt` over 504 sessions; `ρ_d` = daily correlation over the same window.
  2. `T_5(i)`: the 5 partners with the largest `ρ_w − ρ_d` among those with `ρ_w ≥ 0.5` (different `cik`).
  3. `gap = Σ5 (e^mkt_i − β_ij·e^mkt_j)`, β from the 5-session sums.
  4. Score = `−mean_j gap_ij / (σ·√5)`.
- **Variants:** `ρ_w` floor 0.4, 0.5, 0.6; sums over 3, 5, 10 sessions; 10-session blocks for `ρ_w`; score only the leg with fewer trades. Expect floor 0.5 and 5 sessions.
- **Predictions:** positive, and larger than for ordinary correlation peers with the same `ρ_d`; concentrated in `S` and in pairs that join the two tiers. Doubt it if `ρ_w − ρ_d` is sampling noise: the partner sets don't persist from one rebuild to the next.
- **Closest known factor / old idea:** `rx_stat_pcpeer_rev1`. The brief asks for "stocks that historically co-move but trade at different speeds"; this selects on exactly that.
- **Priority:** A.

#### PA37 · `small_vs_large_twin` — a small stock against a large-cap replica
- **Thesis:** Small caps have fewer arbitrageurs and noisier prices; liquid large caps are priced efficiently. A small stock's deviation from a replicating basket of large caps is mostly the small stock's error and should close from its side.
- **Origin:** new.
- **Type · horizon:** relative value · days
- **Inputs:** `x`, tier labels, to `d`.
- **Construction:** every 21 sessions, for each stock in tier `S`:
  1. Candidates: the 30 tier-`L` names with the highest raw correlation with it.
  2. Non-negative elastic net of `xw_i` on the candidates over 252 sessions, keeping at most 8.
  3. Daily residual `ε` with frozen coefficients.
  4. Score = `−Σ5 ε / (σ_ε·√5)`. Tier `L` names: NaN.
- **Variants:** 3, 5, 10 sessions; OU-gated; candidates in the same `sic2` only; the PA1 ETF pair as the replica (control). Expect 5 sessions.
- **Predictions:** positive, and larger than the same construction run within tier `L`. Doubt it if a small stock reverts no better against large caps than against small peers.
- **Closest known factor / old idea:** `rev_resid_5d`; nothing in the old library used the tier structure (the old universe had one tier).
- **Priority:** A. Built for the new half of the universe.

#### PA38 · `pair_on_id_split` — which part of the day opened the gap
- **Thesis:** A gap against peers that opened during trading hours is order-flow pressure and closes. A gap that opened overnight is news about one side and stays.
- **Origin:** new. The peer-level form of old A1.
- **Type · horizon:** relative value · days
- **Inputs:** `x_on`, `x_id` to `d`; ON-t in one variant.
- **Construction:**
  1. Peers `P_10`; β = 126-session beta of `x_i` on the peer mean.
  2. `gap_id = Σ5 (x_id,i − β·peer mean x_id)`; `gap_on` the same with `x_on`.
  3. Score = `−gap_id / σ_id + 0.25·gap_on / σ_on` (each σ the 63-session standard deviation of the 5-session gap).
- **Variants:** overnight weight 0, 0.25, 0.5; 5 or 10 sessions; include the ON-t overnight gap. Expect 0.25 over 5 sessions.
- **Predictions:** IC(`−gap_id`) > IC(`−gap_total`) > IC(`−gap_on`), with the last at or below zero. Doubt it if that order fails in both tiers.
- **Closest known factor / old idea:** `pca_s_id`, PA7. The same split, measured against peers instead of factors.
- **Priority:** B.

#### PA39 · `spread_vr_gate` — fade only spreads that are currently mean-reverting
- **Thesis:** Whether a relative-value spread is mean-reverting or trending is a persistent state. The variance ratio of the spread over the last quarter says which, without assuming an OU model.
- **Origin:** adapted from old `dx_ac_gated_rev` (a stock's own autocorrelation regime, 1.47 best) to spreads; variance ratio from Lo & MacKinlay (1988) (from memory).
- **Type · horizon:** relative value · days
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `g = e^mkt_i − cl_i(e^mkt)`.
  2. `VR` = variance of overlapping 5-session sums of `g` divided by 5 times the variance of `g`, over 63 sessions.
  3. Score = `−Σ5 g / (σ_g·√5) · clip((1 − VR)/0.5, −1, 1)`.
- **Variants:** VR window 63 or 126; block of 5 or 10; a hard gate at `VR < 0.8`; on `e^pca` in place of `g`. Expect 63 sessions, block 5, soft.
- **Predictions:** positive; where `VR > 1` the plain reversal has negative IC and this score has the right sign. Doubt it if VR doesn't persist from one quarter to the next.
- **Closest known factor / old idea:** `dx_ac_gated_rev`, `pca_s_fast`.
- **Priority:** B.

#### PA40 · `ecm_cluster_forecast` — error correction: slow or mispriced?
- **Thesis:** A stock can be cheap against its cluster because it is slow (it will catch up) or because it was sold (it will rebound). An error-correction regression estimates both effects per stock together, instead of assuming every gap closes at one speed.
- **Origin:** new. The Engle-Granger error-correction form applied to a stock against its cluster.
- **Type · horizon:** relative value · days
- **Inputs:** `x` to `d`; 15:30 variant.
- **Construction:**
  1. `cl = cl_i(x)`. Level gap `G` = cumulative `(x_i − β_iC·cl)` over the trailing 60 sessions, demeaned (β 252-session).
  2. Per stock, 252-session OLS refitted every 21 sessions, matched lags: `x_i,τ = a + φ1·cl_τ−2 + φ2·cl_τ−3 + θ·G_τ−2 + u`.
  3. Shrink each coefficient halfway to its median over `C(i)`.
  4. Score = `(φ1·cl_d + φ2·cl_d−1 + θ·G_d) / σ_i`.
- **Variants:** no shrinkage; one lag of `cl`; add the stock's own lagged return; coefficients pooled within the cluster; the same-close lag structure with the 15:30 snapshot as the latest observation. Expect shrunk coefficients.
- **Predictions:** positive at 1-3 sessions; `θ < 0` for most names, and `φ > 0` mainly for small, slow names. Doubt it if the forecast's out-of-sample IC is no better than `−G`.
- **Closest known factor / old idea:** `rx_stat_lagbeta_peer` (0.99) and `rx_stat_pcpeer_ou` (0.94), which estimate the two effects separately.
- **Priority:** B.

#### PA41 · `twin_closeness_switch` — converge with close substitutes, continue without them
- **Thesis:** A stock's three-month performance against peers continues when it has no close substitute (residual momentum) but converges when it has one, because arbitrage between near-identical stocks is cheap and between loosely related ones is not.
- **Origin:** new. Joins Gatev et al. (2006) with residual momentum (Blitz, Huij & Martens 2011, from memory) through the substitutes argument of Wurgler & Zhuravskaya (2002) (from memory).
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `x` to `d`.
- **Construction:**
  1. Closeness `c_i` = R² of the 252-session regression of `xw_i` on `mkt` and the mean of its 5 top raw-corr peers. `q_i` = its rank across `U` in [0, 1].
  2. `Rel = Σ over sessions d−67..d−5 of (x_i − β·peer mean) / (σ·√63)`.
  3. Score = `Rel·(1 − 2·q_i)`.
- **Variants:** 42, 63, 126 sessions; switch point at q = 0.5 or 0.7; closeness as the lowest PA23 distance. Expect 63 sessions.
- **Predictions:** `−Rel` has positive IC in the top closeness quintile and `+Rel` in the bottom one; the IC changes sign steadily across quintiles. Doubt it if it doesn't.
- **Closest known factor / old idea:** `mom_resid` (0.47), PA23.
- **Priority:** B.

#### PA42 · `long_run_rel_value` — multi-year reversal against peers
- **Thesis:** Over three to five years investors extrapolate winners within a peer group too far. Price relative to peers rises above what the long-run relation supports and gives back slowly. This is long-term reversal measured against substitutes instead of the market.
- **Origin:** adapted from De Bondt & Thaler (1985) (from memory); the peer-relative form is new here.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `x`, `sic2` to `d`.
- **Construction:**
  1. `Rel_long = Σ over sessions d−1260..d−253 of (x_i − ind_i)`; needs at least 800 observations.
  2. Score = `−Rel_long / (σ_i·√1008)`.
- **Variants:** 3, 4, 5 years; skipping 6 or 12 months; only when the 12-1 industry-relative return has turned negative ("reversal confirmed"); relative to the current cluster's history. Expect 4 years, skip 12 months, confirmed.
- **Predictions:** positive and weak; stronger in `S`. Doubt it if it is negative in both sub-periods, which the growth-led market of 2012-2020 makes possible.
- **Closest known factor / old idea:** long-term reversal (listed in the PX-M seeds; this is the peer-relative form). No old alpha.
- **Priority:** C.

#### PA43 · `young_stock_rel_rev` — newly listed stocks against seasoned peers
- **Thesis:** Recently listed stocks have few arbitrageurs, no settled peer group and heavy retail flow. Their prices stray from comparable stocks and correct more than seasoned stocks' do. The history rule shuts them out of every PCA engine, so the library has never traded them.
- **Origin:** new.
- **Type · horizon:** relative value · days
- **Inputs:** `x`, `sic2` to `d`.
- **Construction:** for names in `U` with 20-199 valid returns since their first bar (YOUNG is not applied here):
  1. Peers: the 10 seasoned names in the same `sic2` with the highest raw correlation over all available observations, each correlation shrunk by n/(n + 60). Fewer than 5 such peers: use `ind_i`.
  2. `β` on the peer mean from the available history, shrunk halfway to 1.
  3. Score = `−Σ5 (x_i − β·peer mean) / (σ_i·√5)`. Seasoned names: NaN.
- **Variants:** 3, 5, 10 sessions; skip the first 20 or the first 60 sessions after listing. Expect 5 sessions from session 20.
- **Predictions:** positive, and larger per name than PA25 on seasoned names. Doubt it if it is negative: young stocks' moves may be information and continue.
- **Closest known factor / old idea:** `rev_5d`. A population the old engines dropped.
- **Priority:** C. Few names per day.

#### PA44 · `quiet_decoupling_reconverge` — a correlation break with no event behind it
- **Thesis:** Correlations between substitutes are stable. When a stock's short-window correlation with its peers collapses and there was no jump or volume event, the break is noise (a flow in one name), and both the correlation and the price gap revert.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** `x`, `dv` to `d`.
- **Construction:**
  1. Peer basket: mean `e^pca` of `P_10`.
  2. `ρ_L` = 252-session correlation of `e^pca_i` with the basket; `ρ_S` = the 21-session one. `drop = ρ_L − ρ_S`, z-scored across `U`.
  3. `quiet = 1` if the stock had no JUMP day in the last 21 sessions.
  4. `gap = Σ21 (e^pca_i − β·basket) / (σ·√21)`.
  5. Score = `−gap·max(drop_z, 0)·quiet`.
- **Variants:** short window 21 or 42; gap over 10 or 21 sessions; `ρ_L` at least 0.3. Expect 21 and 21.
- **Predictions:** positive at 1-4 weeks. Doubt it if it is no better than the unweighted `−gap`.
- **Closest known factor / old idea:** `rev_21d`. Pairs with PA45, which takes the opposite case.
- **Priority:** B.

#### PA45 · `event_decoupling_drift` — a break from the cluster on a jump continues
- **Thesis:** When a stock breaks from its cluster on a jump with heavy volume, something specific has changed. Markets under-react to firm-specific news the peer group doesn't share, so the break continues for weeks.
- **Origin:** new. A price-only cousin of post-announcement drift.
- **Type · horizon:** event-driven · weeks
- **Inputs:** `x`, `x_on`, `dv` to `d`.
- **Construction:**
  1. Event day τ: a JUMP day (computed on `e^pca`).
  2. Event size `J = clip(e^pca_τ / σ_e, −8, 8)`, with `σ_e` measured to τ−1.
  3. Score = `J·exp(−(d − τ)/15)` for `d − τ` from 1 to 42 sessions; the latest event wins; zero otherwise.
- **Variants:** decay 5, 15, 30 sessions; require confirmation (10-session correlation with the cluster mean after τ at least 0.25 below the 252-session correlation before it); event return over τ and τ+1; only events where the overnight part is at least 70% of the day's move. Expect overnight events with decay 15.
- **Predictions:** positive; stronger in `S` and for overnight jumps. Doubt it if event returns revert in tier `L`.
- **Closest known factor / old idea:** `dx_ea_resid_reaction` (0.95, needs earnings dates) and `dx_unfilled_gap_drift` (0.14, weak, so some caution). Here the event is a residual jump of any cause.
- **Priority:** B.

#### PA46 · `rel_price_extreme` — nearness to the 52-week high of the price relative to peers
- **Thesis:** Investors anchor on a stock's standing among its peers. When its relative price reaches a one-year high, anchored holders sell too early and the stock keeps outperforming its group. This is the 52-week-high effect, measured against substitutes.
- **Origin:** adapted from George & Hwang (2004) (from memory).
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `x`, `sic2` to `d`.
- **Construction:**
  1. `RP` = cumulative `(x_i − ind_i)`.
  2. `near = RP_d − max of RP over the last 252 sessions` (zero or negative).
  3. Score = `near / (252-session sd of the daily (x_i − ind_i) · √252)`.
- **Variants:** against `sic2` or the current cluster; 126 or 252 sessions; distance from the relative low as a separate leg. Expect `sic2` over 252.
- **Predictions:** positive at 1-3 months. Doubt it if it is near zero like the old `hi52` (0.08).
- **Closest known factor / old idea:** `hi52`, `dx_hi52_cross_event` (0.66 best).
- **Priority:** C. The parent idea failed; the relative version is a cheap check.

#### PA47 · `volume_share_shock_rel` — a jump in a stock's share of its cluster's volume
- **Thesis:** When a stock's share of its cluster's trading jumps while it outperforms the cluster, attention-driven buyers are setting the price and the relative gain fades. A jump in volume share with underperformance marks capitulation and rebounds. Volume share within a peer group isolates stock-specific attention from market-wide volume waves.
- **Origin:** new. Related: Barber & Odean (2008); Gervais, Kaniel & Mingelgrin (2001) predict the opposite sign at one month (both from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** `x`, `dv`, `trades` to `d`.
- **Construction:**
  1. `share = dv_i / Σ dv over C(i)`.
  2. `shock = ln(mean share over the last 5 sessions / mean share over the 63 sessions before them)`, z-scored within the cluster.
  3. `rel5 = Σ5 (x_i − cl_i(x)) / (σ·√5)`.
  4. Score = `−rel5·max(shock, 0)`.
- **Variants:** share of `trades` instead of `dv`; 3, 5, 10 sessions; `sic2` groups; the shock alone with a positive sign (the high-volume premium, as a control). Expect `trades` over 5 sessions.
- **Predictions:** positive at 1-2 weeks. Doubt it if moves on a high volume share continue.
- **Closest known factor / old idea:** `rev_volume_5d` (0.79), `abn_volume` (0.07). Here volume is measured against the peer group.
- **Priority:** B.

#### PA48 · `volume_twin_flow_rev` — stocks linked by co-moving volume
- **Thesis:** Stocks whose abnormal volume rises and falls together are traded by the same investors. When those investors buy or sell their whole book, the names move together for no fundamental reason, and the common move reverts. Co-movement of volume is a price-data stand-in for common ownership.
- **Origin:** adapted from Antón & Polk (2014) (catalogue B12); the volume-based link is new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `x`, `dv` to `d`.
- **Construction:** every 21 sessions:
  1. `av = ln(dv / 63-session median dv)`, with the cross-sectional mean and the `sic2` mean removed each day.
  2. Volume twins `V_10(i)`: the 10 names with the highest 252-session correlation of `av` with *i*, in a different `sic2` and not in `P_10(i)`.
  3. `F_n` = correlation-weighted mean over twins of `Σ_n e^pca / (σ_e·√n)`; `own_n` the same for *i*.
  4. Score = `−(own_n + F_n)/2` where `own_n` and `F_n` have the same sign; zero otherwise. n = 10.
- **Variants:** n = 5, 10, 21; `−F_n` alone; twins allowed in the same `sic2`. Expect n = 10 with the sign condition.
- **Predictions:** positive. The twins' move predicts the stock's return with a *negative* sign once its own move is controlled for, the opposite of catch-up along return peers. Stronger in stress periods (2015-16, late 2018, 2020, 2022). Doubt it if the twins' move predicts with a positive sign; then volume twins are just ordinary peers.
- **Closest known factor / old idea:** `rx_own_press_*` in the links cluster (13F-based, 0.89-1.70). A price-only link, available daily and from 2004.
- **Priority:** B.

#### PA49 · `anti_peer_sum` — when a stock and its opposites move together
- **Thesis:** After common factors are removed, some pairs are reliably negatively correlated: direct rivals, or the long and short sides of crowded relative trades. When both move the same way, the usual relation is violated and the sum reverts.
- **Origin:** new. A signed-network view, as in the signed clustering of Cartea, Cucuringu & Jin (2023) (checked).
- **Type · horizon:** relative value · days
- **Inputs:** `x` to `d`.
- **Construction:** every 21 sessions:
  1. `N_5(i)`: the 5 names with the most negative `e^pca` correlation with *i*, each at most −0.15.
  2. `a_n = Σ_n e^pca_i / (σ_i·√n)`; `b_n` = mean of the same over `N_5(i)`.
  3. Score = `−(a_n + b_n)` where `a_n` and `b_n` have the same sign; zero otherwise. n = 5.
- **Variants:** n = 3, 5, 10; a lead-lag form, `−b_1` (a rival's gain yesterday is the stock's loss today); cap at −0.1 or −0.2. Expect n = 5.
- **Predictions:** positive and small. Doubt it if negative residual correlations don't persist from one rebuild to the next (check the overlap of `N_5`).
- **Closest known factor / old idea:** none.
- **Priority:** C.


---

## C. Share classes and other near-identical securities

No old alpha used share-class pairs: `rx_stat_coint` and `pairs.py` never pair two lines of one `cik`, and old P6 was proposed but not tested. These signals exist for a few dozen names only, so each should be evaluated as its own small book (dollar-neutral within the pair), and before the usual neutralisation as well as after.

**Common setup for PA50-PA54.**
- A *class pair* is two securities with the same `cik` that are both `member` on `d` (primary or not). With three lines, pair each with the most liquid one.
- Guard: both lines have 126 sessions of history, and their daily returns over those sessions correlate at least 0.90. This screens out classes with different economic rights and tracking stocks.
- `A` is the line with the higher 63-session mean `dv`; `B` the other.
- `r = logp_A − logp_B`. `Δr` is the daily change, `x_A − x_B`.
- All other stocks get NaN.
- `cik` on the panel is the *latest* CIK per security, not a point-in-time one. This is acceptable for pairing two live lines, but see the open questions.

#### PA50 · `share_class_z` — the price ratio of two classes of one company
- **Thesis:** Two classes of one company are claims on the same cash flows. Their price ratio is held in place by the value of the vote and by relative liquidity, both slow-moving. Short-term moves in the ratio are one-sided flow in one class, and they reverse.
- **Origin:** Schultz & Shive (2010) (checked); old P6.
- **Type · horizon:** relative value · days
- **Inputs:** `logp` of both lines to `d`; `cik`.
- **Construction:**
  1. `z = (r_d − mean of r over 63 sessions) / (sd of r over 63 sessions)`.
  2. Score_A = `−z`; Score_B = `+z`.
- **Variants:** mean over 21, 63, 126 sessions; exponentially weighted mean with a 20-session half-life; `[VW]` (the ratio built from `x_vw`); 15:30 snapshot for both legs; drop the 5 sessions around an ex-dividend date when the two classes' `dividend` differs. Expect 63 sessions on VWAP.
- **Predictions:** positive, with a very high hit rate and small size (tens of basis points). Stronger when B's `dv` is under 20% of the pair's, and around month ends and index rebalance dates. Doubt it if the gross gain per round trip is below a plausible half-spread of B (still report gross).
- **Closest known factor / old idea:** none tested.
- **Priority:** A. The brief names it; near-riskless in principle; untested.

#### PA51 · `share_class_which_leg` — which class made the gap, and which closes it
- **Thesis:** When the ratio moves, one class did the moving. Published evidence says the liquid class is usually responsible for the mispricing, because one-sided institutional flow goes there; the microstructure view says the illiquid class's close is the noisy one. The class whose own move against the industry was larger is the one that corrects.
- **Origin:** adapted from Schultz & Shive (2010) (checked).
- **Type · horizon:** relative value · days
- **Inputs:** `x`, `x_on` of both lines to `d`; ON-t in one variant.
- **Construction:**
  1. `m_A = Σ3 e^ind_A`, `m_B = Σ3 e^ind_B` (the company's lines are left out of `ind`).
  2. `gap = m_A − m_B`; `w_A = |m_A| / (|m_A| + |m_B|)`; `w_B = 1 − w_A`.
  3. Score_A = `−gap·w_A / sd_63(Δr)`; Score_B = `+gap·w_B / sd_63(Δr)`.
- **Variants:** fixed weights (1, 0): only the liquid class corrects; (0, 1): only the illiquid class corrects; 1 or 3 sessions; add today's overnight gap difference `x_on,A[t] − x_on,B[t]` (ON-t); 15:30 snapshot. Expect the data-driven weights.
- **Predictions:** the class with the larger own move corrects; following Schultz & Shive, more often A. Doubt it if the fixed (0, 1) variant beats the others, which would say the gap is just staleness in B.
- **Closest known factor / old idea:** PA50; none tested.
- **Priority:** B.

#### PA52 · `share_class_volume_share` — which class the flow hit
- **Thesis:** A burst of volume in one class relative to the other shows which class a one-sided flow hit. A ratio move that comes with an abnormal volume share in the class that rose is flow, and reverts more than a ratio move on the normal volume split.
- **Origin:** new.
- **Type · horizon:** relative value · days
- **Inputs:** `logp`, `dv`, `trades` of both lines to `d`.
- **Construction:**
  1. `vs = ln(dv_A / dv_B)`; `shock = (mean of vs over 5 sessions − mean over 63) / sd_63(vs)`.
  2. `dr5 = (r_d − r_d−5) / (sd_63(Δr)·√5)`.
  3. `k = clip(shock·sign(dr5), −2, 2)` (positive when the class that rose also gained volume share).
  4. Score_A = `−dr5·(1 + 0.5·k)`; Score_B = minus that.
- **Variants:** 3, 5, 10 sessions; `trades` instead of `dv`; hard condition (score only when `k > 1`). Expect 5 sessions.
- **Predictions:** reversal of the ratio is stronger when `k > 0`. Doubt it if `k` makes no difference.
- **Closest known factor / old idea:** PA50, `rev_volume_5d`.
- **Priority:** C. A thin sample for an interaction.

#### PA53 · `share_class_slow_premium` — the premium returns to its long-run level
- **Thesis:** The voting or liquidity premium between classes wanders over quarters with control events and index rules, but it is bounded; far from its two-year norm, it drifts back over months. Where two classes with equal economic rights trade at nearly the same price, the cheaper one is the better way to own the same cash flows.
- **Origin:** new for this library; the voting premium is from Zingales (1995) (from memory).
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `logp`, `close`, `split` of both lines to `d`.
- **Construction:**
  1. `z_slow = (mean of r over 21 sessions − mean over 504) / (sd of r over 504)`.
  2. Score_A = `−z_slow`; Score_B = `+z_slow`.
- **Variants:** norm over 252, 504, 756 sessions; a *level* variant: when the two same-session `close` prices are within a ratio of 0.8-1.25 and the 252-session return correlation is at least 0.95, `π = ln(close_A / close_B)`, Score_A = `−π`, Score_B = `+π`; skip 63 sessions after a split in either line. Expect the 504-session norm.
- **Predictions:** positive at 1-3 months with low turnover. Doubt it if the ratio trends without bound (a steady erosion of the vote's value).
- **Closest known factor / old idea:** none.
- **Priority:** B. Note: equal economic rights can't be verified from prices; the ratio screen is a heuristic (see cross-source ideas).

#### PA54 · `share_class_close_vwap` — closing pressure in one class only
- **Thesis:** End-of-day imbalances hit the classes unequally, since index funds hold one class or hold them in different weights. That pushes one class's close away from its day VWAP while the other is untouched. The difference between the two classes' close-to-VWAP gaps is pure closing pressure, with company news removed, and it reverts.
- **Origin:** new. The class-difference form of the old close-against-VWAP reversal.
- **Type · horizon:** relative value · days
- **Inputs:** `close`, `vwap` of both lines on `d` (same-session comparison).
- **Construction:**
  1. `cv = ln(close / vwap)` for each line on `d`; `D = cv_A − cv_B`.
  2. Score_A = `−D / sd_63(D)`; Score_B = `+D / sd_63(D)`.
- **Variants:** sum of `D` over 3 sessions; only on the third Friday of March, June, September and December and on the last session of each month. Expect weak on bars to `d`, since a day passes before the trade.
- **Predictions:** positive and small; strongest after index rebalance days. Doubt it if nothing is left after the one-day skip.
- **Closest known factor / old idea:** `rev_close_vwap` (1.28), `clv_5d` (1.53). The class difference removes company news entirely.
- **Priority:** C.

#### PA55 · `stat_twins` — near-identical securities found from prices
- **Thesis:** A few securities outside the share-class map are near-identical claims: a parent and its listed subsidiary, tracking stocks, a company that is mostly a stake in another, or near-duplicate businesses. Their correlation is so high that the spread is almost pure noise, which liquidity providers are paid to absorb.
- **Origin:** new for this library. Related: Mitchell, Pulvino & Stafford (2002), Lamont & Thaler (2003) (both from memory).
- **Type · horizon:** relative value · days
- **Inputs:** `x`, `logp` to `d`.
- **Construction:** every 21 sessions:
  1. Pairs with a 126-session daily return correlation of at least 0.90 and a correlation of 5-session sums of at least 0.92; different `cik`; both `member`; neither PIN.
  2. `β` = 126-session OLS slope of `x_i` on `x_j`; keep pairs with β in [0.5, 2].
  3. Spread = cumulative `(x_i − β·x_j)` over 63 sessions, demeaned; `z = spread_d / sd_63(spread)`.
  4. Score_i = `−z`, Score_j = `+z`; a stock with several twins takes the mean.
- **Variants:** thresholds 0.85, 0.90, 0.95; windows 21 or 63; `[VW]`. Expect 0.90 with 63 sessions.
- **Predictions:** positive; perhaps 20-60 pairs in the top 2,000, so a small book. Doubt it if most pairs found are stock-for-stock merger pairs (those belong to PA56).
- **Closest known factor / old idea:** `rx_stat_coint` requires the same `sic2` and correlation of only 0.5; this isolates the extreme tail.
- **Priority:** B.

#### PA56 · `price_detected_deal_spread` — the merger-arbitrage premium, found from prices alone
- **Thesis:** After a takeover is announced, the target trades below the offer by more than deal-break risk justifies (the merger-arbitrage premium). A deal can be recognised from prices: a jump on huge volume, then collapsed volatility and near-zero beta (cash deal), or near-perfect correlation with one other stock (stock deal).
- **Origin:** Mitchell & Pulvino (2001) (from memory); the price-only detection is new.
- **Type · horizon:** event-driven · 1-3 months
- **Inputs:** `x`, `dv`, `logp` to `d`.
- **Construction:**
  1. *Cash-like:* the PIN flag. Score = +1 from session 13 after the jump until the flag ends.
  2. *Stock-like:* after a day with `x_i ≥ 0.095` on at least 3 times median `dv`, find a stock *j* that moved at least 2 standard deviations the same day and whose return correlation with *i* over sessions 3-22 after the jump is at least 0.95. While the 20-session correlation stays above 0.9: Score_i = +1, Score_j = −1.
  3. All other stocks: NaN (PIN names are NaN in every other block).
- **Variants:** cash only; stock only; weight the cash score by the discount to the post-jump high, `max of logp since the jump − logp_d`; start at session 6 instead of 13. Expect cash only.
- **Predictions:** a steady positive return with rare large losses (broken deals), little related to the market. Neutralising to volatility and beta will distort it, since pinned names are extreme on both; evaluate it un-neutralised as well. Doubt it if detection is imprecise (check a sample of flags against filings).
- **Closest known factor / old idea:** none on price data; deal ideas in the filings cluster.
- **Priority:** C as an alpha. The PIN flag itself is high-value as a guard (PA90).

---

## D. Lead-lag

**Timing note for the whole section.** The old one-day lead-lag alphas (`rx_stat_lagbeta_ind` 1.45, `rx_stat_lagbeta_peer` 0.99, `rx_stat_lagbeta_mkt` 0.61, `rx_stat_ll_sic` 1.02) used the same close for signal and trade. On bars to `d` the leader's move on `d` is followed by a full session before the trade. So each block states (i) a plain version on bars to `d`, which measures what is left after one session, and (ii) a version using ON-t or the 15:30 snapshot. If only (ii) works, the idea depends on the snapshot.

#### PA57 · `ll_big_small_ind` — industry leaders to small followers
- **Thesis:** Industry news is priced first in the large, closely followed names and reaches small names in the same industry days later.
- **Origin:** Hou (2007); Lo & MacKinlay (1990) (both catalogue B1). Listed in the old catalogue; no old alpha tested this form.
- **Type · horizon:** lead-lag · days
- **Inputs:** `x`, `x_on`, `dv`, `sic2` to `d`; ON-t.
- **Construction:** within each `sic2` with at least 8 members of `U`:
  1. Leaders: the top 30% by 63-session mean `dv`.
  2. `Lead_d` = `dv`-weighted mean of the leaders' `e^mkt` on `d`; `Lead_on,t` = the same for today's overnight residual, `x_on[t] − β·mkt_on[t]`.
  3. `γ_i`: for non-leaders, the 252-session slope of `e^mkt_i,τ` on `Lead_τ−1`, controlling for `Lead_τ` (as `lag_beta_signal`); shrunk halfway to the industry median.
  4. Score = `γ_i·(Lead_d + Lead_on,t) / σ_i` for non-leaders; NaN for leaders.
- **Variants:** `Lead` as an exponentially weighted mean with half-life 2; leaders by market cap (allowed for sizing); followers in tier `S` only; γ = 1; γ estimated with matched lags (slope on `Lead_τ−2`) for the version without ON-t; 15:30 snapshot. Expect ON-t included, followers in `S`.
- **Predictions:** positive in `S`, gone within 3 sessions. Doubt it if neither the plain nor the ON-t version has any IC.
- **Closest known factor / old idea:** `rx_stat_lagbeta_ind` (industry mean, all names). Here: leaders by size, small followers, and an overnight leg.
- **Priority:** A.

#### PA58 · `ll_turnover_cluster` — actively traded cluster members lead thinly traded ones
- **Thesis:** Among related stocks, the actively traded ones adjust to common news first and the thinly traded ones follow. With statistical clusters the common news is specific and the follower set is tight.
- **Origin:** Chordia & Swaminathan (2000) (catalogue B2).
- **Type · horizon:** lead-lag · days
- **Inputs:** `x`, `trades` to `d`.
- **Construction:** within each cluster:
  1. Activity = 63-session mean `trades`. Leaders: top third; followers: bottom third.
  2. `L_d` = mean of the leaders' `e^mkt`.
  3. `ρ_i` = 252-session correlation of `e^mkt_i` with the cluster's leave-one-out mean.
  4. Score = `ρ_i·EMA(L, half-life 2)_d / σ(L)`: full weight for followers, half for the middle third, NaN for leaders.
- **Variants:** half-life 1, 2, 5; activity by `dv`; all names scored, scaled by the rank of (cluster median activity − own); a weekly form (leaders' 5-session return, held 5 sessions). Expect half-life 2.
- **Predictions:** positive in `S`. Doubt it if the followers' response is entirely on the same day.
- **Closest known factor / old idea:** `rx_stat_attn_rev1` (0.95; one day, top-10 peers, both legs). This is the cluster-level catch-up leg over several days.
- **Priority:** B.

#### PA59 · `ll_overnight_peer_gap` — peers gapped at the open and the stock didn't
- **Thesis:** Overnight news moves a stock's peers at the open. The stock's own open reflects it only partly when its opening auction is thin or nobody connects the news to it. By 15:30 some of the catch-up has happened, but for slow names not all; the rest arrives over the next sessions.
- **Origin:** new. Uses today's open, which the old one-day signals did not.
- **Type · horizon:** lead-lag · days
- **Inputs:** `x_on[t]` for the stock, its peers and ETFs (ON-t, known from the open); betas and peers from bars to `d`.
- **Construction:**
  1. `g_j = x_on,j[t] − β_j·mkt_on[t]` for every stock.
  2. `G_peer` = correlation-weighted mean of `g_j` over `P_10(i)`.
  3. `b_i` = 252-session slope of the stock's overnight residual on its peers' overnight residual (same-day), clipped to [0, 2].
  4. Score = `(b_i·G_peer − g_i) / σ_on,i`, with `σ_on,i` the 63-session standard deviation of `g_i`.
- **Variants:** the gap of the sector ETF `e*(i)` in place of the peers; leaders only (PA57) as peers; the two legs separately (`+b·G_peer` and `−g_i`); the 15:30 version, `b·(peers' return from close d to 15:30) − own`, which is what is still unfinished at the trade. Expect 15:30 > leaders only > plain.
- **Predictions:** positive for 1-2 sessions; stronger in `S` and for names with few trades. Doubt it if the plain version has no IC *and* the 15:30 version has none either.
- **Closest known factor / old idea:** `rx_stat_lagbeta_peer` (0.99), `dx_unfilled_gap_drift` (0.14; own gap only).
- **Priority:** A. A legitimate same-day input the library hasn't used.

#### PA60 · `ll_dimson_multilag` — the catch-up still due after several days
- **Thesis:** Slow-adjusting stocks respond to market, industry and cluster moves over several days, not one. Their distributed-lag betas, times the aggregate's recent moves, give the catch-up still due, including the part that remains after a one-day skip.
- **Origin:** adapted from Dimson (1979) (from memory) and Hou & Moskowitz (2005) (checked). Extends the old `rx_stat_lagbeta_*` (one lag, same close).
- **Type · horizon:** lead-lag · days
- **Inputs:** `x` for stocks and ETFs to `d`; 15:30 variant.
- **Construction:** for an aggregate `A` (one of: `mkt`; `ind_i`; `cl_i(x)`; the ETF `e*(i)`):
  1. Per stock, 252-session OLS refitted every 5 sessions, matched lags: `x_i,τ = a + b0·A_τ + Σ_{k=2..4} b_k·A_τ−k + u`.
  2. Shrink each `b_k` halfway to its median over stocks in the same tier and `sic2`.
  3. `f_A = Σ_{k=2..4} b_k·A_{t+1−k}` (uses `A` on `d`, `d−1`, `d−2`).
  4. Score = `(f_ind + f_cl) / σ_i`, each aggregate taken net of `mkt`.
- **Variants:** each aggregate alone; lag 1 added, using the 15:30 snapshot return of the aggregate; a shortcut, `(β_5 − β_1)·Σ3 A`, with `β_5` the beta on 5-session sums and `β_1` the daily beta; the ETF aggregate. Expect industry plus cluster, with the 15:30 lag.
- **Predictions:** positive; far stronger in `S` than `L`. Doubt it if lags 2-4 are zero out of sample: then the old 1.45 was all first-day and depends on same-close timing.
- **Closest known factor / old idea:** `rx_stat_lagbeta_ind`, `_peer`, `_mkt`; `dx_delay_gated_catchup` (0.52).
- **Priority:** A. It tests whether the library's best lead-lag result survives the timing.

#### PA61 · `ll_delay_premium` — the premium for slow price adjustment
- **Thesis:** Stocks that respond slowly to market news are neglected: few investors hold or follow them, and they must offer a higher return to be held. Delay is a slow characteristic that earns a premium.
- **Origin:** Hou & Moskowitz (2005) (checked).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `x` to `d`.
- **Construction:**
  1. Weekly returns: non-overlapping 5-session sums of `x`, over 3 years (at least 100 weeks). `M` = the same for `mkt`.
  2. Regress `R_i,w = a + b0·M_w + Σ_{k=1..4} b_k·M_w−k`.
  3. `D1 = 1 − R²(restricted to b_1..4 = 0) / R²(unrestricted)`.
  4. Score = `D1`, with the cross-sectional effect of log 63-session `dv` and 63-session volatility regressed out.
- **Variants:** daily version (lags 1-5 over 252 sessions); delay to the industry or cluster instead of the market; without the residualisation. Expect weekly, residualised.
- **Predictions:** positive at 3-12 months, concentrated in `S`. It should predict returns modestly and load on size and illiquidity. Doubt it if the residualised version is zero.
- **Closest known factor / old idea:** size, illiquidity. Also a conditioner (PA97).
- **Priority:** C.

#### PA62 · `ll_hermitian_clusters` — groups that lead other groups
- **Thesis:** Lead-lag is a flow of information through a directed network. Clustering the directed network finds groups that reliably lead other groups, a structure that top-k leader lists and industry codes miss, and group-level leads are much less noisy than pair-level ones.
- **Origin:** Bennett, Cucuringu & Reinert (2022) (catalogue B3). The old `rx_stat_ll_sic` took each stock's top-5 leaders inside its `sic2`; it didn't cluster.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `x` to `d`.
- **Construction:** every 21 sessions on 252 sessions of `e^pca`:
  1. `Lg_ij = corr(e_i,τ, e_j,τ−1)`; skew matrix `S = Lg − Lg'`.
  2. Hermitian matrix `H = i·S`. Take the eigenvectors of its 10 largest-magnitude eigenvalues; stack real and imaginary parts; k-means into G = 20 groups.
  3. Flow `F_ab` = mean of `S_ij` over *i* in *a*, *j* in *b* (positive: *b* leads *a*).
  4. For group *a*, its leaders are the up-to-3 groups with the largest positive `F_ab`; weights proportional to `F_ab`.
  5. Score_i (for *i* in *a*) = weighted mean over those groups of `EMA(group mean e^pca, half-life 2)_d`, divided by the 63-session standard deviation of that quantity.
- **Variants:** G = 10, 20, 40; the lead-lag measure: lag-1 correlation skew, signed area of the two cumulative paths (Lévy area), or a dynamic-time-warping lag; half-life 1, 2, 5; raw returns in place of residuals. Expect G = 20 with the correlation skew.
- **Predictions:** positive and small (the paper reports a Sharpe near 0.6 on liquid names); better in `S`. Doubt it if the group structure doesn't persist between rebuilds: the sign of `F_ab` flips, or consecutive clusterings have almost no overlap.
- **Closest known factor / old idea:** `rx_stat_ll_sic` (1.02).
- **Priority:** B.

#### PA63 · `ll_sparse_leaders` — each stock's few statistically significant leaders
- **Thesis:** Any firm can lead a handful of others when it sits at the centre of news that matters to them. Such links are sparse, short-lived and not confined to an industry or a size class. Selecting each stock's few significant leaders from a wide candidate set finds them as they appear.
- **Origin:** Scherbina & Schlusche (2020) (checked; weekly returns, pairwise Granger regressions); Chinco, Clark-Joseph & Ye (2019) (catalogue B14; LASSO at one minute).
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `x`, `dv` to `d`.
- **Construction:** every 5 sessions:
  1. `W` = 5-session sums of `e^mkt`. Estimation sample: 52 non-overlapping weeks ending `d`.
  2. Candidates for follower *i*: the 300 highest-`dv` names, its `sic2`, and `P_20(i)`.
  3. For each candidate *j*: regress `W_i,w = a + c·W_i,w−1 + g_j·W_j,w−1`. Keep *j* if `|t(g_j)| ≥ 2.5`.
  4. Score = `mean over kept j of (0.5·g_j·W_j,d) / (σ_i·√5)`, where `W_j,d` is the latest 5 sessions. No kept leaders: 0.
- **Variants:** threshold 2, 2.5, 3; positive `g` only; leaders outside the stock's `sic2` only; a daily LASSO form (126 sessions, lagged daily `e^mkt` of the candidates, penalty by BIC, refitted weekly, matched lags). Expect the weekly form at 2.5.
- **Predictions:** positive over the next week; stronger in `S`; a large share of leaders sit outside the follower's industry. Doubt it if the number of leaders kept is close to what chance gives (about 1% of candidates at 2.5) and the out-of-sample IC is zero.
- **Closest known factor / old idea:** `rx_stat_ll_sic` (leaders by raw lagged correlation, inside `sic2`).
- **Priority:** B.

#### PA64 · `ll_cross_industry_exposure` — news from industries a stock is exposed to but not classified in
- **Thesis:** Many firms depend on industries other than the one their SIC code names: suppliers, customers, second segments. News about industry J reaches J's own members fast and outside firms exposed to J slowly. Returns reveal the exposure and the lag gives the signal. It differs across stocks inside an industry, so industry neutralisation doesn't remove it.
- **Origin:** adapted from Cohen & Lou (2012) and Menzly & Ozbas (2010) (both catalogue), with exposures estimated from returns.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `x`, `sic2` to `d`.
- **Construction:** every 21 sessions:
  1. `I_J` = equal-weighted mean of `e^mkt` over each `sic2` with at least 10 names.
  2. For stock *i* in industry J0: non-negative LASSO of weekly sums of `e^ind_i` on weekly sums of `I_J`, J ≠ J0, over 156 weeks; keep at most 4 industries, each with weight at least 0.1.
  3. Score = `Σ_J w_iJ·Σ21 I_J,d / (σ_i·√21)`.
- **Variants:** signal over 5 or 21 sessions; signed weights (input-cost industries can enter negatively); 104 or 156 weeks. Expect 21 sessions, non-negative.
- **Predictions:** positive at 1-4 weeks; stronger in `S` and for names where outside industries explain more. Doubt it if the selected industries change at more than half of rebuilds.
- **Closest known factor / old idea:** `rx_sim_pc_other126` (0.81, from segments and graphs). Here the exposure comes from prices.
- **Priority:** B.

#### PA65 · `ll_shock_propagation` — after a cluster-mate's jump
- **Thesis:** Cross-stock predictability concentrates around large news shocks. When a stock has an extreme residual move on heavy volume, its cluster-mates adjust only partly that day. How they respond is best learned from past shock days alone, since correlation on ordinary days mixes in flow co-movement.
- **Origin:** catalogue B14 (after Chinco et al. 2019). The old versions ran on text, news and ownership graphs (0.28-0.74), not on price-learned clusters with shock-day betas.
- **Type · horizon:** event-driven · days
- **Inputs:** `x`, `x_on`, `dv` to `d`; ON-t in one variant.
- **Construction:**
  1. Shock: stock *j* has a JUMP day τ (on `e^pca`).
  2. Linked stocks: `C(j)` and every *i* with *j* in `P_10(i)`.
  3. Shock beta `b_ij`: over *j*'s shock days in the past 756 sessions (at least 3), the mean of `(e_i,τ + e_i,τ+1) / e_j,τ`, clipped to [−1, 1]. Fewer than 3: half the ordinary 252-session residual beta.
  4. For each shock with τ in {d, d−1, d−2}: `due = b_ij·e_j,τ − Σ_{τ..d} e_i`.
  5. Score_i = `Σ over shocks of w(d − τ)·due / σ_e,i`, with w = 1, 0.6, 0.3. Skip a shock if *i* has its own JUMP on τ.
- **Variants:** links from co-jumps (pairs that had JUMP days together at least 3 times in 756 sessions); overnight shocks seen today (peers whose overnight residual at today's open exceeds 4 standard deviations, ON-t); without subtracting the realised response; up and down shocks separately. Expect ON-t shocks with the realised response subtracted.
- **Predictions:** positive at 1-3 sessions; stronger in `S`. Doubt it if the whole response is on the shock day.
- **Closest known factor / old idea:** `rx_event_shock_tnic3_gap1` (0.28), `rx_event_shock_newsbz_1` (0.54), `rx_event_shock_own13f_5` (0.74).
- **Priority:** B.

#### PA66 · `ll_volume_weighted_peer` — only peers' heavy-volume moves lead
- **Thesis:** A peer's move on abnormal volume is news; a peer's move on normal volume is noise. A follower should lag only the informative moves, so weighting peers' returns by their volume shock sharpens peer lead-lag.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `x`, `dv` to `d`.
- **Construction:**
  1. `vs_j = clip(ln(dv_j,d / 63-session median dv_j), 0, 2)`.
  2. `PeerInfo_d = Σ_j w_ij·vs_j·e^pca_j,d / Σ_j w_ij·vs_j` over `P_10(i)`; zero if the denominator is below 0.2.
  3. `γ_i` = the lag sensitivity of `rx_stat_lagbeta_peer` (252-session slope of own return on the lagged peer mean), shrunk halfway to the cross-sectional median.
  4. Score = `γ_i·EMA(PeerInfo, half-life 2)_d / σ_e,i`.
- **Variants:** weights `vs_j` against equal weights (the control); 1 session, half-life 2, or a 5-session sum; `trades` in place of `dv`; minus the stock's own residual over the same days. Expect half-life 2.
- **Predictions:** the volume-weighted IC exceeds the equal-weighted one. Doubt it if they are equal.
- **Closest known factor / old idea:** `rx_stat_lagbeta_peer` (0.99).
- **Priority:** B.

#### PA67 · `ll_peer_clock_split` — peers' overnight moves lead, their intraday moves don't
- **Thesis:** Peers' overnight returns are news, and news travels to related stocks slowly. Peers' intraday returns contain flow that has no reason to travel. So the peers' overnight leg should lead the stock and the intraday leg much less.
- **Origin:** new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `x_on`, `x_id` to `d`; ON-t.
- **Construction:**
  1. `On_n` = weighted mean over `P_10(i)` of the sum of overnight residuals over the last n overnight periods, including today's (ON-t). `Id_n` = the same for intraday residuals over n sessions to `d`. Residuals as in PA7.
  2. Regress each across stocks on the stock's own `Σ_n x` and keep the residuals `On*`, `Id*`.
  3. Score = `ρ_i·On*_n`, n = 5, with `ρ_i` the 252-session correlation of `e^pca_i` with its peer mean.
- **Variants:** overnight only; intraday only; overnight minus intraday; n = 1, 5, 10. Expect overnight only with n = 5.
- **Predictions:** IC(overnight leg) > IC(intraday leg) ≥ 0. Doubt it if the order is reversed.
- **Closest known factor / old idea:** `rx_stat_lagbeta_peer`; `mom_on_12m` (−0.09) for the stock's own overnight return.
- **Priority:** B.

#### PA68 · `ll_sign_asym` — good news and bad news travel at different speeds
- **Thesis:** The diffusion of common news depends on its sign. The published evidence disagrees on which sign is slower (good news in McQueen, Pinegar & Thorley; bad news in Hou). Whichever holds in 2012-2023, splitting leaders' moves by sign should strengthen lead-lag signals.
- **Origin:** McQueen, Pinegar & Thorley (1996) (checked); Hou (2007) (catalogue).
- **Type · horizon:** lead-lag · days
- **Inputs:** `x`, `x_on`, `dv`, `sic2` to `d`; ON-t.
- **Construction:**
  1. `Lead` from PA57 (industry leaders, `Lead_d + Lead_on,t`), and the same with the cluster mean as leader.
  2. `Lead⁺ = max(Lead, 0)`, `Lead⁻ = min(Lead, 0)`.
  3. Two fixed scores for non-leaders: `up = γ_i·Lead⁺ / σ_i` and `down = γ_i·Lead⁻ / σ_i`, γ as in PA57.
- **Variants:** `up` alone; `down` alone; the two combined with coefficients from a pooled regression re-estimated each quarter on an expanding window from 2006 (matched lags); conditional on the market state (PA95). Written before any data: I expect `down` to be stronger in tier `S`, because bad news about small firms has no promoter and shorting them is costly.
- **Predictions:** `down` beats `up` in `S`; little difference in `L`. Doubt it if the two are equal.
- **Closest known factor / old idea:** `rx_stat_lagbeta_ind`.
- **Priority:** C.

#### PA69 · `ll_friday_inattention` — slower diffusion of what happens on Fridays
- **Thesis:** Investors pay less attention on Fridays and before holidays. Peer news that arrives then is under-processed, so cross-stock catch-up after a Friday is larger and slower than after a mid-week day.
- **Origin:** adapted from DellaVigna & Pollet (2009), who studied Friday earnings announcements (from memory); the cross-stock form is new.
- **Type · horizon:** lead-lag · days
- **Inputs:** `x`, `x_on`, calendar, to `d`; ON-t.
- **Construction:**
  1. `A` = the aggregate of PA60 (industry and cluster leave-one-out means, net of `mkt`) on the last session before a weekend or holiday, plus its overnight move into the next open (ON-t).
  2. `γ_i` = 252-session slope of `e^mkt_i,τ` on `A_τ−1`, shrunk as in PA57.
  3. Score = `γ_i·A / σ_i` on the first two sessions after the weekend or holiday; zero on other days.
- **Variants:** the same construction on every weekday (the control); weekends only or holidays only; one or two sessions. Expect weekends, two sessions.
- **Predictions:** the IC on Mondays exceeds the average IC of the same signal on other weekdays. Doubt it if there is no weekday pattern.
- **Closest known factor / old idea:** `rx_stat_lagbeta_ind`; `dx_weekday_seasonality` for stock-level weekday effects.
- **Priority:** C.

#### PA70 · `ll_cluster_breadth_highs` — a cluster breaking to new highs
- **Thesis:** When many members of a stock's statistical cluster break to new one-year highs, the theme is being re-rated. Members that haven't broken out follow as investors look for the names left in the theme.
- **Origin:** new. A price event travelling along price-learned links; the high is from George & Hwang (2004) (from memory).
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `logp` to `d`.
- **Construction:**
  1. `hi_j = 1` if, in the last 21 sessions, `logp_j` reached a new maximum over the preceding 252 sessions; `lo_j` likewise for a minimum.
  2. `Breadth_i = cl_i(hi − lo)`.
  3. Score = `Breadth_i`, with the stock's own 12-1 momentum and its own distance from its 252-session high regressed out across stocks.
- **Variants:** event window 21 or 63; high over 126 or 252; `P_10` in place of the cluster; `sic2` (the control). Expect the cluster with 21 and 252.
- **Predictions:** positive at 1-3 months. Doubt it if nothing remains once cluster momentum (PA71) is also controlled for.
- **Closest known factor / old idea:** `dx_hi52_cross_event` (0.66; the stock's own cross), `rx_stat_peer_mom` (0.79).
- **Priority:** C.

#### PA71 · `ll_cluster_mom_weeks` — the cluster's last few weeks, for members that haven't moved
- **Thesis:** The return of a stock's statistical cluster over the past 1-4 weeks spreads to members that haven't moved yet. Clusters cut across SIC codes, so industry neutralisation doesn't remove this, and the old peer momentum was only tried at 12-1.
- **Origin:** adapted from Moskowitz & Grinblatt (1999), one-month industry momentum (from memory), and the peer leg of Chen et al. (2019) (catalogue).
- **Type · horizon:** momentum · weeks
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `CM_n = cl_i(Σ_n e^mkt)`.
  2. Score = `CM_n`, with the stock's own `Σ_n e^mkt` and the `sic2` mean of `Σ_n e^mkt` regressed out across stocks. n = 21.
- **Variants:** n = 5, 10, 21; skip the last session; `P_10` in place of the cluster; only cluster members outside the stock's `sic2`. Expect n = 21.
- **Predictions:** positive at 1-4 weeks. The old `mom_ind_1m` was −0.12 after industry neutralisation; if this is also zero or negative, themes revert, which bears on the sign in PA5.
- **Closest known factor / old idea:** `rx_stat_peer_mom` (0.79), `mom_ind_1m` (−0.12).
- **Priority:** B.

#### PA72 · `ll_two_hop` — peers of peers
- **Thesis:** News reaches a stock's direct peers first and the peers of those peers later. The second-degree neighbours' returns, net of the first-degree ones, carry information the direct peer signal misses, because fewer investors watch the indirect link.
- **Origin:** old L6 (proposed for other graphs; not among the tested ideas). Here on the price-learned graph.
- **Type · horizon:** lead-lag · weeks
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `A` = the row-normalised weight matrix of `P_10`. `v = Σ5 e^pca / (σ_e·√5)`.
  2. `H1 = A·v`. `H2 = A²·v`, after zeroing in `A²` the diagonal and the entries of direct peers and renormalising rows.
  3. Score = `H2`, with `H1` and `v` regressed out across stocks.
- **Variants:** `v` over 1, 5, 21 sessions; 5 or 10 peers; a third hop. Expect 5 sessions.
- **Predictions:** positive and small. Doubt it if it is zero after the `H1` control.
- **Closest known factor / old idea:** `rx_stat_lagbeta_peer`, `rx_stat_peer_mom`.
- **Priority:** C.

#### PA73 · `graph_diffusion_gap` — out of line with the whole neighbourhood
- **Thesis:** Treat recent residual returns as a signal on the peer graph. The smooth part, shared with neighbours at every distance, is information. The rough part, a stock out of line with its whole neighbourhood, is noise that reverts. Graph smoothing extends the peer spread from one hop to the whole network.
- **Origin:** new. Uses Laplacian smoothing from graph signal processing.
- **Type · horizon:** relative value · days
- **Inputs:** `x` to `d`.
- **Construction:**
  1. Weights `W_ij = max(ρ_ij, 0)` where *j* is in `P_10(i)` or *i* is in `P_10(j)`; symmetric. Degree matrix `Dg`. Normalised Laplacian `Lp = I − Dg^(−1/2)·W·Dg^(−1/2)`.
  2. `v = Σ5 e^pca / (σ_e·√5)`.
  3. Smooth part `sm = (I + 2·Lp)⁻¹·v`.
  4. Score = `−(v − sm)`.
- **Variants:** smoothing strength 1, 2, 5; `v` over 1, 5, 10 sessions; add `+0.5·sm` (a diffusion leg); heat kernel `exp(−τ·Lp)` in place of the inverse. Expect strength 2 over 5 sessions.
- **Predictions:** positive, with an IC at least that of the one-hop spread (PA25b) and lower turnover. Doubt it if its correlation with the one-hop spread exceeds 0.97.
- **Closest known factor / old idea:** `rx_stat_pcpeer_rev1`.
- **Priority:** B.

#### PA74 · `dual_clock_clusters` — news peers and flow peers
- **Thesis:** Stocks are linked in two ways: by shared news, which shows in overnight returns, when news arrives and little trades; and by shared trading flows, which show in intraday returns. A gap against news peers is unfinished information and closes by catch-up. A move shared with flow peers is pressure and reverts.
- **Origin:** new.
- **Type · horizon:** relative value · days
- **Inputs:** `x_on`, `x_id` to `d`; ON-t.
- **Construction:** every 21 sessions:
  1. `ρ_on` = 252-session correlation of overnight residuals (`x_on − β·mkt_on`); `ρ_id` = the same for intraday residuals.
  2. News peers `Nw_10(i)`: top 10 by `ρ_on`. Flow peers `Fl_10(i)`: top 10 by `ρ_id − ρ_on`.
  3. Catch-up leg: `K = [mean over Nw of Σ3 overnight residuals (including ON-t)] − [own Σ3 overnight residuals]`, divided by its 63-session standard deviation.
  4. Pressure leg: `Q = mean over Fl of Σ3 intraday residuals`, with the same sign as the stock's own `Σ3` intraday residual; else zero; divided by its 63-session standard deviation.
  5. Score = `K − 0.5·Q`.
- **Variants:** each leg alone; 1, 3, 5 sessions; flow peers by `ρ_id` alone. Expect each leg informative alone.
- **Predictions:** both legs positive; the pressure leg stronger in `L` (basket trading) and the catch-up leg in `S`. Doubt it if the two peer sets overlap by more than 70%.
- **Closest known factor / old idea:** `rx_stat_pcpeer_rev1`, PA48.
- **Priority:** B.


---

## E. Structure, flows and the calendar

#### PA75 · `periphery_premium` — stocks at the edge of the correlation network
- **Thesis:** Stocks at the periphery of the residual-correlation network share little with any other stock. They are hard to hedge and neglected, so they should offer a higher return; central stocks are the crowded hedging and basket instruments.
- **Origin:** Pozzi, Di Matteo & Aste (2013) (checked; their claim is about portfolio risk and diversification, and the return prediction is my extension).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `x` to `d`.
- **Construction:** every 21 sessions:
  1. Graph: an edge from each stock to its `P_10`, made symmetric, weights `|ρ|`.
  2. Centrality = eigenvector centrality of that graph.
  3. Score = minus the cross-sectional rank of the centrality, averaged over the last 3 rebuilds.
- **Variants:** eigenvector centrality; degree and closeness in the minimum spanning tree (as in the paper); mean `|ρ|` to all names; raw-return correlations (a control: that is close to beta and R²). Expect eigenvector centrality on residuals.
- **Predictions:** positive, small, slow. The sign is uncertain against the low-risk family: peripheral stocks have a high idiosyncratic share, and `ivol` (−) scored 0.94. Doubt it if nothing remains after volatility neutralisation.
- **Closest known factor / old idea:** `ivol`, `dx_bac_smax` (betting against correlation, 0.22).
- **Priority:** C.

#### PA76 · `comove_shift_flow` — a run-up that came with new co-movement
- **Thesis:** A stock that starts co-moving much more with a basket (its ETF, a size or style index) with no change in its business has been adopted by a new class of investors or products. The run-up that came with adoption is demand pressure and fades over months.
- **Origin:** adapted from Barberis, Shleifer & Wurgler (2005) (from memory) and Greenwood (2008) (checked).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `x` for stocks and ETFs to `d`.
- **Construction:**
  1. `R²_S` = R² of the 63-session regression of `x_i` on SPY, `e*(i)`, IWM and IWF. `R²_L` = the same over the 252 sessions ending `d−63`.
  2. `ΔR² = R²_S − R²_L`, minus its cross-sectional mean (the market-wide correlation regime), z-scored.
  3. `run = Σ63 e^mkt / (σ_e·√63)`.
  4. Score = `−run·max(ΔR²_z, 0)`.
- **Variants:** windows 63 or 126; change in beta instead of R²; `−ΔR²_z` alone. Expect 63.
- **Predictions:** positive at 1-3 months, small. Doubt it if winners with rising co-movement continue (an index-inclusion drift).
- **Closest known factor / old idea:** `dx_auction_horizon_rev` (passive share, 0.81); PA11 is the short-horizon form.
- **Priority:** C.

#### PA77 · `etf_flow_beta_rev` — stocks pushed around on heavy ETF days
- **Thesis:** On days when a sector ETF trades unusually heavily relative to its constituents, the basket itself is what is being traded. Stocks that respond most on such days are pushed with the basket and partly revert against their industry peers.
- **Origin:** adapted from Ben-David, Franzoni & Moussawi (2018) (from memory); old A17, proposed, not tested.
- **Type · horizon:** reversal · days
- **Inputs:** `x`, `dv` for stocks and ETFs to `d`.
- **Construction:**
  1. `φ_d` = z-score over 252 sessions of `ln(dv of ETF e*(i) / Σ dv of the U stocks assigned to it)`.
  2. Per stock, 252-session regression: `x_i = a + b·x_E + δ·(x_E·max(φ, 0)) + u`. `δ_i` is the extra beta on flow days.
  3. Score = `−δ_i·Σ_{k<3} x_E,d−k·max(φ_d−k, 0)`, z-scored within `sic2`.
- **Variants:** 1, 3, 5 sessions; SPY for tier `L` and IWM for tier `S` as the basket; the rank of `δ_i` alone as a slow characteristic. Expect 3 sessions.
- **Predictions:** positive at 1-5 sessions, in `L`. Doubt it if `δ_i` doesn't persist from one year to the next.
- **Closest known factor / old idea:** `dx_auction_horizon_rev`; PA11.
- **Priority:** C.

#### PA78 · `cluster_migration_style` — moving into a favoured group
- **Thesis:** Investors allocate by category. When a stock starts trading like a different group, it inherits that group's flows: moving into a cluster that has been attracting capital brings buying, and moving into an out-of-favour cluster brings selling.
- **Origin:** adapted from Barberis & Shleifer (2003) and Boyer (2011) (both from memory).
- **Type · horizon:** momentum · 1-3 months
- **Inputs:** `x` to `d`.
- **Construction:** every 21 sessions:
  1. For each stock and each cluster `c` of the current rebuild: `a_long` = correlation of `e^pca_i` with the cluster's mean over the 189 sessions ending `d−63`; `a_short` = the same over the last 63 sessions (the stock left out of its own cluster's mean).
  2. `Δa_ic = a_short − a_long`.
  3. `Hot_c` = the cluster's mean `Σ126 e^mkt`, z-scored across clusters.
  4. Score_i = `Σ_c Δa_ic·Hot_c`.
- **Variants:** a discrete form (stocks whose nearest cluster by `a_short` differs from their assigned one, with a gain of at least 0.15: score = `Hot` of the new cluster minus `Hot` of the old); `Hot` over 63, 126, 252 sessions. Expect the continuous form with 126.
- **Predictions:** positive at 1-3 months. Doubt it if it is zero once the stock's own momentum is controlled for.
- **Closest known factor / old idea:** `rx_stat_peer_mom` (0.79).
- **Priority:** C.

#### PA79 · `within_cluster_mom` — momentum against the statistical cluster
- **Thesis:** Momentum that reflects firm-specific under-reaction should be measured against true substitutes. A stock's 6-12 month return relative to its statistical cluster removes theme and style drift that industry codes miss and leaves the part that continues.
- **Origin:** adapted from Jegadeesh & Titman (1993) and Blitz, Huij & Martens (2011) (both from memory).
- **Type · horizon:** momentum · 3-12 months
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `β_iC` = 252-session beta of `x_i` on `cl_i(x)`, using the current cluster and its members' return history.
  2. `Rel = Σ over sessions d−252..d−22 of (x_i − β_iC·cl_i(x))`.
  3. Score = `Rel / (sd of the daily difference · √231)`.
- **Variants:** 126-21 or 252-21; `sic2` in place of the cluster (the control); the `P_10` basket. Expect 252-21.
- **Predictions:** positive and modest; stronger in `S`. Doubt it if it is no better than `mom_resid` (0.47).
- **Closest known factor / old idea:** `mom_resid`, `mom_12_1` (0.52). On the border with PX-M; kept because the peer set is this focus's.
- **Priority:** C.

#### PA80 · `engine_consensus` — rich or cheap on every engine
- **Thesis:** Each residual engine (PCA, ETF, cluster, pairs, basket) mistakes some factor moves for mispricing. A stock that looks rich or cheap on all of them is mispriced with more confidence. One flagged only by the textbook PCA engine may simply be where every stat-arb book already sits.
- **Origin:** new.
- **Type · horizon:** relative value · weeks
- **Inputs:** the scores of PA1(d), PA6, PA25(b), PA26 and `pca_s`.
- **Construction:**
  1. z-score each of the five across `U` (a missing engine is left out for that stock; at least 3 needed).
  2. `Cons` = mean; `Dis` = standard deviation across engines.
  3. Score = `Cons·(1 − 0.5·rank_U(Dis))`.
- **Variants:** a sign vote (number of engines positive minus negative); a "non-textbook" score, the mean of the other four with `pca_s` regressed out; the engine with the smallest absolute z. Expect the mean with the agreement weight.
- **Predictions:** positive, with a higher IC per unit of turnover than any single engine. The non-textbook score is positive, more so in 2020-2023. Doubt it if there is no gain over a plain average.
- **Closest known factor / old idea:** `pca_s`. It is a composite; listed because the agreement and the non-textbook parts are theses in themselves.
- **Priority:** B.

#### PA81 · `resid_weekday_seasonality` — a stock's own weekday pattern, net of its group
- **Thesis:** Some stocks have recurring stock-specific flows on particular weekdays (payroll-plan purchases, systematic rebalancing schedules, option-related hedging), on top of market-wide weekday effects. Measuring the weekday pattern in residual returns isolates the stock's own flow calendar.
- **Origin:** adapted from Keloharju, Linnainmaa & Nyberg (2016) (from memory). The old `dx_weekday_seasonality` (1.40) used raw and demeaned returns.
- **Type · horizon:** seasonality · days
- **Inputs:** `x` to `d`.
- **Construction:**
  1. `g = e^pca`.
  2. For the weekday of the holding session *t+1*: `μ` = mean of `g` on that weekday over the past 104 weeks (at least 60 observations); `se` = its standard error.
  3. Score = `μ / se`.
- **Variants:** 52, 104, 260 weeks; `g = e^mkt − cl_i(e^mkt)`; the overnight and intraday residuals separately. Expect 104 weeks, cluster-relative.
- **Predictions:** positive at one session, and incremental to the old weekday seasonality. Doubt it if its correlation with the old signal exceeds 0.9.
- **Closest known factor / old idea:** `dx_weekday_seasonality`, `dx_weekday_seasonality_d_demean` (1.30).
- **Priority:** B.

#### PA82 · `rel_month_seasonality` — same-calendar-month performance against industry peers
- **Thesis:** A stock tends to repeat its same-calendar-month performance (fiscal calendar, seasonal demand, recurring flows). Measured against industry peers that share the season, what is left is firm-specific timing, such as fiscal year ends and recurring announcement months.
- **Origin:** Heston & Sadka (2008) (from memory); old `seasonality` (1.30).
- **Type · horizon:** seasonality · 1-3 months
- **Inputs:** `x`, `sic2` to `d`.
- **Construction:** for the calendar month M of the holding period:
  1. For each of the previous 10 years (at least 5): the stock's month-M sum of `x` minus the month-M sum of `ind_i`.
  2. Score = the mean of those, divided by their standard error. Applied from the last session of month M−1 to the second-to-last session of M.
- **Variants:** 5, 10, 15 years; relative to `mkt` (the control, which is the old idea); leaving out the most recent year. Expect 10 years.
- **Predictions:** positive, over a month. Doubt it if the industry-relative form loses most of the old result (seasonality would then be an industry effect).
- **Closest known factor / old idea:** `seasonality`, `dx_factor_seasonality` (1.11).
- **Priority:** C.

---

## Conditioners

These are not expected to predict returns alone. Each block says which signals it should strengthen or weaken. All use bars to `d`. Market-level conditioners are one number per day; stock-level ones are one per stock per day.

#### PA83 · `cs_resid_dispersion` — cross-sectional dispersion of residual returns
- **Thesis:** When stock-specific moves are large across the market, liquidity providers are stretched and are paid more to absorb pressure. Dispersion is a price-only gauge of that, where the literature uses the VIX.
- **Origin:** adapted from Nagel (2012) (catalogue A18).
- **Type · horizon:** conditioner · days
- **Inputs:** `x`.
- **Construction:** `disp_d` = cross-sectional standard deviation over `U` of `e^pca_d`, winsorised at the 1st and 99th percentiles. Conditioner = `EMA(disp, half-life 5)` divided by its 252-session median, in logs.
- **Variants:** half-life 1, 5, 21; dispersion of `e^mkt`; by tier.
- **Modulates:** strengthens every reversal and pairs signal (PA1-PA19, PA23-PA40, PA50-PA55); weakens momentum (PA21, PA79).
- **Closest known factor / old idea:** regime-scaled reversal (old A18).
- **Priority:** A.

#### PA84 · `avg_corr_regime` — level and change of average correlation
- **Thesis:** When correlations are high, a few factors drive everything: residuals are small but cleaner, and lead-lag from the market to slow stocks is stronger. A sharp *rise* in correlation marks deleveraging, when relative-value trades diverge before they converge.
- **Origin:** Pollet & Wilson (2010); Kritzman, Li, Page & Rigobon (2011), the absorption ratio (both from memory).
- **Type · horizon:** conditioner · weeks
- **Inputs:** `x`.
- **Construction:** (a) share of the 63-session correlation matrix's variance in the first eigenvalue; (b) the absorption ratio, the same for the top 15; (c) the 5-session change in (a) computed on 21-session windows.
- **Variants:** windows 21, 63, 126; by tier; within `sic2` only.
- **Modulates:** a high level strengthens PA57-PA60 and weakens the residual engines' size; a rising level warns against PA23-PA40 for a few days and strengthens them after.
- **Closest known factor / old idea:** none in the library as an alpha.
- **Priority:** B.

#### PA85 · `hedge_quality_r2` — how well a stock can be hedged
- **Thesis:** Arbitrage is cheap when a stock has close substitutes and costly when it doesn't. Mispricing against substitutes is corrected faster where the fit is good; "orphan" stocks can stay mispriced.
- **Origin:** Wurgler & Zhuravskaya (2002) (from memory).
- **Type · horizon:** conditioner · 1-3 months
- **Inputs:** `x`.
- **Construction:** per stock: (a) R² of the 252-session regression on the 15 PCA factors; (b) R² on `mkt` and the `P_5` mean; (c) the correlation with its single best peer.
- **Variants:** 126 or 252 sessions; rank within tier.
- **Modulates:** high values strengthen reversion signals (sections A-C); low values mark where momentum-type signals (PA41, PA45, PA79) should work.
- **Closest known factor / old idea:** idiosyncratic volatility; used inside PA41.
- **Priority:** A.

#### PA86 · `loading_instability` — how fast a stock's factor loadings and peers change
- **Thesis:** A stock whose loadings or peer set change a lot between rebuilds has a business or an investor base in flux. Its residuals are partly model error, so residual signals are less reliable.
- **Origin:** new.
- **Type · horizon:** conditioner · 1-3 months
- **Inputs:** `x`.
- **Construction:** (a) one minus the cosine similarity of the stock's loading vector on the top 15 PCs between consecutive rebuilds (after aligning the factor space by a Procrustes rotation); (b) one minus the Jaccard overlap of `P_10` between consecutive rebuilds; (c) whether the cluster changed. Average over the last 3 rebuilds.
- **Variants:** each measure alone; over 3 or 6 rebuilds.
- **Modulates:** high instability weakens sections A and B; it strengthens PA45 and PA78, which bet on change.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### PA87 · `ou_fit_quality` — speed and fit of the mean-reversion model
- **Thesis:** A residual that has reverted quickly and regularly in the recent past is more likely to do so again.
- **Origin:** Avellaneda & Lee (2010); Yeo & Papanicolaou (2017) (checked).
- **Type · horizon:** conditioner · weeks
- **Inputs:** `x`.
- **Construction:** from the 60-session fit on `e^pca`: the half-life, the AR(1) R², the validity flag, and the number of mean crossings of `X` in the window.
- **Variants:** 60 or 120 sessions; the same for `e^etf` and the cluster gap.
- **Modulates:** strengthens all OU-based scores (PA1, PA3, PA4, PA15, PA25).
- **Closest known factor / old idea:** the gate in `pca_s_fast`.
- **Priority:** B.

#### PA88 · `contrarian_pnl_state` — how liquidity providers have just done
- **Thesis:** After contrarian strategies lose sharply, liquidity providers cut risk, and the reward for providing liquidity rises for the days that follow. The recent profit of a canonical contrarian portfolio is a price-only gauge of that state.
- **Origin:** Khandani & Lo (2011) (catalogue); Nagel (2012).
- **Type · horizon:** conditioner · days
- **Inputs:** `x`.
- **Construction:** canonical portfolio: weights on day τ proportional to `−e^mkt_τ−1`, demeaned, unit gross, over `U`; daily return `c_τ`. Conditioner = `Σ5 c` divided by its 252-session standard deviation; and the drawdown of cumulative `c` from its 63-session high.
- **Variants:** 1, 5, 21 sessions; a 5-session-formation contrarian; by tier.
- **Modulates:** a large recent loss strengthens the reversal and pairs signals for the following 1-2 weeks, but warns of further divergence on the first days.
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### PA89 · `pair_stop_rate` — how many relationships are breaking
- **Thesis:** When an unusual share of pair and basket spreads blow through their stops, either relative-value capital is being withdrawn or the market's structure is changing. Either way, spreads formed on the past year are less trustworthy.
- **Origin:** new.
- **Type · horizon:** conditioner · weeks
- **Inputs:** `logp`.
- **Construction:** the share of PA23 pairs whose `|z|` exceeded 4 in the last 21 sessions, divided by its 504-session median; and the cross-sectional mean of `|z|`.
- **Variants:** 10 or 21 sessions; by `sic2`; by tier.
- **Modulates:** a high rate weakens the level-spread signals (PA23, PA26, PA27, PA29, PA31) and favours the adaptive ones (PA8, PA27, PA28).
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### PA90 · `deal_pin_flag` — the stock looks like a pending deal
- **Thesis:** A pinned stock's price is set by deal terms, not by its factors or peers. Its residual against any model is meaningless for reversion.
- **Origin:** new (price-only detection).
- **Type · horizon:** conditioner · 1-3 months
- **Inputs:** `x`, `dv`.
- **Construction:** the PIN flag of the shared definitions, plus the number of sessions since the jump and the ratio of post-jump to pre-jump volatility.
- **Variants:** jump threshold 8%, 10%, 15%; volatility ratio 0.25, 0.35, 0.5.
- **Modulates:** switches off every reversion, pairs and lead-lag signal for the stock, and removes it from other stocks' peer sets. Feeds PA56.
- **Closest known factor / old idea:** `dx_rev_pending_mask` (1.64, from filings and news).
- **Priority:** A. Costs little; every relative-value signal needs it.

#### PA91 · `jump_recency` — time since, and size of, the last jump
- **Thesis:** For some days after a large move on heavy volume, the stock is repricing news. Fading it then is the main way reversal loses.
- **Origin:** price-only form of old A7 (news against no-news reversal).
- **Type · horizon:** conditioner · days
- **Inputs:** `x`, `x_on`, `dv`.
- **Construction:** sessions since the last JUMP day; its size in standard deviations; the share of it earned overnight; the volume multiple.
- **Variants:** thresholds 3, 4, 5 standard deviations; volume multiple 2 or 3.
- **Modulates:** a recent jump weakens reversal and pairs signals (this is the `[exJ]` variant made continuous) and strengthens PA45 and PA65.
- **Closest known factor / old idea:** `dx_rev_material_mask` (2.41, the strongest old result, with real news).
- **Priority:** A.

#### PA92 · `inferred_earnings_window` — an earnings window guessed from past price behaviour
- **Thesis:** Earnings dates recur about every 63 sessions and leave a footprint: the session with the largest volume and absolute return of the quarter. A window predicted from past footprints lets price-only signals avoid, or target, the announcement.
- **Origin:** new. The proper version uses the earnings calendar (see cross-source ideas).
- **Type · horizon:** conditioner · days
- **Inputs:** `x`, `dv`.
- **Construction:** in each of the last 8 calendar quarters, find the session with the highest `|e^mkt|/σ_e + ln(dv / median dv)`. Take the median of its position counted in sessions from the quarter's start. Flag = within 3 sessions of that position in the current quarter, if the 8 positions have an interquartile range of at most 8 sessions.
- **Variants:** 3 or 5 sessions; 6 or 8 quarters.
- **Modulates:** inside the window, weakens reversal and pairs signals, and strengthens PA45 and PA65.
- **Closest known factor / old idea:** the earnings-date masks in the old library.
- **Priority:** C. A stopgap for a price-only test.

#### PA93 · `co_reversal_crowding` — are stat-arb books crowded?
- **Thesis:** If the stocks that a textbook reversal strategy is long (or short) co-move abnormally with one another, after factors are removed, many books hold the same positions. Crowded reversal trades earn less and unwind together.
- **Origin:** adapted from Lou & Polk (2022), comomentum (checked), applied to reversal portfolios.
- **Type · horizon:** conditioner · weeks
- **Inputs:** `x`.
- **Construction:** each day take the top and bottom deciles of `pca_s`. For each decile, the mean correlation, over the previous 21 sessions, of each member's `e^pca` with the mean `e^pca` of the rest of its decile. Conditioner = the average of the two deciles, minus the same statistic for random deciles of matched size.
- **Variants:** 10 or 21 sessions; deciles of PA1 or `rev_5d`; by tier.
- **Modulates:** high crowding weakens the textbook engines (`pca_s`, PA4) relative to the less standard ones (PA1, PA26, PA37, PA80's non-textbook score).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### PA94 · `cluster_tightness` — how good the stock's peer group is
- **Thesis:** Reversion to a group is only as reliable as the group. A tight, stable cluster is a better anchor than a loose one.
- **Origin:** new.
- **Type · horizon:** conditioner · 1-3 months
- **Inputs:** `x`, `sic2`.
- **Construction:** for `C(i)`: mean pairwise `e^pca` correlation; number of members; share of members outside the stock's `sic2`; the stock's own correlation with the cluster mean; the dispersion of the last 5 sessions' residual returns inside the cluster.
- **Variants:** the same for `P_10`.
- **Modulates:** tight clusters strengthen PA5, PA25, PA29, PA39, PA40; a high cross-industry share marks signals that survive industry neutralisation; high recent dispersion inside the cluster weakens reversion (stock-specific news is arriving).
- **Closest known factor / old idea:** none.
- **Priority:** B.

#### PA95 · `market_state_down` — after market declines
- **Thesis:** Liquidity supply falls after market declines, so the reward for providing it rises, and slow stocks lag more.
- **Origin:** Hameed, Kang & Viswanathan (2010) (checked).
- **Type · horizon:** conditioner · days
- **Inputs:** `x`.
- **Construction:** the 5- and 21-session `mkt` return in units of its 252-session standard deviation; a flag for below −1; the 63-session drawdown of cumulative `mkt`.
- **Variants:** SPY in place of `mkt`; by tier (`mkt` of `S`).
- **Modulates:** strengthens reversal and pairs signals (used inside PA10); strengthens the down leg of PA68.
- **Closest known factor / old idea:** regime-scaled reversal.
- **Priority:** B.

#### PA96 · `rebalance_calendar` — sessions when forced flows are large
- **Thesis:** Around month ends, quarter ends and index rebalance dates, a larger share of trading is mechanical. Relative dislocations are bigger and are corrected afterwards.
- **Origin:** Etula, Rinne, Suominen & Vaittinen (2020) on month-end liquidity needs (from memory); the old `dx_qend_window_dressing` (0.69).
- **Type · horizon:** conditioner · days
- **Inputs:** calendar only.
- **Construction:** flags for: the last 3 and first 3 sessions of a month; the same for a quarter; the third Friday of March, June, September and December and the session after; the last Friday of June and the session after.
- **Variants:** windows of 1, 3, 5 sessions.
- **Modulates:** strengthens PA11, PA50-PA54, PA77 and the reversal engines on the sessions after the flow.
- **Closest known factor / old idea:** `dx_dom_seasonality` (0.80), `dx_qend_window_dressing`.
- **Priority:** B.

#### PA97 · `delay_score` — how slowly the stock usually adjusts
- **Thesis:** Lead-lag signals pay only in stocks that are in fact slow. A stock's measured delay says how much of a leader's move is still to come.
- **Origin:** Hou & Moskowitz (2005) (checked).
- **Type · horizon:** conditioner · 1-3 months
- **Inputs:** `x`.
- **Construction:** `D1` from PA61 (weekly, 3 years), and a daily version (lags 1-5 over 252 sessions), each against the market, the industry and the cluster.
- **Variants:** as PA61.
- **Modulates:** strengthens all of section D; weakens section A (a slow stock's residual is partly a lag, not mispricing; PA40 separates the two).
- **Closest known factor / old idea:** the gate in `dx_delay_gated_catchup` (0.52).
- **Priority:** A.

#### PA98 · `liquidity_and_clock` — tier, activity and when the stock's variance arrives
- **Thesis:** Almost every thesis above predicts a different strength in the two halves of the universe and for more or less active stocks. Stocks whose variance arrives mostly overnight are news-driven; those whose variance arrives intraday are flow-driven.
- **Origin:** new as a conditioner; the old `dx_overnight_var_share` (0.18) tested the last item as an alpha.
- **Type · horizon:** conditioner · 1-3 months
- **Inputs:** `dv`, `trades`, `x_on`, `x_id`, universe rank.
- **Construction:** tier and rank; log 63-session mean `dv`; log 63-session mean `trades`; mean trade size `dv / trades`; the 21-over-252-session trend in each; the overnight share of variance, `var(x_on) / (var(x_on) + var(x_id))` over 252 sessions; sessions since the stock entered the universe.
- **Variants:** windows 63 or 252.
- **Modulates:** tier `S` and low activity strengthen sections B and D; a high overnight share weakens intraday-reversal legs (PA7, PA38) and strengthens the overnight lead-lag legs (PA59, PA67, PA74).
- **Closest known factor / old idea:** size, illiquidity.
- **Priority:** A.

---

## Cross-source ideas

Ideas that need a source outside the price card. Brief by design; a later agent works across sources.

1. **Event masks on every engine in sections A and B** (earnings calendar, news, filings). The old library's best results were reversals masked by material events (`dx_rev_material_mask` 2.41). Each residual engine here (PA1, PA3, PA5, PA15, PA25, PA26) should be re-run with the real mask in place of `[exJ]`.
2. **Pair divergence with and without news** (news). Fade a pair gap only when neither leg had news on the day it opened; follow it when one leg had firm-specific news. This is the direct test of Engelberg, Gao & Jagannathan (2009), for which PA32 uses age as a proxy.
3. **Share-class terms** (filings, share-class map). Economic rights per class, conversion rights and index eligibility would replace the price heuristics in PA50-PA54 and allow a true level premium. Conversion windows, class-specific buybacks and index-rule changes are events for the ratio.
4. **Deal terms for pinned stocks** (8-K, merger filings, news). The true spread to the offer, cash or stock, expected close; validates PA56 and PA90.
5. **Leveraged and inverse ETF rebalancing** (ETF assets, 15:30 prices). These funds must trade in the direction of the day's move near the close, in proportion to assets and the move. Stocks in sectors with large leveraged funds overshoot into the close on big days and revert. Needs fund assets and the 15:30 snapshot.
6. **ETF holdings and basket pressure** (N-PORT, ETF holdings). Weight in the basket divided by the stock's `dv` gives the true flow pressure per stock for PA11 and PA77.
7. **Index membership and reconstitution** (index data). Share-class index rules, Russell rank-day distances from market cap, S&P additions: relative-value events along the pairs of sections B and C.
8. **Common ownership against volume twins** (13F). Check whether PA48's volume twins share holders; combine the two links.
9. **Short-sale constraints as a limit to convergence** (short interest, fails-to-deliver). The rich leg of a pair that is hard to borrow stays rich: condition PA23-PA40 and PA50 on it.
10. **Economic links against price-learned links** (company links). A link with no return correlation should drift (slow diffusion); a return correlation with no link should revert (flow). PA35 does the second half with SIC alone.
11. **Analyst coverage as a speed measure** (analyst actions). Coverage counts would sharpen leaders and followers in PA57-PA60.
12. **Fundamentals-anchored pairs** (XBRL). A spread that widened with a matching change in relative earnings is not mispricing; fade only the unexplained part.
13. **Non-equity ETFs as leaders** (macro and ETF cluster). Stocks' lagged response to oil, rates, credit and dollar ETFs, per stock exposure: the PA60 construction with those aggregates.
14. **Intraday bars.** Five-minute lead-lag; opening-auction volume share for PA59; the 15:30 snapshot for every ON-t block.

## For another price agent

- **PX-S (short horizon):** peer-relative close-against-VWAP reversal (the old `rev_close_vwap` is already sector-residualised, so I didn't develop it); catch-up after a trading halt ends (`gap_cal_days`); the shift in co-movement after a stock split (Green & Hwang 2009); trading-time reweighting (PA3) and the S-shaped response (PA16) applied to raw, non-residual reversal.
- **PX-M (momentum):** 12-1 residual momentum using the ETF-ridge (PA2) or characteristic-based (PA13) residuals instead of market residuals; momentum relative to the statistical cluster (PA79, kept here at low priority); nearness to the relative 52-week high (PA46).
- **PX-R (risk):** a stock's volatility relative to its cluster's; network centrality against idiosyncratic volatility (PA75); the delay premium as a risk characteristic (PA61); "orphan" stocks with no close substitute (PA85) as a risk premium; stocks whose correlation with the market rises most in sell-offs.

## Open questions and data we lack

**Unclear or possibly wrong in the card and brief.**
- **Timing of the old one-day results.** The brief gives old results for one-day lead-lag ideas (`rx_stat_lagbeta_ind` 1.45 and others) next to an instruction to write on bars to *t*−1. The old code computed those at the same close they traded at. Their old numbers are not comparable with a one-day-skip version; section D is built around this.
- **Is today's open available to a 15:30 score?** The card says a score may use "anything genuinely known by 15:30". I have treated `open[t]` and `r_on[t]` as allowed (ON-t). The panel's row convention (row *t* = close of *t*) may need care to expose them without also exposing the close.
- **ETF returns.** The card says ETF returns are derivable from the same bars. The panel's columns are universe members only, so ETF series must be loaded from `clean/bars`. An ETF master with inception date, and leveraged or inverse flags, would prevent mistakes in PA1, PA2, PA60, PA77.
- **The brief lists the old `rx_stat_*` ideas with "Peer & link graphs" as other data.** In the code they use prices alone (the graphs are price-learned). It doesn't change anything here, but it understates how much of the price-only stat-arb space the old round covered.
- **`cik` on the panel is the latest CIK per security,** not point in time. For share-class pairs that is a mild hindsight risk (a line that changed issuer). A point-in-time class map would remove it.
- **Market cap.** The card allows point-in-time market cap for sizing. I used dollar volume as the default size measure and named market cap only as a variant, in case the EDGAR share counts are incomplete for the new names.

**Data that would make this focus more useful.**
- A finer point-in-time industry code than `sic2` (SIC3 or SIC4), for leaders and followers and for pair candidates.
- The universe rank per stock per formation date as a stored field (tier labels depend on it).
- Tick-based VWAP for the 1,000 new names. Until then every `[VW]` variant in tier `S` is unreliable, and tier `S` is where bounce matters most.
- Opening-auction price and volume. The `open` of a thinly traded name may be a late first trade; PA59 and the other ON-t blocks depend on it.
- Delisting reasons (merger, failure), to check the PIN flag and to label broken pairs.
- A flag for intraday halts.

## Second-pass log: first-pass theses removed or merged (32)

| # | First-pass idea | Outcome |
|---|---|---|
| 1 | Industry-to-industry rotation from a sparse VAR of industry returns | Removed: an industry-level score is neutralised away. Its stock-level form is PA64 |
| 2 | Engle-Granger pairs within `sic2`, mean z-score | Removed: exact repeat of `rx_stat_coint` |
| 3 | One-day spread against residual-correlation peers | Removed: exact repeat of `rx_stat_pcpeer_rev1` |
| 4 | Single lag-1 beta on market, industry or peers | Removed: exact repeat of `rx_stat_lagbeta_*`; PA60 is the new form |
| 5 | PCA s-score with a different fixed K | Merged into PA4 as controls |
| 6 | 12-1 residual momentum on PCA residuals | Removed: plain known factor (`mom_resid`); passed to PX-M |
| 7 | Peer-relative close-against-VWAP reversal | Removed: near repeat of `rev_close_vwap`; passed to PX-S |
| 8 | Catch-up after a trading halt | Passed to PX-S |
| 9 | Co-movement shift after stock splits | Passed to PX-S |
| 10 | A stock's volatility relative to its cluster | Passed to PX-R |
| 11 | Leveraged-ETF rebalancing reversal | Moved to cross-source (needs fund assets and 15:30 prices) |
| 12 | Russell reconstitution rank distance | Moved to cross-source (needs index data) |
| 13 | ETF premium or discount to net asset value | Removed: no net asset values or holdings |
| 14 | Lagged response to oil, rates and credit ETFs | Moved to cross-source (macro and ETF cluster) |
| 15 | Pinning of pairs around option expiry | Removed: no options data |
| 16 | Spread in implied volatility between twins | Removed: no options data |
| 17 | Foreign-listed twins and ADR pairs | Removed: ADRs are outside the universe |
| 18 | Lead-lag by dynamic time warping | Merged into PA62 as a variant |
| 19 | Lead-lag by signed path area (Lévy area) | Merged into PA62 as a variant |
| 20 | Pairwise Granger leaders, and daily LASSO leaders, as two theses | Merged into PA63 |
| 21 | Sector-ETF lag beta | Merged into PA60 as an aggregate |
| 22 | Weekly-minus-daily beta as a delay score | Merged into PA60 as a variant |
| 23 | Stale closes of thin small caps catching up | Merged into PA60 (same mechanism) |
| 24 | Fourier low-pass of the residual path | Merged into PA17 as a variant |
| 25 | Pairs by zero crossings, and pairs by Hurst exponent, as two theses | Merged into PA31 |
| 26 | Stock open gap against its ETF's open gap | Merged into PA59 as a variant |
| 27 | Links from co-jumps | Merged into PA65 as a variant |
| 28 | Reversal hedged with micro-cluster momentum | Merged into PA25 (variant d); the factor form is PA5 |
| 29 | Pair spreads on VWAP | Made a standard variant, `[VW]` |
| 30 | Cash-deal and stock-deal detection as two theses | Merged into PA56 |
| 31 | Triangular inconsistency among three pairs | Merged into PA33 |
| 32 | Turn-of-month relative reversal as an alpha | Made a conditioner (PA96) |

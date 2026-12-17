# PM1 `resid_mom_beta`: residual momentum with the stock's own beta removed

*Round-2 implementation, 2026-12-17, on the fixed data (after the overnight audit fixes). Code: `src/veyra/research/alphas/r2/px_momentum.py`, section PM1 (appended after PM10, which is untouched). 22 expressions registered, all evaluated on `ex`; 3 run once on `cf`.*

## 1. Mechanism

Firm-specific news diffuses slowly, so the firm-specific part of a stock's past-year return keeps drifting. The market and industry part is a factor bet that reverses when the market turns, which is where momentum crashes come from (Blitz, Huij & Martens 2011). Removing it should give momentum with the same drift and smaller crashes.

**Construction (catalogue main):**
- Residual: `e[s] = lr[s] − beta[s−1]·mkt[s] − ind(a)[s]`. Here `lr` is the log total return (suspect bars removed), `beta` is the library's 252-session beta on the equal-weighted market, known before s, and `ind` is the 2-digit SIC member mean.
- Score at t: `T_e(252, 21)` at u = t−1. That is the sum of `e` over u−251…u−21, divided by (its standard deviation over the same sessions × √231). It is then z-scored.
- This reuses PM10's `_resid` helper.

**Timing:**
- Every window ends at t−22. Nothing of day t is read, not even the 15:30 snapshot.
- The fitted-loading variants fit their coefficients through s−1.
- All 22 expressions pass `leak.assert_no_same_day_leak` on `leak.synthetic`; the ETF arrays are seeded through `Ctx` keys.

**Benchmarks:** they are registered inside PM1 so that they run under exactly the same timing and harness.
- `__bench_raw`: the T-stat of the raw log return, 12-1.
- `__bench_rel`: the T-stat of the industry-relative return, 12-1, i.e. the old `mom_resid` timed for decision 1. The old library's `mom_12_1` and `mom_resid` have no `ex` record.

**VWAP:** no expression uses VWAP.

## 2. Expressions tried (`ex`, 2012-2021)

Names start with `r2_pm1_resid_mom_beta`. **Styled** = industry + beta, volatility and size (the headline). **Plain** = industry only.

Each cell reads, in order:
- gross Sharpe at the best-gross half-life (that half-life in brackets);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal (`mr_resid_sharpe`, at the best-gross half-life);
- IC in % (Newey-West t in brackets);
- turnover;
- net Sharpe (best-net half-life).

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| (main) | T_e(252,21), beta + industry residual, z | catalogue main | 0.41 (h60) · 0.40 · 0.15 · 0.90 (4.6) · 0.024 · 0.28 | 0.13 (h60) · 0.12 · 0.16 · 1.01 (4.0) · 0.022 · 0.04 |
| `__bench_raw` | T of raw log return, 12-1 | benchmark: plain momentum | 0.36 (h2) · 0.36 · −0.07 · 0.92 (4.5) · 0.024 · 0.24 | 0.18 (h60) · 0.17 · 0.31 · 1.16 (4.3) · 0.022 · 0.09 |
| `__bench_rel` | T of industry-relative return, 12-1 | benchmark: old `mom_resid` | 0.35 (h60) · 0.34 · −0.07 · 0.89 (4.6) · 0.024 · 0.22 | 0.08 (h60) · 0.08 · −0.03 · 0.95 (3.7) · 0.022 · −0.01 |
| `__rank` | main, ranked | damp extreme scores | 0.41 (h60) · 0.41 · 0.16 · 0.89 (4.6) · 0.023 · 0.28 | 0.13 (h5) · 0.13 · 0.30 · 1.01 (3.9) · 0.022 · 0.03 |
| `__sum` | unscaled R_e(252,21) | catalogue (e): is the volatility scaling what matters? | 0.43 (h5) · 0.42 · 0.29 · 0.89 (4.8) · 0.033 · 0.30 | 0.18 (h5) · 0.17 · 0.39 · 0.96 (4.0) · 0.028 · 0.09 |
| `__skip5` | T_e(252,5) | catalogue (c): reversal-contamination check | 0.38 (h60) · 0.25 · 0.09 · 0.86 (4.2) · 0.024 · 0.26 | 0.11 (h60) · 0.03 · 0.12 · 0.99 (3.7) · 0.022 · 0.02 |
| `__mkt` | own beta × market removed, industry left in | which half of the residual matters | 0.42 (h60) · 0.40 · 0.17 · 0.91 (4.6) · 0.024 · 0.29 | 0.11 (h60) · 0.10 · 0.12 · 1.04 (3.9) · 0.022 · 0.02 |
| `__fit` | rolling OLS (with intercept, kept) on market and leave-one-out industry; both loadings fitted | own industry loading instead of 1 | 0.39 (h60) · 0.35 · 0.08 · 0.78 (4.3) · 0.023 · 0.24 | 0.09 (h60) · 0.05 · 0.04 · 0.91 (3.8) · 0.022 · −0.02 |
| `__etf` | rolling OLS on SPY and the sector SPDR (fixed SIC map) | catalogue (d) | 0.31 (h60) · 0.30 · −0.18 · 0.79 (4.1) · 0.024 · 0.17 | 0.06 (h0) · 0.06 · −0.06 · 0.89 (3.5) · 0.022 · −0.05 |
| `__etf4` | + size (IWM−SPY) and value (IWD−IWF) | after batch 1: remove more common themes | 0.36 (h60) · 0.33 · 0.07 · 0.76 (4.3) · 0.023 · 0.21 | 0.14 (h40) · 0.13 · 0.20 · 0.87 (3.9) · 0.022 · 0.02 |
| `__w84` | T_e(84,21) | lookback plateau | 0.41 (h60) · 0.20 · 0.21 · 0.51 (3.1) · 0.031 · 0.27 | 0.20 (h60) · 0.10 · 0.36 · 0.66 (3.1) · 0.030 · 0.10 |
| `__w126` | T_e(126,21) | catalogue (b) | 0.43 (h60) · 0.32 · 0.29 · 0.71 (4.1) · 0.028 · 0.30 | 0.22 (h60) · 0.12 · 0.49 · 0.85 (3.8) · 0.026 · 0.12 |
| `__w189` | T_e(189,21) | lookback plateau | **0.48** (h20) · 0.40 · **0.53** · 0.84 (4.5) · 0.025 · 0.35 | **0.26** (h10) · 0.19 · **0.68** · 0.98 (4.0) · 0.027 · 0.15 |
| `__w378` | T_e(378,21) | lookback plateau | 0.47 (h60) · 0.42 · 0.29 · 0.83 (4.3) · 0.022 · 0.34 | 0.13 (h5) · 0.12 · 0.20 · 0.98 (3.8) · 0.023 · 0.04 |
| `__vol` | main, `scale="vol"` | sizing | 0.42 (h60) · 0.34 · 0.19 · 0.90 (4.6) · 0.027 · 0.26 | 0.13 (h60) · 0.08 · 0.17 · 1.01 (4.0) · 0.026 · 0.01 |
| `__lowr2` | gated: half with low R² on market + industry | catalogue: stronger for low R² | 0.43 (h60) · 0.41 · 0.17 · 0.63 (4.4) · 0.028 · 0.31 | 0.20 (h10) · 0.18 · 0.39 · 0.72 (3.8) · 0.025 · 0.11 |
| `__hir2` | gated: high-R² half | mirror | 0.40 (h60) · 0.39 · 0.15 · 0.49 (4.5) · 0.023 · 0.23 | 0.08 (h0) · 0.08 · 0.07 · 0.51 (3.7) · 0.020 · −0.05 |
| `__small` | gated: less liquid half (63-session dv rank at t−1) | catalogue: stronger in the bottom half | 0.37 (h60) · 0.31 · 0.10 · 0.45 (3.9) · 0.026 · 0.22 | 0.19 (h60) · 0.14 · 0.29 · 0.60 (4.0) · 0.024 · 0.08 |
| `__large` | gated: more liquid half | mirror | 0.50 (h0) · 0.50 · 0.45 · 0.69 (4.9) · 0.031 · 0.33 | 0.16 (h0) · 0.16 · 0.27 · 0.67 (3.7) · 0.025 · 0.05 |
| `__on` | T of the overnight-leg residual, 12-1 | PM10 found overnight moves drift | 0.11 (h0) · 0.11 · −0.36 · 0.32 (3.0) · 0.035 · −0.20 | 0.26 (h0) · 0.26 · 0.26 · 0.32 (2.4) · 0.034 · 0.03 |
| `__on_w126` | overnight-leg residual, 6-1 | `__on` was the only distinct P&L; shorter like `__w126` | 0.21 (h0) · 0.21 · −0.17 · 0.35 (3.5) · 0.029 · −0.16 | 0.26 (h2) · 0.23 · 0.27 · 0.37 (2.9) · 0.025 · 0.04 |
| `__xraw` | main with raw 12-1 T-stat regressed out across the universe each day | after batch 1: main ≈ raw momentum; isolate what the residual adds | **0.55** (h60) · **0.46** · **0.43** · 0.54 (4.1) · 0.023 · **0.36** | 0.04 (h60) · −0.00 · −0.08 · 0.38 (2.3) · 0.022 · −0.09 |

Gated rows: the IC column is the all-names IC. The subset IC t (`ic_event_t_nw`, styled) is 4.3 for `__lowr2`, 4.7 for `__hir2`, 3.6 for `__small` and 5.1 for `__large`.

## 3. What I learned

1. **In this harness, beta-removed residual momentum is almost the same portfolio as raw momentum.**
   - The daily cross-sectional rank correlation of the main score with the raw 12-1 T-stat is 0.95. It is 0.97 with the industry-relative T-stat.
   - The styled P&L correlation is 0.99 with both benchmarks, at h0 and at the best half-life.
   - **Why the scores barely differ:** over 231 sessions a stock's idiosyncratic return has a dispersion of about 30%. The cross-sectional spread of beta × the cumulative market return is a few percent, so removing it changes little.
   - **Why the books barely differ:** the styled neutraliser already removes the beta and industry exposure of the raw score cross-sectionally at every rebalance. The time-series residual and the cross-sectional neutraliser remove nearly the same thing.
   - Fitting the loadings (`__fit`), using SPY + sector SPDR (`__etf`), or adding size and value ETFs (`__etf4`) does not change this: their P&L correlation with main is 0.98-0.99, and all three are slightly *worse*.
2. **Does the residual beat raw momentum in both sub-periods? Barely, and only styled.**

   Gross Sharpe, 2012-16 / 2017-21:

   | Version | Main | Raw | Old `mom_resid` |
   |---|---|---|---|
   | Styled, best half-life | 0.36 / 0.45 | 0.29 / 0.42 | 0.31 / 0.39 |
   | Styled, h0 | 0.45 / 0.36 | 0.43 / 0.32 | — |
   | Plain | 0.27 / **0.04** | 0.26 / **0.14** | — |

   - Styled, main wins both halves, by margins well inside the noise.
   - Plain, raw momentum wins 2017-21: removing beta took away a beta tilt that paid in the bull market.
   - So the catalogue's "doubt it" condition (no better than raw in both sub-periods) is close to being met. It is met for the plain version.
3. **Crashes: a little smaller, not different in kind.** Compared on raw momentum's worst 1% of days (26 days, styled h0, sum of daily gross P&L):

   | Expression | Loss on raw's worst 1% days | 2020-11-09 (vaccine day) | Max drawdown | Skew |
   |---|---|---|---|---|
   | Raw | −31.4% | −4.6% | 9.1% | −1.87 |
   | Main | −28.3% | −4.1% | 8.3% | −1.56 |
   | `__xraw` | −13.3% | −1.7% | 4.4% | −0.6 |

   - Every 12-month expression loses in 2016 (main gross Sharpe −1.4) and 2019 (−0.4), the momentum-unfriendly years.
   - 2020 as a whole is positive for main (0.66). Its sub-windows are April-June about 0 and November −2.1%, against −0.1% and −2.4% for raw.
   - 2009 is outside `ex`, so the classic beta crash is not tested here. The styled neutraliser would hedge most of it anyway: the 2009 losers were high-beta names.
4. **What the residual adds is real but small, and `__xraw` isolates it.**
   - Regressing the raw T-stat out of the main score each day leaves a book with:
     - styled gross 0.55 (h60), 0.46 at h0;
     - residual Sharpe after momentum and reversal 0.43, against 0.15 for main and −0.07 for raw;
     - momentum beta 0.52, against 0.89 for main.
   - It is positive in both halves (0.55 / 0.54) and in 2012-14, 2015-19 and 2020-21 (0.89 / 0.17 / 1.18).
   - It also has the smallest crashes (point 3).
   - Its plain version is zero (0.04). The difference between the residual and raw scores is mostly −beta × the past market return. Unhedged, that is a short-beta bet after up markets, which lost in 2012-21. Only the styled book, which hedges beta, keeps the useful part.
   - What the useful part is: the residual score is the residual's own Sharpe over the year (its mean over its volatility), not the raw Sharpe. So `__xraw` favours stocks whose idiosyncratic path was smooth relative to their total volatility. It looks close to an information-discreteness or idiosyncratic-quality reading (frog-in-the-pan, PM17/C18 territory). Its style correlations are momentum 0.78, long-term reversal 0.42, growth 0.28 and book-to-price −0.37, all slightly lower than main's.
   - By liquidity tercile it adds the most where raw momentum earns nothing. Raw momentum's least-liquid third has a P&L Sharpe of 0.01; main's has 0.17 and `__xraw`'s 0.38.
5. **The volatility scaling is not what matters here.**
   - The unscaled sum (`__sum`) is as good as the T-stat (0.43 vs 0.41), with a better residual Sharpe (0.29), but higher turnover and more concentration (top 1% of name-days hold 17% of the absolute P&L, against 13%).
   - Ranking vs z-scoring changes nothing, and `scale="vol"` changes nothing either.
   - The catalogue expected the volatility scaling to matter most.
6. **The lookback has a plateau, with a mild peak at 9-1 months.**
   - Styled gross by window: 4-1 0.41, 6-1 0.43, 9-1 0.48, 12-1 0.41, 18-1 0.47.
   - Residual Sharpe: 0.21, 0.29, **0.53**, 0.15, 0.29.
   - Shorter windows lose IC at h0 (4-1 h0 is 0.20) but recover with smoothing.
   - `__w189` is the best pure-residual expression: plain residual Sharpe 0.68. Its peak is a single point on the lookback curve; the gross plateau is flat.
   - The one-week skip (`__skip5`) is worse than the one-month skip (0.38 / h0 0.25 vs 0.41 / 0.40): the last month reverses, as expected. The catalogue's reversal-contamination worry does not arise.
7. **The catalogue's subset predictions are not supported.**
   - **Low vs high R²:** 0.43 vs 0.40 styled; the subset IC t is 4.3 vs 4.7. No difference.
   - **Liquidity:** the *more* liquid half is stronger: 0.50 (h0 0.50, residual Sharpe 0.45) vs 0.37. The main's IC by liquidity tercile rises from 0.67% to 0.96% to 1.14%.
   - The bottom-half story holds only for the *increment* over raw momentum (point 4), not for the signal itself.
8. **The overnight leg is a different and weaker signal.**
   - The overnight-only residual momentum (`__on`) has a P&L correlation of only 0.78-0.80 with main and smaller crashes (−11.8% on raw's worst days).
   - But it earns only in 2020-21 (styled 1.5) and loses in 2012-19.
   - It works only in the liquid third: P&L Sharpe by tercile −0.64 / 0.27 / 0.49.
   - It belongs with PM6/PM7 (the intraday/overnight theses) rather than here.
9. **Data:**
   - No suspect bar drives any result. Clipping daily returns at ±30% leaves the Sharpe unchanged (main 0.42, `__xraw` 0.55).
   - One flagged bar is among main's top name-days: CLSN 2013-01-31, −81%, `suspect = True`. The evaluator kept it in the P&L. It cost main about 1% of its gross P&L.
   - TMST appears twice in `__xraw`'s top name-days: +75% on 2016-01-29 and −41% on 2016-01-11, both unflagged. Worth a look, but they offset.

## 4. Robustness of the chosen ones (`ex`)

**`__xraw`:**
- **Half-lives:** gross rises steadily: 0.46 / 0.44 / 0.46 / 0.48 / 0.50 / 0.52 / 0.55 at h0 / 2 / 5 / 10 / 20 / 40 / 60. Turnover falls from 0.10 to 0.023.
- **Years:** IC positive in 9 of 10 (2019 slightly negative). Gross is negative at the best half-life in 2016 (−1.35), 2017 (−0.54) and 2019 (−0.58).
- **Neutralisations:** styled only (plain ≈ 0, see 3.4).
- **Size:** the IC is positive in all terciles (0.35 / 0.68 / 0.63 %).
- **Concentration:** top 1% of name-days hold 14% of the absolute P&L, and the clipped Sharpe is unchanged.

**Main and `__w189`:**
- They lie on a flat lookback plateau (3.6).
- IC is positive in 9 of 10 years. Both sides earn (main long +0.93%/yr, short +0.83%/yr against the market).
- IC rises with liquidity.
- The styled versions are 3× the plain ones.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Cells as in section 2: gross at the best-gross half-life (h) · gross h0 · residual Sharpe after momentum and reversal · IC % (t) · turnover · net.

| Expression | Styled | Plain | Styled gross by year, 2022 / 2023 (best h) | Momentum beta (styled) |
|---|---|---|---|---|
| `__xraw` (main pick) | 0.16 (h0) · 0.16 · −0.08 · 0.78 (2.3) · 0.034 · −0.05 | 0.37 (h0) · 0.37 · 0.17 · 1.21 (3.2) · 0.053 · 0.12 | 0.56 / −0.48 | 0.78 |
| (main) | 0.23 (h20) · 0.18 · 0.06 · 0.85 (2.0) · 0.030 · 0.11 | 0.34 (h2) · 0.34 · 0.59 · 1.58 (2.7) · 0.049 · 0.23 | 0.36 / 0.07 | 0.94 |
| `__w189` | 0.04 (h60) · −0.18 · −0.57 · 0.65 (1.5) · 0.029 · −0.09 | 0.16 (h40) · −0.04 · −0.42 · 1.17 (2.0) · 0.028 · 0.08 | 0.03 / 0.05 | 0.90 |

- **All three keep a positive IC** (t 1.5-2.3 styled, 2.0-3.2 plain) and a positive gross at their best half-life. The P&L is weak, as for momentum generally in 2022-23.
- **`__xraw` does not confirm its `ex` advantage.**
  - Its residual Sharpe after momentum and reversal is −0.08 (0.43 on `ex`), and its momentum beta rose from 0.52 to 0.78.
  - The edge decays with smoothing (h0 0.16 → h60 −0.04), the opposite of `ex`.
  - It made money in 2022 and lost in 2023. The long side carried it (+0.89%/yr vs −0.23% short).
  - Two years is short, but nothing on `cf` supports the "increment over momentum" reading.
- **The catalogue main holds up best.**
  - Styled gross 0.23 at h20, net 0.11.
  - Its plain version has a residual Sharpe of 0.59 over the momentum book on `cf` (0.16 on `ex`).
  - The short side carried it (+1.19%/yr).
- **`__w189`'s `ex` peak did not survive:** residual Sharpe −0.57 styled, and h0 is negative. This fits the single-point peak noted in 3.6.

## 6. Recommendation

- **Main (chosen on `ex`): `r2_pm1_resid_mom_beta__xraw`.**
  - It is the part of beta-removed residual momentum that raw 12-1 momentum does not already hold.
  - `ex` styled: gross 0.55 (h60) / 0.46 (h0), residual Sharpe after momentum and reversal 0.43, net 0.36.
  - It halves momentum's crash losses.
  - Judge it styled only: it is near zero industry-only.
  - **`cf` did not confirm it.** Gross is 0.16 at h0, the residual Sharpe is −0.08, and the momentum beta rose to 0.78.
  - Keep it as a lead, not a finding.
- **Runners-up:**
  - `r2_pm1_resid_mom_beta` (the catalogue main): the thesis as written, a slightly better-behaved momentum book.
    - `ex`: gross 0.41, residual Sharpe 0.15 (it is momentum).
    - `cf`: it held up best of the three (gross 0.23, net 0.11; plain residual Sharpe 0.59).
    - If one PM1 alpha enters the library as the momentum representative, this is the one.
  - `__w189`: the best pure-residual score on `ex` (residual Sharpe 0.53 styled, 0.68 plain). It failed on `cf` (residual Sharpe −0.57).
- **Expressions tried:** 22, all registered, including the two benchmarks.
- **For the user to judge:**
  - **Does PM1 deserve its own slot next to momentum?** My reading:
    - as a better momentum, yes: the catalogue main replaces raw 12-1 momentum, being marginally better on `ex` in both halves and better on `cf`;
    - as a separate edge, not shown: `__xraw` was a momentum-hedged add-on on `ex` but not on `cf`.
    - PM1 as written is a 0.99-correlated copy of the momentum factor book under the styled neutraliser.
    - The thesis's claimed advantage (fewer crashes, better Sharpe) shows up as a modest improvement in both halves, about +0.05 Sharpe styled.
  - **The `__xraw` construction.** It regresses out raw momentum's T-stat, while the evaluator's momentum factor book uses the raw 12-1 sum, so `__xraw` keeps a 0.5 beta to that book. A combination model that already holds momentum would treat it as a separate input. Its edge looks like a smooth-path or idiosyncratic-quality signal (frog-in-the-pan territory); it should be checked against PM17 (month consistency) and C18 (information discreteness) when those are built.
  - **Costs:** net is positive for every 12-month variant at h40-h60 (turnover about 2%/day): main 0.28, `__xraw` 0.36, `__w189` 0.35. The edge is slow (IC flat over 20 sessions). A slower rebalance, beyond the evaluator's h60, is a lever.

## 7. Harness gaps and data problems

- **The momentum factor book is a raw-sum rank, not a T-stat.**
  - The `mr_*` residual Sharpe of a T-stat momentum score therefore still shows a beta below 1 and a small residual.
  - `__bench_raw` itself (T-stat form) has a styled residual Sharpe of −0.07, which is the noise floor for "the same thing as momentum".
- **No ETF regressors on `Ctx`.** `__etf` and `__etf4` read SPY, the sector SPDRs, IWM, IWD and IWF from the clean bars through their own `Ctx` keys (`r2pm1_etf_x`, `r2pm1_etf_style`). This copies the loader idea from PA1. A shared, seeded ETF accessor on `Ctx` would avoid each thesis writing its own.
- **Appending to a shared module changes every alpha's config hash.** PM10's recorded configs no longer match the module source, and neither do my first-batch records, because I appended `__xraw`, `__w84`, `__on_w126` and `__etf4` while batches ran. The results are unaffected (the PM10 code is unchanged), but the registry will see new hashes.
- **Speed:** about 2 minutes per alpha two-way on `ex` (55-77 s a version); the rolling 4-regressor OLS of `__etf4` added about 20 s. The 11-alpha batch took 26 minutes and the 10-alpha batch 27 minutes. The memory wait (below 6,000 MB free) delayed the first batch by 1 minute, and the `etf4` run queued 7 minutes for a slot.

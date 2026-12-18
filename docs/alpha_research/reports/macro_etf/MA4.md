# MA4 · `credit_leads_equity`: stocks follow the credit market late

*Implementation of 2026-12-18 on the rebuilt panel (float32, 2008 start). Code: `src/veyra/research/alphas/r2/macro_etf.py` (new module; it also holds the shared macro building blocks for later MA theses). Scratch scripts: `C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/scale/MA4/`.*

## 1. Mechanism

Credit investors price default and funding risk before equity investors do. When the high-yield market moves more or less than the day's equity move implies, the stocks whose residual returns load on credit should follow it over the next days.

Construction (catalogue notation):
- `CRD = g_HYG − g_IEF`, purged of `g_SPY` with a 252-session slope through s−1, winsorised at ±3 trailing deviations. ETFs are selected by security_id.
- `e` is the out-of-sample residual after the equal-weighted market and the leave-one-out SIC2 industry (the `px_risk.resid` construction).
- `B` is the slope of 5-session sums of `e` on 5-session sums of the factor over 504 sessions. It is refitted every 21 sessions, and its window ends 6 sessions before the refit row, so no shock of k ≤ 5 sessions is inside its own beta. It is shrunk to the SIC2 median by its standard error (×√5); `Bw = B − SIC2 median`.
- `IMP(k) = Bw · Σ CRD⊥` over t−k … t−1. `IMP⟂` is its residual on the stock's own `Σ e` over the same days (cross-sectional OLS).

Timing:
- Close-based data enters through t−1 only.
- `__on` adds the open of t: ETF and stock overnight returns.
- `__1530*` adds the 15:30 snapshot of t: HYG, SPY and TLT `r_1530`, and the stock's `r_1530`.
- BAA10Y is used by **publication date** (see section 7).

Leak checks:
- All 30 alphas pass my seeded same-day, future-rows and 4-year look-back checks. They run on synthetic panels of 1,000 and 1,400 sessions, with the `r2ma_*` ETF and macro keys seeded through `ctx.get`.
- `leak.check_alpha` reports them "untestable on synthetic data": 400 sessions is shorter than the roughly 790 the exposures need.
- The look-back is about 790 sessions: 252 residual fit + 504 window + 5 + 6 + 21.

## 2. Expressions tried (`ex`, 2012-2021)

Each cell shows: gross Sharpe at the best-gross half-life (h) · gross at h0 · residual Sharpe after momentum and reversal (best-gross half-life) · residual at h0 · IC t (NW) · turnover · net Sharpe.

| Suffix | What is different | Why | Styled (industry+style) | Plain (industry) |
|---|---|---|---|---|
| (none) | IMP⟂(CRD; 3), close | catalogue main | 0.50 (h60) · −0.16 · 0.45 · −0.10 · −0.39 · 0.10 · −0.29 | 0.27 (h60) · −0.24 · 0.44 · −0.09 · −0.56 · 0.10 · −0.21 |
| `__k1` | k = 1 | horizon plateau | 0.27 (h60) · 0.17 · 0.21 · 0.26 · 0.43 · 0.20 · −1.11 | 0.11 (h40) · 0.00 · 0.26 · 0.10 · 0.15 · 0.19 · −0.77 |
| `__k5` | k = 5 | horizon plateau | 0.21 (h60) · 0.02 · 0.12 · 0.10 · 0.28 · 0.09 · −0.49 | 0.13 (h5) · 0.02 · 0.19 · 0.10 · 0.58 · 0.09 · −0.45 |
| `__plain` | IMP without ⟂ OWN | benchmark | 0.49 (h60) · −0.14 · 0.46 · −0.06 · −0.43 · 0.10 · −0.29 | 0.25 (h60) · −0.23 · 0.44 · −0.08 · −0.57 · 0.10 · −0.22 |
| `__raw` | un-demeaned B | catalogue variant | 0.31 (h60) · −0.16 · 0.25 · −0.09 · −0.08 · 0.10 · −0.47 | 0.15 (h5) · −0.26 · 0.38 · −0.10 · −0.39 · 0.10 · −0.32 |
| `__lqd` | HYG − LQD (decompression) | catalogue variant | 0.41 (h60) · −0.05 · 0.39 · −0.02 · −0.32 · 0.11 · −0.42 | 0.42 (h20) · 0.24 · 0.57 · 0.30 · 0.12 · 0.10 · −0.23 |
| `__vix` | CRD purged of VIX too | catalogue's doubt test | 0.33 (h60) · −0.12 · 0.26 · −0.06 · −0.23 · 0.11 · −0.50 | 0.20 (h40) · −0.21 · 0.35 · −0.05 · −0.43 · 0.11 · −0.39 |
| `__on` | overnight credit shock of t, ⟂ overnight own move | catalogue open form | 0.55 (h60) · 0.43 · 0.48 · 0.46 · 0.71 · 0.15 · −0.51 | 0.47 (h0) · 0.47 · 0.47 · 0.47 · 0.50 · 0.15 · −0.52 |
| `__on_plain` | `__on` without ⟂ | is the ⟂ the source? | 0.48 (h60) · 0.40 · 0.40 · 0.44 · 0.69 · 0.15 · −0.59 | 0.44 (h0) · 0.44 · 0.45 · 0.45 · 0.48 · 0.15 · −0.58 |
| `__on_o1530` | `__on` ⟂ the stock's move to 15:30 | the move made by the decision | 0.68 (h60) · 0.37 · 0.61 · 0.42 · 0.62 · 0.15 · −0.44 | 0.44 (h0) · 0.44 · 0.46 · 0.46 · 0.44 · 0.15 · −0.47 |
| `__1530` | today's 15:30 purged HYG move (SPY, TLT) | catalogue's expected best | 0.04 (h2) · −0.10 · 0.12 · −0.03 · −0.73 · 0.17 · −1.76 | 0.38 (h0) · 0.38 · 0.48 · 0.48 · 1.44 · 0.17 · −1.66 |
| `__1530k3` | 15:30 move + 2 prior days | 15:30 with a longer window | 0.11 (h2) · −0.15 · 0.11 · −0.12 · −0.78 · 0.14 · −1.29 | −0.03 (h0) · −0.03 · 0.07 · 0.07 · −0.18 · 0.14 · −1.29 |
| `__big` | main on days with \|z(3-day shock)\| > 1 only | keep shock size (ranking drops it) | 0.30 (h60) · 0.09 · 0.19 · 0.16 · 0.88 · 0.04 · −0.11 | 0.21 (h10) · −0.21 · 0.34 · −0.11 · 0.27 · 0.04 · −0.25 |
| `__neg` | main only after credit worsened | catalogue: stronger after negative shocks | 0.63 (h40) · 0.15 · 0.58 · 0.08 · 1.53 · 0.02 · 0.37 | 0.14 (h20) · −0.14 · 0.30 · 0.02 · 1.10 · 0.02 · 0.00 |
| `__wide` | main only when BAA10Y > trailing median | catalogue: stronger when spreads are wide | 0.03 (h40) · −0.13 · −0.14 · −0.09 · −0.17 · 0.05 · −0.44 | −0.12 (h40) · −0.48 · −0.04 · −0.33 · −1.01 · 0.05 · −0.40 |
| `__lagf` | lag-beta forecast (slopes on CRD lags 2, 3, 4-6) | estimate the delay directly | 0.33 (h10) · −0.03 · 0.36 · −0.00 · 0.61 · 0.16 · −1.40 | 0.21 (h60) · −0.11 · 0.23 · −0.08 · −0.08 · 0.16 · −1.15 |
| `__baa` | −ΔBAA10Y (FRED, by publication date), k = 3 | another credit measure | 0.44 (h60) · 0.14 · 0.42 · 0.17 · 0.53 · 0.10 · −0.50 | 0.83 (h20) · 0.40 · 1.01 · 0.58 · 1.03 · 0.10 · 0.08 |
| `__baa_k1` | BAA news of the last decision | plateau | **0.55 (h0) · 0.55 · 0.55 · 0.55 · 1.57** · 0.20 · −1.20 | 0.65 (h60) · 0.31 · 0.76 · 0.39 · 0.74 · 0.20 · −0.50 |
| `__baa_k5` | k = 5 | plateau | 0.42 (h2) · 0.23 · 0.47 · 0.28 · 1.14 · 0.08 · −0.67 | 0.65 (h40) · 0.47 · 0.78 · 0.68 · 1.53 · 0.08 · −0.03 |
| `__baa_plain` | BAA IMP without ⟂ | benchmark | 0.45 (h60) · 0.08 · 0.45 · 0.14 · 0.49 · 0.10 · −0.47 | 0.77 (h60) · 0.37 · 0.90 · 0.56 · 1.02 · 0.10 · 0.08 |
| `__k1_small` | IMP⟂(CRD; 1) in half S only (gated) | catalogue: stronger in half S | 0.09 (h0) · 0.09 · 0.20 · 0.20 · −0.29 · 0.18 · −1.40 | −0.06 (h60) · −0.07 · 0.03 · 0.05 · −0.54 · 0.18 · −1.13 |
| **`__mkt_k1`** | IMP⟂(CRD; 1), raw B, **market+style** neutral (industries may lag too) | industries that load on credit | **0.63 (h40) · 0.62 · 0.54 · 0.65 · 1.45** · 0.19 · −0.32 | 0.34 (h40) · 0.29 · 0.44 · 0.37 · 0.75 · 0.19 · −0.35 |
| `__mkt` | the same, k = 3 | plateau | 0.73 (h60) · 0.40 · 0.64 · 0.44 · 0.94 · 0.10 · **0.19** | 0.48 (h5) · 0.16 · 0.68 · 0.30 · 0.59 · 0.10 · 0.08 |
| `__mkt_k5` | the same, k = 5 | plateau | 0.58 (h0) · 0.58 · 0.64 · 0.64 · 1.04 · 0.09 · −0.01 | 0.41 (h0) · 0.41 · 0.49 · 0.49 · 1.05 · 0.10 · −0.15 |

For `__mkt*` the two versions are market+style (headline) and market only.

Controls (registered `_ctrl`, not candidates):

| Control | What it is | Styled: gross (h) · h0 · resid · IC t | Plain |
|---|---|---|---|
| `__level_ctrl` | Bw(CRD) alone: the credit-beta book the main score times | −0.51 (h0) · −0.51 · −0.39 · −3.05 | −0.12 · −0.12 · −0.26 · −2.32 |
| `__level_hyp_ctrl` | the exposure to HYG purged of SPY and TLT | −0.34 · −0.34 · −0.36 · −2.87 | 0.09 (h10) · 0.08 · −0.03 · −2.03 |
| `__level_baa_ctrl` | the exposure to the Baa spread change | −0.50 · −0.50 · −0.51 · −3.04 | 0.10 · 0.10 · 0.01 · −1.66 |
| `__level_small_ctrl` | Bw(CRD) in half S | −0.36 (h5) · −0.38 · −0.27 · −2.04 | 0.03 · 0.03 · −0.04 · −2.22 |
| `__onrev_ctrl` | minus the industry-relative overnight return of t | 0.32 (h0) · 0.32 · 0.31 · 4.03 | 0.09 (h2) · 0.03 · −0.15 · 2.84 |

30 expressions in all (25 candidates and 5 controls), all kept in the registry.

## 3. What I learned

1. **The ranked score discards the size of the shock.** `rank(Bw · S)` is `sign(S) · rank(Bw)`, so every day carries full weight, even when the credit move was tiny. Ranking the IMP of the catalogue is therefore "time the credit-beta book by the sign of the recent credit move". That gave a direct test: does a past credit move predict the next-day P&L of the credit-beta book (`__level_ctrl`)?
2. **Within industry, credit does not lead (styled version, 2012-2021).**
   - The exposure is real out of sample: the book's P&L correlates 0.25 with the same-day credit move (t 12.4, positive every year).
   - No lag predicts the next day: credit on t−1 (t +0.1), t−2 (−0.8), t−5 … t−3 (+0.6), the overnight move of t (+0.1), HYG from the open to 15:30 of t (+0.1), and 21-252 session trends (|t| ≤ 1).
   - So the within-industry close forms (main, `__k1`, `__k5`, `__plain`, `__raw`, `__lqd`, `__vix`, `__lagf`) are flat to negative at h0. Their h40-60 gross (0.2-0.5) is a slow tilt, not the thesis. The main has IC t −0.39, and `__neg` (0.63 at h40) is essentially a constant short of the credit-beta book. With only negative-shock days scored, the smoothed book stays short `Bw`, and `__level_ctrl` earns −0.51: MA43's "credit beta is bad to hold", not a lead.
3. **The open form (`__on`, h0 0.43) is not credit leading equity.**
   - The ⟂ is not the source: `__on_plain` earns the same (0.40), with P&L correlation 0.83 to `sign(overnight shock) × level book`.
   - Its P&L comes entirely from the days with the *smallest* overnight credit moves: h0 Sharpe 1.19 / 0.02 / 0.07 by |shock| tercile, small to large. A real lead would grow with the shock.
   - It also has P&L correlation −0.18 with the overnight-reversal control. I read it as noise or a calendar artefact of HYG's opening print (for example around the monthly ex-dividend days), not as the thesis. `__on_o1530` (0.68 at h60) has the same profile (1.08 / 0.18 / −0.04).
4. **The 15:30 forms, the catalogue's expected best, are flat** (styled 0.04 and 0.11 at best). Plain `__1530` has h0 0.38 and IC t 1.44, but styled it is −0.10. Nothing robust.
5. **Half S, wide spreads and size of shock did not rescue the within-industry form.** `__k1_small` 0.09, `__level_small_ctrl` shows no lead either, `__wide` 0.03, `__big` 0.30 at h60 and 0.09 at h0.
6. **Across industries, credit does lead.** Letting industries that load on credit take the bet (`__mkt*`: raw B, market+style neutral) turns the same score positive at every k and half-life:
   - styled gross 0.63 / 0.73 / 0.58 for k = 1 / 3 / 5, and h0 0.62 / 0.40 / 0.58;
   - residual after momentum and reversal 0.54-0.65.
   This passes the dose-response test the within-industry forms fail. Sharpe by |shock| tercile, small to large: `__mkt_k1` 0.37 / 0.62 / 0.82, `__mkt_k5` 0.12 / 0.50 / 1.06. It is stronger after credit *worsened* (`__mkt_k1` 0.77 against 0.46 after a rally), as the catalogue predicted. The catalogue's within-industry design (decision on SIC2 neutralisation) removed exactly the part of the thesis that works.
7. **The Baa spread (FRED) carries a weak within-industry lead that HYG − IEF does not.**
   - `__baa_k1`: styled 0.55 at h0, IC t 1.57.
   - The level-control test shows the BAA news known at t predicting the Baa-beta book at t +1.7, and nothing at longer lags.
   - Plateau: styled k = 1 / 3 / 5 gives 0.55 / 0.44 / 0.42; plain 0.65 / 0.83 / 0.65.
   - Its era profile is 2020-21-heavy: −0.79 / 0.45 / 1.66 for 2012-14 / 2015-19 / 2020-21 at h0.
   - It is plausibly stale bond pricing in the Moody's index (index yields lag traded prices) more than slow equity investors; the user should weigh that.

## 4. Robustness of the chosen ones

- **`__mkt_k1`** (styled):
  - Positive at every half-life: h0 0.62, h2 0.54, h5 0.40, h10 0.51, h20 0.56, h40 0.63, h60 0.57.
  - Positive across k (`__mkt` and `__mkt_k5` above).
  - Gross at best half-life positive in 8 of 10 years (negative in 2016 and 2021). At h0: 2012 −1.37, 2013 1.49, 2014 2.77, 2015 −0.64, 2016 −0.47, then 0.82, 1.00, 0.74, 1.23, 1.15. Eras at h0: 1.05 / 0.23 / 1.16 for 2012-14 / 2015-19 / 2020-21.
  - Not concentrated: top-10 names 10% of P&L, top 1% of name-days 14% (absolute), clipped-return Sharpe 0.63, so no bad bars.
  - Long-led: long side Sharpe 0.78 against 0.35 short.
  - Present in every liquidity tercile (styled best-gross 0.63 / 0.26 / 0.48, low / mid / high).
  - The plain (market-only) version is weaker (0.34). Its high-liquidity tercile carries 87% of its P&L and top-10 names 39%, so the style neutralisation matters.
  - P&L correlation −0.04 with a 21-day reversal control (`r2_pr2_lowrisk_short_leg_kink__rev21_ctrl`) and −0.09 with `__level_ctrl`.
- **`__baa_k1`:** plateau over k (section 3, point 7); P&L correlation −0.01 with 21-day reversal; 2020-21-heavy.
- **`__mkt` (k = 3):** best smoothed `ex` result (0.73 at h60, the only positive net Sharpe among the leads, 0.19); same dose-response sign (0.05 / 0.83 / 0.36).

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

| Expression | Styled: gross (h) · h0 · resid · resid h0 · IC t · net | Plain: gross (h) · h0 · resid · IC t | By year, styled (best-gross h / h0) |
|---|---|---|---|
| `__mkt_k1` (main) | 0.89 (h2) · 0.48 · 0.91 · 0.52 · 0.36 · −0.15 | 0.69 (h2) · 0.46 · 0.85 · 0.48 | 2022 1.11 / 0.45; 2023 0.62 / 0.54 |
| `__mkt` (k = 3) | 1.72 (h0) · 1.72 · 1.76 · 1.76 · 1.47 · 0.21 | 1.64 (h0) · 1.64 · 1.72 · 1.41 | 2022 3.22; 2023 −0.13 |
| `__baa_k1` | 1.53 (h60) · −0.65 · 1.52 · −0.64 · −0.41 · 0.03 | 1.17 (h60) · −1.18 · 1.28 · −1.37 | 2022 1.58 / −2.39; 2023 1.48 / 1.09 |

- The market-neutral credit lead holds on `cf`: `__mkt_k1` is positive in both years at both half-lives, and `__mkt` is strong in 2022 (the credit sell-off), flat in 2023.
- `__baa_k1` flips at h0 (2022 −2.39) and is positive only smoothed, so its days-horizon reading does not confirm.

## 6. Recommendation

- **Main: `r2_ma4_credit_leads_equity__mkt_k1`.**
  - Score: the stock's shrunk exposure to market-purged HYG − IEF (not demeaned within industry) times yesterday's purged credit move, orthogonal to the stock's own residual move. Neutralised to market and styles.
  - `ex`: styled 0.63 (h40), h0 0.62, residual 0.54 (0.65 at h0).
  - `cf`: 0.89 (h2), h0 0.48.
  - Net is negative at 5 bps (turnover 0.19).
- **Runners-up:**
  - `__mkt` (k = 3): best smoothed `ex` result and positive net, strong `cf` 2022.
  - `__baa_k1`: a different credit measure, within industry; it did not confirm at h0 on `cf`.
- **Expressions tried:** 30 (25 candidates, 5 controls), all kept.
- **For the user to judge:**
  1. Whether the market-neutral form fits the house rule. The catalogue specified within-SIC2 exposures, and within industry there is no lead at all (point 2 of section 3). The working part is a bet on which industries load on credit, with styles removed. I did not check which industries carry it. It is a sector-rotation signal, likely to overlap other industry-momentum or lead-lag alphas. Its correlation with such alphas was not measured.
  2. Whether `__on` (h0 0.43) is an artefact. I believe so (section 3, point 3).
  3. Levers on cost: gate to large shocks (the dose-response says most of the edge is in the top two terciles of |shock|), and smooth: `__mkt_k1` keeps 0.56-0.63 at h20-h40.

## 7. Harness gaps and data problems

- **Macro publication lags are invisible to the synthetic leak tests.**
  - My first `__baa` read FRED BAA10Y by observation date, used at t+1. In the vintages, 5% of observations were first published 2 or more sessions after their date (2.6% more than 6). The 90th percentile of the calendar lag is 3-5 days.
  - That version leaked and scored 0.62 / 0.95 (styled / plain). It was fixed in place (`_baak_load`: news by `known`, or `known_est` for the pre-2014 backfill) before any `cf` run.
  - The fixed version scores 0.44 / 0.83; its earlier row stays in `summary_ex.parquet`.
  - No synthetic check can see this, because the lag is a property of the real data. A harness check that the macro inputs an alpha reads are aligned on `known`, not `date`, would help.
- **The leak gate cannot run long-window alphas.** It reports all MA4 alphas "untestable" on its 400-session panel. I ran my own seeded checks (`leakcheck.py` in the scratch folder) on 1,000- and 1,400-session panels; all pass.
  - Suggestion: let `disk_inputs` seed the `r2ma_*` keys and use T ≥ 1,000 for alphas that need it.
- **Ranking drops time-series conviction.** The evaluator ranks and scales each day to gross 1, so a macro-shock score cannot size by the shock. Only day-gating (`gated=True`) expresses "trade big shocks only". A transform that keeps the day's scale, such as `z` without the per-day normalisation, plus a capped gross, would suit exposure × shock theses.
- **Shared blocks for the next MA agents.** `macro_etf.py` has:
  - ETF loaders by security_id: full-day, overnight with dividend, and 15:30;
  - market purging and winsorising;
  - the shrunk standard exposure, `IMP` / `IMP⟂`;
  - publication-dated BAA10Y.
  The exposures are cached per process only.
- The module docstring still says the macro series are read "by observation date". That holds for VIX (a close known the next session) but no longer for BAA10Y, which is publication-dated. I left it unedited after the runs so the recorded source hash stays the one evaluated.

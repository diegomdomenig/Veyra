# PR3 · `ivol_term_structure`: volatility against the stock's own norm

*Pilot implementation, 2026-12-16. Code: `src/veyra/research/alphas/r2/px_risk.py`. Numbers are provisional: the correctness audit's fixes (split-day returns, delisting returns, style exposures at row t) are pending, and this thesis is directly exposed to the split-day bug (a fake ±30-120% move inflates a stock's short-window volatility for weeks).*

## 1. Mechanism

When a stock's idiosyncratic volatility jumps above its own norm, disagreement and attention have spiked. With short-sale limits the optimists set the price, so the stock is overpriced while the burst lasts and drifts down as it fades. The score is minus the log ratio of recent to normal residual volatility; it should predict underperformance of volatility spikes over the following weeks, beyond what the 63-session volatility in the neutraliser removes.

Timing: every window ends at session t−1 (the catalogue's convention), so nothing of day t is read, not even the 15:30 snapshot. Each panel is built on rows ≤ s and delayed one session. All expressions pass `leak.assert_no_same_day_leak` on `leak.synthetic`.

Residual return (catalogue notation): `e_s = r_s − b·m_s − c·(I_s − m_s)`, `r` with `ret_suspect` bars removed, `m` the library's equal-weighted market, `I` the leave-one-out 2-digit-SIC mean (market where fewer than 5 other members), `(b, c)` from a no-intercept OLS over the 252 sessions ending at s−1 (≥ 120 observations). `iv_W` = std of `e` over W sessions (≥ 70% valid). `R(S, L) = ln(iv_S / iv_L)` with the L-window ending where the S-window starts.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_pr3_ivol_term_structure`. Each cell shows the version's gross Sharpe at its best half-life, then its unsmoothed gross Sharpe (h0), IC t (Newey-West), daily turnover at the best half-life, and net Sharpe. **Styled** = industry + beta, volatility and size (the headline; PR3 is not a style thesis). **Plain** = industry only. All rank-transformed, rank-sized. The best half-life was 20 sessions everywhere except `__rise` plain (10).

| Suffix | What is different | Why | Styled: gross · h0 · IC t · TO · net | Plain: gross · h0 · IC t · TO · net |
|---|---|---|---|---|
| (none) | −R(21, 252) | the catalogue's expected best | 0.10 · −0.03 · 1.2 · 0.053 · −0.37 | 0.08 · −0.02 · 2.1 · 0.052 · −0.39 |
| `__s5_l63` | −R(5, 63) | a short burst, the "weeks" horizon | 0.13 · 0.12 · 2.9 · 0.113 · −0.95 | −0.09 · 0.02 · 1.0 · 0.103 · −0.99 |
| `__s10_l126` | −R(10, 126) | middle lookback (plateau check) | 0.11 · 0.17 · 1.7 · 0.074 · −0.59 | 0.07 · 0.07 · 1.0 · 0.073 · −0.57 |
| `__s63_l252` | −R(63, 252) | slow rise, on the neutraliser's own window | −0.04 · −0.11 · −1.1 · 0.031 · −0.35 | −0.05 · −0.06 · 2.1 · 0.033 · −0.40 |
| `__rel` | −R(21, 252) on industry-relative log returns | the old `ivol` basis; does the factor model matter? | −0.02 · −0.21 · 0.7 · 0.053 · −0.51 | −0.00 · −0.15 · 1.2 · 0.052 · −0.49 |
| `__up` | −max(R, 0) | only a rise in volatility should hurt; a fall is PR4's thesis | 0.18 · 0.03 · −0.0 · 0.060 · −0.33 | 0.24 · 0.02 · 1.6 · 0.057 · −0.25 |
| `__mad` | ratio of mean absolute residuals | robust to single huge days (jumps, bad split-day returns) | 0.03 · −0.11 · 1.4 · 0.055 · −0.40 | 0.01 · −0.12 · 2.9 · 0.053 · −0.40 |
| `__har` | ln iv_21 minus a pooled HAR forecast (ln iv_5, iv_21, iv_126 at t−22; expanding pooled OLS) | "unexpected" volatility, net of the normal mean reversion of volatility | **0.40** · −0.10 · 2.3 · 0.072 · −0.29 | 0.09 · −0.18 · **4.0** · 0.067 · −0.27 |
| `__rise` | main score only where the 21-session residual return > 0 (NaN elsewhere) | the catalogue predicts the effect is strongest when the spike came with a rise (optimists set the price) | 0.10 · **0.36** · **3.5** · 0.039 · −0.33 | 0.14 · **0.55** · **4.7** · 0.048 · −0.40 |
| `__fall` | main score only where the 21-session residual return ≤ 0 | the mirror of `__rise` | 0.08 · −0.39 · −1.5 · 0.039 · −0.29 | 0.04 · −0.41 · −1.0 · 0.038 · −0.33 |
| `__xrev` | main score ⟂ 5- and 21-session returns (cross-sectional OLS) | is it short-term reversal in disguise? | 0.12 · −0.00 · 1.0 · 0.053 · −0.37 | 0.21 · 0.08 · 1.8 · 0.053 · −0.35 |
| `__rise_xrev` | `__rise` ⟂ 5- and 21-session returns, within the rising names | is `__rise` just reversal of winners? | −0.04 · 0.15 · 2.7 · 0.039 · −0.44 | −0.04 · 0.32 · 2.7 · 0.039 · −0.46 |

Every net Sharpe is negative. At 5 bps a side the turnover (4-11% a day) costs more than any of these earn gross.

## 3. What I learned

1. **The plain ratio carries almost nothing once 63-session volatility is neutralised.** The lookback sweep shows a flat zero, with no spike and no plateau: gross 0.13 / 0.11 / 0.10 / −0.04 for S = 5 / 10 / 21 / 63. The IC is positive (t 1-3) but too small to pay anything. The catalogue's own doubt applies: the old `ivol` result was not "volatility against its own norm".
2. **Neutralisation changes little for the ratio itself.** Styled and plain results are close, with a styled/plain P&L correlation of 0.55-0.88 (0.72 for the main), so the ratio is not a hidden vol-level bet. The exception is `__har`, where the correlation is only 0.31. Its plain IC (t 4.0) is much higher than its styled IC (t 2.3), yet its styled gross Sharpe is higher (0.40 vs 0.09). Part of the HAR surprise's IC is volatility level, and that part does not pay; the styled version keeps a smoother, slower piece.
3. **The sign depends on the direction of the move, as the catalogue predicted, and that is why the main score is zero.** Among names that rose over the spike window, a bigger spike predicts underperformance (`__rise`: IC t 3.5 styled, 4.7 plain; IC positive in 9 of 10 years styled, 10 of 10 plain). Among names that fell, a bigger spike predicts *out*performance (`__fall`: IC t −1.5 / −1.0, h0 gross −0.39). Unconditionally the two cancel.
4. **But much of the `__rise` / `__fall` pattern is short-term reversal.** In the rising group a bigger spike goes with a bigger rise, and in the falling group with a bigger fall, so reversal alone predicts exactly this pattern. Removing the 5- and 21-session returns within the rising group (`__rise_xrev`) keeps an IC t of 2.7 (IC 0.0024 vs 0.0031). However, its gross Sharpe falls to 0.15 / 0.32 at h0 and to about 0 smoothed. Clipping forward returns at ±25% cuts it to 0.05, and 96% of its P&L comes from name-days with a forward move above 30%. What is left after reversal is a few extreme names, possibly the split-day errors from the audit.
5. **`__rise` lives in the smaller half and in 2020-21, and decays within days.** Approximate P&L split (my diagnostic, h0): smaller half by 63-session dollar volume gives Sharpe 0.49, the larger half −0.01. By era: 2012-14 −0.22, 2015-19 0.05, 2020-21 1.24. The IC decays steadily from 0.0031 at lag 1 to 0.0013 at lag 10. The h0 gross of 0.36 / 0.55 drops to 0.2 at h2-h5, because the conditioning set (rising names) changes daily and the NaN in/out churns positions (h0 turnover 0.37).
6. **`__har` is the only unconditional reading with a steady, slow IC.** Its styled IC is flat at about 0.0013 from lag 1 to lag 10, and plain about 0.003. It is positive in 8 of 10 years (styled 8, plain 9). Its gross improves with smoothing (h0 −0.10 → h20 0.40), the profile of a 1-3 month signal. The evaluator's leg columns read long 0.9% and short −0.2% a year (styled), which suggests a long-led P&L, against the short-leg story of the thesis. I did not verify the sign convention of those columns, so treat this as a lead. It is not concentrated: the top 20 names give 23% of P&L, and clipping returns changes nothing.
7. **The robust (`__mad`) and industry-relative (`__rel`) versions are no better.** So the null main result is not caused by outliers or by the residual model. The split-day bug inflates the short window, but removing its influence does not uncover an edge.

## 4. Robustness of the chosen ones

- `__har`: same sign at every half-life from h5 up (styled 0.23 / 0.37 / 0.40 at h5 / h10 / h20), IC positive at lags 1-10, positive IC in 8 of 10 years. Size terciles of IC (styled, low / mid / high liquidity): 0.0007 / 0.0023 / 0.0010, so no small-name concentration. The h0 diagnostic by era is −0.03 / −0.42 / 0.26 (2012-14 / 2015-19 / 2020-21): weak and uneven unsmoothed. I did not test nearby HAR specifications (other component windows, or a 10-session target), for lack of time.
- `__rise`: IC positive in 9 of 10 years styled and 10 of 10 plain, and in all three liquidity terciles (styled 0.0037 / 0.0042 / 0.0015). But the P&L is small-half and 2020-21 heavy, and mostly shared with reversal (point 4).
- The main −R(21, 252): flat across lookbacks (point 1); nothing to be robust about.

## 5. `cf` result (2022-2023, one run, logged in `summary_cf.parquet`)

| Expression | Styled: gross · h0 · IC t · net | Plain: gross · h0 · IC t · net | By year (styled gross Sharpe at h20) |
|---|---|---|---|
| `__har` (main) | 0.89 · 0.02 · 1.6 · **+0.18** | 0.43 · −0.29 · 1.8 · +0.18 | 2022 −0.19, 2023 2.37 |
| `__rise` | −0.03 · −0.85 · −0.3 · −0.45 | 0.15 · −1.04 · −0.5 · −0.18 | 2022 −0.74, 2023 1.11 |
| −R(21, 252) | −0.00 · −0.46 · 0.4 · −0.49 | −0.09 · −0.93 · −0.1 · −0.47 | 2022 −0.87, 2023 1.24 |

- `__har` holds its sign and is the only expression with positive net returns. It again pays only when smoothed (h0 0.02 → h20 0.89), and the gross comes almost all from 2023. Two years is too short to call it confirmed. Its IC is concentrated in the middle liquidity tercile (styled 0.0019 / 0.0056 / 0.0002).
- `__rise` reverses on `cf`: h0 gross −0.85 / −1.04, IC slightly negative. Together with point 4 of section 3, I read its `ex` edge as mostly short-term reversal plus a few extreme names, not the thesis.
- The catalogue's main expression stays at zero.

## 6. Recommendation

- **Main: `r2_pr3_ivol_term_structure__har`.** Score: minus the unexpected idiosyncratic volatility (ln iv_21 above a pooled HAR forecast made 21 sessions earlier), styled neutralisation, held with a 20-session half-life. `ex` styled gross 0.40 (IC t 2.3); `cf` gross 0.89, net +0.18. It is a slow (1-3 month) signal, not the "weeks" signal the catalogue expected. Its P&L may lean on the long side rather than on the short leg of overpriced spikers (see section 3, point 6; leg sign convention unverified).
- **Runners-up:**
  - `__rise`: the thesis's own conditioning, best IC on `ex`. It failed on `cf` and is largely reversal; keep it for the model as an interaction with reversal, not as a stand-alone alpha.
  - −R(21, 252): the catalogue form, a clean null kept as the reference.
- **Expressions tried:** 12, all kept in the registry.
- **Levers if `__har` is kept** (judge on gross; net is about 0 on `ex`):
  - slower smoothing or a monthly rebalance (turnover 7% a day at h20, and the IC is flat out to lag 10, so a slower book loses little signal);
  - combine it with other slow risk signals rather than trade it alone.
- **For the user to judge:**
  - whether a 0.4 gross Sharpe on `ex` with an uneven era profile is worth a slot;
  - whether PR3's "spike → underperform" mechanism should be considered refuted at the daily-residual level. My reading: the simple ratio is dead under the 63-session volatility neutraliser, and what survives is "volatility above its predicted path", a slower effect;
  - whether to test HAR variants I skipped for time (other component windows, a 10-session target, `scale="vol"`).

## 7. Harness gaps and data problems

- **The split-day return bug hits this thesis directly.** A fake ±30-120% move enters both iv_S (for 21 sessions) and iv_L (for 252), first as a spike and then as a raised norm. `__mad` (robust) did not change the conclusion. `__rise_xrev` drew 96% of its P&L from name-days with forward moves above 30%, which may be those errors. Re-run after the fix.
- **No per-name or per-leg attribution in the evaluator.** The P&L concentration, the size-half split, the era split and the clipped-return check needed my own script (`diag.py` in the scratch folder, loading the saved scores). Clipped-return Sharpe and top-name share would be useful standard columns.
- **`by_year` reports gross Sharpe only at the best half-life,** and the registry is written only when the whole `library.run` batch ends, so nothing can be read mid-run.
- **Conditioned expressions that set NaN outside a subset churn positions** (`__rise` h0 turnover 0.37 against 0.08 at h2), because names enter and leave the subset daily. A "hold until the score leaves the subset for k days" option, or a z-transform with 0 outside, would express conditioning better. I did not try the z-transform form for lack of time.
- **Speed:** the 11-alpha `ex` batch took 30 minutes (about 5 minutes of setup and residual building, then 50-130 s a version, two versions per alpha). The 1-alpha `ex` run took 2 minutes, and the 3-alpha `cf` run 2 minutes.

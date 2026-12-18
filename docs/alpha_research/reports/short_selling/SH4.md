# SH4 · `svr_trend`: a stock that is acquiring short sellers

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18), under decision 14 (main chosen on h0 gross). Code: `src/veyra/research/alphas/r2/short_selling.py`, section SH4, appended after SH1, SH3, SH12, SH13 and SH14, which are untouched. SH4 reuses their helpers: SH14's `_tr14` (SH4's T as SH14 built it), `_qx14` and `_rrz14`; SH13's `_ea13`; SH12's `_A12`, `_rr12`, `_rrz`, `_floor_sd`; SH1's `_q_daily`, `_q_w`, `_offx`, `level`, `_resid`, `_half`. 35 expressions and 6 controls on `ex`; 3 on `cf`. Stored runs used as further controls: SH14's main (`__s42`) and 12-1 momentum (`__mom_ctrl`), SH12's 21-day reversal (`__rev21_ctrl`) and `−A_3` (`__a_ctrl`), SH13's `__1530_vollowa_ctrl`, SH1's main (`__ew10`), SH3's `__slow` and `__slow_large`, and `pca_s` (`r2_pa1_pca_s_ctrl`).*

## 1. Mechanism

The level of a stock's off-exchange short ratio is partly structural (venue mix, clientele, price). A rise against the stock's own norm means new short sellers have arrived, which the level cannot show, and the stock underperforms.
- **Score:** `raw = −T`, rank transform. `T = (M_s(q*) − m_l) / (sd_l / √s)`, clipped to ±5.
  - `q*` is the daily logit short ratio `SV / TV` minus its median over members (SH1's `_q_daily`; valid days only: bar not `ret_suspect`, `TV ≥ 5,000`, `SV ≤ TV`).
  - `M_s` is the mean over the last s sessions (at least 2s/3 valid days). `m_l` and `sd_l` are the mean and sd of the daily `q*` over the l sessions before the short window (at least l/2).
  - `sd_l` is floored at its 20th percentile across members, as SH14 did (the catalogue's `Z_w` floor). The unfloored formula as written (`__s42_nf`) gives the same result.
- **Windows:** the catalogue's (5, 63), (21, 126) and (63, 252), SH14's (42, 168), and a window curve (10, 63), (84, 252) and (126, 252).
- **Same as SH14 where the windows coincide.** SH4's q*-based T is SH14's `_tr14`, called directly (same cache key). So:
  - `r2_sh4_svr_trend` is SH14's `__t_ctrl`;
  - `__s42` is SH14's `__t42_ctrl`;
  - `__s63` is SH14's `__t63_ctrl`.

  The scores are identical on a seeded synthetic panel (checked in `leakneg.py`), and the `ex` results match SH14's to the second decimal (0.58, 0.99, 0.92 at h0).
- **`ln(sto)`** = ln(SV / sh). `sh` is the shares outstanding known at d: the point-in-time market cap (`fund("mcap")`) over the close, one session earlier, as in the catalogue.
  - I took it minus its daily median over members, as for `q*`, to remove the market-wide growth in FINRA volume.
- **Release-day blanking** (`xeaq`, `vwx`) is SH14's: `q*` (and, in the `vwx` forms, `SV` and `TV` in the volume-weighted sums) is blanked on rows a..a+4 of every earnings release. A release is XS18's event row a, a new SEC `eps_sue` or `revenue_sue`.
- **Volume-weighted forms:**
  - `vw`: the short window's mean is the volume-weighted `Q_s` = logit(ΣSV / ΣTV) minus its daily median, in place of the mean of daily `q*`.
  - `vw2`: the long window is volume-weighted too.
  - `vwx`: `vw` with the release days out of every input.

**Timing.** As in SH1 and SH14:
- FINRA's file for trade date d is known the next session. Every FINRA and bar quantity is built on the trade-date row d and delayed one row, so the score of t reads files and bars through t−1 only. Nothing of day t is used.
- **Look-back (decision 12):** at most 379 sessions, in the (126, 252) forms (126 + 252, plus the delay). Every other window is shorter. All within the 1,008-session cap.

**Smoothing (decision 14).** No smoothing was added to any score. The s- and l-session windows are the thesis's formation windows (the trend's two means), not smoothing.

**Leak checks** (`leakchk.py` and `leakneg.py` in the scratch folder `scale/SH4/`, copied from SH14's):
- `leak.check_alpha` reports every SH4 alpha "untestable on synthetic data": the synthetic ids match no FINRA row. This is the same as for SH1, SH3 and SH12-SH14, and `library.run` evaluated them with that warning.
- **Seeded by hand:**
  - The keys `r2sh_sv`, `r2sh_tv` and `r2sh_sx` hold a synthetic FINRA panel.
  - They are seeded as `post_cutoff` for the same-day test (day d's file is full-day data of row d), and as `seed` for the future-rows test and for the look-back test on `synthetic(T=1300)`.
  - All 41 alphas pass, with a finite score on 32-93% of synthetic cells (the gated halves 40%; the (126, 252) forms 32-36%).
  - The synthetic fundamentals carry `mcap` (the `sto` forms are finite on 51-89% of cells) and `eps_sue` (the release-blanked forms are finite on fewer cells than the unblanked ones).
- **Negative controls**, all caught by the seeded same-day test:
  - the main without its one-row delay;
  - the `ln(sto)` form without its delay;
  - the lagged T residualised on a return window that includes the close of t.
- `tests/test_alpha_lookback_static.py` reports no SH4 entry; no new grid parameter needed classifying. (It currently fails on two other theses' alphas, FL73 and FS90, which are not mine.)

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_sh4_svr_trend`. Batch numbers are in column B.
- **Batches:**
  - Batches 1-5 were planned before any result: the windows, `ln(sto)`, release-day blanking, the form at (42, 168), the halves and the level controls.
  - 6: after "volume weighting lifts (42, 168), release blanking lifts every window, the window curve still rises at 126, and `ln(sto)` is flat".
  - 7: after "volume weighting plus release blanking at (42, 168) is the best form".
- **Cell layout:** **gross Sharpe at h0** (the headline) · gross at the best-gross half-life (that half-life) · residual Sharpe at h0 after momentum and 5-day reversal · IC t (Newey-West, all names) · daily turnover at the best-net half-life · net Sharpe at the best-net half-life.
- **Versions:** Styled (industry + beta, volatility, size) is the headline; Plain is industry only.

| Suffix | B | What is different | Why | Styled: **h0** · best (h) · resid h0 · IC t · TO · net | Plain: **h0** · best (h) · resid h0 · IC t · TO · net |
|---|---|---|---|---|---|
| `(none)` | 1 | (s, l) = (21, 126), mean of daily q* (catalogue construction; = SH14 `__t_ctrl`) | the catalogue's expected best | **0.58** · 0.90 (h60) · 0.46 · 0.3 · 0.039 · 0.35 | **0.45** · 0.68 (h60) · 0.34 · 0.3 · 0.039 · 0.22 |
| `__s5` | 1 | (5, 63) | catalogue window; the doubt clause | **0.66** · 0.66 (h0) · 0.55 · -0.8 · 0.076 · -0.28 | **0.59** · 0.59 (h0) · 0.53 · -0.6 · 0.075 · -0.26 |
| `__s10` | 1 | (10, 63) | window curve | **0.55** · 0.57 (h60) · 0.44 · -0.9 · 0.062 · -0.13 | **0.49** · 0.49 (h0) · 0.39 · -0.7 · 0.062 · -0.15 |
| `__s42` | 1 | (42, 168) (= SH14 `__t42_ctrl`) | SH14's best window | **0.99** · 0.99 (h0) · 0.90 · 2.0 · 0.031 · 0.40 | **0.80** · 0.80 (h0) · 0.74 · 1.8 · 0.030 · 0.27 |
| `__s63` | 1 | (63, 252) (= SH14 `__t63_ctrl`) | catalogue window | **0.92** · 1.00 (h40) · 0.81 · 1.3 · 0.027 · 0.50 | **0.75** · 0.75 (h0) · 0.71 · 1.5 · 0.027 · 0.32 |
| `__s84` | 6 | (84, 252) | window curve (after B1: rising to 126) | **0.99** · 1.11 (h40) · 0.86 · 1.2 · 0.026 · 0.61 | **0.75** · 0.80 (h20) · 0.71 · 1.4 · 0.027 · 0.39 |
| `__s126` | 1 | (126, 252) | window curve | **1.15** · 1.15 (h0) · 1.01 · 0.7 · 0.030 · 0.55 | **0.83** · 0.83 (h0) · 0.79 · 1.1 · 0.029 · 0.35 |
| `__sto` | 2 | (21, 126), T of ln(sto) = ln(SV / sh) | catalogue variant | **0.04** · 0.07 (h5) · -0.00 · 1.0 · 0.056 · -0.61 | **0.06** · 0.06 (h0) · 0.01 · 2.0 · 0.055 · -0.57 |
| `__sto_s5` | 2 | (5, 63), ln(sto) | catalogue variant | **0.24** · 0.24 (h5) · 0.26 · 2.6 · 0.074 · -0.68 | **0.16** · 0.20 (h5) · 0.16 · 2.6 · 0.089 · -0.60 |
| `__sto_s42` | 2 | (42, 168), ln(sto) | catalogue variant | **-0.03** · -0.03 (h0) · -0.11 · -0.2 · 0.045 · -0.66 | **-0.13** · -0.13 (h0) · -0.20 · 1.2 · 0.045 · -0.69 |
| `__sto_s63` | 2 | (63, 252), ln(sto) | catalogue variant | **-0.26** · -0.26 (h0) · -0.42 · -1.2 · 0.028 · -0.77 | **-0.36** · -0.36 (h0) · -0.40 · 0.9 · 0.028 · -0.82 |
| `__sto_s42_xtv` | 6 | (42, 168), T(ln sto) ⟂ T(ln TV/sh) | after B2: is ln(sto) flat because of its turnover part? | **0.90** · 0.90 (h0) · 0.77 · 1.8 · 0.033 · -0.05 | **0.65** · 0.65 (h0) · 0.55 · 1.9 · 0.032 · -0.13 |
| `__xeaq` | 3 | (21, 126), q* with release days a..a+4 blanked | XS19; SH14 found it helped at 63 | **0.63** · 0.91 (h60) · 0.50 · 0.6 · 0.040 · 0.35 | **0.50** · 0.68 (h60) · 0.40 · 0.6 · 0.039 · 0.23 |
| `__s5_xeaq` | 3 | (5, 63), release days blanked | same | **0.92** · 0.92 (h0) · 0.82 · -0.0 · 0.075 · -0.15 | **0.87** · 0.87 (h0) · 0.81 · 0.2 · 0.074 · -0.16 |
| `__s42_xeaq` | 3 | (42, 168), release days blanked | same | **1.06** · 1.06 (h0) · 0.97 · 2.1 · 0.031 · 0.42 | **0.86** · 0.86 (h0) · 0.80 · 1.9 · 0.030 · 0.28 |
| `__s63_xeaq` | 3 | (63, 252), release days blanked | same | **1.00** · 1.00 (h0) · 0.88 · 1.4 · 0.027 · 0.49 | **0.81** · 0.81 (h0) · 0.77 · 1.6 · 0.027 · 0.32 |
| `__s126_xeaq` | 6 | (126, 252), release days blanked | same, at the slowest window | **1.16** · 1.16 (h0) · 1.02 · 0.6 · 0.030 · 0.55 | **0.84** · 0.84 (h0) · 0.80 · 1.0 · 0.029 · 0.36 |
| `__s42_nf` | 4 | (42, 168), sd_l not floored | the catalogue's formula as written | **1.00** · 1.00 (h0) · 0.92 · 2.0 · 0.031 · 0.42 | **0.81** · 0.81 (h0) · 0.75 · 1.8 · 0.030 · 0.28 |
| `__s42_d` | 4 | (42, 168), plain change M_s − m_l, unscaled | size of the change or its surprise? | **0.99** · 0.99 (h0) · 0.91 · 2.0 · 0.031 · 0.40 | **0.80** · 0.80 (h0) · 0.74 · 1.8 · 0.030 · 0.27 |
| `__s42_z` | 4 | (42, 168), z transform | shape | **0.89** · 0.89 (h0) · 0.81 · 2.1 · 0.031 · 0.40 | **0.71** · 0.71 (h0) · 0.66 · 1.9 · 0.030 · 0.26 |
| `__s42_vw` | 4 | (42, 168), short window volume-weighted (Q_42) | SH3/SH12: volume weighting helped | **1.14** · 1.14 (h0) · 1.08 · 3.8 · 0.031 · 0.42 | **0.98** · 0.98 (h0) · 0.94 · 3.2 · 0.030 · 0.34 |
| `__s42_xoffx` | 4 | (42, 168), T ⟂ {T(offx), T(ln TV/sh)} | new shorting net of a venue-mix and turnover shift | **0.73** · 0.73 (h0) · 0.62 · 1.2 · 0.031 · 0.16 | **0.51** · 0.51 (h0) · 0.43 · 0.8 · 0.031 · 0.03 |
| `__s42_xrev` | 4 | (42, 168), T ⟂ {RR_42/σ, RR_21/σ, RR_5/σ} | the trend net of the price moves it follows | **0.83** · 0.88 (h60) · 0.79 · 2.1 · 0.031 · 0.37 | **0.66** · 0.67 (h60) · 0.67 · 1.8 · 0.030 · 0.27 |
| `__s42_small` | 5 | (42, 168), less liquid half (gated) | liquidity halves | **0.70** · 0.70 (h0) · 0.71 · 1.2 · 0.033 · 0.24 | **0.62** · 0.62 (h0) · 0.63 · 1.4 · 0.032 · 0.07 |
| `__s42_large` | 5 | (42, 168), more liquid half (gated) | mirror | **0.87** · 0.92 (h60) · 0.75 · 2.3 · 0.030 · 0.50 | **0.78** · 0.81 (h40) · 0.70 · 1.8 · 0.029 · 0.46 |
| `__s5_vw` | 6 | (5, 63), volume-weighted short window | after B4: vw plateau | **0.98** · 0.98 (h0) · 0.89 · 0.7 · 0.075 · -0.20 | **0.91** · 0.91 (h0) · 0.87 · 0.8 · 0.074 · -0.15 |
| `__vw` | 6 | (21, 126), volume-weighted short window | vw plateau | **0.91** · 0.98 (h60) · 0.81 · 2.4 · 0.039 · 0.43 | **0.78** · 0.80 (h60) · 0.71 · 2.0 · 0.038 · 0.33 |
| `__s63_vw` | 6 | (63, 252), volume-weighted short window | vw plateau | **1.00** · 1.02 (h40) · 0.90 · 2.8 · 0.028 · 0.52 | **0.89** · 0.89 (h0) · 0.84 · 2.4 · 0.027 · 0.41 |
| `__s126_vw` | 6 | (126, 252), volume-weighted short window | vw plateau | **1.27** · 1.27 (h0) · 1.16 · 2.3 · 0.030 · 0.61 | **1.06** · 1.06 (h0) · 1.02 · 1.9 · 0.034 · 0.49 |
| `__s42_vw2` | 6 | (42, 168), both windows volume-weighted | a consistent vw baseline | **1.00** · 1.00 (h0) · 0.90 · 2.6 · 0.032 · 0.16 | **0.81** · 0.81 (h0) · 0.73 · 2.2 · 0.031 · 0.04 |
| `__s42_vwx` | 6 | (42, 168), volume-weighted short window, release days out of every input | vw and release blanking together | **1.26** · 1.26 (h0) · 1.19 · 4.0 · 0.031 · 0.48 | **1.06** · 1.06 (h0) · 1.01 · 3.4 · 0.030 · 0.39 |
| `__s5_vwx` | 7 | (5, 63), vw + release days out | after B6: plateau of the best form | **1.06** · 1.06 (h0) · 0.96 · 0.9 · 0.074 · -0.13 | **1.05** · 1.05 (h0) · 0.99 · 1.2 · 0.073 · -0.08 |
| `__vwx` | 7 | (21, 126), vw + release days out | plateau | **1.02** · 1.02 (h0) · 0.91 · 2.8 · 0.039 · 0.45 | **0.87** · 0.87 (h0) · 0.80 · 2.5 · 0.038 · 0.36 |
| `__s63_vwx` | 7 | (63, 252), vw + release days out | plateau | **1.14** · 1.14 (h0) · 1.03 · 3.1 · 0.026 · 0.55 | **1.01** · 1.01 (h0) · 0.96 · 2.8 · 0.027 · 0.43 |
| `__s126_vwx` | 7 | (126, 252), vw + release days out | plateau | **1.29** · 1.29 (h0) · 1.18 · 2.2 · 0.030 · 0.61 | **1.07** · 1.07 (h0) · 1.03 · 2.0 · 0.030 · 0.49 |
| `__a21_ctrl` | 5 | control: −M_21(a), SH12's abnormal ratio level | level of the abnormal ratio | **0.62** · 0.62 (h0) · 0.51 · -0.1 · 0.053 · -0.03 | **0.48** · 0.48 (h0) · 0.37 · -0.3 · 0.052 · -0.07 |
| `__a42_ctrl` | 5 | control: −M_42(a) | same, at 42 | **0.69** · 0.69 (h0) · 0.64 · 1.2 · 0.043 · -0.15 | **0.56** · 0.56 (h0) · 0.50 · 0.9 · 0.043 · -0.16 |
| `__lvl42_ctrl` | 5 | control: −(M_42(q*) ⟂ K), SH1's structural level | the window's level, not its change | **0.89** · 0.89 (h0) · 0.71 · 1.6 · 0.024 · 0.53 | **0.96** · 0.96 (h0) · 0.85 · 2.2 · 0.023 · 0.61 |
| `__tvto42_ctrl` | 2 | control: (42, 168) T of ln(TV / sh) | the turnover part of ln(sto) | **-0.41** · -0.41 (h2) · -0.44 · -1.0 · 0.046 · -0.99 | **-0.42** · -0.42 (h2) · -0.45 · 0.5 · 0.046 · -0.95 |
| `__offx42_ctrl` | 6 | control: (42, 168) T of the off-exchange share | the venue-mix shift | **-0.29** · -0.21 (h5) · -0.43 · -0.6 · 0.031 · -0.67 | **-0.45** · -0.40 (h5) · -0.52 · -1.5 · 0.030 · -0.72 |
| `__vwgap42_ctrl` | 7 | control: −(Q_42 − M_42(q*)) | what volume weighting adds, no trend | **0.45** · 0.45 (h0) · 0.49 · 5.5 · 0.029 · -0.33 | **0.41** · 0.41 (h0) · 0.53 · 3.9 · 0.027 · -0.14 |

**Turnover.** The TO column is at the best-net half-life (h40-h60 for most rows). Unsmoothed (h0), daily turnover is:
- 0.09 for the main `__s42_vwx` and the plain (42, 168) form;
- 0.05 for `__s126_vwx`;
- 0.14 for the catalogue's (21, 126) form;
- 0.41 for `__s5_vwx` and 0.37 for `__s5`.

At 5 bps a side the h0 cost of the main is about 2.3% a year against about 1.4% gross, so it is net-negative at h0. Smoothed, the q* forms from 21 sessions up are net-positive at the best-net half-life (0.35-0.61; the main 0.48), except `__s42_vw2` and `__s42_xoffx` (0.16). The `ln(sto)` forms are net-negative everywhere.

## 3. What I learned

1. **The catalogue's expected best window, (21, 126), is the weakest of the slow ones (0.58 at h0), and it is the abnormal-ratio level, not a trend.**
   - The window curve of the plain form (styled h0) for s = 5 / 10 / 21 / 42 / 63 / 84 / 126 is 0.66 / 0.55 / 0.58 / 0.99 / 0.92 / 0.99 / 1.15. It has a trough at 10-21 and a plateau from 42 up.
   - (21, 126) has P&L correlation 0.88 with `−M_21(a)` (`__a21_ctrl`) and 0.80 with `−M_42(a)`. It keeps −0.27 after the level controls (`−M_21(a)`, `−M_42(a)`, SH1's level at 42 and `__ew10`, SH12's `−A_3`).
   - Its by-year pattern is the abnormal ratio's: 1.76, 1.59, 3.53 in 2012-14, then −0.81 to 1.07 with four negative years in 2015-21. This is the same late fade SH12 found for `−a` and SH3 for its fast band.
2. **The doubt clause: (5, 63) has the same P&L sign as the slower windows on `ex`, but it is a different signal, and it reversed on `cf`.**
   - On `ex`, `__s5` earns 0.66 at h0 (`__s5_vwx` 1.06). Its IC is negative (t −0.8; −0.9 at (10, 63)) while the slower windows' is positive (t 0.7-2.0 for the plain forms from 42 sessions up, 4.0 for the main).
   - It is a one-session signal: the half-life curve falls from 0.66 at h0 to 0.37 at h2. Its turnover is 0.37-0.41 a day.
   - Its short side earns nothing (Sharpe 0.03 for `__s5` against 1.17 for the long side).
   - It is positive in 2012-17 and negative in 2018-21 (`__s5`: −0.11, −0.93, −0.28, −0.36).
   - It is SH12's abnormal ratio: P&L correlation 0.84 between `__s5_vwx` and SH12's `−A_3`, and a residual of −0.10 after the level controls.
   - On `cf` `__s5_vwx` earns **−1.41 at h0** (section 5).
   - So the catalogue's doubt is borne out in substance: short bursts of off-exchange shorting are not the informed drift. Only the slow trend (42 sessions and up) is the thesis.
3. **`ln(sto)` is flat because it adds a turnover trend with the opposite sign.**
   - The `ln(sto)` forms earn 0.24 / 0.04 / −0.03 / −0.26 at s = 5 / 21 / 42 / 63.
   - `ln(sto) = ln(svr) + ln(TV / sh)`. The trend of off-exchange turnover alone (`__tvto42_ctrl`) earns −0.41: stocks whose trading rises outperform. This cancels the short-ratio trend.
   - `ln(sto)`'s trend net of the turnover trend (`__sto_s42_xtv`) earns 0.90, close to the ratio form (0.99).
   - So the short-ratio form is the right one; short turnover mixes in an attention effect with the opposite sign.
4. **Release days blur the trend at every window** (XS19: around releases, off-exchange short volume behaves like buying).
   - Blanking rows a..a+4 of every release in `q*` lifts the h0 Sharpe at every window:

     | s | 5 | 21 | 42 | 63 | 126 |
     |---|---|---|---|---|---|
     | without blanking | 0.66 | 0.58 | 0.99 | 0.92 | 1.15 |
     | release days blanked | 0.92 | 0.63 | 1.06 | 1.00 | 1.16 |

   - SH14 saw the gain only at 63 in its product. For the trend alone it is consistent, and largest at 5, where the release-week bursts weigh most.
5. **Volume-weighting the short window helps at every window, and most of the gain is the weighting itself.**
   - The volume-weighted short window `Q_s` in place of the mean of daily ratios lifts the h0 Sharpe:

     | s | 5 | 21 | 42 | 63 | 126 |
     |---|---|---|---|---|---|
     | plain | 0.66 | 0.58 | 0.99 | 0.92 | 1.15 |
     | volume-weighted short window (`vw`) | 0.98 | 0.91 | 1.14 | 1.00 | 1.27 |

     At 42 the IC t rises from 2.0 to 3.8. SH14 found volume weighting hurt its product at 63; for the trend alone it helps everywhere.
   - With the long window volume-weighted too (`__s42_vw2`), the gain is gone (1.00). So part of what `vw` adds is the gap between the volume-weighted and the plain mean, not the trend.
   - That gap alone, `−(Q_42 − M_42(q*))` (`__vwgap42_ctrl`), earns 0.45 at h0 with IC t 5.5: shorting concentrated on heavy-volume days is bearish.
   - The main keeps 0.88 after the plain (42, 168) trend and 0.80 after both the plain trend and the gap. So `vwx` carries information beyond both.
6. **The best form combines both: `__s42_vwx`, 1.26 styled / 1.06 plain at h0, IC t 4.0, every year positive.**
   - Its window plateau (styled h0) for s = 5 / 21 / 42 / 63 / 126 is 1.06 / 1.02 / 1.26 / 1.14 / 1.29. The plain version gives 1.05 / 0.87 / 1.06 / 1.01 / 1.07.
7. **What the trend is net of:**
   - **Price.** Residualising T on the 42-, 21- and 5-session industry-relative returns (`__s42_xrev`) takes 0.99 to 0.83. Part of the trend's P&L comes through its link to past moves, but most is not.
   - **Venue mix and turnover.** Residualising on the trends of the off-exchange share and of off-exchange turnover (`__s42_xoffx`) takes 0.99 to 0.73. Both controls earn negative alone (−0.29 and −0.41).
   - **Scaling and shape.** Neither matters: without the sd floor 1.00, the unscaled change `M_s − m_l` 0.99, z in place of rank 0.89.
8. **Both sides earn.** SH14 found that its product's short side carried everything; for the trend alone it does not.
   - `__s42_vwx` at h0: the long side's Sharpe is 1.33 (0.8% a year), the short side's 0.96 (0.6%), each against the equal-weighted market.
   - Plain `__s42`: 1.03 / 0.77. `__s126_vwx`: 1.02 / 1.35.
   - The catalogue's (21, 126) form is all long side (0.99 against 0.09), like SH1's level: lightly shorted names earn more than heavily shorted ones lose.
9. **Liquidity: stronger in the more liquid names**, as SH3 found for its bands and against SH1's level.
   - `__s42_vwx` by liquidity tercile (h0 Sharpe): 0.40 / 0.74 / 0.98 (low / mid / high).
   - The gated halves of the plain (42, 168) form: `__s42_small` 0.70, `__s42_large` 0.87.
10. **The 2020-21 squeezes did not hurt the slow forms.** h0 gross:

    | Expression | 2020 | 2021 |
    |---|---|---|
    | `__s42_vwx` (main) | 0.50 | 1.35 |
    | `__s126_vwx` | 0.03 | 1.89 |
    | plain `__s42` | 0.57 | 1.97 |
    | `__s5` | −0.28 | −0.36 |
    | catalogue (21, 126) | 0.26 | 0.01 |

    - No GME, AMC or other meme name-day is among the main's ten largest.
11. **Bad bars.**
    - The main's largest name-days are real biotech and takeover jumps: ITCI 2019-12-23 (+193%), AIMT 2020-08-31 (+172%), ITMN 2014-02-25 (a gain), ICPT 2014-01-09, MDGL 2018-05-31. None is flagged `suspect`.
    - The top 1% of name-days give 11% of absolute P&L, and the ±30% clip raises the Sharpe to 1.44.
    - `__s126_vwx`'s list holds GTAT 2014-10-06 (−93%, flagged `suspect`), a real bankruptcy, also in SH3's report.

## 4. Robustness of the chosen ones

- **`__s42_vwx` (main):**
  - **Half-life curve, styled:** 1.26 / 1.12 / 1.00 / 0.91 / 0.90 / 0.98 / 0.99 for h = 0, 2, 5, 10, 20, 40, 60 (plain 1.06 / 0.95 / 0.85 / 0.78 / 0.77 / 0.83 / 0.81). It is flat after a small h0 bump, as SH14 found for these slow forms.
  - **Both neutralisations agree:** 1.26 / 1.06 at h0, residual after momentum and 5-day reversal 1.19 / 1.01, styled-plain P&L correlation 0.89.
  - **Eras (h0):** 2.48 (2012-14), 0.93 (2015-19), 0.50 (2020), 1.36 (2021).
  - **By year (h0):** 2.05, 2.51, 2.89, 0.55, 1.54, 1.35, 1.02, 0.25, 0.50, 1.35. Ten of ten years are positive.
  - **Plateau:** across windows (1.02-1.29 from s = 21 to 126) and across neighbouring forms (`__s42_vw` 1.14, `__s42_xeaq` 1.06, `__s63_vwx` 1.14).
  - **P&L correlations (h0):**
    - 0.92 with plain `__s42`, 0.85 with `__s63_vwx`, 0.54 with `__s126_vwx`, 0.26 with `__s5_vwx`;
    - the level of the abnormal ratio: 0.74 with `−M_42(a)` and 0.49 with `−M_21(a)`;
    - the structural level: 0.55 with SH1's level at 42 and 0.59 with SH1's main `__ew10`;
    - 0.67 with SH3's `__slow` (E_42 − E_168, another trend) and 0.52 with `__slow_large`;
    - 0.61 with SH14's main;
    - 0.27 with the volume-weighting gap and 0.20 with SH12's `−A_3`;
    - 0.10 with SH13's `__1530_vollowa_ctrl`;
    - 0.07 with 21-day reversal, −0.02 with 12-1 momentum and 0.05 with `pca_s`.
  - **Residual Sharpe (h0)** after regressing the daily P&L on:

    | Controls | Residual |
    |---|---|
    | 21-day reversal and 12-1 momentum | 1.20 |
    | SH13's `__1530_vollowa_ctrl` | 1.03 |
    | SH14's main | 0.76 |
    | reversal, momentum, SH14's main and SH13's control | 0.70 |
    | the level controls (`−M_21(a)`, `−M_42(a)`, SH1's level at 42, SH1's `__ew10`, SH12's `−A_3`) | 0.68 |
    | SH3's `__slow` and `__slow_large` | 0.63 |
    | reversal, momentum, the level controls, SH14 and SH13 | 0.42 |
    | all of the above plus SH3's two bands and `pca_s` | 0.32 |

  - For comparison, plain `__s42` keeps 0.02 after everything. The increment over the existing short-flow alphas is in the volume-weighted, release-free form.
- **`__s126_vwx` (runner-up, the slow window):**
  - Half-life curve, styled: 1.29 / 1.22 / 1.17 / 1.13 / 1.10 / 1.03 / 0.95 (plain 1.07 to 0.67).
  - Eras 1.65 / 1.52 / 0.03 (2020) / 1.89 (2021). Years 2013, 2015 and 2020 are about 0 (0.03, −0.09, 0.03).
  - IC t 2.2. Liquidity terciles 0.37 / 1.04 / 0.65.
  - P&L correlation 0.54 with the main and 0.80 with SH3's `__slow`. It is the most orthogonal to the level controls: residual 0.83 after them, 0.60 after everything.
- **`__s5_vwx` (runner-up, the fast window of the doubt clause):**
  - Half-life curve 1.06 / 0.76 / 0.71 / 0.71 / 0.67 / 0.67 / 0.66: a one-session signal.
  - Eras 2.17 / 1.06 / 0.14 (2020) / −0.19 (2021).
  - P&L correlation 0.26 with the main and 0.84 with SH12's `−A_3`. Residual −0.10 after the level controls.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

The main was fixed before `cf`.

| Suffix | B | What is different | Why | Styled: **h0** · best (h) · resid h0 · IC t · TO · net | Plain: **h0** · best (h) · resid h0 · IC t · TO · net |
|---|---|---|---|---|---|
| `__s42_vwx` | 6 | (42, 168), volume-weighted short window, release days out of every input | vw and release blanking together | **0.77** · 1.22 (h60) · 0.79 · 0.9 · 0.033 · 0.76 | **0.44** · 0.91 (h60) · 0.54 · 0.5 · 0.033 · 0.59 |
| `__s126_vwx` | 7 | (126, 252), vw + release days out | plateau | **1.23** · 1.79 (h40) · 1.23 · 2.0 · 0.027 · 1.37 | **1.06** · 1.39 (h40) · 1.19 · 1.7 · 0.027 · 1.08 |
| `__s5_vwx` | 7 | (5, 63), vw + release days out | plateau of the best form; the doubt clause | **-1.41** · 1.24 (h60) · -1.45 · -1.7 · 0.071 · 0.52 | **-1.29** · 0.69 (h60) · -1.35 · -1.5 · 0.071 · 0.19 |

- **By year** (styled, h0 / best gross):
  - `__s42_vwx`: 2022 0.96 / 1.78, 2023 0.56 / 0.62.
  - `__s126_vwx`: 2022 1.90 / 2.51, 2023 0.54 / 1.09.
  - `__s5_vwx`: 2022 −0.75 / 1.32, 2023 −2.18 / 1.14.
- **Half-life curves, styled:**
  - `__s42_vwx`: 0.77 / 0.83 / 0.86 / 0.88 / 0.89 / 1.03 / 1.22;
  - `__s126_vwx`: 1.23 / 1.30 / 1.41 / 1.51 / 1.64 / 1.79 / 1.76;
  - `__s5_vwx`: −1.41 / −0.99 / −0.48 / 0.01 / 0.55 / 0.83 / 1.24.
- **The main holds its sign but weakens at h0:** 0.77 styled and 0.44 plain, positive in both years. Smoothed it is 1.22 at h60 (net 0.76). Both sides earn (long side Sharpe 0.89, short 0.51). By liquidity tercile it is 0.14 / −0.02 / 1.16: all in the most liquid third.
- **The slow runner-up holds and improves:** `__s126_vwx` earns 1.23 styled and 1.06 plain at h0, residual 1.23, IC t 2.0, positive in both years, and 1.79 at h40 (net 1.37). It is the runner-up that did better on `cf`; per the rule it is not promoted.
- **The fast runner-up reverses at h0** (−1.41 styled, −1.29 plain, IC t −1.7). It is positive only smoothed (1.24 at h60). This is the doubt clause on `cf`: the 5-session trend is not the slow shorting signal. It goes the way of SH3's fast band and SH12's `−a`, which also faded after 2017 and failed on `cf`.

## 6. Recommendation

- **Main: `r2_sh4_svr_trend__s42_vwx`.**
  - Score: minus the trend of the stock's off-exchange short ratio. The short window is the volume-weighted logit short ratio over the last 42 sessions; the baseline is the mean and sd of the daily ratio over the 168 sessions before them. The five sessions from each earnings release are left out of every input. Rank transform, styled neutralisation, unsmoothed.
  - **Why it was chosen:** on `ex` h0 gross it ties with `__s126_vwx` (1.26 against 1.29 styled, 1.06 against 1.07 plain). I chose it for its consistency within that tie: IC t 4.0 against 2.2, ten of ten years positive against seven clearly positive, and residual 1.20 against 1.15 after reversal and momentum.
  - `ex`: 1.26 styled / 1.06 plain at h0 (also the best-gross half-life), residual 1.19 / 1.01. It keeps 0.32 after every control.
  - `cf`: 0.77 / 0.44 at h0, 1.22 at h60.
- **Runners-up:**
  - `__s126_vwx`: the same form at (126, 252).
    - `ex` 1.29 / 1.07; `cf` 1.23 / 1.06 at h0 and 1.79 at h40.
    - It is the most orthogonal reading (0.60 after every control). It did better on `cf`; per the rule it is not promoted, but on both windows' evidence it is the stronger input.
  - `__s5_vwx`: the catalogue's fast window in the same form.
    - `ex` 1.06 / 1.05; `cf` −1.41 at h0.
    - It is SH12's abnormal ratio under another name, not the thesis.
- **Expressions tried:** 35 plus 6 controls, all kept in the registry. Stored controls from SH1, SH3 and SH12-SH14 and `pca_s` were also used. The catalogue's own form (`r2_sh4_svr_trend`, (21, 126)) is 0.58 / 0.45.
- **For the user to judge:**
  - **The thesis holds at the quarterly scale and above, not at the catalogue's monthly scale.** (21, 126) is the abnormal-ratio level, which faded after 2014. The trend from 42 sessions up is a stable, slow signal (flat half-life curves, turnover 5-9% a day at h0), and it held on `cf`.
  - **Overlap with the existing short-flow alphas is large.** The plain trend is spanned by them: it keeps 0.02 after the level controls, SH3's slow band, SH14 and the reversals. The volume-weighted, release-free form keeps 0.32 (main) to 0.60 (`__s126_vwx`).
    - For the combined model, SH4's distinct contribution is the release-free, volume-weighted reading.
    - SH14's products are this trend restricted to risers, and SH3's `__slow` is the same trend as an EWMA band, so all three should be read as one cluster.
  - **The doubt clause:** the fast window (5, 63) shares the sign of the slow ones only in `ex` P&L, not in IC. It faded after 2017 and reversed on `cf`. It should be treated as SH9/SH12's abnormal-ratio signal, not as SH4.
  - **Volume weighting** has a part of its own: shorting concentrated on heavy-volume days (`__vwgap42_ctrl`, IC t 5.5, 0.45 at h0). It may deserve its own thesis-level test (SH6's "steady against bursts" is the nearest catalogue idea).
  - **Costs:** net-negative at h0 (turnover 0.09 a day for the main). Net-positive smoothed: 0.48 at the best-net half-life on `ex`, 0.76 on `cf`. Strategy-level smoothing costs these slow forms little.

## 7. Harness gaps or data problems

- **The leak gate still cannot test FINRA-based alphas** (all "untestable", as for SH1, SH3 and SH12-SH14). I seeded the FINRA arrays myself and added three negative controls (section 1). Seeding `r2sh_sv`, `r2sh_tv` and `r2sh_sx` as `post_cutoff` in `leak.disk_inputs` would close this for the catalogue.
- **`tests/test_alpha_lookback_static.py` fails today** on two other theses' alphas (FL73 half-lives without a cut-off, FS90 "93 quarters"). SH4 adds nothing to it.
- **Shares outstanding for `sto`:** there is no share-count field on the panel. I used `fund("mcap") / close` one session back, as the catalogue defines `sh`. It is finite wherever the market cap is.
- **No data problems:** the largest name-days are real moves. The one `suspect` day among the runners-up' top ten (GTAT, 2014) is a real bankruptcy.

# PM7 `tug_resid_z`: intraday strength against overnight strength

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: `src/veyra/research/alphas/r2/px_momentum.py`, section PM7 (appended after PM6; PM1, PM2, PM6 and PM10 untouched). PM6's `_pm6_series`, `_pm6_sign`, `_pm6_xs`, PM1's `_pm1_window` and `_pm1_mask`, and PM10's `_leg_lr` and `_resid` are reused. 28 expressions registered, all evaluated on `ex`; 3 run once on `cf`.*

## 1. Mechanism

Gains made overnight come from attention-driven buyers at the open; gains made during the session come from institutions accumulating. The first is overpriced and fades; the second continues (adapted from Lou, Polk & Skouras 2019, "A tug of war", and the old `tug_12m`, whose sign is known: overnight minus intraday was −1.03).

**Construction (catalogue main):**
- `xi = lr_id − ind(lr_id)`, `xo = lr_on − ind(lr_on)`. `ind` is the 2-digit SIC mean over that session's members with data (at least 5, else the member mean). Suspect bars are removed.
- `Zi = T_xi(252, 21)`, `Zo = T_xo(252, 21)` at u = t−1: the window sum over u−251…u−21 divided by its standard deviation × √231.
- Score = `rk(Zi) − rk(Zo)` (ranks over the universe of t), then z-scored.

**Timing:**
- Every window ends at t−22 (t−1 for `__w63s0`).
- The masks (liquidity half, nominal price, past winners/losers) use data through t−1 (the loser split uses the 12-1 total T-stat, through t−22).
- Nothing of day t is read, not even the 15:30 snapshot.
- All 28 pass `leak.check_alpha` (same-day, future rows, 4-year look-back) and `tests/test_alpha_lookback_static.py`. These are price-only alphas, so the synthetic panel exercises them fully. The longest window is 378 + 21 sessions (`__w378`, `__losers_w378`).

**Sparse rows:** no PM7 score has an empty session. The gated forms are NaN outside their subset (`ops.gate`), but the subset holds hundreds of names every day. So the coordinator's all-NaN-on-empty-days rule (2026-12-18) changes nothing here.

**VWAP:** not used.

## 2. Expressions tried (`ex`, 2012-2021)

Names start with `r2_pm7_tug_resid_z`. **Styled** = industry + beta, volatility and size (the headline; PM7 is not a style thesis). **Plain** = industry only.

Each cell reads, in order:
- gross Sharpe at the best-gross half-life (that half-life in brackets);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal (`mr_resid_sharpe`, at the best-gross half-life);
- IC in % (Newey-West t in brackets);
- turnover;
- net Sharpe (best-net half-life).

The last column gives the styled momentum beta (`mr_beta_mom`). Gated rows show the all-names IC; their subset IC t is listed under the table. Batch 1 = the first 13 rows (planned before any result), batch 2 = the next 9, batch 3 = the last 6.

| Suffix | What is different / why | Styled | Plain | β mom |
|---|---|---|---|---|
| (main) | catalogue (a): `rk(Zi) − rk(Zo)`, 12-1 | 0.81 (h60) · 0.56 · 0.78 · 0.25 (3.0) · 0.021 · 0.48 | 0.18 (h60) · −0.07 · 0.32 · 0.38 (2.8) · 0.020 · 0.01 | 0.14 |
| `__w126` | catalogue (b): 6-1 | 0.68 (h60) · 0.24 · 0.62 · 0.11 (1.4) · 0.024 · 0.33 | 0.02 (h60) · −0.21 · 0.09 · 0.21 (1.7) · 0.023 · −0.18 | 0.15 |
| `__w63s0` | catalogue (c): last 63 sessions, no skip | 0.27 (h60) · −0.43 · 0.30 · −0.06 (−0.7) · 0.028 · −0.09 | −0.18 (h60) · −0.40 · −0.07 · 0.06 (0.4) · 0.027 · −0.39 | 0.11 |
| `__on` | catalogue (d): overnight leg alone, `−rk(Zo)` | 0.15 (h60) · −0.05 · 0.70 · −0.29 (−2.7) · 0.021 · −0.09 | 0.03 (h60) · −0.19 · 0.26 · −0.20 (−1.4) · 0.020 · −0.12 | −0.35 |
| `__id` | intraday leg alone, `rk(Zi)` (contrast) | 0.54 (h60) · 0.45 · 0.47 · 0.69 (4.5) · 0.023 · 0.37 | 0.15 (h60) · 0.02 · 0.25 · 0.82 (3.7) · 0.021 · 0.03 | 0.63 |
| `__half` | catalogue (e): `rk(Zi) − 0.5 rk(Zo)` | 0.73 (h60) · 0.55 · 0.71 · 0.45 (4.1) · 0.022 · 0.48 | 0.19 (h60) · −0.02 · 0.32 · 0.58 (3.4) · 0.021 · 0.04 | 0.34 |
| `__bench_old` | raw 12-1 sums, intraday minus overnight, ranked (old `tug_12m`, sign flipped) | 0.80 (h60) · 0.68 · 0.75 · 0.42 (4.2) · 0.023 · 0.52 | 0.25 (h60) · 0.07 · 0.36 · 0.50 (3.4) · 0.022 · 0.08 | 0.26 |
| `__diff_t` | T-stat of the daily tug `xi − xo` (one series, joint scale) | 0.76 (h60) · 0.51 · 0.72 · 0.36 (3.8) · 0.022 · 0.49 | 0.18 (h60) · −0.05 · 0.30 · 0.49 (3.2) · 0.021 · 0.03 | 0.27 |
| `__sign` | up/down-day balance of each leg (PM6: consistency beat size) | 0.59 (h60) · 0.31 · 0.51 · 0.35 (4.1) · 0.022 · 0.25 | 0.18 (h60) · −0.03 · 0.30 · 0.52 (3.8) · 0.020 · 0.01 | 0.11 |
| `__xmom` | main with total 12-1 T-stat regressed out (PM6 `__xmom`'s twin) | 0.72 (h60) · 0.45 · 0.80 · 0.09 (1.2) · 0.021 · 0.36 | 0.15 (h60) · −0.15 · 0.30 · 0.18 (1.6) · 0.020 · −0.05 | −0.01 |
| `__on_xmom` | overnight leg with total momentum out: overnight share at fixed total | 0.52 (h60) · 0.25 · 0.78 · −0.03 (−0.4) · 0.021 · 0.18 | 0.17 (h60) · −0.06 · 0.37 · 0.14 (1.1) · 0.020 · −0.00 | −0.12 |
| `__on_small` | overnight leg, less liquid half only (catalogue: stronger there) | 0.50 (h40) · 0.23 · **1.00** · −0.09 (−1.3) · 0.025 · 0.25 | 0.29 (h60) · 0.00 · 0.54 · −0.09 (−1.1) · 0.022 · 0.10 | −0.30 |
| `__on_lowpx` | overnight leg, below-median nominal price only (retail-heavy) | 0.40 (h60) · 0.29 · 0.94 · −0.03 (−0.4) · 0.026 · 0.17 | 0.20 (h60) · 0.06 · 0.46 · 0.02 (0.2) · 0.024 · 0.03 | −0.36 |
| `__beta` | legs on beta- and industry-adjusted residuals (overnight premium loads on beta) | 0.71 (h60) · 0.48 · 0.66 · 0.23 (2.8) · 0.021 · 0.39 | 0.16 (h60) · −0.11 · 0.23 · 0.32 (2.6) · 0.020 · −0.04 | 0.16 |
| `__sizecond` | tug in the less liquid half, `rk(Zi)` alone in the more liquid half (catalogue's size prediction as one score) | 0.79 (h60) · 0.60 · 0.80 · 0.46 (4.3) · 0.022 · 0.54 | 0.24 (h60) · 0.02 · 0.38 · 0.57 (3.5) · 0.021 · 0.08 | 0.34 |
| `__sum` | unscaled industry-relative leg sums | 0.86 (h60) · 0.68 · 0.81 · 0.27 (3.2) · 0.022 · 0.55 | 0.26 (h60) · 0.03 · 0.38 · 0.37 (2.8) · 0.021 · 0.08 | 0.15 |
| `__raw` | T-stats of the raw legs (no industry step) | 0.80 (h60) · 0.55 · 0.75 · 0.21 (2.4) · 0.021 · 0.46 | 0.01 (h60) · −0.29 · 0.04 · 0.23 (1.8) · 0.020 · −0.20 | 0.15 |
| `__winners` | gated: past winners only (12-1 total T-stat above the median) | 0.35 (h60) · −0.13 · 0.35 · 0.01 (0.1) · 0.023 · −0.01 | −0.02 (h60) · −0.55 · 0.12 · −0.02 (−0.2) · 0.021 · −0.22 | 0.03 |
| `__losers` | gated: past losers only | 0.97 (h60) · 0.84 · 0.98 · 0.15 (2.5) · 0.025 · 0.62 | 0.35 (h60) · 0.25 · 0.49 · 0.28 (3.2) · 0.023 · 0.16 | 0.06 |
| `__w189` | 9-1 (plateau) | 0.77 (h60) · 0.49 · 0.71 · 0.20 (2.5) · 0.022 · 0.43 | 0.12 (h60) · −0.14 · 0.23 · 0.30 (2.3) · 0.021 · −0.06 | 0.15 |
| `__w378` | 18-1 (plateau) | 0.76 (h60) · 0.73 · 0.78 · 0.34 (4.0) · 0.020 · 0.44 | 0.18 (h60) · 0.10 · 0.36 · 0.53 (3.6) · 0.019 · 0.01 | 0.12 |
| `__m12_7` | months 12-7 | 0.79 (h60) · 0.51 · 0.81 · 0.21 (2.8) · 0.024 · 0.43 | 0.38 (h60) · 0.12 · 0.57 · 0.33 (2.8) · 0.023 · 0.18 | 0.05 |
| `__losers_sum` | `__losers` on unscaled leg sums | 0.98 (h60) · 0.89 · 0.98 · 0.15 (2.3) · 0.026 · 0.66 | 0.37 (h60) · 0.28 · 0.51 · 0.23 (2.7) · 0.024 · 0.20 | 0.06 |
| `__losers_w126` | `__losers`, legs 6-1 (split stays 12-1) | 0.87 (h60) · 0.47 · 0.87 · 0.14 (2.3) · 0.028 · 0.51 | 0.24 (h60) · 0.01 · 0.33 · 0.19 (2.2) · 0.026 · 0.03 | 0.09 |
| `__losers_w378` | `__losers`, legs 18-1 | 0.94 (h0) · 0.94 · 0.95 · 0.23 (3.8) · 0.029 · 0.54 | 0.38 (h0) · 0.38 · 0.55 · 0.35 (3.7) · 0.028 · 0.15 | 0.06 |
| **`__losers_third`** | gated: bottom third by 12-1 total T-stat | **1.02** (h60) · **0.98** · **1.06** · 0.18 (3.1) · 0.027 · **0.70** | **0.47** (h60) · **0.37** · **0.62** · 0.27 (3.6) · 0.025 · **0.29** | 0.05 |
| `__loserw` | ungated: main × (1 − pct(total 12-1)), losers count fully, winners not at all | 0.96 (h60) · 0.83 · 0.97 · 0.24 (3.2) · 0.023 · 0.66 | 0.29 (h60) · 0.12 · 0.44 · 0.35 (2.8) · 0.021 · 0.13 | 0.20 |
| `__sizecond_sum` | `__sizecond` on unscaled sums | 0.83 (h60) · 0.71 · 0.83 · **0.48 (4.5)** · 0.023 · 0.59 | 0.31 (h60) · 0.12 · 0.47 · 0.56 (3.6) · 0.022 · 0.15 | 0.36 |

Subset IC t (`ic_event_t_nw`, styled) of the gated rows: `__on_small` −0.9, `__on_lowpx` −0.3, `__winners` −0.1, `__losers` 2.8, `__losers_sum` 3.0, `__losers_w126` 2.2, `__losers_w378` 4.1, `__losers_third` 3.5.

## 3. What I learned

1. **The catalogue main works on `ex` (0.81 styled, residual 0.78), but it is PM6's `__xmom` again.**
   - Its daily P&L correlates 0.95 with `r2_pm6_id_mom_term__xmom` (styled, best half-life; 0.94 at h0, 0.91 plain).
   - It correlates 0.66 with `__sign_xboth`, 0.67 with the PM6 main, and about 0 with `pca_s` (`r2_pa1_pca_s_ctrl`, −0.04).
   - Arithmetic: total ≈ intraday + overnight, so "intraday rank minus overnight rank" and "intraday with total regressed out" are close to the same bet.
   - It shares `__xmom`'s weaknesses: plain 0.18; styled negative in 2019, 2020 and 2021 (−0.61 / −0.47 / −0.45); P&L in the least liquid tercile (1.11 / 0.47 / −0.05).
   - The old `tug_12m`, re-benchmarked (`__bench_old`), is the same book (correlation 0.92): 0.80, with the better h0 (0.68).
2. **Why the overnight leg looks useless close-to-close: its information is split across the next day.** I ranked the next day's overnight and open-to-close returns separately (scratch `diag.py`, `ex` rows only, daily rank IC):

   | Score | next overnight | next open-to-close | next close-to-close |
   |---|---|---|---|
   | `−Zo` (overnight leg) | −3.1% (t −18.5) | +0.9% (t 5.6) | −0.2% (t −1.1) |
   | `Zi` (intraday leg) | +0.1% (t 0.4) | +1.0% (t 4.7) | +0.8% (t 3.7) |
   | main | −1.8% (t −13.0) | +1.1% (t 8.9) | +0.4% (t 3.0) |

   - This is Lou-Polk-Skouras's tug of war, very strongly:
     - a stock with overnight strength keeps rising overnight;
     - it gives part of that back in the session.
   - Held close to close, the two halves cancel. The overnight leg's close-to-close IC is about 0 (−0.2%), and negative in the liquid half (−0.30%).
   - Over 21 days the same: −9.3% overnight and +4.9% intraday for `−Zo`.
   - What the overnight leg contributes to the P&L is a momentum hedge:
     - its momentum beta is −0.35;
     - `__on` is 0.15 gross but 0.70 after momentum and reversal;
     - adding it to `Zi` lowers the main's momentum beta from 0.63 to 0.14.
   - The strong part of the signal (t −18 on the next overnight return) is not reachable with close-to-close execution (section 7).
3. **The catalogue's predictions:**
   - **The overnight leg is stronger in the bottom half: yes, but only as a hedge.**
     - `__on_small` is 0.50 styled with a residual Sharpe of 1.00, against 0.15 for `__on`.
     - Its subset IC is still negative (t −0.9).
     - By tercile, `__on`'s styled P&L is 0.85 / −0.19 / −0.24 (low / mid / high liquidity).
   - **Low-priced names:** `__on_lowpx` is similar (0.40, residual 0.94, IC ≈ 0).
   - **The overnight leg has the wrong sign in 2020-2021: yes** (`__on` −0.71 / −1.40 styled), as the catalogue feared. Overnight strength persisted in the retail years.
   - **Is everything Zi? Mostly, close-to-close.** `Zi` alone carries the IC (0.69 vs 0.25 for the main). The main's extra styled Sharpe comes from dropping momentum risk, not from overnight information.
4. **Where the thesis earns: among past losers, not among winners.**
   - The thesis is written about gains ("a stock whose gains came overnight ... fades"). Split by the 12-1 total return:
     - `__winners` gives 0.35 styled, h0 −0.13, plain −0.02;
     - `__losers` gives 0.97, h0 0.84, residual 0.98, plain 0.35.
   - The next-day split explains it (`diag2.py`). Among losers, `−Zo`'s overnight continuation is weaker (−2.2% vs −3.2% among winners) and its intraday fade is about as strong (+1.2% vs +1.0%), so the close-to-close IC is positive among losers (+0.39%) and not among winners (−0.15%).
   - **The short side earns** (`__losers_third` styled long −0.03, short 0.66). A past loser that was bid up at the open but sold during the session keeps underperforming. A loser that held up intraday does not beat the market.
   - My reading: the "overnight buyers are wrong" story holds for dip-buying in losers. Among winners, overnight strength is overnight momentum, which continues.
5. **The loser form is a plateau, not a spike:**

   | Loser variant | Styled (h0) | Plain (h0) |
   |---|---|---|
   | bottom half (`__losers`) | 0.97 (0.84) | 0.35 (0.25) |
   | bottom third (`__losers_third`) | 1.02 (0.98) | 0.47 (0.37) |
   | unscaled sums (`__losers_sum`) | 0.98 (0.89) | 0.37 (0.28) |
   | smooth weight, no gate (`__loserw`) | 0.96 (0.83) | 0.29 (0.12) |
   | legs 6-1 (`__losers_w126`) | 0.87 (0.47) | 0.24 (0.01) |
   | legs 18-1 (`__losers_w378`) | 0.94 (0.94) | 0.38 (0.38) |

   - Momentum beta 0.05-0.09 for the gated forms; residual Sharpe ≈ gross.
6. **Scaling, industry and beta:**
   - Unscaled sums beat the T-stats slightly (`__sum` 0.86 / h0 0.68 vs 0.81 / 0.56), as in PM6.
   - The industry step matters only for the plain version (`__raw` plain 0.01 vs 0.18).
   - Beta-adjusting the legs hurts a little (0.71).
   - The joint-scale daily tug (`__diff_t`, 0.76) and the up/down-day balance (`__sign`, 0.59) are no better: unlike PM6, consistency does not help here.
7. **The catalogue's size prediction as one score (`__sizecond`, `__sizecond_sum`) is the steadiest all-names form.**
   - It has the best IC t of the thesis (4.3-4.5 styled) and the best plain IC.
   - 2019-21 is about flat (−0.48 / −0.02 / 0.21 for `__sum`), against −0.6 / −0.5 / −0.5 for the main.
   - Its styled P&L is spread over the terciles (0.97 / 0.52 / 0.16).
   - But it keeps a momentum beta of 0.36 and correlates 0.91 with the PM6 main (it is mostly `Zi`).
8. **Window:**
   - 6-1 0.68, 9-1 0.77, 12-1 0.81, 18-1 0.76, months 12-7 0.79 (plain 0.38, momentum beta 0.05).
   - The 63-session no-skip form (`__w63s0`) fails at h0 (−0.43): its h0 P&L correlates −0.63 with the 21-day reversal control (`r2_pr2_lowrisk_short_leg_kink__rev21_ctrl`). It is a short one-month-reversal bet.
9. **Data check (`__losers_third`):**
   - The largest name-days are real moves, none flagged suspect: PVAC in March 2020 (oil crash, +146% / −49%), WATT 2017-12-27, PTLA and AIMT (takeovers in 2020), KOSS (June 2021 meme).
   - The top 10 names hold 7% of the P&L.
   - The top 1% of name-days holds 19% of the absolute P&L.
   - Clipping daily returns at ±30% barely moves it (1.02 → 1.03).

## 4. Robustness of the chosen ones (`ex`)

- **Half-lives (`__losers_third`, styled):** 0.98 / 0.95 / 0.96 / 0.97 / 0.99 / 1.01 / 1.02 from h0 to h60 (plain 0.37-0.47). The IC is flat from lag 1 to 20 (0.0017-0.0024).
- **Sub-periods (styled gross at the best half-life), 2012 → 2021:**

  | Expression | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | `__losers_third` | 1.63 | 1.71 | 3.38 | 0.23 | 2.07 | 1.78 | 1.30 | 0.36 | −0.83 | 0.03 |
  | `__loserw` | 1.55 | 1.90 | 2.15 | 0.95 | 1.88 | 1.30 | 2.04 | −0.28 | −0.47 | 0.27 |
  | `__sizecond_sum` | 2.06 | 1.84 | 1.19 | 1.21 | 1.12 | 0.92 | 2.08 | −0.48 | −0.02 | 0.21 |
  | main | 1.93 | 1.91 | 0.97 | 0.48 | 2.41 | 0.76 | 2.80 | −0.61 | −0.47 | −0.45 |

  - Every form is weaker from 2019 on; 2020 is the one losing year of `__losers_third`.
  - Plain `__losers_third`: positive in 9 of 10 years (2020 −1.97).
- **Neutralisations:** styled is about twice plain throughout. The loser forms keep the most plain Sharpe (0.35-0.47); the main keeps 0.18.
- **Size (`__losers_third`, styled P&L by liquidity tercile):** 0.85 / 0.71 / 0.10 (plain 0.32 / 0.36 / 0.36). The IC is positive in every tercile, both ways.
- **Factor overlap (P&L correlation, styled best half-life, `ex`):**

  | | PM6 main | PM6 `__xmom` | PM6 `__sign_xboth` | PM6 `__sign_xmom` | overnight momentum (PM6 `__bench_on`) | 21-day reversal | `pca_s` |
  |---|---|---|---|---|---|---|---|
  | main | 0.67 | **0.95** | 0.66 | 0.70 | −0.11 | −0.15 | −0.04 |
  | `__losers_third` | 0.33 | 0.70 | 0.57 | 0.48 | −0.30 | −0.08 | −0.03 |
  | `__sizecond_sum` | 0.91 | 0.86 | 0.41 | 0.71 | 0.33 | −0.26 | −0.07 |

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Same cell format as section 2.

| Expression | Styled | Plain | Styled gross by year 2022 / 2023 (best h) |
|---|---|---|---|
| `__losers_third` (main pick) | **0.92** (h0) · 0.92 · **0.93** · 0.16 (1.2) · 0.065 · 0.29 | **1.08** (h20) · 0.87 · **1.36** · 0.24 (1.3) · 0.038 · **0.90** | 0.04 / 1.80 |
| `__sizecond_sum` | 0.33 (h10) · 0.24 · 0.27 · 0.33 (1.5) · 0.033 · 0.05 | 0.53 (h2) · 0.46 · 0.86 · 0.75 (2.2) · 0.032 · 0.37 | 0.55 / 0.13 |
| catalogue main | 0.51 (h2) · 0.44 · 0.49 · 0.15 (0.7) · 0.025 · 0.13 | 0.80 (h2) · 0.70 · 1.06 · 0.43 (1.5) · 0.034 · 0.55 | 0.17 / 0.89 |

- **All three stay positive at every half-life, both ways.**
  - `__losers_third` styled: 0.92 at h0, falling to 0.46 at h60.
  - `__losers_third` plain: 0.87-1.08.
- **The pick holds best:** residual after momentum and reversal 0.93 styled and 1.36 plain, net positive both ways.
  - Its P&L leans on 2023 (styled 0.04 in 2022).
  - The `ex` short-side character holds: long −0.16, short 0.65.
- **One difference from `ex`: the liquidity profile flipped.** On `cf` the P&L comes from the most liquid tercile (styled 0.17 / 0.37 / 1.03), where on `ex` it came from the least liquid. For the main the tercile Sharpes were 1.11 / 0.47 / −0.05 on `ex` and −0.23 / 0.33 / 1.03 on `cf`.
- **The IC t is low on two years** (1.2 styled for the pick).
- **Unlike PM6 `__xmom`** (flat on `cf`), its near-twin the PM7 main is 0.51 / 0.80 here, so the tug did not die in 2022-23.

## 6. Recommendation

- **Main: `r2_pm7_tug_resid_z__losers_third`.** The catalogue's tug (`rk(Zi) − rk(Zo)`, 12-1, industry-relative T-stats), traded among the bottom third of past 12-1 losers only.
  - `ex`: styled 1.02 (h60) / 0.98 (h0), residual 1.06, momentum beta 0.05; plain 0.47 / 0.37.
  - `cf`: styled 0.92 / plain 1.08, residual 0.93 / 1.36.
  - It sits on a plateau of loser forms (half, third, smooth weight, unscaled sums, 12-1 and 18-1 legs: 0.94-1.02 styled).
- **Runners-up:**
  - **`r2_pm7_tug_resid_z__sizecond_sum`:** the catalogue's own size prediction (tug in the less liquid half, intraday leg alone in the more liquid half) on unscaled sums. Best IC t (4.5) and steadiest all-names form on `ex` (0.83 / h0 0.71). Weaker on `cf` (0.33 / 0.53). It is mostly intraday momentum (P&L correlation 0.91 with the PM6 main).
  - **The catalogue main, `r2_pm7_tug_resid_z`:** 0.81 / 0.56 on `ex`, 0.51 / 0.80 on `cf`. In effect the same book as PM6 `__xmom` (correlation 0.95), so it adds little to the library beside PM6.
  - Not run on `cf`: `__loserw` (ungated smooth loser weight, 0.96 / 0.83), the all-names alternative to the pick if the user prefers no gate.
- **Expressions tried:** 28, all registered and evaluated on `ex`.
- **How PM7 differs from PM6's `__xmom` and `__sign_xboth`:**
  - The catalogue form does not differ: it is the same intraday-against-overnight bet reached from the other side (0.95 / 0.66).
  - What PM7 adds is the loser conditioning: `__losers_third` correlates 0.70 with `__xmom` and 0.57 with `__sign_xboth`, and it earns more both ways.
  - It shows the tug is a losers' effect. Among winners, overnight strength is overnight momentum and does not fade close-to-close.
- **For the user to judge:**
  - Whether the thesis should be read as "overnight dip-buying in losers fades", which is what earns. The catalogue's "overnight gains fade" fails among winners.
  - The gate uses plain 12-1 momentum, so the pick is an interaction of two price signals; the later model could learn it from the tug and momentum as inputs.
  - **Costs:** net 0.70 styled at h60 on `ex` (turnover 2.7% a day). On `cf` the best gross was at h0 with turnover 6.5%; at h60 it is 0.46 gross. Levers: a slower rebalance (the IC is flat to lag 20), the more liquid two thirds.

## 7. Harness gaps and data problems

- **The tug's strongest information is not tradable with close-to-close execution.**
  - The overnight leg predicts the next overnight return with t −18 and the next open-to-close return with t +5.6, in opposite directions. The evaluator holds from close to close, so the two cancel.
  - Trading the next session's open-to-close only (enter at the open, exit at the close) or its overnight only (close to open) would need an execution mode the harness does not have.
  - I did not build one. The diagnostic is in `diag.py` in the scratch folder.
- **The half-life grid stops at 60.** 60 was the best half-life for almost every `ex` expression. On `cf` the best moved to h0-h20.
- **No data problems found.** The top name-days are genuine (oil crash, takeovers, meme stocks), none flagged suspect.
- **Controls:**
  - `r2_pa1_pca_s_ctrl` and a 21-day reversal control (`r2_pr2_lowrisk_short_leg_kink__rev21_ctrl`) were on the current panel and used.
  - The old `tug_12m` was not, so it was re-benchmarked as `__bench_old`.

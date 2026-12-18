# PM6 `id_mom_term`: intraday-return momentum, industry-relative

*Round-2 implementation, 2026-12-18, on the rebuilt panel (2026-12-17/18). Code: `src/veyra/research/alphas/r2/px_momentum.py`, section PM6 (appended after PM2; PM1, PM2 and PM10 untouched, PM1's `_pm1_window` and `_pm1_mask` and PM10's `_leg_lr` and `_resid` reused). 30 expressions registered, all evaluated on `ex`; 3 run once on `cf`.*

## 1. Mechanism

Institutions trade during the session, so their information shows up in open-to-close returns. Overnight returns carry more retail noise from the open. The intraday part of the past year's return should therefore continue (adapted from Lou, Polk & Skouras 2019). The old `mom_id_12m` (a raw 12-1 intraday sum) was the best 12-month price idea in the old library.

**Construction (catalogue main):**
- `x[s] = lr_id[s] − ind(lr_id)[s]`.
  - `lr_id` is the open-to-close log return, with suspect bars removed.
  - `ind` is the 2-digit SIC mean over that session's members with data. It needs at least 5 members; otherwise the member mean is used, as the catalogue says.
- Score at t: `T_x(252, 21)` at u = t−1. That is the sum of `x` over u−251…u−21, divided by (its standard deviation × √231). It is then z-scored.

**Timing:**
- Every window ends at t−22 (t−6 for `__skip5`). Nothing of day t is read, not even the 15:30 snapshot.
- The volume weights of `__dvw` use the volume of the same past day against the 63 sessions before it.
- All 30 pass `leak.check_alpha` (same-day, future rows, 4-year look-back) and `tests/test_alpha_lookback_static.py`. The longest window is 378 + 21 sessions (`__w378`), plus 63 for `__avg63`.

**VWAP:** no expression uses it.

## 2. Expressions tried (`ex`, 2012-2021)

Names start with `r2_pm6_id_mom_term`. **Styled** = industry + beta, volatility and size (the headline; PM6 is not a style thesis). **Plain** = industry only.

Each cell reads, in order:
- gross Sharpe at the best-gross half-life (that half-life in brackets);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal (`mr_resid_sharpe`, at the best-gross half-life);
- IC in % (Newey-West t in brackets);
- turnover;
- net Sharpe (best-net half-life).

Most rows use the z transform; `__bench_old` is ranked, as the old alpha was. "Balance" means the share of up days minus the share of down days. Rows are in the order run: batch 1 = the first 12, batch 2 = the next 10, batch 3 = the next 6, batch 4 = the last 2.

| Suffix | What is different / why | Styled | Plain |
|---|---|---|---|
| (main) | catalogue main: T-stat of the industry-relative intraday return, 12-1 | 0.55 (h60) · 0.44 · 0.50 · 0.70 (4.5) · 0.023 · 0.39 | 0.17 (h60) · 0.03 · 0.28 · 0.82 (3.7) · 0.022 · 0.05 |
| `__w126` | catalogue (b): 6-1 months | 0.54 (h60) · 0.34 · 0.56 · 0.54 (3.7) · 0.026 · 0.38 | 0.21 (h60) · 0.05 · 0.34 · 0.66 (3.2) · 0.025 · 0.09 |
| `__m12_7` | catalogue (c): months 12-7 (echo) | 0.52 (h60) · 0.38 · 0.35 · 0.46 (3.8) · 0.025 · 0.30 | 0.19 (h60) · 0.05 · 0.28 · 0.53 (3.0) · 0.024 · 0.04 |
| `__bench_old` | catalogue (d): raw 12-1 intraday sum, ranked (old `mom_id_12m`) | 0.57 (h60) · 0.48 · 0.51 · 0.75 (4.5) · 0.024 · 0.41 | 0.22 (h60) · 0.07 · 0.35 · 0.84 (3.8) · 0.023 · 0.10 |
| `__raw` | T-stat of the raw intraday return: does the industry adjustment help? | 0.57 (h60) · 0.48 · 0.56 · 0.72 (4.5) · 0.023 · 0.42 | 0.18 (h60) · 0.07 · 0.29 · 0.87 (3.9) · 0.022 · 0.07 |
| `__beta` | catalogue (e): own beta × market intraday return removed, then industry | 0.57 (h60) · 0.46 · 0.56 · 0.70 (4.6) · 0.023 · 0.41 | 0.19 (h60) · 0.06 · 0.32 · 0.84 (4.0) · 0.021 · 0.08 |
| `__sum` | unscaled sum: does the volatility scaling matter? | 0.61 (h60) · 0.54 · 0.57 · 0.72 (4.8) · 0.026 · 0.46 | 0.27 (h60) · 0.14 · 0.44 · 0.82 (3.9) · 0.024 · 0.16 |
| `__clip` | daily `x` winsorised at 3 sd (of the 252 days before): PM10 found that intraday jumps reverse | 0.55 (h60) · 0.42 · 0.49 · 0.75 (4.9) · 0.023 · 0.39 | 0.20 (h60) · 0.05 · 0.34 · 0.89 (4.1) · 0.021 · 0.08 |
| `__sign` | up/down-day balance of `x`: steady accumulation, not a few days | 0.59 (h60) · 0.51 · 0.53 · **0.87 (6.8)** · 0.022 · 0.40 | 0.29 (h60) · 0.20 · 0.45 · 1.05 (5.9) · 0.021 · 0.15 |
| `__xmom` | main with the total-return 12-1 T-stat regressed out each day: what intraday adds to momentum | **0.79** (h60) · 0.51 · **0.74** · 0.24 (3.0) · 0.022 · **0.47** | 0.07 (h60) · −0.25 · 0.13 · 0.21 (1.7) · 0.021 · −0.13 |
| `__large` | gated: more liquid half (catalogue: stronger here) | 0.49 (h0) · 0.49 · 0.36 · 0.49 (4.4) · 0.023 · 0.31 | 0.06 (h60) · 0.01 · 0.07 · 0.52 (3.3) · 0.021 · −0.04 |
| `__small` | gated: less liquid half (mirror) | 0.65 (h60) · 0.43 · 0.66 · 0.33 (3.5) · 0.025 · 0.46 | 0.36 (h60) · 0.12 · 0.57 · 0.47 (3.6) · 0.023 · 0.22 |
| `__bench_tot` | benchmark: T-stat of the industry-relative total return, 12-1 | 0.35 (h60) · 0.33 · −0.07 · 0.88 (4.5) · 0.024 · 0.22 | 0.08 (h60) · 0.07 · −0.04 · 0.92 (3.5) · 0.022 · −0.01 |
| `__bench_on` | benchmark: the same on the overnight return | 0.04 (h0) · 0.04 · −0.51 · 0.29 (2.7) · 0.029 · −0.26 | 0.18 (h0) · 0.18 · 0.04 · 0.19 (1.4) · 0.034 · −0.03 |
| `__xon` | main with the overnight 12-1 T-stat regressed out: pure intraday information | 0.46 (h60) · 0.37 · 0.27 · 0.79 (4.5) · 0.024 · 0.32 | 0.16 (h60) · 0.07 · 0.26 · 0.91 (3.7) · 0.022 · 0.06 |
| `__sign_xmom` | `__sign` with the total-return 12-1 T-stat regressed out each day | 0.73 (h60) · **0.58** · 0.70 · 0.56 (**8.3**) · 0.022 · 0.41 | **0.35** (h60) · 0.18 · 0.44 · 0.64 (7.0) · 0.021 · 0.13 |
| `__w189` | lookback plateau: 9-1 | 0.58 (h60) · 0.44 · 0.62 · 0.64 (4.2) · 0.024 · 0.42 | 0.21 (h60) · 0.08 · 0.39 · 0.75 (3.5) · 0.023 · 0.10 |
| `__w378` | lookback plateau: 18-1 | 0.58 (h60) · 0.52 · 0.52 · 0.71 (4.7) · 0.022 · 0.41 | 0.16 (h60) · 0.12 · 0.29 · 0.93 (4.2) · 0.020 · 0.05 |
| `__skip5` | one-week skip: the catalogue says the last month reverses | 0.51 (h60) · 0.28 · 0.46 · 0.63 (3.9) · 0.023 · 0.35 | 0.13 (h60) · −0.06 · 0.23 · 0.78 (3.4) · 0.021 · 0.02 |
| `__skip42` | two-month skip | 0.56 (h60) · 0.50 · 0.46 · 0.67 (4.7) · 0.023 · 0.39 | 0.19 (h60) · 0.08 · 0.31 · 0.81 (3.8) · 0.022 · 0.08 |
| `__dvw` | each day's `x` weighted by relative dollar volume (cap 5×): institutional days count more | 0.51 (h60) · 0.40 · 0.37 · 0.30 (2.3) · 0.023 · 0.32 | 0.14 (h60) · −0.00 · 0.14 · 0.28 (1.6) · 0.021 · 0.01 |
| `__avg63` | main averaged over 63 sessions: h60 was best everywhere, so try a slower book | 0.56 (h60) · 0.49 · 0.44 · 0.67 (4.6) · 0.022 · 0.39 | 0.20 (h60) · 0.09 · 0.32 · 0.81 (3.9) · 0.021 · 0.08 |
| `__bench_sign_tot` | benchmark: balance of the industry-relative total return (frog-in-the-pan-like) | 0.44 (h5) · 0.43 · 0.26 · 0.99 (6.6) · 0.028 · 0.25 | 0.20 (h5) · 0.19 · 0.36 · 1.12 (5.7) · 0.027 · 0.07 |
| `__bench_sign_on` | benchmark: the same on the overnight return | 0.23 (h0) · 0.23 · −0.07 · 0.35 (3.2) · 0.029 · −0.05 | 0.18 (h0) · 0.18 · 0.08 · 0.22 (1.5) · 0.028 · −0.01 |
| `__sign_tot_xmom` | total-return balance with the total 12-1 T-stat out: the leg-free counterpart of `__sign_xmom` | 0.48 (h5) · 0.46 · 0.31 · 0.67 (8.4) · 0.028 · 0.17 | 0.20 (h10) · 0.19 · 0.14 · 0.68 (6.7) · 0.027 · −0.05 |
| `__sign_xboth` | intraday balance with the total 12-1 T-stat and the total-return balance both out: the intraday-specific part | 0.72 (h60) · 0.34 · **0.81** · 0.18 (3.2) · 0.021 · 0.31 | 0.34 (h60) · 0.02 · 0.51 · 0.28 (3.3) · 0.021 · 0.11 |
| `__sign_w126` | balance, 6-1 (plateau) | 0.58 (h60) · 0.42 · 0.59 · 0.71 (6.0) · 0.026 · 0.39 | 0.31 (h60) · 0.17 · 0.49 · 0.87 (5.2) · 0.025 · 0.17 |
| `__sign_w378` | balance, 18-1 (plateau) | 0.59 (h60) · 0.53 · 0.51 · 0.86 (6.8) · 0.021 · 0.39 | 0.28 (h60) · 0.22 · 0.43 · 1.09 (6.1) · 0.020 · 0.14 |
| `__sign_xmom_w126` | `__sign_xmom`, 6-1 (balance and control) | 0.65 (h60) · 0.44 · 0.59 · 0.44 (7.3) · 0.025 · 0.31 | 0.27 (h60) · 0.12 · 0.31 · 0.51 (5.9) · 0.025 · 0.02 |
| `__sign_xmom_w378` | `__sign_xmom`, 18-1 | 0.61 (h60) · 0.52 · 0.62 · 0.58 (8.4) · 0.021 · 0.30 | 0.31 (h60) · 0.22 · 0.45 · 0.70 (7.3) · 0.020 · 0.10 |

Gated rows: the IC column is the all-names IC. The subset IC t (`ic_event_t_nw`, styled) is 4.7 for `__large` and 3.5 for `__small`.

## 3. What I learned

1. **The catalogue main works, and it beats total-return momentum on the same footing.**
   - Main: styled 0.55 (h0 0.44). The same construction on the total return (`__bench_tot`) gives 0.35 (h0 0.33).
   - More to the point, the residual Sharpe after the momentum and reversal books is 0.50 for intraday, against −0.07 for total momentum.
   - The IC is positive in all 10 years. The gross Sharpe is positive in 8 of 10 (styled, best half-life): 2012 1.35, 2013 1.45, 2014 0.67, 2015 1.53, **2016 −0.54**, 2017 1.11, 2018 1.32, **2019 −0.52**, 2020 0.21, 2021 0.30. The two losing years are the momentum-unfriendly ones.
   - The decay is flat: IC 0.0070 at lag 1 and 0.0070 at lag 12. The best half-life is 60, the end of the grid, for every non-gated variant.
2. **Why intraday beats total: the overnight leg carries momentum risk without its premium.**
   - Overnight momentum alone (`__bench_on`) is 0.04 styled, with a residual Sharpe of −0.51.
   - Regressing the overnight T-stat out of the intraday score (`__xon`) makes the score *worse* (0.46), with a higher momentum beta (0.83 vs 0.67). The two legs are negatively correlated across stocks (the tug of war), so the intraday score already holds a small negative overnight loading, and that loading helps.
   - Regressing total momentum out (`__xmom`) gives the best styled gross (0.79, residual 0.74, momentum beta 0.15). That residual is, roughly, intraday strength against overnight strength: PM7's territory, reached from the PM6 side.
   - `__xmom` is fragile:
     - plain 0.07;
     - negative in 2019, 2020 and 2021 (styled −0.70 / −0.41 / −0.72), the years of heavy retail overnight buying;
     - its P&L sits in the least liquid tercile (Sharpe 1.09 low, 0.53 mid, −0.15 high).
3. **Consistency beats magnitude, and it is intraday-specific.**
   - The up/down-day balance (`__sign`) has the highest IC t of the plain-momentum forms: 6.8 styled, 5.9 plain. The T-stat main has 4.5 / 3.7. Its gross is 0.59 / 0.29, and its momentum beta is lower (0.52 vs 0.67).
   - With total momentum regressed out (`__sign_xmom`):
     - IC t 8.3; styled 0.73, h0 0.58 (the best h0 of all 30); residual Sharpe 0.70; momentum beta 0.15;
     - plain 0.35, the best plain result except the gated `__small`;
     - positive in 8 of 10 years styled, including 2016 (0.28), where the main loses.
   - **It is not just frog-in-the-pan.** The same balance on the total return gives 0.44 (`__bench_sign_tot`), and 0.48 with momentum out (`__sign_tot_xmom`, residual 0.31). The overnight balance gives 0.23. Taking both the total T-stat and the total balance out of the intraday balance (`__sign_xboth`) still leaves 0.72 styled with a residual Sharpe of 0.81 and zero momentum beta. Its P&L correlates −0.43 with the overnight balance and 0.01 with the total balance.
   - Robust-magnitude forms point the same way:
     - winsorising daily `x` at 3 sd (`__clip`) raises the IC t (4.9 vs 4.5) but not the P&L;
     - weighting days by dollar volume (`__dvw`) halves the IC (0.30 vs 0.70). High-volume intraday moves (news days) carry less of the signal, as PM10's "intraday jumps reverse" suggests.
     - The signal is in many small, steady daytime gains, not in a few big days.
4. **The catalogue's refinements add nothing over the old raw sum.**
   - Industry-relative, raw and beta-adjusted give 0.55, 0.57 and 0.57 (the styled neutraliser removes industry and beta anyway). By the catalogue's own test, industry-relative is not clearly worse than raw, so the effect is not an industry effect.
   - The volatility scaling does not help: the unscaled sum is 0.61 (h0 0.54) against 0.55 for the T-stat. The old `mom_id_12m` re-benchmarked on the top 2,000 is 0.57 (h0 0.48), the same as the main (P&L correlation 0.99).
5. **Term structure:** a plateau, not a peak.
   - Styled gross by window: 6-1 0.54, 9-1 0.58, 12-1 0.55, 18-1 0.58. Months 12-7 alone give 0.52, with a lower momentum beta (0.38).
   - The catalogue's echo prediction is not testable at this resolution: the 12-7 and 6-1 halves earn about the same.
   - The one-week skip loses at h0 (0.28 vs 0.44), so the last month does reverse, as the catalogue said. A two-month skip is the same as one month (0.56 / h0 0.50).
6. **Size: the catalogue's top-half prediction is not supported on the P&L.**
   - The IC rises with liquidity (tercile ICs 0.0062 / 0.0074 / 0.0082, styled).
   - But the styled P&L comes from the low and middle terciles (Sharpe 0.66 / 0.62 / 0.10), and the gated halves give more liquid 0.49 vs less liquid 0.65.
   - Plain is the other way round: the top tercile carries the P&L (0.57), and the bottom one is negative.
7. **A slower book does not help.** Averaging the score over 63 sessions (`__avg63`) gives 0.56 / h0 0.49. The optimum is near the evaluator's h60, not far beyond it.
8. **Data check:** the largest name-days of the main and `__sign_xmom` are real moves, none flagged suspect:
   - shorts hit by biotech data releases: SRPT 2012-10-03 (+200%), PBYI 2014-07-23, ICPT 2014-01-09, MGNX 2020-05-06;
   - shorts hit by the 2021 meme squeezes: AMC, CLOV, BTBT.

   Clipping daily returns at ±30% *raises* the `__sign_xmom` Sharpe (0.73 → 0.89): the extreme moves are against it, not for it. The top 10 names hold 3-4% of the P&L, and the top 1% of name-days 13% of the absolute P&L.

## 4. Robustness of the chosen ones (`ex`)

- **Nearby parameters:**
  - `__sign_xmom` over 6-1 / 12-1 / 18-1: 0.65 / 0.73 / 0.61 styled, 0.27 / 0.35 / 0.31 plain; IC t 7.3 / 8.3 / 8.4.
  - The balance without the control: 0.58 / 0.59 / 0.59.
  - The main T-stat: 0.54-0.58 from 6-1 to 18-1.
- **Sub-periods (gross Sharpe at the best half-life, styled), by year 2012 → 2021:**

  | Expression | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | `__sign_xmom` | 2.24 | 0.92 | 1.26 | 1.20 | 0.28 | 0.85 | 2.98 | −1.23 | 0.83 | −0.38 |
  | main | 1.35 | 1.45 | 0.67 | 1.53 | −0.54 | 1.11 | 1.32 | −0.52 | 0.21 | 0.30 |
  | `__sign_xboth` | 2.25 | 1.31 | 1.79 | −0.23 | 1.67 | −0.05 | 3.31 | −0.91 | −0.46 | −0.57 |

  Every momentum-orthogonalised form weakens from 2019 on.
- **Neutralisations:**
  - Styled is 2-3× plain for every expression, as for PM1. The plain books carry a short-beta tilt (factor correlation with beta −0.47 for the main) that lost in the 2012-21 bull market.
  - `__sign_xmom` and `__sign_xboth` keep a third to a half of their styled Sharpe plain. `__xmom` keeps none.
- **Size:**
  - `__sign_xmom` styled P&L by liquidity tercile: 0.82 / 0.39 / 0.15 (low / mid / high).
  - Plain the order flips: 0.12 / 0.19 / 0.43.
  - The IC is positive in every tercile, both ways.
- **Sides:** both sides earn, the short side more: `__sign_xmom` styled long 0.50 / short 0.72; main 0.45 / 0.59.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Same cell format as section 2.

| Expression | Styled | Plain | Styled gross by year 2022 / 2023 (best h · h0) |
|---|---|---|---|
| `__sign_xmom` (main pick) | 0.09 (h60) · −0.02 · 0.03 · 0.42 (3.0) · 0.026 · −0.21 | 0.27 (h60) · 0.11 · 0.18 · 0.69 (3.1) · 0.025 · 0.09 | −0.15 / 0.33 · 0.06 / −0.09 |
| catalogue main | **0.50** (h10) · **0.39** · **0.81** · 0.59 (2.0) · 0.033 · **0.32** | **0.46** (h2) · **0.40** · **1.09** · 1.31 (2.6) · 0.029 · **0.37** | 0.63 / 0.35 · 0.49 / 0.29 |
| `__sign_xboth` | 0.09 (h60) · −0.19 · 0.10 · 0.10 (0.8) · 0.025 · −0.32 | 0.55 (h60) · 0.11 · 0.81 · 0.09 (0.5) · 0.024 · 0.30 | −0.38 / 0.60 · −0.37 / 0.00 |

- **The catalogue main holds, in both years and both neutralisations.**
  - Its residual Sharpe after momentum and reversal (0.81 styled, 1.09 plain) is above its gross: total momentum lost in 2022-23 and intraday momentum did not.
  - Its best half-life moved from 60 to 10, but every half-life is positive (styled 0.37-0.50).
  - The net Sharpe is positive both ways.
- **The `ex` pick, `__sign_xmom`, is flat on `cf`.**
  - Its IC stays positive (t 3.0 styled, 3.1 plain; both years positive), but the styled P&L is about 0. Plain it is 0.27.
  - The least liquid tercile, which carried its `ex` P&L (0.82), is −1.06 on `cf`; the middle and top terciles are positive (0.88 / 0.31).
- **`__sign_xboth`:** styled flat (IC t 0.8). Plain 0.55 at h60, all of it from 2023, and with the same least-liquid-tercile reversal (−1.39 styled).
- **Reading:** the momentum-orthogonalised constructions (the intraday-vs-overnight part) were an `ex` result that leaned on the least liquid third and faded from 2019 on. The plain intraday momentum did not depend on that.

## 6. Recommendation

- **Main (chosen on `ex` before `cf`): `r2_pm6_id_mom_term__sign_xmom`.**
  - On `ex` it has the best h0, the highest IC t and a residual Sharpe of 0.70. It is positive in 8 of 10 years and on a lookback plateau, with plain 0.35.
  - **It did not confirm on `cf`:** styled gross about 0, IC still positive.
- **Runners-up:**
  - **The catalogue main, `r2_pm6_id_mom_term`.** On `ex` it is 0.55 / h0 0.44 with a residual Sharpe of 0.50 and IC positive every year. On `cf` it is the only one of the three that holds: 0.50 / 0.46, residual 0.81 / 1.09, net positive.
    - The user should know that, picking again now, I would name it the main expression. That would be a choice made with `cf` in view.
    - `__sum` and `__bench_old` (the old raw sum) are the same book on `ex` (P&L correlation 0.99) and slightly higher (0.61 / 0.57).
  - **`r2_pm6_id_mom_term__sign_xboth`:** the intraday-specific consistency with every total-return statistic removed. `ex` residual Sharpe 0.81, zero momentum beta. On `cf`, flat styled and 0.55 plain.
- **Expressions tried:** 30, all registered and evaluated on `ex`.
- **For the user to judge:**
  - Whether the `ex` pick or the `cf`-confirmed catalogue main should represent PM6. My reading:
    - intraday momentum is a real, slow, steady effect that beats total momentum (on both windows);
    - the "consistency" and "minus overnight" refinements earn more on `ex`, but lean on the least liquid third and on 2012-2018.
  - **Overlap with PM7 and the old `tug_12m`:** `__xmom` and `__sign_xboth` are largely intraday-vs-overnight bets. Compare their P&L with PM7's when it is evaluated on this panel.
  - **Costs:** the net Sharpe is 0.3-0.47 styled at h60 (turnover 2.2% a day). Levers: a monthly rebalance (the IC is flat to lag 12), or trading the more liquid two thirds only.

## 7. Harness gaps and data problems

- **The half-life grid stops at 60,** and 60 was the best half-life for every intraday expression except the gated `__large` (h0). Only the total- and overnight-return benchmarks peaked earlier (h0-h5). Smoothing the score inside the alpha (`__avg63`) did not help, so the true optimum is probably close to 60.
- **Leak check on the cross-sectional regressions:** the look-back check runs on 40 synthetic names. My first `_pm6_xs` needed 50 names a day and was reported "untestable". I lowered the minimum to 20, which changes nothing on the real universe.
- **Controls not yet on the current panel:** PM1 (`__bench_raw`, `__bench_rel`), PM7 and `r2_pa1_pca_s_ctrl` had no record on the rebuilt panel during this work. I compared against my own total- and overnight-return benchmarks (registered as PM6 `__bench_*`) and the evaluator's momentum/reversal regression instead.
- **No 21-day reversal control:** every window ends at t−22 or earlier (`__skip5`: t−6).
- **No data problems found:** the top name-days are genuine biotech and meme-stock moves, none flagged suspect.

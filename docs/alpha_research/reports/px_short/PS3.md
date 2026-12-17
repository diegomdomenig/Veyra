# PS3 · `rev_open_to_open`: reversal measured to today's open

*Round-2 implementation, 2026-12-17. Code: `src/veyra/research/alphas/r2/px_short.py`. All 30 expressions are registered and evaluated on `ex` (2012-2021); three were run once on `cf` (2022-2023). Every expression passes `leak.assert_no_same_day_leak` on `leak.synthetic`.*

## 1. Mechanism

Short-term reversal is the price of liquidity: a residual move made by pressure, not news, is given back over the next days. With the 15:30 decision rule a close-to-close signal ending at t−1 has already waited a session. The open of t is a fresh daily datum, so a reversal measured open-to-open (yesterday's session plus today's gap) should see pressure the close-to-close signal misses and wait six hours instead of a day. The catalogue expects it to beat the same lookback measured close-to-close, to work best at k = 1, to be stronger in the bottom half, and to fail if today's gap is mostly news that continues.

**Timing.** The score for session t uses the open and `r_on` of t, the 15:30 snapshot of t (`r_id_1530` for the open → 15:30 leg, `volume_1530` × `vwap_1530` for 09:30-15:30 dollar volume), and full daily bars through t−1. Every full-day series (log returns, `close`, `vwap`, the `suspect` flag) is delayed one row. The gap of t cannot use the `suspect` flag of t (it is derived from the full-day return), so gaps beyond 5× are set to NaN and every score is clipped at ±6.

**Notation (catalogue).** x = log return minus the equal-weighted 2-digit SIC mean over members that day (all-member mean below 5 names); x_on, x_id, cvx = the same for the overnight leg, open → close, and ln(close/VWAP). σ(t−1) = std of x over t−64 … t−2 (≥ 40). z_on = x_on / σ_on. All scores are in σ units unless the row says otherwise.

## 2. Expressions tried (`ex`, 2012-2021)

Names start with `r2_ps3_rev_open_to_open`. Each cell: gross Sharpe at the best-gross half-life (h) · gross Sharpe at h0 · residual Sharpe after momentum and reversal, best-gross / h0 · mean rank IC in % (Newey-West t) · daily turnover at the best-gross half-life · net Sharpe (best-net half-life). **Styled** = industry + beta, volatility and size (the headline; PS3 is not a style thesis). **Plain** = industry only. Rank transform and rank sizing unless stated.

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| (main) | −(x_id(t−1) + x_on(t)) / σ | catalogue main, k = 1 | 0.91 (h2) · 0.59 · 0.58 / 0.14 · 0.09 (0.8) · 0.82 · −0.30 | 0.63 (h5) · 0.17 · 0.14 / −0.18 · 0.09 (0.5) · 0.57 · −0.17 |
| `__cc1` | −x(t−1) / σ | benchmark: close-to-close, k = 1 | 0.82 (h5) · 0.51 · 0.46 / 0.00 · −0.00 (−0.0) · 0.55 · −0.33 | 0.63 (h2) · 0.21 · 0.09 / −0.19 · 0.02 (0.1) · 0.81 · −0.20 |
| `__k2` | open-to-open, k = 2 | plateau | 1.00 (h2) · 0.82 · 0.94 / 0.39 · 0.15 (1.1) · 0.58 · −0.07 | 0.73 (h2) · 0.31 · 0.36 / −0.15 · 0.15 (0.8) · 0.58 · −0.04 |
| `__k3` | open-to-open, k = 3 | catalogue variant | 0.99 (h0) · 0.99 · 0.66 / 0.66 · 0.24 (1.6) · 0.78 · −0.00 | 0.79 (h2) · 0.68 · 0.60 / 0.28 · 0.34 (1.8) · 0.46 · 0.02 |
| `__cc3` | close-to-close, k = 3 | benchmark for `__k3` | 0.98 (h0) · 0.98 · 0.67 / 0.67 · 0.17 (1.1) · 0.76 · −0.01 | 0.77 (h0) · 0.77 · 0.42 / 0.42 · 0.31 (1.6) · 0.75 · 0.00 |
| `__k4` | open-to-open, k = 4 | plateau | 0.92 (h0) · 0.92 · 0.61 / 0.61 · 0.18 (1.2) · 0.68 · 0.02 | 0.71 (h2) · 0.70 · 0.31 / 0.27 · 0.31 (1.6) · 0.38 · 0.03 |
| `__k5` | open-to-open, k = 5 | catalogue variant | 0.85 (h0) · 0.85 · 0.55 / 0.55 · 0.14 (0.9) · 0.61 · 0.04 | 0.70 (h0) · 0.70 · 0.28 / 0.28 · 0.27 (1.3) · 0.59 · 0.02 |
| `__cc5` | close-to-close, k = 5 | benchmark for `__k5` | 0.78 (h0) · 0.78 · 0.26 / 0.26 · 0.04 (0.2) · 0.59 · 0.02 | 0.65 (h0) · 0.65 · 0.02 / 0.02 · 0.15 (0.7) · 0.58 · 0.00 |
| `__legs` | −(x_id/σ_id + x_on/σ_on) | equal surprise weight per leg | 0.82 (h2) · 0.58 · 0.38 / 0.18 · 0.18 (1.5) · 0.82 · −0.38 | 0.55 (h5) · 0.12 · −0.02 / −0.18 · 0.18 (1.0) · 0.56 · −0.27 |
| `__gap` | −z_on(t) alone | does today's gap revert or continue? | 0.40 (h0) · 0.40 · 0.37 / 0.37 · 0.40 (3.9) · 1.31 · −0.82 | 0.13 (h2) · 0.09 · −0.10 / 0.09 · 0.46 (2.9) · 0.76 · −0.67 |
| `__gap_small` | −z_on where \|z_on\| < 2, neutral elsewhere (gated) | catalogue variant: small gaps without news | 0.52 (h0) · 0.52 · 0.50 / 0.50 · 0.39 (4.1) · 1.35 · −0.86 | 0.19 (h2) · 0.14 · −0.00 / 0.14 · 0.45 (3.0) · 0.76 · −0.68 |
| `__c2l` | −(x_on(t) + x_l(t)) / σ, close t−1 → 15:30 t | benchmark: the freshest reversal at 15:30 | 0.85 (h5) · 0.50 · 0.44 / 0.25 · 0.56 (3.3) · 0.54 · −0.30 | 0.53 (h5) · 0.15 · −0.02 / −0.02 · 0.59 (2.9) · 0.55 · −0.25 |
| `__o2l` | open t−1 → 15:30 t | PS3 window extended to the decision | 0.96 (h5) · 0.58 · 0.69 / 0.16 · 0.40 (2.6) · 0.40 · −0.02 | 0.62 (h5) · 0.16 · 0.11 / −0.17 · 0.41 (2.2) · 0.40 · −0.05 |
| `__o2l_k3` | open t−3 → 15:30 t | `__k3` extended to the decision | 0.95 (h2) · 0.90 · 0.76 / 0.49 · 0.44 (2.7) · 0.39 · 0.13 | 0.73 (h2) · 0.56 · 0.36 / 0.14 · 0.53 (2.6) · 0.39 · 0.06 |
| `__l1530` | −x_l(t)/σ_id, open → 15:30 of t alone | the leg after the measurement point | 0.86 (h5) · 0.48 · 0.42 / 0.21 · 0.45 (2.9) · 0.53 · −0.35 | 0.49 (h5) · 0.15 · −0.07 / −0.06 · 0.45 (2.3) · 0.54 · −0.24 |
| `__quiet` | main where 09:30-15:30 dollar volume of t < median of own norm (gated) | a gap without volume is pressure | 0.77 (h2) · 0.35 · 0.28 / −0.06 · −0.00 (−0.1) · 0.78 · −0.74 | 0.55 (h5) · 0.00 · 0.01 / −0.29 · −0.02 (−0.1) · 0.50 · −0.29 |
| `__loud` | mirror of `__quiet` (gated) | | 0.91 (h2) · 0.71 · 0.54 / 0.29 · 0.15 (1.6) · 0.70 · −0.13 | 0.65 (h5) · 0.34 · 0.17 / −0.01 · 0.17 (1.4) · 0.44 · −0.08 |
| `__gap_quiet` | `__gap` on low 15:30 volume (gated) | same, on the gap alone | 0.23 (h0) · 0.23 · 0.21 / 0.21 · 0.23 (3.1) · 1.55 · −1.14 | 0.04 (h2) · −0.07 · −0.11 / −0.05 · 0.23 (2.0) · 0.72 · −0.83 |
| `__gap_loud` | `__gap` on high 15:30 volume (gated) | mirror | 0.42 (h0) · 0.42 · 0.38 / 0.38 · 0.32 (4.1) · 1.52 · −0.54 | 0.20 (h2) · 0.18 · −0.06 / 0.17 · 0.35 (3.3) · 0.71 · −0.46 |
| `__gap_held` | `__gap` where open → 15:30 went the gap's way (gated) | is a gap still standing at 15:30 the one that reverts? | 0.60 (h2) · 0.48 · 0.14 / 0.29 · 0.46 (3.8) · 0.70 · −0.54 | 0.36 (h5) · 0.19 · −0.23 / 0.06 · 0.56 (3.5) · 0.43 · −0.37 |
| `__gap_faded` | `__gap` where it began to fill by 15:30 (gated) | mirror | 0.05 (h0) · 0.05 · 0.28 / 0.28 · 0.09 (1.1) · 1.63 · −1.18 | −0.04 (h0) · −0.04 · 0.12 / 0.12 · 0.07 (0.5) · 1.63 · −0.80 |
| `__v2o` | −(cvx(t−1) + x_on(t)) / σ: VWAP of t−1 → open of t | yesterday's open → VWAP part carries little (PS2); keep only the late-day pressure plus the gap | 1.13 (h2) · 0.96 · 0.97 / 0.73 · 0.32 (2.9) · 0.78 · −0.40 | 0.75 (h2) · 0.35 · 0.42 / 0.21 · 0.35 (2.2) · 0.79 · −0.35 |
| `__cvx` | −cvx(t−1)/σ alone | decomposition of `__v2o` | 1.27 (h2) · 0.82 · 1.11 / 0.52 · 0.02 (0.2) · 0.77 · −0.34 | 1.01 (h5) · 0.41 · 0.82 / 0.21 · 0.03 (0.2) · 0.52 · −0.19 |
| `__v2l` | VWAP of t−1 → 15:30 of t | `__v2o` extended to the decision | 1.00 (h5) · 0.65 · 0.77 / 0.36 · 0.57 (3.4) · 0.49 · −0.10 | 0.65 (h5) · 0.22 · 0.19 / 0.00 · 0.58 (2.9) · 0.49 · −0.13 |
| `__v2o_k3` | `__v2o` + `__k3` (σ units) | fresh pressure plus the 3-day move | 1.05 (h0) · 1.05 · 0.75 / 0.75 · 0.30 (2.1) · 0.92 · −0.01 | 0.82 (h2) · 0.64 · 0.65 / 0.25 · 0.38 (2.1) · 0.50 · 0.01 |
| `__v2o_rank` | R(−cvx/σ) + R(−z_on) | equal weight per leg whatever the scales | 1.04 (h2) · 0.90 · 0.86 / 0.66 · 0.30 (2.8) · 0.78 · −0.45 | 0.74 (h2) · 0.35 · 0.41 / 0.21 · 0.34 (2.2) · 0.79 · −0.39 |
| `__v2o_rank_held` | `__v2o_rank`, gap leg only where the gap held to 15:30 (rank 0 elsewhere) | `__gap_faded` carries nothing | 1.17 (h2) · 0.95 · 1.01 / 0.66 · 0.38 (3.1) · 0.69 · −0.28 | 0.79 (h2) · 0.39 · 0.46 / 0.18 · 0.40 (2.5) · 0.70 · −0.20 |
| `__v2o_top` | `__v2o` within the more liquid half (gated) | tick-VWAP names; catalogue says weaker here | 1.05 (h2) · 0.89 · 0.84 / 0.70 · 0.29 (3.5) · 0.79 · −0.39 | 0.70 (h5) · 0.37 · 0.38 / 0.26 · 0.30 (2.4) · 0.53 · −0.30 |
| `__v2o_bottom` | `__v2o` within the less liquid half (gated) | mostly daily-bar VWAP fallback names | 1.02 (h2) · 0.88 · 0.74 / 0.63 · 0.13 (1.6) · 0.77 · −0.46 | 0.74 (h2) · 0.43 · 0.41 / 0.24 · 0.14 (1.4) · 0.77 · −0.46 |
| `__v2o_vol` | `__v2o`, `scale="vol"` | equal risk per name | **1.24 (h2) · 1.00 · 1.15 / 0.76** · 0.32 (2.9) · 0.78 · −0.44 | 0.79 (h2) · 0.36 · 0.49 / 0.21 · 0.35 (2.2) · 0.79 · −0.33 |

Thirty expressions in total. Every net Sharpe is near zero or negative: these are 1-3 day signals turning over 40-130% of the book a day.

## 3. What I learned

1. **The catalogue's prediction holds only at k = 1, and only weakly.** Open-to-open beats close-to-close by 0.1 at k = 1 (0.91 / 0.59 against 0.82 / 0.51, residual 0.58 against 0.46). At k = 3 the two are the same signal (0.99 against 0.98, h0 P&L correlation 0.98). At k = 5 open-to-open is ahead (0.85 against 0.78, residual 0.55 against 0.26). The lookback is a plateau: k = 1-5 gives 0.91 / 1.00 / 0.99 / 0.92 / 0.85, best at k = 2-3, not at k = 1 as the catalogue expected. All of these load almost one for one on the 5-day reversal factor book (`mr_beta_rev` 0.75-0.99): they are the library's short-term reversal, measured at a slightly better point.
2. **The main is flat in IC because its two parts are different signals.** Yesterday's move has no IC once a session has passed (`__cc1`, close-to-close of t−1: IC 0.00%, t −0.0), while today's gap alone reverts (`__gap`: IC 0.40%, t 3.9). The gap is the only part with a significant IC and it is nearly orthogonal to the factor books (`mr_beta_rev` 0.04, residual 0.37 = its gross). The h0 P&L correlation of `__gap_small` with `__cc1` is 0.12. So the doubt in the catalogue ("doubt it if today's gap is mostly news that continues") is answered: today's residual gap reverts. Scaling each leg by its own σ (`__legs`) did not help, though.
3. **Which gaps revert is decided by 15:30, not by volume.**
   - A gap still standing at 15:30 (the open → 15:30 move went the gap's way) reverts: `__gap_held` IC 0.46% (t 3.8), gross 0.60. A gap that began to fill by 15:30 carries nothing (`__gap_faded`: 0.05, IC t 1.1). The fill itself is the reversal; by 15:30 it is spent.
   - Volume works the other way from the "quiet gap = pressure" story: gaps on high 09:30-15:30 dollar volume revert more (`__gap_loud` 0.42, IC t 4.1) than quiet ones (`__gap_quiet` 0.23). The same for the main (`__loud` 0.91 / 0.71 against `__quiet` 0.77 / 0.35). That fits Campbell, Grossman and Wang (high-volume moves are liquidity demand and revert), not the news/pressure split the catalogue proposed.
4. **The best reading starts at yesterday's VWAP, not yesterday's open.** Yesterday's open → close splits into open → VWAP and VWAP → close (PS2's legs). Replacing x_id(t−1) by cvx(t−1) gives `__v2o` = VWAP(t−1) → open(t): 1.13 / 0.96, residual 0.97 / 0.73, the best h0 and residual of any open-anchored reading. Decomposed: yesterday's close-vs-VWAP alone (`__cvx`, the old `rev_close_vwap` traded a day later) is 1.27 at h2 but only 0.82 at h0 and has no IC (t 0.2); the gap alone is 0.40 at h0. Their h0 P&L correlation is 0.06, and together they are better at h0 (0.96) and in residual h0 (0.73 against 0.52). The gap is what PS3 adds to yesterday's pressure.
5. **Measuring to 15:30 instead of the open adds turnover, not Sharpe.** Extending each window from the open of t to 15:30 of t (`__o2l`, `__o2l_k3`, `__v2l`, `__c2l`) raises the IC (t 2.6-3.4) but not the gross at h0: 0.58 against 0.59, 0.90 against 0.99, 0.65 against 0.96. The open → 15:30 leg alone (`__l1530`) is a plain reversal (0.86 at h5, residual 0.42). This matches the catalogue's prediction that on the 15:30 panel PS3 adds nothing to a reversal that already contains today; here the open-anchored version is in fact better at h0.
6. **Robust to how it is sized and blended, not concentrated.** Volatility sizing helps (`__v2o_vol` 1.24 / 1.00, residual 1.15 / 0.76). A rank blend of the two legs is a little weaker (1.04), and is restored by keeping only held gaps (`__v2o_rank_held` 1.17 / 0.95), the 15:30 lesson of point 3. The top 1% of name-days carry 12% of absolute P&L, and clipping daily returns at ±30% changes nothing (1.28 against 1.24).
7. **Size: against the catalogue, not stronger in the bottom half.** `__v2o` within the more liquid half gives 1.05 (IC t 3.5); within the less liquid half 1.02 (IC t 1.6). The IC by liquidity tercile rises with liquidity (`__v2o`: 0.04% / 0.33% / 0.53%). The bottom half's VWAP is the daily-bar fallback, so its cvx is less clean, but its P&L is the same: the result is not an artefact of the fallback VWAP.
8. **Neutralisation matters for every reversal reading here.** Plain (industry only) is 0.3-0.45 lower than styled throughout, and plain residual Sharpes are mostly near zero at h0. Removing beta, volatility and size exposure is what turns these reversals into a usable book.

## 4. Robustness of the chosen ones (`ex`)

- **`__v2o_vol` (main).** Half-lives: 1.00 / 1.24 / 1.06 / 0.84 at h0 / h2 / h5 / h10, a smooth peak. Years (styled, best gross): positive in 9 of 10 (2012 1.47, 2013 1.25, 2014 0.41, 2015 1.54, 2016 1.80, 2017 0.78, 2018 1.23, 2019 −0.23, 2020 2.96, 2021 0.41). Both sides earn (long 1.5%, short 1.5% a year against the equal-weighted market). Both halves of the universe earn about the same (see 3.7). Plain is 0.79 / 0.36. Neighbours: `__v2o` (rank-sized) 1.13, `__v2o_rank_held` 1.17, `__v2o_k3` 1.05: the plateau is broad.
- **`__k2` (the catalogue's own construction at its best lookback).** k = 1-5 is a plateau (point 3.1). Years: positive in 8 of 10 (2014 0.11, 2019 −0.13). Residual 0.94 at h2 but 0.39 at h0: mostly the 5-day reversal factor.
- **`__gap_small` (the gap alone, catalogue variant).** 9 of 10 years positive at h0 (2012 −0.72). Orthogonal to momentum and reversal (`mr_beta_rev` 0.02; residual 0.50 = gross). Weak plain (0.19), so beta, volatility or size exposure works against it.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Same cell format as section 2. By year: gross Sharpe at the best-gross half-life / at h0.

| Expression | Styled | Plain | Styled by year (bg / h0) | Plain by year (bg / h0) |
|---|---|---|---|---|
| `__v2o_vol` (main) | 0.90 (h60) · −0.17 · 1.83 / −0.23 · 0.14 (0.4) · 0.15 · 0.19 | 0.82 (h0) · 0.82 · 0.59 / 0.59 · 0.46 (0.8) · 1.34 · 0.15 | 2022 0.41 / −0.79; 2023 1.80 / 0.71 | 2022 1.12 / 1.12; 2023 0.38 / 0.38 |
| `__k2` | 0.70 (h0) · 0.70 · 0.89 / 0.89 · 0.30 (0.9) · 0.95 · 0.13 | 1.65 (h0) · 1.65 · 1.29 / 1.29 · 1.13 (1.9) · 0.94 · 0.17 | 2022 0.30; 2023 1.25 (h0 = bg) | 2022 1.90; 2023 1.39 (h0 = bg) |
| `__gap_small` | 0.23 (h60) · −0.04 · 0.48 / −0.07 · 0.23 (0.8) · 0.14 · −0.52 | 0.36 (h0) · 0.36 · 0.36 / 0.36 · 0.26 (0.4) · 1.35 · −0.18 | 2022 −0.09 / −0.51; 2023 0.70 / 0.69 | 2022 0.46; 2023 0.23 (h0 = bg) |

- **The main did not hold its fast edge styled.** Its `ex` profile peaked at h2 (1.24) with h0 1.00; on `cf` the styled version is −0.17 at h0, 0.04 at h2 and rises only with heavy smoothing (0.45 at h10, 0.78 at h20, 0.90 at h60), which is no longer the 1-3 day signal it was on `ex`. The loss is 2022 (h0 −0.79); 2023 is positive (0.71 at h0). The plain version kept a fast edge (0.82 at h0, positive both years), so in 2022 the style neutralisation hurt this reversal rather than helped, the opposite of `ex` (point 3.8).
- **The catalogue's own construction (`__k2`) held up best**: positive in both years and both versions, styled 0.70 at h0 with residual 0.89, plain 1.65. Its `ex` numbers were a little below the main's (1.00 / 0.82), so on two years the gap between the VWAP-anchored and the open-anchored reading did not hold.
- **The gap alone (`__gap_small`) was flat styled** (−0.04 at h0, IC t 0.8) and small plain (0.36). Its `ex` IC (t 4.1) did not carry over in 2022.
- **Name-days.** The largest contributions on `cf` are real biotech events (MDGL +268% on 2022-12-19, PRVB +260% on 2023-03-13, RETA, RXDX, IMGN), none flagged `suspect`; on `ex` likewise (SRPT, ICPT, AIMT, MDGL, AMC). Clipping returns at ±30% changes the main's `cf` Sharpe by less than 0.05.
- Two years is short; 2022 was a strong style-rotation year. Treat this as one weak confirmation for `__k2` and a warning for the main, not a verdict.

## 6. Recommendation

- **Main: `r2_ps3_rev_open_to_open__v2o_vol`.** Score: minus the industry-relative move from yesterday's VWAP to today's open (yesterday's close-vs-VWAP plus today's gap), over 63-session residual volatility, sized by volatility, held with a 2-session half-life. `ex` styled gross 1.24 (h2) / 1.00 (h0), residual after momentum and reversal 1.15 / 0.76; plain 0.79 / 0.36. `cf`: styled −0.17 at h0 and 0.90 only at h60; plain 0.82 at h0.
- **Runners-up:**
  - `__k2`: the catalogue's open-to-open construction at its best lookback (k = 2, on a k = 1-5 plateau). `ex` 1.00 / 0.82, residual 0.94 / 0.39; `cf` 0.70 styled and 1.65 plain at h0, the best confirmation of the three. Mostly the 5-day reversal factor (`mr_beta_rev` 0.95).
  - `__gap_small`: today's gap alone, orthogonal to momentum and reversal on `ex` (residual 0.50 = gross, IC t 4.1); flat styled on `cf`.
- **Also worth keeping for the model:** `__v2o_rank_held` (1.17 / 0.95 on `ex`; uses the 15:30 snapshot to keep only gaps still standing at 15:30), `__cvx` (yesterday's close vs VWAP, 1.27 at h2, belongs to PS2/PS33), and the 15:30 conditioners `__gap_held` / `__gap_faded`.
- **Expressions tried:** 30, all registered and evaluated on `ex`; 3 run once on `cf`.
- **Levers on cost** (judge on gross; every net Sharpe is near zero or negative): turnover is 0.8 a day at h2 and 1.3 at h0. Options: trade only names whose score crosses a threshold; combine with slower reversal readings (`__k3`, `__v2o_k3` net about 0 at h20 on `ex`) so the fast part rides on an existing book; execute at the closing auction only where the cost model allows (5 bps a side assumed).
- **For the user to judge:**
  - whether the main should be `__v2o_vol` (best on `ex`, failed fast styled in 2022) or `__k2` (slightly lower on `ex`, held up on `cf`). I kept the choice made on `ex`, as the process requires, and report the `cf` reversal of the ranking;
  - whether the plain (industry-only) version deserves weight for these reversals: on `ex` styled was clearly better, on `cf` plain was;
  - the catalogue's thesis in its literal form: open-to-open beats close-to-close by about 0.1 at k = 1, ties at k = 3, and leads at k = 5. The real gain from the open is today's gap, a separate signal that reverts when it still stands at 15:30 and is strongest on high volume.

## 7. Harness gaps and data problems

- **VWAP for ranks 1,001-2,000 is the daily-bar fallback** (`data_readiness.md`: `vwap` partial). It enters `cvx(t−1)` in the main. I could not split results by tick-VWAP and fallback names directly (the panel does not flag which names use the fallback); the liquidity halves are a proxy, and they give the same gross (point 3.7). Re-run `__v2o*` once the tick download covers the top 2,000.
- **Panel cache warning.** Every run printed: `panel cache panel_v7_2023-12-31_a17ed8e5.npz was built from another tick-trade summary ...: its session VWAP may be stale; delete the file to rebuild`. I did not touch it (harness, and other agents share it). The VWAP-based expressions (`__v2o*`, `__cvx`, `__v2l`) should be re-run after the cache is rebuilt.
- **Gate and the 15:30 subset.** `ops.gate` with `gated=True` worked as documented. The subsets based on the open → 15:30 move change every day, so their turnover is high (`__gap_faded` 1.63 a day); with a one-day signal that is unavoidable.
- **No progress output.** `library.run` printed nothing to stdout or stderr while a batch ran (logging is not configured in a plain script), and a run waits silently for a slot. I followed progress by counting tear sheets in `reports/alphas/ex/`. A one-line "evaluating X (n of N)" print, or a note in `implementation.md` to call `logging.basicConfig(level=logging.INFO)`, would help.
- **A tear-sheet field for the gap.** It would help to see per-alpha P&L correlation with a few in-thesis benchmarks (here `__cc1`, `__cc3`). I computed them from `.pnl` in a scratch script.
- **Module source in the config hash.** `evaluate` hashes the whole module's source into each alpha's config. I appended later batches to `px_short.py` and ran `ruff format` at the end, so the recorded configs of earlier runs no longer match the current file byte for byte, though no scoring code changed. Appending to a shared module (decision 7: one module per catalogue) will do this for every thesis in a catalogue.
- **`tests/test_alpha_map.py::test_theses_come_from_the_catalogues` fails** (7 missing theses against a limit of 5): `am.thesis` does not read the round-2 catalogues in `docs/alpha_research/ideas/`, so `r2_pm10_*`, `r2_pr3_*`, `r2_pa1_*` and `r2_ps3_*` have no thesis text. It already failed before PS3 was added (6 missing). `test_every_idea_has_known_data_tags` passes (`r2/px_short.py` was already in `FILE_TAGS`).

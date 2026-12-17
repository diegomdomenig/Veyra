# PS6 · `rev_ex_jump`: revert the ordinary days, follow the jump days

*Round-2 implementation, 2026-12-17. Code: `src/veyra/research/alphas/r2/px_short.py` (section PS6, after PS3). All 27 expressions are registered and evaluated on `ex` (2012-2021); three were run once on `cf` (2022-2023). Every expression passes `leak.assert_no_same_day_leak` on `leak.synthetic`. No expression uses VWAP.*

## 1. Mechanism

A short-term reversal mixes two forces. Ordinary days are noise and liquidity pressure, which revert. A jump day on heavy volume is news, which prices absorb slowly, so it should drift. Splitting the last week into the two kinds and giving them opposite signs should beat treating the week as one number (the catalogue's −Z_5). The catalogue expects k = 5, γ = 0.5 with the volume condition to be best, and the jump drift to be in the bottom half.

PS3 found the opposite of a news story for volume: today's gaps on high 09:30-15:30 volume revert *more* than quiet ones. So the test here is whether heavy-volume jumps drift, revert, or do nothing.

**Construction (catalogue notation).**
- z(d) = clip(x(d)/σ(d), ±6), where x is the industry-relative log return and σ(d) the std of x over d−63 … d−1 (at least 40).
- av(d) = ln dv(d) minus its mean over d−63 … d−1, minus the cross-sectional median over members. I use the mean of log dollar volume in place of the log of the median ADV; the two are close, and the threshold is checked at 0.4 / 0.7 / 1.0.
- A jump day has |z| > 3 and av > 0.7 (dollar volume about 2× its norm).
- D = Σ z over ordinary days; Jmp = Σ z over jump days. Score = −D/√k + γ·Jmp.
- The score is NaN when the newest day is missing or fewer than k−1 days are valid.

**Timing.** There are two readings:
- **Close panel (d = t−1).** The catalogue's literal construction: days t−1 … t−k from full daily bars, every series delayed one row. Nothing of day t is used.
- **15:30 panel (`__1530`).** Day t, cut at 15:30, is the newest day:
  - its move is the industry-relative close(t−1) → 15:30(t), i.e. today's gap `x_on(t)` plus open → 15:30 (`r_id_1530`), over σ(t);
  - its volume is `av1530`: 09:30-15:30 dollar volume (`volume_1530 × vwap_1530`) against the same window on earlier days, like with like (decision 1);
  - days t−1 … t−k+1 are full bars.

## 2. Expressions tried (`ex`, 2012-2021)

Names start with `r2_ps6_rev_ex_jump`. Each cell shows, in order:
- gross Sharpe at the best-gross half-life (h);
- gross Sharpe at h0;
- residual Sharpe after momentum and reversal, best-gross / h0;
- mean rank IC in % (Newey-West t);
- daily turnover at the best-gross half-life;
- net Sharpe at the best-net half-life.

**Styled** = industry + beta, volatility and size (the headline; PS6 is not a style thesis). **Plain** = industry only. Rank transform and rank sizing unless stated.

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| **Close panel (bars to t−1)** | | | | |
| (main) | k = 5, γ = 0.5, \|z\| > 3, av > 0.7 | catalogue main | 0.94 (h0) · 0.94 · 0.71 / 0.71 · 0.03 (0.2) · 0.59 · −0.04 | 0.76 (h0) · 0.76 · 0.63 / 0.63 · 0.14 (0.8) · 0.58 · 0.01 |
| `__z5` | −Z_5: 5-day residual move over σ(t−5)·√5 | benchmark: plain 5-day reversal, same timing | 0.78 (h0) · 0.78 · 0.23 / 0.23 · 0.04 (0.2) · 0.58 · 0.01 | 0.65 (h0) · 0.65 · −0.02 / −0.02 · 0.15 (0.7) · 0.57 · −0.00 |
| `__all` | −Σ z over all 5 days / √5 | benchmark: the main without the split (same per-day scaling) | 0.78 (h0) · 0.78 · 0.22 / 0.22 · 0.04 (0.2) · 0.58 · 0.01 | 0.65 (h0) · 0.65 · 0.01 / 0.01 · 0.15 (0.7) · 0.57 · −0.00 |
| `__gm05` | γ = −0.5 | jumps revert too (PS3's loud gaps) | 0.78 (h0) · 0.78 · 0.21 / 0.21 · 0.04 (0.3) · 0.58 · 0.01 | 0.65 (h0) · 0.65 · 0.00 / 0.00 · 0.15 (0.7) · 0.57 · −0.00 |
| `__g0` | γ = 0 | drop jump days, don't follow them | 0.84 (h0) · 0.84 · 0.49 / 0.49 · −0.00 (−0.0) · 0.59 · −0.01 | 0.69 (h0) · 0.69 · 0.30 / 0.30 · 0.11 (0.6) · 0.58 · 0.00 |
| `__g1` | γ = 1 | catalogue variant | 0.95 (h0) · 0.95 · 0.72 / 0.72 · 0.03 (0.2) · 0.58 · −0.05 | 0.78 (h0) · 0.78 · 0.64 / 0.64 · 0.14 (0.8) · 0.57 · 0.00 |
| `__g2` | γ = 2 | is the γ curve still rising? | 0.95 (h0) · 0.95 · 0.71 / 0.71 · 0.02 (0.2) · 0.58 · −0.06 | 0.78 (h0) · 0.78 · 0.63 / 0.63 · 0.13 (0.7) · 0.57 · −0.00 |
| `__t25` | jump \|z\| > 2.5 | catalogue variant | 0.94 (h0) · 0.94 · 0.68 / 0.68 · 0.02 (0.2) · 0.59 · −0.10 | 0.77 (h0) · 0.77 · 0.60 / 0.60 · 0.13 (0.7) · 0.58 · −0.03 |
| `__t4` | jump \|z\| > 4 | catalogue variant | 0.89 (h0) · 0.89 · 0.63 / 0.63 · 0.04 (0.3) · 0.59 · 0.02 | 0.74 (h0) · 0.74 · 0.58 / 0.58 · 0.16 (0.9) · 0.58 · 0.04 |
| `__av04` | av > 0.4 (1.5× norm) | plateau on the volume condition | 0.95 (h0) · 0.95 · 0.68 / 0.68 · 0.00 (0.0) · 0.58 · −0.09 | 0.78 (h0) · 0.78 · 0.58 / 0.58 · 0.12 (0.7) · 0.58 · −0.02 |
| `__av1` | av > 1.0 (2.7× norm) | plateau on the volume condition | 0.88 (h0) · 0.88 · 0.56 / 0.56 · 0.04 (0.3) · 0.59 · −0.06 | 0.73 (h0) · 0.73 · 0.49 / 0.49 · 0.15 (0.8) · 0.58 · −0.01 |
| `__novol` | jumps = \|z\| > 3 on any volume | catalogue variant: does volume matter? | 0.73 (h5) · 0.61 · 0.57 / 0.33 · −0.06 (−0.5) · 0.24 · −0.21 | 0.50 (h5) · 0.50 · 0.27 / 0.22 · 0.05 (0.3) · 0.24 · −0.21 |
| `__k10` | k = 10 | catalogue variant | 0.79 (h0) · 0.79 · 0.31 / 0.31 · 0.00 (0.0) · 0.40 · 0.03 | 0.53 (h0) · 0.53 · 0.02 / 0.02 · 0.02 (0.1) · 0.40 · 0.02 |
| `__jmp` | + Σ z over loud jumps alone, neutral elsewhere (gated) | the jump term in isolation | 0.30 (h60) · 0.23 · 0.21 / 0.48 · −0.03 (−0.6) · 0.04 · −0.07 | 0.33 (h60) · 0.22 · 0.49 / 0.47 · −0.01 (−0.2) · 0.04 · 0.03 |
| `__jmp_novol` | + Σ z over all \|z\| > 3 days (gated) | jump term without volume | 0.30 (h0) · 0.30 · 0.73 / 0.73 · −0.01 (−0.2) · 0.68 · −0.30 | 0.26 (h0) · 0.26 · 0.74 / 0.74 · −0.04 (−0.5) · 0.64 · −0.40 |
| `__jmp_quiet` | + Σ z over quiet jumps (av ≤ 0) (gated) | mirror of the volume condition | 0.28 (h20) · −0.44 · 0.47 / −0.20 · −0.18 (−1.1) · 0.05 · 0.11 | −0.12 (h20) · −0.55 · 0.04 / −0.40 · −0.12 (−1.4) · 0.05 · −0.27 |
| `__jmp21` | loud jumps of 21 days, linear decay (gated) | drift over weeks, as after news | 0.12 (h60) · −0.06 · −0.14 / 0.22 · −0.05 (−0.7) · 0.04 · −0.22 | 0.15 (h60) · 0.07 · 0.18 / 0.45 · −0.03 (−0.4) · 0.04 · −0.14 |
| **15:30 panel (day t to 15:30, then t−1 …)** | | | | |
| `__1530` | main with day t as the newest day | the decision time; PS3 showed today's gap carries the fresh signal | **1.09 (h0) · 1.09 · 0.83 / 0.83** · 0.34 (2.3) · 0.60 · 0.10 | 0.80 (h0) · 0.80 · 0.46 / 0.46 · 0.48 (2.6) · 0.59 · 0.08 |
| `__1530_all` | −Σ z over day t and t−1 … t−4 / √5, no split | benchmark: 5-day reversal at the same timing | 0.87 (h0) · 0.87 · 0.42 / 0.42 · 0.38 (2.3) · 0.59 · 0.11 | 0.64 (h2) · 0.64 · 0.06 / 0.13 · 0.50 (2.5) · 0.33 · 0.05 |
| `__1530_g0` | γ = 0 | drop vs follow, at 15:30 | 0.94 (h0) · 0.94 · 0.57 / 0.57 · 0.33 (2.0) · 0.60 · 0.11 | 0.68 (h0) · 0.68 · 0.23 / 0.23 · 0.46 (2.3) · 0.59 · 0.05 |
| `__1530_g1` | γ = 1 | γ plateau | 1.12 (h0) · 1.12 · 0.88 / 0.88 · 0.34 (2.3) · 0.59 · 0.09 | 0.82 (h0) · 0.82 · 0.50 / 0.50 · 0.47 (2.6) · 0.58 · 0.07 |
| `__1530_old` | day t always reverted; split only t−1 … t−4 | should today's loud jump be followed, or does it revert like PS3's loud gaps? | 0.95 (h0) · 0.95 · 0.57 / 0.57 · 0.35 (2.3) · 0.63 · 0.06 | 0.71 (h2) · 0.70 · 0.28 / 0.27 · 0.48 (2.5) · 0.35 · 0.05 |
| `__1530_vol` | `scale="vol"` | equal risk per name | 1.11 (h0) · 1.11 · 0.87 / 0.87 · 0.34 (2.3) · 0.60 · 0.09 | 0.80 (h0) · 0.80 · 0.47 / 0.47 · 0.48 (2.6) · 0.59 · 0.08 |
| `__1530_k3` | k = 3 | lookback plateau (PS3: k = 2-3 best) | 1.15 (h2) · 1.02 · 1.12 / 0.69 · 0.40 (2.6) · 0.46 · 0.07 | 0.83 (h2) · 0.57 · 0.58 / 0.21 · 0.48 (2.5) · 0.46 · 0.04 |
| `__1530_k10` | k = 10 | lookback plateau | 0.92 (h0) · 0.92 · 0.54 / 0.54 · 0.19 (1.4) · 0.41 · 0.13 | 0.64 (h0) · 0.64 · 0.20 / 0.20 · 0.25 (1.5) · 0.40 · 0.07 |
| `__1530_top` | `__1530` within the more liquid half (gated) | size: catalogue expects weaker drift here | 1.05 (h2) · 0.87 · 0.82 / 0.42 · 0.31 (3.0) · 0.34 · 0.14 | 0.73 (h2) · 0.57 · 0.33 / 0.06 · 0.38 (2.9) · 0.34 · 0.04 |
| `__1530_bot` | `__1530` within the less liquid half (gated) | size | 1.19 (h0) · 1.19 · 0.96 / 0.96 · 0.20 (1.9) · 0.61 · 0.03 | 0.98 (h0) · 0.98 · 0.79 / 0.79 · 0.26 (2.2) · 0.60 · 0.09 |

27 expressions in total. Net Sharpes are about zero (−0.10 to +0.14) for every full-universe expression: these are 1-5 day signals turning over 40-60% of the book a day.

## 3. What I learned

1. **The split works, in the catalogue's direction: on this horizon, heavy-volume jumps are not to be reverted.**
   - On the close panel the γ curve rises and then flattens. Gross at h0 is 0.78 / 0.84 / 0.94 / 0.95 / 0.95 for γ = −0.5 / 0 / 0.5 / 1 / 2. The residual after momentum and reversal goes 0.21 / 0.49 / 0.71 / 0.72 / 0.71.
   - The unsplit benchmarks are the bottom of that curve: −Z_5 0.78 (residual 0.23), and the same per-day scaling without the split (`__all`) 0.78 (0.22).
   - So half the gain comes from not reverting jump days (γ = 0), and the other half from following them.
   - The gain in residual Sharpe (0.23 → 0.71) is larger than in gross (0.78 → 0.94). The jump term trades against the reversal factor (`mr_beta_rev` 0.78 against 0.93 for −Z_5), which diversifies it.
2. **The same holds at 15:30 against a 5-day reversal at the same timing.**
   - `__1530` gives 1.09 at h0 (residual 0.83). The same five days without the split (`__1530_all`) give 0.87 (0.42); γ = 0 gives 0.94 (0.57).
   - Using today's partial day adds about 0.15 to every reading (main 0.94 → 1.09) and lifts the IC from t 0.2 to t 2.3, as PS3 found for its gap. All four of these alphas load on the same 5-day reversal (P&L correlation of the close-panel main with −Z_5: 0.96; `__1530` with −Z_5: 0.86).
3. **Today's heavy-volume jumps should be followed too, which does not contradict PS3.**
   - `__1530_old` reverts day t whatever its size and volume, and drops to 0.95 (residual 0.57), the level of γ = 0.
   - PS3's "loud" gaps were all gaps on above-median 09:30-15:30 volume, mostly small. PS6's jumps are the 1% of name-days with |z| > 3 *and* about 2× normal volume.
   - The event study (below) shows both are true. Moves on above-normal volume up to |z| ≈ 3 revert as much as or more than quiet ones; only the extreme heavy-volume moves stop reverting and drift slightly.
4. **Event study of jump days (my diagnostic, `ex`, 1.07% of name-days are jumps, about 21 per session).** I signed the industry-relative return by the jump's direction, starting after the close of the first session we can trade (t = d+1):
   - **|z| > 4 on av > 0.7:** +3 bp over 5 days, +13 over 10. The 5-day drift is positive in 5 of the 9 years with a full window (+11 to +20 bp: 2013, 2014, 2015, 2017, 2019) and negative in 2012, 2016, 2018 and 2020 (−2 to −21 bp).
   - **|z| 3-4 on av > 0.7:** +4 / +3 bp over 5 / 10 days.
   - **Modest moves (|z| 1-3):** these revert at every volume level (−4 to −16 bp over 5 days).

   So the jump term's own drift is small (t ≈ 1). Most of the gain in point 1 comes from *not* reverting these names, whose reversal is zero, while their extreme z would put them at the edge of a rank-weighted reversal book. That is why the jump term alone (`__jmp`, gated) is weak: 0.23 at h0, IC t −0.6, about 21 names a day, too few for a book.
5. **Quiet large moves look like they revert hugely, but that is March 2020.**
   - |z| > 4 on below-normal volume gives −273 bp over 5 days (t −8.9) across `ex`. But 1,453 of those 2,023 events fall in 2020, mostly 9-19 March 2020: market volume was so high that the median-adjusted av of many crashing names was negative.
   - Without 2020 the same bucket gives −25 bp (t −0.8), and |z| 3-4 quiet moves −4 bp (t −0.5).
   - The quiet-jump term alone (`__jmp_quiet`) is noisy and sparse (h0 −0.44 with years from −1.95 to +2.20).
   - Without the volume condition (`__novol`), following every |z| > 3 day costs 0.33 at h0 (0.61 against 0.94). The volume condition matters, but because quiet big moves still revert a little, not because of a strong quiet-jump effect.
6. **Plateaus everywhere; no spike.**
   - jump threshold 2.5 / 3 / 4: 0.94 / 0.94 / 0.89;
   - volume threshold 0.4 / 0.7 / 1.0: 0.95 / 0.94 / 0.88;
   - γ 0.5-2: 0.94-0.95;
   - lookback at 15:30, k = 3 / 5 / 10: 1.15 (h2) / 1.09 / 0.92.
   - The close-panel k = 10 (0.79) is weaker than k = 5, as the catalogue expected.
7. **Longer drift is not there.** Carrying loud jumps for 21 sessions with linear decay (`__jmp21`) gives 0.12 at best. On daily bars, heavy-volume jumps do not drift like post-earnings news. The old `dx_jev_mat_reversal` with true news flags remains the better place for a news-drift test.
8. **Size: the bottom half is stronger, as the catalogue predicted, but both halves work.**
   - `__1530_bot`: 1.19 at h0 (residual 0.96), the best reading here. `__1530_top`: 1.05 at h2, but 0.87 at h0 (IC t 3.0, higher than the bottom's 1.9).
   - By liquidity tercile the main's P&L is 49% / 29% / 22% (low / mid / high), and every tercile is positive (Sharpe 1.34 / 0.78 / 0.61).
   - The jump drift itself is about the same in both halves: |z| > 4 loud jumps give +5 / +11 bp (top half, 5 / 10 days) and +1 / +13 (bottom half).
9. **Neutralisation.** Plain is 0.15-0.3 lower than styled throughout, and the plain residual of the 15:30 readings is about half the styled one. As with PS3, removing beta, volatility and size exposure helps these reversals. The exception is `__1530_bot`, which keeps 0.98 plain.

## 4. Robustness of the chosen ones (`ex`)

- **`__1530` (main).**
  - **Half-lives:** 1.09 / 1.02 / 0.93 / 0.84 / 0.64 / 0.39 / 0.25 at h0 / 2 / 5 / 10 / 20 / 40 / 60, a smooth decline from h0. Its net Sharpe peaks at 0.10 at h10 (turnover 0.18).
  - **Years** (styled, h0): 2012 2.81, 2013 4.09, 2014 0.60, 2015 1.50, 2016 1.07, 2017 1.68, 2018 0.27, 2019 −0.64, 2020 2.16, 2021 0.00. Positive in 8 of 10, with only 2019 below zero. The close-panel main and −Z_5 are negative in 2014, 2016 and 2019; the 15:30 split is positive in 2014 and 2016.
  - **Sides:** both earn (long 1.7%, short 1.9% a year against the equal-weighted market).
  - **Concentration:** the top 1% of name-days carry 12% of absolute P&L, and clipping returns at ±30% changes nothing (1.13). The largest name-days are real biotech and meme events (ICPT 2014-01-09 +281%, PBYI 2014-07-23, KRYS, AMC 2021-06-02, IDIX), none flagged `suspect`.
  - **Parameters:** a plateau over γ, the thresholds and k (section 3.6). Both halves are positive.
- **Close-panel main `r2_ps6_rev_ex_jump`.**
  - Against −Z_5 by year (styled, h0): ahead in 2013 (3.40 vs 2.26), 2014 (−0.32 vs −0.87), 2015 (0.70 vs 0.17), 2017 (1.69 vs 0.93), 2019 (−0.34 vs −0.74) and 2020 (2.23 vs 2.00). Behind in 2012 (1.98 vs 2.46), 2018 (0.59 vs 1.30) and 2021 (0.61 vs 0.86). Level in 2016.
  - The split helps in 6 of 10 years. The gain is not one era.
- **`__1530_bot`.** This is the same score within the less liquid half (gated, so it trades about 1,000 names). It gives 1.19 / 0.96 residual on `ex`, and plain 0.98.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Same cell format as section 2. The `ex` headline is repeated for reference. The by-year cells give the gross Sharpe at h0, 2022 / 2023.

| Expression | Styled | Plain | Styled by year (h0) | Plain by year (h0) |
|---|---|---|---|---|
| `__1530` (main) | 0.49 (h20) · 0.46 · 0.73 / 0.60 · 0.17 (0.5) · 0.14 · 0.15 | **1.09 (h0) · 1.09** · 0.40 / 0.40 · 0.66 (1.4) · 0.59 · 0.19 | 0.46 / 0.49 | 1.40 / 0.64 |
| close-panel main | 0.51 (h0) · 0.51 · **1.15 / 1.15** · −0.17 (−0.5) · 0.59 · 0.16 | **1.28 (h0) · 1.28 · 1.44 / 1.44** · 0.35 (0.7) · 0.58 · 0.07 | 0.31 / 0.82 | 1.72 / 0.61 |
| `__1530_bot` | 0.29 (h60) · 0.26 · 0.51 / 0.23 · −0.01 (−0.0) · 0.09 · −0.06 | 0.81 (h0) · 0.81 · −0.04 / −0.04 · 0.23 (0.8) · 0.60 · −0.03 | 0.39 / 0.09 | 1.29 / 0.01 |
| *`ex`, for reference: `__1530`* | *1.09 (h0) · 1.09 · 0.83 / 0.83* | *0.80 (h0) · 0.80 · 0.46 / 0.46* | | |

- **All three are positive in both years and both versions; none reverses.**
- **Styled, the fast edge roughly halved.** `__1530` is 0.46 at h0 against 1.09 on `ex`, and its half-life profile is flat (0.33-0.49 at every h). Plain kept it fully: 1.09 at h0, the same as styled on `ex`.
  - PS3 saw the same on `cf`: in 2022 the style neutralisation hurt short-term reversals rather than helped.
  - On `cf` the styled `__1530` loads −0.31 on momentum (`mr_beta_mom`), against about 0 plain.
- **After momentum and reversal, the split holds up best.** The close-panel main keeps a residual Sharpe of 1.15 styled and 1.44 plain, above its gross: on `cf` the reversal factor book itself did poorly, and the part of PS6 that is not reversal (not reverting, and following, the jump days) carried it. `__1530`'s residual is 0.60 / 0.40.
  - I did not run −Z_5 or `__1530_all` on `cf` (cf rule: main and two runners-up), so the split against the unsplit benchmark on `cf` is not measured directly. The residual numbers are the indirect evidence.
- **The long side carried `cf`.** Styled long 1.5% a year, short 0.0% (`__1530`).
- **Name-days:** the largest are real biotech events (RETA 2023-03-01 +199%, MDGL 2022-12-19, IMGN 2023-05-03, RXDX, PRVB), none flagged `suspect`. Clipping at ±30% changes the styled Sharpe by less than 0.1 for the two full-universe readings. For `__1530_bot` styled it falls from 0.26 to 0.16: five biotech name-days each carry about 20% of its small P&L.
- **`__1530_bot`, the best on `ex` (1.19), was the weakest on `cf`.** Its 2023 is flat in both versions. The bottom-half edge did not hold its lead.
- Two years is short. Treat this as a weak confirmation of the thesis's direction, and a warning that the styled fast edge is regime-dependent.

## 6. Recommendation

- **Main: `r2_ps6_rev_ex_jump__1530`.** This is the catalogue's construction (k = 5, γ = 0.5, |z| > 3, av > 0.7) at the 15:30 decision time: day t to 15:30 is the newest day, and its 09:30-15:30 volume is set against its own norm.
  - `ex` styled gross 1.09 at h0, which is also its best half-life. Residual after momentum and reversal 0.83; plain 0.80 / 0.46.
  - Against the same-timing 5-day reversal (`__1530_all`): +0.22 gross, +0.41 residual.
  - `cf`: styled 0.46 at h0 (0.49 at h20), residual 0.60; plain 1.09.
- **Runners-up:**
  - **`r2_ps6_rev_ex_jump`**, the close-panel catalogue main: no data of day t. `ex` 0.94 / residual 0.71 against −Z_5's 0.78 / 0.23. It is the most robust on `cf`: styled 0.51, plain 1.28, residual 1.15 / 1.44.
  - **`__1530_bot`**, the main within the less liquid half. Best on `ex` (1.19, residual 0.96, plain 0.98), weakest on `cf` (0.26 styled, 0.81 plain).
- **Also worth keeping for the model:**
  - `__1530_g1` (1.12) and `__1530_k3` (1.15 at h2, residual 1.12): neighbours on the plateau.
  - `__1530_vol` (1.11).
  - `__1530_all` and `__z5`: the same-timing benchmarks.
  - `__jmp_novol`: the jump term alone, a sparse anti-reversal diagnostic with residual 0.73.
- **Expressions tried:** 27, all registered and evaluated on `ex`; 3 run once on `cf`. Every evaluation is in `summary_ex.parquet` / `summary_cf.parquet`. My event study of jump days is in my scratch folder (`event.py`, `events_list.py`), and section 3 gives its numbers.
- **What the thesis turned out to be.** On daily bars the heavy-volume jump is better *excluded* from a reversal than *followed*. Its own drift is a few basis points over 5-10 days (t ≈ 1). Most of the gain is from not betting on reversal of names that don't revert. That is still worth having: it cuts the reversal-factor loading (0.93 → 0.78) and triples the residual Sharpe on `ex`. γ anywhere in 0.5-2 does the same, so the exact weight does not matter.
- **The PS3 tension.** PS3's loud gaps revert more; PS6's loud jumps don't revert. Both hold:
  - moves on above-normal volume up to about 3σ revert at least as much as quiet ones;
  - only the roughly 1% of name-days with a >3σ move on about 2× volume stop reverting;
  - following today's such jumps at 15:30 is worth +0.14 at h0 over reverting them (`__1530` against `__1530_old`).
- **Cost levers** (judge on gross; net Sharpes are about 0): turnover is 0.6 a day at h0. The main keeps 0.84 gross at h10 (turnover 0.18), where its net Sharpe is +0.10.
  - Smooth more: `__1530` at h10.
  - Run it as the jump-aware overlay of an existing reversal book, rather than as a separate book. The only new trades are the roughly 21 jump names a day.
  - Trade only names whose score crosses a band.
- **For the user to judge:**
  - **Styled or plain for these reversals.** Styled was better on `ex` (1.09 vs 0.80); plain on `cf` (1.09 vs 0.46). PS3 saw the same flip.
  - **Whether PS6 should be merged with PS3.** PS6 belongs with PS3 and PS1 as one jump-aware reversal composite rather than as a separate alpha. Its P&L correlation with −Z_5 is 0.86-0.96; what it adds is the exclusion of loud jumps.

## 7. Harness gaps and data problems

- **ADV as a median.** `ops` has no rolling median. I used the 63-session mean of log dollar volume as the norm, which is the log of a geometric mean rather than of the catalogue's median. The volume threshold is a plateau (0.4 / 0.7 / 1.0), so the choice does not matter here. A `ts_median` (or quantile) in `ops` would make the catalogue's ADV exact.
- **Market-wide volume days.** Subtracting the cross-sectional median of av removes market-wide volume, as the catalogue says. In March 2020 this made many crashing names "quiet", which created the large quiet-jump effect of section 3.5. A conditioner on market volume state (PSC16) would separate the two; it needs a time-series test, not this evaluator.
- **No VWAP.** No PS6 expression uses the panel `vwap`. The 15:30 readings use `vwap_1530` only to turn `volume_1530` into dollar volume for the volume ratio, and `data_readiness.md` notes that for ranks 1,001-2,000 it is the hlc3 approximation. A ratio against its own 63-day norm is barely affected. Re-running is not needed after the tick rebuild, but `__1530*` could be re-run to confirm.
- **Shared module hash.** As PS3 noted, appending to `px_short.py` changes the module source that every alpha's recorded config hashes. PS6's three batches were each formatted before their run, so their configs match the module as it was at that run, not the final file byte for byte. No PS3 line was changed: the diff is insertions only.
- **Gated sparse jump terms.** The jump terms alone (`__jmp*`) trade about 5-25 names a day, below the 50-name guidance in `implementation.md`. I kept them as diagnostics of the jump term's sign, not as books. The event study in my scratch folder is the cleaner read of the jump drift.
- **Panel cache warning.** The panel cache warning (`its session VWAP may be stale`) printed on every run; I ignored it as instructed.

# PR2 · `lowrisk_short_leg_kink`: the low-risk anomaly as a kink, not a slope

*Round 2, 2026-12-17, on the fixed data. Code: `src/veyra/research/alphas/r2/px_risk.py` (PR2 section; PR3's alphas above it are unchanged). 33 expressions registered, all kept. Scratch scripts: `C:/Users/diego/AppData/Local/Temp/claude/s/788439766341/scratchpad/scale/PR2/`.*

## 1. Mechanism

The low-risk anomaly should come from the most speculative names: the top tail of idiosyncratic volatility, lottery-like maximum returns (SMAX) and turnover. Those names are overpriced and hard to short. Below the tail, risk should be priced roughly flat. The evaluator's neutraliser removes beta, log 63-session volatility and size *linearly*, so it takes out a slope but should leave a kink. The score is minus the sum of three top-quintile hinges, max(0, p − 0.8) / 0.2, on the cross-sectional percentiles of iv63, SMAX and 63-session turnover. Names below all three kinks score 0. The catalogue predicts the tail underperforms; the edge should be stronger in the smaller half, for low-priced names and after market run-ups. It also gives two ways to refute it: the return comes evenly from both sides of the kink, or it disappears once linear residual volatility is removed.

**Which version is the headline.** I judged PR2 on the **styled** version (industry + beta, volatility, size) and did not set `style_thesis`. I show the industry-only (**plain**) version beside it.
- Decision 5 sends risk-premium theses (low volatility, low beta, idiosyncratic volatility) to the industry-only version. PR2 is about the low-risk anomaly, so I checked that question first.
- But the catalogue types PR2 as reversal/overreaction (overpricing of a tail), not as a risk premium. Its whole claim is that the kink survives the *linear* style neutraliser. Judging it industry-only would test the slope it says is not the point.
- The data agree. Plain is much worse (main: 0.10 against 0.53). The plain book is short beta and the market: its P&L correlation is −0.49 with the market and −0.57 with the beta factor. Its plain/styled P&L correlation is only 0.5. Its plain IC is higher (t 5.6), but that IC is the volatility level, and the level does not pay on a P&L basis (see PR3's report for the same pattern).

**Timing.** Every window ends at t−1, as in the catalogue's notation, so no data from session t is read, not even the 15:30 snapshot. The raw panels are built on rows ≤ s and delayed one session. The percentiles are taken among the universe of session t, which is known at its formation date.

**Construction.**
- iv63 is the standard deviation of PR3's out-of-sample residual `e` (market and leave-one-out industry, 252-session OLS) over 63 sessions.
- SMAX is the mean of the 5 largest returns in 21 sessions, divided by the 63-session volatility. Suspect bars are removed.
- Turnover is dollar volume over the previous session's EDGAR market cap, capped at 0.5 and averaged over 63 sessions. It is NaN without a market cap; that hinge is then 0.

All expressions pass `leak.assert_no_same_day_leak` and `assert_no_future_rows` on `leak.synthetic`. None uses VWAP.

## 2. Expressions tried (`ex`, 2012-2021)

All names start with `r2_pr2_lowrisk_short_leg_kink`.
- Each cell gives: gross Sharpe at the best-gross half-life (h) · gross at h0 · residual Sharpe after momentum and reversal, best-gross h / h0 · mean rank IC in % (Newey-West t) · daily turnover at the best-net half-life · net Sharpe at the best-net half-life.
- **Styled** = industry + beta, volatility and size (the headline). **Plain** = industry only.
- Rank transform and rank sizing unless stated. "+rv+liq" means the neutraliser also removes the `resvol` and `liquidity` (log turnover) styles, through a custom `neutral` (`industry+style:beta,vol,size,resvol,liquidity`). Its plain version is the same as the main's.
- For the gated alphas (`__half_s`, `__smax_half_s`, `__smax_lowpx`) the all-names IC also ranks the zeros. Their subset ICs (`ic_event` t, styled) are 4.8, 1.8 and 2.2.

| Suffix | What is different | Why | Styled | Plain |
|---|---|---|---|---|
| (main) | iv63 + SMAX + turnover hinges, kink 0.8 | the catalogue's expected best | 0.53 (h2) · 0.52 · 0.41 / 0.30 · 0.44 (4.7) · 0.045 · −0.05 | 0.10 (h0) · 0.10 · 0.14 / 0.14 · 0.78 (5.6) · 0.028 · −0.12 |
| `__z` | z-scored instead of ranked | rank turns the kink into a step; z keeps its shape | 0.38 (h2) · 0.36 · 0.24 / 0.13 · 0.35 (3.0) · 0.031 · −0.04 | 0.05 (h2) · 0.05 · 0.14 / 0.11 · 0.79 (6.2) · 0.028 · −0.11 |
| `__k70` | kink at 0.7 | catalogue grid | 0.61 (h0) · 0.61 · 0.40 / 0.40 · 0.41 (4.1) · 0.059 · −0.02 | 0.13 (h0) · 0.13 · 0.17 / 0.17 · 0.87 (5.2) · 0.037 · −0.14 |
| `__k90` | kink at 0.9 | catalogue grid | 0.42 (h2) · 0.41 · 0.26 / 0.17 · 0.26 (2.4) · 0.033 · −0.07 | 0.08 (h0) · 0.08 · 0.11 / 0.11 · 0.56 (5.5) · 0.030 · −0.11 |
| `__max` | largest hinge, not the sum | a name in any one tail is speculative | 0.54 (h2) · 0.53 · 0.41 / 0.31 · 0.45 (4.9) · 0.033 · −0.08 | 0.11 (h0) · 0.11 · 0.14 / 0.14 · 0.76 (5.7) · 0.028 · −0.13 |
| `__iv` | iv63 hinge only | which component carries it? | 0.45 (h0) · 0.45 · 0.43 / 0.43 · 0.33 (3.3) · 0.027 · 0.18 | −0.01 (h60) · −0.01 · 0.16 / 0.18 · 0.74 (5.1) · 0.025 · −0.09 |
| `__smax` | SMAX hinge only | which component carries it? | 0.99 (h5) · 0.78 · 0.89 / 0.43 · 0.18 (1.6) · 0.089 · 0.22 | 0.70 (h5) · 0.62 · 0.50 / 0.27 · 0.19 (1.8) · 0.087 · 0.17 |
| `__to` | turnover hinge only | which component carries it? | −0.13 (h60) · −0.23 · −0.04 / −0.18 · −0.01 (−0.1) · 0.026 · −0.37 | −0.14 (h60) · −0.19 · 0.03 / −0.02 · 0.29 (2.6) · 0.023 · −0.25 |
| `__lin` | control: −p_iv63, linear | is it a kink or a slope? | 0.71 (h0) · 0.71 · 0.74 / 0.74 · 0.27 (2.8) · 0.036 · 0.27 | −0.05 (h0) · −0.05 · 0.15 / 0.15 · 0.98 (3.7) · 0.027 · −0.17 |
| `__p4` | −p_iv63⁴, z-scored | the catalogue's smooth convex form (ranked it would equal `__lin`) | 0.49 (h2) · 0.49 · 0.47 / 0.45 · 0.46 (4.0) · 0.026 · 0.23 | −0.04 (h60) · −0.04 · 0.13 / 0.15 · 0.99 (4.4) · 0.023 · −0.12 |
| `__low` | mirror: bottom-quintile hinges, long the safest | is there a kink at the safe end too? | 0.30 (h2) · 0.30 · 0.19 / 0.04 · −0.20 (−2.5) · 0.048 · −0.35 | −0.05 (h0) · −0.05 · −0.14 / −0.14 · −0.07 (−0.6) · 0.045 · −0.44 |
| `__xlin` | main ⟂ the linear p_iv, p_SMAX, p_to (cross-sectional OLS) | convexity only, nothing linear left | 0.14 (h60) · −0.09 · 0.07 / −0.14 · 0.36 (4.3) · 0.027 · −0.18 | 0.27 (h60) · 0.06 · 0.27 / 0.10 · 0.38 (4.3) · 0.026 · 0.02 |
| `__xrv` | main, neutraliser + `resvol` | the catalogue's refutation test | 0.61 (h0) · 0.61 · 0.33 / 0.33 · 0.40 (5.2) · 0.047 · −0.13 | as main |
| `__xliq` | main, neutraliser + `liquidity` | `__to` lost money: is it a turnover style drag? | 0.86 (h2) · 0.83 · 0.72 / 0.60 · 0.47 (5.4) · 0.061 · 0.16 | as main |
| **`__xsty`** | main, neutraliser + `resvol` + `liquidity` | both of the above | **0.95 (h2) · 0.93 · 0.75 / 0.65 · 0.43 (5.8)** · 0.063 · 0.08 | as main |
| `__xsty_k70` | `__xsty`, kink 0.7 | plateau | 1.09 (h2) · 1.07 · 0.93 / 0.84 · 0.38 (4.9) · 0.066 · 0.18 | as `__k70` |
| `__xsty_k90` | `__xsty`, kink 0.9 | plateau | 0.71 (h2) · 0.69 · 0.47 / 0.37 · 0.31 (3.7) · 0.033 · −0.02 | as `__k90` |
| `__xsty_xrev` | `__xsty` score ⟂ 5- and 21-session returns | is it 1-month reversal? | 0.33 (h40) · −0.07 · 0.17 / −0.23 · 0.34 (5.3) · 0.036 · −0.17 | 0.02 (h60) · −0.18 · 0.18 / −0.07 · 0.74 (5.2) · 0.030 · −0.10 |
| `__half_s` | main, gated to the less liquid half (hold 5) | catalogue: stronger in half S | 0.64 (h0) · 0.64 · 0.41 / 0.41 · 0.42 (4.9) · 0.052 · 0.08 | 0.27 (h0) · 0.27 · 0.29 / 0.29 · 0.59 (5.3) · 0.030 · −0.01 |
| `__ivsmax` | iv63 + SMAX hinges, no turnover | drop the component that hurts | 0.77 (h5) · 0.72 · 0.67 / 0.44 · 0.45 (4.9) · 0.053 · 0.15 | 0.21 (h0) · 0.21 · 0.20 / 0.20 · 0.76 (6.5) · 0.032 · −0.05 |
| `__iv_xlin` | iv hinge ⟂ linear p_iv | convexity of iv only | 0.18 (h60) · −0.11 · 0.12 / −0.15 · 0.24 (2.8) · 0.026 · −0.10 | 0.30 (h60) · 0.04 · 0.31 / 0.08 · 0.22 (2.3) · 0.025 · 0.07 |
| `__iv_xsty` | iv hinge, neutraliser + resvol + liquidity | does the iv kink survive linear resvol? | 0.56 (h0) · 0.56 · 0.51 / 0.51 · 0.31 (4.2) · 0.029 · 0.19 | as `__iv` |
| `__smax_k70` | SMAX hinge, kink 0.7 | plateau | 0.92 (h5) · 0.75 · 0.79 / 0.36 · 0.27 (2.9) · 0.089 · 0.16 | 0.62 (h5) · 0.57 · 0.38 / 0.19 · 0.20 (2.1) · 0.088 · 0.10 |
| `__smax_k90` | SMAX hinge, kink 0.9 | plateau; the far tail | 1.03 (h5) · 0.93 · 0.93 / 0.65 · 0.06 (0.4) · 0.086 · 0.30 | 0.81 (h5) · 0.79 · 0.65 / 0.52 · 0.18 (1.4) · 0.083 · 0.28 |
| `__smax_lin` | control: −p_SMAX, linear (old `max5` as a rank) | kink or slope, for SMAX | 0.80 (h5) · 0.65 · 0.65 / 0.21 · 0.21 (1.9) · 0.083 · 0.19 | 0.46 (h5) · 0.44 · 0.17 / −0.02 · 0.06 (0.5) · 0.080 · 0.03 |
| `__smax_xlin` | SMAX hinge ⟂ linear p_SMAX | convexity of SMAX only | 0.26 (h60) · 0.04 · 0.24 / 0.27 · 0.13 (2.1) · 0.051 · −0.30 | 0.39 (h60) · 0.21 · 0.50 / 0.51 · 0.30 (4.5) · 0.046 · 0.03 |
| `__smax_xrev` | SMAX hinge ⟂ 5- and 21-session returns | is the SMAX tail 1-month reversal? | 0.20 (h60) · −0.55 · 0.06 / −0.35 · 0.19 (2.1) · 0.060 · −0.19 | 0.16 (h60) · −0.39 · 0.32 / −0.02 · 0.23 (2.1) · 0.054 · −0.11 |
| `__smax_xsty` | SMAX hinge, neutraliser + resvol + liquidity | robustness | 1.07 (h5) · 0.82 · 0.95 / 0.49 · 0.15 (1.5) · 0.091 · 0.20 | as `__smax` |
| `__smax_low` | mirror: bottom SMAX hinge, long the least lottery-like | which side of the SMAX kink pays? | 0.57 (h5) · 0.48 · 0.41 / 0.07 · 0.15 (1.2) · 0.088 · −0.04 | 0.27 (h5) · 0.26 · −0.04 / −0.22 · −0.23 (−2.1) · 0.080 · −0.15 |
| `__smax_w63` | SMAX from the 5 largest returns in 63 sessions | a slower lottery reputation | 0.44 (h2) · 0.41 · 0.31 / 0.17 · −0.15 (−1.1) · 0.061 · −0.09 | 0.43 (h2) · 0.42 · 0.27 / 0.20 · 0.13 (1.2) · 0.077 · −0.00 |
| `__smax_half_s` | SMAX hinge, less liquid half only | catalogue: half S | 0.98 (h5) · 0.82 · 0.88 / 0.51 · 0.11 (0.9) · 0.091 · 0.18 | 0.88 (h5) · 0.76 · 0.75 / 0.49 · 0.09 (0.6) · 0.089 · 0.24 |
| `__smax_lowpx` | SMAX hinge, names priced below the universe median | catalogue: low price | 1.05 (h5) · 0.90 · 0.96 / 0.62 · −0.11 (−0.9) · 0.095 · 0.32 | 0.94 (h2) · 0.84 · 0.75 / 0.59 · −0.14 (−1.0) · 0.093 · 0.29 |
| `__rev21_ctrl` | control: minus the 21-session return through t−1 | the reversal benchmark for the P&L correlations | 0.80 (h2) · 0.79 · 0.60 / 0.47 · 0.08 (0.5) · 0.101 · 0.32 | 0.53 (h0) · 0.53 · 0.10 / 0.10 · 0.08 (0.4) · 0.100 · 0.21 |

33 expressions: 30 PR2 readings and 3 controls (`__lin`, `__smax_lin`, `__rev21_ctrl`).

**Return profile across percentiles** (my diagnostic, `kink.py`). Each figure is the next-day return of the names in a vigintile of the percentile, after industry, beta, volatility and size (styled, exposures of t−1), annualised in %, `ex`. The t-statistics (one observation per day) are mostly below 2, so read only the shape.

| Percentile bin | 0-5 | 5-10 | 10-15 | 15-50 (range) | 50-80 (range) | 80-85 | 85-90 | 90-95 | 95-100 |
|---|---|---|---|---|---|---|---|---|---|
| iv63 | −1.1 | −1.9 (t −2.7) | +0.3 | −0.3 … +1.5 | −0.6 … +0.7 | −2.4 (t −1.8) | −0.5 | −1.2 | **+3.1** (t 1.6) |
| SMAX | **+3.8** (t 1.9) | +1.6 | +2.4 | −0.5 … +1.1 | −1.5 … +0.2 | −1.1 | +0.0 | **−2.8** (t −2.1) | **−4.1** (t −2.4) |
| turnover | −1.4 | −0.1 | −0.5 | −1.2 … +1.3 | −1.1 … +1.4 | +2.1 | +1.9 | −0.1 | +2.1 |

- SMAX top bin by half: −1.7 in half L, −6.0 in half S.
- Adding `resvol` and `liquidity` to the neutraliser leaves the SMAX profile almost unchanged (top two bins −2.6 / −3.7).

## 3. What I learned

1. **The catalogue's composite works styled (0.53), and SMAX carries it.** Of the three components, SMAX alone gives 0.99, iv63 alone 0.45, and turnover alone −0.13. Turnover's tail is not overpriced after the styles: its top vigintiles are slightly *positive*. Adding it to the composite dilutes the composite and brings a liquidity-style loser into the book: the main's P&L correlation with the `liquidity` factor is −0.55.
2. **Removing linear residual volatility does not kill it; it helps.** This is the catalogue's own refutation test. `__xrv` (neutral also to `resvol`) gives 0.61 against 0.53. Neutralising the `liquidity` style as well (`__xsty`) lifts the composite to 0.95 (h2) / 0.93 (h0), with IC t 5.8, the highest of the thesis. Most of the lift comes from the liquidity term (`__xliq` 0.86). So the turnover hinge's damage was its linear liquidity exposure; once that is neutralised, the turnover tail stops hurting.
3. **For volatility there is no kink: the slope is the edge.** The linear control `−p_iv63` (`__lin`) gives 0.71 styled, more than the iv63 hinge (0.45) or the smooth convex form (`__p4`, 0.49). The convex part alone, after removing the linear percentile (`__iv_xlin`), is 0.18 at h60 and −0.11 at h0. The vigintile profile shows why: the iv63 return profile is not flat-then-falling. The lowest-volatility names lag, and the top 5% bin is noisy and positive. The linear rank of *residual* volatility survives the core neutraliser because the neutraliser removes *log total* volatility, a different variable. That is PR1's territory (the old `ivol`), not a kink.
4. **For SMAX there is a kink, but it is two-sided and mostly 1-month reversal.**
   - The hinge beats the linear rank (`__smax_lin` 0.80 against 0.99), and it improves further into the tail (k70 / k80 / k90: 0.92 / 0.99 / 1.03).
   - The pure convex part (`__smax_xlin`) is weak (0.26 at h60, 0.04 at h0).
   - The low end pays too: long the least lottery-like quintile (`__smax_low`) gives 0.57, and the bottom vigintiles earn +2 to +4% a year.
   - The tail decays fast: IC falls from 0.18% at lag 1 to about 0 by lag 15, and the best half-life is 5.
   - Removing the 5- and 21-session returns from the score (`__smax_xrev`) takes the h0 gross from 0.78 to −0.55.
   - The SMAX hinge's P&L correlates 0.68-0.77 with a plain 1-month-reversal book (`__rev21_ctrl`, styled 0.80). Regressing that book out leaves a residual Sharpe of 0.26-0.60, depending on the half-life.
   - The evaluator's reversal factor is 5-day, so `mr_resid_sharpe` (0.89 / 0.43) does not catch this. Five extreme up-days in the last month are, mostly, a big 1-month rise.
5. **Which side of the kink carries the return depends on the component** (evaluator `sides`, styled, against the equal-weighted market).
   - SMAX tail: the short side carries more. At h5 the short side earns 1.14% a year (Sharpe 0.60) and the long side 0.83% (Sharpe 1.01). At k90 it is 1.46% short against 0.76% long. This fits the thesis: the lottery tail underperforms.
   - Composite and iv63: the long side carries it. In the main, the long side earns 0.74% a year and the short 0.21% (78% of the gross from the long side). For `__iv` and `__lin` the short side is about 0.
   - The styled neutraliser turns the kinked score into a hump. A convex score minus its linear fit on volatility is long the names just below the kink and short both the safest names and the tail. So "long side" here largely means the moderately risky names below the kink, not the safest.
   - `__xsty` sits between: 0.74% long, 0.62% short.
6. **Size and price: as predicted for SMAX, less so for the composite.**
   - The main composite lives in the least liquid tercile (styled Sharpe 1.02 low, 0.14 mid, −0.69 high). Gating it to half S gives 0.64.
   - `__xsty` is spread over the low and mid terciles (0.82 / 0.79, high 0.10).
   - The SMAX tail works in all terciles (0.78 / 0.81 / 0.35). Its top-bin return is −6.0% a year in half S against −1.7% in half L. Gating SMAX to half S (0.98) or to low-priced names (1.05) keeps the full Sharpe on half the names, so it is more concentrated there per name.
7. **Rank beats z.** `__z` (0.38) is below the ranked main (0.53). Ranking makes the kink a step: every tail name scores below every name at 0. That sharper tail helps.

## 4. Robustness of the chosen ones (`ex`)

- **`__xsty` (main):**
  - Half-lives h0-h60: 0.93 / 0.95 / 0.91 / 0.82 / 0.67 / 0.51 / 0.44. Positive at every half-life, best fast.
  - Kink position: 1.09 / 0.95 / 0.71 at k = 0.7 / 0.8 / 0.9. The sign is stable, but the wider tail is better. That is evidence *against* "only the top quintile is mispriced": more of the distribution than the top 20% carries the effect. I kept the catalogue's k = 0.8 as the main to avoid picking the best of three on `ex`; k = 0.7 is the obvious alternative. The k = 0.7 version is positive in 9 of 10 years, and its liquid-tercile Sharpe is also 0.11.
  - By year (styled, best-gross half-life): 2012 3.0, 2013 −0.5, 2014 1.3, 2015 0.6, 2016 0.3, 2017 0.2, 2018 0.2, 2019 1.6, 2020 1.3, 2021 1.7. Positive in 9 of 10 years; IC positive in 10 of 10.
  - Size terciles (styled Sharpe): low 0.82, mid 0.79, high 0.10.
  - Clipping daily returns at ±30% gives 0.98. The top 1% of name-days hold 11% of the absolute P&L, and the top 10 names 16%. One of its top 10 name-days is a suspect bar (CMRX, 2015-12-28, −81%, 0.8% of the P&L).
  - Style factor correlations are all small (largest: `rev` −0.26, `eyield` 0.22, `resvol` −0.20).
  - Momentum/reversal regression: beta on 5-day reversal 0.18, R² 0.21, residual Sharpe 0.75 / 0.65.
  - **Main caveat: about half of it is 1-month reversal.** P&L correlation with `__rev21_ctrl` is 0.52 (best half-life) and 0.65 (h0), and the residual Sharpe after it is 0.50-0.54. Removing the 5- and 21-session returns from the score (`__xsty_xrev`) leaves 0.33 at h40 and −0.07 at h0, with IC t still 5.3. What remains is a slower, smaller piece.
  - Plain version: 0.10, the same as the main's plain.
- **`__smax` (the SMAX hinge at the catalogue's k = 0.8):**
  - Neighbouring kinks: 0.92 (k70), 0.99 (k80), 1.03 (k90): a plateau. I chose k80 rather than the marginally best k90 (which has 17% of its absolute P&L in the top 1% of name-days, against 13%).
  - Half-lives h0-h60: 0.78 / 0.94 / 0.99 / 0.92 / 0.71 / 0.41 / 0.26.
  - Plain version: 0.70; styled/plain P&L correlation 0.89, so it is not a style exposure. Neutral also to resvol and liquidity: 1.07.
  - By year: positive in 7 of 10 (2013 −0.1, 2015 −0.5, 2018 −0.6).
  - Its largest name-days are short positions in lottery spikes that kept rising (ITCI +193%, GME +135%, ACAD +64%). No suspect bar is among them; the top 10 names net to −8% of the P&L.
  - All size terciles positive (0.78 / 0.81 / 0.35). Clipped Sharpe 0.99.
  - Largely 1-month reversal (point 4).
- **`__lin`:**
  - Half-lives h0-h60: 0.71 → 0.43, a slow decay.
  - IC flat at about 0.25% out to lag 20.
  - By year: positive in 7 of 10 at the best half-life (2012 −0.0, 2013 −0.6, 2020 −0.0); IC positive in 9 of 10.
  - **Concentrated in a few jumps on the long side.** The top 10 names give 32% of the P&L (GME, SRPT, NVAX first). The top name-days are long positions on +75% to +295% days (SRPT 2012, PBYI 2014, GME 2021). Clipping returns at ±30% cuts the Sharpe from 0.71 to 0.57. The styled neutraliser makes it long high-total-volatility names whose *residual* volatility ranks low.
  - Low reversal content: P&L correlation with `__rev21_ctrl` is 0.13; residual Sharpe 0.53-0.55.
  - Its plain version is −0.05 (it is a volatility bet that only works with the volatility level neutralised). Its styled P&L correlates 0.33 with the market.

## 5. `cf` result (2022-2023, one run each, logged in `summary_cf.parquet`)

Cells as in section 2. The `cf` window is short (two years, about 500 sessions), so a Sharpe of 1 has a standard error of about 0.7.

| Expression | Styled | Plain | Styled gross by year (best-gross h / h0) |
|---|---|---|---|
| `__xsty` (main) | 1.47 (h60) · 0.39 · 1.51 / 0.45 · 0.53 (2.7) · 0.037 · **1.08** | 0.51 (h60) · 0.43 · 0.81 / 0.50 · 1.45 (3.2) · 0.032 · 0.45 | 2022 1.09 / −0.53; 2023 1.98 / 1.83 |
| `__smax` | 0.63 (h60) · −0.17 · 1.23 / −0.24 · −0.30 (−0.9) · 0.055 · 0.34 | 0.78 (h60) · 0.07 · 1.12 / −0.36 · −0.09 (−0.3) · 0.052 · 0.51 | 2022 0.25 / −0.97; 2023 1.09 / 1.05 |
| `__lin` (control) | **1.54 (h40) · 1.30** · 1.78 / 1.59 · 0.59 (3.1) · 0.030 · **1.26** | 0.43 (h20) · 0.41 · 0.73 / 0.68 · 1.98 (2.7) · 0.025 · 0.38 | 2022 1.58 / 1.20; 2023 1.49 / 1.44 |

- **`__xsty` holds its sign, but on `cf` it pays slowly.**
  - Gross rises with smoothing: 0.39 / 0.52 / 0.80 / 1.02 / 1.23 / 1.39 / 1.47 from h0 to h60. On `ex` it was best fast (h2 0.95) and h60 gave 0.44.
  - The IC is flat out to lag 20 (about 0.5%).
  - Both sides earn (1.33% long, 1.31% short a year at h60), in the low and mid liquidity terciles (1.62 / 1.25, high −0.14), as on `ex`.
  - The fast, reversal-like part did not show up in 2022-23 (h0 2022 −0.53). The slow part did.
- **The SMAX tail did not confirm at its own horizon.** The h0 gross is −0.17 and the IC is negative (t −0.9). Only the heavily smoothed book is positive (0.63 at h60; 2023 only, at h0). This matches the `ex` diagnosis: SMAX's short-horizon edge is mostly 1-month reversal, and `__rev21_ctrl`'s kind of edge was weak in these two years.
- **The linear control `__lin` is the strongest on `cf`.** It gives 1.54 at h40 and 1.30 at h0, positive in both years and in all terciles. Clipping at ±30% leaves 1.45. Its P&L correlation with `__xsty` is only 0.25. A regression on `__xsty` leaves a residual Sharpe of 1.21.
- In all three, plain is well below styled: the edges are not style exposures, and the beta and volatility level in the plain books hurt.

## 6. Recommendation

- **Main: `r2_pr2_lowrisk_short_leg_kink__xsty`.**
  - Score: minus the summed top-quintile hinges of residual volatility, SMAX and turnover percentiles (the catalogue's composite, k = 0.8). Judged styled, with the neutraliser extended to `resvol` and `liquidity`.
  - `ex`: 0.95 gross (h2), 0.93 at h0, residual after momentum/reversal 0.75 / 0.65, IC t 5.8, positive in 9 of 10 years.
  - `cf`: 1.47 at h60 (0.39 at h0), net 1.08.
  - About half of its `ex` P&L is 1-month reversal. The slow remainder is what paid on `cf`.
  - Turnover is 6% a day at h2 and 4% at h60. Since `cf` paid slowly, a slow book (h40-h60) is the natural cost lever: `ex` gross 0.51 / 0.44 there.
- **Runners-up:**
  - `__smax` (the SMAX tail alone): the best component on `ex` (0.99 at h5), carried more by the short side, as the thesis says. But it is mostly 1-month reversal, and it failed at h0 on `cf` (−0.17). Keep it as a feature, not as a stand-alone.
  - `__lin` (control, linear rank of residual iv63): 0.71 / 0.71 on `ex`, 1.54 / 1.30 on `cf`, little reversal. It is not PR2's kink. It is a slope in *residual* volatility that the total-volatility neutraliser leaves in. It belongs with PR1 (`ivol_vwap_clean`), and the user may want it promoted there. Caution on `ex`: 32% of its P&L comes from 10 names (GME, SRPT, NVAX), long through big up-jumps.
- **Verdict on the thesis**, the user to judge:
  - **Kink against slope:** refuted for volatility. The linear rank beats the hinge, and the pure convexity (`__xlin`, `__iv_xlin`) earns little. For SMAX there is a real convex tail, but the low end pays too (`__smax_low` 0.57). For the composite, a wider tail (k = 0.7) beats k = 0.8 and k = 0.9.
  - **Which side carries the return:** the short side for the SMAX tail. For the composite it is the long side, which after styled neutralisation means the moderately risky names just below the kink.
  - **Survives removing linear `resvol`:** yes (`__xrv` 0.61 against 0.53, `__iv_xsty` 0.56 against 0.45). Removing linear liquidity helps more.
  - **Turnover:** its tail is not overpriced after the styles.
  - **Half S:** stronger there for the main composite; per name for SMAX.
- **Expressions tried:** 33 (30 PR2 readings, 3 controls), all kept in the registry. `cf` runs: 3.
- **Not tested** (time): the catalogue's market-state conditioners (after market run-ups, PRC2; aggregate disagreement, PRC7); `scale="vol"`; k = 0.7 with the slow half-life as a combined main.

## 7. Harness gaps and data problems

- **No 1-month reversal in the momentum/reversal attribution.** `mr_resid_sharpe` uses 12-1 momentum and 5-day reversal. For tail-of-recent-returns ideas (SMAX, MAX), the relevant overlap is the 21-day reversal, which I had to add as a control alpha (`__rev21_ctrl`) and regress out in a scratch script. A 21-day reversal factor book in `mrfactors` would catch it routinely.
- **A custom neutraliser on a two-way alpha.** `neutral="industry+style:beta,vol,size,resvol,liquidity"` works, but the plain version of each such alpha repeats the main's plain evaluation (same score, same neutraliser). That costs a duplicate evaluation and a duplicate trial per variant.
- **Rank vs z for kinked scores.** The rank transform ties every name at 0, so a kinked score becomes a step. That happened to help here (rank 0.53 against z 0.38). A thesis about a kink's *shape* cannot be tested cleanly under the rank default; I used `transform="z"` for `__z` and `__p4`.
- **The return-profile diagnostic** (returns by percentile bin after the styles) needed my own panel-loading script (`kink.py`, about 6 GB). It is the natural test for any "non-linear in a characteristic" thesis, and would be useful as an evaluator option.
- **Market cap** comes from EDGAR (`fund("mcap")`). About 9% of members lack it, and their turnover hinge is then 0. `alpha_map.FILE_TAGS` tags `r2/px_risk.py` as `px` only; PR2's turnover also uses `fu` (market cap).
- No VWAP is used. No suspect bars appear among the top name-days of the chosen expressions (the main has one `CMRX` suspect bar in its top 10 at 1% of the P&L).

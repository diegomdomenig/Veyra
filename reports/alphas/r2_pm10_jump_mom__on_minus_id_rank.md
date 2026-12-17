# r2_pm10_jump_mom__on_minus_id_rank

Overnight jump sum minus open-to-close jump sum, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 1.90 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | 0.0037 / 1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.41** |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year | -0.49% / 0.80% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.33 | 0.39 |
| IC t-stat | 1.90 | 2.04 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.61 |
| Sharpe, gross, unsmoothed | 0.34 | 0.43 |
| Sharpe, gross, best half-life | 0.18 | 0.43 |
| Sharpe, net of 5 bps/side | -0.41 | -0.25 |
| best half-life | 2 | 0 |
| style R² | 0.45 | 0.45 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.24 | -0.03 | 0.07 | -0.02 | -0.29 | 0.59 | 0.11 | -0.04 | 0.30 | -0.16 | -0.08 | 0.06 | -0.02 | 0.15 | 0.45 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.34 | -0.67% | 0.98% | 7.8% |
| 2 | -0.41 | 0.18 | -0.67% | 0.72% | 5.7% |
| 5 | -0.44 | 0.07 | -0.75% | 0.61% | 4.9% |
| 10 | -0.48 | -0.02 | -0.83% | 0.55% | 4.3% |
| 20 | -0.56 | -0.16 | -1.02% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.34 | 0.31 | 0.31 | 0.31 | 0.31 | 0.29 | 0.28 | 0.28 | 0.29 | 0.30 | 0.31 | 0.32 | 0.29 | 0.29 | 0.27 | 0.30 | 0.30 | 0.29 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2022 | 0.41 | 0.18 | -0.36 |
| 2023 | 0.25 | 0.19 | -0.49 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.67 | 0.15 |

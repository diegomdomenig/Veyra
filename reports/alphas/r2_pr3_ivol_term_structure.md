# r2_pr3_ivol_term_structure

Minus ln(iv_21 / iv_252 before it): residual volatility against its own norm.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, best half-life | -0.00 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year | 0.27% / -0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.07 | -0.02 |
| IC t-stat | 0.38 | -0.11 |
| P&L t-stat, gross, unsmoothed | -0.62 | -1.30 |
| Sharpe, gross, unsmoothed | -0.46 | -0.93 |
| Sharpe, gross, best half-life | -0.00 | -0.09 |
| Sharpe, net of 5 bps/side | -0.49 | -0.47 |
| best half-life | 20 | 20 |
| style R² | 0.48 | 0.38 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.12 | 0.41 | 0.07 | 0.14 | 0.32 | 0.12 | -0.03 | 0.12 | -0.40 | -0.18 | -0.35 | -0.29 | -0.41 | 0.22 | 0.48 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.98 | -0.46 | -3.42% | 2.38% | 18.9% |
| 2 | -1.47 | -0.51 | -2.53% | 1.40% | 11.1% |
| 5 | -1.08 | -0.30 | -1.88% | 1.12% | 8.9% |
| 10 | -0.74 | -0.10 | -1.35% | 0.92% | 7.3% |
| 20 | -0.49 | -0.00 | -0.98% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.01 | 0.05 | 0.03 | -0.01 | -0.00 | 0.00 | -0.00 | 0.08 | 0.11 | 0.11 | 0.15 | 0.14 | 0.18 | 0.12 | 0.12 | 0.08 | 0.08 | 0.03 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2022 | -0.28 | -0.87 | -1.29 |
| 2023 | 0.42 | 1.24 | 0.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.31 | -0.13 |

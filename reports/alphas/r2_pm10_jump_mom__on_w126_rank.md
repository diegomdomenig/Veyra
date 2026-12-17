# r2_pm10_jump_mom__on_w126_rank

Overnight jumps of the last six months, ranked.

Family PM, catalogue idea PM10; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.59 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, best half-life | -0.51 |
| **Sharpe, net of 5 bps/side** | **-0.84** |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.19 |
| annual return, net of 5 bps | -1.95% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year | -1.14% / 0.01% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.17 | 0.22 |
| IC t-stat | 0.71 | 0.85 |
| P&L t-stat, gross, unsmoothed | -0.59 | -0.51 |
| Sharpe, gross, unsmoothed | -0.45 | -0.39 |
| Sharpe, gross, best half-life | -0.51 | -0.41 |
| Sharpe, net of 5 bps/side | -0.84 | -0.72 |
| best half-life | 2 | 2 |
| style R² | 0.72 | 0.72 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.45 | -0.30 | 0.08 | 0.08 | 0.01 | -0.28 | 0.73 | 0.20 | -0.04 | 0.35 | -0.16 | -0.20 | -0.03 | -0.15 | 0.13 | 0.72 | -1.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | -0.45 | -1.96% | 0.68% | 5.4% |
| 2 | -0.84 | -0.51 | -1.95% | 0.53% | 4.2% |
| 5 | -0.87 | -0.56 | -2.01% | 0.47% | 3.7% |
| 10 | -0.91 | -0.62 | -2.10% | 0.43% | 3.4% |
| 20 | -1.00 | -0.72 | -2.30% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.16 | 0.16 | 0.17 | 0.18 | 0.18 | 0.19 | 0.18 | 0.18 | 0.18 | 0.19 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2022 | 0.37 | -0.49 | -0.82 |
| 2023 | -0.04 | -0.52 | -0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.40 | 0.15 |

# r2_pm10_jump_mom__firm

Drop jumps on days the industry itself moved >2 sd.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 37% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, best half-life | 0.15 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year | 0.32% / 0.03% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.03 | 0.01 |
| IC t-stat | -0.34 | 0.12 |
| P&L t-stat, gross, unsmoothed | 0.09 | 0.02 |
| Sharpe, gross, unsmoothed | 0.03 | 0.01 |
| Sharpe, gross, best half-life | 0.15 | 0.13 |
| Sharpe, net of 5 bps/side | -0.20 | -0.17 |
| best half-life | 20 | 20 |
| style R² | 0.51 | 0.54 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.20 | 0.14 | 0.02 | -0.03 | -0.00 | 0.65 | 0.08 | 0.18 | 0.20 | -0.22 | -0.28 | -0.27 | -0.12 | 0.16 | 0.51 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.03 | -1.15% | 0.96% | 7.6% |
| 2 | -0.50 | -0.02 | -0.98% | 0.71% | 5.6% |
| 5 | -0.44 | -0.01 | -0.88% | 0.61% | 4.8% |
| 10 | -0.34 | 0.06 | -0.68% | 0.54% | 4.3% |
| 20 | -0.20 | 0.15 | -0.41% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.04 | -0.04 | -0.05 | -0.04 | -0.03 | -0.01 | -0.03 | -0.01 | -0.01 | -0.01 | -0.01 | -0.03 | -0.04 | -0.03 | -0.02 | 0.00 | 0.04 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.10 | 0.08 | -0.28 |
| 2013 | 0.28 | 1.35 | 0.90 |
| 2014 | 0.05 | 0.36 | -0.01 |
| 2015 | 0.19 | -0.17 | -0.49 |
| 2016 | -0.36 | -1.57 | -2.00 |
| 2017 | 0.05 | 0.83 | 0.47 |
| 2018 | -0.01 | 0.80 | 0.44 |
| 2019 | -0.52 | -0.77 | -1.15 |
| 2020 | -0.04 | -0.29 | -0.55 |
| 2021 | 0.16 | 1.09 | 0.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.02 | 0.05 |

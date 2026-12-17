# r2_pm10_jump_mom__on_rank

Overnight jumps, ranked instead of z-scored (damps extreme scores).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.92 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.06 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, best half-life | 0.06 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year | 0.35% / -0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.15 | 0.16 |
| IC t-stat | 1.92 | 2.00 |
| P&L t-stat, gross, unsmoothed | 0.06 | 0.57 |
| Sharpe, gross, unsmoothed | 0.02 | 0.18 |
| Sharpe, gross, best half-life | 0.06 | 0.28 |
| Sharpe, net of 5 bps/side | -0.39 | -0.12 |
| best half-life | 20 | 20 |
| style R² | 0.34 | 0.27 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.07 | -0.02 | 0.03 | -0.02 | 0.54 | -0.02 | 0.14 | 0.19 | -0.14 | -0.18 | -0.16 | -0.09 | 0.11 | 0.34 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.02 | -1.11% | 0.89% | 7.1% |
| 2 | -0.72 | -0.07 | -1.01% | 0.67% | 5.3% |
| 5 | -0.66 | -0.08 | -0.94% | 0.57% | 4.6% |
| 10 | -0.55 | -0.03 | -0.81% | 0.51% | 4.1% |
| 20 | -0.39 | 0.06 | -0.61% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.13 | 0.11 | 0.11 | 0.11 | 0.12 | 0.13 | 0.10 | 0.11 | 0.10 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.16 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | -0.16 | -0.67 |
| 2013 | 0.31 | 1.59 | 1.03 |
| 2014 | 0.35 | -0.31 | -0.82 |
| 2015 | 0.51 | 0.28 | -0.16 |
| 2016 | -0.13 | -2.04 | -2.50 |
| 2017 | 0.34 | 0.99 | 0.52 |
| 2018 | -0.05 | -0.06 | -0.54 |
| 2019 | -0.32 | -1.10 | -1.53 |
| 2020 | -0.20 | -0.79 | -1.18 |
| 2021 | 0.51 | 2.75 | 2.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.24 | 0.12 |

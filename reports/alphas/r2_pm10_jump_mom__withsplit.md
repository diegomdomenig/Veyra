# r2_pm10_jump_mom__withsplit

Main, but split-adjacent days may count as jumps (data check).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 32% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | 0.06 |
| **Sharpe, net of 5 bps/side** | **-0.27** |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year | 0.17% / 0.01% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.07 | -0.02 |
| IC t-stat | -0.70 | -0.20 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.71 |
| Sharpe, gross, unsmoothed | -0.11 | -0.24 |
| Sharpe, gross, best half-life | 0.06 | -0.04 |
| Sharpe, net of 5 bps/side | -0.27 | -0.30 |
| best half-life | 20 | 20 |
| style R² | 0.51 | 0.55 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.21 | 0.13 | 0.03 | -0.01 | -0.05 | 0.63 | 0.12 | 0.16 | 0.20 | -0.23 | -0.28 | -0.29 | -0.13 | 0.14 | 0.51 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | -0.11 | -1.49% | 0.99% | 7.9% |
| 2 | -0.59 | -0.15 | -1.29% | 0.72% | 5.7% |
| 5 | -0.54 | -0.13 | -1.14% | 0.61% | 4.9% |
| 10 | -0.42 | -0.05 | -0.89% | 0.54% | 4.3% |
| 20 | -0.27 | 0.06 | -0.58% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.08 | -0.08 | -0.09 | -0.09 | -0.08 | -0.05 | -0.06 | -0.05 | -0.04 | -0.04 | -0.04 | -0.05 | -0.06 | -0.05 | -0.04 | -0.02 | 0.02 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.08 | 0.14 | -0.22 |
| 2013 | 0.23 | 1.05 | 0.61 |
| 2014 | 0.02 | 0.44 | 0.08 |
| 2015 | 0.19 | -0.25 | -0.56 |
| 2016 | -0.43 | -1.90 | -2.31 |
| 2017 | 0.04 | 0.67 | 0.32 |
| 2018 | 0.06 | 0.84 | 0.49 |
| 2019 | -0.54 | -0.74 | -1.11 |
| 2020 | -0.27 | -0.46 | -0.70 |
| 2021 | 0.13 | 1.13 | 0.82 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.01 | -0.02 |

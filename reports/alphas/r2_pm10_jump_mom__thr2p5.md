# r2_pm10_jump_mom__thr2p5

Lower jump threshold: 2.5 sigma.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.28 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.81 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, best half-life | -0.06 |
| **Sharpe, net of 5 bps/side** | **-0.38** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year | 0.02% / -0.11% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.13 | -0.08 |
| IC t-stat | -1.28 | -0.64 |
| P&L t-stat, gross, unsmoothed | -0.81 | -1.01 |
| Sharpe, gross, unsmoothed | -0.28 | -0.33 |
| Sharpe, gross, best half-life | -0.06 | -0.14 |
| Sharpe, net of 5 bps/side | -0.38 | -0.38 |
| best half-life | 20 | 20 |
| style R² | 0.51 | 0.55 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.22 | 0.12 | 0.04 | -0.01 | -0.05 | 0.62 | 0.14 | 0.15 | 0.22 | -0.23 | -0.28 | -0.30 | -0.13 | 0.13 | 0.51 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.28 | -1.98% | 1.08% | 8.5% |
| 2 | -0.74 | -0.30 | -1.69% | 0.76% | 6.0% |
| 5 | -0.67 | -0.28 | -1.50% | 0.63% | 5.0% |
| 10 | -0.54 | -0.18 | -1.20% | 0.55% | 4.3% |
| 20 | -0.38 | -0.06 | -0.85% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.14 | -0.14 | -0.15 | -0.15 | -0.13 | -0.10 | -0.11 | -0.09 | -0.08 | -0.08 | -0.07 | -0.08 | -0.10 | -0.09 | -0.08 | -0.05 | -0.00 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | -0.09 | -0.45 |
| 2013 | 0.11 | 0.81 | 0.37 |
| 2014 | 0.00 | 0.49 | 0.14 |
| 2015 | 0.18 | -0.33 | -0.63 |
| 2016 | -0.62 | -2.21 | -2.61 |
| 2017 | 0.04 | 0.31 | -0.03 |
| 2018 | -0.00 | 0.72 | 0.37 |
| 2019 | -0.55 | -0.72 | -1.07 |
| 2020 | -0.30 | -0.52 | -0.75 |
| 2021 | -0.05 | 1.20 | 0.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.09 | -0.08 |

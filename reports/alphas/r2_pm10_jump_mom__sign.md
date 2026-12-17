# r2_pm10_jump_mom__sign

Count of up minus down jumps (size ignored).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.74 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 41% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.53 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, best half-life | -0.01 |
| **Sharpe, net of 5 bps/side** | **-0.36** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year | -0.09% / 0.09% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.07 | -0.04 |
| IC t-stat | -0.74 | -0.42 |
| P&L t-stat, gross, unsmoothed | -0.53 | -0.95 |
| Sharpe, gross, unsmoothed | -0.18 | -0.30 |
| Sharpe, gross, best half-life | -0.01 | -0.13 |
| Sharpe, net of 5 bps/side | -0.36 | -0.40 |
| best half-life | 20 | 20 |
| style R² | 0.47 | 0.50 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.20 | 0.11 | 0.03 | -0.02 | -0.08 | 0.60 | 0.14 | 0.14 | 0.19 | -0.22 | -0.27 | -0.29 | -0.12 | 0.12 | 0.47 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.18 | -1.65% | 1.02% | 8.1% |
| 2 | -0.69 | -0.22 | -1.43% | 0.73% | 5.8% |
| 5 | -0.64 | -0.21 | -1.30% | 0.62% | 4.9% |
| 10 | -0.53 | -0.13 | -1.06% | 0.54% | 4.3% |
| 20 | -0.36 | -0.01 | -0.73% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.06 | -0.07 | -0.07 | -0.08 | -0.07 | -0.06 | -0.03 | -0.06 | -0.03 | -0.02 | -0.02 | -0.01 | -0.03 | -0.04 | -0.03 | -0.01 | 0.00 | 0.04 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.06 | -0.15 | -0.58 |
| 2013 | 0.23 | 1.17 | 0.69 |
| 2014 | 0.03 | 0.64 | 0.29 |
| 2015 | 0.09 | -0.22 | -0.54 |
| 2016 | -0.36 | -1.64 | -2.10 |
| 2017 | -0.04 | 0.52 | 0.14 |
| 2018 | -0.01 | 0.56 | 0.17 |
| 2019 | -0.52 | -0.80 | -1.21 |
| 2020 | -0.21 | -0.60 | -0.85 |
| 2021 | 0.15 | 0.88 | 0.54 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.01 | -0.07 |

# r2_pm10_jump_mom__id

Open-to-close residual jumps only (contrast to __on).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -2.26 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 39% |
| event IC (scored names only), mean / t-stat | -0.0024 / -2.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, best half-life | 0.01 |
| **Sharpe, net of 5 bps/side** | **-0.38** |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year | -0.02% / 0.04% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.17 | -0.12 |
| IC t-stat | -2.26 | -1.36 |
| P&L t-stat, gross, unsmoothed | -0.27 | -0.67 |
| Sharpe, gross, unsmoothed | -0.09 | -0.21 |
| Sharpe, gross, best half-life | 0.01 | -0.19 |
| Sharpe, net of 5 bps/side | -0.38 | -0.45 |
| best half-life | 20 | 20 |
| style R² | 0.29 | 0.39 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.18 | 0.10 | 0.05 | -0.03 | -0.08 | 0.41 | 0.17 | 0.06 | 0.14 | -0.18 | -0.22 | -0.26 | -0.10 | 0.06 | 0.29 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.09 | -1.45% | 1.01% | 8.0% |
| 2 | -0.61 | -0.11 | -1.20% | 0.73% | 5.8% |
| 5 | -0.56 | -0.10 | -1.06% | 0.62% | 4.9% |
| 10 | -0.48 | -0.05 | -0.89% | 0.54% | 4.3% |
| 20 | -0.38 | 0.01 | -0.69% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.17 | -0.18 | -0.18 | -0.18 | -0.17 | -0.16 | -0.13 | -0.15 | -0.13 | -0.14 | -0.14 | -0.14 | -0.15 | -0.17 | -0.17 | -0.15 | -0.13 | -0.10 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.08 | 1.21 | 0.69 |
| 2013 | 0.03 | 1.17 | 0.60 |
| 2014 | -0.13 | 0.13 | -0.27 |
| 2015 | -0.18 | 0.08 | -0.31 |
| 2016 | -0.62 | -1.21 | -1.71 |
| 2017 | -0.19 | 0.09 | -0.36 |
| 2018 | 0.10 | 0.93 | 0.49 |
| 2019 | -0.28 | -0.54 | -1.00 |
| 2020 | -0.14 | -0.59 | -0.86 |
| 2021 | -0.20 | -0.14 | -0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | -0.09 | -0.15 |

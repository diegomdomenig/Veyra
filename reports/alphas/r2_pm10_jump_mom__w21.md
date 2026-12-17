# r2_pm10_jump_mom__w21

Jumps of the last month only (t-21..t-3).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.63 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0035 / -2.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.80 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.60 |
| Sharpe, gross, best half-life | -0.34 |
| **Sharpe, net of 5 bps/side** | **-0.81** |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -1.70% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.87% |
| long leg / short leg excess return a year | -0.33% / -0.35% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.07 | 0.00 |
| IC t-stat | -0.63 | 0.03 |
| P&L t-stat, gross, unsmoothed | -1.80 | -1.55 |
| Sharpe, gross, unsmoothed | -0.60 | -0.49 |
| Sharpe, gross, best half-life | -0.34 | -0.32 |
| Sharpe, net of 5 bps/side | -0.81 | -0.69 |
| best half-life | 20 | 20 |
| style R² | 0.38 | 0.43 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.27 | 0.06 | 0.08 | -0.01 | -0.14 | 0.47 | 0.17 | 0.10 | 0.20 | -0.20 | -0.26 | -0.25 | -0.08 | 0.08 | 0.38 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.64 | -0.60 | -4.14% | 2.38% | 18.9% |
| 2 | -1.47 | -0.67 | -3.50% | 1.65% | 13.1% |
| 5 | -1.35 | -0.65 | -3.00% | 1.31% | 10.4% |
| 10 | -1.12 | -0.53 | -2.39% | 1.01% | 8.0% |
| 20 | -0.81 | -0.34 | -1.70% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.05 | -0.04 | -0.07 | -0.08 | -0.04 | -0.03 | -0.04 | -0.12 | -0.13 | -0.11 | -0.03 | -0.03 | -0.04 | 0.01 | -0.01 | -0.03 | -0.02 | -0.04 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.57 | -1.10 | -1.73 |
| 2013 | -0.40 | 1.29 | 0.59 |
| 2014 | -0.14 | 0.31 | -0.17 |
| 2015 | 0.27 | -0.07 | -0.52 |
| 2016 | 0.11 | -1.09 | -1.64 |
| 2017 | 0.08 | 0.46 | -0.13 |
| 2018 | 0.24 | -0.03 | -0.59 |
| 2019 | 0.21 | -0.69 | -1.24 |
| 2020 | -0.46 | -1.15 | -1.44 |
| 2021 | -0.00 | -0.37 | -0.81 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.01 | -0.00 |

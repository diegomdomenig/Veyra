# r2_pm10_jump_mom__events

Only stocks with a jump in the window hold a position.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.31 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.38 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, best half-life | 0.06 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.51% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year | 0.15% / 0.03% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.10 | -0.04 |
| IC t-stat | -0.82 | -0.26 |
| P&L t-stat, gross, unsmoothed | -0.38 | -0.70 |
| Sharpe, gross, unsmoothed | -0.14 | -0.23 |
| Sharpe, gross, best half-life | 0.06 | -0.09 |
| Sharpe, net of 5 bps/side | -0.25 | -0.31 |
| best half-life | 20 | 20 |
| style R² | 0.55 | 0.61 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.20 | 0.17 | 0.02 | -0.01 | -0.03 | 0.66 | 0.09 | 0.17 | 0.17 | -0.24 | -0.29 | -0.31 | -0.15 | 0.15 | 0.55 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.14 | -1.61% | 1.04% | 8.2% |
| 2 | -0.50 | -0.12 | -1.01% | 0.52% | 4.1% |
| 5 | -0.45 | -0.09 | -0.88% | 0.46% | 3.6% |
| 10 | -0.36 | -0.03 | -0.72% | 0.42% | 3.3% |
| 20 | -0.25 | 0.06 | -0.51% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.09 | -0.09 | -0.10 | -0.12 | -0.12 | -0.09 | -0.07 | -0.09 | -0.07 | -0.05 | -0.04 | -0.03 | -0.04 | -0.03 | -0.04 | -0.03 | 0.00 | 0.04 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.09 | 0.37 | 0.02 |
| 2013 | 0.20 | 0.92 | 0.50 |
| 2014 | 0.01 | 0.72 | 0.37 |
| 2015 | 0.28 | 0.00 | -0.28 |
| 2016 | -0.57 | -2.31 | -2.70 |
| 2017 | 0.09 | 0.57 | 0.23 |
| 2018 | 0.06 | 0.89 | 0.56 |
| 2019 | -0.60 | -0.75 | -1.10 |
| 2020 | -0.30 | -0.40 | -0.62 |
| 2021 | -0.05 | 0.93 | 0.62 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.03 | -0.08 |

# r2_pm10_jump_mom__decay

Exponentially decayed jump sum, half-life 21 sessions.

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.88 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year | 0.01% / -0.02% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | -0.06 | -0.02 |
| IC t-stat | -0.64 | -0.14 |
| P&L t-stat, gross, unsmoothed | -0.88 | -0.96 |
| Sharpe, gross, unsmoothed | -0.31 | -0.32 |
| Sharpe, gross, best half-life | -0.02 | -0.10 |
| Sharpe, net of 5 bps/side | -0.34 | -0.35 |
| best half-life | 20 | 20 |
| style R² | 0.52 | 0.57 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.23 | 0.12 | 0.04 | -0.01 | -0.08 | 0.62 | 0.13 | 0.15 | 0.20 | -0.23 | -0.29 | -0.29 | -0.12 | 0.12 | 0.52 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.31 | -2.14% | 1.16% | 9.2% |
| 2 | -0.75 | -0.28 | -1.71% | 0.81% | 6.4% |
| 5 | -0.66 | -0.24 | -1.44% | 0.66% | 5.2% |
| 10 | -0.52 | -0.15 | -1.11% | 0.55% | 4.4% |
| 20 | -0.34 | -0.02 | -0.75% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.05 | -0.05 | -0.05 | -0.05 | -0.04 | -0.01 | -0.03 | -0.01 | 0.00 | 0.01 | 0.01 | -0.01 | -0.00 | -0.01 | 0.01 | 0.03 | 0.06 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.15 | -0.04 | -0.42 |
| 2013 | 0.25 | 1.22 | 0.76 |
| 2014 | -0.12 | 0.51 | 0.16 |
| 2015 | 0.32 | -0.16 | -0.46 |
| 2016 | -0.46 | -1.84 | -2.24 |
| 2017 | 0.04 | 0.68 | 0.33 |
| 2018 | 0.18 | 0.59 | 0.24 |
| 2019 | -0.29 | -0.57 | -0.94 |
| 2020 | -0.31 | -0.67 | -0.90 |
| 2021 | -0.10 | 0.69 | 0.38 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.05 | 0.01 |

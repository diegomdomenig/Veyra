# r2_pm10_jump_mom__on

Overnight residual jumps only (the paper's strongest leg).

Family PM, catalogue idea PM10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.07 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | 0.03 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.65% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year | 0.38% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.14 | 0.16 |
| IC t-stat | 1.87 | 1.99 |
| P&L t-stat, gross, unsmoothed | -0.07 | 0.46 |
| Sharpe, gross, unsmoothed | -0.02 | 0.15 |
| Sharpe, gross, best half-life | 0.03 | 0.25 |
| Sharpe, net of 5 bps/side | -0.39 | -0.12 |
| best half-life | 20 | 20 |
| style R² | 0.35 | 0.26 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.09 | -0.02 | 0.02 | -0.00 | 0.54 | -0.00 | 0.13 | 0.18 | -0.14 | -0.19 | -0.17 | -0.09 | 0.12 | 0.35 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.02 | -1.25% | 0.96% | 7.6% |
| 2 | -0.70 | -0.10 | -1.11% | 0.70% | 5.6% |
| 5 | -0.64 | -0.11 | -1.03% | 0.60% | 4.7% |
| 10 | -0.53 | -0.06 | -0.86% | 0.52% | 4.2% |
| 20 | -0.39 | 0.03 | -0.65% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.13 | 0.11 | 0.11 | 0.10 | 0.12 | 0.12 | 0.10 | 0.10 | 0.10 | 0.11 | 0.13 | 0.12 | 0.13 | 0.13 | 0.13 | 0.14 | 0.16 | 0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.18 | -0.23 | -0.67 |
| 2013 | 0.30 | 1.39 | 0.87 |
| 2014 | 0.32 | -0.50 | -0.98 |
| 2015 | 0.50 | 0.12 | -0.29 |
| 2016 | -0.12 | -2.30 | -2.74 |
| 2017 | 0.32 | 0.80 | 0.37 |
| 2018 | -0.05 | 0.18 | -0.27 |
| 2019 | -0.34 | -1.06 | -1.46 |
| 2020 | -0.23 | -0.49 | -0.85 |
| 2021 | 0.55 | 2.55 | 2.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.23 | 0.13 |

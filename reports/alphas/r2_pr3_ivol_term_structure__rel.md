# r2_pr3_ivol_term_structure__rel

As the main one on industry-relative log returns (the old ivol's basis).

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.73 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.64 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year | 0.46% / -0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 0.73 | 1.19 |
| P&L t-stat, gross, unsmoothed | -0.64 | -0.47 |
| Sharpe, gross, unsmoothed | -0.21 | -0.15 |
| Sharpe, gross, best half-life | -0.02 | -0.00 |
| Sharpe, net of 5 bps/side | -0.51 | -0.49 |
| best half-life | 20 | 20 |
| style R² | 0.44 | 0.26 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | 0.39 | -0.11 | 0.04 | 0.32 | 0.35 | -0.03 | 0.22 | -0.28 | -0.23 | -0.30 | -0.38 | -0.21 | 0.27 | 0.44 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.97 | -0.21 | -2.87% | 2.31% | 18.3% |
| 2 | -1.27 | -0.20 | -1.91% | 1.36% | 10.8% |
| 5 | -0.92 | -0.08 | -1.45% | 1.07% | 8.5% |
| 10 | -0.67 | -0.02 | -1.14% | 0.86% | 6.9% |
| 20 | -0.51 | -0.02 | -0.96% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.02 | -0.00 | 0.03 | 0.06 | 0.04 | 0.04 | 0.04 | 0.02 | 0.01 | -0.01 | -0.02 | -0.01 | -0.00 | -0.02 | -0.03 | -0.04 | -0.05 | -0.05 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | -0.99 | -1.76 |
| 2013 | 0.18 | -0.03 | -0.83 |
| 2014 | 0.05 | 0.65 | -0.08 |
| 2015 | -0.06 | 0.20 | -0.26 |
| 2016 | 0.18 | -1.39 | -1.88 |
| 2017 | 0.30 | 0.03 | -0.69 |
| 2018 | -0.07 | 0.74 | 0.11 |
| 2019 | -0.01 | -0.05 | -0.74 |
| 2020 | 0.33 | 0.83 | 0.55 |
| 2021 | -0.43 | -0.70 | -1.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.18 | 0.05 |

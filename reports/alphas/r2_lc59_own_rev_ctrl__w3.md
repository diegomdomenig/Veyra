# r2_lc59_own_rev_ctrl__w3

Control: minus own 3-session standardised residual move (no peers), same timing.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, best half-life | 0.59 |
| **Sharpe, net of 5 bps/side** | **-0.01** |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 16.9% |
| cost-model cost a year | 5.30% |
| long leg / short leg excess return a year | 1.45% / 0.89% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| rank IC x 100 | 0.15 | 0.16 |
| IC t-stat | 0.96 | 0.83 |
| P&L t-stat, gross, unsmoothed | 2.45 | 2.02 |
| Sharpe, gross, unsmoothed | 0.99 | 0.71 |
| Sharpe, gross, best half-life | 0.59 | 0.47 |
| Sharpe, net of 5 bps/side | -0.01 | 0.05 |
| best half-life | 20 | 20 |
| style R² | 0.62 | 0.68 |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | -0.01 | -0.11 | 0.06 | 0.20 | -0.47 | -0.52 | -0.17 | -0.29 | 0.20 | 0.32 | 0.23 | 0.11 | -0.12 | 0.62 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.08 | 0.99 | -6.84% | 9.83% | 78.0% |
| 2 | -0.74 | 0.93 | -2.62% | 5.68% | 45.1% |
| 5 | -0.28 | 0.87 | -1.02% | 3.95% | 31.4% |
| 10 | -0.04 | 0.80 | -0.16% | 2.91% | 23.1% |
| 20 | -0.01 | 0.59 | -0.05% | 2.13% | 16.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.05 | -0.07 | -0.14 | -0.03 | 0.04 | -0.14 | -0.17 | -0.13 | 0.05 | 0.20 | 0.05 | -0.10 | -0.11 | -0.05 | 0.04 | 0.02 | 0.07 | -0.13 | -0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.79 | 2.14 | 1.22 |
| 2013 | 0.36 | 0.35 | -0.80 |
| 2014 | -0.09 | -0.50 | -1.28 |
| 2015 | 0.38 | -0.81 | -1.45 |
| 2016 | -0.37 | 1.39 | 0.50 |
| 2017 | 0.14 | 0.71 | -0.24 |
| 2018 | 0.26 | -0.49 | -1.32 |
| 2019 | -0.53 | 1.43 | 0.62 |
| 2020 | 0.88 | 0.80 | 0.52 |
| 2021 | -0.31 | 1.40 | 0.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.15 | 0.21 |

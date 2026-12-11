# mom_on_12m.vol

12-1 month sum of overnight returns.

Family C, catalogue idea C16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.43 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, best half-life | -0.07 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.35% / -0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.21 | -0.06 | 0.05 | 0.12 | 0.74 | -0.03 | 0.36 | -0.03 | -0.20 | -0.22 | -0.26 | -0.24 | 0.21 | 0.63 | -1.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | 0.00 | -1.02% | 0.77% | 6.1% |
| 2 | -0.40 | -0.04 | -0.80% | 0.47% | 3.7% |
| 5 | -0.39 | -0.07 | -0.78% | 0.39% | 3.1% |
| 10 | -0.41 | -0.10 | -0.80% | 0.35% | 2.8% |
| 20 | -0.41 | -0.12 | -0.80% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.36 | 0.35 | 0.34 | 0.34 | 0.33 | 0.33 | 0.31 | 0.31 | 0.31 | 0.30 | 0.31 | 0.30 | 0.28 | 0.28 | 0.26 | 0.25 | 0.23 | 0.23 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.10 | -0.69 | -1.13 |
| 2013 | 0.17 | -0.39 | -0.86 |
| 2014 | 0.72 | 1.10 | 0.66 |
| 2015 | 1.60 | 1.37 | 1.15 |
| 2016 | -0.13 | -1.79 | -2.07 |
| 2017 | 0.82 | 0.66 | 0.32 |
| 2018 | 0.16 | -0.30 | -0.65 |
| 2019 | -0.26 | -0.70 | -1.01 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.47 | 0.50 |

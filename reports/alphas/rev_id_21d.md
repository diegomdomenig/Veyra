# rev_id_21d

Minus the 21-session intraday return.

Family A, catalogue idea A1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, best half-life | 0.81 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 13.6% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year | 1.01% / 1.00% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.29 | 0.08 | -0.13 | -0.04 | 0.18 | -0.18 | -0.45 | -0.05 | -0.16 | 0.05 | 0.16 | 0.07 | 0.14 | -0.03 | 0.32 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.97 | -1.51% | 3.65% | 29.0% |
| 2 | 0.02 | 0.81 | 0.05% | 1.71% | 13.6% |
| 5 | -0.04 | 0.56 | -0.09% | 1.25% | 9.9% |
| 10 | -0.21 | 0.27 | -0.54% | 0.99% | 7.9% |
| 20 | -0.39 | -0.02 | -1.10% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.28 | 0.22 | 0.20 | 0.19 | 0.19 | 0.17 | 0.10 | 0.04 | -0.01 | 0.00 | -0.02 | -0.10 | -0.14 | -0.11 | -0.17 | -0.16 | -0.22 | -0.26 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | 2.01 | 1.11 |
| 2013 | 0.66 | 1.93 | 0.86 |
| 2014 | 0.23 | -1.15 | -1.88 |
| 2015 | -0.14 | -0.11 | -0.83 |
| 2016 | 1.10 | 0.90 | 0.23 |
| 2017 | 0.69 | 1.21 | 0.14 |
| 2018 | -0.14 | -0.13 | -0.94 |
| 2019 | 1.21 | 2.46 | 1.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.22 | 0.73 |

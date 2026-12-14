# ix_rev_on_1

Minus the overnight return, previous close -> opening auction print.

Family J, catalogue idea J1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.46 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, best half-life | -0.11 |
| **Sharpe, net of 5 bps/side** | **-1.45** |
| Sharpe, net, traded one session later | -1.53 |
| Sharpe, net of the cost model ($100M) | -2.11 |
| annual return, net of 5 bps | -3.45% |
| daily turnover | 23.4% |
| cost-model cost a year | 4.52% |
| long leg / short leg excess return a year | -0.02% / -0.21% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.16 | -0.09 | -0.00 | -0.07 | -0.06 | -0.57 | -0.19 | -0.29 | -0.01 | 0.20 | 0.24 | 0.20 | 0.26 | -0.16 | 0.42 | -1.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.50 | 0.48 | -16.29% | 16.95% | 134.5% |
| 2 | -4.76 | 0.09 | -9.47% | 9.41% | 74.6% |
| 5 | -3.02 | 0.08 | -6.22% | 6.13% | 48.6% |
| 10 | -2.07 | 0.01 | -4.51% | 4.28% | 34.0% |
| 20 | -1.45 | -0.11 | -3.45% | 2.94% | 23.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | -0.07 | -0.10 | 0.03 | -0.10 | -0.03 | -0.09 | -0.01 | -0.04 | -0.10 | -0.08 | -0.09 | 0.12 | -0.02 | -0.39 | -0.18 | -0.19 | -0.02 | -0.13 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.62 | 1.37 | -0.50 |
| 2013 | 0.38 | -1.74 | -3.30 |
| 2014 | 1.07 | 0.27 | -1.27 |
| 2015 | 1.09 | -1.88 | -2.78 |
| 2016 | 0.79 | 1.97 | 0.56 |
| 2017 | 0.51 | -0.23 | -1.56 |
| 2018 | 0.23 | 1.24 | -0.24 |
| 2019 | 0.21 | -0.76 | -2.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.70 | 0.51 |

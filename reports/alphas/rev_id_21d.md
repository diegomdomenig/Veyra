# rev_id_21d

Minus the 21-session intraday return.

Family A, catalogue idea A1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.64 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, best half-life | 0.79 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 13.6% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year | 1.01% / 0.97% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.32 | 0.14 | -0.04 | -0.02 | -0.21 | -0.46 | -0.09 | -0.15 | 0.07 | 0.30 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.95 | -1.54% | 3.66% | 29.0% |
| 2 | 0.01 | 0.79 | 0.02% | 1.71% | 13.6% |
| 5 | -0.05 | 0.54 | -0.13% | 1.25% | 9.9% |
| 10 | -0.23 | 0.25 | -0.60% | 1.00% | 7.9% |
| 20 | -0.41 | -0.04 | -1.16% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.27 | 0.21 | 0.20 | 0.18 | 0.18 | 0.16 | 0.09 | 0.03 | -0.02 | -0.00 | -0.02 | -0.11 | -0.15 | -0.11 | -0.18 | -0.17 | -0.23 | -0.27 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | 2.11 | 1.21 |
| 2013 | 0.67 | 1.94 | 0.87 |
| 2014 | 0.21 | -1.17 | -1.89 |
| 2015 | -0.16 | -0.15 | -0.85 |
| 2016 | 1.13 | 0.94 | 0.27 |
| 2017 | 0.67 | 1.11 | 0.04 |
| 2018 | -0.17 | -0.23 | -1.03 |
| 2019 | 1.17 | 2.41 | 1.72 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.48 | 0.22 | 0.73 |

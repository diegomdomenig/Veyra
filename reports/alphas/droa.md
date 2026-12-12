# droa

Fundamental momentum: change of TTM return on assets from a year earlier.

Family D, catalogue idea D18; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.87 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, best half-life | -0.15 |
| **Sharpe, net of 5 bps/side** | **-0.53** |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.50% |
| long leg / short leg excess return a year | -0.01% / -0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.08 | 0.05 | -0.03 | 0.02 | 0.05 | 0.45 | -0.01 | 0.24 | 0.05 | -0.18 | -0.22 | 0.05 | -0.15 | 0.29 | 0.34 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.12 | -0.87% | 0.43% | 3.4% |
| 2 | -0.53 | -0.15 | -0.83% | 0.35% | 2.8% |
| 5 | -0.55 | -0.18 | -0.86% | 0.32% | 2.6% |
| 10 | -0.55 | -0.20 | -0.87% | 0.31% | 2.4% |
| 20 | -0.53 | -0.19 | -0.85% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.36 | 0.35 | 0.34 | 0.32 | 0.30 | 0.30 | 0.29 | 0.26 | 0.26 | 0.25 | 0.25 | 0.24 | 0.23 | 0.21 | 0.21 | 0.21 | 0.21 | 0.20 | 0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.82 | 0.43 | -0.02 |
| 2013 | 0.03 | -0.51 | -0.94 |
| 2014 | 0.26 | -0.50 | -0.98 |
| 2015 | 0.62 | 1.27 | 0.92 |
| 2016 | 0.37 | -1.09 | -1.43 |
| 2017 | 0.36 | -0.40 | -0.73 |
| 2018 | 0.18 | -0.40 | -0.76 |
| 2019 | 0.31 | -0.07 | -0.45 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.46 | 0.22 |

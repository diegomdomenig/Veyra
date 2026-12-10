# seasonality.barra

Mean return of the coming 21 sessions in years 2-10 ago (same calendar window).

Family C, catalogue idea C9; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.66 |
| IC t-stat (Newey-West, 10 lags) | 4.71 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, best half-life | 0.90 |
| **Sharpe, net of 5 bps/side** | **-0.22** |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 10.9% |
| cost-model cost a year | 1.83% |
| long leg / short leg excess return a year | 0.59% / 0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.02 | 0.01 | -0.01 | 0.01 | 0.04 | 0.04 | 0.01 | -0.09 | 0.01 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.69 | 1.27 | -2.39% | 3.94% | 31.3% |
| 2 | -0.39 | 1.08 | -0.56% | 1.84% | 14.6% |
| 5 | -0.22 | 0.90 | -0.32% | 1.37% | 10.9% |
| 10 | -0.31 | 0.63 | -0.46% | 1.14% | 9.0% |
| 20 | -0.53 | 0.29 | -0.79% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.32 | 0.27 | 0.19 | 0.13 | 0.10 | 0.11 | 0.08 | 0.10 | 0.09 | 0.04 | 0.02 | -0.04 | -0.09 | -0.06 | -0.11 | -0.17 | -0.27 | -0.28 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.07 | 1.22 | 0.05 |
| 2013 | 0.67 | 0.67 | -0.76 |
| 2014 | 0.66 | 2.16 | 0.95 |
| 2015 | 0.53 | 1.22 | 0.10 |
| 2016 | 0.50 | 1.42 | 0.44 |
| 2017 | 0.80 | 0.49 | -0.73 |
| 2018 | -0.05 | -0.93 | -1.92 |
| 2019 | 0.21 | 1.20 | 0.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.49 | 0.23 |

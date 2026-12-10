# strev_turnover.barra

1-month return, reversed for low and continued for high abnormal turnover.

Family A, catalogue idea A3,C14; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.84 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.91** |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -1.38% |
| daily turnover | 8.0% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year | -0.31% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.03 | 0.12 | -0.02 | -0.00 | -0.01 | 0.03 | -0.07 | -0.05 | -0.02 | 0.03 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.43 | 0.79 | -3.14% | 3.91% | 31.0% |
| 2 | -1.05 | 0.69 | -1.38% | 2.04% | 16.2% |
| 5 | -0.92 | 0.39 | -1.24% | 1.53% | 12.1% |
| 10 | -0.94 | 0.10 | -1.34% | 1.23% | 9.8% |
| 20 | -0.91 | -0.08 | -1.38% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.12 | 0.09 | 0.13 | 0.10 | 0.08 | 0.07 | 0.12 | 0.08 | 0.03 | 0.02 | 0.01 | -0.04 | -0.04 | -0.10 | -0.12 | -0.14 | -0.11 | -0.14 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.46 | -0.75 | -1.65 |
| 2013 | 0.08 | -1.55 | -2.44 |
| 2014 | 0.02 | 0.10 | -0.70 |
| 2015 | 0.08 | -0.11 | -0.89 |
| 2016 | 0.20 | 1.12 | 0.31 |
| 2017 | 0.32 | 0.71 | -0.13 |
| 2018 | 0.08 | 0.58 | -0.31 |
| 2019 | 0.23 | -0.85 | -1.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.12 | -0.23 |

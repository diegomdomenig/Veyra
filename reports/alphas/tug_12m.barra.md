# tug_12m.barra

12-1 month overnight minus intraday return (overnight/intraday tug of war).

Family C, catalogue idea C16,G12; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.95 |
| IC t-stat (Newey-West, 10 lags) | -2.47 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.06 |
| Sharpe, gross, best half-life | -0.94 |
| **Sharpe, net of 5 bps/side** | **-1.44** |
| Sharpe, net, traded one session later | -1.51 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -2.21% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year | -0.36% / -1.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | 0.22 | -0.02 | 0.02 | -0.09 | -0.06 | -0.07 | -0.14 | 0.06 | 0.08 | -1.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | -1.06 | -2.99% | 1.08% | 8.6% |
| 2 | -1.62 | -1.04 | -2.52% | 0.64% | 5.1% |
| 5 | -1.55 | -1.02 | -2.40% | 0.57% | 4.5% |
| 10 | -1.51 | -0.99 | -2.33% | 0.54% | 4.3% |
| 20 | -1.44 | -0.94 | -2.21% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.26 | -0.25 | -0.26 | -0.27 | -0.27 | -0.27 | -0.28 | -0.29 | -0.26 | -0.26 | -0.27 | -0.28 | -0.29 | -0.29 | -0.31 | -0.31 | -0.31 | -0.30 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.49 | -1.22 | -1.73 |
| 2013 | -0.25 | -2.04 | -2.59 |
| 2014 | 0.22 | 0.70 | 0.16 |
| 2015 | -0.09 | -1.24 | -1.79 |
| 2016 | -0.05 | -1.46 | -1.92 |
| 2017 | 0.06 | -1.32 | -1.87 |
| 2018 | -0.80 | -0.26 | -0.74 |
| 2019 | -0.72 | -0.66 | -1.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.30 | -0.06 |

# rx_sim_tnic_leadlag

Hoberg-Phillips TNIC-3 peers (top 10): vol-scaled peer residual return of the day (propagation).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.34 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **-1.25** |
| Sharpe, net, traded one session later | -1.51 |
| Sharpe, net of the cost model ($100M) | -2.04 |
| annual return, net of 5 bps | -2.54% |
| daily turnover | 26.2% |
| cost-model cost a year | 4.90% |
| long leg / short leg excess return a year | 0.88% / 0.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 82% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.25 | -0.01 | 0.05 | 0.06 | -0.04 | 0.27 | 0.34 | 0.10 | 0.06 | -0.11 | -0.14 | -0.13 | -0.11 | 0.10 | 0.23 | -1.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.30 | 1.34 | -14.91% | 17.39% | 138.0% |
| 2 | -3.77 | 1.06 | -7.54% | 9.41% | 74.7% |
| 5 | -2.60 | 0.70 | -5.22% | 6.37% | 50.6% |
| 10 | -1.93 | 0.51 | -3.85% | 4.62% | 36.6% |
| 20 | -1.25 | 0.50 | -2.54% | 3.30% | 26.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.08 | -0.09 | -0.18 | 0.15 | -0.14 | 0.05 | -0.09 | -0.01 | 0.17 | -0.09 | -0.10 | 0.10 | -0.38 | 0.20 | 0.18 | -0.05 | 0.12 | 0.01 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.75 | 1.54 | -0.63 |
| 2013 | 1.20 | 0.98 | -1.51 |
| 2014 | 0.27 | 1.27 | -0.29 |
| 2015 | -0.37 | 0.38 | -1.11 |
| 2016 | -0.03 | 0.26 | -1.31 |
| 2017 | 0.32 | 0.13 | -1.59 |
| 2018 | 0.19 | 0.86 | -0.80 |
| 2019 | 0.23 | -1.22 | -3.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.13 | 0.17 |

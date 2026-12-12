# rx_sim_txt_prop2

10-K business-text peers (top 10): peer 2-day residual return (propagation).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 2.65 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **-0.75** |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -1.23 |
| annual return, net of 5 bps | -1.76% |
| daily turnover | 19.8% |
| cost-model cost a year | 3.63% |
| long leg / short leg excess return a year | 0.87% / 0.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.23 | -0.02 | 0.06 | 0.04 | -0.07 | 0.29 | 0.32 | 0.11 | 0.06 | -0.11 | -0.14 | -0.12 | -0.08 | 0.09 | 0.22 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.98 | 1.45 | -9.32% | 12.47% | 98.9% |
| 2 | -2.36 | 0.83 | -5.39% | 7.02% | 55.7% |
| 5 | -1.70 | 0.49 | -3.90% | 4.78% | 37.9% |
| 10 | -1.27 | 0.34 | -2.93% | 3.47% | 27.6% |
| 20 | -0.75 | 0.41 | -1.76% | 2.49% | 19.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | -0.01 | -0.04 | -0.05 | -0.00 | -0.17 | -0.17 | -0.11 | 0.24 | 0.12 | -0.02 | -0.07 | -0.08 | 0.02 | 0.22 | 0.06 | 0.10 | 0.06 | -0.12 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.33 | 0.32 | -1.20 |
| 2013 | 0.72 | 0.83 | -0.76 |
| 2014 | 0.26 | 0.97 | -0.10 |
| 2015 | -0.43 | 0.65 | -0.31 |
| 2016 | 0.46 | 1.14 | 0.05 |
| 2017 | 1.06 | -0.37 | -1.57 |
| 2018 | 0.44 | 1.18 | 0.05 |
| 2019 | 0.27 | -1.44 | -2.56 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.30 | 0.17 |

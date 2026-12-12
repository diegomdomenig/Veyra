# rx_sim_txt_leadlag_xown

10-K business-text peers (top 5): vol-scaled peer residual return of the day, residualised on the own vol-scaled return (pure lead-lag).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0072 |
| IC information ratio, annualised | 2.66 |
| IC t-stat (Newey-West, 10 lags) | 6.72 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.28 |
| Sharpe, gross, best half-life | 1.39 |
| **Sharpe, net of 5 bps/side** | **-0.99** |
| Sharpe, net, traded one session later | -1.55 |
| Sharpe, net of the cost model ($100M) | -2.05 |
| annual return, net of 5 bps | -1.57% |
| daily turnover | 27.9% |
| cost-model cost a year | 5.19% |
| long leg / short leg excess return a year | 1.51% / 0.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.06 | -0.02 | -0.02 | 0.03 | -0.00 | 0.04 | 0.05 | 0.04 | 0.00 | -0.02 | 0.04 | -0.03 | 0.08 | 0.06 | 0.03 | -1.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.09 | 2.28 | -14.04% | 17.32% | 137.4% |
| 2 | -4.24 | 2.14 | -6.74% | 9.90% | 78.6% |
| 5 | -2.54 | 1.85 | -4.03% | 6.71% | 53.3% |
| 10 | -1.66 | 1.60 | -2.61% | 4.88% | 38.7% |
| 20 | -0.99 | 1.39 | -1.57% | 3.52% | 27.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.72 | 0.08 | -0.01 | -0.01 | 0.03 | -0.15 | 0.04 | 0.04 | 0.12 | 0.08 | -0.15 | 0.03 | 0.02 | -0.10 | 0.05 | 0.11 | 0.04 | 0.16 | 0.13 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.91 | 3.23 | 0.74 |
| 2013 | 1.68 | 4.16 | 1.08 |
| 2014 | 1.02 | 1.38 | -1.15 |
| 2015 | 0.56 | -0.02 | -2.29 |
| 2016 | 0.14 | 3.09 | 0.78 |
| 2017 | 0.37 | 0.08 | -2.21 |
| 2018 | 0.58 | 1.03 | -1.20 |
| 2019 | 0.48 | -0.94 | -3.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.84 | 0.56 | 0.74 |

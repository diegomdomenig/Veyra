# rx_sim_tnic_rev1_vs

Hoberg-Phillips TNIC-3 peers (top 10): minus vol-scaled own-minus-peer residual return of the day (peer-spread reversal).

Family B, catalogue idea B5; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0091 |
| IC information ratio, annualised | 3.25 |
| IC t-stat (Newey-West, 10 lags) | 6.84 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.97 |
| Sharpe, gross, best half-life | 1.26 |
| **Sharpe, net of 5 bps/side** | **-0.55** |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.30 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 28.2% |
| cost-model cost a year | 5.11% |
| long leg / short leg excess return a year | 1.80% / 0.87% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 82% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.27 | -0.00 | -0.10 | -0.03 | 0.09 | -0.45 | -0.44 | -0.17 | -0.12 | 0.16 | 0.30 | 0.12 | 0.28 | -0.11 | 0.48 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.99 | 1.97 | -14.03% | 16.87% | 133.9% |
| 2 | -3.58 | 2.07 | -6.32% | 9.74% | 77.3% |
| 5 | -1.73 | 2.06 | -3.17% | 6.70% | 53.2% |
| 10 | -0.89 | 1.78 | -1.71% | 4.90% | 38.9% |
| 20 | -0.55 | 1.26 | -1.16% | 3.56% | 28.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.91 | 0.02 | 0.04 | 0.06 | -0.07 | -0.04 | 0.10 | 0.06 | 0.08 | 0.11 | 0.01 | 0.10 | 0.11 | -0.16 | -0.09 | 0.03 | 0.11 | 0.20 | -0.09 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.97 | 3.86 | 1.73 |
| 2013 | 1.37 | 2.81 | 0.46 |
| 2014 | 1.30 | 0.46 | -1.47 |
| 2015 | 0.83 | -0.75 | -2.22 |
| 2016 | 0.45 | 2.97 | 1.24 |
| 2017 | 0.70 | 1.12 | -1.05 |
| 2018 | 0.73 | 0.04 | -1.61 |
| 2019 | 0.95 | 0.69 | -0.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.80 | 1.23 |

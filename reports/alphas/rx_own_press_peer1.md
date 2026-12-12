# rx_own_press_peer1

13F holder-portfolio graph (active filers): propagate the holders' other stocks' 1-session return.

Family B, catalogue idea B12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, best half-life | 1.09 |
| **Sharpe, net of 5 bps/side** | **-0.36** |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 26.4% |
| cost-model cost a year | 5.36% |
| long leg / short leg excess return a year | 1.12% / 1.56% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.22 | -0.06 | -0.00 | 0.10 | 0.03 | 0.28 | 0.32 | 0.15 | 0.01 | -0.14 | -0.20 | -0.14 | -0.18 | 0.09 | 0.23 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.59 | 0.87 | -15.09% | 16.83% | 133.6% |
| 2 | -3.44 | 0.82 | -8.18% | 9.88% | 78.4% |
| 5 | -1.91 | 0.91 | -4.63% | 6.59% | 52.3% |
| 10 | -1.00 | 1.02 | -2.45% | 4.71% | 37.3% |
| 20 | -0.36 | 1.09 | -0.89% | 3.33% | 26.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.16 | 0.01 | -0.06 | 0.16 | 0.17 | 0.00 | 0.03 | -0.01 | 0.09 | 0.04 | -0.14 | 0.02 | 0.17 | 0.29 | 0.22 | -0.02 | 0.09 | 0.12 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.00 | 0.70 | -1.10 |
| 2013 | 0.34 | 1.42 | -0.08 |
| 2014 | 1.15 | 2.44 | 0.95 |
| 2015 | 0.28 | 0.92 | -0.24 |
| 2016 | -0.31 | -0.61 | -2.18 |
| 2017 | -0.09 | 0.57 | -0.89 |
| 2018 | 0.10 | 1.58 | 0.16 |
| 2019 | 1.21 | 1.76 | 0.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.32 | 0.37 |

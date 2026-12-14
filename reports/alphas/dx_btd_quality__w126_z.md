# dx_btd_quality__w126_z

Book-tax difference: minus (TTM pretax income - TTM current tax / statutory rate (35%, 21% from 2018)) / assets, averaged over w sessions; fiscal years ending 2017-12 to 2018-12 dropped [w=126, z].

Family D, catalogue idea FN16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.12 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, best half-life | 0.50 |
| **Sharpe, net of 5 bps/side** | **0.27** |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.96% / 0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 56% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | 0.30 | -0.16 | 0.08 | 0.16 | 0.30 | -0.04 | 0.13 | -0.12 | -0.17 | -0.10 | -0.48 | -0.10 | 0.18 | 0.36 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.34 | 0.30% | 0.47% | 3.7% |
| 2 | 0.27 | 0.50 | 0.64% | 0.30% | 2.4% |
| 5 | 0.26 | 0.49 | 0.62% | 0.29% | 2.3% |
| 10 | 0.24 | 0.47 | 0.58% | 0.29% | 2.3% |
| 20 | 0.21 | 0.43 | 0.49% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.04 | -0.04 | -0.04 | -0.04 | -0.05 | -0.06 | -0.06 | -0.07 | -0.09 | -0.10 | -0.12 | -0.12 | -0.15 | -0.17 | -0.12 | -0.11 | -0.13 | -0.15 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.56 | 2.22 | 1.92 |
| 2013 | -0.14 | 1.39 | 1.14 |
| 2014 | 0.36 | 0.46 | 0.23 |
| 2015 | 0.51 | -0.05 | -0.25 |
| 2016 | -0.93 | -1.80 | -2.01 |
| 2017 | -0.44 | 0.70 | 0.47 |
| 2018 | 0.38 | 2.17 | 1.96 |
| 2019 | -0.47 | -0.50 | -0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.01 | -0.09 |

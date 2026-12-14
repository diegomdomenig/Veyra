# dx_btd_quality__w504_z

Book-tax difference: minus (TTM pretax income - TTM current tax / statutory rate (35%, 21% from 2018)) / assets, averaged over w sessions; fiscal years ending 2017-12 to 2018-12 dropped [w=504, z].

Family D, catalogue idea FN16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.74 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.02** |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.24% / 0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 63% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.29 | -0.15 | 0.09 | 0.18 | 0.36 | -0.03 | 0.20 | -0.12 | -0.22 | -0.14 | -0.43 | -0.11 | 0.19 | 0.36 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.11 | -0.29% | 0.35% | 2.8% |
| 2 | -0.02 | 0.19 | -0.06% | 0.29% | 2.3% |
| 5 | -0.02 | 0.18 | -0.06% | 0.28% | 2.2% |
| 10 | -0.02 | 0.18 | -0.06% | 0.28% | 2.2% |
| 20 | -0.03 | 0.18 | -0.07% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.10 | -0.10 | -0.11 | -0.12 | -0.12 | -0.12 | -0.13 | -0.13 | -0.14 | -0.14 | -0.14 | -0.13 | -0.13 | -0.14 | -0.14 | -0.15 | -0.14 | -0.14 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.45 | 1.59 | 1.33 |
| 2013 | -0.12 | 1.34 | 1.09 |
| 2014 | 0.27 | 1.16 | 0.95 |
| 2015 | 0.56 | 0.16 | -0.01 |
| 2016 | -0.78 | -2.51 | -2.70 |
| 2017 | -0.84 | -0.69 | -0.91 |
| 2018 | 0.24 | 1.59 | 1.40 |
| 2019 | -0.48 | -0.63 | -0.85 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.07 | -0.15 |

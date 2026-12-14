# dx_btd_quality__w252_z

Book-tax difference: minus (TTM pretax income - TTM current tax / statutory rate (35%, 21% from 2018)) / assets, averaged over w sessions; fiscal years ending 2017-12 to 2018-12 dropped [w=252, z].

Family D, catalogue idea FN16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.39 |
| **Sharpe, net of 5 bps/side** | **0.18** |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.60% / 0.38% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 58% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | 0.30 | -0.15 | 0.07 | 0.16 | 0.34 | -0.05 | 0.15 | -0.11 | -0.19 | -0.12 | -0.45 | -0.11 | 0.18 | 0.34 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.19 | -0.09% | 0.41% | 3.3% |
| 2 | 0.17 | 0.39 | 0.42% | 0.30% | 2.4% |
| 5 | 0.18 | 0.39 | 0.43% | 0.29% | 2.3% |
| 10 | 0.18 | 0.39 | 0.43% | 0.28% | 2.2% |
| 20 | 0.17 | 0.38 | 0.40% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.01 | -0.02 | -0.02 | -0.03 | -0.02 | -0.00 | -0.01 | -0.01 | -0.01 | -0.02 | -0.04 | -0.04 | -0.05 | -0.07 | -0.06 | -0.10 | -0.11 | -0.09 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.51 | 1.85 | 1.57 |
| 2013 | -0.13 | 1.50 | 1.25 |
| 2014 | 0.32 | 0.58 | 0.37 |
| 2015 | 0.59 | 0.28 | 0.09 |
| 2016 | -0.88 | -2.41 | -2.61 |
| 2017 | -0.59 | 0.28 | 0.07 |
| 2018 | 0.58 | 2.20 | 2.00 |
| 2019 | -0.55 | -0.67 | -0.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.12 | -0.13 |

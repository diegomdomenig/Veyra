# dx_btd_quality

Book-tax difference: minus (TTM pretax income - TTM current tax / statutory rate (35%, 21% from 2018)) / assets, averaged over w sessions; fiscal years ending 2017-12 to 2018-12 dropped [w=252, rank].

Family D, catalogue idea FN16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.36 |
| **Sharpe, net of 5 bps/side** | **0.08** |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | 0.70% / -0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 58% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | 0.29 | -0.15 | 0.08 | 0.17 | 0.31 | -0.03 | 0.15 | -0.14 | -0.20 | -0.11 | -0.41 | -0.12 | 0.18 | 0.31 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.25 | -0.06% | 0.37% | 2.9% |
| 2 | 0.08 | 0.36 | 0.14% | 0.26% | 2.1% |
| 5 | 0.07 | 0.36 | 0.13% | 0.25% | 2.0% |
| 10 | 0.07 | 0.35 | 0.12% | 0.25% | 2.0% |
| 20 | 0.05 | 0.33 | 0.08% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.02 | -0.02 | -0.04 | -0.03 | -0.02 | -0.00 | 0.00 | -0.00 | -0.01 | -0.03 | -0.03 | -0.04 | -0.06 | -0.05 | -0.08 | -0.07 | -0.06 | -0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.69 | 1.61 | 1.27 |
| 2013 | -0.17 | 1.09 | 0.80 |
| 2014 | 0.26 | 1.36 | 1.09 |
| 2015 | 0.46 | 0.07 | -0.17 |
| 2016 | -0.89 | -2.74 | -3.01 |
| 2017 | -0.71 | -0.31 | -0.64 |
| 2018 | 0.57 | 2.34 | 2.05 |
| 2019 | -0.32 | -0.06 | -0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.07 | -0.13 |

# dx_btd_quality__w126_rank

Book-tax difference: minus (TTM pretax income - TTM current tax / statutory rate (35%, 21% from 2018)) / assets, averaged over w sessions; fiscal years ending 2017-12 to 2018-12 dropped [w=126, rank].

Family D, catalogue idea FN16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, best half-life | 0.54 |
| **Sharpe, net of 5 bps/side** | **0.24** |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.37% |
| long leg / short leg excess return a year | 0.90% / 0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 56% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.00 | 0.28 | -0.14 | 0.09 | 0.17 | 0.29 | -0.03 | 0.14 | -0.14 | -0.19 | -0.11 | -0.43 | -0.13 | 0.17 | 0.30 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.16 | -0.30% | 0.43% | 3.4% |
| 2 | 0.24 | 0.54 | 0.42% | 0.27% | 2.1% |
| 5 | 0.23 | 0.53 | 0.41% | 0.26% | 2.1% |
| 10 | 0.22 | 0.51 | 0.38% | 0.26% | 2.0% |
| 20 | 0.17 | 0.46 | 0.30% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.03 | -0.01 | -0.04 | -0.03 | -0.03 | -0.04 | -0.05 | -0.05 | -0.06 | -0.07 | -0.08 | -0.09 | -0.10 | -0.11 | -0.08 | -0.07 | -0.09 | -0.11 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.66 | 1.90 | 1.55 |
| 2013 | -0.16 | 1.04 | 0.74 |
| 2014 | 0.35 | 1.35 | 1.07 |
| 2015 | 0.44 | -0.10 | -0.35 |
| 2016 | -0.84 | -2.26 | -2.53 |
| 2017 | -0.42 | 0.51 | 0.17 |
| 2018 | 0.31 | 2.59 | 2.30 |
| 2019 | -0.55 | -0.08 | -0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.04 | -0.13 |

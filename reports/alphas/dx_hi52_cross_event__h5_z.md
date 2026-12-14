# dx_hi52_cross_event__h5_z

Held H sessions after a first cross of the 52-week high or low on 1.5x volume (both long; Huddart, Lang & Yetman 2009) [H=5, z].

Family D, catalogue idea P4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0084 / -1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, best half-life | 0.69 |
| **Sharpe, net of 5 bps/side** | **0.02** |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 7.0% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year | 0.99% / 0.19% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.21 | -0.08 | 0.06 | -0.02 | -0.07 | 0.07 | 0.08 | 0.08 | 0.28 | 0.02 | -0.07 | -0.04 | -0.04 | 0.02 | 0.13 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.33 | -0.02 | -6.78% | 6.42% | 50.9% |
| 2 | -0.79 | 0.25 | -2.85% | 3.51% | 27.8% |
| 5 | -0.42 | 0.49 | -1.11% | 2.15% | 17.1% |
| 10 | -0.18 | 0.61 | -0.37% | 1.37% | 10.9% |
| 20 | 0.02 | 0.69 | 0.04% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.28 | -0.09 | -0.04 | 0.19 | 0.27 | 0.04 | -0.04 | 0.06 | 0.11 | 0.05 | -0.02 | 0.01 | 0.02 | 0.04 | 0.27 | 0.19 | 0.30 | 0.21 | 0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | 0.14 | -0.46 |
| 2013 | -0.18 | 0.85 | 0.17 |
| 2014 | 0.28 | 1.96 | 1.24 |
| 2015 | -0.05 | 1.31 | 0.69 |
| 2016 | 0.00 | -1.24 | -1.94 |
| 2017 | -0.74 | -0.10 | -0.91 |
| 2018 | 0.13 | 0.04 | -0.64 |
| 2019 | -0.70 | 2.38 | 1.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.05 | -0.49 |

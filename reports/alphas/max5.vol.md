# max5.vol

Minus the mean of the 5 best days in 21, over 63-session vol.

Family G, catalogue idea G3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 2.92 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, best half-life | -0.01 |
| **Sharpe, net of 5 bps/side** | **-0.62** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -1.13% |
| daily turnover | 6.9% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year | 0.26% / -0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | 0.02 | -0.06 | -0.08 | -0.02 | 0.14 | -0.53 | -0.14 | -0.17 | -0.17 | 0.18 | 0.18 | 0.19 | 0.15 | -0.05 | 0.42 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.68 | 0.58 | -2.43% | 3.02% | 23.9% |
| 2 | -0.91 | 0.43 | -1.30% | 1.66% | 13.2% |
| 5 | -0.74 | 0.28 | -1.11% | 1.28% | 10.2% |
| 10 | -0.69 | 0.12 | -1.12% | 1.06% | 8.4% |
| 20 | -0.62 | -0.01 | -1.13% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.19 | 0.17 | 0.15 | 0.19 | 0.19 | 0.16 | 0.13 | 0.11 | 0.08 | 0.02 | -0.02 | -0.08 | -0.08 | -0.05 | -0.05 | -0.04 | -0.09 | -0.12 | -0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.58 | 1.51 | 0.83 |
| 2013 | 0.60 | -0.38 | -1.02 |
| 2014 | 0.56 | -0.89 | -1.56 |
| 2015 | -0.05 | -1.02 | -1.60 |
| 2016 | 0.99 | 1.56 | 0.93 |
| 2017 | 0.33 | -0.74 | -1.42 |
| 2018 | -0.24 | -0.44 | -0.96 |
| 2019 | 0.23 | 0.38 | -0.18 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.29 | 0.51 |

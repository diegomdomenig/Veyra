# dx_insider_gift_timing__h120_z

Minus the number of large stock gifts (officers/directors, >= $1M and >= 5% of the holding) filed in the last h sessions [h=120, z].

Family D, catalogue idea IN9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.01 |
| years with positive IC | 88% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.02 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, best half-life | -0.36 |
| **Sharpe, net of 5 bps/side** | **-0.69** |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.30% |
| long leg / short leg excess return a year | 0.66% / -1.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.02 | -0.09 | 0.07 | -0.05 | -0.17 | -0.37 | -0.00 | -0.28 | 0.02 | 0.21 | 0.19 | 0.16 | 0.23 | -0.14 | 0.23 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | -0.38 | -1.33% | 0.46% | 3.7% |
| 2 | -0.73 | -0.35 | -1.17% | 0.36% | 2.9% |
| 5 | -0.72 | -0.36 | -1.15% | 0.32% | 2.6% |
| 10 | -0.71 | -0.37 | -1.13% | 0.30% | 2.4% |
| 20 | -0.69 | -0.36 | -1.09% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.44 | 0.44 | 0.44 | 0.44 | 0.44 | 0.43 | 0.43 | 0.41 | 0.39 | 0.41 | 0.41 | 0.40 | 0.41 | 0.42 | 0.42 | 0.41 | 0.43 | 0.42 | 0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.28 | -0.71 | -1.08 |
| 2013 | 0.59 | 0.77 | 0.38 |
| 2014 | 0.51 | -1.23 | -1.60 |
| 2015 | 1.19 | -0.40 | -0.81 |
| 2016 | -0.01 | 1.35 | 1.04 |
| 2017 | 0.08 | -2.52 | -2.87 |
| 2018 | 0.17 | -0.46 | -0.74 |
| 2019 | 0.60 | -0.06 | -0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.60 | 0.18 |

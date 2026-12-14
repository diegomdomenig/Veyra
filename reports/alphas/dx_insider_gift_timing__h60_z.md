# dx_insider_gift_timing__h60_z

Minus the number of large stock gifts (officers/directors, >= $1M and >= 5% of the holding) filed in the last h sessions [h=60, z].

Family D, catalogue idea IN9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.93 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, best half-life | -0.32 |
| **Sharpe, net of 5 bps/side** | **-0.70** |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -1.23% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.64% / -1.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.09 | 0.02 | -0.04 | -0.13 | -0.33 | 0.01 | -0.22 | -0.01 | 0.18 | 0.15 | 0.15 | 0.20 | -0.13 | 0.18 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.24 | -1.41% | 0.73% | 5.8% |
| 2 | -0.73 | -0.29 | -1.32% | 0.53% | 4.2% |
| 5 | -0.70 | -0.30 | -1.25% | 0.46% | 3.7% |
| 10 | -0.70 | -0.32 | -1.23% | 0.41% | 3.3% |
| 20 | -0.71 | -0.35 | -1.21% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.50 | 0.53 | 0.51 | 0.51 | 0.49 | 0.50 | 0.51 | 0.52 | 0.52 | 0.54 | 0.56 | 0.59 | 0.61 | 0.62 | 0.62 | 0.63 | 0.66 | 0.62 | 0.60 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | -0.78 | -1.19 |
| 2013 | 0.82 | 0.92 | 0.55 |
| 2014 | 0.51 | -0.99 | -1.43 |
| 2015 | 1.22 | -0.77 | -1.21 |
| 2016 | 0.15 | 1.58 | 1.22 |
| 2017 | 0.00 | -2.76 | -3.18 |
| 2018 | 0.47 | 0.11 | -0.22 |
| 2019 | 0.56 | -0.60 | -0.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.60 | 0.26 |

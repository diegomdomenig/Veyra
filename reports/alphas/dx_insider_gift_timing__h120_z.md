# dx_insider_gift_timing__h120_z

Minus the number of large stock gifts (officers/directors, >= $1M and >= 5% of the holding) filed in the last h sessions [h=120, z].

Family D, catalogue idea IN9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, best half-life | -0.38 |
| **Sharpe, net of 5 bps/side** | **-0.72** |
| Sharpe, net, traded one session later | -0.71 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -1.11% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.30% |
| long leg / short leg excess return a year | 0.63% / -1.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | -0.10 | 0.07 | -0.05 | -0.16 | -0.37 | -0.00 | -0.28 | 0.02 | 0.21 | 0.20 | 0.16 | 0.23 | -0.13 | 0.23 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | -0.41 | -1.34% | 0.46% | 3.6% |
| 2 | -0.76 | -0.37 | -1.18% | 0.36% | 2.8% |
| 5 | -0.75 | -0.38 | -1.17% | 0.32% | 2.6% |
| 10 | -0.74 | -0.39 | -1.16% | 0.30% | 2.4% |
| 20 | -0.72 | -0.38 | -1.11% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.43 | 0.43 | 0.43 | 0.43 | 0.43 | 0.43 | 0.42 | 0.40 | 0.39 | 0.40 | 0.40 | 0.40 | 0.41 | 0.41 | 0.41 | 0.40 | 0.43 | 0.42 | 0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | -0.70 | -1.07 |
| 2013 | 0.58 | 0.79 | 0.40 |
| 2014 | 0.52 | -1.26 | -1.64 |
| 2015 | 1.20 | -0.34 | -0.75 |
| 2016 | -0.02 | 1.31 | 0.98 |
| 2017 | 0.05 | -2.55 | -2.92 |
| 2018 | 0.13 | -0.60 | -0.89 |
| 2019 | 0.61 | -0.09 | -0.37 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.57 | 0.60 | 0.18 |

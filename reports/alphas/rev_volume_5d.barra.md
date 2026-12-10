# rev_volume_5d.barra

Industry-relative 5-session reversal, stronger on high abnormal volume.

Family A, catalogue idea G8; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 4.41 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, best half-life | 0.37 |
| **Sharpe, net of 5 bps/side** | **-0.92** |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -1.51 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 15.8% |
| cost-model cost a year | 3.04% |
| long leg / short leg excess return a year | 0.60% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.10 | -0.15 | 0.04 | -0.01 | 0.01 | 0.10 | -0.00 | 0.05 | 0.01 | 0.03 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.56 | 0.73 | -9.16% | 10.11% | 80.2% |
| 2 | -2.62 | 0.73 | -4.26% | 5.20% | 41.3% |
| 5 | -1.80 | 0.55 | -2.93% | 3.57% | 28.3% |
| 10 | -1.32 | 0.42 | -2.19% | 2.64% | 21.0% |
| 20 | -0.92 | 0.37 | -1.59% | 1.99% | 15.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.22 | 0.23 | 0.26 | 0.24 | 0.17 | 0.08 | 0.16 | 0.05 | 0.02 | 0.08 | -0.01 | 0.01 | -0.01 | 0.04 | 0.02 | -0.05 | -0.02 | -0.18 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.71 | 0.71 | -0.65 |
| 2013 | 0.55 | 1.40 | -0.15 |
| 2014 | 0.50 | 0.63 | -0.72 |
| 2015 | 0.57 | 0.15 | -1.10 |
| 2016 | 0.05 | -1.51 | -2.79 |
| 2017 | 0.53 | -1.09 | -2.23 |
| 2018 | 0.10 | 0.52 | -0.74 |
| 2019 | 0.55 | 2.50 | 1.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.28 | 0.65 |

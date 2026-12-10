# rev_volume_5d

Industry-relative 5-session reversal, stronger on high abnormal volume.

Family A, catalogue idea G8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 2.83 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, best half-life | 0.63 |
| **Sharpe, net of 5 bps/side** | **0.00** |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 13.5% |
| cost-model cost a year | 2.37% |
| long leg / short leg excess return a year | 1.22% / 0.75% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.33 | 0.05 | -0.08 | -0.03 | -0.55 | -0.41 | -0.25 | -0.14 | 0.21 | 0.51 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.39 | 0.76 | -5.62% | 7.15% | 56.8% |
| 2 | -0.89 | 0.91 | -2.17% | 4.14% | 32.9% |
| 5 | -0.26 | 1.01 | -0.68% | 3.01% | 23.9% |
| 10 | -0.00 | 0.91 | -0.01% | 2.27% | 18.0% |
| 20 | 0.00 | 0.63 | 0.01% | 1.70% | 13.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.12 | 0.19 | 0.24 | 0.26 | 0.25 | 0.17 | 0.18 | 0.13 | 0.08 | 0.00 | -0.10 | -0.06 | -0.06 | -0.10 | 0.07 | 0.17 | 0.06 | -0.10 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.44 | 2.96 | 2.25 |
| 2013 | 0.78 | 1.51 | 0.64 |
| 2014 | 0.59 | -0.71 | -1.28 |
| 2015 | 0.68 | -0.95 | -1.43 |
| 2016 | 0.11 | 1.71 | 1.04 |
| 2017 | 0.87 | 0.20 | -0.49 |
| 2018 | 0.64 | -0.30 | -0.91 |
| 2019 | -0.12 | 1.64 | 1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.35 | 0.84 |

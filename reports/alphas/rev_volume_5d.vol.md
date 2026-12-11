# rev_volume_5d.vol

Industry-relative 5-session reversal, stronger on high abnormal volume.

Family A, catalogue idea G8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, best half-life | 0.73 |
| **Sharpe, net of 5 bps/side** | **-0.02** |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 13.3% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year | 1.18% / 0.71% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.30 | -0.01 | -0.13 | -0.03 | 0.13 | -0.53 | -0.37 | -0.19 | -0.14 | 0.17 | 0.26 | 0.19 | 0.22 | -0.10 | 0.51 | -0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.84 | 0.91 | -5.72% | 7.29% | 57.9% |
| 2 | -1.06 | 1.09 | -2.17% | 4.16% | 33.0% |
| 5 | -0.35 | 1.16 | -0.76% | 3.00% | 23.8% |
| 10 | -0.05 | 1.03 | -0.12% | 2.25% | 17.9% |
| 20 | -0.02 | 0.73 | -0.05% | 1.68% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.13 | 0.20 | 0.25 | 0.26 | 0.26 | 0.19 | 0.19 | 0.14 | 0.09 | 0.01 | -0.09 | -0.06 | -0.06 | -0.09 | 0.07 | 0.18 | 0.07 | -0.10 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 2.62 | 1.79 |
| 2013 | 0.76 | 2.05 | 0.98 |
| 2014 | 0.60 | -0.38 | -1.10 |
| 2015 | 0.70 | -1.17 | -1.77 |
| 2016 | 0.10 | 1.83 | 1.01 |
| 2017 | 0.87 | 0.18 | -0.64 |
| 2018 | 0.65 | -0.04 | -0.71 |
| 2019 | -0.10 | 1.75 | 1.06 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.34 | 0.84 |

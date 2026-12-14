# ix_ofi_last30_5

Minus the 5-session mean tick-rule imbalance of the last 30 minutes (15:30-16:00).

Family J, catalogue idea J10,J16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.34 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, best half-life | -0.29 |
| **Sharpe, net of 5 bps/side** | **-1.61** |
| Sharpe, net, traded one session later | -1.74 |
| Sharpe, net of the cost model ($100M) | -1.95 |
| annual return, net of 5 bps | -2.06% |
| daily turnover | 11.4% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year | -0.09% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.09 | -0.04 | 0.01 | 0.01 | 0.05 | -0.08 | -0.02 | -0.09 | 0.01 | -0.01 | 0.09 | -0.00 | 0.06 | -0.06 | 0.05 | -1.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.48 | 0.64 | -6.15% | 6.62% | 52.5% |
| 2 | -2.93 | 0.46 | -3.41% | 3.70% | 29.3% |
| 5 | -2.18 | 0.21 | -2.62% | 2.63% | 20.8% |
| 10 | -1.82 | -0.03 | -2.24% | 1.96% | 15.5% |
| 20 | -1.61 | -0.29 | -2.06% | 1.43% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.14 | 0.14 | 0.04 | 0.04 | 0.02 | -0.04 | -0.09 | -0.04 | 0.02 | -0.02 | -0.02 | -0.03 | 0.01 | 0.00 | 0.06 | 0.02 | -0.00 | -0.03 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | 0.41 | -1.04 |
| 2013 | 0.38 | -0.02 | -1.42 |
| 2014 | 0.02 | 0.64 | -0.71 |
| 2015 | 0.38 | -1.02 | -2.33 |
| 2016 | 0.12 | -1.84 | -3.03 |
| 2017 | 0.29 | 0.46 | -0.86 |
| 2018 | 0.05 | -0.70 | -2.05 |
| 2019 | -0.10 | -0.05 | -1.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.12 | 0.46 |

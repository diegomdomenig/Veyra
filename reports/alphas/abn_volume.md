# abn_volume

Abnormal dollar volume: 5-session over 252-session mean.

Family G, catalogue idea G6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.41 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 5.5% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year | 0.60% / 0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.13 | -0.02 | 0.09 | 0.01 | -0.04 | 0.73 | 0.02 | 0.27 | 0.50 | -0.16 | -0.22 | -0.12 | -0.17 | 0.08 | 0.87 | -1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.89 | 0.10 | -3.67% | 3.62% | 28.7% |
| 2 | -1.01 | 0.15 | -2.10% | 2.17% | 17.2% |
| 5 | -0.51 | 0.23 | -1.16% | 1.43% | 11.4% |
| 10 | -0.18 | 0.33 | -0.45% | 0.99% | 7.9% |
| 20 | 0.05 | 0.41 | 0.12% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.12 | 0.17 | 0.22 | 0.22 | 0.25 | 0.24 | 0.24 | 0.23 | 0.25 | 0.26 | 0.24 | 0.26 | 0.27 | 0.28 | 0.34 | 0.40 | 0.43 | 0.45 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.17 | 0.09 | -0.26 |
| 2013 | 0.17 | 0.61 | 0.13 |
| 2014 | -0.21 | 0.19 | -0.27 |
| 2015 | 0.76 | 1.26 | 0.92 |
| 2016 | -0.71 | -0.43 | -0.79 |
| 2017 | -0.31 | 0.59 | 0.17 |
| 2018 | 0.19 | 1.04 | 0.67 |
| 2019 | 0.80 | 0.11 | -0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.20 | 0.05 |

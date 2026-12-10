# abn_trades

Minus abnormal trade count, 5-session over 252-session mean (retail attention).

Family G, catalogue idea G11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.83 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | -0.43 |
| **Sharpe, net of 5 bps/side** | **-0.97** |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -1.68% |
| daily turnover | 5.4% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year | -0.36% / -0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.11 | 0.14 | 0.02 | 0.04 | -0.09 | 0.07 | -0.08 | -0.63 | -0.08 | 0.51 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.32 | 0.14 | -3.57% | 3.54% | 28.1% |
| 2 | -1.64 | -0.12 | -2.57% | 2.14% | 17.0% |
| 5 | -1.26 | -0.23 | -2.05% | 1.42% | 11.3% |
| 10 | -1.08 | -0.34 | -1.81% | 0.99% | 7.8% |
| 20 | -0.97 | -0.43 | -1.68% | 0.69% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.03 | 0.00 | -0.05 | -0.08 | -0.08 | -0.08 | -0.06 | -0.04 | -0.03 | -0.04 | -0.04 | -0.02 | -0.04 | -0.06 | -0.09 | -0.13 | -0.18 | -0.19 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.14 | -0.72 | -1.36 |
| 2013 | 0.23 | 0.30 | -0.40 |
| 2014 | 0.44 | 0.39 | -0.06 |
| 2015 | -0.02 | -0.23 | -0.73 |
| 2016 | 0.33 | -1.09 | -1.62 |
| 2017 | 0.49 | -0.71 | -1.30 |
| 2018 | 0.13 | -0.55 | -1.12 |
| 2019 | -1.02 | -0.81 | -1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.05 | 0.07 |

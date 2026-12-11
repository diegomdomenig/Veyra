# abn_trades.vol

Minus abnormal trade count, 5-session over 252-session mean (retail attention).

Family G, catalogue idea G11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | -0.35 |
| **Sharpe, net of 5 bps/side** | **-1.06** |
| Sharpe, net, traded one session later | -1.11 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 5.7% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year | -0.01% / -0.42% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.09 | 0.18 | -0.10 | 0.08 | 0.06 | -0.08 | 0.04 | -0.11 | -0.59 | -0.06 | -0.03 | -0.13 | -0.06 | 0.05 | 0.47 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.89 | 0.17 | -3.63% | 3.60% | 28.6% |
| 2 | -1.97 | -0.07 | -2.51% | 2.17% | 17.3% |
| 5 | -1.44 | -0.15 | -1.90% | 1.45% | 11.5% |
| 10 | -1.19 | -0.25 | -1.61% | 1.02% | 8.1% |
| 20 | -1.06 | -0.35 | -1.45% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.03 | -0.00 | -0.05 | -0.09 | -0.09 | -0.09 | -0.06 | -0.04 | -0.03 | -0.04 | -0.04 | -0.02 | -0.04 | -0.06 | -0.09 | -0.13 | -0.19 | -0.19 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.13 | -0.30 | -1.13 |
| 2013 | 0.22 | 0.25 | -0.64 |
| 2014 | 0.42 | 0.57 | -0.05 |
| 2015 | -0.03 | -0.19 | -0.85 |
| 2016 | 0.32 | -0.98 | -1.65 |
| 2017 | 0.49 | -0.69 | -1.48 |
| 2018 | 0.13 | -0.46 | -1.17 |
| 2019 | -1.01 | -0.89 | -1.46 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.05 | 0.06 |

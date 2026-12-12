# rx_news_rev1

News co-mention graph (24m, <=3 tickers, top 10): minus the 1-day own-minus-peer log-return spread.

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0091 |
| IC information ratio, annualised | 2.98 |
| IC t-stat (Newey-West, 10 lags) | 6.45 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.82 |
| Sharpe, gross, best half-life | 1.16 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.91 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -1.10% |
| daily turnover | 27.3% |
| cost-model cost a year | 5.53% |
| long leg / short leg excess return a year | 1.14% / 1.45% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.30 | 0.02 | -0.10 | -0.05 | 0.12 | -0.47 | -0.47 | -0.16 | -0.14 | 0.14 | 0.24 | 0.14 | 0.23 | -0.09 | 0.51 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.98 | 1.82 | -13.86% | 16.79% | 133.2% |
| 2 | -3.03 | 2.12 | -5.63% | 9.31% | 73.9% |
| 5 | -1.53 | 1.93 | -2.95% | 6.42% | 51.0% |
| 10 | -0.84 | 1.61 | -1.69% | 4.70% | 37.3% |
| 20 | -0.49 | 1.16 | -1.10% | 3.44% | 27.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.91 | 0.17 | 0.07 | 0.03 | -0.09 | -0.03 | 0.09 | 0.03 | -0.08 | -0.05 | -0.03 | 0.11 | -0.05 | -0.05 | -0.18 | -0.14 | 0.06 | 0.07 | -0.03 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.61 | 2.74 | 0.98 |
| 2013 | 0.98 | 1.99 | -0.08 |
| 2014 | 1.61 | 0.09 | -1.51 |
| 2015 | 1.21 | -0.36 | -1.76 |
| 2016 | 0.87 | 3.14 | 1.43 |
| 2017 | 0.64 | 0.59 | -1.22 |
| 2018 | 0.69 | 0.26 | -1.27 |
| 2019 | 0.71 | 1.27 | -0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.97 | 1.24 |

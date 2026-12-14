# rx_news_rev1_tnic

News co-mention peers that are also TNIC-3 peers (top 10): minus the 1-day own-minus-peer log-return spread.

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.64 |
| IC t-stat (Newey-West, 10 lags) | 6.24 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.62 |
| Sharpe, gross, best half-life | 0.94 |
| **Sharpe, net of 5 bps/side** | **-0.62** |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.57 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 23.2% |
| cost-model cost a year | 4.86% |
| long leg / short leg excess return a year | 1.28% / 0.64% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 54% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.23 | 0.00 | -0.08 | -0.05 | 0.08 | -0.39 | -0.37 | -0.14 | -0.11 | 0.18 | 0.22 | 0.10 | 0.22 | -0.10 | 0.34 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.59 | 1.62 | -13.98% | 16.70% | 132.6% |
| 2 | -2.95 | 1.72 | -5.03% | 7.71% | 61.2% |
| 5 | -1.50 | 1.65 | -2.66% | 5.34% | 42.4% |
| 10 | -0.88 | 1.36 | -1.64% | 3.95% | 31.3% |
| 20 | -0.62 | 0.94 | -1.26% | 2.92% | 23.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.20 | 0.13 | -0.11 | -0.08 | -0.11 | 0.08 | 0.02 | -0.00 | 0.05 | 0.03 | 0.04 | 0.04 | -0.06 | -0.09 | -0.05 | 0.13 | 0.12 | 0.00 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.86 | 2.89 | 1.12 |
| 2013 | 1.31 | 2.65 | 0.83 |
| 2014 | 1.38 | -0.29 | -1.91 |
| 2015 | 0.98 | -1.25 | -2.57 |
| 2016 | 0.49 | 2.93 | 1.32 |
| 2017 | 0.30 | 0.47 | -1.40 |
| 2018 | 0.69 | 0.33 | -1.03 |
| 2019 | 0.35 | 0.00 | -1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.71 | 0.44 | 1.08 |

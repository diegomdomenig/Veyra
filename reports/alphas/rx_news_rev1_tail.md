# rx_news_rev1_tail

News co-mention graph (24m, <=3 tickers, top 10): minus the 1-day peer spread in units of 63-day volatility, only beyond 1.5 (zero otherwise: fewer, larger dislocations).

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-1.24** |
| Sharpe, net, traded one session later | -1.37 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -2.15% |
| daily turnover | 16.1% |
| cost-model cost a year | 3.05% |
| long leg / short leg excess return a year | -0.20% / 0.34% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.26 | 0.01 | -0.08 | -0.05 | 0.10 | -0.30 | -0.42 | -0.10 | -0.09 | 0.09 | 0.21 | 0.13 | 0.18 | -0.06 | 0.33 | -1.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.68 | 0.70 | -18.96% | 20.71% | 164.4% |
| 2 | -4.01 | 0.15 | -7.42% | 7.46% | 59.2% |
| 5 | -2.60 | 0.05 | -4.46% | 4.29% | 34.1% |
| 10 | -1.80 | 0.06 | -3.03% | 2.88% | 22.8% |
| 20 | -1.24 | 0.08 | -2.15% | 2.03% | 16.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | -0.23 | -0.35 | -0.09 | -0.04 | 0.18 | -0.21 | 0.00 | -0.23 | 0.10 | -0.25 | 0.11 | -0.23 | -0.29 | -0.07 | 0.00 | -0.13 | -0.12 | -0.10 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 1.16 | -0.51 |
| 2013 | 0.49 | 0.60 | -1.02 |
| 2014 | 0.22 | 0.20 | -0.96 |
| 2015 | 0.62 | -1.84 | -2.94 |
| 2016 | 0.52 | 1.98 | 0.67 |
| 2017 | 0.24 | -0.18 | -1.56 |
| 2018 | -0.62 | -0.83 | -2.18 |
| 2019 | -0.62 | 0.02 | -1.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | -0.07 | 0.23 |

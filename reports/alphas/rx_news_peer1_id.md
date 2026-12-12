# rx_news_peer1_id

News co-mention graph (24m, <=3 tickers, top 10): peers' mean 1-day open-to-close log return.

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, best half-life | 0.26 |
| **Sharpe, net of 5 bps/side** | **-1.70** |
| Sharpe, net, traded one session later | -1.90 |
| Sharpe, net of the cost model ($100M) | -2.66 |
| annual return, net of 5 bps | -2.95% |
| daily turnover | 25.0% |
| cost-model cost a year | 4.83% |
| long leg / short leg excess return a year | -0.29% / 0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.13 | -0.11 | 0.04 | 0.04 | -0.04 | 0.20 | 0.30 | 0.09 | 0.12 | -0.06 | -0.11 | -0.05 | -0.09 | 0.02 | 0.16 | -1.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.85 | 1.09 | -15.30% | 16.94% | 134.4% |
| 2 | -4.87 | 0.79 | -7.95% | 8.98% | 71.3% |
| 5 | -3.45 | 0.35 | -5.74% | 6.07% | 48.1% |
| 10 | -2.59 | 0.16 | -4.35% | 4.38% | 34.8% |
| 20 | -1.70 | 0.26 | -2.95% | 3.15% | 25.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.10 | -0.09 | -0.15 | 0.16 | -0.06 | -0.05 | -0.03 | 0.01 | 0.06 | 0.03 | -0.16 | 0.02 | -0.15 | -0.03 | 0.05 | 0.05 | 0.02 | 0.17 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.52 | 1.15 | -0.86 |
| 2013 | 0.33 | 0.73 | -1.17 |
| 2014 | 0.98 | 0.95 | -1.03 |
| 2015 | 0.13 | -0.31 | -2.28 |
| 2016 | 0.17 | 0.80 | -0.89 |
| 2017 | -0.16 | -0.28 | -2.46 |
| 2018 | -0.25 | 0.63 | -1.35 |
| 2019 | -0.26 | -1.78 | -3.89 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.12 | 0.03 |

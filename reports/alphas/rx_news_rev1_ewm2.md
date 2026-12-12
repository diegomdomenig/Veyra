# rx_news_rev1_ewm2

News co-mention graph (24m, <=3 tickers, top 10): minus the EWM (halflife 2) of the daily own-minus-peer log-return spread.

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 4.64 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.55 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **-0.07** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 9.7% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year | 0.30% / 1.04% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.27 | 0.01 | -0.12 | -0.02 | 0.14 | -0.46 | -0.34 | -0.11 | -0.16 | 0.11 | 0.22 | 0.12 | 0.19 | -0.08 | 0.41 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.06 | 1.55 | -5.37% | 7.85% | 62.3% |
| 2 | -0.97 | 1.26 | -1.72% | 3.71% | 29.5% |
| 5 | -0.39 | 1.11 | -0.70% | 2.43% | 19.3% |
| 10 | -0.15 | 0.91 | -0.28% | 1.73% | 13.7% |
| 20 | -0.07 | 0.68 | -0.14% | 1.23% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.17 | 0.06 | 0.09 | 0.02 | 0.07 | 0.08 | 0.01 | -0.08 | -0.05 | -0.02 | 0.00 | -0.08 | -0.09 | -0.09 | 0.01 | 0.09 | 0.09 | 0.01 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.78 | 2.74 | 1.96 |
| 2013 | 0.72 | 1.94 | 0.96 |
| 2014 | 0.93 | -1.36 | -2.14 |
| 2015 | 0.82 | -0.86 | -1.51 |
| 2016 | 0.58 | 2.31 | 1.60 |
| 2017 | 0.49 | -1.07 | -1.84 |
| 2018 | 0.72 | 0.59 | -0.12 |
| 2019 | 0.09 | 0.87 | 0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.66 | 0.99 |

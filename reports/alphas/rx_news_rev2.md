# rx_news_rev2

News co-mention graph (24m, <=3 tickers, top 10): minus the 2-day own-minus-peer log-return spread.

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0068 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 5.03 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.49 |
| Sharpe, gross, best half-life | 0.90 |
| **Sharpe, net of 5 bps/side** | **-0.31** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 19.7% |
| cost-model cost a year | 3.76% |
| long leg / short leg excess return a year | 0.87% / 1.16% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.31 | 0.02 | -0.12 | -0.05 | 0.11 | -0.50 | -0.44 | -0.17 | -0.15 | 0.14 | 0.26 | 0.15 | 0.24 | -0.10 | 0.52 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.20 | 1.49 | -9.27% | 11.68% | 92.7% |
| 2 | -2.10 | 1.56 | -3.92% | 6.58% | 52.3% |
| 5 | -1.03 | 1.45 | -2.01% | 4.59% | 36.4% |
| 10 | -0.52 | 1.24 | -1.08% | 3.38% | 26.8% |
| 20 | -0.31 | 0.90 | -0.69% | 2.49% | 19.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.68 | 0.17 | 0.07 | 0.01 | -0.10 | 0.08 | 0.15 | 0.01 | -0.10 | -0.08 | 0.05 | 0.04 | -0.06 | -0.19 | -0.21 | -0.08 | 0.08 | 0.03 | 0.03 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.94 | 2.60 | 1.35 |
| 2013 | 0.76 | 2.12 | 0.54 |
| 2014 | 1.07 | -0.58 | -1.75 |
| 2015 | 0.97 | -0.61 | -1.61 |
| 2016 | 0.53 | 2.94 | 1.65 |
| 2017 | 0.40 | 0.20 | -1.15 |
| 2018 | 0.67 | 0.14 | -1.02 |
| 2019 | 0.15 | 1.00 | -0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.64 | 1.03 |

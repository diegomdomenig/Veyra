# rx_event_comp_news

Peer earnings-and-outlook news composite: rank mean of news-peer earnings-day returns (252d), TNIC-3/SIC peer EPS surprises (42d) and 3-graph peer guidance changes (63d).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.71 |
| IC t-stat (Newey-West, 10 lags) | 5.19 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, best half-life | 1.29 |
| **Sharpe, net of 5 bps/side** | **0.75** |
| Sharpe, net, traded one session later | 0.75 |
| Sharpe, net of the cost model ($100M) | 0.67 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 1.16% / 0.63% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | -0.04 | 0.05 | 0.04 | -0.03 | 0.39 | 0.05 | 0.17 | 0.12 | -0.16 | -0.18 | -0.10 | -0.11 | 0.06 | 0.21 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 1.17 | -0.25% | 1.59% | 12.6% |
| 2 | 0.47 | 1.30 | 0.64% | 0.87% | 6.9% |
| 5 | 0.70 | 1.34 | 0.95% | 0.63% | 5.0% |
| 10 | 0.75 | 1.29 | 1.04% | 0.50% | 4.0% |
| 20 | 0.69 | 1.15 | 0.97% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.43 | 0.40 | 0.40 | 0.42 | 0.44 | 0.46 | 0.42 | 0.40 | 0.39 | 0.40 | 0.42 | 0.39 | 0.39 | 0.36 | 0.36 | 0.37 | 0.39 | 0.38 | 0.39 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.47 | 1.87 | 1.30 |
| 2013 | 0.37 | 1.34 | 0.68 |
| 2014 | 0.55 | 2.22 | 1.65 |
| 2015 | 0.68 | 1.36 | 0.85 |
| 2016 | 0.08 | 0.25 | -0.24 |
| 2017 | 0.08 | 1.44 | 0.85 |
| 2018 | 0.60 | 1.52 | 1.01 |
| 2019 | 0.51 | 0.65 | 0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.42 | 0.34 |

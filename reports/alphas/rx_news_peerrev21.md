# rx_news_peerrev21

News co-mention graph (24m, <=3 tickers, top 5): minus the peers' mean 21-day industry-relative log return (linked-firm reversal, not momentum).

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **-0.23** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 9.2% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year | 0.47% / 0.62% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | 0.03 | -0.01 | -0.01 | 0.07 | -0.12 | -0.19 | -0.04 | -0.06 | 0.02 | 0.09 | 0.02 | 0.06 | -0.02 | 0.06 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.06 | 0.50 | -3.05% | 3.53% | 28.0% |
| 2 | -0.52 | 0.78 | -0.72% | 1.55% | 12.3% |
| 5 | -0.23 | 0.77 | -0.32% | 1.15% | 9.2% |
| 10 | -0.28 | 0.54 | -0.41% | 0.93% | 7.4% |
| 20 | -0.54 | 0.12 | -0.81% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.27 | 0.27 | 0.32 | 0.30 | 0.27 | 0.27 | 0.21 | 0.20 | 0.14 | 0.10 | 0.10 | 0.05 | 0.00 | -0.03 | -0.06 | -0.05 | -0.07 | -0.08 | -0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.20 | 1.30 | 0.12 |
| 2013 | 0.09 | -0.49 | -1.67 |
| 2014 | 0.00 | 1.33 | 0.30 |
| 2015 | 0.12 | 0.10 | -0.77 |
| 2016 | 0.35 | 0.31 | -0.53 |
| 2017 | 0.49 | 2.01 | 0.87 |
| 2018 | 0.04 | 0.77 | -0.20 |
| 2019 | 0.52 | 1.21 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.32 | 0.01 |

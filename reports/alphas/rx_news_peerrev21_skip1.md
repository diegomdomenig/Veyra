# rx_news_peerrev21_skip1

News co-mention graph (24m, <=3 tickers, top 3): minus the peers' mean log return over sessions t-20..t-1 (linked-firm reversal, skipping the last day).

Family B, catalogue idea B8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, best half-life | 0.77 |
| **Sharpe, net of 5 bps/side** | **-0.16** |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 9.6% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year | 0.31% / 0.91% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 88% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | 0.05 | -0.03 | -0.03 | 0.07 | -0.17 | -0.21 | -0.07 | -0.08 | 0.07 | 0.11 | 0.04 | 0.08 | -0.03 | 0.10 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.62 | 0.73 | -2.74% | 3.73% | 29.6% |
| 2 | -0.33 | 0.88 | -0.51% | 1.64% | 13.0% |
| 5 | -0.16 | 0.77 | -0.25% | 1.21% | 9.6% |
| 10 | -0.31 | 0.43 | -0.51% | 0.96% | 7.6% |
| 20 | -0.66 | -0.07 | -1.14% | 0.76% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.21 | 0.20 | 0.24 | 0.28 | 0.24 | 0.21 | 0.16 | 0.14 | 0.11 | 0.05 | 0.02 | -0.06 | -0.09 | -0.09 | -0.10 | -0.08 | -0.15 | -0.16 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.18 | 1.50 | 0.41 |
| 2013 | 0.02 | -0.95 | -1.92 |
| 2014 | -0.06 | 0.04 | -0.89 |
| 2015 | 0.08 | -0.07 | -0.83 |
| 2016 | 0.71 | 1.45 | 0.62 |
| 2017 | 0.37 | 1.66 | 0.54 |
| 2018 | -0.11 | 1.05 | 0.13 |
| 2019 | 0.65 | 1.72 | 0.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.26 | 0.09 |

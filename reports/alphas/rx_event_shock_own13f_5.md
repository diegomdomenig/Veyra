# rx_event_shock_own13f_5

13F common-ownership peers: mean peer shocks summed over 5 sessions, names with a shocked peer (propagate).

Family B, catalogue idea B14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, best half-life | 0.38 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year | 0.25% / 0.32% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 40% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.00 | -0.07 | -0.02 | 0.01 | 0.00 | 0.10 | 0.08 | 0.01 | 0.05 | -0.00 | -0.00 | -0.06 | 0.00 | -0.04 | 0.04 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.82 | 0.74 | -7.03% | 8.62% | 68.4% |
| 2 | -1.00 | 0.64 | -1.27% | 1.83% | 14.5% |
| 5 | -0.64 | 0.54 | -0.86% | 1.34% | 10.6% |
| 10 | -0.45 | 0.45 | -0.64% | 1.04% | 8.2% |
| 20 | -0.34 | 0.38 | -0.50% | 0.81% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.38 | 0.31 | 0.28 | 0.19 | 0.11 | 0.11 | 0.09 | 0.02 | 0.08 | 0.06 | 0.11 | -0.08 | 0.00 | -0.12 | -0.03 | -0.16 | -0.02 | -0.11 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.60 | 0.75 | -0.00 |
| 2013 | 0.32 | 0.60 | -0.05 |
| 2014 | 0.42 | 0.87 | 0.03 |
| 2015 | 0.24 | -1.51 | -2.18 |
| 2016 | 0.11 | 0.07 | -0.53 |
| 2017 | 0.57 | 1.62 | 0.75 |
| 2018 | 0.16 | 1.29 | 0.55 |
| 2019 | 0.48 | -0.19 | -0.95 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.57 | 0.51 |

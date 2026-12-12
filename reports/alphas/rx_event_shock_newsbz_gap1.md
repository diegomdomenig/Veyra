# rx_event_shock_newsbz_gap1

News co-mention peers: today's mean peer shock (|resid| > 3 sd, dollar volume > 2x) minus own residual return, names with a shocked peer (propagate the gap, 1 day).

Family B, catalogue idea B14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0105 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 3.41 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-0.57** |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 5.2% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year | -0.43% / 0.35% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 8% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.14 | 0.03 | -0.06 | -0.04 | 0.04 | -0.37 | -0.19 | -0.14 | -0.07 | 0.12 | 0.15 | 0.05 | 0.17 | -0.05 | 0.19 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.32 | 0.19 | -21.74% | 22.73% | 180.4% |
| 2 | -0.80 | 0.08 | -1.17% | 1.04% | 8.2% |
| 5 | -0.61 | 0.03 | -0.97% | 0.77% | 6.1% |
| 10 | -0.57 | -0.05 | -0.99% | 0.65% | 5.2% |
| 20 | -0.58 | -0.13 | -1.09% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.05 | 0.18 | -0.29 | 0.30 | -0.36 | 0.07 | -0.25 | -0.23 | 0.13 | 0.30 | -0.90 | 0.29 | 0.09 | -0.01 | 0.45 | -0.67 | -0.12 | 0.27 | 0.18 | -0.51 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.04 | 0.90 | 0.18 |
| 2013 | 1.59 | 0.55 | -0.03 |
| 2014 | 1.82 | 0.24 | -0.42 |
| 2015 | 2.29 | -0.48 | -0.95 |
| 2016 | 0.09 | 0.26 | -0.24 |
| 2017 | 1.05 | 0.02 | -0.53 |
| 2018 | 0.29 | -0.38 | -0.84 |
| 2019 | 0.68 | -0.92 | -1.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 1.15 | 0.90 |

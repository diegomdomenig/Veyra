# rx_event_guide_combo3_63

TNIC-3, news co-mention and 13F common-ownership peers: average of the three graphs' mean net guidance raises (Benzinga headlines) over 63 sessions (propagate).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.30 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, best half-life | 0.80 |
| **Sharpe, net of 5 bps/side** | **0.25** |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year | 0.77% / 0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.03 | 0.04 | 0.07 | -0.01 | 0.32 | 0.05 | 0.19 | 0.09 | -0.16 | -0.19 | -0.12 | -0.10 | 0.08 | 0.16 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.92 | -0.23% | 1.18% | 9.4% |
| 2 | 0.10 | 0.87 | 0.13% | 0.77% | 6.1% |
| 5 | 0.21 | 0.85 | 0.28% | 0.60% | 4.8% |
| 10 | 0.25 | 0.80 | 0.33% | 0.50% | 4.0% |
| 20 | 0.20 | 0.68 | 0.28% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.29 | 0.28 | 0.29 | 0.29 | 0.29 | 0.27 | 0.25 | 0.24 | 0.27 | 0.25 | 0.22 | 0.22 | 0.22 | 0.21 | 0.23 | 0.24 | 0.25 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | 0.91 | 0.30 |
| 2013 | 0.52 | 1.16 | 0.52 |
| 2014 | 0.44 | 2.24 | 1.62 |
| 2015 | 0.54 | 0.36 | -0.16 |
| 2016 | 0.00 | 0.07 | -0.42 |
| 2017 | -0.16 | -0.11 | -0.70 |
| 2018 | 0.59 | 2.04 | 1.51 |
| 2019 | 0.39 | 0.11 | -0.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.31 | 0.28 |

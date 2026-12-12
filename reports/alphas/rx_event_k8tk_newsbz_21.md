# rx_event_k8tk_newsbz_21

News co-mention peers: mean abnormal return on peers' takeover-event days (tender offers, merger communications) in the last 21 sessions (propagate).

Family B, catalogue idea B*; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.25** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.18% / 0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 18% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.07 | 0.03 | 0.00 | -0.02 | 0.05 | 0.00 | 0.06 | 0.10 | -0.05 | -0.04 | -0.01 | 0.02 | -0.02 | 0.03 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | 0.01 | -4.17% | 3.96% | 31.4% |
| 2 | -0.79 | -0.16 | -1.00% | 0.55% | 4.3% |
| 5 | -0.61 | -0.08 | -0.79% | 0.44% | 3.5% |
| 10 | -0.45 | 0.03 | -0.59% | 0.39% | 3.1% |
| 20 | -0.25 | 0.18 | -0.34% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.11 | -0.05 | 0.18 | 0.11 | 0.17 | 0.16 | 0.19 | 0.23 | 0.33 | 0.33 | 0.22 | 0.07 | 0.05 | -0.04 | -0.02 | 0.12 | 0.10 | 0.18 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.23 | 0.57 | 0.18 |
| 2013 | 0.70 | 0.85 | 0.43 |
| 2014 | 0.08 | 1.25 | 0.76 |
| 2015 | 0.04 | 1.36 | 0.91 |
| 2016 | -0.17 | -0.82 | -1.24 |
| 2017 | 0.44 | -1.39 | -1.80 |
| 2018 | -0.08 | -0.59 | -1.03 |
| 2019 | 0.76 | 0.22 | -0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.29 | 0.14 |

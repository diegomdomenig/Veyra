# rx_event_ea_sicall_fade21

All same-SIC2 peers (weighted by shared digits): minus the mean earnings-announcement return of peers that announced in the last 21 sessions (fade the read-through).

Family B, catalogue idea B13; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.30 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.29** |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 5.7% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year | 0.76% / -0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | 0.11 | -0.01 | 0.06 | 0.02 | 0.31 | 0.01 | 0.11 | 0.03 | -0.20 | -0.14 | -0.05 | -0.14 | 0.13 | 0.14 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.67 | -0.09 | -5.73% | 5.29% | 41.9% |
| 2 | -1.08 | 0.15 | -2.01% | 2.04% | 16.2% |
| 5 | -0.68 | 0.21 | -1.20% | 1.33% | 10.6% |
| 10 | -0.46 | 0.24 | -0.79% | 0.96% | 7.6% |
| 20 | -0.29 | 0.25 | -0.52% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.13 | 0.06 | 0.12 | 0.18 | 0.27 | 0.21 | 0.28 | 0.26 | 0.39 | 0.35 | 0.31 | 0.26 | 0.26 | 0.23 | 0.17 | 0.09 | 0.08 | 0.07 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.31 | -1.64 | -2.22 |
| 2013 | 0.32 | -0.36 | -1.02 |
| 2014 | -0.23 | -0.07 | -0.69 |
| 2015 | 0.21 | 2.09 | 1.51 |
| 2016 | 0.31 | -0.48 | -0.97 |
| 2017 | 0.09 | 1.55 | 0.91 |
| 2018 | 0.20 | 1.36 | 0.83 |
| 2019 | -0.31 | -0.23 | -0.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.14 | 0.19 |

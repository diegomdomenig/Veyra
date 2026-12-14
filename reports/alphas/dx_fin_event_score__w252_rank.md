# dx_fin_event_score__w252_rank

Financing events: minus the weighted count over the last w sessions of 424B4/424B5 takedowns, 424B7 resales and item 3.02 unregistered equity sales (1 each) and item 2.03 new debt obligations (0.5) [w=252, rank].

Family D, catalogue idea CA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.83 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.22 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | 0.31% / -0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.15 | -0.08 | 0.13 | -0.02 | -0.21 | -0.28 | 0.14 | -0.17 | 0.07 | 0.12 | -0.01 | 0.23 | -0.13 | -0.08 | 0.25 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.22 | -0.32% | 0.34% | 2.7% |
| 2 | -0.20 | 0.24 | -0.25% | 0.29% | 2.3% |
| 5 | -0.20 | 0.22 | -0.25% | 0.27% | 2.1% |
| 10 | -0.24 | 0.18 | -0.29% | 0.26% | 2.0% |
| 20 | -0.32 | 0.08 | -0.39% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 | -0.04 | -0.05 | -0.05 | -0.06 | -0.06 | -0.06 | -0.07 | -0.07 | -0.07 | -0.07 | -0.08 | -0.08 | -0.07 | -0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.09 | -1.25 | -1.73 |
| 2013 | -0.31 | -0.98 | -1.42 |
| 2014 | -0.05 | 0.44 | 0.04 |
| 2015 | 0.10 | 0.97 | 0.57 |
| 2016 | 0.02 | 1.50 | 1.13 |
| 2017 | -0.02 | 0.38 | -0.09 |
| 2018 | 0.14 | 0.41 | 0.02 |
| 2019 | -0.26 | -0.29 | -0.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.01 | -0.22 |

# dx_fin_event_score__w63_rank

Financing events: minus the weighted count over the last w sessions of 424B4/424B5 takedowns, 424B7 resales and item 3.02 unregistered equity sales (1 each) and item 2.03 new debt obligations (0.5) [w=63, rank].

Family D, catalogue idea CA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, best half-life | 0.87 |
| **Sharpe, net of 5 bps/side** | **0.27** |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year | 0.34% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | -0.01 | 0.05 | -0.02 | -0.09 | -0.21 | 0.09 | -0.12 | -0.03 | 0.07 | 0.01 | 0.15 | -0.10 | 0.00 | 0.13 | 0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.85 | 0.14% | 0.62% | 4.9% |
| 2 | 0.27 | 0.87 | 0.32% | 0.48% | 3.8% |
| 5 | 0.25 | 0.81 | 0.30% | 0.44% | 3.5% |
| 10 | 0.19 | 0.72 | 0.23% | 0.40% | 3.2% |
| 20 | 0.09 | 0.59 | 0.12% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.13 | 0.11 | 0.08 | 0.09 | 0.08 | 0.09 | 0.07 | 0.03 | 0.05 | 0.05 | 0.04 | 0.04 | 0.05 | 0.07 | 0.08 | 0.10 | 0.09 | 0.08 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.11 | -0.58 | -1.21 |
| 2013 | 0.25 | 0.11 | -0.59 |
| 2014 | -0.03 | 0.04 | -0.58 |
| 2015 | 0.19 | 2.32 | 1.75 |
| 2016 | 0.10 | 0.08 | -0.47 |
| 2017 | 0.14 | 1.97 | 1.26 |
| 2018 | 0.34 | 1.66 | 1.13 |
| 2019 | 0.25 | 1.31 | 0.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.13 | -0.22 |

# dx_fin_event_score

Financing events: minus the weighted count over the last w sessions of 424B4/424B5 takedowns, 424B7 resales and item 3.02 unregistered equity sales (1 each) and item 2.03 new debt obligations (0.5) [w=126, rank].

Family D, catalogue idea CA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.03 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 62% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, best half-life | 0.40 |
| **Sharpe, net of 5 bps/side** | **-0.09** |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 0.40% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.15 | -0.06 | 0.11 | -0.02 | -0.16 | -0.28 | 0.11 | -0.15 | 0.01 | 0.11 | -0.01 | 0.19 | -0.13 | -0.05 | 0.22 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.40 | -0.20% | 0.42% | 3.3% |
| 2 | -0.10 | 0.42 | -0.11% | 0.35% | 2.8% |
| 5 | -0.09 | 0.40 | -0.10% | 0.32% | 2.5% |
| 10 | -0.11 | 0.36 | -0.13% | 0.30% | 2.4% |
| 20 | -0.16 | 0.30 | -0.18% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.05 | 0.05 | 0.04 | 0.05 | 0.04 | 0.03 | 0.04 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.03 | 0.03 | 0.02 | 0.03 | 0.03 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | -1.12 | -1.67 |
| 2013 | -0.06 | -1.07 | -1.59 |
| 2014 | 0.13 | 0.29 | -0.24 |
| 2015 | 0.32 | 1.82 | 1.36 |
| 2016 | 0.04 | 0.79 | 0.34 |
| 2017 | -0.01 | 0.85 | 0.31 |
| 2018 | 0.16 | 0.76 | 0.32 |
| 2019 | 0.02 | 0.48 | -0.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.11 | -0.24 |

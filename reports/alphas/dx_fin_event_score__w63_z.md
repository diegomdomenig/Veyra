# dx_fin_event_score__w63_z

Financing events: minus the weighted count over the last w sessions of 424B4/424B5 takedowns, 424B7 resales and item 3.02 unregistered equity sales (1 each) and item 2.03 new debt obligations (0.5) [w=63, z].

Family D, catalogue idea CA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.68 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **0.15** |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.23% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year | 0.33% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | -0.04 | 0.05 | -0.03 | -0.11 | -0.26 | 0.08 | -0.14 | -0.04 | 0.09 | 0.04 | 0.21 | -0.05 | -0.03 | 0.15 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.65 | 0.03% | 0.67% | 5.4% |
| 2 | 0.15 | 0.68 | 0.23% | 0.52% | 4.1% |
| 5 | 0.15 | 0.63 | 0.22% | 0.46% | 3.7% |
| 10 | 0.08 | 0.53 | 0.13% | 0.42% | 3.3% |
| 20 | -0.01 | 0.40 | -0.02% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.17 | 0.14 | 0.13 | 0.11 | 0.10 | 0.09 | 0.09 | 0.09 | 0.07 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.11 | 0.09 | 0.09 | 0.09 | 0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | -0.87 | -1.41 |
| 2013 | 0.30 | 0.75 | 0.15 |
| 2014 | -0.06 | 0.44 | -0.12 |
| 2015 | 0.17 | 1.45 | 0.97 |
| 2016 | 0.05 | 0.02 | -0.43 |
| 2017 | -0.06 | 1.53 | 0.92 |
| 2018 | 0.54 | 1.30 | 0.84 |
| 2019 | 0.46 | 0.86 | 0.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.15 | -0.23 |

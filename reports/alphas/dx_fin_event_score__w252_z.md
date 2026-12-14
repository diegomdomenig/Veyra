# dx_fin_event_score__w252_z

Financing events: minus the weighted count over the last w sessions of 424B4/424B5 takedowns, 424B7 resales and item 3.02 unregistered equity sales (1 each) and item 2.03 new debt obligations (0.5) [w=252, z].

Family D, catalogue idea CA7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 42% |
| event IC (scored names only), mean / t-stat | -0.0011 / -1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, best half-life | 0.25 |
| **Sharpe, net of 5 bps/side** | **-0.10** |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.38% |
| long leg / short leg excess return a year | 0.11% / 0.27% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.15 | -0.12 | 0.15 | -0.03 | -0.22 | -0.27 | 0.18 | -0.17 | 0.06 | 0.11 | -0.02 | 0.27 | -0.13 | -0.07 | 0.26 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.25 | -0.24% | 0.36% | 2.9% |
| 2 | -0.12 | 0.25 | -0.18% | 0.30% | 2.4% |
| 5 | -0.10 | 0.25 | -0.16% | 0.28% | 2.2% |
| 10 | -0.11 | 0.23 | -0.16% | 0.26% | 2.1% |
| 20 | -0.13 | 0.20 | -0.20% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.04 | -0.05 | -0.05 | -0.06 | -0.05 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.04 | -0.05 | -0.04 | -0.03 | -0.03 | -0.04 | -0.03 | -0.03 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.00 | -1.62 | -2.02 |
| 2013 | -0.24 | -0.73 | -1.12 |
| 2014 | 0.02 | 0.56 | 0.23 |
| 2015 | -0.02 | 0.77 | 0.46 |
| 2016 | -0.07 | 1.06 | 0.74 |
| 2017 | -0.07 | 0.76 | 0.39 |
| 2018 | 0.07 | 0.61 | 0.27 |
| 2019 | -0.11 | -0.01 | -0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.03 | -0.17 |

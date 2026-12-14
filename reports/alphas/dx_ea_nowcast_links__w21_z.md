# dx_ea_nowcast_links__w21_z

Revenue-surprise nowcast from linked firms: mean Benzinga revenue surprise of the name's TNIC-3 peers (10 nearest) that released in the last w sessions, shrunk by n/(n+2) for n reporting peers; dropped once the name itself has released in the window [w=21, z].

Family D, catalogue idea EA16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.55 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | 0.0039 / 1.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 6.8% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year | 0.53% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.07 | -0.05 | 0.06 | 0.12 | 0.26 | 0.06 | 0.20 | -0.05 | -0.13 | -0.15 | -0.19 | -0.19 | 0.09 | 0.13 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.62 | 0.29 | -3.85% | 4.29% | 34.1% |
| 2 | -0.97 | 0.20 | -2.30% | 2.52% | 20.0% |
| 5 | -0.77 | 0.15 | -1.68% | 1.75% | 13.9% |
| 10 | -0.60 | 0.13 | -1.24% | 1.25% | 9.9% |
| 20 | -0.49 | 0.07 | -0.96% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.15 | -0.09 | -0.14 | -0.03 | -0.08 | -0.02 | -0.15 | -0.17 | -0.25 | -0.19 | -0.13 | -0.05 | 0.02 | -0.07 | -0.10 | -0.05 | -0.01 | -0.01 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.05 | -1.42 | -1.79 |
| 2013 | -0.49 | 0.49 | -0.23 |
| 2014 | -0.04 | 0.79 | 0.12 |
| 2015 | -0.03 | 1.16 | 0.65 |
| 2016 | 0.47 | -0.80 | -1.41 |
| 2017 | -0.01 | 0.57 | -0.05 |
| 2018 | -0.13 | 0.50 | -0.04 |
| 2019 | -0.41 | -0.22 | -0.79 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.04 | 0.05 |

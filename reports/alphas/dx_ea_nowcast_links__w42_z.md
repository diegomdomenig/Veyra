# dx_ea_nowcast_links__w42_z

Revenue-surprise nowcast from linked firms: mean Benzinga revenue surprise of the name's TNIC-3 peers (10 nearest) that released in the last w sessions, shrunk by n/(n+2) for n reporting peers; dropped once the name itself has released in the window [w=42, z].

Family D, catalogue idea EA16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | 0.0080 / 2.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.06 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.18 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 12.9% |
| cost-model cost a year | 2.34% |
| long leg / short leg excess return a year | 0.37% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.07 | -0.05 | 0.04 | 0.10 | 0.17 | 0.03 | 0.13 | -0.08 | -0.10 | -0.07 | -0.13 | -0.10 | 0.04 | 0.06 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 0.35 | -3.13% | 3.93% | 31.2% |
| 2 | -0.61 | 0.30 | -1.71% | 2.30% | 18.3% |
| 5 | -0.54 | 0.18 | -1.39% | 1.62% | 12.9% |
| 10 | -0.66 | -0.06 | -1.57% | 1.18% | 9.4% |
| 20 | -0.79 | -0.30 | -1.73% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.24 | -0.28 | -0.24 | -0.19 | -0.30 | -0.32 | -0.39 | -0.41 | -0.39 | -0.36 | -0.30 | -0.32 | -0.32 | -0.30 | -0.30 | -0.30 | -0.40 | -0.48 | -0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.89 | -0.87 | -1.30 |
| 2013 | -0.20 | 0.90 | 0.04 |
| 2014 | -0.22 | -0.50 | -1.33 |
| 2015 | -0.14 | 1.24 | 0.51 |
| 2016 | 0.39 | -0.50 | -1.19 |
| 2017 | 0.55 | 0.39 | -0.46 |
| 2018 | -0.59 | 0.50 | -0.29 |
| 2019 | -0.40 | 0.69 | -0.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.16 | 0.03 |

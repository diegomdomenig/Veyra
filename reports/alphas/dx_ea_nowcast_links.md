# dx_ea_nowcast_links

Revenue-surprise nowcast from linked firms: mean Benzinga revenue surprise of the name's TNIC-3 peers (10 nearest) that released in the last w sessions, shrunk by n/(n+2) for n reporting peers; dropped once the name itself has released in the window [w=42, rank].

Family D, catalogue idea EA16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.32 |
| IC t-stat (Newey-West, 10 lags) | -0.96 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | 0.0079 / 3.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **-0.61** |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -1.48% |
| daily turnover | 17.9% |
| cost-model cost a year | 3.38% |
| long leg / short leg excess return a year | 0.74% / 0.33% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | 0.08 | -0.08 | 0.07 | 0.11 | 0.12 | 0.02 | 0.09 | -0.11 | -0.10 | -0.07 | -0.10 | -0.07 | 0.05 | 0.05 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.55 | -2.47% | 3.59% | 28.5% |
| 2 | -0.61 | 0.42 | -1.48% | 2.25% | 17.9% |
| 5 | -0.62 | 0.22 | -1.39% | 1.64% | 13.0% |
| 10 | -0.68 | 0.03 | -1.41% | 1.22% | 9.7% |
| 20 | -0.74 | -0.16 | -1.42% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.23 | -0.28 | -0.36 | -0.27 | -0.28 | -0.27 | -0.35 | -0.44 | -0.41 | -0.47 | -0.45 | -0.40 | -0.41 | -0.44 | -0.45 | -0.40 | -0.43 | -0.41 | -0.33 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.93 | -0.76 | -1.31 |
| 2013 | -0.39 | 0.92 | -0.36 |
| 2014 | -0.30 | -0.26 | -1.44 |
| 2015 | 0.19 | 1.43 | 0.26 |
| 2016 | 0.34 | -0.01 | -1.02 |
| 2017 | 0.68 | 1.26 | 0.09 |
| 2018 | -0.45 | 0.44 | -0.64 |
| 2019 | -0.32 | 1.03 | -0.10 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | -0.06 | 0.06 |

# dx_ea_nowcast_links__w21_z

Revenue-surprise nowcast from linked firms: mean Benzinga revenue surprise of the name's TNIC-3 peers (10 nearest) that released in the last w sessions, shrunk by n/(n+2) for n reporting peers; dropped once the name itself has released in the window [w=21, z].

Family D, catalogue idea EA16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.13 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | -0.08 |
| **Sharpe, net of 5 bps/side** | **-0.61** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 6.7% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year | 0.27% / -0.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.07 | -0.05 | 0.05 | 0.13 | 0.25 | 0.04 | 0.19 | -0.07 | -0.13 | -0.16 | -0.17 | -0.21 | 0.07 | 0.12 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.58 | 0.45 | -3.48% | 4.22% | 33.5% |
| 2 | -1.22 | -0.03 | -2.80% | 2.48% | 19.7% |
| 5 | -0.99 | -0.08 | -2.16% | 1.73% | 13.7% |
| 10 | -0.78 | -0.07 | -1.62% | 1.23% | 9.8% |
| 20 | -0.61 | -0.08 | -1.26% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.17 | -0.15 | -0.18 | -0.05 | -0.10 | -0.03 | -0.12 | -0.15 | -0.21 | -0.23 | -0.18 | -0.16 | -0.05 | -0.09 | -0.10 | -0.03 | 0.00 | 0.03 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.39 | -2.08 | -2.37 |
| 2013 | -0.51 | 0.68 | -0.03 |
| 2014 | -0.10 | 0.97 | 0.29 |
| 2015 | -0.00 | 1.09 | 0.56 |
| 2016 | 0.32 | -0.80 | -1.42 |
| 2017 | -0.03 | 0.53 | -0.11 |
| 2018 | -0.15 | 0.54 | -0.00 |
| 2019 | -0.40 | -0.17 | -0.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.08 | -0.02 |

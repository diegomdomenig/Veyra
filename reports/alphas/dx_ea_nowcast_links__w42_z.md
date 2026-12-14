# dx_ea_nowcast_links__w42_z

Revenue-surprise nowcast from linked firms: mean Benzinga revenue surprise of the name's TNIC-3 peers (10 nearest) that released in the last w sessions, shrunk by n/(n+2) for n reporting peers; dropped once the name itself has released in the window [w=42, z].

Family D, catalogue idea EA16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.08 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, best half-life | -0.03 |
| **Sharpe, net of 5 bps/side** | **-0.77** |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -1.95% |
| daily turnover | 12.9% |
| cost-model cost a year | 2.27% |
| long leg / short leg excess return a year | 0.33% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 95% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.06 | -0.06 | 0.03 | 0.13 | 0.16 | 0.01 | 0.13 | -0.10 | -0.10 | -0.09 | -0.12 | -0.11 | 0.03 | 0.06 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.26 | 0.29 | -3.39% | 3.93% | 31.2% |
| 2 | -0.85 | 0.09 | -2.31% | 2.31% | 18.3% |
| 5 | -0.77 | -0.03 | -1.95% | 1.62% | 12.9% |
| 10 | -0.87 | -0.26 | -2.04% | 1.18% | 9.3% |
| 20 | -0.97 | -0.49 | -2.15% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.23 | -0.24 | -0.20 | -0.13 | -0.24 | -0.27 | -0.35 | -0.37 | -0.33 | -0.34 | -0.28 | -0.29 | -0.30 | -0.27 | -0.27 | -0.24 | -0.34 | -0.36 | -0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.77 | -2.02 | -2.40 |
| 2013 | -0.21 | 1.07 | 0.19 |
| 2014 | -0.31 | -0.31 | -1.16 |
| 2015 | -0.04 | 0.90 | 0.10 |
| 2016 | 0.26 | -0.67 | -1.41 |
| 2017 | 0.59 | 0.44 | -0.44 |
| 2018 | -0.62 | 0.56 | -0.24 |
| 2019 | -0.40 | 0.64 | -0.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.11 | 0.00 |

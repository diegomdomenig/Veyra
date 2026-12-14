# dx_ea_nowcast_links__w63_z

Revenue-surprise nowcast from linked firms: mean Benzinga revenue surprise of the name's TNIC-3 peers (10 nearest) that released in the last w sessions, shrunk by n/(n+2) for n reporting peers; dropped once the name itself has released in the window [w=63, z].

Family D, catalogue idea EA16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -0.88 |
| IC t-stat (Newey-West, 10 lags) | -2.54 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0075 / 1.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.51** |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -2.08% |
| daily turnover | 10.0% |
| cost-model cost a year | 2.28% |
| long leg / short leg excess return a year | -1.71% / 1.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.00 | 0.04 | -0.02 | 0.02 | 0.04 | 0.03 | -0.03 | 0.05 | -0.02 | -0.03 | -0.01 | -0.03 | -0.02 | -0.03 | 0.01 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | -0.08 | -4.15% | 3.49% | 27.7% |
| 2 | -0.55 | -0.09 | -2.48% | 1.84% | 14.6% |
| 5 | -0.51 | -0.14 | -2.08% | 1.26% | 10.0% |
| 10 | -0.54 | -0.23 | -2.04% | 0.93% | 7.4% |
| 20 | -0.63 | -0.37 | -2.25% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.51 | -0.53 | -0.50 | -0.45 | -0.40 | -0.50 | -0.56 | -0.59 | -0.53 | -0.47 | -0.47 | -0.41 | -0.36 | -0.38 | -0.30 | -0.37 | -0.39 | -0.34 | -0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -2.39 | -0.87 | -1.20 |
| 2013 | 0.01 | 0.48 | -0.02 |
| 2014 | -0.38 | -2.03 | -2.52 |
| 2015 | -0.33 | 0.78 | 0.52 |
| 2016 | -0.14 | 0.12 | -0.21 |
| 2017 | -0.59 | 0.10 | -0.32 |
| 2018 | -0.09 | -1.77 | -2.21 |
| 2019 | -0.47 | 1.00 | 0.60 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.66 | -0.55 | -0.52 |

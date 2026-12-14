# dx_ea_nowcast_links__w63_rank

Revenue-surprise nowcast from linked firms: mean Benzinga revenue surprise of the name's TNIC-3 peers (10 nearest) that released in the last w sessions, shrunk by n/(n+2) for n reporting peers; dropped once the name itself has released in the window [w=63, rank].

Family D, catalogue idea EA16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0065 |
| IC information ratio, annualised | -1.11 |
| IC t-stat (Newey-West, 10 lags) | -3.12 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | -0.23 |
| **Sharpe, net of 5 bps/side** | **-0.68** |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -2.36% |
| daily turnover | 10.5% |
| cost-model cost a year | 2.23% |
| long leg / short leg excess return a year | -1.83% / 1.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | 0.03 | -0.03 | 0.03 | 0.06 | 0.00 | -0.02 | 0.06 | -0.04 | -0.03 | -0.01 | -0.01 | -0.03 | -0.03 | 0.01 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | -0.11 | -4.28% | 3.56% | 28.3% |
| 2 | -0.73 | -0.17 | -2.83% | 1.92% | 15.2% |
| 5 | -0.68 | -0.23 | -2.36% | 1.32% | 10.5% |
| 10 | -0.68 | -0.29 | -2.15% | 0.97% | 7.7% |
| 20 | -0.71 | -0.38 | -2.08% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.65 | -0.64 | -0.74 | -0.61 | -0.59 | -0.49 | -0.55 | -0.69 | -0.65 | -0.57 | -0.56 | -0.50 | -0.48 | -0.45 | -0.44 | -0.37 | -0.42 | -0.42 | -0.33 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -2.57 | -0.90 | -1.26 |
| 2013 | 0.07 | 0.19 | -0.40 |
| 2014 | -0.90 | -1.41 | -1.93 |
| 2015 | -0.49 | 1.04 | 0.65 |
| 2016 | -0.21 | 0.20 | -0.20 |
| 2017 | -0.48 | 0.44 | -0.10 |
| 2018 | 0.04 | -2.36 | -2.86 |
| 2019 | -0.70 | 0.38 | -0.07 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.73 | -0.64 | -0.60 |

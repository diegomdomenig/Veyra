# dx_ea_nowcast_links__w21_rank

Revenue-surprise nowcast from linked firms: mean Benzinga revenue surprise of the name's TNIC-3 peers (10 nearest) that released in the last w sessions, shrunk by n/(n+2) for n reporting peers; dropped once the name itself has released in the window [w=21, rank].

Family D, catalogue idea EA16; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.13 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.23 |
| **Sharpe, net of 5 bps/side** | **-0.39** |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 7.2% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year | 0.69% / -0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | 0.06 | -0.05 | 0.06 | 0.14 | 0.25 | 0.06 | 0.20 | -0.07 | -0.15 | -0.16 | -0.17 | -0.20 | 0.10 | 0.13 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.91 | 0.19 | -3.58% | 3.69% | 29.3% |
| 2 | -1.17 | 0.12 | -2.37% | 2.36% | 18.8% |
| 5 | -0.79 | 0.21 | -1.56% | 1.72% | 13.7% |
| 10 | -0.56 | 0.25 | -1.06% | 1.28% | 10.2% |
| 20 | -0.39 | 0.23 | -0.73% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.02 | -0.03 | -0.14 | -0.10 | -0.13 | -0.05 | -0.13 | -0.17 | -0.24 | -0.22 | -0.22 | -0.12 | -0.07 | -0.11 | -0.06 | -0.08 | -0.04 | 0.00 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.24 | -1.17 | -1.59 |
| 2013 | -0.54 | 0.67 | -0.08 |
| 2014 | 0.17 | 1.56 | 0.84 |
| 2015 | 0.09 | 0.84 | 0.18 |
| 2016 | 0.48 | -0.32 | -1.00 |
| 2017 | 0.22 | 0.73 | 0.03 |
| 2018 | -0.41 | 0.42 | -0.16 |
| 2019 | -0.07 | -0.10 | -0.76 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.04 | 0.22 |

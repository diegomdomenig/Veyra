# dx_ea_winner_runup__top10_z

Past winners around earnings: for the top `top`% by 12-month return, +1 in the 5 sessions before the expected release date, -1 in the 5 sessions from the release [top=10, z].

Family D, catalogue idea EA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.18 |
| IC t-stat (Newey-West, 10 lags) | -0.53 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0067 / -0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, best half-life | -0.10 |
| **Sharpe, net of 5 bps/side** | **-0.72** |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.44 |
| annual return, net of 5 bps | -3.72% |
| daily turnover | 23.5% |
| cost-model cost a year | 6.63% |
| long leg / short leg excess return a year | -0.39% / -0.16% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.04 | -0.05 | 0.01 | 0.04 | -0.13 | 0.02 | -0.03 | -0.08 | 0.03 | 0.04 | 0.05 | 0.07 | -0.01 | 0.04 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | 0.09 | -7.32% | 7.69% | 61.1% |
| 2 | -0.77 | 0.01 | -4.61% | 4.45% | 35.3% |
| 5 | -0.72 | -0.10 | -3.72% | 2.96% | 23.5% |
| 10 | -0.74 | -0.20 | -3.25% | 2.09% | 16.6% |
| 20 | -0.81 | -0.36 | -3.23% | 1.56% | 12.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.09 | 0.03 | 0.06 | -0.00 | -0.16 | -0.26 | -0.31 | -0.38 | -0.33 | -0.09 | -0.40 | -0.36 | -0.43 | -0.52 | -0.62 | -0.26 | -0.15 | 0.02 | -0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.24 | 0.47 | -0.16 |
| 2013 | -0.24 | 0.58 | -0.18 |
| 2014 | 0.12 | 0.31 | -0.27 |
| 2015 | -0.46 | -0.03 | -0.72 |
| 2016 | 1.09 | 2.06 | 1.27 |
| 2017 | 0.35 | 0.24 | -0.30 |
| 2018 | -0.29 | -2.28 | -2.81 |
| 2019 | -0.25 | -1.22 | -1.82 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.18 | -0.34 |

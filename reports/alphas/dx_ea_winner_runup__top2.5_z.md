# dx_ea_winner_runup__top2.5_z

Past winners around earnings: for the top `top`% by 12-month return, +1 in the 5 sessions before the expected release date, -1 in the 5 sessions from the release [top=2.5, z].

Family D, catalogue idea EA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0137 |
| IC information ratio, annualised | -1.82 |
| IC t-stat (Newey-West, 10 lags) | -1.17 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-0.20** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -1.12% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year | -1.19% / 0.87% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 5% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.23 | 0.15 | -0.03 | -0.13 | -0.52 | 0.06 | -0.25 | 0.07 | 0.13 | 0.15 | 0.18 | 0.24 | -0.14 | 0.35 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.26 | -0.96% | 0.60% | 4.8% |
| 2 | -0.20 | -0.05 | -1.12% | 0.58% | 4.6% |
| 5 | -0.25 | -0.11 | -1.32% | 0.51% | 4.0% |
| 10 | -0.23 | -0.09 | -1.18% | 0.48% | 3.8% |
| 20 | -0.23 | -0.09 | -1.14% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.37 | -1.02 | 0.20 | -2.11 | -2.41 | 1.13 | -0.01 | 1.35 | 2.19 | 2.57 | 2.83 | 1.74 | 0.59 | 1.59 | 1.10 | -0.66 | -0.13 | 0.10 | -0.15 | -0.70 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -6.66 | -0.98 | -1.12 |
| 2013 | -1.38 | -1.66 | -1.85 |
| 2014 | -2.62 | 0.91 | 0.80 |
| 2015 | 0.34 | 0.15 | 0.02 |
| 2016 | 3.59 | 1.19 | 1.07 |
| 2017 | -0.31 | -0.35 | -0.55 |
| 2018 | -3.56 | -0.45 | -0.65 |
| 2019 | 1.47 | -0.00 | -0.13 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.91 | -1.41 | -1.71 |

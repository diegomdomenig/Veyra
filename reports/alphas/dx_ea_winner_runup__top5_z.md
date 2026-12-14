# dx_ea_winner_runup__top5_z

Past winners around earnings: for the top `top`% by 12-month return, +1 in the 5 sessions before the expected release date, -1 in the 5 sessions from the release [top=5, z].

Family D, catalogue idea EA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, best half-life | -0.33 |
| **Sharpe, net of 5 bps/side** | **-0.54** |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -2.56% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year | -0.60% / -0.98% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 23% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | -0.20 | 0.11 | -0.02 | -0.13 | -0.59 | 0.04 | -0.26 | 0.04 | 0.13 | 0.17 | 0.21 | 0.22 | -0.15 | 0.40 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.28 | -3.05% | 2.20% | 17.5% |
| 2 | -0.55 | -0.24 | -3.00% | 1.43% | 11.4% |
| 5 | -0.60 | -0.34 | -3.03% | 1.07% | 8.5% |
| 10 | -0.56 | -0.33 | -2.73% | 0.87% | 6.9% |
| 20 | -0.54 | -0.33 | -2.56% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.09 | -0.91 | -0.60 | -0.28 | -0.16 | -0.12 | -0.25 | 0.16 | 0.14 | 0.80 | -0.30 | 0.11 | 0.12 | -0.03 | -0.47 | -0.41 | -0.64 | 0.13 | 0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.34 | -0.97 | -1.19 |
| 2013 | -0.09 | -0.87 | -1.14 |
| 2014 | -2.02 | -0.53 | -0.78 |
| 2015 | 0.30 | -0.21 | -0.38 |
| 2016 | 4.02 | 2.43 | 2.20 |
| 2017 | 0.28 | -1.57 | -1.79 |
| 2018 | -0.20 | -0.81 | -0.99 |
| 2019 | -2.70 | -0.30 | -0.50 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.14 | -0.52 |

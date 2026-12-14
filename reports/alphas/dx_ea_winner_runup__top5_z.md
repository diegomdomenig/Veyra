# dx_ea_winner_runup__top5_z

Past winners around earnings: for the top `top`% by 12-month return, +1 in the 5 sessions before the expected release date, -1 in the 5 sessions from the release [top=5, z].

Family D, catalogue idea EA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0271 / -2.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.46 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.58** |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -3.98% |
| daily turnover | 22.1% |
| cost-model cost a year | 7.60% |
| long leg / short leg excess return a year | -1.17% / 0.19% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.05 | -0.03 | 0.02 | 0.04 | -0.16 | 0.01 | -0.04 | -0.06 | 0.04 | 0.02 | 0.07 | 0.05 | -0.03 | 0.04 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.17 | -8.80% | 7.14% | 56.6% |
| 2 | -0.60 | -0.04 | -4.69% | 4.12% | 32.7% |
| 5 | -0.58 | -0.14 | -3.98% | 2.78% | 22.1% |
| 10 | -0.61 | -0.22 | -3.58% | 2.01% | 16.0% |
| 20 | -0.59 | -0.25 | -3.11% | 1.52% | 12.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.22 | -0.10 | -0.16 | -0.15 | -0.29 | -0.33 | -0.57 | -0.36 | -0.33 | 0.02 | -0.38 | -0.27 | -0.28 | -0.10 | -0.51 | -0.19 | -0.27 | -0.29 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.79 | -0.04 | -0.48 |
| 2013 | -0.05 | -0.31 | -0.91 |
| 2014 | -0.47 | 0.44 | -0.05 |
| 2015 | -0.71 | -0.12 | -0.54 |
| 2016 | 1.64 | 1.36 | 0.85 |
| 2017 | 0.00 | 0.22 | -0.14 |
| 2018 | 0.37 | -1.86 | -2.27 |
| 2019 | -1.16 | -0.54 | -0.95 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.18 | -0.41 |

# dx_ea_winner_runup__top2.5_z

Past winners around earnings: for the top `top`% by 12-month return, +1 in the 5 sessions before the expected release date, -1 in the 5 sessions from the release [top=2.5, z].

Family D, catalogue idea EA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0046 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, best half-life | -0.02 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -1.53 |
| annual return, net of 5 bps | -4.06% |
| daily turnover | 28.6% |
| cost-model cost a year | 13.79% |
| long leg / short leg excess return a year | -0.86% / 0.64% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 78% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.05 | -0.00 | 0.03 | -0.00 | -0.14 | 0.02 | -0.05 | -0.03 | 0.01 | 0.02 | 0.09 | 0.03 | -0.03 | 0.03 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.09 | -5.69% | 6.28% | 49.8% |
| 2 | -0.44 | -0.02 | -4.06% | 3.60% | 28.6% |
| 5 | -0.45 | -0.11 | -3.57% | 2.48% | 19.7% |
| 10 | -0.46 | -0.16 | -3.26% | 1.86% | 14.8% |
| 20 | -0.47 | -0.21 | -3.05% | 1.43% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.29 | -0.14 | -0.04 | -0.09 | 0.02 | -0.13 | -0.24 | -0.03 | -0.07 | 0.15 | -0.04 | 0.01 | -0.05 | 0.27 | -0.13 | -0.12 | -0.26 | -0.26 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.85 | -0.05 | -0.44 |
| 2013 | 0.24 | -0.38 | -0.99 |
| 2014 | -0.72 | 0.47 | -0.04 |
| 2015 | -0.44 | -0.13 | -0.44 |
| 2016 | 2.59 | 0.77 | 0.20 |
| 2017 | 0.13 | 0.36 | 0.02 |
| 2018 | -0.75 | -1.23 | -1.65 |
| 2019 | -0.58 | 0.08 | -0.26 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.11 | -0.22 |

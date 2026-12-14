# dx_ea_winner_runup

Past winners around earnings: for the top `top`% by 12-month return, +1 in the 5 sessions before the expected release date, -1 in the 5 sessions from the release [top=5, rank].

Family D, catalogue idea EA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0017 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.66 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0270 / -2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.44 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, best half-life | -0.13 |
| **Sharpe, net of 5 bps/side** | **-0.58** |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -4.03% |
| daily turnover | 23.1% |
| cost-model cost a year | 8.13% |
| long leg / short leg excess return a year | -1.40% / 0.49% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.05 | -0.03 | 0.02 | 0.05 | -0.13 | 0.01 | -0.03 | -0.06 | 0.03 | 0.01 | 0.06 | 0.04 | -0.03 | 0.03 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.16 | -8.69% | 7.09% | 56.3% |
| 2 | -0.65 | -0.07 | -5.08% | 4.26% | 33.8% |
| 5 | -0.58 | -0.13 | -4.03% | 2.91% | 23.1% |
| 10 | -0.62 | -0.22 | -3.72% | 2.11% | 16.8% |
| 20 | -0.63 | -0.29 | -3.39% | 1.60% | 12.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.17 | -0.21 | -0.09 | -0.14 | -0.16 | -0.29 | -0.34 | -0.57 | -0.38 | -0.34 | -0.01 | -0.40 | -0.26 | -0.25 | -0.10 | -0.51 | -0.20 | -0.29 | -0.29 | -0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.80 | 0.02 | -0.44 |
| 2013 | -0.05 | -0.21 | -0.82 |
| 2014 | -0.48 | 0.44 | -0.05 |
| 2015 | -0.72 | -0.02 | -0.45 |
| 2016 | 1.50 | 1.28 | 0.76 |
| 2017 | 0.01 | 0.25 | -0.12 |
| 2018 | 0.36 | -1.79 | -2.21 |
| 2019 | -1.16 | -0.71 | -1.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.19 | -0.44 |

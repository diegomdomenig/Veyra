# dx_ea_winner_runup__top10_z

Past winners around earnings: for the top `top`% by 12-month return, +1 in the 5 sessions before the expected release date, -1 in the 5 sessions from the release [top=10, z].

Family D, catalogue idea EA9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.45 |
| years with positive IC | 25% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, best half-life | -0.46 |
| **Sharpe, net of 5 bps/side** | **-0.76** |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -3.02% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year | -0.71% / -1.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 40% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.04 | -0.17 | 0.05 | -0.02 | -0.06 | -0.60 | 0.04 | -0.24 | -0.02 | 0.16 | 0.16 | 0.22 | 0.18 | -0.16 | 0.40 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.21 | -0.06 | -3.55% | 3.27% | 26.0% |
| 2 | -0.78 | -0.28 | -3.63% | 2.07% | 16.4% |
| 5 | -0.87 | -0.45 | -3.73% | 1.55% | 12.3% |
| 10 | -0.83 | -0.47 | -3.37% | 1.21% | 9.6% |
| 20 | -0.76 | -0.46 | -3.02% | 0.96% | 7.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | 0.10 | -0.11 | 0.36 | 0.28 | 0.13 | 0.32 | 0.16 | -0.04 | -0.03 | -0.14 | -0.46 | -0.37 | -0.29 | -0.48 | -0.73 | -0.17 | -0.37 | -0.15 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.13 | -0.40 | -0.73 |
| 2013 | -0.20 | -0.12 | -0.54 |
| 2014 | 0.14 | -1.11 | -1.48 |
| 2015 | -0.58 | -0.74 | -0.99 |
| 2016 | 1.45 | 3.05 | 2.72 |
| 2017 | -1.32 | -1.67 | -1.99 |
| 2018 | -0.09 | -2.19 | -2.45 |
| 2019 | -0.42 | 0.03 | -0.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | -0.31 | -0.39 |

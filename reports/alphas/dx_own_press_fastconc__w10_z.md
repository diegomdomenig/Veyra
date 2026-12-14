# dx_own_press_fastconc__w10_z

Holder pressure, holders weighted by Herfindahl x turnover percentiles: leave-one-out 10-session book return of active 13F holders; orthogonalised [w=10, z].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.51 |
| Sharpe, gross, best half-life | 1.22 |
| **Sharpe, net of 5 bps/side** | **0.59** |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.31 |
| annual return, net of 5 bps | 1.28% |
| daily turnover | 8.9% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year | 1.42% / 1.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.02 | 0.02 | 0.02 | -0.01 | 0.11 | 0.13 | 0.06 | -0.02 | -0.04 | -0.05 | -0.11 | -0.08 | 0.01 | 0.05 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 1.51 | -2.53% | 5.70% | 45.3% |
| 2 | -0.17 | 1.19 | -0.39% | 2.77% | 22.0% |
| 5 | 0.13 | 1.16 | 0.29% | 1.98% | 15.7% |
| 10 | 0.40 | 1.21 | 0.87% | 1.50% | 11.9% |
| 20 | 0.59 | 1.22 | 1.28% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.29 | 0.18 | 0.10 | 0.15 | 0.10 | 0.07 | 0.12 | 0.20 | 0.24 | 0.18 | 0.23 | 0.26 | 0.32 | 0.24 | 0.23 | 0.17 | 0.17 | 0.19 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.15 | 2.20 | 1.39 |
| 2013 | 0.24 | 1.00 | 0.22 |
| 2014 | 1.02 | 1.79 | 1.18 |
| 2015 | 1.23 | 0.76 | 0.15 |
| 2016 | 0.21 | 1.23 | 0.68 |
| 2017 | -0.16 | 0.58 | -0.06 |
| 2018 | 0.57 | 1.69 | 1.11 |
| 2019 | 0.47 | 0.78 | 0.15 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.57 | 0.38 |

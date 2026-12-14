# dx_benchmark_intensity__n4_z

Minus the 4-quarter change in the share held by quasi-indexers (13F filers with more than 1,000 positions) [n=4, z].

Family D, catalogue idea O17; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, best half-life | 0.24 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 0.22% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.06 | -0.05 | 0.09 | -0.07 | -0.11 | -0.33 | -0.02 | -0.15 | 0.06 | 0.10 | 0.13 | 0.04 | 0.19 | -0.09 | 0.16 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.19 | -0.35% | 0.41% | 3.3% |
| 2 | -0.16 | 0.23 | -0.26% | 0.38% | 3.0% |
| 5 | -0.13 | 0.24 | -0.21% | 0.36% | 2.8% |
| 10 | -0.14 | 0.23 | -0.22% | 0.33% | 2.7% |
| 20 | -0.20 | 0.15 | -0.32% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.06 | -0.05 | -0.04 | -0.03 | -0.04 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.06 | -0.05 | -0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.32 | 2.22 | 1.85 |
| 2013 | -0.32 | -1.36 | -1.73 |
| 2014 | 0.02 | -0.02 | -0.42 |
| 2015 | -0.49 | -0.99 | -1.36 |
| 2016 | 0.05 | 0.66 | 0.31 |
| 2017 | -0.18 | -1.70 | -2.13 |
| 2018 | -0.00 | 0.77 | 0.39 |
| 2019 | 0.13 | 1.94 | 1.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.00 | 0.05 |

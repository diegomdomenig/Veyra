# dx_own_press_neg__w10_z

Holder pressure from losing holders only: leave-one-out 10-session return of the books of the stock's active 13F holders whose book fell, over all holders' ownership; orthogonalised to own and SIC2 returns [w=10, z].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, best half-life | 0.69 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 7.4% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year | 0.44% / 1.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | -0.27 | 0.14 | -0.02 | -0.12 | -0.13 | 0.14 | -0.10 | 0.07 | 0.15 | 0.02 | 0.16 | 0.06 | -0.12 | 0.16 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.24 | 1.02 | -5.58% | 7.88% | 62.5% |
| 2 | -0.57 | 0.86 | -1.40% | 3.28% | 26.0% |
| 5 | -0.12 | 0.82 | -0.30% | 2.03% | 16.1% |
| 10 | 0.07 | 0.76 | 0.16% | 1.38% | 10.9% |
| 20 | 0.17 | 0.69 | 0.39% | 0.93% | 7.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.15 | 0.06 | 0.06 | 0.12 | -0.06 | -0.13 | -0.08 | 0.01 | 0.06 | 0.02 | 0.16 | 0.12 | 0.15 | 0.15 | 0.05 | 0.07 | -0.01 | 0.14 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.12 | 0.62 | -0.03 |
| 2013 | 0.23 | 0.44 | -0.25 |
| 2014 | 0.52 | 1.60 | 1.06 |
| 2015 | 0.85 | 0.25 | -0.33 |
| 2016 | -0.03 | 0.86 | 0.45 |
| 2017 | -0.29 | 0.40 | -0.06 |
| 2018 | 0.27 | 0.92 | 0.42 |
| 2019 | 0.35 | 0.35 | -0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.37 | 0.11 |

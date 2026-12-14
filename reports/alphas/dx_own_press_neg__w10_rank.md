# dx_own_press_neg__w10_rank

Holder pressure from losing holders only: leave-one-out 10-session return of the books of the stock's active 13F holders whose book fell, over all holders' ownership; orthogonalised to own and SIC2 returns [w=10, rank].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.08 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, best half-life | 0.81 |
| **Sharpe, net of 5 bps/side** | **0.10** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.19% |
| daily turnover | 8.6% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year | 0.93% / 0.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | -0.20 | 0.10 | -0.02 | -0.14 | -0.11 | 0.14 | -0.10 | 0.07 | 0.17 | 0.00 | 0.09 | 0.04 | -0.11 | 0.13 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.32 | 1.08 | -6.42% | 8.26% | 65.5% |
| 2 | -1.00 | 0.98 | -1.96% | 3.63% | 28.8% |
| 5 | -0.36 | 0.95 | -0.70% | 2.30% | 18.2% |
| 10 | -0.08 | 0.88 | -0.16% | 1.58% | 12.6% |
| 20 | 0.10 | 0.81 | 0.19% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.25 | 0.17 | 0.14 | 0.23 | 0.06 | -0.01 | 0.05 | 0.16 | 0.23 | 0.18 | 0.29 | 0.23 | 0.22 | 0.18 | 0.28 | 0.22 | 0.02 | 0.21 | 0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.30 | 0.27 | -0.55 |
| 2013 | 0.25 | 0.44 | -0.47 |
| 2014 | 0.65 | 1.61 | 0.89 |
| 2015 | 1.10 | 0.70 | -0.08 |
| 2016 | -0.02 | 0.96 | 0.45 |
| 2017 | -0.20 | 0.87 | 0.15 |
| 2018 | 0.51 | 1.46 | 0.76 |
| 2019 | 0.37 | 0.02 | -0.67 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.44 | 0.37 |

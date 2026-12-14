# dx_own_press_neg__w21_z

Holder pressure from losing holders only: leave-one-out 21-session return of the books of the stock's active 13F holders whose book fell, over all holders' ownership; orthogonalised to own and SIC2 returns [w=21, z].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 6.0% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year | 0.06% / 1.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | -0.23 | 0.13 | -0.01 | -0.11 | -0.06 | 0.14 | -0.08 | 0.06 | 0.11 | -0.04 | 0.12 | -0.00 | -0.06 | 0.12 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.55 | 0.91 | -3.92% | 5.97% | 47.4% |
| 2 | -0.32 | 0.77 | -0.79% | 2.43% | 19.3% |
| 5 | -0.06 | 0.67 | -0.15% | 1.52% | 12.1% |
| 10 | 0.05 | 0.61 | 0.11% | 1.07% | 8.5% |
| 20 | 0.12 | 0.56 | 0.28% | 0.75% | 6.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.22 | 0.13 | 0.12 | 0.05 | 0.01 | 0.01 | 0.09 | 0.08 | 0.10 | 0.11 | 0.13 | 0.05 | 0.15 | 0.14 | 0.14 | 0.06 | 0.06 | 0.04 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.07 | 1.16 | 0.65 |
| 2013 | 0.69 | 0.54 | -0.00 |
| 2014 | 0.76 | 1.25 | 0.78 |
| 2015 | 0.14 | -0.88 | -1.38 |
| 2016 | 0.02 | 0.47 | 0.10 |
| 2017 | -0.40 | 0.58 | 0.18 |
| 2018 | 0.55 | 0.88 | 0.46 |
| 2019 | 0.26 | 0.51 | 0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.35 | 0.10 |

# dx_own_press_neg

Holder pressure from losing holders only: leave-one-out 21-session return of the books of the stock's active 13F holders whose book fell, over all holders' ownership; orthogonalised to own and SIC2 returns [w=21, rank].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, best half-life | 0.60 |
| **Sharpe, net of 5 bps/side** | **0.01** |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 6.8% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year | 0.59% / 0.53% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | -0.16 | 0.09 | -0.00 | -0.13 | -0.06 | 0.14 | -0.09 | 0.06 | 0.13 | -0.06 | 0.06 | -0.02 | -0.05 | 0.10 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.28 | 1.11 | -4.53% | 6.47% | 51.4% |
| 2 | -0.63 | 0.85 | -1.26% | 2.72% | 21.6% |
| 5 | -0.27 | 0.73 | -0.53% | 1.71% | 13.6% |
| 10 | -0.11 | 0.65 | -0.21% | 1.20% | 9.6% |
| 20 | 0.01 | 0.60 | 0.02% | 0.85% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.38 | 0.25 | 0.26 | 0.21 | 0.14 | 0.11 | 0.25 | 0.22 | 0.23 | 0.26 | 0.27 | 0.20 | 0.26 | 0.21 | 0.18 | 0.14 | 0.10 | 0.12 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.22 | 0.61 | -0.04 |
| 2013 | 0.75 | -0.16 | -0.93 |
| 2014 | 1.00 | 1.58 | 0.94 |
| 2015 | 0.19 | -0.96 | -1.60 |
| 2016 | 0.07 | 0.91 | 0.45 |
| 2017 | -0.06 | 1.33 | 0.73 |
| 2018 | 0.84 | 1.09 | 0.52 |
| 2019 | 0.41 | 0.21 | -0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.53 | 0.38 |

# dx_reserve_release__q4_z

Reserve builds: change over q quarters of allowance for doubtful accounts / gross receivables plus warranty accrual / TTM revenue (whichever the firm reports); positive for builds, negative for releases [q=4, z].

Family D, catalogue idea FN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.09 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | 0.20 |
| **Sharpe, net of 5 bps/side** | **-0.06** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | -0.26% / 0.72% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 52% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | 0.08 | -0.04 | 0.07 | -0.00 | -0.04 | -0.01 | -0.09 | -0.05 | -0.00 | 0.01 | -0.07 | -0.01 | -0.01 | 0.04 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | -0.08 | -0.91% | 0.47% | 3.8% |
| 2 | -0.18 | 0.11 | -0.39% | 0.37% | 3.0% |
| 5 | -0.15 | 0.13 | -0.32% | 0.35% | 2.8% |
| 10 | -0.11 | 0.16 | -0.24% | 0.33% | 2.6% |
| 20 | -0.06 | 0.20 | -0.12% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.12 | -0.10 | -0.11 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.10 | -0.09 | -0.09 | -0.09 | -0.07 | -0.07 | -0.08 | -0.08 | -0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.39 | -0.00 | -0.26 |
| 2013 | 0.03 | 0.71 | 0.46 |
| 2014 | 0.53 | 0.42 | 0.17 |
| 2015 | -0.20 | -0.25 | -0.54 |
| 2016 | -0.53 | -0.23 | -0.49 |
| 2017 | -0.44 | -0.84 | -1.10 |
| 2018 | -0.03 | 0.47 | 0.23 |
| 2019 | 0.13 | 1.14 | 0.90 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.08 | -0.20 |

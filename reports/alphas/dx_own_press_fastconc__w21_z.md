# dx_own_press_fastconc__w21_z

Holder pressure, holders weighted by Herfindahl x turnover percentiles: leave-one-out 21-session book return of active 13F holders; orthogonalised [w=21, z].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 3.84 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.49 |
| Sharpe, gross, best half-life | 1.08 |
| **Sharpe, net of 5 bps/side** | **0.59** |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.25% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year | 1.30% / 0.99% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.00 | 0.02 | 0.02 | -0.01 | 0.11 | 0.11 | 0.05 | -0.02 | -0.03 | -0.09 | -0.11 | -0.10 | 0.02 | 0.05 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 1.49 | -1.00% | 4.06% | 32.2% |
| 2 | 0.31 | 1.28 | 0.68% | 1.85% | 14.7% |
| 5 | 0.51 | 1.24 | 1.09% | 1.31% | 10.4% |
| 10 | 0.59 | 1.19 | 1.25% | 1.02% | 8.1% |
| 20 | 0.59 | 1.08 | 1.25% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.36 | 0.30 | 0.28 | 0.24 | 0.18 | 0.15 | 0.20 | 0.23 | 0.19 | 0.17 | 0.16 | 0.17 | 0.23 | 0.21 | 0.19 | 0.13 | 0.11 | 0.08 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.50 | 1.62 | 0.95 |
| 2013 | 0.68 | 0.95 | 0.36 |
| 2014 | 0.93 | 1.27 | 0.78 |
| 2015 | 0.20 | -0.12 | -0.60 |
| 2016 | 0.27 | 1.39 | 0.97 |
| 2017 | -0.22 | 1.19 | 0.70 |
| 2018 | 0.66 | 1.70 | 1.24 |
| 2019 | 0.42 | 0.78 | 0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.44 | 0.48 |

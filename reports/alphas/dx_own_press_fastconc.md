# dx_own_press_fastconc

Holder pressure, holders weighted by Herfindahl x turnover percentiles: leave-one-out 21-session book return of active 13F holders; orthogonalised [w=21, rank].

Family D, catalogue idea O2; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 3.71 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | 1.61 |
| Sharpe, gross, best half-life | 1.32 |
| **Sharpe, net of 5 bps/side** | **0.61** |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.43 |
| annual return, net of 5 bps | 1.09% |
| daily turnover | 8.1% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year | 1.42% / 0.94% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 91% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | -0.00 | 0.01 | 0.02 | -0.02 | 0.05 | 0.13 | 0.01 | -0.02 | -0.00 | -0.05 | -0.07 | -0.07 | 0.02 | 0.03 | 0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 1.61 | -1.28% | 3.95% | 31.3% |
| 2 | 0.30 | 1.46 | 0.53% | 1.82% | 14.4% |
| 5 | 0.53 | 1.40 | 0.94% | 1.30% | 10.3% |
| 10 | 0.61 | 1.32 | 1.09% | 1.02% | 8.1% |
| 20 | 0.61 | 1.19 | 1.09% | 0.80% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.39 | 0.32 | 0.29 | 0.27 | 0.24 | 0.19 | 0.22 | 0.25 | 0.20 | 0.19 | 0.18 | 0.17 | 0.24 | 0.23 | 0.22 | 0.13 | 0.13 | 0.10 | 0.06 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.63 | 2.81 | 1.94 |
| 2013 | 0.75 | 1.80 | 0.89 |
| 2014 | 0.86 | 2.42 | 1.65 |
| 2015 | 0.18 | -0.38 | -1.10 |
| 2016 | 0.19 | 1.57 | 0.98 |
| 2017 | -0.15 | 1.00 | 0.25 |
| 2018 | 0.71 | 1.91 | 1.27 |
| 2019 | 0.38 | 0.08 | -0.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.43 | 0.52 |

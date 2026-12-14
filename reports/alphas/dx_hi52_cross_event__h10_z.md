# dx_hi52_cross_event__h10_z

Held H sessions after a first cross of the 52-week high or low on 1.5x volume (both long; Huddart, Lang & Yetman 2009) [H=10, z].

Family D, catalogue idea P4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.21 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.67 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year | 0.85% / 0.24% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 97% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.20 | -0.10 | 0.08 | -0.01 | -0.08 | 0.08 | 0.09 | 0.09 | 0.28 | 0.03 | -0.08 | -0.03 | -0.04 | 0.03 | 0.13 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.44 | -2.35% | 3.52% | 27.9% |
| 2 | -0.44 | 0.44 | -1.21% | 2.19% | 17.4% |
| 5 | -0.23 | 0.58 | -0.52% | 1.57% | 12.4% |
| 10 | -0.09 | 0.64 | -0.16% | 1.10% | 8.7% |
| 20 | 0.05 | 0.67 | 0.09% | 0.75% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.12 | -0.04 | 0.05 | 0.14 | 0.15 | 0.07 | 0.07 | 0.02 | -0.07 | 0.03 | 0.10 | 0.15 | 0.17 | 0.14 | 0.14 | 0.19 | 0.24 | 0.19 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.01 | 0.11 | -0.42 |
| 2013 | 0.22 | 0.90 | 0.26 |
| 2014 | 0.92 | 1.69 | 1.04 |
| 2015 | 0.54 | 1.41 | 0.83 |
| 2016 | -0.54 | -0.85 | -1.50 |
| 2017 | -0.73 | 0.13 | -0.61 |
| 2018 | -0.15 | -0.30 | -0.93 |
| 2019 | 0.04 | 2.24 | 1.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.15 | -0.34 |

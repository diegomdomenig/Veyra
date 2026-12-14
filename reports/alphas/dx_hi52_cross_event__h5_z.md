# dx_hi52_cross_event__h5_z

Held H sessions after a first cross of the 52-week high or low on 1.5x volume (both long; Huddart, Lang & Yetman 2009) [H=5, z].

Family D, catalogue idea P4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.64 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.65 |
| **Sharpe, net of 5 bps/side** | **0.04** |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year | 0.81% / 0.21% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 72% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.20 | -0.10 | 0.08 | -0.01 | -0.08 | 0.07 | 0.08 | 0.08 | 0.25 | 0.03 | -0.08 | -0.02 | -0.03 | 0.04 | 0.12 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.35 | -4.20% | 5.29% | 42.0% |
| 2 | -0.79 | 0.18 | -2.42% | 2.74% | 21.7% |
| 5 | -0.40 | 0.46 | -0.90% | 1.68% | 13.4% |
| 10 | -0.14 | 0.59 | -0.26% | 1.09% | 8.6% |
| 20 | 0.04 | 0.65 | 0.07% | 0.72% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.04 | -0.05 | 0.19 | 0.37 | 0.30 | 0.15 | 0.08 | 0.14 | 0.04 | 0.16 | 0.16 | 0.17 | 0.18 | 0.07 | 0.31 | 0.27 | 0.28 | 0.15 | 0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.22 | -0.18 | -0.70 |
| 2013 | 0.00 | 1.23 | 0.59 |
| 2014 | -0.03 | 1.73 | 1.04 |
| 2015 | 0.28 | 0.96 | 0.39 |
| 2016 | 0.00 | -1.09 | -1.70 |
| 2017 | -0.79 | 0.34 | -0.41 |
| 2018 | -0.32 | 0.08 | -0.55 |
| 2019 | -0.06 | 2.16 | 1.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.08 | -0.49 |

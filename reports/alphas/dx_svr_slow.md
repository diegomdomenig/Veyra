# dx_svr_slow

Minus the 63-session mean of FINRA SVR, residual on the mean TRF share of volume (persistent level of short-sale flow) [w=63, rank].

Family D, catalogue idea S1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, best half-life | 1.16 |
| **Sharpe, net of 5 bps/side** | **0.77** |
| Sharpe, net, traded one session later | 0.79 |
| Sharpe, net of the cost model ($100M) | 0.72 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.35% |
| long leg / short leg excess return a year | 0.99% / 0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | 0.01 | 0.07 | -0.04 | -0.09 | 0.22 | -0.10 | 0.15 | 0.05 | -0.13 | 0.03 | -0.04 | 0.10 | 0.03 | 0.12 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 1.19 | 0.79% | 0.59% | 4.6% |
| 2 | 0.70 | 1.18 | 0.95% | 0.40% | 3.2% |
| 5 | 0.71 | 1.15 | 0.96% | 0.35% | 2.7% |
| 10 | 0.73 | 1.14 | 0.98% | 0.31% | 2.5% |
| 20 | 0.77 | 1.16 | 1.04% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.18 | 0.18 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.17 | 0.16 | 0.16 | 0.15 | 0.15 | 0.14 | 0.13 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.40 | 1.68 | 1.25 |
| 2013 | 0.29 | 0.61 | 0.17 |
| 2014 | 0.63 | 2.30 | 1.89 |
| 2015 | 0.23 | 1.72 | 1.31 |
| 2016 | 0.39 | 0.60 | 0.28 |
| 2017 | 0.22 | 2.78 | 2.38 |
| 2018 | -0.44 | -0.60 | -0.97 |
| 2019 | -0.19 | 0.65 | 0.25 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.35 | 0.31 |

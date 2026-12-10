# mom_id_12m.barra

12-1 month sum of intraday returns.

Family C, catalogue idea C16; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.09 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, best half-life | 0.74 |
| **Sharpe, net of 5 bps/side** | **0.24** |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 4.4% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | 0.84% / 0.30% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | -0.18 | 0.02 | -0.03 | -0.00 | 0.05 | 0.01 | 0.14 | -0.07 | 0.07 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.82 | -0.24% | 1.32% | 10.5% |
| 2 | 0.18 | 0.78 | 0.29% | 0.72% | 5.8% |
| 5 | 0.22 | 0.76 | 0.36% | 0.62% | 4.9% |
| 10 | 0.24 | 0.75 | 0.38% | 0.58% | 4.6% |
| 20 | 0.24 | 0.74 | 0.38% | 0.56% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.24 | 0.23 | 0.24 | 0.25 | 0.24 | 0.24 | 0.25 | 0.25 | 0.22 | 0.21 | 0.21 | 0.22 | 0.23 | 0.23 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 0.96 | 0.47 |
| 2013 | 0.14 | 1.35 | 0.82 |
| 2014 | -0.29 | -0.83 | -1.33 |
| 2015 | 0.40 | 1.18 | 0.64 |
| 2016 | -0.16 | 1.55 | 1.07 |
| 2017 | 0.01 | 1.08 | 0.53 |
| 2018 | 0.94 | 0.62 | 0.15 |
| 2019 | 0.57 | 0.16 | -0.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.29 | 0.17 |

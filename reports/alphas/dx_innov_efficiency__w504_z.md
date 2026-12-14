# dx_innov_efficiency__w504_z

Innovation efficiency: patent grants over the last w sessions (annualised) per $M of R&D capital (5 years of TTM R&D, 20% a year depreciation) [w=504, z].

Family D, catalogue idea PT1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, best half-life | 0.07 |
| **Sharpe, net of 5 bps/side** | **-0.16** |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 1.01% / -0.85% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.00 | -0.11 | 0.01 | -0.06 | 0.01 | -0.08 | 0.02 | -0.09 | 0.04 | 0.04 | 0.07 | 0.12 | 0.04 | -0.05 | 0.04 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.07 | -0.39% | 0.30% | 2.4% |
| 2 | -0.27 | -0.05 | -0.62% | 0.26% | 2.0% |
| 5 | -0.28 | -0.06 | -0.64% | 0.25% | 2.0% |
| 10 | -0.27 | -0.06 | -0.63% | 0.25% | 1.9% |
| 20 | -0.27 | -0.05 | -0.61% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.15 | 0.16 | 0.17 | 0.18 | 0.18 | 0.16 | 0.16 | 0.17 | 0.16 | 0.16 | 0.16 | 0.17 | 0.16 | 0.17 | 0.18 | 0.19 | 0.19 | 0.18 | 0.18 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.01 | -0.68 | -0.92 |
| 2013 | 0.28 | 0.48 | 0.24 |
| 2014 | 0.27 | -1.06 | -1.30 |
| 2015 | -0.02 | -0.51 | -0.73 |
| 2016 | 0.28 | 0.43 | 0.24 |
| 2017 | 0.41 | 1.00 | 0.77 |
| 2018 | 0.02 | -0.35 | -0.57 |
| 2019 | 0.13 | 1.40 | 1.14 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.45 | -0.08 |

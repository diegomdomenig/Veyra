# dx_innov_efficiency__w504_rank

Innovation efficiency: patent grants over the last w sessions (annualised) per $M of R&D capital (5 years of TTM R&D, 20% a year depreciation) [w=504, rank].

Family D, catalogue idea PT1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, best half-life | 0.55 |
| **Sharpe, net of 5 bps/side** | **0.30** |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | 1.87% / -0.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.06 | -0.02 | -0.09 | 0.11 | -0.03 | 0.03 | -0.03 | -0.00 | -0.01 | 0.01 | 0.04 | -0.06 | -0.02 | 0.03 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.30 | 0.55 | 0.63% | 0.29% | 2.3% |
| 2 | 0.25 | 0.49 | 0.52% | 0.25% | 2.0% |
| 5 | 0.25 | 0.48 | 0.51% | 0.24% | 1.9% |
| 10 | 0.25 | 0.48 | 0.51% | 0.24% | 1.9% |
| 20 | 0.25 | 0.48 | 0.52% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.14 | 0.14 | 0.15 | 0.15 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.14 | 0.15 | 0.15 | 0.14 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.32 | -0.34 | -0.60 |
| 2013 | 0.13 | 0.13 | -0.13 |
| 2014 | 0.12 | 0.11 | -0.14 |
| 2015 | -0.23 | 0.05 | -0.19 |
| 2016 | 0.64 | 1.00 | 0.78 |
| 2017 | 0.59 | 0.39 | 0.10 |
| 2018 | 0.10 | 1.51 | 1.27 |
| 2019 | 0.15 | 1.62 | 1.32 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.32 | 0.06 |

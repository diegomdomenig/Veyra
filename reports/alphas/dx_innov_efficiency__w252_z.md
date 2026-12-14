# dx_innov_efficiency__w252_z

Innovation efficiency: patent grants over the last w sessions (annualised) per $M of R&D capital (5 years of TTM R&D, 20% a year depreciation) [w=252, z].

Family D, catalogue idea PT1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, best half-life | -0.14 |
| **Sharpe, net of 5 bps/side** | **-0.38** |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | 0.47% / -0.82% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.01 | -0.10 | -0.00 | -0.06 | 0.03 | -0.09 | 0.03 | -0.10 | 0.03 | 0.03 | 0.06 | 0.12 | 0.03 | -0.04 | 0.04 | -0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | -0.14 | -0.94% | 0.34% | 2.7% |
| 2 | -0.48 | -0.26 | -1.15% | 0.27% | 2.2% |
| 5 | -0.50 | -0.28 | -1.18% | 0.26% | 2.1% |
| 10 | -0.49 | -0.28 | -1.16% | 0.25% | 2.0% |
| 20 | -0.46 | -0.25 | -1.09% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.10 | 0.10 | 0.11 | 0.12 | 0.11 | 0.09 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.10 | 0.10 | 0.10 | 0.11 | 0.12 | 0.12 | 0.11 | 0.11 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.06 | -0.64 | -0.89 |
| 2013 | 0.14 | 0.17 | -0.07 |
| 2014 | 0.41 | -1.15 | -1.40 |
| 2015 | -0.19 | -0.74 | -0.97 |
| 2016 | 0.11 | 0.05 | -0.15 |
| 2017 | 0.24 | 0.46 | 0.22 |
| 2018 | -0.04 | -0.46 | -0.69 |
| 2019 | 0.17 | 1.40 | 1.12 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.42 | -0.12 |

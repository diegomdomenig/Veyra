# dx_geo_segment_mom__w10_z

Foreign-market momentum where the firm sells: sum over the 10-K geographic revenue mix (hand-mapped members) of share x the country/region ETF's return in excess of SPY over the last w sessions (merged with L2 foreign_ops_leadlag) [w=10, z].

Family D, catalogue idea SG1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 2.18 |
| IC t-stat (Newey-West, 10 lags) | 5.98 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.72 |
| Sharpe, gross, best half-life | 0.82 |
| **Sharpe, net of 5 bps/side** | **0.18** |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 9.1% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year | 1.56% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.06 | -0.03 | -0.00 | 0.01 | 0.12 | 0.05 | -0.01 | 0.02 | -0.03 | -0.03 | -0.07 | -0.03 | 0.05 | 0.03 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 1.72 | -2.01% | 5.60% | 44.4% |
| 2 | -0.00 | 1.36 | -0.01% | 2.63% | 20.9% |
| 5 | 0.01 | 1.02 | 0.01% | 1.90% | 15.1% |
| 10 | 0.01 | 0.81 | 0.03% | 1.47% | 11.7% |
| 20 | 0.18 | 0.82 | 0.40% | 1.14% | 9.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.61 | 0.48 | 0.39 | 0.37 | 0.31 | 0.30 | 0.25 | 0.23 | 0.20 | 0.17 | 0.13 | 0.17 | 0.26 | 0.15 | 0.05 | 0.04 | 0.07 | 0.10 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.01 | 0.82 | 0.12 |
| 2013 | 0.48 | 1.36 | 0.83 |
| 2014 | 0.99 | 1.65 | 1.00 |
| 2015 | 0.79 | 2.00 | 1.42 |
| 2016 | 0.72 | 0.72 | 0.05 |
| 2017 | 0.63 | 0.25 | -0.54 |
| 2018 | 1.25 | 1.07 | 0.46 |
| 2019 | 1.24 | -1.12 | -1.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 1.01 | 0.57 |

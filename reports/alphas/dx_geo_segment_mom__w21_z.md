# dx_geo_segment_mom__w21_z

Foreign-market momentum where the firm sells: sum over the 10-K geographic revenue mix (hand-mapped members) of share x the country/region ETF's return in excess of SPY over the last w sessions (merged with L2 foreign_ops_leadlag) [w=21, z].

Family D, catalogue idea SG1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 1.65 |
| IC t-stat (Newey-West, 10 lags) | 4.48 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, best half-life | 0.60 |
| **Sharpe, net of 5 bps/side** | **0.12** |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year | 1.56% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.05 | -0.03 | 0.02 | 0.00 | 0.14 | 0.02 | 0.02 | 0.03 | -0.04 | -0.04 | -0.07 | -0.02 | 0.06 | 0.03 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 1.22 | -1.28% | 3.71% | 29.4% |
| 2 | -0.14 | 0.77 | -0.29% | 1.68% | 13.3% |
| 5 | -0.04 | 0.64 | -0.09% | 1.21% | 9.6% |
| 10 | 0.02 | 0.58 | 0.05% | 0.98% | 7.8% |
| 20 | 0.12 | 0.60 | 0.27% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.39 | 0.35 | 0.38 | 0.30 | 0.26 | 0.30 | 0.31 | 0.26 | 0.21 | 0.24 | 0.22 | 0.21 | 0.24 | 0.18 | 0.23 | 0.18 | 0.11 | 0.17 | 0.17 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.08 | 0.34 | -0.21 |
| 2013 | 0.24 | 1.18 | 0.74 |
| 2014 | 0.89 | 2.04 | 1.56 |
| 2015 | 0.79 | 1.51 | 1.06 |
| 2016 | 0.66 | 0.60 | 0.14 |
| 2017 | 0.55 | -0.25 | -0.83 |
| 2018 | 0.92 | 1.05 | 0.57 |
| 2019 | 0.82 | -1.29 | -1.73 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.90 | 0.32 |

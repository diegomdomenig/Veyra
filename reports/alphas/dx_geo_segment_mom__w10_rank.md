# dx_geo_segment_mom__w10_rank

Foreign-market momentum where the firm sells: sum over the 10-K geographic revenue mix (hand-mapped members) of share x the country/region ETF's return in excess of SPY over the last w sessions (merged with L2 foreign_ops_leadlag) [w=10, rank].

Family D, catalogue idea SG1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0087 |
| IC information ratio, annualised | 2.43 |
| IC t-stat (Newey-West, 10 lags) | 6.52 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 2.01 |
| Sharpe, gross, best half-life | 1.04 |
| **Sharpe, net of 5 bps/side** | **0.30** |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.59% |
| daily turnover | 9.6% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year | 1.72% / 0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.08 | -0.05 | -0.01 | 0.03 | 0.15 | 0.04 | 0.03 | 0.00 | -0.03 | -0.05 | -0.09 | -0.06 | 0.07 | 0.04 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | 2.01 | -1.95% | 5.48% | 43.5% |
| 2 | 0.06 | 1.70 | 0.11% | 2.73% | 21.7% |
| 5 | 0.06 | 1.28 | 0.12% | 2.00% | 15.9% |
| 10 | 0.07 | 1.02 | 0.12% | 1.56% | 12.3% |
| 20 | 0.30 | 1.04 | 0.59% | 1.21% | 9.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.87 | 0.65 | 0.48 | 0.45 | 0.42 | 0.35 | 0.30 | 0.24 | 0.28 | 0.25 | 0.23 | 0.21 | 0.21 | 0.28 | 0.16 | 0.04 | 0.04 | 0.10 | 0.17 | 0.07 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.02 | 1.09 | 0.30 |
| 2013 | 0.50 | 1.44 | 0.81 |
| 2014 | 0.96 | 1.86 | 1.11 |
| 2015 | 0.83 | 2.39 | 1.68 |
| 2016 | 0.90 | 0.65 | -0.14 |
| 2017 | 0.92 | 0.27 | -0.59 |
| 2018 | 1.35 | 1.49 | 0.74 |
| 2019 | 1.50 | -0.50 | -1.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 1.19 | 0.60 |

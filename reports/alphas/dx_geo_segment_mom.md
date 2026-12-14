# dx_geo_segment_mom

Foreign-market momentum where the firm sells: sum over the 10-K geographic revenue mix (hand-mapped members) of share x the country/region ETF's return in excess of SPY over the last w sessions (merged with L2 foreign_ops_leadlag) [w=21, rank].

Family D, catalogue idea SG1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.76 |
| IC t-stat (Newey-West, 10 lags) | 4.58 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 1.35 |
| Sharpe, gross, best half-life | 0.72 |
| **Sharpe, net of 5 bps/side** | **0.17** |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year | 1.68% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.06 | -0.03 | 0.01 | 0.01 | 0.15 | 0.02 | 0.03 | 0.02 | -0.04 | -0.06 | -0.09 | -0.05 | 0.07 | 0.04 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 1.35 | -1.37% | 3.64% | 28.9% |
| 2 | -0.17 | 0.90 | -0.32% | 1.73% | 13.7% |
| 5 | -0.04 | 0.75 | -0.08% | 1.25% | 9.9% |
| 10 | 0.05 | 0.70 | 0.09% | 1.01% | 8.0% |
| 20 | 0.17 | 0.72 | 0.33% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.41 | 0.37 | 0.42 | 0.34 | 0.33 | 0.34 | 0.34 | 0.34 | 0.29 | 0.29 | 0.26 | 0.23 | 0.23 | 0.18 | 0.23 | 0.18 | 0.14 | 0.21 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.18 | 0.50 | -0.10 |
| 2013 | 0.35 | 1.13 | 0.63 |
| 2014 | 0.85 | 2.08 | 1.53 |
| 2015 | 0.93 | 1.68 | 1.14 |
| 2016 | 0.66 | 0.52 | -0.02 |
| 2017 | 0.65 | 0.09 | -0.54 |
| 2018 | 0.95 | 1.25 | 0.67 |
| 2019 | 0.97 | -0.95 | -1.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.99 | 0.30 |

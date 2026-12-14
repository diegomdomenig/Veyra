# dx_geo_segment_mom__w42_z

Foreign-market momentum where the firm sells: sum over the 10-K geographic revenue mix (hand-mapped members) of share x the country/region ETF's return in excess of SPY over the last w sessions (merged with L2 foreign_ops_leadlag) [w=42, z].

Family D, catalogue idea SG1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 3.89 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, best half-life | 0.67 |
| **Sharpe, net of 5 bps/side** | **0.28** |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.18 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year | 1.32% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 44% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.04 | -0.05 | 0.03 | 0.03 | 0.18 | 0.03 | 0.03 | 0.04 | -0.05 | -0.06 | -0.07 | -0.01 | 0.10 | 0.05 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.77 | -1.12% | 2.61% | 20.7% |
| 2 | -0.05 | 0.60 | -0.11% | 1.16% | 9.2% |
| 5 | 0.09 | 0.59 | 0.20% | 0.84% | 6.7% |
| 10 | 0.18 | 0.62 | 0.40% | 0.69% | 5.5% |
| 20 | 0.28 | 0.67 | 0.61% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.39 | 0.39 | 0.42 | 0.41 | 0.38 | 0.36 | 0.38 | 0.37 | 0.38 | 0.38 | 0.35 | 0.37 | 0.36 | 0.38 | 0.40 | 0.38 | 0.36 | 0.32 | 0.35 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.28 | 0.42 | -0.01 |
| 2013 | 0.19 | 0.60 | 0.21 |
| 2014 | 0.98 | 1.83 | 1.43 |
| 2015 | 0.80 | 0.92 | 0.56 |
| 2016 | 0.41 | 0.76 | 0.40 |
| 2017 | 0.75 | 1.61 | 1.16 |
| 2018 | 0.53 | 1.81 | 1.42 |
| 2019 | 0.36 | -1.85 | -2.20 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.95 | 0.31 |

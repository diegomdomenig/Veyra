# dx_short_report_drift__h40_z

Public short theses: -1 after the first Benzinga 'short sellers' article on a name in 126 sessions when the session's market-model residual is below -3%; linear decay over h sessions [h=40, z].

Family D, catalogue idea NW7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -0.91 |
| IC t-stat (Newey-West, 10 lags) | -2.29 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.32 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | 0.59 |
| **Sharpe, net of 5 bps/side** | **0.49** |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 3.85% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year | 0.17% / 4.53% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 84% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.07 | 0.02 | -0.02 | -0.08 | -0.09 | 0.01 | -0.03 | 0.00 | 0.03 | -0.02 | 0.00 | 0.01 | -0.04 | 0.03 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | -0.11 | -2.43% | 1.09% | 8.6% |
| 2 | 0.07 | 0.19 | 0.75% | 0.92% | 7.3% |
| 5 | 0.21 | 0.32 | 2.05% | 0.79% | 6.3% |
| 10 | 0.36 | 0.46 | 3.15% | 0.69% | 5.5% |
| 20 | 0.49 | 0.59 | 3.85% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.55 | -0.49 | -0.42 | -0.44 | -0.41 | -0.29 | -0.17 | -0.20 | -0.22 | -0.22 | -0.28 | -0.16 | -0.21 | -0.39 | -0.39 | -0.46 | -0.40 | -0.42 | -0.47 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.14 | 0.93 | 0.86 |
| 2013 | -2.22 | -0.52 | -0.62 |
| 2014 | 0.17 | 2.52 | 2.40 |
| 2015 | -0.45 | 0.43 | 0.34 |
| 2016 | -2.27 | 0.32 | 0.21 |
| 2017 | -0.06 | -1.13 | -1.27 |
| 2018 | 0.69 | 2.02 | 1.87 |
| 2019 | -0.02 | -0.10 | -0.23 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.87 | -0.73 | -0.44 |

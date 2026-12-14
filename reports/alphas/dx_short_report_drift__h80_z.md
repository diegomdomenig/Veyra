# dx_short_report_drift__h80_z

Public short theses: -1 after the first Benzinga 'short sellers' article on a name in 126 sessions when the session's market-model residual is below -3%; linear decay over h sessions [h=80, z].

Family D, catalogue idea NW7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.30 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0230 / -0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.26 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, best half-life | 0.68 |
| **Sharpe, net of 5 bps/side** | **0.58** |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 4.52% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year | 0.44% / 4.87% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | -0.06 | 0.02 | -0.01 | -0.09 | -0.09 | 0.01 | -0.05 | 0.01 | 0.05 | -0.01 | 0.02 | 0.03 | -0.04 | 0.02 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.33 | 0.46 | 3.02% | 0.93% | 7.3% |
| 2 | 0.36 | 0.47 | 3.16% | 0.77% | 6.2% |
| 5 | 0.36 | 0.46 | 3.08% | 0.68% | 5.4% |
| 10 | 0.44 | 0.54 | 3.65% | 0.61% | 4.8% |
| 20 | 0.58 | 0.68 | 4.52% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.25 | -0.23 | -0.13 | -0.16 | -0.16 | -0.17 | -0.16 | -0.14 | -0.17 | -0.21 | -0.22 | -0.19 | -0.20 | -0.28 | -0.30 | -0.30 | -0.24 | -0.27 | -0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.52 | 1.43 | 1.36 |
| 2013 | -1.11 | -0.45 | -0.56 |
| 2014 | 0.02 | 1.83 | 1.70 |
| 2015 | -0.03 | 1.04 | 0.97 |
| 2016 | -0.81 | 0.61 | 0.51 |
| 2017 | -0.05 | -0.94 | -1.07 |
| 2018 | 0.23 | 1.43 | 1.30 |
| 2019 | -0.01 | -0.37 | -0.52 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.52 | -0.20 |

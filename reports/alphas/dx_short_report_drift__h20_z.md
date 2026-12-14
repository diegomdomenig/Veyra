# dx_short_report_drift__h20_z

Public short theses: -1 after the first Benzinga 'short sellers' article on a name in 126 sessions when the session's market-model residual is below -3%; linear decay over h sessions [h=20, z].

Family D, catalogue idea NW7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.48 |
| IC t-stat (Newey-West, 10 lags) | -1.01 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.88 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.30 |
| Sharpe, gross, best half-life | 0.47 |
| **Sharpe, net of 5 bps/side** | **0.36** |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 2.85% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year | 0.48% / 3.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 58% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.07 | 0.03 | -0.02 | -0.10 | -0.08 | 0.02 | -0.05 | 0.01 | 0.04 | -0.01 | 0.01 | 0.01 | -0.04 | 0.03 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.30 | -4.33% | 1.18% | 9.3% |
| 2 | -0.05 | 0.07 | -0.53% | 1.03% | 8.2% |
| 5 | 0.04 | 0.15 | 0.41% | 0.87% | 6.9% |
| 10 | 0.20 | 0.31 | 1.82% | 0.73% | 5.8% |
| 20 | 0.36 | 0.47 | 2.85% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.26 | -0.33 | -0.16 | -0.16 | -0.14 | -0.06 | 0.03 | 0.16 | 0.19 | 0.06 | 0.00 | 0.16 | -0.15 | -0.42 | -0.44 | -0.46 | -0.38 | -0.52 | -0.64 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.13 | 1.02 | 0.94 |
| 2013 | -1.55 | -0.84 | -0.95 |
| 2014 | 1.48 | 2.37 | 2.24 |
| 2015 | -0.65 | 0.30 | 0.22 |
| 2016 | -1.28 | 0.27 | 0.16 |
| 2017 | -0.57 | -1.43 | -1.56 |
| 2018 | -1.36 | 1.98 | 1.84 |
| 2019 | 1.43 | -0.21 | -0.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.78 | -0.47 | -0.07 |

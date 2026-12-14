# dx_short_report_drift

Public short theses: -1 after the first Benzinga 'short sellers' article on a name in 126 sessions when the session's market-model residual is below -3%; linear decay over h sessions [h=40, rank].

Family D, catalogue idea NW7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0060 |
| IC information ratio, annualised | -0.89 |
| IC t-stat (Newey-West, 10 lags) | -2.25 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, best half-life | 0.56 |
| **Sharpe, net of 5 bps/side** | **0.46** |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 3.69% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year | 0.26% / 4.32% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.00 | -0.07 | 0.02 | -0.01 | -0.07 | -0.09 | 0.01 | -0.03 | 0.01 | 0.03 | -0.02 | 0.01 | 0.01 | -0.03 | 0.02 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | -0.11 | -2.50% | 1.12% | 8.9% |
| 2 | -0.05 | 0.08 | -0.50% | 1.07% | 8.5% |
| 5 | 0.26 | 0.37 | 2.48% | 0.83% | 6.6% |
| 10 | 0.33 | 0.44 | 2.95% | 0.73% | 5.8% |
| 20 | 0.46 | 0.56 | 3.69% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.60 | -0.53 | -0.48 | -0.43 | -0.43 | -0.41 | -0.29 | -0.17 | -0.17 | -0.20 | -0.21 | -0.28 | -0.15 | -0.21 | -0.40 | -0.37 | -0.47 | -0.40 | -0.42 | -0.44 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.16 | 0.92 | 0.85 |
| 2013 | -2.22 | -0.28 | -0.39 |
| 2014 | 0.18 | 2.54 | 2.42 |
| 2015 | -0.47 | 0.34 | 0.26 |
| 2016 | -2.23 | 0.03 | -0.09 |
| 2017 | 0.01 | -1.15 | -1.28 |
| 2018 | 0.71 | 1.80 | 1.65 |
| 2019 | -0.06 | -0.11 | -0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.86 | -0.72 | -0.42 |

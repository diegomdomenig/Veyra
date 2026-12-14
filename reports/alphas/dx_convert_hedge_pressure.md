# dx_convert_hedge_pressure

Convertible issuance (overnight 424B typed convertible, 2012-2019 fetch): long from the close of day 0 for 5 sessions (recovery from the hedgers' short) [h=5, rank].

Family D, catalogue idea F9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 0.52 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -3.05 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.08 |
| Sharpe, gross, best half-life | -0.36 |
| **Sharpe, net of 5 bps/side** | **-0.49** |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -3.98% |
| daily turnover | 6.4% |
| cost-model cost a year | 2.34% |
| long leg / short leg excess return a year | -2.55% / -0.39% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.01 | -0.03 | 0.03 | 0.05 | -0.00 | -0.05 | -0.01 | 0.05 | 0.03 | 0.08 | -0.10 | 0.08 | -0.01 | 0.03 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | -1.08 | -7.37% | 1.14% | 9.0% |
| 2 | -0.62 | -0.45 | -6.10% | 1.47% | 11.6% |
| 5 | -0.78 | -0.64 | -7.93% | 1.16% | 9.2% |
| 10 | -0.67 | -0.55 | -6.46% | 0.98% | 7.7% |
| 20 | -0.49 | -0.36 | -3.98% | 0.81% | 6.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.36 | -0.17 | -0.46 | 0.06 | -0.19 | -0.87 | -0.57 | -0.78 | -0.52 | -0.60 | -0.31 | -0.16 | 0.31 | 0.15 | 0.05 | 0.07 | 0.45 | 0.96 | 0.81 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.55 | -0.11 | -0.24 |
| 2013 | 1.94 | -0.18 | -0.38 |
| 2014 | 1.56 | -1.63 | -1.70 |
| 2015 | 0.51 | -1.36 | -1.50 |
| 2016 | 1.16 | 1.85 | 1.72 |
| 2017 | -1.56 | -0.42 | -0.56 |
| 2018 | -1.22 | -0.36 | -0.55 |
| 2019 | 0.19 | 0.48 | 0.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.10 | 0.33 |

# dx_convert_hedge_pressure__h3_z

Convertible issuance (overnight 424B typed convertible, 2012-2019 fetch): long from the close of day 0 for 3 sessions (recovery from the hedgers' short) [h=3, z].

Family D, catalogue idea F9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0091 |
| IC information ratio, annualised | 1.10 |
| IC t-stat (Newey-West, 10 lags) | 1.19 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -3.11 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -1.07 |
| Sharpe, gross, best half-life | -0.31 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -2.96% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.79% |
| long leg / short leg excess return a year | -2.11% / 0.07% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 12% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | -0.00 | -0.05 | 0.04 | 0.07 | 0.01 | -0.05 | -0.01 | 0.04 | 0.04 | 0.07 | -0.10 | 0.08 | -0.01 | 0.04 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | -1.07 | -6.81% | 1.11% | 8.8% |
| 2 | -0.67 | -0.53 | -5.62% | 0.93% | 7.4% |
| 5 | -0.44 | -0.31 | -2.96% | 0.67% | 5.3% |
| 10 | -0.49 | -0.35 | -2.78% | 0.54% | 4.3% |
| 20 | -0.57 | -0.43 | -2.84% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.91 | 0.06 | -0.21 | -0.23 | 0.24 | -0.02 | -0.30 | -0.50 | -1.10 | -0.88 | -0.93 | 0.31 | -0.50 | -0.43 | -0.27 | 0.47 | 0.87 | -0.11 | -0.46 | 0.65 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.12 | 0.07 | -0.07 |
| 2013 | 1.80 | -0.18 | -0.35 |
| 2014 | 1.98 | -1.32 | -1.41 |
| 2015 | 0.30 | -1.67 | -1.81 |
| 2016 | 2.77 | 1.15 | 1.00 |
| 2017 | 0.63 | 0.04 | -0.11 |
| 2018 | -1.78 | -0.72 | -0.90 |
| 2019 | 2.84 | 1.10 | 0.96 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.81 | 0.67 | 1.32 |

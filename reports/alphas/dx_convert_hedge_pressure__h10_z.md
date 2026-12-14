# dx_convert_hedge_pressure__h10_z

Convertible issuance (overnight 424B typed convertible, 2012-2019 fetch): long from the close of day 0 for 10 sessions (recovery from the hedgers' short) [h=10, z].

Family D, catalogue idea F9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.90 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.98 |
| Sharpe, gross, best half-life | -0.15 |
| **Sharpe, net of 5 bps/side** | **-0.28** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -1.71% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year | -0.85% / -0.05% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 36% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | 0.01 | -0.07 | 0.04 | 0.08 | 0.02 | -0.06 | -0.01 | 0.04 | 0.05 | 0.07 | -0.10 | 0.09 | -0.01 | 0.05 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | -0.98 | -7.92% | 1.16% | 9.2% |
| 2 | -0.55 | -0.42 | -5.61% | 1.11% | 8.8% |
| 5 | -0.42 | -0.29 | -3.62% | 0.88% | 7.0% |
| 10 | -0.28 | -0.15 | -2.04% | 0.69% | 5.5% |
| 20 | -0.28 | -0.15 | -1.71% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.25 | -0.27 | -0.59 | -0.32 | -0.54 | -0.67 | -0.43 | -0.17 | -0.12 | -0.19 | 0.03 | 0.30 | 0.59 | 0.48 | 0.52 | 0.65 | 0.71 | 0.64 | 0.72 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.69 | 0.75 | 0.61 |
| 2013 | 1.50 | 0.19 | 0.02 |
| 2014 | 1.00 | -1.20 | -1.28 |
| 2015 | -0.64 | -1.37 | -1.51 |
| 2016 | 0.14 | 0.70 | 0.55 |
| 2017 | 0.23 | -0.03 | -0.17 |
| 2018 | -0.80 | -0.35 | -0.52 |
| 2019 | -0.70 | 1.10 | 0.97 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | -0.00 | -0.04 |

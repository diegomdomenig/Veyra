# dx_convert_hedge_pressure__h5_z

Convertible issuance (overnight 424B typed convertible, 2012-2019 fetch): long from the close of day 0 for 5 sessions (recovery from the hedgers' short) [h=5, z].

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
| best smoothing half-life (sessions) | 10 |
| Sharpe, gross, unsmoothed | -1.08 |
| Sharpe, gross, best half-life | -0.21 |
| **Sharpe, net of 5 bps/side** | **-0.35** |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -2.17% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year | -1.27% / -0.03% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 20% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | 0.00 | -0.06 | 0.04 | 0.08 | 0.02 | -0.06 | -0.01 | 0.05 | 0.04 | 0.08 | -0.10 | 0.09 | -0.01 | 0.05 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.27 | -1.08 | -7.37% | 1.14% | 9.0% |
| 2 | -0.60 | -0.46 | -5.62% | 1.04% | 8.2% |
| 5 | -0.41 | -0.27 | -3.01% | 0.77% | 6.1% |
| 10 | -0.35 | -0.21 | -2.17% | 0.61% | 4.8% |
| 20 | -0.44 | -0.30 | -2.38% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.36 | -0.17 | -0.46 | 0.06 | -0.19 | -0.87 | -0.57 | -0.78 | -0.52 | -0.60 | -0.31 | -0.16 | 0.31 | 0.15 | 0.05 | 0.07 | 0.45 | 0.96 | 0.81 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.55 | 0.43 | 0.29 |
| 2013 | 1.94 | 0.19 | 0.02 |
| 2014 | 1.56 | -1.27 | -1.35 |
| 2015 | 0.51 | -1.54 | -1.68 |
| 2016 | 1.16 | 0.84 | 0.69 |
| 2017 | -1.56 | -0.03 | -0.17 |
| 2018 | -1.22 | -0.53 | -0.71 |
| 2019 | 0.19 | 1.17 | 1.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.76 | 0.10 | 0.33 |

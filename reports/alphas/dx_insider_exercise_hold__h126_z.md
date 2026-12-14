# dx_insider_exercise_hold__h126_z

Value of shares from option exercises (more than a year to expiry) still held 30 days later (no S/F of them), over market cap, summed over events known in the last h sessions [h=126, z].

Family D, catalogue idea IN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.60 |
| IC t-stat (Newey-West, 10 lags) | -1.85 |
| years with positive IC | 25% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, best half-life | 0.34 |
| **Sharpe, net of 5 bps/side** | **0.08** |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.82% / -0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.01 | 0.05 | 0.03 | -0.06 | -0.05 | 0.25 | -0.03 | 0.16 | 0.04 | -0.07 | -0.09 | -0.04 | -0.09 | 0.03 | 0.09 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.37 | 0.01% | 0.61% | 4.8% |
| 2 | 0.07 | 0.37 | 0.16% | 0.44% | 3.5% |
| 5 | 0.06 | 0.33 | 0.13% | 0.38% | 3.0% |
| 10 | 0.06 | 0.32 | 0.13% | 0.34% | 2.7% |
| 20 | 0.08 | 0.34 | 0.17% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.27 | -0.23 | -0.22 | -0.19 | -0.20 | -0.22 | -0.23 | -0.22 | -0.20 | -0.19 | -0.20 | -0.19 | -0.20 | -0.18 | -0.19 | -0.15 | -0.14 | -0.15 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 0.73 | 0.43 |
| 2013 | -0.57 | -0.12 | -0.42 |
| 2014 | 0.24 | -0.24 | -0.57 |
| 2015 | -0.62 | 0.28 | 0.04 |
| 2016 | -0.22 | 0.55 | 0.25 |
| 2017 | -0.55 | -0.11 | -0.43 |
| 2018 | -0.41 | 0.40 | 0.21 |
| 2019 | -0.30 | 0.92 | 0.68 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.34 | -0.38 |

# dx_insider_exercise_hold__h252_z

Value of shares from option exercises (more than a year to expiry) still held 30 days later (no S/F of them), over market cap, summed over events known in the last h sessions [h=252, z].

Family D, catalogue idea IN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.70 |
| IC t-stat (Newey-West, 10 lags) | -2.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 77% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, best half-life | 0.63 |
| **Sharpe, net of 5 bps/side** | **0.37** |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | 0.30 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year | 1.30% / -0.04% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | 0.03 | 0.03 | -0.03 | -0.05 | 0.16 | -0.00 | 0.17 | 0.02 | -0.07 | -0.09 | -0.02 | -0.08 | 0.03 | 0.06 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.28 | 0.62 | 0.57% | 0.47% | 3.7% |
| 2 | 0.33 | 0.62 | 0.68% | 0.34% | 2.7% |
| 5 | 0.33 | 0.61 | 0.69% | 0.31% | 2.4% |
| 10 | 0.35 | 0.61 | 0.70% | 0.28% | 2.3% |
| 20 | 0.37 | 0.63 | 0.72% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.26 | -0.23 | -0.21 | -0.20 | -0.22 | -0.21 | -0.21 | -0.22 | -0.22 | -0.21 | -0.21 | -0.20 | -0.20 | -0.19 | -0.21 | -0.21 | -0.20 | -0.21 | -0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.20 | -0.54 | -0.81 |
| 2013 | -0.48 | 0.63 | 0.34 |
| 2014 | 0.01 | 0.41 | 0.05 |
| 2015 | -0.68 | 0.57 | 0.29 |
| 2016 | 0.00 | 1.38 | 1.10 |
| 2017 | -0.73 | 0.62 | 0.29 |
| 2018 | -0.40 | 0.46 | 0.28 |
| 2019 | 0.01 | 1.66 | 1.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.38 | -0.36 |

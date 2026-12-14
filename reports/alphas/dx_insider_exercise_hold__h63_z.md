# dx_insider_exercise_hold__h63_z

Value of shares from option exercises (more than a year to expiry) still held 30 days later (no S/F of them), over market cap, summed over events known in the last h sessions [h=63, z].

Family D, catalogue idea IN8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.34 |
| years with positive IC | 12% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, best half-life | 0.66 |
| **Sharpe, net of 5 bps/side** | **0.35** |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year | 1.60% / -0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.06 | 0.03 | -0.05 | -0.04 | 0.21 | 0.03 | 0.12 | 0.01 | -0.06 | -0.09 | -0.06 | -0.08 | 0.02 | 0.06 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.63 | 0.44% | 0.91% | 7.2% |
| 2 | 0.31 | 0.66 | 0.79% | 0.63% | 5.0% |
| 5 | 0.35 | 0.66 | 0.84% | 0.53% | 4.2% |
| 10 | 0.34 | 0.64 | 0.78% | 0.45% | 3.6% |
| 20 | 0.28 | 0.57 | 0.63% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.38 | -0.36 | -0.33 | -0.36 | -0.36 | -0.38 | -0.39 | -0.38 | -0.34 | -0.31 | -0.34 | -0.31 | -0.30 | -0.31 | -0.31 | -0.26 | -0.24 | -0.27 | -0.23 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.11 | 0.15 | -0.16 |
| 2013 | -0.82 | -0.33 | -0.72 |
| 2014 | -0.10 | 0.04 | -0.35 |
| 2015 | -0.66 | 0.27 | -0.05 |
| 2016 | -0.05 | 1.48 | 1.14 |
| 2017 | -0.62 | -0.06 | -0.37 |
| 2018 | -0.44 | 0.97 | 0.70 |
| 2019 | -0.35 | 2.28 | 1.98 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.49 | -0.40 | -0.40 |

# dx_insider_silence__h30_z

Routine sellers (same calendar month in each of the 3 previous years) who have not sold by the 5th session of the next month, minus silent routine buyers, over the routine insiders due; summed over the last h sessions [h=30, z].

Family D, catalogue idea IN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0064 |
| IC information ratio, annualised | -1.27 |
| IC t-stat (Newey-West, 10 lags) | -3.85 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, best half-life | 0.71 |
| **Sharpe, net of 5 bps/side** | **0.34** |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 2.40% / -1.08% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.02 | -0.01 | 0.05 | 0.07 | -0.01 | 0.05 | 0.10 | -0.04 | -0.08 | -0.19 | -0.03 | -0.20 | 0.07 | 0.08 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.36 | -0.37% | 0.99% | 7.8% |
| 2 | -0.11 | 0.38 | -0.25% | 0.85% | 6.8% |
| 5 | 0.05 | 0.50 | 0.10% | 0.71% | 5.6% |
| 10 | 0.23 | 0.64 | 0.45% | 0.56% | 4.4% |
| 20 | 0.34 | 0.71 | 0.63% | 0.43% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.64 | -0.69 | -0.63 | -0.62 | -0.64 | -0.65 | -0.60 | -0.55 | -0.56 | -0.56 | -0.51 | -0.48 | -0.49 | -0.50 | -0.45 | -0.42 | -0.45 | -0.43 | -0.45 | -0.44 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.29 | 0.18 | -0.11 |
| 2013 | -0.84 | -0.52 | -0.86 |
| 2014 | -0.95 | 2.56 | 2.07 |
| 2015 | -0.40 | 1.85 | 1.43 |
| 2016 | -0.35 | 0.78 | 0.40 |
| 2017 | 0.05 | 1.18 | 0.75 |
| 2018 | -0.95 | 1.59 | 1.22 |
| 2019 | -1.43 | -0.91 | -1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.60 | -0.70 |

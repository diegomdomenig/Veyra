# dx_insider_silence__h30_rank

Routine sellers (same calendar month in each of the 3 previous years) who have not sold by the 5th session of the next month, minus silent routine buyers, over the routine insiders due; summed over the last h sessions [h=30, rank].

Family D, catalogue idea IN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0062 |
| IC information ratio, annualised | -1.20 |
| IC t-stat (Newey-West, 10 lags) | -3.71 |
| years with positive IC | 12% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, best half-life | 0.82 |
| **Sharpe, net of 5 bps/side** | **0.45** |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.40 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.53% |
| long leg / short leg excess return a year | 2.33% / -0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | 0.02 | 0.01 | 0.05 | 0.08 | 0.02 | 0.05 | 0.11 | -0.04 | -0.10 | -0.21 | -0.03 | -0.22 | 0.08 | 0.09 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.56 | 0.06% | 0.99% | 7.9% |
| 2 | 0.06 | 0.55 | 0.13% | 0.86% | 6.8% |
| 5 | 0.19 | 0.65 | 0.40% | 0.71% | 5.6% |
| 10 | 0.36 | 0.77 | 0.71% | 0.56% | 4.5% |
| 20 | 0.45 | 0.82 | 0.84% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.62 | -0.67 | -0.61 | -0.57 | -0.60 | -0.61 | -0.57 | -0.52 | -0.51 | -0.52 | -0.47 | -0.45 | -0.48 | -0.47 | -0.42 | -0.39 | -0.43 | -0.41 | -0.41 | -0.42 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.27 | 0.42 | 0.11 |
| 2013 | -0.76 | -0.51 | -0.84 |
| 2014 | -0.92 | 3.12 | 2.66 |
| 2015 | -0.43 | 2.11 | 1.69 |
| 2016 | -0.24 | 0.26 | -0.11 |
| 2017 | 0.02 | 0.75 | 0.33 |
| 2018 | -1.00 | 2.06 | 1.71 |
| 2019 | -1.41 | -0.93 | -1.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.61 | -0.68 |

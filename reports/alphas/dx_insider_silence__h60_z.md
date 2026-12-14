# dx_insider_silence__h60_z

Routine sellers (same calendar month in each of the 3 previous years) who have not sold by the 5th session of the next month, minus silent routine buyers, over the routine insiders due; summed over the last h sessions [h=60, z].

Family D, catalogue idea IN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0058 |
| IC information ratio, annualised | -1.32 |
| IC t-stat (Newey-West, 10 lags) | -4.09 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, best half-life | 0.81 |
| **Sharpe, net of 5 bps/side** | **0.41** |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year | 2.47% / -1.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.02 | -0.01 | 0.06 | 0.05 | -0.01 | 0.05 | 0.12 | -0.06 | -0.08 | -0.18 | -0.02 | -0.19 | 0.06 | 0.07 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.17 | 0.72 | 0.30% | 0.69% | 5.5% |
| 2 | 0.33 | 0.79 | 0.57% | 0.53% | 4.2% |
| 5 | 0.41 | 0.81 | 0.69% | 0.44% | 3.5% |
| 10 | 0.40 | 0.79 | 0.68% | 0.39% | 3.1% |
| 20 | 0.32 | 0.69 | 0.52% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.58 | -0.61 | -0.63 | -0.62 | -0.59 | -0.59 | -0.58 | -0.55 | -0.54 | -0.55 | -0.53 | -0.52 | -0.53 | -0.56 | -0.52 | -0.51 | -0.53 | -0.52 | -0.51 | -0.53 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.37 | 0.14 | -0.19 |
| 2013 | -0.85 | -0.13 | -0.50 |
| 2014 | -0.57 | 2.54 | 2.03 |
| 2015 | -0.90 | 1.98 | 1.52 |
| 2016 | -0.10 | 0.90 | 0.49 |
| 2017 | -0.23 | 1.55 | 1.08 |
| 2018 | -0.77 | 1.35 | 0.96 |
| 2019 | -0.89 | -0.90 | -1.31 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.65 | -0.51 |

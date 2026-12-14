# dx_insider_silence

Routine sellers (same calendar month in each of the 3 previous years) who have not sold by the 5th session of the next month, minus silent routine buyers, over the routine insiders due; summed over the last h sessions [h=60, rank].

Family D, catalogue idea IN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0057 |
| IC information ratio, annualised | -1.26 |
| IC t-stat (Newey-West, 10 lags) | -3.95 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, best half-life | 0.90 |
| **Sharpe, net of 5 bps/side** | **0.49** |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.43 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 2.41% / -0.89% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | 0.03 | -0.00 | 0.06 | 0.06 | 0.02 | 0.05 | 0.12 | -0.04 | -0.11 | -0.20 | -0.02 | -0.20 | 0.07 | 0.08 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.29 | 0.84 | 0.49% | 0.69% | 5.5% |
| 2 | 0.45 | 0.91 | 0.76% | 0.53% | 4.2% |
| 5 | 0.49 | 0.90 | 0.83% | 0.44% | 3.5% |
| 10 | 0.46 | 0.85 | 0.77% | 0.39% | 3.1% |
| 20 | 0.37 | 0.74 | 0.60% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.57 | -0.59 | -0.61 | -0.58 | -0.55 | -0.55 | -0.55 | -0.53 | -0.54 | -0.55 | -0.54 | -0.52 | -0.53 | -0.55 | -0.51 | -0.50 | -0.53 | -0.51 | -0.51 | -0.53 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.26 | 0.62 | 0.28 |
| 2013 | -0.70 | -0.07 | -0.45 |
| 2014 | -0.50 | 3.12 | 2.62 |
| 2015 | -0.94 | 1.99 | 1.53 |
| 2016 | -0.06 | 0.27 | -0.15 |
| 2017 | -0.20 | 0.96 | 0.49 |
| 2018 | -0.88 | 1.82 | 1.44 |
| 2019 | -1.01 | -0.92 | -1.34 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.66 | -0.52 |

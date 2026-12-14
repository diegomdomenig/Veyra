# dx_insider_silence__h120_z

Routine sellers (same calendar month in each of the 3 previous years) who have not sold by the 5th session of the next month, minus silent routine buyers, over the routine insiders due; summed over the last h sessions [h=120, z].

Family D, catalogue idea IN3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0059 |
| IC information ratio, annualised | -1.57 |
| IC t-stat (Newey-West, 10 lags) | -4.67 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, best half-life | 0.45 |
| **Sharpe, net of 5 bps/side** | **0.06** |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year | 1.72% / -1.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | 0.02 | -0.00 | 0.05 | 0.07 | -0.02 | 0.06 | 0.12 | -0.07 | -0.09 | -0.21 | -0.05 | -0.21 | 0.07 | 0.10 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.45 | -0.02% | 0.45% | 3.6% |
| 2 | 0.04 | 0.46 | 0.06% | 0.38% | 3.0% |
| 5 | 0.06 | 0.45 | 0.09% | 0.33% | 2.6% |
| 10 | 0.03 | 0.40 | 0.04% | 0.30% | 2.4% |
| 20 | -0.04 | 0.32 | -0.05% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.59 | -0.60 | -0.60 | -0.59 | -0.59 | -0.57 | -0.56 | -0.54 | -0.55 | -0.54 | -0.53 | -0.52 | -0.52 | -0.52 | -0.50 | -0.51 | -0.49 | -0.49 | -0.51 | -0.51 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.56 | -0.96 | -1.32 |
| 2013 | -1.00 | -0.70 | -1.07 |
| 2014 | -0.44 | 2.15 | 1.68 |
| 2015 | -1.01 | 2.00 | 1.58 |
| 2016 | -0.25 | 0.01 | -0.35 |
| 2017 | -0.13 | 1.26 | 0.84 |
| 2018 | -0.55 | 1.69 | 1.31 |
| 2019 | -0.78 | -1.04 | -1.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.76 | -0.43 |

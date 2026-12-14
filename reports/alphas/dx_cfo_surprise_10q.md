# dx_cfo_surprise_10q

Seasonally differenced quarterly operating cash flow over assets, standardised by its previous 8 seasonal differences, from the 10-Q/10-K's availability, held h sessions [h=40, rank].

Family D, catalogue idea EA15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 3.74 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, best half-life | 0.91 |
| **Sharpe, net of 5 bps/side** | **0.33** |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 3.9% |
| cost-model cost a year | 0.58% |
| long leg / short leg excess return a year | 0.88% / 0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.12 | -0.02 | 0.05 | 0.03 | 0.00 | 0.35 | 0.04 | 0.11 | 0.04 | -0.15 | -0.21 | 0.06 | -0.14 | 0.28 | 0.24 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.50 | -1.33% | 1.72% | 13.7% |
| 2 | -0.81 | 0.29 | -1.03% | 1.15% | 9.2% |
| 5 | -0.50 | 0.40 | -0.62% | 0.86% | 6.8% |
| 10 | -0.07 | 0.65 | -0.09% | 0.64% | 5.1% |
| 20 | 0.33 | 0.91 | 0.42% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.32 | 0.31 | 0.27 | 0.31 | 0.28 | 0.29 | 0.33 | 0.31 | 0.35 | 0.38 | 0.36 | 0.38 | 0.34 | 0.37 | 0.32 | 0.33 | 0.32 | 0.32 | 0.29 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.68 | 1.53 | 0.94 |
| 2013 | -0.12 | -2.70 | -3.38 |
| 2014 | 0.38 | 2.21 | 1.61 |
| 2015 | 0.88 | 1.50 | 0.90 |
| 2016 | 0.27 | 0.18 | -0.38 |
| 2017 | 0.16 | 1.65 | 1.10 |
| 2018 | 0.57 | 2.32 | 1.78 |
| 2019 | 0.16 | -0.00 | -0.58 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.23 | 0.52 |

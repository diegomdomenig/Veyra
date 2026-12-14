# dx_cfo_surprise_10q__h20_rank

Seasonally differenced quarterly operating cash flow over assets, standardised by its previous 8 seasonal differences, from the 10-Q/10-K's availability, held h sessions [h=20, rank].

Family D, catalogue idea EA15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.06 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, best half-life | 0.59 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 5.0% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year | 0.43% / 0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | -0.02 | 0.05 | 0.02 | 0.01 | 0.33 | 0.04 | 0.11 | 0.05 | -0.13 | -0.20 | 0.04 | -0.14 | 0.24 | 0.20 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | 0.50 | -2.25% | 2.87% | 22.7% |
| 2 | -1.11 | 0.19 | -1.78% | 1.83% | 14.5% |
| 5 | -1.03 | 0.07 | -1.47% | 1.31% | 10.4% |
| 10 | -0.69 | 0.23 | -0.86% | 0.90% | 7.1% |
| 20 | -0.13 | 0.59 | -0.16% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.28 | 0.22 | 0.19 | 0.17 | 0.18 | 0.17 | 0.13 | 0.05 | 0.13 | 0.15 | 0.08 | 0.02 | 0.05 | 0.01 | -0.00 | 0.07 | 0.07 | -0.02 | -0.02 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.74 | 0.95 | 0.22 |
| 2013 | -0.59 | -3.03 | -3.93 |
| 2014 | 0.23 | 1.96 | 1.20 |
| 2015 | 0.48 | 0.98 | 0.32 |
| 2016 | 0.96 | -0.46 | -1.16 |
| 2017 | -0.25 | 1.34 | 0.65 |
| 2018 | 0.69 | 2.16 | 1.50 |
| 2019 | 0.28 | -0.03 | -0.77 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.18 | 0.37 |

# dx_cfo_surprise_10q__h80_z

Seasonally differenced quarterly operating cash flow over assets, standardised by its previous 8 seasonal differences, from the 10-Q/10-K's availability, held h sessions [h=80, z].

Family D, catalogue idea EA15; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0059 |
| IC information ratio, annualised | 2.62 |
| IC t-stat (Newey-West, 10 lags) | 6.47 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, best half-life | 1.01 |
| **Sharpe, net of 5 bps/side** | **0.60** |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.54 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | 0.89% / 0.70% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | -0.03 | 0.06 | -0.00 | -0.00 | 0.35 | 0.06 | 0.08 | 0.05 | -0.13 | -0.21 | 0.08 | -0.14 | 0.29 | 0.25 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.97 | 0.52% | 0.65% | 5.2% |
| 2 | 0.35 | 0.87 | 0.51% | 0.52% | 4.2% |
| 5 | 0.37 | 0.86 | 0.56% | 0.48% | 3.8% |
| 10 | 0.45 | 0.90 | 0.68% | 0.44% | 3.5% |
| 20 | 0.60 | 1.01 | 0.93% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.59 | 0.53 | 0.51 | 0.52 | 0.51 | 0.50 | 0.49 | 0.48 | 0.47 | 0.47 | 0.47 | 0.46 | 0.47 | 0.46 | 0.47 | 0.48 | 0.47 | 0.45 | 0.43 | 0.43 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.71 | 1.67 | 1.21 |
| 2013 | -0.01 | -1.22 | -1.70 |
| 2014 | 0.59 | 2.13 | 1.65 |
| 2015 | 0.80 | 1.07 | 0.65 |
| 2016 | 0.49 | 0.72 | 0.33 |
| 2017 | 1.05 | 1.67 | 1.29 |
| 2018 | 0.98 | 1.75 | 1.39 |
| 2019 | 0.14 | 0.12 | -0.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.66 | 0.63 |

# dx_insider_buy_drift_sw__h40_z

IN1 (filtered insider purchases, linear decay over h) with the event weight scaled by size rank: 0 for the 100 largest universe names, rising to 1 at rank 300 (catalogue section 4, interaction 1) [h=40, z].

Family D, catalogue idea IN1x4.1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0061 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.06 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, best half-life | 0.20 |
| **Sharpe, net of 5 bps/side** | **-0.09** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 3.8% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year | -0.51% / 0.99% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.10 | -0.07 | -0.06 | -0.00 | 0.07 | -0.31 | -0.06 | -0.08 | -0.00 | 0.09 | 0.17 | 0.06 | 0.20 | -0.06 | 0.14 | -0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.28 | -0.65% | 1.18% | 9.3% |
| 2 | -0.18 | 0.23 | -0.51% | 0.88% | 7.0% |
| 5 | -0.15 | 0.21 | -0.41% | 0.73% | 5.8% |
| 10 | -0.11 | 0.22 | -0.29% | 0.60% | 4.8% |
| 20 | -0.09 | 0.20 | -0.24% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.61 | 0.63 | 0.59 | 0.56 | 0.54 | 0.59 | 0.65 | 0.64 | 0.65 | 0.69 | 0.76 | 0.72 | 0.79 | 0.82 | 0.85 | 0.82 | 0.80 | 0.81 | 0.78 | 0.79 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 1.36 | -1.47 | -1.79 |
| 2013 | 0.67 | 1.58 | 1.26 |
| 2014 | 1.03 | -0.11 | -0.43 |
| 2015 | 0.38 | -0.85 | -1.12 |
| 2016 | -0.00 | 1.32 | 1.04 |
| 2017 | 0.68 | 0.59 | 0.32 |
| 2018 | 0.26 | -0.63 | -0.93 |
| 2019 | 0.48 | 1.22 | 0.91 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.68 | 0.59 | 0.50 |

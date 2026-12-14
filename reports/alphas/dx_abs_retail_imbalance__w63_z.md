# dx_abs_retail_imbalance__w63_z

Mean absolute retail order imbalance over W sessions (lagged a session): the institutional liquidity-cost premium [W=63, z].

Family D, catalogue idea M6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.00 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.30 |
| **Sharpe, net of 5 bps/side** | **-0.05** |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | 0.19% / 0.38% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.26 | -0.22 | -0.34 | 0.30 | 0.10 | -0.46 | -0.01 | 0.06 | -0.00 | 0.33 | 0.02 | 0.05 | 0.21 | 0.14 | -0.10 | 0.42 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.64 | 0.14 | -1.11% | 1.10% | 8.8% |
| 2 | -0.24 | 0.23 | -0.42% | 0.57% | 4.5% |
| 5 | -0.14 | 0.27 | -0.23% | 0.44% | 3.5% |
| 10 | -0.08 | 0.30 | -0.13% | 0.38% | 3.0% |
| 20 | -0.05 | 0.30 | -0.08% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.12 | 0.13 | 0.14 | 0.14 | 0.16 | 0.17 | 0.18 | 0.19 | 0.19 | 0.19 | 0.18 | 0.19 | 0.19 | 0.20 | 0.21 | 0.20 | 0.21 | 0.21 | 0.22 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.33 | 0.27 | -0.06 |
| 2013 | 0.21 | 0.33 | -0.07 |
| 2014 | 0.14 | 0.91 | 0.57 |
| 2015 | 0.13 | 0.99 | 0.63 |
| 2016 | 0.38 | 0.42 | 0.12 |
| 2017 | -0.25 | -0.11 | -0.49 |
| 2018 | -0.27 | -0.84 | -1.21 |
| 2019 | 0.05 | 0.35 | -0.03 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.16 | 0.04 |

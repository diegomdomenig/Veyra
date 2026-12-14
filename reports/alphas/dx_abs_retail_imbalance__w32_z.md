# dx_abs_retail_imbalance__w32_z

Mean absolute retail order imbalance over W sessions (lagged a session): the institutional liquidity-cost premium [W=32, z].

Family D, catalogue idea M6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, best half-life | 0.28 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 0.15% / 0.39% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.32 | -0.27 | -0.33 | 0.31 | 0.10 | -0.45 | -0.03 | 0.07 | -0.01 | 0.30 | 0.03 | 0.04 | 0.20 | 0.14 | -0.09 | 0.42 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 0.22 | -1.62% | 1.73% | 13.7% |
| 2 | -0.40 | 0.26 | -0.66% | 0.84% | 6.7% |
| 5 | -0.26 | 0.27 | -0.43% | 0.62% | 4.9% |
| 10 | -0.18 | 0.28 | -0.30% | 0.50% | 4.0% |
| 20 | -0.12 | 0.28 | -0.20% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.13 | 0.15 | 0.16 | 0.14 | 0.15 | 0.17 | 0.17 | 0.18 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.18 | 0.18 | 0.19 | 0.20 | 0.21 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.29 | 0.19 | -0.19 |
| 2013 | 0.19 | 0.20 | -0.24 |
| 2014 | 0.00 | 1.13 | 0.73 |
| 2015 | 0.25 | 0.66 | 0.26 |
| 2016 | 0.38 | 0.18 | -0.17 |
| 2017 | -0.17 | -0.35 | -0.80 |
| 2018 | -0.17 | -0.67 | -1.08 |
| 2019 | 0.05 | 0.83 | 0.40 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.20 | -0.07 |

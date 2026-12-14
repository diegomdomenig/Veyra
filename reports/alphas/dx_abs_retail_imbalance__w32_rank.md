# dx_abs_retail_imbalance__w32_rank

Mean absolute retail order imbalance over W sessions (lagged a session): the institutional liquidity-cost premium [W=32, rank].

Family D, catalogue idea M6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year | 0.16% / 0.46% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.23 | -0.38 | 0.33 | 0.10 | -0.47 | -0.02 | 0.06 | 0.01 | 0.30 | 0.04 | 0.04 | 0.22 | 0.15 | -0.09 | 0.44 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.31 | -1.41% | 1.68% | 13.3% |
| 2 | -0.28 | 0.37 | -0.46% | 0.81% | 6.5% |
| 5 | -0.14 | 0.37 | -0.24% | 0.60% | 4.7% |
| 10 | -0.08 | 0.36 | -0.13% | 0.48% | 3.8% |
| 20 | -0.03 | 0.35 | -0.05% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.18 | 0.20 | 0.21 | 0.20 | 0.21 | 0.23 | 0.23 | 0.23 | 0.22 | 0.21 | 0.21 | 0.21 | 0.22 | 0.22 | 0.24 | 0.23 | 0.24 | 0.25 | 0.25 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | 0.36 | -0.01 |
| 2013 | 0.28 | 0.36 | -0.08 |
| 2014 | 0.06 | 1.16 | 0.79 |
| 2015 | 0.33 | 0.80 | 0.42 |
| 2016 | 0.44 | 0.13 | -0.20 |
| 2017 | -0.03 | 0.03 | -0.37 |
| 2018 | -0.27 | -1.18 | -1.58 |
| 2019 | 0.08 | 1.20 | 0.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.31 | -0.07 |

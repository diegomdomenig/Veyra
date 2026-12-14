# dx_abs_retail_imbalance

Mean absolute retail order imbalance over W sessions (lagged a session): the institutional liquidity-cost premium [W=63, rank].

Family D, catalogue idea M6; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.33 |
| **Sharpe, net of 5 bps/side** | **-0.01** |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.44% |
| long leg / short leg excess return a year | 0.19% / 0.40% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 98% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.20 | -0.38 | 0.32 | 0.11 | -0.46 | 0.00 | 0.05 | 0.01 | 0.33 | 0.03 | 0.05 | 0.22 | 0.15 | -0.09 | 0.44 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.17 | -1.02% | 1.07% | 8.5% |
| 2 | -0.20 | 0.27 | -0.34% | 0.55% | 4.4% |
| 5 | -0.08 | 0.31 | -0.14% | 0.42% | 3.4% |
| 10 | -0.03 | 0.33 | -0.05% | 0.36% | 2.9% |
| 20 | -0.01 | 0.33 | -0.02% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.17 | 0.18 | 0.19 | 0.19 | 0.20 | 0.22 | 0.23 | 0.24 | 0.24 | 0.24 | 0.23 | 0.24 | 0.24 | 0.24 | 0.25 | 0.25 | 0.26 | 0.26 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.40 | 0.34 | 0.01 |
| 2013 | 0.27 | 0.36 | -0.04 |
| 2014 | 0.17 | 0.85 | 0.52 |
| 2015 | 0.22 | 1.14 | 0.78 |
| 2016 | 0.47 | 0.27 | -0.02 |
| 2017 | -0.09 | 0.27 | -0.08 |
| 2018 | -0.37 | -1.21 | -1.57 |
| 2019 | 0.09 | 0.63 | 0.24 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.26 | -0.01 |

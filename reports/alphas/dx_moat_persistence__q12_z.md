# dx_moat_persistence__q12_z

Protected profitability: rank(cash profitability) x rank(minus total TNIC-3 similarity, lagged a year) x rank(minus the std of quarterly gross margin over q quarters) [q=12, z].

Family D, catalogue idea FN14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.17** |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.43% |
| long leg / short leg excess return a year | 0.95% / -0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 54% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.21 | 0.14 | -0.03 | -0.18 | -0.02 | 0.08 | 0.01 | 0.13 | 0.08 | -0.15 | 0.19 | -0.04 | -0.10 | 0.14 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.17 | -0.29% | 0.34% | 2.7% |
| 2 | -0.17 | 0.13 | -0.29% | 0.26% | 2.1% |
| 5 | -0.19 | 0.10 | -0.32% | 0.24% | 1.9% |
| 10 | -0.22 | 0.07 | -0.37% | 0.23% | 1.8% |
| 20 | -0.26 | 0.02 | -0.44% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.20 | 0.19 | 0.19 | 0.19 | 0.19 | 0.18 | 0.18 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.14 | 0.14 | 0.13 | 0.14 | 0.13 | 0.13 | 0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.38 | -0.36 | -0.67 |
| 2013 | -0.66 | -2.96 | -3.35 |
| 2014 | -0.49 | -1.21 | -1.56 |
| 2015 | 0.08 | 0.43 | 0.07 |
| 2016 | 0.35 | 1.48 | 1.15 |
| 2017 | 0.87 | 1.90 | 1.54 |
| 2018 | 0.22 | 0.86 | 0.55 |
| 2019 | 0.80 | 0.77 | 0.44 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | -0.07 | 0.02 |

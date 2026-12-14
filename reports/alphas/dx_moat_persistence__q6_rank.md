# dx_moat_persistence__q6_rank

Protected profitability: rank(cash profitability) x rank(minus total TNIC-3 similarity, lagged a year) x rank(minus the std of quarterly gross margin over q quarters) [q=6, rank].

Family D, catalogue idea FN14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, best half-life | 0.36 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | 0.95% / -0.30% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 54% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.24 | 0.15 | -0.03 | -0.16 | -0.00 | 0.09 | 0.01 | 0.14 | 0.08 | -0.15 | 0.28 | -0.04 | -0.08 | 0.18 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.36 | 0.05% | 0.37% | 2.9% |
| 2 | -0.00 | 0.29 | -0.01% | 0.28% | 2.2% |
| 5 | -0.03 | 0.25 | -0.05% | 0.26% | 2.0% |
| 10 | -0.05 | 0.22 | -0.09% | 0.25% | 2.0% |
| 20 | -0.09 | 0.18 | -0.17% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.43 | 0.42 | 0.42 | 0.43 | 0.41 | 0.41 | 0.40 | 0.38 | 0.38 | 0.38 | 0.38 | 0.37 | 0.36 | 0.36 | 0.35 | 0.34 | 0.34 | 0.34 | 0.34 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.66 | -0.22 | -0.52 |
| 2013 | -0.20 | -2.46 | -2.86 |
| 2014 | -0.17 | -0.53 | -0.88 |
| 2015 | 0.39 | 0.84 | 0.50 |
| 2016 | 0.43 | 1.26 | 0.94 |
| 2017 | 1.20 | 1.77 | 1.39 |
| 2018 | 0.46 | 0.86 | 0.55 |
| 2019 | 0.75 | 0.98 | 0.65 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 0.13 | 0.43 |

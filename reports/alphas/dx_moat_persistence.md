# dx_moat_persistence

Protected profitability: rank(cash profitability) x rank(minus total TNIC-3 similarity, lagged a year) x rank(minus the std of quarterly gross margin over q quarters) [q=12, rank].

Family D, catalogue idea FN14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.14 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.32 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.01 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.34% |
| long leg / short leg excess return a year | 0.83% / -0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 54% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | -0.26 | 0.14 | -0.03 | -0.18 | -0.02 | 0.10 | -0.00 | 0.14 | 0.09 | -0.19 | 0.27 | -0.06 | -0.11 | 0.21 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.35 | 0.04% | 0.35% | 2.8% |
| 2 | 0.03 | 0.32 | 0.06% | 0.27% | 2.1% |
| 5 | 0.03 | 0.30 | 0.05% | 0.25% | 2.0% |
| 10 | 0.01 | 0.28 | 0.02% | 0.24% | 1.9% |
| 20 | -0.02 | 0.25 | -0.04% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.42 | 0.41 | 0.41 | 0.41 | 0.41 | 0.40 | 0.40 | 0.39 | 0.38 | 0.38 | 0.38 | 0.37 | 0.37 | 0.36 | 0.36 | 0.36 | 0.35 | 0.36 | 0.36 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.55 | -0.14 | -0.41 |
| 2013 | -0.34 | -2.96 | -3.29 |
| 2014 | -0.25 | -0.76 | -1.06 |
| 2015 | 0.34 | 0.65 | 0.36 |
| 2016 | 0.52 | 1.54 | 1.27 |
| 2017 | 1.26 | 2.09 | 1.77 |
| 2018 | 0.37 | 1.05 | 0.77 |
| 2019 | 0.93 | 0.58 | 0.30 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 0.06 | 0.42 |

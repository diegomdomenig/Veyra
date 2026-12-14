# dx_moat_persistence__q24_z

Protected profitability: rank(cash profitability) x rank(minus total TNIC-3 similarity, lagged a year) x rank(minus the std of quarterly gross margin over q quarters) [q=24, z].

Family D, catalogue idea FN14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.36 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, best half-life | 0.17 |
| **Sharpe, net of 5 bps/side** | **-0.12** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.32% |
| long leg / short leg excess return a year | 0.95% / -0.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 50% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.21 | 0.12 | -0.03 | -0.17 | -0.04 | 0.07 | -0.02 | 0.11 | 0.11 | -0.14 | 0.18 | -0.02 | -0.10 | 0.14 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.20 | -0.23% | 0.33% | 2.6% |
| 2 | -0.12 | 0.17 | -0.21% | 0.27% | 2.1% |
| 5 | -0.13 | 0.15 | -0.23% | 0.25% | 2.0% |
| 10 | -0.15 | 0.13 | -0.26% | 0.24% | 1.9% |
| 20 | -0.18 | 0.10 | -0.31% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.17 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 | 0.12 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 0.04 | -0.24 |
| 2013 | -0.61 | -2.44 | -2.78 |
| 2014 | -0.33 | -1.21 | -1.51 |
| 2015 | 0.05 | 0.02 | -0.30 |
| 2016 | 0.25 | 1.50 | 1.22 |
| 2017 | 0.64 | 1.48 | 1.17 |
| 2018 | 0.15 | 0.98 | 0.70 |
| 2019 | 0.76 | 0.38 | 0.11 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | -0.04 | -0.05 |

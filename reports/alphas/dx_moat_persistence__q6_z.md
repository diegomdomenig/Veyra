# dx_moat_persistence__q6_z

Protected profitability: rank(cash profitability) x rank(minus total TNIC-3 similarity, lagged a year) x rank(minus the std of quarterly gross margin over q quarters) [q=6, z].

Family D, catalogue idea FN14; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 1.77 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, best half-life | 0.14 |
| **Sharpe, net of 5 bps/side** | **-0.21** |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.36% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.45% |
| long leg / short leg excess return a year | 0.90% / -0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 54% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.19 | 0.14 | -0.01 | -0.16 | 0.01 | 0.09 | 0.03 | 0.12 | 0.09 | -0.12 | 0.19 | -0.04 | -0.07 | 0.12 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.14 | -0.36% | 0.35% | 2.8% |
| 2 | -0.23 | 0.07 | -0.40% | 0.27% | 2.2% |
| 5 | -0.26 | 0.03 | -0.45% | 0.25% | 2.0% |
| 10 | -0.29 | -0.00 | -0.50% | 0.24% | 1.9% |
| 20 | -0.32 | -0.04 | -0.55% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.21 | 0.19 | 0.19 | 0.20 | 0.19 | 0.19 | 0.18 | 0.16 | 0.16 | 0.15 | 0.15 | 0.14 | 0.14 | 0.13 | 0.12 | 0.12 | 0.11 | 0.12 | 0.12 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.59 | -0.37 | -0.67 |
| 2013 | -0.52 | -2.37 | -2.78 |
| 2014 | -0.40 | -1.18 | -1.53 |
| 2015 | 0.10 | 0.65 | 0.28 |
| 2016 | 0.28 | 1.09 | 0.75 |
| 2017 | 0.82 | 1.43 | 1.04 |
| 2018 | 0.29 | 0.79 | 0.48 |
| 2019 | 0.51 | 0.77 | 0.42 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.00 | 0.05 |

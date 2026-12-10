# value_composite

Rank-average of book/price, TTM earnings/price, TTM operating cash flow/price, TTM sales/price and TTM operating income/EV (at least two of them).

Family D, catalogue idea D1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, best half-life | -0.12 |
| **Sharpe, net of 5 bps/side** | **-0.34** |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 4.0% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year | -0.03% / -0.37% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.09 | -0.27 | 0.06 | -0.05 | -0.13 | -0.64 | -0.05 | -0.45 | 0.05 | 0.31 | 0.40 | 0.59 | 0.41 | -0.23 | 0.83 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | -0.12 | -1.15% | 0.50% | 4.0% |
| 2 | -0.35 | -0.18 | -1.17% | 0.32% | 2.5% |
| 5 | -0.40 | -0.24 | -1.33% | 0.28% | 2.2% |
| 10 | -0.43 | -0.28 | -1.44% | 0.26% | 2.1% |
| 20 | -0.45 | -0.30 | -1.49% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | -0.09 | -0.10 | -0.12 | -0.13 | -0.13 | -0.15 | -0.15 | -0.16 | -0.17 | -0.17 | -0.19 | -0.18 | -0.18 | -0.18 | -0.18 | -0.19 | -0.19 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 0.57 | 0.25 |
| 2013 | 1.14 | 1.34 | 0.98 |
| 2014 | 0.36 | -0.14 | -0.43 |
| 2015 | -0.87 | -0.68 | -0.88 |
| 2016 | 1.32 | 1.67 | 1.48 |
| 2017 | -0.35 | -1.35 | -1.62 |
| 2018 | -1.42 | -1.73 | -1.94 |
| 2019 | -0.82 | -0.20 | -0.36 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.30 | 0.18 |

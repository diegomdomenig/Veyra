# value_composite.vol

Rank-average of book/price, TTM earnings/price, TTM operating cash flow/price, TTM sales/price and TTM operating income/EV (at least two of them).

Family D, catalogue idea D1; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 50% |
| best smoothing half-life (sessions) | 2 |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, best half-life | -0.20 |
| **Sharpe, net of 5 bps/side** | **-0.41** |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year | 0.04% / -0.63% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 89% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.09 | -0.27 | 0.05 | -0.02 | -0.12 | -0.63 | -0.03 | -0.44 | 0.03 | 0.33 | 0.37 | 0.55 | 0.38 | -0.23 | 0.78 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.16 | -1.23% | 0.53% | 4.2% |
| 2 | -0.41 | -0.20 | -1.17% | 0.36% | 2.8% |
| 5 | -0.46 | -0.25 | -1.29% | 0.32% | 2.6% |
| 10 | -0.48 | -0.29 | -1.37% | 0.30% | 2.4% |
| 20 | -0.50 | -0.31 | -1.41% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | -0.09 | -0.10 | -0.12 | -0.13 | -0.13 | -0.15 | -0.15 | -0.16 | -0.17 | -0.17 | -0.19 | -0.18 | -0.18 | -0.18 | -0.18 | -0.19 | -0.19 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 0.34 | 0.05 |
| 2013 | 1.14 | 1.15 | 0.81 |
| 2014 | 0.36 | -0.19 | -0.46 |
| 2015 | -0.87 | -1.08 | -1.28 |
| 2016 | 1.32 | 1.96 | 1.77 |
| 2017 | -0.35 | -1.19 | -1.46 |
| 2018 | -1.42 | -1.92 | -2.11 |
| 2019 | -0.82 | -0.28 | -0.43 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.30 | 0.18 |

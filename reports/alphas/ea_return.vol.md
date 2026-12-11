# ea_return.vol

Earnings announcement return: market-relative return of the announcement session and the next (8-K item 2.02), held for 63 sessions after.

Family D, catalogue idea D12; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 3.69 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, best half-life | 0.74 |
| **Sharpe, net of 5 bps/side** | **-0.26** |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 8.0% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year | 1.05% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.05 | 0.07 | 0.01 | -0.09 | 0.45 | 0.15 | 0.12 | 0.13 | -0.13 | -0.17 | -0.10 | -0.14 | 0.09 | 0.27 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.74 | -0.33% | 1.01% | 8.0% |
| 2 | -0.31 | 0.31 | -0.41% | 0.58% | 4.6% |
| 5 | -0.34 | 0.24 | -0.46% | 0.53% | 4.2% |
| 10 | -0.35 | 0.19 | -0.48% | 0.50% | 4.0% |
| 20 | -0.29 | 0.20 | -0.42% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.40 | 0.39 | 0.37 | 0.35 | 0.37 | 0.36 | 0.30 | 0.30 | 0.30 | 0.29 | 0.28 | 0.26 | 0.26 | 0.22 | 0.21 | 0.20 | 0.17 | 0.16 | 0.20 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.25 | -0.28 | -1.25 |
| 2013 | 0.46 | 0.60 | -0.59 |
| 2014 | 0.52 | 1.67 | 0.58 |
| 2015 | 1.32 | 3.36 | 2.31 |
| 2016 | 0.08 | -0.58 | -1.56 |
| 2017 | 0.31 | 0.88 | -0.21 |
| 2018 | 0.39 | 0.27 | -0.67 |
| 2019 | 0.30 | 0.35 | -0.48 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.77 | 0.27 |

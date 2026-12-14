# dx_prospect_value__k30_z

Minus the prospect-theory value of the last K monthly market-adjusted returns [K months=30, z].

Family D, catalogue idea P8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0081 |
| IC information ratio, annualised | -1.62 |
| IC t-stat (Newey-West, 10 lags) | -4.71 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, best half-life | -0.34 |
| **Sharpe, net of 5 bps/side** | **-0.58** |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -1.96% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year | -0.73% / -0.36% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.22 | 0.10 | -0.12 | -0.05 | 0.07 | -0.77 | -0.08 | -0.60 | -0.15 | 0.18 | 0.30 | 0.12 | 0.24 | -0.12 | 0.84 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.34 | -1.96% | 0.57% | 4.5% |
| 2 | -0.59 | -0.39 | -1.97% | 0.41% | 3.3% |
| 5 | -0.59 | -0.41 | -1.99% | 0.36% | 2.8% |
| 10 | -0.59 | -0.42 | -1.96% | 0.33% | 2.6% |
| 20 | -0.59 | -0.41 | -1.91% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.81 | -0.82 | -0.83 | -0.83 | -0.82 | -0.82 | -0.84 | -0.85 | -0.84 | -0.85 | -0.84 | -0.85 | -0.86 | -0.85 | -0.83 | -0.84 | -0.84 | -0.84 | -0.85 | -0.85 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -1.05 | 0.01 | -0.24 |
| 2013 | -0.28 | -0.15 | -0.43 |
| 2014 | -0.57 | -1.28 | -1.60 |
| 2015 | -1.71 | -1.21 | -1.40 |
| 2016 | -0.45 | 0.59 | 0.34 |
| 2017 | -1.14 | -0.86 | -1.15 |
| 2018 | -0.35 | 0.14 | -0.13 |
| 2019 | -0.94 | -0.14 | -0.33 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.95 | -0.90 | -0.62 |

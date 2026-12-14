# dx_prospect_value__k120_z

Minus the prospect-theory value of the last K monthly market-adjusted returns [K months=120, z].

Family D, catalogue idea P8; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0050 |
| IC information ratio, annualised | -1.63 |
| IC t-stat (Newey-West, 10 lags) | -4.77 |
| years with positive IC | 0% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.71 |
| Sharpe, gross, best half-life | -0.74 |
| **Sharpe, net of 5 bps/side** | **-1.04** |
| Sharpe, net, traded one session later | -0.99 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -1.77% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.36% |
| long leg / short leg excess return a year | -0.73% / -0.48% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.10 | 0.35 | -0.24 | 0.06 | 0.18 | -0.05 | -0.10 | -0.14 | -0.18 | -0.13 | 0.15 | -0.17 | 0.09 | 0.07 | 0.26 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | -0.71 | -1.94% | 0.43% | 3.4% |
| 2 | -1.08 | -0.76 | -1.90% | 0.32% | 2.5% |
| 5 | -1.07 | -0.77 | -1.87% | 0.28% | 2.2% |
| 10 | -1.06 | -0.76 | -1.83% | 0.27% | 2.1% |
| 20 | -1.04 | -0.74 | -1.77% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.50 | -0.51 | -0.51 | -0.52 | -0.52 | -0.52 | -0.53 | -0.54 | -0.54 | -0.54 | -0.55 | -0.55 | -0.55 | -0.55 | -0.54 | -0.54 | -0.55 | -0.55 | -0.55 | -0.56 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.71 | 0.31 | 0.02 |
| 2013 | -0.21 | 0.29 | -0.07 |
| 2014 | -0.40 | -1.21 | -1.56 |
| 2015 | -0.69 | -2.27 | -2.58 |
| 2016 | -0.42 | -0.66 | -0.96 |
| 2017 | -0.37 | -0.55 | -0.87 |
| 2018 | -0.14 | -0.19 | -0.48 |
| 2019 | -1.01 | -1.49 | -1.74 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.81 | -0.51 | -0.20 |

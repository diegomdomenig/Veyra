# asset_growth

Low investment: minus the log growth of total assets over a year.

Family D, catalogue idea D7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -0.80 |
| IC t-stat (Newey-West, 10 lags) | -2.15 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, best half-life | -0.19 |
| **Sharpe, net of 5 bps/side** | **-0.44** |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.90% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.38% |
| long leg / short leg excess return a year | 0.01% / -0.39% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.07 | -0.22 | 0.06 | -0.07 | -0.17 | -0.53 | 0.02 | -0.51 | 0.11 | 0.30 | 0.33 | 0.23 | 0.38 | -0.38 | 0.63 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.51 | -0.17 | -1.03% | 0.45% | 3.5% |
| 2 | -0.48 | -0.19 | -0.98% | 0.34% | 2.7% |
| 5 | -0.48 | -0.20 | -0.97% | 0.30% | 2.4% |
| 10 | -0.47 | -0.20 | -0.95% | 0.28% | 2.3% |
| 20 | -0.44 | -0.19 | -0.90% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.29 | -0.30 | -0.29 | -0.29 | -0.29 | -0.29 | -0.29 | -0.28 | -0.29 | -0.27 | -0.26 | -0.26 | -0.25 | -0.25 | -0.25 | -0.26 | -0.26 | -0.26 | -0.27 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.49 | 2.16 | 1.83 |
| 2013 | 0.15 | 0.77 | 0.42 |
| 2014 | -0.13 | -0.38 | -0.72 |
| 2015 | -0.88 | -0.95 | -1.15 |
| 2016 | 0.48 | 1.97 | 1.75 |
| 2017 | -1.09 | -2.20 | -2.50 |
| 2018 | -0.68 | -1.47 | -1.72 |
| 2019 | -0.65 | -1.17 | -1.39 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | -0.19 | -0.48 |

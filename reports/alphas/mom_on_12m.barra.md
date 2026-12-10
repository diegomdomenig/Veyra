# mom_on_12m.barra

12-1 month sum of overnight returns.

Family C, catalogue idea C16; neutralisation: industry+style:barra; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.38 |
| IC t-stat (Newey-West, 10 lags) | -1.03 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -1.00 |
| Sharpe, gross, best half-life | -0.96 |
| **Sharpe, net of 5 bps/side** | **-1.47** |
| Sharpe, net, traded one session later | -1.52 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -2.20% |
| daily turnover | 4.1% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year | -0.68% / -0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | mom | rev | ltrev | liqtrend | divyld | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.05 | 0.19 | -0.01 | 0.02 | -0.11 | -0.08 | -0.05 | -0.10 | 0.02 | 0.06 | -1.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | -1.00 | -2.83% | 1.02% | 8.1% |
| 2 | -1.55 | -0.99 | -2.40% | 0.63% | 5.0% |
| 5 | -1.49 | -0.97 | -2.30% | 0.56% | 4.4% |
| 10 | -1.48 | -0.97 | -2.26% | 0.53% | 4.2% |
| 20 | -1.47 | -0.96 | -2.20% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.09 | -0.09 | -0.11 | -0.11 | -0.11 | -0.11 | -0.12 | -0.12 | -0.10 | -0.11 | -0.10 | -0.11 | -0.13 | -0.14 | -0.15 | -0.16 | -0.16 | -0.16 | -0.16 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.50 | -1.86 | -2.38 |
| 2013 | -0.23 | -2.22 | -2.75 |
| 2014 | 0.37 | 0.26 | -0.29 |
| 2015 | 0.37 | -0.33 | -0.85 |
| 2016 | -0.05 | -1.00 | -1.45 |
| 2017 | 0.29 | -0.98 | -1.51 |
| 2018 | -0.56 | -0.83 | -1.33 |
| 2019 | -0.50 | -0.64 | -1.16 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.35 | -0.01 | 0.11 |

# dx_overnight_beta

Beta of overnight returns on the market's overnight return over W sessions [W=252, rank].

Family D, catalogue idea M3; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.87 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | -0.47 |
| Sharpe, gross, best half-life | -0.52 |
| **Sharpe, net of 5 bps/side** | **-0.80** |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.71% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.51% |
| long leg / short leg excess return a year | -0.88% / -0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.06 | -0.19 | 0.03 | 0.04 | 0.09 | 0.03 | 0.02 | 0.18 | -0.09 | 0.06 | -0.03 | 0.11 | -0.00 | -0.00 | 0.14 | -1.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.47 | -1.94% | 0.68% | 5.4% |
| 2 | -0.81 | -0.50 | -1.73% | 0.41% | 3.2% |
| 5 | -0.80 | -0.52 | -1.71% | 0.34% | 2.7% |
| 10 | -0.80 | -0.54 | -1.72% | 0.30% | 2.4% |
| 20 | -0.81 | -0.56 | -1.74% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.15 | -0.15 | -0.16 | -0.17 | -0.18 | -0.19 | -0.19 | -0.21 | -0.21 | -0.22 | -0.23 | -0.22 | -0.23 | -0.21 | -0.20 | -0.20 | -0.21 | -0.20 | -0.19 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.34 | 1.31 | 1.00 |
| 2013 | 0.10 | -1.33 | -1.68 |
| 2014 | -0.28 | -1.00 | -1.31 |
| 2015 | -0.24 | -0.03 | -0.28 |
| 2016 | -0.16 | -1.21 | -1.42 |
| 2017 | 0.53 | 0.09 | -0.23 |
| 2018 | -0.76 | -1.46 | -1.76 |
| 2019 | -0.52 | -0.43 | -0.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | -0.14 | -0.25 |

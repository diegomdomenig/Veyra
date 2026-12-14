# dx_insider_hedge__h240_z

Minus the number of insiders filing an equity-swap / hedge-flagged Form 4 line in the last h sessions [h=240, z].

Family D, catalogue idea IN11; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0026 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.24 |
| years with positive IC | 38% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, best half-life | 0.42 |
| **Sharpe, net of 5 bps/side** | **0.25** |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | -0.53% / 2.01% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 78% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.05 | 0.08 | -0.03 | 0.01 | -0.06 | -0.03 | 0.02 | -0.07 | -0.01 | 0.05 | 0.02 | 0.07 | -0.05 | -0.02 | 0.03 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.10 | -0.31% | 0.44% | 3.5% |
| 2 | 0.05 | 0.22 | 0.19% | 0.38% | 3.0% |
| 5 | 0.13 | 0.29 | 0.48% | 0.36% | 2.8% |
| 10 | 0.20 | 0.36 | 0.75% | 0.34% | 2.7% |
| 20 | 0.25 | 0.42 | 0.90% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.26 | -0.25 | -0.20 | -0.17 | -0.24 | -0.29 | -0.30 | -0.26 | -0.29 | -0.26 | -0.26 | -0.23 | -0.27 | -0.36 | -0.30 | -0.36 | -0.30 | -0.33 | -0.36 | -0.30 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.63 | 0.31 | 0.15 |
| 2013 | -0.59 | 1.15 | 0.97 |
| 2014 | 1.30 | 0.83 | 0.67 |
| 2015 | -0.42 | -0.54 | -0.70 |
| 2016 | -0.26 | 1.29 | 1.15 |
| 2017 | 0.09 | 0.97 | 0.77 |
| 2018 | -0.85 | 0.39 | 0.23 |
| 2019 | -0.55 | -1.01 | -1.19 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.31 | -0.24 |

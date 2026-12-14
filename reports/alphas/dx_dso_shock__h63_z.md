# dx_dso_shock__h63_z

DSO shock: minus the relative change of days sales outstanding (receivables / quarterly revenue x 91) against the same quarter a year earlier, held h sessions after the filing [h=63, z].

Family D, catalogue idea FN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, best half-life | 0.35 |
| **Sharpe, net of 5 bps/side** | **-0.13** |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year | -0.07% / 0.92% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 49% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.01 | -0.02 | 0.07 | -0.03 | 0.01 | 0.04 | -0.04 | -0.00 | -0.02 | -0.06 | 0.04 | -0.03 | 0.06 | 0.02 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.35 | -0.31% | 0.95% | 7.5% |
| 2 | -0.22 | 0.10 | -0.50% | 0.48% | 3.8% |
| 5 | -0.27 | 0.03 | -0.62% | 0.43% | 3.4% |
| 10 | -0.29 | -0.01 | -0.66% | 0.40% | 3.1% |
| 20 | -0.25 | 0.01 | -0.59% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.25 | 0.19 | 0.20 | 0.18 | 0.19 | 0.19 | 0.20 | 0.18 | 0.19 | 0.12 | 0.13 | 0.12 | 0.09 | 0.06 | 0.05 | 0.05 | 0.03 | 0.03 | 0.03 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.37 | 1.24 | 0.76 |
| 2013 | 0.71 | 1.61 | 1.08 |
| 2014 | 0.34 | 1.36 | 0.93 |
| 2015 | 0.01 | -0.69 | -1.13 |
| 2016 | 0.63 | 1.05 | 0.57 |
| 2017 | -0.03 | -1.54 | -2.05 |
| 2018 | 0.47 | -0.10 | -0.57 |
| 2019 | -0.36 | -0.14 | -0.67 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.28 | 0.25 |

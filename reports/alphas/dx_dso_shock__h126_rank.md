# dx_dso_shock__h126_rank

DSO shock: minus the relative change of days sales outstanding (receivables / quarterly revenue x 91) against the same quarter a year earlier, held h sessions after the filing [h=126, rank].

Family D, catalogue idea FN7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.30 |
| years with positive IC | 62% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **-0.03** |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 4.2% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year | 0.71% / 0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 53% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | 0.02 | -0.02 | 0.07 | -0.03 | 0.05 | 0.01 | -0.07 | 0.02 | -0.02 | -0.08 | 0.02 | -0.03 | 0.10 | 0.03 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.44 | -0.06% | 0.52% | 4.2% |
| 2 | -0.06 | 0.36 | -0.09% | 0.41% | 3.3% |
| 5 | -0.12 | 0.27 | -0.20% | 0.38% | 3.0% |
| 10 | -0.15 | 0.22 | -0.24% | 0.35% | 2.8% |
| 20 | -0.13 | 0.22 | -0.22% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.19 | 0.15 | 0.16 | 0.14 | 0.15 | 0.14 | 0.13 | 0.12 | 0.12 | 0.11 | 0.09 | 0.08 | 0.07 | 0.04 | 0.01 | -0.00 | 0.01 | 0.01 | -0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | 1.39 | 0.93 |
| 2013 | 0.58 | 1.96 | 1.45 |
| 2014 | 0.06 | 1.01 | 0.56 |
| 2015 | -0.07 | -1.19 | -1.66 |
| 2016 | 0.59 | 1.27 | 0.85 |
| 2017 | -0.01 | -0.64 | -1.15 |
| 2018 | 0.49 | -0.17 | -0.67 |
| 2019 | -0.26 | -0.23 | -0.71 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.16 | 0.22 |

# dx_tax_surprise__h32_z

Tax-expense surprise: quarterly income tax expense minus the same quarter a year earlier, over assets a year earlier, held h sessions after the 10-Q/10-K, rank residualised on the recent EPS surprise (sue); quarters touched by the 2017 tax act dropped [h=32, z].

Family D, catalogue idea FN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.89 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 75% |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, best half-life | 0.44 |
| **Sharpe, net of 5 bps/side** | **0.03** |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.46% |
| long leg / short leg excess return a year | 0.39% / 0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 38% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | 0.04 | 0.02 | -0.03 | -0.04 | 0.29 | -0.01 | 0.19 | -0.03 | -0.10 | -0.15 | -0.03 | -0.18 | 0.17 | 0.14 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | -0.01 | -2.52% | 2.28% | 18.1% |
| 2 | -0.06 | 0.47 | -0.08% | 0.48% | 3.8% |
| 5 | -0.03 | 0.46 | -0.04% | 0.43% | 3.4% |
| 10 | -0.00 | 0.44 | -0.01% | 0.39% | 3.1% |
| 20 | 0.03 | 0.44 | 0.04% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.34 | 0.30 | 0.24 | 0.23 | 0.39 | 0.41 | 0.56 | 0.60 | 0.63 | 0.67 | 0.62 | 0.56 | 0.55 | 0.61 | 0.49 | 0.45 | 0.54 | 0.46 | 0.40 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.36 | -0.43 | -0.82 |
| 2013 | -0.03 | -1.41 | -1.90 |
| 2014 | 0.23 | 0.57 | 0.07 |
| 2015 | 1.28 | 2.04 | 1.68 |
| 2016 | -0.10 | -0.81 | -1.16 |
| 2017 | 0.57 | 1.09 | 0.59 |
| 2018 | 0.50 | 0.94 | 0.59 |
| 2019 | 0.23 | 1.47 | 1.05 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.40 | -0.01 |

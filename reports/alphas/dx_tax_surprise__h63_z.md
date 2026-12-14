# dx_tax_surprise__h63_z

Tax-expense surprise: quarterly income tax expense minus the same quarter a year earlier, over assets a year earlier, held h sessions after the 10-Q/10-K, rank residualised on the recent EPS surprise (sue); quarters touched by the 2017 tax act dropped [h=63, z].

Family D, catalogue idea FN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 3.66 |
| years with positive IC | 88% |
| best smoothing half-life (sessions) | 5 |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, best half-life | 0.54 |
| **Sharpe, net of 5 bps/side** | **0.05** |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year | 0.58% / 0.16% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 70% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | 0.03 | 0.02 | -0.05 | -0.04 | 0.26 | -0.01 | 0.16 | -0.03 | -0.09 | -0.12 | -0.02 | -0.16 | 0.15 | 0.11 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.41 | -0.44% | 0.98% | 7.8% |
| 2 | 0.03 | 0.56 | 0.04% | 0.48% | 3.8% |
| 5 | 0.05 | 0.54 | 0.06% | 0.42% | 3.4% |
| 10 | 0.03 | 0.49 | 0.04% | 0.39% | 3.1% |
| 20 | 0.01 | 0.43 | 0.01% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.40 | 0.41 | 0.36 | 0.39 | 0.43 | 0.43 | 0.42 | 0.42 | 0.40 | 0.39 | 0.36 | 0.35 | 0.34 | 0.35 | 0.32 | 0.30 | 0.31 | 0.29 | 0.26 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.54 | 0.03 | -0.45 |
| 2013 | 0.08 | -1.41 | -2.04 |
| 2014 | 0.49 | 0.91 | 0.32 |
| 2015 | 0.97 | 1.72 | 1.25 |
| 2016 | -0.17 | -0.71 | -1.15 |
| 2017 | 0.42 | 1.32 | 0.72 |
| 2018 | 0.52 | 0.50 | 0.12 |
| 2019 | 0.24 | 1.92 | 1.46 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.53 | 0.22 |

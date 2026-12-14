# dx_tax_surprise__h126_z

Tax-expense surprise: quarterly income tax expense minus the same quarter a year earlier, over assets a year earlier, held h sessions after the 10-Q/10-K, rank residualised on the recent EPS surprise (sue); quarters touched by the 2017 tax act dropped [h=126, z].

Family D, catalogue idea FN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.65 |
| IC t-stat (Newey-West, 10 lags) | 4.27 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, best half-life | 0.87 |
| **Sharpe, net of 5 bps/side** | **0.25** |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year | 0.98% / 0.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 75% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | 0.06 | -0.02 | -0.03 | -0.00 | 0.23 | 0.00 | 0.10 | -0.02 | -0.12 | -0.10 | -0.05 | -0.15 | 0.11 | 0.08 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.87 | 0.39% | 0.74% | 5.9% |
| 2 | 0.03 | 0.57 | 0.04% | 0.48% | 3.8% |
| 5 | 0.06 | 0.56 | 0.09% | 0.43% | 3.4% |
| 10 | 0.06 | 0.52 | 0.09% | 0.39% | 3.1% |
| 20 | 0.04 | 0.47 | 0.06% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.44 | 0.40 | 0.35 | 0.33 | 0.34 | 0.35 | 0.36 | 0.35 | 0.34 | 0.34 | 0.35 | 0.34 | 0.33 | 0.34 | 0.32 | 0.31 | 0.29 | 0.27 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.42 | 0.20 | -0.47 |
| 2013 | 0.11 | -1.28 | -2.14 |
| 2014 | 0.52 | 1.31 | 0.49 |
| 2015 | 0.97 | 1.55 | 0.87 |
| 2016 | 0.04 | -0.44 | -1.07 |
| 2017 | 0.50 | 1.53 | 0.67 |
| 2018 | 0.92 | 2.06 | 1.80 |
| 2019 | 0.29 | 1.48 | 0.70 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.53 | 0.29 |

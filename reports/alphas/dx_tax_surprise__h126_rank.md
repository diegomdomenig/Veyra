# dx_tax_surprise__h126_rank

Tax-expense surprise: quarterly income tax expense minus the same quarter a year earlier, over assets a year earlier, held h sessions after the 10-Q/10-K, rank residualised on the recent EPS surprise (sue); quarters touched by the 2017 tax act dropped [h=126, rank].

Family D, catalogue idea FN4; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 4.30 |
| years with positive IC | 100% |
| best smoothing half-life (sessions) | 0 |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, best half-life | 0.88 |
| **Sharpe, net of 5 bps/side** | **0.21** |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year | 0.94% / 0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 75% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | 0.06 | -0.03 | -0.02 | 0.00 | 0.27 | 0.01 | 0.12 | -0.02 | -0.13 | -0.11 | -0.05 | -0.16 | 0.12 | 0.10 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.88 | 0.29% | 0.72% | 5.7% |
| 2 | 0.04 | 0.58 | 0.05% | 0.47% | 3.7% |
| 5 | 0.06 | 0.55 | 0.08% | 0.42% | 3.3% |
| 10 | 0.05 | 0.52 | 0.07% | 0.39% | 3.1% |
| 20 | 0.03 | 0.46 | 0.05% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.44 | 0.40 | 0.36 | 0.34 | 0.34 | 0.35 | 0.36 | 0.35 | 0.34 | 0.34 | 0.35 | 0.35 | 0.33 | 0.34 | 0.32 | 0.31 | 0.29 | 0.27 | 0.28 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.40 | 0.29 | -0.39 |
| 2013 | 0.11 | -1.44 | -2.32 |
| 2014 | 0.53 | 1.58 | 0.75 |
| 2015 | 0.98 | 1.66 | 0.99 |
| 2016 | 0.07 | -0.62 | -1.24 |
| 2017 | 0.50 | 1.54 | 0.69 |
| 2018 | 0.91 | 2.22 | 1.86 |
| 2019 | 0.28 | 1.44 | 0.66 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.54 | 0.29 |

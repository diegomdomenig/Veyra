# dx_llm_moving_targets__h63_z

Moving targets: minus the share of the metrics last year's same-quarter release highlighted that this release's opening drops (LLM read), held h sessions [h=63, z].

Family D, catalogue idea TX7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.62 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 34% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.18 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.73 |
| Sharpe, gross, best half-life | -0.44 |
| **Sharpe, net of 5 bps/side** | **-0.91** |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year | -0.26% / -0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.06 | -0.01 | 0.04 | -0.03 | 0.01 | 0.12 | 0.07 | 0.09 | 0.02 | -0.09 | -0.13 | 0.04 | -0.16 | 0.04 | 0.05 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | -0.73 | -2.04% | 0.82% | 6.5% |
| 2 | -1.21 | -0.58 | -1.59% | 0.58% | 4.6% |
| 5 | -1.07 | -0.51 | -1.41% | 0.49% | 3.9% |
| 10 | -0.99 | -0.48 | -1.32% | 0.43% | 3.4% |
| 20 | -0.91 | -0.44 | -1.22% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.03 | -0.05 | -0.06 | -0.06 | -0.06 | -0.06 | -0.05 | -0.05 | -0.05 | -0.06 | -0.06 | -0.06 | -0.04 | -0.07 | -0.09 | -0.09 | -0.13 | -0.11 | -0.14 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.02 | -0.48 | -1.05 |
| 2013 | -0.38 | -1.91 | -2.45 |
| 2014 | 0.22 | 0.83 | 0.38 |
| 2015 | 0.18 | -0.83 | -1.31 |
| 2016 | 0.04 | -0.73 | -1.16 |
| 2017 | -0.40 | 0.37 | -0.13 |
| 2018 | 0.04 | -0.09 | -0.49 |
| 2019 | -0.05 | -0.85 | -1.28 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | 0.01 | 0.18 |

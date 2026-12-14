# dx_llm_moving_targets__h32_z

Moving targets: minus the share of the metrics last year's same-quarter release highlighted that this release's opening drops (LLM read), held h sessions [h=32, z].

Family D, catalogue idea TX7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 64% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.52 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.52 |
| Sharpe, gross, best half-life | -0.50 |
| **Sharpe, net of 5 bps/side** | **-1.12** |
| Sharpe, net, traded one session later | -1.11 |
| Sharpe, net of the cost model ($100M) | -1.31 |
| annual return, net of 5 bps | -1.51% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year | -0.10% / -0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.01 | 0.02 | -0.02 | -0.00 | 0.13 | 0.07 | 0.11 | -0.00 | -0.09 | -0.11 | 0.01 | -0.14 | 0.05 | 0.05 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.93 | -0.52 | -3.02% | 1.95% | 15.5% |
| 2 | -1.33 | -0.28 | -2.02% | 1.35% | 10.7% |
| 5 | -1.19 | -0.31 | -1.76% | 1.05% | 8.4% |
| 10 | -1.19 | -0.44 | -1.68% | 0.80% | 6.4% |
| 20 | -1.12 | -0.50 | -1.51% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.15 | 0.17 | 0.18 | 0.22 | 0.27 | 0.26 | 0.25 | 0.27 | 0.28 | 0.31 | 0.26 | 0.23 | 0.28 | 0.18 | 0.05 | 0.04 | 0.01 | 0.07 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.30 | -0.49 | -1.18 |
| 2013 | 0.08 | -2.31 | -3.05 |
| 2014 | -0.16 | 0.52 | -0.09 |
| 2015 | 0.51 | 0.11 | -0.49 |
| 2016 | 0.19 | -0.95 | -1.55 |
| 2017 | 0.27 | 0.03 | -0.65 |
| 2018 | 0.14 | -1.51 | -2.05 |
| 2019 | 0.28 | 0.33 | -0.22 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.23 | 0.16 |

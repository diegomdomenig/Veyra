# dx_llm_moving_targets__h32_rank

Moving targets: minus the share of the metrics last year's same-quarter release highlighted that this release's opening drops (LLM read), held h sessions [h=32, rank].

Family D, catalogue idea TX7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 62% |
| share of names scored exactly 0 (sparse above 50%) | 64% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.03 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, best half-life | -0.34 |
| **Sharpe, net of 5 bps/side** | **-1.04** |
| Sharpe, net, traded one session later | -1.05 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 5.1% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year | 0.13% / -0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | 0.06 | -0.03 | -0.01 | 0.04 | 0.14 | 0.06 | 0.15 | -0.05 | -0.10 | -0.12 | -0.08 | -0.19 | 0.09 | 0.07 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.05 | -0.37 | -2.81% | 2.05% | 16.3% |
| 2 | -1.33 | -0.06 | -1.78% | 1.44% | 11.5% |
| 5 | -1.12 | -0.06 | -1.47% | 1.14% | 9.0% |
| 10 | -1.10 | -0.22 | -1.41% | 0.88% | 7.0% |
| 20 | -1.04 | -0.34 | -1.31% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.19 | 0.23 | 0.25 | 0.27 | 0.32 | 0.31 | 0.29 | 0.33 | 0.34 | 0.37 | 0.29 | 0.28 | 0.31 | 0.22 | 0.13 | 0.13 | 0.12 | 0.17 | 0.05 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.18 | 0.11 | -0.67 |
| 2013 | -0.05 | -1.60 | -2.41 |
| 2014 | -0.25 | 0.54 | -0.17 |
| 2015 | 0.40 | 0.36 | -0.31 |
| 2016 | 0.25 | -1.52 | -2.22 |
| 2017 | 0.62 | -0.18 | -0.89 |
| 2018 | 0.16 | -1.19 | -1.83 |
| 2019 | 0.42 | 0.57 | -0.08 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.26 | 0.24 |

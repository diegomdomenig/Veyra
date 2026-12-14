# dx_llm_moving_targets__h126_rank

Moving targets: minus the share of the metrics last year's same-quarter release highlighted that this release's opening drops (LLM read), held h sessions [h=126, rank].

Family D, catalogue idea TX7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.01 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 31% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.96 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, best half-life | -0.39 |
| **Sharpe, net of 5 bps/side** | **-0.88** |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year | 0.01% / -0.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.02 | 0.03 | -0.02 | 0.04 | 0.13 | 0.07 | 0.10 | 0.02 | -0.09 | -0.13 | -0.02 | -0.19 | 0.05 | 0.06 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | -0.32 | -1.20% | 0.56% | 4.5% |
| 2 | -0.95 | -0.36 | -1.13% | 0.45% | 3.6% |
| 5 | -0.95 | -0.40 | -1.15% | 0.41% | 3.3% |
| 10 | -0.95 | -0.43 | -1.16% | 0.38% | 3.0% |
| 20 | -0.88 | -0.39 | -1.08% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | -0.02 | -0.02 | -0.02 | -0.03 | -0.04 | -0.07 | -0.08 | -0.06 | -0.08 | -0.08 | -0.08 | -0.07 | -0.07 | -0.08 | -0.09 | -0.10 | -0.11 | -0.10 | -0.10 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.09 | -0.03 | -0.63 |
| 2013 | -0.38 | -1.67 | -2.20 |
| 2014 | 0.23 | 0.77 | 0.31 |
| 2015 | 0.06 | -0.69 | -1.21 |
| 2016 | 0.25 | -0.52 | -0.98 |
| 2017 | -0.13 | 0.35 | -0.14 |
| 2018 | 0.15 | -0.18 | -0.61 |
| 2019 | -0.08 | -1.34 | -1.78 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.05 | 0.19 |

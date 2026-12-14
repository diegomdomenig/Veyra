# dx_llm_moving_targets

Moving targets: minus the share of the metrics last year's same-quarter release highlighted that this release's opening drops (LLM read), held h sessions [h=63, rank].

Family D, catalogue idea TX7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.37 |
| years with positive IC | 75% |
| share of names scored exactly 0 (sparse above 50%) | 34% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.85 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.63 |
| Sharpe, gross, best half-life | -0.45 |
| **Sharpe, net of 5 bps/side** | **-0.95** |
| Sharpe, net, traded one session later | -0.96 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | -0.08% / -0.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | 0.05 | 0.00 | -0.03 | 0.04 | 0.15 | 0.07 | 0.14 | -0.01 | -0.12 | -0.15 | -0.06 | -0.22 | 0.08 | 0.08 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | -0.63 | -1.86% | 0.85% | 6.7% |
| 2 | -1.21 | -0.51 | -1.45% | 0.59% | 4.7% |
| 5 | -1.08 | -0.46 | -1.30% | 0.49% | 3.9% |
| 10 | -1.02 | -0.46 | -1.24% | 0.43% | 3.4% |
| 20 | -0.95 | -0.45 | -1.17% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.02 | -0.03 | -0.05 | -0.06 | -0.06 | -0.06 | -0.05 | -0.04 | -0.05 | -0.06 | -0.08 | -0.07 | -0.06 | -0.08 | -0.11 | -0.11 | -0.14 | -0.12 | -0.15 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.02 | 0.17 | -0.43 |
| 2013 | -0.48 | -1.54 | -2.10 |
| 2014 | 0.18 | 0.75 | 0.26 |
| 2015 | 0.14 | -0.50 | -1.04 |
| 2016 | 0.07 | -1.53 | -2.01 |
| 2017 | -0.28 | -0.02 | -0.54 |
| 2018 | 0.08 | -0.25 | -0.70 |
| 2019 | 0.05 | -0.83 | -1.27 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | 0.02 | 0.21 |

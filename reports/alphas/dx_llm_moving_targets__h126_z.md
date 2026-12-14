# dx_llm_moving_targets__h126_z

Moving targets: minus the share of the metrics last year's same-quarter release highlighted that this release's opening drops (LLM read), held h sessions [h=126, z].

Family D, catalogue idea TX7; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.05 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 31% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.76 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, best half-life | -0.30 |
| **Sharpe, net of 5 bps/side** | **-0.75** |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year | -0.17% / -0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | -0.04 | 0.08 | -0.03 | 0.01 | 0.09 | 0.07 | 0.03 | 0.04 | -0.05 | -0.11 | 0.09 | -0.12 | 0.02 | 0.04 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | -0.26 | -1.21% | 0.62% | 4.9% |
| 2 | -0.84 | -0.29 | -1.13% | 0.49% | 3.9% |
| 5 | -0.84 | -0.34 | -1.14% | 0.44% | 3.5% |
| 10 | -0.83 | -0.35 | -1.13% | 0.40% | 3.2% |
| 20 | -0.75 | -0.30 | -1.03% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.02 | -0.03 | -0.03 | -0.03 | -0.03 | -0.05 | -0.07 | -0.06 | -0.07 | -0.06 | -0.07 | -0.05 | -0.05 | -0.07 | -0.08 | -0.08 | -0.10 | -0.09 | -0.09 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | -0.11 | -0.57 | -1.14 |
| 2013 | -0.26 | -1.87 | -2.39 |
| 2014 | 0.29 | 0.77 | 0.34 |
| 2015 | 0.07 | -0.93 | -1.38 |
| 2016 | 0.24 | 0.37 | -0.02 |
| 2017 | -0.24 | 0.65 | 0.18 |
| 2018 | 0.14 | 0.10 | -0.28 |
| 2019 | -0.16 | -1.23 | -1.64 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.06 | 0.18 |

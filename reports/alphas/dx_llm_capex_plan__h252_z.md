# dx_llm_capex_plan__h252_z

Stated capital-spending plans (MD&A, LLM read -2..2): short planned increases, held h sessions or until the next filing states a plan [h=252, z].

Family D, catalogue idea TX9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.59 |
| years with positive IC | 38% |
| share of names scored exactly 0 (sparse above 50%) | 66% |
| event IC (scored names only), mean / t-stat | -0.0082 / -3.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.00 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, best half-life | 0.08 |
| **Sharpe, net of 5 bps/side** | **-0.30** |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.47% |
| long leg / short leg excess return a year | 0.05% / 0.07% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.06 | 0.04 | -0.03 | -0.01 | -0.03 | -0.20 | -0.03 | -0.23 | -0.00 | 0.11 | 0.19 | -0.04 | 0.14 | -0.15 | 0.13 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.00 | -0.65% | 0.40% | 3.2% |
| 2 | -0.40 | 0.02 | -0.56% | 0.34% | 2.7% |
| 5 | -0.36 | 0.04 | -0.51% | 0.31% | 2.5% |
| 10 | -0.32 | 0.06 | -0.46% | 0.30% | 2.4% |
| 20 | -0.30 | 0.08 | -0.42% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.04 | -0.06 | -0.05 | -0.04 | -0.03 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.07 | -0.06 | -0.05 | -0.03 | -0.02 | -0.03 | -0.05 | -0.04 | -0.04 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.31 | 0.02 | -0.33 |
| 2013 | 0.43 | 0.67 | 0.24 |
| 2014 | -0.10 | 0.38 | -0.08 |
| 2015 | -0.41 | -1.96 | -2.32 |
| 2016 | -0.24 | 1.87 | 1.54 |
| 2017 | -0.17 | -0.51 | -0.91 |
| 2018 | 0.07 | 0.34 | -0.09 |
| 2019 | -0.27 | -0.18 | -0.57 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.03 | -0.13 |

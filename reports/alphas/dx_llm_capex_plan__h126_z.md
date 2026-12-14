# dx_llm_capex_plan__h126_z

Stated capital-spending plans (MD&A, LLM read -2..2): short planned increases, held h sessions or until the next filing states a plan [h=126, z].

Family D, catalogue idea TX9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0090 / -3.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.22 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, best half-life | -0.04 |
| **Sharpe, net of 5 bps/side** | **-0.41** |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.49% |
| long leg / short leg excess return a year | -0.19% / 0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.07 | 0.03 | -0.02 | -0.01 | -0.03 | -0.20 | -0.02 | -0.23 | 0.01 | 0.12 | 0.18 | -0.04 | 0.15 | -0.14 | 0.12 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.08 | -0.82% | 0.46% | 3.6% |
| 2 | -0.50 | -0.08 | -0.74% | 0.38% | 3.0% |
| 5 | -0.46 | -0.06 | -0.68% | 0.35% | 2.8% |
| 10 | -0.43 | -0.04 | -0.64% | 0.33% | 2.6% |
| 20 | -0.41 | -0.04 | -0.61% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.00 | -0.01 | 0.01 | -0.00 | 0.02 | -0.01 | -0.01 | -0.02 | -0.02 | -0.02 | -0.03 | -0.02 | -0.02 | -0.01 | -0.00 | -0.02 | -0.02 | -0.00 | 0.01 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.26 | -0.00 | -0.36 |
| 2013 | 0.26 | 0.30 | -0.13 |
| 2014 | 0.09 | 0.19 | -0.27 |
| 2015 | -0.16 | -1.86 | -2.23 |
| 2016 | -0.16 | 1.99 | 1.68 |
| 2017 | -0.07 | -0.79 | -1.21 |
| 2018 | 0.04 | -0.13 | -0.55 |
| 2019 | -0.25 | -0.51 | -0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.06 | -0.16 |

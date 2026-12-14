# dx_llm_capex_plan

Stated capital-spending plans (MD&A, LLM read -2..2): short planned increases, held h sessions or until the next filing states a plan [h=126, rank].

Family D, catalogue idea TX9; neutralisation: industry+style; window is (2012-01-03 to 2019-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 73% |
| event IC (scored names only), mean / t-stat | -0.0096 / -3.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.36 |
| best smoothing half-life (sessions) | 20 |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, best half-life | -0.05 |
| **Sharpe, net of 5 bps/side** | **-0.45** |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.48% |
| long leg / short leg excess return a year | -0.17% / 0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Style attribution (daily gross P&L of the best half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.07 | 0.04 | -0.03 | -0.01 | -0.03 | -0.19 | -0.02 | -0.21 | 0.00 | 0.12 | 0.17 | -0.05 | 0.13 | -0.13 | 0.11 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.13 | -0.87% | 0.44% | 3.5% |
| 2 | -0.56 | -0.12 | -0.79% | 0.37% | 2.9% |
| 5 | -0.52 | -0.10 | -0.72% | 0.34% | 2.7% |
| 10 | -0.48 | -0.07 | -0.67% | 0.32% | 2.6% |
| 20 | -0.45 | -0.05 | -0.63% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.02 | -0.00 | -0.01 | 0.00 | -0.02 | -0.01 | -0.03 | -0.03 | -0.02 | -0.04 | -0.02 | -0.03 | -0.02 | -0.01 | -0.02 | -0.03 | -0.01 | 0.00 |

## By year (best half-life)

| year | IC x 100 | Sharpe gross | Sharpe net |
|---|---|---|---|
| 2012 | 0.23 | -0.04 | -0.41 |
| 2013 | 0.26 | 0.13 | -0.31 |
| 2014 | 0.09 | 0.43 | -0.04 |
| 2015 | -0.22 | -1.87 | -2.26 |
| 2016 | -0.13 | 2.02 | 1.68 |
| 2017 | -0.14 | -0.77 | -1.20 |
| 2018 | 0.06 | -0.25 | -0.69 |
| 2019 | -0.24 | -0.49 | -0.88 |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.04 | -0.17 |
